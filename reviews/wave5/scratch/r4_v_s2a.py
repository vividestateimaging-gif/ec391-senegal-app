"""T5.1 r4 verifier, section 2 part A: macro, poverty, Gini. Independent re-derivation from data/raw."""
import sys, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s2a")
A = log.add
eco, ssa = L.economies(), L.ssa()

gdp, fg = L.wdi_wide("NY.GDP.MKTP.CD")
ppp, fp = L.wdi_wide("NY.GDP.MKTP.PP.CD")
pcu, fpcu = L.wdi_wide("NY.GDP.PCAP.CD")
pcp, fpcp = L.wdi_wide("NY.GDP.PCAP.PP.CD")
kd, fkd = L.wdi_wide("NY.GDP.MKTP.KD")
pckd, fpckd = L.wdi_wide("NY.GDP.PCAP.KD")
gr, fgr = L.wdi_wide("NY.GDP.MKTP.KD.ZG")
fx, ffx = L.wdi_wide("PA.NUS.FCRF")
pop, fpop = L.wdi_wide("SP.POP.TOTL")

A("home/s2/s2-gdp-levels", "GDP 2025 $bn", 37.0, gdp.loc["SEN", 2025] / 1e9, fg)
A("s2/s2-gdp-levels", "GDP 2025/2005", 3.4, gdp.loc["SEN", 2025] / gdp.loc["SEN", 2005], fg)
A("s2/s2-gdp-levels", "GDP PPP 2025 bn", 103.4, ppp.loc["SEN", 2025] / 1e9, fp)
A("s2/s2-gdp-levels", "PPP/USD 2025", 2.8, ppp.loc["SEN", 2025] / gdp.loc["SEN", 2025], fp)
for iso, v, kind in [("CIV", 37, "pct"), ("GHA", 32, "pct"), ("MLI", 1.2, "x")]:
    r = gdp.loc["SEN", 2025] / gdp.loc[iso, 2025]
    A("s2/s2-gdp-peers", f"SEN/{iso} GDP 2025", v, r * 100 if kind == "pct" else r, fg)
g, r = L.rank_pair(gdp[2024])
A("home/s2/s2-gdp-peers", "GDP rank 2024 world", (109, 200), g, fg)
A("home/s2/s2-gdp-peers", "GDP rank 2024 SSA", (14, 46), r, fg)
A("s2-gdp-peers note", "economies with 2025 GDP", 186, len(gdp[2025].dropna().index.intersection(list(eco))), fg, tol=0)
# chart data
mx = 0
for cid, wide, scale in [("s2-gdp-levels", None, 1e9), ("s2-gdp-peers", gdp, 1e9), ("s2-gdp-per-capita-usd", pcu, 1), ("s2-gdp-per-capita-ppp", pcp, 1), ("s2-real-growth", gr, 1)]:
    c = L.chart(cid); mx = 0
    for s in c["data"]["series"]:
        w = wide
        if cid == "s2-gdp-levels":
            w = gdp if "US$" in s["name"] else ppp
        for x, y in zip(s["x"], s["y"]):
            if y is None:
                continue
            ref = w.loc[s["iso3"], x] / scale
            mx = max(mx, abs(y - ref) if cid == "s2-real-growth" else abs(y - ref) / max(1e-9, abs(ref)))
    A(f"{cid} data", "all series max abs diff" if cid == "s2-real-growth" else "all series max rel diff", 0, mx, "WDI", tol=0.0005)

A("home/s2/s2-gdp-per-capita-usd", "GDPpc 2025 $", 1955, pcu.loc["SEN", 2025], fpcu)
A("s2/s2-gdp-per-capita-usd", "SSF GDPpc 2025", 1673, pcu.loc["SSF", 2025], fpcu)
above = [y for y in range(2005, 2026) if pcu.loc["SEN", y] > pcu.loc["SSF", y]]
A("s2/s2-gdp-per-capita-usd", "years SEN above SSF (since 2023)", "2023,2024,2025", ",".join(str(y) for y in above if y >= 2015), fpcu, note=f"all years above: {above}")
g, r = L.rank_pair(pcu[2024])
A("s2-gdp-per-capita-usd", "GDPpc rank world 2024", (168, 200), g, fpcu)
A("s2-gdp-per-capita-usd", "GDPpc rank SSA 2024", (20, 46), r, fpcu)
A("home/s2/s2-gdp-per-capita-ppp", "GDPpc PPP 2025", 5463, pcp.loc["SEN", 2025], fpcp)
A("s2/s2-gdp-per-capita-ppp", "PPP pc % of SSF", 94, pcp.loc["SEN", 2025] / pcp.loc["SSF", 2025] * 100, fpcp)
A("s2/s2-gdp-per-capita-ppp", "above MLI, below CIV and GHA (2025)", "True",
  str(pcp.loc["MLI", 2025] < pcp.loc["SEN", 2025] < min(pcp.loc["CIV", 2025], pcp.loc["GHA", 2025])), fpcp)
g, r = L.rank_pair(pcp[2024])
A("home/s2/s2-gdp-per-capita-ppp", "PPP pc rank world 2024", (160, 195), g, fpcp)
A("home/s2/s2-gdp-per-capita-ppp", "PPP pc rank SSA 2024", (20, 46), r, fpcp)
n25 = pcp[2025].dropna(); n25 = n25[n25.index.isin(eco)]
A("s2-gdp-per-capita-ppp note", "economies with 2025 PPP pc", 185, len(n25), fpcp, tol=0)
miss = [i for i in pcp[2024].dropna().index if i in eco and i not in n25.index]
richer = [i for i in miss if pcp.loc[i, 2024] > pcp.loc["SEN", 2024]]
A("s2-gdp-per-capita-ppp note/takeaways", "of 10 missing 2025, richer", "10/9", f"{len(miss)}/{len(richer)}", fpcp)

def cagr(w, iso, a, b):
    return ((w.loc[iso, b] / w.loc[iso, a]) ** (1 / (b - a)) - 1) * 100
A("home/s2/s2-real-growth", "real growth 2005-25", 4.4, cagr(kd, "SEN", 2005, 2025), fkd)
A("home/s2/s2-real-growth", "SSF real growth 2005-25", 3.5, cagr(kd, "SSF", 2005, 2025), fkd)
A("s2/s2-real-growth", "2005-15", 3.5, cagr(kd, "SEN", 2005, 2015), fkd)
A("s2/s2-real-growth", "2015-25", 5.4, cagr(kd, "SEN", 2015, 2025), fkd)
A("home/s2/s2-real-growth", "per person 2005-25", 1.7, cagr(pckd, "SEN", 2005, 2025), fpckd)
A("s2-macro-ranks", "SSF per person 2005-25", 0.8, cagr(pckd, "SSF", 2005, 2025), fpckd)
A("s2/s2-real-growth", "pop growth 2005-25 'about 2.6'", 2.6, cagr(pop, "SEN", 2005, 2025), fpop)
gs = pd.Series({i: cagr(kd, i, 2005, 2025) for i in kd.index if not (math.isnan(kd.loc[i, 2005]) or math.isnan(kd.loc[i, 2025]))})
g, r = L.rank_pair(gs)
A("home/s2/s2-real-growth", "avg growth rank world", (45, 183), g, fkd)
A("home/s2/s2-real-growth", "avg growth rank SSA", (17, 46), r, fkd)
gps = pd.Series({i: cagr(pckd, i, 2005, 2025) for i in pckd.index if not (math.isnan(pckd.loc[i, 2005]) or math.isnan(pckd.loc[i, 2025]))})
g, r = L.rank_pair(gps)
A("s2/s2-macro-ranks", "per-person growth rank world", (89, 183), g, fpckd)
A("s2/s2-macro-ranks", "per-person growth rank SSA", (21, 46), r, fpckd)
A("s2/s2-macro-ranks", "growth 2025", 6.7, gr.loc["SEN", 2025], fgr)
A("s2-macro-ranks", "SSF growth 2025", 4.1, gr.loc["SSF", 2025], fgr)
g, r = L.rank_pair(gr[2025])
A("s2/s2-macro-ranks", "growth 2025 rank world", (20, 186), g, fgr)
A("s2/s2-macro-ranks", "growth 2025 rank SSA", (7, 46), r, fgr)
# macro-ranks table 2024 values
A("s2-macro-ranks", "GDP 2024 bn", 32.2, gdp.loc["SEN", 2024] / 1e9, fg)
A("s2-macro-ranks", "SSF GDP 2024 bn", 1989.9, gdp.loc["SSF", 2024] / 1e9, fg)
A("s2-macro-ranks", "PPP GDP 2024 bn", 94.3, ppp.loc["SEN", 2024] / 1e9, fp)
A("s2-macro-ranks", "SSF PPP GDP 2024 bn", 7127.9, ppp.loc["SSF", 2024] / 1e9, fp)
g, r = L.rank_pair(ppp[2024])
A("s2-macro-ranks", "PPP GDP rank world", (102, 195), g, fp)
A("s2-macro-ranks", "PPP GDP rank SSA", (14, 46), r, fp)
A("s2-macro-ranks", "GDPpc 2024", 1739, pcu.loc["SEN", 2024], fpcu)
A("s2-macro-ranks", "SSF GDPpc 2024", 1543, pcu.loc["SSF", 2024], fpcu)
A("s2-macro-ranks", "PPP pc 2024", 5097, pcp.loc["SEN", 2024], fpcp)
A("s2-macro-ranks", "SSF PPP pc 2024", 5526, pcp.loc["SSF", 2024], fpcp)
# dollar GDP fell while real grew, and CFA weakened
yrs = [y for y in range(2006, 2026) if gdp.loc["SEN", y] < gdp.loc["SEN", y - 1] and gr.loc["SEN", y] > 0]
A("s2/s2-gdp-levels note", "years USD GDP fell while real grew", "2009,2010,2012,2015", ",".join(map(str, yrs)), fg + " + " + fgr)
dep = [y for y in yrs if fx.loc["SEN", y] > fx.loc["SEN", y - 1]]
A("s2/s2-gdp-levels note", "of those, CFA lost value vs USD", "2009,2010,2012,2015", ",".join(map(str, dep)), ffx)

# ---- poverty $3.00 (current WDI) ----
pv, fpv = L.wdi_wide("SI.POV.DDAY")
A("home/s2/s2-poverty-300", "SEN 2021", 17.9, pv.loc["SEN", 2021], fpv)
A("home/s2/s2-poverty-300", "SSF 2021", 46.2, pv.loc["SSF", 2021], fpv)
A("s2/s2-poverty-300", "SEN 2011", 53.3, pv.loc["SEN", 2011], fpv)
A("s2/s2-poverty-300", "SEN 2018", 19.1, pv.loc["SEN", 2018], fpv)
def latest_from(w, y0=2015):
    sub = w.loc[:, [c for c in w.columns if c >= y0]]
    return sub.ffill(axis=1).iloc[:, -1]
lp = latest_from(pv)
g, r = L.rank(lp, high_best=False, universe=eco), L.rank(lp, high_best=False, universe=ssa)
A("home/s2/s2-poverty-300", "rank world (1=least poor)", (114, 151), g, fpv)
A("home/s2/s2-poverty-300", "rank SSA", (11, 44), r, fpv)
c = L.chart("s2-poverty-300"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - pv.loc[s["iso3"], x]))
A("s2-poverty-300 data", "all series max abs diff", 0, mx, fpv, tol=0.051)

# ---- poverty $2.15 (April 2025 archive) ----
arch = json.load(open("data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json"))["source"]["data"]
fa = "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json"
rows = [(x["variable"][0]["id"], int(x["variable"][1]["value"]), x["value"]) for x in arch if x["value"] is not None]
aw = pd.DataFrame(rows, columns=["iso3", "year", "v"]).pivot(index="iso3", columns="year", values="v")
A("home/s2/s2-poverty-215", "SEN 2021", 9.9, aw.loc["SEN", 2021], fa)
A("home/s2/s2-poverty-215", "SSF 2019 (latest)", 36.7, aw.loc["SSF", 2019], fa, note=f"SSF last year {aw.loc['SSF'].dropna().index.max()}")
A("s2/s2-poverty-215", "SEN 2011", 41.0, aw.loc["SEN", 2011], fa)
A("s2/s2-poverty-215", "SEN 2018", 9.2, aw.loc["SEN", 2018], fa)
la = latest_from(aw)
A("home/s2/s2-poverty-215", "rank world", (102, 140), L.rank(la, high_best=False, universe=eco), fa)
A("home/s2/s2-poverty-215", "rank SSA", (7, 40), L.rank(la, high_best=False, universe=ssa), fa)
c = L.chart("s2-poverty-215"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - aw.loc[s["iso3"], x]))
A("s2-poverty-215 data", "all series max abs diff", 0, mx, fa, tol=0.051)

# ---- Gini ----
gi, fgi = L.wdi_wide("SI.POV.GINI")
A("home/s2/s2-gini", "Gini 2021", 36.2, gi.loc["SEN", 2021], fgi)
A("s2/s2-gini", "Gini 2018", 38.3, gi.loc["SEN", 2018], fgi)
lg = latest_from(gi)
ls = lg[lg.index.isin(ssa)].dropna()
A("home/s2/s2-gini", "SSA median latest from 2015", 38.4, ls.median(), fgi, note=f"n={len(ls)}")
A("s2/s2-gini", "SSA economies with survey from 2015", 44, len(ls), fgi, tol=0)
A("home/s2/s2-gini", "rank world (1=most equal)", (90, 151), L.rank(lg, high_best=False, universe=eco), fgi)
A("home/s2/s2-gini", "rank SSA", (14, 44), L.rank(lg, high_best=False, universe=ssa), fgi)
c = L.chart("s2-gini"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - gi.loc[s["iso3"], x]))
A("s2-gini data", "all series max abs diff", 0, mx, fgi, tol=0.051)
log.save()
