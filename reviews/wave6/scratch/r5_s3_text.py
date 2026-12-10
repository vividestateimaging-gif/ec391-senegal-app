"""r5 s3 text: numbers in content/s3.md and analysis/s3/takeaways.md not covered by the chart checks."""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s3_text")
ECON, SSA = economies() - {"TWN"}, ssa()
o = {r.year: r.value for r in wdi("NE.TRD.GNFS.ZS")[wdi("NE.TRD.GNFS.ZS").iso3 == "SEN"].itertuples()}
pk = max((y for y in o if 2003 <= y <= 2025), key=lambda y: o[y])
L.add("s3.md L9 / openness peak 79.4% in 2022 (2003-2025)", "79.4 (2022)", f"{o[pk]:.2f} ({pk})", "wdi/NE.TRD.GNFS.ZS", pk == 2022 and close(79.4, o[pk], dec=1))
bt = pd.read_parquet(os.path.join(CLEAN, "trade_bilateral_totals.parquet"))
v = {}
for k, g in bt[bt.year == 2013].groupby("exporter_iso3"):
    if k in ECON and g.value_kusd.sum() > 0:
        sh = g.groupby("importer_iso3").value_kusd.sum() / g.value_kusd.sum()
        v[k] = (sh ** 2).sum()
rk = ranks(v, higher_better=False)
L.add("s3.md L81 + takeaways / 2013 export HHI 0.056, rank 21 of 208", "0.056, 21 of 208", f"{v['SEN']:.4f}, {rk['global']} of {rk['global_n']}", "BACI clean trade_bilateral_totals.parquet",
      close(0.056, v["SEN"], dec=3) and (rk["global"], rk["global_n"]) == (21, 208))
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
w2 = w2[~w2.is_world_total]


def manuf(h2):
    h = int(h2)
    return (28 <= h <= 46) or (48 <= h <= 70) or (72 <= h <= 73) or (82 <= h <= 97)


s = w2[w2.exporter_iso3 == "SEN"]
prim = {y: 100 * g[~g.hs2.map(manuf)].export_value_kusd.sum() / g.export_value_kusd.sum() for y, g in s.groupby("year")}
L.add("s3.md L93 + takeaways / primary commodities 59.4 (2003) to 79.6 (2024)", "59.4, 79.6", f"{prim[2003]:.2f}, {prim[2024]:.2f}", "BACI clean trade_world_hs2.parquet",
      close(59.4, prim[2003], dec=1) and close(79.6, prim[2024], dec=1))
pt = pd.read_csv(os.path.join(CLEAN, "trade_peers_totals.csv")).set_index(["country_iso3", "year"])
g24, g23 = pt.loc[("GHA", 2024), "exports_kusd"] / 1e6, pt.loc[("GHA", 2023), "exports_kusd"] / 1e6
m24, m23 = pt.loc[("MLI", 2024), "exports_kusd"] / 1e6, pt.loc[("MLI", 2023), "exports_kusd"] / 1e6
L.add("s3 takeaways L21-22 / GHA exports 16.03 bn = 58% of 27.49; MLI 1.26 = 14% of 8.84", "16.03, 27.49, 58; 1.26, 8.84, 14",
      f"{g24:.2f}, {g23:.2f}, {100*g24/g23:.1f}; {m24:.2f}, {m23:.2f}, {100*m24/m23:.1f}", "BACI clean trade_peers_totals.csv",
      close(16.03, g24, dec=2) and close(27.49, g23, dec=2) and close(58, 100 * g24 / g23, dec=0) and close(1.26, m24, dec=2) and close(8.84, m23, dec=2) and close(14, 100 * m24 / m23, dec=0))
cc = pd.read_csv(os.path.join(RAW, "baci", "country_codes_V202601.csv"), keep_default_na=False)
nic = cc[cc.country_iso3 == "NIC"].country_code.tolist(); nga = cc[cc.country_iso3 == "NGA"].country_code.tolist()
L.add("s3 takeaways L20 / Nicaragua code 558, Nigeria 566", "558, 566", f"{nic}, {nga}", "data/raw/baci/country_codes_V202601.csv", nic == [558] and nga == [566])
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
tot = hs6.groupby(["flow", "year"]).value_kusd.sum() / 1e6
bm = {r.year: r.value for r in wdi("BM.GSR.MRCH.CD")[wdi("BM.GSR.MRCH.CD").iso3 == "SEN"].itertuples()}
bx = {r.year: r.value for r in wdi("BX.GSR.MRCH.CD")[wdi("BX.GSR.MRCH.CD").iso3 == "SEN"].itertuples()}
gm = [abs(tot["import"][y] * 1e9 / bm[y] - 1) <= 0.10 for y in range(2003, 2024)]
gx = [abs(tot["export"][y] * 1e9 / bx[y] - 1) <= 0.10 for y in range(2003, 2024)]
L.add("s3 takeaways L17 / within 10%: imports 0 of 21 years, exports 11 years", "0, 11", f"{sum(gm)}, {sum(gx)}", "BACI clean + wdi BoP", sum(gm) == 0 and sum(gx) == 11)
gs, gn, sx, sm = (dict(zip(*[wdi(c)[wdi(c).iso3 == "SEN"][k] for k in ("year", "value")])) for c in ("BN.GSR.GNFS.CD", "BN.GSR.MRCH.CD", "BX.GSR.NFSV.CD", "BM.GSR.NFSV.CD"))
gap = max(abs(gs[y] - (gn[y] + sx[y] - sm[y])) / abs(gs[y]) * 100 for y in gs if y in gn and y in sx and y in sm and y >= 2003)
L.add("s3 takeaways L24 / WDI net G&S = goods net + services net, max relative gap 0.006%", "0.006%", f"{gap:.4f}%", "wdi BN.GSR.GNFS.CD, BN.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD", close(0.006, gap, dec=3))
L.dump()
