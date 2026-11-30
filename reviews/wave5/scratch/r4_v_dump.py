"""T5.1 r4 verifier: compact dump of chart JSONs matching a prefix (argv[1]). argv[2]=max list len."""
import json, glob, os, sys
pre = sys.argv[1]
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 40
def short(v, depth=0):
    if isinstance(v, list):
        if len(v) > mx:
            return [short(x, depth + 1) for x in v[:mx]] + [f"...(+{len(v)-mx})"]
        return [short(x, depth + 1) for x in v]
    if isinstance(v, dict):
        return {k: short(x, depth + 1) for k, x in v.items()}
    if isinstance(v, float):
        return float(f"{v:.6g}")
    return v
for p in sorted(glob.glob(f"charts/{pre}*.json")):
    c = json.load(open(p))
    print("=" * 100)
    print(c["id"], "|", c["type"], "|", c["title"], "| units:", c.get("units"), "| script:", c.get("script"))
    if c.get("subtitle"): print("subtitle:", c["subtitle"])
    print("x:", c.get("x_label"), "| y:", c.get("y_label"))
    if c.get("rank"): print("RANK:", c["rank"])
    if c.get("pending_clearance"): print("PENDING:", c["pending_clearance"])
    print("TAKEAWAY:", c.get("takeaway"))
    print("NOTE:", c.get("note"))
    d = c["data"]
    if "series" in d:
        for s in d["series"]:
            extra = {k: short(v) for k, v in s.items() if k not in ("name", "iso3", "x", "y")}
            print(f"  S[{s.get('name')}|{s.get('iso3')}] x={short(s.get('x'))}")
            print(f"     y={short(s.get('y'))} {extra if extra else ''}")
    elif "rows" in d:
        print("  COLS:", d["columns"])
        for r in d["rows"][:mx]:
            print("  ", short(r))
        if len(d["rows"]) > mx: print(f"   ...(+{len(d['rows'])-mx} rows)")
    else:
        print("  DATA:", json.dumps(short(d))[:3000])
    other = {k: v for k, v in c.items() if k not in ("id","section","title","type","x_label","y_label","units","data","sources","note","takeaway","rubric_rows","script","rank","subtitle","pending_clearance")}
    if other: print("OTHER:", json.dumps(short(other))[:800])
    print("SOURCES:", [(s["name"][:60], s["retrieved"]) for s in c["sources"]])
