"""Exploration: bloc facts, case facts, NTMs and BITs, one record per block. Prints only.

Run: .venv/bin/python analysis/s7/explore_blocs.py [stem]
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 300)
pd.set_option("display.max_colwidth", 600)

stems = sys.argv[1:] or ["policy_blocs", "policy_case_facts"]
for stem in stems:
    df = pd.read_csv(CLEAN / f"{stem}.csv", keep_default_na=False, na_values=[""], dtype=str)
    print("=" * 100)
    print(stem, df.shape, list(df.columns))
    for _, r in df.iterrows():
        print("-" * 60)
        for c in df.columns:
            if pd.notna(r[c]):
                print(f"  {c}: {r[c]}")
