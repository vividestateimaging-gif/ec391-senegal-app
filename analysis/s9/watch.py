"""s9-what-to-watch: the indicators that would show Dutch disease, their latest reading, and what a bad sign would look
like. Every reading comes from the facts the other section 9 scripts computed (run them first). Writes facts/watch.json.
Run: .venv/bin/python analysis/s9/watch.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402
from external_fiscal import GDP_BASIS  # noqa: E402  one wording of the GDP-basis footnote for every section 9 ratio chart

SCRIPT = "analysis/s9/watch.py"
NOTE_MAX = 1500   # chart notes stay under 1,500 characters (shortened at our third review)


def main() -> None:
    f = c.fmt
    oil, mo, peg, gr, ex = (c.read_facts(n) for n in ("oil_arrival", "monthly", "peg", "growth", "external"))
    L, pre, oily = str(c.LAST_YEAR), str(c.PRE_OIL_YEAR), str(c.OIL_YEAR)
    w = peg["waemu"]
    y25 = [k for k in w["cats"] if len(k) == 4][-1]
    latest = w["latest_month"]
    ct = oil["comtrade"]
    sh = gr["shares"]
    j25, j26 = mo["jan_sep"]["2025"], mo["jan_sep"]["2026"]

    # BCEAO primary income balance (profits and interest paid abroad), the GDP vs GNI channel from class
    bc = c.bceao()
    pi = bc[(bc["table"] == "T1_current_account") & (bc["item"] == "primary_income")].copy()
    pi["year"] = pi["year"].astype(int)
    prim = {int(y): float(v) for y, v in zip(pi["year"], pi["value"])}
    gdp = bc[(bc["table"] == "T1_current_account") & (bc["item"] == "nominal_gdp")].copy()
    gdp["year"] = gdp["year"].astype(int)
    ngdp = {int(y): float(v) for y, v in zip(gdp["year"], gdp["value"])}
    prim_pct = {y: prim[y] / ngdp[y] * 100 for y in prim if y in ngdp}
    py = sorted(prim_pct)

    rows = [
        ["Inflation gap with the euro area (the price channel)",
         f"{c.signed(peg['gap'][L])} points in {L}, {c.signed(peg['gap'][oily])} in {oily}",
         "Senegal's inflation staying above the euro area's for several years in a row",
         "World Bank WDI (s9-inflation-gap)"],
        ["Inflation against the other CFA franc countries",
         f"{y25}: {f(w['ranks'][y25]['sen'])}% against a WAEMU average of {f(w['ranks'][y25]['waemu'])}%, rank {w['ranks'][y25]['rank']} of {w['ranks'][y25]['n']} (1 = lowest). "
         f"{c.month_label(latest)}: {f(w['ranks'][latest]['sen'])}% against {f(w['ranks'][latest]['waemu'])}%, rank {w['ranks'][latest]['rank']} of {w['ranks'][latest]['n']}",
         "Senegal persistently above the zone average, which it was in 2025 but not in September 2026",
         "BCEAO monthly bulletin (s9-waemu-inflation)"],
        ["Bilateral real exchange rate against the euro area (ours)",
         f"{f(peg['bilateral'][L])} in {L} (2010 = 100), {c.signed(peg['changes']['bilateral_pct'])}% since {peg['reer_from']}",
         "A rising index, which under the peg can only come from Senegalese prices",
         "Our calculation from World Bank WDI inflation (s9-rer-under-peg)"],
        ["IMF real effective exchange rate",
         f"{f(peg['reer'][L])} in {L} (2010 = 100), {c.signed(peg['changes']['reer_pct'])}% since {peg['reer_from']}, rank {c.of(peg['rank_reer_change']['regional'], peg['rank_reer_change']['regional_n'])} in Sub-Saharan Africa (1 = smallest rise)",
         "Further real appreciation that is not explained by the euro or by partner currencies",
         "IMF Africa Regional Economic Outlook (s9-rer-under-peg)"],
        ["Growth outside oil and gas",
         f"{f(gr['nonoil'][L])}% in {L} and {f(gr['nonoil'][oily])}% in {oily}, against {f(gr['nonoil_pre_avg'])}% a year in {gr['pre_window'][0]}-{gr['pre_window'][1]}. "
         f"IMF staff: {f(gr['q1_2026_nonoil_value'])}% year on year in Q1 2026",
         "Non-oil growth staying below its pre-oil average once the debt crisis fades",
         "IMF Africa REO and press release (s9-growth-split)"],
        ["Non-oil exports (total minus HS 2709, 2710 and 2711)",
         f"{f(ct[L]['nonoil_bn'])} billion US dollars in {L}, {f(ct[oily]['nonoil_bn'])} billion in {oily}, {f(ct[pre]['nonoil_bn'])} billion in {pre} (Senegal's own report)",
         "Falling non-oil exports, fish and chemicals in particular, while oil exports rise",
         "UN Comtrade, Senegal as reporter (s9-export-mix)"],
        ["Manufacturing share of GDP (the resource movement channel)",
         f"{f(sh['NV.IND.MANF.ZS'][L])}% in {L}, {f(sh['NV.IND.MANF.ZS'][pre])}% in {pre}, {f(sh['NV.IND.MANF.ZS'][str(gr['share_first_year'])])}% in {gr['share_first_year']}",
         "A faster decline after 2024 than before it, with services rising",
         "World Bank WDI (s9-sector-shares)"],
        ["Government revenue and the oil take",
         f"Revenue excluding grants {f(ex['revenue'][L])}% of GDP in {L}, {f(ex['revenue'][pre])}% in {pre}. Actual oil and gas revenue for {oily} and {L} not yet published by an approved source. "
         f"IMF 2019 plan: {ex['revenue_plan_2019']['summary']}",
         "A revenue jump spent on non-traded goods and wages, rather than saved in the two funds or used to cut debt",
         "IMF Africa REO and country reports (s9-fiscal-balance)"],
        ["Public debt",
         f"{f(ex['debt'][L])}% of GDP in {L} (IMF WEO), rank {c.rank_text(ex['rank_debt'])} (1 = lowest). World Bank: {f(ex['debt_wb'][L])}% in {L}, {f(ex['debt_wb'][max(ex['debt_wb'], key=int)])}% forecast for {max(ex['debt_wb'], key=int)}. "
         f"New IMF program agreed at staff level on 1 September 2026",
         "Borrowing against future oil revenue, which is the Norway lesson in reverse",
         "IMF WEO, World Bank MPO, IMF press release (s9-debt)"],
        ["Current account",
         f"{c.signed(ex['ca'][L])}% of GDP in {L} (IMF), {c.signed(ex['ca_wb'][L])}% (World Bank), from {c.signed(ex['ca'][pre])}% in {pre}",
         "The balance swinging with the oil price, as class showed for oil exporters, and widening again if volumes fall",
         "IMF WEO, World Bank MPO, BCEAO (s9-current-account)"],
        ["Profits and interest paid abroad (GDP versus GNI)",
         f"BCEAO primary income balance {c.signed(prim_pct[py[-1]])}% of GDP in {py[-1]}, {c.signed(prim_pct[py[-2]])}% in {py[-2]} (negative = net payments abroad)",
         "A larger primary income deficit as foreign operators repatriate oil profits, so GNI grows less than GDP",
         "BCEAO balance of payments 2024, Tableau 1"],
        ["Crude volumes (the plateau)",
         f"January to September 2026: {f(j26['crude_mt'], 2)} million tonnes, {c.signed(mo['jan_sep_change_pct']['crude_mt'])}% on the same months of 2025. "
         f"World Bank: output already at capacity, easing from its 2025 peak",
         "Tonnes falling from 2026 on while export values depend on the oil price",
         "ANSD monthly bulletins, World Bank MPO (s9-monthly-tonnes)"],
    ]
    n_annual = c.months_between(mo["first_oil"]["month"], f"{L}-12")
    n_monthly = c.months_between(mo["first_oil"]["month"], mo["periods"][1])
    # GDP-basis footnote. The revenue, debt and current account rows repeat IMF and World Bank ratios on each source's own GDP
    # (the exception our second review kept, widened to every section 9 ratio). It is footnoted here in the same words as on the
    # source charts (final recheck, number verifier: this table was the one section 9 chart without it).
    note = (f"Each row names an indicator, its latest reading from our charts, and what a Dutch disease signal would look like. "
            f"Readings are from the IMF (WEO and Africa REO, October 2026), World Bank WDI and the April 2026 Macro Poverty Outlook, "
            f"BCEAO's 2024 balance of payments report and {c.month_label(latest)} statistical bulletin, UN Comtrade (Senegal's own reports) "
            f"and ANSD's monthly bulletins to {c.month_label(mo['periods'][1])}. {GDP_BASIS}: the IMF and World Bank ratios in the revenue, "
            f"debt and current account rows are each source's own, on its own GDP, as on the debt, fiscal and current account charts. The "
            f"manufacturing share is World Bank WDI's ratio, on WDI GDP. The primary income balance is BCEAO's figure in billion CFA "
            f"francs divided by BCEAO's nominal GDP from the same table. Only {n_annual} months of production sit in the annual data (first oil "
            f"{c.date_label(mo['first_oil']['date'])} to end-{L}) and {n_monthly} months in ANSD's monthly data (to {c.month_label(mo['periods'][1])}). "
            f"Dutch disease is a multi-year process, so none of these readings can confirm or rule it out yet.")
    if len(note) > NOTE_MAX:
        raise ValueError(f"s9-what-to-watch note is {len(note)} characters, over the {NOTE_MAX} limit")
    take = (f"As of the latest data none of the price or sector indicators shows Dutch disease: inflation is below the euro area's, the "
            f"bilateral real rate is lower than before oil, non-oil exports grew and manufacturing's slide predates oil. The live risks are "
            f"fiscal and external: debt near {f(ex['debt'][L], 0)}% of GDP in {L}, oil revenue still unpublished, a current account that will move "
            f"with the oil price, and a production plateau the World Bank already expects.")
    c.write_chart({
        "id": "s9-what-to-watch",
        "title": "What to watch: the indicators that would show Dutch disease, and where they stand",
        "subtitle": "Latest readings from the section 9 charts, with the bad sign to look for",
        "type": "table",
        "units": "mixed, stated in each row",
        "data": {"columns": ["What to watch", "Latest reading", "What would signal Dutch disease", "Source (chart)"], "rows": rows},
        "sources": [c.src_imf("PCPIPCH", "inflation, all economies"), c.src_imf("EREER", "real effective exchange rate"),
                    c.src_imf("NGDPXO_RPCH", "real non-oil GDP growth"), c.src_imf("GGXWDG_NGDP", "general government gross debt"),
                    c.src_imf("BCA_NGDPD", "current account balance"), c.src_imf("GGRXG_GDP", "revenue excluding grants"),
                    c.src_wdi_t18("FP.CPI.TOTL.ZG", "inflation"), c.src_wdi_t18("NV.IND.MANF.ZS", "manufacturing value added, % of GDP"),
                    c.src_comtrade(c.FIRST_FULL_OIL_YEAR, "exports by chapter"), c.src_ansd(), c.src_mpo(),
                    c.src_from_rows(pi, "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (primary income and nominal GDP)"),
                    c.src_from_rows(c.bceao()[c.bceao()["table"] == "BMS_T2.3.2.1_inflation"], f"BCEAO, Bulletin mensuel des statistiques, {c.month_label(latest)}")],
        "note": note, "takeaway": take, "rubric_rows": ["9.2", "X2"], "script": SCRIPT,
    })
    c.write_facts("watch", {"rows": rows, "primary_income_pct_gdp": prim_pct, "primary_income_bn": prim})
    print("s9-what-to-watch written")


if __name__ == "__main__":
    main()
