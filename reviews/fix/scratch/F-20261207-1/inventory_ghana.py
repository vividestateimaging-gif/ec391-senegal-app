"""Inventory: which clean series exist for Ghana (GHA) and Senegal (SEN) that could compare the two before and after oil.
Read-only. Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/inventory_ghana.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"


def show(title, df):
    print("=" * 100)
    print(title)
    print(df.to_string())


# 1. WDI case-study table: indicators and iso3 coverage
w = pd.read_csv(CLEAN / "t18_wdi_casestudy_checks.csv", keep_default_na=False, na_values=[""])
show("t18_wdi_casestudy_checks: indicators", w.groupby(["indicator", "indicator_name"]).agg(n=("value", "count"), y0=("year", "min"), y1=("year", "max")).reset_index())
show("t18_wdi_casestudy_checks: iso3", w.groupby("iso3").agg(n=("value", "count")).reset_index())

# 2. IMF datamapper: indicators, and whether GHA has values
m = pd.read_csv(CLEAN / "t18_imf_datamapper_checks.csv", keep_default_na=False, na_values=[""])
g = m[m["iso3"].isin(["GHA", "SEN"])].dropna(subset=["value"])
show("t18_imf_datamapper_checks: indicators for GHA and SEN", g.groupby(["indicator", "indicator_name", "iso3"]).agg(n=("value", "count"), y0=("year", "min"), y1=("year", "max")).reset_index())

# 3. macro_prices, macro_gdp, macro_resources, macro_trade: indicators and GHA coverage
for fn in ["macro_prices.csv", "macro_gdp.csv", "macro_resources.csv", "macro_trade.csv"]:
    d = pd.read_csv(CLEAN / fn, keep_default_na=False, na_values=[""])
    gg = d[d["iso3"].isin(["GHA", "SEN", "EMU"])].dropna(subset=["value"])
    show(f"{fn}: indicators for GHA, SEN, EMU", gg.groupby(["indicator_code", "indicator_name", "iso3"]).agg(n=("value", "count"), y0=("year", "min"), y1=("year", "max")).reset_index())

# 4. Ghana oil rents and fuel trade over time (the data observation of when oil started)
r = pd.read_csv(CLEAN / "macro_resources.csv", keep_default_na=False, na_values=[""])
rg = r[(r["iso3"] == "GHA") & (r["indicator_code"].str.contains("PETR|NGAS|TOTL"))].pivot(index="year", columns="indicator_code", values="value")
show("Ghana resource rents by year", rg)
rs = r[(r["iso3"] == "SEN") & (r["indicator_code"].str.contains("PETR|NGAS|TOTL"))].pivot(index="year", columns="indicator_code", values="value")
show("Senegal resource rents by year", rs)

# 5. trade_world_hs2.parquet columns and Ghana chapter 27 share
p = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
print("=" * 100)
print("trade_world_hs2.parquet columns:", list(p.columns), "rows", len(p))
print(p.head(3).to_string())
tw = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv")
print("trade_world_hs2_world_totals.csv columns:", list(tw.columns))
print(tw.head(3).to_string())

# 6. trade_peers_totals for GHA
t = pd.read_csv(CLEAN / "trade_peers_totals.csv")
show("trade_peers_totals GHA", t[t["country_iso3"] == "GHA"])

# 7. trade_sen_fuels_hs27 header
fz = pd.read_csv(CLEAN / "trade_sen_fuels_hs27.csv")
print("trade_sen_fuels_hs27 columns:", list(fz.columns))
print(fz.head(5).to_string())

# 8. README of clean folder for the parquet files
print((CLEAN / "README.md").read_text(encoding="utf-8")[:6000])
