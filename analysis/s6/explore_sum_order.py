"""Print-only check: do the Sub-Saharan totals depend on the order the economies are added in?

common.ssa_isos() returns a set. Python randomizes string hashes per process, so iterating that set gives a
different order on each run. Floating-point addition is not associative, so a sum over the set can change in
its last bits, and a value stored at 4 decimals can flip when it sits on a rounding tie.

This script re-adds the same Sub-Saharan rows in sorted order and in 50 shuffled orders (fixed seeds), the way
greenfield.py (SSF greenfield value, facts only) and common.ssa_ratio() (the SSF line in four % of GDP charts)
do, and reports how many stored values move. Writes nothing. Both build steps used to add in set order. Since
Nov 21 2026 they add in sorted order, the first order tried here, so every run stores the same value.
Run: .venv/bin/python analysis/s6/explore_sum_order.py
"""
from __future__ import annotations

import pathlib
import random
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

N_ORDERS = 50


def orders(items: list[str]) -> list[list[str]]:
    out = [sorted(items)]
    for seed in range(N_ORDERS):
        o = sorted(items)
        random.Random(seed).shuffle(o)
        out.append(o)
    return out


def stored(x: float) -> float:
    return round(float(x), 4)  # what common._clean writes to the JSON files


# 1. SSF greenfield value, ten-year window (greenfield.py lines 53 and 55)
gm = c.load("fdi_greenfield_ma.csv")
d = gm[(gm["measure"] == "greenfield_value_by_destination") & (gm["row_type"] == "economy")].dropna(subset=["iso3"])
gv = d.pivot_table(index="iso3", columns="year", values="value")
ssa = [i for i in c.ssa_isos() if i in gv.index]
vals = {stored(gv.loc[o, c.AVG_PRELIM].sum().sum()) for o in orders(ssa)}
print(f"SSF greenfield value {c.AVG_PRELIM[0]}-{c.AVG_PRELIM[-1]}: {len(ssa)} economies, "
      f"{len(vals)} distinct stored values over {N_ORDERS + 1} orders: {sorted(vals)}")
print(f"  sorted order gives {stored(gv.loc[sorted(ssa), c.AVG_PRELIM].sum().sum())}")

# 2. SSF % of GDP, every year, for the four measures that go through common.ssa_ratio()
for measure in ("inflow", "inward_stock", "outflow", "outward_stock"):
    usd = c.unctad_usd(measure)
    g = c.gdp_usd()
    moved = []
    n_years = 0
    for y in sorted(set(usd.columns) & set(g.columns)):
        both = [i for i in c.ssa_isos() if i in usd.index and i in g.index
                and pd.notna(usd.at[i, y]) and pd.notna(g.at[i, y])]
        if not both:
            continue
        n_years += 1
        got = {stored(usd.loc[o, y].sum() * 1e6 / g.loc[o, y].sum() * 100) for o in orders(both)}
        if len(got) > 1:
            moved.append((int(y), sorted(got)))
    print(f"SSF {measure} % of GDP: {n_years} years, {len(moved)} with more than one stored value {moved}")
