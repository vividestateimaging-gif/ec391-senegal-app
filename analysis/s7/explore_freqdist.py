"""Exploration: duty-band distributions and duties faced for SEN and peers. Prints only.

Run: .venv/bin/python analysis/s7/explore_freqdist.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_rows", 500)

f = pd.read_csv(CLEAN / "policy_tariffs_freqdist.csv", keep_default_na=False, na_values=[""])
order = ["duty_free", "0_to_5", "5_to_10", "10_to_15", "15_to_25", "25_to_50", "50_to_100", "over_100", "nav"]
for iso in ["SEN", "CIV", "GHA", "MLI", "NGA", "CPV", "LBR", "GMB", "SLE"]:
    d = f[f["iso3"] == iso].pivot_table(index=["scope", "series", "year"], columns="bin", values="value", aggfunc="first", dropna=False)
    d = d.reindex(columns=order)
    print(iso)
    print(d.to_string())
    print()

d = pd.read_csv(CLEAN / "policy_tariffs_duties_faced.csv", keep_default_na=False, na_values=[""])
print(d[d["iso3"] == "SEN"].drop(columns=["source", "source_url", "retrieved", "country"]).to_string())

t = pd.read_csv(CLEAN / "policy_tariffs.csv", keep_default_na=False, na_values=[""])
a = t[(t["scope"] == "all") & (t["measure"] == "mfn_applied_simple_avg")][["iso3", "country", "year", "value"]]
print("\nall economies at 12.0:")
print(a[a["value"] == 12.0].to_string())
print("\nECOWAS/WAEMU 15 applied avg:")
print(a[a["iso3"].isin(f["iso3"].unique())].to_string())

b = t[(t["scope"] == "all") & (t["measure"] == "binding_coverage")]
print("\neconomies with applied avg but no binding coverage:")
print(a[~a["iso3"].isin(b["iso3"])].to_string())
print("\neconomies with binding coverage but no applied avg:")
print(b[~b["iso3"].isin(a["iso3"])][["iso3", "country", "value"]].to_string())
allc = t[["iso3", "country"]].drop_duplicates("iso3")
print("\neconomies with neither:")
print(allc[~allc["iso3"].isin(a["iso3"]) & ~allc["iso3"].isin(b["iso3"])].to_string())
print("FRA in file:", "FRA" in set(t["iso3"]), "DEU:", "DEU" in set(t["iso3"]))

nb = t[(t["iso3"] == "SEN") & (t["measure"] == "binding_coverage")]
print(nb.to_string())
