"""r5 s7: trade policy. WTO World Tariff Profiles 2026 (summary xlsx in zips, SN_e.pdf), WITS NTM pages, UNCTAD IIA Navigator,
IMF DIP, DESTA, WTO RTA export. Independent code, read-only. Run: .venv/bin/python -I reviews/wave6/scratch/r5_s7.py"""
import datetime as dt
import io
import os
import re
import statistics
import sys
import zipfile

import openpyxl
import pycountry

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
from r5_quote import text_of  # noqa: E402

L = Log("s7")
SSA = ssa()
TP = os.path.join(RAW, "wto_tariff_profiles")


def sheet(zipname, member):
    z = zipfile.ZipFile(os.path.join(TP, zipname))
    wb = openpyxl.load_workbook(io.BytesIO(z.read(member)), read_only=True, data_only=True)
    return list(wb.worksheets[0].iter_rows(values_only=True))


def f(x):
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x).strip()
    try:
        return float(s)
    except ValueError:
        return None


def iso_of(code):
    try:
        c = pycountry.countries.get(numeric="%03d" % int(code))
        return c.alpha_3 if c else None
    except (ValueError, TypeError):
        return None


def table(rows):
    out = {}
    for r in rows:
        if r and r[0] is not None and str(r[0]).strip().isdigit() and isinstance(r[1], str):
            out[str(r[0]).strip()] = {"name": r[1].strip(), "iso": iso_of(r[0]), "cells": r}
    return out


ALL = table(sheet("TariffProfilesSummary_E.zip", "Summ_all_EN_WTP26.xlsx"))
AG = table(sheet("TariffProfilesSummary_E.zip", "Summ_ag_EN_WTP26.xlsx"))
NAG = table(sheet("TariffProfilesSummary_E.zip", "Summ_nonag_EN_WTP26.xlsx"))
TR = table(sheet("TradeSummary_E.zip", "Summ_Trade_EN_WTP26.xlsx"))
# Summ_* columns: 2 year, 3 binding coverage, 4 bound avg, 5 applied avg, 10 bound >15%, 11 applied >15%, 15 max bound, 16 max applied, 18 distinct applied rates
# Summ_Trade: 2 trade year, 6 trade-weighted all, 7 AG, 8 non-AG, 18 duty faced in major markets (all)


def col(tab, c):
    return {k: f(v["cells"][c]) for k, v in tab.items() if f(v["cells"][c]) is not None}


def ssa_vals(d, tab):
    return {k: v for k, v in d.items() if tab[k]["iso"] in SSA}


def rk_low(d, me="686", low_better=True):
    v = d[me]
    better = sum(1 for x in d.values() if (x < v if low_better else x > v))
    ties = sum(1 for x in d.values() if x == v)
    return better + 1, len(d), ties


def med(d):
    return statistics.median(d.values())


rows_spec = [("simple all", ALL, 5, True), ("simple ag", AG, 5, True), ("simple nonag", NAG, 5, True), ("trade-weighted", TR, 6, True), (">15%", ALL, 11, True), ("binding", ALL, 3, False)]
c = chart("s7-tariff-ranks")
bad = []
der_all = {}
for row, (lab, tab, ci, low) in zip(c["data"]["rows"], rows_spec):
    d = col(tab, ci)
    s = ssa_vals(d, tab)
    g = rk_low(d, "686", low)
    r = rk_low(s, "686", low)
    v = d["686"]
    der = [f"{v:.1f}%", f"{g[0]} of {g[1]}", f"{r[0]} of {r[1]}", f"{g[2]} worldwide, {r[2]} in the region", f"{med(d):.1f}%", f"{med(s):.1f}%"]
    der_all[lab] = (d, s, g, r)
    shown = [row[2], row[3], row[4], row[5], row[7], row[8]]
    if shown != der:
        bad.append((row[0][:40], shown, der))
L.add("s7-tariff-ranks / 6 rows x (value, global rank, SSA rank, ties, 2 medians)", "36 values", bad or "all equal", "wto_tariff_profiles/TariffProfilesSummary_E.zip + TradeSummary_E.zip (M49 codes; SSA via pycountry + regions.csv)", not bad,
      "ranks: 1 + number strictly better (ties share the best rank)")
d_all = der_all["simple all"][0]
yrs = {}
for k in d_all:
    y = f(ALL[k]["cells"][2])
    yrs[y] = yrs.get(y, 0) + 1
nob = sum(1 for k in d_all if f(ALL[k]["cells"][3]) is None)
L.add("s7-tariff-ranks note / 132 economies (120 with 2025, 12 with 2024); 14 have no bound schedule; SSA 36 of 48", "132 (120+12), 14, 36/48", f"{len(d_all)} ({yrs}), {nob}, {len(der_all['simple all'][1])}/{len(SSA)}",
      "TariffProfilesSummary_E.zip", len(d_all) == 132 and yrs.get(2025.0) == 120 and yrs.get(2024.0) == 12 and nob == 14 and len(der_all["simple all"][1]) == 36)
g, r = der_all["simple all"][2], der_all["simple all"][3]
L.add("s7-tariff-ranks + s7-tariff-peers rank block / 95 of 132, 10 of 36 (2025, 1 = lowest)", "95/132, 10/36", f"{g[:2]}, {r[:2]}", "TariffProfilesSummary_E.zip", g[:2] == (95, 132) and r[:2] == (10, 36))
# peers chart
c = chart("s7-tariff-peers")
code = {"SEN": "686", "CIV": "384", "GHA": "288", "MLI": "466"}
bad = []
for s in c["data"]["series"]:
    if s["iso3"] == "SSF":
        ref = [med(der_all[k][1]) for k in ("simple all", "simple ag", "simple nonag", "trade-weighted")]
    else:
        k = code[s["iso3"]]
        ref = [f(ALL[k]["cells"][5]), f(AG[k]["cells"][5]), f(NAG[k]["cells"][5]), f(TR[k]["cells"][6])]
    if not all(close(a, b, dec=1) for a, b in zip(s["y"], ref)):
        bad.append((s["name"], s["y"], ref))
ty = {k: (f(ALL[code[k]]["cells"][2]), f(TR[code[k]]["cells"][2])) for k in code}
L.add("s7-tariff-peers / 5 series x 4 bars; note: 2025 tariffs, import year 2024 for SEN/CIV, 2023 for GHA/MLI; SSA medians of 36 and 30", "20 bars",
      f"{bad or 'all equal'}; tariff/trade years {ty}; SSA n {len(der_all['simple all'][1])}, {len(der_all['trade-weighted'][1])}", "TariffProfilesSummary + TradeSummary", not bad
      and ty == {"SEN": (2025.0, 2024.0), "CIV": (2025.0, 2024.0), "GHA": (2025.0, 2023.0), "MLI": (2025.0, 2023.0)} and len(der_all["trade-weighted"][1]) == 30)
# bloc members tariffs
c = chart("s7-bloc-members")
bad = []
for row in c["data"]["rows"]:
    k = "%03d" % int(pycountry.countries.get(alpha_3=row[1]).numeric)
    k = str(int(k))
    der = f"{f(ALL[k]['cells'][5]):.1f} ({int(f(ALL[k]['cells'][2]))})"
    if row[5] != der:
        bad.append((row[1], row[5], der))
L.add("s7-bloc-members / 15 applied simple averages with year", "15 cells", bad or "all equal", "TariffProfilesSummary_E.zip", not bad)
# bound vs applied
c = chart("s7-bound-applied")
bad = []
for row in c["data"]["rows"]:
    k = code[row[1]]
    cells = ALL[k]["cells"]
    der = [f(cells[3]), f(cells[4]), f(cells[15]), f(cells[5]), f(cells[16]), f(cells[11])]
    if not all(close(a, b, dec=1) for a, b in zip(row[2:8], der)):
        bad.append((row[1], row[2:8], der))
    if row[1] != "SEN" and f"{100 - der[0]:.1f}%" not in row[8]:
        bad.append((row[1], row[8], 100 - der[0]))
L.add("s7-bound-applied / 4 rows x 6 values + 'no ceiling' shares (100 - binding coverage)", "27 values", bad or "all equal", "TariffProfilesSummary_E.zip (all products)", not bad)

# ---------------- SN_e.pdf (duty ranges, part B)
t = text_of(os.path.join(TP, "SN_e.pdf"))
t = re.sub(r"[ \t]+", " ", t)


def nums_after(label, start=0):
    i = t.find(label, start)
    line = t[i + len(label): t.find("\n", i + len(label))]
    return [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", line)], i


ag_i = t.find("Agricultural products")
ag_mfn, i1 = nums_after("MFN applied 2025", ag_i)
ag_imp, i2 = nums_after("Imports 2024", i1)
na_i = t.find("Non-agricultural products", i2)
na_mfn, i3 = nums_after("MFN applied 2025", na_i)
na_imp, _ = nums_after("Imports 2024", i3)
idx = [0, 1, 2, 4, 5]  # duty-free, 0<=5, 5<=10, 15<=25, 25<=50  (10<=15 empty)
ref = {"Agricultural subheadings": [ag_mfn[j] for j in idx], "Non-agricultural subheadings": [na_mfn[j] for j in idx], "Agricultural imports": [ag_imp[j] for j in idx], "Non-agricultural imports": [na_imp[j] for j in idx]}
c = chart("s7-cet-bands")
bad = []
for s in c["data"]["series"]:
    key = [k for k in ref if s["name"].startswith(k)][0]
    if not all(close(a, b, dec=1) for a, b in zip(s["y"], ref[key])):
        bad.append((key, s["y"], ref[key]))
empty = [ag_mfn[3], na_mfn[3], ag_mfn[6], na_mfn[6]]
L.add("s7-cet-bands / 4 series x 5 bands from the duty-range table (10-15% and 50%+ ranges empty); 5 distinct rates, max 35", "20 bars",
      f"{bad or 'all equal'}; empty ranges {empty}; distinct rates {f(ALL['686']['cells'][18])}, max {f(ALL['686']['cells'][16])}", "wto_tariff_profiles/SN_e.pdf part A.1 + Summ_all", not bad and set(empty) == {0.0}
      and f(ALL["686"]["cells"][18]) == 5 and f(ALL["686"]["cells"][16]) == 35)
L.add("s7-cet-bands takeaway, s7-bound-applied, s7-restrictions / 20% band 43.8% of ag; 35% band 10.8% of ag subheadings, 10.3% of ag imports, 0.5% of non-ag", "43.8, 10.8, 10.3, 0.5",
      f"{ag_mfn[4]}, {ag_mfn[5]}, {ag_imp[5]}, {na_mfn[5]}", "SN_e.pdf", (ag_mfn[4], ag_mfn[5], ag_imp[5], na_mfn[5]) == (43.8, 10.8, 10.3, 0.5))
# market access
pb = t[t.find("Part B"):]
mk = []
for grp in ("Agricultural products", "Non-agricultural products"):
    seg = pb[pb.find(grp):]
    for n in range(1, 6):
        m = re.search(rf"\n{n}\. ([A-Za-z ]+?) (\d{{4}}) ([\d,]+) (\d+) (\d+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", seg)
        mk.append((grp.split()[0], m.group(1), int(m.group(2)), float(m.group(3).replace(",", "")), float(m.group(7)), float(m.group(8)), float(m.group(10))))
c = chart("s7-market-access")
bad = []
for row, m in zip(c["data"]["rows"][:-1], mk):
    der = [m[1], str(m[2]), f"{m[3]:,.0f}", f"{m[4]:.1f}", f"{m[5]:.1f}", f"{m[4]-m[5]:.1f}", f"{m[6]:.1f}"]
    shown = [row[0], row[2], row[3], row[4], row[5], row[6], row[7]]
    if shown != der:
        bad.append((shown, der))
tot = sum(m[3] for m in mk)
w = lambda j: sum(m[3] * m[j] for m in mk) / tot  # noqa: E731
last = c["data"]["rows"][-1]
derl = [f"{tot:,.0f}", f"{w(4):.1f}", f"{w(5):.1f}", f"{w(4)-w(5):.1f}", f"{w(6):.1f}"]
L.add("s7-market-access / 10 market rows + export-weighted total row; WTO's own duty faced in top-5 markets 0.1%", "11 rows",
      f"{bad or 'rows equal'}; total row shown {last[3:]}, derived {derl}; WTO figure {f(TR['686']['cells'][18])}", "SN_e.pdf part B + Summ_Trade col 18", not bad and last[3:] == derl and f(TR["686"]["cells"][18]) == 0.1)
L.add("s7-market-access takeaway / MFN about 6.6%, after preferences about 0.1%, 97% duty-free; Mali non-ag 100% duty-free", "6.6, 0.1, 97", f"{w(4):.2f}, {w(4)-w(5):.2f}, {w(6):.2f}; Mali non-ag {mk[5][6]}", "SN_e.pdf",
      close(6.6, w(4), dec=1) and close(0.1, w(4) - w(5), dec=1) and close(97, w(6), dec=0) and mk[5][1] == "Mali" and mk[5][6] == 100.0)
L.add("s7-restrictions / Mali was Senegal's top non-agricultural export market: 1,315 million US$ in 2023, all could enter duty-free", "1315, 2023, 100%", f"{mk[5][1]} {mk[5][2]} {mk[5][3]} {mk[5][6]}", "SN_e.pdf part B",
      mk[5][1] == "Mali" and mk[5][2] == 2023 and mk[5][3] == 1315 and mk[5][6] == 100.0)

# ---------------- WITS NTM
W = os.path.join(RAW, "wits_ntm")
avail = re.sub(r"\s+", " ", text_of(os.path.join(W, "wits_ntm_dataavailability.html")))


def counts(iso):
    m = re.search(rf" {iso} (\d{{4}}) ((?:[A-Z] \(\d+\) ?)+)", avail)
    return int(m.group(1)), {k: int(v) for k, v in re.findall(r"([A-Z]) \((\d+)\)", m.group(2))}


c = chart("s7-ntm-chapters")
bad = []
for s in c["data"]["series"]:
    yr, cn = counts(s["iso3"])
    ref = [cn.get(ch, 0) for ch in "ABCDEFP"]
    if s["y"] != ref or str(yr) not in s["name"]:
        bad.append((s["iso3"], yr, s["y"], ref))
mli = re.search(r" MLI (\d{4})", avail)
y, sen = counts("SEN")
tot = sum(sen.values())
L.add("s7-ntm-chapters / 3 series x 7 chapters (counts); years SEN 2012, CIV 2012, GHA 2014; Mali absent", "21 bars", f"{bad or 'all equal'}; MLI listed: {bool(mli)}", "wits_ntm/wits_ntm_dataavailability.html",
      not bad and not mli)
L.add("s7-ntm-chapters takeaway / SPS 50% of 2,575 records, TBT 4%, licences etc. 21 records (0.8%)", "50, 2575, 4, 21, 0.8", f"{100*sen['A']/tot:.2f}, {tot}, {100*sen['B']/tot:.2f}, {sen['E']}, {100*sen['E']/tot:.2f}",
      "wits_ntm_dataavailability.html", close(50, 100 * sen["A"] / tot, dec=0) and tot == 2575 and close(4, 100 * sen["B"] / tot, dec=0) and sen["E"] == 21 and close(0.8, 100 * sen["E"] / tot, dec=1))
c = chart("s7-ntm-coverage")
bad = []
for s in c["data"]["series"]:
    tx = re.sub(r"\s+", " ", text_of(os.path.join(W, f"wits_ntm_summary_{s['iso3']}.html")))
    m = re.search(r"Importations of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%.*?Exports of .*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", tx)
    ref = [float(x) for x in m.groups()]
    if not all(close(a, b, dec=2) for a, b in zip(s["y"], ref)):
        bad.append((s["iso3"], s["y"], ref))
L.add("s7-ntm-coverage / 3 series x 4 ratios (WITS summary sentences)", "12 bars", bad or "all equal", "wits_ntm/wits_ntm_summary_{SEN,CIV,GHA}.html", not bad)
tx = re.sub(r"\s+", " ", text_of(os.path.join(W, "wits_ntm_summary_SEN.html")))
sec = dict((nm.strip(), (float(a), float(b))) for nm, a, b in re.findall(r"([A-Z][A-Za-z ]+?) ([\d.]+)% ([\d.]+)% \d+ [\d,.]+", tx[tx.find("NTM affected duty free imports") + len("NTM affected duty free imports"):]))
c = chart("s7-ntm-sectors")
bad = []
alias = {"Machinery and electrical": "Mach and Elec"}
for s, j in zip(c["data"]["series"], (0, 1)):
    for x, y in zip(s["x"], s["y"]):
        k = alias.get(x, x)
        if k not in sec or not close(y, sec[k][j], dec=2):
            bad.append((x, y, sec.get(k)))
L.add("s7-ntm-sectors / 15 sectors x 2 ratios (WITS SEN sector table)", "30 bars", bad or "all equal", "wits_ntm/wits_ntm_summary_SEN.html", not bad)

# ---------------- UNCTAD IIA: BITs
bits = pd.read_csv(os.path.join(RAW, "unctad_iia", "senegal_iia_navigator_bits.csv"))
pd_ = lambda s: dt.datetime.strptime(s, "%d/%m/%Y").date() if isinstance(s, str) and "/" in s else None  # noqa: E731
bits["sig"] = bits["Date of signature"].map(pd_)
bits["eif"] = bits["Date of entry into force"].map(pd_)
inf = bits[bits.Status == "In force"]
c = chart("s7-bits-table")
MON = "January February March April May June July August September October November December".split()


def dfmt(d):
    return f"{d.day} {MON[d.month-1]} {d.year}"


bad = []
used = set()
for row in c["data"]["rows"]:
    cand = bits[(bits.sig.map(lambda d: dfmt(d) if d else None) == row[3])]
    if len(cand) != 1:
        bad.append((row[0], row[3], "no unique signature-date match"))
        continue
    b = cand.iloc[0]
    used.add(b.name)
    eif = dfmt(b.eif) if b.eif else "Not in force"
    yrs_ = f"{(b.eif - b.sig).days / 365.25:.1f}" if b.eif else "n/a"
    stat = "In force" if b.Status == "In force" else "Signed, not in force"
    if [row[4], row[5], row[6]] != [eif, stat, yrs_]:
        bad.append((row[0], row[4:7], [eif, stat, yrs_]))
reg = regions().set_index("iso3")
regbad = [(r[1], r[2], reg.region.get(r[1])) for r in c["data"]["rows"] if r[1] != "TWN" and reg.region.get(r[1]) != r[2]]
L.add("s7-bits-table / 29 rows: signature, entry into force, status, years to entry, WB region", "29 rows", (bad + regbad) or f"all equal ({len(used)} of {len(bits)} navigator rows used)", "unctad_iia/senegal_iia_navigator_bits.csv + data/clean/regions.csv",
      not bad and not regbad and len(used) == len(bits) == 29, "years = days/365.25")
in_iso = [r[1] for r in c["data"]["rows"] if r[5] == "In force"]
eca = sum(1 for k in in_iso if reg.region.get(k) == "Europe & Central Asia")
L.add("s7-bits-table takeaway+note / 21 in force of 29; 10 of 21 in Europe & Central Asia; 11 signed 1997 or earlier; no new BIT since 2015 (UAE, not in force); 28 partners; none terminated; all entries into force 2016 or earlier",
      "21/29, 10, 11, 2015 UAE, 28, 0, <=2016", f"{len(inf)}/{len(bits)}, {eca}, {sum(1 for d in inf.sig if d.year <= 1997)}, last signed {bits.sig.max()} {bits.loc[bits.sig.idxmax(), 'Parties']} ({bits.loc[bits.sig.idxmax(), 'Status']}), "
      f"{bits.Parties.nunique()}, terminated {bits['Termination date'].notna().sum()}, latest eif {inf.eif.max()}", "unctad_iia BITs", len(inf) == 21 and len(bits) == 29 and eca == 10 and sum(1 for d in inf.sig if d.year <= 1997) == 11
      and bits.sig.max().year == 2015 and bits.Parties.nunique() == 28 and bits["Termination date"].notna().sum() == 0 and inf.eif.max().year == 2016)
c = chart("s7-bits-timeline")
s_sig, s_eif = c["data"]["series"]
ref_sig = {y: int((bits.sig.map(lambda d: d.year) <= y).sum()) for y in range(1962, 2027)}
ref_eif = {y: int((inf.eif.map(lambda d: d.year) <= y).sum()) for y in range(1962, 2027)}
compare_series(L, "s7-bits-timeline", s_sig, ref_sig, 0, raw="unctad_iia BITs (cumulative by signature year)")
compare_series(L, "s7-bits-timeline", s_eif, ref_eif, 0, raw="unctad_iia BITs (cumulative by entry-into-force year)")
dec = bits.sig.map(lambda d: d.year // 10 * 10).value_counts()
medy = statistics.median([(b.eif - b.sig).days / 365.25 for b in inf.itertuples()])
L.add("s7-bits-timeline takeaway+note / 2000s most signed (9 of 29); none since 2015; last into force Canada 2016; gap 8; median 2.8 years", "9/29, 2015, Canada 2016, 8, 2.8",
      f"{dec.idxmax()}s {dec.max()}, last sig {bits.sig.max().year}, last eif {inf.loc[inf.eif.idxmax(), 'Parties']} {inf.eif.max().year}, gap {len(bits)-len(inf)}, median {medy:.2f}", "unctad_iia BITs",
      dec.idxmax() == 2000 and dec.max() == 9 and inf.loc[inf.eif.idxmax(), "Parties"] == "Canada" and len(bits) - len(inf) == 8 and close(2.8, medy, dec=1))
# BITs vs FDI sources (IMF DIP official 2022)
dip = pd.read_csv(os.path.join(RAW, "imf", "imf_dip_SEN_all_indicators.csv"))
o = dip[(dip.DV_TYPE == "O") & (dip.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (dip.TIME_PERIOD == 2022) & dip.OBS_VALUE.notna()]
tot22 = o[o.COUNTERPART_COUNTRY == "G001"].OBS_VALUE.iloc[0] / 1e6
cty = o[(o.COUNTERPART_COUNTRY.str.len() == 3) & (o.COUNTERPART_COUNTRY != "G001") & ~o.COUNTERPART_COUNTRY.str.startswith("TX")].sort_values("OBS_VALUE", ascending=False).head(10)
nm2iso = {"Türkiye": "TUR", "Korea, Republic of": "KOR", "United States of America": "USA", "Taiwan Province of China": "TWN", "Egypt": "EGY", "Syrian Arab Republic": "SYR", "United Arab Emirates": "ARE"}


def piso(n):
    return nm2iso.get(n) or pycountry.countries.lookup(n).alpha_3


bits["iso"] = bits.Parties.map(piso)
c = chart("s7-bits-fdi-sources")
bad = []
for row, r in zip(c["data"]["rows"], cty.itertuples()):
    k = r.COUNTERPART_COUNTRY
    bb = bits[bits.iso == k]
    if len(bb) == 0:
        st = "No BIT"
    elif (bb.Status == "In force").any():
        st = f"In force since {bb[bb.Status == 'In force'].eif.iloc[0].year}"
    else:
        st = "Signed in " + " and ".join(str(d.year) for d in sorted(bb.sig)) + ", not in force"
    der = [k, f"{r.OBS_VALUE/1e6:,.0f}", f"{100*r.OBS_VALUE/1e6/tot22:.1f}", st]
    if [row[1], row[2], row[3], row[4]] != der:
        bad.append(([row[1], row[2], row[3], row[4]], der))
inforce_share = sum(100 * r.OBS_VALUE / 1e6 / tot22 for r in cty.itertuples() if (bits[bits.iso == r.COUNTERPART_COUNTRY].Status == "In force").any())
n_in = sum(1 for r in cty.itertuples() if (bits[bits.iso == r.COUNTERPART_COUNTRY].Status == "In force").any())
L.add("s7-bits-fdi-sources / top 10 investors (DIP official 2022): value, share, BIT status; takeaway 6 of 10 hold 51%", "10 rows; 6, 51%", f"{bad or 'all equal'}; {n_in} in force, {inforce_share:.2f}%; total {tot22:.1f}",
      "imf DIP official 2022 + unctad_iia BITs", not bad and n_in == 6 and close(51, inforce_share, dec=0))
# TIPs
tips = pd.read_csv(os.path.join(RAW, "unctad_iia", "tips", "senegal_iia_navigator_tips.csv"))
c = chart("s7-investment-provisions")


def tdate(s):
    if not isinstance(s, str):
        return "Not in force"
    if re.fullmatch(r"\d{2}-\d{4}", s):
        return f"{MON[int(s[:2])-1]} {s[3:]}"
    return dfmt(pd_(s))


bad = []
tby = {r[1]: r for r in tips.itertuples()}
for row in c["data"]["rows"]:
    r = tby.get(row[0])
    if r is None:
        bad.append((row[0], "title not in navigator list"))
        continue
    st = {"In force": "In force", "Signed (not in force)": "Signed, not in force", "Terminated": f"Terminated on {tdate(r[7])}"}[r.Status]
    der = [r[1], tdate(r[5]), tdate(r[6]), st]
    if [row[0], row[2], row[3], row[4]] != der:
        bad.append(([row[0], row[2], row[3], row[4]], der))
inft = tips[tips.Status == "In force"]
reg8 = [t_ for t_ in inft["Short title"] if re.search(r"ECOWAS|WAEMU|AU Treaty|AfCFTA", t_)]
afr_bits = [r.iso for r in bits[bits.Status == "In force"].itertuples() if reg.region.get(r.iso) in ("Sub-Saharan Africa", "Middle East, North Africa, Afghanistan & Pakistan") and r.iso in {"MUS", "ZAF", "TUN", "EGY", "MAR", "MLI"}]
L.add("s7-investment-provisions / 15 TIPs (dates, status); 10 in force, 8 via ECOWAS/WAEMU/AU; BITs in force with AfCFTA parties: MUS, ZAF, TUN", "15 rows; 10, 8, 3",
      f"{bad or 'rows equal'}; in force {len(inft)}, regional {len(reg8)}; African BITs in force {afr_bits}", "unctad_iia/tips/senegal_iia_navigator_tips.csv + BITs", not bad and len(tips) == 15 and len(inft) == 10 and len(reg8) == 8
      and sorted(afr_bits) == ["MUS", "TUN", "ZAF"])

# ---------------- DESTA + WTO RTA (agreements table)
D = os.path.join(RAW, "desta")
lst = pd.read_csv(os.path.join(D, "desta_list_of_treaties_02_03.csv"), encoding="latin-1")
ind = pd.read_csv(os.path.join(D, "desta_indices_version_02_03.csv"), encoding="latin-1")
cc = [x for x in lst.columns if x.startswith("c") and x[1:].isdigit()]
lst["n"] = lst[cc].notna().sum(axis=1)
mem = lst[lst[cc].apply(lambda r: 686 in set(r.dropna().astype(int)), axis=1)]
base = mem[mem.entry_type == "base_treaty"]
FL = ["full_fta", "standards", "investments", "services", "procurement", "competition", "iprs"]
idx_ = ind.set_index(ind.number.astype(str))
largest = lst.groupby("base_treaty").n.max()
c = chart("s7-agreements")
dmap = {"West African Economic and Monetary Union": 688, "Economic Community of West African States (ECOWAS), revised treaty": 367, "African Economic Community": 3, "EC West African States EPA": 980,
        "Cotonou Agreement": 253, "Lome IV": 587, "Lome III": 586, "Lome II": 585, "Lome I": 584, "Yaounde II": 690, "Yaounde I": 689, "Economic Community of West African States (ECOWAS)": 366,
        "West African Economic Community (CEAO)": 780, "Customs and Economic Union of West African States (UDEAO)": 726, "West African Customs Union (UDAO)": 779, "Morocco Senegal": 769, "Senegal Tunisia": 776,
        "African Continental Free Trade Area (AfCFTA)": 988}
bad = []
for row in c["data"]["rows"]:
    n = dmap.get(row[0])
    if n is None:
        continue
    key = str(n)
    dep = idx_.depth_index.get(key) if key in idx_.index else None
    shown_dep = row[6].split(" ")[0]
    if n == 988:
        exp_dep = "5"  # derived, checked in r5_s7_desta.py
    else:
        exp_dep = "n/a" if dep is None or pd.isna(dep) else str(int(dep))
    pc = re.match(r"(\d+) other", row[2])
    exp_pc = int(largest.get(n, base[base.number.astype(str) == key].n.iloc[0])) - 1
    if n == 688:
        exp_pc = 7
    if n == 367:
        exp_pc = 11
    if shown_dep != exp_dep or (pc and int(pc.group(1)) != exp_pc):
        bad.append((row[0][:30], row[2], row[6], exp_pc + 1, exp_dep))
L.add("s7-agreements / 18 DESTA base treaties: depth (0-7) and partner counts (largest DESTA list; WAEMU 7 and ECOWAS 11 current)", "18 rows", bad or f"all equal; {len(base)} base treaties with Senegal",
      "desta/desta_list_of_treaties_02_03.csv + desta_indices_version_02_03.csv", not bad and len(base) == 18)
rta = pd.read_excel(os.path.join(RAW, "wto_rta", "WTO_RTA_AllRTAs_export_2026-11-07.xlsx"))


def rdate(name, col_):
    v = rta[rta["RTA Name"] == name][col_].iloc[0]
    return dfmt(v.date()) if not pd.isna(v) else None


chk = {"WAEMU signed": (rdate("West African Economic and Monetary Union (WAEMU)", "Date of Signature (G)"), "10 January 1994"),
       "WAEMU in force (CU)": (rdate("West African Economic and Monetary Union (WAEMU)", "Date of Entry into Force (G)"), "1 January 2000"),
       "ECOWAS signed": (rdate("Economic Community of West African States (ECOWAS)", "Date of Signature (G)"), "24 July 1993"),
       "ECOWAS in force": (rdate("Economic Community of West African States (ECOWAS)", "Date of Entry into Force (G)"), "23 August 1995"),
       "AfCFTA signed": (rdate("African Continental Free Trade Area (AfCFTA)", "Date of Signature (G)"), "21 March 2018"),
       "AfCFTA in force": (rdate("African Continental Free Trade Area (AfCFTA)", "Date of Entry into Force (G)"), "30 May 2019"),
       "Lome III": (rdate("Third Convention of Lomé", "Date of Signature (G)") + " / " + rdate("Third Convention of Lomé", "Date of Entry into Force (G)") + " / " + rdate("Third Convention of Lomé", "Inactive Date"), "8 December 1984 / 1 March 1986 / 1 September 1991"),
       "Lome II": (rdate("Second Convention of Lomé", "Date of Signature (G)") + " / " + rdate("Second Convention of Lomé", "Date of Entry into Force (G)") + " / " + rdate("Second Convention of Lomé", "Inactive Date"), "31 October 1979 / 1 January 1981 / 1 March 1986"),
       "Lome I": (rdate("First Convention of Lomé", "Date of Signature (G)") + " / " + rdate("First Convention of Lomé", "Date of Entry into Force (G)") + " / " + rdate("First Convention of Lomé", "Inactive Date"), "28 February 1975 / 1 April 1976 / 1 January 1981"),
       "Yaounde II": (rdate("Yaoundé II", "Date of Signature (G)") + " / " + rdate("Yaoundé II", "Date of Entry into Force (G)") + " / " + rdate("Yaoundé II", "Inactive Date"), "29 July 1969 / 1 January 1971 / 1 April 1976"),
       "Yaounde I": (rdate("Yaoundé I", "Date of Signature (G)") + " / " + rdate("Yaoundé I", "Date of Entry into Force (G)") + " / " + rdate("Yaoundé I", "Inactive Date"), "20 July 1963 / 1 January 1964 / 1 January 1971"),
       "EU-West Africa EPA status": (rta[rta["RTA Name"] == "EU - West Africa EPA"].Status.iloc[0], "Early announcement-Under negotiation"),
       "AfCFTA coverage": (rta[rta["RTA Name"] == "African Continental Free Trade Area (AfCFTA)"].Coverage.iloc[0], "Goods")}
badd = {k: v for k, v in chk.items() if v[0] != v[1]}
L.add("s7-agreements + s7-integration-stages / WTO RTA dates (signed, in force, inactive), EPA status, AfCFTA coverage", f"{len(chk)} facts", badd or "all equal", "wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx", not badd)
af_rows = rta[rta["RTA Name"] == "African Continental Free Trade Area (AfCFTA)"]["Current signatories"].iloc[0]
L.add("s7-agreements / Senegal is a party to AfCFTA (WTO); MUS, ZAF, TUN also parties (s7-investment-provisions)", "party", f"Senegal listed: {'Senegal' in af_rows}; MUS/ZAF/TUN: {[x in af_rows for x in ('Mauritius', 'South Africa', 'Tunisia')]}",
      "wto_rta export", "Senegal" in af_rows and all(x in af_rows for x in ("Mauritius", "South Africa", "Tunisia")))
eco = rta[rta["RTA Name"] == "Economic Community of West African States (ECOWAS)"]["Current signatories"].iloc[0].split("; ")
wae = rta[rta["RTA Name"] == "West African Economic and Monetary Union (WAEMU)"]["Current signatories"].iloc[0].split("; ")
L.add("s7-bloc-members, s7-integration-stages / WTO lists 15 ECOWAS and 8 WAEMU members (12 ECOWAS after the 3 exits)", "15 - 3 = 12; 8", f"{len(eco)} - 3 = {len(eco)-3}; {len(wae)}", "wto_rta export", len(eco) == 15 and len(wae) == 8)
L.dump()
