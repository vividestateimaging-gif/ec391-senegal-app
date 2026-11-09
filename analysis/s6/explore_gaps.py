"""Exploration: year-by-year gaps between UNCTAD, IMF BOP and WDI inflows for Senegal (prints only).

Run: .venv/bin/python analysis/s6/explore_gaps.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"


def load(name, **kw):
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


fs = load("fdi_flows_stocks.csv", dtype={"unctad_code": str})
un = fs[(fs["iso3"] == "SEN") & (fs["measure"] == "inflow") & (fs["unit"] == "USD millions, current prices")].set_index("year")["value"]
fc = load("fdi_components.csv")
imf = fc[(fc["iso3"] == "SEN") & fc["source"].str.startswith("IMF BOP") & (fc["measure"] == "bop_di_inflow") & (fc["instrument"] == "total")].set_index("year")["value"]
wf = load("macro_fdi.csv")
wdi = wf[(wf["iso3"] == "SEN") & (wf["indicator_code"] == "BX.KLT.DINV.CD.WD")].set_index("year")["value"] / 1e6
d = pd.DataFrame({"unctad": un, "imf": imf, "wdi": wdi}).loc[2003:2025]
d["imf_minus_unctad"] = d["imf"] - d["unctad"]
d["wdi_minus_unctad"] = d["wdi"] - d["unctad"]
d["wdi_minus_imf"] = d["wdi"] - d["imf"]
d["rel_wdi_unctad"] = d["wdi_minus_unctad"].abs() / d["unctad"].abs()
pd.set_option("display.width", 200)
print(d.to_string(float_format=lambda v: f"{v:.6f}"))
