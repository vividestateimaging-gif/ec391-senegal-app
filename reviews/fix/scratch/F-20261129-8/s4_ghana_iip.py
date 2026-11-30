"""F-20261129-8 step 4: IMF IIP inward direct investment positions for the peers, last three years, and the ratio
of each year's equity and debt to the year before (a rescaled copy has the same ratio for both).

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-8/s4_ghana_iip.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
fc = pd.read_csv(ROOT / "data" / "clean" / "fdi_components.csv", keep_default_na=False, na_values=[""])
d = fc[fc["source"].str.startswith("IMF IIP") & (fc["measure"] == "iip_di_inward_position")]
print("instruments:", sorted(d["instrument"].unique()), "units:", sorted(d["unit"].unique()))
for iso in ("SEN", "CIV", "GHA", "MLI"):
    p = d[d["iso3"] == iso].pivot_table(index="year", columns="instrument", values="value")
    p = p[["equity_total", "debt_instruments"]].dropna()
    p["share"] = p["debt_instruments"] / (p["debt_instruments"] + p["equity_total"]) * 100
    p["r_eq"] = p["equity_total"] / p["equity_total"].shift(1)
    p["r_debt"] = p["debt_instruments"] / p["debt_instruments"].shift(1)
    print(iso)
    print(p.tail(4).to_string())
