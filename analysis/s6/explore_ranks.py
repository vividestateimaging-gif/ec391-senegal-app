"""Exploration for section 6 ranks and the WDI GDP basis (prints only, writes nothing).

Run: .venv/bin/python analysis/s6/explore_ranks.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)


def load(name, **kw):
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


fs = load("fdi_flows_stocks.csv", dtype={"unctad_code": str})
reg = load("regions.csv")
agg = set(reg.loc[reg["is_aggregate"].astype(int) == 1, "iso3"])
ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])
gdp = load("macro_gdp.csv")
gdp = gdp[gdp["indicator_code"] == "NY.GDP.MKTP.CD"][["iso3", "year", "value"]].rename(columns={"value": "gdp"})
pop = load("macro_social.csv")
pop = pop[pop["indicator_code"] == "SP.POP.TOTL"][["iso3", "year", "value"]].rename(columns={"value": "pop"})

eco = fs[(fs["row_type"] == "economy") & (fs["unit"] == "USD millions, current prices")]
print("UNCTAD economy iso3 not in regions.csv:", sorted(set(eco["iso3"]) - set(reg["iso3"])))
print("UNCTAD economy iso3 that are WB aggregates:", sorted(set(eco["iso3"]) & agg))
print("former economies:", fs.loc[fs["row_type"] == "former economy", ["iso3", "economy"]].drop_duplicates().to_string())
print("SSA economies missing from UNCTAD:", sorted(ssa - set(eco["iso3"])))

inf = eco[eco["measure"] == "inflow"][["iso3", "economy", "year", "value", "flag"]].rename(columns={"value": "usd_m"})
pct = fs[(fs["row_type"] == "economy") & (fs["measure"] == "inflow") & (fs["unit"] == "percent of GDP")][["iso3", "year", "value"]].rename(columns={"value": "unctad_pct"})
m = inf.merge(gdp, on=["iso3", "year"], how="left").merge(pop, on=["iso3", "year"], how="left").merge(pct, on=["iso3", "year"], how="left")
m["wdi_pct"] = m["usd_m"] * 1e6 / m["gdp"] * 100
for y in (2023, 2024, 2025):
    d = m[m["year"] == y]
    print(f"\n=== {y}: inflow rows {len(d)}, with usd {d['usd_m'].notna().sum()}, with WDI GDP {d['gdp'].notna().sum()}, with pop {d['pop'].notna().sum()}")
    print("no WDI GDP:", sorted(d.loc[d["usd_m"].notna() & d["gdp"].isna(), "iso3"].tolist()))
    top = d.dropna(subset=["wdi_pct"]).sort_values("wdi_pct", ascending=False).head(35)
    print(top[["iso3", "economy", "usd_m", "gdp", "pop", "wdi_pct", "unctad_pct", "flag"]].to_string())
    s = d.set_index("iso3").loc["SEN"]
    print("SEN", s[["usd_m", "gdp", "wdi_pct", "unctad_pct"]].to_dict())

print("\n=== SEN and peers: WDI basis vs UNCTAD published %")
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    d = m[(m["iso3"] == iso) & (m["year"] >= 2003)].set_index("year")
    print(iso)
    print(d[["usd_m", "gdp", "wdi_pct", "unctad_pct"]].assign(diff=d["wdi_pct"] - d["unctad_pct"]).round(3).to_string())

wf = load("macro_fdi.csv")
w = wf[(wf["iso3"] == "SEN") & (wf["indicator_code"].isin(["BX.KLT.DINV.CD.WD", "BX.KLT.DINV.WD.GD.ZS", "BM.KLT.DINV.CD.WD", "BM.KLT.DINV.WD.GD.ZS"]))]
print(w.pivot_table(index="year", columns="indicator_code", values="value").to_string())

print("\nSSA aggregate rows (UNCTAD):")
sa = fs[(fs["economy"].isin(["Sub-Saharan Africa", "Developing economies: Sub-Saharan Africa", "Western Africa"])) & (fs["unit"] == "USD millions, current prices") & (fs["measure"] == "inflow") & (fs["year"] >= 2020)]
print(sa[["economy", "unctad_code", "year", "value"]].to_string())
print("WDI SSF GDP:", gdp[(gdp["iso3"] == "SSF") & (gdp["year"] >= 2020)].to_string())
