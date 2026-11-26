"""F-20261125-13 scratch: run analysis/s7/run_all.py twice and confirm every section 7 output is byte-identical.

Also hashes the inputs that another task may be changing at the same time (data/MANIFEST.csv and the FDI clean files),
before and after each run, so a difference can be traced to a data change or to the build.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-13/determinism.py
"""
import hashlib
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
INPUTS = ["data/MANIFEST.csv", "data/clean/fdi_sector_flows.csv", "data/clean/fdi_by_source.csv",
          "data/clean/fdi_by_sector.csv", "data/clean/policy_case_facts.csv"]


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def outputs() -> dict:
    files = (sorted(ROOT.glob("charts/s7-*.json")) + [ROOT / "analysis/s7/takeaways.md"]
             + sorted((ROOT / "analysis/s7/facts").glob("*.json")))
    return {str(f.relative_to(ROOT)): sha(f) for f in files}


def inputs() -> dict:
    return {p: sha(ROOT / p) for p in INPUTS}


snaps, ins = [], [inputs()]
for i in (1, 2):
    r = subprocess.run([sys.executable, "-I", str(ROOT / "analysis/s7/run_all.py")], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr)
        sys.exit(f"run {i} failed")
    snaps.append(outputs())
    ins.append(inputs())
    print(f"run {i}: {len(snaps[-1])} outputs, last line: {r.stdout.strip().splitlines()[-1]}")

diff = sorted(k for k in set(snaps[0]) | set(snaps[1]) if snaps[0].get(k) != snaps[1].get(k))
moved = sorted(p for p in INPUTS if len({d[p] for d in ins}) > 1)
combined = hashlib.sha256("".join(f"{k}{v}" for k, v in sorted(snaps[1].items())).encode()).hexdigest()
print(f"outputs that differ between the two runs: {diff or 'none'}")
print(f"inputs that changed during the check: {moved or 'none'}")
print(f"combined sha256 of the {len(snaps[1])} outputs: {combined}")
for p in INPUTS:
    print(f"  input {p}: {ins[-1][p][:16]}")
sys.exit(1 if diff else 0)
