"""Gravity: independent re-estimation from data/raw: BACI (our aggregate of the raw zip), WDI GDP, WB country metadata
(capital coordinates). OLS (log exports, year FE, partner-clustered SE; France HC1) and PPML (Poisson GLM, year FE)."""
import sys, os, json, re, zipfile, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
import statsmodels.api as sm
import statsmodels.formula.api as smf

R = Results("gravity")
ECON = economies(); SSA = ssa(); M = meta()
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
codes = pd.read_csv(Z.open("country_codes.csv"), keep_default_na=False, dtype={"country_code": int})
C2I = dict(zip(codes.country_code, codes.country_iso3))
bil = pd.read_csv(Z.open("bil.csv")); bil["ei"] = bil.i.map(C2I); bil["ij"] = bil.j.map(C2I)
gdp = wdi("NY.GDP.MKTP.CD").pivot(index="iso3", columns="year", values="value")
FB = "data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_metadata.json"
M["lat"] = pd.to_numeric(M.lat, errors="coerce"); M["lon"] = pd.to_numeric(M.lon, errors="coerce")
COORD = {r.iso3: (r.lat, r.lon) for r in M.itertuples() if pd.notna(r.lat) and pd.notna(r.lon) and not r.is_agg}
def hav(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2); dl = math.radians(lo2 - lo1); dp = p2 - p1
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))
BORDER = {"MRT", "MLI", "GIN", "GNB", "GMB"}
ECO = {"BEN", "BFA", "CIV", "CPV", "GHA", "GIN", "GMB", "GNB", "LBR", "MLI", "NER", "NGA", "SLE", "TGO"}
WAE = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
def sample(exp_iso):
    ex_code = [c for c, i in C2I.items() if i == exp_iso][0]
    imp = bil.groupby(["year", "ij"]).v.sum().reset_index()
    flows = bil[bil.i == ex_code].groupby(["year", "ij"]).v.sum()
    rows = []; drop_v = 0.0; tot_v = 0.0; nocoord = set(); nocoord_v = 0.0
    for _, r in imp.iterrows():
        y, p = int(r.year), r.ij
        if p == exp_iso or y < 2003:
            continue
        v = float(flows.get((y, p), 0.0))
        tot_v += v
        g = gdp.loc[p].get(y, np.nan) if p in gdp.index else np.nan
        if p not in COORD:
            nocoord.add(p); nocoord_v += v
        if p not in COORD or pd.isna(g):
            drop_v += v; continue
        rows.append({"year": y, "p": p, "v": v, "gdp": g, "dist": hav(COORD[exp_iso], COORD[p]), "border": int(p in BORDER), "fra": int(p == "FRA"),
                     "eco": int(p in ECO), "wae": int(p in WAE)})
    d = pd.DataFrame(rows)
    d["lgdp"] = np.log(d.gdp); d["ldist"] = np.log(d.dist)
    return d, drop_v / tot_v * 100, nocoord, nocoord_v / tot_v * 100
d, drop_pct, nocoord, nocoord_pct = sample("SEN")
pos = d[d.v > 0].copy(); pos["lv"] = np.log(pos.v)
R.num("gravity-coefficients / gravity.md", "Partner-years (PPML sample)", 4362, len(d), FB); R.num("gravity.md", "Partners (PPML)", 201, d.p.nunique(), FB)
R.num("gravity.md", "Zero partner-years", 907, int((d.v == 0).sum()), FB); R.num("gravity.md", "Zero share %", 20.8, (d.v == 0).mean() * 100, FB)
R.num("gravity-coefficients", "Positive partner-years (OLS)", 3455, len(pos), FB); R.num("gravity-coefficients", "Partners (OLS)", 193, pos.p.nunique(), FB)
R.num("gravity.md data", "Dropped partners' share of exports %", 0.19, drop_pct, FB)
_ex = bil[(bil.i == 686) & (bil.year >= 2003)].assign(p=lambda q: q.j.map(C2I)); _im = bil[(bil.j == 686) & (bil.year >= 2003)].assign(p=lambda q: q.i.map(C2I))
_tr = pd.concat([_ex, _im]).groupby("p").v.sum(); _noc = _tr[~_tr.index.isin(list(COORD.keys())) & (_tr > 0)]
R.num("gravity.md data", "Partners with any trade (exports or imports) lacking capital coordinates", 14, len(_noc), FB, note=",".join(sorted(_noc.index)) + f"; {len(nocoord)} BACI importer codes lack coordinates in all")
R.num("gravity.md data", "Their share of Senegal's trade (exports + imports) %", 0.15, _noc.sum() / _tr.sum() * 100, FB, note=f"share of exports only: {nocoord_pct:.3f}%")
R.add("gravity.md data", "HKG, ISR, MAC have coordinates but blank capital names in WB metadata", "yes", str({k: (M.set_index('iso3').loc[k, 'capital'], k in COORD) for k in ('HKG', 'ISR', 'MAC')}), "data/raw/wdi/country_metadata.json",
      "match" if all(k in COORD and not str(M.set_index("iso3").loc[k, "capital"]).strip() for k in ("HKG", "ISR", "MAC")) else "MISMATCH")
f_sd = "lv ~ lgdp + ldist + C(year)"; f_full = "lv ~ lgdp + ldist + border + fra + eco + wae + C(year)"
ols_sd = smf.ols(f_sd, pos).fit(cov_type="cluster", cov_kwds={"groups": pos.p.astype("category").cat.codes})
ols_f = smf.ols(f_full, pos).fit(cov_type="cluster", cov_kwds={"groups": pos.p.astype("category").cat.codes})
ols_f_hc = smf.ols(f_full, pos).fit(cov_type="HC1")
ppml = smf.glm("v ~ lgdp + ldist + border + fra + eco + wae + C(year)", d, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": d.p.astype("category").cat.codes})
ppml_hc = smf.glm("v ~ lgdp + ldist + border + fra + eco + wae + C(year)", d, family=sm.families.Poisson()).fit(cov_type="HC1")
c = chart("gravity-coefficients")
def parse(cell):
    m_ = re.match(r"(-?[\d.]+) \(([\d.]+)\)", str(cell))
    return (float(m_.group(1)), float(m_.group(2))) if m_ else None
VARS = {"log partner GDP": "lgdp", "log distance": "ldist", "Shares a land border": "border", "France": "fra", "ECOWAS member": "eco", "WAEMU member": "wae"}
for row in c["data"]["rows"]:
    key = [v for k, v in VARS.items() if row[0].startswith(k)]
    if key:
        k = key[0]
        for colj, mod, hc, lab in [(1, ols_sd, None, "OLS size-distance"), (2, ols_f, ols_f_hc, "OLS full"), (3, ppml, ppml_hc, "PPML full")]:
            pr = parse(row[colj])
            if pr is None:
                continue
            se = (hc if (k == "fra" and hc is not None) else mod).bse[k]
            R.num(f"gravity-coefficients {k}", f"{lab} coef", pr[0], mod.params[k], FB); R.num(f"gravity-coefficients {k}", f"{lab} SE" + (" (HC1)" if k == "fra" else " (clustered)"), pr[1], se, FB)
R.num("gravity-coefficients", "R2 OLS size-distance", 0.39, ols_sd.rsquared, FB); R.num("gravity-coefficients", "R2 OLS full", 0.45, ols_f.rsquared, FB)
R.num("gravity-coefficients", "PPML corr(fitted, actual)^2", 0.61, float(np.corrcoef(ppml.fittedvalues, d.v)[0, 1] ** 2), FB)
R.num("gravity.md", "PPML distance p-value (0.06)", 0.06, ppml.pvalues["ldist"], FB); R.num("gravity.md", "PPML ECOWAS p-value (0.14)", 0.14, ppml.pvalues["eco"], FB)
b = ols_f.params
for lab, v, val in [("GDP 10% effect %", 8.2, (1.1 ** b["lgdp"] - 1) * 100), ("distance 10% effect %", -10.5, (1.1 ** b["ldist"] - 1) * 100), ("doubling distance cut % (OLS)", -55, (2 ** b["ldist"] - 1) * 100),
                    ("doubling distance cut % (PPML)", -35, (2 ** ppml.params["ldist"] - 1) * 100), ("border times (OLS)", 9.5, math.exp(b["border"])), ("border times (PPML)", 11.9, math.exp(ppml.params["border"])),
                    ("France times (OLS)", 10.0, math.exp(b["fra"])), ("France times (PPML)", 1.5, math.exp(ppml.params["fra"])), ("ECOWAS times (OLS)", 13.7, math.exp(b["eco"])), ("ECOWAS times (PPML)", 2.0, math.exp(ppml.params["eco"])),
                    ("WAEMU times (OLS)", 4.9, math.exp(b["wae"])), ("WAEMU times (PPML)", 5.0, math.exp(ppml.params["wae"])), ("ECOWAS+WAEMU times (OLS)", 68, math.exp(b["eco"] + b["wae"])),
                    ("ECOWAS+WAEMU times (PPML)", 10, math.exp(ppml.params["eco"] + ppml.params["wae"]))]:
    R.num("gravity.md / home", lab, v, val, FB, dec=0 if v in (-55, -35, 68, 10) else None)
R.num("gravity.md data note", "unrounded GDP coefficient 0.8222", 0.8222, b["lgdp"], FB); R.num("gravity.md data note", "unrounded distance coefficient -1.1659", -1.1659, b["ldist"], FB)
R.num("gravity-coefficients note", "ECOWAS + WAEMU together 67.7", 67.7, math.exp(b["eco"] + b["wae"]), FB)
# year by year
c = chart("gravity-distance-elasticity-by-year")
yr_sd, yr_f, lo, hi = {}, {}, {}, {}
for y in range(2003, 2025):
    q = pos[pos.year == y]
    m1 = smf.ols("lv ~ lgdp + ldist", q).fit(cov_type="HC1"); m2 = smf.ols("lv ~ lgdp + ldist + border + fra + eco + wae", q).fit(cov_type="HC1")
    m1c = smf.ols("lv ~ lgdp + ldist", q).fit()
    yr_sd[y] = m1.params["ldist"]; yr_f[y] = m2.params["ldist"]
    lo[y] = (m1.params["ldist"] - 1.96 * m1.bse["ldist"], m1c.conf_int().loc["ldist", 0]); hi[y] = (m1.params["ldist"] + 1.96 * m1.bse["ldist"], m1c.conf_int().loc["ldist", 1])
R.ser("gravity-distance-elasticity-by-year", "size and distance only", dict(zip(c["data"]["series"][0]["x"], c["data"]["series"][0]["y"])), yr_sd, FB)
R.ser("gravity-distance-elasticity-by-year", "full model", dict(zip(c["data"]["series"][3]["x"], c["data"]["series"][3]["y"])), yr_f, FB)
for j, D in [(1, lo), (2, hi)]:
    s = c["data"]["series"][j]
    okh = all(close(v_, D[x_][0], dec=2) for x_, v_ in zip(s["x"], s["y"])); okc = all(close(v_, D[x_][1], dec=2) for x_, v_ in zip(s["x"], s["y"]))
    R.add("gravity-distance-elasticity-by-year", s["name"], f"series n={len(s['y'])}", f"HC1 band {'equal' if okh else 'differs'}; classical band {'equal' if okc else 'differs'}", FB, "match" if (okh or okc) else "MISMATCH", points=len(s["y"]))
R.add("gravity.md", "Yearly range -2.85 (2015) to -1.86 (2008)", "-2.85 (2015) / -1.86 (2008)", f"{min(yr_sd.values()):.2f} ({min(yr_sd, key=yr_sd.get)}) / {max(yr_sd.values()):.2f} ({max(yr_sd, key=yr_sd.get)})", FB,
      "match" if (round(min(yr_sd.values()), 2), min(yr_sd, key=yr_sd.get), round(max(yr_sd.values()), 2), max(yr_sd, key=yr_sd.get)) == (-2.85, 2015, -1.86, 2008) else "MISMATCH")
R.num("gravity.md", "Yearly average size-distance", -2.41, float(np.mean(list(yr_sd.values()))), FB); R.num("gravity.md", "Yearly average full", -1.23, float(np.mean(list(yr_f.values()))), FB)
R.num("gravity.md", "Pooled size-distance vs Feyrer -0.46 (ratio)", 5.2, ols_sd.params["ldist"] / -0.46, FB, note="Feyrer -0.46 is a class-slide number")
R.num("gravity.md", "Full OLS vs Feyrer (ratio)", 2.5, b["ldist"] / -0.46, FB)
# predicted vs observed 2024 and scatter
q24 = pos[pos.year == 2024].copy(); q24["pred"] = np.exp(ols_f.predict(q24)); q24["ratio"] = q24.v / q24.pred
R.num("gravity-predicted-vs-observed", "Partners 2024", 157, len(q24), FB)
r2a = float(np.corrcoef(np.log(q24.v), np.log(q24.pred))[0, 1] ** 2); ss = ((np.log(q24.v) - np.log(q24.pred)) ** 2).sum(); st = ((np.log(q24.v) - np.log(q24.v).mean()) ** 2).sum()
R.num("gravity.md", "2024 R2 (corr^2 log obs vs log pred)", 0.45, r2a, FB, note=f"1-SSR/SST = {1 - ss / st:.3f}")
R.num("gravity.md", "Partners >10x above prediction 2024", 34, int((q24.ratio > 10).sum()), FB); R.num("gravity.md", "Partners >10x below prediction 2024", 30, int((q24.ratio < 0.1).sum()), FB)
c = chart("gravity-predicted-vs-observed")
s = c["data"]["series"][0]
pv = {p: (o, pr) for p, o, pr in zip(q24.p, q24.v / 1000, q24.pred / 1000)}
lab2iso = s.get("point_name") or s.get("label")
iso_list = [re.search(r"\(([A-Z]{3})\)", str(nm)).group(1) if re.search(r"\(([A-Z]{3})\)", str(nm)) else None for nm in (s.get("point_name") or [])]
okn = 0; badl = []
for xv, yv, nm in zip(s["x"], s["y"], s.get("point_name") or [None] * len(s["x"])):
    cand = [p for p, (o, pr) in pv.items() if close(yv, o, tol=max(0.006, abs(yv) * 0.005)) and close(xv, pr, tol=max(0.006, abs(xv) * 0.005))]
    if cand:
        okn += 1
    else:
        badl.append(f"{nm}: x {xv} y {yv}")
R.add("gravity-predicted-vs-observed", "Points (predicted x, observed y, US$ m) found among our 2024 fits", f"series n={len(s['x'])}", f"{okn}/{len(s['x'])} found", FB, "match" if okn == len(s["x"]) else "MISMATCH", "; ".join(badl[:5]), points=len(s["x"]))
for iso, v in [("CHN", 64.0), ("IND", 119.0), ("MLI", 1.6)]:
    R.num("gravity.md", f"2024 {iso} observed / predicted", v, float(q24[q24.p == iso].ratio.iloc[0]), FB)
c = chart("gravity-distance-scatter")
m_d = smf.ols("np.log(v) ~ ldist", q24).fit()
R.num("gravity.md / gravity-distance-scatter", "Distance-only R2 2024", 0.11, m_d.rsquared, FB, dec=2); R.num("gravity-distance-scatter", "Fitted slope", -1.81, m_d.params["ldist"], FB)
near5 = list(q24.sort_values("dist").p.iloc[:5])
R.add("gravity.md", "Five nearest partners: GMB, GNB, MRT, CPV, GIN", "GMB,GNB,MRT,CPV,GIN", ",".join(near5), FB, "match" if near5 == ["GMB", "GNB", "MRT", "CPV", "GIN"] else "MISMATCH")
pts = {}
for s in c["data"]["series"][:2]:
    for xv, yv in zip(s["x"], s["y"]):
        pts[(round(xv), round(yv, 2))] = 1
okp = sum(1 for _, r_ in q24.iterrows() if (round(r_.dist), round(r_.v / 1000, 2)) in pts or any(abs(k[0] - r_.dist) <= 1 and abs(k[1] - r_.v / 1000) <= 0.006 for k in pts))
R.add("gravity-distance-scatter", "Points (distance km, exports US$ m) equal our 2024 sample", f"{len(pts)} points", f"{okp}/{len(q24)} of ours found", FB, "match" if okp == len(q24) == len(pts) else "MISMATCH", points=len(pts))
eco_gdp = q24[q24.eco == 1].gdp.sum() / q24.gdp.sum() * 100; eco_x = q24[q24.eco == 1].v.sum() / q24.v.sum() * 100
R.num("gravity.md / home", "ECOWAS share of export-market GDP 2024 %", 0.5, eco_gdp, FB); R.num("gravity.md / home", "ECOWAS share of exports 2024 %", 33, eco_x, FB, dec=0)
# partner residuals 2020-2024
c = chart("gravity-partner-residuals")
w = pos[pos.year.between(2020, 2024)].copy()
w["res_sd"] = w.lv - ols_sd.predict(w); w["res_f"] = w.lv - ols_f.predict(w)
agg = w.groupby("p").agg(v=("v", "sum"), m_sd=("res_sd", "mean"), m_f=("res_f", "mean"))
agg["r_sd"] = np.exp(agg.m_sd); agg["r_f"] = np.exp(agg.m_f)  # geometric mean of yearly observed/predicted ratios, 2020-2024
s0, s1 = c["data"]["series"][0], c["data"]["series"][1]
names0 = s0.get("point_name") or s0["x"]
def iso_of(label):
    m_ = re.search(r"\(([A-Z]{3})\)", str(label))
    if m_:
        return m_.group(1)
    nm = dict(zip(M.name, M.iso3))
    return nm.get(str(label), {"United Arab Emirates": "ARE", "Côte d'Ivoire": "CIV", "Turkiye": "TUR", "Türkiye": "TUR"}.get(str(label)))
der0, der1 = {}, {}
for x_, nm in zip(s0["x"], names0):
    iso = x_ if x_ in agg.index else (iso_of(nm) or iso_of(x_))
    if iso in agg.index:
        der0[x_] = agg.loc[iso, "r_sd"]; der1[x_] = agg.loc[iso, "r_f"]
R.ser("gravity-partner-residuals", "size-distance ratio (sum obs / sum pred, 2020-2024)", dict(zip(s0["x"], s0["y"])), der0, FB, tol=None)
R.ser("gravity-partner-residuals", "full model ratio", dict(zip(s1["x"], s1["y"])), der1, FB)
for iso, v in [("AUS", 403), ("IND", 185), ("ARE", 93), ("CHE", 68), ("MLI", 86), ("CIV", 17.6), ("BFA", 14.3)]:
    R.num("gravity.md", f"{iso} size-distance ratio 2020-2024", v, agg.loc[iso, "r_sd"], FB, dec=0 if v >= 50 else 1)
for iso, v in [("MLI", 1.5), ("CIV", 1.5), ("BFA", 1.3)]:
    R.num("gravity.md", f"{iso} full-model ratio 2020-2024", v, agg.loc[iso, "r_f"], FB)
sen = pd.read_csv(Z.open("sen_rows.csv")); sx = sen[(sen.i == 686) & sen.year.between(2020, 2024)].copy(); sx["hs2"] = sx.k // 10000; sx["p"] = sx.j.map(C2I)
for iso, hs, v in [("AUS", {71}, 98), ("IND", {28}, 76), ("ARE", {71}, 96), ("CHE", {71}, 95)]:
    q = sx[sx.p == iso]
    R.num("gravity.md", f"{iso} main product share 2020-2024 %", v, q[q.hs2.isin(hs)].v.sum() / q.v.sum() * 100, FB, dec=0)
s24 = sen[(sen.i == 686) & (sen.year == 2024)].copy(); s24["hs2"] = s24.k // 10000; s24["p"] = s24.j.map(C2I)
for iso, hs, v in [("CHN", {27}, 57), ("IND", {28}, 67)]:
    q = s24[s24.p == iso]
    R.num("gravity.md", f"2024 {iso} main product share %", v, q[q.hs2.isin(hs)].v.sum() / q.v.sum() * 100, FB, dec=0)
cr = sen[(sen.i == 686) & ((sen.k // 100) == 2709)].groupby("year").v.sum() / 1000
R.num("gravity.md data", "Crude exports 2024 US$ m", 919, cr.get(2024, 0), FB, dec=0); R.num("gravity.md data", "Max crude 2003-2023 US$ m", 34, cr.loc[2003:2023].max(), FB, dec=0)
for lab, v in [("Ramondo world-sample distance elasticity 2000 (slide 8)", -1.12), ("Ramondo world-sample distance elasticity 2024 (slide 8)", -1.46), ("Ramondo GDP elasticities (slide 8)", "0.98 / 1.00"),
               ("Ramondo world-sample R2 2000 / 2024 (slide 8)", "0.77 / 0.63"), ("Feyrer Suez sea-distance estimate (slide 27)", -0.46)]:
    R.add("gravity.md / gravity charts (class benchmark)", lab, v, "", "class slides (not a data/raw file)", "not re-derived", "Lecture number, not data. Cayden can confirm against the slide.")
# peers
c = chart("gravity-peer-distance-elasticity")
for s in c["data"]["series"]:
    iso = s.get("iso3")
    if not iso:
        continue
    dd, *_ = sample(iso); pp = dd[dd.v > 0].copy(); pp["lv"] = np.log(pp.v)
    m_ = smf.ols(f_sd, pp).fit(cov_type="cluster", cov_kwds={"groups": pp.p.astype("category").cat.codes})
    R.num(f"gravity-peer-distance-elasticity {iso}", "distance elasticity", s["y"][0], m_.params["ldist"], FB)
    if "ci_low" in s:
        lo_, hi_ = m_.conf_int().loc["ldist"]
        R.num(f"gravity-peer-distance-elasticity {iso}", "CI low (clustered)", s["ci_low"][0] if isinstance(s["ci_low"], list) else s["ci_low"], lo_, FB)
        R.num(f"gravity-peer-distance-elasticity {iso}", "CI high (clustered)", s["ci_high"][0] if isinstance(s["ci_high"], list) else s["ci_high"], hi_, FB)
R.save()
