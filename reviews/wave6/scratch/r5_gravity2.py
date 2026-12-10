"""r5 gravity 2: yearly elasticities, peers, distance scatter, partner residuals, predicted vs observed."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
import statsmodels.api as sm  # noqa: E402

L = Log("gravity2")
meta = json.load(open(os.path.join(RAW, "wdi", "country_metadata.json")))[1]
coord = {e["id"]: (float(e["latitude"]), float(e["longitude"])) for e in meta if e["region"]["id"] != "NA" and e["latitude"] and e["longitude"]}


def gc(a, b, R=6371.0):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(h))


bt = pd.read_parquet(os.path.join(CLEAN, "trade_bilateral_totals.parquet"))
bt = bt[(bt.year >= 2003) & (bt.year <= 2024)]
gdp = wdi("NY.GDP.MKTP.CD")
gd = {(r.iso3, r.year): r.value for r in gdp.itertuples()}
BORDER = {"MRT", "MLI", "GIN", "GNB", "GMB"}
WAEMU = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
ECOWAS = WAEMU | {"CPV", "GHA", "GIN", "GMB", "LBR", "NGA", "SLE"}
imp = bt[bt.value_kusd > 0].groupby(["year", "importer_iso3"]).size().reset_index()[["year", "importer_iso3"]]


def panel(exp_iso):
    p = imp[imp.importer_iso3 != exp_iso].rename(columns={"importer_iso3": "iso"}).copy()
    sx = bt[bt.exporter_iso3 == exp_iso].groupby(["year", "importer_iso3"]).value_kusd.sum()
    p["x"] = [sx.get((y, i), 0.0) for y, i in zip(p.year, p.iso)]
    p["gdp"] = [gd.get((i, y)) for y, i in zip(p.year, p.iso)]
    p = p[p.iso.isin(coord) & p.gdp.notna()].copy()
    p["dist"] = [gc(coord[exp_iso], coord[i]) for i in p.iso]
    p["lgdp"], p["ldist"] = np.log(p.gdp), np.log(p.dist)
    p["border"] = p.iso.isin(BORDER).astype(float); p["fra"] = (p.iso == "FRA").astype(float)
    p["ecowas"] = p.iso.isin(ECOWAS).astype(float); p["waemu"] = p.iso.isin(WAEMU).astype(float)
    return p


sen = panel("SEN")
pos = sen[sen.x > 0].copy()
# yearly cross sections, HC1
core, full = {}, {}
for y, g in pos.groupby("year"):
    m = sm.OLS(np.log(g.x), sm.add_constant(g[["lgdp", "ldist"]])).fit(cov_type="HC1")
    core[int(y)] = (m.params["ldist"], m.params["ldist"] - 1.96 * m.bse["ldist"], m.params["ldist"] + 1.96 * m.bse["ldist"])
    cols = ["lgdp", "ldist", "border", "fra", "ecowas", "waemu"]
    cols = [c_ for c_ in cols if g[c_].std() > 0 or c_ in ("lgdp", "ldist")]
    f = sm.OLS(np.log(g.x), sm.add_constant(g[cols])).fit(cov_type="HC1")
    full[int(y)] = f.params["ldist"]
c = chart("gravity-distance-elasticity-by-year")
refs = {"Senegal, size and distance only (comparable to class slide 8)": {y: v[0] for y, v in core.items()}, "95% band, lower": {y: v[1] for y, v in core.items()},
        "95% band, upper": {y: v[2] for y, v in core.items()}, "Senegal, full model (border, France, ECOWAS, WAEMU added)": full}
for s in c["data"]["series"]:
    if s["name"] in refs:
        compare_series(L, "gravity-distance-elasticity-by-year", s, refs[s["name"]], 3, raw="re-estimated yearly OLS, HC1")
cv = [v[0] for v in core.values()]
L.add("gravity-distance-elasticity-by-year takeaway / range -2.85 to -1.86; yearly mean core -2.41, full -1.23; 5.2 x Feyrer", "-2.85, -1.86, -2.41, -1.23, 5.2",
      f"{min(cv):.3f}, {max(cv):.3f}, {np.mean(cv):.3f}, {np.mean(list(full.values())):.3f}, {2.37/0.46:.2f}", "re-estimated",
      close(-2.85, min(cv), dec=2) and close(-1.86, max(cv), dec=2) and close(-2.41, np.mean(cv), dec=2) and close(-1.23, np.mean(list(full.values())), dec=2) and close(5.2, 2.37 / 0.46, dec=1))
# peers
c = chart("gravity-peer-distance-elasticity")
res = {}
for iso in ("SEN", "CIV", "GHA", "MLI"):
    p = panel(iso)
    q = p[p.x > 0]
    yd = pd.get_dummies(q.year, prefix="y", drop_first=True).astype(float)
    m = sm.OLS(np.log(q.x), sm.add_constant(pd.concat([q[["lgdp", "ldist"]], yd], axis=1))).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(q.iso)[0]})
    b, se = m.params["ldist"], m.bse["ldist"]
    res[iso] = (round(b, 3), round(se, 2), round(b - 1.96 * se, 2), round(b + 1.96 * se, 2), round(m.params["lgdp"], 2), round(m.rsquared, 2), int(m.nobs))
bad = []
for s in c["data"]["series"]:
    if s.get("iso3") in res and not close(s["y"][0], res[s["iso3"]][0], dec=3):
        bad.append((s["iso3"], s["y"][0], res[s["iso3"]][0]))
L.add("gravity-peer-distance-elasticity / bars SEN, CIV, GHA, MLI", "-2.374, -2.647, -2.321, -1.562", bad or {k: v[0] for k, v in res.items()}, "re-estimated (each country as exporter, clustered SE)", not bad)
exp_n = {"SEN": (-2.37, 0.21, -2.78, -1.96, 0.77, 0.39, 3455), "CIV": (-2.65, 0.24, -3.12, -2.18, 1.07, 0.50, 3466), "GHA": (-2.32, 0.19, -2.69, -1.95, 1.32, 0.56, 3347), "MLI": (-1.56, 0.32, -2.18, -0.94, 0.93, 0.33, 2861)}
ok = all(all(close(a, b, dec=2) for a, b in zip(exp_n[k][:6], res[k][:6])) and exp_n[k][6] == res[k][6] for k in exp_n)
L.add("gravity-peer-distance-elasticity note / SE, 95% CI, GDP elasticity, R2, N per exporter", exp_n, res, "re-estimated", ok)
cm = {e["id"]: e for e in meta}
L.add("gravity-peer-distance-elasticity note / CIV point labelled Yamoussoukro sits at Abidjan; Mali point 115 km from Bamako", "Yamoussoukro label at Abidjan coordinates; 115 km",
      f"CIV capitalCity {cm['CIV']['capitalCity']} at ({cm['CIV']['latitude']}, {cm['CIV']['longitude']}), {gc(coord['CIV'], (5.3364, -4.0267)):.0f} km from Abidjan (5.336, -4.027); "
      f"MLI ({cm['MLI']['latitude']}, {cm['MLI']['longitude']}) is {gc(coord['MLI'], (12.6392, -8.0029)):.0f} km from Bamako (12.639, -8.003)",
      "data/raw/wdi/country_metadata.json (reference city coordinates typed by the checker)", cm["CIV"]["capitalCity"] == "Yamoussoukro" and gc(coord["CIV"], (5.3364, -4.0267)) < 15 and close(115, gc(coord["MLI"], (12.6392, -8.0029)), tol_abs=8),
      "Abidjan and Bamako reference coordinates are the checker's own, used only for this sanity check")
# 2024 scatter
y24 = pos[pos.year == 2024].copy()
c = chart("gravity-distance-scatter")
pts = {}
for s in c["data"]["series"][:2]:
    for iso, xx, yy in zip(s["label"], s["x"], s["y"]):
        pts[iso] = (xx, yy)
bad = [(k, v, round(y24.set_index("iso").dist.get(k, np.nan), 1), round(y24.set_index("iso").x.get(k, np.nan) / 1e3, 4)) for k, v in pts.items()
       if not ((close(v[0], y24.set_index("iso").dist.get(k, np.nan), rel=0.0001) or close(v[0], y24.set_index("iso").dist.get(k, np.nan), tol_abs=0.15)) and close(v[1], y24.set_index("iso").x.get(k, np.nan) / 1e3, dec=3))]
maxd = max(abs(v[0] - y24.set_index("iso").dist.get(k, np.nan)) for k, v in pts.items())
L.add("gravity-distance-scatter / 157 points (distance km, exports US$ m, 2024)", f"{len(pts)} points", bad[:6] or f"all equal (largest distance gap {maxd:.2f} km, an Earth-radius convention)", "re-derived panel", not bad and len(pts) == len(y24) == 157)
m = sm.OLS(np.log(y24.x), sm.add_constant(np.log(y24.dist))).fit(cov_type="HC1")
near = y24.sort_values("dist").iso.head(5).tolist()
ec = y24[y24.iso.isin(ECOWAS)]
L.add("gravity-distance-scatter takeaway+note / R2 11%, slope -1.81 (HC1 0.34), five nearest GMB, GNB, MRT, CPV, GIN; ECOWAS 0.5% of partner GDP, 33% of exports",
      "0.11, -1.81, 0.34, [GMB, GNB, MRT, CPV, GIN], 0.5, 33", f"{m.rsquared:.3f}, {m.params.iloc[1]:.3f}, {m.bse.iloc[1]:.3f}, {near}, {100*ec.gdp.sum()/y24.gdp.sum():.2f}, {100*ec.x.sum()/y24.x.sum():.2f}",
      "re-derived panel", close(0.11, m.rsquared, dec=2) and close(-1.81, m.params.iloc[1], dec=2) and close(0.34, m.bse.iloc[1], dec=2) and near == ["GMB", "GNB", "MRT", "CPV", "GIN"]
      and close(0.5, 100 * ec.gdp.sum() / y24.gdp.sum(), dec=1) and close(33, 100 * ec.x.sum() / y24.x.sum(), dec=0))
# pooled models for predictions
yd = pd.get_dummies(pos.year, prefix="y", drop_first=True).astype(float)
Xc = sm.add_constant(pd.concat([pos[["lgdp", "ldist"]], yd], axis=1))
Xf = sm.add_constant(pd.concat([pos[["lgdp", "ldist", "border", "fra", "ecowas", "waemu"]], yd], axis=1))
mc = sm.OLS(np.log(pos.x), Xc).fit(); mf = sm.OLS(np.log(pos.x), Xf).fit()
pos["res_c"] = np.log(pos.x) - mc.fittedvalues
pos["res_f"] = np.log(pos.x) - mf.fittedvalues
pos["pred_f"] = np.exp(mf.fittedvalues)
w = pos[(pos.year >= 2020) & (pos.year <= 2024)]
agg = w.groupby("iso").agg(tot=("x", "sum"), n=("x", "size"), rc=("res_c", "mean"), rf=("res_f", "mean"))
agg = agg[agg.n >= 3].sort_values("tot", ascending=False).head(20)
c = chart("gravity-partner-residuals")
s1, s2 = c["data"]["series"]
bad = []
for iso, v in zip(s1["x"], s1["y"]):
    if iso not in agg.index or not close(v, np.exp(agg.loc[iso, "rc"]), rel=0.002):
        bad.append(("core", iso, v, round(np.exp(agg.loc[iso, "rc"]), 3) if iso in agg.index else None))
for iso, v in zip(s2["x"], s2["y"]):
    if iso not in agg.index or not close(v, np.exp(agg.loc[iso, "rf"]), rel=0.002):
        bad.append(("full", iso, v, round(np.exp(agg.loc[iso, "rf"]), 3) if iso in agg.index else None))
L.add("gravity-partner-residuals / 20 partners x 2 models (ratio = exp(mean log residual) 2020-2024, top 20 by exports, >=3 positive years)", "40 bars", bad[:6] or f"all equal; same 20 partners: {set(s1['x']) == set(agg.index)}", "re-estimated pooled OLS", not bad and set(s1["x"]) == set(agg.index))
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
hh = hs6[(hs6.flow == "export") & (hs6.year.between(2020, 2024))]
ms = {}
for iso, h2 in (("AUS", ["71"]), ("IND", ["28"]), ("IND", ["28", "29"]), ("ARE", ["71"])):
    g = hh[hh.partner_iso3 == iso]
    ms[f"{iso} {'+'.join(h2)}"] = round(100 * g[g.hs6.str[:2].isin(h2)].value_kusd.sum() / g.value_kusd.sum(), 1)
shown_ms = dict(zip(s1["x"], s1["main_product_share_pct"]))
L.add("gravity-partner-residuals / main product shares 2020-2024: AUS 98.2 (HS 71), IND 76.4 ('HS 28, Inorganic and organic chemicals'), ARE 96.1 (HS 71)", "98.2, 76.4, 96.1",
      ms, "BACI clean trade_sen_hs6.parquet", close(98.2, ms["AUS 71"], dec=1) and close(96.1, ms["ARE 71"], dec=1) and (close(76.4, ms["IND 28"], dec=1) or close(76.4, ms["IND 28+29"], dec=1)),
      "India's 76.4% is HS 28 plus 29 if the HS 28 figure differs; the label reads 'HS 28, Inorganic and organic chemicals'")
L.add("gravity-partner-residuals title / AUS 403x, IND 185x, ARE 93x; MLI 86.0->1.5, CIV 17.6->1.5, BFA 14.3->1.3", "403, 185, 93, 86.0/1.5, 17.6/1.5, 14.3/1.3",
      {k: (round(np.exp(agg.loc[k, "rc"]), 1), round(np.exp(agg.loc[k, "rf"]), 1)) for k in ("AUS", "IND", "ARE", "MLI", "CIV", "BFA")}, "re-estimated",
      close(403, np.exp(agg.loc["AUS", "rc"]), dec=0) and close(185, np.exp(agg.loc["IND", "rc"]), dec=0) and close(93, np.exp(agg.loc["ARE", "rc"]), dec=0)
      and close(86.0, np.exp(agg.loc["MLI", "rc"]), dec=1) and close(1.5, np.exp(agg.loc["MLI", "rf"]), dec=1) and close(17.6, np.exp(agg.loc["CIV", "rc"]), dec=1) and close(1.5, np.exp(agg.loc["CIV", "rf"]), dec=1)
      and close(14.3, np.exp(agg.loc["BFA", "rc"]), dec=1) and close(1.3, np.exp(agg.loc["BFA", "rf"]), dec=1))
# predicted vs observed 2024
p24 = pos[pos.year == 2024]
c = chart("gravity-predicted-vs-observed")
s = c["data"]["series"][0]
bad = [(iso, xx, yy) for iso, xx, yy in zip(s["label"], s["x"], s["y"])
       if not ((close(xx, p24.set_index("iso").pred_f[iso] / 1e3, rel=0.001) or close(xx, p24.set_index("iso").pred_f[iso] / 1e3, dec=4)) and close(yy, p24.set_index("iso").x[iso] / 1e3, dec=3))]
r2 = np.corrcoef(np.log(p24.x), np.log(p24.pred_f))[0, 1] ** 2
ratio = p24.x / p24.pred_f
L.add("gravity-predicted-vs-observed / 157 points (predicted, observed US$ m)", f"{len(s['x'])} points", bad[:6] or "all equal", "re-estimated pooled full OLS incl. 2024 year effect", not bad and len(s["x"]) == 157)
rr = {k: round(ratio[p24.iso == k].iloc[0], 1) for k in ("MLI", "CHN", "IND")}
L.add("gravity-predicted-vs-observed takeaway / R2 0.45; 34 above 10x, 30 below 10x; MLI 1.6x, CHN 64.0x, IND 119.0x", "0.45, 34, 30, 1.6, 64.0, 119.0",
      f"{r2:.3f}, {(ratio > 10).sum()}, {(ratio < 0.1).sum()}, {rr}", "re-estimated", close(0.45, r2, dec=2) and (ratio > 10).sum() == 34 and (ratio < 0.1).sum() == 30
      and close(1.6, rr["MLI"], dec=1) and close(64.0, rr["CHN"], dec=1) and close(119.0, rr["IND"], dec=1))
L.dump()
