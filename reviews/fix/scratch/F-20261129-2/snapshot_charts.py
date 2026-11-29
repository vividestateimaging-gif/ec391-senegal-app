"""Copy charts/s9-*.json into reviews/fix/scratch/F-20261129-2/<label>/ and, when the label is "before", check that each
file's sha256 equals the one recorded in hashes_before.json (taken before any edit in attempt 1).
Usage: .venv/bin/python reviews/fix/scratch/F-20261129-2/snapshot_charts.py <label>
"""
import hashlib
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else "now"
target = HERE / label
target.mkdir(exist_ok=True)

baseline = json.loads((HERE / "hashes_before.json").read_text(encoding="utf-8"))
mismatch = []
n = 0
for p in sorted((ROOT / "charts").glob("s9-*.json")):
    shutil.copy2(p, target / p.name)
    n += 1
    if label == "before":
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        if p.name not in baseline or baseline[p.name]["file_sha256"] != sha:
            mismatch.append(p.name)
print(f"copied {n} s9 chart files -> {target.relative_to(ROOT)}")
if label == "before":
    if mismatch:
        print("WARNING: these files differ from hashes_before.json:", ", ".join(mismatch))
    else:
        print(f"all {n} files match hashes_before.json (the baseline taken before any edit)")
