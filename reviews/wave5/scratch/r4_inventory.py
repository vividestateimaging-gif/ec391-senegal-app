"""T5.1 r4: inventory of what the local build shows, and a text dump of every chart.
Writes only under reviews/wave5/scratch/."""
import json, os, glob, hashlib

ROOT = os.getcwd()
OUT = os.path.join(ROOT, "reviews/wave5/scratch")

def h(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]

lines = []
# 1. dist vs repo charts
repo = sorted(glob.glob(os.path.join(ROOT, "charts/*.json")))
dist = sorted(glob.glob(os.path.join(ROOT, "app/dist/data/charts/*")))
lines.append(f"repo chart json: {len(repo)}; dist chart entries: {len(dist)}")
rn = {os.path.basename(p) for p in repo}
dn = {os.path.basename(p) for p in dist}
lines.append(f"in repo not dist: {sorted(rn - dn)}")
lines.append(f"in dist not repo: {sorted(dn - rn)}")
diff = []
for b in sorted(rn & dn):
    a = json.load(open(os.path.join(ROOT, "charts", b)))
    d = json.load(open(os.path.join(ROOT, "app/dist/data/charts", b)))
    if a != d:
        diff.append(b)
lines.append(f"json differs repo vs dist: {diff}")

# 2. dist content
for p in sorted(glob.glob(os.path.join(ROOT, "app/dist/data/content/*"))):
    lines.append(f"dist content: {os.path.basename(p)} {h(p)}")
for p in sorted(glob.glob(os.path.join(ROOT, "content/*.md"))):
    lines.append(f"repo content: {os.path.basename(p)} {h(p)}")
for p in sorted(glob.glob(os.path.join(ROOT, "analysis/*/takeaways.md"))):
    lines.append(f"repo takeaways: {p.replace(ROOT+'/', '')} {h(p)}")
for p in sorted(glob.glob(os.path.join(ROOT, "app/dist/data/docs/*"))):
    lines.append(f"dist docs: {os.path.basename(p)} {h(p)}")
for p in sorted(glob.glob(os.path.join(ROOT, "app/dist/data/config/*"))):
    lines.append(f"dist config: {os.path.basename(p)}")
open(os.path.join(OUT, "r4_inventory.txt"), "w").write("\n".join(lines) + "\n")

# 3. chart text dump
def fmt(v):
    if isinstance(v, float):
        return repr(v)
    return str(v)

dump = []
for p in repo:
    c = json.load(open(p))
    dump.append("=" * 100)
    dump.append(f"ID {c.get('id')} | section {c.get('section')} | type {c.get('type')} | script {c.get('script')}")
    dump.append(f"TITLE {c.get('title')}")
    if c.get("subtitle"):
        dump.append(f"SUBTITLE {c.get('subtitle')}")
    dump.append(f"UNITS {c.get('units')} | X {c.get('x_label')} | Y {c.get('y_label')}")
    for s in c.get("sources", []):
        dump.append(f"SRC {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    if c.get("rank"):
        dump.append(f"RANK {json.dumps(c.get('rank'))}")
    if c.get("pending_clearance"):
        dump.append(f"PENDING {c.get('pending_clearance')}")
    dump.append(f"TAKEAWAY {c.get('takeaway')}")
    dump.append(f"NOTE {c.get('note')}")
    other = {k: v for k, v in c.items() if k not in (
        "id", "section", "type", "script", "title", "subtitle", "units", "x_label", "y_label",
        "sources", "rank", "pending_clearance", "takeaway", "note", "data", "rubric_rows")}
    if other:
        dump.append(f"OTHER {json.dumps(other)[:600]}")
    d = c.get("data", {})
    if "series" in d:
        for s in d["series"]:
            xs, ys = s.get("x", []), s.get("y", [])
            extra = {k: v for k, v in s.items() if k not in ("name", "iso3", "x", "y")}
            dump.append(f"  SERIES {s.get('name')} [{s.get('iso3')}] n={len(xs)}")
            pts = list(zip(xs, ys))
            dump.append("    " + " ".join(f"{x}:{fmt(y)}" for x, y in pts))
            for k, v in extra.items():
                dump.append(f"    {k}: {json.dumps(v)[:1500]}")
    if "columns" in d:
        dump.append("  COLUMNS " + " | ".join(map(str, d["columns"])))
        for r in d.get("rows", []):
            dump.append("  ROW " + " | ".join(fmt(x) for x in r))
    if "axes" in d:
        dump.append("  AXES " + " | ".join(map(str, d["axes"])))
        for s in d.get("series", []):
            pass
    if c.get("type") == "radar":
        for s in d.get("series", []):
            dump.append(f"  RSERIES {s.get('name')} [{s.get('iso3')}] " + " ".join(fmt(v) for v in s.get("values", [])))
    if c.get("type") == "heatmap":
        dump.append("  HX " + " | ".join(map(str, d.get("x", []))))
        dump.append("  HY " + " | ".join(map(str, d.get("y", []))))
        for row in d.get("z", []):
            dump.append("  HZ " + " ".join(fmt(v) for v in row))
        for k, fr in (d.get("frames") or {}).items():
            dump.append(f"  FRAME {k}")
            for row in fr:
                dump.append("   FZ " + " ".join(fmt(v) for v in row))
    if c.get("type") == "treemap":
        for l, pa, v in zip(d.get("labels", []), d.get("parents", []), d.get("values", [])):
            dump.append(f"  TM {l} <- {pa} = {v}")
    leftover = {k: v for k, v in d.items() if k not in ("series", "columns", "rows", "axes", "x", "y", "z", "frames", "labels", "parents", "values")}
    if leftover:
        dump.append(f"  DATA-OTHER {json.dumps(leftover)[:1500]}")
open(os.path.join(OUT, "r4_charts_text.md"), "w").write("\n".join(dump) + "\n")
print("ok", len(repo))
