"""r5 s6 text: numbers in content/s6.md and analysis/s6/takeaways.md that are not plain repeats of chart values.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s6_text.py"""
import os
import re
import sys

import pycountry

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
from r5_quote import text_of as _t  # noqa: E402

L = Log("s6_text")


def text_of(p):
    return re.sub(r"\s+", " ", _t(p).replace(" ", " ").replace(" ", " "))


u = pd.read_csv(os.path.join(RAW, "unctadstat", "US_FdiFlowsStock.csv"))
VAL = "Millions of US$ at current prices"
gdp = {(r.iso3, r.year): r.value for r in wdi("NY.GDP.MKTP.CD").itertuples()}


def inflow(m49, y):
    s = u[(u.Economy == m49) & (u.Year == y) & (u.Flow == 8) & (u.Direction == 1)][VAL]
    return float(s.iloc[0]) if len(s) and not np.isnan(s.iloc[0]) else None


peers = {"CIV": 384, "GHA": 288, "MLI": 466}
avg = {k: np.mean([100 * inflow(m, y) * 1e6 / gdp[(k, y)] for y in range(2015, 2025)]) for k, m in peers.items()}
L.add("s6.md L15, takeaways 6.1 / peers' 2015-2024 average inflows: CIV 1.7%, GHA 4.0%, MLI 2.8% of GDP", "1.7, 4.0, 2.8", {k: round(v, 3) for k, v in avg.items()},
      "unctadstat + wdi GDP", close(1.7, avg["CIV"], dec=1) and close(4.0, avg["GHA"], dec=1) and close(2.8, avg["MLI"], dec=1))

# DIP: hubs' share of the 2022 official stock; fastest growers 2019-2022; confidentiality patterns
dip = pd.read_csv(os.path.join(RAW, "imf", "imf_dip_SEN_all_indicators.csv"))
IN = dip[dip.INDICATOR == "INWD_D_NETLA_FALL_ALL"]
O = IN[IN.DV_TYPE == "O"].set_index(["COUNTERPART_COUNTRY", "TIME_PERIOD"]).OBS_VALUE / 1e6
S = IN[IN.DV_TYPE == "SCC"]
hubs = ["NLD", "LUX", "HKG", "SGP", "MUS"]
hv = {k: O.get((k, 2022)) for k in hubs}
hs = 100 * sum(v for v in hv.values() if v is not None and not np.isnan(v)) / O[("G001", 2022)]
L.add("s6.md L33, takeaways 6.2 / UNCTAD-named hubs (NLD, LUX, HKG, SGP, MUS) hold 15.6% of the stock in Senegal's 2022 report", "15.6", f"{hs:.2f} ({ {k: (None if v is None or np.isnan(v) else round(v, 1)) for k, v in hv.items()} })",
      "imf DIP official 2022", close(15.6, hs, dec=1))
inc = {}
for k in set(c for c, y in O.index if y in (2019, 2022)):
    if len(k) != 3 or k in ("G001",) or k.startswith("TX"):
        continue
    a, b = O.get((k, 2019)), O.get((k, 2022))
    a = 0.0 if a is None or np.isnan(a) else a
    if b is None or np.isnan(b):
        continue
    inc[k] = b - a
top = sorted(inc, key=inc.get, reverse=True)[:4]
L.add("s6.md L79, takeaways 6.5 / UK and Australia were the investors that grew fastest 2019-2022 (Senegal's own reports)", "GBR, AUS", f"largest increases: {[(k, round(inc[k], 1)) for k in top]}", "imf DIP official",
      set(top[:2]) == {"GBR", "AUS"}, "fastest = largest increase in million US$; also the largest growth ratios among big holders")


def pattern(cp):
    d = S[S.COUNTERPART_COUNTRY == cp].sort_values("TIME_PERIOD")
    return {int(r.TIME_PERIOD): ("C" if r.STATUS == "C" else (0.0 if r.OBS_VALUE == 0 else round(r.OBS_VALUE / 1e6, 4))) for r in d.itertuples()}


g, a = pattern("GBR"), pattern("AUS")
gc = [y for y, v in g.items() if v == "C"]; ac = [y for y, v in a.items() if v == "C"]
L.add("takeaways L34 / UK's own figure confidential 2009-2014, 2016, 2018-2024; zero 2015; published 2017. Australia confidential 2009, 2012-2023; zero 2010-2011; published 2024",
      "as stated", f"GBR {g}; AUS {a}", "imf DIP derived (SCC)",
      gc == list(range(2009, 2015)) + [2016] + list(range(2018, 2025)) and g[2015] == 0.0 and g[2017] not in ("C", 0.0)
      and ac == [2009] + list(range(2012, 2024)) and a[2010] == 0.0 and a[2011] == 0.0 and a[2024] not in ("C", 0.0))

# IMF IIP ends 2021, IMF BOP ends 2023 (Senegal)
iip = pd.read_csv(os.path.join(RAW, "imf", "imf_iip_di_positions.csv"))
bop = pd.read_csv(os.path.join(RAW, "imf", "imf_bop_di_flows.csv"))
ie = iip[(iip.COUNTRY == "SEN") & (iip.BOP_ACCOUNTING_ENTRY == "L_P") & iip.OBS_VALUE.notna()].TIME_PERIOD.max()
be = bop[(bop.COUNTRY == "SEN") & (bop.BOP_ACCOUNTING_ENTRY == "L_NIL_T") & bop.OBS_VALUE.notna()].TIME_PERIOD.max()
L.add("takeaways L36 / IMF IIP for Senegal ends in 2021, IMF BOP in 2023", "2021, 2023", f"{ie}, {be}", "imf IIP + BOP raw", ie == 2021 and be == 2023)

# UNCTAD vs IMF BOP (2003-2011 gap, 2012-2025 agreement) -- text says 'IMF and WDI'
imf_tot = {int(r.TIME_PERIOD): r.OBS_VALUE / 1e6 for r in bop[(bop.COUNTRY == "SEN") & (bop.BOP_ACCOUNTING_ENTRY == "L_NIL_T") & (bop.INDICATOR == "D_F")].itertuples()}
dI = {y: inflow(686, y) - imf_tot[y] for y in range(2003, 2012)}
rI = {y: abs(inflow(686, y) / imf_tot[y] - 1) for y in range(2012, 2024)}
L.add("s6.md L122, takeaways L30 / UNCTAD vs IMF BOP: differ 2003-2011 by up to 123.4m (2005); agree within 0.1% from 2012", "123.4 (2005), 0.1%",
      f"vs IMF D_F: max |diff| {max(abs(x) for x in dI.values()):.2f} in {max(dI, key=lambda k: abs(dI[k]))}; max rel 2012-2023 {100*max(rI.values()):.4f}%", "unctadstat + imf BOP",
      close(123.4, max(abs(x) for x in dI.values()), tol_abs=0.15) and max(dI, key=lambda k: abs(dI[k])) == 2005 and max(rI.values()) < 0.001,
      "vs WDI the 2005 gap is 123.4 (block s6); vs IMF it is 123.3, inside rounding of the 'up to' wording")

# South Sudan UNCTAD inflows only from 2012
ss = u[(u.Economy == 728) & (u.Flow == 8) & (u.Direction == 1) & u[VAL].notna()].Year
L.add("takeaways L40 / South Sudan has UNCTAD inflows only from 2012", "2012", f"first year {ss.min()}", "unctadstat", ss.min() == 2012)

# BCEAO page citations (words, with page numbers)
B = os.path.join(RAW, "bceao")
cites = [
    ("BCEAO 2019 report PDF p.38: subsidiaries in gold and oil exploration and production", "bceao_bdp_peg_senegal_2019.pdf", r"filiales[^.]{0,200}(or|aurif)[^.]{0,200}p.trol", 38),
    ("BCEAO 2020 report PDF p.16: oil and gas projects", "bceao_bdp_peg_senegal_2020.pdf", r"projets? p.trolier[s]? et gazier", 16),
    ("BCEAO 2021 report PDF p.17: mostly oil and gas projects", "bceao_bdp_peg_senegal_2021.pdf", r"p.troli[eè]re?s? et gazi[eè]re?s?", 17),
    ("BCEAO 2022 report PDF p.16: hydrocarbon projects", "bceao_bdp_peg_senegal_2022.pdf", r"hydrocarbures", 16),
    ("BCEAO 2022 report PDF p.41: banks, hotels and mining", "bceao_bdp_peg_senegal_2022.pdf", r"(banc|banque)[^.]{0,200}h.tel[^.]{0,200}min", 41),
    ("BCEAO 2024 report PDF p.44: Sangomar debt repayment, Boto, GTA, digital strategy", "bceao_bdp_peg_senegal_2024.pdf", r"Sangomar", 44),
    ("BCEAO 2024 report PDF p.25: Woodside, MODEC and Subsea7", "bceao_bdp_peg_senegal_2024.pdf", r"Woodside[^.]{0,120}MODEC[^.]{0,120}Subsea", 25),
]
for label, f, pat, pg in cites:
    t = _t(os.path.join(B, f)).replace(" ", " ")
    parts = re.split(r"\[\[page (\d+)\]\]", t)
    pages = {int(parts[i]): re.sub(r"\s+", " ", parts[i + 1]) for i in range(1, len(parts) - 1, 2)}
    hits = sorted(p for p, tx in pages.items() if re.search(pat, tx, flags=re.I))
    L.add(f"s6 text + chart notes / {label}", f"p.{pg}", f"pattern found on PDF pages {hits}", f"bceao/{f}", pg in hits)
digital = re.search(r"strat.gie[^.]{0,60}num.rique", re.split(r"\[\[page 45\]\]", re.split(r"\[\[page 44\]\]", _t(os.path.join(B, "bceao_bdp_peg_senegal_2024.pdf")))[1])[0].replace("\n", " "), flags=re.I)
L.add("s6 text / BCEAO links telecoms flows to the national digital strategy (2024 report, PDF p.44)", "p.44", f"found on p.44: {bool(digital)}", "bceao/bceao_bdp_peg_senegal_2024.pdf", bool(digital))
L.dump()
