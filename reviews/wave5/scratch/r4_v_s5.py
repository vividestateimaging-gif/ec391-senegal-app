"""T5.1 r4 verifier, section 5: OECD TiVA (raw CSV), UNCTAD-Eora (raw CSV), World Bank GVC (clean only: WITS zips not on disk)."""
import sys, json, math, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s5")
A = log.add
eco, ssa = L.economies(), L.ssa()
FSH = "data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv"
FLV = "data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv"
sh = pd.read_csv(FSH, usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE"])
lv = pd.read_csv(FLV, usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE"])
AGGS = {"WXD", "G20", "W_O"}
isecon = lambda c: bool(re.fullmatch(r"[A-Z]{3}", c)) and c not in AGGS
S = sh[sh.REF_AREA.map(isecon)].pivot_table(index=["MEASURE", "REF_AREA"], columns="TIME_PERIOD", values="OBS_VALUE")
V = lv[lv.REF_AREA.map(isecon)].pivot_table(index=["MEASURE", "REF_AREA"], columns="TIME_PERIOD", values="OBS_VALUE")
fva, fwd = S.loc["EXGR_FVA"], S.loc["FEXGR_DVA"]
part = fva + fwd
A("s5 TiVA universe", "economies", 80, len(fva.index), FSH, tol=0, note=",".join(sorted(fva.index)))
tssa = [i for i in fva.index if i in ssa]
A("s5 TiVA universe", "SSA economies", 8, len(tssa), FSH, tol=0, note=",".join(tssa))
A("home/s5/s5-value-added-vs-gross", "FVA share 2022", 27.0, fva.loc["SEN", 2022], FSH)
A("s5/s5-value-added-vs-gross", "DVA 2022 USD m", 4813, V.loc[("EXGR_DVA", "SEN"), 2022], FLV, tol=0.5)
A("s5/s5-value-added-vs-gross", "FVA 2022 USD m", 1780, V.loc[("EXGR_FVA", "SEN"), 2022], FLV, tol=0.5)
A("s5/s5-value-added-vs-gross", "gross 2022 USD m", 6593, V.loc[("EXGR", "SEN"), 2022], FLV, tol=0.5)
A("s5/s5-value-added-vs-gross", "domestic share 2022", 73.0, 100 - fva.loc["SEN", 2022], FSH)
A("s5/s5-value-added-vs-gross", "FVA share 1995", 23.4, fva.loc["SEN", 1995], FSH)
A("s5/s5-value-added-vs-gross", "gross growth multiple 1995-2022", 6.4, V.loc[("EXGR", "SEN"), 2022] / V.loc[("EXGR", "SEN"), 1995], FLV)
A("s5/s5-value-added-vs-gross", "DVA 1995 USD m", 787, V.loc[("EXGR_DVA", "SEN"), 1995], FLV, tol=0.5)
c = L.chart("s5-value-added-vs-gross"); mx = 0
for s in c["data"]["series"]:
    m = "EXGR_DVA" if s["name"].startswith("Domestic") else "EXGR_FVA"
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - V.loc[(m, "SEN"), x]))
A("s5-value-added-vs-gross data", "max abs diff USD m", 0, mx, FLV, tol=0.5)
for meas, ser, iso, rk, rr, shown in [("FVA", fva, "SEN", (42, 80), (1, 8), 27.0), ("FVA", fva, "CIV", (60, 80), (4, 8), 16.2),
                                      ("FWD", fwd, "SEN", (51, 80), (7, 8), 18.5), ("FWD", fwd, "CIV", (39, 80), None, 22.3),
                                      ("PART", part, "SEN", (54, 80), (4, 8), 45.5), ("PART", part, "CIV", (67, 80), (7, 8), 38.5)]:
    v = ser[2022]
    A("home/s5/s5-rank-table", f"{iso} {meas} 2022", shown, v[iso], FSH)
    A("home/s5/s5-rank-table", f"{iso} {meas} rank of 80", rk, L.rank(v, iso=iso), FSH)
    if rr:
        A("home/s5/s5-rank-table", f"{iso} {meas} rank of 8 SSA", rr, L.rank(v, iso=iso, universe=set(tssa)), FSH)
for meas, ser, m80, m8 in [("FVA", fva, 27.4, 13.4), ("FWD", fwd, 21.6, None), ("PART", part, 50.1, 44.9)]:
    A("s5/s5-rank-table", f"median 80 {meas} 2022", m80, ser[2022].median(), FSH)
    if m8 is not None:
        A("s5/s5-rank-table", f"median 8 SSA {meas} 2022", m8, ser[2022][tssa].median(), FSH)
A("s5/s5-participation-sen-civ", "SEN part 1995", 36.0, part.loc["SEN", 1995], FSH)
A("s5/s5-participation-sen-civ", "SEN part rank 1995", (35, 80), L.rank(part[1995]), FSH)
sp = part.loc["SEN"]
A("s5/s5-participation-sen-civ", "SEN part low", 33.5, sp.min(), FSH)
A("s5/s5-participation-sen-civ", "SEN part low year", 2016, int(sp.idxmin()), FSH)
A("home/s5/s5-participation-sen-civ", "SEN backward>forward years", "28 of 28", f"{int((fva.loc['SEN'] > fwd.loc['SEN']).sum())} of {int(fva.loc['SEN'].notna().sum())}", FSH)
A("s5-participation-sen-civ", "CIV backward>forward years", "14 of 28", f"{int((fva.loc['CIV'] > fwd.loc['CIV']).sum())} of {int(fva.loc['CIV'].notna().sum())}", FSH)
for cid in ["s5-participation-sen-civ", "s5-foreign-content-share"]:
    c = L.chart(cid); mx = 0
    for s in c["data"]["series"]:
        for x, y in zip(s["x"], s["y"]):
            n = s["name"]
            if "Median of 80" in n:
                ref = fva[x].median()
            elif "Median of 8" in n:
                ref = fva[x][tssa].median()
            elif "forward" in n:
                ref = fwd.loc[s["iso3"], x]
            else:
                ref = fva.loc[s["iso3"], x]
            mx = max(mx, abs(y - ref))
    A(f"{cid} data", "all series max abs diff", 0, mx, FSH, tol=0.051)
c = L.chart("s5-ssa-participation")
for s in c["data"]["series"]:
    if s.get("iso3") is None:
        refs = [fva[2022].median(), fwd[2022].median(), part[2022].median()]
    else:
        refs = [fva.loc[s["iso3"], 2022], fwd.loc[s["iso3"], 2022], part.loc[s["iso3"], 2022]]
    for lab, y, ref in zip(s["x"], s["y"], refs):
        A("s5-ssa-participation data", f"{s.get('iso3')} {lab[:10]}", y, ref, FSH)
# export coverage
ex, fex = L.wdi_wide("NE.EXP.GNFS.CD")
cov = V.loc[("EXGR", "SEN")] * 1e6 / ex.loc["SEN"] * 100
cov = cov.dropna()
A("s5/s5-export-coverage", "TiVA cov 2022", 88.9, cov[2022], FLV + " / " + fex)
A("s5/s5-export-coverage", "TiVA cov avg 1995-2022", 81.7, cov.loc[1995:2022].mean(), FLV)
A("s5/s5-export-coverage", "TiVA cov min", 78.2, cov.loc[1995:2022].min(), FLV)
A("s5/s5-export-coverage", "TiVA cov max", 90.1, cov.loc[1995:2022].max(), FLV)
A("s5/s5-sources-disagree", "TiVA cov 2015", 80.2, cov[2015], FLV)
A("s5/s5-sources-disagree", "TiVA 2015 backward", 20.0, fva.loc["SEN", 2015], FSH)
A("s5/s5-sources-disagree", "TiVA 2015 forward", 16.5, fwd.loc["SEN", 2015], FSH)
A("s5/s5-sources-disagree", "TiVA 2015 participation", 36.5, part.loc["SEN", 2015], FSH)

# ---- TiVA by industry ----
FI = "data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv"
FIL = "data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv"
ish = pd.read_csv(FI, usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE"])
ilv = pd.read_csv(FIL, usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE"])
isen = ish[(ish.REF_AREA == "SEN") & (ish.COUNTERPART_AREA == "W")]
lsen = ilv[(ilv.REF_AREA == "SEN") & (ilv.COUNTERPART_AREA == "W")]
L_ = lsen.pivot_table(index=["MEASURE", "ACTIVITY"], columns="TIME_PERIOD", values="OBS_VALUE")
st = L.chart("s5-sectors-table")
tot22 = L_.loc[("EXGR", "_T"), 2022]; tot95 = L_.loc[("EXGR", "_T"), 1995]
for row in st["data"]["rows"]:
    code = re.search(r"\(([^)]+)\)$", row[0]).group(1)
    g = L_.loc[("EXGR", code)]
    A("s5-sectors-table", f"{code} share 2022", row[1], g[2022] / tot22 * 100, FIL)
    A("s5-sectors-table", f"{code} share 1995", row[2], g[1995] / tot95 * 100, FIL)
    A("s5-sectors-table", f"{code} FVA % of industry", row[3], L_.loc[("EXGR_FVA", code), 2022] / g[2022] * 100, FIL)
    A("s5-sectors-table", f"{code} exports USD m", row[4], g[2022], FIL, tol=0.5)
    A("s5-sectors-table", f"{code} DVA USD m", row[5], L_.loc[("EXGR_DVA", code), 2022], FIL, tol=0.5)
A("s5/s5-sectors-table", "top10 industries share", 78.2, sum(L_.loc[("EXGR", re.search(r"\(([^)]+)\)$", r[0]).group(1)), 2022] for r in st["data"]["rows"] if "(_T)" not in r[0]) / tot22 * 100, FIL)
big_ind = [a for a in codes50 if a != "_T"] if False else None
for code, shown_sh, shown_f in [("C19", 9.3, 68.2), ("A01", None, 8.2), ("C241_2431", 2.8, None)]:
    if (("EXGR", code) in L_.index):
        if shown_sh is not None:
            A("s5/s5-sectors-table", f"{code} share 2022", shown_sh, L_.loc[("EXGR", code), 2022] / tot22 * 100, FIL)
        if shown_f is not None:
            A("s5/s5-sectors-foreign-content", f"{code} FVA %", shown_f, L_.loc[("EXGR_FVA", code), 2022] / L_.loc[("EXGR", code), 2022] * 100, FIL)
    else:
        A("s5/s5-sectors-table", f"{code} present in TiVA industry file", "True", "False", FIL)
A("s5/s5-sectors-table", "basic iron and steel USD m", 184, L_.loc[("EXGR", "C241_2431"), 2022], FIL, tol=0.5)
# which industries >= 1% and min FVA
codes50 = [a for a in L_.index.get_level_values(1).unique() if ("EXGR", a) in L_.index]
c = L.chart("s5-sectors-foreign-content")
for s in c["data"]["series"]:
    pass
# forward by foreign industry (FEXGR_DVA by activity, % of total gross exports)
fw = isen[(isen.MEASURE == "FEXGR_DVA") & (isen.UNIT_MEASURE == "PT_EXGR_T") & (isen.TIME_PERIOD == 2022)].set_index("ACTIVITY").OBS_VALUE
ff = L.chart("s5-forward-foreign-industries")
names = {"Precious and non-ferrous metals": "C242_2432", "Food, beverages and tobacco": "C10T12", "Chemicals": "C20", "Coke and refined petroleum": "C19",
         "Textiles, apparel and leather": "C13T15", "Manufacture of computer, electronic and optical products": "C26",
         "Wholesale and retail trade": "G", "Basic iron and steel": "C241_2431", "All foreign industries": "_T"}
tot = 0
for row in ff["data"]["rows"]:
    code = names.get(row[0])
    if code is None:
        continue
    A("s5-forward-foreign-industries", f"{code} % of gross exports", row[1], fw.get(code, float("nan")), FI)
    A("s5-forward-foreign-industries", f"{code} USD m", row[2], fw.get(code, float("nan")) / 100 * V.loc[("EXGR", "SEN"), 2022], FI + " x " + FLV)
A("s5-forward-foreign-industries", "FEXGR_DVA _T 2022 equals 18.5", 18.5, fw.get("_T", float("nan")), FI)
eight = [names[r[0]] for r in ff["data"]["rows"] if names.get(r[0]) and names[r[0]] != "_T"]
A("s5/s5-forward-foreign-industries", "8 industries share of forward %", 50.1, sum(fw[k] for k in eight) / fw["_T"] * 100, FI, note=f"n={len(eight)}")

# ---- UNCTAD-Eora ----
FE = "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv"
E = pd.read_csv(FE).rename(columns={"Unnamed: 0": "name"}).set_index("name")
meta = L.meta()
n2i = {v: k for k, v in meta["name"].items()}
extra = {"Antigua": "ATG", "Bahamas": "BHS", "Brunei": "BRN", "Cape Verde": "CPV", "Congo": "COG", "Czech Republic": "CZE", "Cote dIvoire": "CIV",
         "North Korea": "PRK", "DR Congo": "COD", "Egypt": "EGY", "Gambia": "GMB", "Hong Kong": "HKG", "Iran": "IRN", "Kyrgyzstan": "KGZ", "Laos": "LAO",
         "Macao SAR": "MAC", "Netherlands Antilles": "ANT", "Gaza Strip": "PSE", "South Korea": "KOR", "Russia": "RUS", "Slovakia": "SVK", "Somalia": "SOM",
         "Swaziland": "SWZ", "Syria": "SYR", "Taiwan": "TWN", "TFYR Macedonia": "MKD", "Turkey": "TUR", "Former USSR": "SUN", "UAE": "ARE", "UK": "GBR",
         "USA": "USA", "Venezuela": "VEN", "Yemen": "YEM", "Rest of World": "ROW"}
def iso_of(n):
    return n2i.get(n) or extra.get(n)
E["iso3"] = [iso_of(n) for n in E.index]
unm = [n for n in E.index if E.loc[n, "iso3"] is None]
EI = E.dropna(subset=["iso3"]).set_index("iso3")
def eora(iso, y):
    g = EI.loc[iso, f"VA_exp{y}"]
    return EI.loc[iso, f"FVA{y}"] / g * 100, EI.loc[iso, f"DVX{y}"] / g * 100, g
for iso, b, f, t in [("SEN", 11.8, 32.0, 43.8), ("CIV", 7.4, 34.6, 42.1), ("GHA", 8.6, 43.0, 51.6), ("MLI", 11.5, 23.6, 35.2)]:
    bb, fff, g = eora(iso, 2015)
    A("s5/s5-eora-peers-split", f"{iso} Eora backward 2015", b, bb, FE)
    A("s5/s5-eora-peers-split", f"{iso} Eora forward 2015", f, fff, FE)
    A("s5/s5-eora-peers-split", f"{iso} Eora participation 2015", t, bb + fff, FE)
e15 = pd.DataFrame({i: eora(i, 2015)[:2] for i in EI.index}, index=["b", "f"]).T.dropna()
e15 = e15[(e15.b + e15.f) > 0]
e15["p"] = e15.b + e15.f
A("s5-eora-peers note", "Eora economies with 2015 data (mapped)", 174, len(e15), FE, tol=0, note=f"unmapped names: {unm}")
for iso, v in [("SEN", 109), ("CIV", 122), ("GHA", 76), ("MLI", 155)]:
    A("s5/s5-eora-peers", f"{iso} participation rank of 174", v, L.rank(e15.p, iso=iso)[0], FE)
e_ssa = set(i for i in e15.index if i in ssa)
A("s5-eora-peers note", "SSA economies in Eora 2015", 37, len(e_ssa), FE, tol=0)
for iso, v in [("SEN", 25), ("CIV", 30), ("GHA", 14), ("MLI", 36)]:
    A("s5/s5-eora-peers", f"{iso} participation rank SSA", v, L.rank(e15.p, iso=iso, universe=e_ssa)[0], FE)
for iso, b, f in [("SEN", 133, 46), ("GHA", 155, 10), ("MLI", 137, 111)]:
    A("s5-eora-peers-split note", f"{iso} backward rank", b, L.rank(e15.b, iso=iso)[0], FE)
    A("s5-eora-peers-split note", f"{iso} forward rank", f, L.rank(e15.f, iso=iso)[0], FE)
c = L.chart("s5-eora-peers"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        b_, f_, _ = eora(s["iso3"], x)
        mx = max(mx, abs(y - (b_ + f_)))
A("s5-eora-peers data", "all series max abs diff", 0, mx, FE, tol=0.051)
# Eora coverage vs WDI (VA_exp in thousand USD)
for iso, avg, lo, hi in [("SEN", 57.3, 43.5, 68.4), ("GHA", 38.5, 26.8, 48.1), ("MLI", 19.9, 15.6, 27.6)]:
    cv = pd.Series({y: EI.loc[iso, f"VA_exp{y}"] * 1e3 / ex.loc[iso, y] * 100 for y in range(1990, 2016)}).dropna()
    A("s5/s5-export-coverage", f"{iso} Eora cov avg 1990-2015", avg, cv.mean(), FE + " / " + fex)
    A("s5/s5-export-coverage", f"{iso} Eora cov min", lo, cv.min(), FE)
    A("s5/s5-export-coverage", f"{iso} Eora cov max", hi, cv.max(), FE)
    if iso == "SEN":
        A("s5/s5-sources-disagree", "SEN Eora cov 2015", 50.4, cv[2015], FE)
c = L.chart("s5-export-coverage"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if "TiVA" in s["name"]:
            ref = V.loc[("EXGR", s["iso3"]), x] * 1e6 / ex.loc[s["iso3"], x] * 100
        else:
            ref = EI.loc[s["iso3"], f"VA_exp{x}"] * 1e3 / ex.loc[s["iso3"], x] * 100
        mx = max(mx, abs(y - ref))
A("s5-export-coverage data", "all series max abs diff", 0, mx, FLV + " + " + FE, tol=0.051)
gc = L.chart("s5-eora-gap-check")
w2 = pd.read_parquet("data/clean/trade_world_hs2.parquet"); w2 = w2[~w2.is_world_total]
for row in gc["data"]["rows"]:
    iso = row[1]
    A("s5-eora-gap-check", f"{iso} Eora exports 2015 USD m", row[3], EI.loc[iso, "VA_exp2015"] / 1e3, FE, tol=0.5)
    A("s5-eora-gap-check", f"{iso} WDI exports 2015 USD m", row[4], ex.loc[iso, 2015] / 1e6, fex, tol=0.5)
    A("s5-eora-gap-check", f"{iso} Eora % of WDI", row[5], EI.loc[iso, "VA_exp2015"] * 1e3 / ex.loc[iso, 2015] * 100, FE)
    d = w2[(w2.exporter_iso3 == iso) & (w2.year == 2015)]
    A("s5-eora-gap-check", f"{iso} BACI goods exports 2015", row[6], d.export_value_kusd.sum() / 1e3, "trade_world_hs2 (clean)", tol=0.5)
    A("s5-eora-gap-check", f"{iso} BACI HS71 2015", row[7], d[d.hs2 == "71"].export_value_kusd.sum() / 1e3, "trade_world_hs2 (clean)", tol=0.5)
    A("s5-eora-gap-check", f"{iso} HS71 % of goods", row[8], d[d.hs2 == "71"].export_value_kusd.sum() / d.export_value_kusd.sum() * 100, "trade_world_hs2 (clean)")
    A("s5-eora-gap-check", f"{iso} Eora below gold?", str(row[9]).lower(), "yes" if EI.loc[iso, "VA_exp2015"] / 1e3 < d[d.hs2 == "71"].export_value_kusd.sum() / 1e3 else "no", "derived")

# ---- World Bank GVC (clean only) ----
FW = "data/clean/gvc_wb_country_year.csv (WITS gvc zips not on disk)"
wb = pd.read_csv("data/clean/gvc_wb_country_year.csv", low_memory=False)
print("wb tables:", wb.wb_source_table.unique())
def wbt(tbl):
    return wb[wb.wb_source_table == tbl]
oe = wbt("tiva")  # the World Bank's OECD-ICIO based table is labelled 'tiva' in the clean file
er = wbt("eora")
fo = (oe.gvcfp - oe.gvcbp) / oe.gvc
oe = oe.assign(fw=fo)
o22 = oe[oe.year == 2022].set_index("iso3")
A("s5 WB consistency", "forwardness column = (gvcfp-gvcbp)/gvc (max diff)", 0, float((oe.fw - oe.forwardness).abs().max()), FW, tol=0.00051)
A("home/s5/s5-forwardness-country", "SEN forwardness 2022", -0.15, o22.loc["SEN", "fw"], FW)
tiva80 = set(fva.index)
xtra = sorted(set(o22.index) - tiva80)
A("home/s5/s5-forwardness-country", "SEN forwardness rank of 80 (TiVA economies)", (47, 80), L.rank(o22.fw, universe=tiva80), FW, note=f"WB OECD-table 2022 has {len(o22)} rows; not in TiVA's 80: {xtra}")
A("home/s5/s5-forwardness-country", "SEN forwardness rank SSA", (8, 8), L.rank(o22.fw, universe=ssa & tiva80), FW)
A("s5/s5-forwardness-country", "CIV forwardness 2022", 0.22, o22.loc["CIV", "fw"], FW)
A("s5/s5-forwardness-country", "CIV rank", (18, 80), L.rank(o22.fw, iso="CIV", universe=tiva80), FW)
A("s5/s5-forwardness-country", "CIV SSA rank", (5, 8), L.rank(o22.fw, iso="CIV", universe=ssa), FW)
so = oe[oe.iso3 == "SEN"].set_index("year").fw
A("s5/s5-forwardness-country", "SEN negative years OECD", "28 of 28", f"{int((so < 0).sum())} of {int(so.notna().sum())}", FW)
A("s5/s5-sources-disagree", "SEN forwardness 2015 OECD", -0.12, so[2015], FW)
se = er[er.iso3 == "SEN"].set_index("year")
sef = ((se.gvcfp - se.gvcbp) / se.gvc).loc[1990:2015]
A("s5/s5-forwardness-country", "SEN Eora-table positive years", "26 of 26", f"{int((sef > 0).sum())} of {int(sef.notna().sum())}", FW)
A("s5/s5-sources-disagree", "SEN forwardness 2015 Eora", 0.46, sef[2015], FW)
sd = L.chart("s5-sources-disagree")
for row in sd["data"]["rows"]:
    if row[0].startswith("World Bank"):
        t = oe if row[1] == "OECD ICIO" else er
        r_ = t[(t.iso3 == "SEN") & (t.year == row[2])].iloc[0]
        A("s5-sources-disagree", f"WB {row[1]} {row[2]} pure backward %", row[3], r_.gvcbp / r_.gross_exports * 100, FW)
        A("s5-sources-disagree", f"WB {row[1]} {row[2]} pure forward %", row[4], r_.gvcfp / r_.gross_exports * 100, FW)
        A("s5-sources-disagree", f"WB {row[1]} {row[2]} GVC-related %", row[5], r_.gvc / r_.gross_exports * 100, FW)
A("s5/s5-wb-sectors-table", "GVC-related share 2022 (37.2)", 37.2, o22.loc["SEN", "gvc"] / o22.loc["SEN", "gross_exports"] * 100, FW)
for y, v in [(2022, 94.6), (2015, 94.8)]:
    r_ = oe[(oe.iso3 == "SEN") & (oe.year == y)].iloc[0]
    A("s5/s5-sources-disagree", f"WB OECD-table exports / TiVA gross {y}", v, r_.gross_exports / V.loc[("EXGR", "SEN"), y] * 100, FW + " / " + FLV)
c = L.chart("s5-forwardness-country"); mx = 0
for s in c["data"]["series"]:
    t = oe if "OECD" in s["name"] else er
    d = t[t.iso3 == s["iso3"]].set_index("year")
    f_ = (d.gvcfp - d.gvcbp) / d.gvc
    for x, y in zip(s["x"], s["y"]):
        mx = max(mx, abs(y - f_[x]))
A("s5-forwardness-country data", "all series max abs diff", 0, mx, FW, tol=0.0051)
FWS = "data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk)"
ws = pd.read_csv("data/clean/gvc_wb_sector.csv", low_memory=False)
ws = ws[(ws.iso3 == "SEN") & (ws.year == 2022) & (ws.wb_source_table == oe.wb_source_table.iloc[0])]
ws = ws.assign(fw=(ws.gvcfp - ws.gvcbp) / ws.gvc, sh=ws.gross_exports / ws.gross_exports.sum() * 100)
wt_ = L.chart("s5-wb-sectors-table")
for row in wt_["data"]["rows"]:
    if row[0] == "Whole economy":
        r_ = o22.loc["SEN"]
        A("s5-wb-sectors-table", "Whole economy GVC USD m", row[2], r_.gvc, FW, tol=0.5)
        A("s5-wb-sectors-table", "Whole economy GVC %", row[3], r_.gvc / r_.gross_exports * 100, FW)
        A("s5-wb-sectors-table", "Whole economy pure backward %", row[4], r_.gvcbp / r_.gross_exports * 100, FW)
        A("s5-wb-sectors-table", "Whole economy pure forward %", row[5], r_.gvcfp / r_.gross_exports * 100, FW)
        A("s5-wb-sectors-table", "Whole economy two-sided %", row[6], r_.gvcmix / r_.gross_exports * 100, FW)
        A("s5-wb-sectors-table", "Whole economy forwardness", row[7], r_.fw, FW)
        A("s5-wb-sectors-table", "sector exports sum = country total (rel diff)", 0, abs(ws.gross_exports.sum() / r_.gross_exports - 1), FWS, tol=0.001)
        continue
    r_ = ws[ws.sect_name.str.contains(re.escape(row[0][:30]), case=False) | (ws.sect_group == row[0])]
    if not len(r_):
        A("s5-wb-sectors-table", f"{row[0][:30]} found", "True", "False", FWS); continue
    r_ = r_.iloc[0]
    A("s5-wb-sectors-table", f"{row[0][:25]} share %", row[1], r_.sh, FWS)
    A("s5-wb-sectors-table", f"{row[0][:25]} GVC USD m", row[2], r_.gvc, FWS, tol=0.5)
    A("s5-wb-sectors-table", f"{row[0][:25]} GVC %", row[3], r_.gvc / r_.gross_exports * 100, FWS)
    A("s5-wb-sectors-table", f"{row[0][:25]} pure backward %", row[4], r_.gvcbp / r_.gross_exports * 100, FWS)
    A("s5-wb-sectors-table", f"{row[0][:25]} pure forward %", row[5], r_.gvcfp / r_.gross_exports * 100, FWS)
    A("s5-wb-sectors-table", f"{row[0][:25]} two-sided %", row[6], r_.gvcmix / r_.gross_exports * 100, FWS)
    A("s5-wb-sectors-table", f"{row[0][:25]} forwardness", row[7], r_.fw, FWS)
    lean = "upstream" if round(r_.fw, 2) > 0 else "downstream" if round(r_.fw, 2) < 0 else "in the middle"
    A("s5-wb-sectors-table", f"{row[0][:25]} leans", row[8], lean, FWS)
top3 = ws.sort_values("gvc", ascending=False).head(3)
A("s5/s5-wb-sectors-table", "top3 share of GVC-related trade %", 45.8, top3.gvc.sum() / ws.gvc.sum() * 100, FWS)
big = ws[ws.sh >= 1.0]
A("s5/s5-forwardness-sectors", "sectors >=1% of exports", 19, len(big), FWS, tol=0)
r2 = big.fw.round(2)
A("s5/s5-forwardness-sectors", "upstream/downstream/middle", "10/8/1", f"{int((r2 > 0).sum())}/{int((r2 < 0).sum())}/{int((r2 == 0).sum())}", FWS)
log.save()
