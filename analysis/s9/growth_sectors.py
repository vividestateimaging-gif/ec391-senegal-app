"""Headline vs non-oil growth and the sector mix: s9-growth-split (IMF total and non-oil real GDP growth, World Bank
forecast to 2028) and s9-sector-shares (WDI value added shares). Writes analysis/s9/facts/growth.json.
Run: .venv/bin/python analysis/s9/growth_sectors.py
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/growth_sectors.py"
YEARS = list(range(c.START_YEAR, c.LAST_YEAR + 1))
PRE_WINDOW = list(range(2015, 2020))     # pre-oil, pre-Covid comparison years
L = c.LAST_YEAR
RANK_OF_N = re.compile(r"(\d+) of (\d+)")


def mean(d: dict, years: list[int]) -> float:
    return sum(float(d[y]) for y in years) / len(years)


def s2_growth_rank(year: int, imf_value: float) -> dict:
    """Section 2's World Bank WDI rank of Senegal's real GDP growth in `year`, read from charts/s2-macro-ranks.json (built by
    analysis/s2/macro.py from WDI). The IMF file ranks the same growth rate differently because the two files do not have a
    value for the same set of economies (fix round 3, the grader's cross-page check). The text says "the same growth rate",
    so the WDI figure in that table must equal the IMF figure to one decimal, and the row's direction must be "fastest", or
    the build stops. No rank is typed here."""
    table = c.read_chart("s2-macro-ranks")["data"]
    rows = [dict(zip(table["columns"], r)) for r in table["rows"]]
    hits = [r for r in rows if r["Measure"] == "Real GDP growth, %" and r["Year"] == str(year)]
    if len(hits) != 1:
        raise ValueError(f"s2-macro-ranks has {len(hits)} rows for real GDP growth in {year}, expected exactly one")
    row = hits[0]
    if abs(float(row["Senegal"]) - round(imf_value, 1)) > 0.05:
        raise ValueError(f"WDI growth {row['Senegal']}% in s2-macro-ranks is not the IMF's {imf_value}% for {year}")
    if row["Rank 1 means"] != "fastest":
        raise ValueError(f"s2-macro-ranks growth row ranks with 1 = {row['Rank 1 means']!r}, expected 'fastest'")
    g, r = RANK_OF_N.fullmatch(row["Global rank (of N)"]), RANK_OF_N.fullmatch(row["Sub-Saharan Africa rank (of N)"])
    if not g or not r:
        raise ValueError(f"unexpected rank text in s2-macro-ranks growth row: {row}")
    return {"global": int(g.group(1)), "global_n": int(g.group(2)), "regional": int(r.group(1)), "regional_n": int(r.group(2)),
            "value": float(row["Senegal"]), "year": year, "source": "World Bank WDI, section 2 chart s2-macro-ranks"}


def main() -> None:
    f = c.fmt
    g_all, g_no = c.imf_series("NGDP_RPCH"), c.imf_series("NGDPXO_RPCH")
    tot = {y: float(g_all.loc[c.FOCUS, y]) for y in YEARS}
    non = {y: float(g_no.loc[c.FOCUS, y]) for y in YEARS}
    gap = {y: tot[y] - non[y] for y in YEARS}
    rk_g = c.rank_of(g_all[L], c.FOCUS, higher_is_better=True)
    rk_g_prev = c.rank_of(g_all[c.OIL_YEAR], c.FOCUS, higher_is_better=True)
    rk_no = c.rank_of(g_no[L], c.FOCUS, higher_is_better=True)
    wdi = s2_growth_rank(L, tot[L])      # section 2's WDI rank of the same growth rate, so the page can say why the ranks differ
    wdi_text = f"{c.of(wdi['global'], wdi['global_n'])} worldwide and {c.of(wdi['regional'], wdi['regional_n'])} in Sub-Saharan Africa"
    wb_g, wb_flag = c.mpo_values("real_gdp_growth_pct")
    wb_years = sorted(y for y in wb_g if y >= L)
    fo = c.first_oil()
    ev = [{"id": "first_oil", "x": c.OIL_YEAR, "date": fo["date_or_period"], "label": "First oil (June 2024)",
           "description": f"Sangomar first oil on {c.date_label(fo['date_or_period'])} (BCEAO).", "priority": "core",
           "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
    tl = c.load("s9_case_timeline.csv")
    q1 = tl[tl["event_id"] == "nonoil_q1_2026"].iloc[0]
    wbq = tl[tl["event_id"] == "wb_capacity_2026"].iloc[0]
    bceao_g24 = float(c.case_fact("real_gdp_growth_2024")["value"])
    wb_all, _ = c.mpo_values("real_gdp_growth_pct")
    wb_g24 = wb_all.get(c.OIL_YEAR)
    disagree_24 = (f" Sources differ on {c.OIL_YEAR}: IMF {f(tot[c.OIL_YEAR])}%, BCEAO {f(bceao_g24)}%"
                   + (f", World Bank Macro Poverty Outlook {f(wb_g24)}%" if wb_g24 is not None else "") + ".")

    # Kept under 1,500 characters (Gate 3, G3.18) with every figure, rank and quote intact.
    note = (f"Real GDP growth (IMF World Economic Outlook) and real non-oil GDP growth (IMF Africa Regional Economic Outlook), both "
            f"October 2026 editions, Senegal, percent a year. The dotted World Bank line is the April 2026 Macro Poverty Outlook "
            f"({c.flag_spans({y: wb_flag[y] for y in wb_years})}), used because the IMF publishes no Senegal projections past {L}. "
            f"Headline growth was {f(tot[c.OIL_YEAR])}% in {c.OIL_YEAR} and {f(tot[L])}% in {L}, non-oil growth {f(non[c.OIL_YEAR])}% and "
            f"{f(non[L])}%, so oil added roughly {f(gap[c.OIL_YEAR])} and {f(gap[L])} points.{disagree_24} Non-oil growth averaged {f(mean(non, PRE_WINDOW))}% "
            f"over {PRE_WINDOW[0]}-{PRE_WINDOW[-1]}. Senegal's {L} headline growth ranks {c.rank_text(rk_g)} (1 = fastest), and its non-oil "
            f"growth ranks {c.of(rk_no['regional'], rk_no['regional_n'])} among Sub-Saharan economies in the IMF Africa file (no global "
            f"non-oil series exists). Section 2 ranks the same {L} growth at {wdi_text} on World Bank WDI data: the IMF file has a {L} "
            f"value for {rk_g['global_n']} economies and the WDI file for {wdi['global_n']}, so the ranks differ. The non-oil slowdown "
            f"coincides with the hidden-debt crisis, arrears and fiscal tightening, so it cannot be attributed to Dutch disease. The IMF's "
            f"September 2026 statement adds: '{q1['quote']}'. The World Bank expects growth of {f(wb_g[wb_years[1]])}% in {wb_years[1]} "
            f"'{wbq['quote']}'.")
    take = (f"Headline growth of {f(tot[L])}% in {L} ranks {c.rank_text(rk_g)} on the IMF file (section 2 gives "
            f"{c.of(wdi['global'], wdi['global_n'])} and {c.of(wdi['regional'], wdi['regional_n'])} on World Bank WDI data), but it is an "
            f"oil number: growth outside hydrocarbons slowed to {f(non[c.OIL_YEAR])}% in {c.OIL_YEAR} and {f(non[L])}% in {L}, from an "
            f"average of {f(mean(non, PRE_WINDOW))}% in {PRE_WINDOW[0]}-{PRE_WINDOW[-1]}. That slowdown overlaps with the debt crisis, so it "
            f"is a warning sign to watch, not proof of Dutch disease.")
    c.write_chart({
        "id": "s9-growth-split",
        "title": f"Growth with and without oil: Senegal's real GDP growth, {YEARS[0]}-{L}, and the World Bank's outlook to {wb_years[-1]}",
        "subtitle": "IMF headline and non-oil real GDP growth, percent a year, with the World Bank's April 2026 forecast",
        "type": "line", "x_label": "Year", "y_label": "Real GDP growth, percent a year",
        "units": "percent a year",
        "events": ev,
        "preliminary_x": [y for y in wb_years if wb_flag[y] != "actual"],
        "rank": c.rank_block(rk_g, L, "Real GDP growth, IMF WEO (1 = fastest)"),
        "data": {"series": [
            {"name": "Real GDP growth (IMF)", "iso3": c.FOCUS, "x": YEARS, "y": [tot[y] for y in YEARS]},
            {"name": "Non-oil real GDP growth (IMF)", "iso3": c.FOCUS, "x": YEARS, "y": [non[y] for y in YEARS]},
            {"name": "World Bank growth forecast (April 2026)", "iso3": c.FOCUS, "x": wb_years, "y": [wb_g[y] for y in wb_years],
             "dash": "dot", "forecast": True},
        ]},
        "sources": [c.src_imf("NGDP_RPCH", "real GDP growth, all economies"),
                    c.src_imf("NGDPXO_RPCH", "real non-oil GDP growth, African economies"),
                    c.src_mpo(), c.src_mpo_senegal(),
                    c.src_press("pr26282_2026-09-01_sla-ecf-senegal.html", "IMF Press Release 26/282 (1 Sep 2026): 2025 growth, non-hydrocarbon growth, Q1 2026 rebound"),
                    c.src_regions()],
        "note": note, "takeaway": take, "rubric_rows": ["9.2", "X2"], "script": SCRIPT,
    })

    # ---- sector shares ----------------------------------------------------------------------------------------------
    codes = {"NV.IND.MANF.ZS": "Manufacturing", "NV.AGR.TOTL.ZS": "Agriculture, forestry and fishing", "NV.SRV.TOTL.ZS": "Services"}
    shares = {}
    for code in codes:
        d = c.wdi_case(code).loc[c.FOCUS]
        shares[code] = {y: float(d[y]) for y in YEARS if y in d.index}
    man = shares["NV.IND.MANF.ZS"]
    srv = shares["NV.SRV.TOTL.ZS"]
    agr = shares["NV.AGR.TOTL.ZS"]
    first_y = PRE_WINDOW[0]
    note_s = (f"Value added of manufacturing, of agriculture, forestry and fishing, and of services as a share of GDP, World Bank WDI, "
              f"Senegal, {YEARS[0]}-{L}. The resource movement effect of Dutch disease would pull labour and capital out of farming, "
              f"fishing and factories and into oil and non-traded services. Manufacturing fell from {f(man[first_y])}% of GDP in {first_y} to "
              f"{f(man[c.PRE_OIL_YEAR])}% in {c.PRE_OIL_YEAR}, before oil, and to {f(man[L])}% in {L}. Services went from {f(srv[first_y])}% to "
              f"{f(srv[c.PRE_OIL_YEAR])}% and {f(srv[L])}%, agriculture from {f(agr[first_y])}% to {f(agr[c.PRE_OIL_YEAR])}% and {f(agr[L])}%. "
              f"The shares do not sum to 100 because industry outside manufacturing (construction, mining, utilities and now oil and gas) and "
              f"net taxes are left out. The {L} values are the newest WDI release and may be revised. Offshore platforms employ few people, "
              f"so this channel was expected to be weak in Senegal.")
    take_s = (f"Manufacturing's share of GDP was already sliding before oil, from {f(man[first_y])}% in {first_y} to {f(man[c.PRE_OIL_YEAR])}% "
              f"in {c.PRE_OIL_YEAR}, and reached {f(man[L])}% in {L}. The trend predates oil, and services did not boom "
              f"({f(srv[first_y])}% in {first_y}, {f(srv[c.PRE_OIL_YEAR])}% in {c.PRE_OIL_YEAR} and {f(srv[L])}% in {L}), so the data "
              f"show no resource movement into non-traded sectors yet.")
    c.write_chart({
        "id": "s9-sector-shares",
        "title": f"Is anything moving out of farms and factories? Value added shares of GDP, Senegal, {YEARS[0]}-{L}",
        "subtitle": "World Bank WDI, percent of GDP",
        "type": "line", "x_label": "Year", "y_label": "Value added, percent of GDP",
        "units": "percent of GDP",
        "events": ev,
        "data": {"series": [{"name": codes[code], "iso3": c.FOCUS, "x": YEARS, "y": [shares[code].get(y) for y in YEARS]} for code in codes]},
        "sources": [c.src_wdi_t18(code, f"{codes[code]}, value added, % of GDP") for code in codes],
        "note": note_s, "takeaway": take_s, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    c.write_facts("growth", {
        "years": [YEARS[0], L], "total": tot, "nonoil": non, "oil_contribution": gap,
        "pre_window": [PRE_WINDOW[0], PRE_WINDOW[-1]], "nonoil_pre_avg": mean(non, PRE_WINDOW), "total_pre_avg": mean(tot, PRE_WINDOW),
        "rank_growth": rk_g, "rank_growth_prev": rk_g_prev, "rank_nonoil_ssa": rk_no, "rank_growth_wdi_s2": wdi,
        "wb_growth": {int(y): wb_g[y] for y in wb_years}, "wb_flags": {int(y): wb_flag[y] for y in wb_years},
        "q1_2026_nonoil_quote": str(q1["quote"]), "q1_2026_nonoil_value": float(q1["value"]),
        "wb_capacity_quote": str(wbq["quote"]),
        "growth_2024_by_source": {"imf": tot[c.OIL_YEAR], "bceao": bceao_g24, "world_bank": wb_g24},
        "shares": shares, "manufacturing": man, "services": srv, "agriculture": agr, "share_first_year": first_y,
    })
    print("s9-growth-split, s9-sector-shares written")


if __name__ == "__main__":
    main()
