"""F-20261125-12: the clean rows that show 0 although the cleaner drops zeros, with their raw IMF values.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_tiny.py
"""
import os

import pandas as pd

ROOT = os.getcwd()
c = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_by_source.csv"), keep_default_na=False, na_values=[""],
                low_memory=False)
cz = c[c["value"] == 0]
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
print(cz[["iso3", "counterpart_iso3", "counterpart", "year", "measure", "data_type", "flag"]].to_string())

ind = {"inward_position": "INWD_D_NETLA_FALL_ALL", "inward_position_equity": "INWD_D_NETLA_F51_ALL",
       "inward_position_debt": "INWD_D_NETLA_FL_ALL", "outward_position": "OTWD_D_NETAL_FALL_ALL",
       "outward_position_equity": "OTWD_D_NETAL_F51_ALL", "outward_position_debt": "OTWD_D_NETAL_FL_ALL"}
r = pd.concat([pd.read_csv(os.path.join(ROOT, "data", "raw", "imf", f), low_memory=False)
               for f in ("imf_dip_SEN_all_indicators.csv", "imf_dip_peers_totals.csv")], ignore_index=True)
r = r[r["INDICATOR"].isin(ind.values())]
print("\nraw OBS_VALUE of those rows:")
for x in cz.itertuples():
    dv = "O" if x.data_type.startswith("official") else "SCC"
    m = r[(r["COUNTRY"] == x.iso3) & (r["DV_TYPE"] == dv) & (r["INDICATOR"] == ind[x.measure])
          & (r["TIME_PERIOD"] == x.year)]
    m = m[m["COUNTERPART_COUNTRY"] == x.counterpart_iso3] if isinstance(x.counterpart_iso3, str) else m
    vals = sorted(set(repr(v) for v in m["OBS_VALUE"] if pd.notna(v) and abs(v) < 0.5))
    print(x.iso3, x.counterpart_iso3, x.counterpart, x.year, x.measure, dv, vals)
nz = r[(r["OBS_VALUE"] != 0) & (r["OBS_VALUE"].abs() < 0.5)]
print(f"\nraw rows with 0 < |OBS_VALUE| < 0.5 (US dollars): {len(nz)}, values {sorted(set(nz['OBS_VALUE']))[:20]}")
