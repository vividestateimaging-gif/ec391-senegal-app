"""T5.1 r4: compare my SSA and economy sets (raw WB metadata) with data/clean/regions.csv read with keep_default_na=False."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
r = pd.read_csv("data/clean/regions.csv", keep_default_na=False)
print(r.columns.tolist())
isoc = [c for c in r.columns if c.lower() in ("iso3", "id", "code")][0]
regc = "region"
ssa_csv = set(r[r[regc].astype(str).str.strip() == "Sub-Saharan Africa"][isoc])
mine = L.ssa()
print("regions.csv SSA:", len(ssa_csv), "| mine:", len(mine), "| equal:", ssa_csv == mine, "| diff:", sorted(ssa_csv ^ mine))
print("NAM in both:", "NAM" in ssa_csv, "NAM" in mine)
r2 = pd.read_csv("data/clean/regions.csv")
print("with default NA handling, rows with NaN iso2-like fields:", int(r2.isna().any(axis=1).sum()))
