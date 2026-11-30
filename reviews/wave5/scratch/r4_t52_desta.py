"""T5.2-r4: DESTA rows for Senegal's three live agreements (latin-1 encoding).
Run from the repo root: .venv/bin/python -I reviews/wave5/scratch/r4_t52_desta.py
"""
from pathlib import Path

import pandas as pd

RAW = Path(__file__).resolve().parents[3] / "data" / "raw" / "desta"
PAT = r"ECOWAS|WAEMU|UEMOA|African Continental|AfCFTA|Economic Community of West"
for name in ("desta_list_of_treaties_02_03.csv", "desta_indices_version_02_03.csv"):
    try:
        df = pd.read_csv(RAW / name, dtype=str, encoding="latin-1")
    except Exception as e:
        print(name, "failed:", e)
        continue
    print("##", name, df.shape)
    print("columns:", list(df.columns)[:40])
    m = df.astype(str).apply(lambda r: r.str.contains(PAT, case=False, na=False).any(), axis=1)
    for _, r in df[m].iterrows():
        print("-", " | ".join(f"{k}={v}" for k, v in r.items() if isinstance(v, str) and v and v != "nan")[:700])
