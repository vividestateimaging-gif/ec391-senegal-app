"""r5 gravity text: numbers in content/gravity.md and analysis/gravity/takeaways.md beyond the chart checks."""
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
import statsmodels.api as sm  # noqa: E402

L = Log("gravity_text")
g = json.load(open(os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_gravity_panel.json")))
keep = pd.DataFrame(g["keep"])
pp = g["pp"]
L.add("gravity.md L22-26 / PPML: doubling distance -35%, border 11.9x, WAEMU 5.0x", "35, 11.9, 5.0",
      f"{100*(1-2**pp['ldist']):.1f}, {np.exp(pp['border']):.2f}, {np.exp(pp['waemu']):.2f}", "re-estimated PPML (r5_gravity.py)",
      close(35, 100 * (1 - 2 ** pp["ldist"]), dec=0) and close(11.9, np.exp(pp["border"]), dec=1) and close(5.0, np.exp(pp["waemu"]), dec=1))
# PPML p-values and z (cluster by partner)
for c_ in ("lgdp", "ldist", "border", "fra", "ecowas", "waemu"):
    keep[c_] = keep[c_] if c_ in keep else None
keep["lgdp"], keep["ldist"] = np.log(keep.gdp), np.log(keep.dist)
yd = pd.get_dummies(keep.year, prefix="y", drop_first=True).astype(float)
X = sm.add_constant(pd.concat([keep[["lgdp", "ldist", "border", "fra", "ecowas", "waemu"]], yd], axis=1))
m = sm.GLM(keep.x, X, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(keep.iso)[0]})
L.add("gravity takeaways L57 / PPML ECOWAS p 0.1354 (z 1.493); distance p 0.0591 (z -1.887)", "0.1354, 1.493, 0.0591, -1.887",
      f"{m.pvalues['ecowas']:.4f}, {m.tvalues['ecowas']:.3f}, {m.pvalues['ldist']:.4f}, {m.tvalues['ldist']:.3f}", "re-estimated PPML, cluster by partner (statsmodels default correction)",
      close(1.493, m.tvalues["ecowas"], dec=2) and close(-1.887, m.tvalues["ldist"], dec=2) and close(0.135, m.pvalues["ecowas"], tol_abs=0.003) and close(0.0591, m.pvalues["ldist"], tol_abs=0.003),
      "p depends on the small-sample correction (the takeaway says so); z and p compared at that precision")
# crude
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
cr = hs6[(hs6.flow == "export") & (hs6.hs6.str[:4] == "2709")].groupby("year").value_kusd.sum() / 1e3
pre = cr[(cr.index >= 2003) & (cr.index <= 2023)]
L.add("gravity.md L54 + takeaways / crude 919 m (2024) vs at most 34 m a year 2003-2023, small crude in 19 of 21 years", "919, 34, 19 of 21",
      f"{cr[2024]:.1f}, {pre.max():.1f}, {int((pre > 0).sum())} of 21", "BACI clean trade_sen_hs6.parquet", close(919, cr[2024], dec=0) and close(34, pre.max(), dec=0) and int((pre > 0).sum()) == 19)
# merchandise-series gaps
tot = hs6.groupby(["flow", "year"]).value_kusd.sum() * 1e3
tx = {r.year: r.value for r in wdi("TX.VAL.MRCH.CD.WT")[wdi("TX.VAL.MRCH.CD.WT").iso3 == "SEN"].itertuples()}
tm = {r.year: r.value for r in wdi("TM.VAL.MRCH.CD.WT")[wdi("TM.VAL.MRCH.CD.WT").iso3 == "SEN"].itertuples()}
gx = [100 * (tot["export"][y] / tx[y] - 1) for y in range(2003, 2025)]
gm = [100 * (tot["import"][y] / tm[y] - 1) for y in range(2003, 2025)]
L.add("gravity takeaways L49 / vs WDI merchandise 2003-2024: exports +8% (median), imports 13% to 39%", "+8; 13 to 39",
      f"exports median {np.median(gx):.1f} (range {min(gx):.1f} to {max(gx):.1f}); imports {min(gm):.1f} to {max(gm):.1f}", "BACI clean + wdi TX/TM.VAL.MRCH.CD.WT",
      close(8, np.median(gx), dec=0) and close(13, min(gm), dec=0) and close(39, max(gm), dec=0))
# dropped partners (no coordinates or no GDP), share of exports 2003-2024
meta = json.load(open(os.path.join(RAW, "wdi", "country_metadata.json")))[1]
coord = {e["id"] for e in meta if e["region"]["id"] != "NA" and e["latitude"] and e["longitude"]}
bt = pd.read_parquet(os.path.join(CLEAN, "trade_bilateral_totals.parquet"))
sx = bt[(bt.exporter_iso3 == "SEN") & bt.year.between(2003, 2024)]
gd = {(r.iso3, r.year): r.value for r in wdi("NY.GDP.MKTP.CD").itertuples()}
sx = sx.assign(ok=[(i in coord) and (gd.get((i, y)) is not None) for i, y in zip(sx.importer_iso3, sx.year)])
dr = sx[~sx.ok].groupby("importer_name").value_kusd.sum() / sx.value_kusd.sum() * 100
top = dr.sort_values(ascending=False).head(3).round(3).to_dict()
L.add("gravity takeaways L50 / dropped 0.19% of exports; largest Other Asia nes 0.11%, Gibraltar 0.05%", "0.19, 0.11, 0.05", f"{dr.sum():.3f}; {top}", "BACI clean + WB coordinates + WDI GDP",
      close(0.19, dr.sum(), dec=2) and any(close(0.11, v, dec=2) and "Asia" in k for k, v in top.items()) and any(close(0.05, v, dec=2) and "Gibraltar" in k for k, v in top.items()))
# partners without coordinates, share of 2002-2024 trade (exports + imports)
sp = pd.read_csv(os.path.join(CLEAN, "trade_sen_partner_year.csv"))
tt = sp.groupby("partner_iso3").total_trade_kusd.sum()
noc = [k for k in tt.index if k not in coord and tt[k] > 0]
L.add("gravity.md L55 + takeaways / 14 partners without coordinates, 0.15% of 2002-2024 trade (17 and 0.88% if HKG, ISR, MAC are counted)", "14, 0.15; 17, 0.88",
      f"{len(noc)}, {100*tt[noc].sum()/tt.sum():.3f}; {len(noc)+3}, {100*(tt[noc].sum()+tt.reindex(['HKG','ISR','MAC']).fillna(0).sum())/tt.sum():.3f}", "BACI clean trade_sen_partner_year.csv + WB API coordinates",
      len(noc) == 14 and close(0.15, 100 * tt[noc].sum() / tt.sum(), dec=2) and close(0.88, 100 * (tt[noc].sum() + tt.reindex(["HKG", "ISR", "MAC"]).fillna(0).sum()) / tt.sum(), dec=2))
# DESTA entry 367_1 at line 603
lines = open(os.path.join(RAW, "desta", "desta_list_of_treaties_02_03.csv"), encoding="utf-8", errors="ignore").read().splitlines()
hit = [(i + 1, l[:160]) for i, l in enumerate(lines) if "367_1" in l]
L.add("gravity takeaways L53 / DESTA entry 367_1 (ECOWAS withdrawal Mauritania, 2000) at line 603", "line 603", hit, "data/raw/desta/desta_list_of_treaties_02_03.csv",
      any(n == 603 and "Mauritania" in t and "2000" in t for n, t in hit))
L.dump()
