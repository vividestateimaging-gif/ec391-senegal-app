"""Rebuild section 7 (optional) and hash its outputs, so two runs, or before and after, can be compared.

Usage: .venv/bin/python reviews/fix/scratch/F-20261208-1/build_hash_s7.py <label> [build|nobuild] [compare_to_label]
Runs `.venv/bin/python -I analysis/s7/run_all.py` from the repo root (unless nobuild), then writes
scratch/F-20261208-1/hashes_<label>.json with the sha256 of every file under charts/ (all sections, so a stray write
elsewhere shows), analysis/s7/ (caches left out) and content/s7.md. With a third argument, prints the files that differ
from hashes_<compare_to_label>.json and exits 1 if any do.
"""
import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
PY = str(ROOT / ".venv" / "bin" / "python")

label = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else "build"
other = sys.argv[3] if len(sys.argv) > 3 else None
if mode == "build":
    log = HERE / f"build_{label}.log"
    with open(log, "w", encoding="utf-8") as fh:
        r = subprocess.run([PY, "-I", "analysis/s7/run_all.py"], cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
    print(f"s7 build exit {r.returncode}, log {log.relative_to(ROOT)}")
    if r.returncode != 0:
        print(log.read_text(encoding="utf-8")[-4000:])
        sys.exit("build failed")

files = sorted(p for p in (ROOT / "charts").glob("*.json"))
files += sorted(p for p in (ROOT / "analysis" / "s7").rglob("*")
                if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
files.append(ROOT / "content" / "s7.md")
hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
out = HERE / f"hashes_{label}.json"
out.write_text(json.dumps(hashes, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"hashed {len(hashes)} files into {out.relative_to(ROOT)}")
if other:
    old = json.loads((HERE / f"hashes_{other}.json").read_text(encoding="utf-8"))
    diff = sorted(k for k in set(old) | set(hashes) if old.get(k) != hashes.get(k))
    for k in diff:
        print("  differs:", k, "(only in one run)" if k not in old or k not in hashes else "")
    print(f"{len(diff)} file(s) differ from {other}")
    sys.exit(1 if diff else 0)
