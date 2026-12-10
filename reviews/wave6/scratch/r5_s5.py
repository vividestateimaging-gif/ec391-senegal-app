"""r5 s5: value chains. TiVA and UNCTAD-Eora from data/raw; World Bank GVC (WITS) from data/clean (raw zip not on disk);
WDI exports from raw; BACI from clean."""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s5")
SSA = ssa()
AGG = {"A5_A7", "APEC", "ASEAN", "E", "EA19", "EU15", "EU27_2020", "EU28", "EU28XEU15", "F", "G20", "NAFTA", "OECD", "S2", "S2_S8", "WXD", "WXOECD", "W_O"}
lv = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainlv_total_allareas.csv"), usecols=["MEASURE", "REF_AREA", "TIME_PERIOD", "OBS_VALUE"])
sh = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainsh_total_allareas.csv"), usecols=["MEASURE", "REF_AREA", "TIME_PERIOD", "OBS_VALUE"])
lv = lv[~lv.REF_AREA.isin(AGG)]; sh = sh[~sh.REF_AREA.isin(AGG)]
TV = lv.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
TS = sh.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
econ = sorted(set(lv.REF_AREA))
tssa = [k for k in econ if k in SSA]
L.add("s5 TiVA / 80 economies, 8 Sub-Saharan (AGO, CIV, CMR, COD, NGA, SEN, STP, ZAF)", "80, 8", f"{len(econ)}, {len(tssa)} {tssa}", "oecd_tiva/tiva2025_*_total_allareas.csv", len(econ) == 80 and len(tssa) == 8)
bwd = TS["EXGR_FVA"]; fwd = TS["FEXGR_DVA"]; par = bwd + fwd


def yr(s, y):
    return {k: s.get((k, y)) for k in econ if (k, y) in s.index}


# foreign content and participation series
c = chart("s5-foreign-content-share")
for s in c["data"]["series"]:
    if s.get("iso3") in ("SEN", "CIV"):
        ref = {y: bwd[(s["iso3"], y)] for y in range(1995, 2023)}
    elif "80" in s["name"]:
        ref = {y: statistics.median(yr(bwd, y).values()) for y in range(1995, 2023)}
    else:
        ref = {y: statistics.median([v for k, v in yr(bwd, y).items() if k in SSA]) for y in range(1995, 2023)}
    compare_series(L, "s5-foreign-content-share", s, ref, 1, raw="oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA share)")
c = chart("s5-participation-sen-civ")
for s in c["data"]["series"]:
    ref = {y: (bwd if "backward" in s["name"] else fwd)[(s["iso3"], y)] for y in range(1995, 2023)}
    compare_series(L, "s5-participation-sen-civ", s, ref, 1, raw="oecd_tiva mainsh (EXGR_FVA, FEXGR_DVA)")
yrs = range(1995, 2023)
L.add("s5-participation-sen-civ takeaway / 2022: 27.0, 18.5, 45.5 (36.0 in 1995); SEN backward > forward 28 of 28; CIV 14 of 28", "27.0, 18.5, 45.5, 36.0, 28, 14",
      f"{bwd[('SEN',2022)]:.2f}, {fwd[('SEN',2022)]:.2f}, {par[('SEN',2022)]:.2f}, {par[('SEN',1995)]:.2f}, {sum(bwd[('SEN',y)] > fwd[('SEN',y)] for y in yrs)}, {sum(bwd[('CIV',y)] > fwd[('CIV',y)] for y in yrs)}",
      "oecd_tiva", close(27.0, bwd[("SEN", 2022)], dec=1) and close(18.5, fwd[("SEN", 2022)], dec=1) and close(45.5, par[("SEN", 2022)], dec=1) and close(36.0, par[("SEN", 1995)], dec=1)
      and sum(bwd[("SEN", y)] > fwd[("SEN", y)] for y in yrs) == 28 and sum(bwd[("CIV", y)] > fwd[("CIV", y)] for y in yrs) == 14)
# rank table and SSA bars (2022)
c = chart("s5-rank-table")
bad = []
for row, ser_ in zip(c["data"]["rows"], (bwd, fwd, par)):
    v = yr(ser_, 2022)
    rs, rc = rank_of(v, "SEN"), rank_of(v, "CIV")
    rss, rcs = rank_of(v, "SEN", True, SSA), rank_of(v, "CIV", True, SSA)
    der = [round(v["SEN"], 1), f"{rs[0]} of {rs[1]}", f"{rss[0]} of {rss[1]}", round(v["CIV"], 1), f"{rc[0]} of {rc[1]}", f"{rcs[0]} of {rcs[1]}",
           round(statistics.median(v.values()), 1), round(statistics.median([x for k, x in v.items() if k in SSA]), 1)]
    ok = close(row[1], v["SEN"], dec=1) and row[2:4] == der[1:3] and close(row[4], v["CIV"], dec=1) and row[5:7] == der[4:6] and close(row[7], der[6], dec=1) and close(row[8], der[7], dec=1)
    if not ok:
        bad.append((row[0], row[1:], der))
L.add("s5-rank-table / 3 rows x 8 values (2022)", "24 values", bad or "all equal", "oecd_tiva", not bad)
c = chart("s5-ssa-participation")
bad = []
v_b, v_f, v_p = yr(bwd, 2022), yr(fwd, 2022), yr(par, 2022)
for s in c["data"]["series"]:
    if s.get("iso3"):
        ref = [v_b[s["iso3"]], v_f[s["iso3"]], v_p[s["iso3"]]]
    else:
        ref = [statistics.median(v_b.values()), statistics.median(v_f.values()), statistics.median(v_p.values())]
    if not all(close(a, b, dec=1) for a, b in zip(s["y"], ref)):
        bad.append((s["name"], s["y"], [round(x, 2) for x in ref]))
order = sorted([k for k in v_p if k in SSA], key=lambda k: v_p[k], reverse=True)
shown_order = [s["iso3"] for s in c["data"]["series"] if s.get("iso3")]
L.add("s5-ssa-participation / 9 series x 3 bars, ordered by participation", "27 bars", bad or f"all equal; order equal: {order == shown_order}", "oecd_tiva", not bad and order == shown_order)
L.add("s5-ssa-participation takeaway+note / COD leads 61.3; median of 80 50.1; highest forward NGA 47.8, COD 42.1", "61.3, 50.1, 47.8, 42.1",
      f"{order[0]} {v_p[order[0]]:.2f}, {statistics.median(v_p.values()):.2f}, {sorted([(round(v_f[k],2), k) for k in v_f if k in SSA], reverse=True)[:2]}", "oecd_tiva",
      order[0] == "COD" and close(61.3, v_p["COD"], dec=1) and close(50.1, statistics.median(v_p.values()), dec=1) and close(47.8, v_f["NGA"], dec=1) and close(42.1, v_f["COD"], dec=1)
      and sorted([(v_f[k], k) for k in v_f if k in SSA], reverse=True)[0][1] == "NGA")
L.add("s5-foreign-content-share takeaway / SEN 27.0 vs median 27.4 (80) and 13.4 (8), 42 of 80, 1 of 8; CIV 16.2", "27.0, 27.4, 13.4, 42/80, 1/8, 16.2",
      f"{v_b['SEN']:.2f}, {statistics.median(v_b.values()):.2f}, {statistics.median([x for k, x in v_b.items() if k in SSA]):.2f}, {rank_of(v_b,'SEN')}, {rank_of(v_b,'SEN',True,SSA)}, {v_b['CIV']:.2f}", "oecd_tiva",
      close(27.0, v_b["SEN"], dec=1) and close(27.4, statistics.median(v_b.values()), dec=1) and close(13.4, statistics.median([x for k, x in v_b.items() if k in SSA]), dec=1) and rank_of(v_b, "SEN") == (42, 80) and rank_of(v_b, "SEN", True, SSA) == (1, 8) and close(16.2, v_b["CIV"], dec=1))
# value added vs gross
c = chart("s5-value-added-vs-gross")
for s in c["data"]["series"]:
    m = "EXGR_DVA" if "Domestic" in s["name"] else "EXGR_FVA"
    compare_series(L, "s5-value-added-vs-gross", s, {y: TV[m][("SEN", y)] for y in range(1995, 2023)}, 0, raw="oecd_tiva/tiva2025_mainlv_total_allareas.csv")
g22, d22, f22, g95 = TV["EXGR"][("SEN", 2022)], TV["EXGR_DVA"][("SEN", 2022)], TV["EXGR_FVA"][("SEN", 2022)], TV["EXGR"][("SEN", 1995)]
L.add("s5-value-added-vs-gross takeaway / 2022 gross 6,593, DVA 4,813 (73.0%), FVA 1,780 (27.0%); 6.4x since 1995; FVA share 23.4 -> 27.0", "6593, 4813, 73.0, 1780, 27.0, 6.4, 23.4",
      f"{g22:.0f}, {d22:.0f}, {100*d22/g22:.2f}, {f22:.0f}, {100*f22/g22:.2f}, {g22/g95:.2f}, {100*TV['EXGR_FVA'][('SEN',1995)]/g95:.2f}", "oecd_tiva levels",
      close(6593, g22, dec=0) and close(4813, d22, dec=0) and close(73.0, 100 * d22 / g22, dec=1) and close(1780, f22, dec=0) and close(27.0, 100 * f22 / g22, dec=1) and close(6.4, g22 / g95, dec=1) and close(23.4, 100 * TV["EXGR_FVA"][("SEN", 1995)] / g95, dec=1))
# Eora
eo = pd.read_csv(os.path.join(RAW, "unctad_eora_gvc", "Database_GVC_2018update_rev0323.csv"))
eo = eo.rename(columns={eo.columns[0]: "name"}).set_index("name")
cl = pd.read_csv(os.path.join(CLEAN, "gvc_country_year.csv"), keep_default_na=False)
ce = cl[(cl.source.str.startswith("UNCTAD")) & (cl.year == 2015) & (cl.gross_exports != "")]
# map raw names to iso3 by value: the clean file's gross_exports (USD m) equals raw VA_exp2015 / 1000
val2iso = {round(float(g) * 1000, 0): i for g, i in zip(ce.gross_exports, ce.iso3)}
name2iso = {}
for nm, v in eo["VA_exp2015"].items():
    if v and v > 0:
        name2iso[nm] = val2iso.get(round(v, 0))
unmapped = [n for n, i in name2iso.items() if i is None]
L.add("s5 Eora / raw rows with 2015 data map one-to-one to the clean file's iso3 (value match)", "all mapped", f"{len(name2iso)} rows, unmapped {unmapped[:5]}", "unctad_eora_gvc raw vs data/clean/gvc_country_year.csv", not unmapped)
iso2name = {i: n for n, i in name2iso.items() if i}


def eora(iso, y, kind):
    r = eo.loc[iso2name[iso]]
    g = r[f"VA_exp{y}"]
    return {"b": 100 * r[f"FVA{y}"] / g, "f": 100 * r[f"DVX{y}"] / g, "p": 100 * r[f"GVC{y}"] / g, "g": g / 1000}[kind]


c = chart("s5-eora-peers")
for s in c["data"]["series"]:
    compare_series(L, "s5-eora-peers", s, {y: eora(s["iso3"], y, "p") for y in range(1990, 2016)}, 1, raw="unctad_eora_gvc/Database_GVC_2018update_rev0323.csv (GVC / VA_exp)")
E15 = {i: eora(i, 2015, "p") for i in iso2name}
B15 = {i: eora(i, 2015, "b") for i in iso2name}
F15 = {i: eora(i, 2015, "f") for i in iso2name}
ssa_e = {i for i in E15 if i in SSA}
rk = {i: (rank_of(E15, i), rank_of(E15, i, True, SSA)) for i in ("SEN", "CIV", "GHA", "MLI")}
L.add("s5-eora-peers / 2015 participation GHA 51.6, SEN 43.8, CIV 42.1, MLI 35.2; GHA forward 43.0; ranks of 174: 109, 122, 76, 155; SSA of 37: 25, 30, 14, 36",
      "51.6, 43.8, 42.1, 35.2, 43.0; 109, 122, 76, 155 /174; 25, 30, 14, 36 /37", f"{ {k: round(E15[k],2) for k in ('GHA','SEN','CIV','MLI')} }, GHA fwd {F15['GHA']:.2f}; {rk}", "unctad_eora_gvc raw",
      all(close(v, E15[k], dec=1) for k, v in {"GHA": 51.6, "SEN": 43.8, "CIV": 42.1, "MLI": 35.2}.items()) and close(43.0, F15["GHA"], dec=1)
      and [rk[k][0] for k in ("SEN", "CIV", "GHA", "MLI")] == [(109, 174), (122, 174), (76, 174), (155, 174)] and [rk[k][1] for k in ("SEN", "CIV", "GHA", "MLI")] == [(25, 37), (30, 37), (14, 37), (36, 37)])
c = chart("s5-eora-peers-split")
bad = []
for s in c["data"]["series"]:
    ref = [B15[s["iso3"]], F15[s["iso3"]], E15[s["iso3"]]]
    if not all(close(a, b, dec=1) for a, b in zip(s["y"], ref)):
        bad.append((s["iso3"], s["y"], [round(x, 2) for x in ref]))
rb = {k: rank_of(B15, k)[0] for k in ("SEN", "GHA", "MLI")}; rf = {k: rank_of(F15, k)[0] for k in ("SEN", "GHA", "MLI")}
L.add("s5-eora-peers-split / 12 bars; backward ranks SEN 133, GHA 155, MLI 137; forward SEN 46, GHA 10, MLI 111 (of 174)", "bars; 133, 155, 137; 46, 10, 111", f"{bad or 'bars equal'}; {rb}; {rf}", "unctad_eora_gvc raw",
      not bad and rb == {"SEN": 133, "GHA": 155, "MLI": 137} and rf == {"SEN": 46, "GHA": 10, "MLI": 111})
excl = [n for n in eo.index if (not eo.loc[n, "VA_exp2015"] or eo.loc[n, "VA_exp2015"] == 0)]
L.add("s5-eora-peers note / Eora's exclusion list (0 placeholders) includes Benin, Burkina Faso, Guinea", "Benin, Burkina Faso, Guinea", [n for n in excl if n in ("Benin", "Burkina Faso", "Guinea")], "unctad_eora_gvc raw",
      all(n in excl for n in ("Benin", "Burkina Faso", "Guinea")))
# export coverage vs WDI
ne = {(r.iso3, r.year): r.value / 1e6 for r in wdi("NE.EXP.GNFS.CD").itertuples()}
c = chart("s5-export-coverage")
cov = {}
for s in c["data"]["series"]:
    if "TiVA" in s["name"]:
        ref = {y: 100 * TV["EXGR"][(s["iso3"], y)] / ne[(s["iso3"], y)] for y in range(1995, 2023)}
    else:
        ref = {y: 100 * eora(s["iso3"], y, "g") / ne[(s["iso3"], y)] for y in range(1990, 2016)}
    cov[s["name"]] = ref
    compare_series(L, "s5-export-coverage", s, ref, 1, raw="TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD")
t, e = cov["Senegal: TiVA"], cov["Senegal: Eora"]
gh, ml = cov["Ghana: Eora"], cov["Mali: Eora"]
L.add("s5-export-coverage takeaway+note / TiVA 88.9 (2022), mean 81.7, range 78.2-90.1; Eora 50.4 (2015), mean 57.3, range 43.5-68.4; GHA mean 38.5 (26.8-48.1); MLI mean 19.9 (15.6-27.6)",
      "88.9, 81.7, 78.2-90.1; 50.4, 57.3, 43.5-68.4; 38.5, 26.8-48.1; 19.9, 15.6-27.6",
      f"{t[2022]:.2f}, {np.mean(list(t.values())):.2f}, {min(t.values()):.2f}-{max(t.values()):.2f}; {e[2015]:.2f}, {np.mean(list(e.values())):.2f}, {min(e.values()):.2f}-{max(e.values()):.2f}; "
      f"{np.mean(list(gh.values())):.2f}, {min(gh.values()):.2f}-{max(gh.values()):.2f}; {np.mean(list(ml.values())):.2f}, {min(ml.values()):.2f}-{max(ml.values()):.2f}", "oecd_tiva + eora + wdi",
      all(close(a, b, dec=1) for a, b in [(88.9, t[2022]), (81.7, np.mean(list(t.values()))), (78.2, min(t.values())), (90.1, max(t.values())), (50.4, e[2015]), (57.3, np.mean(list(e.values()))),
                                          (43.5, min(e.values())), (68.4, max(e.values())), (38.5, np.mean(list(gh.values()))), (26.8, min(gh.values())), (48.1, max(gh.values())),
                                          (19.9, np.mean(list(ml.values()))), (15.6, min(ml.values())), (27.6, max(ml.values()))]))
# Eora gap check (BACI gold)
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
c = chart("s5-eora-gap-check")
bad = []
for row in c["data"]["rows"]:
    iso = row[1]
    bx = w2[(w2.exporter_iso3 == iso) & (w2.year == 2015)]
    tot, gold = bx.export_value_kusd.sum() / 1e3, bx[bx.hs2 == "71"].export_value_kusd.sum() / 1e3
    der = [round(eora(iso, 2015, "g")), round(ne[(iso, 2015)]), round(100 * eora(iso, 2015, "g") / ne[(iso, 2015)], 1), round(tot), round(gold), round(100 * gold / tot, 1), "yes" if eora(iso, 2015, "g") < gold else "no"]
    if not (all(close(a, b, dec=0) for a, b in zip([row[3], row[4], row[6], row[7]], [der[0], der[1], der[3], der[4]])) and close(row[5], der[2], dec=1) and close(row[8], der[5], dec=1) and row[9] == der[6]):
        bad.append((iso, row[3:], der))
L.add("s5-eora-gap-check / 4 rows (Eora total, WDI, coverage, BACI total, gold, gold share, verdict)", "28 values", bad or "all equal", "eora raw + wdi NE.EXP.GNFS.CD + BACI clean", not bad)
# sources disagree (TiVA and Eora rows; WB rows from the clean WB GVC file)
wb = pd.read_csv(os.path.join(CLEAN, "gvc_wb_country_year.csv"))
wbs = wb[wb.iso3 == "SEN"]
c = chart("s5-sources-disagree")
bad = []
for row in c["data"]["rows"]:
    y = row[2]
    if row[0].startswith("OECD TiVA"):
        der = [bwd[("SEN", y)], fwd[("SEN", y)], par[("SEN", y)], None, 100 * TV["EXGR"][("SEN", y)] / ne[("SEN", y)]]
    elif row[0].startswith("UNCTAD"):
        der = [B15["SEN"], F15["SEN"], E15["SEN"], None, 100 * eora("SEN", 2015, "g") / ne[("SEN", 2015)]]
    else:
        tab = "eora" if row[1] == "Eora26" else None
        r = wbs[(wbs.year == y) & ((wbs.wb_source_table == "eora") if tab else (wbs.wb_source_table != "eora"))]
        r = r.iloc[0]
        der = [r.pure_backward_share, r.pure_forward_share, r.gvc_share, r.forwardness, 100 * r.gross_exports / ne[("SEN", y)]]
    ok = all(close(a, b, dec=1) for a, b in zip([row[3], row[4], row[5], row[8]], [der[0], der[1], der[2], der[4]])) and (der[3] is None or close(row[6], der[3], dec=2))
    if not ok:
        bad.append((row[0][:20], row[1], y, [row[3], row[4], row[5], row[6], row[8]], [None if x is None else round(x, 3) for x in der]))
L.add("s5-sources-disagree / 6 rows (TiVA and Eora from raw, World Bank rows from data/clean/gvc_wb_country_year.csv)", "6 rows", bad or "all equal", "oecd_tiva + eora raw + WB GVC clean + wdi", not bad,
      "World Bank GVC raw zip (gvc_trade.zip) is not on disk; its manifest row exists")
r22 = wbs[(wbs.year == 2022) & (wbs.wb_source_table != "eora")].iloc[0]; r15 = wbs[(wbs.year == 2015) & (wbs.wb_source_table != "eora")].iloc[0]
L.add("s5-sources-disagree note / WB OECD-table export total = 94.6% of TiVA's (2022), 94.8% (2015); takeaway gap 7.3 points; TiVA covers 80.2% vs Eora 50.4% (2015)", "94.6, 94.8, 7.3, 80.2, 50.4",
      f"{100*r22.gross_exports/TV['EXGR'][('SEN',2022)]:.2f}, {100*r15.gross_exports/TV['EXGR'][('SEN',2015)]:.2f}, {E15['SEN']-par[('SEN',2015)]:.2f}, {100*TV['EXGR'][('SEN',2015)]/ne[('SEN',2015)]:.2f}, {100*eora('SEN',2015,'g')/ne[('SEN',2015)]:.2f}",
      "WB GVC clean + oecd_tiva + eora + wdi", close(94.6, 100 * r22.gross_exports / TV["EXGR"][("SEN", 2022)], dec=1) and close(94.8, 100 * r15.gross_exports / TV["EXGR"][("SEN", 2015)], dec=1)
      and close(7.3, E15["SEN"] - par[("SEN", 2015)], dec=1) and close(80.2, 100 * TV["EXGR"][("SEN", 2015)] / ne[("SEN", 2015)], dec=1) and close(50.4, 100 * eora("SEN", 2015, "g") / ne[("SEN", 2015)], dec=1))
# forwardness country (WB clean)
c = chart("s5-forwardness-country")
for s in c["data"]["series"]:
    tab_eora = "Eora" in s["name"]
    d = wb[(wb.iso3 == s["iso3"]) & ((wb.wb_source_table == "eora") if tab_eora else (wb.wb_source_table != "eora"))]
    compare_series(L, "s5-forwardness-country", s, dict(zip(d.year, d.forwardness)), 2, raw="data/clean/gvc_wb_country_year.csv (WB GVC, WITS)")
oe = wb[(wb.wb_source_table == "tiva") & (wb.year == 2022) & (~wb.iso3.isin(["ROW", "WLD"]))]  # OECD tables, 80 economies
oe = {r.iso3: r.forwardness for r in oe.itertuples()}
so = wbs[wbs.wb_source_table != "eora"]; se_ = wbs[wbs.wb_source_table == "eora"]
L.add("s5-forwardness-country / OECD negative 28/28 (-0.15 in 2022), Eora positive 26/26 (0.46 in 2015), OECD 2015 -0.12; 2022 rank 47 of 80, 8 of 8; CIV 0.22",
      "28/28, -0.15, 26/26, 0.46, -0.12, 47/80, 8/8, 0.22",
      f"{(so.forwardness < 0).sum()}/{len(so)}, {so[so.year==2022].forwardness.iloc[0]:.3f}, {(se_[se_.year<=2015].forwardness > 0).sum()}/{len(se_[se_.year<=2015])}, {se_[se_.year==2015].forwardness.iloc[0]:.3f}, "
      f"{so[so.year==2015].forwardness.iloc[0]:.3f}, {rank_of(oe,'SEN')}, {rank_of(oe,'SEN',True,SSA)}, {oe['CIV']:.3f}", "WB GVC clean",
      (so.forwardness < 0).sum() == len(so) == 28 and close(-0.15, so[so.year == 2022].forwardness.iloc[0], dec=2) and (se_[se_.year <= 2015].forwardness > 0).sum() == 26
      and close(0.46, se_[se_.year == 2015].forwardness.iloc[0], dec=2) and close(-0.12, so[so.year == 2015].forwardness.iloc[0], dec=2) and rank_of(oe, "SEN") == (47, 80) and rank_of(oe, "SEN", True, SSA) == (8, 8) and close(0.22, oe["CIV"], dec=2))
# sectors (WB clean)
ws = pd.read_csv(os.path.join(CLEAN, "gvc_wb_sector.csv"))
w22 = ws[(ws.iso3 == "SEN") & (ws.year == 2022) & (ws.wb_source_table != "eora")]
big = w22[w22.sector_share_of_exports >= 1.0].sort_values("gvc", ascending=False)
c = chart("s5-wb-sectors-table")
bad = []
for row, r in zip(c["data"]["rows"][:-1], big.itertuples()):
    nm = r.sect_name.split("-", 1)[-1] if "-" in str(r.sect_name)[:3] else r.sect_name
    der = [round(r.sector_share_of_exports, 1), round(r.gvc), round(r.gvc_share, 1), round(r.pure_backward_share, 1), round(r.pure_forward_share, 1), round(r.two_sided_share, 1), round(r.forwardness, 2)]
    lean = "upstream" if round(r.forwardness, 2) > 0 else ("downstream" if round(r.forwardness, 2) < 0 else "in the middle")
    if not (all(close(a, b, dec=1) for a, b in zip(row[1:7], der[:6])) and close(row[7], der[6], dec=2) and row[8] == lean):
        bad.append((row[0][:40], row[1:], der, lean))
L.add("s5-wb-sectors-table / 19 sector rows (>=1% of exports, by GVC-related trade)", f"{len(c['data']['rows'])-1} rows", bad[:4] or f"all equal ({len(big)} sectors in data)", "data/clean/gvc_wb_sector.csv", not bad and len(big) == 19)
tot = w22.gvc.sum()
top3 = big.head(3)
L.add("s5-wb-sectors-table takeaway / top 3 = 45.8% of GVC-related trade; economy-wide 37.2%", "45.8, 37.2", f"{100*top3.gvc.sum()/tot:.2f}, {100*tot/w22.gross_exports.sum():.2f}", "WB GVC clean",
      close(45.8, 100 * top3.gvc.sum() / tot, dec=1) and close(37.2, 100 * tot / w22.gross_exports.sum(), dec=1))
c = chart("s5-forwardness-sectors")
s = c["data"]["series"][0]
fw = big.set_index("sect_name").forwardness
srt = big.sort_values("forwardness", ascending=False)
okv = len(s["y"]) == 19 and all(close(a, b, dec=2) for a, b in zip(s["y"], srt.forwardness.tolist()))
up, dn = (srt.forwardness.round(2) > 0).sum(), (srt.forwardness.round(2) < 0).sum()
L.add("s5-forwardness-sectors / 19 bars sorted; 10 upstream, 8 downstream, 1 middle; metal ores 0.76, accommodation -0.97, refined -0.73, food -0.56", "19, 10, 8, 1",
      f"bars equal: {okv}; {up}, {dn}, {19-up-dn}", "WB GVC clean", okv and up == 10 and dn == 8)
# TiVA industries (raw industry file)
il = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainlv_industry_ssa.csv"), usecols=["MEASURE", "REF_AREA", "ACTIVITY", "Economic activity", "TIME_PERIOD", "OBS_VALUE"])
il = il[il.REF_AREA == "SEN"].pivot_table(index=["ACTIVITY", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
c = chart("s5-sectors-table")
bad = []
for row in c["data"]["rows"]:
    code = row[0].split("(")[-1].rstrip(")")
    g22_, g95_ = il["EXGR"][(code, 2022)], il["EXGR"][(code, 1995)]
    der = [100 * g22_ / il["EXGR"][("_T", 2022)], 100 * g95_ / il["EXGR"][("_T", 1995)], 100 * il["EXGR_FVA"][(code, 2022)] / g22_, g22_, il["EXGR_DVA"][(code, 2022)]]
    if not (all(close(a, b, dec=1) for a, b in zip(row[1:4], der[:3])) and all(close(a, b, dec=0) for a, b in zip(row[4:6], der[3:5]))):
        bad.append((code, row[1:], [round(x, 2) for x in der]))
L.add("s5-sectors-table / 11 rows (shares 2022 and 1995, foreign content, exports, DVA)", "11 rows", bad or "all equal", "oecd_tiva/tiva2025_mainlv_industry_ssa.csv", not bad)
gs = pd.read_csv(os.path.join(CLEAN, "gvc_sector.csv"), usecols=["sector_code", "sector_level"]).drop_duplicates()
BASE = set(gs[gs.sector_level.str.startswith("base")].sector_code)
b22 = {k[0]: v for k, v in il["EXGR"].items() if k[1] == 2022 and k[0] in BASE}
top10 = sorted(b22, key=b22.get, reverse=True)[:10]
cov10 = 100 * sum(b22[k] for k in top10) / il["EXGR"][("_T", 2022)]
tab_codes = [r[0].split("(")[-1].rstrip(")") for r in c["data"]["rows"][:-1]]
L.add("s5-sectors-table / the 10 rows are the top 10 of the 50 base industries by 2022 exports", tab_codes, top10, "oecd_tiva industry (base codes from data/clean/gvc_sector.csv)", tab_codes == top10)
L.add("s5-sectors-table note / top 10 industries cover 78.2%; iron and steel TiVA 2.8% (184 m) vs BACI HS 72-73 2.9% (204 m) 2022", "78.2, 184, 2.9, 204",
      f"{cov10:.2f}, {il['EXGR'][('C241_2431',2022)]:.0f}, "
      f"{100*w2[(w2.exporter_iso3=='SEN')&(w2.year==2022)&(w2.hs2.isin(['72','73']))].export_value_kusd.sum()/w2[(w2.exporter_iso3=='SEN')&(w2.year==2022)].export_value_kusd.sum():.2f}, "
      f"{w2[(w2.exporter_iso3=='SEN')&(w2.year==2022)&(w2.hs2.isin(['72','73']))].export_value_kusd.sum()/1e3:.0f}", "oecd_tiva industry + BACI clean",
      close(78.2, cov10, dec=1) and close(184, il["EXGR"][("C241_2431", 2022)], dec=0)
      and close(2.9, 100 * w2[(w2.exporter_iso3 == "SEN") & (w2.year == 2022) & (w2.hs2.isin(["72", "73"]))].export_value_kusd.sum() / w2[(w2.exporter_iso3 == "SEN") & (w2.year == 2022)].export_value_kusd.sum(), dec=1)
      and close(204, w2[(w2.exporter_iso3 == "SEN") & (w2.year == 2022) & (w2.hs2.isin(["72", "73"]))].export_value_kusd.sum() / 1e3, dec=0),
      "78.2 is the unrounded sum (the 10 rounded shares shown add to 78.4)")
c = chart("s5-sectors-foreign-content")
names = {r[0].split(" (")[0]: r[0].split("(")[-1].rstrip(")") for r in chart("s5-sectors-table")["data"]["rows"]}
bad = []
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        code = names[x]
        ref = 100 * il["EXGR"][(code, 2022)] / il["EXGR"][("_T", 2022)] if "Share" in s["name"] else 100 * il["EXGR_FVA"][(code, 2022)] / il["EXGR"][(code, 2022)]
        if not close(y, ref, dec=1):
            bad.append((s["name"][:20], x, y, round(ref, 2)))
L.add("s5-sectors-foreign-content / 20 bars", "20 bars", bad or "all equal", "oecd_tiva industry", not bad)
# forward by foreign industry (raw mainsh industry, FEXGR_DVA by activity)
ish = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainsh_industry_ssa.csv"), usecols=["MEASURE", "REF_AREA", "ACTIVITY", "Economic activity", "TIME_PERIOD", "OBS_VALUE"])
fx = ish[(ish.REF_AREA == "SEN") & (ish.MEASURE == "FEXGR_DVA") & (ish.TIME_PERIOD == 2022)].set_index("ACTIVITY").OBS_VALUE
fxb = {k: v for k, v in fx.items() if k in BASE}
top8 = sorted(fxb, key=fxb.get, reverse=True)[:8]
code_of = {"Precious and non-ferrous metals": "C242_2432", "Food, beverages and tobacco": "C10T12", "Chemicals": "C20", "Coke and refined petroleum": "C19",
           "Textiles, apparel and leather": "C13T15", "Manufacture of computer, electronic and optical products": "C26", "Wholesale and retail trade": "G", "Basic iron and steel": "C241_2431"}
c = chart("s5-forward-foreign-industries")
bad = []
gx = TV["EXGR"][("SEN", 2022)]
for row in c["data"]["rows"]:
    v = fwd[("SEN", 2022)] if row[0].startswith("All foreign") else fx.get(code_of.get(row[0]))
    if v is None or not (close(row[1], v, dec=2) and close(row[2], v * gx / 100, dec=1)):
        bad.append((row[0], row[1], row[2], None if v is None else round(v, 3)))
L.add("s5-forward-foreign-industries / 9 rows (FEXGR_DVA share by foreign exporting base industry; USD = share x gross exports); rows = top 8 base industries",
      "9 rows", bad or f"all equal; top 8 base industries {top8}", "oecd_tiva/tiva2025_mainsh_industry_ssa.csv (FEXGR_DVA by ACTIVITY)", not bad and set(top8) == set(code_of.values()),
      "row names mapped to TiVA base-industry codes by the checker")
L.add("s5-forward-foreign-industries takeaway / eight industries carry 50.1% of 18.5%", "50.1", f"{100*sum(r[1] for r in c['data']['rows'][:-1])/fwd[('SEN',2022)]:.2f}", "oecd_tiva", close(50.1, 100 * sum(r[1] for r in c["data"]["rows"][:-1]) / fwd[("SEN", 2022)], dec=1))
L.dump()
