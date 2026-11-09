"""Print the shape of every input file for section 9 (read-only, not part of the build).
Run: .venv/bin/python analysis/s9/explore_inputs.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 400)


def rd(name, **kw):
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


print("=" * 80, "\nIMF datamapper checks")
imf = rd("t18_imf_datamapper_checks.csv")
print(imf.groupby(["indicator", "indicator_name", "imf_source"]).agg(n_iso=("iso3", "nunique"), y0=("year", "min"), y1=("year", "max")).reset_index().to_string())
sen = imf[imf["iso3"] == "SEN"]
print("\nSEN years per indicator:")
print(sen.groupby("indicator").agg(y0=("year", "min"), y1=("year", "max"), n=("year", "size")).to_string())
print("\nEconomies with a 2025 value per indicator (for ranks):")
print(imf[imf["year"] == 2025].groupby("indicator")["iso3"].nunique().to_string())
print("\nEconomies with a 2024 value per indicator:")
print(imf[imf["year"] == 2024].groupby("indicator")["iso3"].nunique().to_string())
print("\nSEN 2019-2025 values:")
print(sen[sen["year"] >= 2019].pivot(index="year", columns="indicator", values="value").to_string())
print("\nEMU/EUR/WEOWORLD rows present?", sorted(set(imf["iso3"]) & {"EMU", "EUR", "EU", "WEOWORLD", "AFQ", "SSA", "WLD", "CIV", "GHA", "MLI", "MRT", "NGA"}))
print("iso3 values that are not 3 letters:", sorted({i for i in imf["iso3"].unique() if len(str(i)) != 3})[:40])

print("=" * 80, "\nWDI casestudy checks")
wdi = rd("t18_wdi_casestudy_checks.csv")
print(wdi.groupby(["indicator", "indicator_name"]).agg(n_iso=("iso3", "nunique"), y0=("year", "min"), y1=("year", "max")).reset_index().to_string())
print("isos:", sorted(wdi["iso3"].unique()))

print("=" * 80, "\nComtrade preview")
ct = rd("trade_sen_comtrade_preview.csv")
print(ct.groupby(["year", "flow", "cmd_code", "aggr_level"]).agg(n=("partner", "size"), v=("value_usd", "sum")).reset_index().to_string())
print("\nsource files:", sorted(ct["source_file"].unique()))
print("\n2709/2710/2711 partner rows by year:")
fuel = ct[ct["cmd_code"].isin(["2709", "2710", "2711", "27"])]
print(fuel[fuel["partner"] != "World"].groupby(["year", "cmd_code"]).agg(n=("partner", "size"), v=("value_usd", "sum")).to_string())

print("=" * 80, "\nBCEAO national")
bc = rd("policy_national_bceao.csv")
print(bc.groupby(["table", "table_title", "page"]).agg(n=("item", "size"), y0=("year", "min"), y1=("year", "max")).reset_index().to_string())
print("\nitems per table:")
for t, g in bc.groupby("table"):
    print(t, "->", sorted(g["item"].unique()))
print("\nunits:", bc["unit"].unique())
print("sources:", bc["source"].unique())

print("=" * 80, "\nmacro_prices")
mp = rd("macro_prices.csv")
print(mp.groupby(["indicator_code", "indicator_name"]).agg(n_iso=("iso3", "nunique"), y0=("year", "min"), y1=("year", "max")).reset_index().to_string())
print("SEN/EMU/CIV/MLI/GHA CPI years:")
for iso in ("SEN", "EMU", "CIV", "MLI", "GHA", "SSF"):
    for code in mp["indicator_code"].unique():
        d = mp[(mp["iso3"] == iso) & (mp["indicator_code"] == code)].dropna(subset=["value"])
        if len(d):
            print(" ", iso, code, int(d["year"].min()), int(d["year"].max()), len(d))
print("sources:", mp["source"].unique())

print("=" * 80, "\nANSD monthly")
an = rd("ansd_bmsce_monthly.csv")
print(an.groupby(["series", "series_name_en", "flow", "measure", "unit_std"]).agg(n=("period", "size"), p0=("period", "min"), p1=("period", "max")).reset_index().to_string())
print("\nversion_note rows:")
print(an[an["version_note"].notna() & (an["version_note"] != "")][["period", "series", "measure", "value_std", "version_note"]].to_string())
print("\nflags:", an["flag"].dropna().unique()[:20])
print("\nsource_url sample:", an["source_url"].iloc[0])
print("retrieved:", an["retrieved"].unique())

print("=" * 80, "\nother macro files")
for f in ("macro_gdp.csv", "macro_trade.csv", "macro_resources.csv", "macro_fdi.csv", "macro_longrun.csv"):
    d = rd(f)
    print("\n", f, list(d.columns))
    if "indicator_code" in d.columns:
        print(d.groupby(["indicator_code", "indicator_name"]).agg(n_iso=("iso3", "nunique"), y0=("year", "min"), y1=("year", "max")).reset_index().to_string())

print("=" * 80, "\nt16 MPO vintages")
mpo = rd("t16_sen_mpo_vintages.csv")
print(mpo.columns.tolist())
print(mpo.to_string())

print("=" * 80, "\nregions")
rg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
print(rg["is_aggregate"].value_counts())
print("SSA count:", ((rg["region_code"] == "SSF") & (rg["is_aggregate"].astype(int) == 0)).sum())

print("=" * 80, "\nfuels hs27 sources/years")
fu = rd("trade_sen_fuels_hs27.csv")
print(fu.groupby(["source"]).agg(y0=("year", "min"), y1=("year", "max"), n=("year", "size")).to_string())
print(fu[fu["partner"] != "World"].to_string())
