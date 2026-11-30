"""Debt, fiscal and external context: s9-debt (general government gross debt with peers and the World Bank line),
s9-fiscal-balance (revenue excluding grants and the overall balance), s9-current-account (IMF, BCEAO and World Bank
current account, IMF trade balance). Writes analysis/s9/facts/external.json.
Run: .venv/bin/python analysis/s9/external_fiscal.py
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/external_fiscal.py"
YEARS = list(range(c.START_YEAR, c.LAST_YEAR + 1))
L = c.LAST_YEAR
IMF_SSA = "SSA"     # IMF DataMapper analytical group "Sub-Saharan Africa" (not the WEO region series, which differs)
# Shared GDP-basis footnote. Other pages divide by World Bank WDI GDP. The debt and current account charts keep each
# source's own ratio (an exception our second review kept), and the fiscal chart carries the same footnote because its
# IMF and World Bank series also come only as shares of GDP (fix round 1, number-verifier section 3 item 1).
GDP_BASIS = "Other pages on this site divide by World Bank WDI GDP. This chart is an exception"


def series_for(piv, iso: str, years: list[int]) -> list:
    return [None if (y not in piv.columns or iso not in piv.index or piv.loc[iso, y] != piv.loc[iso, y]) else float(piv.loc[iso, y]) for y in years]


def revenue_plan() -> dict:
    """The IMF's January 2019 hydrocarbon revenue plan, every figure and year read from a quote that timeline_facts.py
    found in the saved Country Report 19/28. Table 3 (PDF p.12) gives the first production years the IMF then expected
    and a 2024-40 average, paragraph 35 (PDF p.22) the 25-year average and the 2030 peak. Nothing here is typed, and the
    value columns of the timeline rows must agree with the quotes (fix round 1, claims-report failed claim 3)."""
    row_q = c.timeline_field("imf_2019_revenue_projection", "quote")      # "of which hydrocarbon - - - 0.5% 0.9% 1.6%"
    head_q = c.timeline_field("imf_2019_revenue_table_years", "quote")    # "2019 2020 2021 2022 2023 2024-40 (avg)"
    para_q = c.timeline_field("imf_2019_revenue_peak_2030", "quote")
    if para_q != c.timeline_field("imf_2019_revenue_25yr_avg", "quote"):
        raise ValueError("the peak and 25-year average rows must quote the same sentence of paragraph 35")
    cells = re.findall(r"\d+(?:\.\d+)?%|(?<= )-(?= |$)", row_q.split("hydrocarbon", 1)[1])
    m = re.fullmatch(r"((?:\d{4} )+)(\d{4})-(\d{2}) \(avg\)", head_q)
    if not m:
        raise ValueError(f"Table 3 header quote has an unexpected form: {head_q!r}")
    years = m.group(1).split()
    avg_from, avg_to = m.group(2), m.group(2)[:2] + m.group(3)
    cols = years + [f"{avg_from}-{avg_to}"]
    if len(cells) != len(cols):
        raise ValueError(f"Table 3 hydrocarbon row has {len(cells)} cells for {len(cols)} columns: {cells} vs {cols}")
    vals = {col: cell.rstrip("%") for col, cell in zip(cols, cells) if cell != "-"}
    first = {col: v for col, v in vals.items() if "-" not in col}
    avg_cols = [col for col in vals if "-" in col]
    if not first or len(avg_cols) != 1:
        raise ValueError(f"Table 3 hydrocarbon row: expected first-year cells and one average cell, got {vals}")
    lo, hi = c.timeline_field("imf_2019_revenue_projection", "value").split(" to ")
    nums = [float(v) for v in vals.values()]
    if (float(lo), float(hi)) != (min(nums), max(nums)):
        raise ValueError(f"Table 3 row value column '{lo} to {hi}' does not span its cells {vals}")
    pk = re.search(r"around (\d+(?:\.\d+)?) percent of GDP at peak production in (\d{4})", para_q)
    av = re.search(r"average about (\d+(?:\.\d+)?) percent of GDP per year over a (\d+)-year period", para_q)
    if not pk or not av:
        raise ValueError(f"paragraph 35 quote has an unexpected form: {para_q!r}")
    if float(pk.group(1)) != float(c.timeline_field("imf_2019_revenue_peak_2030", "value")):
        raise ValueError("peak row: the value column differs from the quote")
    if float(av.group(1)) != float(c.timeline_field("imf_2019_revenue_25yr_avg", "value")):
        raise ValueError("25-year average row: the value column differs from the quote")
    items = list(first.items())
    first_text = c.names_list([f"{v}% of GDP in {y}" if i == 0 else f"{v}% in {y}" for i, (y, v) in enumerate(items)])
    return {"first_years": first, "first_years_text": first_text, "avg_from": avg_from, "avg_to": avg_to, "avg": vals[avg_cols[0]],
            "range": f"{lo} to {hi}", "peak_pct": pk.group(1), "peak_year": pk.group(2), "avg25_pct": av.group(1),
            "avg25_years": av.group(2), "quote_para35": para_q,
            # one phrase for the limits and the watch table, so every text names the same figures
            "summary": (f"{first_text}, {vals[avg_cols[0]]}% a year on average over {avg_from} to {avg_to}, about {av.group(1)}% over "
                        f"{av.group(2)} years and around {pk.group(1)}% at the {pk.group(2)} peak")}


def main() -> None:
    f = c.fmt
    names = c.names()
    peers = c.peer_isos()
    fo = c.first_oil()
    ev = [{"id": "first_oil", "x": c.OIL_YEAR, "date": fo["date_or_period"], "label": "First oil (June 2024)",
           "description": f"Sangomar first oil on {c.date_label(fo['date_or_period'])} (BCEAO).", "priority": "core",
           "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
    tl = c.load("s9_case_timeline.csv").set_index("event_id")

    # ---- debt ---------------------------------------------------------------------------------------------------------
    debt = c.imf_series("GGXWDG_NGDP")
    rk_d = c.rank_of(debt[L], c.FOCUS, higher_is_better=False)
    rk_d_pre = c.rank_of(debt[c.PRE_OIL_YEAR], c.FOCUS, higher_is_better=False)
    wb_debt, wb_flag = c.mpo_values("debt_pct_gdp")
    wb_years = sorted(wb_debt)
    sen_debt = {y: float(debt.loc[c.FOCUS, y]) for y in YEARS}
    rev23, rev24 = tl.loc["debt_revision_2023"], tl.loc["debt_revision_2024"]
    # IMF press release 25/282 keeps two events apart: the Court of Auditors' report (February 2025) and the later
    # reconciliation by an outside audit firm that led the authorities to revise end-2023 central government debt. Both
    # figures come from the checked quote, the months from the rows' date columns, so nothing here is typed.
    rev_before, rev_after = c.timeline_revision("debt_revision_2023")
    audit_report_month = c.timeline_month("audit_2025")
    revision_month = c.timeline_month("debt_revision_2023")
    series = [{"name": names[c.FOCUS] + " (IMF WEO, general government)", "iso3": c.FOCUS, "x": YEARS, "y": series_for(debt, c.FOCUS, YEARS)}]
    series.append({"name": "Senegal (World Bank MPO April 2026, with forecast)", "iso3": c.FOCUS, "x": wb_years,
                   "y": [wb_debt[y] for y in wb_years], "dash": "dot", "forecast": True})
    for p in peers:
        series.append({"name": names[p], "iso3": p, "x": YEARS, "y": series_for(debt, p, YEARS)})
    # The line is the IMF's analytical group "Sub-Saharan Africa" (DataMapper group code SSA), not the WEO region series,
    # and its name and the note say so (Gate 3, G3.11).
    series.append({"name": "Sub-Saharan Africa (IMF analytical group)", "iso3": c.SSA_CODE, "x": YEARS, "y": series_for(debt, IMF_SSA, YEARS)})
    note = (f"General government gross debt in percent of GDP from the IMF World Economic Outlook (October 2026) for Senegal, "
            f"{c.names_list([names[p] for p in peers])} and the IMF's Sub-Saharan Africa analytical group (DataMapper group code "
            f"{IMF_SSA}, not the WEO region series). The dotted line is the World Bank's "
            f"April 2026 Macro Poverty Outlook debt series for Senegal ({c.flag_spans({y: wb_flag[y] for y in wb_years})}). The sources cover "
            f"different perimeters: the IMF WEO gives {f(sen_debt[c.PRE_OIL_YEAR])}% for {c.PRE_OIL_YEAR}, {f(sen_debt[c.OIL_YEAR])}% for "
            f"{c.OIL_YEAR} and {f(sen_debt[L])}% for {L}, the World Bank {f(wb_debt[2023])}%, {f(wb_debt[2024])}% and {f(wb_debt[2025])}%, "
            f"and the IMF's {revision_month} statement puts central government debt at {rev_after}% at end-2023 (revised from {rev_before}% "
            f"after a reconciliation by an outside audit firm, which followed the Court of Auditors' report of {audit_report_month}) and "
            f"{rev24['value']}% at end-2024 (quote: '{rev23['quote']}'). Whichever perimeter is used, the ratio rose by about "
            f"{f(sen_debt[L] - sen_debt[2019], 0)} points of GDP between 2019 and {L} on the IMF series. Senegal's {L} ratio ranks "
            f"{c.rank_text(rk_d)} (1 = lowest debt), against {c.rank_text(rk_d_pre)} in {c.PRE_OIL_YEAR}. {GDP_BASIS}: each ratio is the "
            f"IMF's or the World Bank's own, on its own GDP, because the approved files give these debt series only as shares of GDP, not "
            f"as amounts in a currency.")
    take = (f"Oil arrived into a debt crisis. Government debt was {f(sen_debt[L], 0)}% of GDP in {L} on the IMF's series, up from "
            f"{f(sen_debt[2019], 0)}% in 2019, and ranks {c.rank_text(rk_d)} (1 = lowest). After the Court of Auditors' report of "
            f"{audit_report_month}, a reconciliation by an outside audit firm led the authorities to revise the end-2023 central government "
            f"figure from {rev_before}% to {rev_after}% of GDP (IMF press release, {revision_month}), so the first oil money met a government "
            f"that had already borrowed against it.")
    c.write_chart({
        "id": "s9-debt",
        "title": f"Oil arrived into a debt crisis: general government gross debt, {YEARS[0]}-{L}, with the World Bank's line to {wb_years[-1]}",
        "subtitle": "Percent of GDP, IMF WEO for Senegal and peers, World Bank MPO April 2026 for Senegal (dotted)",
        "type": "line", "x_label": "Year", "y_label": "Gross government debt, percent of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "events": ev,
        "preliminary_x": [y for y in wb_years if wb_flag[y] != "actual"],
        "rank": c.rank_block(rk_d, L, "General government gross debt, % of GDP, IMF WEO (1 = lowest)"),
        "data": {"series": series},
        "sources": [c.src_imf("GGXWDG_NGDP", "general government gross debt, % of GDP, all economies"), c.src_mpo(),
                    c.src_press("pr25282_2025-08-26_staff-visit-senegal.html", "IMF Press Release 25/282 (26 Aug 2025): central government debt revised after an outside audit firm's reconciliation"),
                    c.src_regions()],
        "note": note, "takeaway": take, "rubric_rows": ["9.1", "9.2"], "script": SCRIPT,
    })

    # ---- fiscal balance and revenue -----------------------------------------------------------------------------------
    rev = c.imf_series("GGRXG_GDP")
    bal = c.imf_series("GGXCNL_NGDP")
    sen_rev = {y: float(rev.loc[c.FOCUS, y]) for y in YEARS}
    sen_bal = {y: float(bal.loc[c.FOCUS, y]) for y in YEARS}
    wb_bal, wb_bflag = c.mpo_values("fiscal_balance_pct_gdp")
    wb_byears = sorted(wb_bal)
    plan = revenue_plan()
    ten = tl.loc["law_2022_ten_percent"]
    d24, d25 = c.case_fact("fiscal_deficit_2024_imf"), c.case_fact("fiscal_deficit_2025_imf")
    # Kept under 1,500 characters (Gate 3, G3.18): the 2019 plan uses the one summary phrase that the limits and the watch
    # table also use, and the three verbatim quotes (paragraph 35, the 2022 law, the IMF staff deficits) moved to
    # analysis/s9/takeaways.md through the facts written below. "Close to", not "matching" (G3.5): the WEO and the IMF
    # staff agree for the last year but differ for the first-oil year.
    note_f = (f"Government revenue excluding grants (IMF Africa Regional Economic Outlook) and the general government overall balance "
              f"(IMF World Economic Outlook), percent of GDP, Senegal. The dotted line is the World Bank's April 2026 fiscal balance "
              f"({c.flag_spans({y: wb_bflag[y] for y in wb_byears})}). Revenue was {f(sen_rev[c.PRE_OIL_YEAR])}% of GDP in {c.PRE_OIL_YEAR}, "
              f"{f(sen_rev[c.OIL_YEAR])}% in {c.OIL_YEAR} and {f(sen_rev[L])}% in {L}, so no oil windfall is visible yet. The IMF's January 2019 "
              f"plan projected hydrocarbon revenue of {plan['summary']} (Country Report 19/28, Table 3 and paragraph 35). The 2022 "
              f"hydrocarbon revenue law sends at least {ten['value']}% of oil and gas revenue to an intergenerational fund each year "
              f"({ten['source_name']}). Actual oil and gas revenue for {c.OIL_YEAR} and {L} is not yet in a published approved source. "
              f"The overall deficit was {f(-sen_bal[c.OIL_YEAR])}% of GDP in {c.OIL_YEAR} and {f(-sen_bal[L])}% in {L} on the WEO, close to "
              f"the IMF staff figures of {d24['value']}% and {d25['value']}% (IMF Press Release 26/216). "
              f"{GDP_BASIS}: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved IMF and World Bank files "
              f"give these revenue and balance series only as shares of GDP, not as amounts in a currency.")
    take_f = (f"Revenue has barely moved: {f(sen_rev[c.PRE_OIL_YEAR])}% of GDP in {c.PRE_OIL_YEAR} and {f(sen_rev[L])}% in {L}. The IMF's "
              f"2019 plan expected the oil take to start small ({plan['first_years_text']}), to average about {plan['avg25_pct']}% of GDP a "
              f"year over {plan['avg25_years']} years and to reach around {plan['peak_pct']}% at the {plan['peak_year']} peak. Part of it is "
              f"parked by law. So the spending effect that drives Dutch disease was planned to be moderate and to build toward "
              f"{plan['peak_year']}, not to be absent. The deficit fell from {f(-sen_bal[c.OIL_YEAR])}% of GDP in {c.OIL_YEAR} to "
              f"{f(-sen_bal[L])}% in {L} through consolidation, not oil.")
    c.write_chart({
        "id": "s9-fiscal-balance",
        "title": f"No windfall in the budget yet: revenue and the overall balance, Senegal, {YEARS[0]}-{L}, World Bank line to {wb_byears[-1]}",
        "subtitle": "Percent of GDP, IMF Africa REO and WEO, World Bank MPO April 2026 (dotted)",
        "type": "line", "x_label": "Year", "y_label": "Percent of GDP",
        "units": "percent of GDP",
        "events": ev,
        "preliminary_x": [y for y in wb_byears if wb_bflag[y] != "actual"],
        "data": {"series": [
            {"name": "Revenue excluding grants (IMF Africa REO)", "iso3": c.FOCUS, "x": YEARS, "y": [sen_rev[y] for y in YEARS]},
            {"name": "Overall fiscal balance (IMF WEO)", "iso3": c.FOCUS, "x": YEARS, "y": [sen_bal[y] for y in YEARS]},
            {"name": "Overall fiscal balance (World Bank MPO April 2026, with forecast)", "iso3": c.FOCUS, "x": wb_byears,
             "y": [wb_bal[y] for y in wb_byears], "dash": "dot", "forecast": True},
        ]},
        "sources": [c.src_imf("GGRXG_GDP", "government revenue excluding grants, % of GDP"),
                    c.src_imf("GGXCNL_NGDP", "general government net lending or borrowing, % of GDP"), c.src_mpo(),
                    c.src_country_report("CR19-28_2019-01_senegal_selected-issues.pdf", "IMF Country Report 19/28, Selected Issues (Jan 2019), Table 3 and paragraph 35: projected hydrocarbon revenue, the 25-year average and the 2030 peak"),
                    c.src_country_report("CR23-250_2023-07_senegal_program-request.pdf", "IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law"),
                    c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"].isin(["fiscal_deficit_2024_imf", "fiscal_deficit_2025_imf"])],
                                    "IMF Press Release 26/216 (22 June 2026): overall fiscal deficit 2024 and 2025")],
        "note": note_f, "takeaway": take_f, "rubric_rows": ["9.2", "X2"], "script": SCRIPT,
    })

    # ---- current account --------------------------------------------------------------------------------------------
    ca = c.imf_series("BCA_NGDPD")
    bt = c.imf_series("BT_GDP")
    bx = c.imf_series("BX_GDP")
    ttt = c.imf_series("TTT")
    bfd = c.imf_series("BFD_GDP")
    rk_ca = c.rank_of(ca[L], c.FOCUS, higher_is_better=True)
    rk_ca_pre = c.rank_of(ca[c.PRE_OIL_YEAR], c.FOCUS, higher_is_better=True)
    sen_ca = {y: float(ca.loc[c.FOCUS, y]) for y in YEARS}
    sen_bt = {y: float(bt.loc[c.FOCUS, y]) for y in YEARS}
    sen_bx = {y: float(bx.loc[c.FOCUS, y]) for y in YEARS}
    sen_ttt = {y: float(ttt.loc[c.FOCUS, y]) for y in YEARS}
    sen_bfd = {y: float(bfd.loc[c.FOCUS, y]) for y in YEARS}
    bc = c.bceao()
    bca = bc[(bc["table"] == "T1_current_account") & (bc["item"] == "current_account_pct_gdp")].copy()
    bca["year"] = bca["year"].astype(int)
    bceao_ca = {int(y): float(v) for y, v in zip(bca["year"], bca["value"])}
    bceao_years = sorted(bceao_ca)
    # The GDP-basis footnote (Gate 2 kept these ratios on each source's own GDP) states why no ratio here is on WDI GDP:
    # WDI's own current account series ends early, and BCEAO's amounts in CFA francs (Tableau 1) end with its last report
    # year. Both years are read from the clean files, and BCEAO's amounts must cover the same years as its ratios.
    wdi_ca = c.wdi_case("BN.CAB.XOKA.GD.ZS")
    wdi_ca_last = int(wdi_ca.loc[c.FOCUS].dropna().index.max())
    bca_amt = bc[(bc["table"] == "T1_current_account") & (bc["item"] == "current_account")].copy()
    bceao_amount_years = sorted(int(y) for y in bca_amt["year"])
    if bceao_amount_years != bceao_years or set(bca_amt["unit"]) != {"billion FCFA"}:
        raise ValueError(f"BCEAO current account amounts {bceao_amount_years} do not match its ratio years {bceao_years}")
    wb_ca, wb_cflag = c.mpo_values("current_account_pct_gdp")
    wb_cyears = sorted(wb_ca)
    series_ca = [
        {"name": "Current account (IMF WEO)", "iso3": c.FOCUS, "x": YEARS, "y": [sen_ca[y] for y in YEARS]},
        {"name": "Trade balance, goods and services (IMF Africa REO)", "iso3": c.FOCUS, "x": YEARS, "y": [sen_bt[y] for y in YEARS], "dash": "dash"},
        {"name": "Current account (BCEAO balance of payments)", "iso3": c.FOCUS, "x": bceao_years, "y": [bceao_ca[y] for y in bceao_years], "dash": "dot"},
        {"name": "Current account (World Bank MPO April 2026, with forecast)", "iso3": c.FOCUS, "x": wb_cyears, "y": [wb_ca[y] for y in wb_cyears], "dash": "dot", "forecast": True},
    ]
    for p in peers:
        series_ca.append({"name": f"{names[p]} current account (IMF WEO)", "iso3": p, "x": YEARS, "y": series_for(ca, p, YEARS)})
    note_c = (f"Current account balance in percent of GDP. The main line is the IMF World Economic Outlook (October 2026). Two other approved "
              f"sources disagree for the oil years: BCEAO's balance of payments report gives {f(bceao_ca[c.OIL_YEAR])}% for {c.OIL_YEAR} and the "
              f"World Bank's April 2026 outlook {f(wb_ca[c.OIL_YEAR])}% for {c.OIL_YEAR} and {f(wb_ca[L])}% for {L}, against the IMF's "
              f"{f(sen_ca[c.OIL_YEAR])}% and {f(sen_ca[L])}%. The gap for {L} is large, so the size of the 2025 swing is uncertain even if its "
              f"direction is not. The dashed line is the IMF Africa REO trade balance in goods and services. Exports of goods and services were "
              f"{f(sen_bx[c.PRE_OIL_YEAR])}% of GDP in {c.PRE_OIL_YEAR} and {f(sen_bx[L])}% in {L}, and the terms of trade index (2010 = 100) "
              f"went from {f(sen_ttt[2022], 0)} in 2022 to {f(sen_ttt[L], 0)} in {L}. Net FDI fell from {f(sen_bfd[c.PRE_OIL_YEAR])}% of GDP "
              f"in {c.PRE_OIL_YEAR} to {f(sen_bfd[L])}% in {L} on the IMF series as the platforms moved from building to producing (chart "
              f"s6-inflows-gdp shows the WDI-basis FDI series, where 2025 is preliminary). Senegal's {L} current account ranks {c.rank_text(rk_ca)} "
              f"(1 = largest surplus), from {c.rank_text(rk_ca_pre)} in {c.PRE_OIL_YEAR}. {GDP_BASIS}, with each source's own ratio on "
              f"its own GDP: WDI's current account series for Senegal "
              f"stops in {wdi_ca_last} (chart s3-current-account), the IMF and World Bank series here come only as shares of GDP, and "
              f"BCEAO's amounts in CFA francs stop in {bceao_amount_years[-1]}, so no approved file gives a {L} amount to divide by WDI GDP.")
    take_c = (f"The external side moved first and fastest: the current account deficit went from {f(-sen_ca[c.PRE_OIL_YEAR])}% of GDP in "
              f"{c.PRE_OIL_YEAR}, when the platforms were being built with imported equipment and foreign money, to {f(-sen_ca[c.OIL_YEAR])}% in "
              f"{c.OIL_YEAR} and {f(-sen_ca[L])}% in {L} on the IMF's numbers (the World Bank puts the {L} deficit at {f(-wb_ca[L])}%). Senegal's rank moved from "
              f"{c.rank_text(rk_ca_pre)} to {c.rank_text(rk_ca)} (1 = largest surplus). This is the Norway pattern from class: borrow while you build, then export.")
    c.write_chart({
        "id": "s9-current-account",
        "title": f"The current account swing: Senegal, {YEARS[0]}-{L}, three sources and the World Bank's forecast to {wb_cyears[-1]}",
        "subtitle": "Percent of GDP. IMF WEO (main), BCEAO and World Bank MPO (dotted), IMF trade balance (dashed), peers via the switcher",
        "type": "line", "x_label": "Year", "y_label": "Balance, percent of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "events": ev,
        "preliminary_x": [y for y in wb_cyears if wb_cflag[y] != "actual"],
        "rank": c.rank_block(rk_ca, L, "Current account balance, % of GDP, IMF WEO (1 = largest surplus)"),
        "data": {"series": series_ca},
        "sources": [c.src_imf("BCA_NGDPD", "current account balance, % of GDP, all economies"),
                    c.src_imf("BT_GDP", "trade balance, % of GDP"), c.src_imf("BX_GDP", "exports of goods and services, % of GDP"),
                    c.src_imf("TTT", "terms of trade, 2010 = 100"), c.src_imf("BFD_GDP", "net FDI, % of GDP"),
                    c.src_from_rows(bca, "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (current account, % of GDP)"),
                    c.src_mpo(), c.src_regions()],
        "note": note_c, "takeaway": take_c, "rubric_rows": ["9.1", "9.2"], "script": SCRIPT,
    })

    c.write_facts("external", {
        "years": [YEARS[0], L],
        "debt": sen_debt, "debt_peers": {p: series_for(debt, p, [L])[0] for p in peers}, "debt_ssa": series_for(debt, IMF_SSA, [L])[0],
        "debt_wb": {int(y): wb_debt[y] for y in wb_years}, "debt_wb_flags": {int(y): wb_flag[y] for y in wb_years},
        "debt_revision": {"end_2023": float(rev23["value"]), "end_2024": float(rev24["value"]), "quote_2023": str(rev23["quote"])},
        "rank_debt": rk_d, "rank_debt_pre": rk_d_pre,
        "revenue": sen_rev, "balance": sen_bal, "balance_wb": {int(y): wb_bal[y] for y in wb_byears},
        "revenue_plan_2019": plan, "ten_percent_rule": str(ten["value"]),
        # the verbatim quotes that the fiscal note used to carry, now printed in takeaways.md by write_text.py
        "ten_percent_quote": str(ten["quote"]), "ten_percent_source": str(ten["source_name"]),
        "imf_deficit_2024": float(d24["value"]), "imf_deficit_2025": float(d25["value"]),
        "imf_deficit_quote": str(d24["quote"]),
        "ca": sen_ca, "ca_bceao": bceao_ca, "ca_wb": {int(y): wb_ca[y] for y in wb_cyears}, "ca_wb_flags": {int(y): wb_cflag[y] for y in wb_cyears},
        "trade_balance": sen_bt, "exports_gdp": sen_bx, "terms_of_trade": sen_ttt, "net_fdi": sen_bfd,
        "rank_ca": rk_ca, "rank_ca_pre": rk_ca_pre,
        "wdi_ca_last_year": wdi_ca_last, "bceao_amount_last_year": bceao_amount_years[-1],
    })
    print("s9-debt, s9-fiscal-balance, s9-current-account written")


if __name__ == "__main__":
    main()
