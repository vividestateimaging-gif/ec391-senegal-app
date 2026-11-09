"""List the data/MANIFEST.csv raw-file rows behind the T2.2 inputs.

Prints only. Run: .venv/bin/python analysis/s2/explore_manifest.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
m = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)

FRAGMENTS = [
    "data/raw/wdi/NY.GDP.", "data/raw/wdi/SI.POV.", "data/raw/wdi/IC.BRE.",
    "data/raw/wdi/country_metadata", "data/raw/wdi/footnotes",
    "data/raw/wdi_archive/", "data/raw/wgi/", "data/raw/lpi/",
    "data/raw/ti_cpi/", "data/raw/doing_business/",
]
for frag in FRAGMENTS:
    hit = m[m["file"].str.contains(frag, regex=False)]
    print("=" * 100)
    print(frag, len(hit), "rows")
    for _, r in hit.iterrows():
        print(" ", r["file"])
        print("     url:", r["url"], "| retrieved:", r["retrieved"], "| source:", r["source"])
        print("     notes:", r["notes"][:220])
