"""Write analysis/s9/takeaways.md (rubric rows 9.1, 9.2 and X2, plus ranks, limits and hand-offs) from the section 9
facts and charts. Every number comes from analysis/s9/facts/*.json or charts/s9-*.json, which the other scripts compute
from data/clean/. Chart takeaways are quoted as they are, so the text and the charts cannot disagree.
The dated facts in the 9.1 and X2 framing (the 1999 euro peg and its 655.957 rate, the 2014 oil and 2016 gas finds, the
2022 start the IMF expected, the end-2023 debt figures before and after the revision reported in IMF press release 25/282,
and the months of the Court of Auditors' report and of that press release) are read from data/clean/s9_case_timeline.csv
by event id, where timeline_facts.py has already checked each quote against the saved raw file. A missing row or value
stops the build.
Run after the build scripts (run_all.py does this). Run: .venv/bin/python analysis/s9/write_text.py
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

OUT = c.OUT / "takeaways.md"
f = c.fmt
oil, mo, peg, gr, ex, tl, wa, gh = (c.read_facts(n) for n in ("oil_arrival", "monthly", "peg", "growth", "external", "timeline", "watch", "ghana"))
L, PRE, OIL = str(c.LAST_YEAR), str(c.PRE_OIL_YEAR), str(c.OIL_YEAR)
CHART_IDS = ["s9-timeline", "s9-export-mix", "s9-oil-destinations", "s9-monthly-ramp", "s9-monthly-tonnes", "s9-rer-under-peg",
             "s9-inflation-gap", "s9-waemu-inflation", "s9-growth-split", "s9-sector-shares", "s9-debt", "s9-fiscal-balance",
             "s9-current-account", "s9-ghana-oil-exports", "s9-ghana-real-rate", "s9-ghana-before-after", "s9-what-to-watch"]


def tk(cid: str) -> str:
    return c.read_chart(cid)["takeaway"]


def title(cid: str) -> str:
    return c.read_chart(cid)["title"]


def rt(r: dict) -> str:
    return c.rank_text(r)


def class_links() -> list[dict]:
    with open(c.CONFIG / "class_links.json", encoding="utf-8") as fh:
        links = json.load(fh)
    return [l for l in links if str(l.get("section")) == "9"]


fo = mo["first_oil"]
fg = mo["first_gas"]
# Senegal became a gas exporter in the year ANSD's LNG export line first turns positive (monthly.py). That is a data
# observation, not a cargo date. Oil exports began in the first-oil year. The two years are kept apart on the page because
# the first GTA well opened on the last day of the first-oil year and the first LNG left in the year after.
LNG_YEAR = mo["lng_first_month"][:4]
if not re.fullmatch(r"\d{4}", LNG_YEAR):
    raise ValueError(f"lng_first_month {mo['lng_first_month']!r} does not start with a four-digit year")
tlrows = {r[0] + "|" + r[2]: r for r in tl["rows"]}
timeline_csv = c.timeline_rows()
tl_field = c.timeline_field       # one field of one verified timeline row, loud failure if missing (shared with external_fiscal.py)
tl_revision = c.timeline_revision  # "from X percent to Y percent" in a checked quote, Y checked against the value column


def tl_year(event_id: str) -> str:
    """The year of the event's date column ('2014' stays '2014', '1999-01-01' gives '1999')."""
    d = tl_field(event_id, "date")
    if not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", d):
        raise ValueError(f"event {event_id!r} date {d!r} is not a year, a month or a day")
    return d[:4]


def tl_full_date(event_id: str) -> str:
    """The event's date column as '1 January 1999'. The column must hold a full date."""
    d = tl_field(event_id, "date")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        raise ValueError(f"event {event_id!r} date {d!r} is not a full date")
    return c.date_label(d)


def tl_year_in_quote(event_id: str) -> str:
    """The one four-digit year named in the event's checked quote, for events whose date column records when the source
    spoke (imf_2019_start_2022 is dated 2019-01 and its quote names the year production was expected)."""
    years = re.findall(r"\b(?:19|20)\d\d\b", tl_field(event_id, "quote"))
    if len(years) != 1:
        raise ValueError(f"event {event_id!r} quote names {len(years)} years, expected exactly one: {years}")
    return years[0]


# Dated facts in the 9.1 and X2 framing. Each comes from a timeline row whose quote timeline_facts.py found in the raw
# file (BCEAO for the peg, IMF Country Report 19/28 for the finds and the expected start, IMF press release 25/282 for
# the Court of Auditors' report date and the debt revision), so none of them is typed here.
PEG_YEAR = tl_year("peg_1999")
PEG_DATE = tl_full_date("peg_1999")
PEG_RATE = tl_field("peg_1999", "value")
OIL_FOUND_YEAR = tl_year("disc_2014")
GAS_FOUND_YEAR = tl_year("disc_2016")
EXPECTED_START_YEAR = tl_year_in_quote("imf_2019_start_2022")
# The IMF press release keeps two events apart: the Court of Auditors' report (published February 2025) and the later
# reconciliation by an outside audit firm that led the authorities to revise end-2023 central government debt. The text
# below must never credit the revised figure to "the audit" (T3.1 candidate 5).
DEBT_BEFORE_REVISION, DEBT_AFTER_REVISION = tl_revision("debt_revision_2023")
AUDIT_REPORT_MONTH = c.timeline_month("audit_2025")
REVISION_MONTH = c.timeline_month("debt_revision_2023")
if float(DEBT_AFTER_REVISION) != float(ex["debt_revision"]["end_2023"]):
    raise ValueError(f"debt revision: the timeline quote says {DEBT_AFTER_REVISION}%, external facts say {ex['debt_revision']['end_2023']}%")

def rubric_title(row_id: str) -> str:
    """The title of one row of RUBRIC-CHECKLIST.md ('| X2 | Dutch disease with the CFA peg twist | ...')."""
    text = (c.ROOT / "RUBRIC-CHECKLIST.md").read_text(encoding="utf-8")
    m = re.search(r"^\| " + re.escape(row_id) + r" \| ([^|]+?) \|", text, flags=re.M)
    if not m:
        raise ValueError(f"RUBRIC-CHECKLIST.md has no row {row_id}")
    return m.group(1).strip()


# The Dutch disease row is answered under the rubric row's own title, so readers never see the checklist id.
DUTCH_DISEASE_HEADING = rubric_title("X2")
NOT_STATED = c.NOT_STATED
OWNERS_MONTH = c.timeline_month("owners_2019_sangomar")

# ANSD's two posted versions of December total exports. Gate 2 settled the choice (the most recent posting, which the
# charts already use), so the text names that posting month, read from monthly.json.
if mo["two_version_months_exports_value"] != [f"{L}-12"]:
    raise ValueError(f"the limits text says December {L}, but the two-version months are {mo['two_version_months_exports_value']}")
POSTED_MONTH = c.month_label(mo["two_version_main_posted_month"][f"{L}-12"])

# The Ghana comparison (added at the group's final decisions): Ghana's first full year of oil and the two World Bank documents
# behind it are read from the timeline file (quotes checked by timeline_facts.py) and from ghana.py's facts, never typed here.
GHA_FULL = int(gh["gha_full"])
if GHA_FULL != int(tl_field("ghana_oil_start_2011", "date")):
    raise ValueError("ghana.py's first full year of oil differs from the World Bank's year in the timeline file")
GHA_PLAN_MONTH = c.timeline_month("ghana_first_oil_plan_2010")      # "November 2010", when the World Bank expected late-2010 first oil
GHA_UPDATE_MONTH = c.timeline_month("ghana_dutch_disease_wb_2018")  # "February 2018", the Ghana Economic Update
GHA_YEARS_APART = int(gh["sen_full"]) - GHA_FULL
GHA_BREAK = int(gh["break_year_gha_manufacturing"])
GHA_GC_LO, GHA_GC_HI = gh["gold_cocoa_range_oil_years"]
GHA_LNG_PARA_PAGE = (tl_field("lng_shipments_2025_bceao", "source_name"), tl_field("lng_shipments_2025_bceao", "pdf_page"))

n_annual = c.months_between(fo["month"], f"{L}-12")
n_monthly = c.months_between(fo["month"], mo["periods"][1])
ct, ba = oil["comtrade"], oil["baci"]
w = peg["waemu"]
y25 = [k for k in w["cats"] if len(k) == 4][-1]
latest = w["latest_month"]
chg = peg["changes"]

head = f"""# Section 9 takeaways: Senegal's oil arrived into a peg and a debt crisis. Early evidence and the risks to watch

Written by `analysis/s9/write_text.py` from `analysis/s9/facts/*.json` and `charts/s9-*.json`. Every number is computed from `data/clean/` by the scripts in `analysis/s9/` (one command: `.venv/bin/python analysis/s9/run_all.py`). Chart takeaways are quoted as they are. Site text rules: short sentences, no em dashes, no semicolons.

**Framing (our chosen case study: oil and gas under the CFA peg).** BCEAO dates Sangomar's first oil to {c.date_label(fo['date'])} and the first GTA gas well to {c.date_label(fg['date'])} (`data/clean/policy_case_facts.csv`, quotes "{fo['quote']}" and "{fg['quote']}"). The annual data therefore hold {n_annual} months of production (to the end of {L}) and ANSD's monthly bulletins {n_monthly} months (to {c.month_label(mo['periods'][1])}). Dutch disease develops over years, so this section cannot diagnose it. It reports early evidence and names the risks to watch, and it says so on the page. The verdict so far, stated in the page's first paragraph with these limits: no Dutch disease is visible yet, and the live risk is fiscal.
"""

row91 = f"""## 9.1 One policy, shock or episode distinctive to Senegal

**The episode: Senegal became an oil exporter in {OIL} and a liquefied natural gas exporter in {LNG_YEAR}, inside a currency union whose franc has been fixed to the euro since {PEG_YEAR}, and the first oil money arrived during a hidden-debt crisis.** Oil was found in the SNE field in {OIL_FOUND_YEAR} and gas in GTA in {GAS_FOUND_YEAR} (IMF Country Report 19/28). The IMF expected production in {EXPECTED_START_YEAR}. It came on {c.date_label(fo['date'])} at Sangomar, and GTA's first well opened on {c.date_label(fg['date'])} (BCEAO). Crude oil and gas went from {f(ba[PRE]['crude_gas_pct'])}% of goods exports in {PRE} (BACI) to {f(ba[OIL]['crude_gas_pct'])}% in {OIL} (BACI) and {f(ct[L]['crude_gas_pct'])}% in {L} on Senegal's own Comtrade report, when total exports reached {f(ct[L]['total_bn'])} billion US dollars. The first crude went to China ({f(oil['crude_dest']['china_pct'])}% by value in {OIL}, BACI) and Europe ({f(oil['crude_dest']['europe_pct'])}%). BCEAO counts volume and puts China at {f(oil['crude_dest']['bceao_volume_shares'][0][1])}% and {c.nm(oil['crude_dest']['bceao_volume_shares'][1][0])} second at {f(oil['crude_dest']['bceao_volume_shares'][1][1])}%. Month by month, crude exports were near zero until {c.month_label(mo['first_large_crude_month'])} and then ran at {f(mo['crude_2025_month_min_max_bn'][0], 0)} to {f(mo['crude_2025_month_min_max_bn'][1], 0)} billion FCFA a month in {L} (ANSD). ANSD first records LNG exports in {c.month_label(mo['lng_first_month'])}.

What makes it distinctive is the combination. A new oil exporter usually sees its currency strengthen. Senegal's cannot, because the CFA franc is pegged at {PEG_RATE} per euro (BCEAO). And the windfall met a government that had borrowed far more than it reported. After the Court of Auditors' report of {AUDIT_REPORT_MONTH}, a reconciliation by an outside audit firm led the authorities to revise end-2023 central government debt from {DEBT_BEFORE_REVISION}% to {DEBT_AFTER_REVISION}% of GDP (IMF press release 25/282, {REVISION_MONTH}). On the IMF WEO series, general government debt was {f(ex['debt'][L], 0)}% of GDP in {L}, which ranks {rt(ex['rank_debt'])} (1 = lowest). The policy response was written before production: a local content law in 2019 and a 2022 revenue law with a stabilization fund and an intergenerational fund that takes at least {timeline_csv.loc['law_2022_ten_percent', 'value']}% of oil and gas revenue each year ({timeline_csv.loc['law_2022_ten_percent', 'source_name']}, quote: "{timeline_csv.loc['law_2022_ten_percent', 'quote']}").

Charts: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt. Detail: {tk('s9-timeline')} {tk('s9-export-mix')}
"""

row92 = f"""## 9.2 Argued with our own data, limits stated

**Our data show five things. The export shock is large and visible. The external balance swung first. The price channel of Dutch disease has not opened. Growth outside oil slowed, but the debt crisis makes that unreadable. The budget shows no windfall yet. Every claim below is computed from approved raw files, and the limits follow.**

1. Export shock. {tk('s9-export-mix')} Month by month, in CFA francs from ANSD. {tk('s9-monthly-ramp')}
2. External swing. {tk('s9-current-account')}
3. Prices. {tk('s9-inflation-gap')} {tk('s9-rer-under-peg')}
4. Growth. {tk('s9-growth-split')}
5. Budget and debt. {tk('s9-fiscal-balance')} {tk('s9-debt')}

**Limits stated on the page.**

1. Time. {n_annual} months of production in the annual data and {n_monthly} months in the monthly data. Dutch disease is a multi-year process. Nothing here confirms or rules it out.
2. Attribution. The non-oil slowdown of {OIL}-{L} ({f(gr['nonoil'][OIL])}% and {f(gr['nonoil'][L])}% against {f(gr['nonoil_pre_avg'])}% a year in {gr['pre_window'][0]}-{gr['pre_window'][1]}) overlaps with the hidden-debt crisis, arrears and fiscal consolidation. We cannot separate the two.
3. Sources disagree. For the {L} current account the IMF gives {c.signed(ex['ca'][L])}% of GDP and the World Bank {c.signed(ex['ca_wb'][L])}%. For {OIL} the IMF gives {c.signed(ex['ca'][OIL])}%, the World Bank {c.signed(ex['ca_wb'][OIL])}% and BCEAO {c.signed(ex['ca_bceao'][OIL])}%. Debt perimeters differ too (IMF WEO general government {f(ex['debt'][L])}% in {L}, World Bank {f(ex['debt_wb'][L])}%, IMF press release central government {ex['debt_revision']['end_2024']}% at end-{OIL}). Each chart uses one source and footnotes the others.
4. GDP basis. Every ratio in this section is the IMF's, the World Bank's or BCEAO's own, on its own GDP. Every other ratio on this site uses World Bank WDI GDP. No approved file gives a {L} debt or current account amount to put over WDI GDP: the IMF's series and the World Bank's outlook come only as shares of GDP, WDI's own current account series stops in {ex['wdi_ca_last_year']}, and BCEAO's amounts in CFA francs stop in {ex['bceao_amount_last_year']}. The revenue and fiscal balance series on the fiscal chart are also published only as shares of GDP. We reviewed this exception and kept it, and every chart in this section that shows one of these ratios footnotes it (debt, fiscal balance, current account, the Ghana table and the watch table). FDI relative to GDP on the WDI basis is in chart s6-inflows-gdp, where 2025 is preliminary.
5. 2025 trade data are Senegal's own customs report to UN Comtrade, not yet reconciled with partners in BACI (2027). For {OIL}, the year both cover, BACI gives {f(ba[OIL]['total_bn'], 2)} billion of exports and Senegal's report {f(ct[OIL]['total_bn'], 2)} billion.
6. ANSD's crude line is not printed before {c.month_label(mo['crude_first_printed_month'])}, small crude values appear before first oil ({f(mo['crude_pre_first_oil_bn']['2023_from_first_print'])} billion FCFA in {c.short_month(mo['crude_first_printed_month'])} to Dec 2023 and {f(mo['crude_pre_first_oil_bn']['2024_jan_may'])} billion in Jan to May {OIL}) that ANSD does not explain, and the first large crude month is {c.month_label(mo['first_large_crude_month'])}, three months after BCEAO's first-oil date. December {L} total exports exist in two posted versions. We use the one ANSD posted in {POSTED_MONTH}, the most recent, and the oil lines agree in both. ANSD gives tonnes only, and no approved source gives a barrels-per-tonne factor.
7. Actual government oil and gas revenue for {OIL} and {L} is not in a published approved source. WDI resource rents stop in 2021. We use revenue excluding grants and the IMF's 2019 plan instead ({ex['revenue_plan_2019']['summary']}, IMF Country Report 19/28, Table 3 and paragraph 35).
8. The IMF publishes no Senegal projections past {L}. The World Bank's April 2026 outlook (to 2028) is used for forecasts and drawn dotted.
9. Our bilateral real exchange rate uses euro area prices only. The IMF effective rates weight all partners, but their weights are not in the file. No global REER rank is possible (the IMF series covers Africa only and WDI has no REER for Senegal).
10. The World Bank says production is already at capacity and eases from its 2025 peak, yet ANSD tonnes for January to September 2026 are {c.signed(mo['jan_sep_change_pct']['crude_mt'])}% on the same months of {L}. We report both and do not pick a side.
11. The Ghana comparison is two countries {GHA_YEARS_APART} years apart. Ghana's first oil years coincided with two large cedi depreciations and double-digit inflation, its WDI manufacturing series breaks between {GHA_BREAK - 1} and {GHA_BREAK}, gold and cocoa were {f(GHA_GC_LO)}% to {f(GHA_GC_HI)}% of its exports other than fuels, and the IMF ratios are on the IMF's own GDP. Ghana's oil start ({GHA_FULL}) comes from saved World Bank documents (a {GHA_PLAN_MONTH} project document and the {GHA_UPDATE_MONTH} Ghana Economic Update) and is checked against WDI oil rents and BACI fuel exports before use. A rough guide to what to watch, not a forecast.
"""

rowx2 = f"""## {DUTCH_DISEASE_HEADING}: no Dutch disease visible yet, early evidence only

**The peg shuts the nominal channel, so Dutch disease would have to show up in domestic prices (a real appreciation against the euro area) and in resources moving into oil and non-traded sectors. We tested both. Neither shows yet. The real appreciation that did happen came through the euro and partner currencies, and the live risk is fiscal, not industrial.**

The twist in one line: the CFA franc has been {PEG_RATE} per euro since {PEG_DATE} (BCEAO), so against the euro area the real exchange rate can only rise if Senegal's prices rise faster than the euro area's. That is the test.

- Price channel. Senegal's inflation gap with the euro area was {c.signed(peg['gap'][OIL])} points in {OIL} and {c.signed(peg['gap'][L])} in {L} (WDI). Our bilateral real rate against the euro area (CPI ratio, 2010 = 100) was {f(peg['bilateral'][PRE])} in {PRE} and {f(peg['bilateral'][L])} in {L}, a move of {c.signed(chg['bilateral_oil_pct'])}% since the last pre-oil year. Senegal's {L} inflation of {f(peg['weo_infl'][L])}% ranks {rt(peg['rank_infl'])} (1 = lowest, IMF WEO). Inside the CFA franc zone the reading is mixed: {f(w['ranks'][y25]['sen'])}% in {y25} against a WAEMU average of {f(w['ranks'][y25]['waemu'])}% (rank {w['ranks'][y25]['rank']} of {w['ranks'][y25]['n']}, 1 = lowest), then {f(w['ranks'][latest]['sen'])}% against {f(w['ranks'][latest]['waemu'])}% in {c.month_label(latest)} (rank {w['ranks'][latest]['rank']} of {w['ranks'][latest]['n']}). One low-inflation year above a near-zero zone average is a point to watch, not a trend.
- Effective rates. {tk('s9-rer-under-peg')} Senegal's {peg['reer_from']}-{L} real appreciation ranks {c.of(peg['rank_reer_change']['regional'], peg['rank_reer_change']['regional_n'])} among Sub-Saharan economies in the IMF Africa file (1 = smallest rise).
- Resource movement. {tk('s9-sector-shares')} Non-oil exports rose from {f(ct[PRE]['nonoil_bn'])} billion US dollars in {PRE} to {f(ct[L]['nonoil_bn'])} billion in {L} on Senegal's own report. Offshore platforms employ few people, so this channel was expected to be weak.
- Spending effect. {tk('s9-fiscal-balance')} BCEAO's Box 3 counts about {timeline_csv.loc['local_spending_864', 'value']} billion FCFA of local spending by the two projects, so the spending that did reach the economy came during construction, not from the oil take.
- Growth. {tk('s9-growth-split')}
- Ghana as a rough guide. Ghana's first full year of oil was {GHA_FULL} (World Bank, 3rd Ghana Economic Update, the quote checked by script against the saved file) and the data agree: WDI oil rents and BACI fuel exports both jump that year. Ghana has its own currency, the cedi (named in BCEAO's 2024 report), under what the World Bank's 2018 update calls a flexible exchange rate regime, while Senegal is under the CFA peg. {tk('s9-ghana-oil-exports')} {tk('s9-ghana-real-rate')} {tk('s9-ghana-before-after')} What Ghana's path suggests for Senegal: the oil share of exports settles rather than climbs, the exchange rate is not where Dutch disease showed up (the cedi fell instead of rising), and the budget is, with a revenue rise followed by a debt build-up and a non-oil slowdown within five years. Limits: two countries {GHA_YEARS_APART} years apart, two large cedi depreciations and double-digit inflation in Ghana's first oil years, a series break in Ghana's WDI manufacturing share between {GHA_BREAK - 1} and {GHA_BREAK}, exports other than fuels that are {f(GHA_GC_LO)}% to {f(GHA_GC_HI)}% gold and cocoa, and IMF ratios on the IMF's own GDP. A rough guide to what to watch, not a forecast.
- Verdict for the page. No Dutch disease is visible after {n_annual} months. The classic nominal channel is shut by the peg, the price channel has not opened, the real appreciation was imported, and the sector and export mix show no movement out of other tradables. The risk that has already materialized is fiscal. {tk('s9-debt')} What to watch next. {tk('s9-what-to-watch')}

In class terms: an oil exporter's current account moves with the oil price (Sep 8), a bigger endowment tilts production toward the good that uses it (Oct 1), Norway borrowed during its boom and ran deficits while it built (Oct 8), and Ireland's GDP exceeds its GNI because foreign firms own the profits (Sep 8). Dutch disease and the CFA peg were not covered in a lecture, so the page must not say they were. The From-class box should use the four lecture concepts above and the plain-English explanation of Dutch disease in the case study research brief (section 3.4).
"""

ranks = f"""## Ranks used in this section (always of N, 1 = best, direction stated)

| Measure | Year | Senegal | Global | Sub-Saharan Africa | 1 means | Source |
|---|---|---|---|---|---|---|
| Inflation, average consumer prices | {L} | {f(peg['rank_infl']['value'])}% | {c.of(peg['rank_infl']['global'], peg['rank_infl']['global_n'])} | {c.of(peg['rank_infl']['regional'], peg['rank_infl']['regional_n'])} | lowest inflation | IMF WEO Oct 2026 |
| Inflation, average consumer prices | {OIL} | {f(peg['rank_infl_prev']['value'])}% | {c.of(peg['rank_infl_prev']['global'], peg['rank_infl_prev']['global_n'])} | {c.of(peg['rank_infl_prev']['regional'], peg['rank_infl_prev']['regional_n'])} | lowest inflation | IMF WEO Oct 2026 |
| Real GDP growth | {L} | {f(gr['rank_growth']['value'])}% | {c.of(gr['rank_growth']['global'], gr['rank_growth']['global_n'])} | {c.of(gr['rank_growth']['regional'], gr['rank_growth']['regional_n'])} | fastest growth | IMF WEO Oct 2026 |
| Real non-oil GDP growth | {L} | {f(gr['rank_nonoil_ssa']['value'])}% | not possible (Africa-only series) | {c.of(gr['rank_nonoil_ssa']['regional'], gr['rank_nonoil_ssa']['regional_n'])} | fastest growth | IMF Africa REO Oct 2026 |
| General government gross debt, % of GDP | {L} | {f(ex['rank_debt']['value'])}% | {c.of(ex['rank_debt']['global'], ex['rank_debt']['global_n'])} | {c.of(ex['rank_debt']['regional'], ex['rank_debt']['regional_n'])} | lowest debt | IMF WEO Oct 2026 |
| General government gross debt, % of GDP | {PRE} | {f(ex['rank_debt_pre']['value'])}% | {c.of(ex['rank_debt_pre']['global'], ex['rank_debt_pre']['global_n'])} | {c.of(ex['rank_debt_pre']['regional'], ex['rank_debt_pre']['regional_n'])} | lowest debt | IMF WEO Oct 2026 |
| Current account balance, % of GDP | {L} | {c.signed(ex['rank_ca']['value'])}% | {c.of(ex['rank_ca']['global'], ex['rank_ca']['global_n'])} | {c.of(ex['rank_ca']['regional'], ex['rank_ca']['regional_n'])} | largest surplus | IMF WEO Oct 2026 |
| Current account balance, % of GDP | {PRE} | {c.signed(ex['rank_ca_pre']['value'])}% | {c.of(ex['rank_ca_pre']['global'], ex['rank_ca_pre']['global_n'])} | {c.of(ex['rank_ca_pre']['regional'], ex['rank_ca_pre']['regional_n'])} | largest surplus | IMF WEO Oct 2026 |
| Real effective exchange rate change | {peg['reer_from']}-{L} | {c.signed(peg['rank_reer_change']['value'])}% | not possible (Africa-only series, no WDI REER for Senegal) | {c.of(peg['rank_reer_change']['regional'], peg['rank_reer_change']['regional_n'])} | smallest real appreciation | IMF Africa REO Oct 2026 |
| Inflation among the 8 WAEMU countries | {y25} average | {f(w['ranks'][y25]['sen'])}% | not applicable | {w['ranks'][y25]['rank']} of {w['ranks'][y25]['n']} (WAEMU only) | lowest inflation | BCEAO bulletin {c.month_label(latest)} |
| Inflation among the 8 WAEMU countries | {c.month_label(latest)} | {f(w['ranks'][latest]['sen'])}% | not applicable | {w['ranks'][latest]['rank']} of {w['ranks'][latest]['n']} (WAEMU only) | lowest inflation | BCEAO bulletin {c.month_label(latest)} |

The growth row uses the IMF file. Section 2 ranks the same {L} growth at {c.of(gr['rank_growth_wdi_s2']['global'], gr['rank_growth_wdi_s2']['global_n'])} worldwide and {c.of(gr['rank_growth_wdi_s2']['regional'], gr['rank_growth_wdi_s2']['regional_n'])} in Sub-Saharan Africa on World Bank WDI data (chart s2-macro-ranks), so the two pages give different ranks for the same year, because the IMF file has a {L} value for {gr['rank_growth']['global_n']} economies and the WDI file for {gr['rank_growth_wdi_s2']['global_n']}.

N counts World Bank economies (every economy in our country list that has a World Bank region, aggregates excluded) with a value in the IMF file. The IMF's codes for {c.names_list([c.nm(v) for v in c.IMF_TO_WB.values()])} differ from the World Bank's and are mapped before ranking, so both count. Economies in the IMF file that the World Bank does not list ({c.names_list(c.imf_non_wb_names())}) are left out, which is why N is below the file's economy count. No rank is given for export shares, monthly trade values or sector shares, because a rank on those would compare a brand-new producer with long-standing ones and mean nothing for the question asked here.
"""

disagree = f"""## Source choices and disagreements

- Current account: IMF WEO is the main line (s9-current-account). World Bank MPO April 2026 and BCEAO are drawn dotted and footnoted. WDI's series for Senegal stops in {ex['wdi_ca_last_year']} (chart s3-current-account), so it is not used here.
- Debt: IMF WEO general government gross debt is the main line (s9-debt). World Bank MPO (central government perimeter) is dotted. The revised central government figures in the IMF's {REVISION_MONTH} press release ({ex['debt_revision']['end_2023']}% end-2023, {ex['debt_revision']['end_2024']}% end-{OIL}), which the authorities adopted after a reconciliation by an outside audit firm, are quoted in the note. The Court of Auditors' report of {AUDIT_REPORT_MONTH} is an earlier, separate step (s9-timeline), so no text in this section credits the revised figures to "the audit".
- Fiscal chart quotes, moved here from the s9-fiscal-balance note to keep it short. IMF Country Report 19/28, paragraph 35: "{ex['revenue_plan_2019']['quote_para35']}". {ex['ten_percent_source']}: "{ex['ten_percent_quote']}". IMF Press Release 26/216 on the overall deficit: "{ex['imf_deficit_quote']}". The WEO gives {f(-ex['balance'][OIL])}% of GDP for {OIL} and {f(-ex['balance'][L])}% for {L}, the IMF staff {f(ex['imf_deficit_2024'])}% and {f(ex['imf_deficit_2025'])}%, which is why the note says "close to" and not "matching".
- Growth: IMF WEO and Africa REO for actuals, World Bank MPO for 2026-2028 forecasts (dotted, `preliminary_x`).
- FDI: not rebuilt here. The page cites s6-inflows-gdp (WDI basis, 2025 preliminary) and s6-inflows-by-instrument. The IMF net FDI ratios ({f(ex['net_fdi'][PRE])}% of GDP in {PRE}, {f(ex['net_fdi'][L])}% in {L}) appear only in the current account note.
- Trade: BACI to {OIL}, Senegal's own Comtrade report for {L} (labeled), ANSD for months (CFA francs, never mixed with US dollar series).
- First LNG shipments: the year is the year ANSD's LNG line first turns positive ({c.month_label(mo['lng_first_month'])}), and BCEAO's March 2026 monetary policy report records the start of LNG shipments from Senegal in {LNG_YEAR} ({GHA_LNG_PARA_PAGE[0]}, quote checked by script). The page credits both, next to each other. No approved source gives the cargo date.
- Ghana comparison: BACI world tables (HS2 for the export shares, HS4 for the check that chapter 71 is gold), World Bank WDI for oil rents and sector shares, IMF WEO and Africa REO for the macro ratios, the World Bank's {GHA_PLAN_MONTH} project document and {GHA_UPDATE_MONTH} Ghana Economic Update for Ghana's oil start, and BCEAO's 2024 report for the CFA franc against the cedi. Complexity rank and remoteness were left out on purpose.
- All IMF, World Bank and BCEAO ratios are on their own GDP basis, an exception to the World Bank WDI GDP used for every other ratio on the site. We reviewed the exception and kept it, and every chart in this section that shows one of these ratios footnotes it, that is the debt, fiscal balance and current account charts, the Ghana table and the watch table (limit 4 gives the reason).
- ANSD December {L} total exports have two posted versions, found when the monthly bulletins were pulled. We use the one posted in {POSTED_MONTH}, the most recent. The oil lines agree in both.
"""

charts_list = "## Charts in this section (" + str(len(CHART_IDS)) + ")\n\n" + "\n".join(f"- `{cid}`: {title(cid)}" for cid in CHART_IDS) + "\n"

fields = """## Fields added to the chart files for the app

- `events`: list of `{id, x, date, label, description, priority, sources}` on s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account (first oil, first GTA well, first LNG month). The same information is in each note, so nothing is lost if the app does not draw them.
- `preliminary_x`: years to draw lighter (World Bank estimates and forecasts) on s9-growth-split, s9-debt, s9-fiscal-balance, s9-current-account.
- `series[].forecast: true` and `series[].dash` ("dot" or "dash") on the World Bank, BCEAO and secondary IMF series.
- `rank.global: null` with `rank.global_n: 0` on s9-rer-under-peg, where only a Sub-Saharan rank exists.
- s9-export-mix uses string x values (years plus "2025 (Senegal's report)") and s9-monthly-* use "YYYY-MM" strings.
"""

handoffs = f"""## Hand-offs

- Page text (`content/s9.md`): place every chart with `[[chart:<id>]]` on its own line, in the order of the chart list above. Use the framing sentence and the limits list as written. The owners and partners come from s9-timeline (the IMF's table of {OWNERS_MONTH} and BCEAO's {OIL} report). Do not state {c.names_list(NOT_STATED)} (in no approved source).
- Settled at our second review: the GDP basis exception above, the {POSTED_MONTH} posting of ANSD's December {L} totals, and keeping the World Bank "at capacity" quote next to ANSD's {c.signed(mo['jan_sep_change_pct']['crude_mt'])}% tonnes.
- data-puller: ANSD quarterly GDP (https://www.ansd.sn/node/13548 and https://www.ansd.sn/node/13518) would add quarterly non-oil GDP. Not needed for this version.
"""

parts = [head, row91, row92, rowx2, ranks, disagree, charts_list, fields, handoffs]
for p in parts:
    for line in p.splitlines():
        c.check_text(line, "takeaways.md")
OUT.write_text("\n".join(parts), encoding="utf-8")
print(f"wrote {OUT.relative_to(c.ROOT)}")
