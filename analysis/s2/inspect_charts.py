"""Print the text fields of every charts/s2-*.json for proofreading.

Usage: .venv/bin/python analysis/s2/inspect_charts.py [id-fragment]
"""
import json
import sys

import common as c

frag = sys.argv[1] if len(sys.argv) > 1 else ""
for p in sorted(c.CHARTS.glob("s2-*.json")):
    if frag not in p.stem:
        continue
    ch = json.loads(p.read_text(encoding="utf-8"))
    print("=" * 100)
    print(ch["id"], "|", ch["type"], "|", ch["rubric_rows"], "| pending:", ch.get("pending_clearance"))
    print("TITLE:", ch["title"])
    print("AXES:", ch.get("x_label"), "|", ch.get("y_label"), "| UNITS:", ch["units"])
    print("TAKEAWAY:", ch["takeaway"])
    print("NOTE:", ch["note"])
    print("RANK:", ch.get("rank"))
    print("SOURCES:", [s["name"] for s in ch["sources"]])
    d = ch["data"]
    if "series" in d:
        print("SERIES:", [(s["name"], s["iso3"]) for s in d["series"]])
    if "columns" in d:
        print("COLUMNS:", d["columns"])
        for r in d["rows"]:
            print("   ", r)
    if "axes" in d:
        print("AXES:", d["axes"])
        for s in d["series"]:
            print("   ", s["name"], s["iso3"], s["values"])
