"""F-20261129-3 scratch: is the gravity page exposed to the same double rounding of the gap columns?

Run: .venv/bin/python reviews/fix/scratch/F-20261129-3/check_gravity_gap_exposure.py [Y0 Y1]

analysis/gravity/gravity.py (gap_summary) takes, for Senegal over its window Y0 to Y1, the median export gap and the
min and max import gap from the stored 2-decimal gap columns of data/clean/trade_sen_baci_vs_wdi.csv, for both the
balance-of-payments and the WTO-basis WDI series. This script prints each figure from the stored columns and from the
level columns at full precision, at 1 decimal, and flags any that differ. Read-only. Default window 2003 to 2024, or
pass Y0 Y1. Nothing in analysis/gravity/ is touched.
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
y0 = int(sys.argv[1]) if len(sys.argv) > 2 else 2003
y1 = int(sys.argv[2]) if len(sys.argv) > 2 else 2024

d = pd.read_csv(ROOT / "data" / "clean" / "trade_sen_baci_vs_wdi.csv")
g = d[(d["country_iso3"] == "SEN") & d["year"].between(y0, y1)].set_index("year").copy()
full = {}
for flow in ("imports", "exports"):
    full[f"gap_{flow}_vs_bop_pct"] = 100 * (g[f"baci_{flow}_usd"] / g[f"wdi_bop_goods_{flow}_usd"] - 1)
    full[f"gap_{flow}_vs_wto_pct"] = 100 * (g[f"baci_{flow}_usd"] / g[f"wdi_wto_merch_{flow}_usd"] - 1)
F = pd.DataFrame(full)

print(f"Senegal, window {y0} to {y1}, gravity.py gap_summary figures (stored column -> 1 dp | full precision -> 1 dp)")
for label, (xc, mc) in {"bop_goods": ("gap_exports_vs_bop_pct", "gap_imports_vs_bop_pct"),
                        "merchandise": ("gap_exports_vs_wto_pct", "gap_imports_vs_wto_pct")}.items():
    s = g.dropna(subset=[xc, mc])
    f = F.loc[s.index]
    print(f"  {label}: years {int(s.index.min())} to {int(s.index.max())} (n={len(s)})")
    for name, sv, fv in [("exports median", s[xc].median(), f[xc].median()),
                         ("imports min", s[mc].min(), f[mc].min()),
                         ("imports max", s[mc].max(), f[mc].max())]:
        flag = "" if f"{sv:.1f}" == f"{fv:.1f}" else "   <-- differs at 1 decimal"
        print(f"    {name:16s} {sv:10.4f} -> {sv:.1f} | {fv:10.4f} -> {fv:.1f}{flag}")
