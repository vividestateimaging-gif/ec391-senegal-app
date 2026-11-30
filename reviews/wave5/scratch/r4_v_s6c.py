"""T5.1 r4 verifier, section 6 part C: BCEAO annex (2023/2024 positions, flows), WAEMU stock by sector,
REO net FDI, DIP mirror statuses, greenfield/M&A yearly series and SSA row, outward destinations data."""
import sys, json, math, re, os, hashlib, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s6c")
A = log.add
eco, ssa = L.economies(), L.ssa()
names = L.meta()["name"].to_dict()

def pdftext(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return " ".join(open(cp, encoding="utf-8").read().split())

def num(s):
    return float(s.replace(" ", "").replace(",", "."))

# ---------- BCEAO 2024 annex ----------
FB = "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"
t = pdftext(FB)
p64 = t[t.find("[[page 64]]"):t.find("[[page 65]]")]
NUM = r"(-?\d{1,3}(?: \d{3})*,\d)"
def row8(code):
    m = re.search(re.escape(code) + r"[^0-9]*?" + r"\s".join([NUM] * 8), p64)
    return [num(x) for x in m.groups()]
di = row8("310000_4_N_A . - - Investissement direct")
eq = row8("311000_4_N_A . - - - - Titres de participation et parts de fonds de placement")
de = row8("312000_4_N_A . - - - - Instruments de dette")
# columns: asset start, other, end, flow, liab start, other, end, flow
A("s6-debt-share-stock data", "SEN 2023 debt share % (BCEAO p.64, liab start)", 71.6474, de[4] / (eq[4] + de[4]) * 100, FB + " p.64", tol=0.00005)
A("s6-debt-share-stock data", "SEN 2024 debt share % (BCEAO p.64, liab end)", 73.731, de[6] / (eq[6] + de[6]) * 100, FB + " p.64", tol=0.0005)
A("home/s6/s6-debt-share-stock", "SEN 2024 debt share % (shown 73.7)", 73.7, de[6] / (eq[6] + de[6]) * 100, FB + " p.64")
gap = max(di[4] - eq[4] - de[4], di[6] - eq[6] - de[6]) / 1e3
A("s6/s6-debt-share-stock note", "position total minus (equity+debt), bn FCFA, max", 207.3, gap, FB + " p.64",
  note=f"end-2023 {(di[4]-eq[4]-de[4])/1e3:.1f}, end-2024 {(di[6]-eq[6]-de[6])/1e3:.1f}")
A("s6-flows-by-sector note", "gross FDI inflows 2024 bn FCFA", 2012.3, di[7] / 1e3, FB + " p.64")
A("s6/s6-flows-by-sector", "debt inflows 2024 bn FCFA", 1694.6, de[7] / 1e3, FB + " p.64")
A("s6/s6-flows-by-sector", "debt share of gross inflows 2024 %", 84.2, de[7] / di[7] * 100, FB + " p.64")
p57 = t[t.find("[[page 56]]"):t.find("[[page 58]]")]
m = re.search(r"310000_4_N_AL_AL_E \. - - Investissement direct\s" + r"\s".join([NUM] * 6), p57)
f = [num(x) for x in m.groups()]
A("s6/s6-flows-by-sector", "net FDI 2024 bn FCFA (balance, sign flipped)", 1963.1, -f[5] / 1e3, FB + " p.56-57")
fx, ffx = L.wdi_wide("PA.NUS.FCRF")
A("s6-inflows-by-instrument note", "BCEAO 2023 DI liabilities at WDI 2023 rate, USD m", 4790.0, f[1] / fx.loc["SEN", 2023], FB + " p.56-57 + " + ffx,
  note=f"rate 2023 {fx.loc['SEN', 2023]:.4f}")
c = L.chart("s6-inflows-by-instrument")
ser = {s["name"]: dict(zip(s["x"], s["y"])) for s in c["data"]["series"]}
eq_new = row8("311100_4_N_A . - - - - - - Titres de participation autres que le réinvestissement")
A("s6-inflows-by-instrument data", "2024 new equity USD m", ser["New equity"][2024], eq_new[7] / fx.loc["SEN", 2024], FB + " p.64 + " + ffx, tol=0.0005)
A("s6-inflows-by-instrument data", "2024 reinvested earnings USD m", ser["Reinvested earnings"][2024], (eq[7] - eq_new[7]) / fx.loc["SEN", 2024], FB + " p.64 + " + ffx, tol=0.0005)
A("s6-inflows-by-instrument data", "2024 intercompany debt USD m", ser["Intercompany debt"][2024], de[7] / fx.loc["SEN", 2024], FB + " p.64 + " + ffx, tol=0.0005)
A("s6-inflows-by-instrument", "debt share 2024 % from annex", 84.2, de[7] / (eq[7] + de[7]) * 100, FB)

# ---------- WAEMU stock by sector ----------
W = {2021: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf", 2022: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2022.pdf",
     2023: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2023.pdf", 2024: "data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2024.pdf"}
keys = {"Extractive industries": r"industries extractives \((\d+,\d)%\)", "Financial intermediation, insurance and pensions": r"assurances et retraite \((\d+,\d)%\)",
        "Manufacturing": r"manuf ?acturières \((\d+,\d)%\)", "Trade (commerce)": r"commerce \((\d+,\d)%\)", "Transport": r"transport \((\d+,\d)%\)",
        "Communication": r"communication \((\d+,\d)%\)", "Construction": r"construction \((\d+,\d)%\)"}
got = {}
for y, p in W.items():
    tt = pdftext(p)
    i = tt.find("L’encours des"); seg = tt[i:i + 900]
    d = {}
    for k, rx in keys.items():
        mm = re.search(rx, seg)
        d[k] = num(mm.group(1)) if mm else None
    dm = re.search(r"et de (\d+,\d)% d'instruments de dette", seg)
    d["debt"] = num(dm.group(1)) if dm else None
    got[y] = d
c = L.chart("s6-waemu-stock-by-sector")
for s in c["data"]["series"]:
    for x, yv in zip(s["x"], s["y"]):
        if s["name"].startswith("Other"):
            named = [v for k, v in got[x].items() if k != "debt" and v is not None]
            ref = 100 - sum(named)
        else:
            ref = got[x][s["name"]]
        if yv is None and ref is None:
            A("s6-waemu-stock-by-sector data", f"{s['name'][:24]} {x}", "not named", "not named", W[x])
        else:
            A("s6-waemu-stock-by-sector data", f"{s['name'][:24]} {x}", yv, ref, W[x], tol=0.05)
A("s6-waemu-stock-by-sector note", "2024 edition repeats every end-2023 share", "True", str(got[2024] == got[2023]), W[2024], note=str(got[2024]))
A("home?/s6/s6-waemu-stock-by-sector", "WAEMU debt share of stock end-2021 %", 38.1, got[2021]["debt"], W[2021])
A("s6/s6-waemu-stock-by-sector", "WAEMU debt share of stock end-2023 %", 49.9, got[2023]["debt"], W[2023])
for y, v in [(2021, 50.2), (2022, 48.1)]:
    mm = re.search(r"Le Sénégal \((\d+,\d)%\)[^.]*flux bruts d'IDE", pdftext(W[y]))
    A("s6/s6-waemu-stock-by-sector", f"SEN share of WAEMU gross FDI inflows {y} %", v, num(mm.group(1)) if mm else None, W[y])

# ---------- IMF REO ----------
FR = "data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json"
A("s6/s6-inflows-usd", "IMF REO net FDI 2025 % GDP", 3.3, json.load(open(FR))["values"]["BFD_GDP"]["SEN"]["2025"], FR)

# ---------- IMF DIP: text values, zero points, mirror statuses ----------
FD = "data/raw/imf/imf_dip_SEN_all_indicators.csv"
D = pd.read_csv(FD, low_memory=False); D["OBS_VALUE"] = D.OBS_VALUE / 1e6
def dip(dv, ind, year):
    d = D[(D.DV_TYPE == dv) & (D.INDICATOR == ind) & (D.TIME_PERIOD == year)]
    return d.set_index("COUNTERPART_COUNTRY")[["OBS_VALUE", "STATUS"]]
IN = "INWD_D_NETLA_FALL_ALL"
o19, o22 = dip("O", IN, 2019), dip("O", IN, 2022)
A("s6/s6-stock-source-trend", "GBR 2019 USD m", 769, o19.loc["GBR", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "AUS 2019 USD m", 60, o19.loc["AUS", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "GBR 2022 USD m", 2405, o22.loc["GBR", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "AUS 2022 USD m", 2075, o22.loc["AUS", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "FRA 2022 USD m", 1818, o22.loc["FRA", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "NLD 2022 USD m", 1171, o22.loc["NLD", "OBS_VALUE"], FD)
A("s6/s6-stock-source-trend", "MUS 2022 USD m", 541, o22.loc["MUS", "OBS_VALUE"], FD)
for iso in ("NLD", "MUS"):
    v = o19.loc[iso, "OBS_VALUE"] if iso in o19.index else float("nan")
    A("s6/s6-stock-source-trend", f"{iso} not listed separately in 2019", "True", str(iso not in o19.index or (isinstance(v, float) and math.isnan(v))), FD)
for iso, y in [("AUS", 2011), ("AUS", 2012), ("NLD", 2012)]:
    oy = dip("O", IN, y)
    A("s6/s6-stock-source-trend note", f"{iso} {y} reported as zero", 0.0, oy.loc[iso, "OBS_VALUE"] if iso in oy.index else float("nan"), FD, tol=0)
def status_years(iso):
    out = {}
    for y in range(2009, 2025):
        d = dip("SCC", IN, y)
        if iso not in d.index:
            out[y] = "missing"; continue
        r = d.loc[iso]
        out[y] = "C" if str(r.STATUS) == "C" else ("zero" if r.OBS_VALUE == 0 else ("value" if not math.isnan(r.OBS_VALUE) else "nan"))
    return out
def runs(dct, code):
    ys = [y for y, v in dct.items() if v == code]
    if not ys: return ""
    out, a = [], ys[0]; prev = a
    for y in ys[1:] + [None]:
        if y is None or y != prev + 1:
            out.append(str(a) if a == prev else f"{a}-{prev}")
            a = y
        prev = y if y is not None else prev
    return ",".join(out)
for iso, shownC, shownZ, shownV in [("GBR", "2009-2014,2016,2018-2024", "2015", "2017"), ("AUS", "2009,2012-2023", "2010-2011", "2024")]:
    st = status_years(iso)
    A("s6 takeaways data-quality", f"{iso} partner figure confidential years", shownC, runs(st, "C"), FD, note=str(st))
    A("s6 takeaways data-quality", f"{iso} partner figure zero years", shownZ, runs(st, "zero"), FD)
    A("s6 takeaways data-quality", f"{iso} partner figure published years", shownV, runs(st, "value"), FD)
# outward destinations data
OUT = "OTWD_D_NETAL_FALL_ALL"
oo22, od24 = dip("O", OUT, 2022), dip("SCC", OUT, 2024)
c = L.chart("s6-outward-destinations")
lab = {"Burkina Faso": "BFA", "Seychelles": "SYC", "Cabo Verde": "CPV", "Côte d'Ivoire": "CIV", "Mali": "MLI", "Guinea": "GIN", "Ghana": "GHA",
       "Mauritania": "MRT", "France": "FRA", "Niger": "NER", "Portugal": "PRT", "Zambia": "ZMB", "Mauritius": "MUS"}
for s in c["data"]["series"]:
    src = oo22 if "own report" in s["name"] else od24
    for x, yv in zip(s["x"], s["y"]):
        if x.startswith("Not specified"):
            iso_rows = src[src.index.map(lambda c_: c_ in eco | {"TWN"})]
            ref = src.loc["G001", "OBS_VALUE"] - iso_rows.OBS_VALUE.fillna(0).sum()
            if yv is None:
                A("s6-outward-destinations data", f"{s['name'][:12]} not specified", "None", f"{ref:.4f}", FD, status="match" if abs(ref) < 0.05 else "mismatch")
            else:
                A("s6-outward-destinations data", f"{s['name'][:12]} not specified", yv, ref, FD, tol=0.0005)
            continue
        iso = lab[x]
        v = src.loc[iso, "OBS_VALUE"] if iso in src.index else float("nan")
        if yv is None:
            A("s6-outward-destinations data", f"{s['name'][:12]} {iso}", "None", "None" if (isinstance(v, float) and math.isnan(v)) or v == 0 else f"{v}", FD)
        else:
            A("s6-outward-destinations data", f"{s['name'][:12]} {iso}", yv, v, FD, tol=0.0005)
dv = od24[od24.index.map(lambda c_: c_ in eco)].OBS_VALUE.dropna().sort_values(ascending=False)
top8 = list(dv.head(8).index)
ov = oo22[oo22.index.map(lambda c_: c_ in eco)].OBS_VALUE
missing = [i for i in top8 if i not in ov.dropna().index or ov.get(i, 0) == 0]
A("s6-outward-destinations note", "top-8 partner-reported destinations missing from Senegal's 2022 report", "FRA,NER,PRT,ZMB,MUS", ",".join(missing), FD, note="top8=" + ",".join(top8))
conf = sorted(od24[(od24.STATUS.astype(str) == "C") & od24.index.isin(eco | {"HKG"})].index)
shown_conf = ["ARG", "AUS", "BEL", "CHE", "CZE", "HKG", "HUN", "LTU", "ROU", "SGP", "SWE", "UGA", "USA"]
A("s6-outward-destinations note", "destinations confidential in 2024 (13 named)", ",".join(shown_conf), ",".join(conf), FD)

# ---------- WIR greenfield / M&A yearly series and SSA row ----------
U = pd.read_csv("data/raw/unctadstat/US_FdiFlowsStock.csv", encoding="latin-1", low_memory=False)
def wir(tab):
    x = pd.read_excel(f"data/raw/unctad_wir/wir26_tab{tab:02d}.xlsx", header=None)
    hdr_r = x.index[x.iloc[:, 0].astype(str).str.strip() == "Region/economy"][0]
    yrs = [int(v) if isinstance(v, (int, float)) and not math.isnan(v) else None for v in x.iloc[hdr_r, 1:]]
    body = x.iloc[hdr_r + 1:].copy()
    body.columns = ["name"] + yrs
    body["name"] = body["name"].astype(str).str.strip()
    return body.set_index("name")
import unicodedata
def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x_["PartnerCode"]: x_.get("PartnerCodeIsoAlpha3") for x_ in ref}; m2i[412] = "XKX"
lab2iso = {}
for _, r in U[["Economy", "Economy Label"]].drop_duplicates().iterrows():
    iso = m2i.get(r["Economy"])
    if iso in eco:
        lab2iso[r["Economy Label"].strip()] = iso
lab_norm = {norm(k): v for k, v in lab2iso.items()}
for iso, nm in names.items():
    if iso in eco:
        lab_norm.setdefault(norm(nm), iso)
lab_norm.update({norm("Côte d'Ivoire"): "CIV", norm("Côte d’Ivoire"): "CIV", norm("Congo, Democratic Republic of"): "COD", norm("Cabo Verde"): "CPV",
                 norm("Sao Tome and Principe"): "STP", norm("United Republic of Tanzania"): "TZA", norm("Gambia"): "GMB", norm("Eswatini"): "SWZ"})
def to_iso(n):
    return lab2iso.get(n) or lab_norm.get(norm(n))
gf, gn, mv, mn = wir(14), wir(17), wir(5), wir(7)
for tb in (gf, gn, mv, mn):
    tb["iso3"] = [to_iso(n) for n in tb.index]
def rowv(tb, iso):
    return tb[tb.iso3 == iso].drop(columns="iso3").iloc[0]
FW = "data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx"
c = L.chart("s6-greenfield-ma")
sg, sm, smn = rowv(gf, "SEN"), rowv(mv, "SEN"), rowv(mn, "SEN")
for s in c["data"]["series"]:
    srcrow = sg if s["name"].startswith("Announced") else sm
    mx = 0; bad = []
    for x, yv in zip(s["x"], s["y"]):
        v = pd.to_numeric(srcrow.get(x), errors="coerce")
        v = 0.0 if (v is None or (isinstance(v, float) and math.isnan(v))) else float(v)
        if abs(yv - v) > 0.0005:
            bad.append((x, yv, v))
        mx = max(mx, abs(yv - v))
    A("s6-greenfield-ma data", f"{s['name'][:30]} 2003-2025 max abs diff", 0, mx, FW, tol=0.0005, note=str(bad[:5]))
msv = pd.to_numeric(sm[list(range(2003, 2026))], errors="coerce")
mnv = pd.to_numeric(smn[list(range(2003, 2026))], errors="coerce")
A("s6-greenfield-ma note", "net M&A negative years", "2010,2016", ",".join(str(y) for y in msv.index if msv[y] < 0), FW)
novalue = [y for y in range(2003, 2026) if (math.isnan(msv[y]) or msv[y] == 0) and not math.isnan(mnv[y]) and mnv[y] != 0]
A("s6-greenfield-ma note", "years with net deals but no value", "2003,2005,2008,2014,2018,2019,2022,2025", ",".join(map(str, novalue)), FW,
  note=str({y: (None if math.isnan(msv[y]) else msv[y], mnv[y]) for y in novalue}))
rng = list(range(2016, 2026))
ssa_rows = {tname: tb[tb.iso3.isin(ssa)] for tname, tb in [("gf", gf), ("gn", gn), ("mv", mv), ("mn", mn)]}
nssa = len(set(ssa_rows["gf"].iso3) | set(ssa_rows["gn"].iso3))
sums = {k: pd.to_numeric(v[rng].stack(), errors="coerce").sum() for k, v in ssa_rows.items()}
prow = [r for r in L.chart("s6-greenfield-ma-peers")["data"]["rows"] if r[0].startswith("Sub-Saharan")][0]
A("s6-greenfield-ma-peers SSA row", "economies in SSA sum", 48, nssa, FW, tol=0)
A("s6-greenfield-ma-peers SSA row", "projects", prow[1], f"{sums['gn']:,.0f}", FW)
A("s6-greenfield-ma-peers SSA row", "value $m", prow[2], f"{sums['gf']:,.0f}", FW)
A("s6-greenfield-ma-peers SSA row", "net M&A deals", prow[4], f"{sums['mn']:,.0f}", FW)
A("s6-greenfield-ma-peers SSA row", "net M&A value $m", prow[5], f"{sums['mv']:,.0f}", FW)
A("s6-greenfield-ma-peers SSA row", "projects per deal", prow[6], sums["gn"] / sums["mn"], FW)
for r in L.chart("s6-greenfield-ma-peers")["data"]["rows"][:4]:
    A("s6-greenfield-ma-peers", f"{r[0]} projects per net deal", r[6], float(r[1].replace(",", "")) / float(r[4].replace(",", "")), "row arithmetic")
log.save()
