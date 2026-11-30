"""T5.1 r4 verifier, section 1. Independent re-derivation from data/raw."""
import sys, os, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s1")
A = log.add

def wjson(path):
    d = json.load(open(path))[1]
    return pd.Series({int(r["date"]): r["value"] for r in d if r["value"] is not None}).sort_index()

eco, ssa = L.economies(), L.ssa()

# ---- population ----
pop, fpop = L.wdi_wide("SP.POP.TOTL")
p25 = pop[2025]
A("s1.md/home.md/s1-facts-table", "population 2025 (million)", 18.9, p25["SEN"] / 1e6, fpop)
A("s1.md/s1-facts-table", "population 1960 (million)", 3.3, pop.loc["SEN", 1960] / 1e6, fpop)
A("s1.md/s1-facts-table", "pop multiple 1960-2025", 5.7, p25["SEN"] / pop.loc["SEN", 1960], fpop)
g, r = L.rank_pair(p25)
A("home.md/s1.md/s1-facts-table", "pop rank world (1=largest)", (68, 217), g, fpop)
A("home.md/s1.md/s1-facts-table", "pop rank SSA", (22, 48), r, fpop)
A("s1-facts-table note", "WDI pop 2025 exact", 18931966, p25["SEN"], fpop, tol=0.5)
# second download
pj = wjson("data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json")
A("s1-facts-table", "pop 2025 (T1.6 json)", 18.9, pj.get(2025, float("nan")) / 1e6, "data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json")

# ---- area, land, density, urban ----
srf = wjson("data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json")
lnd = wjson("data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json")
urb = wjson("data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json")
A("home.md/s1.md/s1-facts-table", "surface area km2 (latest)", 196710, srf.iloc[-1], "data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json", tol=0.5, note=f"latest year {srf.index[-1]}")
A("s1.md/s1-facts-table", "land area km2 2024", 192530, lnd.get(2024), "data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json", tol=0.5)
A("s1.md/s1-facts-table", "density per km2 land 2024", 96, pop.loc["SEN", 2024] / lnd.get(2024), fpop + " + AG.LND json")
A("s1.md/s1-facts-table", "urban % 2025", 55.8, urb.get(2025), "data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json")
A("s1.md/s1-facts-table", "urban % 1960", 22.6, urb.get(1960), "data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json")

# ---- real GDP per person ----
pc, fpc = L.wdi_wide("NY.GDP.PCAP.KD")
s = pc.loc["SEN"].dropna()
A("s1.md/s1-income-timeline", "GDPpc 1960", 1151, s[1960], fpc)
A("s1.md/s1-income-timeline", "GDPpc 1994", 935, s[1994], fpc)
A("s1.md/s1-income-timeline", "GDPpc 2025", 1582, s[2025], fpc)
A("home/s1/s1-income-timeline", "GDPpc 2025 vs 1960 % above", 37, (s[2025] / s[1960] - 1) * 100, fpc)
A("s1.md/s1-income-timeline", "1994 % below 1960", 19, (1 - s[1994] / s[1960]) * 100, fpc)
A("s1/s1-income-timeline", "low year", 1994, int(s[s.index <= 2000].idxmin()), fpc)
above = s[s > s[1960]]
first_above = int([y for y in s.index if y > 1994 and s[y] > s[1960]][0])  # first return after the slide/low
A("s1.md/s1-income-timeline", "first back above 1960 level", 2010, first_above, fpc)
below_after = [y for y in s.index if y > first_above and s[y] <= s[1960]]
A("s1-income-timeline note", "years back below after 2010", "2011,2013", ",".join(map(str, below_after)), fpc)
stay = max(below_after) + 1
A("home/s1.md", "above 1960 level since", 2014, stay, fpc)
# full series compare chart
c = L.chart("s1-income-timeline")
cs = L.series(c, iso="SEN")
d = max(abs(cs[y] - s[y]) for y in cs.index)
A("s1-income-timeline data", "SEN series 1960-2025 max abs diff", 0, round(d, 2), fpc, tol=0.051)

# ---- growth decomposition ----
gdp = pc.loc["SEN"] * pop.loc["SEN"]
mult = gdp[2025] / gdp[1960]
A("s1.md/s1-growth-decomposition", "real GDP multiple 1960-2025", 7.8, mult, fpc + " x SP.POP.TOTL")
gr, fgr = L.wdi_wide("NY.GDP.MKTP.KD.ZG")
g2 = gr.loc["SEN", 1961:2025].dropna()
mult2 = np.prod(1 + g2 / 100)
A("s1-growth-decomposition note", "compounded growth multiple", 7.79, mult2, fgr, note=f"{len(g2)} years")
A("s1-growth-decomposition note", "multiple from levels", 7.79, mult, fpc)
yrs = 65
A("s1-growth-decomposition note", "GDP % a year", 3.2, (mult ** (1 / yrs) - 1) * 100, fpc)
A("s1-growth-decomposition note", "pop % a year", 2.7, ((p25["SEN"] / pop.loc["SEN", 1960]) ** (1 / yrs) - 1) * 100, fpop)
A("s1.md/s1-growth-decomposition", "GDPpc % a year", 0.5, ((s[2025] / s[1960]) ** (1 / yrs) - 1) * 100, fpc)
cg = L.chart("s1-growth-decomposition")
idx_gdp = gdp / gdp[1960] * 100
d = max(abs(L.series(cg, name="Real GDP")[y] - idx_gdp[y]) for y in range(1960, 2026))
A("s1-growth-decomposition data", "Real GDP index max abs diff", 0, round(d, 2), fpc, tol=0.051)
idx_pop = pop.loc["SEN"] / pop.loc["SEN", 1960] * 100
d = max(abs(L.series(cg, name="Population")[y] - idx_pop[y]) for y in range(1960, 2026))
A("s1-growth-decomposition data", "Population index max abs diff", 0, round(d, 2), fpop, tol=0.051)
idx_pc = s / s[1960] * 100
d = max(abs(L.series(cg, name="Real GDP per person")[y] - idx_pc[y]) for y in range(1960, 2026))
A("s1-growth-decomposition data", "GDPpc index max abs diff", 0, round(d, 2), fpc, tol=0.051)

# ---- phases table ----
ph = L.chart("s1-phases-table")
bounds = [(1960, 1979), (1979, 1993), (1993, 2013), (2013, 2023), (2023, 2025)]
for row, (a, b) in zip(ph["data"]["rows"], bounds):
    n = b - a
    gg = ((gdp[b] / gdp[a]) ** (1 / n) - 1) * 100
    pg = ((pop.loc["SEN", b] / pop.loc["SEN", a]) ** (1 / n) - 1) * 100
    pcg = ((s[b] / s[a]) ** (1 / n) - 1) * 100
    A("s1-phases-table/s1.md", f"{row[0][:12]} GDP g", row[3], gg, fpc)
    A("s1-phases-table/s1.md", f"{row[0][:12]} pop g", row[4], pg, fpop)
    A("s1-phases-table/s1.md/takeaways", f"{row[0][:12]} GDPpc g", row[5], pcg, fpc)
    A("s1-phases-table", f"{row[0][:12]} GDPpc end", row[6], s[b], fpc, tol=0.5)
    A("s1-phases-table", f"{row[0][:12]} GDPpc change %", row[7], (s[b] / s[a] - 1) * 100, fpc)

# ---- peers ----
ssf = pc.loc["SSF"]
A("s1.md/s1-income-peers", "SEN/SSF 1960 %", 99, s[1960] / ssf[1960] * 100, fpc)
A("s1.md/s1-income-peers", "SEN/SSF 2025 %", 98, s[2025] / ssf[2025] * 100, fpc)
A("s1.md/s1-income-peers", "SSF gain 1960-2025 %", 39, (ssf[2025] / ssf[1960] - 1) * 100, fpc)
for iso, v, y0 in [("CIV", 67, 1960), ("GHA", 105, 1960), ("MLI", 82, 1967)]:
    A("s1.md/s1-income-peers", f"{iso} gain %", v, (pc.loc[iso, 2025] / pc.loc[iso, y0] - 1) * 100, fpc)
A("s1-income-peers", "MLI first year", 1967, int(pc.loc["MLI"].dropna().index.min()), fpc)
# West African economies: ECOWAS + WAEMU members per chart switcher (15 others in chart)
cp = L.chart("s1-income-peers")
others = [x["iso3"] for x in cp["data"]["series"] if x["iso3"] not in ("SEN", "SSF")]
with60 = [i for i in others if not math.isnan(pc.loc[i].get(1960, float("nan")))]
more = [i for i in with60 if pc.loc[i, 2025] / pc.loc[i, 1960] > s[2025] / s[1960]]
A("s1.md/s1-income-peers", "other WA with 1960 data", 9, len(with60), fpc, note=",".join(with60))
A("s1.md/s1-income-peers", "of those, gained more", 6, len(more), fpc, note=",".join(more))
mx = 0
for x in cp["data"]["series"]:
    ref = pc.loc[x["iso3"]]
    for xx, yy in zip(x["x"], x["y"]):
        if yy is not None:
            mx = max(mx, abs(yy - ref[xx]))
A("s1-income-peers data", "all series max abs diff", 0, round(mx, 2), fpc, tol=0.051)

# ---- UNDP HDR ----
U = pd.read_csv("data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv", encoding="latin-1")
fU = "data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv"
Uc = U[~U.iso3.str.startswith("ZZ")].set_index("iso3")
ussa = U[U.iso3 == "ZZJ.SSA"].iloc[0]
def urank(col, iso="SEN", high=True, uni=None):
    v = Uc[col].dropna()
    if uni is not None:
        v = v[v.index.isin(uni)]
    return (int(v.rank(ascending=not high, method="min")[iso]), len(v))
A("home/s1/s1-hdi-trend", "HDI 2023", 0.530, Uc.loc["SEN", "hdi_2023"], fU)
A("home/s1/s1-hdi-trend", "SSA HDI 2023", 0.568, ussa["hdi_2023"], fU)
A("home/s1/s1-hdi-trend", "HDI rank world", (169, 193), urank("hdi_2023"), fU)
A("home/s1/s1-hdi-trend", "HDI rank SSA (WB 48)", (27, 48), urank("hdi_2023", uni=ssa), fU)
A("s1-hdi-trend note", "UNDP published rank", 169, Uc.loc["SEN", "hdi_rank_2023"], fU)
# own ranks vs published
v = Uc["hdi_2023"].dropna(); rk = v.rank(ascending=False, method="min")
mism = int((rk != Uc.loc[v.index, "hdi_rank_2023"]).sum())
A("s1-hdi-trend note", "own HDI ranks vs UNDP published, mismatches", 0, mism, fU, tol=0)
A("s1.md/s1-hdi-trend", "HDI 1990", 0.377, Uc.loc["SEN", "hdi_1990"], fU)
A("s1.md/s1-hdi-trend", "HDI change 1990-2023", 0.153, Uc.loc["SEN", "hdi_2023"] - Uc.loc["SEN", "hdi_1990"], fU)
A("s1.md/s1-hdi-trend", "SSA change 1990-2023", 0.163, ussa["hdi_2023"] - ussa["hdi_1990"], fU)
A("s1.md/s1-hdi-trend", "gap 1990", 0.028, ussa["hdi_1990"] - Uc.loc["SEN", "hdi_1990"], fU)
A("s1.md/s1-hdi-trend", "gap 2023", 0.038, ussa["hdi_2023"] - Uc.loc["SEN", "hdi_2023"], fU)
for y, sh in [(1990, (20, 31)), (2000, (27, 40)), (2010, (29, 47)), (2023, (27, 48))]:
    A("s1.md/s1-hdi-trend", f"SSA HDI rank {y}", sh, urank(f"hdi_{y}", uni=ssa), fU)
# chart series vs raw
ch = L.chart("s1-hdi-trend"); mx = 0
for x in ch["data"]["series"]:
    row = ussa if x["iso3"] == "SSA" else Uc.loc[x["iso3"]]
    for xx, yy in zip(x["x"], x["y"]):
        mx = max(mx, abs(yy - row[f"hdi_{xx}"]))
A("s1-hdi-trend data", "all series max abs diff", 0, round(mx, 4), fU, tol=0.0005)
# components
A("s1/s1-human-development-table", "EYS 2023", 9.1, Uc.loc["SEN", "eys_2023"], fU)
A("s1/s1-human-development-table", "SSA EYS", 10.3, ussa["eys_2023"], fU)
A("s1/s1-human-development-table", "EYS rank world", (177, 195), urank("eys_2023"), fU)
A("s1/s1-human-development-table", "EYS rank SSA", (34, 48), urank("eys_2023", uni=ssa), fU)
A("home/s1/s1-human-development-table", "MYS 2023", 2.9, Uc.loc["SEN", "mys_2023"], fU)
A("home/s1/s1-human-development-table", "SSA MYS", 6.2, ussa["mys_2023"], fU)
A("s1/s1-human-development-table", "MYS gap", -3.2, Uc.loc["SEN", "mys_2023"] - ussa["mys_2023"], fU)
A("s1/s1-human-development-table", "EYS gap", -1.2, Uc.loc["SEN", "eys_2023"] - ussa["eys_2023"], fU)
A("s1/s1-human-development-table", "MYS rank world", (185, 193), urank("mys_2023"), fU)
A("s1/s1-human-development-table", "MYS rank SSA", (41, 48), urank("mys_2023", uni=ssa), fU)
A("s1/s1-human-development-table", "UNDP LE 2023", 68.7, Uc.loc["SEN", "le_2023"], fU)
A("s1/s1-human-development-table", "UNDP LE rank world", (138, 195), urank("le_2023"), fU)
A("s1/s1-human-development-table", "UNDP LE rank SSA", (6, 48), urank("le_2023", uni=ssa), fU)
A("s1-human-development-table", "GNIpc 2023", 4202, Uc.loc["SEN", "gnipc_2023"], fU)
A("s1-human-development-table", "SSA GNIpc", 4352, ussa["gnipc_2023"], fU)
A("s1-human-development-table", "GNIpc gap", -150, Uc.loc["SEN", "gnipc_2023"] - ussa["gnipc_2023"], fU)
gnr = urank("gnipc_2023")
A("s1/s1-human-development-table", "GNIpc rank world", (157, 193), gnr, fU)
A("takeaways s1", "GNIpc rank SSA", (19, 48), urank("gnipc_2023", uni=ssa), fU)
hr = urank("hdi_2023")
A("s1/s1-human-development-table", "GNI rank minus HDI rank", -12, gnr[0] - hr[0], fU)
for iso, v in [("CIV", -21), ("GHA", -8), ("MLI", -10)]:
    A("s1.md", f"{iso} GNI rank minus HDI rank", v, urank("gnipc_2023", iso)[0] - urank("hdi_2023", iso)[0], fU)
A("s1.md", "MYS % of regional", 48, Uc.loc["SEN", "mys_2023"] / ussa["mys_2023"] * 100, fU)
A("s1.md", "EYS % of regional", 88, Uc.loc["SEN", "eys_2023"] / ussa["eys_2023"] * 100, fU)

# ---- WDI life expectancy, literacy, enrollment ----
def latest_window(wide, y, w=5):
    sub = wide.loc[:, [c for c in wide.columns if y - w + 1 <= c <= y]]
    return sub.ffill(axis=1).iloc[:, -1]
le, fle = L.wdi_wide("SP.DYN.LE00.IN")
A("home?/s1/s1-life-expectancy", "LE 2024", 68.9, le.loc["SEN", 2024], fle)
A("s1/s1-life-expectancy", "SSF LE 2024", 62.8, le.loc["SSF", 2024], fle)
A("s1/s1-life-expectancy", "LE gap 2024", 6.1, le.loc["SEN", 2024] - le.loc["SSF", 2024], fle)
A("s1/s1-life-expectancy", "LE gap 2000", 6.0, le.loc["SEN", 2000] - le.loc["SSF", 2000], fle)
lw = latest_window(le, 2024)
A("s1/s1-life-expectancy", "LE rank world (window 2020-24)", (161, 217), L.rank(lw, universe=eco), fle)
A("s1/s1-life-expectancy", "LE rank SSA", (6, 48), L.rank(lw, universe=ssa), fle)
A("s1-life-expectancy note", "LE rank world (2024 only)", (161, 217), L.rank(le[2024], universe=eco), fle)
cl = L.chart("s1-life-expectancy"); mx = 0
for x in cl["data"]["series"]:
    for xx, yy in zip(x["x"], x["y"]):
        mx = max(mx, abs(yy - le.loc[x["iso3"], xx]))
A("s1-life-expectancy data", "all series max abs diff", 0, round(mx, 3), fle, tol=0.0051)

lit, flit = L.wdi_wide("SE.ADT.LITR.ZS")
A("s1/s1-human-development-table", "literacy 2023", 50.4, lit.loc["SEN", 2023], flit)
A("s1/s1-human-development-table", "SSF literacy 2023", 68.4, lit.loc["SSF", 2023], flit)
A("s1-human-development-table", "literacy gap (table -18.1)", -18.1, lit.loc["SEN", 2023] - lit.loc["SSF", 2023], flit)
A("s1.md/s1-literacy", "literacy gap 18 points", 18, lit.loc["SSF", 2023] - lit.loc["SEN", 2023], flit)
lw = latest_window(lit, 2023)
A("s1/s1-literacy", "literacy rank world", (101, 108), L.rank(lw, universe=eco), flit)
A("s1/s1-literacy", "literacy rank SSA", (29, 35), L.rank(lw, universe=ssa), flit)
hic = set(L.meta().index[L.meta().income == "High income"])
nh = len(set(lw.dropna().index) & eco & hic)
A("s1.md/s1-literacy note", "high income among 108", 16, nh, flit)
A("s1.md/s1-literacy", "CIV literacy 2021", 50, lit.loc["CIV", 2021], flit, note=f"raw {lit.loc['CIV', 2021]:.3f}")
A("s1.md/s1-literacy", "GHA literacy 2021", 76, lit.loc["GHA", 2021], flit, note=f"raw {lit.loc['GHA', 2021]:.3f}")
mw = lit.loc["MLI", 2019:2023].dropna()
A("s1.md/s1-literacy", "MLI values in 2019-2023", 0, len(mw), flit, tol=0)
A("s1/s1-literacy", "SEN 2011", 51.8, lit.loc["SEN", 2011], flit)
A("s1/s1-literacy", "SEN 2013", 43.5, lit.loc["SEN", 2013], flit)
sv = lit.loc["SEN", 2002:2023].dropna()
A("s1-literacy note", "SEN values 2002-2023", 11, len(sv), flit, tol=0)
cl = L.chart("s1-literacy"); mx = 0
for x in cl["data"]["series"]:
    for xx, yy in zip(x["x"], x["y"]):
        mx = max(mx, abs(yy - lit.loc[x["iso3"], xx]))
A("s1-literacy data", "all series max abs diff", 0, round(mx, 3), flit, tol=0.051)

for ind, y, shown_sen, shown_ssf, rw, rr, lab in [
    ("SE.PRM.ENRR", 2024, 85.3, 97.1, (173, 191), (34, 41), "primary"),
    ("SE.SEC.ENRR", 2023, 44.1, 45.7, (160, 175), (21, 34), "secondary"),
    ("SE.TER.ENRR", 2021, 14.7, 9.3, (129, 153), (11, 27), "tertiary")]:
    w, f = L.wdi_wide(ind)
    A("s1/s1-enrollment", f"{lab} SEN {y}", shown_sen, w.loc["SEN", y], f)
    A("s1/s1-enrollment", f"{lab} SSF {y}", shown_ssf, w.loc["SSF", y], f)
    lwv = latest_window(w, y)
    A("s1/s1-human-development-table", f"{lab} rank world", rw, L.rank(lwv, universe=eco), f)
    A("s1/s1-human-development-table", f"{lab} rank SSA", rr, L.rank(lwv, universe=ssa), f)
    # latest common year
    common = [c for c in w.columns if not math.isnan(w.loc["SEN", c]) and not math.isnan(w.loc["SSF", c])]
    A("s1-enrollment note", f"{lab} latest common year", y, max(common), f, tol=0)
    ce = L.chart("s1-enrollment")
    for x in ce["data"]["series"]:
        k = ["primary", "secondary", "tertiary"].index(lab)
        yy = x["y"][k]
        if x["iso3"] in ("SEN", "SSF"):
            continue
        vv = w.loc[x["iso3"], y - 4:y].dropna()
        der = vv.iloc[-1] if len(vv) else float("nan")
        if yy is None:
            A("s1-enrollment data", f"{lab} {x['iso3']}", "None", "None" if not len(vv) else der, f)
        else:
            A("s1-enrollment data", f"{lab} {x['iso3']}", yy, der, f, note=f"year {vv.index[-1] if len(vv) else '-'}")
    if lab == "secondary":
        A("s1.md", "secondary 2015", 50.5, w.loc["SEN", 2015], f)
        A("s1.md", "secondary 2019", 44.5, w.loc["SEN", 2019], f)
        miss = [c for c in range(2000, 2024) if math.isnan(w.loc["SEN", c])]
        A("s1.md", "secondary missing years", "2003,2007,2009,2016,2017,2018", ",".join(map(str, miss)), f)
    if lab == "primary":
        A("takeaways s1", "primary 2015", 84.9, w.loc["SEN", 2015], f)
        A("takeaways s1", "primary 2019", 83.3, w.loc["SEN", 2019], f)
        miss = [c for c in range(2000, 2025) if math.isnan(w.loc["SEN", c])]
        A("s1.md", "primary missing years (2000-2024)", "2016,2017,2018", ",".join(map(str, miss)), f)
    if lab == "tertiary":
        A("takeaways s1", "SEN tertiary 2024", 15.3, w.loc["SEN", 2024], f)

# ---- event numbers ----
dd = wjson("data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json")
A("s1.md/s1-timeline-events E04", "external debt % GNI 2005", 35, dd.get(2005), "data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json")
A("s1.md/s1-timeline-events E04", "external debt % GNI 2006", 17, dd.get(2006), "data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json")
A("s1.md E11", "growth 2020 %", 1.3, gr.loc["SEN", 2020], fgr)
log.save()
