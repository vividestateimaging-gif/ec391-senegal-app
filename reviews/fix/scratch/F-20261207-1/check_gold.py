"""Is Ghana's HS chapter 71 really gold? Share of HS 7108 (gold) inside chapter 71, and gold plus cocoa (chapter 18) as a
share of Ghana's exports other than mineral fuels, by year, from the BACI world HS4 and HS2 tables. Read-only.
Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/check_gold.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)

h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
iso_col = "exporter_iso3"
hs_col = "hs4"   # not the first column starting with "hs", which is hs2 (the bug in the first run of this script)
val_col = "export_value_kusd"
g = h4[h4[iso_col] == "GHA"]
if "is_world_total" in g.columns:
    g = g[~g["is_world_total"].astype(bool)]
code = g[hs_col].astype(str).str.zfill(4)
tot = g.groupby("year")[val_col].sum()
ch71 = g[code.str[:2] == "71"].groupby("year")[val_col].sum()
gold = g[code == "7108"].groupby("year")[val_col].sum()
ch27 = g[code.str[:2] == "27"].groupby("year")[val_col].sum()
ch18 = g[code.str[:2] == "18"].groupby("year")[val_col].sum()
out = pd.DataFrame({
    "total_bn": tot / 1e6,
    "gold_7108_pct_of_ch71": gold / ch71 * 100,
    "ch71_pct_of_total": ch71 / tot * 100,
    "gold_cocoa_pct_of_nonfuel": (ch71.add(ch18, fill_value=0)) / (tot - ch27) * 100,
    "ch71_bn": ch71 / 1e6, "ch18_bn": ch18 / 1e6,
})
print(out.round(1).to_string())
print("hs4 columns:", list(h4.columns))
