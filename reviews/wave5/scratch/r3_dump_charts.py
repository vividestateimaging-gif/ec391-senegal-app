"""Compact dump of every chart JSON (one text file per section) so the checker can see what each chart shows."""
import os, json, sys
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/r3_out")
prefix = sys.argv[1] if len(sys.argv) > 1 else ""
FULL = len(sys.argv) > 2 and sys.argv[2] == "full"
files = sorted(f for f in os.listdir(os.path.join(ROOT, "charts")) if f.endswith(".json") and f.startswith(prefix))
lines = []
for f in files:
    c = json.load(open(os.path.join(ROOT, "charts", f)))
    lines.append("=" * 100)
    lines.append(f"ID {c.get('id')} | type {c.get('type')} | units {c.get('units')} | script {c.get('script')}")
    lines.append(f"TITLE {c.get('title')}")
    if c.get("subtitle"):
        lines.append(f"SUBTITLE {c.get('subtitle')}")
    lines.append(f"X {c.get('x_label')} | Y {c.get('y_label')}")
    if "rank" in c:
        lines.append(f"RANK {json.dumps(c['rank'])}")
    if c.get("pending_clearance"):
        lines.append(f"PENDING {c.get('pending_clearance')}")
    d = c.get("data", {})
    t = c.get("type")
    if t in ("line", "bar", "stacked_bar", "scatter"):
        for s in d.get("series", []):
            xs, ys = s.get("x", []), s.get("y", [])
            extra = {k: v for k, v in s.items() if k not in ("x", "y", "name", "iso3")}
            pairs = list(zip(xs, ys))
            lines.append(f"  SERIES {s.get('name')} [{s.get('iso3')}] n={len(xs)} extra_keys={list(extra.keys())}")
            if len(pairs) > 8 and not FULL:
                lines.append("    " + json.dumps(pairs[:3]) + " ... " + json.dumps(pairs[-3:]))
            else:
                lines.append("    " + json.dumps(pairs, ensure_ascii=False))
            for k, v in extra.items():
                lines.append(f"    {k}: {json.dumps(v, ensure_ascii=False)[:1500]}")
        other = {k: v for k, v in d.items() if k != "series"}
        if other:
            lines.append(f"  DATA_OTHER {json.dumps(other)[:3000]}")
    elif t == "table":
        lines.append(f"  COLUMNS {d.get('columns')}")
        for r in d.get("rows", []):
            lines.append("  ROW " + json.dumps(r, ensure_ascii=False))
        other = {k: v for k, v in d.items() if k not in ("columns", "rows")}
        if other:
            lines.append(f"  DATA_OTHER {json.dumps(other)[:3000]}")
    elif t == "heatmap":
        lines.append(f"  X {d.get('x')}")
        lines.append(f"  Y {d.get('y')}")
        for row_label, row in zip(d.get("y", []), d.get("z", [])):
            lines.append(f"  Z {row_label}: {row}")
        if "frames" in d:
            for k, v in d["frames"].items():
                lines.append(f"  FRAME {k}:")
                for row_label, row in zip(d.get("y", []), v):
                    lines.append(f"    {row_label}: {row}")
        other = {k: v for k, v in d.items() if k not in ("x", "y", "z", "frames")}
        if other:
            lines.append(f"  DATA_OTHER {json.dumps(other)[:3000]}")
    elif t == "radar":
        lines.append(f"  AXES {d.get('axes')}")
        for s in d.get("series", []):
            lines.append(f"  SERIES {s.get('name')} [{s.get('iso3')}] {s.get('values')}")
    elif t == "treemap":
        lines.append(f"  {json.dumps(d)[:5000]}")
    else:
        lines.append(f"  DATA {json.dumps(d)[:5000]}")
    for s in c.get("sources", []):
        lines.append(f"  SRC {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    lines.append(f"NOTE {c.get('note')}")
    lines.append(f"TAKEAWAY {c.get('takeaway')}")
    other_top = {k: v for k, v in c.items() if k not in ("id", "section", "title", "subtitle", "type", "x_label", "y_label", "units", "data", "sources", "note", "takeaway", "rubric_rows", "script", "rank", "pending_clearance")}
    if other_top:
        lines.append(f"OTHER_TOP {json.dumps(other_top)[:2000]}")
open(os.path.join(OUT, f"charts_{prefix or 'all'}.txt"), "w").write("\n".join(lines))
print("wrote", len(files), "charts")
