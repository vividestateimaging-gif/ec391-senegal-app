"""Print the shape and contents of every section 7 input. Exploration only, writes nothing.

Run: .venv/bin/python analysis/s7/explore_inputs.py [file-stem]
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_colwidth", 120)
pd.set_option("display.max_rows", 400)

FILES = ["policy_tariffs", "policy_tariffs_freqdist", "policy_tariffs_duties_faced", "policy_agreements",
         "policy_blocs", "policy_ntm", "policy_bits", "policy_case_facts"]

want = sys.argv[1:] or FILES
for stem in want:
    df = pd.read_csv(CLEAN / f"{stem}.csv", keep_default_na=False, na_values=[""])
    print("=" * 100)
    print(stem, df.shape)
    print(list(df.columns))
    for col in df.columns:
        n = df[col].nunique(dropna=True)
        if n <= 40:
            print(f"  {col}: {n} unique -> {sorted(map(str, df[col].dropna().unique()))}")
        else:
            print(f"  {col}: {n} unique")
    print(df.head(8).to_string())
