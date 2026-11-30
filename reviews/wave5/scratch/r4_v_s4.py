"""T5.1 r4 verifier, section 4: RCA (BACI clean), PWT endowments (raw xlsx), WDI rents/literacy (raw), LPI (raw)."""
import sys, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s4")
A = log.add
eco, ssa = L.economies(), L.ssa()
F2 = "data/clean/trade_world_hs2.parquet (raw BACI zip not on disk)"
w2 = pd.read_parquet("data/clean/trade_world_hs2.parquet")
wt = w2[w2.is_world_total]; w2 = w2[~w2.is_world_total]
pg = pd.read_csv("config/product_groups.csv", dtype=str).set_index("hs2")
w2["grp"] = w2.hs2.map(pg.broad_group)
# world totals: sum over every BACI exporter; compare with the file's own world-total rows
W = w2.groupby(["year", "hs2"]).export_value_kusd.sum()
WT = W.groupby(level=0).sum()
if len(wt):
    wtt = wt.groupby(["year", "hs2"]).export_value_kusd.sum()
    A("s4 consistency (clean)", "world HS2 totals: sum of exporters vs world-total rows (max rel diff)", 0,
      float(((W.reindex(wtt.index) - wtt).abs() / wtt).max()), F2, tol=1e-9)
C = w2.groupby(["year", "exporter_iso3", "hs2"]).export_value_kusd.sum()
CT = C.groupby(level=[0, 1]).sum()

def rca(year, iso, codes):
    num = C.loc[(year, iso)].reindex(codes).fillna(0).sum() / CT[(year, iso)]
    den = W.loc[year].reindex(codes).fillna(0).sum() / WT[year]
    return num / den

def rca_all(year, codes):
    """RCA of every exporter in year for a set of HS2 codes (0 if not exported)."""
    tot = CT.loc[year]
    sub = C.loc[year]
    num = sub[sub.index.get_level_values(1).isin(codes)].groupby(level=0).sum().reindex(tot.index).fillna(0) / tot
    den = W.loc[year].reindex(codes).fillna(0).sum() / WT[year]
    return num / den

groups = {g: list(pg.index[pg.broad_group == g]) for g in pg.broad_group.unique()}
# ---- broad groups 2023 ----
bg = L.chart("s4-rca-broad-groups"); mx = 0
for s in bg["data"]["series"]:
    for gname, y in zip(s["x"], s["y"]):
        if s["iso3"] == "SSF":
            ssa_ex = [i for i in CT.loc[2023].index if i in ssa]
            num = C.loc[2023][C.loc[2023].index.get_level_values(0).isin(ssa_ex) & C.loc[2023].index.get_level_values(1).isin(groups[gname])].sum() / CT.loc[2023][ssa_ex].sum()
            ref = num / (W.loc[2023].reindex(groups[gname]).fillna(0).sum() / WT[2023])
        else:
            ref = rca(2023, s["iso3"], groups[gname])
        mx += L.match(y, ref) != "match"
A("s4-rca-broad-groups data", "bars outside display rounding", 0, mx, F2, tol=0)
for g, v in [("Fish", 14.9), ("Fuels and mining", 2.3), ("Agriculture and food", 2.2), ("Chemicals", 1.11), ("Manufacturing", 0.23)]:
    A("home/s4/s4-rca-broad-groups", f"SEN {g} RCA 2023", v, rca(2023, "SEN", groups[g]), F2)
for iso, v in [("CIV", 0.33), ("GHA", 0.10), ("MLI", 0.12)]:
    A("s4/s4-rca-broad-groups", f"{iso} Manufacturing RCA 2023", v, rca(2023, iso, groups["Manufacturing"]), F2)
ssa_ex = [i for i in CT.loc[2023].index if i in ssa]
A("s4-rca-broad-groups note", "SSA exporters in BACI 2023", 48, len(ssa_ex), F2, tol=0)
num = C.loc[2023][C.loc[2023].index.get_level_values(0).isin(ssa_ex) & C.loc[2023].index.get_level_values(1).isin(groups["Manufacturing"])].sum() / CT.loc[2023][ssa_ex].sum()
A("s4/s4-rca-broad-groups", "SSA Manufacturing RCA 2023", 0.37, num / (W.loc[2023].reindex(groups["Manufacturing"]).sum() / WT[2023]), F2)
for k, v in [("61", 0.06), ("62", 0.06), ("64", 0.19)]:
    A("home/s4/s4-rca-broad-groups", f"SEN HS{k} RCA 2023", v, rca(2023, "SEN", [k]), F2)
A("s4/s4-rca-broad-groups", "HS61+62+64 share of SEN exports 2023 %", 0.3, C.loc[(2023, "SEN")].reindex(["61", "62", "64"]).fillna(0).sum() / CT[(2023, "SEN")] * 100, F2)
# ---- trend ----
tr = L.chart("s4-rca-senegal-trend"); mx = 0
for s in tr["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        ref = rca(x, "SEN", groups[s["name"]])
        mx = max(mx, abs(y - ref) / ref)
A("s4-rca-senegal-trend data", "all series max rel diff (2 decimals)", 0, mx, F2, tol=0.03)
for g, a, b in [("Fuels and mining", 1.3, 2.3), ("Chemicals", 0.88, 1.11), ("Fish", 26.6, 14.9), ("Agriculture and food", 3.1, 2.2), ("Manufacturing", 0.35, 0.23)]:
    A("s4/s4-rca-senegal-trend", f"{g} 2013", a, rca(2013, "SEN", groups[g]), F2)
    A("s4/s4-rca-senegal-trend", f"{g} 2023", b, rca(2023, "SEN", groups[g]), F2)
A("s4/s4-rca-senegal-trend", "Fuels and mining 2024", 2.83, rca(2024, "SEN", groups["Fuels and mining"]), F2)
A("s4/s4-rca-senegal-trend", "Fish 2024", 10.98, rca(2024, "SEN", groups["Fish"]), F2)
# ---- chapter-level ----
def chap(year, iso="SEN"):
    out = {}
    for k in C.loc[(year, iso)].index:
        out[k] = rca(year, iso, [k])
    return pd.Series(out)
c23, c13, c24, c14 = chap(2023), chap(2013), chap(2024), chap(2014)
sh = lambda y, k: C.loc[(y, "SEN")].get(k, 0) / CT[(y, "SEN")] * 100
A("s4/s4-rca-heatmap", "HS27 RCA 2023", 1.3, c23["27"], F2)
A("s4/s4-rca-heatmap", "HS27 share 2023", 19, sh(2023, "27"), F2)
A("s4/s4-rca-heatmap", "HS71 RCA 2023", 4.3, c23["71"], F2)
A("s4/s4-rca-heatmap", "HS71 share 2023", 18, sh(2023, "71"), F2)
A("s4/s4-rca-heatmap", "HS03 share 2023", 9, sh(2023, "03"), F2)
A("s4/s4-rca-heatmap", "HS28 RCA 2023", 9.8, c23["28"], F2)
A("s4/s4-rca-heatmap", "HS28 share 2023", 8, sh(2023, "28"), F2)
for iso, k, r_, s_ in [("CIV", "18", 109, 29), ("GHA", "18", 28, 8), ("MLI", "71", 21, 87)]:
    A("s4/s4-rca-heatmap", f"{iso} HS{k} RCA 2023", r_, rca(2023, iso, [k]), F2)
    A("s4/s4-rca-heatmap", f"{iso} HS{k} share 2023", s_, C.loc[(2023, iso)].get(k, 0) / CT[(2023, iso)] * 100, F2)
mach = [(iso, k, rca(2023, iso, [k])) for iso in ("SEN", "CIV", "GHA", "MLI") for k in ("84", "85", "87")]
A("s4/s4-rca-heatmap", "none of 4 has RCA>=1 in HS84/85/87", "True", str(all(v < 1 for _, _, v in mach)), F2)
# heatmap frames
hm = L.chart("s4-rca-heatmap"); isos = ["SEN", "CIV", "GHA", "MLI"]; mx = 0; nchk = 0
for yr, frame in hm["data"]["frames"].items():
    for i, ylab in enumerate(hm["data"]["y"]):
        k = ylab.split()[1]
        for j, iso in enumerate(isos):
            ref = min(5.0, rca(int(yr), iso, [k]))
            v = frame[i][j]
            mx += L.match(v, ref) != "match"; nchk += 1
A("s4-rca-heatmap data", f"cells outside display rounding (of {nchk})", 0, mx, F2, tol=0)
# top5 2024
t5 = L.chart("s4-top5-rca")
top = c24.sort_values(ascending=False).head(5)
A("home/s4/s4-top5-rca", "top5 chapters 2024", ",".join(r[1].split()[1] for r in t5["data"]["rows"]), ",".join(top.index), F2)
uni = set(i for i in CT.loc[2024].index if i in eco)
A("s4-top5-rca note", "WB economies exporting in 2024", 208, len(uni), F2, tol=0)
for row in t5["data"]["rows"]:
    k = row[1].split()[1]
    A("s4-top5-rca", f"HS{k} RCA 2024", row[2], c24[k], F2)
    A("s4-top5-rca", f"HS{k} RCA 2023", row[3], c23.get(k, 0), F2)
    A("s4-top5-rca", f"HS{k} RCA 2014", row[4], c14.get(k, 0), F2)
    A("s4-top5-rca", f"HS{k} share 2024", row[5], sh(2024, k), F2)
    ra = rca_all(2024, [k])
    g = L.rank(ra, universe=uni); r = L.rank(ra, universe=uni & ssa)
    A("home/s4/s4-top5-rca", f"HS{k} world rank", row[6], f"{g[0]} of {g[1]}", F2)
    A("home/s4/s4-top5-rca", f"HS{k} SSA rank", row[7], f"{r[0]} of {r[1]}", F2)
A("s4/s4-top5-rca", "top5 share of 2024 exports %", 25, sum(sh(2024, k) for k in top.index), F2)
A("s4/s4-top5-rca", "HS28 share 2024 %", 6.7, sh(2024, "28"), F2)
# top5 peers 2023
tp = L.chart("s4-top5-peers")
nm = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}
for row in tp["data"]["rows"]:
    iso = nm[row[0]]; k = row[2].split()[1]
    cc = chap(2023, iso).sort_values(ascending=False)
    A("s4-top5-peers", f"{iso} rank {row[1]} chapter", k, cc.index[row[1] - 1], F2)
    A("s4-top5-peers", f"{iso} HS{k} RCA", row[3], cc[k], F2)
    A("s4-top5-peers", f"{iso} HS{k} share", row[4], C.loc[(2023, iso)].get(k, 0) / CT[(2023, iso)] * 100, F2)
A("s4/s4-top5-peers", "GHA gold share 2023 %", 57.0, C.loc[(2023, "GHA")].get("71", 0) / CT[(2023, "GHA")] * 100, F2)
A("s4/s4-top5-peers", "MLI gold share 2023 %", 86.9, C.loc[(2023, "MLI")].get("71", 0) / CT[(2023, "MLI")] * 100, F2)
# shift table
st = L.chart("s4-rca-shift-table")
for row in st["data"]["rows"]:
    k = row[0].split()[1]
    A("s4-rca-shift-table", f"HS{k} RCA 2013", row[1], c13.get(k, 0), F2)
    A("s4-rca-shift-table", f"HS{k} RCA 2023", row[2], c23.get(k, 0), F2)
    A("s4-rca-shift-table", f"HS{k} RCA 2024", row[3], c24.get(k, 0), F2)
    A("s4-rca-shift-table", f"HS{k} share 2023", row[4], sh(2023, k), F2)
    a, b = c13.get(k, 0), c23.get(k, 0)
    d = "New advantage" if a <= 1 < b else "Advantage lost" if b <= 1 < a else "Rising" if b >= 1.25 * a else "Falling" if b <= 0.8 * a else "Stable"
    A("s4-rca-shift-table", f"HS{k} direction", row[5], d, F2)
for y, n, cov in [(2013, 30, 83), (2023, 27, 91), (2024, 23, 89)]:
    cc = chap(y)
    above = cc[cc > 1]
    A("s4/s4-rca-shift-table", f"chapters RCA>1 {y}", n, len(above), F2, tol=0)
    A("s4/s4-rca-shift-table", f"coverage {y} %", cov, sum(sh(y, k) for k in above.index), F2)
new = sorted(k for k in c23.index if c23[k] > 1 and c13.get(k, 0) <= 1 and max(sh(2013, k), sh(2023, k), sh(2024, k)) >= 0.5)
lost = sorted(k for k in c13.index if c13[k] > 1 and c23.get(k, 0) <= 1 and max(sh(2013, k), sh(2023, k), sh(2024, k)) >= 0.5)
A("s4/s4-rca-shift-table", "new advantages since 2013", "26,27,69", ",".join(new), F2)
A("s4/s4-rca-shift-table", "lost advantages", "10,15,41,89", ",".join(lost), F2)
A("s4/s4-rca-shift-table", "HS69 share 2023 %", 0.6, sh(2023, "69"), F2)
# chapter detail (HS4)
h4 = pd.read_parquet("data/clean/trade_world_hs4.parquet")
h4 = h4[(~h4.is_world_total) & (h4.exporter_iso3 == "SEN")]
cd = L.chart("s4-chapter-detail")
for row in cd["data"]["rows"]:
    k = row[0].split()[1]
    d = h4[(h4.year == 2023) & (h4.hs2 == k)].groupby("hs4").export_value_kusd.sum()
    A("s4-chapter-detail", f"HS{k} RCA 2023", row[1], c23[k], F2)
    A("s4-chapter-detail", f"HS{k} share 2023", row[2], sh(2023, k), F2)
    A("s4-chapter-detail", f"HS{k} leading heading", row[3].split()[1], d.idxmax(), "data/clean/trade_world_hs4.parquet")
    A("s4-chapter-detail", f"HS{k} heading share of chapter", row[4], d.max() / d.sum() * 100, "data/clean/trade_world_hs4.parquet")
sen6 = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
x6 = sen6[(sen6.flow == "export") & (sen6.year == 2023) & (sen6.hs4 == "6704")].groupby("hs6").value_kusd.sum()
A("s4/s4-chapter-detail", "largest HS6 in 6704 (2023)", "670419", x6.idxmax(), "data/clean/trade_sen_hs6.parquet")
chem23 = h4[(h4.year == 2023) & (h4.hs2.isin(groups["Chemicals"]))].export_value_kusd.sum()
pa23 = h4[(h4.year == 2023) & (h4.hs4 == "2809")].export_value_kusd.sum()
A("takeaways s4 (4.1)", "phosphoric acid % of chemical exports 2023", 73, pa23 / chem23 * 100, "data/clean/trade_world_hs4.parquet")
# fuels effect
fs = C.loc[(2024, "SEN")].get("27", 0) / CT[(2024, "SEN")]; fw = W.loc[(2024, "27")] / WT[2024]
fs3 = C.loc[(2023, "SEN")].get("27", 0) / CT[(2023, "SEN")]; fw3 = W.loc[(2023, "27")] / WT[2023]
A("s4/s4-rca-fuels-effect", "SEN fuel share 2024 %", 31.0, fs * 100, F2)
A("s4/s4-rca-fuels-effect", "world fuel share 2024 %", 13.1, fw * 100, F2)
A("s4/s4-rca-fuels-effect", "factor 2024", 0.79, (1 - fs) / (1 - fw), F2)
A("s4/s4-rca-fuels-effect", "factor 2023", 0.95, (1 - fs3) / (1 - fw3), F2)
A("s4/s4-rca-fuels-effect", "cut 2024 %", 21, (1 - (1 - fs) / (1 - fw)) * 100, F2)
A("s4/s4-rca-fuels-effect", "cut 2023 %", 5, (1 - (1 - fs3) / (1 - fw3)) * 100, F2)
A("s4/s4-rca-fuels-effect", "non-fuel exports 2023 $m", 4866, (CT[(2023, "SEN")] - C.loc[(2023, "SEN")].get("27", 0)) / 1e3, F2)
A("s4/s4-rca-fuels-effect", "non-fuel exports 2024 $m", 4709, (CT[(2024, "SEN")] - C.loc[(2024, "SEN")].get("27", 0)) / 1e3, F2)
cr = h4[(h4.hs4 == "2709")].groupby("year").export_value_kusd.sum() / 1e3
A("s4/s4-fuel-share", "crude exports 2024 $m", 919, cr[2024], "data/clean/trade_world_hs4.parquet")
A("s4/s4-fuel-share", "crude exports 2023 $m", 18, cr[2023], "data/clean/trade_world_hs4.parquet")
A("s4/s4-rca-fuels-effect", "refined share 2024 %", 17.2, h4[(h4.year == 2024) & (h4.hs4 == "2710")].export_value_kusd.sum() / CT[(2024, "SEN")] * 100, "trade_world_hs4")
fe = L.chart("s4-rca-fuels-effect")
for s in fe["data"]["series"]:
    removed = s["name"].startswith("Fuels")
    for lab, y in zip(s["x"], s["y"]):
        k = lab.split()[1]
        ref = c24[k] * ((1 - fw) / (1 - fs) if removed else 1)
        A("s4-rca-fuels-effect data", f"HS{k} {'ex-fuel' if removed else 'all'}", y, ref, F2)
# fuel share chart + ranks
fsc = L.chart("s4-fuel-share"); mx = 0
for s in fsc["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if s["iso3"] == "WLD":
            ref = W.loc[(x, "27")] / WT[x] * 100
        elif s["iso3"] == "SSF":
            ex_ = [i for i in CT.loc[x].index if i in ssa]
            ref = C.loc[x][C.loc[x].index.get_level_values(0).isin(ex_) & (C.loc[x].index.get_level_values(1) == "27")].sum() / CT.loc[x][ex_].sum() * 100
        else:
            ref = C.loc[(x, s["iso3"])].get("27", 0) / CT[(x, s["iso3"])] * 100 if (x, s["iso3"]) in CT.index else float("nan")
        if y is not None:
            mx = max(mx, abs(y - ref))
A("s4-fuel-share data", "all series max abs diff (1 decimal)", 0, mx, F2, tol=0.051)
fsh = rca_all(2024, ["27"]) * (W.loc[(2024, "27")] / WT[2024]) * 100  # = fuel share of each exporter
fsh_u = fsh[fsh.index.isin(uni)]
A("home/s4/s4-endowments-table", "fuel share rank world 2024", (40, 208), L.rank(fsh_u), F2)
A("home/s4/s4-endowments-table", "fuel share rank SSA 2024", (10, 48), L.rank(fsh_u, universe=ssa), F2)
for iso, v in [("CIV", 12.3), ("GHA", 26.5), ("MLI", 10.1)]:
    A("s4/s4-endowments-table", f"{iso} fuel share 2024", v, fsh[iso], F2)
A("s4/s4-endowments-table", "SSA median fuel share 2024", 4.2, fsh_u[fsh_u.index.isin(ssa)].median(), F2)
A("s4-endowments-table", "world median fuel share 2024", 5.1, fsh_u.median(), F2)
# labour test
lab = ["61", "62", "64"]
lt = L.chart("s4-labour-rca-lpi")
for s in lt["data"]["series"]:
    for xl, y in zip(s["x"], s["y"]):
        codes = lab if "together" in xl else [xl.split()[1].strip(",")]
        A("s4-labour-rca-lpi data", f"{s['iso3']} {xl[:12]}", y, rca(2023, s["iso3"], codes), F2)
uni23 = set(i for i in CT.loc[2023].index if i in eco)
ra = rca_all(2023, lab)
for iso, v in [("SEN", 121), ("CIV", 114), ("GHA", 131), ("MLI", 182), ("BGD", 1), ("VNM", 15)]:
    A("s4/s4-labour-rca-lpi", f"{iso} combined RCA world rank", v, L.rank(ra, iso=iso, universe=uni23)[0], F2, note=f"N={L.rank(ra, iso=iso, universe=uni23)[1]}")
A("s4/s4-labour-rca-lpi", "SEN combined RCA SSA rank", (16, 48), L.rank(ra, universe=uni23 & ssa), F2)
# LPI ranks for the six
def apijson(path, name2iso={"Congo, Dem. Rep.": "COD", "Serbia": "SRB", "Taiwan, China": "TWN", "Yemen, Rep.": "YEM", "Timor-Leste": "TLS"}):
    d = json.load(open(path))[1]
    rows = [(x["countryiso3code"] or name2iso.get(x["country"]["value"], ""), int(x["date"]), x["value"]) for x in d if x["value"] is not None]
    df = pd.DataFrame(rows, columns=["iso3", "year", "v"]); df = df[df.iso3 != ""]
    return df.pivot_table(index="iso3", columns="year", values="v", aggfunc="first")
lp = apijson("data/raw/lpi/LP.LPI.OVRL.XQ_source66.json")
flp = "data/raw/lpi/LP.LPI.OVRL.XQ_source66.json"
for iso, v in [("SEN", 141), ("CIV", 50), ("GHA", 106), ("MLI", 96), ("BGD", 100), ("VNM", 39)]:
    A("s4/s4-labour-rca-lpi", f"{iso} LPI 2018 rank", f"{v} of 160", "%d of %d" % L.rank(lp[2018], iso=iso), flp)
for iso, v in [("GHA", 97), ("MLI", 88), ("BGD", 88), ("VNM", 43)]:
    A("s4/s4-labour-rca-lpi", f"{iso} LPI 2023 rank", f"{v} of 139", "%d of %d" % L.rank(lp[2023], iso=iso), flp)

# ---- PWT ----
P = pd.read_excel("data/raw/pwt/pwt110.xlsx", sheet_name="Data")
FP = "data/raw/pwt/pwt110.xlsx"
p23 = P[P.year == 2023].set_index("countrycode")
pu = p23[p23.index.isin(eco)]
kpw = (pu.cn / pu.emp).dropna()
A("s4-capital-per-worker note", "WB economies with 2023 cn/emp", 173, len(kpw), FP, tol=0)
A("home/s4/s4-capital-per-worker", "SEN capital per worker 2023", 39760, kpw["SEN"], FP, tol=0.5)
for iso, v in [("CIV", 40246), ("GHA", 46135), ("MLI", 13542)]:
    A("s4/s4-capital-per-worker", f"{iso} capital per worker", v, kpw[iso], FP, tol=0.5)
A("s4/s4-capital-per-worker", "world median", 199425, kpw.median(), FP, tol=0.5)
A("s4/s4-capital-per-worker", "SSA median", 35283, kpw[kpw.index.isin(ssa)].median(), FP, tol=0.5)
A("s4/s4-capital-per-worker", "x world median", 0.20, kpw["SEN"] / kpw.median(), FP)
A("s4/s4-capital-per-worker", "x SSA median", 1.13, kpw["SEN"] / kpw[kpw.index.isin(ssa)].median(), FP)
A("home/s4/s4-capital-per-worker", "rank world", (145, 173), L.rank(kpw), FP)
A("home/s4/s4-capital-per-worker", "rank SSA", (21, 45), L.rank(kpw, universe=ssa), FP)
cpw = L.chart("s4-capital-per-worker")
for s in cpw["data"]["series"]:
    if s["iso3"] not in ("SSF", "WLD"):
        A("s4-capital-per-worker data", s["iso3"], s["y"][0], kpw[s["iso3"]], FP, tol=0.5)
p03 = P[P.year == 2003].set_index("countrycode")
gk = (p23.rnna / p23.emp) / (p03.rnna / p03.emp) * 100 - 100
for iso, v in [("SEN", 69), ("CIV", 101), ("GHA", 42), ("MLI", 166)]:
    A("s4/s4-capital-per-worker-trend", f"{iso} growth 2003-2023 %", v, gk[iso], FP)
ct_ = L.chart("s4-capital-per-worker-trend"); mx = 0
for s in ct_["data"]["series"]:
    base = P[(P.countrycode == s["iso3"]) & (P.year == 2003)]
    b = float(base.rnna.iloc[0] / base.emp.iloc[0])
    for x, y in zip(s["x"], s["y"]):
        r_ = P[(P.countrycode == s["iso3"]) & (P.year == x)]
        mx = max(mx, abs(y - float(r_.rnna.iloc[0] / r_.emp.iloc[0]) / b * 100))
A("s4-capital-per-worker-trend data", "all series max abs diff", 0, mx, FP, tol=0.051)
# abundance ratios
base = pu.dropna(subset=["emp", "cn", "cgdpo"])
A("s4-abundance-ratios note", "world economies (emp, cn, cgdpo)", 173, len(base), FP, tol=0)
lr = (base.emp / base.emp.sum()) / (base.cgdpo / base.cgdpo.sum())
kr = (base.cn / base.cn.sum()) / (base.cgdpo / base.cgdpo.sum())
bh = base.dropna(subset=["hc"])
A("s4-abundance-ratios note", "world economies with hc", 143, len(bh), FP, tol=0, note="chart note says 143, takeaways/table say 144 for hc rank")
hr = ((bh.hc * bh.emp) / (bh.hc * bh.emp).sum()) / (bh.cgdpo / bh.cgdpo.sum())
hr_alt = ((bh.hc * bh.emp) / (bh.hc * bh.emp).sum()) / (bh.cgdpo / base.cgdpo.sum())
ab = L.chart("s4-abundance-ratios")
for s in ab["data"]["series"]:
    iso = s["iso3"]
    if iso == "SSF":
        sb = base[base.index.isin(ssa)]; sbh = bh[bh.index.isin(ssa)]
        refs = [(sb.emp.sum() / base.emp.sum()) / (sb.cgdpo.sum() / base.cgdpo.sum()),
                (sb.cn.sum() / base.cn.sum()) / (sb.cgdpo.sum() / base.cgdpo.sum()),
                ((sbh.hc * sbh.emp).sum() / (bh.hc * bh.emp).sum()) / (sbh.cgdpo.sum() / bh.cgdpo.sum())]
    else:
        refs = [lr.get(iso), kr.get(iso), hr.get(iso)]
    for lab_, y, ref in zip(s["x"], s["y"], refs):
        if y is None:
            A("s4-abundance-ratios data", f"{iso} {lab_[:12]}", "None", "None" if ref is None or (isinstance(ref, float) and math.isnan(ref)) else ref, FP)
        else:
            A("s4-abundance-ratios data", f"{iso} {lab_[:12]}", y, ref, FP)
A("home/s4/s4-abundance-ratios", "SEN labour ratio", 4.5, lr["SEN"], FP)
A("home/s4/s4-abundance-ratios", "SEN capital ratio", 0.84, kr["SEN"], FP)
A("s4/s4-abundance-ratios", "SEN hc ratio", 2.9, hr["SEN"], FP)
for iso, v in [("BGD", 2.5), ("VNM", 1.9)]:
    A("s4-labour-rca-lpi note", f"{iso} labour ratio", v, lr[iso], FP)
# human capital index
hc = pu.hc.dropna()
A("s4/s4-endowments-table", "SEN hc", 1.72, hc["SEN"], FP)
for iso, v in [("CIV", 1.74), ("GHA", 2.66), ("MLI", 1.48)]:
    A("s4-endowments-table", f"{iso} hc", v, hc[iso], FP)
A("s4/s4-endowments-table", "hc world median", 2.86, hc.median(), FP)
A("s4-endowments-table", "hc SSA median", 1.91, hc[hc.index.isin(ssa)].median(), FP)
A("s4/s4-endowments-table", "hc rank world", (134, 144), L.rank(hc), FP)
A("s4/s4-endowments-table", "hc rank SSA", (27, 37), L.rank(hc, universe=ssa), FP)
# ---- WDI rents and literacy ----
rt, frt = L.wdi_wide("NY.GDP.TOTL.RT.ZS")
A("home?/s4/s4-resource-rents", "SEN rents 2021", 4.4, rt.loc["SEN", 2021], frt)
for iso, v in [("CIV", 4.7), ("GHA", 13.3), ("MLI", 18.4), ("SSF", 10.0), ("WLD", 3.1)]:
    A("s4/s4-resource-rents", f"{iso} rents 2021", v, rt.loc[iso, 2021], frt)
A("home/s4/s4-resource-rents", "rents rank world", (73, 197), L.rank(rt[2021], universe=eco), frt)
A("home/s4/s4-resource-rents", "rents rank SSA", (33, 46), L.rank(rt[2021], universe=ssa), frt)
A("s4/s4-resource-rents", "SEN rents last year", 2021, int(rt.loc["SEN"].dropna().index.max()), frt)
for ind, v in [("NY.GDP.MINR.RT.ZS", 2.9), ("NY.GDP.FRST.RT.ZS", 1.5), ("NY.GDP.NGAS.RT.ZS", 0.0026), ("NY.GDP.PETR.RT.ZS", 0.0)]:
    w, f = L.wdi_wide(ind)
    A("s4/s4-resource-rents", f"{ind} SEN 2021", v, w.loc["SEN", 2021], f)
rr = L.chart("s4-resource-rents"); mx = 0
for s in rr["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - rt.loc[s["iso3"], x]))
A("s4-resource-rents data", "all series max abs diff (1 decimal)", 0, mx, frt, tol=0.051)
lit, flit = L.wdi_wide("SE.ADT.LITR.ZS")
sub = lit.loc[:, [c for c in lit.columns if c >= 2016]]
latest = sub.ffill(axis=1).iloc[:, -1]
A("s4/s4-endowments-table", "literacy rank world (latest from 2016)", (110, 119), L.rank(latest, universe=eco), flit)
A("s4/s4-endowments-table", "literacy rank SSA", (31, 39), L.rank(latest, universe=ssa), flit)
for iso, v, y in [("SEN", 50, 2023), ("CIV", 50, 2021), ("GHA", 76, 2021), ("MLI", 36, 2024), ("SSF", 69, 2024), ("WLD", 88, 2024)]:
    ly = int(lit.loc[iso].dropna().index.max())
    A("s4-endowments-table", f"{iso} literacy latest ({y})", f"{v} ({y})", f"{L.r1(lit.loc[iso, ly], 0):.0f} ({ly})", flit, note=f"raw {lit.loc[iso, ly]:.2f}")
log.save()
