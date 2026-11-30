"""F-20261129-10: run the home-page checks, save their output under a label, and compare two labels.

  save <label>       run each check, save its full output to reviews/fix/scratch/F-20261129-10/checks/<label>/<name>.txt
                     and print the exit code and last lines of each
  compare <a> <b>    print the output lines that are in <b> but not in <a> (new flags) and the reverse

Checks: scripts/check_content.py home, scripts/check_cited_numbers.py home, scripts/find_internal_ids.py
(charts and takeaways, which this task does not touch, run as a guard) and scripts/validate_charts.py.
Home only for the two page checkers, because this task edits content/home.md only and other agents edit other
files at the same time.
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-10/run_checks.py save before
"""
from __future__ import annotations

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent / "checks"
PY = str(ROOT / ".venv" / "bin" / "python")
CHECKS = {
    "check_content": [PY, "scripts/check_content.py", "home"],
    "check_cited_numbers": [PY, "scripts/check_cited_numbers.py", "home"],
    "find_internal_ids": [PY, "scripts/find_internal_ids.py"],
    "validate_charts": [PY, "scripts/validate_charts.py"],
}


def save(label: str) -> None:
    d = OUT / label
    d.mkdir(parents=True, exist_ok=True)
    for name, cmd in CHECKS.items():
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        text = p.stdout + (("\n[stderr]\n" + p.stderr) if p.stderr.strip() else "")
        (d / f"{name}.txt").write_text(text, encoding="utf-8")
        lines = [ln for ln in text.splitlines() if ln.strip()]
        print(f"== {name}: exit {p.returncode}, {len(lines)} lines")
        for ln in lines[-6:]:
            print("   ", ln[:240])


def compare(a: str, b: str) -> None:
    for name in CHECKS:
        la = (OUT / a / f"{name}.txt").read_text(encoding="utf-8").splitlines()
        lb = (OUT / b / f"{name}.txt").read_text(encoding="utf-8").splitlines()
        sa, sb = set(la), set(lb)
        new = [ln for ln in lb if ln not in sa]
        gone = [ln for ln in la if ln not in sb]
        print(f"== {name}: {len(new)} lines only in {b}, {len(gone)} only in {a}")
        for ln in new:
            print(f"   + {ln[:240]}")
        for ln in gone:
            print(f"   - {ln[:240]}")


if __name__ == "__main__":
    if sys.argv[1] == "save":
        save(sys.argv[2])
    else:
        compare(sys.argv[2], sys.argv[3])
