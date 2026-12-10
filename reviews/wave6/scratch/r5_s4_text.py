"""r5 s4 text: chapter coverage counts and BACI vs WDI world exports 2024."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s4_text")
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
wt = w2[w2.is_world_total].pivot_table(index="year", columns="hs2", values="export_value_kusd", aggfunc="sum").fillna(0)
ex = w2[~w2.is_world_total].pivot_table(index=["exporter_iso3", "year"], columns="hs2", values="export_value_kusd", aggfunc="sum").fillna(0)
out = {}
for y in (2013, 2023, 2024):
    x = ex.loc[("SEN", y)]
    r = (x / x.sum()) / (wt.loc[y] / wt.loc[y].sum())
    out[y] = (int((r > 1).sum()), round(100 * x[r > 1].sum() / x.sum(), 1))
L.add("s4.md L41 + takeaways / chapters above 1: 30, 27, 23 covering 83%, 91%, 89% (2013, 2023, 2024)", "30/83, 27/91, 23/89", out, "BACI clean trade_world_hs2.parquet",
      out[2013][0] == 30 and out[2023][0] == 27 and out[2024][0] == 23 and close(83, out[2013][1], dec=0) and close(91, out[2023][1], dec=0) and close(89, out[2024][1], dec=0))
bw = wt.loc[2024].sum() * 1e3
ww = wdi_val("TX.VAL.MRCH.CD.WT", "WLD", 2024)
L.add("s4.md L102 + s3/s4 notes / 2024 BACI world exports 7.0% below WDI's WTO-based total", "7.0% below", f"{100*(1-bw/ww):.2f}% below (BACI {bw/1e12:.2f} tn vs WDI {ww/1e12:.2f} tn)",
      "BACI clean world totals + wdi/TX.VAL.MRCH.CD.WT (WLD)", close(7.0, 100 * (1 - bw / ww), dec=1))
L.dump()
