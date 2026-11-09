"""Headline vs non-oil growth and the sector mix: s9-growth-split (IMF total and non-oil real GDP growth, World Bank
forecast to 2028) and s9-sector-shares (WDI value added shares). Writes analysis/s9/facts/growth.json.
Run: .venv/bin/python analysis/s9/growth_sectors.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/growth_sectors.py"
YEARS = list(range(c.START_YEAR, c.LAST_YEAR + 1))
PRE_WINDOW = list(range(2015, 2020))     # pre-oil, pre-Covid comparison years
L = c.LAST_YEAR


def mean(d: dict, years: list[int]) -> float:
    return sum(float(d[y]) for y in years) / len(years)


def main() -> None:
    f = c.fmt
    g_all, g_no = c.imf_series("NGDP_RPCH"), c.imf_series("NGDPXO_RPCH")
    tot = {y: float(g_all.loc[c.FOCUS, y]) for y in YEARS}
    non = {y: float(g_no.loc[c.FOCUS, y]) for y in YEARS}
    gap = {y: tot[y] - non[y] for y in YEARS}
    rk_g = c.rank_of(g_all[L], c.FOCUS, higher_is_better=True)
    rk_g_prev = c.rank_of(g_all[c.OIL_YEAR], c.FOCUS, higher_is_better=True)
    rk_no = c.rank_of(g_no[L], c.FOCUS, higher_is_better=True)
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
    disagree_24 = (f" Sources differ on {c.OIL_YEAR}: the IMF gives {f(tot[c.OIL_YEAR])}%, BCEAO {f(bceao_g24)}%"
                   + (f" and the World Bank's Macro Poverty Outlook {f(wb_g24)}%" if wb_g24 is not None else "") + ".")

    note = (f"Real GDP growth (IMF World Economic Outlook, October 2026) and real non-oil GDP growth (IMF Africa Regional Economic "
            f"Outlook, October 2026) for Senegal, percent a year. The dotted World Bank line is the April 2026 Macro Poverty Outlook "
            f"({', '.join(f'{y} {wb_flag[y]}' for y in wb_years)}), used because the IMF publishes no Senegal projections past {L}. "
            f"Headline growth was {f(tot[c.OIL_YEAR])}% in {c.OIL_YEAR} and {f(tot[L])}% in {L}, non-oil growth {f(non[c.OIL_YEAR])}% and "
            f"{f(non[L])}%, so oil added roughly {f(gap[c.OIL_YEAR])} and {f(gap[L])} points.{disagree_24} Non-oil growth averaged {f(mean(non, PRE_WINDOW))}% "
            f"over {PRE_WINDOW[0]}-{PRE_WINDOW[-1]}. Senegal's {L} headline growth ranks {c.rank_text(rk_g)} (1 = fastest), and its non-oil "
            f"growth ranks {c.of(rk_no['regional'], rk_no['regional_n'])} among Sub-Saharan economies in the IMF Africa file (no global "
            f"non-oil series exists). The non-oil slowdown coincides with the hidden-debt crisis, arrears and fiscal tightening, so it cannot "
            f"be attributed to Dutch disease. The IMF's September 2026 statement adds: '{q1['quote']}'. "
            f"The World Bank expects growth of {f(wb_g[wb_years[1]])}% in {wb_years[1]} '{wbq['quote']}'.")
    take = (f"Headline growth of {f(tot[L])}% in {L} ranks {c.rank_text(rk_g)}, but it is an oil number: growth outside hydrocarbons "
            f"slowed to {f(non[c.OIL_YEAR])}% in {c.OIL_YEAR} and {f(non[L])}% in {L}, from an average of {f(mean(non, PRE_WINDOW))}% in "
            f"{PRE_WINDOW[0]}-{PRE_WINDOW[-1]}. That slowdown overlaps with the debt crisis, so it is a warning sign to watch, not proof of Dutch disease.")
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
              f"({f(srv[c.PRE_OIL_YEAR])}% to {f(srv[L])}%), so the data show no resource movement into non-traded sectors yet.")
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
        "rank_growth": rk_g, "rank_growth_prev": rk_g_prev, "rank_nonoil_ssa": rk_no,
        "wb_growth": {int(y): wb_g[y] for y in wb_years}, "wb_flags": {int(y): wb_flag[y] for y in wb_years},
        "q1_2026_nonoil_quote": str(q1["quote"]), "q1_2026_nonoil_value": float(q1["value"]),
        "wb_capacity_quote": str(wbq["quote"]),
        "growth_2024_by_source": {"imf": tot[c.OIL_YEAR], "bceao": bceao_g24, "world_bank": wb_g24},
        "shares": shares, "manufacturing": man, "services": srv, "agriculture": agr, "share_first_year": first_y,
    })
    print("s9-growth-split, s9-sector-shares written")


if __name__ == "__main__":
    main()
