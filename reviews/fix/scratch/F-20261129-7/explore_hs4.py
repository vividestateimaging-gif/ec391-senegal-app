"""Read-only exploration of Balassa RCA at HS 4 for Senegal (F-20261129-7, item 16).
Run: .venv/bin/python reviews/fix/scratch/F-20261129-7/explore_hs4.py
"""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "analysis" / "s4"))
from common import HeadingNamer, CLEAN  # noqa: E402

h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
h4["hs4"] = h4["hs4"].astype(str).str.zfill(4)
h4["hs2"] = h4["hs2"].astype(str).str.zfill(2)
world = h4[h4["is_world_total"]][["year", "hs4", "export_value_kusd"]].rename(columns={"export_value_kusd": "w_k"})
ctry = h4[~h4["is_world_total"]][["year", "exporter_iso3", "hs4", "export_value_kusd"]].rename(columns={"exporter_iso3": "iso3", "export_value_kusd": "x_k"})
print("exporters per year:", ctry.groupby("year")["iso3"].nunique().to_dict())

# cross-check totals against the HS2 file
h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
for y in (2013, 2023, 2024):
    sen4 = ctry[(ctry.iso3 == "SEN") & (ctry.year == y)]["x_k"].sum()
    sen2 = h2[(h2.exporter_iso3 == "SEN") & (h2.year == y) & (~h2.is_world_total)]["export_value_kusd"].sum()
    w4 = world[world.year == y]["w_k"].sum()
    w2 = h2[(h2.year == y) & (h2.is_world_total)]["export_value_kusd"].sum()
    print(y, "SEN hs4 total", sen4, "hs2 total", sen2, "rel diff", abs(sen4 - sen2) / sen2, "| world hs4", w4, "hs2", w2, "rel", abs(w4 - w2) / w2)

c = ctry.copy()
c["x_tot"] = c.groupby(["year", "iso3"])["x_k"].transform("sum")
w = world.copy()
w["w_tot"] = w.groupby("year")["w_k"].transform("sum")
df = c.merge(w, on=["year", "hs4"], how="left")
df["share"] = df["x_k"] / df["x_tot"]
df["w_share"] = df["w_k"] / df["w_tot"]
df["rca"] = df["share"] / df["w_share"]
print("rows with missing world value:", int(df["w_k"].isna().sum()))

sen = df[df.iso3 == "SEN"]
for y in (2013, 2014, 2023, 2024):
    d = sen[sen.year == y].sort_values("rca", ascending=False)
    namer = HeadingNamer(y)
    print(f"\n=== {y}: headings {len(d)}, RCA>1 {(d.rca > 1).sum()}, share of exports in RCA>1 {100 * d.loc[d.rca > 1, 'share'].sum():.1f}%")
    for thr in (0.005, 0.01, 0.02):
        dd = d[(d.rca > 1) & (d.share >= thr)]
        print(f"  RCA>1 and share>={100 * thr}%: {len(dd)} headings, covering {100 * dd.share.sum():.1f}% of exports")
    print("  top 10 by RCA (no filter):")
    for k, r in d.head(10).iterrows():
        print(f"    {r.hs4} rca {r.rca:9.2f} share {100 * r.share:6.2f}%  {namer.short_name(r.hs4)}")
    print("  top 10 by RCA among headings >= 1% of exports:")
    for k, r in d[d.share >= 0.01].head(10).iterrows():
        print(f"    {r.hs4} rca {r.rca:9.2f} share {100 * r.share:6.2f}%  {namer.short_name(r.hs4)}")
    print("  top 10 by share:")
    for k, r in d.sort_values("share", ascending=False).head(10).iterrows():
        print(f"    {r.hs4} rca {r.rca:9.2f} share {100 * r.share:6.2f}%  {namer.short_name(r.hs4)}")

# shift table candidates: RCA > 1 in 2013, 2023 or 2024, share >= threshold in one of them
s13 = sen[sen.year == 2013].set_index("hs4")
s23 = sen[sen.year == 2023].set_index("hs4")
s24 = sen[sen.year == 2024].set_index("hs4")
cands = sorted(set(s13[s13.rca > 1].index) | set(s23[s23.rca > 1].index) | set(s24[s24.rca > 1].index))
print("\nshift candidates (RCA>1 in any of 2013/2023/2024):", len(cands))
for thr in (0.005, 0.01, 0.015, 0.02):
    keep = [k for k in cands if max(float(s.share.get(k, 0.0)) for s in (s13, s23, s24)) >= thr]
    print(f"  share >= {100 * thr}% in one of the years: {len(keep)}")
namer23 = HeadingNamer(2023)
keep = [k for k in cands if max(float(s.share.get(k, 0.0)) for s in (s13, s23, s24)) >= 0.01]
print("\nshift table at 1%:")
for k in sorted(keep, key=lambda k: -float(s23.rca.get(k, 0.0))):
    a, b, cc = (float(s.rca.get(k, 0.0)) for s in (s13, s23, s24))
    sh = float(s23.share.get(k, 0.0))
    print(f"  {k} {a:8.2f} {b:8.2f} {cc:8.2f} share23 {100 * sh:5.1f}%  {namer23.short_name(k)}")

# ECOWAS-style rank among the 15 exporters in the file, 2024, for the top-5 headings
d24 = df[df.year == 2024]
top = sen[sen.year == 2024].sort_values("rca", ascending=False).head(8)
print("\nranks among file exporters 2024:")
for k, r in top.iterrows():
    vals = d24[d24.hs4 == r.hs4].set_index("iso3")["rca"]
    allx = d24["iso3"].unique()
    vals = vals.reindex(allx).fillna(0.0)
    rk = int(vals.rank(ascending=False, method="min")["SEN"])
    print(f"  {r.hs4} SEN rca {r.rca:.2f} rank {rk} of {len(vals)}")
