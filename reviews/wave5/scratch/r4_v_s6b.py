"""T5.1 r4 verifier, section 6 part B: IMF BOP instruments, IMF DIP by counterpart, IIP debt share, WIR greenfield and M&A."""
import sys, json, math, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s6b")
A = log.add
eco, ssa = L.economies(), L.ssa()
names = L.meta()["name"].to_dict()
# ---------- IMF BOP instruments ----------
FB = "data/raw/imf/imf_bop_di_flows.csv"
B = pd.read_csv(FB, low_memory=False); B["OBS_VALUE"] = B.OBS_VALUE / 1e6  # raw is in US dollars (SCALE 6 = display unit)
b = B[(B.COUNTRY == "SEN") & (B.BOP_ACCOUNTING_ENTRY == "L_NIL_T")].pivot_table(index="INDICATOR", columns="TIME_PERIOD", values="OBS_VALUE")
tot, debt, eq, re_ = b.loc["D_F"], b.loc["D_FL"], b.loc["D_F5A"], b.loc["D_F5B"]
A("s6/s6-inflows-by-instrument", "debt share of inflows 2003-2014 (sum/sum) %", 3.8, debt.loc[2003:2014].sum() / tot.loc[2003:2014].sum() * 100, FB)
yrs = [y for y in range(2019, 2024)]
A("s6/s6-inflows-by-instrument", "debt > half of inflows every year 2019-2023", "True", str(all(debt[y] / tot[y] > 0.5 for y in yrs)), FB, note=str({y: round(debt[y] / tot[y] * 100, 1) for y in yrs}))
A("home/s6/s6-inflows-by-instrument", "debt share 2023 %", 88.2, debt[2023] / tot[2023] * 100, FB)
A("s6/s6-inflows-by-instrument", "loans 2019-2023 $bn", 11.1, debt.loc[2019:2023].sum() / 1e3, FB)
A("s6/s6-inflows-by-instrument", "new equity 2019-2023 $bn", 1.6, eq.loc[2019:2023].sum() / 1e3, FB)
A("s6-inflows-by-instrument note", "IMF total 2023 USD m", 4790.0, tot[2023], FB)
c = L.chart("s6-inflows-by-instrument"); mx = 0
for s in c["data"]["series"]:
    w = eq if s["name"] == "New equity" else re_ if s["name"] == "Reinvested earnings" else debt
    for x, y in zip(s["x"], s["y"]):
        if x <= 2023:
            mx = max(mx, abs(y - w[x]))
A("s6-inflows-by-instrument data", "2003-2023 max abs diff USD m", 0, mx, FB, tol=0.0005)
# 2024 from BCEAO annex in CFA converted at WDI rate
fx, ffx = L.wdi_wide("PA.NUS.FCRF")
A("s6-inflows-by-instrument note", "WDI rate 2024 CFA per $", 606.35, fx.loc["SEN", 2024], ffx)
A("home/s6/s6-inflows-by-instrument", "debt share 2024 % (BCEAO 1694.6/2012.3)", 84.2, 1694.5934 / 2012.3 * 100, "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.57 (1 694 593,4 m FCFA) and p.13-15 (2 012,3 bn)")
s24 = [s for s in c["data"]["series"] if s["name"] == "Intercompany debt"][0]
d24 = dict(zip(s24["x"], s24["y"]))[2024]
A("s6-inflows-by-instrument data", "2024 debt USD m = 1694.5934 bn FCFA / WDI rate", d24, 1694593.4 / fx.loc["SEN", 2024], "BCEAO 2024 annex p.57 + " + ffx, tol=0.5)
A("s6-flows-by-sector note", "debt inflows 2024 in USD m", 2794.8, 1694593.4 / fx.loc["SEN", 2024], "BCEAO + WDI rate")
sec = {"Hydrocarbons": 406.3, "Telecommunications services": 354.8, "Mining": 298.1, "Industry": 222.1, "Construction": 159.5, "Energy": 125.7, "Fishing": 94.4, "Services": 33.7}
A("s6/s6-flows-by-sector", "8 sectors sum bn FCFA", 1694.6, sum(sec.values()), "BCEAO 2024 p.44 text (6) + chart 22 (2)")
cs = L.chart("s6-flows-by-sector")["data"]["series"][0]
for k, y in zip(cs["x"], cs["y"]):
    A("s6-flows-by-sector data", f"{k} share %", y, sec[k] / 1694.6 * 100, "BCEAO 2024 report p.44-45", tol=0.0005)
A("home/s6/s6-fdi-motives", "extractives share %", 41.6, (sec["Hydrocarbons"] + sec["Mining"]) / 1694.6 * 100, "BCEAO 2024")
A("home/s6/s6-fdi-motives", "market-seeking share %", 37.8, (sec["Telecommunications services"] + sec["Construction"] + sec["Energy"]) / 1694.6 * 100, "BCEAO 2024")
A("s6/s6-fdi-motives", "unassigned fishing+services %", 7.6, (sec["Fishing"] + sec["Services"]) / 1694.6 * 100, "BCEAO 2024")

# ---------- IMF DIP ----------
FD = "data/raw/imf/imf_dip_SEN_all_indicators.csv"
D = pd.read_csv(FD, low_memory=False); D["OBS_VALUE"] = D.OBS_VALUE / 1e6
def dip(dv, ind, year):
    d = D[(D.DV_TYPE == dv) & (D.INDICATOR == ind) & (D.TIME_PERIOD == year)]
    return d.set_index("COUNTERPART_COUNTRY")[["OBS_VALUE", "STATUS"]]
o22 = dip("O", "INWD_D_NETLA_FALL_ALL", 2022)
tot22 = o22.loc["G001", "OBS_VALUE"] if "G001" in o22.index else float("nan")
print("DIP counterpart aggregate-like codes:", sorted(c_ for c_ in o22.index if not re.fullmatch(r"[A-Z]{3}", str(c_)))[:40])
A("home/s6/s6-stock-source-mirror", "SEN official total 2022 USD m", 12074.4, tot22, FD)
for iso, v, shr in [("GBR", 2405.0, 19.9), ("AUS", 2075.4, 17.2), ("FRA", 1818.2, 15.1), ("NLD", 1171.0, 9.7), ("MUS", 540.6, None)]:
    A("s6/s6-stock-by-source", f"{iso} official 2022 USD m", v, o22.loc[iso, "OBS_VALUE"], FD)
    if shr:
        A("home/s6/s6-stock-by-source", f"{iso} share 2022 %", shr, o22.loc[iso, "OBS_VALUE"] / tot22 * 100, FD)
iso_rows = o22[o22.index.map(lambda c_: bool(re.fullmatch(r"[A-Z]{3}", str(c_))) and c_ in eco | {"TWN"})]
unalloc = tot22 - iso_rows.OBS_VALUE.fillna(0).sum()
A("s6/s6-stock-by-source", "not attributed 2022 % (total minus economies)", 17.4, unalloc / tot22 * 100, FD, note=f"unallocated {unalloc:.2f}; chart shows 2095.98")
hubs = ["NLD", "LUX", "HKG", "SGP", "MUS"]
A("s6/s6-stock-by-source", "UNCTAD-named hubs share 2022 %", 15.6, o22.reindex(hubs).OBS_VALUE.fillna(0).sum() / tot22 * 100, FD)
d22 = dip("SCC", "INWD_D_NETLA_FALL_ALL", 2022)
A("home/s6/s6-stock-source-mirror", "partners' derived total 2022 USD m", 4540.2, d22.loc["G001", "OBS_VALUE"] if "G001" in d22.index else float("nan"), FD)
A("s6/s6-stock-source-mirror", "NLD derived 2022 USD m", 18.1, d22.loc["NLD", "OBS_VALUE"], FD)
for iso in ("GBR", "AUS"):
    A("s6/s6-stock-source-mirror", f"{iso} derived 2022 status", "confidential", "confidential" if str(d22.loc[iso, "STATUS"]) == "C" else str(d22.loc[iso, "OBS_VALUE"]), FD)
mt = L.chart("s6-stock-source-mirror")
isomap = {"United Kingdom": "GBR", "Australia": "AUS", "France": "FRA", "Netherlands (UNCTAD-named hub)": "NLD", "Mauritius (UNCTAD-named hub)": "MUS", "China": "CHN",
          "Indonesia": "IDN", "United States": "USA", "Côte d'Ivoire": "CIV", "Nigeria": "NGA", "Spain": "ESP", "Canada": "CAN", "Morocco": "MAR"}
def f1(v):
    return f"{v:,.1f}"
for row in mt["data"]["rows"]:
    iso = isomap.get(row[0])
    if not iso:
        continue
    ov = o22.loc[iso, "OBS_VALUE"] if iso in o22.index else None
    A("s6-stock-source-mirror data", f"{iso} Senegal report", row[1], "not listed" if ov is None or (isinstance(ov, float) and math.isnan(ov)) else f1(ov), FD)
    dv = d22.loc[iso] if iso in d22.index else None
    shown = "confidential" if dv is not None and str(dv.STATUS) == "C" else ("not reported" if dv is None or math.isnan(dv.OBS_VALUE) else f1(dv.OBS_VALUE))
    A("s6-stock-source-mirror data", f"{iso} partner report", row[2], shown, FD)
d24 = dip("SCC", "INWD_D_NETLA_FALL_ALL", 2024)
dt24 = d24.loc["G001", "OBS_VALUE"] if "G001" in d24.index else float("nan")
A("home/s6/s6-stock-by-source", "FRA derived 2024 share %", 55.2, d24.loc["FRA", "OBS_VALUE"] / dt24 * 100, FD)
A("home/s6/s6-stock-by-source", "MUS derived 2024 share %", 19.5, d24.loc["MUS", "OBS_VALUE"] / dt24 * 100, FD)
A("s6/s6-stock-by-source", "AUS derived 2024 USD m", 0.6, d24.loc["AUS", "OBS_VALUE"], FD)
A("s6/s6-stock-by-source", "GBR derived 2024 status", "confidential", "confidential" if str(d24.loc["GBR", "STATUS"]) == "C" else str(d24.loc["GBR", "OBS_VALUE"]), FD)
sb = L.chart("s6-stock-by-source")
for s in sb["data"]["series"]:
    src = o22 if "own report" in s["name"] else d24
    for lab, y in zip(s["x"], s["y"]):
        if lab.startswith("Not specified") or y is None:
            continue
        iso = {"United Kingdom": "GBR", "Australia": "AUS", "France": "FRA", "Netherlands": "NLD", "Mauritius": "MUS", "China": "CHN", "Indonesia": "IDN",
               "United States": "USA", "Morocco": "MAR", "Spain": "ESP", "Portugal": "PRT", "Nigeria": "NGA", "Algeria": "DZA"}[lab]
        A("s6-stock-by-source data", f"{s['name'][:12]} {iso}", round(y, 4), src.loc[iso, "OBS_VALUE"], FD, tol=0.0005)
# trend 2011-2022
tr = L.chart("s6-stock-source-trend")
for s in tr["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is None:
            continue
        ox = dip("O", "INWD_D_NETLA_FALL_ALL", x)
        if s.get("iso3") is None:
            iso_r = ox[ox.index.map(lambda c_: bool(re.fullmatch(r"[A-Z]{3}", str(c_))) and c_ in eco | {"TWN"})]
            ref = ox.loc["G001", "OBS_VALUE"] - iso_r.OBS_VALUE.fillna(0).sum()
        else:
            ref = ox.loc[s["iso3"], "OBS_VALUE"]
        A("s6-stock-source-trend data", f"{s.get('iso3')} {x}", round(y, 4), ref, FD, tol=0.0005)
o11 = dip("O", "INWD_D_NETLA_FALL_ALL", 2011)
A("s6/s6-stock-source-trend", "FRA 2011 USD m", 546, o11.loc["FRA", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "FRA share 2011 %", 44.5, o11.loc["FRA", "OBS_VALUE"] / o11.loc["G001", "OBS_VALUE"] * 100, FD)
A("s6-stock-source-trend note", "total 2011 USD m", 1227.4, o11.loc["G001", "OBS_VALUE"], FD)
yrs_rep = sorted(D[(D.DV_TYPE == "O") & (D.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (D.COUNTERPART_COUNTRY == "G001") & D.OBS_VALUE.notna()].TIME_PERIOD.unique())
A("s6/s6-stock-source-trend", "years Senegal reported", "2011,2012,2014,2016,2017,2018,2019,2020,2021,2022", ",".join(map(str, yrs_rep)), FD)
# outward
oo22 = dip("O", "OTWD_D_NETAL_FALL_ALL", 2022)
A("s6/s6-outward-destinations", "official outward total 2022 USD m", 925.5, oo22.loc["G001", "OBS_VALUE"], FD)
od24 = dip("SCC", "OTWD_D_NETAL_FALL_ALL", 2024)
A("s6/s6-outward-destinations", "derived outward total 2024 USD m", 1157.9, od24.loc["G001", "OBS_VALUE"], FD)
ov = oo22[oo22.index.map(lambda c_: c_ in eco)].OBS_VALUE.fillna(0)
A("s6/s6-outward-destinations", "official 2022 share in SSA %", 80, ov[ov.index.isin(ssa)].sum() / oo22.loc["G001", "OBS_VALUE"] * 100, FD)
wa_ec = ["BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO", "CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"]
A("s6/s6-outward-destinations", "official 2022 share in WAEMU/ECOWAS %", 61, ov.reindex(wa_ec).fillna(0).sum() / oo22.loc["G001", "OBS_VALUE"] * 100, FD)
top3 = ov.sort_values(ascending=False).head(3)
A("s6/s6-outward-destinations", "top 3 destinations official 2022", "BFA,SYC,CPV", ",".join(top3.index), FD)
dv = od24[od24.index.map(lambda c_: c_ in eco)].OBS_VALUE.fillna(0).sort_values(ascending=False)
A("s6/s6-outward-destinations", "top 3 destinations derived 2024", "FRA,MLI,GIN", ",".join(dv.head(3).index), FD)
A("s6/s6-outward-destinations", "FRA in official 2022 list", "False", str("FRA" in ov.index and ov.get("FRA", 0) > 0), FD)
# UNCTAD outward stock 2022 vs IMF
U = pd.read_csv("data/raw/unctadstat/US_FdiFlowsStock.csv", encoding="latin-1", low_memory=False)
us = U[(U.Economy == 686) & (U["Flow Label"] == "Stock") & (U["Direction Label"] == "Outward") & (U.Year == 2022)]["Millions of US$ at current prices"].iloc[0]
A("s6-outward-stock-gdp note", "UNCTAD outward stock 2022 USD m", 990.9, us, "data/raw/unctadstat/US_FdiFlowsStock.csv")

# ---------- debt share of inward stock ----------
FI = "data/raw/imf/imf_iip_di_positions.csv"
I = pd.read_csv(FI, low_memory=False); I["OBS_VALUE"] = I.OBS_VALUE / 1e6
I = I[I.BOP_ACCOUNTING_ENTRY == "L_P"].pivot_table(index=["COUNTRY", "INDICATOR"], columns="TIME_PERIOD", values="OBS_VALUE")
def dshare(c_, y):
    try:
        e, d = I.loc[(c_, "D_F5"), y], I.loc[(c_, "D_FL"), y]
        return d / (e + d) * 100
    except KeyError:
        return float("nan")
A("home/s6/s6-debt-share-stock", "SEN 2015 %", 11.6, dshare("SEN", 2015), FI)
A("s6-debt-share-stock note", "SEN 2021 IIP %", 55.7, dshare("SEN", 2021), FI)
e22 = dip("O", "INWD_D_NETLA_F51_ALL", 2022).loc["G001", "OBS_VALUE"]; l22 = dip("O", "INWD_D_NETLA_FL_ALL", 2022).loc["G001", "OBS_VALUE"]
A("s6-debt-share-stock data", "SEN 2022 DIP %", 65.8161, l22 / (e22 + l22) * 100, FD, tol=0.0005)
e21 = dip("O", "INWD_D_NETLA_F51_ALL", 2021).loc["G001", "OBS_VALUE"]; l21 = dip("O", "INWD_D_NETLA_FL_ALL", 2021).loc["G001", "OBS_VALUE"]
A("s6-debt-share-stock note", "SEN 2021 DIP %", 55.7, l21 / (e21 + l21) * 100, FD)
for iso, y, v in [("CIV", 2024, 43.8), ("GHA", 2025, 20.6), ("MLI", 2023, 42.3)]:
    A("home/s6/s6-debt-share-stock", f"{iso} {y} %", v, dshare(iso, y), FI)
    last = max(c_ for c_ in I.columns if not math.isnan(dshare(iso, c_)))
    A("s6/s6-debt-share-stock", f"{iso} latest year", y, last, FI)
c = L.chart("s6-debt-share-stock"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is None or (s["iso3"] == "SEN" and x >= 2022):
            continue
        mx = max(mx, abs(y - dshare(s["iso3"], x)))
A("s6-debt-share-stock data", "IIP points max abs diff", 0, mx, FI, tol=0.0005)

# ---------- WIR greenfield and M&A ----------
def wir(tab):
    x = pd.read_excel(f"data/raw/unctad_wir/wir26_tab{tab:02d}.xlsx", header=None)
    hdr_r = x.index[x.iloc[:, 0].astype(str).str.strip() == "Region/economy"][0]
    yrs = [int(v) if isinstance(v, (int, float)) and not math.isnan(v) else None for v in x.iloc[hdr_r, 1:]]
    body = x.iloc[hdr_r + 1:].copy()
    body.columns = ["name"] + yrs
    body["name"] = body["name"].astype(str).str.strip()
    return body.set_index("name")
lab2iso = {}
labs = U[["Economy", "Economy Label"]].drop_duplicates()
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x_["PartnerCode"]: x_.get("PartnerCodeIsoAlpha3") for x_ in ref}; m2i[412] = "XKX"
for _, r in labs.iterrows():
    iso = m2i.get(r["Economy"])
    if iso in eco:
        lab2iso[r["Economy Label"].strip()] = iso
import unicodedata
def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)
# UNCTAD csv read as latin-1 can garble accents: also index by an ascii-normalised key, plus World Bank names
lab_norm = {norm(k): v for k, v in lab2iso.items()}
for iso, nm in names.items():
    if iso in eco:
        lab_norm.setdefault(norm(nm), iso)
lab_norm.update({norm("Côte d'Ivoire"): "CIV", norm("Côte d’Ivoire"): "CIV", norm("Türkiye"): "TUR", norm("Curaçao"): "CUW",
                 norm("Congo, Democratic Republic of"): "COD", norm("Hong Kong, China"): "HKG", norm("Democratic People’s Republic of Korea"): "PRK",
                 norm("Macao, China"): "MAC", norm("Lao People's Democratic Republic"): "LAO", norm("Venezuela, Bolivarian Republic of"): "VEN"})
def to_iso(n):
    return lab2iso.get(n) or lab_norm.get(norm(n))
gf, gn = wir(14), wir(17)   # greenfield value, number (destination)
mv, mn = wir(5), wir(7)     # net M&A sales value, number (target economy)
for t in (gf, gn, mv, mn):
    t["iso3"] = [to_iso(n) for n in t.index]
def row(t, iso):
    return t[t.iso3 == iso].drop(columns="iso3").iloc[0]
FW = "data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx"
sg, sgn, sm, smn = row(gf, "SEN"), row(gn, "SEN"), row(mv, "SEN"), row(mn, "SEN")
rng = list(range(2016, 2026))
A("home/s6/s6-greenfield-ma", "greenfield projects 2016-2025", 134, pd.to_numeric(sgn[rng], errors="coerce").sum(), FW, tol=0)
A("home/s6/s6-greenfield-ma", "greenfield value 2016-2025 $bn", 9.5, pd.to_numeric(sg[rng], errors="coerce").sum() / 1e3, FW)
A("s6/s6-greenfield-ma", "net M&A deals 2016-2025", 17, pd.to_numeric(smn[rng], errors="coerce").sum(), FW, tol=0)
A("s6/s6-greenfield-ma", "net M&A value 2016-2025 $bn", 0.6, pd.to_numeric(sm[rng], errors="coerce").sum() / 1e3, FW)
gsv = pd.to_numeric(sg[list(range(2003, 2026))], errors="coerce")
A("s6/s6-greenfield-ma", "largest greenfield year", 2019, int(gsv.idxmax()), FW)
A("s6/s6-greenfield-ma", "largest greenfield value $m", 2112, gsv.max(), FW)
msv = pd.to_numeric(sm[list(range(2003, 2026))], errors="coerce")
A("s6/s6-greenfield-ma", "net M&A positive years of 23", "5 (2007,2013,2020,2021,2024)", f"{int((msv > 0).sum())} ({','.join(str(y) for y in msv.index if msv[y] > 0)})", FW)
gdp, fg = L.wdi_wide("NY.GDP.MKTP.CD"); pop, fpop = L.wdi_wide("SP.POP.TOTL")
pg_ = L.chart("s6-greenfield-ma-peers")
for rw in pg_["data"]["rows"][:4]:
    iso = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}[rw[0]]
    a, an, m_, mn_ = row(gf, iso), row(gn, iso), row(mv, iso), row(mn, iso)
    gv = pd.to_numeric(a[rng], errors="coerce").sum()
    A("s6-greenfield-ma-peers", f"{iso} projects", rw[1], f"{pd.to_numeric(an[rng], errors='coerce').sum():.0f}", FW)
    A("s6-greenfield-ma-peers", f"{iso} value $m", rw[2], f"{gv:,.0f}", FW)
    A("s6-greenfield-ma-peers", f"{iso} % of GDP", rw[3], gv * 1e6 / gdp.loc[iso, rng].sum() * 100, FW + " / " + fg)
    A("s6-greenfield-ma-peers", f"{iso} net M&A deals", rw[4], f"{pd.to_numeric(mn_[rng], errors='coerce').sum():.0f}", FW)
    A("s6-greenfield-ma-peers", f"{iso} net M&A value $m", rw[5], f"{pd.to_numeric(m_[rng], errors='coerce').sum():,.0f}", FW)
# greenfield % GDP ranks
CENTRES = {"AIA", "ATG", "ABW", "BHS", "BRB", "VGB", "CYM", "CUW", "DMA", "GRD", "MSR", "KNA", "LCA", "VCT", "SXM", "TCA", "NLD", "LUX", "HKG", "SGP", "MUS", "CYP", "CHE", "IRL"}
gfv = gf.dropna(subset=["iso3"]).set_index("iso3")
vals = {}
for iso in gfv.index:
    g_ = gdp.loc[iso, rng] if iso in gdp.index else None
    if g_ is None or g_.isna().any():
        continue
    vals[iso] = pd.to_numeric(gfv.loc[iso, rng], errors="coerce").fillna(0).sum() * 1e6 / g_.sum() * 100
v = pd.Series(vals)
um = [n for n in gf.index[gf.iso3.isna()] if pd.to_numeric(gf.loc[[n], rng].stack(), errors="coerce").notna().any()]
print("WIR tab14 names not mapped to WB economies:", um)
small = set(pop[2025][pop[2025] < 1e6].index) if 2025 in pop.columns else set()
allu = set(v.index); ru = allu - small - CENTRES
rt = [r for r in L.chart("s6-rank-table")["data"]["rows"] if r[0].startswith("Announced greenfield")][0]
A("home/s6/s6-rank-table greenfield", "value % GDP", rt[2], v["SEN"], FW)
A("home/s6/s6-rank-table greenfield", "rank world, our rule", rt[3], "%d of %d" % L.rank(v, universe=ru), FW)
A("home/s6/s6-rank-table greenfield", "rank SSA, our rule", rt[4], "%d of %d" % L.rank(v, universe=ru & ssa), FW)
A("home/s6/s6-rank-table greenfield", "rank world, all", rt[5], "%d of %d" % L.rank(v, universe=allu), FW)
A("home/s6/s6-rank-table greenfield", "rank SSA, all", rt[6], "%d of %d" % L.rank(v, universe=allu & ssa), FW)
# outward greenfield and M&A (tables 13, 16, 06, 08)
og, ogn, om, omn = wir(13), wir(16), wir(6), wir(8)
for t in (og, ogn, om, omn):
    t["iso3"] = [to_iso(n) for n in t.index]
A("s6/s6-outward-destinations", "outward greenfield projects 2016-2025", 12, pd.to_numeric(row(ogn, "SEN")[rng], errors="coerce").sum(), "wir26_tab16", tol=0)
A("s6/s6-outward-destinations", "outward greenfield value $m", 75.0, pd.to_numeric(row(og, "SEN")[rng], errors="coerce").sum(), "wir26_tab13")
A("s6/s6-outward-destinations", "outward net M&A deals", 4, pd.to_numeric(row(omn, "SEN")[rng], errors="coerce").sum(), "wir26_tab08", tol=0)
A("s6/s6-outward-destinations", "outward net M&A value $m", 43.3, pd.to_numeric(row(om, "SEN")[rng], errors="coerce").sum(), "wir26_tab06")
log.save()
