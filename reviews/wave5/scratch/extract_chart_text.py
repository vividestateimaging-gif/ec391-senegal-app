"""Extract the text fields of every chart JSON (no data arrays) into one markdown scratch file.
Read-only on charts/. Writes only under reviews/wave5/scratch/.
Run: .venv/bin/python reviews/wave5/scratch/extract_chart_text.py
"""
import json
import glob
import os

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/chart_text.md")

files = sorted(glob.glob(os.path.join(ROOT, "charts", "*.json")))
lines = [f"# Chart text fields ({len(files)} files)\n"]
for f in files:
    with open(f) as fh:
        c = json.load(fh)
    lines.append(f"## {c.get('id')}  [section {c.get('section')}, type {c.get('type')}]")
    lines.append(f"- title: {c.get('title')}")
    if c.get("subtitle"):
        lines.append(f"- subtitle: {c.get('subtitle')}")
    lines.append(f"- note: {c.get('note')}")
    lines.append(f"- takeaway: {c.get('takeaway')}")
    if c.get("rank"):
        lines.append(f"- rank: {json.dumps(c.get('rank'))}")
    if c.get("pending_clearance"):
        lines.append(f"- pending_clearance: {c.get('pending_clearance')}")
    for s in c.get("sources", []):
        lines.append(f"- source: {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    lines.append(f"- script: {c.get('script')}")
    # tables: include column names and row count, plus full rows for small text tables
    if c.get("type") == "table":
        d = c.get("data", {})
        cols = d.get("columns", [])
        rows = d.get("rows", [])
        lines.append(f"- table columns: {cols}")
        lines.append(f"- table rows ({len(rows)}):")
        for r in rows:
            lines.append(f"    - {r}")
    lines.append("")

with open(OUT, "w") as fh:
    fh.write("\n".join(lines))
print(f"wrote {OUT} with {len(files)} charts")
