"""Run the section 9 build twice and check that every output file is byte-identical (re-runnable, deterministic).
Run: .venv/bin/python analysis/s9/verify_rerun.py
"""
from __future__ import annotations

import hashlib
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def outputs() -> list[pathlib.Path]:
    return sorted(ROOT.glob("charts/s9-*.json")) + [HERE / "takeaways.md", ROOT / "data" / "clean" / "s9_case_timeline.csv",
                                                     ROOT / "data" / "MANIFEST.csv", ROOT / "data" / "manifest" / "T2.9.csv"]


def hashes() -> dict[str, str]:
    return {str(p.relative_to(ROOT)): hashlib.sha1(p.read_bytes()).hexdigest() for p in outputs()}


def run() -> None:
    subprocess.run([sys.executable, str(HERE / "run_all.py")], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    run()
    h1 = hashes()
    run()
    h2 = hashes()
    diff = sorted(k for k in set(h1) | set(h2) if h1.get(k) != h2.get(k))
    for k, v in sorted(h2.items()):
        print(v, k)
    if diff:
        print("\nFILES DIFFER BETWEEN RUNS:", ", ".join(diff))
        sys.exit(1)
    print(f"\n{len(h2)} output files identical across two runs")
