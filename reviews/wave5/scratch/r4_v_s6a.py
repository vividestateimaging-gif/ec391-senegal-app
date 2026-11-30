"""T5.1 r4 verifier, section 6 part A: UNCTAD flows/stocks over WDI GDP, ranks (our rule and all economies)."""
import sys, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s6a")
A = log.add
eco, ssa = L.economies(), L.ssa()
FU = "data/raw/unctadstat/US_FdiFlowsStock.csv"
U = pd.read_csv(FU, encoding="latin-1", low_memory=False)
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x["PartnerCode"]: x.get("PartnerCodeIsoAlpha3") for x in ref}
m2i[412] = "XKX"  # Kosovo: Comtrade reference uses '_KS', World Bank uses XKX
# Former Sudan (UNCTAD code 736, 'Sudan (...2011)') carries Sudan's 2003-2011 figures. The site's SSA aggregate leaves it out
# (reproduced exactly only when 736 is not mapped); recorded as an observation in the report.
m2i[736] = None
U["iso3"] = U.Economy.map(m2i)
val = "Millions of US$ at current prices"
def series(flow, direction):
    d = U[(U["Flow Label"] == flow) & (U["Direction Label"] == direction) & U.iso3.isin(eco)]
    return d.pivot_table(index="iso3", columns="Year", values=val, aggfunc="first")
inF, outF = series("Flow", "Inward"), series("Flow", "Outward")
inS, outS = series("Stock", "Inward"), series("Stock", "Outward")
upct = U[(U["Flow Label"] == "Flow") & (U["Direction Label"] == "Inward") & (U.iso3 == "SEN")].set_index("Year")["Percentage of Gross Domestic Product"]
gdp, fg = L.wdi_wide("NY.GDP.MKTP.CD"); pop, fpop = L.wdi_wide("SP.POP.TOTL")
CENTRES = {"AIA", "ATG", "ABW", "BHS", "BRB", "VGB", "CYM", "CUW", "DMA", "GRD", "MSR", "KNA", "LCA", "VCT", "SXM", "TCA", "NLD", "LUX", "HKG", "SGP", "MUS", "CYP", "CHE", "IRL"}
A("s6-rank-exclusions", "named centres count", 24, len(CENTRES), "chart list", tol=0)
def pct(F, y):
    v = (F[y] * 1e6 / gdp[y]) * 100 if y in F.columns and y in gdp.columns else pd.Series(dtype=float)
    return v.dropna()
def rule_univ(y):
    p = pop[y] if y in pop.columns else pop[max(c for c in pop.columns if pop[c].notna().sum() > 100)]
    small = set(p[p < 1e6].index)
    return small, CENTRES
def ranks(v, y):
    small, cen = rule_univ(y)
    allu = set(v.index) & eco
    ru = allu - small - cen
    return L.rank(v, universe=ru), L.rank(v, universe=ru & ssa), L.rank(v, universe=allu), L.rank(v, universe=allu & ssa), len(allu - ru), len((allu & small)), len((allu & cen) - small)
F = "UNCTAD " + FU + " / WDI GDP " + fg + " ; pop " + fpop
sen = pct(inF, 2024)
s = pd.Series({y: inF.loc["SEN", y] * 1e6 / gdp.loc["SEN", y] * 100 for y in range(2003, 2026)})
A("home/s6/s6-inflows-gdp", "SEN avg 2003-2014 %", 1.6, s.loc[2003:2014].mean(), F)
A("home/s6/s6-inflows-gdp", "SEN avg 2015-2024 %", 6.9, s.loc[2015:2024].mean(), F)
A("home/s6/s6-inflows-gdp", "SEN peak 2023 %", 15.6, s[2023], F)
A("home/s6/s6-inflows-gdp", "SEN peak year", 2023, int(s.loc[2003:2024].idxmax()), F)
A("home/s6/s6-inflows-gdp", "SEN 2024 %", 10.3, s[2024], F)
A("home/s6/s6-inflows-gdp", "SEN 2025 % (preliminary)", 0.10, s[2025], F)
A("s6/s6-inflows-usd", "2025 USD m (preliminary)", 36.6, inF.loc["SEN", 2025], FU)
A("s6/s6-inflows-usd", "2003 USD m", 52.5, inF.loc["SEN", 2003], FU)
A("s6/s6-inflows-usd", "2023 USD m", 4790.0, inF.loc["SEN", 2023], FU)
A("s6/s6-inflows-usd", "2024 USD m", 3318.7, inF.loc["SEN", 2024], FU)
A("s6/s6-inflows-usd", "2023->2024 fall %", 31, (1 - inF.loc["SEN", 2024] / inF.loc["SEN", 2023]) * 100, FU)
A("s6/s6-inflows-gdp", "SEN avg 2016-2025 % (incl. prelim.)", 6.7, s.loc[2016:2025].mean(), F)
# SSA aggregate (sum/sum)
def ssa_agg(Fr, y):
    both = [i for i in ssa if i in Fr.index and not math.isnan(Fr.loc[i].get(y, float("nan"))) and not math.isnan(gdp.loc[i].get(y, float("nan")))]
    return Fr.loc[both, y].sum() * 1e6 / gdp.loc[both, y].sum() * 100, len(both)
sa = pd.Series({y: ssa_agg(inF, y)[0] for y in range(2003, 2026)})
A("home/s6/s6-inflows-gdp", "SSA 2015-2024 (mean of yearly sum/sum)", 1.9, sa.loc[2015:2024].mean(), F, note=f"pooled 10-yr sum/sum = {sum(ssa_agg(inF, y)[0] * 0 for y in [])}")
A("s6-inflows-gdp note", "SSA economies with both figures 2024", 45, ssa_agg(inF, 2024)[1], F, tol=0)
for iso, v in [("CIV", 1.7), ("GHA", 4.0), ("MLI", 2.8)]:
    ps = pd.Series({y: inF.loc[iso, y] * 1e6 / gdp.loc[iso, y] * 100 for y in range(2015, 2025)})
    A("s6/s6-inflows-gdp", f"{iso} avg 2015-2024 %", v, ps.mean(), F)
c = L.chart("s6-inflows-gdp"); mx = 0
for se in c["data"]["series"]:
    for x, y in zip(se["x"], se["y"]):
        if y is None:
            continue
        ref_ = sa[x] if se["iso3"] == "SSF" else inF.loc[se["iso3"], x] * 1e6 / gdp.loc[se["iso3"], x] * 100
        mx = max(mx, abs(y - ref_))
A("s6-inflows-gdp data", "all series max abs diff", 0, mx, F, tol=0.0005)
ssf_c = [se for se in c["data"]["series"] if se["iso3"] == "SSF"]
for se in ssf_c:
    for x, y in zip(se["x"], se["y"]):
        if y is not None and abs(y - sa[x]) > 0.0005:
            print("SSF inflow diff", x, y, round(sa[x], 4), ssa_agg(inF, x)[1])
c = L.chart("s6-inflows-usd"); mx = 0
for se in c["data"]["series"]:
    for x, y in zip(se["x"], se["y"]):
        mx = max(mx, abs(y - inF.loc["SEN", x]))
A("s6-inflows-usd data", "max abs diff USD m", 0, mx, FU, tol=0.0005)
# UNCTAD's own % and WDI BoP comparisons
A("s6 note", "UNCTAD published % 2023", 13.7, upct[2023], FU)
gap = (s - upct.reindex(s.index)).abs()
A("s6 note", "years 2019-2024 with |gap| >= 0.05", "all", "all" if (gap.loc[2019:2024] >= 0.05).all() else str(gap.loc[2019:2024].round(3).to_dict()), FU)
A("s6 note", "largest gap year 2019-2024", 2023, int(gap.loc[2019:2024].idxmax()), FU)
bx, fbx = L.wdi_wide("BX.KLT.DINV.CD.WD")
d_ = (inF.loc["SEN"] - bx.loc["SEN"] / 1e6).loc[2003:2025]
A("s6 note", "max |UNCTAD - WDI BoP| 2003-2011 USD m", 123.4, d_.loc[2003:2011].abs().max(), FU + " vs " + fbx)
A("s6 note", "year of max diff", 2005, int(d_.loc[2003:2011].abs().idxmax()), FU)
rel = (inF.loc["SEN"] / (bx.loc["SEN"] / 1e6) - 1).loc[2012:2025].abs() * 100
A("s6 note", "2012-2025 agree within 0.1%", "True", str(bool((rel <= 0.1).all())), FU, note=f"max {rel.max():.4f}%")
# ---- ranks ----
rt = L.chart("s6-rank-table")
rowd = {r[0] + "|" + r[1]: r for r in rt["data"]["rows"]}
def chk(label, v, y, row):
    gr, rr, ga, ra, nrm, nsm, ncen = ranks(v, y)
    A(f"s6-rank-table {label}", "value", row[2], v["SEN"], F)
    A(f"home/s6/s6-rank-table {label}", "rank world, our rule", row[3], f"{gr[0]} of {gr[1]}", F)
    A(f"home/s6/s6-rank-table {label}", "rank SSA, our rule", row[4], f"{rr[0]} of {rr[1]}", F)
    A(f"home/s6/s6-rank-table {label}", "rank world, all", row[5], f"{ga[0]} of {ga[1]}", F)
    A(f"home/s6/s6-rank-table {label}", "rank SSA, all", row[6], f"{ra[0]} of {ra[1]}", F)
    return nrm, nsm, ncen
v24 = pct(inF, 2024)
nrm, nsm, ncen = chk("inflows 2024", v24, 2024, rowd["FDI inflows, % of GDP|2024"])
A("s6/s6-rank-table note", "2024 removed by rule (of 192)", "48 (41 pop, 7 centres)", f"{nrm} ({nsm} pop, {ncen} centres)", F)
chk("inflows 2023", pct(inF, 2023), 2023, rowd["FDI inflows, % of GDP (peak year)|2023"])
chk("inflows 2025 prelim", pct(inF, 2025), 2025, rowd["FDI inflows, % of GDP (2025 preliminary)|2025"])
def avg(Fr, a, b, need_all=True):
    m = pd.concat([pct(Fr, y).rename(y) for y in range(a, b + 1)], axis=1)
    if need_all:
        m = m.dropna()
    return m.mean(axis=1)
chk("inflows avg 2015-2024", avg(inF, 2015, 2024), 2024, rowd["FDI inflows, % of GDP, average without the preliminary year|2015-2024"])
chk("inflows avg 2016-2025", avg(inF, 2016, 2025), 2025, rowd["FDI inflows, % of GDP, average including preliminary 2025|2016-2025"])
chk("inward stock 2024", pct(inS, 2024), 2024, rowd["Inward FDI stock, % of GDP|2024"])
chk("outward stock 2024", pct(outS, 2024), 2024, rowd["Outward FDI stock, % of GDP|2024"])
chk("outflows avg 2015-2024", avg(outF, 2015, 2024), 2024, rowd["FDI outflows, % of GDP, average|2015-2024"])
# above Senegal in 2024 removed by rule
small, cen = rule_univ(2024)
above = [i for i in v24.index if i in eco and v24[i] > v24["SEN"]]
A("s6/s6-rank-exclusions", "economies above SEN removed by rule", 12, len([i for i in above if i in small or i in cen]), F, tol=0,
  note=",".join(sorted(i for i in above if i in small or i in cen)))
for i in ["CYM", "GUY", "HKG", "LUX"]:
    A("s6/s6-rank-exclusions", f"{i} above SEN and removed", "True", str(i in above and (i in small or i in cen)), F)
A("s6-rank-exclusions note", "centres also under pop cut", 15, len([c for c in CENTRES if c in set(pop.index) and pop.loc[c].get(2024, 0) < 1e6]) if True else 0, fpop,
  note="checked with WDI 2024 population for WB economies; AIA, MSR not WB economies")
# stocks
st = pd.Series({y: inS.loc["SEN", y] * 1e6 / gdp.loc["SEN", y] * 100 for y in range(2003, 2026)})
A("home?/s6/s6-inward-stock-gdp", "inward stock 2024 % GDP", 64.1, st[2024], F)
A("s6/s6-inward-stock-gdp", "inward stock 2015 % GDP", 19.3, st[2015], F)
A("s6/s6-inward-stock-gdp", "SSA inward stock 2024 %", 37.9, ssa_agg(inS, 2024)[0], F)
A("s6/s6-inward-stock-gdp", "UNCTAD inward stock 2022 USD m", 13184.3, inS.loc["SEN", 2022], FU)
c = L.chart("s6-inward-stock-gdp"); mx = 0
for se in c["data"]["series"]:
    for x, y in zip(se["x"], se["y"]):
        if y is None:
            continue
        ref_ = ssa_agg(inS, x)[0] if se["iso3"] == "SSF" else inS.loc[se["iso3"], x] * 1e6 / gdp.loc[se["iso3"], x] * 100
        mx = max(mx, abs(y - ref_))
A("s6-inward-stock-gdp data", "all series max abs diff", 0, mx, F, tol=0.0005)
A("s6/s6-outward-stock-gdp", "outward stock 2024 USD m", 1110.9, outS.loc["SEN", 2024], FU)
A("s6/s6-outward-stock-gdp", "outward stock 2024 % GDP", 3.5, outS.loc["SEN", 2024] * 1e6 / gdp.loc["SEN", 2024] * 100, F)
of = pd.Series({y: outF.loc["SEN", y] * 1e6 / gdp.loc["SEN", y] * 100 for y in range(2015, 2025)})
A("s6/s6-outflows-gdp", "outflows avg 2015-2024 %", 0.36, of.mean(), F)
so = pd.Series({y: ssa_agg(outF, y)[0] for y in range(2015, 2025)})
A("s6/s6-outflows-gdp", "SSA outflows avg 2015-2024 %", 0.32, so.mean(), F)
A("s6/s6-outflows-gdp", "outflows 2024 USD m", 81.0, outF.loc["SEN", 2024], FU)
A("s6/s6-outflows-gdp", "outflows 2024 as % of inflows", 2.4, outF.loc["SEN", 2024] / inF.loc["SEN", 2024] * 100, FU)
gr, rr, *_ = ranks(pct(outF, 2024), 2024)
A("s6/s6-outflows-gdp", "outflows 2024 rank world, our rule", (81, 131), gr, F)
A("s6/s6-outflows-gdp", "outflows 2024 rank SSA, our rule", (17, 35), rr, F)
for cid, Fr in [("s6-outward-stock-gdp", outS), ("s6-outflows-gdp", outF)]:
    c = L.chart(cid); mx = 0
    for se in c["data"]["series"]:
        for x, y in zip(se["x"], se["y"]):
            if y is None:
                continue
            ref_ = ssa_agg(Fr, x)[0] if se["iso3"] == "SSF" else Fr.loc[se["iso3"], x] * 1e6 / gdp.loc[se["iso3"], x] * 100
            mx = max(mx, abs(y - ref_))
    A(f"{cid} data", "all series max abs diff", 0, mx, F, tol=0.0005)
log.save()
