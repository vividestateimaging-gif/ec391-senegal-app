"""Section 3: independent re-derivation from data/raw (WDI CSVs, BACI raw via our own aggregate of the raw zip,
UN Comtrade preview JSONs, Comtrade HS 2002 reference, ANSD bulletin, BCEAO chronology)."""
import sys, os, json, zipfile, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
from r3_docs import find

R = Results("s3")
ECON = economies(); SSA = ssa(); M = meta(); AGG = set(M.loc[M.is_agg, "iso3"])

def W(code):
    return wdi(code).pivot(index="iso3", columns="year", values="value")
def fp(code):
    return wdi_path(code).replace(ROOT + "/", "")
def num(s):
    return float(str(s).replace(",", ""))
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def sdict(c, name):
    for s in c["data"]["series"]:
        if s["name"] == name:
            return dict(zip(s["x"], s["y"]))
    raise KeyError(name)
def rows_of(c):
    return c["data"]["rows"]

# =============================================================== WDI: openness
trd = W("NE.TRD.GNFS.ZS"); F = fp("NE.TRD.GNFS.ZS")
c = chart("s3-openness")
for s in c["data"]["series"]:
    R.ser("s3-openness", s["name"], dict(zip(s["x"], s["y"])), trd.loc[s["iso3"]].to_dict(), F)
R.num("s3-openness / s3.md / home", "SEN 2025", 71.1, trd.loc["SEN", 2025], F)
R.num("s3-openness / s3.md", "SEN 2003", 50.8, trd.loc["SEN", 2003], F)
pk = trd.loc["SEN", 2003:2025].idxmax()
R.add("s3.md", "Peak 79.4% in 2022", "79.4 in 2022", f"{round(trd.loc['SEN', pk], 1)} in {pk}", F, "match" if pk == 2022 and round(trd.loc["SEN", pk], 1) == 79.4 else "MISMATCH")
R.num("s3-openness / s3.md", "SEN avg 2011-2024", 63.1, trd.loc["SEN", 2011:2024].mean(), F)
R.num("s3-openness / s3.md", "SSF avg 2011-2024", 57.8, trd.loc["SSF", 2011:2024].mean(), F)
ssf_years = [int(y) for y in trd.loc["SSF", 2003:2025].dropna().index]
R.add("s3-openness note", "SSF has values only 2011-2024 within 2003-2025 (14 years)", "2011-2024, 14", f"{min(ssf_years)}-{max(ssf_years)}, {len(ssf_years)}", F, "match" if (min(ssf_years), max(ssf_years), len(ssf_years)) == (2011, 2024, 14) else "MISMATCH")
v24 = {k: v for k, v in trd[2024].dropna().items() if k in ECON}
v25 = {k: v for k, v in trd[2025].dropna().items() if k in ECON}
R.add("s3-openness note", "2024 is the latest year with >= 160 economies", "2024", f"2024: {len(v24)}, 2025: {len(v25)}", F, "match" if len(v24) >= 160 and len(v25) < 160 else "MISMATCH")
c = chart("s3-openness-rank")
for row in rows_of(c):
    iso = row[1]
    if iso in ("SEN", "CIV", "GHA", "MLI"):
        R.num(f"s3-openness-rank {iso}", "value 2024", row[3], trd.loc[iso, 2024], F)
        r, n = rank_of(v24, iso); R.rank(f"s3-openness-rank {iso}", "global", *rk(row[4]), r, n, F)
        r, n = rank_of(v24, iso, universe=SSA); R.rank(f"s3-openness-rank {iso}", "SSA", *rk(row[5]), r, n, F)
    elif iso == "SSF":
        R.num("s3-openness-rank SSF", "aggregate 2024", row[3], trd.loc["SSF", 2024], F)
    elif "all ranked" in row[0]:
        R.num("s3-openness-rank / s3.md", "median all ranked 2024", row[3], float(np.median(list(v24.values()))), F)
    elif "Sub-Saharan economies" in row[0]:
        R.num("s3-openness-rank / s3.md", "median SSA 2024", row[3], float(np.median([v for k, v in v24.items() if k in SSA])), F)
rr = c["rank"] if "rank" in c else chart("s3-openness")["rank"]
r, n = rank_of(v24, "SEN"); R.rank("s3-openness rank field / home", "global", rr["global"], rr["global_n"], r, n, F)
r, n = rank_of(v24, "SEN", universe=SSA); R.rank("s3-openness rank field / home", "SSA", rr["regional"], rr["regional_n"], r, n, F)

ex_ = W("NE.EXP.GNFS.ZS"); im_ = W("NE.IMP.GNFS.ZS")
c = chart("s3-exports-imports-gdp")
for s in c["data"]["series"]:
    src = ex_ if "exports" in s["name"] else im_
    R.ser("s3-exports-imports-gdp", s["name"], dict(zip(s["x"], s["y"])), src.loc[s["iso3"]].to_dict(), fp("NE.EXP.GNFS.ZS" if "exports" in s["name"] else "NE.IMP.GNFS.ZS"))
R.num("s3-exports-imports-gdp / s3.md", "imports 2025", 38.6, im_.loc["SEN", 2025], fp("NE.IMP.GNFS.ZS"))
R.num("s3-exports-imports-gdp / s3.md", "exports 2025", 32.5, ex_.loc["SEN", 2025], fp("NE.EXP.GNFS.ZS"))
R.num("s3-exports-imports-gdp / s3.md", "gap 2025", 6.1, im_.loc["SEN", 2025] - ex_.loc["SEN", 2025], fp("NE.IMP.GNFS.ZS"))

# =============================================================== WDI: balances
bx = W("BX.GSR.MRCH.CD"); bm = W("BM.GSR.MRCH.CD"); bn = W("BN.GSR.MRCH.CD"); gdp = W("NY.GDP.MKTP.CD")
sx = W("BX.GSR.NFSV.CD"); sm = W("BM.GSR.NFSV.CD"); ca = W("BN.CAB.XOKA.GD.ZS"); gns = W("BN.GSR.GNFS.CD")
c = chart("s3-goods-balance")
R.ser("s3-goods-balance", "Goods exports bn", sdict(c, "Goods exports"), (bx.loc["SEN"] / 1e9).to_dict(), fp("BX.GSR.MRCH.CD"))
R.ser("s3-goods-balance", "Goods imports bn", sdict(c, "Goods imports"), (bm.loc["SEN"] / 1e9).to_dict(), fp("BM.GSR.MRCH.CD"))
R.ser("s3-goods-balance", "Goods balance bn (BX - BM)", sdict(c, "Goods balance (exports minus imports)"), ((bx.loc["SEN"] - bm.loc["SEN"]) / 1e9).to_dict(), fp("BX.GSR.MRCH.CD"))
R.ser("s3-goods-balance", "Goods balance bn vs BN.GSR.MRCH.CD", sdict(c, "Goods balance (exports minus imports)"), (bn.loc["SEN"] / 1e9).to_dict(), fp("BN.GSR.MRCH.CD"))
gb = (bx.loc["SEN"] - bm.loc["SEN"]).loc[2003:2023]
R.add("s3-goods-balance / s3.md / home", "Goods deficit in every year 2003-2023 (21 years)", "21 of 21", f"{int((gb < 0).sum())} of {int(gb.notna().sum())}", fp("BX.GSR.MRCH.CD"), "match" if (gb < 0).sum() == 21 and gb.notna().sum() == 21 else "MISMATCH")
R.num("s3-goods-balance / s3.md", "goods exports 2023 bn", 5.5, bx.loc["SEN", 2023] / 1e9, fp("BX.GSR.MRCH.CD"))
R.num("s3-goods-balance / s3.md", "goods imports 2023 bn", 10.8, bm.loc["SEN", 2023] / 1e9, fp("BM.GSR.MRCH.CD"))
R.num("s3-goods-balance / s3.md", "goods gap 2023 bn", 5.3, -gb.loc[2023] / 1e9, fp("BX.GSR.MRCH.CD"))
R.num("s3-goods-balance / s3.md / home", "goods deficit 2023 % GDP (BN.GSR.MRCH.CD / WDI GDP)", -17.3, bn.loc["SEN", 2023] / gdp.loc["SEN", 2023] * 100, fp("BN.GSR.MRCH.CD"))
R.add("s3-goods-balance note", "Widest dollar gap in 2023", "2023", str(int(gb.idxmin())), fp("BX.GSR.MRCH.CD"), "match" if int(gb.idxmin()) == 2023 else "MISMATCH")
gpct = (bn.loc["SEN"] / gdp.loc["SEN"] * 100).loc[2003:2023]
R.add("s3-goods-balance note / s3.md", "Widest % GDP in 2008 at 20.2%", "2008, -20.2", f"{int(gpct.idxmin())}, {round(gpct.min(), 1)}", fp("BN.GSR.MRCH.CD"), "match" if int(gpct.idxmin()) == 2008 and round(gpct.min(), 1) == -20.2 else "MISMATCH")
R.num("s3-goods-balance / s3.md", "exports 2023/2003", 4.4, bx.loc["SEN", 2023] / bx.loc["SEN", 2003], fp("BX.GSR.MRCH.CD"))
R.num("s3-goods-balance / s3.md", "imports 2023/2003", 5.3, bm.loc["SEN", 2023] / bm.loc["SEN", 2003], fp("BM.GSR.MRCH.CD"))
c = chart("s3-goods-balance-peers")
for s in c["data"]["series"]:
    R.ser("s3-goods-balance-peers", s["name"], dict(zip(s["x"], s["y"])), (bn.loc[s["iso3"]] / gdp.loc[s["iso3"]] * 100).to_dict(), fp("BN.GSR.MRCH.CD"))
for iso, y, v in [("CIV", 2024, 6.3), ("GHA", 2025, 12.1), ("MLI", 2024, 0.0)]:
    R.num("s3-goods-balance-peers / s3.md", f"{iso} {y}", v, bn.loc[iso, y] / gdp.loc[iso, y] * 100, fp("BN.GSR.MRCH.CD"))
    last = int((bn.loc[iso] / gdp.loc[iso]).dropna().index.max())
    R.num("s3-goods-balance-peers / s3.md", f"{iso} latest year", y, last, fp("BN.GSR.MRCH.CD"))
c = chart("s3-services-balance")
R.ser("s3-services-balance", "Services exports bn", sdict(c, "Services exports"), (sx.loc["SEN"] / 1e9).to_dict(), fp("BX.GSR.NFSV.CD"))
R.ser("s3-services-balance", "Services imports bn", sdict(c, "Services imports"), (sm.loc["SEN"] / 1e9).to_dict(), fp("BM.GSR.NFSV.CD"))
R.ser("s3-services-balance", "Services balance bn", sdict(c, "Services balance (exports minus imports)"), ((sx.loc["SEN"] - sm.loc["SEN"]) / 1e9).to_dict(), fp("BX.GSR.NFSV.CD"))
sb = (sx.loc["SEN"] - sm.loc["SEN"]).loc[2003:2023]
R.num("s3-services-balance / s3.md", "services exports 2023 bn", 1.5, sx.loc["SEN", 2023] / 1e9, fp("BX.GSR.NFSV.CD"))
R.num("s3-services-balance / s3.md", "services imports 2023 bn", 4.1, sm.loc["SEN", 2023] / 1e9, fp("BM.GSR.NFSV.CD"))
R.num("s3-services-balance / s3.md", "services deficit 2023 bn", 2.6, -sb.loc[2023] / 1e9, fp("BX.GSR.NFSV.CD"))
R.num("s3-services-balance / s3.md / home", "services deficit 2023 % GDP", -8.5, sb.loc[2023] / gdp.loc["SEN", 2023] * 100, fp("BX.GSR.NFSV.CD"))
R.add("s3-services-balance / s3.md / home", "No services surplus in 21 years 2003-2023", "0 surplus of 21", f"{int((sb >= 0).sum())} surplus of {int(sb.notna().sum())}", fp("BX.GSR.NFSV.CD"), "match" if (sb >= 0).sum() == 0 and sb.notna().sum() == 21 else "MISMATCH")
R.num("s3-services-balance-peers / s3.md", "services balance avg 2003-2023 % GDP", -2.2, (sb / gdp.loc["SEN", 2003:2023] * 100).mean(), fp("BX.GSR.NFSV.CD"))
c = chart("s3-services-balance-peers")
for s in c["data"]["series"]:
    R.ser("s3-services-balance-peers", s["name"], dict(zip(s["x"], s["y"])), ((sx.loc[s["iso3"]] - sm.loc[s["iso3"]]) / gdp.loc[s["iso3"]] * 100).to_dict(), fp("BX.GSR.NFSV.CD"))
for iso, y, v in [("CIV", 2024, -6.2), ("GHA", 2025, -4.0), ("MLI", 2024, -4.8)]:
    R.num("s3-services-balance-peers / s3.md", f"{iso} {y}", v, (sx.loc[iso, y] - sm.loc[iso, y]) / gdp.loc[iso, y] * 100, fp("BX.GSR.NFSV.CD"))
c = chart("s3-current-account")
for s in c["data"]["series"]:
    R.ser("s3-current-account", s["name"], dict(zip(s["x"], s["y"])), ca.loc[s["iso3"]].to_dict(), fp("BN.CAB.XOKA.GD.ZS"))
cs_ = ca.loc["SEN", 2003:2023]
R.add("s3-current-account / s3.md", "CA deficit 21 of 21 years", "21 of 21", f"{int((cs_ < 0).sum())} of {int(cs_.notna().sum())}", fp("BN.CAB.XOKA.GD.ZS"), "match" if (cs_ < 0).sum() == 21 and cs_.notna().sum() == 21 else "MISMATCH")
R.num("s3-current-account / s3.md", "CA average 2003-2023", -8.6, cs_.mean(), fp("BN.CAB.XOKA.GD.ZS"))
R.add("s3-current-account / s3.md", "Widest CA gap -19.9 in 2022", "-19.9 in 2022", f"{round(cs_.min(), 1)} in {int(cs_.idxmin())}", fp("BN.CAB.XOKA.GD.ZS"), "match" if int(cs_.idxmin()) == 2022 and round(cs_.min(), 1) == -19.9 else "MISMATCH")
R.num("s3-current-account / s3.md", "CA 2023", -19.8, ca.loc["SEN", 2023], fp("BN.CAB.XOKA.GD.ZS"))
R.num("s3-current-account / s3.md", "G&S deficit 2023 % GDP (BN.GSR.GNFS.CD / GDP)", -25.8, gns.loc["SEN", 2023] / gdp.loc["SEN", 2023] * 100, fp("BN.GSR.GNFS.CD"))
gap = []
for iso in ("SEN", "CIV", "GHA", "MLI"):
    for y in range(2003, 2026):
        a = gns.loc[iso].get(y, np.nan); b = bn.loc[iso].get(y, np.nan) + sx.loc[iso].get(y, np.nan) - sm.loc[iso].get(y, np.nan)
        if not (np.isnan(a) or np.isnan(b)):
            gap.append(abs(a - b) / abs(a) * 100)
R.num("takeaways (data-quality)", "Max relative gap net G&S vs goods net + services net (%, 4 economies)", 0.006, max(gap), "WDI BN.GSR.GNFS.CD, BN.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD", tol=0.0005)
c = chart("s3-services-share")
for s in c["data"]["series"]:
    iso = s["iso3"]
    R.ser("s3-services-share", s["name"], dict(zip(s["x"], s["y"])), (sx.loc[iso] / (bx.loc[iso] + sx.loc[iso]) * 100).to_dict(), fp("BX.GSR.NFSV.CD"))
ssh = (sx.loc["SEN"] / (bx.loc["SEN"] + sx.loc["SEN"]) * 100).loc[2003:2023]
R.num("s3-services-share / s3.md", "services share 2003", 31.1, ssh.loc[2003], fp("BX.GSR.NFSV.CD"))
R.num("s3-services-share / s3.md", "services share 2023", 21.1, ssh.loc[2023], fp("BX.GSR.NFSV.CD"))
R.add("s3-services-share / s3.md", "Peak 41.5% in 2007", "41.5 in 2007", f"{round(ssh.max(), 1)} in {int(ssh.idxmax())}", fp("BX.GSR.NFSV.CD"), "match" if int(ssh.idxmax()) == 2007 and round(ssh.max(), 1) == 41.5 else "MISMATCH")

# =============================================================== BACI (our aggregate of the raw zip)
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
def rz(n, **kw):
    return pd.read_csv(Z.open(n), **kw)
FB = "data/raw/baci (BACI_HS02_V202601.zip, our aggregate)"
codes = rz("country_codes.csv", keep_default_na=False, dtype={"country_code": int})
C2I = dict(zip(codes.country_code, codes.country_iso3))
sen = rz("sen_rows.csv")
sen["hs2"] = sen.k // 10000; sen["hs4"] = sen.k // 100
ex = sen[sen.i == 686].copy(); ex["p"] = ex.j.map(C2I)
im = sen[sen.j == 686].copy(); im["p"] = im.i.map(C2I)
def grp(h):
    if h == 3: return "Fish"
    if 1 <= h <= 24: return "Agriculture and food"
    if h in (25, 26, 27, 71): return "Fuels and mining"
    if 28 <= h <= 38: return "Chemicals"
    if 39 <= h <= 96: return "Manufacturing"
    return "Other"
def grp7(h):
    if h == 27: return "Fuels (HS 27)"
    if h in (25, 26, 71): return "Mining excluding fuels (gold, phosphates, cement, ores)"
    return grp(h)
def manuf(h):
    return (28 <= h <= 46) or (48 <= h <= 70) or (72 <= h <= 73) or (82 <= h <= 97)
for d in (ex, im):
    d["g"] = d.hs2.map(grp); d["g7"] = d.hs2.map(grp7)
tot_x = ex.groupby("year").v.sum(); tot_m = im.groupby("year").v.sum()
shx = ex.groupby(["year", "g"]).v.sum().unstack(fill_value=0).div(tot_x, axis=0) * 100
shm = im.groupby(["year", "g"]).v.sum().unstack(fill_value=0).div(tot_m, axis=0) * 100
sh7x = ex.groupby(["year", "g7"]).v.sum().unstack(fill_value=0).div(tot_x, axis=0) * 100
sh7m = im.groupby(["year", "g7"]).v.sum().unstack(fill_value=0).div(tot_m, axis=0) * 100
c = chart("s3-export-structure")
for s in c["data"]["series"]:
    R.ser("s3-export-structure", s["name"], dict(zip(s["x"], s["y"])), shx[s["name"]].to_dict(), FB)
c = chart("s3-import-structure")
for s in c["data"]["series"]:
    R.ser("s3-import-structure", s["name"], dict(zip(s["x"], s["y"])), shm[s["name"]].to_dict(), FB)
c = chart("s3-composition-shift-table")
for row in rows_of(c):
    T = sh7x if row[0] == "Exports" else sh7m
    for col, y in [(2, 2003), (3, 2013), (4, 2024)]:
        R.num(f"s3-composition-shift-table {row[0]} {row[1]}", str(y), row[col], T.loc[y, row[1]] if row[1] in T.columns else 0.0, FB)
    R.num(f"s3-composition-shift-table {row[0]} {row[1]}", "change", row[5], (T.loc[2024, row[1]] - T.loc[2003, row[1]]) if row[1] in T.columns else 0.0, FB, tol=0.051 if True else None,
          note="change shown to 1 dp; tolerance 0.05 + rounding of the two shares")
for lab, y, v in [("Fuels and mining", 2003, 13.0), ("Fuels and mining", 2024, 53.6), ("Agriculture and food", 2024, 17.9), ("Manufacturing", 2024, 12.9), ("Chemicals", 2024, 9.4), ("Fish", 2024, 6.2), ("Chemicals", 2003, 21.4), ("Fish", 2003, 25.8)]:
    R.num("s3.md / home / takeaways (exports)", f"{lab} {y}", v, shx.loc[y, lab], FB)
for lab, y, v in [("Manufacturing", 2024, 46.2), ("Agriculture and food", 2024, 19.1), ("Chemicals", 2024, 6.3), ("Manufacturing", 2003, 44.1), ("Fuels and mining", 2024, 27.7)]:
    R.num("s3.md / takeaways (imports)", f"{lab} {y}", v, shm.loc[y, lab], FB)
R.num("s3.md (imports)", "Fuels (HS 27) 2024", 26.8, sh7m.loc[2024, "Fuels (HS 27)"], FB)
R.num("s3.md", "Fuels (HS 27) exports 2024", 31.0, sh7x.loc[2024, "Fuels (HS 27)"], FB)
R.num("s3.md", "Other mining exports 2024", 22.6, sh7x.loc[2024, "Mining excluding fuels (gold, phosphates, cement, ores)"], FB)
R.num("s3-composition-shift-table takeaway / s3.md", "Chem + Manuf exports 2003", 41.1, shx.loc[2003, "Chemicals"] + shx.loc[2003, "Manufacturing"], FB)
R.num("s3-composition-shift-table takeaway / s3.md", "Chem + Manuf exports 2024", 22.3, shx.loc[2024, "Chemicals"] + shx.loc[2024, "Manufacturing"], FB)
R.num("s3-import-structure takeaway", "Manuf + Chem imports 2024", 52.4, shm.loc[2024, "Chemicals"] + shm.loc[2024, "Manufacturing"], FB)
R.num("s3-import-structure takeaway", "Manuf + Chem imports 2003", 53.1, shm.loc[2003, "Chemicals"] + shm.loc[2003, "Manufacturing"], FB)
R.num("s3-export-structure note / s3.md", "BACI exports 2024 bn", 6.8, tot_x.loc[2024] / 1e6, FB)
R.num("s3-import-structure note / s3.md", "BACI imports 2024 bn", 14.2, tot_m.loc[2024] / 1e6, FB)
# manufactures share (commodity shift) from the world exporter x HS2 table
w2 = rz("w2.csv")
w2["man"] = w2.hs2.map(manuf)
mtot = w2.groupby(["i", "year"]).v.sum()
mman = w2[w2.man].groupby(["i", "year"]).v.sum()
msh = (mman / mtot * 100)
CODE = {"SEN": 686, "CIV": 384, "GHA": 288, "MLI": 466}
c = chart("s3-commodity-shift")
for s in c["data"]["series"]:
    R.ser("s3-commodity-shift", s["name"], dict(zip(s["x"], s["y"])), msh.loc[CODE[s["iso3"]]].to_dict(), FB)
mx_sen = ex.assign(man=ex.hs2.map(manuf)).groupby("year").apply(lambda d: d[d.man].v.sum() / d.v.sum() * 100)
R.num("takeaways (data-quality)", "Manufactures share HS6 file vs HS2 file, max gap (points)", 0.0, float((mx_sen - msh.loc[686]).abs().max()), FB, tol=0.00005)
R.num("s3.md / home", "SEN manufactures 2003", 40.6, msh.loc[(686, 2003)], FB)
R.num("s3.md / home", "SEN manufactures 2024", 20.4, msh.loc[(686, 2024)], FB)
R.num("s3.md / takeaways", "Primary commodities 2003 (100 - manuf)", 59.4, 100 - msh.loc[(686, 2003)], FB)
R.num("s3.md / takeaways", "Primary commodities 2024", 79.6, 100 - msh.loc[(686, 2024)], FB)
for iso, y, v in [("CIV", 2024, 18.7), ("GHA", 2024, 6.1), ("MLI", 2024, 19.3), ("MLI", 2003, 95.3), ("CIV", 2003, 26.1), ("GHA", 2003, 14.9)]:
    R.num("s3-commodity-shift / s3.md", f"{iso} {y}", v, msh.loc[(CODE[iso], y)], FB)
m03 = w2[(w2.i == 466) & (w2.year == 2003)]; m24 = w2[(w2.i == 466) & (w2.year == 2024)]
R.num("s3-commodity-shift note / s3.md", "Mali HS52 share 2003", 84.1, m03[m03.hs2 == 52].v.sum() / m03.v.sum() * 100, FB)
R.num("s3-commodity-shift note / s3.md", "Mali exports 2003 bn", 0.20, m03.v.sum() / 1e6, FB)
R.num("s3-commodity-shift note", "Mali HS71 share 2003", 0.7, m03[m03.hs2 == 71].v.sum() / m03.v.sum() * 100, FB)
R.num("s3-commodity-shift note", "Mali HS71 share 2024", 55.8, m24[m24.hs2 == 71].v.sum() / m24.v.sum() * 100, FB)

# top HS4 tables
hsref = json.load(open(os.path.join(ROOT, "data/raw/comtrade/T1.2_comtrade_reference_H2.json")))["results"]
HSN = {r["id"]: r["text"].split(" - ", 1)[1] if " - " in r["text"] else r["text"] for r in hsref}
def name_ok(shown, code):
    off = HSN.get(code, "")
    offn = re.sub(r"\([^)]*\)", "", off).lower()
    words = [w_ for w_ in re.findall(r"[a-z]+", shown.lower()) if len(w_) > 2]
    return all(w_ in offn for w_ in words), off
def top_table(cid, d, tot, flow):
    c = chart(cid)
    by = d.groupby(["year", "hs4"]).v.sum()
    y24 = by.loc[2024].sort_values(ascending=False)
    top = list(y24.index[:10])
    shown_codes = [int(r_[0]) for r_ in rows_of(c)]
    R.add(cid, "Top-10 HS4 headings and order (2024)", ",".join(map(str, shown_codes)), ",".join(map(str, top)), FB, "match" if shown_codes == top else "MISMATCH")
    for r_ in rows_of(c):
        h = int(r_[0])
        R.num(f"{cid} {h}", "2024 value million USD", r_[3], by.loc[(2024, h)] / 1000, FB)
        for col, y in [(4, 2003), (5, 2013), (6, 2024)]:
            v = by.get((y, h), 0.0) / tot.loc[y] * 100
            R.num(f"{cid} {h}", f"share {y}", r_[col], v, FB)
        ok, off = name_ok(r_[1], f"{h:04d}")
        R.add(f"{cid} {h}", "Name derived from official HS 2002 heading", r_[1][:60], off[:90], "data/raw/comtrade/T1.2_comtrade_reference_H2.json", "match" if ok else "MISMATCH")
        R.add(f"{cid} {h}", "Broad group", r_[2], grp(h // 100), "rule in chart note", "match" if r_[2] == grp(h // 100) else "MISMATCH")
    return by, top
byx, topx = top_table("s3-top-exports", ex, tot_x, "X")
bym, topm = top_table("s3-top-imports", im, tot_m, "M")
R.num("s3-top-exports takeaway / s3.md", "Top 10 share 2024", 67.0, sum(byx.loc[(2024, h)] for h in topx) / tot_x.loc[2024] * 100, FB)
R.num("s3-top-imports / s3.md", "Top 10 share 2024", 40.3, sum(bym.loc[(2024, h)] for h in topm) / tot_m.loc[2024] * 100, FB)
for y, h, v, d, tot, cid in [(2003, 2809, 11.0, byx, tot_x, "s3-top-exports"), (2013, 7108, 15.2, byx, tot_x, "s3-top-exports"), (2003, 2709, 10.3, bym, tot_m, "s3-top-imports")]:
    top1 = d.loc[y].idxmax()
    R.add(f"{cid} note / s3.md", f"Largest heading {y}", f"{h} at {v}", f"{top1} at {round(d.loc[y].max() / tot.loc[y] * 100, 1)}", FB, "match" if top1 == h and round(d.loc[y].max() / tot.loc[y] * 100, 1) == v else "MISMATCH")
R.num("s3-top-exports takeaway", "HS2710 share 2003 (6.0)", 6.0, byx.get((2003, 2710), 0) / tot_x.loc[2003] * 100, FB)
for h, v in [(2710, 17.2), (2709, 13.5), (7108, 12.0)]:
    R.num("home / s3.md", f"HS{h} share 2024", v, byx.loc[(2024, h)] / tot_x.loc[2024] * 100, FB)
for h, v in [(2710, 18.4), (2709, 5.4), (1006, 3.9)]:
    R.num("s3.md imports", f"HS{h} share 2024", v, bym.loc[(2024, h)] / tot_m.loc[2024] * 100, FB)

# fuels
c = chart("s3-fuel-export-share")
hs27 = ex[ex.hs2 == 27].groupby("year").v.sum() / tot_x * 100
cr = ex[ex.hs4 == 2709].groupby("year").v.sum().reindex(tot_x.index, fill_value=0) / tot_x * 100
R.ser("s3-fuel-export-share", "All fuels (HS 27), BACI", sdict(c, "All fuels (HS 27), BACI"), hs27.to_dict(), FB)
R.ser("s3-fuel-export-share", "Crude oil (HS 2709), BACI", sdict(c, "Crude oil (HS 2709), BACI"), cr.to_dict(), FB)
R.num("s3-fuel-export-share / s3.md", "fuels 2003", 8.2, hs27.loc[2003], FB)
R.num("s3-fuel-export-share / s3.md", "fuels 2023", 18.7, hs27.loc[2023], FB)
R.num("s3-fuel-export-share / s3.md", "fuels 2024", 31.0, hs27.loc[2024], FB)
R.num("s3-fuel-export-share / s3.md", "crude 2024 share", 13.5, cr.loc[2024], FB)
R.num("s3-fuel-export-share / s3.md", "crude 2024 bn", 0.92, ex[(ex.hs4 == 2709) & (ex.year == 2024)].v.sum() / 1e6, FB)
r23 = ex[(ex.hs4 == 2710) & (ex.year == 2023)].v.sum() / ex[(ex.hs2 == 27) & (ex.year == 2023)].v.sum() * 100
R.num("s3-fuel-export-share note / s3.md", "HS2710 share of fuel exports 2023 (BACI)", 96.9, r23, FB)
g2711 = ex[(ex.hs4 == 2711) & (ex.year == 2024)]
R.num("s3-fuel-exports-comtrade note", "HS271113 share of HS2711 exports, BACI 2024", 99.98, g2711[g2711.k == 271113].v.sum() / g2711.v.sum() * 100, FB)

# partners
pxs = ex.groupby(["year", "p"]).v.sum(); pms = im.groupby(["year", "p"]).v.sum()
def pshare(ps, tot, y, iso):
    return ps.get((y, iso), 0.0) / tot.loc[y] * 100
c = chart("s3-export-partners")
for s in c["data"]["series"]:
    if s["name"].startswith("BACI"):
        y = int(s["name"].split()[1])
        der = {nm: pshare(pxs, tot_x, y, iso) for nm, iso in zip(s["x"], s["x_iso3"])}
        R.ser("s3-export-partners", s["name"], dict(zip(s["x"], s["y"])), der, FB)
top10x = list(pxs.loc[2024].sort_values(ascending=False).index[:10])
R.add("s3-export-partners", "Top 10 destinations and order 2024", ",".join(c["data"]["series"][0]["x_iso3"]), ",".join(top10x), FB, "match" if top10x == c["data"]["series"][0]["x_iso3"] else "MISMATCH")
R.num("s3-export-partners takeaway / s3.md", "Top 10 share 2024", 73.3, pxs.loc[2024].sort_values(ascending=False).iloc[:10].sum() / tot_x.loc[2024] * 100, FB)
for iso, v in [("MLI", 19.2), ("CHN", 15.0), ("IND", 9.9), ("CHE", 8.8), ("ESP", 4.3)]:
    R.num("s3.md / home", f"{iso} export share 2024", v, pshare(pxs, tot_x, 2024, iso), FB)
R.num("s3-export-partners takeaway", "Mali 2013", 15.0, pshare(pxs, tot_x, 2013, "MLI"), FB)
R.num("s3-export-partners takeaway", "China 2013", 1.4, pshare(pxs, tot_x, 2013, "CHN"), FB)
c = chart("s3-import-partners")
for s in c["data"]["series"]:
    if s["name"].startswith("BACI"):
        y = int(s["name"].split()[1])
        der = {nm: pshare(pms, tot_m, y, iso) for nm, iso in zip(s["x"], s["x_iso3"])}
        R.ser("s3-import-partners", s["name"], dict(zip(s["x"], s["y"])), der, FB)
top10m = list(pms.loc[2024].sort_values(ascending=False).index[:10])
R.add("s3-import-partners", "Top 10 sources and order 2024", ",".join(c["data"]["series"][0]["x_iso3"]), ",".join(top10m), FB, "match" if top10m == c["data"]["series"][0]["x_iso3"] else "MISMATCH")
R.num("s3-import-partners takeaway / s3.md", "Top 10 share 2024", 59.9, pms.loc[2024].sort_values(ascending=False).iloc[:10].sum() / tot_m.loc[2024] * 100, FB)
for iso, v in [("CHN", 17.7), ("FRA", 9.1), ("RUS", 6.7), ("IND", 4.9), ("BEL", 4.6)]:
    R.num("s3.md", f"{iso} import share 2024", v, pshare(pms, tot_m, 2024, iso), FB)
R.num("s3-import-partners takeaway", "China 2013", 9.2, pshare(pms, tot_m, 2013, "CHN"), FB)
R.num("takeaways (data-quality)", "Nicaragua import share BACI 2024", 2.7, pshare(pms, tot_m, 2024, "NIC"), FB)
# partner product composition 2024
def comp(d, iso, hs2set):
    q = d[(d.year == 2024) & (d.p == iso)]
    return q[q.hs2.isin(hs2set)].v.sum() / q.v.sum() * 100
for iso, hs, v, lab in [("MLI", {27}, 61, "fuels"), ("CHN", {27}, 57, "fuels"), ("IND", {28, 29}, 67, "chemicals 28-29"), ("CHE", {71}, 93, "HS71"), ("AUS", {71}, 98, "HS71"), ("CIV", {3}, 64, "fish")]:
    R.num("s3-export-partners note / s3-partner-shares note / s3.md", f"exports to {iso}: {lab} share", v, comp(ex, iso, hs), FB, dec=0)
for iso, hs, v, lab in [("RUS", {27}, 86, "fuels"), ("BEL", {27}, 69, "fuels"), ("ARE", {27}, 65, "fuels"), ("NGA", {27}, 94, "fuels"), ("NIC", {27}, 98, "fuels"), ("CHN", {84, 85}, 23, "machinery+electrical 84-85"), ("CHN", set(range(50, 64)), 14, "textiles+clothing 50-63")]:
    R.num("s3-import-partners note / s3.md", f"imports from {iso}: {lab} share", v, comp(im, iso, hs), FB, dec=0)
# partner-shares series
c = chart("s3-partner-shares")
for s in c["data"]["series"]:
    der = {y: pshare(pxs, tot_x, y, s["iso3"]) for y in s["x"]}
    R.ser("s3-partner-shares", s["name"], dict(zip(s["x"], s["y"])), der, FB)
topdest = pxs.groupby(level=0).idxmax()
nm = sum(1 for y in range(2003, 2025) if topdest.loc[y][1] == "MLI")
R.add("s3-partner-shares takeaway / s3.md", "Mali top destination in 20 of 22 years", "20 of 22", f"{nm} of 22 (others: {[ (y, topdest.loc[y][1]) for y in range(2003, 2025) if topdest.loc[y][1] != 'MLI']})", FB, "match" if nm == 20 else "MISMATCH")
for iso, y, v in [("CHN", 2003, 1.5), ("MLI", 2003, 10.3), ("IND", 2003, 12.9), ("IND", 2024, 9.9)]:
    R.num("s3-partner-shares / s3.md", f"{iso} {y}", v, pshare(pxs, tot_x, y, iso), FB)
chg = {iso: pshare(pxs, tot_x, 2024, iso) - pshare(pxs, tot_x, 2003, iso) for iso in [s["iso3"] for s in c["data"]["series"]]}
R.add("s3-partner-shares takeaway", "Rose most: China then Mali; biggest fall: India (among the 6 shown)", "CHN, MLI / IND", f"{sorted(chg, key=chg.get, reverse=True)[:2]} / {min(chg, key=chg.get)}", FB,
      "match" if sorted(chg, key=chg.get, reverse=True)[:2] == ["CHN", "MLI"] and min(chg, key=chg.get) == "IND" else "MISMATCH")
# blocs
WAEMU = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
ECO_OTHER = {"CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"}
def bloc(iso):
    if iso in WAEMU: return "W"
    if iso in ECO_OTHER: return "E"
    if iso in SSA: return "S"
    return "R"
bx_ = ex.assign(b=ex.p.map(bloc)).groupby(["year", "b"]).v.sum().unstack(fill_value=0).div(tot_x, axis=0) * 100
c = chart("s3-export-destinations-blocs")
for s in c["data"]["series"]:
    key = "W" if s["name"].startswith("WAEMU") else "E" if s["name"].startswith("Other ECOWAS") else "S" if s["name"].startswith("Other Sub") else "R"
    R.ser("s3-export-destinations-blocs", s["name"], dict(zip(s["x"], s["y"])), bx_[key].to_dict(), FB)
R.num("s3.md", "WAEMU share 2024", 25.9, bx_.loc[2024, "W"], FB)
R.num("s3.md / home", "ECOWAS share 2024", 33.3, bx_.loc[2024, "W"] + bx_.loc[2024, "E"], FB)
R.num("s3.md", "ECOWAS share 2003", 33.7, bx_.loc[2003, "W"] + bx_.loc[2003, "E"], FB)
bm_ = im.assign(b=im.p.map(bloc)).groupby(["year", "b"]).v.sum().unstack(fill_value=0).div(tot_m, axis=0) * 100
R.num("s3.md / s3-export-destinations-blocs takeaway", "Imports from ECOWAS 2024", 5.5, bm_.loc[2024, "W"] + bm_.loc[2024, "E"], FB)

# HHI from bilateral totals (all economies)
bil = rz("bil.csv")
bil["ei"] = bil.i.map(C2I); bil["ij"] = bil.j.map(C2I)
def hhi_tab(side):
    key = "i" if side == "x" else "j"
    g = bil.groupby(["year", key])
    tot = g.v.transform("sum")
    b = bil.assign(s2=(bil.v / tot) ** 2)
    h = b.groupby(["year", key]).agg(hhi=("s2", "sum"), n=("v", "size"), v=("v", "sum")).reset_index()
    h["iso"] = h[key].map(C2I)
    return h
hx = hhi_tab("x"); hm = hhi_tab("m")
def hrank(h, y, iso, universe=None):
    d = h[(h.year == y) & h.iso.isin(ECON)]
    vals = dict(zip(d.iso, d.hhi))
    return rank_of(vals, iso, higher_better=False, universe=universe)
def hval(h, y, iso):
    return float(h[(h.year == y) & (h.iso == iso)].hhi.iloc[0])
ex24 = hx[hx.year == 2024]
R.num("s3-partner-hhi-exports note", "BACI exporter codes 2024 dropped as non-WB economies", 18, int((~ex24.iso.isin(ECON)).sum()), FB)
R.num("s3-partner-hhi-exports note", "Ranked exporters 2024", 208, int(ex24.iso.isin(ECON).sum()), FB)
R.num("s3-partner-hhi-imports note", "BACI importer codes 2024 dropped", 18, int((~hm[hm.year == 2024].iso.isin(ECON)).sum()), FB)
R.num("s3-partner-hhi-imports note", "Ranked importers 2024", 208, int(hm[hm.year == 2024].iso.isin(ECON).sum()), FB)
c = chart("s3-partner-hhi-exports")
for s in c["data"]["series"]:
    der = {y: hval(hx, y, s["iso3"]) for y in s["x"]}
    R.ser("s3-partner-hhi-exports", s["name"], dict(zip(s["x"], s["y"])), der, FB)
c = chart("s3-partner-hhi-imports")
for s in c["data"]["series"]:
    der = {y: hval(hm, y, s["iso3"]) for y in s["x"]}
    R.ser("s3-partner-hhi-imports", s["name"], dict(zip(s["x"], s["y"])), der, FB)
sen_px = {y: hval(hx, y, "SEN") for y in range(2003, 2025)}
R.add("s3-concentration-table note / s3.md", "Export HHI peak 0.105 in 2022, low 0.055 in 2015", "2022 0.105 / 2015 0.055",
      f"{max(sen_px, key=sen_px.get)} {round(max(sen_px.values()), 3)} / {min(sen_px, key=sen_px.get)} {round(min(sen_px.values()), 3)}", FB,
      "match" if max(sen_px, key=sen_px.get) == 2022 and round(max(sen_px.values()), 3) == 0.105 and min(sen_px, key=sen_px.get) == 2015 and round(min(sen_px.values()), 3) == 0.055 else "MISMATCH")
for y, v, (g_, gn_), (s_, sn_), side in [(2024, 0.087, (62, 208), (8, 48), "x"), (2023, 0.093, (78, 208), (13, 48), "x"), (2013, 0.056, (21, 208), (None, None), "x"),
                                         (2024, 0.060, (19, 208), (1, 48), "m"), (2023, None, (18, 208), (2, 48), "m")]:
    h = hx if side == "x" else hm
    lab = "export" if side == "x" else "import"
    if v is not None:
        R.num(f"s3 HHI {lab} {y}", "SEN HHI", v, hval(h, y, "SEN"), FB)
    r, n = hrank(h, y, "SEN"); R.rank(f"s3 HHI {lab} {y}", "global", g_, gn_, r, n, FB)
    if s_ is not None:
        r, n = hrank(h, y, "SEN", SSA); R.rank(f"s3 HHI {lab} {y}", "SSA", s_, sn_, r, n, FB)
R.num("s3-partner-hhi-exports takeaway / s3.md", "1/HHI exports 2024", 11.5, 1 / hval(hx, 2024, "SEN"), FB)
R.num("s3-partner-hhi-imports takeaway / s3.md", "1/HHI imports 2024", 16.7, 1 / hval(hm, 2024, "SEN"), FB)
R.num("s3 HHI", "median export HHI ranked 2024", 0.126, float(hx[(hx.year == 2024) & hx.iso.isin(ECON)].hhi.median()), FB)
R.num("s3 HHI", "median import HHI ranked 2024", 0.125, float(hm[(hm.year == 2024) & hm.iso.isin(ECON)].hhi.median()), FB)
for rf, h in [(chart("s3-partner-hhi-exports")["rank"], hx), (chart("s3-partner-hhi-imports")["rank"], hm)]:
    r, n = hrank(h, 2024, "SEN"); R.rank("s3 HHI rank field / home", rf["index"] + " global", rf["global"], rf["global_n"], r, n, FB)
    r, n = hrank(h, 2024, "SEN", SSA); R.rank("s3 HHI rank field", rf["index"] + " SSA", rf["regional"], rf["regional_n"], r, n, FB)
# concentration table rows
c = chart("s3-concentration-table")
bx2 = bil.copy()
for row in rows_of(c):
    iso = row[1]
    if iso == "-":
        R.num("s3-concentration-table median row", "export HHI median", row[3], float(hx[(hx.year == 2024) & hx.iso.isin(ECON)].hhi.median()), FB)
        R.num("s3-concentration-table median row", "import HHI median", row[10], float(hm[(hm.year == 2024) & hm.iso.isin(ECON)].hhi.median()), FB)
        continue
    code = CODE[iso]; T = f"s3-concentration-table {iso}"
    xe = bil[(bil.year == 2024) & (bil.i == code)].sort_values("v", ascending=False)
    me = bil[(bil.year == 2024) & (bil.j == code)].sort_values("v", ascending=False)
    R.num(T, "export HHI", row[3], hval(hx, 2024, iso), FB)
    R.add(T, "top export partner", row[4], str(xe.ij.iloc[0]), FB, "match" if {"Mali": "MLI", "Switzerland": "CHE", "Uganda": "UGA"}.get(row[4]) == xe.ij.iloc[0] else "MISMATCH")
    R.num(T, "top-1 export share", row[5], xe.v.iloc[0] / xe.v.sum() * 100, FB)
    R.num(T, "top-2 export share", row[6], xe.v.iloc[:2].sum() / xe.v.sum() * 100, FB)
    R.num(T, "export partners", row[7], int((xe.v > 0).sum()), FB)
    r, n = hrank(hx, 2024, iso); R.rank(T, "export HHI global", *rk(row[8]), r, n, FB)
    r, n = hrank(hx, 2024, iso, SSA); R.rank(T, "export HHI SSA", *rk(row[9]), r, n, FB)
    R.num(T, "import HHI", row[10], hval(hm, 2024, iso), FB)
    R.add(T, "top import source", row[11], str(me.ei.iloc[0]), FB, "match" if {"China": "CHN", "Cote d'Ivoire": "CIV"}.get(row[11]) == me.ei.iloc[0] else "MISMATCH")
    R.num(T, "top-1 import share", row[12], me.v.iloc[0] / me.v.sum() * 100, FB)
    R.num(T, "import partners", row[13], int((me.v > 0).sum()), FB)
    r, n = hrank(hm, 2024, iso); R.rank(T, "import HHI global", *rk(row[14]), r, n, FB)
    r, n = hrank(hm, 2024, iso, SSA); R.rank(T, "import HHI SSA", *rk(row[15]), r, n, FB)
# incompleteness
def xv(code, y): return bil[(bil.year == y) & (bil.i == code)].v.sum()
def mp(code, y): return int(((bil.year == y) & (bil.j == code) & (bil.v > 0)).sum())
R.num("s3 notes / takeaways", "Ghana exports 2024 bn", 16.03, xv(288, 2024) / 1e6, FB)
R.num("s3 notes / takeaways", "Ghana exports 2023 bn", 27.49, xv(288, 2023) / 1e6, FB)
R.num("s3 notes / s3.md", "Ghana exports 2024/2023 %", 58, xv(288, 2024) / xv(288, 2023) * 100, FB, dec=0)
R.num("s3 notes / s3.md", "Ghana import partners 2023", 206, mp(288, 2023), FB)
R.num("s3 notes / s3.md", "Ghana import partners 2024", 113, mp(288, 2024), FB)
R.num("s3 notes / takeaways", "Mali exports 2024 bn", 1.26, xv(466, 2024) / 1e6, FB)
R.num("s3 notes / takeaways", "Mali exports 2023 bn", 8.84, xv(466, 2023) / 1e6, FB)
R.num("s3 notes / s3.md", "Mali exports 2024/2023 %", 14, xv(466, 2024) / xv(466, 2023) * 100, FB, dec=0)
R.num("s3 notes / s3.md", "Mali import partners 2023", 154, mp(466, 2023), FB)
R.num("s3 notes / s3.md", "Mali import partners 2024", 88, mp(466, 2024), FB)
def flags(h):
    a = h[(h.year == 2024) & h.iso.isin(ECON)].set_index("iso"); b = h[(h.year == 2023)].set_index("iso")
    both = [k for k in a.index if k in b.index]
    return sum(1 for k in both if a.loc[k, "v"] < 2 / 3 * b.loc[k, "v"] or a.loc[k, "n"] < 2 / 3 * b.loc[k, "n"])
R.num("s3 notes / takeaways", "Flagged ranked exporters", 24, flags(hx), FB)
R.num("s3 notes / takeaways", "Flagged ranked importers", 30, flags(hm), FB)
R.num("takeaways (data-quality)", "Export HHI partner file vs bilateral file (gap)", 0.0, abs(float((ex[ex.year == 2024].groupby("j").v.sum() / tot_x.loc[2024]).pow(2).sum()) - hval(hx, 2024, "SEN")), FB, tol=1e-9)

# BACI vs WDI
tmw = W("TM.VAL.MRCH.CD.WT"); txw = W("TX.VAL.MRCH.CD.WT")
c = chart("s3-baci-vs-wdi")
R.ser("s3-baci-vs-wdi", "Imports BACI", sdict(c, "Imports: BACI (partner-reconciled, FOB)"), (tot_m / 1e6).to_dict(), FB)
R.ser("s3-baci-vs-wdi", "Exports BACI", sdict(c, "Exports: BACI (partner-reconciled, FOB)"), (tot_x / 1e6).to_dict(), FB)
R.ser("s3-baci-vs-wdi", "Imports WDI customs", sdict(c, "Imports: WDI merchandise, customs basis (CIF)"), (tmw.loc["SEN"] / 1e9).to_dict(), fp("TM.VAL.MRCH.CD.WT"))
R.ser("s3-baci-vs-wdi", "Exports WDI customs", sdict(c, "Exports: WDI merchandise, customs basis (FOB)"), (txw.loc["SEN"] / 1e9).to_dict(), fp("TX.VAL.MRCH.CD.WT"))
R.ser("s3-baci-vs-wdi", "Imports WDI BoP", sdict(c, "Imports: WDI balance of payments (FOB)"), (bm.loc["SEN"] / 1e9).to_dict(), fp("BM.GSR.MRCH.CD"))
R.ser("s3-baci-vs-wdi", "Exports WDI BoP", sdict(c, "Exports: WDI balance of payments (FOB)"), (bx.loc["SEN"] / 1e9).to_dict(), fp("BX.GSR.MRCH.CD"))
gm = pd.Series({y: (tot_m.loc[y] * 1000) / bm.loc["SEN", y] * 100 - 100 for y in range(2003, 2024)})
gx = pd.Series({y: (tot_x.loc[y] * 1000) / bx.loc["SEN", y] * 100 - 100 for y in range(2003, 2024)})
for lab, v, d in [("imports min", 30.8, gm.min()), ("imports max", 56.1, gm.max()), ("imports median", 39.8, gm.median()), ("exports min", -16.9, gx.min()), ("exports max", 26.8, gx.max()), ("exports median", 6.2, gx.median())]:
    R.num("s3-baci-vs-wdi note / s3.md", f"BACI vs BoP gap 2003-2023 {lab}", v, d, FB + " + WDI BoP")
R.num("takeaways (data-quality)", "Imports within 10% (years)", 0, int((gm.abs() <= 10).sum()), FB)
R.num("takeaways (data-quality)", "Exports within 10% (years)", 11, int((gx.abs() <= 10).sum()), FB)
R.num("s3-baci-vs-wdi / s3.md", "WDI customs imports 2024 bn", 11.4, tmw.loc["SEN", 2024] / 1e9, fp("TM.VAL.MRCH.CD.WT"))
R.num("s3-baci-vs-wdi / s3.md", "BACI vs customs imports 2024 %", 24.4, tot_m.loc[2024] * 1000 / tmw.loc["SEN", 2024] * 100 - 100, FB)
R.num("s3-baci-vs-wdi / s3.md", "WDI customs exports 2024 bn", 6.3, txw.loc["SEN", 2024] / 1e9, fp("TX.VAL.MRCH.CD.WT"))
peerm = bil.groupby(["year", "j"]).v.sum()
for iso, v in [("CIV", 22.2), ("GHA", 11.2), ("MLI", 34.2)]:
    gg = [peerm.loc[(y, CODE[iso])] * 1000 / bm.loc[iso, y] * 100 - 100 for y in range(2003, 2025) if not np.isnan(bm.loc[iso].get(y, np.nan))]
    g23 = [peerm.loc[(y, CODE[iso])] * 1000 / bm.loc[iso, y] * 100 - 100 for y in range(2003, 2024) if not np.isnan(bm.loc[iso].get(y, np.nan))]
    R.num("s3-baci-vs-wdi note / s3.md", f"{iso} median BACI vs BoP import gap (all years with BoP, 2003-2024)", v, float(np.median(gg)), FB + " + WDI BoP",
          note=f"n years={len(gg)}. Window not stated on the site: Senegal's median is over 2003-2023, the peers' include 2024 (BACI year flagged incomplete for GHA and MLI). Over 2003-2023 the median is {np.median(g23):.1f}.")

# =============================================================== Comtrade (Senegal's own report)
def ct(fn):
    return pd.DataFrame(json.load(open(os.path.join(ROOT, "data/raw/comtrade", fn)))["data"])
FC = "data/raw/comtrade/"
T24 = ct("T1.2_comtrade_preview_SEN_2024_TOTAL.json"); T25 = ct("T1.2_comtrade_preview_SEN_2025_TOTAL.json"); T23 = ct("T1.2_comtrade_preview_SEN_2023_TOTAL.json")
tx = {y: float(t[(t.flowCode == "X") & (t.partnerCode == 0)].primaryValue.iloc[0]) for y, t in [(2023, T23), (2024, T24), (2025, T25)]}
tm = {y: float(t[(t.flowCode == "M") & (t.partnerCode == 0)].primaryValue.iloc[0]) for y, t in [(2023, T23), (2024, T24), (2025, T25)]}
F3 = {y: ct(f"T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json") for y in (2023, 2024, 2025)}
def fv(y, code):
    d = F3[y]; q = d[(d.cmdCode == code) & (d.partnerCode == 0) & (d.flowCode == "X")]
    return float(q.primaryValue.iloc[0]) if len(q) else 0.0
c = chart("s3-fuel-exports-comtrade")
for s in c["data"]["series"]:
    code = re.search(r"HS (\d{4})", s["name"]).group(1)
    R.ser("s3-fuel-exports-comtrade", s["name"], dict(zip(s["x"], s["y"])), {y: fv(y, code) / 1e9 for y in s["x"]}, FC + "T1.2_..._HS2709-2711_X.json")
R.num("s3-fuel-exports-comtrade / s3.md", "crude 2024 bn", 0.76, fv(2024, "2709") / 1e9, FC)
R.num("s3-fuel-exports-comtrade / s3.md", "crude 2025 bn", 2.63, fv(2025, "2709") / 1e9, FC)
R.num("s3-fuel-exports-comtrade / s3.md", "refined 2025 bn", 1.46, fv(2025, "2710") / 1e9, FC)
R.num("s3-fuel-exports-comtrade / s3.md", "gas 2024 bn", 0.01, fv(2024, "2711") / 1e9, FC)
R.num("s3-fuel-exports-comtrade / s3.md", "gas 2025 bn", 0.21, fv(2025, "2711") / 1e9, FC)
R.num("s3-fuel-exports-comtrade note / s3.md", "gas 2023 million", 6.9, fv(2023, "2711") / 1e6, FC)
R.num("s3-fuel-exports-comtrade note / s3.md", "gas 2024 million", 11.0, fv(2024, "2711") / 1e6, FC)
d25 = F3[2025]; crude_kg = float(d25[(d25.cmdCode == "2709") & (d25.partnerCode == 0)].netWgt.iloc[0])
R.num("s3-fuel-exports-comtrade note / s3.md", "crude 2025 million tonnes", 5.12, crude_kg / 1e9, FC)
AG = {y: ct(f"T1.2_comtrade_preview_SEN_{y}_AG2.json") for y in (2024, 2025)}
def ag_sh(y):
    d = AG[y]; d = d[(d.flowCode == "X") & (d.partnerCode == 0)].copy()
    d["h"] = d.cmdCode.astype(int)
    tot = tx[y]
    return d.groupby(d.h.map(grp)).primaryValue.sum() / tot * 100, d.primaryValue.sum(), d[d.h == 27].primaryValue.sum() / tot * 100
cs = chart("s3-structure-2025-comtrade")
for s in cs["data"]["series"]:
    if s["name"].startswith("BACI"):
        R.ser("s3-structure-2025-comtrade", s["name"], dict(zip(s["x"], s["y"])), shx.loc[2024].to_dict(), FB)
    else:
        y = int(re.search(r"(20\d\d)", s["name"]).group(1))
        sh, chsum, f27 = ag_sh(y)
        R.ser("s3-structure-2025-comtrade", s["name"], dict(zip(s["x"], s["y"])), sh.to_dict(), FC + f"T1.2_..._{y}_AG2.json", note=f"chapter sum / TOTAL = {chsum / tx[y]:.6f}")
sh24, _, f27_24 = ag_sh(2024); sh25, _, f27_25 = ag_sh(2025)
R.num("s3-structure-2025-comtrade / s3.md", "Comtrade Fuels and mining 2025", 66.1, sh25["Fuels and mining"], FC)
R.num("s3-structure-2025-comtrade / s3.md", "Comtrade Fuels and mining 2024", 57.4, sh24["Fuels and mining"], FC)
R.num("s3-structure-2025-comtrade takeaway", "Comtrade Chemicals 2025", 7.3, sh25["Chemicals"], FC)
R.num("s3-structure-2025-comtrade takeaway", "Comtrade Fish 2025", 5.4, sh25["Fish"], FC)
diffs = {g: abs(sh24.get(g, 0) - shx.loc[2024, g]) for g in shx.columns}
R.add("s3-structure-2025-comtrade / s3.md", "Largest 2024 gap BACI vs Comtrade = 3.8 points in Fuels and mining", "3.8, Fuels and mining", f"{round(max(diffs.values()), 1)}, {max(diffs, key=diffs.get)}", FB + " + " + FC,
      "match" if round(max(diffs.values()), 1) == 3.8 and max(diffs, key=diffs.get) == "Fuels and mining" else "MISMATCH")
R.num("s3-structure-2025-comtrade note / s3.md", "Comtrade total exports 2025 bn", 10.0, tx[2025] / 1e9, FC)
c = chart("s3-fuel-export-share")
R.ser("s3-fuel-export-share", "All fuels Comtrade", sdict(c, "All fuels (HS 27), Comtrade, Senegal's own report"), {2024: f27_24, 2025: f27_25}, FC)
R.ser("s3-fuel-export-share", "Crude Comtrade", sdict(c, "Crude oil (HS 2709), Comtrade, Senegal's own report"), {y: fv(y, "2709") / tx[y] * 100 for y in (2023, 2024, 2025)}, FC)
R.num("s3-fuel-export-share / s3.md / home", "Comtrade fuels 2025", 43.2, f27_25, FC)
R.num("s3-fuel-export-share / s3.md", "Comtrade crude 2025 share", 26.4, fv(2025, "2709") / tx[2025] * 100, FC)
PX = ct("T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json"); PM = ct("T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json")
wx_ = float(PX[PX.partnerCode == 0].primaryValue.iloc[0]); wm_ = float(PM[PM.partnerCode == 0].primaryValue.iloc[0])
R.num("s3-export-partners note / s3.md / takeaways", "Bunkers share of 2024 exports", 5.7, float(PX[PX.partnerCode == 837].primaryValue.iloc[0]) / wx_ * 100, FC)
for cid, P, wt in [("s3-export-partners", PX, wx_), ("s3-import-partners", PM, wm_)]:
    c = chart(cid)
    s = [s_ for s_ in c["data"]["series"] if "Comtrade" in s_["name"]][0]
    der = {}
    for nm_, iso in zip(s["x"], s["x_iso3"]):
        q = P[P.partnerISO == iso]
        der[nm_] = float(q.primaryValue.sum()) / wt * 100 if len(q) else None
    R.ser(cid, s["name"], dict(zip(s["x"], s["y"])), der, FC + ("..._by_partner_X.json" if "export" in cid else "..._by_partner_M.json"))
chn_ct = float(PM[PM.partnerISO == "CHN"].primaryValue.sum())
chn_b = pms.loc[(2024, "CHN")] * 1000
R.num("s3.md / s3-import-partners", "China Comtrade 2024 share", 11.8, chn_ct / wm_ * 100, FC)
R.num("s3.md / s3-import-partners", "China Comtrade 2024 bn", 1.35, chn_ct / 1e9, FC)
R.num("s3.md / s3-import-partners", "China BACI 2024 bn", 2.51, chn_b / 1e9, FB)
R.num("s3.md / s3-import-partners", "China gap bn", 1.16, (chn_b - chn_ct) / 1e9, FB)
R.num("s3.md / s3-import-partners", "Total gap BACI - Comtrade imports 2024 bn", 2.78, (tot_m.loc[2024] * 1000 - wm_) / 1e9, FB, note=f"Comtrade World imports {wm_ / 1e9:.3f} bn")
R.num("s3.md / s3-import-partners", "China share of gap %", 42, (chn_b - chn_ct) / (tot_m.loc[2024] * 1000 - wm_) * 100, FB, dec=0)
R.num("takeaways (data-quality)", "Nicaragua share in Senegal's own 2024 report", 3.3, float(PM[PM.partnerCode == 558].primaryValue.sum()) / wm_ * 100, FC)
R.num("takeaways (data-quality)", "Nicaragua imports: fuels share (98%)", 98, comp(im, "NIC", {27}), FB, dec=0)
pa = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))["results"]
pc = {r_["text"]: r_["id"] for r_ in pa}
R.add("takeaways (data-quality)", "Nicaragua code 558, Nigeria 566", "558 / 566", f"{pc.get('Nicaragua')} / {pc.get('Nigeria')}", "data/raw/comtrade/t18_ref_partnerAreas.json", "match" if (pc.get("Nicaragua"), pc.get("Nigeria")) == (558, 566) else "MISMATCH")
R.num("s3-baci-vs-wdi takeaway", "Comtrade 2024 exports bn (vs 6.3 customs)", 6.3, tx[2024] / 1e9, FC)

# =============================================================== documents
lng = find("data/raw/ansd/bmsce_2026_05.pdf", r"GAZ NATUREL LIQUEFIE 9 004 17 756 30 664 21 061 15 125 9 004 99 237")
R.add("s3-fuel-exports-comtrade note / s3.md", "LNG May 2025 = 9,004 million FCFA, Jan-May 2025 cumulative also 9,004 (so first month)", "9.0 bn FCFA, first May 2025", "found" if lng else "not found", "data/raw/ansd/bmsce_2026_05.pdf", "match" if lng else "MISMATCH")
lngq = find("data/raw/ansd/bmsce_2026_05.pdf", r"GAZ NATUREL LIQUEFIE 35 721 101 454 172 518 115 734 70 456 35 721 541 445")
R.add("s3-fuel-exports-comtrade note", "LNG May 2025 = 35,721 tonnes (36 thousand)", "36 thousand tonnes", "found" if lngq else "not found", "data/raw/ansd/bmsce_2026_05.pdf", "match" if lngq else "MISMATCH")
ex_date = find("data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", r"29 janvier - Le Burkina Faso, le Mali et le .{0,120}Niger quittent officiellement la Communaut")
R.add("s3.md / s3-export-destinations-blocs note", "Burkina Faso, Mali, Niger left ECOWAS 29 January 2025 (BCEAO chronology, 2025 block; two-column text interleaved)", "29 Jan 2025", "found" if ex_date else "not found", "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "match" if ex_date else "MISMATCH")
R.save()
