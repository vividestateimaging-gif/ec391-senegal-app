"""T5.3 r4: read reviews/wave5/scratch/r4_grade_dom.json (what Chrome rendered) and report,
per page and per chart card, what Ramondo would see: drawn or not, axis titles present in the
SVG, legend, takeaway, rank line, pending badge, units and source line, note length, console errors,
From class boxes. Run from the repo root: .venv/bin/python reviews/wave5/scratch/r4_grade_dom_check.py
Writes reviews/wave5/scratch/r4_grade_dom_check.md
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(".").resolve()
dom = json.loads((ROOT / "reviews/wave5/scratch/r4_grade_dom.json").read_text())
OUT = ROOT / "reviews/wave5/scratch/r4_grade_dom_check.md"
NEEDS_AXES = {"line", "bar", "stacked_bar", "scatter", "heatmap"}

lines = ["# r4 grade: what Chrome rendered (from r4_grade_dom.json)\n"]
problems = []
for label, p in dom["pages"].items():
    if "error" in p:
        lines.append(f"## {label}: PAGE FAILED {p['error'][:200]}\n")
        continue
    vp, key = label.split("/")
    lines.append(f"## {label}")
    lines.append(f"- title: {p.get('docTitle')} | h1: {p.get('h1')}")
    lines.append(f"- height {p.get('scrollHeight')} px ({round(p.get('scrollHeight', 0) / (900 if vp == 'laptop' else 844), 1)} screens), scrollWidth {p.get('scrollWidth')} vs innerWidth {p.get('innerWidth')}, main text {p.get('mainTextLength')} chars")
    lines.append(f"- toc ({len(p.get('toc', []))}): " + " | ".join(p.get("toc", [])[:40]))
    lines.append(f"- pending banner: {p.get('pendingBanner')}")
    fc = p.get("fromClass", [])
    lines.append(f"- From class boxes: {len(fc)}: " + "; ".join(f"{b['title']} ({b['level']}, {b['items']} items, {b['shown']} shown first) {b['concepts']}" for b in fc))
    lines.append(f"- folds opened: {p.get('foldsOpened')}; fold summaries: {p.get('folds')}")
    if p.get("consoleErrors"):
        lines.append(f"- console errors/warnings ({len(p['consoleErrors'])}): " + " || ".join(p["consoleErrors"][:10]))
    charts = p.get("charts", [])
    if charts:
        states = Counter((c.get("state"), c.get("plotState")) for c in charts)
        lines.append(f"- charts {len(charts)}, states {dict(states)}")
        lines.append("| id | type | state | x titles | y titles | legend svg/html | takeaway chars | rank line | pending | brief | note chars | sources | h px | plot w |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for c in charts:
            t = c.get("type")
            xt = " / ".join(c.get("xTitles") or [])
            yt = " / ".join(c.get("yTitles") or [])
            flags = []
            if c.get("errorText"):
                flags.append("ERROR")
                problems.append(f"{label} {c['id']}: {c['errorText'][:120]}")
            if t in NEEDS_AXES and c.get("plotState") == "ready":
                if not c.get("xTitles"):
                    flags.append("no x title drawn")
                    problems.append(f"{label} {c['id']}: no x-axis title in SVG")
                if not c.get("yTitles"):
                    flags.append("no y title drawn")
                    problems.append(f"{label} {c['id']}: no y-axis title in SVG")
            if not c.get("takeaway"):
                problems.append(f"{label} {c['id']}: no takeaway rendered")
            if not c.get("brief") or "Source" not in (c.get("brief") or ""):
                problems.append(f"{label} {c['id']}: no units/source line rendered")
            if t == "table" and not c.get("tableCols"):
                problems.append(f"{label} {c['id']}: table has no columns rendered")
            brief = (c.get("brief") or "")[:70]
            lines.append(
                f"| {c['id']} | {t} | {c.get('state')}/{c.get('plotState')}{(' ' + ','.join(flags)) if flags else ''} | {xt[:60]} | {yt[:60]} | {c.get('legendSvg')}/{c.get('legendHtml')} | {len(c.get('takeaway') or '')} | {(c.get('rank') or '')[:60]} | {(c.get('pending') or '')[:40]} | {brief} | {len(c.get('note') or '')} | {len(c.get('sources') or [])} | {c.get('height')} | {c.get('plotWidth')} |"
            )
    lines.append("")

lines.append("## Problems found in the rendered pages\n")
lines.extend(f"- {x}" for x in problems) if problems else lines.append("- none")

# Laptop vs phone comparison of card heights and axis titles for the same chart.
lines.append("\n## Laptop vs phone, same chart\n")
lap = {c["id"]: c for k, p in dom["pages"].items() if k.startswith("laptop/") for c in p.get("charts", [])}
pho = {c["id"]: c for k, p in dom["pages"].items() if k.startswith("phone/") for c in p.get("charts", [])}
lines.append("| id | laptop h | phone h | laptop x/y titles | phone x/y titles | phone legend html |")
lines.append("|---|---|---|---|---|---|")
for cid in sorted(set(lap) | set(pho)):
    a, b = lap.get(cid, {}), pho.get(cid, {})
    lines.append(f"| {cid} | {a.get('height')} | {b.get('height')} | {len(a.get('xTitles') or [])}/{len(a.get('yTitles') or [])} | {len(b.get('xTitles') or [])}/{len(b.get('yTitles') or [])} | {b.get('legendHtml')} |")

OUT.write_text("\n".join(lines) + "\n")
print(f"wrote {OUT}; problems: {len(problems)}")
for x in problems[:40]:
    print("-", x)
