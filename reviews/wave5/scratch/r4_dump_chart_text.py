"""Dump the text fields of every chart JSON into one markdown file for claim checking.

Run from the repo root:  .venv/bin/python reviews/wave5/scratch/r4_dump_chart_text.py
Writes reviews/wave5/scratch/r4_chart_text.md and reviews/wave5/scratch/r4_style_scan.md
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CHARTS = ROOT / "charts"
OUT = ROOT / "reviews" / "wave5" / "scratch" / "r4_chart_text.md"
STYLE = ROOT / "reviews" / "wave5" / "scratch" / "r4_style_scan.md"

TEXT_KEYS = ["title", "subtitle", "x_label", "y_label", "units", "note", "takeaway"]

lines = ["# Chart text fields (auto-dump)", ""]
style_hits = []


def scan_style(where, text):
    if not isinstance(text, str):
        return
    if "—" in text or "–" in text or ";" in text:
        style_hits.append((where, text[:200]))


def walk_strings(obj, where):
    if isinstance(obj, str):
        scan_style(where, obj)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_strings(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_strings(v, f"{where}[{i}]")


for path in sorted(CHARTS.glob("*.json")):
    d = json.loads(path.read_text())
    lines.append(f"## {path.name}")
    lines.append(f"- section: {d.get('section')}  type: {d.get('type')}  rubric_rows: {d.get('rubric_rows')}")
    for k in TEXT_KEYS:
        if k in d:
            lines.append(f"- **{k}**: {d[k]}")
    if "rank" in d:
        lines.append(f"- **rank**: {json.dumps(d['rank'])}")
    if "pending_clearance" in d:
        lines.append(f"- **pending_clearance**: {d['pending_clearance']}")
    for s in d.get("sources", []):
        lines.append(f"- source: {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    data = d.get("data", {})
    if d.get("type") == "table":
        cols = data.get("columns", [])
        lines.append(f"- columns: {cols}")
        for row in data.get("rows", []):
            lines.append(f"  - row: {row}")
    else:
        names = [s.get("name") for s in data.get("series", [])] if isinstance(data, dict) else []
        if names:
            lines.append(f"- series: {names}")
        for extra in ("events", "annotations", "labels_note"):
            if extra in d:
                lines.append(f"- {extra}: {json.dumps(d[extra], ensure_ascii=False)[:3000]}")
        if "events" in data:
            lines.append(f"- data.events: {json.dumps(data['events'], ensure_ascii=False)[:3000]}")
    # style scan on text fields, table cells, events (not axis arrays)
    for k in TEXT_KEYS:
        if k in d:
            scan_style(f"{path.name}.{k}", d[k])
    if d.get("type") == "table":
        walk_strings(data.get("rows", []), f"{path.name}.rows")
        walk_strings(data.get("columns", []), f"{path.name}.columns")
    for extra in ("events",):
        if extra in d:
            walk_strings(d[extra], f"{path.name}.{extra}")
    for s in d.get("data", {}).get("series", []) if isinstance(data, dict) else []:
        scan_style(f"{path.name}.series.name", s.get("name"))
    lines.append("")

OUT.write_text("\n".join(lines))

# Content, takeaways and app text style scan
for folder, pattern in [(ROOT / "content", "*.md"), (ROOT / "analysis", "*/takeaways.md"),
                        (ROOT / "app" / "src", "**/*.tsx"), (ROOT / "app" / "src", "**/*.ts"),
                        (ROOT / "app" / "src", "**/*.md")]:
    for p in sorted(folder.glob(pattern)):
        for i, line in enumerate(p.read_text().splitlines(), 1):
            if "—" in line or "–" in line:
                style_hits.append((f"{p.relative_to(ROOT)}:{i} (dash)", line.strip()[:200]))
            if ";" in line and p.suffix == ".md":
                style_hits.append((f"{p.relative_to(ROOT)}:{i} (semicolon)", line.strip()[:200]))

STYLE.write_text("# Style scan: em/en dashes and semicolons\n\n" +
                 "\n".join(f"- {w}: {t}" for w, t in style_hits) + "\n")
print(f"charts dumped: {len(list(CHARTS.glob('*.json')))}, style hits: {len(style_hits)}")
