"""r5 s6 (part 2): IMF BOP / IIP / DIP (data/raw/imf), BCEAO PDFs (data/raw/bceao), WDI exchange rate.
Independent code, read-only on project files. Run: .venv/bin/python -I reviews/wave6/scratch/r5_s6_imf.py"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
from r5_quote import text_of as _text_of  # noqa: E402


def text_of(p):
    return _text_of(p).replace(" ", " ").replace(" ", " ")


L = Log("s6_imf")
SSA = ssa()
IMF = os.path.join(RAW, "imf")
bop = pd.read_csv(os.path.join(IMF, "imf_bop_di_flows.csv"))
iip = pd.read_csv(os.path.join(IMF, "imf_iip_di_positions.csv"))
dip = pd.read_csv(os.path.join(IMF, "imf_dip_SEN_all_indicators.csv"))
B = {(r.COUNTRY, r.BOP_ACCOUNTING_ENTRY, r.INDICATOR, r.TIME_PERIOD): r.OBS_VALUE / 1e6 for r in bop.itertuples()}
I = {(r.COUNTRY, r.BOP_ACCOUNTING_ENTRY, r.INDICATOR, r.TIME_PERIOD): r.OBS_VALUE / 1e6 for r in iip.itertuples()}
D = {(r.DV_TYPE, r.INDICATOR, r.COUNTERPART_COUNTRY, r.TIME_PERIOD): (None if r.STATUS == "C" else r.OBS_VALUE / 1e6) for r in dip.itertuples()}
DC = {(r.DV_TYPE, r.INDICATOR, r.COUNTERPART_COUNTRY, r.TIME_PERIOD) for r in dip.itertuples() if r.STATUS == "C"}
fx = {r.year: r.value for r in wdi("PA.NUS.FCRF").itertuples() if r.iso3 == "SEN"}


def num(s):
    return float(s.replace(" ", "").replace(" ", "").replace(",", "."))


# ---------------- BCEAO 2024 Senegal report: annex flows (PDF p.56-57) and positions (p.64), million CFA francs
BC = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
T = text_of(BC)
N = r"(-?\d{1,3}(?: \d{3})*,\d)"
m = re.search(r"Investissement direct " + " ".join([N] * 6), T)
di23_cr, di23_db, di23_net, di24_cr, di24_db, di24_net = [num(x) for x in m.groups()]
m = re.search(r"Instruments de dette " + " ".join([N] * 6), T)
debt24 = num(m.group(5))
pos = re.search(r"310000_4_N_A \. - - Investissement direct " + " ".join([N] * 8), T)
eqp = re.search(r"311000_4_N_A \. - - - - Titres de participation et parts de fonds de placement " + " ".join([N] * 8), T)
eqn = re.search(r"311100_4_N_A \. - - - - - - Titres de participation autres que le r.investissement " + " ".join([N] * 8), T)
dbp = re.search(r"312000_4_N_A \. - - - - Instruments de dette " + " ".join([N] * 8), T)
P = {k: [num(x) for x in v.groups()] for k, v in {"di": pos, "eq": eqp, "eqn": eqn, "db": dbp}.items()}
# columns: AVOIR start, other, end, flow | ENG start (end-2023), other, end (end-2024), flow (2024)
eq_flow24, eqn_flow24, debt_flow24 = P["eq"][7], P["eqn"][7], P["db"][7]
L.add("BCEAO 2024 annex parse / DI liabilities 2023 and 2024, net 2024, debt 2024 (million CFA)", "2,905,467.1; 2,012,260.8; -1,963,116.8; 1,694,593.4",
      f"{di23_db}, {di24_db}, {di24_net}, {debt24} (position-table flows: equity {eq_flow24}, new equity {eqn_flow24}, debt {debt_flow24})", "bceao/bceao_bdp_peg_senegal_2024.pdf p.56-57, p.64",
      di23_db == 2905467.1 and di24_db == 2012260.8 and di24_net == -1963116.8 and debt24 == 1694593.4 == debt_flow24 and close(eq_flow24 + debt_flow24, di24_db, tol_abs=0.2))

# ---------------- s6-inflows-by-instrument
c = chart("s6-inflows-by-instrument")
ref = {"New equity": {}, "Reinvested earnings": {}, "Intercompany debt": {}}
for y in range(2003, 2024):
    ref["New equity"][y] = B[("SEN", "L_NIL_T", "D_F5A", y)]
    ref["Reinvested earnings"][y] = B[("SEN", "L_NIL_T", "D_F5B", y)]
    ref["Intercompany debt"][y] = B[("SEN", "L_NIL_T", "D_FL", y)]
r24 = fx[2024]
ref["New equity"][2024] = eqn_flow24 / r24
ref["Reinvested earnings"][2024] = (eq_flow24 - eqn_flow24) / r24
ref["Intercompany debt"][2024] = debt24 / r24
for s in c["data"]["series"]:
    compare_series(L, "s6-inflows-by-instrument", s, ref[s["name"]], 2, raw="imf/imf_bop_di_flows.csv (L_NIL_T D_F5A, D_F5B, D_FL) 2003-2023; BCEAO 2024 annex / WDI PA.NUS.FCRF 2024")
tot = {y: sum(ref[k][y] for k in ref) for y in range(2003, 2025)}
dsh = {y: 100 * ref["Intercompany debt"][y] / tot[y] for y in tot}
s0314 = 100 * sum(ref["Intercompany debt"][y] for y in range(2003, 2015)) / sum(tot[y] for y in range(2003, 2015))
d1923 = sum(ref["Intercompany debt"][y] for y in range(2019, 2024)); e1923 = sum(ref["New equity"][y] for y in range(2019, 2024))
L.add("s6-inflows-by-instrument takeaway / debt 3.8% of inflows 2003-2014; >50% every year since 2019; peak 88.2% (2023); 84.2% (2024); 2019-2023 debt 11.1bn vs new equity 1.6bn",
      "3.8, >50 since 2019, 88.2 (2023), 84.2, 11.1, 1.6", f"{s0314:.2f}, min 2019-2024 {min(dsh[y] for y in range(2019, 2025)):.1f}, max {max(dsh.values()):.2f} in {max(dsh, key=dsh.get)}, {dsh[2024]:.2f}, {d1923/1000:.3f}, {e1923/1000:.3f}",
      "imf BOP + BCEAO", close(3.8, s0314, dec=1) and min(dsh[y] for y in range(2019, 2025)) > 50 and dsh[2018] <= 50 and close(88.2, dsh[2023], dec=1) and max(dsh, key=dsh.get) == 2023 and close(84.2, dsh[2024], dec=1)
      and close(11.1, d1923 / 1000, dec=1) and close(1.6, e1923 / 1000, dec=1))
L.add("s6-inflows-by-instrument note / WDI rate 606.35 (2024); BCEAO 2023 total converts to 4,790.0m vs IMF 4,790.0m", "606.35, 4790.0, 4790.0",
      f"{fx[2024]:.4f}, {di23_db/fx[2023]:.2f} (rate {fx[2023]:.3f}), {B[('SEN','L_NIL_T','D_F',2023)]:.2f}", "wdi PA.NUS.FCRF + BCEAO + imf BOP",
      close(606.35, fx[2024], dec=2) and close(4790.0, di23_db / fx[2023], dec=1) and close(4790.0, B[("SEN", "L_NIL_T", "D_F", 2023)], dec=1))

# ---------------- s6-flows-by-sector and s6-fdi-motives (BCEAO p.44 text + chart 22 p.45 labels)
sec_txt = {}
for k, pat in {"Hydrocarbons": r"hydrocarbures\s*\((\d+,\d)\s*milliards", "Telecommunications services": r"services\s+de\s+t.l.communications\s*\((\d+,\d)", "Mining": r"mines\s*\((\d+,\d)",
               "Industry": r"l.industrie\s*\((\d+,\d)", "Construction": r"construction\s*\((\d+,\d)\s*milliards\)\s*et", "Energy": r"l..nergie\s*\((\d+,\d)"}.items():
    mm = re.search(pat, re.sub(r"\s+", " ", T))
    sec_txt[k] = num(mm.group(1)) if mm else None
sec = dict(sec_txt)
sec["Fishing"], sec["Services"] = 94.4, 33.7  # chart 22 data labels (rendered page, r5_bceao24_p45.png)
tot_sec = sum(sec.values())
c = chart("s6-flows-by-sector")
s = c["data"]["series"][0]
okb = all(close(y, 100 * sec[x] / tot_sec, dec=2) for x, y in zip(s["x"], s["y"]))
L.add("s6-flows-by-sector / 8 bars = BCEAO sector debt inflows / total; values in note (406.3, 354.8, 298.1, 222.1, 159.5, 125.7 from p.44 text; 94.4, 33.7 from chart 22 labels)",
      "8 bars", f"text values {sec_txt}; bars equal: {okb}", "BCEAO 2024 report p.44 text + p.45 chart 22 (labels read from the rendered page)", okb and None not in sec_txt.values())
L.add("s6-flows-by-sector note+subtitle / sum 1,694.6bn = debt line; 2,794.8m US$ at WDI 2024 rate; 84.2% of gross FDI inflows (2,012.3bn); net FDI 1,963.1bn", "1694.6, 2794.8, 84.2, 2012.3, 1963.1",
      f"{tot_sec:.1f} (debt line {debt24/1000:.1f}), {tot_sec*1000/fx[2024]:.2f}, {100*debt24/di24_db:.2f}, {di24_db/1000:.1f}, {-di24_net/1000:.1f}", "BCEAO 2024 annex + WDI PA.NUS.FCRF",
      close(1694.6, tot_sec, dec=1) and close(tot_sec, debt24 / 1000, tol_abs=0.05) and close(2794.8, tot_sec * 1000 / fx[2024], dec=1) and close(84.2, 100 * debt24 / di24_db, dec=1) and close(2012.3, di24_db / 1000, dec=1) and close(1963.1, -di24_net / 1000, dec=1))
ext = 100 * (sec["Hydrocarbons"] + sec["Mining"]) / tot_sec
mkt = 100 * (sec["Telecommunications services"] + sec["Construction"] + sec["Energy"]) / tot_sec
ind = 100 * sec["Industry"] / tot_sec
na = 100 * (sec["Fishing"] + sec["Services"]) / tot_sec
c = chart("s6-fdi-motives")
shown = [r[2] for r in c["data"]["rows"]]
L.add("s6-flows-by-sector takeaway + s6-fdi-motives rows / hydrocarbons 24.0, telecoms 20.9; extractives 41.6; market-seeking 37.8; industry 13.1; fishing+services 7.6", f"24.0, 20.9, {shown}",
      f"{100*sec['Hydrocarbons']/tot_sec:.2f}, {100*sec['Telecommunications services']/tot_sec:.2f}, {ext:.2f}, {mkt:.2f}, {ind:.2f}, {na:.2f}", "BCEAO 2024",
      close(24.0, 100 * sec["Hydrocarbons"] / tot_sec, dec=1) and close(20.9, 100 * sec["Telecommunications services"] / tot_sec, dec=1) and close(float(shown[0]), ext, dec=1) and close(float(shown[1]), mkt, dec=1)
      and close(float(shown[2]), ind, dec=1) and close(float(shown[4]), na, dec=1))

# ---------------- s6-debt-share-stock
c = chart("s6-debt-share-stock")


def iip_share(iso, y):
    e, d = I.get((iso, "L_P", "D_F5", y)), I.get((iso, "L_P", "D_FL", y))
    if e is None or d is None or np.isnan(e) or np.isnan(d):
        return None
    return 100 * d / (e + d)


def dip_share(y):
    e, d = D.get(("O", "INWD_D_NETLA_F51_ALL", "G001", y)), D.get(("O", "INWD_D_NETLA_FL_ALL", "G001", y))
    return 100 * d / (e + d)


sen_ref = {y: iip_share("SEN", y) for y in range(2003, 2022)}
sen_ref[2022] = dip_share(2022)
sen_ref[2023] = 100 * P["db"][4] / (P["eq"][4] + P["db"][4])
sen_ref[2024] = 100 * P["db"][6] / (P["eq"][6] + P["db"][6])
for s in c["data"]["series"]:
    if s["iso3"] == "SEN":
        compare_series(L, "s6-debt-share-stock", s, sen_ref, 2, raw="imf IIP L_P D_FL/(D_F5+D_FL) 2003-2021; DIP official 2022; BCEAO 2024 annex positions 2023-2024")
    else:
        compare_series(L, "s6-debt-share-stock", s, {y: v for y in range(2003, 2025) if (v := iip_share(s["iso3"], y)) is not None}, 2, raw="imf/imf_iip_di_positions.csv (L_P)")
gap23 = P["di"][4] - (P["eq"][4] + P["db"][4]); gap24 = P["di"][6] - (P["eq"][6] + P["db"][6])
g25 = (I[("GHA", "L_P", "D_F5", 2025)] / I[("GHA", "L_P", "D_F5", 2024)], I[("GHA", "L_P", "D_FL", 2025)] / I[("GHA", "L_P", "D_FL", 2024)])
L.add("s6-debt-share-stock takeaway+note / 11.6 (2015) -> 73.7 (2024); CIV 43.8 (2024), GHA 20.6 (2024), MLI 42.3 (2023); 2021 DIP 55.7 vs IIP 55.7; BCEAO total exceeds equity+debt by up to 207.3bn; Ghana 2025 = 2024 x 1.41",
      "11.6, 73.7, 43.8, 20.6, 42.3, 55.7/55.7, 207.3, 1.41", f"{sen_ref[2015]:.2f}, {sen_ref[2024]:.2f}, {iip_share('CIV',2024):.2f}, {iip_share('GHA',2024):.2f}, {iip_share('MLI',2023):.2f} (MLI 2024: {iip_share('MLI',2024)}), "
      f"{dip_share(2021):.2f}/{iip_share('SEN',2021):.2f}, gaps {gap23/1000:.1f} and {gap24/1000:.1f}bn, GHA ratios {g25[0]:.4f}, {g25[1]:.4f}", "imf IIP + DIP + BCEAO",
      close(11.6, sen_ref[2015], dec=1) and close(73.7, sen_ref[2024], dec=1) and close(43.8, iip_share("CIV", 2024), dec=1) and close(20.6, iip_share("GHA", 2024), dec=1) and close(42.3, iip_share("MLI", 2023), dec=1)
      and iip_share("MLI", 2024) is None and close(55.7, dip_share(2021), dec=1) and close(55.7, iip_share("SEN", 2021), dec=1) and close(207.3, max(gap23, gap24) / 1000, dec=1) and close(1.41, g25[0], dec=2) and close(1.41, g25[1], dec=2))

# ---------------- DIP by counterpart (inward)
NAMES = {"United Kingdom": "GBR", "Australia": "AUS", "France": "FRA", "Netherlands": "NLD", "Mauritius": "MUS", "China": "CHN", "Indonesia": "IDN", "United States": "USA", "Morocco": "MAR",
         "Spain": "ESP", "Portugal": "PRT", "Nigeria": "NGA", "Algeria": "DZA", "Not specified, incl. confidential": "TX983", "Côte d'Ivoire": "CIV", "Canada": "CAN",
         "Burkina Faso": "BFA", "Seychelles": "SYC", "Cabo Verde": "CPV", "Mali": "MLI", "Guinea": "GIN", "Ghana": "GHA", "Mauritania": "MRT", "Niger": "NER", "Zambia": "ZMB"}
IN_ALL = "INWD_D_NETLA_FALL_ALL"
OUT_ALL = "OTWD_D_NETAL_FALL_ALL"


def dv(dt, ind, cp, y):
    return D.get((dt, ind, cp, y))


c = chart("s6-stock-by-source")
for s, (dt, y) in zip(c["data"]["series"], (("O", 2022), ("SCC", 2024))):
    bad = []
    for x, v in zip(s["x"], s["y"]):
        r = dv(dt, IN_ALL, NAMES[x], y)
        if v is None:
            if r is not None:
                bad.append((x, v, r))
        elif r is None or not close(v, r, dec=2):
            bad.append((x, v, r))
    L.add(f"s6-stock-by-source / {s['name']}", f"{len(s['x'])} bars", bad or "all equal (missing bars = not listed or confidential)", f"imf/imf_dip_SEN_all_indicators.csv ({dt}, {IN_ALL}, {y})", not bad)
t22 = dv("O", IN_ALL, "G001", 2022)
t24d = dv("SCC", IN_ALL, "G001", 2024)
sh = {k: 100 * dv("O", IN_ALL, k, 2022) / t22 for k in ("GBR", "AUS", "FRA", "NLD", "TX983")}
top_o = sorted([(v, k) for (dt, ind, k, y), v in D.items() if dt == "O" and ind == IN_ALL and y == 2022 and v is not None and len(k) == 3 and k not in ("G001",)], reverse=True)[:8]
top_d = sorted([(v, k) for (dt, ind, k, y), v in D.items() if dt == "SCC" and ind == IN_ALL and y == 2024 and v is not None and len(k) == 3 and not k.startswith(("G0",))], reverse=True)[:8]
conf24 = sorted(k for (dt, ind, k, y) in DC if dt == "SCC" and ind == IN_ALL and y == 2024)
L.add("s6-stock-by-source takeaway+note / 2022 shares UK 19.9, AUS 17.2, FRA 15.1, NLD 9.7, not attributed 17.4; 2024 derived FRA 55.2, MUS 19.5; AUS 0.6m; IDN 0 (2024); confidential 2024: AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE; top 8 of each view shown",
      "19.9, 17.2, 15.1, 9.7, 17.4, 55.2, 19.5, 0.6", f"{ {k: round(v, 2) for k, v in sh.items()} }, FRA {100*dv('SCC',IN_ALL,'FRA',2024)/t24d:.2f}, MUS {100*dv('SCC',IN_ALL,'MUS',2024)/t24d:.2f}, AUS {dv('SCC',IN_ALL,'AUS',2024):.4f}, IDN {dv('SCC',IN_ALL,'IDN',2024)}; conf {conf24}; top8 O {[k for _, k in top_o]}; top8 SCC {[k for _, k in top_d]}",
      "imf DIP", close(19.9, sh["GBR"], dec=1) and close(17.2, sh["AUS"], dec=1) and close(15.1, sh["FRA"], dec=1) and close(9.7, sh["NLD"], dec=1) and close(17.4, sh["TX983"], dec=1)
      and close(55.2, 100 * dv("SCC", IN_ALL, "FRA", 2024) / t24d, dec=1) and close(19.5, 100 * dv("SCC", IN_ALL, "MUS", 2024) / t24d, dec=1) and close(0.6, dv("SCC", IN_ALL, "AUS", 2024), dec=1) and dv("SCC", IN_ALL, "IDN", 2024) == 0
      and conf24 == ["AUT", "BEL", "CHE", "EST", "GBR", "HKG", "JPN", "SWE"])

# mirror 2022
c = chart("s6-stock-source-mirror")
bad = []
for row in c["data"]["rows"]:
    k = "G001" if row[0].startswith("Total") else NAMES[row[0].split(" (")[0]]
    o, d_ = dv("O", IN_ALL, k, 2022), dv("SCC", IN_ALL, k, 2022)
    oc = ("O", IN_ALL, k, 2022) in DC; dc = ("SCC", IN_ALL, k, 2022) in DC
    so = "confidential" if oc else ("not listed" if o is None else f"{o:,.1f}")
    sd = "confidential" if dc else ("not reported" if d_ is None else f"{d_:,.1f}")
    ratio = "" if (o is None or d_ is None or d_ == 0) else f"{o/d_:.1f} times"
    if [row[1], row[2], row[3]] != [so, sd, ratio]:
        bad.append((row[0], row[1:], [so, sd, ratio]))
top13 = sorted([(v, k) for (dt, ind, k, y), v in D.items() if dt == "O" and ind == IN_ALL and y == 2022 and v is not None and len(k) == 3 and k != "G001" and not k.startswith("TX")], reverse=True)[:12]
L.add("s6-stock-source-mirror / 14 rows (official vs derived, end-2022) incl. totals 12,074.4 vs 4,540.2 (2.7 times)", "14 rows", bad or f"all equal; totals {t22:.1f} vs {dv('SCC', IN_ALL, 'G001', 2022):.1f}", "imf DIP (O and SCC, 2022)", not bad)
L.add("s6-stock-source-mirror takeaway / NLD reports 18.1m vs Senegal's 1,171.0m", "18.1, 1171.0", f"{dv('SCC',IN_ALL,'NLD',2022):.2f}, {dv('O',IN_ALL,'NLD',2022):.2f}", "imf DIP", close(18.1, dv("SCC", IN_ALL, "NLD", 2022), dec=1) and close(1171.0, dv("O", IN_ALL, "NLD", 2022), dec=1))

# trend 2011-2022
c = chart("s6-stock-source-trend")
for s in c["data"]["series"]:
    k = s.get("iso3") or "TX983"
    ref = {}
    for y in range(2011, 2023):
        v = dv("O", IN_ALL, k, y)
        if v is not None:
            ref[y] = v
    compare_series(L, "s6-stock-source-trend", s, ref, 2, raw="imf DIP official (O, INWD_D_NETLA_FALL_ALL)")
    gaps_shown = [x for x, y in zip(s["x"], s["y"]) if y is None]
    gaps_ref = [y for y in range(2011, 2023) if y not in ref]
    if gaps_shown != gaps_ref:
        L.add(f"s6-stock-source-trend / {s['name']} missing years", str(gaps_shown), str(gaps_ref), "imf DIP", False)
t11 = dv("O", IN_ALL, "G001", 2011)
yrs_rep = sorted({y for (dt, ind, k, y) in D if dt == "O" and ind == IN_ALL and k == "G001"})
L.add("s6-stock-source-trend takeaway+note / FRA 546 -> 1,818m, share 44.5% -> 15.1%; UK 769 -> 2,405, AUS 60 -> 2,075 (2019-2022); NLD 1,171, MUS 541; totals 1,227.4 (2011), 12,074.4 (2022); no report 2013, 2015",
      "546, 1818, 44.5, 15.1, 769, 2405, 60, 2075, 1171, 541, 1227.4, 12074.4", f"{dv('O',IN_ALL,'FRA',2011):.1f}, {dv('O',IN_ALL,'FRA',2022):.1f}, {100*dv('O',IN_ALL,'FRA',2011)/t11:.2f}, {100*dv('O',IN_ALL,'FRA',2022)/t22:.2f}, "
      f"{dv('O',IN_ALL,'GBR',2019):.1f}, {dv('O',IN_ALL,'AUS',2019):.1f}, {t11:.1f}, {t22:.1f}; years reported {yrs_rep}", "imf DIP",
      close(546, dv("O", IN_ALL, "FRA", 2011), dec=0) and close(1818, dv("O", IN_ALL, "FRA", 2022), dec=0) and close(44.5, 100 * dv("O", IN_ALL, "FRA", 2011) / t11, dec=1) and close(15.1, 100 * dv("O", IN_ALL, "FRA", 2022) / t22, dec=1)
      and close(769, dv("O", IN_ALL, "GBR", 2019), dec=0) and close(60, dv("O", IN_ALL, "AUS", 2019), dec=0) and close(541, dv("O", IN_ALL, "MUS", 2022), dec=0) and close(1227.4, t11, dec=1) and close(12074.4, t22, dec=1)
      and 2013 not in yrs_rep and 2015 not in yrs_rep and dv("O", IN_ALL, "NLD", 2019) is None and dv("O", IN_ALL, "MUS", 2019) is None)

# outward destinations
c = chart("s6-outward-destinations")
for s, (dt, y) in zip(c["data"]["series"], (("O", 2022), ("SCC", 2024))):
    bad = []
    for x, v in zip(s["x"], s["y"]):
        r = dv(dt, OUT_ALL, NAMES[x], y)
        if (v is None) != (r is None) or (v is not None and not close(v, r, dec=2)):
            bad.append((x, v, r))
    L.add(f"s6-outward-destinations / {s['name']}", f"{len(s['x'])} bars", bad or "all equal", f"imf DIP ({dt}, {OUT_ALL}, {y})", not bad)
to22, td24 = dv("O", OUT_ALL, "G001", 2022), dv("SCC", OUT_ALL, "G001", 2024)
o22 = {k: v for (dt, ind, k, y), v in D.items() if dt == "O" and ind == OUT_ALL and y == 2022 and v is not None and len(k) == 3 and k != "G001"}
ssa_sh = 100 * sum(v for k, v in o22.items() if k in SSA) / to22
u202 = 100 * dv("O", OUT_ALL, "U202", 2022) / to22 if dv("O", OUT_ALL, "U202", 2022) is not None else None
ECOWAS22 = {"BEN", "BFA", "CPV", "CIV", "GMB", "GHA", "GIN", "GNB", "LBR", "MLI", "NER", "NGA", "SEN", "SLE", "TGO"}
eco_sh = 100 * sum(v for k, v in o22.items() if k in ECOWAS22) / to22
confo = sorted(k for (dt, ind, k, y) in DC if dt == "SCC" and ind == OUT_ALL and y == 2024)
d24 = {k: v for (dt, ind, k, y), v in D.items() if dt == "SCC" and ind == OUT_ALL and y == 2024 and v is not None and len(k) == 3 and k != "G001" and not k.startswith("TX")}
top8d = [k for _, k in sorted([(v, k) for k, v in d24.items()], reverse=True)[:8]]
L.add("s6-outward-destinations takeaway+note / totals 925.5 (2022 official), 1,157.9 (2024 derived); 80% SSA, 61% WAEMU or ECOWAS; 2024 top: France, Mali, Guinea; confidential: ARG, AUS, BEL, CHE, CZE, HKG, HUN, LTU, ROU, SGP, SWE, UGA, USA; top-8 derived not in official: FRA, NER, PRT, ZMB, MUS",
      "925.5, 1157.9, 80, 61", f"{to22:.2f}, {td24:.2f}, SSA {ssa_sh:.2f} (IMF U202 group {u202}), ECOWAS-2022 {eco_sh:.2f}; top3 {top8d[:3]}; conf {confo}; top8 {top8d}; not in official {[k for k in top8d if k not in o22]}",
      "imf DIP outward", close(925.5, to22, dec=1) and close(1157.9, td24, dec=1) and close(80, ssa_sh, dec=0) and close(61, eco_sh, dec=0) and top8d[:3] == ["FRA", "MLI", "GIN"]
      and confo == ["ARG", "AUS", "BEL", "CHE", "CZE", "HKG", "HUN", "LTU", "ROU", "SGP", "SWE", "UGA", "USA"] and [k for k in top8d if k not in o22] == ["FRA", "NER", "PRT", "ZMB", "MUS"])
L.add("s6-inward-stock-gdp note + s6-outward-stock-gdp note / Senegal's IMF report end-2022: inward 12,074.4m, outward 925.5m", "12074.4, 925.5", f"{t22:.2f}, {to22:.2f}", "imf DIP official", close(12074.4, t22, dec=1) and close(925.5, to22, dec=1))

# ---------------- WAEMU stock by sector (regional reports)
c = chart("s6-waemu-stock-by-sector")
REGF = {y: os.path.join(RAW, "bceao", "fdi_sector", f"bceao_bdp_peg_regionales_uemoa_{y}.pdf") for y in (2021, 2022, 2023, 2024)}
pat = {"Extractive industries": r"industries\s+extractives\s*\((\d+,\d)\s*%\)", "Financial intermediation, insurance and pensions": r"assurances\s+et\s+retraite\s*\((\d+,\d)\s*%\)",
       "Manufacturing": r"manuf\s*acturi.res\s*\((\d+,\d)\s*%\)", "Trade (commerce)": r"du\s+commerce\s*\((\d+,\d)\s*%\)", "Transport": r"du\s+transport\s*\((\d+,\d)\s*%\)",
       "Communication": r"la\s+communication\s*\((\d+,\d)\s*%\)", "Construction": r"la\s+construction\s*\((\d+,\d)\s*%\)\.?"}
got = {}
for y, f in REGF.items():
    t = re.sub(r"\s+", " ", text_of(f))
    i0 = re.search(r"L.encours des (?:d.)?IDE re[çc]us? dans l.Union", t)
    seg = t[i0.start(): i0.start() + 900] if i0 else ""
    got[y] = {k: (num(mm.group(1)) if (mm := re.search(p, seg)) else None) for k, p in pat.items()}
    dm = re.search(r"et de (\d+,\d)\s*% d.instruments de dette", seg)
    got[y]["_debt"] = num(dm.group(1)) if dm else None
bad = []
for s in c["data"]["series"]:
    for x, v in zip(s["x"], s["y"]):
        if s["name"].startswith("Other"):
            r = round(100 - sum(val for k, val in got[x].items() if k != "_debt" and val is not None), 1)
        else:
            r = got[x].get(s["name"])
        if (v is None) != (r is None) or (v is not None and not close(v, r, dec=1)):
            bad.append((s["name"], x, v, r))
L.add("s6-waemu-stock-by-sector / 8 series x 3 years (end-2021..2023 shares; other = 100 minus named)", "24 cells", bad or "all equal", "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_{2021,2022,2023}.pdf (FDI stock paragraph)", not bad)
same = {k: got[2024][k] == got[2023][k] for k in got[2023]}
L.add("s6-waemu-stock-by-sector note / 2024 edition repeats every end-2023 share (sectors and equity/debt split); debt 38.1% (2021) -> 49.9% (2023)", "repeats; 38.1, 49.9",
      f"2024 == 2023 for all: {all(same.values())}; debt {got[2021]['_debt']}, {got[2023]['_debt']}", "BCEAO regional 2021, 2023, 2024", all(same.values()) and got[2021]["_debt"] == 38.1 and got[2023]["_debt"] == 49.9)
sh21 = re.search(r"S.n.gal \((\d+,\d)%\), la C.te d.Ivoire", re.sub(r"\s+", " ", text_of(REGF[2021])))
sh22 = re.search(r"S.n.gal \((\d+,\d)%\), la C.te d.Ivoire", re.sub(r"\s+", " ", text_of(REGF[2022])))
L.add("s6-waemu-stock-by-sector takeaway+note, s6-fdi-motives / Senegal received 50.2% (2021) and 48.1% (2022) of the bloc's gross FDI inflows; extractives 35.7 -> 52.6", "50.2, 48.1, 35.7, 52.6",
      f"{sh21.group(1) if sh21 else None}, {sh22.group(1) if sh22 else None}, {got[2021]['Extractive industries']}, {got[2023]['Extractive industries']}", "BCEAO regional 2021, 2022, 2023",
      sh21 is not None and num(sh21.group(1)) == 50.2 and sh22 is not None and num(sh22.group(1)) == 48.1 and got[2021]["Extractive industries"] == 35.7 and got[2023]["Extractive industries"] == 52.6)
L.dump()
