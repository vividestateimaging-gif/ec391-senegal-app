"""F-20261129-10: read-only. Print the shape of the charts home quotes from sections 4, 6 and 9.

For each chart: type, title, series names with their first and last x, or table columns and the first rows.
Writes nothing. Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-10/chart_shapes.py
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
IDS = ["s6-inflows-gdp", "s6-inflows-usd", "s6-rank-table", "s6-inflows-by-instrument", "s6-fdi-motives",
       "s6-debt-share-stock", "s9-export-mix", "s9-inflation-gap", "s9-rer-under-peg", "s9-debt", "s9-growth-split",
       "s9-what-to-watch", "s4-top5-rca", "s4-rca-broad-groups", "s4-chapter-detail"]

for cid in IDS:
    d = json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))
    print(f"\n######## {cid} ({d.get('type')}): {d.get('title')}")
    data = d.get("data", {})
    if "columns" in data:
        print(f"  columns: {data['columns']}")
        for r in data["rows"][:14]:
            print(f"   {r}")
    for s in data.get("series", []):
        x = s.get("x", [])
        print(f"  series '{s.get('name')}' iso3={s.get('iso3')} n={len(x)} x0={x[:1]} x-1={x[-1:]}")
    other = [k for k in data if k not in ("columns", "rows", "series")]
    if other:
        print(f"  other data keys: {other}")
