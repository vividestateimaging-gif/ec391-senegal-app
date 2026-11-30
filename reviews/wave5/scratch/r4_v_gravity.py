"""T5.1 r4 verifier, gravity: rebuild the sample independently (BACI clean exporter-importer-year totals, raw BACI country
codes, raw World Bank coordinates, raw WDI GDP) and re-estimate every regression with statsmodels."""
import sys, json, math, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np
import statsmodels.api as sm
from scipy import stats

log = L.Log("grav")
A = log.add
FB = "data/clean/trade_bilateral_totals.parquet (BACI HS02 V202601, raw zip not on disk)"
B = pd.read_parquet("data/clean/trade_bilateral_totals.parquet")
cc = pd.read_csv("data/raw/baci/country_codes_V202601.csv", keep_default_na=False)
code2iso = dict(zip(cc.country_code, cc.country_iso3))
B["exp_iso"] = B.exporter_code.map(code2iso); B["imp_iso"] = B.importer_code.map(code2iso)
A("grav setup", "clean iso3 == raw BACI country codes", "True", str(bool((B.exp_iso == B.exporter_iso3).all() and (B.imp_iso == B.importer_iso3).all())), "country_codes_V202601.csv")
wb = json.load(open("data/raw/worldbank/T1.2_wb_country_metadata.json"))
wb = wb[1] if isinstance(wb, list) else wb
coords = {}
for c in wb:
    try:
        la, lo = float(c["latitude"]), float(c["longitude"])
        if c["region"]["value"].strip() != "Aggregates":
            coords[c["id"]] = (la, lo)
    except (TypeError, ValueError):
        pass
gdp, fg = L.wdi_wide("NY.GDP.MKTP.CD")
def gc(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dl = math.radians(lo2 - lo1); dp = p2 - p1
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))
BORDER = {"MRT", "MLI", "GIN", "GNB", "GMB"}
ECOWAS = {"BEN", "BFA", "CPV", "CIV", "GMB", "GHA", "GIN", "GNB", "LBR", "MLI", "NER", "NGA", "SLE", "TGO"}
WAEMU = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
def panel(exp_iso, y0=2003, y1=2024):
    imp = B[(B.year >= y0) & (B.year <= y1)][["year", "imp_iso"]].drop_duplicates()
    imp = imp[imp.imp_iso != exp_iso]
    x = B[(B.exp_iso == exp_iso) & (B.year >= y0) & (B.year <= y1)].groupby(["year", "imp_iso"]).value_kusd.sum()
    d = imp.set_index(["year", "imp_iso"]).join(x.rename("exports")).reset_index()
    d["exports"] = d.exports.fillna(0.0)
    full = d.copy()
    d["has_coord"] = d.imp_iso.isin(coords.keys())
    d["gdp"] = [gdp.loc[i, y] if (i in gdp.index and y in gdp.columns) else np.nan for i, y in zip(d.imp_iso, d.year)]
    keep = d.has_coord & d.gdp.notna() & (d.gdp > 0)
    o = coords[exp_iso]
    d = d[keep].copy()
    d["dist"] = [gc(o, coords[i]) for i in d.imp_iso]
    d["lgdp"], d["ldist"] = np.log(d.gdp), np.log(d.dist)
    d["border"] = d.imp_iso.isin(BORDER).astype(float) if exp_iso == "SEN" else 0.0
    d["france"] = (d.imp_iso == "FRA").astype(float)
    d["ecowas"] = d.imp_iso.isin(ECOWAS).astype(float)
    d["waemu"] = d.imp_iso.isin(WAEMU).astype(float)
    return d, full
def design(d, cols):
    X = pd.get_dummies(d.year.astype(str), prefix="y", drop_first=True).astype(float)
    X = pd.concat([d[cols].reset_index(drop=True), X.reset_index(drop=True)], axis=1)
    return sm.add_constant(X)
def ols(d, cols, cluster=True):
    dd = d[d.exports > 0].reset_index(drop=True)
    X = design(dd, cols); y = np.log(dd.exports)
    m = sm.OLS(y, X).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.imp_iso)[0]}) if cluster else sm.OLS(y, X).fit(cov_type="HC1")
    return m, dd, X
d, full = panel("SEN")
FW = FB + " ; " + fg + " ; data/raw/worldbank/T1.2_wb_country_metadata.json"
A("gravity-coefficients note", "partners", 201, d.imp_iso.nunique(), FW, tol=0)
A("gravity-coefficients note", "partner-years", 4362, len(d), FW, tol=0)
A("gravity-coefficients note", "zeros", 907, int((d.exports == 0).sum()), FW, tol=0)
A("gravity-coefficients note", "zero share %", 20.8, (d.exports == 0).mean() * 100, FW)
dropped = full[~full.set_index(["year", "imp_iso"]).index.isin(d.set_index(["year", "imp_iso"]).index)]
A("gravity-coefficients note", "dropped partners' share of SEN exports 2003-2024 %", 0.19, dropped.exports.sum() / full.exports.sum() * 100, FW)
cols_full = ["lgdp", "ldist", "border", "france", "ecowas", "waemu"]
mf, ddf, Xf = ols(d, cols_full)
mc, ddc, Xc = ols(d, ["lgdp", "ldist"])
mh = sm.OLS(np.log(ddf.exports), Xf).fit(cov_type="HC1")
A("gravity-coefficients", "OLS N", 3455, int(mf.nobs), FW, tol=0)
A("gravity-coefficients", "OLS partners", 193, ddf.imp_iso.nunique(), FW, tol=0)
_rows = L.chart("gravity-coefficients")["data"]["rows"]
class _R(dict):
    def __getitem__(self, k):
        return [r for r in _rows if r[0].startswith(k)][0]
rows = _R()
def cell(s):
    m = re.match(r"(-?[\d.]+) \(([\d.]+)\)", s); return float(m.group(1)), float(m.group(2))
for key, var in [("log partner", "lgdp"), ("log distance", "ldist"), ("Shares a lan", "border"), ("France, form", "france"), ("ECOWAS membe", "ecowas"), ("WAEMU member", "waemu")]:
    r = rows[key]
    b, se = cell(r[2])
    se_ref = mh.bse[var] if var == "france" else mf.bse[var]
    A("gravity-coefficients OLS full", f"{var} coef", b, mf.params[var], FW)
    A("gravity-coefficients OLS full", f"{var} SE" + (" (HC1)" if var == "france" else " (cluster)"), se, se_ref, FW)
    if var in ("lgdp", "ldist"):
        b2, se2 = cell(r[1])
        A("gravity-coefficients OLS core", f"{var} coef", b2, mc.params[var], FW)
        A("gravity-coefficients OLS core", f"{var} SE", se2, mc.bse[var], FW)
A("gravity-coefficients", "R2 full", 0.45, mf.rsquared, FW)
A("gravity-coefficients", "R2 core", 0.39, mc.rsquared, FW)
# PPML
dd = d.reset_index(drop=True)
Xp = design(dd, cols_full)
pm = sm.GLM(dd.exports, Xp, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.imp_iso)[0]})
pmh = sm.GLM(dd.exports, Xp, family=sm.families.Poisson()).fit(cov_type="HC1")
for key, var in [("log partner", "lgdp"), ("log distance", "ldist"), ("Shares a lan", "border"), ("France, form", "france"), ("ECOWAS membe", "ecowas"), ("WAEMU member", "waemu")]:
    b, se = cell(rows[key][3])
    A("gravity-coefficients PPML", f"{var} coef", b, pm.params[var], FW)
    A("gravity-coefficients PPML", f"{var} SE" + (" (HC1)" if var == "france" else " (cluster)"), se, (pmh.bse[var] if var == "france" else pm.bse[var]), FW)
A("gravity-coefficients PPML", "ECOWAS p (shown 0.14; takeaways 0.1354)", 0.1354, pm.pvalues["ecowas"], FW, tol=0.00005)
A("gravity-coefficients PPML", "distance p (shown 0.06; takeaways 0.0591)", 0.0591, pm.pvalues["ldist"], FW, tol=0.00005)
A("gravity-coefficients PPML", "squared corr fitted vs actual", 0.61, np.corrcoef(dd.exports, pm.fittedvalues)[0, 1] ** 2, FW)
A("gravity-coefficients PPML", "N / partners", "4362/201", f"{int(pm.nobs)}/{dd.imp_iso.nunique()}", FW)
# percent effects and multiples
b = mf.params
for lab, shown, val in [("GDP +10% -> %", 8.2, (1.1 ** b["lgdp"] - 1) * 100), ("distance +10% -> %", -10.5, (1.1 ** b["ldist"] - 1) * 100),
                        ("doubling distance %", -55, (2 ** b["ldist"] - 1) * 100), ("PPML doubling distance %", -35, (2 ** pm.params["ldist"] - 1) * 100),
                        ("border times", 9.5, math.exp(b["border"])), ("PPML border times", 11.9, math.exp(pm.params["border"])),
                        ("France times", 10.0, math.exp(b["france"])), ("PPML France times", 1.5, math.exp(pm.params["france"])),
                        ("ECOWAS times", 13.7, math.exp(b["ecowas"])), ("PPML ECOWAS times", 2.0, math.exp(pm.params["ecowas"])),
                        ("WAEMU times", 4.9, math.exp(b["waemu"])), ("PPML WAEMU times", 5.0, math.exp(pm.params["waemu"])),
                        ("ECOWAS+WAEMU times (shown 68 / 67.7)", 67.7, math.exp(b["ecowas"] + b["waemu"])), ("PPML ECOWAS+WAEMU times", 10, math.exp(pm.params["ecowas"] + pm.params["waemu"])),
                        ("rounded 0.82 -> % (8.1)", 8.1, (1.1 ** 0.82 - 1) * 100),
                        ("full OLS vs Feyrer (2.5x)", 2.5, b["ldist"] / -0.46), ("core vs Feyrer (5.2x)", 5.2, mc.params["ldist"] / -0.46)]:
    A("gravity text", lab, shown, val, FW)
A("gravity-coefficients note", "unrounded GDP / distance coefs", "0.8222/-1.1659", f"{b['lgdp']:.4f}/{b['ldist']:.4f}", FW)
# year by year
by = L.chart("gravity-distance-elasticity-by-year")["data"]["series"]
core_s = dict(zip(by[0]["x"], by[0]["y"])); lo_s = dict(zip(by[1]["x"], by[1]["y"])); hi_s = dict(zip(by[2]["x"], by[2]["y"])); full_s = dict(zip(by[3]["x"], by[3]["y"]))
mx = {"core": 0, "full": 0, "lo": 0, "hi": 0}; ce, fe = {}, {}
for y in range(2003, 2025):
    dy = d[d.year == y]
    pos = dy[dy.exports > 0]
    Xc1 = sm.add_constant(pos[["lgdp", "ldist"]]); m1 = sm.OLS(np.log(pos.exports), Xc1).fit(cov_type="HC1")
    Xf1 = sm.add_constant(pos[cols_full]); m2 = sm.OLS(np.log(pos.exports), Xf1).fit(cov_type="HC1")
    ce[y], fe[y] = m1.params["ldist"], m2.params["ldist"]
    mx["core"] = max(mx["core"], abs(core_s[y] - m1.params["ldist"])); mx["full"] = max(mx["full"], abs(full_s[y] - m2.params["ldist"]))
    ci = (m1.params["ldist"] - 1.96 * m1.bse["ldist"], m1.params["ldist"] + 1.96 * m1.bse["ldist"])   # site uses z = 1.96 (probe: exact z differs by <0.00002)
    mx["lo"] = max(mx["lo"], abs(lo_s[y] - ci[0])); mx["hi"] = max(mx["hi"], abs(hi_s[y] - ci[1]))
for k in mx:
    A("gravity-distance-elasticity-by-year data", f"{k} max abs diff (22 years)", 0, mx[k], FW, tol=0.0005)
ce, fe = pd.Series(ce), pd.Series(fe)
A("gravity-distance-elasticity-by-year", "core min / year", "-2.85/2015", f"{ce.min():.2f}/{ce.idxmin()}", FW)
A("gravity-distance-elasticity-by-year", "core max / year", "-1.86/2008", f"{ce.max():.2f}/{ce.idxmax()}", FW)
A("gravity-distance-elasticity-by-year", "core yearly average", -2.41, ce.mean(), FW)
A("gravity-distance-elasticity-by-year", "full yearly average", -1.23, fe.mean(), FW)
# 2024 predicted vs observed
pred = mf.fittedvalues; dd_ = ddf.assign(lpred=pred.values, lobs=np.log(ddf.exports))
d24 = dd_[dd_.year == 2024]
A("gravity-predicted-vs-observed", "2024 partners", 157, len(d24), FW, tol=0)
A("gravity-predicted-vs-observed", "2024 squared corr", 0.45, np.corrcoef(d24.lobs, d24.lpred)[0, 1] ** 2, FW)
ratio = np.exp(d24.lobs - d24.lpred)
A("gravity-predicted-vs-observed", "partners >10x above", 34, int((ratio > 10).sum()), FW, tol=0)
A("gravity-predicted-vs-observed", "partners >10x below", 30, int((ratio < 0.1).sum()), FW, tol=0)
r24 = dict(zip(d24.imp_iso, ratio))
for iso, v in [("MLI", 1.6), ("CHN", 64.0), ("IND", 119.0)]:
    A("gravity-predicted-vs-observed", f"{iso} 2024 ratio", v, r24[iso], FW)
pv = L.chart("gravity-predicted-vs-observed")["data"]["series"][0]
mxp = max(abs(px - math.exp(r) / 1000) - max(0.00005, 0.0005 * math.exp(r) / 1000) for px, r in zip(pv["x"], [d24.set_index("imp_iso").lpred[i] for i in pv["label"]]))  # excess over display rounding (4 dp or 4 sig. digits)
mxo = max(abs(oy - d24.set_index("imp_iso").exports[i] / 1000) for oy, i in zip(pv["y"], pv["label"]))
A("gravity-predicted-vs-observed data", "predicted: max excess over display rounding (157 points)", 0, max(mxp, 0.0), FW, tol=0.000001)
A("gravity-predicted-vs-observed data", "observed max abs diff USD m", 0, mxo, FW, tol=0.0005)
# product shares 2024 (HS6 clean file)
H = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
HX = H[H.flow == "export"]
def share(iso, y0, y1, hs2):
    h = HX[(HX.partner_iso3 == iso) & (HX.year >= y0) & (HX.year <= y1)]
    return h[h.hs2 == hs2].value_kusd.sum() / h.value_kusd.sum() * 100
A("gravity-predicted-vs-observed", "MLI 2024 HS27 share %", 61, share("MLI", 2024, 2024, "27"), "data/clean/trade_sen_hs6.parquet")
A("gravity-predicted-vs-observed", "CHN 2024 HS27 share %", 57, share("CHN", 2024, 2024, "27"), "data/clean/trade_sen_hs6.parquet")
A("gravity-predicted-vs-observed", "IND 2024 HS28 share %", 67, share("IND", 2024, 2024, "28"), "data/clean/trade_sen_hs6.parquet")
# distance scatter 2024
s24 = d[(d.year == 2024) & (d.exports > 0)]
ms = sm.OLS(np.log(s24.exports), sm.add_constant(s24[["ldist"]])).fit(cov_type="HC1")
A("gravity-distance-scatter", "2024 slope", -1.81, ms.params["ldist"], FW)
A("gravity-distance-scatter", "2024 slope HC1 SE", 0.34, ms.bse["ldist"], FW)
A("gravity-distance-scatter", "2024 R2 distance only", 0.11, ms.rsquared, FW)
near = s24.sort_values("dist").imp_iso.head(5).tolist()
A("gravity-distance-scatter", "five nearest partners", "GMB,GNB,MRT,CPV,GIN", ",".join(near), FW)
A("gravity-distance-scatter", "ECOWAS share of partners' GDP %", 0.5, s24[s24.ecowas == 1].gdp.sum() / s24.gdp.sum() * 100, FW)
A("gravity-distance-scatter", "ECOWAS share of exports %", 33, s24[s24.ecowas == 1].exports.sum() / s24.exports.sum() * 100, FW)
sc = L.chart("gravity-distance-scatter")["data"]["series"]
mxd = 0
for s_ in sc[:2]:
    for xk, yv, lab in zip(s_["x"], s_["y"], s_["label"]):
        r = s24.set_index("imp_iso").loc[lab]
        mxd = max(mxd, abs(xk - r.dist) / r.dist)
A("gravity-distance-scatter data", "distance max rel diff (157 points)", 0, mxd, FW, tol=0.0005)
# residuals 2020-2024 (pooled models, window mean of log ratio)
dc = ddc.assign(lr=np.log(ddc.exports) - mc.fittedvalues.values)
dfl = ddf.assign(lr=np.log(ddf.exports) - mf.fittedvalues.values)
w = dc[(dc.year >= 2020) & (dc.year <= 2024)]
cnt = w.groupby("imp_iso").size(); tot = w.groupby("imp_iso").exports.sum()
top = tot[cnt[cnt >= 3].index].sort_values(ascending=False).head(20)
rc = np.exp(w.groupby("imp_iso").lr.mean()); rf = np.exp(dfl[(dfl.year >= 2020) & (dfl.year <= 2024)].groupby("imp_iso").lr.mean())
rs = L.chart("gravity-partner-residuals")["data"]["series"]
A("gravity-partner-residuals", "top-20 set", ",".join(sorted(rs[0]["x"])), ",".join(sorted(top.index)), FW)
mx1 = max(abs(v - rc[i]) / rc[i] for i, v in zip(rs[0]["x"], rs[0]["y"]))
mx2 = max(abs(v - rf[i]) / max(rf[i], 1.0) for i, v in zip(rs[1]["x"], rs[1]["y"]))  # shown to 3 dp
A("gravity-partner-residuals data", "core ratio max rel diff (20)", 0, mx1, FW, tol=0.0005)
A("gravity-partner-residuals data", "full ratio max rel diff (20)", 0, mx2, FW, tol=0.0005)
for iso, v in [("AUS", 403), ("IND", 185), ("ARE", 93), ("CHE", 68), ("MLI", 86), ("CIV", 17.6), ("BFA", 14.3)]:
    A("gravity-partner-residuals", f"{iso} core ratio", v, rc[iso], FW)
for iso, v in [("MLI", 1.5), ("CIV", 1.5), ("BFA", 1.3)]:
    A("gravity-partner-residuals", f"{iso} full ratio", v, rf[iso], FW)
A("gravity-partner-residuals", "top-20 window exports USD m (max abs diff)", 0, max(abs(e - tot[i] / 1000) for i, e in zip(rs[0]["x"], rs[0]["exports_musd_window"])), FW, tol=0.05)
for iso, hs, v in [("AUS", "71", 98), ("IND", "28", 76), ("ARE", "71", 96), ("CHE", "71", 95)]:
    A("gravity-partner-residuals", f"{iso} 2020-24 HS{hs} share %", v, share(iso, 2020, 2024, hs), "data/clean/trade_sen_hs6.parquet")
ms_ = [abs(s - share(i, 2020, 2024, re.search(r"HS (\d\d)", p).group(1))) for i, p, s in zip(rs[0]["x"], rs[0]["main_product"], rs[0]["main_product_share_pct"])]
A("gravity-partner-residuals data", "main product share max abs diff (20)", 0, max(ms_), "data/clean/trade_sen_hs6.parquet", tol=0.05)
# peers
for iso, shown in [("CIV", (-2.65, 0.24, 1.07, 0.50, 3466)), ("GHA", (-2.32, 0.19, 1.32, 0.56, 3347)), ("MLI", (-1.56, 0.32, 0.93, 0.33, 2861)), ("SEN", (-2.37, 0.21, 0.77, 0.39, 3455))]:
    dp_, _ = panel(iso)
    m, ddp, _ = ols(dp_, ["lgdp", "ldist"])
    A("gravity-peer-distance-elasticity", f"{iso} distance", shown[0], m.params["ldist"], FW)
    A("gravity-peer-distance-elasticity", f"{iso} SE", shown[1], m.bse["ldist"], FW)
    A("gravity-peer-distance-elasticity", f"{iso} GDP", shown[2], m.params["lgdp"], FW)
    A("gravity-peer-distance-elasticity", f"{iso} R2", shown[3], m.rsquared, FW)
    A("gravity-peer-distance-elasticity", f"{iso} N", shown[4], int(m.nobs), FW, tol=0)
    ci = m.conf_int().loc["ldist"]
    s_ = [x for x in L.chart("gravity-peer-distance-elasticity")["data"]["series"] if x.get("iso3") == iso][0]
    A("gravity-peer-distance-elasticity data", f"{iso} CI low", s_["ci_low"][0], ci[0], FW, tol=0.0006)
    A("gravity-peer-distance-elasticity data", f"{iso} CI high", s_["ci_high"][0], ci[1], FW, tol=0.0006)
# coordinate caveat: Mali point vs Bamako; CIV point
A("gravity note", "SEN capital coordinates (Dakar) used", "present", "present" if "SEN" in coords else "missing", "WB metadata")
log.save()
