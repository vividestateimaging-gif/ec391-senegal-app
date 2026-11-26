"""F-20261125-12 baseline: hashes of every file scripts/t14_fdi/clean_fdi.py writes, and a profile of the
IMF DIP zeros in the raw files (read only). Run from the repo root:
    .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_baseline.py before|after
Writes reviews/fix/scratch/F-20261125-12/hashes_<label>.json and prints the profile.
"""
import hashlib
import json
import os
import sys

import pandas as pd

ROOT = os.getcwd()
assert os.path.exists(os.path.join(ROOT, "scripts", "t14_fdi", "clean_fdi.py")), "run from the repo root"
OUT = os.path.join(ROOT, "reviews", "fix", "scratch", "F-20261125-12")
LABEL = sys.argv[1] if len(sys.argv) > 1 else "before"

FILES = ["data/clean/fdi_flows_stocks.csv", "data/clean/fdi_components.csv", "data/clean/fdi_by_source.csv",
         "data/clean/fdi_by_sector.csv", "data/clean/fdi_greenfield_ma.csv", "data/manifest/T1.4.csv",
         "data/MANIFEST.csv"]


def sha(p):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, p), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


info = {}
for p in FILES:
    with open(os.path.join(ROOT, p), "rb") as f:
        b = f.read()
    info[p] = {"sha256": sha(p), "bytes": len(b), "crlf": b.count(b"\r\n"), "lf": b.count(b"\n")}
with open(os.path.join(OUT, f"hashes_{LABEL}.json"), "w", encoding="utf-8") as f:
    json.dump(info, f, indent=1)
for p, v in info.items():
    print(f"{p}: sha256 {v['sha256']} bytes {v['bytes']} CRLF {v['crlf']} LF {v['lf']}")

if LABEL != "before":
    sys.exit(0)

# ---------------------------------------------------------------- raw IMF DIP zeros
IND = {"INWD_D_NETLA_FALL_ALL", "INWD_D_NETLA_F51_ALL", "INWD_D_NETLA_FL_ALL", "OTWD_D_NETAL_FALL_ALL",
       "OTWD_D_NETAL_F51_ALL", "OTWD_D_NETAL_FL_ALL"}
parts = []
for fn in ("imf_dip_SEN_all_indicators.csv", "imf_dip_peers_totals.csv"):
    d = pd.read_csv(os.path.join(ROOT, "data", "raw", "imf", fn), low_memory=False)
    d["file"] = fn
    parts.append(d)
    print(f"\n{fn}: {len(d)} rows, reporters {sorted(d['COUNTRY'].unique())}, DV_TYPE {sorted(d['DV_TYPE'].unique())}, "
          f"indicators {d['INDICATOR'].nunique()}, STATUS {d['STATUS'].value_counts(dropna=False).to_dict()}")
r = pd.concat(parts, ignore_index=True)
key = ["COUNTRY", "DV_TYPE", "INDICATOR", "COUNTERPART_COUNTRY", "TIME_PERIOD"]
dup = r[r.duplicated(key, keep=False)]
print(f"\nrows duplicated across or within the two files on {key}: {len(dup)}")
s = r[r["INDICATOR"].isin(IND)]
z = s[s["OBS_VALUE"] == 0]
print(f"six position indicators: {len(s)} rows, of which OBS_VALUE == 0: {len(z)} "
      f"(G001 world total {int((z['COUNTERPART_COUNTRY'] == 'G001').sum())}, partners "
      f"{int((z['COUNTERPART_COUNTRY'] != 'G001').sum())})")
print(f"STATUS on the zero rows: {z['STATUS'].value_counts(dropna=False).to_dict()}")
print(f"confidential rows with a value: {int(((s['STATUS'] == 'C') & s['OBS_VALUE'].notna()).sum())}, "
      f"confidential rows that are zero: {int(((s['STATUS'] == 'C') & (s['OBS_VALUE'] == 0)).sum())}")
zp = z[z["COUNTERPART_COUNTRY"] != "G001"]
t = zp.groupby(["COUNTRY", "DV_TYPE", "TIME_PERIOD"]).size().unstack("TIME_PERIOD", fill_value=0)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
print("\npartner zero rows (six indicators) by reporter, data type and year:")
print(t.to_string())
print("\nSenegal only, partner zero rows by data type, indicator and year:")
print(zp[zp["COUNTRY"] == "SEN"].groupby(["DV_TYPE", "INDICATOR", "TIME_PERIOD"]).size().unstack("TIME_PERIOD", fill_value=0).to_string())

print("\nzeros named in the brief (raw rows):")
want = [("SEN", "O", "INWD_D_NETLA_FALL_ALL", "AUS", 2011), ("SEN", "O", "INWD_D_NETLA_FALL_ALL", "AUS", 2012),
        ("SEN", "O", "INWD_D_NETLA_FALL_ALL", "NLD", 2012)]
for c, dv, ind, cp, y in want:
    m = s[(s["COUNTRY"] == c) & (s["DV_TYPE"] == dv) & (s["INDICATOR"] == ind) & (s["COUNTERPART_COUNTRY"] == cp)
          & (s["TIME_PERIOD"] == y)]
    print(c, dv, ind, cp, y, m[["OBS_VALUE", "STATUS", "file"]].to_dict("records"))
m = s[(s["COUNTRY"] == "SEN") & (s["DV_TYPE"] != "O") & (s["INDICATOR"] == "INWD_D_NETLA_FALL_ALL")
      & (s["COUNTERPART_COUNTRY"] == "IDN")]
print("SEN derived INWD_D_NETLA_FALL_ALL IDN, all years:", m[["DV_TYPE", "TIME_PERIOD", "OBS_VALUE", "STATUS"]].to_dict("records"))

# ---------------------------------------------------------------- current clean file
c = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_by_source.csv"), keep_default_na=False, na_values=[""],
                low_memory=False)
print(f"\nclean fdi_by_source.csv: {len(c)} rows, columns {list(c.columns)}")
print(f"flag values: {c['flag'].value_counts(dropna=False).to_dict()}")
cz = c[c["value"] == 0]
print(f"clean rows with value 0: {len(cz)}, by source and counterpart_type: "
      f"{cz.groupby(['source', 'counterpart_type']).size().to_dict()}")
print(f"data_type values: {c['data_type'].value_counts().to_dict()}")

# ---------------------------------------------------------------- other sources' zeros (left as they are)
o = pd.read_csv(os.path.join(ROOT, "data", "raw", "oecd_fdi", "oecd_fdi_by_counterpart_SEN.csv"), low_memory=False)
print(f"\nOECD raw rows with OBS_VALUE == 0 (dropped by the cleaner): {int((o['OBS_VALUE'] == 0).sum())} of {len(o)}")
