"""F-20261129-3 scratch: re-derive the peer BACI-vs-BoP import-gap medians on several year windows.

Run: .venv/bin/python reviews/fix/scratch/F-20261129-3/rederive_peer_gap.py

Reads only data/clean/trade_sen_baci_vs_wdi.csv (gap_imports_vs_bop_pct = BACI / WDI BoP minus 1, in percent).
Prints, for SEN, CIV, GHA and MLI, the median import gap over
  (1) every year from 2003 with a BoP value (the window the site used before this fix),
  (2) Senegal's own BoP window (first to last year Senegal has both gaps, 2003 to 2023),
  (3) 2002 to 2023 (the window the Wave 1 report T1.2 used),
with the first year, last year and count of years behind each median. Nothing is typed in: the windows are read
off Senegal's rows, except the 2002 start of the Wave 1 window, which is that report's own choice.
Writes nothing.
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
d = pd.read_csv(ROOT / "data" / "clean" / "trade_sen_baci_vs_wdi.csv")

first_full_year = int(d.loc[d["country_iso3"] == "SEN", "year"].min()) + 1  # BACI 2002 is incomplete for Senegal (START_YEAR in analysis/s3/common.py)
sen = d[(d["country_iso3"] == "SEN") & (d["year"] >= first_full_year)].dropna(subset=["gap_imports_vs_bop_pct", "gap_exports_vs_bop_pct"])
sen_y0, sen_y1 = int(sen["year"].min()), int(sen["year"].max())
all_y0, all_y1 = int(d["year"].min()), int(d["year"].max())
print(f"Senegal BoP window after the {first_full_year} start: {sen_y0} to {sen_y1} ({len(sen)} years), "
      f"import-gap median {sen['gap_imports_vs_bop_pct'].median():.1f}%")
print()

windows = {
    f"(1) all years from {first_full_year} with BoP (the site before this fix)": (first_full_year, 9999),
    f"(2) Senegal's window {sen_y0} to {sen_y1} (this fix)": (sen_y0, sen_y1),
    f"(3) {all_y0} to {sen_y1} (the window the Wave 1 report T1.2 names)": (all_y0, sen_y1),
    f"(4) {all_y0} to {all_y1} (every year in the file)": (all_y0, all_y1),
}
for label, (a, b) in windows.items():
    print(label)
    for iso in ["SEN", "CIV", "GHA", "MLI"]:
        pp = d[(d["country_iso3"] == iso) & d["year"].between(a, b)].dropna(subset=["gap_imports_vs_bop_pct"])
        px = d[(d["country_iso3"] == iso) & d["year"].between(a, b)].dropna(subset=["gap_exports_vs_bop_pct"])
        print(f"  {iso}: imports median {pp['gap_imports_vs_bop_pct'].median():6.1f}%  years {int(pp['year'].min())} to "
              f"{int(pp['year'].max())} (n={len(pp)}) | exports median {px['gap_exports_vs_bop_pct'].median():6.1f}% (n={len(px)})")
    print()

print("Peer BoP years present per country (gap_imports_vs_bop_pct not null):")
for iso in ["CIV", "GHA", "MLI"]:
    yrs = d[(d["country_iso3"] == iso)].dropna(subset=["gap_imports_vs_bop_pct"])["year"].astype(int).tolist()
    print(f"  {iso}: {yrs[0]} to {yrs[-1]}, n={len(yrs)}, missing: {sorted(set(range(yrs[0], yrs[-1] + 1)) - set(yrs))}")
