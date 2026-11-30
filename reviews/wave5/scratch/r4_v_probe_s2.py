"""T5.1 r4 verifier: probe LPI universe, CPI historical sheet, DB universe."""
import sys, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
eco, ssa = L.economies(), L.ssa()
d = json.load(open("data/raw/lpi/LP.LPI.OVRL.XQ_source66.json"))[1]
codes18 = {(x["countryiso3code"], x["country"]["value"]) for x in d if x["date"] == "2018" and x["value"] is not None}
print("LPI 2018 n:", len(codes18))
print("not in WB economies:", sorted(c for c in codes18 if c[0] not in eco))
reg = pd.read_csv("data/clean/regions.csv", keep_default_na=False)
print("regions.csv rows for those:", reg[reg.iso3.isin([c[0] for c in codes18 if c[0] not in eco])][["iso3", "country", "region", "is_aggregate"]].to_string())
# SSA economies in LPI 2018 by WB metadata
print("SSA in LPI 2018 (mine):", len([c for c in codes18 if c[0] in ssa]))
# CSV vs JSON difference example
w, f = L.wdi_wide("LP.LPI.OVRL.XQ", "data/raw/lpi")
j = {(x["countryiso3code"], int(x["date"])): x["value"] for x in d if x["value"] is not None}
diffs = [(k, v, w.loc[k[0], k[1]]) for k, v in j.items() if k[0] in w.index and k[1] in w.columns and abs(v - w.loc[k[0], k[1]]) > 1e-6]
print("CSV vs JSON diffs (first 8):", diffs[:8], len(diffs))
print("SEN CSV 2018:", w.loc["SEN", 2018], "JSON:", j[("SEN", 2018)])
# CPI historical sheet header
fc = "data/raw/ti_cpi/CPI2025_Results.xlsx"
h = L.xlsx_strict(fc, "CPI Historical")
for i, r in enumerate(h[:6]):
    print(i, [x for x in r[:30]])
