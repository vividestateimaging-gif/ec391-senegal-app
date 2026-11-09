"""Exploration helper for section 4 (not a chart builder). Prints coverage facts
used to design rca.py and endowments.py. Run: .venv/bin/python analysis/s4/explore_inputs.py
"""
import pathlib
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 300)

h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)

ex = h2[~h2.is_world_total].groupby(["exporter_iso3", "exporter_name"]).size().reset_index()
m = ex.merge(reg[["iso3", "region_code", "is_aggregate"]], left_on="exporter_iso3", right_on="iso3", how="left")
print("BACI exporters", len(ex), "matched to regions", m.iso3.notna().sum())
print(m[m.iso3.isna()][["exporter_iso3", "exporter_name"]].to_string())
print("SSA exporters in BACI:", (m.region_code == "SSF").sum())

s = h2[h2.exporter_iso3 == "SEN"]
tot = s.groupby("year").export_value_kusd.sum()
f = s[s.hs2 == "27"].groupby("year").export_value_kusd.sum()
print(pd.DataFrame({"total_musd": tot / 1000, "hs27_musd": f / 1000, "share": f / tot}).round(3).to_string())

w = h2[h2.is_world_total].groupby("year").export_value_kusd.sum()
wt = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str}).groupby("year").export_value_kusd.sum()
print("world parquet / world csv:", (w / wt).describe().to_dict())
allx = h2[~h2.is_world_total].groupby("year").export_value_kusd.sum()
print("sum of exporters / world total:", (allx / w).describe().to_dict())

p = pd.read_csv(CLEAN / "macro_pwt.csv")
x = p[(p.year == 2023) & (p.indicator_code.isin(["PWT.cn_per_emp", "PWT.hc", "PWT.cn", "PWT.cgdpo", "PWT.emp"]))]
x = x.pivot(index="iso3", columns="indicator_code", values="value")
x = x.merge(reg[["iso3", "region_code", "is_aggregate", "country"]], left_on=x.index, right_on="iso3", how="left").set_index("iso3")
print("PWT 2023 countries", len(x), "with cn_per_emp", x["PWT.cn_per_emp"].notna().sum(), "with hc", x["PWT.hc"].notna().sum())
print("unmatched to regions:", x[x.region_code.isna()].index.tolist())
print("SSA in PWT:", (x.region_code == "SSF").sum())
print(x.loc[["SEN", "CIV", "GHA", "MLI"]].to_string())
print("world sums", x[["PWT.cn", "PWT.cgdpo", "PWT.emp"]].sum().to_dict())
print("SEN hc years", p[(p.iso3 == "SEN") & (p.indicator_code == "PWT.hc")].year.agg(["min", "max"]).to_dict())
print("peers hc coverage:", p[(p.iso3.isin(["SEN", "CIV", "GHA", "MLI"])) & (p.indicator_code == "PWT.hc")].groupby("iso3").year.agg(["min", "max", "count"]).to_dict())

r = pd.read_csv(CLEAN / "macro_resources.csv")
rt = r[(r.indicator_code == "NY.GDP.TOTL.RT.ZS") & (r.year == 2021)].merge(reg[["iso3", "region_code", "is_aggregate"]], on="iso3", how="left")
print("rents 2021 rows", len(rt), "economies", (rt.is_aggregate.astype(str) == "0").sum(), "SSA", (rt.region_code == "SSF").sum())
print("unmatched", rt.iso3[rt.region_code.isna()].tolist()[:20])
print(rt[rt.iso3.isin(["SEN", "CIV", "GHA", "MLI", "SSF", "WLD"])][["iso3", "value"]].to_string())

soc = pd.read_csv(CLEAN / "macro_social.csv")
lf = soc[(soc.indicator_code == "SL.TLF.TOTL.IN") & (soc.iso3.isin(["SEN", "CIV", "GHA", "MLI", "WLD", "SSF"])) & (soc.year.isin([2023, 2024]))]
print(lf[["iso3", "year", "value"]].to_string())

t = pd.read_csv(CLEAN / "trade_peers_totals.csv")
print(t[(t.country_iso3 == "SEN") & (t.year >= 2022)][["year", "exports_kusd", "imports_kusd"]].to_string())
