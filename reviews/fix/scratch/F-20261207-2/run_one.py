"""Run one section 7 build script the way analysis/s7/run_all.py does (its folder on the import path), so it can be
run alone with -I while it reads downloaded PDFs.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261207-2/run_one.py tpr_facts.py
"""
from __future__ import annotations

import pathlib
import runpy
import sys

S7 = pathlib.Path(__file__).resolve().parents[4] / "analysis" / "s7"
sys.path.insert(0, str(S7))
for name in sys.argv[1:]:
    print(f"--- {name}")
    runpy.run_path(str(S7 / name), run_name="__main__")
