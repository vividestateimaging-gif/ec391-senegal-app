"""Print the Ghana and Senegal series a Dutch disease comparison could use, year by year. Read-only.
Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/ghana_series.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)

w = pd.read_csv(CLEAN / "t18_wdi_casestudy_checks.csv", keep_default_na=False, na_values=[""])
for ind in ["TX.VAL.FUEL.ZS.UN", "NV.IND.MANF.ZS", "NV.AGR.TOTL.ZS", "NV.SRV.TOTL.ZS", "PX.REX.REER", "FP.CPI.TOTL.ZG", "NY.GDP.PETR.RT.ZS", "TX.VAL.MANF.ZS.UN", "NE.EXP.GNFS.ZS"]:
    d = w[(w["indicator"] == ind) & (w["iso3"].isin(["GHA", "SEN", "EMU"]))].pivot(index="year", columns="iso3", values="value")
    print("=" * 80)
    print(ind, w.loc[w["indicator"] == ind, "indicator_name"].iloc[0])
    print(d.round(2).to_string())

m = pd.read_csv(CLEAN / "t18_imf_datamapper_checks.csv", keep_default_na=False, na_values=[""])
for ind in ["EREER", "ENEER", "PCPIPCH", "NGDPXO_RPCH", "NGDP_RPCH", "GGXWDG_NGDP", "BCA_NGDPD", "GGRXG_GDP"]:
    d = m[(m["indicator"] == ind) & (m["iso3"].isin(["GHA", "SEN"]))].pivot(index="year", columns="iso3", values="value")
    print("=" * 80)
    print(ind, m.loc[m["indicator"] == ind, "indicator_name"].iloc[0], "|", m.loc[m["indicator"] == ind, "imf_source"].iloc[0])
    print(d.loc[2004:].round(2).to_string())

# BACI chapter 27 share of Ghana's and Senegal's exports
p = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
t = p[p["exporter_iso3"].isin(["GHA", "SEN"]) & ~p["is_world_total"]]
tot = t.groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
f27 = t[t["hs2"] == "27"].groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
sh = (f27 / tot * 100).unstack("exporter_iso3")
print("=" * 80)
print("BACI chapter 27 share of goods exports, %")
print(sh.round(1).to_string())
# official exchange rate (LCU per USD)
pr = pd.read_csv(CLEAN / "macro_prices.csv", keep_default_na=False, na_values=[""])
x = pr[(pr["indicator_code"] == "PA.NUS.FCRF") & (pr["iso3"].isin(["GHA", "SEN"]))].pivot(index="year", columns="iso3", values="value")
print("=" * 80)
print("PA.NUS.FCRF official exchange rate, LCU per USD")
print(x.round(3).to_string())
