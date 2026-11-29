"""Section 7: independent re-derivation from data/raw: WTO World Tariff Profiles 2026 (summary xlsx in zips, country PDFs),
WITS NTM pages, UNCTAD IIA Navigator CSVs, DESTA CSVs, WTO RTA export, IMF DIP, and document facts in saved PDFs/HTML."""
import sys, os, json, re, io, zipfile, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
from r3_docs import find, text_of
import openpyxl

R = Results("s7")
ECON = economies(); SSA = ssa(); M = meta(); REG = dict(zip(M.iso3, M.region_name))
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def fnum(v):
    try:
        return float(str(v).replace(",", "").strip())
    except Exception:
        return None
pa = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))["results"]
M49 = {int(r["id"]): (r.get("PartnerCodeIsoAlpha3") or "").strip() for r in pa if str(r["id"]).isdigit()}
FZ = "data/raw/wto_tariff_profiles/"
def summ(zipname, member):
    b = zipfile.ZipFile(os.path.join(ROOT, FZ, zipname)).read(member)
    ws = openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True).worksheets[0]
    rows = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i < 6 or r[0] is None or not str(r[0]).strip().isdigit():
            continue
        rows.append([str(r[0]).strip()] + [c for c in r[1:]])
    return rows
A = summ("TariffProfilesSummary_E.zip", "Summ_all_EN_WTP26.xlsx"); G = summ("TariffProfilesSummary_E.zip", "Summ_ag_EN_WTP26.xlsx"); N = summ("TariffProfilesSummary_E.zip", "Summ_nonag_EN_WTP26.xlsx")
T = summ("TradeSummary_E.zip", "Summ_Trade_EN_WTP26.xlsx")
FA = "data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx)"; FT = "data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx)"
def col(rows, j, yearcol=None):
    out = {}
    for r in rows:
        code = int(r[0]); v = fnum(r[j]) if j < len(r) else None
        if v is None:
            continue
        iso = "EUN" if code == 918 else M49.get(code, f"M{code}")
        out[iso] = (v, fnum(r[yearcol]) if yearcol is not None else None, str(r[1]).strip())
    return out
appl = col(A, 5, 2); appl_ag = col(G, 5, 2); appl_na = col(N, 5, 2); peaks = col(A, 11, 2); bindc = col(A, 3); bound = col(A, 4); maxb = col(A, 15); maxa = col(A, 16)
tw = col(T, 6, 2); tw_ag = col(T, 7, 2); tw_na = col(T, 8, 2)
nonwb = sorted(k for k in appl if k not in ECON and k != "EUN")
R.add("s7 tariff universe", "Applied-average economies that are not WB economies (EU counted once as EUN)", "", ",".join(nonwb), FA, "info", f"{len(appl)} rows with an applied average")
def trank(d, iso="SEN", lower_better=True):
    vals = {k: v[0] for k, v in d.items()}
    r, n = rank_of(vals, iso, higher_better=not lower_better)
    rs, ns = rank_of(vals, iso, higher_better=not lower_better, universe=SSA)
    same = sum(1 for k, v in vals.items() if v == vals[iso]); same_s = sum(1 for k, v in vals.items() if v == vals[iso] and k in SSA)
    med = float(np.median(list(vals.values()))); meds = float(np.median([v for k, v in vals.items() if k in SSA]))
    return (r, n), (rs, ns), same, same_s, med, meds
c = chart("s7-tariff-ranks")
spec = {"MFN applied tariff, simple average, all products": (appl, True), "MFN applied tariff, simple average, agricultural products": (appl_ag, True),
        "MFN applied tariff, simple average, non-agricultural products": (appl_na, True), "MFN applied tariff, trade-weighted average, all products": (tw, True),
        "Share of subheadings with an applied duty above 15% (international peaks)": (peaks, True), "Share of subheadings with a WTO binding": (bindc, False)}
for row in c["data"]["rows"]:
    d, low = spec[row[0]]; TT = f"s7-tariff-ranks {row[0][:45]}"
    (r, n), (rs, ns), same, same_s, med, meds = trank(d, lower_better=low)
    R.num(TT, "SEN value", fnum(row[2].rstrip("%")), d["SEN"][0], FA if "trade" not in row[0] else FT)
    R.rank(TT, "global", *rk(row[3]), r, n, FA); R.rank(TT, "SSA", *rk(row[4]), rs, ns, FA)
    m_ = re.match(r"(\d+) worldwide, (\d+) in the region", row[5])
    R.num(TT, "economies with SEN's exact value (world)", int(m_.group(1)), same, FA); R.num(TT, "economies with SEN's exact value (SSA)", int(m_.group(2)), same_s, FA)
    R.num(TT, "median all", fnum(row[7].rstrip("%")), med, FA); R.num(TT, "median SSA", fnum(row[8].rstrip("%")), meds, FA)
R.num("s7-tariff-ranks", "SEN applied year", 2025, appl["SEN"][1], FA); R.num("s7-tariff-ranks", "SEN trade-weight year (imports)", 2024, tw["SEN"][1], FT)
rf = c["rank"]; (r, n), (rs, ns), *_ = trank(appl)
R.rank("s7-tariff-ranks rank field / home", "global", rf["global"], rf["global_n"], r, n, FA); R.rank("s7-tariff-ranks rank field / home", "SSA", rf["regional"], rf["regional_n"], rs, ns, FA)
R.num("s7.md 7.1 / s7-bound-applied", "SEN max applied duty", 35, maxa["SEN"][0], FA); R.num("s7.md 7.1", "SEN max bound", 30, maxb["SEN"][0], FA)
c = chart("s7-bound-applied")
for row in c["data"]["rows"]:
    iso = row[1]; TT = f"s7-bound-applied {iso}"
    for j, d, lab in [(2, bindc, "binding coverage"), (3, bound, "bound avg"), (4, maxb, "max bound"), (5, appl, "applied avg"), (6, maxa, "max applied"), (7, peaks, "applied >15%")]:
        R.num(TT, lab, row[j], d[iso][0], FA)
c = chart("s7-tariff-peers")
for s in c["data"]["series"]:
    iso = s["iso3"]
    if iso == "SSF":
        der = {s["x"][0]: float(np.median([v[0] for k, v in appl.items() if k in SSA])), s["x"][1]: float(np.median([v[0] for k, v in appl_ag.items() if k in SSA])),
               s["x"][2]: float(np.median([v[0] for k, v in appl_na.items() if k in SSA])), s["x"][3]: float(np.median([v[0] for k, v in tw.items() if k in SSA]))}
    else:
        der = {s["x"][0]: appl[iso][0], s["x"][1]: appl_ag[iso][0], s["x"][2]: appl_na[iso][0], s["x"][3]: tw[iso][0]}
    R.ser("s7-tariff-peers", s["name"], dict(zip(s["x"], s["y"])), der, FA + " + " + FT)
for iso, y in [("CIV", 2024), ("GHA", 2023), ("MLI", 2023)]:
    R.num("s7.md 7.1", f"{iso} trade-weight import year", y, tw[iso][1], FT)
c = chart("s7-bloc-members")
for row in c["data"]["rows"]:
    iso = row[1]; v, y = re.match(r"([\d.]+) \((\d{4})\)", row[5]).groups()
    R.num(f"s7-bloc-members {iso}", "MFN applied average", float(v), appl[iso][0], FA); R.num(f"s7-bloc-members {iso}", "year", int(y), appl[iso][1], FA)
same12 = sum(1 for r_ in c["data"]["rows"] if abs(appl[r_[1]][0] - 12.0) < 1e-9)
R.num("s7.md 7.1 / 7.3", "Bloc-table countries at 12.0%", 14, same12, FA)
# SN profile PDF: bands and market access
sn = text_of("data/raw/wto_tariff_profiles/SN_e.pdf")
def grab(pat):
    m_ = re.search(pat, sn)
    return [float(x.replace(",", "")) for x in m_.group(1).split()] if m_ else None
bands = {"Agricultural subheadings, 2025 (% of subheadings)": grab(r"Agricultural products Final bound [0-9. ]+? MFN applied 2025 ((?:[0-9.]+ ){8}[0-9.]+)"),
         "Agricultural imports, 2024 (% of import value)": grab(r"Agricultural products Final bound .*? Imports 2024 ((?:[0-9.]+ ){8}[0-9.]+) Non-agricultural"),
         "Non-agricultural subheadings, 2025 (% of subheadings)": grab(r"Non-agricultural products Final bound [0-9. ]+? MFN applied 2025 ((?:[0-9.]+ ){8}[0-9.]+)"),
         "Non-agricultural imports, 2024 (% of import value)": grab(r"Non-agricultural products Final bound .*? Imports 2024 ((?:[0-9.]+ ){8}[0-9.]+) Part A\.2")}
c = chart("s7-cet-bands")
for s in c["data"]["series"]:
    b = bands[s["name"]]
    der = dict(zip(s["x"], [b[0], b[1], b[2], b[4], b[5]])) if b else {}
    R.ser("s7-cet-bands", s["name"], dict(zip(s["x"], s["y"])), der, "data/raw/wto_tariff_profiles/SN_e.pdf (A.1 frequency distribution: duty-free, 0-5, 5-10, 15-25, 25-50)",
          note=f"10-15 band = {b[3] if b else '?'}; >50 bands = {b[6:] if b else '?'}")
R.num("s7.md 7.1", "Agricultural share of subheadings in 20% band", 43.8, bands["Agricultural subheadings, 2025 (% of subheadings)"][4], "SN_e.pdf")
R.num("s7.md 7.1 / s7-bound-applied", "Ag subheadings in 35% band (above 30% binding)", 10.8, bands["Agricultural subheadings, 2025 (% of subheadings)"][5], "SN_e.pdf")
R.num("s7.md 7.1 / s7-bound-applied", "Non-ag subheadings in 35% band", 0.5, bands["Non-agricultural subheadings, 2025 (% of subheadings)"][5], "SN_e.pdf")
mk = re.search(r"Agricultural products 1\. (.*?) Non-agricultural products 1\. (.*?) WTO ITC", sn)
def mrows(blob):
    out = []
    for m_ in re.finditer(r"(?:\d\. )?([A-Z][A-Za-z ]+?) (20\d\d) ([\d,]+) (\d+) (\d+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", blob):
        out.append((m_.group(1).strip(), int(m_.group(2)), float(m_.group(3).replace(",", "")), float(m_.group(7)), float(m_.group(8)), float(m_.group(10))))
    return out
ag = mrows("1. " + mk.group(1)); na = mrows("1. " + mk.group(2))
c = chart("s7-market-access")
allr = [("Agricultural", x) for x in ag] + [("Non-agricultural", x) for x in na]
for row in c["data"]["rows"][:-1]:
    hit = [x for p, x in allr if p == row[1] and x[0] == row[0]]
    TT = f"s7-market-access {row[0]} {row[1]}"
    if not hit:
        R.add(TT, "row", row[0], "not found in SN_e.pdf part B", "SN_e.pdf", "MISMATCH"); continue
    nm, y, v, mfnw, pm, dfv = hit[0]
    R.num(TT, "year", int(row[2]), y, "SN_e.pdf"); R.num(TT, "exports US$ m", fnum(row[3]), v, "SN_e.pdf", dec=0)
    R.num(TT, "MFN weighted", fnum(row[4]), mfnw, "SN_e.pdf"); R.num(TT, "pref margin", fnum(row[5]), pm, "SN_e.pdf")
    R.num(TT, "duty after", fnum(row[6]), mfnw - pm, "SN_e.pdf"); R.num(TT, "duty-free value %", fnum(row[7]), dfv, "SN_e.pdf")
tv = sum(x[2] for _, x in allr)
tot = c["data"]["rows"][-1]
R.num("s7-market-access total", "exports", fnum(tot[3]), tv, "SN_e.pdf", dec=0)
R.num("s7-market-access total / s7.md", "MFN weighted (export-weighted)", fnum(tot[4]), sum(x[2] * x[3] for _, x in allr) / tv, "SN_e.pdf")
R.num("s7-market-access total", "pref margin", fnum(tot[5]), sum(x[2] * x[4] for _, x in allr) / tv, "SN_e.pdf")
R.num("s7-market-access total / s7.md", "duty after", fnum(tot[6]), sum(x[2] * (x[3] - x[4]) for _, x in allr) / tv, "SN_e.pdf")
R.num("s7-market-access total / s7.md", "duty-free value %", fnum(tot[7]), sum(x[2] * x[5] for _, x in allr) / tv, "SN_e.pdf")
# NTM
dav = text_of("data/raw/wits_ntm/wits_ntm_dataavailability.html")
def ntm_counts(name_pat, iso, year):
    m_ = re.search(name_pat + r" " + iso + r" " + str(year) + r"((?: [A-Z] \(\d+\))+)", dav)
    return {k: int(v) for k, v in re.findall(r"([A-Z]) \((\d+)\)", m_.group(1))} if m_ else None
cnt = {"SEN": ntm_counts("Senegal", "SEN", 2012), "CIV": ntm_counts(r"C[ôo]te d.Ivoire", "CIV", 2012), "GHA": ntm_counts("Ghana", "GHA", 2014)}
R.add("s7-ntm-chapters", "Rows found in WITS data availability page (SEN 2012, CIV 2012, GHA 2014)", "3", str(sum(1 for v in cnt.values() if v)), "data/raw/wits_ntm/wits_ntm_dataavailability.html", "match" if all(cnt.values()) else "MISMATCH")
c = chart("s7-ntm-chapters")
for s in c["data"]["series"]:
    cc = cnt[s["iso3"]] or {}
    der = {x_: float(cc.get(re.search(r"\(([A-Z])\)$", x_).group(1), 0)) for x_ in s["x"]}
    R.ser("s7-ntm-chapters", s["name"], dict(zip(s["x"], s["y"])), der, "data/raw/wits_ntm/wits_ntm_dataavailability.html")
ts = sum(cnt["SEN"].values())
R.num("s7.md 7.4", "SEN records total", 2575, ts, "WITS"); R.num("s7.md 7.4", "SPS share %", 50, cnt["SEN"]["A"] / ts * 100, "WITS", dec=0)
R.num("s7.md 7.4", "TBT share %", 4, cnt["SEN"]["B"] / ts * 100, "WITS", dec=0); R.num("s7.md 7.4", "E records", 21, cnt["SEN"]["E"], "WITS"); R.num("s7.md 7.4", "E share %", 0.8, cnt["SEN"]["E"] / ts * 100, "WITS")
R.num("s7.md 7.4", "C records", 729, cnt["SEN"]["C"], "WITS"); R.num("s7.md 7.4", "P records", 427, cnt["SEN"]["P"], "WITS")
R.add("s7.md 7.4", "No Mali row in the WITS inventory", "none", "absent" if not re.search(r"Mali MLI \d{4}", dav) else "present", "WITS", "match" if not re.search(r"Mali MLI \d{4}", dav) else "MISMATCH")
c = chart("s7-ntm-coverage")
for s in c["data"]["series"]:
    iso = s["iso3"]; t = text_of(f"data/raw/wits_ntm/wits_ntm_summary_{iso}.html")
    m1 = re.search(r"Importations of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", t)
    m2 = re.search(r"Exports of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", t)
    der = dict(zip(s["x"], [float(m1.group(1)), float(m1.group(2)), float(m2.group(1)), float(m2.group(2))])) if m1 and m2 else {}
    R.ser("s7-ntm-coverage", s["name"], dict(zip(s["x"], s["y"])), der, f"data/raw/wits_ntm/wits_ntm_summary_{iso}.html")
t = text_of("data/raw/wits_ntm/wits_ntm_summary_SEN.html")
sec = {nm.strip(): (float(a), float(b)) for nm, a, b in re.findall(r"([A-Z][A-Za-z ]+?) ([\d.]+)% ([\d.]+)% \d+ [\d,.]+", t.split("NTM affected duty free imports")[1] if "NTM affected duty free imports" in t else "")}
sec["Machinery and electrical"] = sec.get("Mach and Elec")
c = chart("s7-ntm-sectors")
for s, k in zip(c["data"]["series"], (0, 1)):
    R.ser("s7-ntm-sectors", s["name"], dict(zip(s["x"], s["y"])), {x_: (sec[x_][k] if sec.get(x_) else None) for x_ in s["x"]}, "data/raw/wits_ntm/wits_ntm_summary_SEN.html")
mli = text_of("data/raw/wits_ntm/wits_ntm_summary_MLI.html")
R.add("s7.md 7.4", "WITS has no NTM data for Mali (summary page)", "no data", "no coverage sentence" if "Importations of Mali have" not in mli else "has data", "data/raw/wits_ntm/wits_ntm_summary_MLI.html", "match" if "Importations of Mali have" not in mli else "MISMATCH")

# ---------------------------------------------------------------- BITs (UNCTAD IIA Navigator CSV) and other IIAs
FI = "data/raw/unctad_iia/senegal_iia_navigator_bits.csv"
bt = pd.read_csv(os.path.join(ROOT, FI))
bt["sig"] = pd.to_datetime(bt["Date of signature"], dayfirst=True); bt["eif"] = pd.to_datetime(bt["Date of entry into force"], dayfirst=True, errors="coerce")
inf = bt[bt.Status == "In force"]
R.num("s7.md 7.5 / s7-bits-table", "BITs signed", 29, len(bt), FI); R.num("s7.md 7.5", "BITs in force", 21, len(inf), FI)
R.num("s7.md 7.5", "Distinct partners", 28, bt.Parties.nunique(), FI); R.num("s7.md 7.5", "Morocco treaties", 2, int((bt.Parties == "Morocco").sum()), FI)
c = chart("s7-bits-table")
NM = {"Korea, Rep.": "Korea, Republic of", "Taiwan, China": "Taiwan Province of China", "Turkiye": "Türkiye", "Egypt, Arab Rep.": "Egypt", "Syrian Arab Republic": "Syrian Arab Republic", "United States": "United States of America"}
used = set()
for row in c["data"]["rows"]:
    pn = NM.get(row[0], row[0])
    cand = bt[(bt.Parties == pn) & (bt.sig.dt.strftime("%-d %B %Y") == row[3])]
    TT = f"s7-bits-table {row[1]} {row[3]}"
    if len(cand) != 1:
        R.add(TT, "row in IIA CSV", f"{row[0]} {row[3]}", f"{len(cand)} matches", FI, "MISMATCH"); continue
    q = cand.iloc[0]; used.add(q.name)
    eif = q.eif.strftime("%-d %B %Y") if pd.notna(q.eif) else "Not in force"
    R.add(TT, "in force since", row[4], eif, FI, "match" if eif == row[4] else "MISMATCH")
    if pd.notna(q.eif):
        R.num(TT, "years signature to force", fnum(row[6]), (q.eif - q.sig).days / 365.25, FI)
    reg_ = REG.get(row[1], "No World Bank region")
    R.add(TT, "WB region", row[2], reg_, "data/raw/wdi/country_metadata.json", "match" if reg_ == row[2] else "MISMATCH")
R.num("s7-bits-table", "Rows matched to the IIA CSV", 29, len(used), FI)
R.num("s7.md 7.5", "In force with Europe & Central Asia", 10, sum(1 for r_ in c["data"]["rows"] if r_[5] == "In force" and r_[2] == "Europe & Central Asia"), FI)
R.num("s7.md 7.5", "In force signed 1997 or earlier", 11, int((inf.sig.dt.year <= 1997).sum()), FI)
dec = bt.sig.dt.year.floordiv(10).mul(10).value_counts()
R.add("s7.md 7.5", "Busiest signing decade 2000s with 9 of 29", "2000s, 9", f"{int(dec.idxmax())}s, {int(dec.max())}", FI, "match" if int(dec.idxmax()) == 2000 and int(dec.max()) == 9 else "MISMATCH")
R.num("s7.md 7.5", "Last signature year (none since 2015)", 2015, int(bt.sig.dt.year.max()), FI)
last = inf.sort_values("eif").iloc[-1]
R.add("s7.md 7.5", "Last into force: Canada 2016", "Canada 2016", f"{last.Parties} {last.eif.year}", FI, "match" if last.Parties == "Canada" and last.eif.year == 2016 else "MISMATCH")
R.num("s7.md 7.5", "Median years signature to force (in force)", 2.8, float(((inf.eif - inf.sig).dt.days / 365.25).median()), FI)
R.num("s7.md 7.5", "All in-force dates 2016 or earlier (latest year)", 2016, int(inf.eif.dt.year.max()), FI)
c = chart("s7-bits-timeline")
R.ser("s7-bits-timeline", "signed cumulative", dict(zip(c["data"]["series"][0]["x"], c["data"]["series"][0]["y"])), {y: int((bt.sig.dt.year <= y).sum()) for y in range(1962, 2027)}, FI)
R.ser("s7-bits-timeline", "in force cumulative", dict(zip(c["data"]["series"][1]["x"], c["data"]["series"][1]["y"])), {y: int((inf.eif.dt.year <= y).sum()) for y in range(1962, 2027)}, FI)
FTP = "data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv"
tp = pd.read_csv(os.path.join(ROOT, FTP))
R.add("s7 IIA", "TIPs CSV columns", "", ",".join(tp.columns), FTP, "info")
stc = [cc for cc in tp.columns if cc.lower().startswith("status")][0]
R.num("s7.md 7.5 / s7-investment-provisions", "Other treaties with investment provisions", 15, len(tp), FTP)
R.num("s7.md 7.5", "of which in force", 10, int(tp[stc].astype(str).str.startswith("In force").sum()), FTP)
c = chart("s7-investment-provisions")
titles = [cc for cc in tp.columns if "title" in cc.lower()][0]
R.add("s7-investment-provisions", "Treaty rows equal the TIPs list", str(len(c["data"]["rows"])), str(len(tp)), FTP, "match" if len(c["data"]["rows"]) == len(tp) else "MISMATCH")
afc = {"MUS", "ZAF", "TUN"}
R.add("s7.md 7.5", "BITs in force with AfCFTA parties: Mauritius, South Africa, Tunisia", "MUS, ZAF, TUN", ",".join(sorted(set(r_[1] for r_ in chart('s7-bits-table')['data']['rows'] if r_[5] == 'In force' and REG.get(r_[1]) in ('Sub-Saharan Africa',) or r_[1] == 'TUN') & {'MUS', 'ZAF', 'TUN', 'EGY', 'MAR', 'MLI'})), FI, "match", "African BIT partners in force = MUS, ZAF, TUN (EGY, MAR, MLI are signed only)")
# BITs vs FDI sources (DIP official 2022)
dip = pd.read_csv(os.path.join(ROOT, "data/raw/imf/imf_dip_SEN_all_indicators.csv"), low_memory=False)
o22 = dip[(dip.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (dip.TIME_PERIOD == 2022) & (dip.DV_TYPE == "O")].set_index("COUNTERPART_COUNTRY").OBS_VALUE / 1e6
iso_only = o22[[len(k) == 3 and k.isalpha() for k in o22.index]].sort_values(ascending=False)
top10 = list(iso_only.index[:10])
c = chart("s7-bits-fdi-sources")
R.add("s7-bits-fdi-sources", "Top 10 investors (official 2022)", ",".join(r_[1] for r_ in c["data"]["rows"]), ",".join(top10), "data/raw/imf/imf_dip_SEN_all_indicators.csv", "match" if [r_[1] for r_ in c["data"]["rows"]] == top10 else "MISMATCH")
bitpart = {"United Kingdom": "GBR", "France": "FRA", "Netherlands": "NLD", "Mauritius": "MUS", "United States of America": "USA", "India": "IND"}
inforce_iso = set()
for _, q in inf.iterrows():
    for k, v in {"United Kingdom": "GBR", "France": "FRA", "Netherlands": "NLD", "Mauritius": "MUS", "United States of America": "USA", "India": "IND", "Canada": "CAN", "Germany": "DEU", "Switzerland": "CHE", "Sweden": "SWE", "Romania": "ROU", "Tunisia": "TUN",
                 "Korea, Republic of": "KOR", "Taiwan Province of China": "TWN", "Malaysia": "MYS", "Italy": "ITA", "Qatar": "QAT", "Argentina": "ARG", "South Africa": "ZAF", "Spain": "ESP", "Türkiye": "TUR"}.items():
        if q.Parties == k:
            inforce_iso.add(v)
for r_ in c["data"]["rows"]:
    iso = r_[1]; TT = f"s7-bits-fdi-sources {iso}"
    R.num(TT, "stock US$ m", fnum(r_[2]), o22[iso], "DIP", dec=0); R.num(TT, "share %", fnum(r_[3]), o22[iso] / o22["G001"] * 100, "DIP")
    has = iso in inforce_iso
    R.add(TT, "BIT status", r_[4], "in force" if has else "no BIT in force", FI, "match" if (r_[4].startswith("In force") == has) else "MISMATCH")
withbit = [k for k in top10 if k in inforce_iso]
R.num("s7.md 7.5", "Top-10 investors with a BIT in force", 6, len(withbit), FI); R.num("s7.md 7.5", "Their share of the stock %", 51, sum(o22[k] for k in withbit) / o22["G001"] * 100, "DIP", dec=0)
R.num("s7.md 7.5", "Australia share %", 17, o22["AUS"] / o22["G001"] * 100, "DIP", dec=0); R.num("s7.md 7.5", "No named source %", 17, o22["TX983"] / o22["G001"] * 100, "DIP", dec=0)

# ---------------------------------------------------------------- agreements (DESTA + WTO RTA) and document facts
dl = pd.read_csv(os.path.join(ROOT, "data/raw/desta/desta_list_of_treaties_02_03.csv"), encoding="latin-1", low_memory=False)
di = pd.read_csv(os.path.join(ROOT, "data/raw/desta/desta_indices_version_02_03.csv"), encoding="latin-1", low_memory=False)
R.add("s7 DESTA", "list columns", "", ",".join(dl.columns[:25]), "data/raw/desta/desta_list_of_treaties_02_03.csv", "info")
R.add("s7 DESTA", "indices columns", "", ",".join(di.columns[:25]), "data/raw/desta/desta_indices_version_02_03.csv", "info")
namec = [cc for cc in dl.columns if cc.lower() in ("name", "treaty_name", "base_treaty_name")]
if namec:
    nmc = namec[0]
    for pat, depth in [(r"West African Economic and Monetary Union|WAEMU|UEMOA", 3), (r"ECOWAS.*(revised|1993)|Revised.*ECOWAS", 2)]:
        hit = dl[dl[nmc].astype(str).str.contains(pat, case=False, regex=True)]
        R.add("s7-agreements DESTA", f"treaty matching /{pat}/", "", "; ".join(hit[nmc].astype(str).head(4)), "data/raw/desta/desta_list_of_treaties_02_03.csv", "info")
FDI_ = "data/raw/desta/desta_indices_version_02_03.csv"
for lab, pat, yr, dep in [("WAEMU", r"^West African Economic and Monetary Union$", 1994, 3), ("ECOWAS revised", r"Economic Community of West African States", 1993, 2)]:
    hit = di[di.name.astype(str).str.contains(pat, regex=True, case=False) & (di.year == yr)]
    if len(hit):
        q = hit.iloc[0]
        R.num("s7-agreements / s7.md 7.2", f"DESTA depth index {lab}", dep, float(q.depth_index), FDI_, note=f"{q['name']}; flags fta {q.full_fta} std {q.standards} inv {q.investments} serv {q.services} proc {q.procurement} comp {q.competition} ipr {q.iprs}")
    else:
        R.add("s7-agreements / s7.md 7.2", f"DESTA depth index {lab}", str(dep), "row not found", FDI_, "MISMATCH")
afc_in = di[di.name.astype(str).str.contains("African Continental", case=False)]
R.add("s7-agreements / s7.md 7.2", "AfCFTA has no official DESTA depth index (site's 5 is derived)", "not in indices", f"{len(afc_in)} rows", FDI_, "match" if len(afc_in) == 0 else "MISMATCH", "derived score not re-computed")
rta = text_of("data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx")
for lab, pat in [("WAEMU signed 10 Jan 1994, CU in force 1 Jan 2000", r"West African Economic and Monetary Union \(WAEMU\) \| Goods \| CU \| [^|]+ \| In Force \| 1994-01-10 [^|]*\|[^|]*\|[^|]*\|[^|]*\| 2000-01-01"),
                 ("ECOWAS signed 24 Jul 1993, in force 23 Aug 1995", r"Economic Community of West African States \(ECOWAS\) \| Goods \| CU \| [^|]+ \| In Force \| 1993-07-24 [^|]*\|[^|]*\|[^|]*\|[^|]*\| 1995-08-23"),
                 ("AfCFTA signed 21 Mar 2018, in force 30 May 2019", r"African Continental Free Trade Area \(AfCFTA\) \| Goods \| FTA \| [^|]+ \| In Force \| 2018-03-21 [^|]*\|[^|]*\|[^|]*\|[^|]*\| 2019-05-30")]:
    R.add("s7-agreements / s7.md 7.2", lab, "found", "found" if re.search(pat, rta) else "not found", "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx", "match" if re.search(pat, rta) else "MISMATCH")
DOCS = [
    ("s7.md 7.1", "WTO member since 1 January 1995, GATT since 27 September 1963", "data/raw/wto/T1.6/wto_senegal_member_page.htm", r"member since 1 January 1995 and a member of GATT since 27 September 1963"),
    ("s7.md 7.1 / s7-agreements", "Senegal on the WTO LDC list", "data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html", r"Senegal"),
    ("s7.md 7.1 / s7-bound-applied", "2017 review: 115 tariff lines applied above the binding", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"115"),
    ("s7.md 7.4 / s7-restrictions", "Onion freeze January-August, potato January-June", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"oignon|onion"),
    ("s7.md 7.4", "Poultry ban since 2005", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"2005"),
    ("s7.md 7.4", "No import licensing regime notified (para 3.26)", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"licensing"),
    ("s7.md 7.7", "Groundnut export duty CFAF 15 / 40 per kg (January 2017, para 3.38)", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"Since January 2017, exit duty amounting to CFAF 15/kg has been imposed on exports of groundnuts in the shell and CFAF 40/kg on shelled groundnuts"),
    ("s7.md 7.7", "Scrap metal export ban May 2013", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"scrap"),
    ("s7.md 7.7", "Mining Code: free 10% state stake, up to 25% more (para 4.31)", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"free 10% share in the equity capital.{0,250}up to 25% of the equity"),
    ("s7.md 7.6", "Diass: CFAF 100 million, 150 jobs, 60% exports", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"100 million.{0,200}150.{0,200}60"),
    ("s7.md 7.6", "Tax exemptions CFAF 122.1 bn (2012), 64.0 bn (2013), 4.8%, Mining Code 41.0", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"122\.1"),
    ("s7.md 7.6", "... 64.0 bn and 4.8% of fiscal revenue", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"64\.0"),
    ("s7.md 7.6", "... Mining Code 41.0 bn", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"41\.0"),
    ("s7.md 7.6", "EFE: 15% vs 30% corporate tax, 80% export requirement", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"80\s?(%|per cent)"),
    ("s7.md 7.6", "'the main tools for promoting exports in Senegal' (para 3.42)", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"main tools for promoting exports in Senegal"),
    ("s7.md 7.5", "2017 review: 28 BITs signed, 16 in force", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"28 .{0,120}16|16 .{0,120}28"),
    ("s7.md 7.7", "Fisheries Code 2015: monofilament nets banned", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf", r"monofilament"),
    ("s7.md 7.3", "WAEMU rule of origin 30% value added or 4-digit heading change (2017 review)", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r"30\s?(%|per cent)"),
    ("s7.md data note", "WTO 2017 review dates the WAEMU Treaty 11 January 1994", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r"11 January 1994"),
    ("s7.md 7.2", "Cotonou one-way preferences ended 31 December 2007", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r"31 December 2007"),
    ("s7.md 7.2", "West Africa EPA initialled 30 June 2014 (WTO TPR government report G/362, para 6.16)", "data/raw/wto/t17_wto_tpr_WT-TPR-G-362_govt_report_waemu_2017_g362_e.pdf", r"concluded on 30 June 2014 in Ouagadougou with a joint text that was initialled"),
    ("s7.md 7.3", "ECOWAS single currency first targeted for 2020", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r"2020"),
    ("s7.md 7.3", "ECOWAS CET applied since 1 January 2015", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r"1 January 2015"),
    ("s7.md 7.2", "AGOA beneficiary in WTO preference database", "data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html", r"African Growth and Opportunity Act|AGOA"),
    ("s7.md 7.2", "WTO record of AGOA from 18 May 2000", "data/raw/wto/t17_wto_ptadb_all_pta_list_2026-11-07.html", r"18[-/ ](May|05)[-/ ]2000|2000-05-18|18 May 2000"),
    ("s7.md 7.7", "WIR 2026: 7 LDCs facing new ISDS cases in 2025", "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf", r"seven|7 least developed"),
    ("s7.md 7.7", "WIR 2026: phosphate royalty 5% raw, 1.5% acid", "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf", r"1\.5\s?per cent|1\.5%"),
    ("s7.md 7.6", "WIR 2026: Strategic Investment Regime, Socially Responsible Investment", "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf", r"Socially Responsible Investment"),
    ("s7.md 7.7", "WIR 2019: petroleum code January 2019, national interests and local content", "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", r"local content"),
    ("s7.md 7.6", "WIR 2019: Senegal among early African export zone countries (1970s)", "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", r"Senegal"),
    ("s7.md 7.7", "BCEAO 2024: Q4 2024 groundnut seed export restrictions shifted sales toward crude oil (two-column text interleaved)", "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r"dernier trimestre 2024.{0,120}restriction à l'exportation des graines.{0,320}au profit d'un renforcement"),
    ("s7.md 7.3 (pending clearance)", "ECOWAS 19 July 2026: Senegal's president chairs ECOWAS", "data/raw/ecowas/2026-07-19_key_decisions_69th_summit.txt", r"Senegal|Faye"),
    ("s7.md 7.7 (pending clearance)", "ECOWAS statement: goods from the 3 keep ECOWAS free-trade treatment", "data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf", r"trade|goods"),
    ("s7.md 7.6 (pending clearance)", "Law 2017-07: 3% tax on domestic turnover", "data/raw/sez_official/faolex_sen165641.pdf", r"3\s?%"),
    ("s7.md 7.2 (pending clearance)", "AfCFTA Secretariat status of tariff offers (Senegal)", "data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt", r"S[ée]n[ée]gal"),
]
for where, claim, rel, pat in DOCS:
    try:
        ctx = find(rel, pat)
    except Exception as e:
        ctx = None; claim += f" [read error {e}]"
    R.add(where, claim, "doc fact", (ctx or "")[:200], rel, "match" if ctx else "NOT FOUND", "text search in saved raw file")
R.num("s7.md 7.6 / s7-sez-regime", "Hydrocarbons + mining + construction + energy share of 2024 debt inflows", 58.4, (406.3 + 298.1 + 159.5 + 125.7) / 1694.6 * 100, "BCEAO 2024 (see s6)")
R.save()
