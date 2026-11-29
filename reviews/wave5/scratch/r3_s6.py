"""Section 6: independent re-derivation from data/raw: UNCTADstat FDI CSV, WDI CSVs, IMF BOP/IIP/DIP CSVs, BCEAO PDFs
(text and one chart read visually), UNCTAD WIR annex xlsx and PDFs, IMF DataMapper JSON."""
import sys, os, json, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
from r3_docs import find, text_of

R = Results("s6")
ECON = economies(); SSA = ssa()
def W(code):
    return wdi(code).pivot(index="iso3", columns="year", values="value")
def fp(code):
    return wdi_path(code).replace(ROOT + "/", "")
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def num(s):
    return float(str(s).replace(",", ""))
gdp = W("NY.GDP.MKTP.CD"); pop = W("SP.POP.TOTL"); fx = W("PA.NUS.FCRF")
FU = "data/raw/unctadstat/US_FdiFlowsStock.csv"
u = pd.read_csv(os.path.join(ROOT, FU), low_memory=False)
pa = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))["results"]
M49 = {int(r["id"]): (r.get("PartnerCodeIsoAlpha3") or "").strip() for r in pa if str(r["id"]).isdigit()}
M49[412] = "XKX"
M49_FDI = dict(M49); M49_FDI.pop(736, None); M49_FDI.pop(230, None)  # former Sudan (...2011) and Ethiopia (...1991) are not the WB economies SDN/ETH
u["iso"] = u.Economy.map(M49_FDI)
VAL = "Millions of US$ at current prices"; PCT = "Percentage of Gross Domestic Product"
def U(flow, direction, col=VAL):
    d = u[(u["Flow Label"] == flow) & (u["Direction Label"] == direction) & u.iso.isin(ECON)]
    return d.pivot_table(index="iso", columns="Year", values=col, aggfunc="first")
fi = U("Flow", "Inward"); fo = U("Flow", "Outward"); si = U("Stock", "Inward"); so = U("Stock", "Outward")
fi_p = U("Flow", "Inward", PCT); si_p = U("Stock", "Inward", PCT); so_p = U("Stock", "Outward", PCT); fo_p = U("Flow", "Outward", PCT)
def pg(tab, iso, y):
    try:
        v = tab.loc[iso, y]; g = gdp.loc[iso, y]
    except KeyError:
        return np.nan
    return v * 1e6 / g * 100 if pd.notna(v) and pd.notna(g) else np.nan
def ssa_pg(tab, y):
    num_ = den = 0; n = 0
    for k in SSA:
        if k in tab.index and k in gdp.index and pd.notna(tab.loc[k].get(y, np.nan)) and pd.notna(gdp.loc[k].get(y, np.nan)):
            num_ += tab.loc[k, y] * 1e6; den += gdp.loc[k, y]; n += 1
    return num_ / den * 100, n
HUBS = ["AIA", "ATG", "ABW", "BHS", "BRB", "VGB", "CYM", "CUW", "DMA", "GRD", "MSR", "KNA", "LCA", "VCT", "SXM", "TCA", "NLD", "LUX", "HKG", "SGP", "MUS", "CYP", "CHE", "IRL"]
def universe(vals, popyear):
    allv = {k: v for k, v in vals.items() if k in ECON and pd.notna(v)}
    rule = {k: v for k, v in allv.items() if k not in HUBS and k in pop.index and pd.notna(pop.loc[k].get(popyear, np.nan)) and pop.loc[k, popyear] >= 1e6}
    return allv, rule
def ranks4(vals, popyear, iso="SEN"):
    allv, rule = universe(vals, popyear)
    return rank_of(rule, iso), rank_of(rule, iso, universe=SSA), rank_of(allv, iso), rank_of(allv, iso, universe=SSA)
def year_vals(tab, y):
    return {k: pg(tab, k, y) for k in tab.index}
def avg_vals(tab, a, b):
    out = {}
    for k in tab.index:
        xs = [pg(tab, k, y) for y in range(a, b + 1)]
        if all(pd.notna(x) for x in xs):
            out[k] = float(np.mean(xs))
    return out

# ---------------------------------------------------------------- % of GDP charts
for cid, tab in [("s6-inflows-gdp", fi), ("s6-inward-stock-gdp", si), ("s6-outward-stock-gdp", so), ("s6-outflows-gdp", fo)]:
    c = chart(cid)
    for s in c["data"]["series"]:
        iso = s["iso3"]
        der = {y: (ssa_pg(tab, y)[0] if iso == "SSF" else pg(tab, iso, y)) for y in s["x"]}
        R.ser(cid, s["name"], dict(zip(s["x"], s["y"])), der, FU + " + " + fp("NY.GDP.MKTP.CD"))
    if cid == "s6-inflows-gdp":
        R.add(cid, "2025 drawn as separate preliminary series (DECISIONS G1.4)", "yes", str(all(s.get("preliminary") for s in c["data"]["series"] if "2025" in s["name"])), "chart JSON", "match" if all(s.get("preliminary") for s in c["data"]["series"] if "2025" in s["name"]) else "MISMATCH")
for y, n_ in [(2024, 45), (2025, 45)]:
    R.num("s6-inflows-gdp note", f"SSA economies with inflow and GDP {y}", n_, ssa_pg(fi, y)[1], FU)
R.num("s6.md 6.1 / home", "SEN inflows avg 2003-2014 % GDP", 1.6, np.mean([pg(fi, "SEN", y) for y in range(2003, 2015)]), FU)
R.num("s6.md 6.1 / home", "SEN inflows avg 2015-2024 % GDP", 6.9, np.mean([pg(fi, "SEN", y) for y in range(2015, 2025)]), FU)
R.num("s6.md 6.1 / home", "SSA inflows avg 2015-2024 % GDP", 1.9, np.mean([ssa_pg(fi, y)[0] for y in range(2015, 2025)]), FU)
R.num("s6.md 6.1 / home", "SEN peak 2023", 15.6, pg(fi, "SEN", 2023), FU)
pk = max(range(2003, 2026), key=lambda y: pg(fi, "SEN", y))
R.num("s6.md 6.1", "Peak year", 2023, pk, FU)
R.num("s6.md 6.1 / home", "SEN 2024", 10.3, pg(fi, "SEN", 2024), FU)
for iso, v in [("CIV", 1.7), ("GHA", 4.0), ("MLI", 2.8)]:
    R.num("s6.md 6.1", f"{iso} avg 2015-2024", v, np.mean([pg(fi, iso, y) for y in range(2015, 2025)]), FU)
R.num("s6.md 6.1 / home", "SEN 2025 preliminary % GDP", 0.10, pg(fi, "SEN", 2025), FU)
R.num("s6.md 6.1", "SEN avg 2016-2025 % GDP", 6.7, np.mean([pg(fi, "SEN", y) for y in range(2016, 2026)]), FU)
c = chart("s6-inflows-usd")
R.ser("s6-inflows-usd", "final", {k: v for k, v in zip(c["data"]["series"][0]["x"], c["data"]["series"][0]["y"])}, fi.loc["SEN"].to_dict(), FU)
R.ser("s6-inflows-usd", "2025 prelim", {k: v for k, v in zip(c["data"]["series"][1]["x"], c["data"]["series"][1]["y"])}, fi.loc["SEN"].to_dict(), FU)
for y, v in [(2003, 52.5), (2023, 4790.0), (2024, 3318.7), (2025, 36.6)]:
    R.num("s6.md 6.1 / s6-inflows-usd", f"SEN inflows {y} USD m", v, fi.loc["SEN", y], FU)
R.num("s6.md 6.1", "Fall 2023->2024 %", 31, (1 - fi.loc["SEN", 2024] / fi.loc["SEN", 2023]) * 100, FU, dec=0)
bx = W("BX.KLT.DINV.CD.WD")
R.num("s6-inflows-usd note", "WDI BoP 2025 USD m (= UNCTAD 36.6)", 36.6, bx.loc["SEN", 2025] / 1e6, fp("BX.KLT.DINV.CD.WD"))
d0311 = {y: abs(fi.loc["SEN", y] - bx.loc["SEN", y] / 1e6) for y in range(2003, 2012)}
R.add("s6-inflows-gdp note / s6.md", "UNCTAD vs WDI BoP differ 2003-2011, max in 2005 = 123.4 m", "2005, 123.4", f"{max(d0311, key=d0311.get)}, {round(max(d0311.values()), 1)}", FU + " + WDI", "match" if max(d0311, key=d0311.get) == 2005 and round(max(d0311.values()), 1) == 123.4 else "MISMATCH")
rel = max(abs(fi.loc["SEN", y] - bx.loc["SEN", y] / 1e6) / abs(bx.loc["SEN", y] / 1e6) * 100 for y in range(2012, 2026))
R.add("s6-inflows-gdp note", "UNCTAD and WDI agree within 0.1% in 2012-2025", "< 0.1%", f"max {rel:.4f}%", FU + " + WDI", "match" if rel < 0.1 else "MISMATCH")
yrs_gap = [y for y in range(2003, 2026) if pd.notna(fi_p.loc["SEN"].get(y, np.nan)) and abs(fi_p.loc["SEN", y] - pg(fi, "SEN", y)) >= 0.05]
R.add("s6-inflows-gdp note / s6.md", "UNCTAD published % GDP differs >= 0.05 in 2019-2024", "2019-2024", ",".join(map(str, yrs_gap)), FU, "match" if yrs_gap == list(range(2019, 2025)) else "MISMATCH")
R.num("s6-inflows-gdp note / s6.md", "UNCTAD published % GDP 2023", 13.7, fi_p.loc["SEN", 2023], FU)
yrs_gap_s = [y for y in range(2003, 2026) if pd.notna(si_p.loc["SEN"].get(y, np.nan)) and abs(si_p.loc["SEN", y] - pg(si, "SEN", y)) >= 0.05]
R.add("s6-inward-stock-gdp note", "UNCTAD published stock % GDP differs >= 0.05 in 2019-2025", "2019-2025", ",".join(map(str, yrs_gap_s)), FU, "match" if yrs_gap_s == list(range(2019, 2026)) else "MISMATCH")
yrs_gap_o = [y for y in range(2003, 2026) if pd.notna(so_p.loc["SEN"].get(y, np.nan)) and abs(so_p.loc["SEN", y] - pg(so, "SEN", y)) >= 0.05]
R.add("s6-outward-stock-gdp note", "UNCTAD published outward stock % GDP differs >= 0.05 in 2019-2025", "2019-2025", ",".join(map(str, yrs_gap_o)), FU, "match" if yrs_gap_o == list(range(2019, 2026)) else "MISMATCH")
yrs_gap_f = [y for y in range(2003, 2026) if pd.notna(fo_p.loc["SEN"].get(y, np.nan)) and abs(fo_p.loc["SEN", y] - pg(fo, "SEN", y)) >= 0.05]
R.add("s6-outflows-gdp note", "UNCTAD published outflows % GDP within 0.05 every year", "none >= 0.05", ",".join(map(str, yrs_gap_f)) or "none", FU, "match" if not yrs_gap_f else "MISMATCH")
R.num("s6.md 6.2", "Inward stock 2024 % GDP", 64.1, pg(si, "SEN", 2024), FU); R.num("s6.md 6.2", "Inward stock 2015 % GDP", 19.3, pg(si, "SEN", 2015), FU)
R.num("s6.md 6.2", "SSA inward stock 2024 % GDP", 37.9, ssa_pg(si, 2024)[0], FU)
R.num("s6.md data note", "UNCTAD inward stock 2022 USD m", 13184.3, si.loc["SEN", 2022], FU)
R.num("s6.md 6.6", "Outward stock 2024 USD m", 1110.9, so.loc["SEN", 2024], FU); R.num("s6.md 6.7", "Outward stock 2024 % GDP", 3.5, pg(so, "SEN", 2024), FU)
R.num("s6-outward-stock-gdp note", "UNCTAD outward stock 2022 USD m", 990.9, so.loc["SEN", 2022], FU)
R.num("s6.md 6.7", "Outflows avg 2015-2024 % GDP", 0.36, np.mean([pg(fo, "SEN", y) for y in range(2015, 2025)]), FU)
R.num("s6.md 6.7", "SSA outflows avg 2015-2024 % GDP", 0.32, np.mean([ssa_pg(fo, y)[0] for y in range(2015, 2025)]), FU)
R.num("s6.md 6.7", "Outflows 2024 USD m", 81.0, fo.loc["SEN", 2024], FU)
R.num("s6.md 6.7", "Outflows 2024 / inflows 2024 %", 2.4, fo.loc["SEN", 2024] / fi.loc["SEN", 2024] * 100, FU)

# ---------------------------------------------------------------- rank table
c = chart("s6-rank-table")
specs = {"FDI inflows, % of GDP": (year_vals(fi, 2024), 2024), "FDI inflows, % of GDP (peak year)": (year_vals(fi, 2023), 2023),
         "FDI inflows, % of GDP (2025 preliminary)": (year_vals(fi, 2025), 2025), "FDI inflows, % of GDP, average without the preliminary year": (avg_vals(fi, 2015, 2024), 2024),
         "FDI inflows, % of GDP, average including preliminary 2025": (avg_vals(fi, 2016, 2025), 2025), "Inward FDI stock, % of GDP": (year_vals(si, 2024), 2024),
         "Outward FDI stock, % of GDP": (year_vals(so, 2024), 2024), "FDI outflows, % of GDP, average": (avg_vals(fo, 2015, 2024), 2024)}
for row in c["data"]["rows"]:
    T = f"s6-rank-table {row[0]}"
    if row[0] in specs:
        vals, py = specs[row[0]]
        R.num(T, "SEN value", num(row[2]), vals["SEN"], FU)
        a, b, cc, d = ranks4(vals, py)
        R.rank(T, "world, our rule", *rk(row[3]), *a, FU); R.rank(T, "SSA, our rule", *rk(row[4]), *b, FU)
        R.rank(T, "world, all", *rk(row[5]), *cc, FU); R.rank(T, "SSA, all", *rk(row[6]), *d, FU)
# outflows 2024 alone
a, b, cc, d = ranks4(year_vals(fo, 2024), 2024)
R.rank("s6-outflows-gdp note / s6.md", "Outflows 2024 world, our rule", 81, 131, *a, FU); R.rank("s6-outflows-gdp note / s6.md", "Outflows 2024 SSA, our rule", 17, 35, *b, FU)
for cid, key in [("s6-inflows-gdp", "FDI inflows, % of GDP"), ("s6-inward-stock-gdp", "Inward FDI stock, % of GDP"), ("s6-outward-stock-gdp", "Outward FDI stock, % of GDP"), ("s6-outflows-gdp", "FDI outflows, % of GDP, average")]:
    rf = chart(cid)["rank"]; vals, py = specs[key]; a, b, _, _ = ranks4(vals, py)
    R.rank(f"{cid} rank field", "world", rf["global"], rf["global_n"], *a, FU); R.rank(f"{cid} rank field", "SSA", rf["regional"], rf["regional_n"], *b, FU)
v24 = year_vals(fi, 2024); allv, rule = universe(v24, 2024)
popout = [k for k in allv if not (k in pop.index and pd.notna(pop.loc[k].get(2024, np.nan)) and pop.loc[k, 2024] >= 1e6)]
hubout = [k for k in allv if k in HUBS and k not in popout]
R.num("s6-rank-table note / s6.md", "2024 economies with data", 192, len(allv), FU)
R.num("s6-rank-table note / s6.md", "removed for population", 41, len(popout), FU)
R.num("s6-rank-table note / s6.md", "removed as named hubs (not under the population cut)", 7, len(hubout), FU, note=",".join(sorted(hubout)))
above = [k for k, v in allv.items() if v > allv["SEN"] and k not in rule]
R.num("s6-rank-exclusions takeaway / s6.md", "Economies above SEN removed by the rule (2024)", 12, len(above), FU, note=",".join(sorted(above)))
R.add("s6-rank-exclusions takeaway", "Removed above SEN include CYM, GUY, HKG, LUX", "CYM, GUY, HKG, LUX", ",".join(k for k in ["CYM", "GUY", "HKG", "LUX"] if k in above), FU, "match" if all(k in above for k in ["CYM", "GUY", "HKG", "LUX"]) else "MISMATCH")
R.num("s6-rank-exclusions note", "Named centres also under the population cut (any data)", 15, sum(1 for k in HUBS if k in pop.index and pd.notna(pop.loc[k].get(2024, np.nan)) and pop.loc[k, 2024] < 1e6), fp("SP.POP.TOTL"),
      note="WB economies among the 24 with 2024 population < 1m; AIA and MSR are not WB economies and have no WDI population")
R.add("s6-rank-exclusions", "Table lists 24 named centres + GBR kept", "24 left out, GBR kept", f"{sum(1 for r_ in chart('s6-rank-exclusions')['data']['rows'] if r_[2] == 'left out' and r_[1])} left out, GBR {'kept' if any(r_[1] == 'GBR' and r_[2] == 'kept in' for r_ in chart('s6-rank-exclusions')['data']['rows']) else '?'}", "chart", "match" if sum(1 for r_ in chart('s6-rank-exclusions')['data']['rows'] if r_[2] == 'left out' and r_[1]) == 24 else "MISMATCH")

# ---------------------------------------------------------------- instruments (IMF BOP + BCEAO 2024 annex)
FB = "data/raw/imf/imf_bop_di_flows.csv"
bop = pd.read_csv(os.path.join(ROOT, FB))
b = bop[(bop.COUNTRY == "SEN") & (bop.BOP_ACCOUNTING_ENTRY == "L_NIL_T")].pivot_table(index="TIME_PERIOD", columns="INDICATOR", values="OBS_VALUE") / 1e6
F24 = {"eq": 259953.7, "re": 57713.7, "debt": 1694593.4, "tot": 2012260.8}; F23tot = 2905467.1
FBC = "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57)"
ann = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"Instruments de dette 4 712,6 2 562 067,4 -2 557 354,8 5 106,2 1 694 593,4")
ann2 = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"autres que le réinvestissement 36 146,2 244 727,8 -208 581,7 41 746,1 259 953,7")
ann3 = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"Réinvestissement des bénéfices 2 048,9 98 671,9 -96 623,0 2 291,8 57 713,7")
R.add("s6 BCEAO 2024 annex", "Rows used: debt 1,694,593.4; equity 259,953.7; reinvested 57,713.7 (million CFA, 2024)", "found", f"{bool(ann)}, {bool(ann2)}, {bool(ann3)}", FBC, "match" if ann and ann2 and ann3 else "MISMATCH")
R.num("s6 BCEAO 2024 annex", "equity + reinvested + debt = total 2,012,260.8", 2012260.8, F24["eq"] + F24["re"] + F24["debt"], FBC, tol=0.11)
r24 = fx.loc["SEN", 2024]
R.num("s6-inflows-by-instrument note", "WDI rate 2024 CFA per USD", 606.35, r24, fp("PA.NUS.FCRF"))
c = chart("s6-inflows-by-instrument")
for s in c["data"]["series"]:
    key = {"New equity": ("D_F5A", "eq"), "Reinvested earnings": ("D_F5B", "re"), "Intercompany debt": ("D_FL", "debt")}[s["name"]]
    der = {y: (F24[key[1]] / r24 if y == 2024 else b.loc[y, key[0]]) for y in s["x"]}
    R.ser("s6-inflows-by-instrument", s["name"], dict(zip(s["x"], s["y"])), der, FB + " + " + FBC)
R.num("s6-inflows-by-instrument note", "BCEAO 2023 total converted", 4790.0, F23tot / fx.loc["SEN", 2023], FBC)
R.num("s6-inflows-by-instrument note", "IMF 2023 total", 4790.0, b.loc[2023, "D_F"], FB)
R.num("s6.md 6.1 / takeaway", "Debt share of inflows 2003-2014 (sum/sum)", 3.8, b.loc[2003:2014, "D_FL"].sum() / b.loc[2003:2014, "D_F"].sum() * 100, FB)
sh = {y: b.loc[y, "D_FL"] / b.loc[y, "D_F"] * 100 for y in range(2019, 2024)}
sh[2024] = F24["debt"] / F24["tot"] * 100
R.add("s6.md 6.1 / home", "Debt more than half of inflows every year 2019-2024", "all > 50", ", ".join(f"{y}:{v:.1f}" for y, v in sh.items()), FB, "match" if all(v > 50 for v in sh.values()) else "MISMATCH")
R.num("s6.md 6.1 / home", "Debt share 2023", 88.2, sh[2023], FB); R.num("s6.md 6.1", "Debt share 2024", 84.2, sh[2024], FBC)
R.num("s6.md 6.1", "Debt 2019-2023 bn USD", 11.1, b.loc[2019:2023, "D_FL"].sum() / 1000, FB)
R.num("s6.md 6.1", "New equity 2019-2023 bn USD", 1.6, b.loc[2019:2023, "D_F5A"].sum() / 1000, FB)
R.num("s6-flows-by-sector note", "Debt inflows 2024 USD m at WDI rate", 2794.8, F24["debt"] / r24, FBC)
# ---------------------------------------------------------------- debt share of stock
FI = "data/raw/imf/imf_iip_di_positions.csv"
iip = pd.read_csv(os.path.join(ROOT, FI))
L_ = iip[iip.BOP_ACCOUNTING_ENTRY == "L_P"].pivot_table(index=["COUNTRY", "TIME_PERIOD"], columns="INDICATOR", values="OBS_VALUE")
L_["sh"] = L_.D_FL / (L_.D_F5 + L_.D_FL) * 100
dip = pd.read_csv(os.path.join(ROOT, "data/raw/imf/imf_dip_SEN_all_indicators.csv"), low_memory=False)
def dipv(ind, y, cc="G001", dv="O"):
    q = dip[(dip.INDICATOR == ind) & (dip.TIME_PERIOD == y) & (dip.COUNTERPART_COUNTRY == cc) & (dip.DV_TYPE == dv)]
    return float(q.OBS_VALUE.iloc[0]) if len(q) and pd.notna(q.OBS_VALUE.iloc[0]) else None
def dip_share(y):
    e = dipv("INWD_D_NETLA_F51_ALL", y); d = dipv("INWD_D_NETLA_FL_ALL", y)
    return d / (e + d) * 100
POS = {2023: (2870384.1, 7253516.4, 10331208.4), 2024: (3188051.5, 8948109.8, 12343469.2)}
pos_ok = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"Instruments de dette 107 833,4 0,0 112 939,6 5 106,2 7 253 516,4 0,0 8 948 109,8 1 694 593,4")
pos_ok2 = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"fonds de placement 505 878,0 0,0 549 915,9 44 037,9 2 870 384,1 0,0 3 188 051,5 317 667,4")
R.add("s6 BCEAO 2024 annex (positions, PDF p.64)", "Rows used: debt 7,253,516.4 / 8,948,109.8; equity 2,870,384.1 / 3,188,051.5", "found", f"{bool(pos_ok)}, {bool(pos_ok2)}", "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "match" if pos_ok and pos_ok2 else "MISMATCH")
c = chart("s6-debt-share-stock")
for s in c["data"]["series"]:
    iso = s["iso3"]; der = {}
    for y in s["x"]:
        if iso == "SEN" and y in POS:
            der[y] = POS[y][1] / (POS[y][0] + POS[y][1]) * 100
        elif iso == "SEN" and y == 2022:
            der[y] = dip_share(2022)
        else:
            der[y] = L_.loc[(iso, y), "sh"] if (iso, y) in L_.index else None
    R.ser("s6-debt-share-stock", s["name"], dict(zip(s["x"], s["y"])), der, FI + " + DIP + BCEAO annex")
R.num("s6.md 6.5", "SEN 2015 debt share", 11.6, L_.loc[("SEN", 2015), "sh"], FI)
R.num("s6.md 6.5 / home", "SEN 2024 debt share", 73.7, POS[2024][1] / (POS[2024][0] + POS[2024][1]) * 100, "BCEAO annex")
for iso, y, v in [("CIV", 2024, 43.8), ("GHA", 2025, 20.6), ("MLI", 2023, 42.3)]:
    R.num("s6.md 6.5", f"{iso} {y} debt share", v, L_.loc[(iso, y), "sh"], FI)
    R.num("s6.md 6.5", f"{iso} latest year", y, int(max(t for (cc, t) in L_.index if cc == iso and pd.notna(L_.loc[(cc, t), "sh"]))), FI)
R.num("s6-debt-share-stock note", "2021 DIP share", 55.7, dip_share(2021), "DIP"); R.num("s6-debt-share-stock note", "2021 IIP share", 55.7, L_.loc[("SEN", 2021), "sh"], FI)
R.num("s6-debt-share-stock note / s6.md", "BCEAO position total minus equity+debt (bn CFA, max of 2023/2024)", 207.3, max(POS[y][2] - POS[y][0] - POS[y][1] for y in POS) / 1000, "BCEAO annex")

# ---------------------------------------------------------------- stock by source (DIP)
FD = "data/raw/imf/imf_dip_SEN_all_indicators.csv"
def view(ind, y, dv):
    q = dip[(dip.INDICATOR == ind) & (dip.TIME_PERIOD == y) & (dip.DV_TYPE == dv)]
    return q.set_index("COUNTERPART_COUNTRY")
o22 = view("INWD_D_NETLA_FALL_ALL", 2022, "O"); d24 = view("INWD_D_NETLA_FALL_ALL", 2024, "SCC"); d22 = view("INWD_D_NETLA_FALL_ALL", 2022, "SCC")
tot22 = o22.loc["G001", "OBS_VALUE"] / 1e6; tot24 = d24.loc["G001", "OBS_VALUE"] / 1e6
R.num("s6.md 6.2", "Official 2022 total USD m", 12074.4, tot22, FD)
for iso, v in [("GBR", 19.9), ("AUS", 17.2), ("FRA", 15.1), ("NLD", 9.7), ("TX983", 17.4)]:
    R.num("s6.md 6.2 / s6-stock-by-source takeaway", f"{iso} share of 2022 official", v, o22.loc[iso, "OBS_VALUE"] / 1e6 / tot22 * 100, FD)
for iso, v in [("FRA", 55.2), ("MUS", 19.5)]:
    R.num("s6.md 6.2", f"{iso} share of 2024 derived", v, d24.loc[iso, "OBS_VALUE"] / 1e6 / tot24 * 100, FD)
R.num("s6.md 6.2", "AUS 2024 derived USD m", 0.6, d24.loc["AUS", "OBS_VALUE"] / 1e6, FD)
R.add("s6.md 6.2", "GBR 2024 derived confidential", "confidential", str(d24.loc["GBR", "STATUS"]), FD, "match" if d24.loc["GBR", "STATUS"] == "C" else "MISMATCH")
conf24 = sorted(d24[d24.STATUS == "C"].index)
R.add("s6-stock-by-source note", "Confidential investors 2024: AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE", "8 listed", ",".join(conf24), FD, "match" if conf24 == ["AUT", "BEL", "CHE", "EST", "GBR", "HKG", "JPN", "SWE"] else "MISMATCH")
hub = sum(o22.loc[k, "OBS_VALUE"] for k in ["NLD", "LUX", "HKG", "SGP", "MUS"] if k in o22.index and pd.notna(o22.loc[k, "OBS_VALUE"])) / 1e6
R.num("s6.md 6.2", "UNCTAD-named hubs share of 2022 official", 15.6, hub / tot22 * 100, FD)
c = chart("s6-stock-by-source")
for s in c["data"]["series"]:
    vw = o22 if "own report" in s["name"] else d24
    NM2 = {"United Kingdom": "GBR", "Australia": "AUS", "France": "FRA", "Netherlands": "NLD", "Mauritius": "MUS", "China": "CHN", "Indonesia": "IDN", "United States": "USA", "Morocco": "MAR", "Spain": "ESP", "Portugal": "PRT", "Nigeria": "NGA", "Algeria": "DZA", "Côte d'Ivoire": "CIV", "India": "IND", "Türkiye": "TUR", "Canada": "CAN",
           "Not specified, incl. confidential": "TX983"}
    der = {}
    for x_, y_ in zip(s["x"], s["y"]):
        iso = NM2.get(re.sub(r" \(.*\)$", "", x_))
        der[x_] = (vw.loc[iso, "OBS_VALUE"] / 1e6 if iso in vw.index and pd.notna(vw.loc[iso, "OBS_VALUE"]) else None) if iso else None
    R.ser("s6-stock-by-source", s["name"], {k: v for k, v in zip(s["x"], s["y"])}, der, FD, note="labels: " + "; ".join(s["x"]))
c = chart("s6-stock-source-mirror")
MM = {"United Kingdom": "GBR", "Australia": "AUS", "France": "FRA", "Netherlands (UNCTAD-named hub)": "NLD", "Mauritius (UNCTAD-named hub)": "MUS", "China": "CHN", "Indonesia": "IDN", "United States": "USA",
      "Côte d'Ivoire": "CIV", "Nigeria": "NGA", "Spain": "ESP", "Canada": "CAN", "Morocco": "MAR", "Total, all economies": "G001"}
for r_ in c["data"]["rows"]:
    iso = MM[r_[0]]; T = f"s6-stock-source-mirror {iso}"
    ov = o22.loc[iso, "OBS_VALUE"] / 1e6 if iso in o22.index and pd.notna(o22.loc[iso, "OBS_VALUE"]) and o22.loc[iso, "OBS_VALUE"] != 0 else None
    if r_[1] == "not listed":
        R.add(T, "Senegal's report", "not listed", str(ov), FD, "match" if ov is None else "MISMATCH")
    else:
        R.num(T, "Senegal's report", num(r_[1]), ov, FD)
    if r_[2] == "confidential":
        R.add(T, "partner's report", "confidential", str(d22.loc[iso, "STATUS"] if iso in d22.index else None), FD, "match" if iso in d22.index and d22.loc[iso, "STATUS"] == "C" else "MISMATCH")
    else:
        pv = d22.loc[iso, "OBS_VALUE"] / 1e6 if iso in d22.index else None
        R.num(T, "partner's report", num(r_[2]), pv, FD)
        if r_[3]:
            R.num(T, "ratio", float(r_[3].split()[0]), (ov or 0) / pv if pv else None, FD)
c = chart("s6-stock-source-trend")
otr = dip[(dip.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (dip.DV_TYPE == "O")].pivot_table(index="COUNTERPART_COUNTRY", columns="TIME_PERIOD", values="OBS_VALUE") / 1e6
for s in c["data"]["series"]:
    iso = s.get("iso3") or "TX983"
    der = {y: (otr.loc[iso, y] if iso in otr.index and y in otr.columns and pd.notna(otr.loc[iso, y]) else None) for y in s["x"]}
    R.ser("s6-stock-source-trend", s["name"], dict(zip(s["x"], s["y"])), der, FD)
R.num("s6.md 6.2", "France 2011", 546, otr.loc["FRA", 2011], FD, dec=0); R.num("s6.md 6.2", "France 2022", 1818, otr.loc["FRA", 2022], FD, dec=0)
R.num("s6.md 6.2", "France share 2011", 44.5, otr.loc["FRA", 2011] / otr.loc["G001", 2011] * 100, FD); R.num("s6-stock-source-trend note", "Total 2011", 1227.4, otr.loc["G001", 2011], FD)
for iso, y, v in [("GBR", 2019, 769), ("GBR", 2022, 2405), ("AUS", 2019, 60), ("AUS", 2022, 2075), ("NLD", 2022, 1171), ("MUS", 2022, 541)]:
    R.num("s6.md 6.2", f"{iso} {y}", v, otr.loc[iso, y], FD, dec=0)
R.add("s6.md 6.2", "NLD and MUS not listed separately in 2019", "not listed", f"NLD {otr.loc['NLD'].get(2019)}, MUS {otr.loc['MUS'].get(2019)}", FD, "match" if pd.isna(otr.loc["NLD"].get(2019, np.nan)) and pd.isna(otr.loc["MUS"].get(2019, np.nan)) else "MISMATCH")
yrs_o = sorted(int(y) for y in otr.columns)
R.add("s6.md data note", "Official reports cover 2011-2012, 2014, 2016-2022", "2011,2012,2014,2016-2022", ",".join(map(str, yrs_o)), FD, "match" if yrs_o == [2011, 2012, 2014, 2016, 2017, 2018, 2019, 2020, 2021, 2022] else "MISMATCH")
R.add("s6.md data note", "Zeros: AUS 2011-2012, NLD 2012", "0", f"AUS {otr.loc['AUS', 2011]}, {otr.loc['AUS', 2012]}; NLD {otr.loc['NLD', 2012]}", FD, "match" if otr.loc["AUS", 2011] == 0 and otr.loc["AUS", 2012] == 0 and otr.loc["NLD", 2012] == 0 else "MISMATCH")
R.num("s6.md 6.2", "Partners' total 2022 USD m", 4540.2, d22.loc["G001", "OBS_VALUE"] / 1e6, FD)
# outward destinations
oo22 = view("OTWD_D_NETAL_FALL_ALL", 2022, "O"); od24 = view("OTWD_D_NETAL_FALL_ALL", 2024, "SCC")
R.num("s6.md 6.6", "Senegal outward 2022 total USD m", 925.5, oo22.loc["G001", "OBS_VALUE"] / 1e6, FD)
R.num("s6.md 6.6", "Partners' outward 2024 total USD m", 1157.9, od24.loc["G001", "OBS_VALUE"] / 1e6, FD)
WA = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}; EC = WA | {"CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"}
iso_rows = oo22[[len(k) == 3 and k.isalpha() for k in oo22.index]]
ssa_sh = iso_rows[iso_rows.index.isin(SSA)].OBS_VALUE.sum() / oo22.loc["G001", "OBS_VALUE"] * 100
eco_sh = iso_rows[iso_rows.index.isin(EC)].OBS_VALUE.sum() / oo22.loc["G001", "OBS_VALUE"] * 100
R.num("s6.md 6.6", "Outward 2022 share in SSA", 80, ssa_sh, FD, dec=0); R.num("s6.md 6.6", "Outward 2022 share in WAEMU/ECOWAS", 61, eco_sh, FD, dec=0)
top3o = list(iso_rows.OBS_VALUE.sort_values(ascending=False).index[:3])
R.add("s6.md 6.6", "Senegal's own 2022 report led by BFA, SYC, CPV", "BFA, SYC, CPV", ",".join(top3o), FD, "match" if top3o == ["BFA", "SYC", "CPV"] else "MISMATCH")
pr = od24[[len(k) == 3 and k.isalpha() for k in od24.index]]
top3p = list(pr.OBS_VALUE.sort_values(ascending=False).index[:3])
R.add("s6.md 6.6", "Partners' 2024 led by FRA, MLI, GIN", "FRA, MLI, GIN", ",".join(top3p), FD, "match" if top3p == ["FRA", "MLI", "GIN"] else "MISMATCH")
top8p = list(pr.OBS_VALUE.sort_values(ascending=False).index[:8])
listed = set(k for k in iso_rows.index if pd.notna(iso_rows.loc[k, "OBS_VALUE"]) and iso_rows.loc[k, "OBS_VALUE"] != 0)
miss8 = [k for k in top8p if k not in listed]
R.add("s6-outward-destinations note", "Of top 8 partner-reported, not in Senegal's report: FRA, NER, PRT, ZMB, MUS", "FRA,NER,PRT,ZMB,MUS", ",".join(miss8), FD, "match" if sorted(miss8) == sorted(["FRA", "NER", "PRT", "ZMB", "MUS"]) else "MISMATCH")
confo = sorted(od24[od24.STATUS == "C"].index)
R.add("s6-outward-destinations note", "Confidential destinations 2024 (13)", "ARG,AUS,BEL,CHE,CZE,HKG,HUN,LTU,ROU,SGP,SWE,UGA,USA", ",".join(confo), FD, "match" if confo == ["ARG", "AUS", "BEL", "CHE", "CZE", "HKG", "HUN", "LTU", "ROU", "SGP", "SWE", "UGA", "USA"] else "MISMATCH")
c = chart("s6-outward-destinations")
for s in c["data"]["series"]:
    vw = oo22 if "own report" in s["name"] else od24
    R.add("s6-outward-destinations", s["name"] + " labels", "; ".join(s["x"]), "", FD, "info")
    vals = list(vw[[k != "G001" for k in vw.index]].OBS_VALUE.dropna().sort_values(ascending=False) / 1e6)  # includes TX983 (not specified)
    ok = all(any(abs(v - y_) < 0.051 for v in vals) for y_ in s["y"] if y_ is not None)
    R.add("s6-outward-destinations", s["name"] + " values", f"series n={len(s['y'])}", "each value found in the DIP view" if ok else "not all found", FD, "match" if ok else "MISMATCH", points=len(s["y"]))

# ---------------------------------------------------------------- WIR greenfield and M&A
name2iso = {}
for code, lab in zip(u.Economy, u["Economy Label"]):
    if code in M49_FDI and M49_FDI[code]:
        name2iso[re.sub(r"\s+", " ", str(lab)).strip().lower()] = M49_FDI[code]
for k_, v_ in {"netherlands": "NLD", "united states": "USA", "congo, democratic republic of": "COD", "são tomé and principe": "STP", "côte d'ivoire": "CIV", "côte d’ivoire": "CIV",
               "hong kong, china": "HKG", "macao, china": "MAC", "taiwan province of china": "TWN", "democratic people’s republic of korea": "PRK", "lao people's democratic republic": "LAO",
               "iran, islamic republic of": "IRN", "türkiye": "TUR", "bolivia, plurinational state of": "BOL", "venezuela, bolivarian republic of": "VEN", "bahamas (the)": "BHS",
               "micronesia, federated states of": "FSM", "andorra": "AND", "liechtenstein": "LIE", "monaco": "MCO", "greenland": "GRL"}.items():
    name2iso[k_] = v_
def wir(t, first_year=None):
    x = read_xlsx_any(f"data/raw/unctad_wir/{t}")["Sheet1"]
    hdr = None
    for i in range(10):
        if str(x.iloc[i, 0]).strip().lower().startswith("region/economy"):
            hdr = i; break
    yrs = [int(float(v)) if v is not None and str(v).replace(".0", "").isdigit() else None for v in x.iloc[hdr]]
    out = {}
    for i in range(hdr + 1, len(x)):
        nm = x.iloc[i, 0]
        if nm is None:
            continue
        key = re.sub(r"\s+", " ", str(nm)).strip()
        row = {}
        for j, y in enumerate(yrs):
            if y is not None:
                v = x.iloc[i, j]
                row[y] = float(v) if isinstance(v, float) else (None if v in (None, "", "-", "..") else (float(str(v).replace(",", "")) if re.match(r"^-?[0-9.,]+$", str(v)) else None))
        out[key] = row
    return out
gv = wir("wir26_tab14.xlsx"); gn = wir("wir26_tab17.xlsx"); mv = wir("wir26_tab05.xlsx"); mn = wir("wir26_tab07.xlsx")
FWIR = "data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx"
def ssum(tab, name, a=2016, b=2025):
    return sum((tab[name].get(y) or 0) for y in range(a, b + 1))
c = chart("s6-greenfield-ma-peers")
for r_ in c["data"]["rows"]:
    nm = r_[0]; T = f"s6-greenfield-ma-peers {nm[:20]}"
    if nm.startswith("Sub-Saharan"):
        isos = {v: k for k, v in name2iso.items()}
        keys = [k for k in gv if name2iso.get(k.lower()) in SSA]
        R.num(T, "SSA economies found in tab14", 48, len(keys), FWIR)
        R.num(T, "greenfield projects", num(r_[1]), sum(ssum(gn, k) for k in keys if k in gn), FWIR, dec=0)
        R.num(T, "greenfield value", num(r_[2]), sum(ssum(gv, k) for k in keys), FWIR, dec=0)
        R.num(T, "net M&A deals", num(r_[4]), sum(ssum(mn, k) for k in keys if k in mn), FWIR, dec=0)
        R.num(T, "net M&A value", num(r_[5]), sum(ssum(mv, k) for k in keys if k in mv), FWIR, dec=0)
        R.num(T, "projects per deal", num(r_[6]), sum(ssum(gn, k) for k in keys if k in gn) / sum(ssum(mn, k) for k in keys if k in mn), FWIR)
        continue
    iso = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}[nm]
    R.num(T, "greenfield projects", num(r_[1]), ssum(gn, nm), FWIR, dec=0); R.num(T, "greenfield value", num(r_[2]), ssum(gv, nm), FWIR, dec=0)
    R.num(T, "greenfield % GDP", num(r_[3]), ssum(gv, nm) * 1e6 / sum(gdp.loc[iso, y] for y in range(2016, 2026)) * 100, FWIR + " + WDI GDP")
    R.num(T, "net M&A deals", num(r_[4]), ssum(mn, nm), FWIR, dec=0); R.num(T, "net M&A value", num(r_[5]), ssum(mv, nm), FWIR, dec=0)
    R.num(T, "projects per deal", num(r_[6]), ssum(gn, nm) / ssum(mn, nm), FWIR)
gshare = {}
for k in gv:
    iso = name2iso.get(k.lower())
    if iso in ECON and all(pd.notna(gdp.loc[iso].get(y, np.nan)) for y in range(2016, 2026)) if iso in gdp.index else False:
        gshare[iso] = ssum(gv, k) * 1e6 / sum(gdp.loc[iso, y] for y in range(2016, 2026)) * 100
unm = [k for k in gv if name2iso.get(k.lower()) is None]
R.add("s6 WIR", "WIR tab14 rows without an UNCTADstat-name match (aggregates and others)", "", str(len(unm)), FWIR, "info", "; ".join(unm[:60]))
a, b_, cc, d = ranks4(gshare, 2025)
rr_ = [r_ for r_ in chart("s6-rank-table")["data"]["rows"] if r_[0].startswith("Announced greenfield")][0]
R.num("s6-rank-table greenfield", "SEN value", num(rr_[2]), gshare["SEN"], FWIR)
R.rank("s6-rank-table greenfield", "world, our rule", *rk(rr_[3]), *a, FWIR); R.rank("s6-rank-table greenfield", "SSA, our rule", *rk(rr_[4]), *b_, FWIR)
R.rank("s6-rank-table greenfield", "world, all", *rk(rr_[5]), *cc, FWIR); R.rank("s6-rank-table greenfield", "SSA, all", *rk(rr_[6]), *d, FWIR)
c = chart("s6-greenfield-ma")
R.ser("s6-greenfield-ma", "greenfield value", dict(zip(c["data"]["series"][0]["x"], c["data"]["series"][0]["y"])), {y: gv["Senegal"].get(y) for y in range(2003, 2026)}, FWIR)
R.ser("s6-greenfield-ma", "net M&A value", dict(zip(c["data"]["series"][1]["x"], c["data"]["series"][1]["y"])), {y: mv["Senegal"].get(y) for y in range(2003, 2026)}, FWIR)
R.add("s6.md 6.4", "Largest greenfield year 2019 (2,112 m)", "2019, 2112", f"{max(range(2003, 2026), key=lambda y: gv['Senegal'].get(y) or 0)}, {max(gv['Senegal'].get(y) or 0 for y in range(2003, 2026)):.0f}", FWIR,
      "match" if max(range(2003, 2026), key=lambda y: gv["Senegal"].get(y) or 0) == 2019 else "MISMATCH")
pos = [y for y in range(2003, 2026) if (mv["Senegal"].get(y) or 0) > 0]; neg = [y for y in range(2003, 2026) if (mv["Senegal"].get(y) or 0) < 0]
R.add("s6-greenfield-ma note / s6.md", "Net M&A positive in 5 of 23 years (2007, 2013, 2020, 2021, 2024); negative 2010, 2016", "5: 2007,2013,2020,2021,2024; neg 2010,2016", f"{len(pos)}: {pos}; neg {neg}", FWIR,
      "match" if pos == [2007, 2013, 2020, 2021, 2024] and neg == [2010, 2016] else "MISMATCH")
novalue = [y for y in range(2003, 2026) if (mn["Senegal"].get(y) or 0) != 0 and (mv["Senegal"].get(y) or 0) == 0]
R.add("s6-greenfield-ma note", "Deals counted but no value: 2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025", "8 years", ",".join(map(str, novalue)), FWIR, "match" if novalue == [2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025] else "MISMATCH")
R.num("s6.md 6.4 / home", "Greenfield value 2016-2025 bn", 9.5, ssum(gv, "Senegal") / 1000, FWIR); R.num("s6.md 6.4", "Net M&A value 2016-2025 bn", 0.6, ssum(mv, "Senegal") / 1000, FWIR)
og = wir("wir26_tab13.xlsx"); ogn = wir("wir26_tab16.xlsx"); om = wir("wir26_tab06.xlsx"); omn = wir("wir26_tab08.xlsx")
R.num("s6.md 6.6", "Outward greenfield projects 2016-2025", 12, ssum(ogn, "Senegal"), "data/raw/unctad_wir/wir26_tab16.xlsx", dec=0)
R.num("s6.md 6.6", "Outward greenfield value 2016-2025 USD m", 75.0, ssum(og, "Senegal"), "data/raw/unctad_wir/wir26_tab13.xlsx")
R.num("s6.md 6.6", "Outward net M&A deals 2016-2025", 4, ssum(omn, "Senegal"), "data/raw/unctad_wir/wir26_tab08.xlsx", dec=0)
R.num("s6.md 6.6", "Outward net M&A value 2016-2025 USD m", 43.3, ssum(om, "Senegal"), "data/raw/unctad_wir/wir26_tab06.xlsx")

# ---------------------------------------------------------------- BCEAO sectors (2024 report text + chart 22 read visually) and motives
SEC = {"Hydrocarbons": 406.3, "Telecommunications services": 354.8, "Mining": 298.1, "Industry": 222.1, "Construction": 159.5, "Energy": 125.7, "Fishing": 94.4, "Services": 33.7}
txt_ok = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"hydrocarbures \(406,3 milliards\), des services de télécommunications \(354,8")
txt_ok2 = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"mines \(298,1 milliards\), de l'industrie \(222,1 milliards\), de la .{0,60}construction \(159,5 milliards\) et de l'énergie \(125,7 milliards\)")
txt_ok3 = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"1\.694,6 milliards en 2024")
R.add("s6-flows-by-sector (BCEAO text, PDF p.44)", "Six sector values and the 1,694.6 total in the saved text", "found", f"{bool(txt_ok)}, {bool(txt_ok2)}, {bool(txt_ok3)}", "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "match" if txt_ok and txt_ok2 and txt_ok3 else "MISMATCH")
R.add("s6-flows-by-sector (BCEAO chart 22, PDF p.45)", "Fishing 94.4 and services 33.7 (chart picture, read by the checker from a render: Pêche 94,4, Services 33,7)", "94.4 / 33.7", "94.4 / 33.7 (visual read of scratch/r3_out/r3_bceao2024_p45.png)",
      "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "match", "Also: the eight values sum to 1,694.6")
R.num("s6-flows-by-sector note", "Eight sectors sum (bn CFA)", 1694.6, sum(SEC.values()), "BCEAO 2024")
ndi = find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"3\.1Investissements directs 49,1 2 012,3 -1 963,1")
R.add("s6.md 6.3 / s6-flows-by-sector note", "Gross FDI inflows 2,012.3 bn and net FDI 1,963.1 bn (financial account table)", "found", "found" if ndi else "not found", "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "match" if ndi else "MISMATCH")
c = chart("s6-flows-by-sector")
s = c["data"]["series"][0]
der = {}
for x_ in s["x"]:
    k = [kk for kk in SEC if x_.lower().startswith(kk.lower()[:5])]
    der[x_] = SEC[k[0]] / 1694.6 * 100 if k else None
R.ser("s6-flows-by-sector", s["name"], dict(zip(s["x"], s["y"])), der, "BCEAO 2024 report", note="labels: " + "; ".join(s["x"]))
for lab, v, ks in [("Hydrocarbons", 24.0, ["Hydrocarbons"]), ("Telecoms", 20.9, ["Telecommunications services"]), ("Mining", 17.6, ["Mining"]), ("Industry", 13.1, ["Industry"]), ("Construction", 9.4, ["Construction"]),
                   ("Energy", 7.4, ["Energy"]), ("Fishing", 5.6, ["Fishing"]), ("Services", 2.0, ["Services"]), ("Extractives (resource-seeking)", 41.6, ["Hydrocarbons", "Mining"]),
                   ("Telecoms + construction + energy (market-seeking)", 37.8, ["Telecommunications services", "Construction", "Energy"]), ("Fishing + services (unassigned)", 7.6, ["Fishing", "Services"])]:
    R.num("s6.md 6.3/6.5 / s6-fdi-motives / home", lab, v, sum(SEC[k] for k in ks) / 1694.6 * 100, "BCEAO 2024")
R.num("s6.md 6.3", "Debt inflows share of gross FDI inflows", 84.2, 1694.6 / 2012.3 * 100, "BCEAO 2024")
for pat, lab in [(r"BOTO", "Boto mine link"), (r"Grand Tortue Ahmeyim", "GTA link"), (r"strat[ée]gie nationale.{0,80}num[ée]rique 2025", "digital strategy link (two-column text interleaved)"), (r"remboursement de la dette", "Sangomar debt repayment began 2024"), (r"flux nets d'IDE", "BCEAO calls them net FDI flows")]:
    R.add("s6.md 6.3 / notes (BCEAO 2024 text)", lab, "found", str(bool(find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", pat))), "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "match" if find("data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", pat) else "MISMATCH")
c = chart("s6-fdi-motives")
for r_ in c["data"]["rows"]:
    if re.match(r"^[0-9.]+$", str(r_[2])):
        R.add("s6-fdi-motives row", r_[0][:40], r_[2], "checked above", "BCEAO 2024", "info")
# WAEMU regional reports
reg = {2021: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf", 2022: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2022.pdf",
       2023: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2023.pdf", 2024: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2024.pdf"}
WSTK = {2021: {"eq": 61.9, "debt": 38.1, "Extractive industries": 35.7, "Financial intermediation, insurance and pensions": 22.0, "Manufacturing": 11.9, "Trade (commerce)": 7.7, "Communication": 5.9},
        2022: {"eq": 61.4, "debt": 38.6, "Extractive industries": 36.8, "Financial intermediation, insurance and pensions": 22.8, "Manufacturing": 12.6, "Trade (commerce)": 7.4, "Communication": 4.8},
        2023: {"eq": 50.1, "debt": 49.9, "Extractive industries": 52.6, "Financial intermediation, insurance and pensions": 16.9, "Manufacturing": 8.6, "Trade (commerce)": 5.4, "Transport": 4.7, "Communication": 3.6, "Construction": 3.4}}
pats = {2021: r"61,9%\s?de\s?titres\s?de\s?participation\s?et de 38,1% d'instruments de dettes\. Une grande partie de ce stock de capitaux est destinée au secteur des industries extractives \(35,7%\), suivi de celui de l'intermédiation financière, des assurances et retraite \(22,0%\), des industries manufacturières \(11,9%\), du\s?commerce\s?\(7,7%\)\s?et\s?de la\s?communication\s?\(5,9%\)",
        2022: r"61,4%\s?de\s?titres\s?de\s?participation\s?et de 38,6% d'instruments de dettes\. Une grande partie de ce stock de capitaux est destinée au secteur des industries extractives \(36,8%\), suivi de celui de l'intermédiation financière, des assurances et retraite \(22,8%\), des industries manufacturières \(12,6%\), du\s?commerce\s?\(7,4%\)\s?et\s?de la\s?communication\s?\(4,8%\)",
        2023: r"50,1% de titres de participation et de 49,9% d'instruments de dettes\. Une grande partie de ce stock de capitaux est destinée au secteur des industries extractives \(52,6%\), suivi de celui de l'intermédiation financière, des assurances et retraite \(16,9%\), des industries manufacturières \(8,6%\), du commerce \(5,4%\), du transport \(4,7%\), de la communication \(3,6%\) et de la construction \(3,4%\)",
        2024: r"fin 2024 est constitué de 50,1% de titres de participation et de 49,9% d'instruments de dette\. Une grande partie de ce stock de capitaux est destinée au secteur des industries extractives \(52,6%\), suivie de celui de l'intermédiation financière, des assurances et retraite \(16,9%\), des industries manufacturières \(8,6%\), du commerce \(5,4%\), du transport \(4,7%\), de la communication \(3,6%\) et de la construction \(3,4%\)"}
for y in (2021, 2022, 2023, 2024):
    ctx = find(reg[y], pats[y])
    R.add("s6-waemu-stock-by-sector (BCEAO regional report, section 2.3.1)", f"Stock paragraph end-{y}" + (" (repeats end-2023 word for word)" if y == 2024 else ""), "found", "found" if ctx else "not found", reg[y], "match" if ctx else "NOT FOUND")
for y, v in [(2021, 50.2), (2022, 48.1)]:
    ctx = find(reg[y], rf"Le Sénégal \({str(v).replace('.', ',')}%\), la Côte d'Ivoire")
    R.add("s6.md 6.3 / s6-waemu-stock-by-sector note", f"Senegal {v}% of the bloc's gross FDI inflows {y}", "found", "found" if ctx else "not found", reg[y], "match" if ctx else "NOT FOUND")
c = chart("s6-waemu-stock-by-sector")
for s in c["data"]["series"]:
    der = {}
    for x_ in s["x"]:
        y = int(re.search(r"(20\d\d)", str(x_)).group(1))
        if s["name"].startswith("Other"):
            der[x_] = 100 - sum(v for k, v in WSTK[y].items() if k not in ("eq", "debt"))
        else:
            der[x_] = WSTK[y].get(s["name"])
    R.ser("s6-waemu-stock-by-sector", s["name"], dict(zip(s["x"], s["y"])), der, "BCEAO regional reports 2021-2023 (section 2.3.1)")
R.add("s6.md 6.5", "Intercompany debt 38.1% (end-2021) -> 49.9% (end-2023) of the WAEMU stock", "38.1 -> 49.9", f"{WSTK[2021]['debt']} -> {WSTK[2023]['debt']}", "BCEAO regional reports", "match")
# IMF REO
reo_dir = os.path.join(ROOT, "data/raw/imf/datamapper")
reo = [f for f in os.listdir(reo_dir) if "BFD" in f]
R.add("s6 IMF REO", "DataMapper files with BFD_GDP", "", ",".join(reo), "data/raw/imf/datamapper", "info")
val = None
for f in reo:
    try:
        j = json.load(open(os.path.join(reo_dir, f)))
        val = j["values"]["BFD_GDP"]["SEN"]["2025"]
    except Exception:
        pass
R.num("s6.md 6.1 / home / s6-inflows-usd", "IMF REO 2025 net FDI % GDP (SEN)", 3.3, float(val) if val is not None else None, "data/raw/imf/datamapper/" + (reo[0] if reo else "?"))
# rank-exclusion documents
for rel, pat, lab in [("data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", r"Anguilla, Antigua and Barbuda, Aruba, the Bahamas, Barbados, the British Virgin Islands, the Cayman Islands, Cura", "WIR 2019 annex table 1 note a lists the Caribbean financial centres"),
                      ("data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", r"Mauritius", "WIR 2019 names Mauritius as an African hub"),
                      ("data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", r"Cyprus", "WIR 2019 names Cyprus as a conduit"),
                      ("data/raw/unctad_wir/wir2026_ch01_en.pdf", r"Ireland", "WIR 2026 ch. I names Ireland among conduit centres"),
                      ("data/raw/unctad_wir/wir2026_ch01_en.pdf", r"Switzerland", "WIR 2026 ch. I names Switzerland")]:
    ctx = find(rel, pat)
    R.add("s6-rank-exclusions sources", lab, "found", (ctx or "")[:160], rel, "match" if ctx else "NOT FOUND")
R.save()
