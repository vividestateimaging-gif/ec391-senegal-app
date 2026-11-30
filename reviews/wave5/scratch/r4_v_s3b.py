"""T5.1 r4 verifier, section 3 part B: BACI-based charts, re-derived from data/clean (raw BACI zip not on disk)."""
import sys, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s3b")
A = log.add
eco, ssa = L.economies(), L.ssa()
FS = "data/clean/trade_sen_hs6.parquet (raw BACI zip not on disk)"
FB = "data/clean/trade_bilateral_totals.parquet (raw BACI zip not on disk)"
sen = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
sen = sen[sen.year >= 2003]
pg = pd.read_csv("config/product_groups.csv", dtype=str).set_index("hs2")
sen["grp"] = sen.hs2.map(pg.broad_group)
sen["cm"] = sen.hs2.map(pg.commodity_or_manufacture)
X = sen[sen.flow == "export"]; M = sen[sen.flow == "import"]
tX = X.groupby("year").value_kusd.sum(); tM = M.groupby("year").value_kusd.sum()

# ---- broad groups ----
for cid, D, T in [("s3-export-structure", X, tX), ("s3-import-structure", M, tM)]:
    sh = D.groupby(["year", "grp"]).value_kusd.sum().unstack().div(T, axis=0) * 100
    c = L.chart(cid); mx = 0
    for s in c["data"]["series"]:
        for x, y in zip(s["x"], s["y"]):
            mx = max(mx, abs(y - sh.loc[x].get(s["name"], 0)))
    A(f"{cid} data", "all group shares max abs diff", 0, mx, FS, tol=0.0005)
shX = X.groupby(["year", "grp"]).value_kusd.sum().unstack().div(tX, axis=0) * 100
shM = M.groupby(["year", "grp"]).value_kusd.sum().unstack().div(tM, axis=0) * 100
A("home/s3", "fuels+mining exp 2003", 13.0, shX.loc[2003, "Fuels and mining"], FS)
A("home/s3", "fuels+mining exp 2024", 53.6, shX.loc[2024, "Fuels and mining"], FS)
A("s3", "agri exp 2024", 17.9, shX.loc[2024, "Agriculture and food"], FS)
A("s3", "manuf exp 2024", 12.9, shX.loc[2024, "Manufacturing"], FS)
A("s3", "chem exp 2024", 9.4, shX.loc[2024, "Chemicals"], FS)
A("s3", "chem exp 2003", 21.4, shX.loc[2003, "Chemicals"], FS)
A("s3", "fish exp 2024", 6.2, shX.loc[2024, "Fish"], FS)
A("s3", "fish exp 2003", 25.8, shX.loc[2003, "Fish"], FS)
A("s3", "manuf imp 2024", 46.2, shM.loc[2024, "Manufacturing"], FS)
A("s3", "manuf imp 2003", 44.1, shM.loc[2003, "Manufacturing"], FS)
A("s3", "agri imp 2024", 19.1, shM.loc[2024, "Agriculture and food"], FS)
A("s3", "chem imp 2024", 6.3, shM.loc[2024, "Chemicals"], FS)
A("s3-import-structure", "manuf+chem imp 2024", 52.4, shM.loc[2024, "Manufacturing"] + shM.loc[2024, "Chemicals"], FS)
A("s3-import-structure", "manuf+chem imp 2003", 53.1, shM.loc[2003, "Manufacturing"] + shM.loc[2003, "Chemicals"], FS)
A("s3-import-structure", "fuels+mining imp 2024", 27.7, shM.loc[2024, "Fuels and mining"], FS)
A("s3/s3-composition-shift-table", "chem+manuf exp 2003", 41.1, shX.loc[2003, "Chemicals"] + shX.loc[2003, "Manufacturing"], FS)
A("s3/s3-composition-shift-table", "chem+manuf exp 2024", 22.3, shX.loc[2024, "Chemicals"] + shX.loc[2024, "Manufacturing"], FS)
A("home/s3/s3-export-structure", "BACI exports 2024 $bn", 6.8, tX[2024] / 1e6, FS)
A("s3/s3-import-structure", "BACI imports 2024 $bn", 14.2, tM[2024] / 1e6, FS)
# composition table incl. fuels split
fuX = X[X.hs2 == "27"].groupby("year").value_kusd.sum() / tX * 100
fuM = M[M.hs2 == "27"].groupby("year").value_kusd.sum() / tM * 100
ct = L.chart("s3-composition-shift-table")
for row in ct["data"]["rows"]:
    flow, grp = row[0], row[1]
    sh = shX if flow == "Exports" else shM
    fu = fuX if flow == "Exports" else fuM
    for j, y in [(2, 2003), (3, 2013), (4, 2024)]:
        if grp.startswith("Fuels (HS 27)"):
            der = fu[y]
        elif grp.startswith("Mining excluding fuels"):
            der = sh.loc[y, "Fuels and mining"] - fu[y]
        else:
            der = sh.loc[y].get(grp, 0)
        A("s3-composition-shift-table", f"{flow} {grp[:22]} {y}", row[j], der, FS)
A("s3", "fuels HS27 exp 2003", 8.2, fuX[2003], FS)
A("s3", "fuels HS27 exp 2023", 18.7, fuX[2023], FS)
A("home/s3", "fuels HS27 exp 2024", 31.0, fuX[2024], FS)
A("s3", "mining excl fuels 2024", 22.6, shX.loc[2024, "Fuels and mining"] - fuX[2024], FS)
cmX = X.groupby(["year", "cm"]).value_kusd.sum().unstack().div(tX, axis=0) * 100
A("s3/s3-composition-shift-table", "primary commodities 2003", 59.4, cmX.loc[2003, "Primary commodities"], FS)
A("s3/s3-composition-shift-table", "primary commodities 2024", 79.6, cmX.loc[2024, "Primary commodities"], FS)
A("home/s3/s3-commodity-shift", "manufactures 2003", 40.6, cmX.loc[2003, "Manufactures"], FS)
A("home/s3/s3-commodity-shift", "manufactures 2024", 20.4, cmX.loc[2024, "Manufactures"], FS)

# ---- fuel detail ----
cr = X[X.hs4 == "2709"].groupby("year").value_kusd.sum()
A("s3/s3-fuel-export-share", "crude exports 2024 $bn", 0.92, cr[2024] / 1e6, FS)
A("home/s3/s3-top-exports", "crude share 2024", 13.5, cr[2024] / tX[2024] * 100, FS)
ref23 = X[(X.hs4 == "2710") & (X.year == 2023)].value_kusd.sum() / X[(X.hs2 == "27") & (X.year == 2023)].value_kusd.sum() * 100
A("s3/s3-fuel-export-share", "refined share of fuel exports 2023", 96.9, ref23, FS)
h2711 = X[(X.hs4 == "2711") & (X.year == 2024)]
A("s3-fuel-exports-comtrade note", "HS271113 share of HS2711 BACI 2024", 99.98, h2711[h2711.hs6 == "271113"].value_kusd.sum() / h2711.value_kusd.sum() * 100, FS, tol=0.005)
c = L.chart("s3-fuel-export-share"); mx = 0
for s in c["data"]["series"]:
    if "BACI" not in s["name"]:
        continue
    ref = fuX if "All fuels" in s["name"] else (cr / tX * 100)
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - ref.get(x, 0)))
A("s3-fuel-export-share data", "BACI series max abs diff", 0, mx, FS, tol=0.0005)

# ---- top products ----
for cid, D, T in [("s3-top-exports", X, tX), ("s3-top-imports", M, tM)]:
    h4 = D.groupby(["year", "hs4"]).value_kusd.sum().unstack(fill_value=0)
    sh4 = h4.div(T, axis=0) * 100
    top = h4.loc[2024].sort_values(ascending=False).head(10)
    c = L.chart(cid)
    A(cid, "top10 codes and order", ",".join(r[0] for r in c["data"]["rows"]), ",".join(top.index), FS)
    for row in c["data"]["rows"]:
        k = row[0]
        A(f"{cid} data", f"{k} 2024 $m", row[3], h4.loc[2024, k] / 1e3, FS)
        for j, y in [(4, 2003), (5, 2013), (6, 2024)]:
            A(f"{cid} data", f"{k} share {y}", row[j], sh4.loc[y, k], FS)
    A(f"s3/{cid}", "top10 share 2024", 67.0 if "exports" in cid else 40.3, top.sum() / T[2024] * 100, FS)
    if cid == "s3-top-exports":
        A("s3/s3-top-exports", "largest heading 2003", "2809 11.0", f"{sh4.loc[2003].idxmax()} {sh4.loc[2003].max():.1f}", FS)
        A("s3/s3-top-exports", "largest heading 2013", "7108 15.2", f"{sh4.loc[2013].idxmax()} {sh4.loc[2013].max():.1f}", FS)
    else:
        A("s3-top-imports note", "largest heading 2003", "2709 10.3", f"{sh4.loc[2003].idxmax()} {sh4.loc[2003].max():.1f}", FS)

# ---- partners ----
pX = X.groupby(["year", "partner_iso3"]).value_kusd.sum().unstack(fill_value=0)
pM = M.groupby(["year", "partner_iso3"]).value_kusd.sum().unstack(fill_value=0)
sX = pX.div(tX, axis=0) * 100; sM = pM.div(tM, axis=0) * 100
for cid, s_, T in [("s3-export-partners", sX, "exports"), ("s3-import-partners", sM, "imports")]:
    c = L.chart(cid)
    top = s_.loc[2024].sort_values(ascending=False).head(10)
    b24 = [x for x in c["data"]["series"] if x["name"] == "BACI 2024"][0]
    b13 = [x for x in c["data"]["series"] if x["name"] == "BACI 2013"][0]
    A(cid, "top10 partners and order", ",".join(b24["x_iso3"]), ",".join(top.index), FS)
    for iso, y24, y13 in zip(b24["x_iso3"], b24["y"], b13["y"]):
        A(f"{cid} data", f"{iso} 2024", round(y24, 4), s_.loc[2024, iso], FS, tol=0.0005)
        A(f"{cid} data", f"{iso} 2013", round(y13, 4), s_.loc[2013].get(iso, 0), FS, tol=0.0005)
    A(f"s3/{cid}", "top10 sum 2024", 73.3 if T == "exports" else 59.9, top.sum(), FS)
A("s3/s3-concentration-table", "top2 exports 2024", 34.2, sX.loc[2024].sort_values(ascending=False).head(2).sum(), FS)
tops = sX.loc[2003:2024].idxmax(axis=1)
A("s3/s3-partner-shares", "Mali top destination years", "20 of 22", f"{int((tops == 'MLI').sum())} of {len(tops)}", FS, note=str(tops[tops != 'MLI'].to_dict()))
for iso, a, b in [("CHN", 1.5, 15.0), ("MLI", 10.3, 19.2), ("IND", 12.9, 9.9)]:
    A("s3/s3-partner-shares", f"{iso} 2003", a, sX.loc[2003, iso], FS)
    A("s3/s3-partner-shares", f"{iso} 2024", b, sX.loc[2024, iso], FS)
A("s3-import-partners", "China 2013 import share", 9.2, sM.loc[2013, "CHN"], FS)
c = L.chart("s3-partner-shares"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - sX.loc[x].get(s["iso3"], 0)))
A("s3-partner-shares data", "all series max abs diff", 0, mx, FS, tol=0.0005)
# product mix by partner (2024)
def mix(D, iso, hs2s):
    d = D[(D.year == 2024) & (D.partner_iso3 == iso)]
    return d[d.hs2.isin(hs2s)].value_kusd.sum() / d.value_kusd.sum() * 100
for iso, hs, v in [("MLI", ["27"], 61), ("CHN", ["27"], 57), ("IND", ["28", "29"], 67), ("CHE", ["71"], 93), ("AUS", ["71"], 98), ("CIV", ["03"], 64)]:
    A("s3/s3-export-partners note", f"exports to {iso} in HS{'+'.join(hs)} %", v, mix(X, iso, hs), FS)
for iso, hs, v in [("CHN", ["84", "85"], 23), ("CHN", [f"{i}" for i in range(50, 64)], 14), ("RUS", ["27"], 86), ("BEL", ["27"], 69), ("ARE", ["27"], 65), ("NGA", ["27"], 94), ("NIC", ["27"], 98)]:
    A("s3/s3-import-partners note", f"imports from {iso} in HS{hs[0]}..{hs[-1]} %", v, mix(M, iso, hs), FS)
A("takeaways s3", "Nicaragua BACI import share 2024", 2.7, sM.loc[2024, "NIC"], FS)
# blocs
waemu = ["BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"]
eco_other = ["CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"]
ecowas = waemu + eco_other
A("home/s3/s3-export-destinations-blocs", "WAEMU share 2024", 25.9, sX.loc[2024, [c for c in waemu if c in sX.columns]].sum(), FS)
A("home/s3/s3-export-destinations-blocs", "ECOWAS share 2024", 33.3, sX.loc[2024, [c for c in ecowas if c in sX.columns]].sum(), FS)
A("s3/s3-export-destinations-blocs", "ECOWAS share 2003", 33.7, sX.loc[2003, [c for c in ecowas if c in sX.columns]].sum(), FS)
A("s3/s3-export-destinations-blocs", "ECOWAS import share 2024", 5.5, sM.loc[2024, [c for c in ecowas if c in sM.columns]].sum(), FS)
c = L.chart("s3-export-destinations-blocs"); mx = 0
oth_ssa = [c_ for c_ in ssa if c_ not in ecowas and c_ != "SEN"]
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        cols = waemu if s["name"].startswith("WAEMU") else eco_other if s["name"].startswith("Other ECOWAS") else oth_ssa if s["name"].startswith("Other Sub") else None
        ref = sX.loc[x, [k for k in cols if k in sX.columns]].sum() if cols else 100 - sX.loc[x, [k for k in waemu + eco_other + oth_ssa if k in sX.columns]].sum()
        mx = max(mx, abs(y - ref))
A("s3-export-destinations-blocs data", "all series max abs diff", 0, mx, FS, tol=0.0005)

# ---- HHI and ranks (bilateral totals, all exporters) ----
bil = pd.read_parquet("data/clean/trade_bilateral_totals.parquet")
def hhi_table(year, side):
    k, o = ("exporter_iso3", "importer_iso3") if side == "X" else ("importer_iso3", "exporter_iso3")
    d = bil[bil.year == year].groupby([k, o]).value_kusd.sum()
    tot = d.groupby(level=0).sum()
    sh = d / tot.reindex(d.index.get_level_values(0)).values
    h = (sh ** 2).groupby(level=0).sum()
    n = d[d > 0].groupby(level=0).size()
    return h, tot, n
for side, cid in [("X", "s3-partner-hhi-exports"), ("M", "s3-partner-hhi-imports")]:
    h, tot, n = hhi_table(2024, side)
    hu = h[h.index.isin(eco)]
    A(f"{cid} note", "N ranked 2024", 208, len(hu), FB, tol=0)
    A(f"{cid} note", "BACI codes dropped (not WB)", 18, int((~h.index.isin(eco)).sum()), FB, tol=0, note=",".join(sorted(h.index[~h.index.isin(eco)])))
    shown_h = 0.087 if side == "X" else 0.060
    A(f"home/s3/{cid}", "SEN HHI 2024", shown_h, h["SEN"], FB)
    A(f"s3/{cid}", "1/HHI", 11.5 if side == "X" else 16.7, 1 / h["SEN"], FB)
    g = L.rank(hu, high_best=False); r = L.rank(hu, high_best=False, universe=ssa)
    A(f"s3/{cid}", "SEN rank world", (62, 208) if side == "X" else (19, 208), g, FB)
    A(f"s3/{cid}", "SEN rank SSA", (8, 48) if side == "X" else (1, 48), r, FB)
    A(f"s3/{cid}", "median HHI", 0.126 if side == "X" else 0.125, hu.median(), FB)
    h23, _, _ = hhi_table(2023, side); h23u = h23[h23.index.isin(eco)]
    A(f"{cid} note", "2023 rank world", (78, 208) if side == "X" else (18, 208), L.rank(h23u, high_best=False), FB)
    A(f"{cid} note", "2023 rank SSA", (13, 48) if side == "X" else (2, 48), L.rank(h23u, high_best=False, universe=ssa), FB)
    # series
    c = L.chart(cid); mx = 0
    hs = {y: hhi_table(y, side)[0] for y in range(2003, 2025)}
    for s in c["data"]["series"]:
        for x, y in zip(s["x"], s["y"]):
            mx = max(mx, abs(y - hs[x][s["iso3"]]))
    A(f"{cid} data", "all series max abs diff", 0, mx, FB, tol=0.00005)
    if side == "X":
        hsen = pd.Series({y: hs[y]["SEN"] for y in hs})
        A("s3/s3-partner-hhi-exports", "2013 HHI", 0.056, hsen[2013], FB)
        h13u = hs[2013][hs[2013].index.isin(eco)]
        A("s3/s3-partner-hhi-exports", "2013 rank", (21, 208), L.rank(h13u, high_best=False), FB)
        A("s3/s3-concentration-table", "peak HHI", 0.105, hsen.max(), FB)
        A("s3/s3-concentration-table", "peak year", 2022, int(hsen.idxmax()), FB)
        A("s3/s3-concentration-table", "lowest HHI", 0.055, hsen.min(), FB)
        A("s3/s3-concentration-table", "lowest year", 2015, int(hsen.idxmin()), FB)
        A("s3/s3-concentration-table", "2023 HHI", 0.093, hsen[2023], FB)
# concentration table rows
hX, tX_, nX = hhi_table(2024, "X"); hM, tM_, nM = hhi_table(2024, "M")
d24x = bil[bil.year == 2024].groupby(["exporter_iso3", "importer_iso3"]).value_kusd.sum()
d24m = bil[bil.year == 2024].groupby(["importer_iso3", "exporter_iso3"]).value_kusd.sum()
names = L.meta()["name"].to_dict()
ctb = L.chart("s3-concentration-table")
for row in ctb["data"]["rows"][:4]:
    iso = row[1]
    sx_ = (d24x[iso] / d24x[iso].sum() * 100).sort_values(ascending=False)
    sm_ = (d24m[iso] / d24m[iso].sum() * 100).sort_values(ascending=False)
    A("s3-concentration-table", f"{iso} export HHI", row[3], hX[iso], FB)
    A("s3-concentration-table", f"{iso} top export partner", row[4], names.get(sx_.index[0], sx_.index[0]), FB)
    A("s3-concentration-table", f"{iso} top1 share", row[5], sx_.iloc[0], FB)
    A("s3-concentration-table", f"{iso} top2 share", row[6], sx_.iloc[:2].sum(), FB)
    A("s3-concentration-table", f"{iso} export partners", row[7], int((d24x[iso] > 0).sum()), FB, tol=0)
    gx = L.rank(hX[hX.index.isin(eco)], iso=iso, high_best=False); rx = L.rank(hX[hX.index.isin(eco)], iso=iso, high_best=False, universe=ssa)
    A("s3-concentration-table", f"{iso} export HHI ranks", f"{row[8]} | {row[9]}", f"{gx[0]} of {gx[1]} | {rx[0]} of {rx[1]}", FB)
    A("s3-concentration-table", f"{iso} import HHI", row[10], hM[iso], FB)
    A("s3-concentration-table", f"{iso} top import source", row[11], names.get(sm_.index[0], sm_.index[0]), FB)
    A("s3-concentration-table", f"{iso} top1 import share", row[12], sm_.iloc[0], FB)
    A("s3-concentration-table", f"{iso} import partners", row[13], int((d24m[iso] > 0).sum()), FB, tol=0)
    gm = L.rank(hM[hM.index.isin(eco)], iso=iso, high_best=False); rm = L.rank(hM[hM.index.isin(eco)], iso=iso, high_best=False, universe=ssa)
    A("s3-concentration-table", f"{iso} import HHI ranks", f"{row[14]} | {row[15]}", f"{gm[0]} of {gm[1]} | {rm[0]} of {rm[1]}", FB)
# incompleteness of GHA and MLI
ex_tot = bil.groupby(["year", "exporter_iso3"]).value_kusd.sum()
im_np = bil[bil.value_kusd > 0].groupby(["year", "importer_iso3"]).size()
for iso, pct, a, b in [("GHA", 58, 206, 113), ("MLI", 14, 154, 88)]:
    A("s3/s3-concentration-table", f"{iso} exports 2024 as % of 2023", pct, ex_tot[(2024, iso)] / ex_tot[(2023, iso)] * 100, FB)
    A("s3/s3-concentration-table", f"{iso} import partners 2023->2024", f"{a}->{b}", f"{im_np[(2023, iso)]}->{im_np[(2024, iso)]}", FB)
    A("takeaways s3", f"{iso} exports 2024 $bn", 16.03 if iso == "GHA" else 1.26, ex_tot[(2024, iso)] / 1e6, FB)
    A("takeaways s3", f"{iso} exports 2023 $bn", 27.49 if iso == "GHA" else 8.84, ex_tot[(2023, iso)] / 1e6, FB)
# flag rule: 2024 value or partner count below 2/3 of 2023, among ranked economies with flows both years
def flags(side):
    k = "exporter_iso3" if side == "X" else "importer_iso3"
    v = bil.groupby(["year", k]).value_kusd.sum()
    npart = bil[bil.value_kusd > 0].groupby(["year", k]).size()
    n = 0; base = 0
    for iso in eco:
        if (2023, iso) in v.index and (2024, iso) in v.index:
            base += 1
            if v[(2024, iso)] < 2 / 3 * v[(2023, iso)] or npart.get((2024, iso), 0) < 2 / 3 * npart.get((2023, iso), 0):
                n += 1
    return n, base
fx_, bx_ = flags("X"); fm_, bm_ = flags("M")
A("s3-partner-hhi notes", "flagged exporters", "24 of 208", f"{fx_} of {bx_}", FB)
A("s3-partner-hhi notes", "flagged importers", "30 of 208", f"{fm_} of {bm_}", FB)

# ---- commodity shift peers ----
w2 = pd.read_parquet("data/clean/trade_world_hs2.parquet")
w2 = w2[~w2.is_world_total]
w2["cm"] = w2.hs2.map(pg.commodity_or_manufacture)
cs = L.chart("s3-commodity-shift"); mx = 0
for s in cs["data"]["series"]:
    d = w2[w2.exporter_iso3 == s["iso3"]]
    t = d.groupby("year").export_value_kusd.sum()
    m = d[d.cm == "Manufactures"].groupby("year").export_value_kusd.sum()
    sh = m / t * 100
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - sh.get(x, float("nan"))))
    if s["iso3"] != "SEN":
        A("s3/s3-commodity-shift", f"{s['iso3']} manuf share 2024", {"CIV": 18.7, "GHA": 6.1, "MLI": 19.3}[s["iso3"]], sh[2024], "data/clean/trade_world_hs2.parquet")
        A("s3-commodity-shift", f"{s['iso3']} manuf share 2003", {"CIV": 26.1, "GHA": 14.9, "MLI": 95.3}[s["iso3"]], sh[2003], "data/clean/trade_world_hs2.parquet")
A("s3-commodity-shift data", "all series max abs diff", 0, mx, "data/clean/trade_world_hs2.parquet", tol=0.0005)
dm = w2[w2.exporter_iso3 == "MLI"]
tm3 = dm[dm.year == 2003].export_value_kusd.sum()
A("s3/s3-commodity-shift", "MLI 2003 HS52 share", 84.1, dm[(dm.year == 2003) & (dm.hs2 == "52")].export_value_kusd.sum() / tm3 * 100, "data/clean/trade_world_hs2.parquet")
A("s3/s3-commodity-shift", "MLI 2003 exports $bn", 0.20, tm3 / 1e6, "data/clean/trade_world_hs2.parquet")
A("s3-commodity-shift note", "MLI HS71 2003 %", 0.7, dm[(dm.year == 2003) & (dm.hs2 == "71")].export_value_kusd.sum() / tm3 * 100, "data/clean/trade_world_hs2.parquet")
tm24 = dm[dm.year == 2024].export_value_kusd.sum()
A("s3-commodity-shift note", "MLI HS71 2024 %", 55.8, dm[(dm.year == 2024) & (dm.hs2 == "71")].export_value_kusd.sum() / tm24 * 100, "data/clean/trade_world_hs2.parquet")
# consistency: Senegal manufactures share from hs6 vs world hs2
sw = w2[w2.exporter_iso3 == "SEN"]
shw = sw[sw.cm == "Manufactures"].groupby("year").export_value_kusd.sum() / sw.groupby("year").export_value_kusd.sum() * 100
A("s3 consistency (clean files)", "SEN manuf share hs6 vs world hs2 max gap", 0, (shw.loc[2003:2024] - cmX.loc[2003:2024, "Manufactures"]).abs().max(), "clean", tol=1e-6)
log.save()
