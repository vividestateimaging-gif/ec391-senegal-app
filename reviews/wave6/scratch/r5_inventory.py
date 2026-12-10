"""r5 inventory: list every chart with id, type, script, sources, rank, and data shape.
Writes reviews/wave6/scratch/r5_inventory.txt. Read-only on project files."""
import json, glob, os

ROOT = os.getcwd()
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "charts", "*.json"))):
    c = json.load(open(f))
    cid = c.get("id")
    d = c.get("data", {})
    shape = ""
    if "series" in d:
        shape = "series:" + ",".join(f"{s.get('name')}[{len(s.get('x', s.get('values', [])))}]" for s in d["series"][:8])
        if len(d["series"]) > 8:
            shape += f",...(+{len(d['series'])-8})"
    elif "rows" in d:
        shape = f"table {len(d['rows'])}x{len(d.get('columns', []))}"
    elif "z" in d:
        shape = f"heatmap {len(d.get('y', []))}x{len(d.get('x', []))}"
    elif "labels" in d:
        shape = f"treemap {len(d['labels'])}"
    out.append(f"== {cid} | type={c.get('type')} | script={c.get('script')} | units={c.get('units')}")
    out.append(f"   data: {shape}")
    if c.get("rank"):
        out.append(f"   rank: {json.dumps(c['rank'])}")
    for s in c.get("sources", []):
        out.append(f"   src: {s.get('retrieved')} | {s.get('url')} | {s.get('name')}")
open(os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_inventory.txt"), "w").write("\n".join(out))
print(len(out), "lines")
