"""Section 2: independent re-derivation from data/raw (WDI CSVs, WDI archive JSON, WGI xlsx, TI CPI xlsx, LPI JSON/CSV,
Doing Business JSON, B-READY WDI CSVs)."""
import sys, os, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

R = Results("s2")
ECON = economies()
SSA = ssa()
M = meta()
AGG = set(M.loc[M.is_agg, "iso3"])
NAME = dict(zip(M.iso3, M.name))

def W(code):
    return wdi(code).pivot(index="iso3", columns="year", values="value")

def fpath(code):
    return wdi_path(code).replace(ROOT + "/", "")

# ------------------------------------------------ GDP
gdp = W("NY.GDP.MKTP.CD"); ppp = W("NY.GDP.MKTP.PP.CD"); pc = W("NY.GDP.PCAP.CD"); pcp = W("NY.GDP.PCAP.PP.CD")
kd = W("NY.GDP.MKTP.KD"); pckd = W("NY.GDP.PCAP.KD"); gr = W("NY.GDP.MKTP.KD.ZG"); fx = W("PA.NUS.FCRF"); pop = W("SP.POP.TOTL")
c = chart("s2-gdp-levels")
R.ser("s2-gdp-levels", "GDP current US$ bn", series(c, "GDP, current US$"), (gdp.loc["SEN"] / 1e9).to_dict(), fpath("NY.GDP.MKTP.CD"))
R.ser("s2-gdp-levels", "GDP PPP bn", series(c, "GDP, PPP (current international $)"), (ppp.loc["SEN"] / 1e9).to_dict(), fpath("NY.GDP.MKTP.PP.CD"))
R.num("s2-gdp-levels / s2.md / home.md", "GDP 2025 bn US$", 37.0, gdp.loc["SEN", 2025] / 1e9, fpath("NY.GDP.MKTP.CD"))
R.num("s2-gdp-levels / s2.md", "GDP PPP 2025 bn", 103.4, ppp.loc["SEN", 2025] / 1e9, fpath("NY.GDP.MKTP.PP.CD"))
R.num("s2-gdp-levels / s2.md", "GDP 2025 / 2005", 3.4, gdp.loc["SEN", 2025] / gdp.loc["SEN", 2005], fpath("NY.GDP.MKTP.CD"))
R.num("s2-gdp-levels / s2.md", "PPP / US$ 2025", 2.8, ppp.loc["SEN", 2025] / gdp.loc["SEN", 2025], fpath("NY.GDP.MKTP.PP.CD"))
yrs = [y for y in range(2006, 2026) if gdp.loc["SEN", y] < gdp.loc["SEN", y - 1] and gr.loc["SEN", y] > 0]
yrs_fx = [y for y in yrs if fx.loc["SEN", y] > fx.loc["SEN", y - 1]]
R.add("s2-gdp-levels note / s2.md", "Years dollar GDP fell while real GDP grew (2006-2025)", "2009, 2010, 2012, 2015", ", ".join(map(str, yrs)), fpath("NY.GDP.MKTP.CD"), "match" if yrs == [2009, 2010, 2012, 2015] else "MISMATCH")
R.add("s2-gdp-levels note / s2.md", "...and in each the CFA franc lost value vs US$ (PA.NUS.FCRF up)", "all 4", ", ".join(map(str, yrs_fx)), fpath("PA.NUS.FCRF"), "match" if yrs_fx == yrs else "MISMATCH")

c = chart("s2-gdp-peers")
for name, iso in series_list(c):
    R.ser("s2-gdp-peers", f"{name} GDP bn", series(c, iso), (gdp.loc[iso] / 1e9).to_dict(), fpath("NY.GDP.MKTP.CD"))
for iso, shown, kind in [("CIV", 37, "pct"), ("GHA", 32, "pct"), ("MLI", 1.2, "x")]:
    v = gdp.loc["SEN", 2025] / gdp.loc[iso, 2025]
    R.num("s2-gdp-peers / s2.md", f"SEN GDP 2025 vs {iso}", shown, v * 100 if kind == "pct" else v, fpath("NY.GDP.MKTP.CD"))
def rank_year(df, year, iso="SEN", hb=True):
    vals = {k: v for k, v in df[year].dropna().items() if k in ECON}
    a = rank_of(vals, iso, hb)
    b = rank_of(vals, iso, hb, universe=SSA)
    return a, b
(a, b) = rank_year(gdp, 2024)
R.rank("s2-gdp-peers rank / home / s2.md", "GDP size world 2024", 109, 200, a[0], a[1], fpath("NY.GDP.MKTP.CD"))
R.rank("s2-gdp-peers rank / home / s2.md", "GDP size SSA 2024", 14, 46, b[0], b[1], fpath("NY.GDP.MKTP.CD"))
R.num("s2-gdp-peers note", "Economies with 2025 GDP", 186, len([k for k in gdp[2025].dropna().index if k in ECON]), fpath("NY.GDP.MKTP.CD"))

c = chart("s2-gdp-per-capita-usd")
for name, iso in series_list(c):
    R.ser("s2-gdp-per-capita-usd", f"{name} GDP pc", series(c, iso), pc.loc[iso].to_dict(), fpath("NY.GDP.PCAP.CD"))
(a, b) = rank_year(pc, 2024)
R.rank("s2-gdp-per-capita-usd rank", "GDP pc world 2024", 168, 200, a[0], a[1], fpath("NY.GDP.PCAP.CD"))
R.rank("s2-gdp-per-capita-usd rank", "GDP pc SSA 2024", 20, 46, b[0], b[1], fpath("NY.GDP.PCAP.CD"))
R.num("s2-gdp-per-capita-usd / s2.md / home.md", "GDP pc 2025", 1955, pc.loc["SEN", 2025], fpath("NY.GDP.PCAP.CD"), dec=0)
R.num("s2-gdp-per-capita-usd / s2.md", "SSA GDP pc 2025", 1673, pc.loc["SSF", 2025], fpath("NY.GDP.PCAP.CD"), dec=0)
above = [y for y in range(2005, 2026) if pc.loc["SEN", y] > pc.loc["SSF", y]]
since = min(y for y in above if all(z in above for z in range(y, 2026)))
R.num("s2-gdp-per-capita-usd / s2.md", "Above SSA every year since", 2023, since, fpath("NY.GDP.PCAP.CD"), note="years above: " + ",".join(map(str, above)))

c = chart("s2-gdp-per-capita-ppp")
for name, iso in series_list(c):
    R.ser("s2-gdp-per-capita-ppp", f"{name} GDP pc PPP", series(c, iso), pcp.loc[iso].to_dict(), fpath("NY.GDP.PCAP.PP.CD"))
(a, b) = rank_year(pcp, 2024)
R.rank("s2-gdp-per-capita-ppp rank / home / s2.md", "GDP pc PPP world 2024", 160, 195, a[0], a[1], fpath("NY.GDP.PCAP.PP.CD"))
R.rank("s2-gdp-per-capita-ppp rank / home / s2.md", "GDP pc PPP SSA 2024", 20, 46, b[0], b[1], fpath("NY.GDP.PCAP.PP.CD"))
R.num("s2-gdp-per-capita-ppp / s2.md / home.md", "GDP pc PPP 2025", 5463, pcp.loc["SEN", 2025], fpath("NY.GDP.PCAP.PP.CD"), dec=0)
R.num("s2-gdp-per-capita-ppp / s2.md", "SEN/SSA PPP pc 2025 %", 94, pcp.loc["SEN", 2025] / pcp.loc["SSF", 2025] * 100, fpath("NY.GDP.PCAP.PP.CD"))
R.add("s2-gdp-per-capita-ppp / s2.md", "Above Mali, below CIV and GHA (2025)", "yes", str(pcp.loc["MLI", 2025] < pcp.loc["SEN", 2025] < min(pcp.loc["CIV", 2025], pcp.loc["GHA", 2025])), fpath("NY.GDP.PCAP.PP.CD"),
      "match" if pcp.loc["MLI", 2025] < pcp.loc["SEN", 2025] < min(pcp.loc["CIV", 2025], pcp.loc["GHA", 2025]) else "MISMATCH")
n24 = set(k for k in pcp[2024].dropna().index if k in ECON); n25 = set(k for k in pcp[2025].dropna().index if k in ECON)
R.num("s2-gdp-per-capita-ppp note", "Economies with 2025 PPP pc", 185, len(n25), fpath("NY.GDP.PCAP.PP.CD"))
miss = n24 - n25
R.num("s2-gdp-per-capita-ppp note / takeaways", "Economies with 2024 but no 2025 value", 10, len(miss), fpath("NY.GDP.PCAP.PP.CD"), note=",".join(sorted(miss)))
R.num("s2-gdp-per-capita-ppp note / takeaways", "...of which richer than SEN (2024)", 9, sum(1 for k in miss if pcp.loc[k, 2024] > pcp.loc["SEN", 2024]), fpath("NY.GDP.PCAP.PP.CD"))

# growth
c = chart("s2-real-growth")
for name, iso in series_list(c):
    R.ser("s2-real-growth", f"{name} growth", series(c, iso), gr.loc[iso].to_dict(), fpath("NY.GDP.MKTP.KD.ZG"))
def cagr(df, iso, a, b):
    return ((df.loc[iso, b] / df.loc[iso, a]) ** (1 / (b - a)) - 1) * 100
R.num("s2-real-growth / home / s2.md", "SEN avg growth 2005-2025", 4.4, cagr(kd, "SEN", 2005, 2025), fpath("NY.GDP.MKTP.KD"))
R.num("s2-real-growth / home / s2.md", "SSA avg growth 2005-2025", 3.5, cagr(kd, "SSF", 2005, 2025), fpath("NY.GDP.MKTP.KD"))
R.num("s2-real-growth / s2.md", "SEN 2005-2015", 3.5, cagr(kd, "SEN", 2005, 2015), fpath("NY.GDP.MKTP.KD"))
R.num("s2-real-growth / s2.md", "SEN 2015-2025", 5.4, cagr(kd, "SEN", 2015, 2025), fpath("NY.GDP.MKTP.KD"))
R.num("s2-real-growth / home / s2.md", "SEN per person 2005-2025", 1.7, cagr(pckd, "SEN", 2005, 2025), fpath("NY.GDP.PCAP.KD"))
R.num("s2-real-growth / s2.md", "SEN population growth 2005-2025 (~2.6)", 2.6, cagr(pop, "SEN", 2005, 2025), fpath("SP.POP.TOTL"))
avg = {k: cagr(kd, k, 2005, 2025) for k in kd.index if k in ECON and not np.isnan(kd.loc[k, 2005]) and not np.isnan(kd.loc[k, 2025])}
r, n = rank_of(avg, "SEN"); R.rank("s2-real-growth rank / home", "Avg growth world", 45, 183, r, n, fpath("NY.GDP.MKTP.KD"))
r, n = rank_of(avg, "SEN", universe=SSA); R.rank("s2-real-growth rank / home", "Avg growth SSA", 17, 46, r, n, fpath("NY.GDP.MKTP.KD"))
avgp = {k: cagr(pckd, k, 2005, 2025) for k in pckd.index if k in ECON and not np.isnan(pckd.loc[k, 2005]) and not np.isnan(pckd.loc[k, 2025])}
r, n = rank_of(avgp, "SEN"); R.rank("s2-macro-ranks / s2.md", "Avg pc growth world", 89, 183, r, n, fpath("NY.GDP.PCAP.KD"))
r, n = rank_of(avgp, "SEN", universe=SSA); R.rank("s2-macro-ranks / s2.md", "Avg pc growth SSA", 21, 46, r, n, fpath("NY.GDP.PCAP.KD"))

c = chart("s2-macro-ranks")
rows = {r_[0]: r_ for r_ in c["data"]["rows"]}
def num(s):
    return float(str(s).replace(",", ""))
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
T = "s2-macro-ranks"
for label, df, scale, code in [("GDP, billions of current US$", gdp, 1e9, "NY.GDP.MKTP.CD"), ("GDP, PPP, billions of current international $", ppp, 1e9, "NY.GDP.MKTP.PP.CD"),
                               ("GDP per capita, current US$", pc, 1, "NY.GDP.PCAP.CD"), ("GDP per capita, PPP, current international $", pcp, 1, "NY.GDP.PCAP.PP.CD")]:
    rr = rows[label]
    R.num(T, f"{label} SEN 2024", num(rr[2]), df.loc["SEN", 2024] / scale, fpath(code), dec=1 if scale > 1 else 0)
    R.num(T, f"{label} SSA 2024", num(rr[3]), df.loc["SSF", 2024] / scale, fpath(code), dec=1 if scale > 1 else 0)
    (a, b) = rank_year(df, 2024)
    R.rank(T, f"{label} world rank", *rk(rr[4]), a[0], a[1], fpath(code))
    R.rank(T, f"{label} SSA rank", *rk(rr[5]), b[0], b[1], fpath(code))
rr = rows["Real GDP growth, average % a year"]
R.num(T, "avg growth SEN", num(rr[2]), cagr(kd, "SEN", 2005, 2025), fpath("NY.GDP.MKTP.KD")); R.num(T, "avg growth SSA", num(rr[3]), cagr(kd, "SSF", 2005, 2025), fpath("NY.GDP.MKTP.KD"))
rr = rows["Real GDP per capita growth, average % a year"]
R.num(T, "avg pc growth SEN", num(rr[2]), cagr(pckd, "SEN", 2005, 2025), fpath("NY.GDP.PCAP.KD")); R.num(T, "avg pc growth SSA", num(rr[3]), cagr(pckd, "SSF", 2005, 2025), fpath("NY.GDP.PCAP.KD"))
rr = rows["Real GDP growth, %"]
R.num(T + " / s2.md", "growth 2025 SEN", num(rr[2]), gr.loc["SEN", 2025], fpath("NY.GDP.MKTP.KD.ZG")); R.num(T, "growth 2025 SSA", num(rr[3]), gr.loc["SSF", 2025], fpath("NY.GDP.MKTP.KD.ZG"))
(a, b) = rank_year(gr, 2025)
R.rank(T + " / s2.md", "growth 2025 world rank", *rk(rr[4]), a[0], a[1], fpath("NY.GDP.MKTP.KD.ZG"))
R.rank(T + " / s2.md", "growth 2025 SSA rank", *rk(rr[5]), b[0], b[1], fpath("NY.GDP.MKTP.KD.ZG"))

# ------------------------------------------------ poverty and Gini
pov = W("SI.POV.DDAY"); gini = W("SI.POV.GINI")
def latest_from(df, start=2015, universe=None):
    out = {}
    for k in df.index:
        if k in AGG or (universe is not None and k not in universe):
            continue
        s = df.loc[k].dropna()
        s = s[s.index >= start]
        if len(s):
            out[k] = float(s.iloc[-1])
    return out
c = chart("s2-poverty-300")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {y: (None if np.isnan(pov.loc[iso].get(y, np.nan)) else pov.loc[iso, y]) for y in shown}
    R.ser("s2-poverty-300", f"{name} $3.00", shown, der, fpath("SI.POV.DDAY"))
lv = latest_from(pov, 2015, universe=ECON)
r, n = rank_of(lv, "SEN", higher_better=False); R.rank("s2-poverty-300 rank / home", "$3.00 world", 114, 151, r, n, fpath("SI.POV.DDAY"))
r, n = rank_of(lv, "SEN", higher_better=False, universe=SSA); R.rank("s2-poverty-300 rank / home", "$3.00 SSA", 11, 44, r, n, fpath("SI.POV.DDAY"))
R.num("s2-poverty-300 / home / s2.md", "SSA $3.00 2021", 46.2, pov.loc["SSF", 2021], fpath("SI.POV.DDAY"))
# $2.15 archive
j = json.load(open(os.path.join(ROOT, "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json")))
arc = {}
labels = set()
for d in j["source"]["data"]:
    var = {v["concept"]: v for v in d["variable"]}
    labels.add(var["Series"]["value"])
    if d["value"] is None:
        continue
    arc.setdefault(var["Country"]["id"], {})[int(var["Time"]["value"])] = float(d["value"])
arcdf = pd.DataFrame(arc).T
R.add("s2-poverty-215", "Archive v202504 series label (as returned by the API)", "$2.15 (2017 PPP)", "; ".join(labels), "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json", "info",
      "The archive JSON labels the series '$1.90 a day (2011 PPP)'. Values are checked against PIP below.")
c = chart("s2-poverty-215")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {y: (None if np.isnan(arcdf.loc[iso].get(y, np.nan)) else arcdf.loc[iso, y]) for y in shown}
    R.ser("s2-poverty-215", f"{name} $2.15 (archive 202504)", shown, der, "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json")
lv2 = latest_from(arcdf, 2015, universe=ECON)
r, n = rank_of(lv2, "SEN", higher_better=False); R.rank("s2-poverty-215 rank / home", "$2.15 world", 102, 140, r, n, "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json")
r, n = rank_of(lv2, "SEN", higher_better=False, universe=SSA); R.rank("s2-poverty-215 rank / home", "$2.15 SSA", 7, 40, r, n, "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json")
R.num("s2-poverty-215 / home", "SSA $2.15 2019", 36.7, arcdf.loc["SSF", 2019], "archive")
R.num("s2-poverty-215", "SSA archive last year", 2019, int(arcdf.loc["SSF"].dropna().index.max()), "archive")
for y, v in [(2011, 41.0), (2018, 9.2), (2021, 9.9)]:
    R.num("s2.md / s2-poverty-215", f"SEN $2.15 {y}", v, arcdf.loc["SEN", y], "archive")
for y, v in [(2011, 53.3), (2018, 19.1), (2021, 17.9)]:
    R.num("s2.md / s2-poverty-300 / home", f"SEN $3.00 {y}", v, pov.loc["SEN", y], fpath("SI.POV.DDAY"))
# PIP raw file (2021 PPP, $3.00) cross-check
pip = pd.read_csv(os.path.join(ROOT, "data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv"))
R.add("s2-poverty-300 (cross-check)", "PIP raw file columns", "", ",".join(pip.columns[:12]), "data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv", "info")
c = chart("s2-gini")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {y: (None if np.isnan(gini.loc[iso].get(y, np.nan)) else gini.loc[iso, y]) for y in shown}
    R.ser("s2-gini", f"{name} Gini", shown, der, fpath("SI.POV.GINI"))
lg = latest_from(gini, 2015, universe=ECON)
r, n = rank_of(lg, "SEN", higher_better=False); R.rank("s2-gini rank / home", "Gini world", 90, 151, r, n, fpath("SI.POV.GINI"))
r, n = rank_of(lg, "SEN", higher_better=False, universe=SSA); R.rank("s2-gini rank / home", "Gini SSA", 14, 44, r, n, fpath("SI.POV.GINI"))
R.num("s2-gini / home / s2.md", "SSA median Gini (44 economies, survey 2015+)", 38.4, float(np.median([v for k, v in lg.items() if k in SSA])), fpath("SI.POV.GINI"))
R.num("s2.md", "Gini 2018", 38.3, gini.loc["SEN", 2018], fpath("SI.POV.GINI"))

# ------------------------------------------------ B-READY
BR = {"Pillar 1: Regulatory Framework": "IC.BRE.P1.RF", "Pillar 2: Public Services": "IC.BRE.P2.PS", "Pillar 3: Operational Efficiency": "IC.BRE.P3.OE",
      "Topic: Business Entry": "IC.BRE.BE.OS", "Topic: Business Location": "IC.BRE.BL.OS", "Topic: Utility Services": "IC.BRE.US.OS", "Topic: Labor": "IC.BRE.LB.OS",
      "Topic: Financial Services": "IC.BRE.FS.OS", "Topic: International Trade": "IC.BRE.IT.OS", "Topic: Taxation": "IC.BRE.TX.OS", "Topic: Dispute Resolution": "IC.BRE.DR.OS",
      "Topic: Market Competition": "IC.BRE.MC.OS", "Topic: Business Insolvency": "IC.BRE.BI.OS", "International Trade, pillar 1: regulations": "IC.BRE.IT.P1",
      "International Trade, pillar 2: public services": "IC.BRE.IT.P2", "International Trade, pillar 3: efficiency of importing and exporting": "IC.BRE.IT.P3"}
c = chart("s2-bready-topics")
brv = {}
for row in c["data"]["rows"]:
    code = BR[row[0]]
    d = W(code)[2025].dropna()
    d = d[[k for k in d.index if k not in AGG]]
    brv[row[0]] = d
    T = f"s2-bready-topics {row[0]}"
    R.num(T, "SEN score", num(row[1]), d["SEN"], fpath(code))
    R.num(T, "SSA avg (27)", num(row[2]), d[[k for k in d.index if k in SSA]].mean(), fpath(code), note=f"n SSA covered={sum(1 for k in d.index if k in SSA)}")
    R.num(T, "All-economy avg", num(row[3]), d.mean(), fpath(code), note=f"n={len(d)}")
    r, n = rank_of(d.to_dict(), "SEN"); R.rank(T, "global rank", *rk(row[4]), r, n, fpath(code))
    r, n = rank_of(d.to_dict(), "SEN", universe=SSA); R.rank(T, "SSA rank", *rk(row[5]), r, n, fpath(code))
    for col, iso in [(6, "CIV"), (7, "GHA"), (8, "MLI")]:
        R.num(T, f"{iso} score", num(row[col]), d[iso], fpath(code))
c = chart("s2-bready-pillars")
pill = {"Regulatory Framework": "Pillar 1: Regulatory Framework", "Public Services": "Pillar 2: Public Services", "Operational Efficiency": "Pillar 3: Operational Efficiency"}
for name, iso in series_list(c):
    shown = series(c, iso)
    if iso == "SSF":
        der = {k: brv[v][[x for x in brv[v].index if x in SSA]].mean() for k, v in pill.items()}
    else:
        der = {k: brv[v][iso] for k, v in pill.items()}
    R.ser("s2-bready-pillars", f"{name} pillars", shown, der, "WDI IC.BRE.P1.RF / P2.PS / P3.OE")
# claims
ssa_cov = sum(1 for k in brv["Topic: Labor"].index if k in SSA)
R.num("s2.md / home", "B-READY covers N of 48 SSA economies", 27, ssa_cov, fpath("IC.BRE.P1.RF"))
gaps = {k: brv[v]["SEN"] - brv[v].mean() for k, v in pill.items()}
R.add("s2-bready-pillars takeaway", "Pillar furthest below all-100 average = Public Services", "Public Services", min(gaps, key=gaps.get), fpath("IC.BRE.P2.PS"), "match" if min(gaps, key=gaps.get) == "Public Services" else "MISMATCH")
topics = [k for k in brv if k.startswith("Topic:")]
tr = {k: rank_of(brv[k].to_dict(), "SEN", universe=SSA)[0] for k in topics}
R.add("s2-bready-topics takeaway / s2.md", "Best topic in region = Labor (4), worst = Business Entry (14)", "Labor 4 / Business Entry 14",
      f"{min(tr, key=tr.get)} {min(tr.values())} / {max(tr, key=tr.get)} {max(tr.values())}", "WDI IC.BRE.*", "match" if (min(tr, key=tr.get), min(tr.values()), max(tr, key=tr.get), max(tr.values())) == ("Topic: Labor", 4, "Topic: Business Entry", 14) else "MISMATCH")
oe = brv["Pillar 3: Operational Efficiency"]; rf = brv["Pillar 1: Regulatory Framework"]; ps = brv["Pillar 2: Public Services"]
ok = oe["SEN"] > max(oe["CIV"], oe["GHA"], oe["MLI"]) and rf["SEN"] < min(rf["CIV"], rf["GHA"]) and ps["SEN"] < min(ps["CIV"], ps["GHA"])
R.add("s2.md", "Beats CIV/GHA/MLI on OE, trails CIV and GHA on the other two", "yes", str(ok), "WDI IC.BRE.P*", "match" if ok else "MISMATCH")

# ------------------------------------------------ Doing Business
def db_json(fn):
    j = json.load(open(os.path.join(ROOT, "data/raw/doing_business", fn)))[1]
    out = {}
    for d in j:
        if d["date"] != "2019" or d["value"] is None:
            continue
        iso = d["countryiso3code"]
        nm = d["country"]["value"]
        out.setdefault(iso, []).append((nm, float(d["value"])))
    res = {}
    for iso, lst in out.items():
        if len(lst) == 1:
            res[iso] = lst[0][1]
        else:
            m_ = [v for nm, v in lst if nm == NAME.get(iso)]
            res[iso] = m_[0] if m_ else None
    return res, out
rank_all, _ = db_json("IC.BUS.EASE.XQ.json")
score_all, raw_scores = db_json("IC.BUS.EASE.DFRN.XQ.DB1719.json")
tab_rank, _ = db_json("TRD.ACRS.BRDR.RK.DB19.json")
tab_score, _ = db_json("TRD.ACRS.BRDR.DB1619.DFRN.json")
c = chart("s2-doing-business")
rows = {r_[0]: r_ for r_ in c["data"]["rows"]}
ssa_ranked = {k: v for k, v in rank_all.items() if k in SSA}
ssa_tab = {k: v for k, v in tab_rank.items() if k in SSA}
for label, iso in [("Senegal", "SEN"), ("Côte d'Ivoire", "CIV"), ("Ghana", "GHA"), ("Mali", "MLI"), ("Mauritius (best in Sub-Saharan Africa)", "MUS")]:
    rr = rows[label]; T = f"s2-doing-business {iso}"
    R.num(T, "score", num(rr[1]), score_all[iso], "data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json")
    R.rank(T, "global rank", *rk(rr[2]), int(rank_all[iso]), len(rank_all), "data/raw/doing_business/IC.BUS.EASE.XQ.json")
    r, n = rank_of(ssa_ranked, iso, higher_better=False); R.rank(T, "SSA rank", *rk(rr[3]), r, n, "data/raw/doing_business/IC.BUS.EASE.XQ.json")
    R.num(T, "TAB score", num(rr[4]), tab_score[iso], "data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json")
    R.rank(T, "TAB global rank", *rk(rr[5]), int(tab_rank[iso]), len(tab_rank), "data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json")
    r, n = rank_of(ssa_tab, iso, higher_better=False); R.rank(T, "TAB SSA rank", *rk(rr[6]), r, n, "data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json")
rr = rows["Sub-Saharan average (48 economies)"]
R.num("s2-doing-business SSA avg", "score avg (48)", num(rr[1]), np.mean([score_all[k] for k in SSA if score_all.get(k) is not None]), "DB score json", note=f"n={sum(1 for k in SSA if score_all.get(k) is not None)}")
R.num("s2-doing-business SSA avg", "TAB score avg (48)", num(rr[4]), np.mean([tab_score[k] for k in SSA if tab_score.get(k) is not None]), "DB TAB json")
scored_unranked = [k for k in score_all if score_all[k] is not None and k not in rank_all and k not in AGG]
R.add("s2-doing-business note / takeaways", "Scored but not ranked (Liechtenstein)", "LIE", ",".join(scored_unranked), "DB jsons", "match" if scored_unranked == ["LIE"] else "MISMATCH")
rr_ = rank_of({k: v for k, v in score_all.items() if v is not None and k not in AGG}, "SEN")
R.num("takeaways (data-quality)", "Re-ranking all 191 scores puts SEN at", 124, rr_[0], "DB score json", note=f"N={rr_[1]}")
mism = sum(1 for k in rank_all if rank_of({x: score_all[x] for x in rank_all}, k)[0] != int(rank_all[k]))
R.num("s2-doing-business note", "Re-rank of ranked economies vs official: differences", 0, mism, "DB jsons")
R.add("s2.md doc fact", "World Bank discontinued DB on 16 Sep 2021, quote 'after data irregularities ... June 2020'", "doc", "", "data/raw/doing_business/wb_statement_2021-09-16/world-bank-group-to-discontinue-doing-business-report.html", "pending")

# ------------------------------------------------ WGI
DIMS = [("va", "Voice and Accountability"), ("pv", "Political Stability"), ("ge", "Government Effectiveness"), ("rq", "Regulatory Quality"), ("rl", "Rule of Law"), ("cc", "Control of Corruption")]
wx = pd.ExcelFile(os.path.join(ROOT, "data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx"))
WG = {}
for sh, lab in DIMS:
    d = wx.parse(sh)
    d = d.rename(columns={"Economy (code)": "iso3", "Year": "year", "Governance estimate (approx. -2.5 to +2.5)": "est", "Governance score (0-100)": "score"})
    d["est"] = pd.to_numeric(d["est"], errors="coerce"); d["score"] = pd.to_numeric(d["score"], errors="coerce")
    WG[sh] = d[["iso3", "year", "est", "score"]]
fw = "data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx"
codes25 = set(WG["rl"].query("year==2025").dropna(subset=["est"]).iso3)
R.add("lib", "WGI 2025: SSA economies with an estimate (rl)", 48, len(codes25 & SSA), fw, "match" if len(codes25 & SSA) == 48 else "MISMATCH", "missing: " + ",".join(sorted(SSA - codes25)))
c = chart("s2-wgi-ranks")
rows = {r_[0]: r_ for r_ in c["data"]["rows"]}
radar = chart("s2-wgi-radar")
reg_rank = {}
for (sh, lab) in DIMS:
    d25 = WG[sh].query("year==2025").dropna(subset=["est"]).set_index("iso3")
    d05 = WG[sh].query("year==2005").dropna(subset=["est"]).set_index("iso3")
    rr = rows[lab]; T = f"s2-wgi-ranks {lab}"
    R.num(T, "SEN estimate", num(rr[1]), d25.loc["SEN", "est"], fw)
    R.num(T, "SEN score", num(rr[2]), d25.loc["SEN", "score"], fw)
    ssa_scores = d25.loc[[k for k in d25.index if k in SSA], "score"]
    R.num(T, "SSA avg score", num(rr[3]), ssa_scores.mean(), fw, note=f"n={len(ssa_scores)}")
    r, n = rank_of(d25.est.to_dict(), "SEN"); R.rank(T, "global rank (all WGI economies)", *rk(rr[4]), r, n, fw)
    r2, n2 = rank_of(d25.score.to_dict(), "SEN")
    R.num(T, "rank on score equals rank on estimate", r, r2, fw)
    r, n = rank_of(d25.est.to_dict(), "SEN", universe=SSA); R.rank(T, "SSA rank 2025", *rk(rr[5]), r, n, fw); reg_rank[lab] = r
    r, n = rank_of(d05.est.to_dict(), "SEN", universe=SSA); R.rank(T, "SSA rank 2005", *rk(rr[6]), r, n, fw)
    for col, iso in [(7, "CIV"), (8, "GHA"), (9, "MLI")]:
        r, n = rank_of(d25.est.to_dict(), iso, universe=SSA); R.rank(T, f"{iso} SSA rank", *rk(rr[col]), r, n, fw)
# radar
axes = radar["data"]["axes"]
labmap = {lab: sh for sh, lab in DIMS}
for s in radar["data"]["series"]:
    iso = s["iso3"]
    der = {}
    for ax in axes:
        d25 = WG[labmap[ax]].query("year==2025").dropna(subset=["est"]).set_index("iso3")
        der[ax] = d25.loc[[k for k in d25.index if k in SSA], "score"].mean() if iso == "SSF" else d25.loc[iso, "score"]
    R.ser("s2-wgi-radar", f"{s['name']} scores", dict(zip(axes, s["values"])), der, fw)
# rule of law series
c = chart("s2-wgi-rule-of-law")
rl = WG["rl"].dropna(subset=["est"])
for name, iso in series_list(c):
    shown = series(c, iso)
    if iso == "SSF":
        der = {y: rl[(rl.year == y) & rl.iso3.isin(SSA)].score.mean() for y in shown}
    else:
        der = {y: rl[(rl.year == y) & (rl.iso3 == iso)].score.iloc[0] for y in shown if len(rl[(rl.year == y) & (rl.iso3 == iso)])}
    R.ser("s2-wgi-rule-of-law", f"{name} RL score", shown, der, fw)
rlr = {y: rank_of(rl[rl.year == y].set_index("iso3").est.to_dict(), "SEN", universe=SSA) for y in range(2005, 2026) if len(rl[rl.year == y])}
best = min(rlr.values(), key=lambda t: t[0])
R.add("s2-wgi-rule-of-law takeaway / s2.md", "Best RL regional rank year = 2005 (7 of 47)", "2005, 7 of 47", f"{[y for y, t in rlr.items() if t == best]} {best}", fw, "match" if rlr[2005] == (7, 47) and best[0] == 7 and [y for y, t in rlr.items() if t[0] == 7] == [2005] else "MISMATCH")
improved = [lab for sh, lab in DIMS if rank_of(WG[sh].query("year==2025").dropna(subset=['est']).set_index('iso3').est.to_dict(), 'SEN', universe=SSA)[0] < rank_of(WG[sh].query("year==2005").dropna(subset=['est']).set_index('iso3').est.to_dict(), 'SEN', universe=SSA)[0]]
R.add("s2-wgi-ranks takeaway / s2.md", "Regional rank improved since 2005 on 4 dims (VA, PV, GE, CC)", "VA, PV, GE, CC", ", ".join(improved), fw,
      "match" if improved == ["Voice and Accountability", "Political Stability", "Government Effectiveness", "Control of Corruption"] else "MISMATCH")
above_avg = sum(1 for sh, lab in DIMS if WG[sh].query("year==2025 and iso3=='SEN'").score.iloc[0] > WG[sh].query("year==2025").dropna(subset=['est']).pipe(lambda d: d[d.iso3.isin(SSA)]).score.mean())
R.num("s2-wgi-radar takeaway / home / s2.md", "Dimensions above SSA average", 6, above_avg, fw)
ge = WG["ge"].query("year==2025").set_index("iso3").score; cc = WG["cc"].query("year==2025").set_index("iso3").score
ok = all(ge["SEN"] > ge[p] and cc["SEN"] > cc[p] for p in ("CIV", "GHA", "MLI"))
R.add("s2-wgi-radar takeaway / s2.md", "Above all three peers on GE and CC", "yes", str(ok), fw, "match" if ok else "MISMATCH")

# ------------------------------------------------ CPI
x = read_xlsx_any("data/raw/ti_cpi/CPI2025_Results.xlsx")
ts = x["CPI Timeseries 2012 - 2025"]
hdr = [str(h).replace("CPI Score", "CPI score") for h in ts.iloc[3]]; ts = ts.iloc[4:].copy(); ts.columns = hdr
ts = ts[ts["ISO3"].notna()]
fc = "data/raw/ti_cpi/CPI2025_Results.xlsx"
hist = x["CPI Historical"]; hh = list(hist.iloc[3]); hist = hist.iloc[4:].copy(); hist.columns = hh
g25 = x["CPI2025"]; gh = list(g25.iloc[3]); g25 = g25.iloc[4:].copy(); g25.columns = gh
c = chart("s2-cpi-ranks")
for row in c["data"]["rows"]:
    y = int(row[0]); T = f"s2-cpi-ranks {y}"
    col = f"CPI score {y}"
    d = ts[["ISO3", col]].dropna(); d[col] = d[col].astype(float)
    vals = dict(zip(d.ISO3, d[col]))
    R.num(T, "SEN score", num(row[1]), vals["SEN"], fc)
    if y == 2025:
        rw = g25[g25.ISO3 == "SEN"].iloc[0]; lo, hi = rw["Lower CI"], rw["Upper CI"]
    else:
        rw = hist[(hist.ISO3 == "SEN") & (hist.Year == float(y))].iloc[0]; lo, hi = rw["Lower CI"], rw["Upper CI"]
    lo_s, hi_s = [float(v) for v in row[2].split(" to ")]
    R.num(T, "CI low", lo_s, lo, fc, dec=0); R.num(T, "CI high", hi_s, hi, fc, dec=0)
    R.num(T, "SSA avg", num(row[3]), np.mean([v for k, v in vals.items() if k in SSA]), fc)
    # all countries scored that year: Historical sheet (keeps countries later dropped, e.g. PRI 2012-14), CPI2025 sheet for 2025
    if y == 2025:
        dd = g25[g25["CPI 2025 score"].notna()]; allv = dict(zip(dd.ISO3, dd["CPI 2025 score"].astype(float)))
    else:
        dd = hist[(hist.Year == float(y)) & hist["CPI score"].notna()]; allv = dict(zip(dd.ISO3, dd["CPI score"].astype(float)))
    r, n = rank_of(allv, "SEN"); R.rank(T, "global rank", *rk(row[4]), r, n, fc, note="Historical/CPI2025 sheet, all countries scored that year")
    r, n = rank_of(allv, "SEN", universe=SSA); R.rank(T, "SSA rank", *rk(row[5]), r, n, fc)
    if y < 2025:
        R.num(T, "TI published rank (Historical sheet)", rk(row[4])[0], float(dd[dd.ISO3 == "SEN"]["Rank"].iloc[0]), fc)
    scol = f"Sources {y}"
    R.num(T, "sources", num(row[6]), float(ts[ts.ISO3 == "SEN"][scol].iloc[0]), fc)
    rcol = f"Rank {y}"
    if rcol in ts.columns:
        R.num(T, "TI published rank", rk(row[4])[0], float(ts[ts.ISO3 == "SEN"][rcol].iloc[0]), fc)
c = chart("s2-cpi-trend")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {}
    for y in shown:
        col = f"CPI score {y}"
        d = ts[["ISO3", col]].dropna(); d[col] = d[col].astype(float)
        der[y] = d[d.ISO3.isin(SSA)][col].mean() if iso == "SSF" else (float(d[d.ISO3 == iso][col].iloc[0]) if len(d[d.ISO3 == iso]) else None)
    R.ser("s2-cpi-trend", f"{name} CPI", shown, der, fc)
nn = [len(ts[f"CPI score {y}"].dropna()) for y in range(2012, 2026)]
R.add("s2-cpi-trend note / s2.md", "Countries scored range 2012-2025", "168 to 182", f"{min(nn)} to {max(nn)}", fc, "match" if (min(nn), max(nn)) == (168, 182) else "MISMATCH")
R.num("s2-cpi-trend note", "SEN 2025 CI low (1 dp)", 44.1, float(g25[g25.ISO3 == "SEN"]["Lower CI"].iloc[0]), fc)
R.num("s2-cpi-trend note", "SEN 2025 CI high (1 dp)", 47.9, float(g25[g25.ISO3 == "SEN"]["Upper CI"].iloc[0]), fc)
v25 = dict(zip(ts.ISO3, pd.to_numeric(ts["CPI score 2025"], errors="coerce")))
for iso, sc, rr_ in [("CIV", 43, 10), ("GHA", 43, 10), ("MLI", 28, 27)]:
    R.num("s2.md / takeaways", f"{iso} CPI 2025", sc, v25[iso], fc)
    r, n = rank_of(v25, iso, universe=SSA); R.rank("s2.md / takeaways", f"{iso} CPI SSA rank 2025", rr_, 48, r, n, fc)
sen_s = [float(ts[ts.ISO3 == 'SEN'][f'CPI score {y}'].iloc[0]) for y in range(2015, 2026)]
R.add("s2.md", "Score reached 44 by 2015 and stayed 43 to 46 since", "44; 43-46", f"{sen_s[0]}; {min(sen_s)}-{max(sen_s)}", fc, "match" if sen_s[0] == 44 and (min(sen_s), max(sen_s)) == (43, 46) else "MISMATCH")

# ------------------------------------------------ LPI
LPIC = {"Overall LPI": "OVRL", "Customs": "CUST", "Infrastructure": "INFR", "International shipments": "ITRN", "Logistics competence": "LOGS", "Tracking and tracing": "TRAC", "Timeliness": "TIME"}
lpi = {}
for lab, cd in LPIC.items():
    df = wb_api_json(f"data/raw/lpi/LP.LPI.{cd}.XQ_source66.json")
    df = df[~df.iso3.isin(AGG) & (df.iso3 != "")]
    lpi[lab] = df
fl = "data/raw/lpi/LP.LPI.*.XQ_source66.json"
c = chart("s2-lpi-components")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {}
    for lab in LPIC:
        d = lpi[lab][lpi[lab].year == 2018]
        der[lab] = d[d.iso3.isin(SSA)].value.mean() if iso == "SSF" else d[d.iso3 == iso].value.iloc[0]
    R.ser("s2-lpi-components", f"{name} LPI 2018", shown, der, fl)
c = chart("s2-lpi-ranks")
for row in c["data"]["rows"]:
    lab = row[0]; d = lpi[lab][lpi[lab].year == 2018]; vals = dict(zip(d.iso3, d.value)); T = f"s2-lpi-ranks {lab}"
    R.num(T, "SEN score", num(row[1]), vals["SEN"], fl)
    R.num(T, "SSA avg", num(row[2]), np.mean([v for k, v in vals.items() if k in SSA]), fl, note=f"n={sum(1 for k in vals if k in SSA)}")
    r, n = rank_of(vals, "SEN"); R.rank(T, "global", *rk(row[3]), r, n, fl)
    r, n = rank_of(vals, "SEN", universe=SSA); R.rank(T, "SSA", *rk(row[4]), r, n, fl)
    for col, iso in [(5, "CIV"), (6, "GHA"), (7, "MLI")]:
        r, n = rank_of(vals, iso, universe=SSA); R.rank(T, f"{iso} SSA", *rk(row[col]), r, n, fl)
ovr = lpi["Overall LPI"]
c = chart("s2-lpi-trend")
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {}
    for y in shown:
        d = ovr[ovr.year == y]
        if iso == "SSF":
            der[y] = d[d.iso3.isin(SSA)].value.mean()
        else:
            der[y] = d[d.iso3 == iso].value.iloc[0] if len(d[d.iso3 == iso]) else None
    R.ser("s2-lpi-trend", f"{name} LPI overall", shown, der, fl)
for y, (g_, gn_), (s_, sn_) in [(2007, (101, 150), (16, 39)), (2010, (58, 155), (2, 36)), (2012, (110, 155), (17, 38)), (2014, (101, 160), (11, 42)), (2016, (132, 160), (26, 40)), (2018, (141, 160), (28, 39))]:
    d = ovr[ovr.year == y]; vals = dict(zip(d.iso3, d.value))
    r, n = rank_of(vals, "SEN"); R.rank("s2-lpi-trend note / s2.md", f"LPI global rank {y}", g_, gn_, r, n, fl)
    r, n = rank_of(vals, "SEN", universe=SSA); R.rank("s2-lpi-trend note", f"LPI SSA rank {y}", s_, sn_, r, n, fl)
d23 = ovr[ovr.year == 2023]
R.num("s2-lpi-trend note", "LPI 2023 economies", 139, len(d23), fl)
R.num("s2-lpi-trend note", "LPI 2023 SSA economies", 26, int(d23.iso3.isin(SSA).sum()), fl)
R.num("s2-lpi-trend / s2.md", "Peak score 2010", 2.86, ovr[(ovr.year == 2010) & (ovr.iso3 == "SEN")].value.iloc[0], fl)
lb = wdi("LP.LPI.OVRL.RK.LB", base="data/raw/lpi"); ub = wdi("LP.LPI.OVRL.RK.UB", base="data/raw/lpi")
R.num("s2-lpi-components note / s2.md", "Rank lower bound 2018", 115, lb[(lb.iso3 == "SEN") & (lb.year == 2018)].value.iloc[0], "data/raw/lpi/LP.LPI.OVRL.RK.LB csv")
R.num("s2-lpi-components note / s2.md", "Rank upper bound 2018", 159, ub[(ub.iso3 == "SEN") & (ub.year == 2018)].value.iloc[0], "data/raw/lpi/LP.LPI.OVRL.RK.UB csv")
offr = wdi("LP.LPI.OVRL.RK", base="data/raw/lpi")
R.num("s2-lpi-ranks note", "Official overall rank 2018 (LP.LPI.OVRL.RK)", 141, offr[(offr.iso3 == "SEN") & (offr.year == 2018)].value.iloc[0], "data/raw/lpi/LP.LPI.OVRL.RK csv")
below = sum(1 for lab in list(LPIC)[1:] if lpi[lab][(lpi[lab].year == 2018) & (lpi[lab].iso3 == "SEN")].value.iloc[0] < lpi[lab][(lpi[lab].year == 2018) & lpi[lab].iso3.isin(SSA)].value.mean())
R.num("s2-lpi-ranks takeaway / s2.md", "Components below SSA avg", 5, below, fl)

# ------------------------------------------------ index ranks summary and quarters
c = chart("s2-index-ranks")
def quarter(r_, n_):
    q = r_ / n_
    return "in the top quarter" if q <= 0.25 else "in the upper half" if q <= 0.5 else "in the lower half" if q <= 0.75 else "in the bottom quarter"
top = 0; gov_top = 0; world_mid = 0; world_bottom = []
for row in c["data"]["rows"]:
    sr, sn = rk(row[4]); gr_, gn_ = rk(row[3])
    R.add("s2-index-ranks", f"{row[0]} place", row[5], quarter(sr, sn), "derived from the ranks above", "match" if row[5] == quarter(sr, sn) else "MISMATCH")
    if "Doing Business" in row[0]:
        continue
    if quarter(sr, sn) == "in the top quarter":
        top += 1
        if row[0].startswith("WGI") or row[0].startswith("Corruption"):
            gov_top += 1
    qg = gr_ / gn_
    if 0.25 < qg <= 0.75:
        world_mid += 1
    if qg > 0.75:
        world_bottom.append(row[0])
R.num("s2-index-ranks takeaway / home / s2.md", "Top quarter of SSA (of 12 current measures)", 7, top, "derived")
R.num("s2-index-ranks takeaway / s2.md", "Top quarter among 7 governance measures", 6, gov_top, "derived")
R.num("s2.md / takeaways", "World: measures in middle two quarters (of 12)", 11, world_mid, "derived")
R.add("s2.md / takeaways", "World bottom quarter = LPI", "LPI", "; ".join(world_bottom), "derived", "match" if len(world_bottom) == 1 and "Logistics" in world_bottom[0] else "MISMATCH")

# ------------------------------------------------ round-3 additions: s2-index-ranks values and ranks, straight from raw
c = chart("s2-index-ranks")
for row in c["data"]["rows"]:
    lab = row[0]; T = f"s2-index-ranks {lab}"
    shown_v = float(str(row[2]).split(" of ")[0])
    sg, sgn = rk(row[3]); sr_, srn = rk(row[4])
    if lab.startswith("WGI "):
        sh = {l: s for s, l in DIMS}[lab[4:]]
        d25 = WG[sh].query("year==2025").dropna(subset=["est"]).set_index("iso3")
        R.num(T, "score", shown_v, d25.loc["SEN", "score"], fw)
        r, n = rank_of(d25.est.to_dict(), "SEN"); R.rank(T, "global", sg, sgn, r, n, fw)
        r, n = rank_of(d25.est.to_dict(), "SEN", universe=SSA); R.rank(T, "SSA", sr_, srn, r, n, fw)
    elif lab.startswith("Corruption"):
        dd = g25[g25["CPI 2025 score"].notna()]; allv = dict(zip(dd.ISO3, dd["CPI 2025 score"].astype(float)))
        R.num(T, "score", shown_v, allv["SEN"], fc)
        r, n = rank_of(allv, "SEN"); R.rank(T, "global", sg, sgn, r, n, fc)
        r, n = rank_of(allv, "SEN", universe=SSA); R.rank(T, "SSA", sr_, srn, r, n, fc)
    elif lab.startswith("Logistics"):
        d = ovr[ovr.year == 2018]; vals = dict(zip(d.iso3, d.value))
        R.num(T, "score", shown_v, vals["SEN"], fl)
        r, n = rank_of(vals, "SEN"); R.rank(T, "global", sg, sgn, r, n, fl)
        r, n = rank_of(vals, "SEN", universe=SSA); R.rank(T, "SSA", sr_, srn, r, n, fl)
    elif lab.startswith("B-READY"):
        key = {"B-READY Regulatory Framework (pillar)": "Pillar 1: Regulatory Framework", "B-READY Public Services (pillar)": "Pillar 2: Public Services",
               "B-READY Operational Efficiency (pillar)": "Pillar 3: Operational Efficiency", "B-READY International Trade (topic)": "Topic: International Trade"}[lab]
        d = brv[key]
        R.num(T, "score", shown_v, d["SEN"], fpath(BR[key]))
        r, n = rank_of(d.to_dict(), "SEN"); R.rank(T, "global", sg, sgn, r, n, fpath(BR[key]))
        r, n = rank_of(d.to_dict(), "SEN", universe=SSA); R.rank(T, "SSA", sr_, srn, r, n, fpath(BR[key]))
    elif "ease of doing" in lab:
        R.num(T, "score", shown_v, score_all["SEN"], "DB score json")
        R.rank(T, "global (official)", sg, sgn, int(rank_all["SEN"]), len(rank_all), "DB rank json")
        r, n = rank_of(ssa_ranked, "SEN", higher_better=False); R.rank(T, "SSA", sr_, srn, r, n, "DB rank json")
    elif "trading across" in lab:
        R.num(T, "score", shown_v, tab_score["SEN"], "DB TAB score json")
        R.rank(T, "global (official)", sg, sgn, int(tab_rank["SEN"]), len(tab_rank), "DB TAB rank json")
        r, n = rank_of(ssa_tab, "SEN", higher_better=False); R.rank(T, "SSA", sr_, srn, r, n, "DB TAB rank json")
    else:
        R.add(T, "row", lab, "", "", "MISMATCH", "row not recognised by checker")

# WGI peer and trend claims
def wrank(sh, iso, year=2025):
    d = WG[sh].query(f"year=={year}").dropna(subset=["est"]).set_index("iso3")
    return rank_of(d.est.to_dict(), iso, universe=SSA)[0]
others = [sh for sh, lab in DIMS if sh not in ("ge", "cc")]
ok = all(wrank(sh, "GHA") < wrank(sh, "SEN") for sh in others) and all(wrank(sh, "GHA") > wrank(sh, "SEN") for sh in ("ge", "cc"))
R.add("s2.md 2.4 peers", "Ghana ranks above SEN on VA, PV, RQ, RL (not GE, CC)", "yes", str(ok), fw, "match" if ok else "MISMATCH")
civ_above = [lab for sh, lab in DIMS if wrank(sh, "CIV") < wrank(sh, "SEN")]
R.add("s2.md 2.4 peers", "CIV above SEN only on Regulatory Quality (8 of 48)", "Regulatory Quality, 8", f"{', '.join(civ_above)}, {wrank('rq', 'CIV')}", fw, "match" if civ_above == ["Regulatory Quality"] and wrank("rq", "CIV") == 8 else "MISMATCH")
R.num("s2.md 2.4 peers", "Mali Political Stability SSA rank (48 of 48)", 48, wrank("pv", "MLI"), fw)
slipped = [lab for sh, lab in DIMS if wrank(sh, "SEN") > wrank(sh, "SEN", 2005)]
R.add("s2.md 2.4 over time", "Slipped since 2005 on RQ and RL", "Regulatory Quality, Rule of Law", ", ".join(slipped), fw, "match" if slipped == ["Regulatory Quality", "Rule of Law"] else "MISMATCH")
# 0 differences: rank on score == rank on estimate, every economy, six dims, 2025
diffs = 0; tot = 0
for sh, lab in DIMS:
    d = WG[sh].query("year==2025").dropna(subset=["est"]).set_index("iso3")
    e = d.est.to_dict(); s_ = d.score.to_dict()
    for k in d.index:
        tot += 1
        if rank_of(e, k)[0] != rank_of(s_, k)[0]:
            diffs += 1
R.num("s2-wgi-ranks note / takeaways", "Rank on score vs rank on estimate, all economies x 6 dims (differences)", 0, diffs, fw, note=f"{tot} economy-dimension pairs")
# CPI 0 differences: our rank from score vs TI rank, every country, every year
cd_ = 0; ct = 0
for y in range(2012, 2026):
    if y == 2025:
        dd = g25[g25["CPI 2025 score"].notna()]; sc = dict(zip(dd.ISO3, dd["CPI 2025 score"].astype(float))); pr = dict(zip(dd.ISO3, dd["Rank"].astype(float)))
    else:
        dd = hist[(hist.Year == float(y)) & hist["CPI score"].notna()]; sc = dict(zip(dd.ISO3, dd["CPI score"].astype(float))); pr = dict(zip(dd.ISO3, pd.to_numeric(dd["Rank"], errors="coerce")))
    for k in sc:
        ct += 1
        if rank_of(sc, k)[0] != pr[k]:
            cd_ += 1
R.num("s2-cpi-trend note / takeaways", "Our CPI rank vs TI published rank, all countries 2012-2025 (differences)", 0, cd_, fc, note=f"{ct} country-years")
# DB trading across borders: re-rank ranked economies vs official
mism_t = sum(1 for k in tab_rank if rank_of({x: tab_score[x] for x in tab_rank if tab_score.get(x) is not None}, k)[0] != int(tab_rank[k]))
R.num("s2-doing-business note", "TAB re-rank vs official (differences)", 0, mism_t, "DB TAB jsons")
# LPI official ranks: overall every edition, components 2018
offr_all = wdi("LP.LPI.OVRL.RK", base="data/raw/lpi")
od = 0; ot = 0
for y in sorted(ovr.year.unique()):
    if y == 2023:
        continue
    d = ovr[ovr.year == y]; vals = dict(zip(d.iso3, d.value))
    off = offr_all[offr_all.year == y].set_index("iso3").value.to_dict()
    for k in vals:
        if k in off:
            ot += 1
            if rank_of(vals, k)[0] != int(off[k]):
                od += 1
R.num("takeaways (data-quality) LPI", "Overall rank vs official, editions 2007-2018 (differences)", 0, od, "data/raw/lpi/LP.LPI.OVRL.RK + XQ json", note=f"{ot} economy-editions compared")
comp_diff = set(); sen_diff = False
for lab, cd in list(LPIC.items())[1:]:
    off = wdi(f"LP.LPI.{cd}.RK", base="data/raw/lpi"); off = off[off.year == 2018].set_index("iso3").value.to_dict()
    d = lpi[lab][lpi[lab].year == 2018]; vals = dict(zip(d.iso3, d.value))
    for k in vals:
        if k in off and rank_of(vals, k)[0] != int(off[k]):
            comp_diff.add(k)
            if k == "SEN":
                sen_diff = True
R.num("s2-lpi-ranks note / takeaways", "Economies whose 2018 component rank differs from official", 4, len(comp_diff), "data/raw/lpi/LP.LPI.*.RK", note=",".join(sorted(comp_diff)))
R.add("s2-lpi-ranks note", "Senegal not among them", "not among", str(not sen_diff), "data/raw/lpi/LP.LPI.*.RK", "match" if not sen_diff else "MISMATCH")
sen_ed = ovr[ovr.iso3 == "SEN"].set_index("year").value
R.add("s2-lpi-trend takeaway", "2.25 in 2018 is the lowest of 6 editions", "lowest of 6", f"{len(sen_ed)} editions, min year {int(sen_ed.idxmin())}", fl, "match" if len(sen_ed) == 6 and int(sen_ed.idxmin()) == 2018 else "MISMATCH")
above = [lab for lab in list(LPIC)[1:] if lpi[lab][(lpi[lab].year == 2018) & (lpi[lab].iso3 == "SEN")].value.iloc[0] > lpi[lab][(lpi[lab].year == 2018) & lpi[lab].iso3.isin(SSA)].value.mean()]
R.add("s2.md 2.6", "Infrastructure the only component above the SSA average", "Infrastructure", ", ".join(above), fl, "match" if above == ["Infrastructure"] else "MISMATCH")
# survey names (WDI footnotes) and survey years
fn = json.load(open(os.path.join(ROOT, "data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json")))
def survey(iso, y):
    f_ = fn.get(f"{iso}~SI.POV.DDAY~YR{y}", {}).get("footnote", "")
    m_ = re.search(r"data from ([^.]+)\.", f_)
    return m_.group(1) if m_ else None
exp = [("SEN", 2001, "ESAM-II"), ("SEN", 2005, "ESPS-I"), ("SEN", 2011, "ESPS-II"), ("SEN", 2018, "EHCVM"), ("SEN", 2021, "EHCVM"), ("CIV", 2015, "ENV"), ("CIV", 2018, "EHCVM"), ("MLI", 2018, "EHCVM")]
for iso, y, s_ in exp:
    got = survey(iso, y)
    R.add("s2 poverty notes / s2.md", f"{iso} {y} survey", s_, str(got), "data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json", "match" if got == s_ else "MISMATCH")
mli_prev = sorted(int(k.split("YR")[1]) for k in fn if k.startswith("MLI~") and int(k.split("YR")[1]) < 2018)
R.add("s2 poverty notes", "Mali survey before 2018 is ELIM", "ELIM", f"{mli_prev[-1] if mli_prev else None}: {survey('MLI', mli_prev[-1]) if mli_prev else None}", "data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json",
      "match" if mli_prev and str(survey("MLI", mli_prev[-1])).startswith("ELIM") else "MISMATCH")
R.num("s2.md / s2-gini", "Gini 2021", 36.2, gini.loc["SEN", 2021], fpath("SI.POV.GINI"))
# archive version evidence for the $2.15 label (data/raw/wdi_archive README)
def arcv(fname, iso="SEN", year=2018):
    jj = json.load(open(os.path.join(ROOT, "data/raw/wdi_archive", fname)))
    for d in jj["source"]["data"]:
        var = {v["concept"]: v for v in d["variable"]}
        if var["Country"]["id"] == iso and int(var["Time"]["value"]) == year:
            return d["value"]
for fname, lo, hi, line in [("SI.POV.DDAY_v202207_focus4.json", 7.55, 7.65, "$1.90 2011 PPP"), ("SI.POV.DDAY_v202504_focus4.json", 9.15, 9.35, "$2.15 2017 PPP"), ("SI.POV.DDAY_v202506_focus4.json", 19.05, 19.15, "$3.00 2021 PPP")]:
    v = arcv(fname)
    R.add("s2-poverty-215 (label evidence)", f"SEN 2018 in {fname} ({line})", f"{lo}-{hi}", str(v), f"data/raw/wdi_archive/{fname}", "match" if v is not None and lo <= float(v) <= hi else "MISMATCH")
# PIP raw file cross-check of the $3.00 values (SEN, national)
pip_n = pip[pip.reporting_level == "national"] if "reporting_level" in pip.columns else pip
for y, v in [(2011, 53.3), (2018, 19.1), (2021, 17.9)]:
    rr_ = pip_n[pip_n.reporting_year == y]
    R.num("s2-poverty-300 (PIP raw cross-check)", f"SEN $3.00 {y} headcount x100", v, float(rr_.headcount.iloc[0]) * 100 if len(rr_) else None, "data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv")
# Doing Business statement quote
html = open(os.path.join(ROOT, "data/raw/doing_business/wb_statement_2021-09-16/world-bank-group-to-discontinue-doing-business-report.html"), encoding="utf-8", errors="replace").read()
txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).replace("&nbsp;", " ")
q = "after data irregularities on Doing Business 2018 and 2020 were reported internally in June 2020"
R.add("s2.md / s2-doing-business note", "Quote in saved statement (case-insensitive: source opens the sentence with 'After')", "found", str(q.lower() in txt.lower()), "data/raw/doing_business/wb_statement_2021-09-16/...html", "match" if q.lower() in txt.lower() else "MISMATCH")
R.add("s2.md / s2-doing-business note", "Statement date 16 September 2021", "found", str(("September 16, 2021" in txt) or ("16 September 2021" in txt) or ("2021/09/16" in html)), "same", "match" if (("September 16, 2021" in txt) or ("2021/09/16" in html)) else "MISMATCH")
R.rows = [r_ for r_ in R.rows if not (r_["status"] == "pending" and r_["item"].startswith("World Bank discontinued DB"))]
R.save()
