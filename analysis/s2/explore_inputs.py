"""Explore the T2.2 inputs: columns, indicator codes, coverage for SEN and peers.

Prints only. Writes nothing. Run: .venv/bin/python analysis/s2/explore_inputs.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
FOCUS = ["SEN", "CIV", "GHA", "MLI", "SSF", "WLD"]

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_colwidth", 90)

FILES = ["macro_gdp.csv", "macro_poverty.csv", "gov_wgi.csv", "gov_cpi.csv",
         "gov_lpi.csv", "gov_bready.csv", "gov_doing_business.csv"]

for f in FILES:
    df = pd.read_csv(CLEAN / f, keep_default_na=False, na_values=[""])
    print("=" * 100)
    print(f, df.shape)
    print(list(df.columns))
    codes = df.groupby(["indicator_code"]).agg(
        name=("indicator_name", "first"), unit=("unit", "first"),
        n=("value", "size"), y0=("year", "min"), y1=("year", "max"))
    print(codes.to_string())
    print("sources:", df["source"].unique()[:5])
    sub = df[df["iso3"].isin(FOCUS)]
    cov = sub.dropna(subset=["value"]).groupby(["indicator_code", "iso3"])["year"].agg(["min", "max", "count"])
    print(cov.unstack("iso3").to_string())

r = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
print("=" * 100)
print("regions.csv", r.shape)
print(list(r.columns))
print(r.head(3).to_string())
print(r["region_code"].value_counts().to_string())
print("is_aggregate counts:", r["is_aggregate"].value_counts().to_dict())
print(r[r["iso3"].isin(["SEN", "NAM", "TWN", "SSF"])].to_string())
print("non-WB rows:")
print(r[(r["region_code"] == "") & (r["is_aggregate"].astype(str) == "0")].to_string())
