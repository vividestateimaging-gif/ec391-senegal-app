"""Write analysis/s2/takeaways.md (rubric rows 2.1 to 2.7) from the section 2 facts and charts.

Every number comes from analysis/s2/facts/*.json or charts/s2-*.json, which the other scripts in this folder
compute from data/clean/. Chart takeaways are quoted as they are, so the text and the charts cannot disagree.
Class links are read from config/class_links.json, as in sections 6 and 7, so lecture dates are never typed.
Run after macro.py, poverty.py, governance.py, business.py, lpi.py and summary.py (run_all.py does this).
Run: .venv/bin/python analysis/s2/write_text.py
"""
from __future__ import annotations

import json

import common as c

f = c.fmt
OUT = c.OUT / "takeaways.md"
macro, pov, gov = c.read_facts("macro"), c.read_facts("poverty"), c.read_facts("governance")
bus, lp, summ = c.read_facts("business"), c.read_facts("lpi"), c.read_facts("summary")
NAMES = c.names()
PEERS = c.peer_isos()[1:]


def chart(cid: str) -> dict:
    with open(c.CHARTS / f"{cid}.json", encoding="utf-8") as fh:
        return json.load(fh)


def tk(cid: str) -> str:
    return chart(cid)["takeaway"]


def of(d: dict, g: str = "global", r: str = "regional") -> str:
    return f"{d[g]} of {d[g + '_n']} worldwide and {d[r]} of {d[r + '_n']} in Sub-Saharan Africa"


def names_list(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


# ---------------------------------------------------------------- 2.1
m0, m1 = macro["start"], macro["end"]
lv, sz, pu, pp, gr = macro["levels"], macro["size"], macro["pc_usd"], macro["pc_ppp"], macro["growth"]
row21 = (f"**Senegal's GDP was {f(lv['usd_end_bn'])} billion US dollars in {m1}, or {f(lv['ppp_end_bn'])} billion international "
         f"dollars at PPP. GDP per person was {f(pu['end'], 0)} dollars ({f(pp['end'], 0)} at PPP), and real GDP grew "
         f"{f(gr['cagr'])}% a year from {m0} to {m1}, against {f(gr['cagr_ssf'])}% for Sub-Saharan Africa.** "
         f"Ranks ({sz['rank_year']}, 1 = largest or richest): GDP {of(sz['rank'])}. GDP per person at PPP {of(pp['rank'])}. "
         f"Average real growth {m0} to {m1} (1 = fastest): {of(gr['rank_cagr'])}. "
         f"Detail: {tk('s2-gdp-levels')} {tk('s2-gdp-per-capita-ppp')} {tk('s2-real-growth')}")
charts21 = "s2-gdp-levels, s2-gdp-peers, s2-gdp-per-capita-usd, s2-gdp-per-capita-ppp, s2-real-growth, s2-macro-ranks"

# ---------------------------------------------------------------- 2.2
p215, p300, gini = pov["s2-poverty-215"], pov["s2-poverty-300"], pov["gini"]
brk = pov["breaks"][c.FOCUS]
row22 = (f"**At $2.15 a day (2017 PPP), {f(p215['sen_last'])}% of Senegal's population was poor in {p215['sen_last_year']} "
         f"({of(p215['rank'])}, 1 = least poor). The Gini index was {f(gini['sen_last'])} in {gini['sen_last_year']} "
         f"({of(gini['rank'])}, 1 = most equal), below the Sub-Saharan median of {f(gini['ssa_median_recent'])}.** "
         f"At the current $3.00 line the rate was {f(p300['sen_last'])}%. Survey caveat: the fall from {f(p215['pre']['value'])}% "
         f"in {p215['pre']['year']} to {f(p215['post']['value'])}% in {p215['post']['year']} spans a change of survey "
         f"({brk['last_pre_survey']} to {brk['surveys'][str(brk['first_post'])]}), so it is not a clean trend. On the same survey "
         f"the $2.15 rate went from {f(p215['same_survey']['from'])}% in {p215['same_survey']['from_year']} to "
         f"{f(p215['same_survey']['to'])}% in {p215['same_survey']['to_year']}. Both lines are shown, in separate charts, "
         f"with the World Bank's current line as the main measure and the course guidelines' line alongside. "
         f"Detail: {tk('s2-poverty-215')} {tk('s2-poverty-300')} {tk('s2-gini')}")
charts22 = "s2-poverty-215, s2-poverty-300, s2-gini"

# ---------------------------------------------------------------- 2.3
br, db = bus["bready"], bus["doing_business"]
S = br["stats"]
P = ["IC.BRE.P1.RF", "IC.BRE.P2.PS", "IC.BRE.P3.OE"]
it = S[br["trade_topic"]]
e = db["ease"]
ed = e["by_iso"][c.FOCUS]
pill = ", ".join(f"{S[p]['label']} {f(S[p]['sen'])} ({S[p]['regional']} of {S[p]['regional_n']} in the region, "
                 f"{S[p]['global']} of {S[p]['global_n']} worldwide)" for p in P)
n_above = len(br["pillars_above_ssa_avg"])
above_txt = "all three" if n_above == len(P) else f"{n_above} of {len(P)}"
row23 = (f"**B-READY {br['year']}, the current World Bank measure, has no overall score or rank. Senegal's pillar scores (0 to 100) "
         f"are {pill}, above the Sub-Saharan average on {above_txt}. In the last Doing Business ({db['edition']}, now discontinued) "
         f"it ranked {ed['rank']} of {e['n']} worldwide and {ed['ssa_rank']} of {e['n_ssa']} in Sub-Saharan Africa.** "
         f"On the International Trade topic it ranks {it['global']} of {it['global_n']} worldwide and {it['regional']} of "
         f"{it['regional_n']} in the region. B-READY covers {br['n_ssa']} of the {br['n_ssa_region']} Sub-Saharan economies, "
         f"so its regional ranks are out of {br['n_ssa']}. The World Bank discontinued Doing Business in "
         f"{db['statement']['date'][:4]} after data irregularities (World Bank statement, {db['statement']['date']}), so it is "
         f"old context only. Detail: {tk('s2-bready-pillars')} {tk('s2-bready-topics')}")
charts23 = "s2-bready-pillars, s2-bready-topics, s2-doing-business"

# ---------------------------------------------------------------- 2.4
w = gov["wgi"]
D = ["VA", "PV", "GE", "RQ", "RL", "CC"]
reg_list = ", ".join(f"{w['dim_names'][d]} {w['regional_rank'][d]}" for d in D)
glob_list = ", ".join(f"{w['dim_names'][d]} {w['global_rank'][d]} of {w['global_n'][d]}" for d in D)
n_above_w = len(w["above_ssa_avg"])


def dims_ranked(ds: list[str]) -> str:
    """Every tied WGI dimension with its regional rank (governance.py keeps all of them)."""
    return c.tied_ranks([w["dim_names"][d] for d in ds], [(w["regional_rank"][d], w["regional_n"][d]) for d in ds])


row24 = (f"**Senegal ranks {w['regional_rank']['RL']} of {w['regional_n']['RL']} in Sub-Saharan Africa on Rule of Law "
         f"({w['global_rank']['RL']} of {w['global_n']['RL']} worldwide) and scores above the Sub-Saharan average on "
         f"{'all six' if n_above_w == len(D) else f'{n_above_w} of {len(D)}'} WGI dimensions in {w['year']}. Its best regional "
         f"{'rank is' if len(w['best']) == 1 else 'ranks are'} {dims_ranked(w['best'])} and its weakest "
         f"{'is' if len(w['worst']) == 1 else 'are'} {dims_ranked(w['worst'])}.** "
         f"Sub-Saharan ranks, all of {w['regional_n']['RL']}: {reg_list}. Global ranks: {glob_list}. Ranks come from the "
         f"WGI estimate, because the World Bank no longer publishes percentile ranks. Detail: {tk('s2-wgi-radar')} "
         f"{tk('s2-wgi-rule-of-law')}")
charts24 = "s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law"

# ---------------------------------------------------------------- 2.5
cp = gov["cpi"]
C0, C1 = str(min(int(y) for y in cp["sen"])), str(max(int(y) for y in cp["sen"]))
row25 = (f"**Senegal's CPI score rose from {f(cp['sen'][C0], 0)} in {C0} to {f(cp['sen'][C1], 0)} in {C1} (0 = highly corrupt, "
         f"100 = very clean), above the Sub-Saharan average of {f(cp['ssa_avg'][C1], 0)}. In {C1} it ranks "
         f"{cp['global_rank'][C1]} of {cp['global_n'][C1]} worldwide and {cp['regional_rank'][C1]} of {cp['regional_n'][C1]} "
         f"in Sub-Saharan Africa, up from {cp['global_rank'][C0]} of {cp['global_n'][C0]} and {cp['regional_rank'][C0]} of "
         f"{cp['regional_n'][C0]} in {C0}.** Peers in {C1}: "
         + ", ".join(f"{NAMES[p]} {f(cp['peers_latest'][p]['score'], 0)} ({cp['peers_latest'][p]['regional']} of "
                     f"{cp['regional_n'][C1]} in the region)" for p in PEERS)
         + f". The score leads because Transparency International warns that ranks move when the number of countries changes. "
           f"Detail: {tk('s2-cpi-ranks')}")
charts25 = "s2-cpi-trend, s2-cpi-ranks"

# ---------------------------------------------------------------- 2.6
LY, LT = str(lp["latest_edition_sen"]), lp["latest_edition"]
o = lp["components"]["OVRL"]
pk = str(lp["peak_year"])
pkd = lp["sen_by_edition"][pk]
row26 = (f"**Senegal's latest LPI is {LY}, because it is not covered by LPI {LT}. It scored {f(o['sen'], 2)} out of 5 and "
         f"ranked {of(o)}, below the Sub-Saharan average of {f(o['ssa_avg'], 2)}.** In {pk} it had ranked "
         f"{pkd['global']} of {pkd['global_n']} worldwide and {pkd['regional']} of {pkd['regional_n']} in the region. "
         f"Detail: {tk('s2-lpi-components')} {tk('s2-lpi-ranks')}")
charts26 = "s2-lpi-components, s2-lpi-ranks, s2-lpi-trend"

# ---------------------------------------------------------------- 2.7
items = {i["key"]: i for i in summ["items"]}
glob_mid = [i for i in summ["items"] if i["key"] not in ("DB", "TAB")
            and i["global_standing"] in c.PLACES[1:3]]          # the middle two quarters, by rank / N
gov_strong = summ["governance_top_quarter_region"] * 2 > summ["governance_n"]
implies = ("governance is strong by regional standards, which helps Senegal compete for investment within West Africa, "
           "but weak logistics raise the cost of every export and import." if gov_strong and summ["worst_keys"] == ["LPI"] else
           "each index has its own line in s2-index-ranks.")
row27 = (f"**{tk('s2-index-ranks')}** Worldwide Senegal sits nearer the middle: {len(glob_mid)} of {summ['n_current']} current "
         f"measures are in the middle two quarters, and the LPI is {items['LPI']['global_standing']} "
         f"({items['LPI']['global']} of {items['LPI']['global_n']}). What it implies: {implies} "
         f"Every index, its two ranks and a line on trade and investment are in s2-index-ranks.")
charts27 = "s2-index-ranks, s2-macro-ranks, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks, s2-bready-topics, s2-doing-business"

# ---------------------------------------------------------------- ranks list
rank_lines = []
for i in summ["items"]:
    rank_lines.append(f"- {i['name']}, {i['year']}: {i['value']}. {i['global']} of {i['global_n']} worldwide, "
                      f"{i['regional']} of {i['regional_n']} in Sub-Saharan Africa ({i['regional_standing']} of the region).")
for label, d, yr in [("GDP, current US$ (1 = largest)", sz["rank"], sz["rank_year"]),
                     ("GDP per person, PPP (1 = richest)", pp["rank"], pp["rank_year"]),
                     ("Average real GDP growth a year (1 = fastest)", gr["rank_cagr"], f"{m0}-{m1}"),
                     ("Poverty at $2.15 a day (1 = least poor)", p215["rank"], p215["sen_last_year"]),
                     ("Poverty at $3.00 a day (1 = least poor)", p300["rank"], p300["sen_last_year"]),
                     ("Gini index (1 = most equal)", gini["rank"], gini["sen_last_year"])]:
    rank_lines.append(f"- {label}, {yr}: {d['global']} of {d['global_n']} worldwide, {d['regional']} of {d['regional_n']} "
                      f"in Sub-Saharan Africa.")

# ---------------------------------------------------------------- data quality
dq = [
    f"- Doing Business: the score file has {e['n'] + len(e['unranked_scored'])} economies but only {e['n']} are ranked "
    f"({names_list([NAMES[i] for i in e['unranked_scored']])} is scored, not ranked). Re-ranking all scores would put Senegal "
    f"at {ed['naive_rank_with_unranked']}, not the official {ed['rank']}. We use the official rank field, and re-ranking only the ranked economies reproduces "
    f"every official rank ({e['rerank_mismatches']} differences).",
    f"- WGI no longer publishes percentile ranks. Our ranks come from the estimate, and ranking on the 0 to 100 score gives "
    f"the same order ({w['score_vs_estimate_rank_mismatches']} differences).",
    f"- CPI: our ranks from the score equal Transparency International's in every year ({cp['ti_rank_mismatches']} differences). "
    f"The number of countries scored changes by year, so the score leads.",
    f"- LPI: our overall ranks equal the official ones in every edition Senegal is in. In {LY}, "
    f"{len(lp['rank_mismatch_economies_latest_sen_edition'])} component ranks differ, all exact ties that the official ranks "
    f"split. Senegal is not among them. LPI {LT} scores are published to one decimal.",
    f"- B-READY covers {br['n_ssa']} of the {br['n_ssa_region']} Sub-Saharan economies, so its Sub-Saharan average and ranks "
    f"describe that group only.",
    f"- Poverty and Gini come from household surveys in a few years only. Senegal's {brk['last_pre']} and {brk['first_post']} "
    f"figures come from different surveys ({brk['last_pre_survey']} and {brk['surveys'][str(brk['first_post'])]}), and the "
    f"lines are broken there.",
    f"- GDP level ranks use {sz['rank_year']}, because many economies have no {m1} figure yet "
    f"({pp['missing_latest']['n']} economies lack {m1} GDP per person at PPP, {pp['missing_latest']['n_above_sen']} of them richer "
    f"than Senegal).",
    "- Governance indices have no World Bank Sub-Saharan aggregate, so every regional average for WGI, CPI, LPI and B-READY is "
    "an unweighted mean of the Sub-Saharan economies covered, our calculation.",
]

rows = [("2.1 GDP, GDP per capita, real growth, 20-year series", row21, charts21),
        ("2.2 Population below $2.15 a day, Gini", row22, charts22),
        ("2.3 B-READY and Doing Business rank and score vs region", row23, charts23),
        ("2.4 WGI six dimensions", row24, charts24),
        ("2.5 Corruption Perceptions Index rank and trend", row25, charts25),
        ("2.6 Logistics Performance Index", row26, charts26),
        ("2.7 Global and regional rank on each index, and what it implies", row27, charts27)]

lines = [
    "# Section 2 takeaways: macro, business climate, governance",
    "",
    "Rendered by `analysis/s2/write_text.py` from `analysis/s2/facts/*.json` and `charts/s2-*.json`. Every number below was "
    "computed by the scripts in `analysis/s2/` from `data/clean/` and `config/`. Sources: World Bank WDI (GDP, poverty, Gini, "
    "B-READY), the WDI archive (the $2.15 line), WGI, Transparency International CPI, the World Bank LPI and the legacy "
    "Doing Business database. Ranks use 1 = best as stated and always say 'of N'. Sub-Saharan Africa means the World Bank's "
    "Sub-Saharan economies. Both poverty lines are shown, each in its own chart, with the World Bank's current line as the "
    "main measure and the course guidelines' line alongside. Rebuild everything with "
    "`.venv/bin/python analysis/s2/run_all.py`.",
    "",
    "| Row | Answer | Charts |",
    "|---|---|---|",
]
for label, ans, ch in rows:
    lines.append(f"| {label} | {ans} | {ch} |")
lines += ["", "## Ranks in this section (1 = best as stated, always of N)", ""] + rank_lines
lines += ["", "## Data-quality notes (for the Methods page and the AI checks)", ""] + dq
# ---------------------------------------------------------------- class links
# From config/class_links.json, so the dates are not typed and a lecture taught after this text was first written
# (the institutions lecture) shows up on the next build. The old hand-typed lines said that lecture had not been taught.
links = json.loads((c.CONFIG / "class_links.json").read_text(encoding="utf-8"))
class_lines = [f"- {x['concept']} ({x['lecture_date']}): {x['one_line']}"
               + (f" Reading: {x['reading']}." if x.get("reading") else "")
               for x in links if str(x.get("section")) == c.SECTION]
if not class_lines:
    raise ValueError("config/class_links.json has no section 2 links")
# Problem Set 1 (class folder, materials/Practice Problems) asks students to compute RCA and test Nunn (2007) with contract
# intensity and institutional quality. The page cites it next to Rule of Law, so the link is kept here.
class_lines.append("- Problem Set 1 also uses Nunn (2007): it asks for RCA and a test of his argument with contract intensity "
                   "and institutional quality, so Rule of Law links to it.")
lines += ["", "## Class links (for the From class boxes, from our class links list, `config/class_links.json`)", ""] + class_lines
text = "\n".join(lines) + "\n"
for ln in lines:
    c.check_text(ln, "takeaways.md")
OUT.write_text(text, encoding="utf-8")
print("wrote", OUT.relative_to(c.ROOT), len(text), "characters")
