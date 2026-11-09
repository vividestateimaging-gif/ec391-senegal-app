"""Print the structure of the section 6 inputs (exploration only, writes nothing).

Run: .venv/bin/python analysis/s6/explore_inputs.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 400)
pd.set_option("display.max_colwidth", 120)


def load(name, **kw):
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


fs = load("fdi_flows_stocks.csv", dtype={"unctad_code": str})
print("=== fdi_flows_stocks", fs.shape)
print(fs.groupby(["measure", "unit"]).size())
print(fs["row_type"].value_counts())
print(fs["flag"].value_counts().head(20))
print(fs["source"].value_counts())
sen = fs[fs["iso3"] == "SEN"]
print(sen.pivot_table(index="year", columns="measure", values="value").round(3).to_string())
print("aggregates:", sorted(fs.loc[fs["row_type"] == "aggregate", "economy"].unique()))
print("economies without iso3:", fs.loc[(fs["row_type"] == "economy") & (fs["iso3"].isna()), "economy"].unique())
print("n economies with iso3:", fs.loc[fs["row_type"] == "economy", "iso3"].nunique())

fc = load("fdi_components.csv")
print("=== fdi_components", fc.shape)
print(fc.groupby(["source", "measure", "instrument", "unit"]).size())
print(fc[fc["iso3"] == "SEN"].pivot_table(index="year", columns=["source", "measure", "instrument"], values="value").tail(20).round(1).T.to_string())
print(fc["flag"].value_counts())

fb = load("fdi_by_source.csv")
print("=== fdi_by_source", fs.shape)
print(fb.groupby(["source", "data_type", "measure", "unit"]).size())
print(fb["counterpart_type"].value_counts())
print(fb["flag"].value_counts())
print(fb.loc[fb["iso3"] == "SEN"].groupby(["source", "data_type", "measure"])["year"].agg(["min", "max", "nunique"]))
print("iso3 values:", fb["iso3"].unique())

gm = load("fdi_greenfield_ma.csv")
print("=== fdi_greenfield_ma", gm.shape)
print(gm.groupby(["measure", "unit", "source"]).size())
print(gm["row_type"].value_counts())
print(gm[gm["iso3"] == "SEN"].pivot_table(index="year", columns="measure", values="value").to_string())

for name in ["macro_gdp.csv", "macro_fdi.csv", "macro_social.csv"]:
    m = load(name)
    print("===", name, m.shape)
    print(m.groupby(["indicator_code", "indicator_name", "unit"]).size())
    print(m["source"].value_counts())

reg = load("regions.csv")
print("=== regions", reg.shape)
print(reg["is_aggregate"].value_counts())
print(reg.loc[reg["region_code"] == "SSF"].shape)
