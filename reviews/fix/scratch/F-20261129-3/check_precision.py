"""F-20261129-3 scratch: do the pre-rounded gap columns in trade_sen_baci_vs_wdi.csv change any printed median?

Run: .venv/bin/python reviews/fix/scratch/F-20261129-3/check_precision.py

The clean file stores gap_*_pct rounded to 2 decimals (scripts/t12_trade/sen_checks.py). analysis/s3/data_quality.py takes
medians, mins and maxes of those columns and prints them at 1 decimal, so a value can be rounded twice. This script
recomputes every gap from the level columns at full precision (100 * (BACI / WDI - 1)) and prints both versions for
every number the s3-baci-vs-wdi note, takeaway and the takeaways.md bullet use. Reads only the clean file. Writes nothing.
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
d = pd.read_csv(ROOT / "data" / "clean" / "trade_sen_baci_vs_wdi.csv")
d = d[d["year"] >= 2003].copy()
d["imp_bop_full"] = 100 * (d["baci_imports_usd"] / d["wdi_bop_goods_imports_usd"] - 1)
d["exp_bop_full"] = 100 * (d["baci_exports_usd"] / d["wdi_bop_goods_exports_usd"] - 1)
d["imp_wto_full"] = 100 * (d["baci_imports_usd"] / d["wdi_wto_merch_imports_usd"] - 1)
d["imp_ct_full"] = 100 * (d["baci_imports_usd"] / d["comtrade_reported_imports_usd"] - 1)
d["exp_ct_full"] = 100 * (d["baci_exports_usd"] / d["comtrade_reported_exports_usd"] - 1)

print("How many decimals do the stored gap columns carry?")
for col in ["gap_imports_vs_bop_pct", "gap_exports_vs_bop_pct", "gap_imports_vs_wto_pct"]:
    vals = d[col].dropna()
    max_dec = max(len(str(v).split(".")[1]) if "." in str(v) else 0 for v in vals)
    print(f"  {col}: max decimals seen = {max_dec}")
print()

sen = d[d["country_iso3"] == "SEN"]
bop = sen.dropna(subset=["gap_imports_vs_bop_pct", "gap_exports_vs_bop_pct"])
win = (int(bop["year"].min()), int(bop["year"].max()))
print(f"Senegal BoP window {win[0]} to {win[1]} (n={len(bop)})")


def both(label: str, stored: float, full: float) -> None:
    flag = "" if f"{stored:.1f}" == f"{full:.1f}" else "   <-- differs at 1 decimal"
    print(f"  {label:48s} stored-column {stored:10.4f} -> {stored:.1f} | full-precision {full:10.4f} -> {full:.1f}{flag}")


both("SEN imports vs BoP min", bop["gap_imports_vs_bop_pct"].min(), bop["imp_bop_full"].min())
both("SEN imports vs BoP max", bop["gap_imports_vs_bop_pct"].max(), bop["imp_bop_full"].max())
both("SEN imports vs BoP median", bop["gap_imports_vs_bop_pct"].median(), bop["imp_bop_full"].median())
both("SEN exports vs BoP min", bop["gap_exports_vs_bop_pct"].min(), bop["exp_bop_full"].min())
both("SEN exports vs BoP max", bop["gap_exports_vs_bop_pct"].max(), bop["exp_bop_full"].max())
both("SEN exports vs BoP median", bop["gap_exports_vs_bop_pct"].median(), bop["exp_bop_full"].median())
wto = sen.dropna(subset=["gap_imports_vs_wto_pct"]).sort_values("year")
both("SEN imports vs WTO-basis latest", wto["gap_imports_vs_wto_pct"].iloc[-1], wto["imp_wto_full"].iloc[-1])
both("SEN imports vs WTO-basis median", wto["gap_imports_vs_wto_pct"].median(), wto["imp_wto_full"].median())
ct = sen.dropna(subset=["gap_imports_vs_comtrade_pct"]).sort_values("year")
for _, r in ct.iterrows():
    both(f"SEN imports vs Comtrade {int(r['year'])}", r["gap_imports_vs_comtrade_pct"], r["imp_ct_full"])
    both(f"SEN exports vs Comtrade {int(r['year'])}", r["gap_exports_vs_comtrade_pct"], r["exp_ct_full"])
print(f"  years within 10% (imports): stored {(bop['gap_imports_vs_bop_pct'].abs() <= 10).sum()}, full {(bop['imp_bop_full'].abs() <= 10).sum()}")
print(f"  years within 10% (exports): stored {(bop['gap_exports_vs_bop_pct'].abs() <= 10).sum()}, full {(bop['exp_bop_full'].abs() <= 10).sum()}")
print()

print(f"Peers over {win[0]} to {win[1]}:")
for iso in ["CIV", "GHA", "MLI"]:
    pp = d[(d["country_iso3"] == iso) & d["year"].between(*win)].dropna(subset=["gap_imports_vs_bop_pct"])
    both(f"{iso} imports vs BoP median (n={len(pp)})", pp["gap_imports_vs_bop_pct"].median(), pp["imp_bop_full"].median())
    px = d[(d["country_iso3"] == iso) & d["year"].between(*win)].dropna(subset=["gap_exports_vs_bop_pct"])
    both(f"{iso} exports vs BoP median (n={len(px)})", px["gap_exports_vs_bop_pct"].median(), px["exp_bop_full"].median())
    if iso == "CIV":
        mid = pp.sort_values("imp_bop_full").iloc[len(pp) // 2]
        print(f"    CIV median year {int(mid['year'])}: BACI {mid['baci_imports_usd']:.0f} / BoP {mid['wdi_bop_goods_imports_usd']:.0f}"
              f" -> {mid['imp_bop_full']:.6f}% (stored {mid['gap_imports_vs_bop_pct']})")
