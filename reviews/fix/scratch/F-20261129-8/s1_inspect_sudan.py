"""F-20261129-8 step 3: inspect UNCTAD codes 729 (Sudan), 736 (Sudan ...2011) and 728 (South Sudan).

Read-only. Prints which years each code has values for, per measure and unit, in the raw file and the clean file,
and whether 729 and 736 overlap in any year (an overlap would double count or break a pivot after mapping both
to SDN).
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261129-8/s1_inspect_sudan.py
"""
import os

import pandas as pd

ROOT = os.getcwd()
raw = pd.read_csv(os.path.join(ROOT, "data", "raw", "unctadstat", "US_FdiFlowsStock.csv"),
                  dtype={"Economy": str, "Flow": str, "Direction": str}, low_memory=False)
print("raw columns:", list(raw.columns))
sub = raw[raw["Economy"].isin(["729", "736", "728"])]
print(sub[["Economy", "Economy Label"]].drop_duplicates().to_string())
usd = "Millions of US$ at current prices"
for (code, fl, di), g in sub.groupby(["Economy", "Flow Label", "Direction Label"]):
    have = sorted(g.loc[g[usd].notna(), "Year"].astype(int))
    allyears = sorted(g["Year"].astype(int))
    print(f"raw {code} {fl}/{di}: rows {len(g)} years {allyears[0]}-{allyears[-1]}, USD values in "
          f"{have[0] if have else None}-{have[-1] if have else None} ({len(have)} years)")
# overlap 729 vs 736 per measure, any unit with a value
cols = [usd, "Percentage of total world", "Percentage of Gross Domestic Product",
        "Percentage of Gross Fixed Capital Formation"]
for (fl, di), g in sub.groupby(["Flow Label", "Direction Label"]):
    for col in cols:
        a = set(g.loc[(g["Economy"] == "729") & g[col].notna(), "Year"].astype(int))
        b = set(g.loc[(g["Economy"] == "736") & g[col].notna(), "Year"].astype(int))
        print(f"overlap {fl}/{di} {col[:30]}: 729 {min(a) if a else None}-{max(a) if a else None}, "
              f"736 {min(b) if b else None}-{max(b) if b else None}, both {sorted(a & b)}")
# rows (any value or a missing-value reason) per code and year in the raw file
for code in ("729", "736"):
    g = sub[sub["Economy"] == code]
    print(code, "raw years present (any row):", sorted(set(g["Year"].astype(int)))[:3], "...",
          sorted(set(g["Year"].astype(int)))[-3:])

clean = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_flows_stocks.csv"), dtype={"unctad_code": str},
                    keep_default_na=False, na_values=[""])
c = clean[clean["unctad_code"].isin(["729", "736", "728"])]
print("\nclean rows by code, row_type, iso3:")
print(c.groupby(["unctad_code", "row_type", "iso3"], dropna=False).size().to_string())
for (code, meas, unit), g in c.groupby(["unctad_code", "measure", "unit"]):
    ys = sorted(g["year"].astype(int))
    vals = g["value"].notna().sum()
    print(f"clean {code} {meas} [{unit}]: {len(g)} rows {ys[0]}-{ys[-1]}, {vals} with a value, "
          f"flags: {sorted(set(g['flag'].dropna()))[:4]}")
# would mapping 736 -> SDN duplicate any (iso3, year, measure, unit) key?
k = c.copy()
k.loc[k["unctad_code"] == "736", "iso3"] = "SDN"
dup = k[k["iso3"] == "SDN"].duplicated(["iso3", "year", "measure", "unit"], keep=False)
print("\nduplicate SDN keys after mapping 736:", int(dup.sum()))
if dup.any():
    print(k[k["iso3"] == "SDN"][dup].sort_values(["measure", "unit", "year"]).to_string())
print("\nhistoric codes in clean file:")
h = clean[clean["row_type"] == "former economy"][["unctad_code", "economy"]].drop_duplicates()
print(h.to_string())
