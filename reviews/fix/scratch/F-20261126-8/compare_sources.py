"""F-20261126-8 scratch: compare the sources of s7-agreements and s7-integration-stages between two snapshots as sets,
and confirm nothing but sources changed in those two charts. Also checks every new DESTA URL against data/MANIFEST.csv.
Run: .venv/bin/python reviews/fix/scratch/F-20261126-8/compare_sources.py before run1
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
a, b = sys.argv[1], sys.argv[2]
A = json.loads((HERE / f"snap_{a}.json").read_text(encoding="utf-8"))
B = json.loads((HERE / f"snap_{b}.json").read_text(encoding="utf-8"))
man = list(csv.DictReader(open(ROOT / "data" / "MANIFEST.csv", encoding="utf-8")))
man_urls = {(r["url"], r["retrieved"]) for r in man}

for cid in ("s7-agreements", "s7-integration-stages"):
    k = f"charts/{cid}.json"
    ca, cb = json.loads(A[k]["text"]), json.loads(B[k]["text"])
    other = sorted(f for f in set(ca) | set(cb) if f != "sources" and ca.get(f) != cb.get(f))
    sa = {json.dumps(s, sort_keys=True) for s in ca["sources"]}
    sb = {json.dumps(s, sort_keys=True) for s in cb["sources"]}
    print(f"== {cid}: fields other than sources that changed: {other or 'none'}")
    print(f"   sources before {len(ca['sources'])}, after {len(cb['sources'])}")
    for s in sorted(sa - sb):
        print("   removed:", s)
    for s in sorted(sb - sa):
        d = json.loads(s)
        print("   added:  ", s, "| in manifest with this date:", (d["url"], d["retrieved"]) in man_urls)
    landing = [s for s in cb["sources"] if s["url"].rstrip("/").endswith("/downloads")]
    print("   landing page still cited:", bool(landing))
    order_a = [s["name"] for s in ca["sources"] if "DESTA" not in s["name"]]
    order_b = [s["name"] for s in cb["sources"] if "DESTA" not in s["name"]]
    print("   non-DESTA sources same and in the same order:", order_a == order_b)
