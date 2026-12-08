"""Compare two hash files written by build_and_hash.py.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/compare_hashes.py <label_a> <label_b>
Prints every file added, removed or changed between the two, and exits 1 if any differ.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
a = json.loads((HERE / f"hashes_{sys.argv[1]}.json").read_text(encoding="utf-8"))
b = json.loads((HERE / f"hashes_{sys.argv[2]}.json").read_text(encoding="utf-8"))
added = sorted(set(b) - set(a))
removed = sorted(set(a) - set(b))
changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
for k in added:
    print("added  ", k)
for k in removed:
    print("removed", k)
for k in changed:
    print("changed", k)
print(f"{len(a)} vs {len(b)} files: {len(added)} added, {len(removed)} removed, {len(changed)} changed")
sys.exit(1 if (added or removed or changed) else 0)
