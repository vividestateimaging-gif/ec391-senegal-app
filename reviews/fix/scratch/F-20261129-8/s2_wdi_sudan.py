"""F-20261129-8 step 3: WDI GDP for SDN and SSD, 2003-2013, and the UNCTAD inflows that sit on top of them.

Read-only. Shows whether WDI has Sudan's GDP in 2003-2011 (needed for Sudan to enter the regional ratio) and
whether WDI also has South Sudan's GDP before 2012 (if so, WDI's Sudan series before 2012 would exclude South
Sudan while UNCTAD's 'Sudan (...2011)' covers the former, undivided Sudan).
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-8/s2_wdi_sudan.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
g = pd.read_csv(CLEAN / "macro_gdp.csv", keep_default_na=False, na_values=[""])
print("macro_gdp columns:", list(g.columns))
gd = g[(g["indicator_code"] == "NY.GDP.MKTP.CD") & g["iso3"].isin(["SDN", "SSD"]) & g["year"].between(2003, 2013)]
print(gd.pivot(index="year", columns="iso3", values="value").map(lambda v: f"{v / 1e9:,.2f}bn" if pd.notna(v) else "-"))
r = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
print(r[r["iso3"].isin(["SDN", "SSD"])].to_string())
fs = pd.read_csv(CLEAN / "fdi_flows_stocks.csv", keep_default_na=False, na_values=[""], dtype={"unctad_code": str})
d = fs[fs["unctad_code"].isin(["729", "736", "728"]) & (fs["measure"] == "inflow")
       & (fs["unit"] == "USD millions, current prices") & fs["year"].between(2003, 2013)]
print(d.pivot(index="year", columns="unctad_code", values="value"))
