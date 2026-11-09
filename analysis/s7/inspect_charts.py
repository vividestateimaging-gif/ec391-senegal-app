"""Print the text fields and table rows of section 7 charts, for review. Prints only.

Run: .venv/bin/python analysis/s7/inspect_charts.py [chart-id ...]
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ids = sys.argv[1:] or sorted(p.stem for p in (ROOT / "charts").glob("s7-*.json"))
for cid in ids:
    ch = json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))
    print("=" * 100)
    print(cid, "|", ch["type"], "|", ch.get("rubric_rows"), "| pending:", ch.get("pending_clearance"))
    for k in ("title", "subtitle", "x_label", "y_label", "units", "takeaway", "note"):
        if ch.get(k):
            print(f"  {k}: {ch[k]}")
    if ch.get("rank"):
        print("  rank:", ch["rank"])
    for s in ch["sources"]:
        print("  source:", s["name"], "|", s["url"], "|", s["retrieved"])
    d = ch["data"]
    if ch["type"] == "table":
        print("  columns:", d["columns"])
        for r in d["rows"]:
            print("   ", r)
    elif "series" in d:
        for s in d["series"]:
            print("   ", s["iso3"], s["name"], list(zip(s["x"], s["y"])))
