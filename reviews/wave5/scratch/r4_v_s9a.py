"""T5.1 r4 verifier, section 9 part A: IMF DataMapper ranks and series, WDI inflation gap / bilateral RER / sector shares,
World Bank MPO April 2026 table, BCEAO Tableau 1 and annex, BCEAO bulletin WAEMU inflation."""
import sys, json, math, re, os, hashlib, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np
log = L.Log("s9a")
A = log.add
eco, ssa = L.economies(), L.ssa()
DM = "data/raw/imf/datamapper/imf_datamapper_{}.json"
def imf(ind):
    v = json.load(open(DM.format(ind)))["values"][ind]
    out = {}
    for k, ys in v.items():
        iso = {"UVK": "XKX", "WBG": "PSE"}.get(k, k)
        out[iso] = {int(y): float(x) for y, x in ys.items() if x is not None}
    return out
def ser(d, y):
    return pd.Series({k: v[y] for k, v in d.items() if y in v and k in eco})
def rk(d, y, high_best, univ=None):
    s = ser(d, y)
    g = L.rank(s, "SEN", high_best, eco)
    r = L.rank(s, "SEN", high_best, eco & ssa)
    return g, r
F = lambda ind: DM.format(ind)
def chk_rank(where, item, ind, y, high_best, shown_g, shown_r):
    d = imf(ind); g, r = rk(d, y, high_best)
    if shown_g is not None:
        A(where, f"{item} global rank", shown_g, f"{g[0]} of {g[1]}", F(ind))
    A(where, f"{item} SSA rank", shown_r, f"{r[0]} of {r[1]}", F(ind))
    return d
pc = chk_rank("s9 ranks", "inflation 2025", "PCPIPCH", 2025, False, "46 of 194", "11 of 47")
chk_rank("s9 ranks", "inflation 2024", "PCPIPCH", 2024, False, "16 of 194", "2 of 47")
A("s9 ranks", "inflation 2025 value", 1.4, pc["SEN"][2025], F("PCPIPCH")); A("s9 ranks", "inflation 2024 value", 0.8, pc["SEN"][2024], F("PCPIPCH"))
gr = chk_rank("s9 ranks", "growth 2025", "NGDP_RPCH", 2025, True, "21 of 194", "8 of 47")
A("s9 ranks", "growth 2025 value", 6.7, gr["SEN"][2025], F("NGDP_RPCH")); A("s9-growth-split", "growth 2024 value", 6.5, gr["SEN"][2024], F("NGDP_RPCH"))
db = chk_rank("s9 ranks", "debt 2025", "GGXWDG_NGDP", 2025, False, "182 of 191", "45 of 46")
chk_rank("s9 ranks", "debt 2023", "GGXWDG_NGDP", 2023, False, "180 of 191", "43 of 46")
ca = chk_rank("s9 ranks", "current account 2025", "BCA_NGDPD", 2025, True, "95 of 193", "15 of 47")
chk_rank("s9 ranks", "current account 2023", "BCA_NGDPD", 2023, True, "184 of 193", "46 of 47")
no = imf("NGDPXO_RPCH")
s = ser(no, 2025); A("s9 ranks", "non-oil growth 2025 SSA rank", "34 of 43", "%d of %d" % L.rank(s, "SEN", True, eco & ssa), F("NGDPXO_RPCH"))
A("s9 ranks", "non-oil growth global universe size (Africa-only series)", "Africa only", "Africa only" if len(set(s.index) - ssa - {"DZA", "EGY", "LBY", "MAR", "TUN", "DJI"}) == 0 else str(sorted(set(s.index) - ssa)), F("NGDPXO_RPCH"))
er = imf("EREER"); en = imf("ENEER")
chg = pd.Series({k: (v[2025] / v[2022] - 1) * 100 for k, v in er.items() if 2025 in v and 2022 in v and k in eco})
A("s9 ranks", "REER change 2022-2025 SSA rank (1 = smallest rise)", "25 of 42", "%d of %d" % L.rank(chg, "SEN", False, eco & ssa), F("EREER"))
A("s9-rer-under-peg", "REER 2022-2025 %", 8.2, chg["SEN"], F("EREER"))
A("s9-rer-under-peg", "NEER 2022-2025 %", 13.3, (en["SEN"][2025] / en["SEN"][2022] - 1) * 100, F("ENEER"))
A("s9-rer-under-peg", "REER 2023-2025 %", 5.7, (er["SEN"][2025] / er["SEN"][2023] - 1) * 100, F("EREER"))
A("s9-what-to-watch", "REER 2025 level (2010=100)", 101.1, er["SEN"][2025] / er["SEN"][2010] * 100, F("EREER"))
c = L.chart("s9-rer-under-peg")["data"]["series"]
for s_, src in [(c[0], er), (c[1], en)]:
    mx = max(abs(y - src["SEN"][x] / src["SEN"][2010] * 100) for x, y in zip(s_["x"], s_["y"]))
    A("s9-rer-under-peg data", f"{s_['name'][:30]} rebased max diff", 0, mx, F("EREER"), tol=0.0005)
# series values against charts
def series_chk(cid, name_sub, d, iso, tol=0.05):
    s_ = [x for x in L.chart(cid)["data"]["series"] if name_sub in x["name"]][0]
    mx = max(abs(y - d[iso][x]) for x, y in zip(s_["x"], s_["y"]) if y is not None)
    A(f"{cid} data", f"{s_['name'][:40]} max abs diff", 0, mx, "IMF DataMapper", tol=tol)
for iso, nm in [("SEN", "Senegal (IMF"), ("CIV", "Côte"), ("GHA", "Ghana"), ("MLI", "Mali")]:
    series_chk("s9-debt", nm, db, iso)
dbx = json.load(open(F("GGXWDG_NGDP")))["values"]["GGXWDG_NGDP"]
s_ = [x for x in L.chart("s9-debt")["data"]["series"] if x.get("iso3") == "SSF"][0]
A("s9-debt data", "SSA line = IMF group 'SSA' (Sub-Saharan Africa, analytical group) max abs diff", 0, max(abs(y - float(dbx["SSA"][str(x)])) for x, y in zip(s_["x"], s_["y"])), F("GGXWDG_NGDP"), tol=0.05,
  note="IMF WEO region SSQ (Sub-Saharan Africa (Region)) is 1.7-4.2 pts higher: " + str({x: round(float(dbx["SSQ"][str(x)]) - y, 1) for x, y in zip(s_["x"], s_["y"])}))
for iso, nm in [("SEN", "Current account (IMF"), ("CIV", "Côte"), ("GHA", "Ghana"), ("MLI", "Mali")]:
    series_chk("s9-current-account", nm, ca, iso)
series_chk("s9-current-account", "Trade balance", imf("BT_GDP"), "SEN", tol=0.0005)
series_chk("s9-growth-split", "Real GDP growth (IMF)", gr, "SEN")
series_chk("s9-growth-split", "Non-oil", no, "SEN", tol=0.0005)
series_chk("s9-fiscal-balance", "Revenue", imf("GGRXG_GDP"), "SEN", tol=0.0005)
fb = imf("GGXCNL_NGDP"); series_chk("s9-fiscal-balance", "Overall fiscal balance (IMF", fb, "SEN")
A("s9 text", "debt 2025 / 2019 (128 / 80)", "128/80", f"{db['SEN'][2025]:.0f}/{L.r1(db['SEN'][2019], 0):.0f}", F("GGXWDG_NGDP"))
A("s9 text", "debt rise 2019-2025 points (about 48)", 48, db["SEN"][2025] - db["SEN"][2019], F("GGXWDG_NGDP"), tol=0.5)
for iso, v in [("CIV", 57.1), ("GHA", 48.8), ("MLI", 40.3)]:
    A("s9 text", f"{iso} debt 2025", v, db[iso][2025], F("GGXWDG_NGDP"))
A("s9 text", "WEO debt 2023/2024/2025", "120.6/136.1/127.7", "/".join(f"{db['SEN'][y]:.1f}" for y in (2023, 2024, 2025)), F("GGXWDG_NGDP"))
A("s9 text", "CA 2023/2024/2025", "-19.8/-11.5/-1.2", "/".join(f"{ca['SEN'][y]:.1f}" for y in (2023, 2024, 2025)), F("BCA_NGDPD"))
bx, ttt, bfd, rev = imf("BX_GDP"), imf("TTT"), imf("BFD_GDP"), imf("GGRXG_GDP")
A("s9 text", "exports G&S % GDP 2023/2025", "22.8/32.4", f"{bx['SEN'][2023]:.1f}/{bx['SEN'][2025]:.1f}", F("BX_GDP"))
A("s9 text", "terms of trade 2022/2025 (2010=100)", "93/121", f"{ttt['SEN'][2022] / ttt['SEN'][2010] * 100:.0f}/{ttt['SEN'][2025] / ttt['SEN'][2010] * 100:.0f}", F("TTT"), note=f"raw 2010={ttt['SEN'].get(2010)}")
A("s9 text", "net FDI % GDP 2023/2025", "15.4/3.3", f"{bfd['SEN'][2023]:.1f}/{bfd['SEN'][2025]:.1f}", F("BFD_GDP"))
A("s9 text", "revenue excl grants 2023/2024/2025", "19.7/19.9/20.3", "/".join(f"{rev['SEN'][y]:.1f}" for y in (2023, 2024, 2025)), F("GGRXG_GDP"))
A("s9 text", "fiscal balance 2024/2025 (deficit 13.7 -> 6.4)", "-13.7/-6.4", f"{fb['SEN'][2024]:.1f}/{fb['SEN'][2025]:.1f}", F("GGXCNL_NGDP"))
A("s9 text", "non-oil growth 2024/2025", "3.0/2.2", f"{no['SEN'][2024]:.1f}/{no['SEN'][2025]:.1f}", F("NGDPXO_RPCH"))
A("s9 text", "non-oil growth avg 2015-2019", 6.2, np.mean([no["SEN"][y] for y in range(2015, 2020)]), F("NGDPXO_RPCH"))
A("s9 text", "oil contribution 2024/2025 points (3.5/4.5)", "3.5/4.5", f"{gr['SEN'][2024] - no['SEN'][2024]:.1f}/{gr['SEN'][2025] - no['SEN'][2025]:.1f}", F("NGDP_RPCH"))
# ---- WDI: inflation gap, bilateral RER, France check, sector shares ----
def wbjson(p):
    d = json.load(open(p))[1]
    rows = [(r["countryiso3code"] or r["country"]["id"], int(r["date"]), r["value"]) for r in d if r["value"] is not None]
    return pd.DataFrame(rows, columns=["iso3", "year", "v"]).pivot(index="iso3", columns="year", values="v")
fi = "data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json"; fc = "data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json"
inf, cpi = wbjson(fi), wbjson(fc)
infcsv, fcsv = L.wdi_wide("FP.CPI.TOTL.ZG")
dd = max(abs(inf.loc[i, y] - infcsv.loc[i, y]) for i in ("SEN", "CIV", "MLI", "EMU") for y in range(2010, 2026) if y in infcsv.columns and not pd.isna(infcsv.loc[i, y]))
A("s9 setup", "WDI inflation: API JSON vs bulk CSV, max abs diff 2010-2025", 0, dd, fi + " vs " + fcsv, tol=0.0005)
gap = {iso: inf.loc[iso] - inf.loc["EMU"] for iso in ("SEN", "CIV", "MLI")}
mx = 0
for s_ in L.chart("s9-inflation-gap")["data"]["series"]:
    mx = max(mx, max(abs(y - gap[s_["iso3"]][x]) for x, y in zip(s_["x"], s_["y"])))
A("s9-inflation-gap data", "3 gaps x 16 years max abs diff", 0, mx, fi, tol=0.0005)
A("s9 text", "gap 2023/2024/2025", "0.0/-1.5/-1.0", "/".join(f"{gap['SEN'][y]:.1f}".replace("-0.0", "0.0") for y in (2023, 2024, 2025)), fi)
A("s9 text", "WDI 2025 SEN vs EMU inflation", "1.5/2.5", f"{inf.loc['SEN', 2025]:.1f}/{inf.loc['EMU', 2025]:.1f}", fi)
rer = {2010: 100.0}
for y in range(2011, 2026):
    rer[y] = rer[y - 1] * (1 + inf.loc["SEN", y] / 100) / (1 + inf.loc["EMU", y] / 100)
s_ = L.chart("s9-rer-under-peg")["data"]["series"][2]
A("s9-rer-under-peg data", "bilateral RER vs EA max abs diff", 0, max(abs(y - rer[x]) for x, y in zip(s_["x"], s_["y"])), fi, tol=0.0005)
A("s9 text", "bilateral RER 2023/2025", "100.1/97.7", f"{rer[2023]:.1f}/{rer[2025]:.1f}", fi)
A("s9 text", "bilateral RER change 2023-2025 %", -2.4, (rer[2025] / rer[2023] - 1) * 100, fi)
A("s9-rer-under-peg", "bilateral RER change 2022-2025 %", -2.4, (rer[2025] / rer[2022] - 1) * 100, fi)
fr = (cpi.loc["SEN"] / cpi.loc["SEN", 2010]) / (cpi.loc["FRA"] / cpi.loc["FRA", 2010]) * 100
s_ = L.chart("s9-rer-under-peg")["data"]["series"][3]
A("s9-rer-under-peg data", "France RER max abs diff", 0, max(abs(y - fr[x]) for x, y in zip(s_["x"], s_["y"])), fc, tol=0.0005)
A("s9 text", "France RER 2025 / change since 2022", "106.5/0.3", f"{fr[2025]:.1f}/{(fr[2025] / fr[2022] - 1) * 100:.1f}", fc)
A("s9 text", "France inflation below EA 2022 and 2023", "True", str(bool(inf.loc["FRA", 2022] < inf.loc["EMU", 2022] and inf.loc["FRA", 2023] < inf.loc["EMU", 2023])), fi)
for code, nm, shown in [("NV.IND.MANF.ZS", "Manufacturing", "17.0/14.5/13.2"), ("NV.SRV.TOTL.ZS", "Services", "51.4/49.6/46.3"), ("NV.AGR.TOTL.ZS", "Agriculture", "14.3/17.4/17.1")]:
    f = f"data/raw/worldbank/wdi_{code}_2000-2025.json"; w = wbjson(f)
    A("s9-sector-shares", f"{nm} 2015/2023/2025", shown, "/".join(f"{w.loc['SEN', y]:.1f}" for y in (2015, 2023, 2025)), f)
    s_ = [x for x in L.chart("s9-sector-shares")["data"]["series"] if x["name"].startswith(nm)][0]
    A("s9-sector-shares data", f"{nm} max abs diff", 0, max(abs(y - w.loc["SEN", x]) for x, y in zip(s_["x"], s_["y"])), f, tol=0.0005)
# ---- World Bank MPO April 2026 (Senegal two-pager) ----
def txt(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return re.sub(r"\s+", " ", open(cp, encoding="utf-8").read())
MP = "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf"
mp = txt(MP)
def mrow(label):
    m = re.search(re.escape(label) + r"[^-\d]*" + r" ".join([r"(-?\d+\.\d)"] * 6), mp)
    return [float(x) for x in m.groups()] if m else None
g6 = mrow("Real GDP growth, at constant market prices")
A("s9-growth-split data", "MPO growth 2025-2028", "6.7/2.2/2.6/3.0", "/".join(f"{x:.1f}" for x in g6[2:]), MP)
A("s9-growth-split", "MPO growth 2024 (6.1)", 6.1, g6[1], MP)
ca6 = mrow("Current account balance"); db6 = mrow("Debt (% of GDP)"); fb6 = mrow("Fiscal balance")
A("s9-current-account data", "MPO CA 2023-2028", "-19.8/-12.5/-5.5/-6.2/-5.1/-5.1", "/".join(f"{x:.1f}" for x in ca6) if ca6 else "not found", MP)
A("s9-debt data", "MPO debt 2023-2028", "111.0/122.7/118.9/118.7/119.3/118.2", "/".join(f"{x:.1f}" for x in db6) if db6 else "not found", MP)
A("s9-fiscal-balance data", "MPO fiscal balance 2023-2028", "-14.8/-13.4/-8.1/-6.7/-4.9/-4.0", "/".join(f"{x:.1f}" for x in fb6) if fb6 else "not found", MP)
A("s9 quote", "MPO 'already at capacity, eases from its 2025 peak'", "found", "found" if "already at capacity, eases from its 2025 peak" in mp else "not found", MP)
# ---- BCEAO Tableau 1 (OCR p.21) and annex ----
o = open("data/raw/bceao/ocr_bop2024/page_21.txt", encoding="utf-8").read()
cag = [float(x.replace(",", ".")) for x in re.search(r"Compte courant / PIB \(%\) ((?:-?\d+,\d ?){6})", o).group(1).split()]
A("s9-current-account data", "BCEAO CA/GDP 2019-2024", "-8.1/-10.9/-12.1/-19.9/-19.8/-11.3", "/".join(f"{x:.1f}" for x in cag), "data/raw/bceao/ocr_bop2024/page_21.txt (OCR of BCEAO 2024 Tableau 1)")
gdpb = re.search(r"PIB nominal ([\d.,]+) ([\d.,]+) ([\d.,]+) ([\d.,]+) ([\d.,]+) ([\d.,]+)", o).groups()
gdpb = [float(x.replace(".", "").replace(",", ".")) for x in gdpb]
A("s9-what-to-watch", "primary income 2023 % GDP (annex p.54 / Tableau 1 GDP)", -3.7, -690068.7 / 1e3 / gdpb[4] * 100, "BCEAO 2024 p.54 + OCR p.21")
A("s9-what-to-watch", "primary income 2024 % GDP", -5.5, -1096814.1 / 1e3 / gdpb[5] * 100, "BCEAO 2024 p.54 + OCR p.21")
bt = txt("data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf")
for q, nm in [("Chine, qui absorbe 65,0% du volume", "crude volume China 65.0"), ("l'Italie (16,2%)", "Italy 16.2"), ("Pays-Bas (9,0%)", "Netherlands 9.0"), ("Espagne (8,3%)", "Spain 8.3"),
              ("First Oil de Sangomar (11 juin)", "first oil 11 June"), ("31 décembre", "GTA 31 December"), ("775 milliards", "775 bn local spending"), ("2019-04", "Loi 2019-04")]:
    A("s9 BCEAO 2024 report", nm, "found", "found" if q.replace("'", "’") in bt or q in bt else "not found", "bceao_bdp_peg_senegal_2024.pdf")
m864 = re.search(r"86[34][ ,.]?\d? milliards", bt)
A("s9 text", "Box 3: about 864 bn FCFA local spending (both projects)", "found", "found" if m864 else "not found", "bceao_bdp_peg_senegal_2024.pdf", note=m864.group(0) if m864 else "")
gr61 = re.search(r"6,1 ?%", bt)
A("s9-growth-split", "BCEAO 2024 growth 6.1%", "found", "found" if gr61 else "not found", "bceao_bdp_peg_senegal_2024.pdf")
# ---- BCEAO bulletin WAEMU inflation (Tableau 2.3.2.1 p.60) ----
bu = txt("data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf")
seg = bu[bu.find("Tableau 2.3.2.1"):bu.find("Tableau 2.3.2.2")]
nm = {"Benin": "Bénin", "Burkina Faso": "Burkina", "Côte d'Ivoire": "Côte d'Ivoire", "Guinea-Bissau": "Guinée-Bissau", "Mali": "Mali", "Niger": "Niger", "Senegal": "Sénégal", "Togo": "Togo", "WAEMU (8 countries)": "UEMOA"}
vals = {}
for en_, fr_ in nm.items():
    m = re.search(re.escape(fr_) + r" " + r" ".join([r"(-?\d+,\d)"] * 8), seg)
    v = [float(x.replace(",", ".")) for x in m.groups()]
    vals[en_] = [v[0], v[1], v[2], v[7]]
mx = 0
for s_ in L.chart("s9-waemu-inflation")["data"]["series"]:
    mx = max(mx, max(abs(a - b) for a, b in zip(s_["y"], vals[s_["name"]])))
A("s9-waemu-inflation data", "9 rows x 4 periods max abs diff", 0, mx, "BCEAO bulletin Sept 2026 p.60", tol=0.0001)
c8 = {k: v for k, v in vals.items() if not k.startswith("WAEMU")}
r25 = sorted(c8, key=lambda k: c8[k][2]).index("Senegal") + 1
r26 = sorted(c8, key=lambda k: c8[k][3]).index("Senegal") + 1
A("s9-waemu-inflation", "rank 2025 of 8 (1 = lowest)", 7, r25, "BCEAO bulletin p.60", tol=0)
A("s9-waemu-inflation", "rank Sept 2026 of 8", 2, r26, "BCEAO bulletin p.60", tol=0)
A("s9-waemu-inflation", "countries with falling prices in 2025", ">=2", str(sum(1 for v in c8.values() if v[2] < 0)), "BCEAO bulletin p.60", status="match" if sum(1 for v in c8.values() if v[2] < 0) >= 2 else "mismatch")
log.save()
