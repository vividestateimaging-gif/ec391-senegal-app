"""Section 5: independent re-derivation from data/raw: OECD TiVA 2025 CSVs, UNCTAD-Eora GVC CSV, WDI exports JSON,
BACI (our aggregate), World Bank GVC (WITS) gvc_trade.zip (re-downloaded, SHA-256 equal to the manifest, our aggregate)."""
import sys, os, json, zipfile, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
from r3_docs import text_of

R = Results("s5")
ECON = economies(); SSA = ssa()
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def sdict(c, name):
    for s in c["data"]["series"]:
        if s["name"] == name:
            return dict(zip(s["x"], s["y"]))
    raise KeyError(name)

# ------------------------------------------------ TiVA totals
FT = "data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv"; FS = "data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv"
lv = pd.read_csv(os.path.join(ROOT, FT)); sh = pd.read_csv(os.path.join(ROOT, FS))
ECO80 = sorted(a for a in lv.REF_AREA.unique() if len(a) == 3 and a.isalpha() and a.isupper() and a not in ("WXD",))
R.num("s5 intro / notes", "TiVA economies (3-letter areas, aggregates excluded)", 80, len(ECO80), FT, note=",".join(ECO80))
SSA8 = [a for a in ECO80 if a in SSA]
R.add("s5 intro / notes", "TiVA Sub-Saharan economies (WB region list)", "AGO, CIV, CMR, COD, NGA, SEN, STP, ZAF", ", ".join(SSA8), FT, "match" if SSA8 == ["AGO", "CIV", "CMR", "COD", "NGA", "SEN", "STP", "ZAF"] else "MISMATCH")
L = lv[lv.REF_AREA.isin(ECO80)].pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
S = sh[sh.REF_AREA.isin(ECO80)]
def shr(measure):
    d = S[S.MEASURE == measure]
    units = d.UNIT_MEASURE.unique()
    return d.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="UNIT_MEASURE", values="OBS_VALUE")
fva = shr("EXGR_FVA"); fdv = shr("FEXGR_DVA")
back = fva["PT_EXGR"] if "PT_EXGR" in fva.columns else fva.iloc[:, 0]
fwd = fdv["PT_EXGR_T"] if "PT_EXGR_T" in fdv.columns else fdv.iloc[:, 0]
part = back + fwd
def ser_of(s_, iso):
    return {int(y): float(v) for (a, y), v in s_.items() if a == iso}
# value added vs gross
c = chart("s5-value-added-vs-gross")
R.ser("s5-value-added-vs-gross", "DVA SEN", sdict(c, "Domestic value added in exports"), {int(y): L.loc[("SEN", y), "EXGR_DVA"] for y in range(1995, 2023)}, FT)
R.ser("s5-value-added-vs-gross", "FVA SEN", sdict(c, "Foreign value added in exports"), {int(y): L.loc[("SEN", y), "EXGR_FVA"] for y in range(1995, 2023)}, FT)
g22 = L.loc[("SEN", 2022)]; g95 = L.loc[("SEN", 1995)]
R.num("s5.md 5.1", "Gross exports 2022 USD m", 6593, g22.EXGR, FT, dec=0); R.num("s5.md 5.1", "FVA 2022 USD m", 1780, g22.EXGR_FVA, FT, dec=0)
R.num("s5.md 5.1", "DVA 2022 USD m", 4813, g22.EXGR_DVA, FT, dec=0); R.num("s5.md 5.1", "DVA 1995 USD m", 787, g95.EXGR_DVA, FT, dec=0)
R.num("s5.md 5.1 / home", "Foreign share 2022 (levels)", 27.0, g22.EXGR_FVA / g22.EXGR * 100, FT)
R.num("s5.md 5.1", "Domestic share 2022", 73.0, g22.EXGR_DVA / g22.EXGR * 100, FT)
R.num("s5.md 5.1", "Foreign share 1995", 23.4, g95.EXGR_FVA / g95.EXGR * 100, FT)
R.num("s5.md 5.1", "Gross exports 2022/1995", 6.4, g22.EXGR / g95.EXGR, FT)
R.num("s5 notes", "DVA + FVA = EXGR (SEN 2022, max abs gap USD m)", 0, abs(g22.EXGR_DVA + g22.EXGR_FVA - g22.EXGR), FT, tol=1.0)
# foreign content and participation series
c = chart("s5-foreign-content-share")
med80 = {y: float(np.median([back[(a, y)] for a in ECO80 if (a, y) in back.index])) for y in range(1995, 2023)}
med8 = {y: float(np.median([back[(a, y)] for a in SSA8 if (a, y) in back.index])) for y in range(1995, 2023)}
R.ser("s5-foreign-content-share", "SEN", sdict(c, "Senegal: foreign content"), ser_of(back, "SEN"), FS)
R.ser("s5-foreign-content-share", "CIV", sdict(c, "Côte d'Ivoire: foreign content"), ser_of(back, "CIV"), FS)
R.ser("s5-foreign-content-share", "median 80", sdict(c, "Median of 80 TiVA economies"), med80, FS)
R.ser("s5-foreign-content-share", "median 8 SSA", sdict(c, "Median of 8 Sub-Saharan economies in TiVA"), med8, FS)
R.num("s5 check", "Backward share (shares file) equals FVA/EXGR (levels) SEN 2022", round(g22.EXGR_FVA / g22.EXGR * 100, 1), back[("SEN", 2022)], FS)
c = chart("s5-participation-sen-civ")
for nm, s_, iso in [("Senegal: backward", back, "SEN"), ("Senegal: forward", fwd, "SEN"), ("Côte d'Ivoire: backward", back, "CIV"), ("Côte d'Ivoire: forward", fwd, "CIV")]:
    R.ser("s5-participation-sen-civ", nm, sdict(c, nm), ser_of(s_, iso), FS)
yrs = range(1995, 2023)
nb = sum(1 for y in yrs if back[("SEN", y)] > fwd[("SEN", y)]); nbc = sum(1 for y in yrs if back[("CIV", y)] > fwd[("CIV", y)])
R.num("s5-participation-sen-civ takeaway / s5.md / home", "SEN years backward > forward (of 28)", 28, nb, FS)
R.num("s5-participation-sen-civ takeaway", "CIV years backward > forward (of 28)", 14, nbc, FS)
R.num("s5.md 5.2 / home", "SEN participation 2022", 45.5, part[("SEN", 2022)], FS)
R.num("s5.md 5.2 / home", "SEN forward 2022", 18.5, fwd[("SEN", 2022)], FS)
R.num("s5.md 5.2", "SEN participation 1995", 36.0, part[("SEN", 1995)], FS)
pmin = min(yrs, key=lambda y: part[("SEN", y)])
R.add("s5.md 5.2", "Participation low 33.5% in 2016", "33.5 in 2016", f"{round(part[('SEN', pmin)], 1)} in {pmin}", FS, "match" if pmin == 2016 and round(part[("SEN", pmin)], 1) == 33.5 else "MISMATCH")
def r80(s_, y, iso, universe=None):
    vals = {a: s_[(a, y)] for a in ECO80 if (a, y) in s_.index}
    return rank_of(vals, iso, universe=universe)
r, n = r80(part, 1995, "SEN"); R.rank("s5.md 5.2", "Participation rank 1995", 35, 80, r, n, FS)
c = chart("s5-rank-table")
for row in c["data"]["rows"]:
    s_ = back if row[0].startswith("Backward") else fwd if row[0].startswith("Forward") else part
    T = f"s5-rank-table {row[0][:20]}"
    R.num(T, "SEN %", row[1], s_[("SEN", 2022)], FS)
    r, n = r80(s_, 2022, "SEN"); R.rank(T, "SEN global", *rk(row[2]), r, n, FS)
    r, n = r80(s_, 2022, "SEN", set(SSA8)); R.rank(T, "SEN SSA", *rk(row[3]), r, n, FS)
    R.num(T, "CIV %", row[4], s_[("CIV", 2022)], FS)
    r, n = r80(s_, 2022, "CIV"); R.rank(T, "CIV global", *rk(row[5]), r, n, FS)
    r, n = r80(s_, 2022, "CIV", set(SSA8)); R.rank(T, "CIV SSA", *rk(row[6]), r, n, FS)
    R.num(T, "median 80", row[7], float(np.median([s_[(a, 2022)] for a in ECO80])), FS)
    R.num(T, "median 8", row[8], float(np.median([s_[(a, 2022)] for a in SSA8])), FS)
rr = c["rank"]; r, n = r80(part, 2022, "SEN")
R.rank("s5-rank-table rank field / home", "participation global", rr["global"], rr["global_n"], r, n, FS)
r, n = r80(part, 2022, "SEN", set(SSA8)); R.rank("s5-rank-table rank field / home", "participation SSA", rr["regional"], rr["regional_n"], r, n, FS)
r, n = r80(back, 2022, "SEN"); R.rank("home / s5.md 5.1", "foreign content global", 42, 80, r, n, FS)
r, n = r80(back, 2022, "SEN", set(SSA8)); R.rank("home / s5.md 5.1", "foreign content SSA", 1, 8, r, n, FS)
c = chart("s5-ssa-participation")
for s in c["data"]["series"]:
    if s.get("iso3"):
        der = {s["x"][0]: back[(s["iso3"], 2022)], s["x"][1]: fwd[(s["iso3"], 2022)], s["x"][2]: part[(s["iso3"], 2022)]}
    else:
        der = {s["x"][0]: float(np.median([back[(a, 2022)] for a in ECO80])), s["x"][1]: float(np.median([fwd[(a, 2022)] for a in ECO80])), s["x"][2]: float(np.median([part[(a, 2022)] for a in ECO80]))}
    R.ser("s5-ssa-participation", s["name"], dict(zip(s["x"], s["y"])), der, FS)
order = sorted(SSA8, key=lambda a: -part[(a, 2022)])
R.add("s5-ssa-participation", "Order by participation: COD, NGA, ZAF, SEN, ...", ",".join(s_["iso3"] for s_ in c["data"]["series"] if s_.get("iso3")), ",".join(order), FS, "match" if order == [s_["iso3"] for s_ in c["data"]["series"] if s_.get("iso3")] else "MISMATCH")
top2f = sorted(SSA8, key=lambda a: -fwd[(a, 2022)])[:2]
R.add("s5.md 5.2 / note", "Highest forward shares: NGA 47.8, COD 42.1", "NGA, COD", ",".join(top2f), FS, "match" if top2f == ["NGA", "COD"] else "MISMATCH")
R.num("s5.md 5.3 / sources-disagree", "TiVA 2015 backward", 20.0, back[("SEN", 2015)], FS)
R.num("s5.md 5.3 / sources-disagree", "TiVA 2015 forward", 16.5, fwd[("SEN", 2015)], FS)
R.num("s5.md 5.3 / sources-disagree", "TiVA 2015 participation", 36.5, part[("SEN", 2015)], FS)

# ------------------------------------------------ TiVA by industry
FLI = "data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv"; FSI = "data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv"
x = read_xlsx_any("data/raw/oecd_tiva/TiVA_2025_structure_coverage.xlsx")["Activities-Branches"]
BASE50 = []
for i in range(len(x)):
    v0, v1 = x.iloc[i, 1], x.iloc[i, 2]
    if isinstance(v0, float) and 1 <= v0 <= 50 and isinstance(v1, str) and len(BASE50) < 50 and v0 == len(BASE50) + 1:
        BASE50.append(v1)
R.num("s5 notes", "TiVA base industries read from the coverage workbook", 50, len(BASE50), "data/raw/oecd_tiva/TiVA_2025_structure_coverage.xlsx")
li = pd.read_csv(os.path.join(ROOT, FLI), usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "TIME_PERIOD", "OBS_VALUE"])
li = li[(li.REF_AREA == "SEN") & (li.COUNTERPART_AREA == "W")]
LI = li.pivot_table(index=["ACTIVITY", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
si = pd.read_csv(os.path.join(ROOT, FSI), usecols=["MEASURE", "REF_AREA", "ACTIVITY", "COUNTERPART_AREA", "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE"])
si = si[(si.REF_AREA == "SEN") & (si.COUNTERPART_AREA == "W")]
tot22 = LI.loc[("_T", 2022), "EXGR"]; tot95 = LI.loc[("_T", 1995), "EXGR"]
ind = pd.DataFrame({a: {"ex22": LI.loc[(a, 2022), "EXGR"], "fva22": LI.loc[(a, 2022), "EXGR_FVA"], "dva22": LI.loc[(a, 2022), "EXGR_DVA"], "ex95": LI.loc[(a, 1995), "EXGR"]} for a in BASE50 if (a, 2022) in LI.index}).T
ind["sh22"] = ind.ex22 / tot22 * 100; ind["sh95"] = ind.ex95 / tot95 * 100; ind["fc"] = ind.fva22 / ind.ex22 * 100
top10 = ind.sort_values("ex22", ascending=False).head(10)
c = chart("s5-sectors-table")
codes_shown = [re.search(r"\(([^)]+)\)$", r_[0]).group(1) for r_ in c["data"]["rows"]]
R.add("s5-sectors-table", "Top 10 base industries by 2022 exports (order)", ",".join(codes_shown[:-1]), ",".join(top10.index), FLI, "match" if codes_shown[:-1] == list(top10.index) else "MISMATCH")
for r_, code in zip(c["data"]["rows"], codes_shown):
    T = f"s5-sectors-table {code}"
    if code == "_T":
        R.num(T, "exports 2022", r_[4], tot22, FLI, dec=0); R.num(T, "DVA 2022", r_[5], LI.loc[("_T", 2022), "EXGR_DVA"], FLI, dec=0)
        R.num(T, "foreign content", r_[3], LI.loc[("_T", 2022), "EXGR_FVA"] / tot22 * 100, FLI)
        continue
    q = ind.loc[code]
    R.num(T, "share 2022", r_[1], q.sh22, FLI); R.num(T, "share 1995", r_[2], q.sh95, FLI); R.num(T, "foreign content", r_[3], q.fc, FLI)
    R.num(T, "exports 2022", r_[4], q.ex22, FLI, dec=0); R.num(T, "DVA 2022", r_[5], q.dva22, FLI, dec=0)
R.num("s5-sectors-table note / s5.md", "Top 10 share of exports", 78.2, top10.ex22.sum() / tot22 * 100, FLI)
c = chart("s5-sectors-foreign-content")
nm2code = dict(zip([n for n in c["data"]["series"][0]["x"]], top10.index))
R.ser("s5-sectors-foreign-content", "share", dict(zip(c["data"]["series"][0]["x"], c["data"]["series"][0]["y"])), {n: ind.loc[k, "sh22"] for n, k in nm2code.items()}, FLI)
R.ser("s5-sectors-foreign-content", "foreign content", dict(zip(c["data"]["series"][1]["x"], c["data"]["series"][1]["y"])), {n: ind.loc[k, "fc"] for n, k in nm2code.items()}, FLI)
big1 = ind[ind.sh22 >= 1.0]
R.add("s5-sectors-table takeaway / s5.md", "Among >=1% industries: highest FC = C19 (68.2), lowest = A01 (8.2)", "C19 / A01", f"{big1.fc.idxmax()} {round(big1.fc.max(), 1)} / {big1.fc.idxmin()} {round(big1.fc.min(), 1)}", FLI,
      "match" if big1.fc.idxmax() == "C19" and big1.fc.idxmin() == "A01" else "MISMATCH")
# shares-file foreign content equals levels-file ratio for the top 10
sfc = si[(si.MEASURE == "EXGR_FVA") & (si.UNIT_MEASURE == "PT_EXGR") & (si.TIME_PERIOD == 2022)].set_index("ACTIVITY").OBS_VALUE
d_ = max(abs(sfc[k] - ind.loc[k, "fc"]) for k in top10.index if k in sfc.index)
R.num("s5 check", "Industry FC: shares file vs levels ratio, max gap (points)", 0.0, d_, FSI, tol=0.06)
# BACI cross-check
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
codes = pd.read_csv(Z.open("country_codes.csv"), keep_default_na=False, dtype={"country_code": int})
C2I = dict(zip(codes.country_code, codes.country_iso3))
w2 = pd.read_csv(Z.open("w2.csv")); w2["iso"] = w2.i.map(C2I)
FB = "data/raw/baci (our aggregate)"
b22 = w2[(w2.iso == "SEN") & (w2.year == 2022)]
R.num("s5-sectors-table note / s5.md", "BACI HS72-73 2022 USD m", 204, b22[b22.hs2.isin([72, 73])].v.sum() / 1000, FB, dec=0)
R.num("s5-sectors-table note / s5.md", "BACI HS72-73 share of goods exports 2022", 2.91, b22[b22.hs2.isin([72, 73])].v.sum() / b22.v.sum() * 100, FB)
R.num("s5-sectors-table note / s5.md", "TiVA C241_2431 2022 USD m", 184, ind.loc["C241_2431", "ex22"], FLI, dec=0)
# forward by foreign industry
fw = si[(si.MEASURE == "FEXGR_DVA") & (si.TIME_PERIOD == 2022)]
fw = fw[fw.UNIT_MEASURE == "PT_EXGR_T"].set_index("ACTIVITY").OBS_VALUE
fb = fw[[a for a in BASE50 if a in fw.index]].sort_values(ascending=False)
c = chart("s5-forward-foreign-industries")
for i, r_ in enumerate(c["data"]["rows"][:-1]):
    T = f"s5-forward-foreign-industries {r_[0][:30]}"
    R.num(T, f"share (rank {i + 1})", r_[1], fb.iloc[i], FSI, note=f"industry {fb.index[i]}")
    R.num(T, "USD m (= share x gross exports)", r_[2], fb.iloc[i] * tot22 / 100, FSI)
rt = c["data"]["rows"][-1]
R.num("s5-forward-foreign-industries total", "all foreign industries share (_T)", rt[1], fw["_T"], FSI)
R.num("s5-forward-foreign-industries total", "USD m", rt[2], fw["_T"] * tot22 / 100, FSI)
R.num("s5-forward-foreign-industries total", "Sum of base industries equals _T", round(fw["_T"], 2), fb.sum(), FSI, tol=0.02)
R.num("s5-forward-foreign-industries takeaway / s5.md", "Top 8 carry % of forward participation", 50.1, fb.iloc[:8].sum() / fw["_T"] * 100, FSI)

# ------------------------------------------------ UNCTAD-Eora
FE = "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv"
eo = pd.read_csv(os.path.join(ROOT, FE)); eo = eo.rename(columns={eo.columns[0]: "name"})
fv = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_eora_gvc/share_of_FVA_by_sector.csv"), usecols=[0, 1], keep_default_na=False)
fv.columns = ["name", "iso"]
N2I = dict(zip(fv.name, fv.iso))
eo["iso"] = eo.name.map(N2I).replace({"SDS": "SSD", "SUD": "SDN"})  # Eora's own codes for South Sudan and Sudan
page = text_of("data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html")
EXCL_NAMES = ["Belarus", "Benin", "Burkina Faso", "Congo", "Eritrea", "Ethiopia", "Guinea", "Guyana", "Libya", "Moldova", "Serbia", "Sudan", "Yemen", "Zimbabwe", "Former USSR"]
R.add("s5 Eora exclusion list", "15 names on the saved page", ", ".join(EXCL_NAMES), "all found" if all(n in page for n in EXCL_NAMES) else "missing: " + ",".join(n for n in EXCL_NAMES if n not in page), "data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html", "match" if all(n in page for n in EXCL_NAMES) else "MISMATCH")
miss = eo[eo.iso.isna()].name.tolist()
R.add("s5 Eora", "Eora rows without an ISO3 code from the sector file", "", ",".join(miss), FE, "info")
ok = eo[~eo.name.isin(EXCL_NAMES + ["Rest of World"]) & eo.iso.notna()].set_index("iso")
def eshares(y):
    d = ok[[f"DVA{y}", f"FVA{y}", f"DVX{y}"]].dropna()
    g = d[f"DVA{y}"] + d[f"FVA{y}"]
    return (d[f"FVA{y}"] / g * 100), (d[f"DVX{y}"] / g * 100), ((d[f"FVA{y}"] + d[f"DVX{y}"]) / g * 100), g / 1000
eb, ef, ep, eg = eshares(2015)
R.num("s5-eora-peers note", "Eora economies with data 2015 (after exclusions)", 174, len(ep), FE)
R.num("s5-eora-peers note", "of which Sub-Saharan", 37, int(ep.index.isin(SSA).sum()), FE)
c = chart("s5-eora-peers")
for s in c["data"]["series"]:
    der = {}
    for y in s["x"]:
        d = ok.loc[s["iso3"]]
        der[y] = (d[f"FVA{y}"] + d[f"DVX{y}"]) / (d[f"DVA{y}"] + d[f"FVA{y}"]) * 100
    R.ser("s5-eora-peers", s["name"], dict(zip(s["x"], s["y"])), der, FE)
for iso, g_, s_ in [("SEN", 109, 25), ("CIV", 122, 30), ("GHA", 76, 14), ("MLI", 155, 36)]:
    r, n = rank_of(ep.to_dict(), iso); R.rank("s5-eora-peers note / s5.md", f"{iso} participation rank 2015", g_, 174, r, n, FE)
    r, n = rank_of(ep.to_dict(), iso, universe=SSA); R.rank("s5-eora-peers note / s5.md", f"{iso} SSA rank 2015", s_, 37, r, n, FE)
for iso, b_, f_ in [("SEN", 133, 46), ("GHA", 155, 10), ("MLI", 137, 111)]:
    r, n = rank_of(eb.to_dict(), iso); R.rank("s5-eora-peers-split note", f"{iso} backward rank 2015", b_, 174, r, n, FE)
    r, n = rank_of(ef.to_dict(), iso); R.rank("s5-eora-peers-split note", f"{iso} forward rank 2015", f_, 174, r, n, FE)
c = chart("s5-eora-peers-split")
for s in c["data"]["series"]:
    iso = s["iso3"]
    R.ser("s5-eora-peers-split", s["name"], dict(zip(s["x"], s["y"])), {"Backward": eb[iso], "Forward": ef[iso], "Total GVC participation": ep[iso]}, FE)
R.num("s5.md / sources-disagree", "Eora SEN 2015 backward", 11.8, eb["SEN"], FE); R.num("s5.md / sources-disagree", "Eora SEN 2015 forward", 32.0, ef["SEN"], FE)
R.num("s5.md / sources-disagree", "Eora SEN 2015 participation", 43.8, ep["SEN"], FE)
R.num("s5.md / sources-disagree", "Participation gap Eora - TiVA 2015 (points)", 7.3, ep["SEN"] - part[("SEN", 2015)], FE)
e18 = ok.loc["SEN"]; g18 = e18.DVA2018 + e18.FVA2018
R.num("s5 takeaways 5.2", "Eora SEN 2018 nowcast backward", 11.1, e18.FVA2018 / g18 * 100, FE)
R.num("s5 takeaways 5.2", "Eora SEN 2018 nowcast forward", 31.3, e18.DVX2018 / g18 * 100, FE)
R.num("s5 takeaways 5.2", "Eora SEN 2018 nowcast participation", 42.3, (e18.FVA2018 + e18.DVX2018) / g18 * 100, FE)
gaps_ = [abs(back[(a, y)] - L.loc[(a, y), "EXGR_FVA"] / L.loc[(a, y), "EXGR"] * 100) for a in ECO80 for y in range(1995, 2023) if (a, y) in back.index and (a, y) in L.index]
R.num("s5 takeaways 5.1", "TiVA identity: max gap published FVA share vs FVA/EXGR, 80 economies x 28 years (points)", 0.0035, max(gaps_), FS + " + " + FT, tol=0.00005, note=f"{len(gaps_)} pairs")
R.add("s5-eora-peers note / s5.md", "Benin, Burkina Faso, Guinea on the exclusion list", "BEN, BFA, GIN", "listed", "data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html", "match" if all(n in page for n in ("Benin", "Burkina Faso", "Guinea")) else "MISMATCH")

# ------------------------------------------------ export coverage vs WDI
wd = wb_api_json("data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json").set_index(["iso3", "year"]).value
FW = "data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json"
def cov_tiva(iso, y): return L.loc[(iso, y), "EXGR"] / (wd[(iso, y)] / 1e6) * 100
def cov_eora(iso, y):
    d = ok.loc[iso]; return (d[f"DVA{y}"] + d[f"FVA{y}"]) / 1000 / (wd[(iso, y)] / 1e6) * 100
c = chart("s5-export-coverage")
for s in c["data"]["series"]:
    f_ = cov_tiva if "TiVA" in s["name"] else cov_eora
    R.ser("s5-export-coverage", s["name"], dict(zip(s["x"], s["y"])), {y: f_(s["iso3"], y) for y in s["x"]}, FT + " / " + FE + " / " + FW)
ts = [cov_tiva("SEN", y) for y in range(1995, 2023)]
R.add("s5-export-coverage note / s5.md", "TiVA SEN range 1995-2022", "78.2-90.1", f"{min(ts):.1f}-{max(ts):.1f}", FT, "match" if (round(min(ts), 1), round(max(ts), 1)) == (78.2, 90.1) else "MISMATCH")
R.num("s5-export-coverage takeaway / s5.md", "TiVA SEN 2022", 88.9, cov_tiva("SEN", 2022), FT)
R.num("s5-export-coverage takeaway / s5.md", "TiVA SEN average", 81.7, float(np.mean(ts)), FT)
R.num("s5.md 5.3", "TiVA SEN 2015", 80.2, cov_tiva("SEN", 2015), FT)
for iso, lo, hi, avg in [("SEN", 43.5, 68.4, 57.3), ("GHA", 26.8, 48.1, 38.5), ("MLI", 15.6, 27.6, 19.9)]:
    es = [cov_eora(iso, y) for y in range(1990, 2016)]
    R.add("s5-export-coverage note / s5.md", f"Eora {iso} range 1990-2015", f"{lo}-{hi}", f"{min(es):.1f}-{max(es):.1f}", FE, "match" if (round(min(es), 1), round(max(es), 1)) == (lo, hi) else "MISMATCH")
    R.num("s5-export-coverage takeaway / s5.md", f"Eora {iso} average", avg, float(np.mean(es)), FE)
R.num("s5.md 5.3", "Eora SEN 2015", 50.4, cov_eora("SEN", 2015), FE)
# gap check table
c = chart("s5-eora-gap-check")
for r_ in c["data"]["rows"]:
    iso = r_[1]; T = f"s5-eora-gap-check {iso}"
    b = w2[(w2.iso == iso) & (w2.year == 2015)]
    eg_ = (ok.loc[iso, "DVA2015"] + ok.loc[iso, "FVA2015"]) / 1000
    gold = b[b.hs2 == 71].v.sum() / 1000; bt = b.v.sum() / 1000
    R.num(T, "Eora gross exports", r_[3], eg_, FE, dec=0); R.num(T, "WDI exports", r_[4], wd[(iso, 2015)] / 1e6, FW, dec=0)
    R.num(T, "Eora % of WDI", r_[5], eg_ / (wd[(iso, 2015)] / 1e6) * 100, FE)
    R.num(T, "BACI goods exports", r_[6], bt, FB, dec=0); R.num(T, "BACI HS71", r_[7], gold, FB, dec=0); R.num(T, "HS71 %", r_[8], gold / bt * 100, FB)
    R.add(T, "Eora total below gold alone?", r_[9], "yes" if eg_ < gold else "no", FE + " + BACI", "match" if r_[9] == ("yes" if eg_ < gold else "no") else "MISMATCH")

# ------------------------------------------------ World Bank GVC (WITS), our aggregate of the raw zip
AGGZ = os.path.join(ROOT, "reviews/wave5/scratch/r3_wits_gvc/r3_wits_agg.zip")
FWB = "data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggregate)"
if os.path.exists(AGGZ):
    ZW = zipfile.ZipFile(AGGZ)
    cy = pd.read_csv(ZW.open("cy.csv")); sect = pd.read_csv(ZW.open("sect.csv")); selfr = pd.read_csv(ZW.open("self.csv"))
    R.num("s5 WB check", "Self-trade rows (exp = imp) total gtrade in tiva/eora (should be 0)", 0, float(selfr[selfr.source.isin(["tiva", "eora"])].gtrade.sum()) if len(selfr) else 0.0, FWB, tol=1e-6)
    cy["fwd"] = (cy.gvcfp - cy.gvcbp) / cy.gvc
    CY = cy.set_index(["source", "exp", "t"])
    def fwdness(src, iso, y): return float(CY.loc[(src, iso, y), "fwd"])
    c = chart("s5-forwardness-country")
    for s in c["data"]["series"]:
        src = "tiva" if "OECD" in s["name"] else "eora"
        R.ser("s5-forwardness-country", s["name"], dict(zip(s["x"], s["y"])), {y: fwdness(src, s["iso3"], y) for y in s["x"]}, FWB)
    t22 = cy[(cy.source == "tiva") & (cy.t == 2022)]
    R.add("s5 WB", "Exporter codes in the tiva table 2022", "", ",".join(sorted(set(t22.exp) - set(ECO80))), FWB, "info", f"{len(t22)} codes; not in the 80 TiVA economies: listed")
    v = {e: f_ for e, f_ in zip(t22.exp, t22.fwd) if e in ECO80}
    r, n = rank_of(v, "SEN"); R.rank("s5-forwardness-country rank / s5.md / home", "SEN forwardness 2022 global", 47, 80, r, n, FWB)
    r, n = rank_of(v, "SEN", universe=set(SSA8)); R.rank("s5-forwardness-country rank / s5.md / home", "SEN forwardness 2022 SSA", 8, 8, r, n, FWB)
    r, n = rank_of(v, "CIV"); R.rank("s5.md 5.3", "CIV forwardness 2022 global", 18, 80, r, n, FWB)
    r, n = rank_of(v, "CIV", universe=set(SSA8)); R.rank("s5.md 5.3", "CIV forwardness 2022 SSA", 5, 8, r, n, FWB)
    R.num("s5.md / home", "SEN forwardness 2022", -0.15, fwdness("tiva", "SEN", 2022), FWB)
    R.num("s5.md 5.3", "CIV forwardness 2022", 0.22, fwdness("tiva", "CIV", 2022), FWB)
    R.num("s5-forwardness-country takeaway", "SEN OECD years negative (of 28)", 28, sum(1 for y in range(1995, 2023) if fwdness("tiva", "SEN", y) < 0), FWB)
    R.num("s5-forwardness-country takeaway", "SEN Eora years positive (of 26)", 26, sum(1 for y in range(1990, 2016) if fwdness("eora", "SEN", y) > 0), FWB)
    R.num("s5.md 5.3 / sources-disagree", "SEN forwardness 2015 OECD", -0.12, fwdness("tiva", "SEN", 2015), FWB)
    R.num("s5.md 5.3 / sources-disagree", "SEN forwardness 2015 Eora", 0.46, fwdness("eora", "SEN", 2015), FWB)
    # sources-disagree table
    c = chart("s5-sources-disagree")
    for r_ in c["data"]["rows"]:
        y = int(r_[2]); T = f"s5-sources-disagree {r_[0][:20]} {r_[1]} {y}"
        if r_[0].startswith("OECD TiVA"):
            R.num(T, "backward", r_[3], back[("SEN", y)], FS); R.num(T, "forward", r_[4], fwd[("SEN", y)], FS); R.num(T, "total", r_[5], part[("SEN", y)], FS)
            R.num(T, "exports % WDI", r_[8], cov_tiva("SEN", y), FT)
        elif r_[0].startswith("UNCTAD"):
            R.num(T, "backward", r_[3], eb["SEN"], FE); R.num(T, "forward", r_[4], ef["SEN"], FE); R.num(T, "total", r_[5], ep["SEN"], FE)
            R.num(T, "exports % WDI", r_[8], cov_eora("SEN", y), FE)
        else:
            src = "tiva" if r_[1] == "OECD ICIO" else "eora"; q = CY.loc[(src, "SEN", y)]
            R.num(T, "pure backward %", r_[3], q.gvcbp / q.gtrade * 100, FWB); R.num(T, "pure forward %", r_[4], q.gvcfp / q.gtrade * 100, FWB)
            R.num(T, "GVC trade %", r_[5], q.gvc / q.gtrade * 100, FWB); R.num(T, "forwardness", float(r_[6]), q.fwd, FWB)
            R.num(T, "exports % WDI", r_[8], q.gtrade / (wd[("SEN", y)] / 1e6) * 100, FWB + " + " + FW)
    for y, v_ in [(2022, 94.6), (2015, 94.8)]:
        R.num("s5-sources-disagree note / s5.md", f"WB OECD-table exports / TiVA EXGR {y} (%)", v_, CY.loc[("tiva", "SEN", y), "gtrade"] / L.loc[("SEN", y), "EXGR"] * 100, FWB + " + " + FT)
    # sectors (tiva 2022, SEN)
    secnames = {}
    raw = open(os.path.join(ROOT, "data/raw/wits_gvc/gvc-sectors.csv"), encoding="utf-8", errors="replace").read().replace("\r\n", "\n").replace("\r", "\n")
    import io
    sc = pd.read_csv(io.StringIO(raw))
    R.add("s5 WB", "gvc-sectors.csv columns", "", ",".join(sc.columns), "data/raw/wits_gvc/gvc-sectors.csv", "info")
    srcc = [cc for cc in sc.columns if "source" in cc.lower()][0]; numc = [cc for cc in sc.columns if cc.lower() in ("sect", "sector", "sector_id", "id", "sect_id", "code")][0]
    namec = [cc for cc in sc.columns if "name" in cc.lower() or "desc" in cc.lower()][0]
    stv = sc[sc[srcc].astype(str).str.lower().str.contains("tiva")]
    # raw names carry a "13-" prefix; the site keeps the part before the first semicolon (e.g. "Manufacture of furniture")
    SN = dict(zip(stv[numc].astype(int), [re.sub(r"^\d+-", "", str(n)).split(";")[0].strip() for n in stv[namec]]))
    s22 = sect[(sect.source == "tiva") & (sect.exp == "SEN") & (sect.t == 2022)].copy()
    tot = CY.loc[("tiva", "SEN", 2022)]
    s22["share"] = s22.gtrade / tot.gtrade * 100; s22["gvcpct"] = s22.gvc / s22.gtrade * 100
    s22["pb"] = s22.gvcbp / s22.gtrade * 100; s22["pf"] = s22.gvcfp / s22.gtrade * 100; s22["mx"] = s22.gvcmix / s22.gtrade * 100
    s22["fw"] = (s22.gvcfp - s22.gvcbp) / s22.gvc; s22["name"] = s22.sect.map(SN)
    big = s22[s22.share >= 1.0].sort_values("gvc", ascending=False)
    c = chart("s5-wb-sectors-table")
    rows = c["data"]["rows"]
    R.add("s5-wb-sectors-table", "Sectors with >= 1.0% of exports, ordered by GVC trade", " | ".join(r_[0][:25] for r_ in rows[:-1]), " | ".join(str(n)[:25] for n in big.name), FWB,
          "match" if [r_[0] for r_ in rows[:-1]] == list(big.name) else "MISMATCH")
    for r_, (_, q) in zip(rows[:-1], big.iterrows()):
        T = f"s5-wb-sectors-table {r_[0][:30]}"
        for col, val, lab in [(1, q.share, "share"), (2, q.gvc, "GVC USD m"), (3, q.gvcpct, "GVC %"), (4, q.pb, "pure backward"), (5, q.pf, "pure forward"), (6, q.mx, "two-sided"), (7, q.fw, "forwardness")]:
            R.num(T, lab, r_[col], val, FWB, dec=0 if col == 2 else None)
        lean = "upstream" if round(q.fw, 2) > 0 else "downstream" if round(q.fw, 2) < 0 else "in the middle"
        R.add(T, "leans", r_[8], lean, FWB, "match" if lean == r_[8] else "MISMATCH")
    rw = rows[-1]
    for col, val, lab in [(2, tot.gvc, "GVC USD m"), (3, tot.gvc / tot.gtrade * 100, "GVC %"), (4, tot.gvcbp / tot.gtrade * 100, "pure backward"), (5, tot.gvcfp / tot.gtrade * 100, "pure forward"), (6, tot.gvcmix / tot.gtrade * 100, "two-sided"), (7, (tot.gvcfp - tot.gvcbp) / tot.gvc, "forwardness")]:
        R.num("s5-wb-sectors-table whole economy", lab, rw[col], val, FWB, dec=0 if col == 2 else None)
    R.num("s5-wb-sectors-table takeaway / s5.md", "Top 3 share of GVC trade", 45.8, big.gvc.iloc[:3].sum() / tot.gvc * 100, FWB)
    R.num("s5.md 5.2 / home", "Share of exports crossing 2+ borders 2022", 37.2, tot.gvc / tot.gtrade * 100, FWB)
    c = chart("s5-forwardness-sectors")
    s = c["data"]["series"][0]
    fwd_sorted = big.sort_values("fw", ascending=False)
    R.add("s5-forwardness-sectors", "19 sectors ordered most upstream to most downstream", f"{len(s['x'])} sectors", f"{len(fwd_sorted)} sectors", FWB, "match" if list(s["x"]) == list(fwd_sorted.name) else "MISMATCH")
    R.ser("s5-forwardness-sectors", "forwardness", dict(zip(s["x"], s["y"])), dict(zip(fwd_sorted.name, fwd_sorted.fw)), FWB)
    R.num("s5 takeaways 5.4", "WB gross exports SEN 2022 (USD m)", 6240, tot.gtrade, FWB, tol=5.0, note="shown rounded to the nearest 10")
    so = [fwdness("tiva", "SEN", y) for y in range(1995, 2023)]; se = [fwdness("eora", "SEN", y) for y in range(1990, 2016)]
    R.add("s5 takeaways 5.3", "SEN forwardness range OECD 1995-2022 / Eora 1990-2015", "-0.33 to -0.1 / 0.19 to 0.5", f"{min(so):.2f} to {max(so):.2f} / {min(se):.2f} to {max(se):.2f}", FWB,
          "match" if (round(min(so), 2), round(max(so), 2), round(min(se), 2), round(max(se), 2)) == (-0.33, -0.10, 0.19, 0.50) else "MISMATCH")
    up = int((big.fw.round(2) > 0).sum()); dn = int((big.fw.round(2) < 0).sum()); mid = int((big.fw.round(2) == 0).sum())
    R.add("s5-forwardness-sectors takeaway / s5.md", "10 upstream, 8 downstream, 1 middle (chemicals)", "10 / 8 / 1", f"{up} / {dn} / {mid} ({', '.join(big[big.fw.round(2) == 0].name)})", FWB, "match" if (up, dn, mid) == (10, 8, 1) else "MISMATCH")
else:
    R.add("s5 WB charts", "World Bank GVC (WITS) numbers", "", "", FWB, "not re-derived", "aggregate not built yet")
R.save()
