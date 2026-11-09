"""Exploration: FDI by instrument for Senegal and peers, and greenfield vs M&A (prints only).

Run: .venv/bin/python analysis/s6/explore_components.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 400)

fc = pd.read_csv(CLEAN / "fdi_components.csv", keep_default_na=False, na_values=[""])
imf = fc[fc["source"].str.startswith("IMF BOP") & (fc["measure"] == "bop_di_inflow")]
piv = imf.pivot_table(index=["iso3", "year"], columns="instrument", values="value")
piv["debt_share"] = piv["debt_instruments"] / piv["total"] * 100
piv["check"] = piv["equity_total"] + piv["debt_instruments"] - piv["total"]
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    d = piv.loc[iso]
    print(f"\n=== {iso} IMF BOP inflows by instrument")
    print(d[d.index >= 2003].round(1).to_string())

iip = fc[fc["source"].str.startswith("IMF IIP") & (fc["measure"] == "iip_di_inward_position")]
p = iip.pivot_table(index=["iso3", "year"], columns="instrument", values="value")
p["debt_share"] = p["debt_instruments"] / (p["debt_instruments"] + p["equity_total"]) * 100
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    if iso in p.index.get_level_values(0):
        print(f"\n=== {iso} IIP inward position by instrument")
        print(p.loc[iso].round(1).to_string())

gm = pd.read_csv(CLEAN / "fdi_greenfield_ma.csv", keep_default_na=False, na_values=[""])
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    d = gm[gm["iso3"] == iso].pivot_table(index="year", columns="measure", values="value")
    print(f"\n=== {iso} greenfield and M&A, sums")
    for a, b in [(2003, 2025), (2016, 2025), (2015, 2024)]:
        s = d[(d.index >= a) & (d.index <= b)].sum()
        print(a, b, s.round(1).to_dict())
print(gm.loc[gm["iso3"].isna(), ["economy", "row_type"]].drop_duplicates().head(80).to_string())
print("economies with greenfield dest values:", gm[(gm["measure"] == "greenfield_value_by_destination") & (gm["row_type"] == "economy")]["iso3"].nunique())
