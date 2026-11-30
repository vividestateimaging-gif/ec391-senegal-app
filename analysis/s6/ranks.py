"""Section 6: every rank in one table, and the rank rule with its sources.

- s6-rank-table: Senegal's global and Sub-Saharan ranks on each FDI measure, under the rule (headline) and for all
  economies (sensitivity). 2025 appears only as a labelled preliminary row and in one labelled average.
- s6-rank-exclusions: the UNCTAD-named financial centres left out of the ranks, each with its source page, plus the
  population rule and how many economies it removes.

Reads analysis/s6/facts/{inflows,sources,greenfield,outward}.json, so run after those scripts.
Writes charts/s6-rank-table.json, charts/s6-rank-exclusions.json and analysis/s6/facts/ranks.json.
Run: .venv/bin/python analysis/s6/ranks.py
"""
from __future__ import annotations

import common as c
import exclusions as ex

SCRIPT = "analysis/s6/ranks.py"
NAMES = c.names()


def main() -> None:
    f = c.fmt
    inf, src, gf, out = (c.read_facts(n) for n in ("inflows", "sources", "greenfield", "outward"))
    R = inf["ranks"]
    pk, lf, pr = str(inf["peak_year"]), str(inf["last_final"]), str(inf["prelim_year"])
    a0, a1 = inf["avg_final_years"]
    p0, p1 = inf["avg_prelim_years"]
    items = [
        ("FDI inflows, % of GDP", lf, inf["sen"][lf], R[lf]),
        ("FDI inflows, % of GDP (peak year)", pk, inf["sen"][pk], R[pk]),
        (f"FDI inflows, % of GDP ({pr} preliminary)", pr, inf["sen"][pr], R[pr]),
        ("FDI inflows, % of GDP, average without the preliminary year", f"{a0}-{a1}", inf["avg_final"][c.FOCUS], R["avg_final"]),
        (f"FDI inflows, % of GDP, average including preliminary {pr}", f"{p0}-{p1}", inf["avg_prelim"][c.FOCUS], R["avg_prelim"]),
        ("Inward FDI stock, % of GDP", lf, src["stock_pct"][lf], src["rank_last"]),
        ("Announced greenfield value, % of GDP", f"{gf['window'][0]}-{gf['window'][1]}", gf["table"][c.FOCUS]["gf_pct_gdp"], gf["rank"]),
        ("Outward FDI stock, % of GDP", lf, out["stock_pct"][lf], out["stock_rank_last"]),
        ("FDI outflows, % of GDP, average", f"{a0}-{a1}", out["flow_avg_final"], out["flow_rank_avg"]),
    ]
    rows = []
    for label, period, val, r in items:
        rows.append([label, period, f(val, 2 if abs(val) < 1 else 1),
                     c.of(r["rule"]["global"], r["rule"]["global_n"]), c.of(r["rule"]["regional"], r["rule"]["regional_n"]),
                     c.of(r["all"]["global"], r["all"]["global_n"]), c.of(r["all"]["regional"], r["all"]["regional_n"])])

    r_lf, r_pk, r_av = R[lf], R[pk], R["avg_final"]
    facts = {"items": [{"label": l, "period": p, "value": v, "rule": r["rule"], "all": r["all"]} for l, p, v, r in items]}

    # how much the rule changes the inflow ranking in the latest final year
    pct = c.pct_of_wdi_gdp("inflow")[int(lf)]
    allf = c.rank_frame(pct, False, int(lf))
    rulef = c.rank_frame(pct, True, int(lf))
    removed = sorted(set(allf.index) - set(rulef.index))
    reasons = c.rule_excluded(int(lf))
    pop = c.population()
    no_pop = [i for i in removed if i not in reasons]
    by_pop = [i for i in removed if reasons.get(i) == "under 1 million people"]
    by_fc = [i for i in removed if reasons.get(i) == "named financial centre or investment hub"]
    facts["rule_effect"] = {"year": int(lf), "n_all": len(allf), "n_rule": len(rulef), "removed": len(removed),
                            "by_population": len(by_pop), "by_financial_centre": len(by_fc), "no_population_data": no_pop,
                            "fc_also_small": sorted(i for i in ex.financial_centre_isos()
                                                    if int(lf) in pop.columns and i in pop.index
                                                    and pop.at[i, int(lf)] < ex.POP_MIN),
                            "dropped_above_sen": r_lf["dropped_above"], "n_dropped_above_sen": r_lf["n_dropped_above"]}
    c.write_facts("ranks", facts)

    c.write_chart({
        "id": "s6-rank-table",
        "title": "Senegal's FDI ranks, worldwide and in Sub-Saharan Africa",
        "subtitle": "1 = the highest value relative to GDP, always of N economies with data",
        "type": "table",
        "units": "rank of N (1 = highest), value in percent of GDP",
        "data": {"columns": ["Measure (1 = highest)", "Year or period", "Senegal, % of GDP",
                             "Rank worldwide, our rule", "Rank in Sub-Saharan Africa, our rule",
                             "Rank worldwide, all economies", "Rank in Sub-Saharan Africa, all economies"],
                 "rows": rows},
        "rank": {"global": r_lf["rule"]["global"], "global_n": r_lf["rule"]["global_n"], "regional": r_lf["rule"]["regional"],
                 "regional_n": r_lf["rule"]["regional_n"], "year": int(lf), "index": "FDI inflows, % of GDP (1 = highest)"},
        "sources": [c.src_unctad(), c.src_gdp(), c.src_pop(), c.src_regions(),
                    c.src_wir_table("14", "value of announced greenfield FDI projects by destination")],
        "note": (f"Every value is UNCTAD's US dollar figure (greenfield: UNCTAD's announced project value) over World Bank WDI GDP. "
                 f"'Our rule' leaves out economies with fewer than {c.pop_min_text()} people in the rank year and the "
                 f"{len(ex.FINANCIAL_CENTRES)} financial centres and investment hubs UNCTAD names (rank rule table). In {lf} the rule "
                 f"removes {len(removed)} of the {len(allf)} economies with data ({len(by_pop)} for population, {len(by_fc)} more as "
                 f"named financial centres). 'All economies' keeps everyone with data, World Bank aggregates aside. N changes with "
                 f"data coverage: fewer economies have {pr} GDP, and fewer report outward FDI. {pr} values are preliminary, so the "
                 f"{pr} row and the {p0}-{p1} average are shown only next to their final-data versions."),
        "takeaway": (f"Relative to GDP, Senegal is {c.standing(r_lf['rule']['global'], r_lf['rule']['global_n'])} of FDI "
                     f"destinations worldwide under our rule: {c.of(r_pk['rule']['global'], r_pk['rule']['global_n'])} in {pk} "
                     f"({c.of(r_pk['rule']['regional'], r_pk['rule']['regional_n'])} in Sub-Saharan Africa) and "
                     f"{c.of(r_lf['rule']['global'], r_lf['rule']['global_n'])} in {lf} "
                     f"({c.of(r_lf['rule']['regional'], r_lf['rule']['regional_n'])}). As an investor abroad it is "
                     f"{c.standing(out['stock_rank_last']['rule']['global'], out['stock_rank_last']['rule']['global_n'])}, "
                     f"{c.rank_text(out['stock_rank_last']['rule'])} on its outward stock."),
        "rubric_rows": ["6.1", "6.7", "6.2", "6.4"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ table: the rule and its sources
    rows_x = []
    for e in ex.entries():
        rows_x.append([NAMES.get(e["iso3"], e["iso3"]), e["iso3"], e["status"], e["reason"],
                       f"UNCTAD {e['document']}, PDF p.{e['pdf_page']}"])
    rows_x.append([f"Every economy with fewer than {c.pop_min_text()} people", "", "left out",
                   f"World Bank WDI population in the rank year. In {lf}, {len(by_pop)} economies with inflow and GDP data "
                   f"fall under the cut",
                   "World Bank WDI, SP.POP.TOTL"])
    # pages of the full WIR 2026 report, read from the table's own entries (conduit flows, then the United Kingdom)
    p26 = sorted({e["pdf_page"] for e in ex.entries() if e["file"] == ex.WIR2026})
    srcs = [c.src_wir2019("annex table 1 note a, regional investment hubs, conduits"),
            c.src_wir2026("chapter I, conduit flows through major European financial centres and the United Kingdom as "
                          f"a hub (PDF p.{' and p.'.join(str(p) for p in p26)})"),
            c.src_pop(), c.src_regions()]
    dropped = R[lf]["dropped_above_names"]
    c.write_chart({
        "id": "s6-rank-exclusions",
        "title": "The rank rule: who is left out of the FDI ranks, and why",
        "subtitle": "Financial centres and investment hubs named by UNCTAD, and economies under the population cut",
        "type": "table",
        "units": "list of economies",
        "data": {"columns": ["Economy", "ISO3", "In our ranks?", "Reason", "Source"], "rows": rows_x},
        "sources": srcs,
        "note": (f"FDI into financial centres and tiny economies is mostly money passing through holding companies, or one "
                 f"project that swamps a small GDP, so ranking Senegal against them says little. We use only centres that "
                 f"UNCTAD itself names in the World Investment Report files we downloaded, and each name was checked on the "
                 f"cited page. {len(facts['rule_effect']['fc_also_small'])} of the {len(ex.FINANCIAL_CENTRES)} named centres "
                 f"also fall under the population cut. Other places sometimes called financial centres stay in the ranks unless "
                 f"an approved source names them. Every rank in this section is also shown for all economies, so the effect of "
                 f"the rule is visible."),
        "takeaway": (f"The rule matters for Senegal's world rank: in {lf} it moves Senegal on FDI "
                     f"inflows from {c.of(r_lf['all']['global'], r_lf['all']['global_n'])} to "
                     f"{c.of(r_lf['rule']['global'], r_lf['rule']['global_n'])} worldwide, because "
                     f"{c.num_word(r_lf['n_dropped_above']) if r_lf['n_dropped_above'] <= 10 else r_lf['n_dropped_above']} "
                     f"economies above it, such as {c.names_list([c.nm(i) for i in r_lf['dropped_above'][:4]])}, are small or "
                     f"named financial centres. " + (
                         f"In Sub-Saharan Africa its place does not change ("
                         f"{c.of(r_lf['all']['regional'], r_lf['all']['regional_n'])} for all economies, "
                         f"{c.of(r_lf['rule']['regional'], r_lf['rule']['regional_n'])} under the rule)."
                         if r_lf['all']['regional'] == r_lf['rule']['regional'] else
                         f"In Sub-Saharan Africa it moves from {c.of(r_lf['all']['regional'], r_lf['all']['regional_n'])} "
                         f"to {c.of(r_lf['rule']['regional'], r_lf['rule']['regional_n'])}.")),
        "rubric_rows": ["6.1"],
        "script": SCRIPT,
    })
    print("ranks: removed", len(removed), "pop", len(by_pop), "fc", len(by_fc), "no pop", no_pop)


if __name__ == "__main__":
    main()
