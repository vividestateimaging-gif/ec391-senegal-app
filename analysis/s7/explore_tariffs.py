"""Exploration of the tariff files for section 7. Prints only, writes nothing.

Run: .venv/bin/python analysis/s7/explore_tariffs.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_colwidth", 80)
pd.set_option("display.max_rows", 500)

t = pd.read_csv(CLEAN / "policy_tariffs.csv", keep_default_na=False, na_values=[""])
reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)

print("--- SEN rows, scopes all/ag/nonag")
sen = t[(t["iso3"] == "SEN") & t["scope"].isin(["all", "ag", "nonag"])]
print(sen[["scope", "measure", "year", "value", "unit", "flag", "source"]].to_string())

print("\n--- SEN product groups")
pg = t[(t["iso3"] == "SEN") & t["scope"].isin(["pg_ag", "pg_nonag"])]
print(pg.pivot_table(index=["scope", "product_group"], columns="measure", values="value", aggfunc="first").to_string())

print("\n--- measures available per scope (count of economies)")
print(t.groupby(["scope", "measure"])["iso3"].nunique().to_string())

print("\n--- applied simple avg, all products, by year")
a = t[(t["scope"] == "all") & (t["measure"] == "mfn_applied_simple_avg")]
print(a["year"].value_counts(dropna=False))
print(a[a["year"] != 2025][["iso3", "country", "year", "value"]].to_string())

print("\n--- economies in tariff file not in regions.csv")
iso_t = set(a["iso3"])
iso_r = set(reg["iso3"])
print(sorted(iso_t - iso_r))
print("aggregates in tariff file:", sorted(iso_t & set(reg.loc[reg["is_aggregate"].astype(int) == 1, "iso3"])))
print("EU-like codes:", [i for i in iso_t if i in ("EUU", "EU", "EUN", "EU27")])
print(a[a["iso3"].isin(sorted(iso_t - iso_r))][["iso3", "country", "value"]].to_string())

print("\n--- regions.csv columns")
print(reg.columns.tolist())
print(reg.head(3).to_string())
ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])
print("SSA economies in regions:", len(ssa))
print("SSA in tariff file:", len(iso_t & ssa), sorted(iso_t & ssa))
print("SSA not in tariff file:", sorted(ssa - iso_t))

print("\n--- peers summary")
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    d = t[(t["iso3"] == iso) & (t["scope"] == "all")].set_index("measure")["value"]
    print(iso, d.to_dict())

print("\n--- wto_member_since")
w = t[t["measure"] == "wto_member_since"]
print(w[w["iso3"].isin(["SEN", "CIV", "GHA", "MLI"])][["iso3", "scope", "value", "source"]].to_string())
print("count:", len(w), "economies:", w["iso3"].nunique())
