"""F-20261129-8 step 3: what mapping UNCTAD code 736 "Sudan (...2011)" to SDN does to the Sub-Saharan lines.

Read-only. Simulates the mapping in memory on data/clean/fdi_flows_stocks.csv and recomputes the regional ratio the
way analysis/s6/common.ssa_ratio does (sum of UNCTAD US$ over the sum of WDI GDP, Sub-Saharan economies with both
figures, sorted order). Prints, for inflows and inward stock:
  - the line before and after the mapping in 2003-2013, and the change in points
  - the 2015-2024 average before and after (the 1.9% headline must not move)
  - a sensitivity: after the mapping, also adding South Sudan's WDI GDP to the denominator in the years where the
    former Sudan's figures are used and South Sudan has WDI GDP but no UNCTAD value (in case UNCTAD's former Sudan
    covers the South while WDI's Sudan GDP does not)
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-8/s6_sudan_effect.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
USD = "USD millions, current prices"

fs = pd.read_csv(CLEAN / "fdi_flows_stocks.csv", keep_default_na=False, na_values=[""], dtype={"unctad_code": str})
reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
ssa = sorted(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])
g = pd.read_csv(CLEAN / "macro_gdp.csv", keep_default_na=False, na_values=[""])
g = g[g["indicator_code"] == "NY.GDP.MKTP.CD"].dropna(subset=["value"])
gdp = g.pivot(index="iso3", columns="year", values="value")


def usd(frame: pd.DataFrame, measure: str) -> pd.DataFrame:
    f = frame[(frame["row_type"] == "economy") & (frame["measure"] == measure) & (frame["unit"] == USD)]
    f = f.dropna(subset=["iso3", "value"])
    return f.pivot(index="iso3", columns="year", values="value")


def ratio(u: pd.DataFrame, extra_gdp: dict | None = None) -> pd.Series:
    out = {}
    for y in sorted(set(u.columns) & set(gdp.columns)):
        both = [i for i in ssa if i in u.index and i in gdp.index and pd.notna(u.at[i, y]) and pd.notna(gdp.at[i, y])]
        den = gdp.loc[both, y].sum() + (extra_gdp or {}).get(int(y), 0.0)
        out[int(y)] = float(u.loc[both, y].sum() * 1e6 / den * 100)
    return pd.Series(out)


mapped = fs.copy()
m = mapped["unctad_code"] == "736"
mapped.loc[m, "iso3"] = "SDN"
mapped.loc[m, "row_type"] = "economy"
print(f"rows remapped: {int(m.sum())}")

for measure in ("inflow", "inward_stock"):
    before, after = ratio(usd(fs, measure)), ratio(usd(mapped, measure))
    u_after = usd(mapped, measure)
    # years where the former Sudan's figures are used and South Sudan has WDI GDP but no UNCTAD value
    former_years = sorted(int(y) for y in mapped.loc[m & (mapped["measure"] == measure) & (mapped["unit"] == USD)
                                                      & mapped["value"].notna(), "year"])
    ssd_extra = {}
    for y in former_years:
        has_ssd_unctad = "SSD" in u_after.index and y in u_after.columns and pd.notna(u_after.at["SSD", y])
        if not has_ssd_unctad and "SSD" in gdp.index and y in gdp.columns and pd.notna(gdp.at["SSD", y]):
            ssd_extra[y] = float(gdp.at["SSD", y])
    sens = ratio(u_after, ssd_extra)
    print(f"\n{measure}: former-Sudan years with values {former_years[0]}-{former_years[-1]}, "
          f"South Sudan GDP added in the sensitivity for {sorted(ssd_extra)}")
    t = pd.DataFrame({"before": before, "after": after, "change": after - before, "sens_SSD_gdp": sens,
                      "sens_minus_after": sens - after}).loc[2003:2013]
    print(t.round(4).to_string())
    for lo, hi in ((2015, 2024), (2016, 2025)):
        b, a = before.loc[lo:hi].mean(), after.loc[lo:hi].mean()
        print(f"  average {lo}-{hi}: before {b:.4f}, after {a:.4f}, identical: {b == a}")
    ch = (after - before).loc[2003:2011]
    print(f"  change 2003-2011: min {ch.min():.4f}, max {ch.max():.4f} points. "
          f"Years outside 2003-2011 that change: {[int(y) for y, v in (after - before).items() if v != 0 and not 2003 <= y <= 2011 and y >= 2003]}")
    sm = (sens - after).loc[sorted(ssd_extra)] if ssd_extra else pd.Series(dtype=float)
    if len(sm):
        print(f"  sensitivity (adding South Sudan's GDP): largest change {sm.abs().max():.4f} points in {int(sm.abs().idxmax())}")
