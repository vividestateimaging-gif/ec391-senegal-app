"""F-20261129-10: read-only. Three more year checks for content/home.md.

1. s2-poverty-300: the year of the Sub-Saharan 46.2% (x value of the aggregate series).
2. s2-real-growth: period of the 1.7% per-person growth and of the 45 of 183 and 17 of 46 ranks.
3. Area: the year of WDI AG.SRF.TOTL.K2 196,710 km2 in data/clean (macro and t16 profile files).
Writes nothing. Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-10/year_evidence2.py
"""
from __future__ import annotations

import json
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"
CLEAN = ROOT / "data" / "clean"


def chart(cid):
    return json.loads((CHARTS / f"{cid}.json").read_text(encoding="utf-8"))


print("== 1. s2-poverty-300 series and the x of 46.2")
d = chart("s2-poverty-300")
for s in d["data"]["series"]:
    pairs = list(zip(s.get("x", []), s.get("y", [])))
    print(f"  {s.get('name')}: last 6 points {pairs[-6:]}")
    for x, y in pairs:
        if y == 46.2:
            print(f"    -> 46.2 is at x = {x}")

print("\n== 2. s2-real-growth")
d = chart("s2-real-growth")
for k in ("title", "subtitle", "units", "x_label", "y_label", "takeaway"):
    print(f"  {k}: {d.get(k)}")
print(f"  note: {d.get('note')}")
cols = d.get("data", {}).get("columns")
if cols:
    print(f"  columns: {cols}")
    for r in d["data"]["rows"]:
        print(f"   row: {r}")
else:
    for s in d["data"].get("series", []):
        print(f"  series {s.get('name')}: x {s.get('x')[:3]}...{s.get('x')[-3:]} y {s.get('y')[:3]}...{s.get('y')[-3:]}")

print("\n== 3. Area in data/clean")
for f in ("t16_profile_stats.csv", "macro_social.csv", "macro_gdp.csv", "t16_sen_longrun_wdi.csv"):
    p = CLEAN / f
    if not p.exists():
        continue
    df = pd.read_csv(p, dtype=str)
    mask = df.apply(lambda c: c.str.contains("AG.SRF.TOTL.K2|AG.LND.TOTL.K2|196710|196,710|surface area", case=False, na=False)).any(axis=1)
    if mask.any():
        print(f"  -- {f}: {mask.sum()} rows, columns {list(df.columns)}")
        sub = df[mask]
        if "country_iso3" in sub.columns:
            sub = sub[sub["country_iso3"] == "SEN"]
        elif "iso3" in sub.columns:
            sub = sub[sub["iso3"] == "SEN"]
        print(sub.tail(8).to_string(index=False)[:3000])
