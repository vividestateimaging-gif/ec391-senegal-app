"""Exploration: NTM tables for SEN, CIV, GHA. Prints only.

Run: .venv/bin/python analysis/s7/explore_ntm.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 300)
pd.set_option("display.max_colwidth", 90)
pd.set_option("display.max_rows", 500)

n = pd.read_csv(CLEAN / "policy_ntm.csv", keep_default_na=False, na_values=[""])
for tab in n["table"].unique():
    d = n[n["table"] == tab]
    print("=" * 30, tab, len(d))
    print(d[["iso3", "ntm_year", "ntm_code", "label", "metric", "value", "unit", "source_url"]].to_string())

reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
b = pd.read_csv(CLEAN / "policy_bits.csv", keep_default_na=False, na_values=[""])
names = set(reg["country"])
print("\nBIT partner names not found verbatim in regions.csv:")
for p in sorted(b["partner"].dropna().unique()):
    if p not in names:
        cands = reg[reg["country"].str.contains(p.split(",")[0].split(" ")[0], case=False, regex=False)]["country"].tolist()
        print(f"  {p!r} -> candidates {cands[:6]}")
print("TWN row:", reg[reg["iso3"].isin(["TWN", "SYR", "KOR", "EGY", "TUR", "USA", "ARE"])][["iso3", "country", "region_code", "is_aggregate"]].to_string())
