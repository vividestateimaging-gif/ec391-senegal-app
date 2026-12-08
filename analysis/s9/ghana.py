"""Ghana as the Dutch disease comparison: three charts that put Ghana's first oil years next to Senegal's.
s9-ghana-oil-exports (mineral fuels as a share of goods exports, BACI, in years from the first full year of oil),
s9-ghana-real-rate (IMF real and nominal effective exchange rates rebased to the first full year of oil) and
s9-ghana-before-after (the indicators before oil, in the first full year and in the next four years, both countries).
Ghana's oil start is read from data/clean/s9_case_timeline.csv, where timeline_facts.py has checked the World Bank quotes
against the saved files, and is then checked against the data (World Bank WDI oil rents and BACI fuel exports both jump
in that year) before it is used. Nothing about Ghana is typed here. Writes analysis/s9/facts/ghana.json.
Run after oil_arrival.py and peg.py (run_all.py does this). Run: .venv/bin/python analysis/s9/ghana.py
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402
from external_fiscal import GDP_BASIS  # noqa: E402  one wording of the GDP-basis footnote for every section 9 ratio chart

SCRIPT = "analysis/s9/ghana.py"
GHA = "GHA"
T_FROM = -6              # first event-time year on the line charts (six years before the first full year of oil)
BEFORE_N = 5             # years in the "before oil" average: the five years before the first-oil year
AFTER_N = 4              # years in the "next four years" average after the first full year
RENTS_THRESHOLD = 1.0    # % of GDP: the first year WDI oil rents exceed this must be Ghana's first full year of oil
JUMP_POINTS = 10.0       # the BACI fuel share must rise by at least this many points in that year
BREAK_POINTS = 3.0       # a one-year move of this size in a GDP share is reported as a series break
GOLD, COCOA, FUELS = "71", "18", "27"
GOLD_HS4 = "7108"        # gold, unwrought or semi-manufactured: the heading that must make up nearly all of Ghana's chapter 71
GOLD_MIN_SHARE = 90.0    # % of chapter 71: below this in any oil year the chart may not call chapter 71 gold
NOTE_MAX, TAKE_MAX = 1500, 600   # the site's limits on note and takeaway length (Gate 3)


def baci_by_chapter(iso: str) -> pd.DataFrame:
    """Exports in thousand US dollars by year (rows) and HS chapter (columns) from the BACI world table."""
    p = pd.read_parquet(c.CLEAN / "trade_world_hs2.parquet",
                        columns=["year", "exporter_iso3", "hs2", "export_value_kusd", "is_world_total"])
    d = p[(p["exporter_iso3"] == iso) & (~p["is_world_total"].astype(bool))]
    return d.pivot_table(index="year", columns="hs2", values="export_value_kusd", aggfunc="sum").fillna(0.0)


def fuel_shares(piv: pd.DataFrame) -> tuple[dict[int, float], dict[int, float], dict[int, float]]:
    tot = piv.sum(axis=1)
    f27 = piv[FUELS] if FUELS in piv.columns else pd.Series(0.0, index=piv.index)
    share = {int(y): float(f27[y] / tot[y] * 100) for y in piv.index}
    nonfuel_bn = {int(y): float((tot[y] - f27[y]) / 1e6) for y in piv.index}
    total_bn = {int(y): float(tot[y] / 1e6) for y in piv.index}
    return share, nonfuel_bn, total_bn


def gold_in_chapter71(iso: str) -> dict[int, float]:
    """Gold (HS 7108) as a share of chapter 71 exports by year, from the BACI world HS4 table, so the chart may call
    chapter 71 gold only if the data say so."""
    p = pd.read_parquet(c.CLEAN / "trade_world_hs4.parquet",
                        columns=["year", "exporter_iso3", "hs2", "hs4", "export_value_kusd", "is_world_total"])
    d = p[(p["exporter_iso3"] == iso) & (~p["is_world_total"].astype(bool)) & (p["hs2"].astype(str).str.zfill(2) == GOLD)]
    tot = d.groupby("year")["export_value_kusd"].sum()
    gold = d[d["hs4"].astype(str).str.zfill(4) == GOLD_HS4].groupby("year")["export_value_kusd"].sum()
    return {int(y): float(gold.get(y, 0.0) / tot[y] * 100) for y in tot.index if tot[y] > 0}


def src_baci_both() -> dict:
    """BACI as the source for both exporters (common.src_baci names Senegal alone)."""
    return c.source("data/raw/baci/BACI_HS02_V202601.zip",
                    "CEPII BACI HS02 V202601 (2002-2024), Ghana and Senegal as exporters, values FOB in current US dollars")


def check_len(cid: str, note: str, take: str) -> None:
    if len(note) > NOTE_MAX:
        raise ValueError(f"{cid}: note is {len(note)} characters, the limit is {NOTE_MAX}")
    if len(take) > TAKE_MAX:
        raise ValueError(f"{cid}: takeaway is {len(take)} characters, the limit is {TAKE_MAX}")


def imf_dict(indicator: str, iso: str) -> dict[int, float]:
    s = c.imf_series(indicator)
    return {int(y): float(v) for y, v in s.loc[iso].dropna().items()} if iso in s.index else {}


def wdi_dict(code: str, iso: str) -> dict[int, float]:
    s = c.wdi_case(code)
    return {int(y): float(v) for y, v in s.loc[iso].dropna().items()} if iso in s.index else {}


def mean_available(values: dict, years: list[int]) -> tuple[float | None, list[int]]:
    """Average over the years of the window that have a value, and those years."""
    have = [y for y in years if values.get(y) is not None and values.get(y) == values.get(y)]
    if not have:
        return None, []
    return sum(float(values[y]) for y in have) / len(have), have


def event_xy(values: dict, full: int, t0: int, t1: int) -> tuple[list[int], list]:
    xs = list(range(t0, t1 + 1))
    ys = []
    for t in xs:
        v = values.get(full + t)
        ys.append(None if v is None or v != v else float(v))
    return xs, ys


def rebase(values: dict[int, float], base_year: int) -> dict[int, float]:
    return {y: v / values[base_year] * 100 for y, v in values.items()}


def main() -> None:
    f = c.fmt
    names = c.names()
    gh, sn = names[GHA], names[c.FOCUS]

    # ---- anchors: the first full year of oil in each country ----------------------------------------------------------
    gha_full = int(c.timeline_field("ghana_oil_start_2011", "date"))
    gha_start = gha_full - 1
    plan_quote = c.timeline_field("ghana_first_oil_plan_2010", "quote")
    if f"late {gha_start}" not in plan_quote:
        raise ValueError(f"the World Bank project document quote does not name late {gha_start}: {plan_quote!r}")
    sen_full, sen_start = c.FIRST_FULL_OIL_YEAR, c.OIL_YEAR
    if sen_full != sen_start + 1 or int(c.timeline_field("growth_2025_first_full_year", "date")) != sen_full:
        raise ValueError("Senegal's first full year of oil must be the year after first oil and match the IMF's checked quote")
    g_before = list(range(gha_start - BEFORE_N, gha_start))
    g_after = list(range(gha_full + 1, gha_full + 1 + AFTER_N))
    s_before = list(range(sen_start - BEFORE_N, sen_start))
    five = g_after[-1]   # the last of Ghana's first five oil years

    # ---- the data must agree with the World Bank's year before it is used ----------------------------------------------
    rents_g, rents_s = wdi_dict("NY.GDP.PETR.RT.ZS", GHA), wdi_dict("NY.GDP.PETR.RT.ZS", c.FOCUS)
    first_rents = min(y for y, v in rents_g.items() if v > RENTS_THRESHOLD)
    if first_rents != gha_full:
        raise ValueError(f"WDI oil rents for Ghana first exceed {RENTS_THRESHOLD}% of GDP in {first_rents}, not {gha_full}")
    piv_g, piv_s = baci_by_chapter(GHA), baci_by_chapter(c.FOCUS)
    share_g, nonfuel_g, total_g = fuel_shares(piv_g)
    share_s, nonfuel_s, total_s = fuel_shares(piv_s)
    if share_g[gha_full] - share_g[gha_start] < JUMP_POINTS:
        raise ValueError(f"BACI fuel share of Ghana's exports rose only {share_g[gha_full] - share_g[gha_start]:.1f} points in {gha_full}")
    last_baci = max(share_g)

    # Senegal's first full year comes from its own customs report (not yet in BACI), read from the oil arrival facts. The
    # BACI first-oil year in this world table must equal the one computed from Senegal's own HS6 table.
    oil = c.read_facts("oil_arrival")
    ct_full = oil["comtrade"][str(sen_full)]
    if "fuel_pct" not in ct_full:
        raise ValueError(f"oil_arrival facts have no all-fuels share for Senegal's own {sen_full} report")
    if abs(oil["baci"][str(sen_start)]["fuel_pct"] - share_s[sen_start]) > 0.05:
        raise ValueError("the two BACI files disagree on Senegal's fuel share in the first-oil year")
    share_s_all = dict(share_s)
    share_s_all[sen_full] = float(ct_full["fuel_pct"])
    nonfuel_s_all = dict(nonfuel_s)
    nonfuel_s_all[sen_full] = float(ct_full["total_bn"]) * (1 - float(ct_full["fuel_pct"]) / 100)

    # Ghana's largest export chapter in each oil year (gold, fuels or cocoa), and the WDI cross-check of the first-year share
    oil_years_g = list(range(gha_full, last_baci + 1))
    top1 = {y: str(piv_g.loc[y].idxmax()) for y in oil_years_g}
    n_gold_top = sum(1 for y in oil_years_g if top1[y] == GOLD)
    n_fuel_top = sum(1 for y in oil_years_g if top1[y] == FUELS)
    n_cocoa_top = sum(1 for y in oil_years_g if top1[y] == COCOA)
    if n_gold_top + n_fuel_top + n_cocoa_top != len(oil_years_g):
        raise ValueError(f"an export chapter other than gold, fuels or cocoa led Ghana's exports in some year: {top1}")
    # Chapter 71 may be called gold only if gold (HS 7108) is nearly all of it in every oil year (checked in the HS4 table)
    gold71 = gold_in_chapter71(GHA)
    gold_min = min(gold71[y] for y in oil_years_g)
    if gold_min < GOLD_MIN_SHARE:
        raise ValueError(f"gold (HS {GOLD_HS4}) is only {gold_min:.1f}% of Ghana's chapter 71 exports in some oil year, so the chart may not call it gold")
    # Gold plus cocoa as a share of Ghana's exports other than fuels: the growth of those exports rests on other commodities
    gc_share = {int(y): float((piv_g.loc[y, GOLD] + piv_g.loc[y, COCOA]) / (piv_g.loc[y].sum() - piv_g.loc[y, FUELS]) * 100) for y in piv_g.index}
    gc_range = (min(gc_share[y] for y in oil_years_g), max(gc_share[y] for y in oil_years_g))
    top_text = (f"Gold (HS {GOLD_HS4}, at least {f(gold_min)}% of chapter 71 in every oil year) stayed Ghana's largest export chapter in "
                f"{n_gold_top} of the {len(oil_years_g)} years from {gha_full} to {last_baci}"
                + (f", fuels in {n_fuel_top}" if n_fuel_top else ", fuels in none of them")
                + (f" and cocoa (chapter 18) in {n_cocoa_top}" if n_cocoa_top else ""))
    wdi_fuel_g = wdi_dict("TX.VAL.FUEL.ZS.UN", GHA)
    share_range = (min(share_g[y] for y in oil_years_g), max(share_g[y] for y in oil_years_g))
    nf_before_g, _ = mean_available(nonfuel_g, g_before)
    nf_after_g, _ = mean_available(nonfuel_g, g_after)

    # ---- chart 1: the oil share of exports in event time --------------------------------------------------------------
    xg, yg = event_xy(share_g, gha_full, T_FROM, last_baci - gha_full)
    xs, ys = event_xy(share_s_all, sen_full, T_FROM, 0)
    x_label = f"Years from the first full year of oil (0 = {gha_full} for {gh}, {sen_full} for {sn})"
    start_quote = c.timeline_field("ghana_oil_start_2011", "quote")
    note1 = (f"Mineral fuels are HS chapter 27 (crude oil, refined products and petroleum gas) as a share of each country's goods exports "
             f"in CEPII BACI, partner-reconciled, FOB. The x axis counts years from the first full year of oil: {gha_full} for {gh}, in the "
             f"World Bank's words '{start_quote.split(', ', 1)[1]}' (3rd Ghana Economic Update, 2018), and {sen_full} for {sn}, "
             f"the year the IMF says oil production entered its first full year. {gh}'s line runs from {gha_full + T_FROM} to {last_baci} "
             f"and {sn}'s from {sen_full + T_FROM} to {sen_full}, whose last point is {sn}'s own {sen_full} customs report to UN Comtrade, "
             f"not yet in BACI. The data agree with the World Bank's year: {gh}'s share went from {f(share_g[gha_start])}% in {gha_start} "
             f"to {f(share_g[gha_full])}% in {gha_full}, and World Bank WDI oil rents from {f(rents_g[gha_start])}% to {f(rents_g[gha_full])}% "
             f"of GDP. {sn}'s share was {f(share_s[sen_start - 1])}% in {sen_start - 1}, {f(share_s[sen_start])}% in {sen_start} and "
             f"{f(share_s_all[sen_full])}% in {sen_full}. Its pre-oil level is not zero because the Dakar refinery exports refined products. "
             f"WDI's fuel share, from each country's own report, puts {gh}'s {gha_full} share at {f(wdi_fuel_g[gha_full])}%, above BACI's, "
             f"so the size of the jump depends on the source, not its timing. {top_text}, and gold plus cocoa were {f(gc_range[0])}% to "
             f"{f(gc_range[1])}% of its exports other than fuels, so those exports grew on other commodities, not manufactures: "
             f"{f(nf_before_g)} billion US dollars a year in {g_before[0]}-{g_before[-1]} and {f(nf_after_g)} billion in {g_after[0]}-{g_after[-1]}.")
    if nf_after_g <= nf_before_g:
        raise ValueError("the takeaway says Ghana's exports other than fuels grew after oil, and the data no longer show that")
    take1 = (f"{gh}'s first full year of oil, {gha_full}, lifted mineral fuels from {f(share_g[gha_start])}% to {f(share_g[gha_full])}% of its "
             f"goods exports on BACI, and the share then stayed between {f(share_range[0])}% and {f(share_range[1])}% for {len(oil_years_g)} "
             f"years. Gold stayed its largest export in {n_gold_top} of those years, and its exports other than fuels grew from {f(nf_before_g)} "
             f"billion US dollars a year before oil to {f(nf_after_g)} billion in {g_after[0]}-{g_after[-1]}, mostly gold and cocoa. {sn}'s first "
             f"full year, {sen_full}, lifted the share to {f(share_s_all[sen_full])}% from {f(share_s[sen_start - 1])}% before oil. Ghana's path "
             f"says the oil share settles rather than climbs, so the question for Senegal is what happens to everything else.")
    check_len("s9-ghana-oil-exports", note1, take1)
    c.write_chart({
        "id": "s9-ghana-oil-exports",
        "title": f"Ghana as a rough guide: mineral fuels as a share of goods exports, years from the first full year of oil",
        "subtitle": f"BACI, HS chapter 27, percent of goods exports. {gh} {gha_full + T_FROM}-{last_baci}, {sn} {sen_full + T_FROM}-{sen_full}",
        "type": "line", "x_label": x_label, "y_label": "Mineral fuels (HS chapter 27), percent of goods exports",
        "units": "percent of goods exports",
        "data": {"series": [
            {"name": f"{gh} (BACI)", "iso3": GHA, "x": xg, "y": yg},
            {"name": f"{sn} (BACI to {last_baci}, Senegal's own report for {sen_full})", "iso3": c.FOCUS, "x": xs, "y": ys},
        ]},
        "sources": [src_baci_both(), c.src_comtrade(sen_full, "exports by HS chapter, the first full year of oil"),
                    c.src_wdi_t18("NY.GDP.PETR.RT.ZS", "oil rents, % of GDP, the data check of Ghana's first full year"),
                    c.src_wdi_t18("TX.VAL.FUEL.ZS.UN", "fuel exports, % of merchandise exports, cross-check"),
                    c.source("data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf",
                             "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF page 13: 2011 as the year Ghana started oil production in commercial quantities (quote checked by script)"),
                    c.source("data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf",
                             "World Bank, Project Information Document 58200 (Nov 2010), PDF page 2: Jubilee first phase to start in late 2010 (quote checked by script)")],
        "note": note1, "takeaway": take1, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    # ---- chart 2: effective exchange rates rebased to the first full year of oil -----------------------------------------
    reer_g, neer_g = imf_dict("EREER", GHA), imf_dict("ENEER", GHA)
    reer_s, neer_s = imf_dict("EREER", c.FOCUS), imf_dict("ENEER", c.FOCUS)
    infl_g, infl_s = imf_dict("PCPIPCH", GHA), imf_dict("PCPIPCH", c.FOCUS)
    last_imf = max(reer_g)
    rb = {"reer_g": rebase(reer_g, gha_full), "neer_g": rebase(neer_g, gha_full),
          "reer_s": rebase(reer_s, sen_full), "neer_s": rebase(neer_s, sen_full)}
    chg_reer_g = (reer_g[five] / reer_g[gha_start] - 1) * 100
    chg_neer_g = (neer_g[five] / neer_g[gha_start] - 1) * 100
    infl_g_oil, _ = mean_available(infl_g, [gha_full] + g_after)
    infl_g_before, _ = mean_available(infl_g, g_before)
    reer_g_last_move = (reer_g[last_imf] / reer_g[last_imf - 1] - 1) * 100
    peg = c.read_facts("peg")
    sen_chg = peg["changes"]
    sen_bilateral_word = "below" if sen_chg["bilateral_oil_pct"] < 0 else "above"
    flex_quote = c.timeline_field("ghana_flexible_rate_wb_2018", "quote")
    cedi_2024 = c.timeline_field("cedi_2024_bceao", "value")
    note2 = (f"IMF real and nominal effective exchange rates (Africa Regional Economic Outlook, annual, trade-weighted), each rebased so "
             f"that the first full year of oil equals 100: {gha_full} for {gh} and {sen_full} for {sn}. A rise means the country got more "
             f"expensive relative to its partners. In the IMF's own units (2010 = 100) {gh}'s real rate was {f(reer_g[gha_start])} in {gha_start} "
             f"and {f(reer_g[five])} in {five} ({c.signed(chg_reer_g)}%), its nominal rate {f(neer_g[gha_start])} and {f(neer_g[five])} "
             f"({c.signed(chg_neer_g)}%), and its inflation averaged {f(infl_g_oil)}% a year in {gha_full}-{five} after {f(infl_g_before)}% in "
             f"{g_before[0]}-{g_before[-1]} (IMF World Economic Outlook). The World Bank wrote in 2018 of '{flex_quote}' (3rd Ghana Economic "
             f"Update, PDF page 26). The cedi still moves: BCEAO reports the CFA franc up {cedi_2024}% against it over 2024, and {gh}'s real "
             f"rate moved {c.signed(reer_g_last_move)}% in {last_imf}. {sn}'s real effective rate rose {f(sen_chg['reer_pct'])}% from "
             f"{peg['reer_from']} to {c.LAST_YEAR} and its nominal rate {f(sen_chg['neer_pct'])}%, through the euro and partner currencies, "
             f"while its bilateral real rate against the euro area is {f(abs(sen_chg['bilateral_oil_pct']))}% {sen_bilateral_word} its "
             f"{c.PRE_OIL_YEAR} level (chart s9-rer-under-peg). The weights behind the IMF indexes are not in the file.")
    take2 = (f"A flexible exchange rate did not give {gh} the textbook real appreciation. In its first five oil years, {gha_start} to {five}, the "
             f"cedi's nominal effective rate fell {f(abs(chg_neer_g))}% and the real effective rate {f(abs(chg_reer_g))}%, because the cedi fell "
             f"by more than {gh}'s prices rose relative to its partners' (inflation averaged {f(infl_g_oil)}% a year). {sn} cannot depreciate, so "
             f"a real appreciation would have to come through prices. So far it has come only through the euro and partner currencies: its real "
             f"effective rate is {f(sen_chg['reer_pct'])}% above its {peg['reer_from']} level, and its bilateral rate against the euro area is "
             f"{sen_bilateral_word} its pre-oil level.")
    if chg_neer_g >= 0 or chg_reer_g >= 0:
        raise ValueError("the takeaway says both of Ghana's effective rates fell over its first five oil years, and the data no longer show that")
    if abs(chg_neer_g) <= abs(chg_reer_g):
        raise ValueError("the takeaway says the cedi fell by more than Ghana's relative prices rose (nominal fall larger than the real fall), and the data no longer show that")
    check_len("s9-ghana-real-rate", note2, take2)
    c.write_chart({
        "id": "s9-ghana-real-rate",
        "title": f"No peg, no real appreciation either: effective exchange rates of {gh} and {sn}, years from the first full year of oil",
        "subtitle": f"IMF real and nominal effective rates, rebased to the first full year of oil = 100 ({gha_full} for {gh}, {sen_full} for {sn})",
        "type": "line", "x_label": x_label, "y_label": "Index, first full year of oil = 100 (up = more expensive abroad)",
        "units": "index, first full year of oil = 100",
        "data": {"series": [
            {"name": f"{gh}, real effective exchange rate (IMF)", "iso3": GHA, **dict(zip(("x", "y"), event_xy(rb["reer_g"], gha_full, T_FROM, last_imf - gha_full)))},
            {"name": f"{gh}, nominal effective exchange rate (IMF)", "iso3": GHA, "dash": "dot", **dict(zip(("x", "y"), event_xy(rb["neer_g"], gha_full, T_FROM, last_imf - gha_full)))},
            {"name": f"{sn}, real effective exchange rate (IMF)", "iso3": c.FOCUS, **dict(zip(("x", "y"), event_xy(rb["reer_s"], sen_full, T_FROM, 0)))},
            {"name": f"{sn}, nominal effective exchange rate (IMF)", "iso3": c.FOCUS, "dash": "dot", **dict(zip(("x", "y"), event_xy(rb["neer_s"], sen_full, T_FROM, 0)))},
        ]},
        "sources": [c.src_imf("EREER", "real effective exchange rate, 2010 = 100, Ghana and Senegal"),
                    c.src_imf("ENEER", "nominal effective exchange rate, 2010 = 100, Ghana and Senegal"),
                    c.src_imf("PCPIPCH", "inflation, average consumer prices"),
                    c.source("data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf",
                             "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF page 26: Ghana's flexible exchange rate regime and the cedi's 2014 and 2015 depreciations (quote checked by script)"),
                    c.source("data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf",
                             "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, PDF page 20: the CFA franc against the Ghanaian cedi in 2024 (quote checked by script)")],
        "note": note2, "takeaway": take2, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    # ---- chart 3: before, first full year, next four years --------------------------------------------------------------
    rev_g, rev_s = imf_dict("GGRXG_GDP", GHA), imf_dict("GGRXG_GDP", c.FOCUS)
    bal_g, bal_s = imf_dict("GGXCNL_NGDP", GHA), imf_dict("GGXCNL_NGDP", c.FOCUS)
    debt_g, debt_s = imf_dict("GGXWDG_NGDP", GHA), imf_dict("GGXWDG_NGDP", c.FOCUS)
    ca_g, ca_s = imf_dict("BCA_NGDPD", GHA), imf_dict("BCA_NGDPD", c.FOCUS)
    nonoil_g, nonoil_s = imf_dict("NGDPXO_RPCH", GHA), imf_dict("NGDPXO_RPCH", c.FOCUS)
    man_g, man_s = wdi_dict("NV.IND.MANF.ZS", GHA), wdi_dict("NV.IND.MANF.ZS", c.FOCUS)
    agr_g, agr_s = wdi_dict("NV.AGR.TOTL.ZS", GHA), wdi_dict("NV.AGR.TOTL.ZS", c.FOCUS)
    # Ghana's manufacturing share has a one-year jump that no economy produces (a series break), found from the data
    moves = {y: man_g[y] - man_g[y - 1] for y in man_g if y - 1 in man_g and y >= g_before[0]}
    break_year = max(moves, key=lambda y: abs(moves[y]))
    break_text = (f" (Ghana's series breaks between {break_year - 1} and {break_year})" if abs(moves[break_year]) >= BREAK_POINTS else "")

    def cell(values: dict, years: list[int], nd: int = 1) -> str:
        """Average over the window, naming the years used when some are missing."""
        m, have = mean_available(values, years)
        if m is None:
            return "n/a"
        if have != years:
            return f"{f(m, nd)} ({have[0]} to {have[-1]} only)"
        return f(m, nd)

    def row(label: str, g: dict, s: dict, nd: int = 1) -> list[str]:
        return [label, cell(g, g_before, nd), cell(g, [gha_full], nd), cell(g, g_after, nd), cell(s, s_before, nd), cell(s, [sen_full], nd)]

    own = f"BACI, Senegal's own report for {sen_full}"
    rows = [
        row(f"Mineral fuels (HS 27), % of goods exports. {own}", share_g, share_s_all),
        row(f"Exports other than mineral fuels, billion US dollars. {own}", nonfuel_g, nonfuel_s_all),
        row("Oil rents, % of GDP. World Bank WDI, series ends 2021", rents_g, rents_s),
        row("Government revenue excluding grants, % of GDP. IMF Africa Regional Economic Outlook", rev_g, rev_s),
        row("Overall fiscal balance, % of GDP. IMF World Economic Outlook", bal_g, bal_s),
        row("General government gross debt, % of GDP. IMF World Economic Outlook", debt_g, debt_s),
        row("Current account balance, % of GDP. IMF World Economic Outlook", ca_g, ca_s),
        row("Inflation, average consumer prices, %. IMF World Economic Outlook", infl_g, infl_s),
        row("Real effective exchange rate, 2010 = 100. IMF Africa Regional Economic Outlook", reer_g, reer_s),
        row("Nominal effective exchange rate, 2010 = 100. IMF Africa Regional Economic Outlook", neer_g, neer_s),
        row("Real non-oil GDP growth, % a year. IMF Africa Regional Economic Outlook", nonoil_g, nonoil_s),
        row(f"Manufacturing, % of GDP. World Bank WDI{break_text}", man_g, man_s),
        row("Agriculture, forestry and fishing, % of GDP. World Bank WDI", agr_g, agr_s),
    ]
    columns = ["Indicator", f"{gh} {g_before[0]}-{g_before[-1]} (before oil)", f"{gh} {gha_full} (first full year)",
               f"{gh} {g_after[0]}-{g_after[-1]} (next four years)", f"{sn} {s_before[0]}-{s_before[-1]} (before oil)",
               f"{sn} {sen_full} (first full year)"]
    rev_jump_g = rev_g[gha_full] - rev_g[gha_start]
    nonoil_after_g, _ = mean_available(nonoil_g, g_after)
    nonoil_before_g, _ = mean_available(nonoil_g, g_before)
    rev_before_s, _ = mean_available(rev_s, s_before)
    dd_quote = c.timeline_field("ghana_dutch_disease_wb_2018", "quote")
    curse_quote = c.timeline_field("ghana_resource_curse_wb_2024", "quote")
    debt_peak_year = max((y for y in debt_g if y <= c.LAST_YEAR), key=lambda y: debt_g[y])
    note3 = (f"Each cell is the value in that year or the average over the window. Before oil means the five years before the first-oil year "
             f"({g_before[0]}-{g_before[-1]} for {gh}, whose first oil the World Bank's November 2010 project document expected in late {gha_start}, and "
             f"{s_before[0]}-{s_before[-1]} for {sn}, whose first oil BCEAO dates to June {sen_start}). The first full year is {gha_full} for {gh} and "
             f"{sen_full} for {sn}. Sources are named in each row. {GDP_BASIS}: the IMF ratios are the IMF's own, on its own GDP, as on the debt, "
             f"fiscal and current account charts. {gh}'s manufacturing share in WDI jumps from {f(man_g[break_year - 1])}% in {break_year - 1} to "
             f"{f(man_g[break_year])}% in {break_year}, a change no economy produces in a year (a series break), so its before and after levels "
             f"are not comparable. The World Bank's 2018 "
             f"update on Ghana says of the farm sector's weakness after {gha_full}: '{dd_quote}'. Its June 2024 update on Senegal, written days before "
             f"first oil, says '{curse_quote}'. On the WEO series {gh}'s debt ratio peaked at {f(debt_g[debt_peak_year])}% of GDP in {debt_peak_year} "
             f"and was {f(debt_g[c.LAST_YEAR])}% in {c.LAST_YEAR}. The file does not say why it fell.")
    take3 = (f"In {gh}'s first full oil year revenue rose {f(rev_jump_g)} points of GDP, and debt then climbed from {f(debt_g[gha_start], 0)}% of GDP in "
             f"{gha_start} to {f(debt_g[five], 0)}% in {five}, while non-oil growth slowed to {f(nonoil_after_g)}% a year in {g_after[0]}-{g_after[-1]} "
             f"from {f(nonoil_before_g)}% before oil, with no lasting real appreciation. {sn}'s first full year shows the export and current account "
             f"swing, revenue of {f(rev_s[sen_full])}% of GDP against {f(rev_before_s)}% before oil, with oil revenue still unpublished, and debt "
             f"already at {f(debt_s[sen_full], 0)}%. Ghana's path points to the budget as the thing to watch, which is where Senegal's risk already sits.")
    if rev_jump_g <= 0 or debt_g[five] <= debt_g[gha_start] or nonoil_after_g >= nonoil_before_g:
        raise ValueError("the takeaway describes a revenue jump, a debt build-up and a non-oil slowdown in Ghana, and the data no longer show them")
    check_len("s9-ghana-before-after", note3, take3)
    c.write_chart({
        "id": "s9-ghana-before-after",
        "title": f"Ghana's first oil years next to Senegal's: before oil, the first full year and the next four years",
        "subtitle": f"{gh} around {gha_full}, {sn} around {sen_full}. BACI, World Bank WDI, IMF WEO and Africa REO",
        "type": "table", "units": "mixed, stated in each row",
        "data": {"columns": columns, "rows": rows},
        "sources": [src_baci_both(), c.src_comtrade(sen_full, "exports by HS chapter"),
                    c.src_wdi_t18("NY.GDP.PETR.RT.ZS", "oil rents, % of GDP"), c.src_wdi_t18("NV.IND.MANF.ZS", "manufacturing value added, % of GDP"),
                    c.src_wdi_t18("NV.AGR.TOTL.ZS", "agriculture, forestry and fishing value added, % of GDP"),
                    c.src_imf("GGRXG_GDP", "revenue excluding grants"), c.src_imf("GGXCNL_NGDP", "overall fiscal balance"),
                    c.src_imf("GGXWDG_NGDP", "general government gross debt"), c.src_imf("BCA_NGDPD", "current account balance"),
                    c.src_imf("PCPIPCH", "inflation"), c.src_imf("EREER", "real effective exchange rate"), c.src_imf("ENEER", "nominal effective exchange rate"),
                    c.src_imf("NGDPXO_RPCH", "real non-oil GDP growth"),
                    c.source("data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf",
                             "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF pages 13 and 18: the 2011 start and the early sign of Dutch disease (quotes checked by script)"),
                    c.source("data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf",
                             "World Bank, Project Information Document 58200 (Nov 2010), PDF page 2: first oil expected in late 2010 (quote checked by script)"),
                    c.source("data/raw/worldbank/T1.6/wb_seu_2024_06.pdf",
                             "World Bank, Senegal Economic Update (June 2024), PDF page 21: Ghana's fiscal challenges from spending and borrowing on expected oil revenues (quote checked by script)")],
        "note": note3, "takeaway": take3, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    c.write_facts("ghana", {
        "gha_full": gha_full, "gha_start": gha_start, "sen_full": sen_full, "sen_start": sen_start,
        "windows": {"ghana_before": [g_before[0], g_before[-1]], "ghana_after": [g_after[0], g_after[-1]],
                    "senegal_before": [s_before[0], s_before[-1]], "five": five},
        "fuel_share_baci": {"GHA": share_g, "SEN": share_s_all}, "nonfuel_bn": {"GHA": nonfuel_g, "SEN": nonfuel_s_all},
        "oil_rents_gha": rents_g, "wdi_fuel_share_gha_first_full_year": wdi_fuel_g[gha_full],
        "share_range_gha_oil_years": list(share_range),
        "largest_chapter_years_gha": {"gold": n_gold_top, "fuels": n_fuel_top, "cocoa": n_cocoa_top, "n_years": len(oil_years_g)},
        "gold_share_of_chapter71_gha": gold71, "gold_min_share_of_chapter71_oil_years": gold_min,
        "gold_cocoa_share_of_nonfuel_gha": gc_share, "gold_cocoa_range_oil_years": list(gc_range),
        "nonfuel_before_after_gha": [nf_before_g, nf_after_g],
        "reer": {"GHA": reer_g, "SEN": reer_s}, "neer": {"GHA": neer_g, "SEN": neer_s}, "rebased": rb,
        "chg_reer_gha_first_five": chg_reer_g, "chg_neer_gha_first_five": chg_neer_g,
        "infl_gha_oil_years": infl_g_oil, "infl_gha_before": infl_g_before, "reer_gha_last_move": reer_g_last_move,
        "cedi_2024_bceao_pct": float(cedi_2024), "rev_jump_gha": rev_jump_g,
        "debt_gha": {gha_start: debt_g[gha_start], five: debt_g[five], c.LAST_YEAR: debt_g[c.LAST_YEAR]},
        "nonoil_gha_before_after": [nonoil_before_g, nonoil_after_g], "rev_sen_before_full": [rev_before_s, rev_s[sen_full]],
        "break_year_gha_manufacturing": break_year, "table": {"columns": columns, "rows": rows},
    })
    print("s9-ghana-oil-exports, s9-ghana-real-rate, s9-ghana-before-after written")


if __name__ == "__main__":
    main()
