"""r5 gravity: re-estimate the gravity table independently.
Exports: BACI clean trade_bilateral_totals.parquet (Senegal as exporter, every BACI importer each year, zeros filled).
GDP: raw WDI bulk NY.GDP.MKTP.CD. Coordinates: raw World Bank API country list data/raw/wdi/country_metadata.json."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
import statsmodels.api as sm  # noqa: E402

L = Log("gravity")
meta = json.load(open(os.path.join(RAW, "wdi", "country_metadata.json")))[1]
coord = {e["id"]: (float(e["latitude"]), float(e["longitude"])) for e in meta if e["region"]["id"] != "NA" and e["latitude"] and e["longitude"]}
dak = coord["SEN"]


def gc(a, b, R=6371.0):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(h))


bt = pd.read_parquet(os.path.join(CLEAN, "trade_bilateral_totals.parquet"))
bt = bt[(bt.year >= 2003) & (bt.year <= 2024)]
imp = bt[bt.value_kusd > 0].groupby(["year", "importer_iso3"]).size().reset_index()[["year", "importer_iso3"]]
imp = imp[imp.importer_iso3 != "SEN"]
sx = bt[bt.exporter_iso3 == "SEN"].groupby(["year", "importer_iso3"]).value_kusd.sum()
panel = imp.rename(columns={"importer_iso3": "iso"})
panel["x"] = [sx.get((y, i), 0.0) for y, i in zip(panel.year, panel.iso)]
gdp = wdi("NY.GDP.MKTP.CD")
gd = {(r.iso3, r.year): r.value for r in gdp.itertuples()}
panel["gdp"] = [gd.get((i, y)) for y, i in zip(panel.year, panel.iso)]
panel["has_c"] = panel.iso.isin(coord)
tot_x = panel.x.sum()
keep = panel[panel.has_c & panel.gdp.notna()].copy()
dropped = 100 * (1 - keep.x.sum() / tot_x)
keep["dist"] = [gc(dak, coord[i]) for i in keep.iso]
BORDER = {"MRT", "MLI", "GIN", "GNB", "GMB"}
WAEMU = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
ECOWAS = WAEMU | {"CPV", "GHA", "GIN", "GMB", "LBR", "NGA", "SLE"}
keep["border"] = keep.iso.isin(BORDER).astype(float)
keep["fra"] = (keep.iso == "FRA").astype(float)
keep["ecowas"] = keep.iso.isin(ECOWAS).astype(float)
keep["waemu"] = keep.iso.isin(WAEMU).astype(float)
keep["lgdp"] = np.log(keep.gdp)
keep["ldist"] = np.log(keep.dist)
yd = pd.get_dummies(keep.year, prefix="y", drop_first=True).astype(float)
nz = int((keep.x == 0).sum())
L.add("gravity-coefficients note / sample: 201 partners, 4362 partner-years, 907 (21%) zeros, 0.19% of exports dropped", "201, 4362, 907 (21%), 0.19%",
      f"{keep.iso.nunique()}, {len(keep)}, {nz} ({100*nz/len(keep):.1f}%), {dropped:.2f}%", "BACI clean bilateral totals + wdi GDP + WB API coordinates",
      keep.iso.nunique() == 201 and len(keep) == 4362 and nz == 907 and close(0.19, dropped, dec=2))
pos = keep[keep.x > 0].copy()
ypos = yd.loc[pos.index]


def ols(cols, df, ydum):
    X = sm.add_constant(pd.concat([df[cols], ydum], axis=1))
    m = sm.OLS(np.log(df.x), X).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(df.iso)[0]})
    mh = sm.OLS(np.log(df.x), X).fit(cov_type="HC1")
    return m, mh


m1, _ = ols(["lgdp", "ldist"], pos, ypos)
m2, m2h = ols(["lgdp", "ldist", "border", "fra", "ecowas", "waemu"], pos, ypos)
Xp = sm.add_constant(pd.concat([keep[["lgdp", "ldist", "border", "fra", "ecowas", "waemu"]], yd], axis=1))
pp = sm.GLM(keep.x, Xp, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(keep.iso)[0]})
pph = sm.GLM(keep.x, Xp, family=sm.families.Poisson()).fit(cov_type="HC1")
r2p = np.corrcoef(pp.fittedvalues, keep.x)[0, 1] ** 2


def fmt(m, k, se_m=None):
    b = m.params[k]; se = (se_m or m).bse[k]; p = (se_m or m).pvalues[k]
    st = "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.1 else f", p = {p:.2f}"
    return f"{b:.2f} ({se:.2f}){st}"


c = chart("gravity-coefficients")
rows = {r[0][:12]: r for r in c["data"]["rows"]}
der = {
    "log partner": (fmt(m1, "lgdp"), fmt(m2, "lgdp"), fmt(pp, "lgdp")),
    "log distance": (fmt(m1, "ldist"), fmt(m2, "ldist"), fmt(pp, "ldist")),
    "Shares a lan": ("", fmt(m2, "border"), fmt(pp, "border")),
    "France, form": ("", fmt(m2, "fra", m2h), fmt(pp, "fra", pph)),
    "ECOWAS membe": ("", fmt(m2, "ecowas"), fmt(pp, "ecowas")),
    "WAEMU member": ("", fmt(m2, "waemu"), fmt(pp, "waemu")),
}
for k, d in der.items():
    r = [row for row in c["data"]["rows"] if row[0].startswith(k)][0]
    shown = (r[1], r[2], r[3].replace(" ", " "))
    L.add(f"gravity-coefficients / {r[0][:60]}", shown, d, "re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1)",
          tuple(s.replace(" ", "") for s in shown) == tuple(x.replace(" ", "") for x in d))
L.add("gravity-coefficients / observations, partners, R squared", "3455/3455/4362; 193/193/201; 0.39/0.45/0.61",
      f"{int(m1.nobs)}/{int(m2.nobs)}/{int(pp.nobs)}; {pos.iso.nunique()}/{pos.iso.nunique()}/{keep.iso.nunique()}; {m1.rsquared:.2f}/{m2.rsquared:.2f}/{r2p:.2f}", "re-estimated",
      (int(m1.nobs), int(m2.nobs), int(pp.nobs)) == (3455, 3455, 4362) and pos.iso.nunique() == 193 and close(0.39, m1.rsquared, dec=2) and close(0.45, m2.rsquared, dec=2) and close(0.61, r2p, dec=2))
b, d_ = m2.params["lgdp"], m2.params["ldist"]
L.add("gravity-coefficients takeaway / 8.2%, -10.5%, doubling -55%, exp: 9.47, 10.00, 13.71, 4.94, 67.7; PPML border ~12x, WAEMU ~5x; 2.5 x Feyrer's -0.46",
      "8.2, -10.5, -55, 9.47, 10.00, 13.71, 4.94, 67.7, 12, 5, 2.5",
      f"{100*(1.1**b-1):.2f}, {100*(1.1**d_-1):.2f}, {100*(2**d_-1):.1f}, {np.exp(m2.params['border']):.2f}, {np.exp(m2.params['fra']):.2f}, {np.exp(m2.params['ecowas']):.2f}, {np.exp(m2.params['waemu']):.2f}, "
      f"{np.exp(m2.params['ecowas']+m2.params['waemu']):.1f}, {np.exp(pp.params['border']):.1f}, {np.exp(pp.params['waemu']):.1f}, {d_/-0.46:.2f}", "re-estimated",
      close(8.2, 100 * (1.1 ** b - 1), dec=1) and close(-10.5, 100 * (1.1 ** d_ - 1), dec=1) and close(-55, 100 * (2 ** d_ - 1), dec=0) and close(9.47, np.exp(m2.params["border"]), dec=2)
      and close(10.0, np.exp(m2.params["fra"]), dec=1) and close(13.71, np.exp(m2.params["ecowas"]), dec=2) and close(4.94, np.exp(m2.params["waemu"]), dec=2)
      and close(67.7, np.exp(m2.params["ecowas"] + m2.params["waemu"]), dec=1) and close(12, np.exp(pp.params["border"]), dec=0) and close(5, np.exp(pp.params["waemu"]), dec=0) and close(2.5, d_ / -0.46, dec=1),
      "-1.12, -1.46 (class slide 8) and Feyrer -0.46 (slide 27) are class figures, not data, not re-derived")
json.dump({"keep": keep[["year", "iso", "x", "gdp", "dist", "border", "fra", "ecowas", "waemu"]].to_dict("list"),
           "m2": m2.params.to_dict(), "pp": pp.params.to_dict()}, open(os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_gravity_panel.json"), "w"))
L.dump()
