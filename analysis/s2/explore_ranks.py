"""Check codes, N and official ranks in the governance files before ranking.

Prints only. Run: .venv/bin/python analysis/s2/explore_ranks.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"

reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
agg = set(reg.loc[reg["is_aggregate"].astype(int) == 1, "iso3"])
known = set(reg["iso3"])
ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])
print("SSA economies in regions.csv:", len(ssa))

FILES = {"gov_wgi.csv": None, "gov_cpi.csv": None, "gov_lpi.csv": None,
         "gov_bready.csv": None, "gov_doing_business.csv": None,
         "macro_poverty.csv": None, "macro_gdp.csv": None}
for f in FILES:
    df = pd.read_csv(CLEAN / f, keep_default_na=False, na_values=[""])
    codes = set(df["iso3"])
    print("=" * 90)
    print(f, "codes:", len(codes), "| aggregates present:", len(codes & agg),
          "| not in regions.csv:", sorted(codes - known))
    names = df[~df["iso3"].isin(known)][["iso3", "country"]].drop_duplicates()
    if len(names):
        print(names.to_string(index=False))

# N per year for main codes
def n_by_year(f, code):
    df = pd.read_csv(CLEAN / f, keep_default_na=False, na_values=[""])
    d = df[(df["indicator_code"] == code)].dropna(subset=["value"])
    d = d[~d["iso3"].isin(agg)]
    g = d.groupby("year")["iso3"].agg(["count"])
    g["ssa"] = d[d["iso3"].isin(ssa)].groupby("year")["iso3"].count()
    return g

for f, code in [("gov_wgi.csv", "GOV_WGI_RL.EST"), ("gov_wgi.csv", "GOV_WGI_VA.EST"),
                ("gov_cpi.csv", "TI.CPI.SCORE"), ("gov_lpi.csv", "LP.LPI.OVRL.XQ"),
                ("gov_bready.csv", "IC.BRE.P1.RF"), ("gov_doing_business.csv", "IC.BUS.EASE.XQ"),
                ("gov_doing_business.csv", "IC.BUS.EASE.DFRN.XQ.DB1719")]:
    print("-" * 90)
    print(f, code)
    print(n_by_year(f, code).T.to_string())

# CPI: computed rank vs TI rank
cpi = pd.read_csv(CLEAN / "gov_cpi.csv", keep_default_na=False, na_values=[""])
w = cpi.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value").reset_index()
w["my_rank"] = w.groupby("year")["TI.CPI.SCORE"].rank(ascending=False, method="min")
mism = w[w["my_rank"] != w["TI.CPI.RANK"]]
print("=" * 90)
print("CPI rank mismatches (computed min-rank vs TI):", len(mism), "of", len(w))
print(mism.head(10).to_string())
print(w[w["iso3"] == "SEN"][["year", "TI.CPI.SCORE", "TI.CPI.RANK", "my_rank", "TI.CPI.CI_LOWER", "TI.CPI.CI_UPPER", "TI.CPI.SE", "TI.CPI.NSOURCES"]].to_string())

# LPI: computed rank vs official rank
lpi = pd.read_csv(CLEAN / "gov_lpi.csv", keep_default_na=False, na_values=[""])
w = lpi.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value").reset_index()
w = w.dropna(subset=["LP.LPI.OVRL.XQ"])
w["my_rank"] = w.groupby("year")["LP.LPI.OVRL.XQ"].rank(ascending=False, method="min")
mism = w[w["my_rank"] != w["LP.LPI.OVRL.RK"]]
print("=" * 90)
print("LPI overall rank mismatches:", len(mism), "of", len(w))
print(mism[["iso3", "year", "LP.LPI.OVRL.XQ", "LP.LPI.OVRL.RK", "my_rank"]].head(15).to_string())
cols = ["year", "LP.LPI.OVRL.XQ", "LP.LPI.OVRL.RK", "my_rank", "LP.LPI.OVRL.XQ.LB", "LP.LPI.OVRL.XQ.UB",
        "LP.LPI.OVRL.RK.LB", "LP.LPI.OVRL.RK.UB", "LP.LPI.OVRL.RK.ZS"]
for iso in ["SEN", "CIV", "GHA", "MLI"]:
    print(iso)
    print(w[w["iso3"] == iso][cols].to_string())

# DB
db = pd.read_csv(CLEAN / "gov_doing_business.csv", keep_default_na=False, na_values=[""])
w = db.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value").reset_index()
w19 = w[w["year"] == 2019].copy()
w19["my_rank_from_score"] = w19["IC.BUS.EASE.DFRN.XQ.DB1719"].rank(ascending=False, method="min")
print("=" * 90)
print("DB 2019 rows:", len(w19), "rank non-null:", w19["IC.BUS.EASE.XQ"].notna().sum())
m = w19.dropna(subset=["IC.BUS.EASE.XQ"])
print("DB rank vs rank-from-score mismatches:", int((m["my_rank_from_score"] != m["IC.BUS.EASE.XQ"]).sum()))
print(w19[w19["iso3"].isin(["SEN", "CIV", "GHA", "MLI"])].to_string())
print(w[w["iso3"] == "SEN"].to_string())
