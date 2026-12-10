"""r5 s3 WDI: openness, exports/imports % GDP, current account, goods and services balances, services share. From data/raw/wdi bulk CSVs."""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s3")
ECON, SSA = economies() - {"TWN"}, ssa()


def ser(code, iso):
    d = wdi(code)
    return {r.year: r.value for r in d[d.iso3 == iso].itertuples()}


def nonnull(s):
    return {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}


# ---------------- openness
c = chart("s3-openness")
for s in c["data"]["series"]:
    compare_series(L, "s3-openness", nonnull(s), ser("NE.TRD.GNFS.ZS", s["iso3"]), 3, raw="wdi/NE.TRD.GNFS.ZS")
o, of = ser("NE.TRD.GNFS.ZS", "SEN"), ser("NE.TRD.GNFS.ZS", "SSF")
ms = statistics.mean(o[y] for y in range(2011, 2025)); mf = statistics.mean(of[y] for y in range(2011, 2025))
L.add("s3-openness takeaway / 71.1 (2025), 50.8 (2003), mean 2011-2024 SEN 63.1, SSF 57.8", "71.1, 50.8, 63.1, 57.8", f"{o[2025]:.2f}, {o[2003]:.2f}, {ms:.2f}, {mf:.2f}", "wdi/NE.TRD.GNFS.ZS",
      close(71.1, o[2025], dec=1) and close(50.8, o[2003], dec=1) and close(63.1, ms, dec=1) and close(57.8, mf, dec=1))
L.add("s3-openness note / SSF has values only 2011-2024 within 2003-2025", "2011-2024", f"{min(y for y in of if 2003 <= y <= 2025)}-{max(y for y in of if 2003 <= y <= 2025)}", "wdi/NE.TRD.GNFS.ZS",
      (min(y for y in of if 2003 <= y <= 2025), max(y for y in of if 2003 <= y <= 2025)) == (2011, 2024))
cov = {y: len([k for k in wdi_year_dict("NE.TRD.GNFS.ZS", y) if k in ECON]) for y in (2023, 2024, 2025)}
L.add("s3-openness note / 2024 = latest year with at least 160 economies", ">=160 in 2024, <160 in 2025", cov, "wdi/NE.TRD.GNFS.ZS", cov[2024] >= 160 and cov[2025] < 160)
v24 = {k: x for k, x in wdi_year_dict("NE.TRD.GNFS.ZS", 2024).items() if k in ECON}
c = chart("s3-openness-rank")
for row in c["data"]["rows"]:
    iso = row[1]
    if iso in ("SEN", "CIV", "GHA", "MLI"):
        rk = ranks(v24, iso)
        der = [round(v24[iso], 1), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"]
        L.add(f"s3-openness-rank / {row[0]}", row[3:6], der, "wdi/NE.TRD.GNFS.ZS 2024", close(row[3], v24[iso], dec=1) and row[4] == der[1] and row[5] == der[2])
    elif iso == "SSF":
        L.add("s3-openness-rank / SSF aggregate", row[3], round(wdi_val("NE.TRD.GNFS.ZS", "SSF", 2024), 2), "wdi", close(row[3], wdi_val("NE.TRD.GNFS.ZS", "SSF", 2024), dec=1))
    elif "all ranked" in row[0]:
        L.add("s3-openness-rank / median of all ranked", row[3], round(statistics.median(v24.values()), 2), "wdi", close(row[3], statistics.median(v24.values()), dec=1))
    elif "Sub-Saharan" in row[0]:
        md = statistics.median([x for k, x in v24.items() if k in SSA])
        L.add("s3-openness-rank / median of SSA", row[3], round(md, 2), "wdi", close(row[3], md, dec=1))

# ---------------- exports, imports % GDP
c = chart("s3-exports-imports-gdp")
for s in c["data"]["series"]:
    code = "NE.EXP.GNFS.ZS" if "exports" in s["name"] else "NE.IMP.GNFS.ZS"
    compare_series(L, "s3-exports-imports-gdp", nonnull(s), ser(code, s["iso3"]), 3, raw=f"wdi/{code}")
e25, m25 = wdi_val("NE.EXP.GNFS.ZS", "SEN", 2025), wdi_val("NE.IMP.GNFS.ZS", "SEN", 2025)
L.add("s3-exports-imports-gdp takeaway / 2025 imports 38.6, exports 32.5, gap 6.1", "38.6, 32.5, 6.1", f"{m25:.2f}, {e25:.2f}, {m25-e25:.2f}", "wdi/NE.EXP.GNFS.ZS, NE.IMP.GNFS.ZS",
      close(38.6, m25, dec=1) and close(32.5, e25, dec=1) and close(6.1, m25 - e25, dec=1))

# ---------------- current account
c = chart("s3-current-account")
ca = ser("BN.CAB.XOKA.GD.ZS", "SEN")
compare_series(L, "s3-current-account", nonnull(c["data"]["series"][0]), ca, 3, raw="wdi/BN.CAB.XOKA.GD.ZS")
yrs = [y for y in range(2003, 2024)]
gs = 100 * wdi_val("BN.GSR.GNFS.CD", "SEN", 2023) / wdi_val("NY.GDP.MKTP.CD", "SEN", 2023)
worst = min(yrs, key=lambda y: ca[y])
L.add("s3-current-account takeaway / deficit 21 of 21 years, mean -8.6, widest -19.9 (2022), 2023 CA 19.8, G&S deficit 25.8% of WDI GDP",
      "21/21, -8.6, -19.9 (2022), 19.8, 25.8",
      f"{sum(ca[y] < 0 for y in yrs)}/{len(yrs)}, {statistics.mean(ca[y] for y in yrs):.2f}, {ca[worst]:.2f} ({worst}), {-ca[2023]:.2f}, {-gs:.2f}; last year {max(ca)}; SSF series: {len(ser('BN.CAB.XOKA.GD.ZS','SSF'))} values",
      "wdi/BN.CAB.XOKA.GD.ZS, BN.GSR.GNFS.CD, NY.GDP.MKTP.CD",
      sum(ca[y] < 0 for y in yrs) == 21 and close(-8.6, statistics.mean(ca[y] for y in yrs), dec=1) and worst == 2022 and close(-19.9, ca[2022], dec=1)
      and close(19.8, -ca[2023], dec=1) and close(25.8, -gs, dec=1) and max(ca) == 2023)

# ---------------- goods balance
c = chart("s3-goods-balance")
codes = {"Goods exports": "BX.GSR.MRCH.CD", "Goods imports": "BM.GSR.MRCH.CD", "Goods balance (exports minus imports)": "BN.GSR.MRCH.CD"}
for s in c["data"]["series"]:
    code = codes[s["name"]]
    compare_series(L, "s3-goods-balance", nonnull(s), {y: v / 1e9 for y, v in ser(code, "SEN").items()}, 4, raw=f"wdi/{code}")
bx, bm, bn, gdp = ser("BX.GSR.MRCH.CD", "SEN"), ser("BM.GSR.MRCH.CD", "SEN"), ser("BN.GSR.MRCH.CD", "SEN"), ser("NY.GDP.MKTP.CD", "SEN")
yrs = list(range(2003, 2024))
pct = {y: 100 * bn[y] / gdp[y] for y in yrs}
L.add("s3-goods-balance takeaway+note / deficit 21 of 21; 2023 X 5.5, M 10.8, gap 5.3 = 17.3% GDP; X 4.4x, M 5.3x; widest $ 2023, widest % 2008 (20.2)",
      "21, 5.5, 10.8, 5.3, 17.3, 4.4, 5.3, 2023, 2008 20.2",
      f"{sum(bn[y] < 0 for y in yrs)}, {bx[2023]/1e9:.3f}, {bm[2023]/1e9:.3f}, {-bn[2023]/1e9:.3f}, {-pct[2023]:.2f}, {bx[2023]/bx[2003]:.2f}, {bm[2023]/bm[2003]:.2f}, {min(yrs, key=lambda y: bn[y])}, {min(yrs, key=lambda y: pct[y])} {-min(pct.values()):.2f}; last BoP year {max(bn)}",
      "wdi/BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD, NY.GDP.MKTP.CD",
      sum(bn[y] < 0 for y in yrs) == 21 and close(5.5, bx[2023] / 1e9, dec=1) and close(10.8, bm[2023] / 1e9, dec=1) and close(5.3, -bn[2023] / 1e9, dec=1) and close(17.3, -pct[2023], dec=1)
      and close(4.4, bx[2023] / bx[2003], dec=1) and close(5.3, bm[2023] / bm[2003], dec=1) and min(yrs, key=lambda y: bn[y]) == 2023 and min(yrs, key=lambda y: pct[y]) == 2008 and close(20.2, -pct[2008], dec=1) and max(bn) == 2023)
c = chart("s3-goods-balance-peers")
lat = {}
for s in c["data"]["series"]:
    b, g = ser("BN.GSR.MRCH.CD", s["iso3"]), ser("NY.GDP.MKTP.CD", s["iso3"])
    ref = {y: 100 * b[y] / g[y] for y in b if y in g and y >= 2003}
    compare_series(L, "s3-goods-balance-peers", nonnull(s), ref, 3, raw="wdi/BN.GSR.MRCH.CD / NY.GDP.MKTP.CD")
    if ref:
        ly = max(ref); lat[s["iso3"]] = (ly, round(ref[ly], 2), min(ref))
L.add("s3-goods-balance-peers takeaway / CIV 6.3 (2024), GHA 12.1 (2025), MLI 0.0 (2024); CIV BoP starts 2005", "CIV 6.3 2024, GHA 12.1 2025, MLI 0.0 2024",
      {k: lat.get(k) for k in ("SEN", "CIV", "GHA", "MLI")}, "wdi", lat["CIV"][:2] == (2024, 6.3) or (lat["CIV"][0] == 2024 and close(6.3, lat["CIV"][1], dec=1))
      and lat["GHA"][0] == 2025 and close(12.1, lat["GHA"][1], dec=1) and lat["MLI"][0] == 2024 and close(0.0, lat["MLI"][1], dec=1) and lat["CIV"][2] == 2005)

# ---------------- services
c = chart("s3-services-balance")
sx, sm = ser("BX.GSR.NFSV.CD", "SEN"), ser("BM.GSR.NFSV.CD", "SEN")
refs = {"Services exports": {y: v / 1e9 for y, v in sx.items()}, "Services imports": {y: v / 1e9 for y, v in sm.items()},
        "Services balance (exports minus imports)": {y: (sx[y] - sm[y]) / 1e9 for y in sx if y in sm}}
for s in c["data"]["series"]:
    compare_series(L, "s3-services-balance", nonnull(s), refs[s["name"]], 4, raw="wdi/BX.GSR.NFSV.CD, BM.GSR.NFSV.CD")
sb = {y: sx[y] - sm[y] for y in range(2003, 2024)}
L.add("s3-services-balance takeaway / 2023 X 1.5, M 4.1, deficit 2.6 (-8.5% GDP), no surplus in 21 years", "1.5, 4.1, 2.6, -8.5, 0 surplus years",
      f"{sx[2023]/1e9:.3f}, {sm[2023]/1e9:.3f}, {-sb[2023]/1e9:.3f}, {100*sb[2023]/gdp[2023]:.2f}, {sum(v > 0 for v in sb.values())}", "wdi",
      close(1.5, sx[2023] / 1e9, dec=1) and close(4.1, sm[2023] / 1e9, dec=1) and close(2.6, -sb[2023] / 1e9, dec=1) and close(-8.5, 100 * sb[2023] / gdp[2023], dec=1) and sum(v > 0 for v in sb.values()) == 0)
c = chart("s3-services-balance-peers")
lat = {}
for s in c["data"]["series"]:
    x_, m_, g = ser("BX.GSR.NFSV.CD", s["iso3"]), ser("BM.GSR.NFSV.CD", s["iso3"]), ser("NY.GDP.MKTP.CD", s["iso3"])
    ref = {y: 100 * (x_[y] - m_[y]) / g[y] for y in x_ if y in m_ and y in g and y >= 2003}
    compare_series(L, "s3-services-balance-peers", nonnull(s), ref, 3, raw="wdi/BX.GSR.NFSV.CD - BM.GSR.NFSV.CD / NY.GDP.MKTP.CD")
    if ref:
        ly = max(ref); lat[s["iso3"]] = (ly, round(ref[ly], 2), round(statistics.mean(ref.values()), 3))
L.add("s3-services-balance-peers takeaway / SEN mean -2.2 since 2003; CIV -6.2 (2024), GHA -4.0 (2025), MLI -4.8 (2024)", "-2.2; -6.2, -4.0, -4.8",
      {k: lat.get(k) for k in ("SEN", "CIV", "GHA", "MLI")}, "wdi",
      close(-2.2, lat["SEN"][2], dec=1) and lat["CIV"][0] == 2024 and close(-6.2, lat["CIV"][1], dec=1) and lat["GHA"][0] == 2025 and close(-4.0, lat["GHA"][1], dec=1) and lat["MLI"][0] == 2024 and close(-4.8, lat["MLI"][1], dec=1))
c = chart("s3-services-share")
sh = {y: 100 * sx[y] / (sx[y] + bx[y]) for y in sx if y in bx and y >= 2003}
compare_series(L, "s3-services-share", nonnull(c["data"]["series"][0]), sh, 3, raw="wdi/BX.GSR.NFSV.CD, BX.GSR.MRCH.CD")
pk = max(sh, key=sh.get)
L.add("s3-services-share takeaway / 21.1 (2023), 31.1 (2003), peak 41.5 (2007)", "21.1, 31.1, 41.5 (2007)", f"{sh[2023]:.2f}, {sh[2003]:.2f}, {sh[pk]:.2f} ({pk})", "wdi",
      close(21.1, sh[2023], dec=1) and close(31.1, sh[2003], dec=1) and close(41.5, sh[pk], dec=1) and pk == 2007)

# ---------------- BACI vs WDI: the WDI series and the gap statistics (BACI totals from the clean BACI file)
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
tot = hs6.groupby(["flow", "year"]).value_kusd.sum() / 1e6
c = chart("s3-baci-vs-wdi")
mp = {"Imports: BACI (partner-reconciled, FOB)": {y: tot["import"][y] for y in tot["import"].index},
      "Exports: BACI (partner-reconciled, FOB)": {y: tot["export"][y] for y in tot["export"].index},
      "Imports: WDI merchandise, customs basis (CIF)": {y: v / 1e9 for y, v in ser("TM.VAL.MRCH.CD.WT", "SEN").items()},
      "Exports: WDI merchandise, customs basis (FOB)": {y: v / 1e9 for y, v in ser("TX.VAL.MRCH.CD.WT", "SEN").items()},
      "Imports: WDI balance of payments (FOB)": {y: v / 1e9 for y, v in bm.items()},
      "Exports: WDI balance of payments (FOB)": {y: v / 1e9 for y, v in bx.items()}}
for s in c["data"]["series"]:
    compare_series(L, "s3-baci-vs-wdi", nonnull(s), mp[s["name"]], 3, raw="BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD")
gm = [100 * (tot["import"][y] * 1e9 / bm[y] - 1) for y in range(2003, 2024)]
gx = [100 * (tot["export"][y] * 1e9 / bx[y] - 1) for y in range(2003, 2024)]
tm24, tx24 = wdi_val("TM.VAL.MRCH.CD.WT", "SEN", 2024) / 1e9, wdi_val("TX.VAL.MRCH.CD.WT", "SEN", 2024) / 1e9
L.add("s3-baci-vs-wdi note / 2003-2023 import gap vs BoP 30.8 to 56.1 (median 39.8); export gap -16.9 to 26.8 (median 6.2)", "30.8-56.1 (39.8); -16.9-26.8 (6.2)",
      f"{min(gm):.2f}-{max(gm):.2f} ({statistics.median(gm):.2f}); {min(gx):.2f}-{max(gx):.2f} ({statistics.median(gx):.2f})", "BACI clean + wdi BoP",
      close(30.8, min(gm), dec=1) and close(56.1, max(gm), dec=1) and close(39.8, statistics.median(gm), dec=1) and close(-16.9, min(gx), dec=1) and close(26.8, max(gx), dec=1) and close(6.2, statistics.median(gx), dec=1))
L.add("s3-baci-vs-wdi takeaway / 2024 imports 14.2 vs 11.4 (24.4% higher), exports 6.8 vs 6.3", "14.2, 11.4, 24.4, 6.8, 6.3",
      f"{tot['import'][2024]:.3f}, {tm24:.3f}, {100*(tot['import'][2024]/tm24-1):.2f}, {tot['export'][2024]:.3f}, {tx24:.3f}", "BACI clean + wdi customs basis",
      close(14.2, tot["import"][2024], dec=1) and close(11.4, tm24, dec=1) and close(24.4, 100 * (tot["import"][2024] / tm24 - 1), dec=1) and close(6.8, tot["export"][2024], dec=1) and close(6.3, tx24, dec=1))
pt = pd.read_csv(os.path.join(CLEAN, "trade_peers_totals.csv"))
med = {}
for iso in ("CIV", "GHA", "MLI"):
    b = ser("BM.GSR.MRCH.CD", iso)
    p = pt[pt.country_iso3 == iso].set_index("year").imports_kusd * 1e3
    g = [100 * (p[y] / b[y] - 1) for y in range(2003, 2024) if y in b and y in p.index]
    med[iso] = (round(statistics.median(g), 2), min(y for y in range(2003, 2024) if y in b))
L.add("s3-baci-vs-wdi note / peer median import gaps CIV 22.7 (from 2005), GHA 10.6, MLI 35.1", "22.7 (2005), 10.6, 35.1", med, "BACI clean trade_peers_totals.csv + wdi BM.GSR.MRCH.CD",
      close(22.7, med["CIV"][0], dec=1) and med["CIV"][1] == 2005 and close(10.6, med["GHA"][0], dec=1) and close(35.1, med["MLI"][0], dec=1))
L.dump()
