"""Exploration: agreements and bloc facts, compact view. Prints only.

Run: .venv/bin/python analysis/s7/explore_agreements.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 300)
pd.set_option("display.max_columns", 60)
pd.set_option("display.max_colwidth", 400)
pd.set_option("display.max_rows", 500)

a = pd.read_csv(CLEAN / "policy_agreements.csv", keep_default_na=False, na_values=[""], dtype={"desta_number": str, "base_treaty": str})
cols = ["desta_number", "agreement", "entry_type", "membership_type", "year_signed", "year_in_force_desta", "n_members",
        "agreement_type", "scope", "depth_index", "full_fta", "standards", "investments", "services", "procurement",
        "competition", "iprs", "wto_rta_id", "wto_type", "wto_coverage", "wto_notification", "wto_status",
        "wto_signature_goods", "wto_in_force_goods", "wto_inactive_date"]
for _, r in a.iterrows():
    print("-" * 80)
    for c in cols:
        print(f"  {c}: {r[c]}")
    print(f"  status_note: {r['status_note']}")
    print(f"  status_source: {r['status_source']}")
    print(f"  depth_index_source: {r['depth_index_source']}")
