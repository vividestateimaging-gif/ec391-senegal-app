"""Section 6, row 6.1: FDI inflows relative to GDP, 2003-2025, with 2025 marked preliminary.

Every "% of GDP" is UNCTAD's US dollar inflow divided by World Bank WDI GDP (G1.3). The 2025 values are
preliminary (G1.4): each economy, the regional aggregate included, is one series running to 2025
(common.econ_series), and the chart's preliminary_x makes the app draw every 2025 point lighter inside the economy's
own legend entry (one entry per economy, G3.18). Every 2025 figure that enters a rank or an average is reported next
to a version without it. The Sub-Saharan line includes Sudan in 2003-2011 through UNCTAD's 'Sudan (...2011)' (G3.8).

Writes charts/s6-inflows-gdp.json, charts/s6-inflows-usd.json and analysis/s6/facts/inflows.json.
Run: .venv/bin/python analysis/s6/inflows.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s6/inflows.py"
NAMES = c.names()
YEARS = list(range(c.FIRST_YEAR, c.PRELIM_YEAR + 1))
LAST_FINAL = c.LAST_FINAL
AVG_FINAL = c.AVG_FINAL
AVG_PRELIM = c.AVG_PRELIM


def period_mean(pct: pd.DataFrame, years: list[int]) -> pd.Series:
    """Mean of the annual ratios, only for economies with a value in every year of the period."""
    sub = pct[[y for y in years if y in pct.columns]]
    full = sub.notna().sum(axis=1) == len(years)
    return sub[full].mean(axis=1)


def imf_net_fdi(iso: str) -> dict[int, float]:
    d = c.load("t18_imf_datamapper_checks.csv")
    d = d[(d["iso3"] == iso) & (d["indicator"] == "BFD_GDP")]
    return {int(y): float(v) for y, v in zip(d["year"], d["value"])}


def main() -> None:
    pct = c.pct_of_wdi_gdp("inflow")
    usd = c.unctad_usd("inflow")
    pub = c.unctad_pct_published("inflow")
    ssa = c.ssa_ratio("inflow")
    sen = pct.loc[c.FOCUS]
    sen_usd = usd.loc[c.FOCUS]

    # ------------------------------------------------------------ facts: Senegal's path
    final_years = [y for y in YEARS if y <= LAST_FINAL]
    peak_year = int(sen[final_years].idxmax())
    pre = c.EARLY
    avg_final = period_mean(pct, AVG_FINAL)
    avg_prelim = period_mean(pct, AVG_PRELIM)
    ssa_avg_final = float(ssa[AVG_FINAL].mean())
    ssa_avg_prelim = float(ssa[AVG_PRELIM].mean())

    # ------------------------------------------------------------ G1.3: UNCTAD's own published % differs
    diff = (sen - pub.loc[c.FOCUS]).reindex(YEARS)
    differs = [int(y) for y in YEARS if pd.notna(diff[y]) and abs(diff[y]) >= c.DIFF_PTS]
    dmax_year = int(diff.abs().idxmax())

    # ------------------------------------------------------------ WDI's own US$ series, as a cross-check
    wf = c.wdi("macro_fdi.csv", "BX.KLT.DINV.CD.WD").loc[c.FOCUS] / 1e6
    gap = (wf.reindex(YEARS) - sen_usd.reindex(YEARS)).abs()
    same_years = [int(y) for y in YEARS if pd.notna(gap[y]) and c.same(float(wf[y]), float(sen_usd[y]))]
    diff_years = [int(y) for y in YEARS if pd.notna(gap[y]) and y not in same_years]

    # ------------------------------------------------------------ IMF disagreement on 2025 (net FDI, IMF GDP)
    imf = imf_net_fdi(c.FOCUS)

    # ------------------------------------------------------------ ranks (1 = highest inflow relative to GDP)
    ranks = {
        str(LAST_FINAL): c.both_ranks(pct[LAST_FINAL], c.FOCUS, LAST_FINAL),
        str(peak_year): c.both_ranks(pct[peak_year], c.FOCUS, peak_year),
        str(c.PRELIM_YEAR): c.both_ranks(pct[c.PRELIM_YEAR], c.FOCUS, c.PRELIM_YEAR),
        "avg_final": c.both_ranks(avg_final, c.FOCUS, AVG_FINAL[-1]),
        "avg_prelim": c.both_ranks(avg_prelim, c.FOCUS, AVG_PRELIM[-1]),
    }
    for k, r in ranks.items():
        r["above_rule_names"] = [NAMES.get(i, i) for i in r["above_rule"]]
        r["above_rule_ssa_names"] = [NAMES.get(i, i) for i in r["above_rule_ssa"]]
        r["dropped_above_names"] = [NAMES.get(i, i) for i in r["dropped_above"]]

    peers = c.peer_isos()[1:]
    facts = {
        "years": [YEARS[0], YEARS[-1]],
        "last_final": LAST_FINAL,
        "prelim_year": c.PRELIM_YEAR,
        "avg_final_years": [AVG_FINAL[0], AVG_FINAL[-1]],
        "avg_prelim_years": [AVG_PRELIM[0], AVG_PRELIM[-1]],
        "sen": {str(y): float(sen[y]) for y in YEARS},
        "sen_usd_m": {str(y): float(sen_usd[y]) for y in YEARS},
        "peak_year": peak_year,
        "pre_window": [pre[0], pre[-1]],
        "pre_max": float(sen[pre].max()),
        "pre_max_year": int(sen[pre].idxmax()),
        "pre_mean": float(sen[pre].mean()),
        "avg_final": {iso: float(avg_final.get(iso)) for iso in [c.FOCUS] + peers},
        "avg_prelim": {iso: float(avg_prelim.get(iso)) for iso in [c.FOCUS] + peers},
        "ssa_avg_final": ssa_avg_final,
        "ssa_avg_prelim": ssa_avg_prelim,
        "ssa": {str(y): float(ssa[y]) for y in YEARS if y in ssa.index},
        "peers_last_final": {iso: float(pct.at[iso, LAST_FINAL]) for iso in peers},
        "peers_prelim": {iso: float(pct.at[iso, c.PRELIM_YEAR]) for iso in peers},
        "ssa_coverage_last_final": c.ssa_coverage("inflow", LAST_FINAL),
        "ssa_coverage_prelim": c.ssa_coverage("inflow", c.PRELIM_YEAR),
        "unctad_published": {str(y): float(pub.at[c.FOCUS, y]) for y in YEARS},
        "unctad_differs_years": differs,
        "unctad_max_diff": {"year": dmax_year, "wdi_basis": float(sen[dmax_year]),
                            "unctad": float(pub.at[c.FOCUS, dmax_year])},
        "wdi_usd_same_years": same_years,
        "wdi_usd_diff_years": diff_years,
        "wdi_usd_max_gap": float(gap[diff_years].max()) if diff_years else 0.0,
        "wdi_usd_max_gap_year": int(gap[diff_years].idxmax()) if diff_years else None,
        "imf_net_fdi_pct": {str(y): imf[y] for y in (peak_year, LAST_FINAL, c.PRELIM_YEAR) if y in imf},
        "ranks": ranks,
        # Sudan up to 2011 is UNCTAD's 'Sudan (...2011)', mapped to SDN by the cleaner. South Sudan's own series starts
        # later, so it enters the regional line only from its first UNCTAD year.
        "former_codes": c.former_codes("inflow", YEARS),
        "ssd_first_year": c.first_value_year("inflow", "SSD"),
        "ssa_coverage_first": c.ssa_coverage("inflow", YEARS[0]),
    }
    c.write_facts("inflows", facts)

    # ------------------------------------------------------------ chart: inflows % of GDP
    f = c.fmt
    r_last, r_peak, r_pre = ranks[str(LAST_FINAL)], ranks[str(peak_year)], ranks[str(c.PRELIM_YEAR)]
    # every economy and the regional aggregate: one series each to the preliminary year, marked by preliminary_x (G1.4)
    series = [c.econ_series(NAMES[c.FOCUS], c.FOCUS, sen, YEARS)]
    for iso in [i for i in c.switcher_isos() if i != c.FOCUS]:
        if iso in pct.index:
            series.append(c.econ_series(NAMES.get(iso, iso), iso, pct.loc[iso], YEARS))
    series.append(c.econ_series(f"{NAMES[c.SSA_CODE]} (sum of economies)", c.SSA_CODE, ssa, YEARS))

    mx = facts["unctad_max_diff"]
    former = c.former_text("inflow", YEARS)
    note = (
        f"FDI inflows are UNCTAD's directional inward FDI flows in current US dollars (new equity, reinvested earnings and "
        f"intercompany loans, net of repayments), divided by World Bank WDI GDP in current US dollars. Every share of GDP in "
        f"this section uses WDI GDP. Sub-Saharan Africa is the sum of inflows over the sum of GDP of the World Bank's Sub-Saharan "
        f"economies with both figures ({facts['ssa_coverage_last_final']['n']} of {facts['ssa_coverage_last_final']['n_region']} "
        f"in {LAST_FINAL}, {facts['ssa_coverage_prelim']['n']} in {c.PRELIM_YEAR}). {former + ' ' if former else ''}"
        f"{c.prelim_text()} Senegal's {c.PRELIM_YEAR} value, {f(sen_usd[c.PRELIM_YEAR])} million US dollars or "
        f"{f(sen[c.PRELIM_YEAR], 2)}% of GDP, is also unexplained: UNCTAD and WDI agree on it, but the IMF's Regional Economic "
        f"Outlook puts Senegal's {c.PRELIM_YEAR} net FDI at {f(imf.get(c.PRELIM_YEAR))}% of GDP. "
        f"UNCTAD publishes its own % of GDP with a different GDP. {c.differs_text(differs)} The gap is largest in "
        f"{mx['year']} ({f(mx['wdi_basis'])}% on WDI GDP against {f(mx['unctad'])}% in UNCTAD). "
        f"In {c.years_text(diff_years)} UNCTAD's US dollar inflows for Senegal differ from WDI's balance of "
        f"payments figures (by up to {f(facts['wdi_usd_max_gap'])} million in {facts['wdi_usd_max_gap_year']}). In "
        f"{c.years_text(same_years)} they agree ({c.same_text()}). {c.rule_text()}"
    )
    takeaway = (
        f"FDI inflows into Senegal averaged {f(sen[pre].mean())}% of GDP in {pre[0]}-{pre[-1]}, then rose to a peak of "
        f"{f(sen[peak_year])}% in {peak_year} and fell to {f(sen[LAST_FINAL])}% in {LAST_FINAL}. Over "
        f"{AVG_FINAL[0]}-{AVG_FINAL[-1]} they averaged {f(avg_final[c.FOCUS])}% of GDP, against {f(ssa_avg_final)}% for "
        f"Sub-Saharan Africa, and in {LAST_FINAL} Senegal ranked {c.rank_text(r_last['rule'])}."
    )
    c.write_chart({
        "id": "s6-inflows-gdp",
        "title": f"FDI inflows relative to GDP, {YEARS[0]}-{YEARS[-1]} ({c.PRELIM_YEAR} preliminary)",
        "subtitle": "UNCTAD inflows over World Bank GDP, Senegal against peers and Sub-Saharan Africa",
        "type": "line",
        "x_label": "Year",
        "y_label": "FDI inflows, % of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "preliminary_x": [c.PRELIM_YEAR],
        "data": {"series": series},
        "sources": [c.src_unctad(), c.src_gdp(), c.src_pop(), c.src_regions(), c.src_imf_bfd(), c.src_wdi_fdi()],
        "note": note,
        "takeaway": takeaway,
        "rank": {"global": r_last["rule"]["global"], "global_n": r_last["rule"]["global_n"],
                 "regional": r_last["rule"]["regional"], "regional_n": r_last["rule"]["regional_n"],
                 "year": LAST_FINAL, "index": "FDI inflows, % of GDP (1 = highest)"},
        "rubric_rows": ["6.1"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: Senegal's inflows in US dollars
    # one series, so one bar per year and no legend. preliminary_x makes the app draw the 2025 bar lighter and hatched.
    fall = (sen_usd[peak_year] - sen_usd[LAST_FINAL]) / sen_usd[peak_year] * 100
    c.write_chart({
        "id": "s6-inflows-usd",
        "title": f"FDI inflows into Senegal, {YEARS[0]}-{YEARS[-1]}, million US dollars",
        "subtitle": f"{c.PRELIM_YEAR} is preliminary and unexplained",
        "type": "bar",
        "x_label": "Year",
        "y_label": "FDI inflows, million current US dollars",
        "units": "million current US dollars",
        "preliminary_x": [c.PRELIM_YEAR],
        "data": {"series": [c.econ_series(NAMES[c.FOCUS], c.FOCUS, sen_usd, YEARS)]},
        "sources": [c.src_unctad(), c.src_imf_bfd()],
        "note": (f"UNCTAD inward FDI flows, current US dollars. {c.PRELIM_YEAR} is preliminary, so its bar is drawn lighter. "
                 f"UNCTAD and WDI both show "
                 f"{f(sen_usd[c.PRELIM_YEAR])} million US dollars for {c.PRELIM_YEAR}, while the IMF's Regional Economic "
                 f"Outlook has net FDI of {f(imf.get(c.PRELIM_YEAR))}% of GDP. BCEAO's balance of payments report for "
                 f"{c.PRELIM_YEAR} was not on its site when we downloaded its {LAST_FINAL} report "
                 f"({c.src_bceao(LAST_FINAL, 'x')['retrieved']}). "
                 f"BCEAO says repayment of the debt that financed the Sangomar oil project began in "
                 f"{LAST_FINAL} ({c.cite('bceao2024_repayment')}). Repayments to parent companies count as negative FDI, "
                 f"which could explain a low {c.PRELIM_YEAR} figure, but no approved source says so yet."),
        "takeaway": (f"Inflows grew from {f(sen_usd[YEARS[0]])} million US dollars in {YEARS[0]} to "
                     f"{f(sen_usd[peak_year])} million in {peak_year}, then fell {f(fall, 0)}% to {f(sen_usd[LAST_FINAL])} "
                     f"million in {LAST_FINAL}. The preliminary {c.PRELIM_YEAR} figure is only {f(sen_usd[c.PRELIM_YEAR])} "
                     f"million and should not be read as a trend until BCEAO confirms it."),
        "rubric_rows": ["6.1"],
        "script": SCRIPT,
    })
    print("inflows: peak", peak_year, round(sen[peak_year], 2), "last", round(sen[LAST_FINAL], 2),
          "rank", r_last["rule"], "all", r_last["all"])


if __name__ == "__main__":
    main()
