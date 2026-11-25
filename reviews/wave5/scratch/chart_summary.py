"""Compact chart summary + style scan + table-chart rows. Read-only on the repo, writes only to reviews/wave5/scratch/.
Run: .venv/bin/python reviews/wave5/scratch/chart_summary.py
"""
import json, glob, os, re
from urllib.parse import urlparse

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
SCR = os.path.join(ROOT, "reviews/wave5/scratch")

files = sorted(glob.glob(os.path.join(ROOT, "charts", "*.json")))

# ---- 1. compact summary ----
out = ["# Chart summary: id | title | source domains | pending_clearance | rank\n"]
domains = {}
for f in files:
    c = json.load(open(f))
    doms = []
    for s in c.get("sources", []):
        d = urlparse(s.get("url", "")).netloc
        doms.append(d)
        domains.setdefault(d, set()).add(c["id"])
    out.append(f"- {c['id']} | {c.get('title')} | {sorted(set(doms))} | pending={c.get('pending_clearance')} | rank={json.dumps(c.get('rank')) if c.get('rank') else ''}")
out.append("\n# Source domains used (domain -> number of charts)\n")
for d, ids in sorted(domains.items()):
    out.append(f"- {d}: {len(ids)}  e.g. {sorted(ids)[:4]}")
open(os.path.join(SCR, "chart_summary.md"), "w").write("\n".join(out))

# ---- 2. style scan: em dashes and semicolons in site text ----
style = ["# Style scan: em dashes (—, –) and semicolons in site text\n"]
def scan_text(label, text):
    for i, line in enumerate(text.splitlines(), 1):
        if "—" in line or "–" in line:
            style.append(f"- EMDASH {label}:{i}: {line.strip()[:160]}")
        if ";" in line:
            style.append(f"- SEMICOLON {label}:{i}: {line.strip()[:160]}")

for f in sorted(glob.glob(os.path.join(ROOT, "content", "*.md"))):
    scan_text(os.path.relpath(f, ROOT), open(f).read())
for f in sorted(glob.glob(os.path.join(ROOT, "analysis", "*", "takeaways.md"))):
    scan_text(os.path.relpath(f, ROOT), open(f).read())
for f in files:
    c = json.load(open(f))
    fields = {k: c.get(k) for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units")}
    for k, v in fields.items():
        if isinstance(v, str) and ("—" in v or "–" in v or ";" in v):
            style.append(f"- CHART {c['id']}.{k}: {v[:200]}")
    if c.get("type") == "table":
        for r in c.get("data", {}).get("rows", []):
            for cell in r:
                if isinstance(cell, str) and ("—" in cell or "–" in cell or ";" in cell):
                    style.append(f"- CHART-TABLE {c['id']}: {cell[:200]}")
    # series names and events
    for s in c.get("data", {}).get("series", []) or []:
        n = s.get("name", "")
        if isinstance(n, str) and ("—" in n or "–" in n or ";" in n):
            style.append(f"- CHART-SERIES {c['id']}: {n}")
    for e in c.get("events", []) or []:
        for k in ("label", "description"):
            v = e.get(k, "")
            if isinstance(v, str) and ("—" in v or "–" in v or ";" in v):
                style.append(f"- CHART-EVENT {c['id']}.{k}: {v[:200]}")
open(os.path.join(SCR, "style_scan.md"), "w").write("\n".join(style))

# ---- 3. table charts with factual/legal rows ----
TABLES = ["s1-facts-table", "s1-timeline-events", "s1-phases-table", "s7-agreements", "s7-restrictions",
          "s7-sez-regime", "s7-bloc-members", "s7-integration-stages", "s7-investment-provisions",
          "s9-timeline", "s9-what-to-watch", "s2-index-ranks", "s6-rank-exclusions", "s7-cet-bands",
          "s7-market-access", "s7-bits-fdi-sources", "s1-human-development-table", "s4-endowments-table",
          "s5-rank-table", "s6-rank-table", "s3-concentration-table", "s3-composition-shift-table",
          "s5-sources-disagree", "s4-chapter-detail", "s4-top5-rca", "s4-rca-shift-table", "s5-wb-sectors-table", "s5-sectors-table", "s9-what-to-watch"]
tab = ["# Table charts: full text fields and rows\n"]
seen = set()
for tid in TABLES:
    if tid in seen:
        continue
    seen.add(tid)
    p = os.path.join(ROOT, "charts", tid + ".json")
    if not os.path.exists(p):
        tab.append(f"## {tid}: MISSING\n")
        continue
    c = json.load(open(p))
    tab.append(f"## {tid} [{c.get('type')}]")
    tab.append(f"- title: {c.get('title')}")
    if c.get("subtitle"):
        tab.append(f"- subtitle: {c.get('subtitle')}")
    tab.append(f"- note: {c.get('note')}")
    tab.append(f"- takeaway: {c.get('takeaway')}")
    if c.get("pending_clearance"):
        tab.append(f"- pending_clearance: {c.get('pending_clearance')}")
    for s in c.get("sources", []):
        tab.append(f"- source: {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    d = c.get("data", {})
    if c.get("type") == "table":
        tab.append(f"- columns: {d.get('columns')}")
        for r in d.get("rows", []):
            tab.append(f"    - {r}")
    for e in c.get("events", []) or []:
        tab.append(f"    - EVENT {e}")
    tab.append("")
open(os.path.join(SCR, "table_charts.md"), "w").write("\n".join(tab))

# ---- 4. notes+takeaways only for non-table charts, grouped by section, no sources ----
nt = ["# Notes and takeaways of non-table charts\n"]
for f in files:
    c = json.load(open(f))
    if c.get("type") == "table":
        continue
    nt.append(f"## {c['id']}")
    nt.append(f"- title: {c.get('title')}")
    nt.append(f"- note: {c.get('note')}")
    nt.append(f"- takeaway: {c.get('takeaway')}")
    for e in c.get("events", []) or []:
        nt.append(f"- event: {e.get('date')} {e.get('label')}: {e.get('description')}")
    nt.append("")
open(os.path.join(SCR, "notes_takeaways.md"), "w").write("\n".join(nt))

print("summary lines", len(out), "| style hits", len(style) - 1, "| table lines", len(tab), "| notes lines", len(nt))
