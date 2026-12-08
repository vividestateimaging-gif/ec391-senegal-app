"""Rebuild the given sections and hash every output file, so two runs (or before and after) can be compared.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/build_and_hash.py <label> <section> [<section> ...]
  sections: s1 s2 s3 s5 s6 s7 gravity, or "none" to hash without building
Writes reviews/fix/scratch/F-20261129-12/hashes_<label>.json (path -> sha256 of every file under charts/,
analysis/ and content/, caches and this scratch folder left out) and logs/<label>_<section>.log (build output).
Each build runs as .venv/bin/python -I <script> from the repo root and must exit 0.
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
PY = str(ROOT / ".venv" / "bin" / "python")
BUILD = {"s1": "analysis/s1/run_all.py", "s2": "analysis/s2/run_all.py", "s3": "analysis/s3/run_all.py",
         "s5": "analysis/s5/run_all.py", "s6": "analysis/s6/run_all.py", "s7": "analysis/s7/run_all.py",
         "gravity": "analysis/gravity/gravity.py"}
# s3's run_all imports its modules by name from its own folder (our code, not a download folder), so it runs
# without -I, as its docstring says. The others put their folder on sys.path themselves and run with -I.
NO_ISOLATE = {"s3"}

label, sections = sys.argv[1], sys.argv[2:]
(HERE / "logs").mkdir(exist_ok=True)
for sec in sections:
    if sec == "none":
        continue
    t0 = time.time()
    log = HERE / "logs" / f"{label}_{sec}.log"
    with open(log, "w", encoding="utf-8") as fh:
        cmd = [PY, BUILD[sec]] if sec in NO_ISOLATE else [PY, "-I", BUILD[sec]]
        r = subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
    print(f"{sec}: exit {r.returncode} in {time.time() - t0:.0f}s, log {log.relative_to(ROOT)}")
    if r.returncode != 0:
        print(log.read_text(encoding="utf-8")[-3000:])
        sys.exit(f"build of {sec} failed")

hashes = {}
for top in ("charts", "analysis", "content"):
    for p in sorted((ROOT / top).rglob("*")):
        if p.is_dir() or "__pycache__" in p.parts or p.suffix == ".pyc":
            continue
        hashes[str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
out = HERE / f"hashes_{label}.json"
out.write_text(json.dumps(hashes, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"hashed {len(hashes)} files into {out.relative_to(ROOT)}")
