"""Exploration: who is confidential or missing in the derived (mirror) data for Senegal (prints only).

Run: .venv/bin/python analysis/s6/explore_mirror.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 400)

fb = pd.read_csv(CLEAN / "fdi_by_source.csv", keep_default_na=False, na_values=[""])
imf = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("IMF DIP")]
der = imf[imf["data_type"].str.startswith("derived") & (imf["measure"] == "inward_position")]
for y in (2022, 2023, 2024):
    d = der[der["year"] == y]
    print(f"--- derived inward {y}: confidential reporters:", sorted(d.loc[d["flag"].notna(), "counterpart_iso3"].dropna().tolist()))
for iso in ["GBR", "AUS", "NLD", "FRA", "MUS", "CHN", "USA"]:
    d = der[der["counterpart_iso3"] == iso].set_index("year")
    o = imf[imf["data_type"].str.startswith("official") & (imf["measure"] == "inward_position") & (imf["counterpart_iso3"] == iso)].set_index("year")
    print(f"\n{iso}: derived", {int(y): (None if pd.isna(v) else round(v, 1)) for y, v in d["value"].items()},
          "flags", d["flag"].dropna().to_dict())
    print(f"{iso}: official", {int(y): round(v, 1) for y, v in o["value"].items()})

oe = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("OECD")]
for iso in ["GBR", "AUS", "NLD"]:
    d = oe[(oe["counterpart_iso3"] == iso) & (oe["measure"] == "inward_position")]
    print(f"\nOECD inward position reported by {iso}:", d[["year", "value", "flag"]].to_dict("records"))

der_o = imf[imf["data_type"].str.startswith("derived") & (imf["measure"] == "outward_position")]
d = der_o[der_o["year"] == 2024]
print("\nderived outward 2024 confidential:", sorted(d.loc[d["flag"].notna(), "counterpart_iso3"].dropna().tolist()))
off_o = imf[imf["data_type"].str.startswith("official") & (imf["measure"] == "outward_position")]
piv = off_o[off_o["counterpart_type"] == "economy"].pivot_table(index="counterpart", columns="year", values="value", aggfunc="sum")
print(piv.round(1).to_string())
