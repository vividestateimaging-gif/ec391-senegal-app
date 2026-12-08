"""Run every check F-20261207-2 needs and save each output, so a baseline and a later run can be compared.

Adapted from reviews/fix/scratch/F-20261129-9/checks.py (section 7 only here).

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261207-2/checks.py run <label>
        runs the checks below and saves each output to reviews/fix/scratch/F-20261207-2/checks_<label>/<name>.txt
    .venv/bin/python reviews/fix/scratch/F-20261207-2/checks.py diff <label_a> <label_b>
        prints, per check, the exit codes and the output lines that appear in one run and not the other

Checks (read-only, except test_g19_modes.py, which builds into a scratch folder inside analysis/s7/ and deletes it):
  validate          scripts/validate_charts.py (every chart)
  s7_numbers        analysis/s7/check_numbers.py (run with -I, it reads downloaded PDFs)
  s7_g19_modes      analysis/s7/test_g19_modes.py (-I)
  s7_internal_ids   analysis/s7/test_internal_ids.py
  content_s7        scripts/check_content.py s7
  cited_s7          scripts/check_cited_numbers.py s7
  internal_ids      scripts/find_internal_ids.py (every chart and takeaways file)
  plain_s7          reviews/fix/scratch/F-20261207-2/scan_plain.py (file paths and ids in s7 reader-facing text)
Other agents work on s4 and s9 at the same time, so a changed line outside s7 is listed, not assumed mine.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PY = sys.executable
CHECKS = {
    "validate": ["scripts/validate_charts.py"],
    "s7_numbers": ["-I", "analysis/s7/check_numbers.py"],
    "s7_g19_modes": ["-I", "analysis/s7/test_g19_modes.py"],
    "s7_internal_ids": ["analysis/s7/test_internal_ids.py"],
    "content_s7": ["scripts/check_content.py", "s7"],
    "cited_s7": ["scripts/check_cited_numbers.py", "s7"],
    "internal_ids": ["scripts/find_internal_ids.py"],
    "plain_s7": [str(HERE / "scan_plain.py")],
}


def run(label: str) -> None:
    out_dir = HERE / f"checks_{label}"
    out_dir.mkdir(exist_ok=True)
    for name, args in CHECKS.items():
        r = subprocess.run([PY] + args, cwd=ROOT, text=True, capture_output=True)
        text = r.stdout + ("\n--- stderr\n" + r.stderr if r.stderr.strip() else "")
        (out_dir / f"{name}.txt").write_text(f"exit {r.returncode}\n{text}", encoding="utf-8")
        lines = [x for x in text.strip().splitlines() if x.strip()]
        fails = sum(1 for x in lines if x.startswith("FAIL"))
        print(f"{name:16s} exit {r.returncode}  lines {len(lines):4d}  FAIL lines {fails:3d}  last: {lines[-1][:150] if lines else ''}")


def diff(a: str, b: str) -> None:
    for name in CHECKS:
        pa, pb = HERE / f"checks_{a}" / f"{name}.txt", HERE / f"checks_{b}" / f"{name}.txt"
        if not (pa.exists() and pb.exists()):
            print(f"== {name}: missing output ({pa.exists()}, {pb.exists()})")
            continue
        la, lb = pa.read_text(encoding="utf-8").splitlines(), pb.read_text(encoding="utf-8").splitlines()
        only_a = [x for x in la if x not in set(lb)]
        only_b = [x for x in lb if x not in set(la)]
        print(f"== {name}: {la[0]} -> {lb[0]}, {len(only_a)} lines only in {a}, {len(only_b)} only in {b}")
        for x in only_a:
            print(f"   - {x[:300]}")
        for x in only_b:
            print(f"   + {x[:300]}")


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2])
    elif sys.argv[1] == "diff":
        diff(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(f"unknown command {sys.argv[1]}")
