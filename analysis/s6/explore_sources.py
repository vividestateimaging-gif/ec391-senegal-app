"""Exploration of FDI by source and destination for Senegal (prints only, writes nothing).

Run: .venv/bin/python analysis/s6/explore_sources.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 400)
pd.set_option("display.max_colwidth", 60)

fb = pd.read_csv(CLEAN / "fdi_by_source.csv", keep_default_na=False, na_values=[""])
sen = fb[fb["iso3"] == "SEN"]
imf = sen[sen["source"].str.startswith("IMF DIP")]
print(imf.groupby(["data_type", "measure", "counterpart_type"]).size())

for dt, meas, yr in [("official", "inward_position", 2022), ("derived", "inward_position", 2024),
                     ("official", "outward_position", 2022), ("derived", "outward_position", 2024),
                     ("official", "inward_position", 2011), ("derived", "inward_position", 2022)]:
    d = imf[imf["data_type"].str.startswith(dt) & (imf["measure"] == meas) & (imf["year"] == yr)]
    print(f"\n=== {dt} {meas} {yr}: {len(d)} rows")
    e = d.sort_values("value", ascending=False)
    print(e[["counterpart_iso3", "counterpart", "counterpart_type", "value", "reported_by", "flag"]].head(40).to_string())
    print("flags:", d["flag"].value_counts(dropna=False).to_dict())

print("\n=== official inward position, top partners by year")
o = imf[imf["data_type"].str.startswith("official") & (imf["measure"] == "inward_position")]
piv = o.pivot_table(index="counterpart", columns="year", values="value", aggfunc="sum")
keep = ["World", "France", "United Kingdom", "Australia", "Netherlands", "Mauritius", "Not specified (including confidential)", "Not Specified (including Confidential)"]
print(piv[piv.index.isin(keep) | piv.index.str.contains("pecified|World", case=False)].round(1).to_string())
print(o["counterpart_type"].unique(), o[o["counterpart_type"] != "economy"]["counterpart"].unique())

print("\n=== derived inward position totals by year")
d = imf[imf["data_type"].str.startswith("derived") & (imf["measure"] == "inward_position")]
print(d[d["counterpart_type"] == "world total"][["year", "counterpart", "value"]].to_string())
print("\n=== official outward totals by year")
d = imf[imf["data_type"].str.startswith("official") & (imf["measure"] == "outward_position")]
print(d[d["counterpart_type"].isin(["world total", "not specified (incl. confidential)"])][["year", "counterpart", "counterpart_type", "value"]].to_string())

oe = sen[sen["source"].str.startswith("OECD")]
print("\n=== OECD rows for SEN, 2024 inward position by reporter")
print(oe[(oe["measure"] == "inward_position") & (oe["year"] == 2024)][["counterpart_iso3", "counterpart", "value", "reported_by", "flag"]].to_string())
