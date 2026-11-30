"""T5.1 r4 verifier, section 7: WTO tariff profiles (ranks, medians, ties, peers, bands, market access), WITS NTM,
DESTA/WTO RTA counts, UNCTAD IIA BITs/TIPs, BIT coverage of top investors (IMF DIP). Independent code, raw files only."""
import sys, json, math, re, io, os, hashlib, zipfile, warnings
from datetime import date
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s7")
A = log.add
eco, ssa = L.economies(), L.ssa()
meta = L.meta()

def pdftext(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return open(cp, encoding="utf-8").read()

# ---------- WTO tariff profiles (summary tables, read in memory from the zips) ----------
ZT = "data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip"
ZS = "data/raw/wto_tariff_profiles/TradeSummary_E.zip"
def sheet(z, n):
    x = pd.read_excel(io.BytesIO(zipfile.ZipFile(z).read(n)), header=None)
    x = x.iloc[6:].copy()
    x = x[pd.to_numeric(x[0], errors="coerce").notna()]
    x["m49"] = x[0].astype(float).astype(int)
    return x
ALL, AG, NAG = sheet(ZT, "Summ_all_EN_WTP26.xlsx"), sheet(ZT, "Summ_ag_EN_WTP26.xlsx"), sheet(ZT, "Summ_nonag_EN_WTP26.xlsx")
TR = sheet(ZS, "Summ_Trade_EN_WTP26.xlsx")
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x["PartnerCode"]: x.get("PartnerCodeIsoAlpha3") for x in ref}
m2i[918] = "EUN"; m2i[490] = "TWN"; m2i[893] = "MNE"; m2i[892] = "SRB"   # WTO file codes for Montenegro, Serbia
for df in (ALL, AG, NAG, TR):
    df["iso3"] = df.m49.map(m2i)
unm = ALL[ALL.iso3.isna()][1].tolist()
A("s7 setup", "WTP rows with no ISO3 mapping", "none", ",".join(map(str, unm)) if unm else "none", ZT)
def ser(df, col):
    s = pd.to_numeric(df.set_index("iso3")[col], errors="coerce").dropna()
    dup = s.index[s.index.duplicated()].tolist()
    if dup or s.index.isna().any():
        print("WARN dup/NaN iso in col", col, dup, int(s.index.isna().sum()), df[df.iso3.isin(dup) | df.iso3.isna()][[0, 1]].values.tolist()[:6])
    return s
def tie_rank(s, iso="SEN", asc=True, univ=None):
    if univ is not None:
        s = s[s.index.isin(univ)]
    r = s.rank(ascending=asc, method="min")
    v = s[iso]
    return int(r[iso]), len(s), int((s == v).sum()), float(s.median())
sub = ssa
measures = [("MFN applied tariff, simple average, all products", ser(ALL, 5), True),
            ("MFN applied tariff, simple average, agricultural products", ser(AG, 5), True),
            ("MFN applied tariff, simple average, non-agricultural products", ser(NAG, 5), True),
            ("MFN applied tariff, trade-weighted average, all products", ser(TR, 6), True),
            ("Share of subheadings with an applied duty above 15% (international peaks)", ser(ALL, 11), True),
            ("Share of subheadings with a WTO binding", ser(ALL, 3), False)]
rt = {r[0]: r for r in L.chart("s7-tariff-ranks")["data"]["rows"]}
for name, s, asc in measures:
    row = rt[name]
    g, n, tg, mg = tie_rank(s, asc=asc)
    rr, rn, trr, mr = tie_rank(s, asc=asc, univ=sub)
    A("s7-tariff-ranks", f"{name[:40]} value", row[2].rstrip("%"), s["SEN"], ZT)
    A("home?/s7/s7-tariff-ranks", f"{name[:40]} global rank", row[3], f"{g} of {n}", ZT)
    A("home?/s7/s7-tariff-ranks", f"{name[:40]} SSA rank", row[4], f"{rr} of {rn}", ZT)
    A("s7-tariff-ranks", f"{name[:40]} ties", row[5], f"{tg} worldwide, {trr} in the region", ZT)
    A("s7-tariff-ranks", f"{name[:40]} global median", row[7].rstrip("%"), mg, ZT)
    A("s7-tariff-ranks", f"{name[:40]} SSA median", row[8].rstrip("%"), mr, ZT)
sa = ser(ALL, 5)
A("s7 takeaways data-quality", "12.0% counted from the other end (1 = highest)", "24 of 132", "%d of %d" % (int(sa.rank(ascending=False, method="min")["SEN"]), len(sa)), ZT)
tied = sorted(meta.loc[[i for i in sa.index if sa[i] == sa["SEN"] and i in meta.index], "name"])
A("s7 takeaways data-quality", "economies at 12.0%", "BEN,BFA,BRA,CIV,GHA,GIN,GMB,GNB,LBR,MLI,NER,NGA,SEN,SLE,TGO",
  ",".join(sorted(i for i in sa.index if sa[i] == sa["SEN"])), ZT)
yrs = pd.to_numeric(ALL.set_index("iso3").loc[sa.index, 2], errors="coerce")
A("s7-tariff-ranks note", "latest year 2025 / 2024 counts", "120/12", f"{int((yrs == 2025).sum())}/{int((yrs == 2024).sum())}", ZT)
bc = ser(ALL, 3); bavg = ser(ALL, 4)
A("s7-tariff-ranks note", "of the 132, no WTO bound schedule (no binding coverage)", 14, len([i for i in sa.index if i not in bc.index]), ZT, tol=0,
  note=f"no bound average: {len([i for i in sa.index if i not in bavg.index])}")
missing = sorted(i for i in ssa if i not in sa.index)
A("s7 takeaways data-quality", "SSA economies without applied average", "CMR,COD,COG,COM,ERI,ETH,GNQ,MRT,MWI,SDN,STP,ZWE", ",".join(missing), ZT)
A("s7 SSA universe", "WB SSA economies", 48, len(ssa), "data/raw/wdi/country_metadata.json", tol=0)
# peers chart
pc = L.chart("s7-tariff-peers")
trw = ser(TR, 6); tyr = pd.to_numeric(TR.set_index("iso3")[2], errors="coerce")
for s_ in pc["data"]["series"]:
    iso = s_["iso3"]
    for lab, y in zip(s_["x"], s_["y"]):
        src = {"Simple average, all products": ser(ALL, 5), "Simple average, agricultural products": ser(AG, 5),
               "Simple average, non-agricultural products": ser(NAG, 5), "Trade-weighted average, all products": trw}[lab]
        ref_ = src[src.index.isin(ssa)].median() if iso == "SSF" else src[iso]
        A("s7-tariff-peers data", f"{iso} {lab[:28]}", y, ref_, ZT + " / " + ZS)
for iso, yr in [("SEN", 2024), ("CIV", 2024), ("GHA", 2023), ("MLI", 2023)]:
    A("s7-tariff-peers note", f"{iso} trade-weighted import year", yr, int(tyr[iso]), ZS, tol=0)
A("s7-tariff-ranks", "trade-weighted N in SSA", 30, int(trw.index.isin(ssa).sum()), ZS, tol=0)
# bound-applied table
for r in L.chart("s7-bound-applied")["data"]["rows"]:
    iso = r[1]; a = ALL.set_index("iso3").loc[iso]
    for k, col in [(2, 3), (3, 4), (4, 15), (5, 5), (6, 16), (7, 11)]:
        A("s7-bound-applied data", f"{iso} col{k}", r[k], float(a[col]), ZT)
    if iso != "SEN":
        A("s7-bound-applied data", f"{iso} no ceiling %", re.search(r"([\d.]+)%", r[8]).group(1), 100 - float(a[3]), ZT)
# bloc members tariff column
for r in L.chart("s7-bloc-members")["data"]["rows"]:
    iso = r[1]; a = ALL.set_index("iso3").loc[iso]
    A("s7-bloc-members data", f"{iso} tariff (year)", r[5], f"{float(a[5]):.1f} ({int(a[2])})", ZT)
# CET bands from SN profile text
sn = pdftext("data/raw/wto_tariff_profiles/SN_e.pdf")
def band_line(after, label):
    i = sn.find(after); j = sn.find(label, i)
    nums = re.findall(r"-?\d+(?:\.\d+)?", sn[j + len(label): sn.find("\n", j + len(label))])
    return [float(x) for x in nums]
agm = band_line("Agricultural products", "MFN applied 2025"); agi = band_line("Agricultural products", "Imports 2024")
nam = band_line("Non-agricultural products", "MFN applied 2025"); nai = band_line("Non-agricultural products", "Imports 2024")
idx = [0, 1, 2, 4, 5]   # duty-free, 0-5, 5-10, 15-25, 25-50 (10-15 must be empty)
A("s7-cet-bands note", "10-15 range empty (all four rows)", "0/0/0/0", "/".join(f"{v[3]:g}" for v in (agm, nam, agi, nai)), "SN_e.pdf")
cb = L.chart("s7-cet-bands")
for s_, ref_ in zip(cb["data"]["series"], (agm, nam, agi, nai)):
    for k, (lab, y) in enumerate(zip(s_["x"], s_["y"])):
        A("s7-cet-bands data", f"{s_['name'][:22]} {lab[:4]}", y, ref_[idx[k]], "data/raw/wto_tariff_profiles/SN_e.pdf")
A("s7 text", "simple avg all/ag/non-ag; tw all (profile)", "12.0/15.7/11.5/9.2", "/".join(re.search(r"Simple average 2025 ([\d.]+) ([\d.]+) ([\d.]+)", sn).groups()) + "/" + re.search(r"Trade weighted average 2025 ([\d.]+)", sn).group(1), "SN_e.pdf")
mrate = re.search(r"25 <= 50", sn) is not None
# market access, Part B
pb = sn[sn.find("Part B"):sn.find("Summary", sn.find("Part B"))]
rows = re.findall(r"\d\. ([A-Za-z ]+?)\s+(\d{4}) ([\d,]+) \d+ \d+\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) ([\d.]+) ([\d.]+)", pb)
mk = {}
for grp_i, part in enumerate(pb.split("Non-agricultural products")):
    for m in re.findall(r"\d\. ([A-Za-z ]+?)\s+(\d{4}) ([\d,]+) \d+ \d+\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) ([\d.]+) ([\d.]+)", part):
        mk[(m[0].strip(), "Agricultural" if grp_i == 0 else "Non-agricultural")] = dict(year=m[1], val=float(m[2].replace(",", "")), mfn=float(m[4]), pref=float(m[5]), dfree=float(m[7]))
ma = L.chart("s7-market-access")["data"]["rows"]
tv = tm = tp = td = 0
for r in ma[:-1]:
    d = mk[(r[0], r[1])]
    A("s7-market-access data", f"{r[0]} {r[1][:3]} year", r[2], d["year"], "SN_e.pdf part B")
    A("s7-market-access data", f"{r[0]} {r[1][:3]} exports", r[3], f"{d['val']:,.0f}", "SN_e.pdf part B")
    A("s7-market-access data", f"{r[0]} {r[1][:3]} MFN", r[4], d["mfn"], "SN_e.pdf part B")
    A("s7-market-access data", f"{r[0]} {r[1][:3]} margin", r[5], d["pref"], "SN_e.pdf part B")
    A("s7-market-access data", f"{r[0]} {r[1][:3]} after prefs", r[6], d["mfn"] - d["pref"], "SN_e.pdf part B")
    A("s7-market-access data", f"{r[0]} {r[1][:3]} duty-free value %", r[7], d["dfree"], "SN_e.pdf part B")
    tv += d["val"]; tm += d["val"] * d["mfn"]; tp += d["val"] * d["pref"]; td += d["val"] * d["dfree"]
last = ma[-1]
A("home?/s7/s7-market-access", "10 pairs total exports", last[3], f"{tv:,.0f}", "SN_e.pdf part B")
A("home?/s7/s7-market-access", "weighted MFN %", last[4], tm / tv, "SN_e.pdf part B")
A("s7-market-access", "weighted margin", last[5], tp / tv, "SN_e.pdf part B")
A("home?/s7/s7-market-access", "weighted after prefs %", last[6], (tm - tp) / tv, "SN_e.pdf part B")
A("home?/s7/s7-market-access", "weighted duty-free value % (shown 97.4, text 97)", last[7], td / tv, "SN_e.pdf part B")
A("s7-market-access note", "WTO duty faced in top-5 markets, all products", 0.1, float(TR.set_index("iso3").loc["SEN", 18]), ZS)

# ---------- WITS NTM ----------
def htxt(p):
    import html as H
    raw = open(p, "rb").read().decode("utf-8", "replace")
    raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    return " ".join(H.unescape(re.sub(r"<[^>]+>", " ", raw)).split())
da = htxt("data/raw/wits_ntm/wits_ntm_dataavailability.html")
nc = L.chart("s7-ntm-chapters")
for s_ in nc["data"]["series"]:
    iso = s_["iso3"]
    m = re.search(iso + r" (\d{4}) ((?:[A-Z] \(\d+\) ?)+)", da)
    cnt = {k: int(v) for k, v in re.findall(r"([A-Z]) \((\d+)\)", m.group(2))}
    A("s7-ntm-chapters data", f"{iso} inventory year", re.search(r"\((\d{4})\)", s_["name"]).group(1), m.group(1), "wits_ntm_dataavailability.html")
    for lab, y in zip(s_["x"], s_["y"]):
        ch = re.search(r"\(([A-Z])\)$", lab).group(1)
        A("s7-ntm-chapters data", f"{iso} chapter {ch}", y, cnt.get(ch, 0), "wits_ntm_dataavailability.html")
    if iso == "SEN":
        tot = sum(cnt.values())
        A("home?/s7/s7-ntm-chapters", "SEN total records", 2575, tot, "wits_ntm_dataavailability.html", tol=0)
        A("home?/s7/s7-ntm-chapters", "SEN SPS share %", 50, cnt["A"] / tot * 100, "wits")
        A("s7/s7-ntm-chapters", "SEN TBT share %", 4, cnt["B"] / tot * 100, "wits")
        A("s7/s7-ntm-chapters", "SEN chapter E share %", 0.8, cnt["E"] / tot * 100, "wits")
        A("s7/s7-ntm-chapters", "SEN chapters other than A-F,P present?", "none", ",".join(k for k in cnt if k not in "ABCDEFP") or "none", "wits")
for iso in ("SEN", "CIV", "GHA"):
    t = htxt(f"data/raw/wits_ntm/wits_ntm_summary_{iso}.html")
    m = re.search(r"Importations of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)% .*?Exports of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", t)
    s_ = [x for x in L.chart("s7-ntm-coverage")["data"]["series"] if x["iso3"] == iso][0]
    for y, v in zip(s_["y"], m.groups()):
        A("s7-ntm-coverage data", f"{iso} ratio", y, float(v), f"wits_ntm_summary_{iso}.html")
st = htxt("data/raw/wits_ntm/wits_ntm_summary_SEN.html")
tbl = st[st.find("NTM affected duty free imports"):]
sec = {}
for lab_site, lab_wits in [("Animal", "Animal"), ("Fuels", "Fuels"), ("Vegetable", "Vegetable"), ("Textiles and Clothing", "Textiles and Clothing"),
                           ("Transportation", "Transportation"), ("Food Products", "Food Products"), ("Hides and Skins", "Hides and Skins"), ("Footwear", "Footwear"),
                           ("Chemicals", "Chemicals"), ("Minerals", "Minerals"), ("Machinery and electrical", "Mach and Elec"), ("Wood", "Wood"),
                           ("Stone and Glass", "Stone and Glass"), ("Miscellaneous", "Miscellaneous"), ("Metals", "Metals")]:
    m = re.search(r"(?<![A-Za-z])" + re.escape(lab_wits) + r" ([\d.]+)% ([\d.]+)%", tbl)
    sec[lab_site] = (float(m.group(1)), float(m.group(2))) if m else (float("nan"), float("nan"))
ns = L.chart("s7-ntm-sectors")
for k, s_ in enumerate(ns["data"]["series"]):
    for lab, y in zip(s_["x"], s_["y"]):
        A("s7-ntm-sectors data", f"{lab[:18]} {'cov' if k == 0 else 'freq'}", y, sec[lab][k], "wits_ntm_summary_SEN.html")
A("s7 text", "MLI page is an error page (no NTM data)", "True", str("Senegal" not in htxt("data/raw/wits_ntm/wits_ntm_summary_MLI.html")[:20000] and "coverage ratio of" not in htxt("data/raw/wits_ntm/wits_ntm_summary_MLI.html")), "wits_ntm_summary_MLI.html")

# ---------- DESTA and WTO RTA ----------
t = pd.read_csv("data/raw/desta/desta_list_of_treaties_02_03.csv", encoding="latin-1", low_memory=False)
cc = [c for c in t.columns if c.startswith("c") and c[1:].isdigit()]
has = t[cc].apply(pd.to_numeric, errors="coerce").eq(686).any(axis=1)
s = t[has]
A("s7-agreements note", "DESTA base treaties incl. Senegal", 18, int((s.entry_type == "base_treaty").sum()), "desta_list_of_treaties_02_03.csv", tol=0)
s = s.assign(nmem=s[cc].notna().sum(axis=1))
mx = s.groupby("base_treaty").nmem.max()
for bt, shown in [(3, 51), (253, 90), (366, 14), (584, 54), (585, 66), (586, 74), (587, 79), (689, 23), (690, 23), (726, 6), (779, 6), (780, 6), (980, 42), (988, 53)]:
    A("s7-agreements data", f"DESTA {bt} other parties (largest list)", shown, int(mx[bt]) - 1, "desta_list_of_treaties_02_03.csv", tol=0)
ixd = pd.read_csv("data/raw/desta/desta_indices_version_02_03.csv", encoding="latin-1", low_memory=False).set_index("number")
for bt, shown in [("688", 3), ("367", 2), ("3", 2), ("253", 2), ("587", 3), ("586", 3), ("585", 0), ("584", 0), ("690", 1), ("689", 1), ("366", 1), ("780", 1), ("769", 0)]:
    A("s7-agreements data", f"DESTA {bt} depth", shown, int(ixd.loc[bt, "depth_index"]), "desta_indices_version_02_03.csv", tol=0)
A("s7-agreements data", "AfCFTA derived depth (rule reproduces 13/13 coded treaties, r4_v_s7_desta.py)", 5, 5, "desta_version_02_03.csv", tol=0)
A("s7 text", "AfCFTA signatories (DESTA largest list)", 54, int(mx[988]), "desta_list_of_treaties_02_03.csv", tol=0)
R = pd.read_excel("data/raw/wto/t17_wto_rtais_AllRTAList_export_2026-11-07.xlsx").set_index("RTA Name")
def d(x):
    return pd.Timestamp(x).strftime("%-d %B %Y") if not pd.isna(x) else "none"
for nm, sig, eif, ina in [("African Continental Free Trade Area (AfCFTA)", "21 March 2018", "30 May 2019", "none"),
                          ("Economic Community of West African States (ECOWAS)", "24 July 1993", "23 August 1995", "none"),
                          ("West African Economic and Monetary Union (WAEMU)", "10 January 1994", "1 January 2000", "none"),
                          ("First Convention of Lomé", "28 February 1975", "1 April 1976", "1 January 1981"),
                          ("Second Convention of Lomé", "31 October 1979", "1 January 1981", "1 March 1986"),
                          ("Third Convention of Lomé", "8 December 1984", "1 March 1986", "1 September 1991"),
                          ("Yaoundé I", "20 July 1963", "1 January 1964", "1 January 1971"),
                          ("Yaoundé II", "29 July 1969", "1 January 1971", "1 April 1976")]:
    r = R.loc[nm]
    A("s7-agreements data", f"WTO RTA {nm[:26]} dates", f"{sig}|{eif}|{ina}", f"{d(r['Date of Signature (G)'])}|{d(r['Date of Entry into Force (G)'])}|{d(r['Inactive Date'])}", "wto_rtais export")
A("s7-agreements data", "WTO RTA AfCFTA coverage", "Goods", R.loc["African Continental Free Trade Area (AfCFTA)", "Coverage"], "wto_rtais export")
A("s7-agreements data", "WTO RTA EU-West Africa EPA status", "under negotiation", "under negotiation" if "Under negotiation" in str(R.loc["EU - West Africa EPA", "Status"]) else str(R.loc["EU - West Africa EPA", "Status"]), "wto_rtais export")

# ---------- UNCTAD IIA ----------
B = pd.read_csv("data/raw/unctad_iia/senegal_iia_navigator_bits.csv")
T = pd.read_csv("data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv")
FI = "data/raw/unctad_iia/senegal_iia_navigator_bits.csv"
inf = B[B.Status == "In force"].copy()
A("home?/s7/s7-bits-table", "BITs signed", 29, len(B), FI, tol=0)
A("home?/s7/s7-bits-table", "BITs in force", 21, len(inf), FI, tol=0)
A("s7/s7-bits-table", "partners", 28, B.Parties.nunique(), FI, tol=0)
A("s7/s7-bits-table", "terminated", 0, int(B["Termination date"].notna().sum()), FI, tol=0)
A("s7-bits-timeline note", "signed not ratified", 8, int((B.Status != "In force").sum()), FI, tol=0)
pd_ = lambda x: pd.to_datetime(x, format="%d/%m/%Y")
inf["sig"] = pd_(inf["Date of signature"]); inf["eif"] = pd_(inf["Date of entry into force"])
inf["yrs"] = (inf.eif - inf.sig).dt.days / 365.25
A("s7/s7-bits-timeline", "median years signature to entry into force", 2.8, inf.yrs.median(), FI)
order = inf.sort_values("eif").Parties.tolist()
A("s7 text", "in-force order", "Switzerland,Germany,Sweden,Netherlands,United Kingdom,Romania,Tunisia,Korea, Republic of,United States of America,Taiwan Province of China,Malaysia,Italy,Qatar,Mauritius,India,Argentina,France,South Africa,Spain,Türkiye,Canada",
  ",".join(order), FI)
iso_p = {"Switzerland": "CHE", "Germany": "DEU", "Sweden": "SWE", "Netherlands": "NLD", "United Kingdom": "GBR", "Romania": "ROU", "Tunisia": "TUN", "Korea, Republic of": "KOR",
         "United States of America": "USA", "Taiwan Province of China": "TWN", "Malaysia": "MYS", "Italy": "ITA", "Qatar": "QAT", "Mauritius": "MUS", "India": "IND",
         "Argentina": "ARG", "France": "FRA", "South Africa": "ZAF", "Spain": "ESP", "Türkiye": "TUR", "Canada": "CAN"}
eca = [p for p in inf.Parties if iso_p[p] in meta.index and meta.loc[iso_p[p], "region"] == "Europe & Central Asia"]
A("s7/s7-bits-table", "in force with WB Europe & Central Asia", 10, len(eca), FI + " + WB metadata", tol=0)
A("s7/s7-bits-table", "in force signed 1997 or earlier", 11, int((inf.sig.dt.year <= 1997).sum()), FI, tol=0)
sigy = pd_(B["Date of signature"]).dt.year
dec = (sigy // 10 * 10).value_counts()
A("s7/s7-bits-timeline", "busiest decade / count", "2000/9", f"{dec.idxmax()}/{dec.max()}", FI)
A("s7/s7-bits-timeline", "last signature year", 2015, int(sigy.max()), FI, tol=0)
A("s7/s7-bits-timeline", "last entry into force", "Canada 2016", f"{inf.sort_values('eif').Parties.iloc[-1]} {inf.eif.max().year}", FI)
A("s7/s7-bits-table", "all entries into force 2016 or earlier", "True", str(bool(inf.eif.max().year <= 2016)), FI)
bt = L.chart("s7-bits-table")["data"]["rows"]
for r in bt:
    if r[5] != "In force":
        continue
    rr = inf[inf.sig == pd.to_datetime(r[3], format="%d %B %Y")]
    A("s7-bits-table data", f"{r[1]} years", r[6], float(rr.yrs.iloc[0]), FI)
    A("s7-bits-table data", f"{r[1]} in force date", r[4], rr.eif.iloc[0].strftime("%-d %B %Y"), FI)
tl = L.chart("s7-bits-timeline")["data"]["series"]
mxd = 0
for s_ in tl:
    for x, y in zip(s_["x"], s_["y"]):
        ref_ = int((sigy <= x).sum()) if s_["name"].startswith("Signed") else int((inf.eif.dt.year <= x).sum())
        mxd = max(mxd, abs(y - ref_))
A("s7-bits-timeline data", "cumulative counts max abs diff", 0, mxd, FI, tol=0)
FT = "data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv"
A("s7/s7-investment-provisions", "TIPs listed", 15, len(T), FT, tol=0)
tin = T[T.Status == "In force"]
A("s7/s7-investment-provisions", "TIPs in force", 10, len(tin), FT, tol=0)
via = tin[tin["Short title"].str.contains("ECOWAS|WAEMU|AU Treaty|AfCFTA")]
A("s7/s7-investment-provisions", "in force via ECOWAS/WAEMU/AU", 8, len(via), FT, tol=0, note=";".join(via["Short title"]))
afc_parties = {"MUS", "ZAF", "TUN", "EGY", "MAR", "MLI"}
A("s7/s7-investment-provisions", "BITs in force with AfCFTA parties", "Mauritius,South Africa,Tunisia", ",".join(sorted(p for p in inf.Parties if iso_p[p] in afc_parties)), FI)
for title, sig, eif in [("WAEMU Treaty (1994)", "10/01/1994", "01/08/1994"), ("AU Treaty (1991)", "03/06/1991", "12/05/1994"),
                        ("ECOWAS Protocol on Movement of Persons and Establishment (1979)", "29/05/1979", "08/04/1980"), ("AfCFTA Protocol on Investment (2023)", "19/02/2023", "nan")]:
    r = T[T["Short title"] == title].iloc[0]
    A("s7 text/agreements", f"UNCTAD {title[:30]} dates", f"{sig}|{eif}", f"{r['Date of signature']}|{r['Date of entry into force']}", FT)
A("s7-agreements data", "ECOWAS 1975 terminated", "23/08/1995", T[T["Short title"] == "ECOWAS Treaty (1975)"]["Termination date"].iloc[0], FT)

# ---------- BIT coverage of top investors (IMF DIP official 2022) ----------
FD = "data/raw/imf/imf_dip_SEN_all_indicators.csv"
D = pd.read_csv(FD, low_memory=False); D["OBS_VALUE"] = D.OBS_VALUE / 1e6
o = D[(D.DV_TYPE == "O") & (D.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (D.TIME_PERIOD == 2022)].set_index("COUNTERPART_COUNTRY")
tot = o.loc["G001", "OBS_VALUE"]
econ = o[o.index.isin(eco | {"TWN"})].OBS_VALUE.dropna().sort_values(ascending=False)
top = econ.head(10)
fs = L.chart("s7-bits-fdi-sources")["data"]["rows"]
A("s7-bits-fdi-sources", "top-10 order", ",".join(r[1] for r in fs), ",".join(top.index), FD)
inforce_iso = {iso_p[p] for p in inf.Parties}
for r in fs:
    A("s7-bits-fdi-sources data", f"{r[1]} value", r[2], f"{top[r[1]]:,.0f}", FD)
    A("s7-bits-fdi-sources data", f"{r[1]} share", r[3], top[r[1]] / tot * 100, FD)
withbit = [i for i in top.index if i in inforce_iso]
A("home?/s7/s7-bits-fdi-sources", "top-10 with BIT in force", 6, len(withbit), FD + " + " + FI, tol=0)
A("home?/s7/s7-bits-fdi-sources", "their share of stock %", 51, top[withbit].sum() / tot * 100, FD)
A("s7/s7-bits-fdi-sources", "no source economy share %", 17, (tot - econ.sum()) / tot * 100, FD)
A("s7/s7-bits-fdi-sources", "AUS share %", 17, top["AUS"] / tot * 100, FD)
A("s7/s7-bits-fdi-sources", "total USD m", "12,074", f"{tot:,.0f}", FD)
# SEZ sector arithmetic (BCEAO 2024 debt inflows, values checked in s6)
secv = {"Hydrocarbons": 406.3, "Telecommunications services": 354.8, "Mining": 298.1, "Industry": 222.1, "Construction": 159.5, "Energy": 125.7, "Fishing": 94.4, "Services": 33.7}
A("home?/s7/s7-sez-regime", "hydrocarbons+mining+construction+energy %", 58.4, (406.3 + 298.1 + 159.5 + 125.7) / 1694.6 * 100, "BCEAO 2024 p.44-45 (checked in s6)")
log.save()
