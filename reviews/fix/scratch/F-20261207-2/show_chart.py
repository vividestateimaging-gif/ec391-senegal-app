"""Print the reader-facing fields of chart files: pending flags, source names, axis labels, note, takeaway and,
with --rows, the data rows. Read-only.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261207-2/show_chart.py [--rows] <chart id> ...
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
args = sys.argv[1:]
rows = "--rows" in args
for cid in [a for a in args if not a.startswith("--")]:
    ch = json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))
    print(f"===== {cid}")
    print("pending_clearance:", ch.get("pending_clearance"))
    print("rubric_rows:", ch.get("rubric_rows"), "| script:", ch.get("script"), "| type:", ch.get("type"))
    for s in ch.get("sources", []):
        print("source:", s.get("name"), "|", s.get("url"), "|", s.get("retrieved"))
    for k in ("x_label", "y_label", "x", "y", "axes"):
        if k in ch:
            print(f"{k}:", ch[k])
    print(f"note ({len(ch.get('note', ''))} chars):", ch.get("note"))
    print(f"takeaway ({len(ch.get('takeaway', ''))} chars):", ch.get("takeaway"))
    data = ch.get("data", {})
    if isinstance(data, dict) and "columns" in data:
        print("columns:", data["columns"])
        if rows:
            for r in data.get("rows", []):
                print("  row:", r)
    elif rows:
        print("data:", json.dumps(data)[:3000])
    for k in ch:
        if k not in ("id", "title", "pending_clearance", "rubric_rows", "script", "type", "sources", "x_label", "y_label",
                     "x", "y", "axes", "note", "takeaway", "data"):
            print(f"{k}:", json.dumps(ch[k])[:400])
    print()
