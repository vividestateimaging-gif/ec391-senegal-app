"""Scratch for F-20261126-12: do Senegal's HS4 export totals in trade_world_hs4.parquet (the file s4-chapter-detail
uses for shares) equal the HS6 file trade_sen_hs6.parquet summed to HS4 (the file the lead-line rule needs)? Read-only."""
import pathlib

import pandas as pd

CLEAN = pathlib.Path("/Users/caydenkhullar/Projects/ec391-senegal-app/data/clean")
h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
h4 = h4[(h4["exporter_iso3"] == "SEN")].copy()
h4["hs4"] = h4["hs4"].astype(str).str.zfill(4)
h6 = pd.read_parquet(CLEAN / "trade_sen_hs6.parquet")
h6 = h6[h6["flow"] == "export"].copy()
h6["hs4"] = h6["hs4"].astype(str).str.zfill(4)
for year in (2003, 2013, 2023, 2024):
    a = h4[h4["year"] == year].groupby("hs4")["export_value_kusd"].sum()
    b = h6[h6["year"] == year].groupby("hs4")["value_kusd"].sum()
    both = pd.concat([a.rename("h4"), b.rename("h6")], axis=1)
    diff = (both["h4"].fillna(0) - both["h6"].fillna(0)).abs()
    rel = diff / both[["h4", "h6"]].max(axis=1)
    print(year, "headings h4:", len(a), "h6:", len(b), "max abs diff kusd:", round(diff.max(), 3), "max rel:", f"{rel.max():.2e}",
          "totals:", round(a.sum(), 1), round(b.sum(), 1))
    bad = both[rel > 1e-6]
    if len(bad):
        print(bad.head(10))
