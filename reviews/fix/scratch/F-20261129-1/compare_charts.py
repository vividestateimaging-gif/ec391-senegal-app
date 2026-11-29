"""Compare the current charts/s3-*, s7-* and gravity-* files with the snapshot taken before any edit
(before_hashes.json and before_snapshot.json, written by hash_charts.py in attempt 1).

For every file whose bytes changed it lists each JSON path whose value changed. Numeric leaves (int, float) must not
change at all, and the script says so loudly if one did. For each changed string it prints the numbers it contains
before and after, so a reader can see whether a number moved or only words did.

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261129-1/compare_charts.py
"""
import hashlib
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREFIXES = ("s3-", "s7-", "gravity-")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def leaves(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path, obj


def main() -> None:
    before_h = json.loads((HERE / "before_hashes.json").read_text())
    before_s = json.loads((HERE / "before_snapshot.json").read_text())
    now = {p.name: p for p in (REPO / "charts").glob("*.json") if p.name.startswith(PREFIXES)}
    print(f"before: {len(before_h)} files, now: {len(now)} files")
    print("only before:", sorted(before_h.keys() - now.keys()), "| only now:", sorted(now.keys() - before_h.keys()))
    changed = sorted(n for n in before_h.keys() & now.keys()
                     if hashlib.sha256(now[n].read_bytes()).hexdigest() != before_h[n])
    print(f"files with different bytes: {len(changed)} {changed}")
    numeric_moves = 0
    for n in changed:
        old = dict(leaves(before_s[n]))
        new = dict(leaves(json.loads(now[n].read_text(encoding="utf-8"))))
        paths = sorted(k for k in old.keys() | new.keys() if old.get(k, "<absent>") != new.get(k, "<absent>"))
        print(f"\n== {n}: {len(paths)} changed field(s)")
        for k in paths:
            o, w = old.get(k, "<absent>"), new.get(k, "<absent>")
            if not (isinstance(o, str) and isinstance(w, str)):
                numeric_moves += 1
                print(f"  !! NON-STRING CHANGE at {k}: {o!r} -> {w!r}")
                continue
            no, nw = NUM.findall(o), NUM.findall(w)
            print(f"  {k}")
            print(f"     numbers before: {no}")
            print(f"     numbers after:  {nw}")
            print(f"     removed: {sorted(set(no) - set(nw))} | added: {sorted(set(nw) - set(no))}")
            print(f"     before: {o}")
            print(f"     after:  {w}")
    print(f"\nnon-string (numeric) changes: {numeric_moves}")


if __name__ == "__main__":
    main()
