"""F-20261126-4 scratch: the two main product groups of each top-10 export destination and import source, 2024.

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_partner_products.py
Read-only. Same grouping as analysis/s3/partners.py (config/product_groups.csv sub_group).
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
h = pd.read_parquet(ROOT / "data" / "clean" / "trade_sen_hs6.parquet")
pg = pd.read_csv(ROOT / "config" / "product_groups.csv", dtype={"hs2": str})
pg["hs2"] = pg["hs2"].str.zfill(2)
latest = int(h["year"].max())
h = h[h["year"] == latest].merge(pg[["hs2", "sub_group"]], on="hs2", how="left")
p = pd.read_csv(ROOT / "data" / "clean" / "trade_sen_partner_year.csv")
p = p[p["year"] == latest]
for flow, col in [("export", "exports_kusd"), ("import", "imports_kusd")]:
    top = p.nlargest(10, col)
    print("=====", flow, latest)
    for _, r in top.iterrows():
        x = h[(h["flow"] == flow) & (h["partner_iso3"] == r["partner_iso3"])]
        g = (x.groupby("sub_group")["value_kusd"].sum().sort_values(ascending=False) / x["value_kusd"].sum() * 100).head(2)
        print(f"{r['partner_iso3']:4} {r['partner_name']:22} " + " | ".join(f"{k} {v:.0f}%" for k, v in g.items()))
