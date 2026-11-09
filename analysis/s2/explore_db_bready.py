"""Look at Doing Business 2019 coverage and B-READY 2025 before charting.

Prints only. Run: .venv/bin/python analysis/s2/explore_db_bready.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 220)

reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(int) == 0), "iso3"])

db = pd.read_csv(CLEAN / "gov_doing_business.csv", keep_default_na=False, na_values=[""])
w = db.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value").reset_index()
w19 = w[w["year"] == 2019]
print("Score but no rank in 2019:")
extra = w19[w19["IC.BUS.EASE.XQ"].isna()]
print(extra.to_string())
print(db[db["iso3"].isin(extra["iso3"])][["iso3", "country"]].drop_duplicates().to_string())
r = w19.dropna(subset=["IC.BUS.EASE.XQ"]).copy()
r["rank_from_score"] = r["IC.BUS.EASE.DFRN.XQ.DB1719"].rank(ascending=False, method="min")
print("Mismatch after dropping the unranked economy:", int((r["rank_from_score"] != r["IC.BUS.EASE.XQ"]).sum()))
print(r[r["rank_from_score"] != r["IC.BUS.EASE.XQ"]].head(10).to_string())
print("Ranked SSA economies:", r["iso3"].isin(ssa).sum())
print("Trading across borders rank non-null 2019:", w19["TRD.ACRS.BRDR.RK.DB19"].notna().sum())
r["tab_rank_from_score"] = r["TRD.ACRS.BRDR.DB1619.DFRN"].rank(ascending=False, method="min")
print("TAB mismatch:", int((r["tab_rank_from_score"] != r["TRD.ACRS.BRDR.RK.DB19"]).sum()))
print(r[r["tab_rank_from_score"] != r["TRD.ACRS.BRDR.RK.DB19"]].head(10).to_string())
print(r[r["iso3"].isin(ssa)].sort_values("IC.BUS.EASE.XQ")[["iso3", "IC.BUS.EASE.XQ", "IC.BUS.EASE.DFRN.XQ.DB1719"]].head(20).to_string())

br = pd.read_csv(CLEAN / "gov_bready.csv", keep_default_na=False, na_values=[""])
wb = br.pivot_table(index="iso3", columns="indicator_code", values="value")
print("=" * 90)
print("B-READY economies:", len(wb), "SSA:", wb.index.isin(ssa).sum())
print(wb.loc[["SEN", "CIV", "GHA", "MLI"]].T.to_string())
print(wb.describe().T.to_string())
print("SSA members in B-READY:", sorted(set(wb.index) & ssa))
print("non-null per code:", wb.notna().sum().to_dict())
