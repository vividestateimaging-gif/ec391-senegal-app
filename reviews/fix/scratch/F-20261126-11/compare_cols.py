"""F-20261126-11 scratch: compare two measure_tables.mjs runs.

Prints, per table chart and viewport, the box and table widths, the min-content width, the table height
and the column widths in both runs. With ids given, only those tables.

Usage: .venv/bin/python reviews/fix/scratch/F-20261126-11/compare_cols.py <labelA> <labelB> [id ...]
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(label):
    data = json.loads((HERE / f"measure-{label}.json").read_text())
    out = {}
    for p in data["pages"]:
        for t in p["tables"]:
            out[(p["viewport"], t["id"])] = t
    return out


a_label, b_label = sys.argv[1], sys.argv[2]
ids = set(sys.argv[3:])
a, b = load(a_label), load(b_label)
worse = []
for key in sorted(set(a) | set(b)):
    vp, tid = key
    if ids and tid not in ids:
        continue
    ta, tb = a.get(key), b.get(key)
    if not ta or not tb:
        print(f"{vp} {tid}: missing in {'A' if not ta else 'B'}")
        continue
    dh = tb["tableH"] - ta["tableH"]
    flag = ""
    if tb["overflow"] > 1 and ta["overflow"] <= 1:
        flag = " NEW OVERFLOW"
    elif dh > 40:
        flag = " TALLER"
    if flag or ids:
        print(
            f"{vp:6s} {tid:30s} box {ta['boxW']}->{tb['boxW']} table {ta['tableW']}->{tb['tableW']} "
            f"min {ta['minContentW']}->{tb['minContentW']} over {ta['overflow']}->{tb['overflow']} "
            f"h {ta['tableH']}->{tb['tableH']} ({dh:+d}) lines {max(ta['lines'])}->{max(tb['lines'])}{flag}"
        )
        if ids or flag:
            print(f"        cols A {ta['colW']}")
            print(f"        cols B {tb['colW']}")
    if flag:
        worse.append((vp, tid, flag.strip(), dh))
print()
print(f"{len(worse)} table(s) flagged (new overflow, or more than 40 px taller):")
for w in worse:
    print("  ", *w)
