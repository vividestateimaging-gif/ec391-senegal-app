"""Exploration: Senegal's inward FDI positions by source economy (read only, for the BIT cross-check). Prints only.

Run: .venv/bin/python analysis/s7/explore_fdi_sources.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 80)

f = pd.read_csv(CLEAN / "fdi_by_source.csv", keep_default_na=False, na_values=[""])
s = f[f["iso3"] == "SEN"]
print(s.groupby(["measure", "data_type", "year"]).size().to_string())
print(s["counterpart_type"].value_counts())
for (m, dt), g in s.groupby(["measure", "data_type"]):
    yr = g["year"].max()
    gy = g[(g["year"] == yr) & (g["counterpart_type"] == "economy")].sort_values("value", ascending=False)
    print("=" * 20, m, dt, yr, "n economies:", len(gy))
    print(gy[["counterpart_iso3", "counterpart", "value", "unit", "reported_by", "flag"]].head(15).to_string())
    tot = g[(g["year"] == yr) & (g["counterpart_type"] != "economy")][["counterpart", "counterpart_type", "value"]]
    print(tot.head(12).to_string())
