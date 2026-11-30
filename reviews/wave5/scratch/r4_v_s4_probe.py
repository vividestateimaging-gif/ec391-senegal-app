"""T5.1 r4: itemize s4-rca-broad-groups and s4-rca-heatmap cells with rounding-aware tolerance."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
ssa = L.ssa()
w2 = pd.read_parquet("data/clean/trade_world_hs2.parquet"); w2 = w2[~w2.is_world_total]
pg = pd.read_csv("config/product_groups.csv", dtype=str).set_index("hs2")
groups = {g: list(pg.index[pg.broad_group == g]) for g in pg.broad_group.unique()}
W = w2.groupby(["year", "hs2"]).export_value_kusd.sum(); WT = W.groupby(level=0).sum()
C = w2.groupby(["year", "exporter_iso3", "hs2"]).export_value_kusd.sum(); CT = C.groupby(level=[0, 1]).sum()
def rca(y, iso, codes):
    return (C.loc[(y, iso)].reindex(codes).fillna(0).sum() / CT[(y, iso)]) / (W.loc[y].reindex(codes).fillna(0).sum() / WT[y])
bad = []
for s in L.chart("s4-rca-broad-groups")["data"]["series"]:
    if s["iso3"] == "SSF":
        continue
    for g, y in zip(s["x"], s["y"]):
        ref = rca(2023, s["iso3"], groups[g])
        if L.match(y, ref) != "match":
            bad.append(("broad", s["iso3"], g, y, ref))
hm = L.chart("s4-rca-heatmap"); isos = ["SEN", "CIV", "GHA", "MLI"]
for yr, frame in hm["data"]["frames"].items():
    for i, lab in enumerate(hm["data"]["y"]):
        k = lab.split()[1]
        for j, iso in enumerate(isos):
            ref = min(5.0, rca(int(yr), iso, [k]))
            if L.match(frame[i][j], ref) != "match":
                bad.append(("heat", yr, k, iso, frame[i][j], ref))
for b in bad:
    print(b)
print(len(bad))
