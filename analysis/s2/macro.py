"""Section 2.1: GDP in current US$ and at PPP, GDP per capita, real growth (20-year series).

Inputs: data/clean/macro_gdp.csv (WDI), data/clean/macro_prices.csv (WDI official exchange
rate, only to check why dollar GDP dips), data/clean/regions.csv, config/peers.json.
Writes: charts/s2-gdp-levels.json, s2-gdp-peers.json, s2-gdp-per-capita-usd.json,
s2-gdp-per-capita-ppp.json, s2-real-growth.json, s2-macro-ranks.json, analysis/s2/facts/macro.json
Run: .venv/bin/python analysis/s2/macro.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s2/macro.py"
WINDOW = 20        # rubric 2.1 asks for a 20-year series
RANK_LAG = 1       # levels are ranked one year before the latest, because many economies report late
COVERAGE = 0.95    # guard: the rank year must have at least 95% of the previous year's N

USD, PPP = "NY.GDP.MKTP.CD", "NY.GDP.MKTP.PP.CD"
PC_USD, PC_PPP = "NY.GDP.PCAP.CD", "NY.GDP.PCAP.PP.CD"
REAL, REAL_PC = "NY.GDP.MKTP.KD", "NY.GDP.PCAP.KD"
GROWTH, GROWTH_PC = "NY.GDP.MKTP.KD.ZG", "NY.GDP.PCAP.KD.ZG"
FX = "PA.NUS.FCRF"

g = c.load("macro_gdp.csv")
W = {code: c.wide(g, code) for code in [USD, PPP, PC_USD, PC_PPP, REAL, REAL_PC, GROWTH, GROWTH_PC]}
fx = c.wide(c.load("macro_prices.csv"), FX)
NAMES = c.names()
AGG = c.aggregate_isos()
F, SSF = c.FOCUS, c.SSA_CODE
PEERS = c.peer_isos()[1:]
SWITCH = [i for i in c.switcher_isos() if i in W[USD].index]

END = int(W[USD].loc[F].dropna().index.max())
START = END - WINDOW
YEARS = list(range(START, END + 1))
f = c.fmt


def n_in(code: str, year: int) -> int:
    df = W[code]
    return int(df.loc[~df.index.isin(AGG), year].notna().sum())


def rank_year(code: str) -> int:
    """The year before the latest, checked to have near-complete coverage (aggregates dropped)."""
    y = END - RANK_LAG
    if n_in(code, y) < COVERAGE * n_in(code, y - 1):
        raise ValueError(f"{code}: coverage in {y} too thin to rank")
    return y


def missing_latest(code: str) -> dict:
    """Economies with a value in the rank year but none in the latest year, and how many are above Senegal."""
    df = W[code]
    df = df[~df.index.isin(AGG)]
    y = rank_year(code)
    miss = df[df[y].notna() & df[END].isna()]
    return {"n": int(len(miss)), "n_above_sen": int((miss[y] > df.loc[F, y]).sum())}


def cagr(code: str, y0: int, y1: int) -> pd.Series:
    """Average annual growth in % between two years, from constant-price levels."""
    df = W[code]
    both = df[[y0, y1]].dropna()
    return ((both[y1] / both[y0]) ** (1 / (y1 - y0)) - 1) * 100


def line_series(code: str, isos: list[str], scale: float = 1.0, with_ssf: bool = True) -> list[dict]:
    out = []
    df = W[code]
    for iso in isos + ([SSF] if with_ssf else []):
        if iso not in df.index:
            continue
        x, y = c.xy(df.loc[iso], YEARS, scale)
        if all(v is None for v in y):
            continue
        out.append({"name": NAMES[iso], "iso3": iso, "x": x, "y": y})
    return out


def val(code: str, iso: str, year: int) -> float:
    return float(W[code].loc[iso, year])


def and_list(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def peer_compare(code: str, year: int) -> str:
    """'above Mali but below Côte d'Ivoire and Ghana', read off the data."""
    above = [NAMES[p] for p in PEERS if val(code, F, year) > val(code, p, year)]
    below = [NAMES[p] for p in PEERS if val(code, F, year) < val(code, p, year)]
    if above and below:
        return f"above {and_list(above)} but below {and_list(below)}"
    return f"above {and_list(above)}" if above else f"below {and_list(below)}"


facts: dict = {"start": START, "end": END, "window": WINDOW}
src_regions = c.regions_source()

# ----------------------------------------------------------------------------
# 1. Senegal's GDP in current US$ and at PPP
# ----------------------------------------------------------------------------
usd_end, usd_start = val(USD, F, END) / 1e9, val(USD, F, START) / 1e9
ppp_end = val(PPP, F, END) / 1e9
ppp_ratio = ppp_end / usd_end

# Years when dollar GDP fell while real GDP grew, and whether the CFA franc lost value
# against the dollar in the same year (official rate, CFA francs per US$, rose).
dips = []
for y in YEARS[1:]:
    fell = val(USD, F, y) < val(USD, F, y - 1)
    grew = val(GROWTH, F, y) > 0
    if fell and grew:
        dips.append({"year": y, "usd_change_pct": (val(USD, F, y) / val(USD, F, y - 1) - 1) * 100,
                     "real_growth": val(GROWTH, F, y),
                     "fx_change_pct": (float(fx.loc[F, y]) / float(fx.loc[F, y - 1]) - 1) * 100})
dip_years_fx = [d["year"] for d in dips if d["fx_change_pct"] > 0]
facts["levels"] = {"usd_end_bn": usd_end, "usd_start_bn": usd_start, "usd_multiple": usd_end / usd_start,
                   "ppp_end_bn": ppp_end, "ppp_to_usd_ratio": ppp_ratio, "dollar_dips": dips,
                   "dip_years_with_cfa_weaker": dip_years_fx}


def year_list(ys: list[int]) -> str:
    ys = [str(y) for y in ys]
    return ys[0] if len(ys) == 1 else ", ".join(ys[:-1]) + " and " + ys[-1]


dip_sentence = ""
if dips:
    all_fx = len(dip_years_fx) == len(dips)
    dip_sentence = (f" In {year_list([d['year'] for d in dips])}, dollar GDP fell while real GDP grew"
                    + (", and in each of those years the CFA franc lost value against the dollar (WDI official exchange rate)."
                       if all_fx else "."))

c.write_chart({
    "id": "s2-gdp-levels",
    "title": f"Senegal's GDP in current US dollars and at purchasing power parity, {START}-{END}",
    "type": "line",
    "x_label": "Year",
    "y_label": "GDP, billions (current US$ or current international $)",
    "units": "billions of current US dollars (market exchange rates) or current international dollars (PPP)",
    "data": {"series": [
        {"name": "GDP, current US$", "iso3": F, "x": YEARS, "y": c.xy(W[USD].loc[F], YEARS, 1e9)[1]},
        {"name": "GDP, PPP (current international $)", "iso3": F, "x": YEARS, "y": c.xy(W[PPP].loc[F], YEARS, 1e9)[1]},
    ]},
    "sources": [c.wdi_source(USD, "GDP, current US$"), c.wdi_source(PPP, "GDP, PPP, current international $"),
                c.wdi_source(FX, "official exchange rate, CFA francs per US$, used for the note only")],
    "note": ("Current US$ converts GDP at market exchange rates. PPP converts it at purchasing power parity, "
             "which prices the same goods the same way in every country, in current international dollars. "
             "The PPP figure divided by the dollar figure is about 1 over Senegal's price level relative to the United States. "
             "The CFA franc is pegged to the euro, so the dollar series also moves with the euro-dollar rate."
             + dip_sentence +
             " Both are current-price series, so their growth includes inflation. GDP also misses much informal and subsistence activity."),
    "takeaway": (f"Senegal's GDP reached {f(usd_end)} billion US dollars in {END}, {f(usd_end / usd_start)} times its {START} level in current dollars. "
                 f"At purchasing power parity it was {f(ppp_end)} billion international dollars, {f(ppp_ratio)} times the dollar figure, "
                 f"because prices in Senegal are lower than in the United States."),
    "rubric_rows": ["2.1"],
    "script": SCRIPT,
    "peer_switcher": False,
})

# ----------------------------------------------------------------------------
# 2. GDP in current US$ vs peers (no regional total: a region's sum is not comparable with one economy)
# ----------------------------------------------------------------------------
ry_usd = rank_year(USD)
size_rank = c.rank_of(W[USD][ry_usd], F)
peer_size = {p: val(USD, F, END) / val(USD, p, END) * 100 for p in PEERS}
facts["size"] = {"rank_year": ry_usd, "rank": size_rank, "sen_pct_of_peer_end": peer_size,
                 "n_end": n_in(USD, END), "n_rank_year": n_in(USD, ry_usd)}
bigger = [p for p in PEERS if peer_size[p] < 100]
smaller = [p for p in PEERS if peer_size[p] >= 100]
parts = [f"{f(peer_size[p], 0)}% the size of {NAMES[p]}'s" for p in bigger]
parts += [f"{f(peer_size[p] / 100, 1)} times {NAMES[p]}'s" for p in smaller]
c.write_chart({
    "id": "s2-gdp-peers",
    "title": f"GDP in current US dollars, Senegal and peers, {START}-{END}",
    "type": "line",
    "x_label": "Year",
    "y_label": "GDP, billions of current US$",
    "units": "billions of current US dollars",
    "data": {"series": line_series(USD, SWITCH, 1e9, with_ssf=False)},
    "sources": [c.wdi_source(USD, "GDP, current US$"), src_regions],
    "note": (f"GDP at market exchange rates. The Sub-Saharan Africa total is not drawn because a regional sum is not comparable with one economy. "
             f"Size ranks (1 = largest) use {ry_usd}, the latest year with near-complete coverage ({n_in(USD, ry_usd)} economies, "
             f"against {n_in(USD, END)} in {END}). World Bank aggregates are excluded from ranks. Use the country menu to add other WAEMU or ECOWAS members."),
    "takeaway": (f"In {END} Senegal's economy was {f(usd_end)} billion dollars, " + ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + parts[-1] + ". "
                 f"By size it ranks {c.of(size_rank['global'], size_rank['global_n'])} worldwide and "
                 f"{c.of(size_rank['regional'], size_rank['regional_n'])} in Sub-Saharan Africa ({ry_usd}, 1 = largest)."),
    "rubric_rows": ["2.1"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: size_rank[k] for k in ("global", "global_n", "regional", "regional_n")}, "year": ry_usd, "index": "GDP, current US$"},
})

# ----------------------------------------------------------------------------
# 3. GDP per capita, current US$
# ----------------------------------------------------------------------------
income_group = c.regions().set_index("iso3").loc[F, "income_group"]
ry_pcu = rank_year(PC_USD)
pcu_rank = c.rank_of(W[PC_USD][ry_pcu], F)
pcu_end, pcu_ssf = val(PC_USD, F, END), val(PC_USD, SSF, END)
above_years = [y for y in YEARS if val(PC_USD, F, y) > val(PC_USD, SSF, y)]
facts["pc_usd"] = {"end": pcu_end, "ssf_end": pcu_ssf, "rank_year": ry_pcu, "rank": pcu_rank,
                   "years_above_ssf": above_years, "income_group": income_group,
                   "peers_end": {p: val(PC_USD, p, END) for p in PEERS}}
streak_start = END
while streak_start - 1 in above_years:
    streak_start -= 1
above_txt = (f"above the Sub-Saharan average of {f(pcu_ssf, 0)} dollars, as it has been every year since {streak_start}"
             if END in above_years and streak_start > START else
             f"{'above' if pcu_end > pcu_ssf else 'below'} the Sub-Saharan average of {f(pcu_ssf, 0)} dollars")
ppp_side = "above" if val(PC_PPP, F, END) > val(PC_PPP, SSF, END) else "below"
if (pcu_end > pcu_ssf) != (ppp_side == "above"):
    above_txt += f", though it is {ppp_side} the average at purchasing power parity"
c.write_chart({
    "id": "s2-gdp-per-capita-usd",
    "title": f"GDP per person in current US dollars, {START}-{END}",
    "type": "line",
    "x_label": "Year",
    "y_label": "GDP per capita, current US$",
    "units": "current US dollars per person",
    "data": {"series": line_series(PC_USD, SWITCH)},
    "sources": [c.wdi_source(PC_USD, "GDP per capita, current US$"), src_regions],
    "note": (f"GDP divided by midyear population, at market exchange rates. Sub-Saharan Africa is the World Bank aggregate. "
             f"Ranks (1 = richest) use {ry_pcu}, the latest year with near-complete coverage, and exclude World Bank aggregates. "
             f"Dollar values move with exchange rates, so a falling line can mean a weaker currency rather than lower output. "
             f"The World Bank classes Senegal as {income_group.lower()}."),
    "takeaway": (f"Senegal's GDP per person was {f(pcu_end, 0)} US dollars in {END}, {above_txt}. "
                 f"It ranks {c.of(pcu_rank['global'], pcu_rank['global_n'])} worldwide and "
                 f"{c.of(pcu_rank['regional'], pcu_rank['regional_n'])} in Sub-Saharan Africa ({ry_pcu}, 1 = richest)."),
    "rubric_rows": ["2.1", "2.7"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: pcu_rank[k] for k in ("global", "global_n", "regional", "regional_n")}, "year": ry_pcu, "index": "GDP per capita, current US$"},
})

# ----------------------------------------------------------------------------
# 4. GDP per capita, PPP
# ----------------------------------------------------------------------------
ry_pcp = rank_year(PC_PPP)
pcp_rank = c.rank_of(W[PC_PPP][ry_pcp], F)
pcp_end, pcp_ssf = val(PC_PPP, F, END), val(PC_PPP, SSF, END)
miss_pcp = missing_latest(PC_PPP)
facts["pc_ppp"] = {"end": pcp_end, "ssf_end": pcp_ssf, "pct_of_ssf": pcp_end / pcp_ssf * 100,
                   "rank_year": ry_pcp, "rank": pcp_rank, "n_end": n_in(PC_PPP, END), "missing_latest": miss_pcp,
                   "peers_end": {p: val(PC_PPP, p, END) for p in PEERS}}
flatter = (f", and {miss_pcp['n_above_sen']} of the {miss_pcp['n']} economies without a {END} figure are richer than Senegal, "
           f"so ranking on {END} would flatter it") if miss_pcp["n_above_sen"] * 2 > miss_pcp["n"] else ""
c.write_chart({
    "id": "s2-gdp-per-capita-ppp",
    "title": f"GDP per person at purchasing power parity, {START}-{END}",
    "type": "line",
    "x_label": "Year",
    "y_label": "GDP per capita, PPP, current international $",
    "units": "current international dollars per person (PPP)",
    "data": {"series": line_series(PC_PPP, SWITCH)},
    "sources": [c.wdi_source(PC_PPP, "GDP per capita, PPP, current international $"), src_regions],
    "note": (f"PPP values output at the same prices in every country, so it is the better measure for comparing living standards. "
             f"It is in current international dollars, so the rise over time includes inflation. Sub-Saharan Africa is the World Bank aggregate. "
             f"Ranks (1 = richest) use {ry_pcp}, the latest year with near-complete coverage ({n_in(PC_PPP, ry_pcp)} economies, against "
             f"{n_in(PC_PPP, END)} in {END}{flatter}). World Bank aggregates are excluded."),
    "takeaway": (f"At purchasing power parity Senegal's GDP per person was {f(pcp_end, 0)} international dollars in {END}, "
                 f"{f(pcp_end / pcp_ssf * 100, 0)}% of the Sub-Saharan average and {peer_compare(PC_PPP, END)}. "
                 f"It ranks {c.of(pcp_rank['global'], pcp_rank['global_n'])} worldwide and "
                 f"{c.of(pcp_rank['regional'], pcp_rank['regional_n'])} in Sub-Saharan Africa ({ry_pcp}, 1 = richest)."),
    "rubric_rows": ["2.1", "2.7"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: pcp_rank[k] for k in ("global", "global_n", "regional", "regional_n")}, "year": ry_pcp, "index": "GDP per capita, PPP"},
})

# ----------------------------------------------------------------------------
# 5. Real GDP growth
# ----------------------------------------------------------------------------
g_all = cagr(REAL, START, END)
g_pc = cagr(REAL_PC, START, END)
mid = START + WINDOW // 2
g_first, g_second = cagr(REAL, START, mid), cagr(REAL, mid, END)
sen_growth = W[GROWTH].loc[F, YEARS[1:]].dropna()
# Slowest and fastest years are picks on a continuous rate: c.only stops the build if one is ever tied.
min_year = c.only(c.ties_min(list(sen_growth.index), lambda y: sen_growth[y]), "Senegal's slowest growth year")
max_year = c.only(c.ties_max(list(sen_growth.index), lambda y: sen_growth[y]), "Senegal's fastest growth year")
pop_growth = ((1 + g_all[F] / 100) / (1 + g_pc[F] / 100) - 1) * 100
growth_rank = c.rank_of(g_all, F)
growth_pc_rank = c.rank_of(g_pc, F)
facts["growth"] = {
    "cagr": g_all[F], "cagr_ssf": g_all[SSF], "cagr_pc": g_pc[F], "cagr_pc_ssf": g_pc[SSF],
    "implied_pop_growth": pop_growth, "first_half": {"from": START, "to": mid, "cagr": g_first[F]},
    "second_half": {"from": mid, "to": END, "cagr": g_second[F]},
    "min_year": int(min_year), "min": float(sen_growth[min_year]),
    "max_year": int(max_year), "max": float(sen_growth[max_year]),
    "end_growth": val(GROWTH, F, END), "rank_cagr": growth_rank, "rank_cagr_pc": growth_pc_rank,
    "peers_cagr": {p: g_all[p] for p in PEERS}, "peers_cagr_pc": {p: g_pc[p] for p in PEERS},
    "years_faster_than_ssf": [y for y in YEARS[1:] if val(GROWTH, F, y) > val(GROWTH, SSF, y)],
}
faster = "faster" if g_all[F] > g_all[SSF] else "slower"
pace = "picked up" if g_second[F] > g_first[F] else "slowed"
c.write_chart({
    "id": "s2-real-growth",
    "title": f"Real GDP growth, {START}-{END}",
    "type": "line",
    "x_label": "Year",
    "y_label": "Real GDP growth, % per year",
    "units": "percent change in GDP at constant prices",
    "data": {"series": line_series(GROWTH, SWITCH)},
    "sources": [c.wdi_source(GROWTH, "GDP growth, annual %"), c.wdi_source(REAL, "GDP, constant 2015 US$, for average growth"),
                c.wdi_source(REAL_PC, "GDP per capita, constant 2015 US$, for average growth per person"), src_regions],
    "note": (f"Annual change in GDP at constant prices. Average growth is compound growth of constant 2015 US$ GDP from {START} to {END}. "
             f"Sub-Saharan Africa is the World Bank aggregate. Ranks of average growth (1 = fastest) cover the "
             f"{growth_rank['global_n']} economies with GDP in both {START} and {END}, World Bank aggregates excluded."),
    "takeaway": (f"Senegal's real GDP grew {f(g_all[F])}% a year on average from {START} to {END}, {faster} than Sub-Saharan Africa ({f(g_all[SSF])}%), "
                 f"and it {pace} from {f(g_first[F])}% a year over {START}-{mid} to {f(g_second[F])}% over {mid}-{END}. "
                 f"Per person it was only {f(g_pc[F])}% a year, because the population grew about {f(pop_growth)}% a year."),
    "rubric_rows": ["2.1"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: growth_rank[k] for k in ("global", "global_n", "regional", "regional_n")},
             "year": f"{START}-{END}", "index": "Average real GDP growth"},
})

# ----------------------------------------------------------------------------
# 6. Senegal's macro ranks (table)
# ----------------------------------------------------------------------------
ppp_rank = c.rank_of(W[PPP][rank_year(PPP)], F)
end_growth_rank = c.rank_of(W[GROWTH][END], F)
rows = [
    ["GDP, billions of current US$", str(ry_usd), f(val(USD, F, ry_usd) / 1e9), f(val(USD, SSF, ry_usd) / 1e9),
     c.of(size_rank["global"], size_rank["global_n"]), c.of(size_rank["regional"], size_rank["regional_n"]), "largest"],
    ["GDP, PPP, billions of current international $", str(rank_year(PPP)), f(val(PPP, F, rank_year(PPP)) / 1e9),
     f(val(PPP, SSF, rank_year(PPP)) / 1e9), c.of(ppp_rank["global"], ppp_rank["global_n"]),
     c.of(ppp_rank["regional"], ppp_rank["regional_n"]), "largest"],
    ["GDP per capita, current US$", str(ry_pcu), f(val(PC_USD, F, ry_pcu), 0), f(val(PC_USD, SSF, ry_pcu), 0),
     c.of(pcu_rank["global"], pcu_rank["global_n"]), c.of(pcu_rank["regional"], pcu_rank["regional_n"]), "richest"],
    ["GDP per capita, PPP, current international $", str(ry_pcp), f(val(PC_PPP, F, ry_pcp), 0), f(val(PC_PPP, SSF, ry_pcp), 0),
     c.of(pcp_rank["global"], pcp_rank["global_n"]), c.of(pcp_rank["regional"], pcp_rank["regional_n"]), "richest"],
    [f"Real GDP growth, average % a year", f"{START}-{END}", f(g_all[F]), f(g_all[SSF]),
     c.of(growth_rank["global"], growth_rank["global_n"]), c.of(growth_rank["regional"], growth_rank["regional_n"]), "fastest"],
    [f"Real GDP per capita growth, average % a year", f"{START}-{END}", f(g_pc[F]), f(g_pc[SSF]),
     c.of(growth_pc_rank["global"], growth_pc_rank["global_n"]), c.of(growth_pc_rank["regional"], growth_pc_rank["regional_n"]), "fastest"],
    [f"Real GDP growth, %", str(END), f(val(GROWTH, F, END)), f(val(GROWTH, SSF, END)),
     c.of(end_growth_rank["global"], end_growth_rank["global_n"]), c.of(end_growth_rank["regional"], end_growth_rank["regional_n"]), "fastest"],
]
facts["ranks_table"] = {"ppp_rank": ppp_rank, "end_growth_rank": end_growth_rank, "rank_year_ppp": rank_year(PPP)}
c.write_chart({
    "id": "s2-macro-ranks",
    "title": "Senegal's size, income and growth: global and Sub-Saharan Africa ranks",
    "type": "table",
    "units": "as stated in each row, ranks with 1 = best as stated",
    "data": {"columns": ["Measure", "Year", "Senegal", "Sub-Saharan Africa (World Bank aggregate)",
                         "Global rank (of N)", "Sub-Saharan Africa rank (of N)", "Rank 1 means"],
             "rows": rows},
    "sources": [c.wdi_source(USD, "GDP, current US$"), c.wdi_source(PPP, "GDP, PPP"), c.wdi_source(PC_USD, "GDP per capita, current US$"),
                c.wdi_source(PC_PPP, "GDP per capita, PPP"), c.wdi_source(REAL, "GDP, constant 2015 US$"),
                c.wdi_source(REAL_PC, "GDP per capita, constant 2015 US$"), c.wdi_source(GROWTH, "GDP growth, annual %"), src_regions],
    "note": (f"N = economies with a value, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. "
             f"Levels are ranked in the latest year with near-complete coverage, because many economies have no {END} figure yet. "
             f"Average growth is compound growth of constant 2015 US$ GDP. Ties share the better rank."),
    "takeaway": (f"Senegal ranks {c.of(pcp_rank['regional'], pcp_rank['regional_n'])} in Sub-Saharan Africa on GDP per person at PPP "
                 f"({c.standing(pcp_rank['regional'], pcp_rank['regional_n'])} of the region) and "
                 f"{c.of(growth_rank['regional'], growth_rank['regional_n'])} on average real growth from {START} to {END} "
                 f"({c.standing(growth_rank['regional'], growth_rank['regional_n'])}). "
                 f"Worldwide it ranks {c.of(pcp_rank['global'], pcp_rank['global_n'])} on income per person."),
    "rubric_rows": ["2.1", "2.7", "G2"],
    "script": SCRIPT,
})

c.write_facts("macro", facts)
print("END", END, "START", START, "rank years", ry_usd, ry_pcu, ry_pcp)
print("size", size_rank, "pc_usd", pcu_rank, "pc_ppp", pcp_rank)
print("growth", growth_rank, growth_pc_rank, "end growth", end_growth_rank)
print("dips", dips)
print("cagr", g_all[F], g_all[SSF], g_pc[F], pop_growth, g_first[F], g_second[F])
