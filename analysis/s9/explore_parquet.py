"""Print the schema and a few rows of the BACI parquet files and the IMF aggregates (read-only, not part of the build).
Run: .venv/bin/python analysis/s9/explore_parquet.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)

for name in ("trade_sen_hs6.parquet", "trade_world_hs2.parquet"):
    d = pd.read_parquet(CLEAN / name)
    print("=" * 80, "\n", name, d.shape)
    print(d.dtypes)
    print(d.head(5).to_string())
    if "year" in d.columns:
        print("years:", int(d["year"].min()), int(d["year"].max()))
    for col in ("flow", "source", "reporter", "exporter", "iso3"):
        if col in d.columns:
            print(col, "->", d[col].unique()[:10])

print("=" * 80, "\ntrade_sen_partner_year.csv")
p = pd.read_csv(CLEAN / "trade_sen_partner_year.csv", keep_default_na=False, na_values=[""])
print(p.columns.tolist())
print(p.head(3).to_string())

print("=" * 80, "\ntrade_world_hs2_world_totals.csv")
w = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", keep_default_na=False, na_values=[""])
print(w.columns.tolist())
print(w.head(3).to_string())

print("=" * 80, "\nIMF aggregates in the datamapper file")
imf = pd.read_csv(CLEAN / "t18_imf_datamapper_checks.csv", keep_default_na=False, na_values=[""])
for code in ("SSA", "AFQ", "WEOWORLD", "EU", "EURO", "WAEMU", "CFAFZ", "OEXP"):
    d = imf[(imf["iso3"] == code) & (imf["year"] == 2024)]
    print(code, "->", d[["indicator", "value"]].set_index("indicator")["value"].to_dict())
print("\nWEO 2025 PCPIPCH SEN:", imf[(imf.iso3 == "SEN") & (imf.indicator == "PCPIPCH") & (imf.year == 2025)]["value"].tolist())

print("=" * 80, "\nWDI case-study CPI index (FP.CPI.TOTL) isos and years")
wdi = pd.read_csv(CLEAN / "t18_wdi_casestudy_checks.csv", keep_default_na=False, na_values=[""])
cpi = wdi[wdi["indicator"] == "FP.CPI.TOTL"].dropna(subset=["value"])
print(cpi.groupby("iso3").agg(y0=("year", "min"), y1=("year", "max"), n=("year", "size")).to_string())
print(cpi[(cpi["iso3"].isin(["SEN", "EMU"])) & (cpi["year"] >= 2019)].pivot(index="year", columns="iso3", values="value").to_string())
sec = wdi[wdi["indicator"].isin(["NV.IND.MANF.ZS", "NV.AGR.TOTL.ZS", "NV.SRV.TOTL.ZS"]) & (wdi["iso3"] == "SEN") & (wdi["year"] >= 2010)]
print(sec.pivot(index="year", columns="indicator", values="value").to_string())

print("=" * 80, "\nBCEAO BMS inflation rows (monthly) sample")
bc = pd.read_csv(CLEAN / "policy_national_bceao.csv", keep_default_na=False, na_values=[""])
bms = bc[bc["table"] == "BMS_T2.3.2.1_inflation"]
print(bms[["item", "year", "value", "unit", "flag"]].head(12).to_string())
print(bms["year"].unique())
