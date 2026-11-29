"""F-20261126-2 scratch check, not part of the build.

1. Every source of every charts/s2-*.json must equal a data/MANIFEST.csv row on url AND retrieved
   (the check behind finding SRC-1 in reviews/verify-report.md).
2. For each chart whose sources changed between two snapshots, print the sources added and removed.

Usage: python check_sources.py <before label> <after label>
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent

with open(ROOT / "data" / "MANIFEST.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
pairs = {(r["url"], r["retrieved"]) for r in rows}
urls = {r["url"] for r in rows}

bad, total = [], 0
for f in sorted((ROOT / "charts").glob("s2-*.json")):
    chart = json.loads(f.read_text(encoding="utf-8"))
    for s in chart["sources"]:
        total += 1
        if (s["url"], s["retrieved"]) not in pairs:
            why = "url in manifest, retrieved differs" if s["url"] in urls else "url not in manifest"
            bad.append(f"{chart['id']}: {why}: {s}")
print(f"1. s2 sources checked against the manifest: {total}, mismatches: {len(bad)}")
for b in bad:
    print("   ", b)

a, b = sys.argv[1], sys.argv[2]
print(f"2. sources added or removed, {a} -> {b}")
for f in sorted((HERE / b / "charts").glob("s2-*.json")):
    new = json.loads(f.read_text(encoding="utf-8"))["sources"]
    old = json.loads((HERE / a / "charts" / f.name).read_text(encoding="utf-8"))["sources"]
    added = [s for s in new if s not in old]
    removed = [s for s in old if s not in new]
    if added or removed:
        print(f"  {f.stem}: {len(old)} -> {len(new)} sources")
        for s in removed:
            print(f"    - {s['name']} | {s['url']} | {s['retrieved']}")
        for s in added:
            print(f"    + {s['name']} | {s['url']} | {s['retrieved']}")
