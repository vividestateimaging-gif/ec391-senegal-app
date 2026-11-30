"""T5.1 r4 verifier, section 3 part A: WDI levels (openness, balances, CA, services share, BACI-vs-WDI) and Comtrade."""
import sys, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s3a")
A = log.add
eco, ssa = L.economies(), L.ssa()

op, fop = L.wdi_wide("NE.TRD.GNFS.ZS")
A("home/s3/s3-openness", "openness 2025", 71.1, op.loc["SEN", 2025], fop)
A("s3/s3-openness", "openness 2003", 50.8, op.loc["SEN", 2003], fop)
pk = op.loc["SEN", 2003:2025]
A("s3/s3-openness", "peak value", 79.4, pk.max(), fop)
A("s3/s3-openness", "peak year", 2022, int(pk.idxmax()), fop)
A("s3/s3-openness", "avg 2011-2024 SEN", 63.1, op.loc["SEN", 2011:2024].mean(), fop)
A("s3/s3-openness", "avg 2011-2024 SSF", 57.8, op.loc["SSF", 2011:2024].mean(), fop)
ssf_years = op.loc["SSF", 2003:2025].dropna().index
A("s3-openness note", "SSF years in window", "2011-2024", f"{ssf_years.min()}-{ssf_years.max()}", fop)
g, r = L.rank_pair(op[2024])
A("home/s3/s3-openness", "rank 2024 world", (107, 172), g, fop)
A("home/s3/s3-openness", "rank 2024 SSA", (18, 42), r, fop)
cnt = {y: int(op[y][op.index.isin(eco)].notna().sum()) for y in (2023, 2024, 2025)}
A("s3-openness note", "2024 latest year with >=160 reporting", "True", str(cnt[2024] >= 160 and cnt[2025] < 160), fop, note=str(cnt))
v24 = op[2024][op.index.isin(eco)].dropna()
A("s3/s3-openness-rank", "world median 2024", 79.9, v24.median(), fop)
A("s3/s3-openness-rank", "SSA median 2024", 59.0, v24[v24.index.isin(ssa)].median(), fop)
orank = L.chart("s3-openness-rank")
for row in orank["data"]["rows"]:
    iso = row[1]
    if iso in ("SEN", "CIV", "GHA", "MLI"):
        A("s3-openness-rank", f"{iso} 2024 value", row[3], op.loc[iso, 2024], fop)
        g = L.rank(op[2024], iso=iso, universe=eco)
        A("s3/s3-openness-rank", f"{iso} world rank", row[4], f"{g[0]} of {g[1]}", fop)
        if len(row) > 5 and isinstance(row[5], str) and " of " in row[5]:
            rr = L.rank(op[2024], iso=iso, universe=ssa)
            A("s3-openness-rank", f"{iso} SSA rank", row[5], f"{rr[0]} of {rr[1]}", fop)
    elif iso in ("SSF", "WLD"):
        A("s3-openness-rank", f"{iso} 2024 value", row[3], op.loc[iso, 2024], fop)
c = L.chart("s3-openness"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - op.loc[s["iso3"], x]))
A("s3-openness data", "all series max abs diff", 0, mx, fop, tol=0.0005)

ex, fex = L.wdi_wide("NE.EXP.GNFS.ZS"); im, fim = L.wdi_wide("NE.IMP.GNFS.ZS")
A("s3/s3-exports-imports-gdp", "imports % GDP 2025", 38.6, im.loc["SEN", 2025], fim)
A("s3/s3-exports-imports-gdp", "exports % GDP 2025", 32.5, ex.loc["SEN", 2025], fex)
A("s3/s3-exports-imports-gdp", "gap 2025", 6.1, im.loc["SEN", 2025] - ex.loc["SEN", 2025], fim)
c = L.chart("s3-exports-imports-gdp"); mx = 0
for s in c["data"]["series"]:
    w = ex if "exports" in s["name"] else im
    for x, y in zip(s["x"], s["y"]):
        if y is not None:
            mx = max(mx, abs(y - w.loc[s["iso3"], x]))
A("s3-exports-imports-gdp data", "all series max abs diff", 0, mx, fex, tol=0.0005)

gdp, fg = L.wdi_wide("NY.GDP.MKTP.CD")
bx, fbx = L.wdi_wide("BX.GSR.MRCH.CD"); bm, fbm = L.wdi_wide("BM.GSR.MRCH.CD"); bn, fbn = L.wdi_wide("BN.GSR.MRCH.CD")
sx, fsx = L.wdi_wide("BX.GSR.NFSV.CD"); sm, fsm = L.wdi_wide("BM.GSR.NFSV.CD")
gs, fgs = L.wdi_wide("BN.GSR.GNFS.CD")
ca, fca = L.wdi_wide("BN.CAB.XOKA.GD.ZS")
yrs = range(2003, 2024)
gb = bn.loc["SEN", 2003:2023]
A("home/s3/s3-goods-balance", "goods deficit years 2003-2023", 21, int((gb < 0).sum()), fbn, tol=0, note=f"years with data {gb.notna().sum()}")
A("s3/s3-goods-balance", "SEN BoP last year", 2023, int(bn.loc["SEN"].dropna().index.max()), fbn)
A("s3/s3-goods-balance", "goods X 2023 bn", 5.5, bx.loc["SEN", 2023] / 1e9, fbx)
A("s3/s3-goods-balance", "goods M 2023 bn", 10.8, bm.loc["SEN", 2023] / 1e9, fbm)
A("s3/s3-goods-balance", "goods gap 2023 bn", 5.3, -bn.loc["SEN", 2023] / 1e9, fbn)
gp = bn.loc["SEN"] / gdp.loc["SEN"] * 100
A("home/s3/s3-goods-balance", "goods balance % GDP 2023", -17.3, gp[2023], fbn + " / NY.GDP.MKTP.CD")
A("s3/s3-goods-balance", "widest $ deficit year", 2023, int(bn.loc["SEN", 2003:2023].idxmin()), fbn)
A("s3/s3-goods-balance", "widest % GDP deficit year", 2008, int(gp.loc[2003:2023].idxmin()), fbn)
A("s3/s3-goods-balance", "widest % GDP deficit", -20.2, gp.loc[2003:2023].min(), fbn)
A("s3/s3-goods-balance", "X growth multiple 2003-23", 4.4, bx.loc["SEN", 2023] / bx.loc["SEN", 2003], fbx)
A("s3/s3-goods-balance", "M growth multiple 2003-23", 5.3, bm.loc["SEN", 2023] / bm.loc["SEN", 2003], fbm)
A("s3/s3-services-balance", "services X 2023 bn", 1.5, sx.loc["SEN", 2023] / 1e9, fsx)
A("s3/s3-services-balance", "services M 2023 bn", 4.1, sm.loc["SEN", 2023] / 1e9, fsm)
sb = sx.loc["SEN"] - sm.loc["SEN"]
A("s3/s3-services-balance", "services deficit 2023 bn", 2.6, -sb[2023] / 1e9, fsx)
sbp = sb / gdp.loc["SEN"] * 100
A("home/s3/s3-services-balance", "services balance % GDP 2023", -8.5, sbp[2023], fsx)
A("s3/s3-services-balance", "services surplus years since 2003", 0, int((sb.loc[2003:2023] > 0).sum()), fsx, tol=0)
A("s3/s3-services-balance-peers", "services avg % GDP 2003-2023", -2.2, sbp.loc[2003:2023].mean(), fsx)
for iso, yv, gshown, sshown in [("CIV", 2024, 6.3, -6.2), ("GHA", 2025, 12.1, -4.0), ("MLI", 2024, 0.0, -4.8)]:
    last = int(bn.loc[iso].dropna().index.max())
    A("s3/s3-goods-balance-peers", f"{iso} latest goods year", yv, last, fbn)
    A("s3/s3-goods-balance-peers", f"{iso} goods % GDP {yv}", gshown, bn.loc[iso, yv] / gdp.loc[iso, yv] * 100, fbn)
    A("s3/s3-services-balance-peers", f"{iso} services % GDP {yv}", sshown, (sx.loc[iso, yv] - sm.loc[iso, yv]) / gdp.loc[iso, yv] * 100, fsx)
A("s3-goods-balance-peers note", "CIV BoP starts", 2005, int(bn.loc["CIV", 2003:].dropna().index.min()), fbn)
for cid, fn in [("s3-goods-balance-peers", lambda i, x: bn.loc[i, x] / gdp.loc[i, x] * 100),
                ("s3-services-balance-peers", lambda i, x: (sx.loc[i, x] - sm.loc[i, x]) / gdp.loc[i, x] * 100),
                ("s3-services-share", lambda i, x: sx.loc[i, x] / (sx.loc[i, x] + bx.loc[i, x]) * 100),
                ("s3-current-account", lambda i, x: ca.loc[i, x])]:
    c = L.chart(cid); mx = 0
    for s in c["data"]["series"]:
        for x, y in zip(s["x"], s["y"]):
            if y is not None:
                mx = max(mx, abs(y - fn(s["iso3"], x)))
    A(f"{cid} data", "all series max abs diff", 0, mx, "WDI BoP", tol=0.0005)
c = L.chart("s3-goods-balance"); mx = 0
for s in c["data"]["series"]:
    w = bx if s["name"] == "Goods exports" else bm if s["name"] == "Goods imports" else bn
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - w.loc["SEN", x] / 1e9))
A("s3-goods-balance data", "all series max abs diff (bn)", 0, mx, fbx, tol=0.00005)
c = L.chart("s3-services-balance"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        ref = sx.loc["SEN", x] if s["name"] == "Services exports" else sm.loc["SEN", x] if s["name"] == "Services imports" else sb[x]
        mx = max(mx, abs(y - ref / 1e9))
A("s3-services-balance data", "all series max abs diff (bn)", 0, mx, fsx, tol=0.00005)
cs = ca.loc["SEN", 2003:2023]
A("s3/s3-current-account", "CA deficit years", "21 of 21", f"{int((cs < 0).sum())} of {int(cs.notna().sum())}", fca)
A("s3/s3-current-account", "CA avg", -8.6, cs.mean(), fca)
A("s3/s3-current-account", "CA widest", -19.9, cs.min(), fca)
A("s3/s3-current-account", "CA widest year", 2022, int(cs.idxmin()), fca)
A("s3/s3-current-account", "CA 2023", -19.8, cs[2023], fca)
A("s3/s3-current-account", "G&S balance % GDP 2023", -25.8, gs.loc["SEN", 2023] / gdp.loc["SEN", 2023] * 100, fgs)
shs = sx.loc["SEN"] / (sx.loc["SEN"] + bx.loc["SEN"]) * 100
A("s3/s3-services-share", "services share 2003", 31.1, shs[2003], fsx)
A("s3/s3-services-share", "services share 2023", 21.1, shs[2023], fsx)
A("s3/s3-services-share", "services share peak", 41.5, shs.loc[2003:2023].max(), fsx)
A("s3/s3-services-share", "peak year", 2007, int(shs.loc[2003:2023].idxmax()), fsx)

# ---- BACI vs WDI (WDI side + gaps; BACI totals from clean) ----
tm, ftm = L.wdi_wide("TM.VAL.MRCH.CD.WT"); tx, ftx = L.wdi_wide("TX.VAL.MRCH.CD.WT")
sen = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
bt = sen.groupby(["flow", "year"]).value_kusd.sum() / 1e6
c = L.chart("s3-baci-vs-wdi"); mx = 0
for s in c["data"]["series"]:
    n = s["name"]
    for x, y in zip(s["x"], s["y"]):
        if "BACI" in n:
            ref = bt[("import" if n.startswith("Imports") else "export", x)]
        elif "customs" in n:
            ref = (tm if n.startswith("Imports") else tx).loc["SEN", x] / 1e9
        else:
            ref = (bm if n.startswith("Imports") else bx).loc["SEN", x] / 1e9
        mx = max(mx, abs(y - ref))
A("s3-baci-vs-wdi data", "all series max abs diff (bn)", 0, mx, "BACI clean + WDI raw", tol=0.0006)
gi = (bt["import"] / (bm.loc["SEN"] / 1e9) - 1).loc[2003:2023] * 100
ge = (bt["export"] / (bx.loc["SEN"] / 1e9) - 1).loc[2003:2023] * 100
A("s3/s3-baci-vs-wdi", "import gap min", 30.8, gi.min(), "BACI clean / " + fbm)
A("s3/s3-baci-vs-wdi", "import gap max", 56.1, gi.max(), "BACI clean / " + fbm)
A("s3/s3-baci-vs-wdi", "import gap median", 39.8, gi.median(), "BACI clean / " + fbm)
A("s3/s3-baci-vs-wdi", "export gap min", -16.9, ge.min(), "BACI clean / " + fbx)
A("s3/s3-baci-vs-wdi", "export gap max", 26.8, ge.max(), "BACI clean / " + fbx)
A("s3/s3-baci-vs-wdi", "export gap median", 6.2, ge.median(), "BACI clean / " + fbx)
A("takeaways s3", "export years within 10%", 11, int((ge.abs() <= 10).sum()), "derived", tol=0)
A("s3/s3-baci-vs-wdi", "BACI imports 2024 bn", 14.2, bt[("import", 2024)], "data/clean/trade_sen_hs6.parquet")
A("s3/s3-baci-vs-wdi", "customs imports 2024 bn", 11.4, tm.loc["SEN", 2024] / 1e9, ftm)
A("s3/s3-baci-vs-wdi", "BACI vs customs imports 2024 %", 24.4, (bt[("import", 2024)] / (tm.loc["SEN", 2024] / 1e9) - 1) * 100, ftm)
A("s3/s3-baci-vs-wdi", "BACI exports 2024 bn", 6.8, bt[("export", 2024)], "data/clean/trade_sen_hs6.parquet")
A("s3/s3-baci-vs-wdi", "customs exports 2024 bn", 6.3, tx.loc["SEN", 2024] / 1e9, ftx)
bil = pd.read_parquet("data/clean/trade_bilateral_totals.parquet")
for iso, shown in [("CIV", 22.7), ("GHA", 10.6), ("MLI", 35.1)]:
    bi = bil[bil.importer_iso3 == iso].groupby("year").value_kusd.sum() / 1e6
    g_ = (bi / (bm.loc[iso] / 1e9) - 1).loc[2003:2023].dropna() * 100
    A("s3/s3-baci-vs-wdi", f"{iso} median import gap", shown, g_.median(), "BACI clean bilateral / " + fbm, note=f"years {g_.index.min()}-{g_.index.max()}")

# ---- Comtrade (Senegal's own report) ----
def ct(p):
    return json.load(open(p))["data"]
tot = {y: {r["flowCode"]: r["primaryValue"] for r in ct(f"data/raw/comtrade/T1.2_comtrade_preview_SEN_{y}_TOTAL.json") if r["partnerCode"] == 0}
       for y in (2023, 2024, 2025)}
fct = "data/raw/comtrade/T1.2_comtrade_preview_SEN_*"
A("s3/s3-structure-2025-comtrade", "2025 total exports bn", 10.0, tot[2025]["X"] / 1e9, fct + "2025_TOTAL.json")
fu = {}
for y in (2023, 2024, 2025):
    rows = ct(f"data/raw/comtrade/T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json")
    for r in rows:
        if r["partnerCode"] == 0 and r["flowCode"] == "X" and r.get("motCode", 0) == 0 and r.get("customsCode", "C00") == "C00" and r.get("partner2Code", 0) == 0:
            fu[(y, r["cmdCode"])] = (r["primaryValue"], r.get("netWgt"))
cf = L.chart("s3-fuel-exports-comtrade")
for s in cf["data"]["series"]:
    code = s["name"].split("HS ")[1][:4]
    for x, y in zip(s["x"], s["y"]):
        A("s3-fuel-exports-comtrade data", f"HS{code} {x} bn", y, fu[(x, code)][0] / 1e9, f"{fct}{x}_HS2709-2711_X.json", tol=0.00005)
A("s3/s3-fuel-exports-comtrade", "crude 2024 bn", 0.76, fu[(2024, "2709")][0] / 1e9, fct)
A("s3/s3-fuel-exports-comtrade", "crude 2025 bn", 2.63, fu[(2025, "2709")][0] / 1e9, fct)
A("s3/s3-fuel-exports-comtrade", "HS2711 2024 bn", 0.01, fu[(2024, "2711")][0] / 1e9, fct)
A("s3/s3-fuel-exports-comtrade", "HS2711 2025 bn", 0.21, fu[(2025, "2711")][0] / 1e9, fct)
A("s3/s3-fuel-exports-comtrade", "HS2711 2023 $m", 6.9, fu[(2023, "2711")][0] / 1e6, fct)
A("s3/s3-fuel-exports-comtrade", "HS2711 2024 $m", 11.0, fu[(2024, "2711")][0] / 1e6, fct)
A("s3/s3-fuel-exports-comtrade", "HS2710 2025 'near 1.46'", 1.46, fu[(2025, "2710")][0] / 1e9, fct)
A("s3/s3-fuel-exports-comtrade", "crude tonnes 2025 (million)", 5.12, (fu[(2025, "2709")][1] or float("nan")) / 1e9, fct, note="netWgt kg / 1e9")
A("s3/s3-fuel-export-share", "crude share 2025 %", 26.4, fu[(2025, "2709")][0] / tot[2025]["X"] * 100, fct)
A("s3-fuel-export-share data", "crude share 2024 %", 12.105, fu[(2024, "2709")][0] / tot[2024]["X"] * 100, fct, tol=0.0005)
A("s3-fuel-export-share data", "crude share 2023 %", 0.495, fu[(2023, "2709")][0] / tot[2023]["X"] * 100, fct, tol=0.0005)
ag = {}
for y in (2024, 2025):
    for r in ct(f"data/raw/comtrade/T1.2_comtrade_preview_SEN_{y}_AG2.json"):
        if r["partnerCode"] == 0 and r["flowCode"] == "X" and r.get("motCode", 0) == 0 and r.get("customsCode", "C00") == "C00" and r.get("partner2Code", 0) == 0:
            ag[(y, r["cmdCode"])] = r["primaryValue"]
A("home/s3/s3-fuel-export-share", "all fuels share 2025 %", 43.2, ag[(2025, "27")] / tot[2025]["X"] * 100, fct + "2025_AG2.json")
A("s3-fuel-export-share data", "all fuels share 2024 %", 32.711, ag[(2024, "27")] / tot[2024]["X"] * 100, fct + "2024_AG2.json", tol=0.0005)
pg = pd.read_csv("config/product_groups.csv", dtype=str).set_index("hs2")
for y, sname in [(2024, "Comtrade 2024"), (2025, "Comtrade 2025")]:
    tsum = sum(v for (yy, k), v in ag.items() if yy == y)
    grp = {}
    for (yy, k), v in ag.items():
        if yy == y and k in pg.index:
            grp[pg.loc[k, "broad_group"]] = grp.get(pg.loc[k, "broad_group"], 0) + v
    s = [x for x in L.chart("s3-structure-2025-comtrade")["data"]["series"] if x["name"].startswith(sname)][0]
    for gname, val in zip(s["x"], s["y"]):
        A("s3-structure-2025-comtrade data", f"{y} {gname} (denominator: TOTAL)", round(val, 4), grp.get(gname, 0) / tot[y]["X"] * 100, fct + f"{y}_AG2.json", tol=0.0005,
          note=f"sum of chapters / TOTAL = {tsum / tot[y]['X']:.5f}")
A("s3/s3-structure-2025-comtrade", "2025 fuels and mining %", 66.1, [x for x in L.chart("s3-structure-2025-comtrade")["data"]["series"] if x["name"].startswith("Comtrade 2025")][0]["y"][2], "chart")
# bunkers share 2024
bx_rows = ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json")
bnk = [r for r in bx_rows if r["partnerCode"] in (837, 838, 839) and r.get("motCode", 0) == 0 and r.get("partner2Code", 0) == 0 and r.get("customsCode", "C00") == "C00"]
A("s3/s3-export-partners", "bunkers share of 2024 exports %", 5.7, sum(r["primaryValue"] for r in bnk) / tot[2024]["X"] * 100, fct + "2024_TOTAL_by_partner_X.json", note=str([(r['partnerCode'], round(r['primaryValue']/1e6,1)) for r in bnk]))
# Comtrade partner shares in charts
pa = {r["id"] if "id" in r else r.get("PartnerCode"): r for r in json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]}
def ctp(rows):
    out = {}
    for r in rows:
        if r.get("motCode", 0) == 0 and r.get("partner2Code", 0) == 0 and r.get("customsCode", "C00") == "C00" and r["partnerCode"] != 0:
            iso = (pa.get(r["partnerCode"]) or {}).get("PartnerCodeIsoAlpha3", "")
            out[iso] = out.get(iso, 0) + r["primaryValue"]
    return out
cx = ctp(bx_rows)
cm = ctp(ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json"))
for cid, d_, flow in [("s3-export-partners", cx, "X"), ("s3-import-partners", cm, "M")]:
    s = [x for x in L.chart(cid)["data"]["series"] if "own report" in x["name"]][0]
    for iso, val in zip(s["x_iso3"], s["y"]):
        A(f"{cid} data (Comtrade)", f"{iso} 2024 share", round(val, 4), d_.get(iso, 0) / tot[2024][flow] * 100, fct + f"2024_TOTAL_by_partner_{flow}.json", tol=0.0005)
A("s3/s3-import-partners", "China imports own report $bn", 1.35, cm["CHN"] / 1e9, fct)
A("s3/s3-import-partners", "China share own report %", 11.8, cm["CHN"] / tot[2024]["M"] * 100, fct)
bimp = sen[(sen.flow == "import") & (sen.year == 2024)].groupby("partner_iso3").value_kusd.sum() / 1e6
A("s3/s3-import-partners", "China imports BACI $bn", 2.51, bimp["CHN"], "data/clean/trade_sen_hs6.parquet")
A("s3/s3-import-partners", "BACI - own report total gap $bn", 2.78, bimp.sum() - tot[2024]["M"] / 1e9, "BACI clean vs Comtrade TOTAL")
A("s3/s3-import-partners", "China piece of gap $bn", 1.16, bimp["CHN"] - cm["CHN"] / 1e9, "BACI clean vs Comtrade")
A("s3/s3-import-partners", "China piece of gap %", 42, (bimp["CHN"] - cm["CHN"] / 1e9) / (bimp.sum() - tot[2024]["M"] / 1e9) * 100, "derived")
A("takeaways s3", "Nicaragua share own report %", 3.3, cm.get("NIC", 0) / tot[2024]["M"] * 100, fct)
log.save()
