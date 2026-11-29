"""Scratch for F-20261126-12 (read-only): the six-digit split inside Senegal's lead headings, 2023 and 2024, from
data/clean/trade_sen_hs6.parquet, with the CEPII and Comtrade names from data/clean/hs_names.csv. Used for the
AI-check entry on HS 6704 ("human hair" was typed, the data say synthetic textile materials) and to confirm the
lead six-digit line behind every heading name in s4-chapter-detail. Loads analysis/s3/common.py under a distinct
module name because analysis/s4/common.py has the same file name."""
import importlib.util
import pathlib

import pandas as pd

ROOT = pathlib.Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
spec = importlib.util.spec_from_file_location("s3_common", ROOT / "analysis" / "s3" / "common.py")
s3c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s3c)

hs = s3c.hs_names()
h6name = dict(zip(hs.loc[hs["level"] == "6", "code"], hs.loc[hs["level"] == "6", "name"]))
h6cepii = dict(zip(hs.loc[hs["level"] == "6", "code"], hs.loc[hs["level"] == "6", "name_cepii_baci"]))

sen = pd.read_parquet(ROOT / "data" / "clean" / "trade_sen_hs6.parquet")
sen = sen[sen["flow"] == "export"].copy()
sen["hs4"] = sen["hs4"].astype(str).str.zfill(4)
sen["hs6"] = sen["hs6"].astype(str).str.zfill(6)

for code in ["6704", "2614", "1202", "2523", "0303", "1604", "2809", "2710", "7108"]:
    for year in (2023, 2024):
        d = sen[(sen["hs4"] == code) & (sen["year"] == year)].groupby("hs6")["value_kusd"].sum().sort_values(ascending=False)
        tot = d.sum()
        print(f"{code} {year} total {tot:,.1f} kUSD")
        for h6, v in d.items():
            print(f"   {h6} {100 * v / tot:5.1f}%  comtrade: {h6name.get(h6)!r}  cepii: {h6cepii.get(h6)!r}")
