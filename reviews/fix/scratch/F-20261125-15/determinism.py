"""F-20261125-15 scratch: run analysis/s7/run_all.py twice and confirm every section 7 output is byte-identical
between the two runs and to the committed copy at git HEAD.

Also hashes the inputs the s7 build reads (and the s6 charts the s7 page cites, which another task is rebuilding
right now) before and after each run, so a difference can be traced to an input change or to the build.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-15/determinism.py
Writes nothing itself (run_all.py rewrites charts/s7-*.json, analysis/s7/takeaways.md and analysis/s7/facts/).
"""
import hashlib
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
INPUT_GLOBS = ["data/MANIFEST.csv", "data/clean/policy_*.csv", "data/clean/fdi_by_source.csv",
               "data/clean/fdi_sector_flows.csv", "data/clean/regions.csv", "config/peers.json",
               "research/policy-brief.md", "charts/s6-*.json"]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def outputs() -> dict:
    files = (sorted(ROOT.glob("charts/s7-*.json")) + [ROOT / "analysis/s7/takeaways.md"]
             + sorted((ROOT / "analysis/s7/facts").glob("*.json")))
    return {str(f.relative_to(ROOT)): sha(f.read_bytes()) for f in files}


def inputs() -> dict:
    return {str(f.relative_to(ROOT)): sha(f.read_bytes()) for g in INPUT_GLOBS for f in sorted(ROOT.glob(g))}


def head(path: str):
    r = subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True)
    return sha(r.stdout) if r.returncode == 0 else None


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
not_head = sorted(k for k, v in snaps[1].items() if head(k) != v)
moved = sorted(p for p in set().union(*ins) if len({d.get(p) for d in ins}) > 1)
combined = sha("".join(f"{k}{v}" for k, v in sorted(snaps[1].items())).encode())
print(f"outputs that differ between the two runs: {diff or 'none'}")
print(f"outputs that differ from git HEAD: {not_head or 'none'}")
print(f"inputs (and cited s6 charts) that changed during the check: {moved or 'none'}")
print(f"combined sha256 of the {len(snaps[1])} outputs: {combined}")
sys.exit(1 if diff else 0)
