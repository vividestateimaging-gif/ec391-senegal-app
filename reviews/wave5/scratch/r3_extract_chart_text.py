"""Extract every text field from charts/*.json into one markdown file for claim checking.

Writes reviews/wave5/scratch/r3_chart_text.md. Read-only on charts/.
"""
import json
import glob
import os
import re

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews", "wave5", "scratch", "r3_chart_text.md")

files = sorted(glob.glob(os.path.join(ROOT, "charts", "*.json")))
lines = ["# Chart text fields (auto-extracted for T5.2-r3)", ""]
bad_punct = []
for f in files:
    with open(f, encoding="utf-8") as fh:
        c = json.load(fh)
    cid = c.get("id")
    lines.append(f"## {cid}")
    for k in ("section", "title", "subtitle", "units", "x_label", "y_label", "type", "script"):
        if k in c:
            lines.append(f"- {k}: {c[k]}")
    if "rank" in c:
        lines.append(f"- rank: {json.dumps(c['rank'], ensure_ascii=False)}")
    if "pending_clearance" in c:
        lines.append(f"- pending_clearance: {c['pending_clearance']}")
    lines.append(f"- rubric_rows: {c.get('rubric_rows')}")
    for s in c.get("sources", []):
        lines.append(f"- source: {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    lines.append(f"- note: {c.get('note')}")
    lines.append(f"- takeaway: {c.get('takeaway')}")
    if c.get("type") == "table":
        d = c.get("data", {})
        lines.append(f"- columns: {d.get('columns')}")
        for r in d.get("rows", []):
            lines.append(f"  - row: {json.dumps(r, ensure_ascii=False)}")
    # also list series names for peers
    d = c.get("data", {})
    if "series" in d:
        names = [(s.get("name"), s.get("iso3")) for s in d["series"]]
        lines.append(f"- series: {names}")
    # scan text fields for em dash / semicolon
    def scan(val, path):
        if isinstance(val, str):
            if "—" in val or ";" in val or "–" in val:
                bad_punct.append((cid, path, val[:160]))
        elif isinstance(val, list):
            for i, v in enumerate(val):
                scan(v, f"{path}[{i}]")
        elif isinstance(val, dict):
            for kk, v in val.items():
                scan(v, f"{path}.{kk}")
    for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"):
        scan(c.get(k), k)
    if c.get("type") == "table":
        scan(c.get("data", {}).get("rows"), "data.rows")
        scan(c.get("data", {}).get("columns"), "data.columns")
    lines.append("")

lines.append("# Em dash / en dash / semicolon hits in chart text")
for cid, path, val in bad_punct:
    lines.append(f"- {cid} {path}: {val}")

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
print(f"wrote {OUT}: {len(files)} charts, {len(bad_punct)} punctuation hits")
