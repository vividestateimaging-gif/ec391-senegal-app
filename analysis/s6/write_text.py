"""Write analysis/s6/takeaways.md (rubric rows 6.1 to 6.7) from the section 6 facts and charts.

Every number comes from analysis/s6/facts/*.json or charts/s6-*.json, which the other scripts in this folder compute
from data/clean/. Chart takeaways are quoted as they are, so the text and the charts cannot disagree. Class links are
read from config/class_links.json. Run after the build scripts (run_all.py does this).
Run: .venv/bin/python analysis/s6/write_text.py
"""
from __future__ import annotations

import json

import common as c
import exclusions as ex
import sectors as sx

f = c.fmt
OUT = c.OUT / "takeaways.md"
inf, ins, src, sec = (c.read_facts(n) for n in ("inflows", "instruments", "sources", "sectors"))
gf, out, rk = (c.read_facts(n) for n in ("greenfield", "outward", "ranks"))
NAMES = c.names()
PEERS = c.peer_isos()[1:]


def chart(cid: str) -> dict:
    with open(c.CHARTS / f"{cid}.json", encoding="utf-8") as fh:
        return json.load(fh)


def tk(cid: str) -> str:
    return chart(cid)["takeaway"]


def rt(r: dict) -> str:
    return c.rank_text(r)


LF, PK, PR = str(inf["last_final"]), str(inf["peak_year"]), str(inf["prelim_year"])
A0, A1 = inf["avg_final_years"]
P0, P1 = inf["avg_prelim_years"]
R = inf["ranks"]
E0, E1 = inf["pre_window"]

# ---------------------------------------------------------------- 6.1
row61 = (f"**FDI inflows into Senegal averaged {f(inf['pre_mean'])}% of GDP a year in {E0}-{E1}, rose to a peak of "
         f"{f(inf['sen'][PK])}% in {PK} and were {f(inf['sen'][LF])}% in {LF}, against {f(inf['ssa_avg_final'])}% for "
         f"Sub-Saharan Africa over {A0}-{A1}. In {LF} Senegal ranked {rt(R[LF]['rule'])} on inflows relative to GDP "
         f"(1 = highest).** "
         f"For all economies, with no exclusions, it ranked {rt(R[LF]['all'])}. In {PK} it ranked {rt(R[PK]['rule'])}. "
         f"On the {A0}-{A1} average ({f(inf['avg_final'][c.FOCUS])}% of GDP) it ranks {rt(R['avg_final']['rule'])}. "
         f"Peers over {A0}-{A1}: {c.names_list([NAMES[p] + ' ' + f(inf['avg_final'][p]) + '%' for p in PEERS])}. "
         f"The {PR} value is preliminary and unexplained: {f(inf['sen_usd_m'][PR])} million US dollars, "
         f"{f(inf['sen'][PR], 2)}% of GDP, which would rank {rt(R[PR]['rule'])}. The IMF's Regional Economic Outlook "
         f"puts {PR} net FDI at {f(inf['imf_net_fdi_pct'][PR])}% of GDP instead. With the preliminary year the "
         f"{P0}-{P1} average is {f(inf['avg_prelim'][c.FOCUS])}% and ranks {rt(R['avg_prelim']['rule'])}. "
         f"Most of the rise was intercompany debt. {tk('s6-inflows-by-instrument')} Detail: {tk('s6-inflows-usd')}")
charts61 = "s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions"

# ---------------------------------------------------------------- 6.2
top = src["official_top"]
row62 = (f"**{tk('s6-stock-by-source')}** "
         f"The stock is large for Senegal's size. {tk('s6-inward-stock-gdp')} "
         f"{tk('s6-stock-source-trend')} "
         f"These are immediate investors, not ultimate owners. UNCTAD names {c.names_list([c.nm(k) for k in src['hubs_in_official']])} "
         f"as investment hubs, and they hold {f(src['hub_share_official'])}% of the stock in Senegal's {src['official_year']} "
         f"report, so part of it belongs to firms based elsewhere. {tk('s6-stock-source-mirror')} "
         f"Senegal's reports skip {c.years_text([y for y in range(src['official_years'][0], src['official_year'] + 1) if y not in src['official_years']])} "
         f"and stop at {src['official_year']}, so no official split exists for later years.")
charts62 = "s6-stock-by-source, s6-stock-source-trend, s6-stock-source-mirror, s6-inward-stock-gdp, s6-rank-table"

# ---------------------------------------------------------------- 6.3
secs = sec["sectors"]
wa = sec["waemu"]
srch = sec["searched"]
SY = str(sec["year"])
WA0, WA1 = wa["years"][0], wa["years"][-1]   # WAEMU stock years (W0, W1 below are the greenfield window)
n_txt, n_pic = sec["text_sectors"], sec["picture_sectors"]
row63 = (f"**No source publishes Senegal's FDI stock by sector. We searched {srch['text']}.** "
         f"Two partial answers exist, both from BCEAO. First, for Senegal, the {SY} FDI debt inflows (intercompany loans, "
         f"{f(sec['debt_share_of_gross'])}% of gross FDI inflows) split across {c.num_word(sec['n_sectors'])} sectors: "
         f"{c.names_list([s['sector'].lower() + ' ' + f(s['share']) + '%' for s in secs])}. BCEAO's text calls the "
         f"{c.num_word(len(n_txt))} largest net FDI flows, but with {sx.short_list(n_pic)} they add up to the debt total, so "
         f"the shares are of debt inflows. Second, BCEAO splits the inward FDI stock by sector only for the WAEMU bloc as "
         f"a whole. {tk('s6-waemu-stock-by-sector')} "
         f"BCEAO's yearly reports for Senegal add words, not numbers: gold and oil subsidiaries "
         f"({c.cite('bceao2019_debt_gold_oil')}), oil and gas projects ({c.cite('bceao2020_summary')}, and "
         f"{c.cite('bceao2021_summary')}), and banks, hotels and mining ({c.cite('bceao2022_text')}). "
         f"Detail: {tk('s6-flows-by-sector')}")
charts63 = "s6-flows-by-sector, s6-waemu-stock-by-sector, s6-fdi-motives"

# ---------------------------------------------------------------- 6.4
g = gf["table"][c.FOCUS]
W0, W1 = gf["window"]
row64 = (f"**Greenfield dominates. Over {W0}-{W1}, {f(g['gf_n'], 0)} announced greenfield projects worth "
         f"{c.bn(g['gf_v'])} billion US dollars chose Senegal, against {f(g['ma_n'], 0)} net cross-border acquisitions worth "
         f"{c.bn(g['ma_v'])} billion. Announced greenfield value was {f(g['gf_pct_gdp'])}% of GDP and ranks "
         f"{rt(gf['rank']['rule'])}.** "
         f"Peers over the same years: "
         f"{c.names_list([NAMES[p] + ' ' + f(gf['table'][p]['gf_n'], 0) + ' projects and ' + f(gf['table'][p]['ma_n'], 0) + ' net deals' for p in PEERS])}. "
         f"Greenfield values are announcements and M&A values are completed net deals, so they are compared, never added. "
         f"Detail: {tk('s6-greenfield-ma')} {tk('s6-greenfield-ma-peers')}")
charts64 = "s6-greenfield-ma, s6-greenfield-ma-peers"

# ---------------------------------------------------------------- 6.5
rise = src["rise"]
grew_txt = c.names_list([f"{c.poss(k)} from {f(rise['by_iso'][k]['from'], 0)} to {f(rise['by_iso'][k]['to'], 0)} million"
                         for k in rise["grew"]])
bm = sec["by_motive"]
unassigned = [s for s in secs if s["motive"] == "unassigned"]
row65 = (f"**{tk('s6-fdi-motives')}** "
         f"The evidence: intercompany debt has been more than half of inflows every year since {ins['debt_over_half_since']} "
         f"and BCEAO ties it to oil and gas projects. {tk('s6-debt-share-stock')} "
         f"In Senegal's own reports, holdings rose fastest during that build-up ({rise['from_year']} to {rise['to_year']}): "
         f"{grew_txt} US dollars. Across the WAEMU bloc, extractive industries rose from {f(wa['extractive_first'])}% of the "
         f"inward FDI stock at the end of {WA0} to {f(wa['extractive_last'])}% at the end of {WA1}, and intercompany debt from "
         f"{f(wa['debt_share'][str(WA0)])}% to {f(wa['debt_share'][str(WA1)])}% of it. For the market-seeking leg, BCEAO links "
         f"telecoms flows to the national digital strategy ({c.cite('bceao2024_telecoms')}). Our grouping of BCEAO's sector "
         f"names: {sx.short_list(bm['resource']['sectors'])} are resource-seeking, {sx.short_list(bm['market']['sectors'])} "
         f"market-seeking, and {sx.short_list(bm['unclear']['sectors'])} unclear. "
         f"{c.names_list([s['sector'] + ' (' + f(s['share']) + '%)' for s in unassigned[:1]] + [s['sector'].lower() + ' (' + f(s['share']) + '%)' for s in unassigned[1:]])} "
         f"{'appears' if len(unassigned) == 1 else 'appear'} only in BCEAO's chart, not in the text our grouping follows, "
         f"so {'it is' if len(unassigned) == 1 else 'they are'} not assigned to a motive. In class terms, this is "
         f"resource-seeking and horizontal FDI, not the vertical, export-platform FDI of Intel in Costa Rica.")
charts65 = ("s6-fdi-motives, s6-flows-by-sector, s6-waemu-stock-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, "
            "s6-stock-source-trend")

# ---------------------------------------------------------------- 6.6
ab = out["abroad"]
otop = [c.nm(t["iso3"]) for t in out["official_top"][:3]]
new3 = out["derived_top3_new"]
new_txt66 = (f"and of these only {c.names_list([c.nm(k) for k in new3])} {'is' if len(new3) == 1 else 'are'} missing from "
             f"Senegal's own report" if new3 else "and all of them are in Senegal's own report too")
row66 = (f"**Yes, but little: the outward stock was {f(out['stock_usd'][LF])} million US dollars at the end of {LF} "
         f"({f(out['stock_pct'][LF])}% of GDP), and {f(out['official_ssa_share'], 0)}% of what Senegal reports for "
         f"{out['official_year']} is in Sub-Saharan Africa, led by {c.names_list(otop)}. No source says which "
         f"sectors.** {f(out['official_bloc_share'], 0)}% is in WAEMU or ECOWAS countries. Partners' reports for "
         f"{out['derived_year']} put {c.names_list([c.nm(k) for k in out['derived_top3']])} first, {new_txt66} "
         f"(s6-outward-destinations). Over "
         f"{out['abroad_window'][0]}-{out['abroad_window'][1]} Senegalese firms announced {f(ab['gf_n'], 0)} greenfield "
         f"projects abroad worth {f(ab['gf_v'])} million US dollars and made {f(ab['ma_n'], 0)} net cross-border acquisitions "
         f"worth {f(ab['ma_v'])} million. Which sectors: no data. No source splits Senegal's outward FDI by sector. We "
         f"searched {srch['text']}, and the greenfield and acquisition tables give no sector by country either.")
charts66 = "s6-outward-destinations, s6-outward-stock-gdp"

# ---------------------------------------------------------------- 6.7
row67 = (f"**Outward FDI is small relative to GDP. The outward stock was {f(out['stock_pct'][LF])}% of GDP at the end of "
         f"{LF}, ranking {rt(out['stock_rank_last']['rule'])}, and outflows averaged {f(out['flow_avg_final'], 2)}% of "
         f"GDP over {A0}-{A1}, ranking {rt(out['flow_rank_avg']['rule'])}.** "
         f"The inward stock was {f(out['instock_vs_outstock_last']['in'])}% of GDP, so Senegal hosts far more FDI than it "
         f"owns abroad. For all economies, the outward stock ranks {rt(out['stock_rank_last']['all'])}. "
         f"Detail: {tk('s6-outward-stock-gdp')} {tk('s6-outflows-gdp')}")
charts67 = "s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table"

# ---------------------------------------------------------------- ranks list
rank_lines = []
for it in rk["items"]:
    rank_lines.append(f"- {it['label']}, {it['period']}: {f(it['value'], 2 if abs(it['value']) < 1 else 1)}. Our rule: "
                      f"{rt(it['rule'])}. All economies: {rt(it['all'])}.")

# ---------------------------------------------------------------- data quality
mx = inf["unctad_max_diff"]
ov = ins["overlap"]
re_ = rk["rule_effect"]
mir = src["mirror"]


def own_figure(k: str, v: dict) -> str:
    """'The United Kingdom's own figure is confidential in ..., reported as zero in 2015 and published in 2017.'
    A value the IMF publishes as zero is kept apart from a published figure."""
    parts = [f"confidential in {c.years_text(v['confidential_years'])}"]
    if v["zero_years"]:
        parts.append(f"reported as zero in {c.years_text(v['zero_years'])}")
    if v["value_years"]:
        parts.append(f"published in {c.years_text(v['value_years'])}")
    return f"{c.poss(k, cap=True)} own figure is {c.names_list(parts)}."


dq = [
    f"- GDP basis: every share of GDP uses WDI GDP. UNCTAD's own published % of GDP for Senegal differs by "
    f"{c.DIFF_PTS:g} points or more in {c.years_text(inf['unctad_differs_years'])}, most in {mx['year']} "
    f"({f(mx['wdi_basis'])}% on WDI GDP, {f(mx['unctad'])}% in UNCTAD).",
    f"- UNCTAD's US dollar inflows for Senegal differ from the IMF and WDI balance of payments figures in "
    f"{c.years_text(inf['wdi_usd_diff_years'])} (by up to {f(inf['wdi_usd_max_gap'])} million in "
    f"{inf['wdi_usd_max_gap_year']}) and agree ({c.same_text()}) in {c.years_text(inf['wdi_usd_same_years'])}.",
    f"- {PR}: UNCTAD and WDI both show {f(inf['sen_usd_m'][PR])} million US dollars of inflows, while the IMF's Regional "
    f"Economic Outlook has net FDI of {f(inf['imf_net_fdi_pct'][PR])}% of GDP. BCEAO's {PR} report was not on its site when "
    f"the data were pulled. Treated as preliminary everywhere. A likely reason (repayment of project loans to parent "
    f"companies, which BCEAO says began in {LF}) is a hypothesis, not a finding.",
    f"- Flows by instrument: the IMF and BCEAO's annex agree for {ov['year']} ({f(ov['imf_total'])} against "
    f"{f(ov['bceao_total_usd'])} million US dollars at WDI's rate). BCEAO's end-of-year position totals exceed equity plus "
    f"debt by up to {f(max(ins['bceao_position_gap_xof_m'].values()) / 1000)} billion CFA francs, unexplained.",
    f"- Stocks differ by publisher: for the end of {src['official_year']} UNCTAD has "
    f"{f(src['unctad_vs_dip'][str(src['official_year'])]['unctad'])} million US dollars and Senegal's report to the IMF "
    f"{f(src['official_total'])} million. Each chart names its source.",
    f"- Mirror data: for {src['mirror_year']} partners report {f(src['derived_same_year_total'])} million US dollars against "
    f"Senegal's {f(src['official_total'])} million. "
    + " ".join(own_figure(k, v) for k, v in src["derived_flags_big3"].items() if v["confidential_years"])
    + f" In {src['derived_year']} Australia reports {f(src['australia_derived_last'])} million, against "
    f"{f(mir['AUS']['official'])} million in Senegal's {src['mirror_year']} report, so the gap is not only confidentiality. "
    f"The Netherlands reports {f(mir['NLD']['derived'])} million against {f(mir['NLD']['official'])} million.",
    f"- BCEAO names Woodside, MODEC and Subsea7 as the Sangomar partners ({c.cite('bceao2024_partners')}) but no approved "
    f"source on disk gives their home countries, so the site does not link any firm to Australia's position.",
    f"- Senegal's own investment position reports cover {c.years_text(src['official_years'])} only. The IMF IIP for "
    f"Senegal ends in {ins['stock_sources']['iip_last']} and the IMF balance of payments in {ins['imf_last']}.",
    f"- Sectors: one year ({SY}) of FDI debt inflows into Senegal for {c.num_word(sec['n_sectors'])} sectors, "
    f"{c.num_word(len(n_txt))} from BCEAO's text and {c.num_word(len(n_pic))} ({sx.short_list(n_pic)}) from a chart "
    f"picture (BCEAO {SY} report, chart {' and '.join(str(n) for n in sec['chart_numbers'])}, "
    f"{sx.pages_text(sec['picture_pages'])}), read by eye and checked against the total. BCEAO's text calls "
    f"the {c.num_word(len(n_txt))} largest net FDI flows, but all {c.num_word(sec['n_sectors'])} add up to the "
    f"debt-instrument total ({f(sec['total'])} billion CFA francs, the same as the debt line of BCEAO's annex), not to "
    f"net FDI ({f(sec['net_fdi_bn'])} billion), so the site's shares are of debt inflows. "
    f"The stock by sector exists only for the WAEMU bloc, end-{WA0} to end-{WA1}"
    + "".join(f", because BCEAO's {y} edition repeats every end-{y - 1} share" for y in wa["carry_years"])
    + "."
    + (f" BCEAO's {c.years_text(srch['senegal_years_missing'])} report for Senegal could not be downloaded."
       if srch["senegal_years_missing"] else "")
    + " No source splits Senegal's own FDI stock or its outward FDI by sector.",
    f"- Greenfield values are announced plans (UNCTAD, based on fDi Markets). Net M&A values are completed deals, and "
    f"UNCTAD sometimes counts deals with no value.",
    f"- Rank rule: in {re_['year']} it removes {re_['removed']} of the {re_['n_all']} economies with data "
    f"({re_['by_population']} for population, {re_['by_financial_centre']} more as named financial centres). The "
    f"financial centres are the {len(ex.FINANCIAL_CENTRES)} that UNCTAD names in WIR 2019 and WIR 2026, each checked on its "
    f"page by a script that re-reads both reports (`analysis/s6/verify_exclusions.py`). The United Kingdom, which UNCTAD "
    f"calls a large market and a hub, stays in.",
]
# Sudan in the regional lines (UNCTAD's older code, mapped to SDN by the cleaner)
dq += [f"- Sub-Saharan Africa: UNCTAD lists {c.nm(d['iso3'])} up to {d['years'][1]} as '{d['label']}'. The section counts "
       f"it as {c.nm(d['iso3'])}, so the regional lines include {c.nm(d['iso3'])} in {d['years'][0]}-{d['years'][1]}. "
       f"South Sudan has UNCTAD inflows only from {inf['ssd_first_year']}."
       for d in inf["former_codes"]]
# a peer's year after Senegal's last one that only repeats the year before (Ghana's 2025 IMF positions)
dq += [f"- Peers' investment positions: {NAMES[iso]}'s {b['year']} IMF figures are its {b['previous']} equity and debt "
       f"both multiplied by {f(b['factor_equity'], 2)}, so its {b['year']} debt share only repeats {b['previous']}'s. "
       f"The debt-share chart stops at {ins['stock_summary']['window'][1]} and cites {NAMES[iso]}'s {b['previous']} value "
       f"(s6-debt-share-stock)."
       for iso, bs in ins["stock_summary"]["peer_beyond_window"].items() for b in bs if b["rescaled"]]

# ---------------------------------------------------------------- class links
with open(c.CONFIG / "class_links.json", encoding="utf-8") as fh:
    links = [x for x in json.load(fh) if str(x.get("section")) == c.SECTION]
class_lines = [f"- {x['concept']} ({x['lecture_date']}): {x['one_line']}" for x in links]

rows = [("6.1 FDI inflows % GDP, 15-20 year series", row61, charts61),
        ("6.2 FDI stock by source country", row62, charts62),
        ("6.3 FDI stock by sector", row63, charts63),
        ("6.4 Greenfield vs M&A if available", row64, charts64),
        ("6.5 What does the sector pattern say foreign firms are looking for?", row65, charts65),
        ("6.6 Does Senegal invest abroad? Where, which sectors?", row66, charts66),
        ("6.7 Outward FDI relative to GDP", row67, charts67)]

lines = [
    "# Section 6 takeaways: foreign direct investment",
    "",
    "Rendered by `analysis/s6/write_text.py` from `analysis/s6/facts/*.json` and `charts/s6-*.json`. Every number below "
    "was computed by the scripts in `analysis/s6/` from `data/clean/` and `config/`. Sources: UNCTADstat and the UNCTAD World "
    "Investment Report (flows, stocks, greenfield, M&A), the IMF (balance of payments, investment position, direct investment "
    "positions by economy, Regional Economic Outlook), the OECD, BCEAO's balance of payments reports for Senegal and for "
    "WAEMU, and World Bank WDI (GDP, population, exchange rate). Every share of GDP divides by WDI GDP, even where UNCTAD "
    "publishes its "
    f"own % of GDP. {PR} values are preliminary and drawn lighter. Ranks use 1 = the highest value relative to GDP and "
    "always say 'of N'. 'Our rule' "
    f"leaves out economies under {c.pop_min_text()} people and the financial centres UNCTAD names (s6-rank-exclusions). "
    "Sub-Saharan Africa means the World Bank's Sub-Saharan economies. No chart rests on a source pending clearance. Rebuild "
    "everything with `.venv/bin/python analysis/s6/run_all.py`.",
    "",
    "| Row | Answer | Charts |",
    "|---|---|---|",
]
for label, ans, ch in rows:
    lines.append(f"| {label} | {ans} | {ch} |")
lines += ["", "## Ranks in this section (1 = highest relative to GDP, always of N)", ""] + rank_lines
lines += ["", "## Data-quality notes (for the Methods page and the AI checks)", ""] + dq
lines += ["", "## Class links (for the From class boxes, from our class links list, `config/class_links.json`)", ""] + class_lines
text = "\n".join(lines) + "\n"
for ln in lines:
    c.check_text(ln, "takeaways.md")
OUT.write_text(text, encoding="utf-8")
print("wrote", OUT.relative_to(c.ROOT), len(text), "characters")
