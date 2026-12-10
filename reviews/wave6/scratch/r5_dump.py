"""r5_dump: print compact view of charts matching a prefix. Usage: r5_dump.py <prefix> [full]"""
import json, glob, os, sys

ROOT = os.getcwd()
pref = sys.argv[1]
full = len(sys.argv) > 2 and sys.argv[2] == "full"
brief = len(sys.argv) > 2 and sys.argv[2] == "brief"
for f in sorted(glob.glob(os.path.join(ROOT, "charts", pref + "*.json"))):
    c = json.load(open(f))
    print("=" * 100)
    print(c["id"], "|", c.get("type"), "|", c.get("title"))
    if c.get("subtitle"):
        print("SUBTITLE:", c["subtitle"])
    print("Y:", c.get("y_label"), "| X:", c.get("x_label"), "| units:", c.get("units"))
    if c.get("rank"):
        print("RANK:", json.dumps(c["rank"]))
    print("TAKEAWAY:", c.get("takeaway"))
    print("NOTE:", c.get("note") if full else (c.get("note") or "")[:1200])
    d = c["data"]
    if "series" in d:
        for s in d["series"]:
            if brief and s.get("iso3") not in ("SEN", "SSF", None) and "axes" not in d:
                continue
            xs, ys = s.get("x", []), s.get("y", s.get("values", []))
            if "axes" in d:
                print("  S", s.get("name"), s.get("iso3"), list(zip(d["axes"], s.get("values", []))))
                continue
            pairs = list(zip(xs, ys))
            if full or len(pairs) <= 30:
                print("  S", s.get("name"), s.get("iso3"), pairs, ("labels=" + str(s.get("label"))[:300]) if s.get("label") else "")
            else:
                print("  S", s.get("name"), s.get("iso3"), pairs[:3], "...", pairs[-6:])
    if "rows" in d:
        print("  COLS", d["columns"])
        for r in d["rows"]:
            print("  R", r)
    if "z" in d:
        print("  X", d["x"])
        print("  Y", d["y"])
        for yy, row in zip(d["y"], d.get("text", d["z"])):
            print("  Z", yy, row)
        if "text_frames" in d or "frames" in d:
            print("  frames:", list((d.get("text_frames") or d.get("frames")).keys()))
    if "labels" in d:
        print("  TREEMAP", list(zip(d["labels"], d["parents"], d["values"]))[:60])
