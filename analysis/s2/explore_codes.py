"""Print indicator codes, names, units and Senegal/peer coverage for the B-READY, Doing Business
and LPI clean files, before charting. Prints only.

Run: .venv/bin/python analysis/s2/explore_codes.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 120)
pd.set_option("display.max_rows", 200)

reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])
wb_iso = set(reg["iso3"])

for name in ["gov_bready.csv", "gov_doing_business.csv", "gov_lpi.csv"]:
    df = pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""])
    print("=" * 100)
    print(name, df.shape)
    print(df.groupby(["indicator_code", "indicator_name", "unit"]).agg(
        rows=("value", "size"), years=("year", lambda s: f"{s.min()}-{s.max()}")).to_string())
    print("sources:", df["source"].unique()[:5])
    print("codes not in regions.csv:", sorted(set(df["iso3"]) - wb_iso))

lpi = pd.read_csv(CLEAN / "gov_lpi.csv", keep_default_na=False, na_values=[""])
print("=" * 100)
print("LPI rows for SEN, CIV, GHA, MLI by year (overall score LP.LPI.OVRL.XQ if present):")
sub = lpi[lpi["iso3"].isin(["SEN", "CIV", "GHA", "MLI"])]
print(sub.pivot_table(index=["indicator_code"], columns=["iso3", "year"], values="value").T.to_string())
print("LPI economies per year per code:")
print(lpi.groupby(["indicator_code", "year"])["iso3"].nunique().unstack().to_string())
for y in sorted(lpi["year"].unique()):
    s = lpi[(lpi["year"] == y)]
    print(y, "economies", s["iso3"].nunique(), "SSA", len(set(s["iso3"]) & ssa))
