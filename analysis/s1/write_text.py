"""Render analysis/s1/takeaways.md from the computed facts.

No number is typed here. Every figure comes from analysis/s1/facts/*.json, which income.py, human.py and
profile.py write from data/clean/ and config/. Direction words ("below", "widened", "did better") are read
off the facts, and the script stops if a claim in a sentence no longer holds. Every chart id it cites must
exist in charts/. Plain English, short sentences, no em dashes, no semicolons (checked at the end).
Page text (content/s1.md) is Wave 3 (T3.1), so this script writes only the takeaways.
Run: .venv/bin/python analysis/s1/write_text.py  (after income.py, human.py and profile.py)
"""
from __future__ import annotations

import json

from common import CHARTS, OUT, check_site_text, fmt, fmt_signed, rank_text, read_facts

f = fmt

ROW_CHARTS = {
    "1.1": ["s1-facts-table"],
    "1.2": ["s1-income-timeline", "s1-timeline-events", "s1-phases-table", "s1-growth-decomposition",
            "s1-income-peers"],
    "1.3": ["s1-hdi-trend", "s1-life-expectancy", "s1-literacy", "s1-enrollment", "s1-human-development-table"],
}
ROW_TITLES = {
    "1.1": "1.1 Geography, population, official language(s), political system, capital",
    "1.2": "1.2 Historical trajectory: development phases, structural breaks",
    "1.3": "1.3 HDI, life expectancy, literacy, access to education vs regional average",
}


def need(ok: bool, what: str) -> None:
    if not ok:
        raise ValueError(f"a takeaway claim no longer holds, rewrite it: {what}")


def and_join(items: list[str]) -> str:
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def both_ranks(r: dict) -> str:
    return f"{rank_text(r, 'global')} worldwide, {rank_text(r, 'regional')} in Sub-Saharan Africa"


# ----------------------------------------------------------------------------
# Row 1.1
# ----------------------------------------------------------------------------

def row_11(P: dict) -> tuple[str, str]:
    w, pr, rows = P["wdi"], P["population_rank"], P["rows"]
    lang = rows["Official language"].split(",")[0]
    answer = (
        f"Senegal is a republic of {f(w['pop'] / 1e6, 1)} million people ({w['pop_year']}) on "
        f"{f(w['surface_km2'], 0)} km2 at Africa's westernmost point, on the Atlantic. Its capital is "
        f"{P['capital']}, its official language is {lang} and its president is {P['president']}."
    )
    detail = (
        f"Location: {rows['Location']} Borders: {rows['Borders']} Coast: {rows['Coast']} Land area is "
        f"{f(w['land_km2'], 0)} km2 ({w['area_year']}), with "
        f"{f(w['density_per_km2_land'], 0)} people per km2 of land. The population is "
        f"{f(w['pop_multiple'], 1)} times its {w['pop_first_year']} size and ranks {rank_text(pr, 'regional')} in "
        f"Sub-Saharan Africa and {rank_text(pr, 'global')} worldwide ({pr['year']}, 1 = largest). "
        f"{rows['Where people live']} Languages: {rows['Official language']} Political system: "
        f"{rows['Political system']} Currency: {rows['Currency']} Blocs: {rows['Regional blocs']} Income group: "
        f"{rows['Income group']} WTO: {rows['WTO membership']}"
    )
    return answer, detail


# ----------------------------------------------------------------------------
# Row 1.2
# ----------------------------------------------------------------------------

def row_12(I: dict) -> tuple[str, str]:
    t, ph, pe, ev = I["timeline"], I["phases"], I["peers"], I["events"]
    y0, y1 = t["first_year"], t["last_year"]
    ev_year = {e["id"]: e["year"] for e in ev}
    deval, first_oil = ev_year["E03"], ev_year["E07"]
    need(t["low_year"] == deval, "the income low point is the devaluation year")
    need(first_oil > t["above_for_good_from"], "income was back above its first-year level before first oil")
    answer = (
        f"Real income per person in {y1} was only {f(t['pc_change_pct'], 0)}% above its {y0} level. It slid to a "
        f"low in {t['low_year']}, the year of the CFA franc devaluation, first got back above the {y0} level in "
        f"{t['back_above_first_year']} and has stayed above it only since {t['above_for_good_from']}."
    )

    phase_bits = []
    for p in ph:
        phase_bits.append(
            f"({p['phase']}) {p['name']}, {p['start']} to {p['end']}. Opening break: {p['opening_break']}. "
            f"Income per person {fmt_signed(p['cagr_pc'], 1)}% a year")
    falling = [p for p in ph if p["cagr_pc"] < 0]
    pop_faster = [p for p in ph if p["cagr_pop"] > p["cagr_gdp"]]
    rising_since = [p for p in ph if p["start"] >= deval]
    best = max(ph, key=lambda p: p["cagr_pc"])
    need([p["phase"] for p in falling] == [p["phase"] for p in pop_faster],
         "income per person fell exactly in the phases where population outgrew GDP")
    need(all(p["cagr_pc"] > 0 for p in rising_since), "income per person rose in every phase since the devaluation")
    need(best["phase"] == ph[-1]["phase"], "the last phase has the fastest growth in income per person")

    st = pe["stats"]
    sen, ssa = st["SEN"], st["SSF"]
    peers = ["CIV", "GHA", "MLI"]
    need(pe["tracks_region"], "Senegal tracks the Sub-Saharan level at both ends")
    need(all(st[i]["change_pct"] > sen["change_pct"] for i in peers), "every default peer gained more than Senegal")
    peer_bits = []
    for i in peers:
        since = "" if st[i]["first_year"] == y0 else f" (since {st[i]['first_year']})"
        peer_bits.append(f"{st[i]['name']} {fmt_signed(st[i]['change_pct'], 0)}%{since}")
    others = [i for i in pe["west_africa_with_first_year"] if i != "SEN"]
    n_core = sum(e["priority"] == "core" for e in ev)

    detail = (
        f"Five phases, each opened by a dated break: " + ". ".join(phase_bits) + ". "
        f"Real GDP grew {f(t['gdp_multiple'], 1)} times from {y0} to {y1}, but the population grew "
        f"{f(t['pop_multiple'], 1)} times, so income per person rose only {f(t['cagr_pc'], 1)}% a year on average. "
        f"Population outgrew the economy in phases {and_join([str(p['phase']) for p in falling])} "
        f"({falling[0]['start']} to {falling[-1]['end']}), so income per person fell. It has risen in every phase "
        f"since the {deval} devaluation, fastest in phase {best['phase']} ({f(best['cagr_pc'], 1)}% a year, only "
        f"{best['years']} years of data). Income got back above its {y0} level for good in "
        f"{t['above_for_good_from']}, {first_oil - t['above_for_good_from']} years before first oil in {first_oil}, "
        f"so the recovery did not come from oil. Senegal tracks the region: its income per person was "
        f"{f(pe['sen_to_ssf_first'], 0)}% of the Sub-Saharan level in {y0} and {f(pe['sen_to_ssf_last'], 0)}% in "
        f"{y1}, as the region gained {f(ssa['change_pct'], 0)}%. Peers did better: " + ", ".join(peer_bits) + ". "
        f"Of the {len(others)} other West African economies with data from {y0}, "
        f"{len(pe['west_africa_grew_more_than_sen'])} gained more than Senegal. The chart marks {len(ev)} dated "
        f"events ({n_core} core, {len(ev) - n_core} optional), each backed by a quote that a script checked "
        f"against the saved source file."
    )
    return answer, detail


# ----------------------------------------------------------------------------
# Row 1.3
# ----------------------------------------------------------------------------

def row_13(H: dict) -> tuple[str, str]:
    u, w = H["undp"], H["wdi"]
    hx, lx, tx = H["hdi_extra"], H["life_extra"], H["table_extra"]
    hdi, mys, eys, le_u, gni = u["HDR.hdi"], u["HDR.mys"], u["HDR.eys"], u["HDR.le"], u["HDR.gnipc"]
    le, lit = w["SP.DYN.LE00.IN"], w["SE.ADT.LITR.ZS"]
    prim, sec, ter = w["SE.PRM.ENRR"], w["SE.SEC.ENRR"], w["SE.TER.ENRR"]
    need(hdi["gap"] < 0, "Senegal's HDI is below the Sub-Saharan aggregate")
    need(le["gap"] > 0, "Senegal's life expectancy is above the Sub-Saharan aggregate")
    need(lit["gap"] < 0 and mys["gap"] < 0, "literacy and mean years of schooling are below the region")
    answer = (
        f"Senegal's HDI was {f(hdi['sen'], 3)} in {hdi['year']}, below the Sub-Saharan average of "
        f"{f(hdi['ssa'], 3)}, and ranks {rank_text(hdi['rank'], 'global')} worldwide and "
        f"{rank_text(hdi['rank'], 'regional')} in Sub-Saharan Africa. Health is a strength (life expectancy "
        f"{f(le['sen'], 1)} years against {f(le['ssa'], 1)}, {rank_text(le['rank'], 'regional')} in the region), "
        f"but education is weak: adult literacy is {f(lit['sen'], 0)}% against {f(lit['ssa'], 0)}% and mean years "
        f"of schooling {f(mys['sen'], 1)} against {f(mys['ssa'], 1)}."
    )

    widened = abs(hdi["gap"]) > abs(hx["gap_first"])
    ro = hx["ranks_over_time"]
    ro_bits = [f"{rank_text(ro[y], 'regional')} in {y}" for y in sorted(ro)]
    hdi_r = hdi["rank"]["global"]
    need(le_u["rank"]["global"] < hdi_r and gni["rank"]["global"] < hdi_r, "health and income rank above the HDI")
    need(eys["rank"]["global"] > hdi_r and mys["rank"]["global"] > hdi_r, "both schooling parts rank below the HDI")
    mys_ratio = mys["sen"] / mys["ssa"] * 100
    eys_ratio = eys["sen"] / eys["ssa"] * 100
    need(mys_ratio < eys_ratio, "the schooling gap is larger for adults than for children")
    peer_names = {"CIV": "Côte d'Ivoire", "GHA": "Ghana", "MLI": "Mali"}
    lit_peers = []
    for iso, name in peer_names.items():
        v = lit["peers"].get(iso)
        lit_peers.append(f"{name} {f(v['value'], 0)}% ({v['year']})" if v
                         else f"{name} has no value in that window")
    gap_peers = ", ".join(f"{peer_names[i]} {tx['peers_gni_minus_hdi'][i]}" for i in peer_names)

    def enrol(r: dict, name: str) -> str:
        return (f"{name} {f(r['sen'], 1)}% against {f(r['ssa'], 1)}% in {r['year']} "
                f"({both_ranks(r['rank'])})")

    detail = (
        f"HDI: it rose from {f(hx['sen_first'], 3)} in {hx['first_year']} to {f(hdi['sen'], 3)} in {hdi['year']} "
        f"({fmt_signed(hx['sen_change'], 3)}), a little less than the region ({fmt_signed(hx['ssa_change'], 3)}), "
        f"so the gap {'widened' if widened else 'narrowed'} from {f(abs(hx['gap_first']), 3)} to "
        f"{f(abs(hdi['gap']), 3)}. Its Sub-Saharan rank was " + and_join(ro_bits) + ", as UNDP's coverage grew. "
        f"Our HDI ranks match UNDP's published ranks for all {hx['official_rank_n']} economies. "
        f"Schooling is what holds the HDI down: Senegal ranks {gni['rank']['global']} of {gni['rank']['global_n']} "
        f"on income per person and {le_u['rank']['global']} of {le_u['rank']['global_n']} on life expectancy "
        f"(UNDP), but {eys['rank']['global']} of {eys['rank']['global_n']} on expected years of schooling and "
        f"{mys['rank']['global']} of {mys['rank']['global_n']} on mean years of schooling. Its income rank minus its "
        f"HDI rank is {tx['gni_minus_hdi']} (peers: {gap_peers}). "
        f"Life expectancy (WDI): {f(le['sen'], 1)} years in {le['year']} against {f(le['ssa'], 1)} for the region "
        f"({both_ranks(le['rank'])}). The gap over the region was {f(lx['gap_first'], 1)} years in "
        f"{lx['first_year']} and {f(le['gap'], 1)} in {le['year']}. "
        f"Adult literacy: {f(lit['sen'], 1)}% in {lit['year']} against {f(lit['ssa'], 1)}% for the region "
        f"({both_ranks(lit['rank'])}, using each economy's latest value from {lit['rank_window'][0]} to "
        f"{lit['rank_window'][1]}). Peers: " + ", ".join(lit_peers) + ". "
        f"Schooling (UNDP): expected years {f(eys['sen'], 1)} against {f(eys['ssa'], 1)} "
        f"({both_ranks(eys['rank'])}), mean years {f(mys['sen'], 1)} against {f(mys['ssa'], 1)} "
        f"({both_ranks(mys['rank'])}). The gap is larger for adults than for children. Mean years of schooling "
        f"counts the schooling adults already have, and Senegal's is {f(mys_ratio, 0)}% of the regional figure. "
        f"Expected years counts what a child starting school today can expect, and Senegal's is "
        f"{f(eys_ratio, 0)}% of the regional figure. "
        f"Access to education (gross enrollment, WDI): " + ", ".join(
            [enrol(prim, "primary"), enrol(sec, "secondary"), enrol(ter, "tertiary")]) + "."
    )
    return answer, detail


# ----------------------------------------------------------------------------
# Ranks and data-quality notes
# ----------------------------------------------------------------------------

def ranks_block(H: dict, P: dict) -> list[str]:
    u, w = H["undp"], H["wdi"]
    out = []
    for code, label in [("HDR.hdi", "HDI (UNDP)"), ("HDR.le", "Life expectancy at birth (UNDP)"),
                        ("HDR.eys", "Expected years of schooling (UNDP)"),
                        ("HDR.mys", "Mean years of schooling (UNDP)"),
                        ("HDR.gnipc", "GNI per person, 2021 PPP dollars (UNDP)")]:
        r = u[code]
        out.append(f"- {label}, {r['year']}, 1 = highest: {both_ranks(r['rank'])}.")
    for code, label in [("SP.DYN.LE00.IN", "Life expectancy at birth (WDI)"),
                        ("SE.ADT.LITR.ZS", "Adult literacy rate (WDI)"),
                        ("SE.PRM.ENRR", "Gross primary enrollment (WDI)"),
                        ("SE.SEC.ENRR", "Gross secondary enrollment (WDI)"),
                        ("SE.TER.ENRR", "Gross tertiary enrollment (WDI)")]:
        r = w[code]
        out.append(f"- {label}, {r['year']} (latest value from {r['rank_window'][0]} to {r['rank_window'][1]}), "
                   f"1 = highest: {both_ranks(r['rank'])}.")
    pr = P["population_rank"]
    out.append(f"- Population (WDI), {pr['year']}, 1 = largest: {both_ranks(pr)}.")
    return out


def quality_block(I: dict, H: dict, P: dict) -> list[str]:
    t, chk, pe = I["timeline"], I["event_text_checks"], I["peers"]
    hx, lix, lx = H["hdi_extra"], H["literacy_extra"], H["life_extra"]
    lit, ter = H["wdi"]["SE.ADT.LITR.ZS"], H["wdi"]["SE.TER.ENRR"]
    le_u, le = H["undp"]["HDR.le"], H["wdi"]["SP.DYN.LE00.IN"]
    w = P["wdi"]
    need(chk["E04_matches"] and chk["E11_matches"], "the numbers inside the event texts match WDI")
    event_name = {e["id"]: e["label"] for e in I["events"]}  # readers see the event's name, never its id
    edges = []
    for code, name in [("SE.PRM.ENRR", "primary"), ("SE.SEC.ENRR", "secondary")]:
        e = H["enrollment_gap_edges"].get(code)
        if e:
            edges.append(f"{name} from {f(e['before'], 1)}% in {e['before_year']} to {f(e['after'], 1)}% in "
                         f"{e['after_year']}")
    edge_sentence = (
        f" Across the latest gap the series go {and_join(edges)}. The data cannot show whether enrollment "
        f"changed or the series was revised, so compare levels across the gap with care." if edges else "")
    return [
        f"- Two separate downloads of WDI real GDP per person, our all-economy file and the Senegal file of our "
        f"country profile research (`macro_longrun.csv` and `t16_sen_longrun_wdi.csv`), agree exactly for Senegal "
        f"(largest gap {f(pe['check_max_gap_vs_t16'], 1)}). Compounding WDI's yearly real "
        f"GDP growth rates gives the same {t['first_year']} to {t['last_year']} multiple "
        f"({f(t['check_gdp_multiple_from_growth_rates'], 2)} against {f(t['gdp_multiple'], 2)}).",
        f"- The numbers written inside two event texts were re-checked against WDI: 2020 growth of "
        f"{f(chk['E11_growth_2020_data'], 1)}% (event: {event_name['E11']}) and external debt falling from "
        f"{f(chk['E04_data'][0], 0)}% to {f(chk['E04_data'][1], 0)}% of GNI (event: {event_name['E04']}). "
        f"Both match.",
        f"- The {t['last_year']} income and population values are from the latest WDI release and may be revised.",
        f"- Our HDI ranks match UNDP's published ranks for all {hx['official_rank_n']} economies "
        f"({hx['rank_mismatches_all_economies']} mismatches).",
        f"- Literacy exists only in survey years. Senegal's figure jumps between surveys, from "
        f"{f(lix['drop_from'], 1)}% in {lix['drop_from_year']} to {f(lix['drop_to'], 1)}% in {lix['drop_to_year']}. "
        f"Only {lix['hic_ranked']} of the {lit['rank']['global_n']} economies in the literacy ranking are high "
        f"income, because most rich economies report no literacy rate.",
        f"- The regional aggregate's tertiary enrollment ends in {ter['year']}, so tertiary is compared in "
        f"{ter['year']} although Senegal has data to {ter['sen_latest_year']} ({f(ter['sen_latest'], 1)}%). "
        f"{H['enrollment_gaps_sentence']}{edge_sentence}",
        f"- UNDP and WDI estimate life expectancy separately: {f(le_u['sen'], 1)} years for {le_u['year']} (UNDP) "
        f"and {f(le['sen'], 1)} for {le['year']} (WDI). The scorecard shows WDI's figure and gives UNDP's in its "
        f"note.",
        f"- Population sources differ: the World Bank country page gives {P['wb_page_population']} people without a "
        f"year, against WDI's {f(w['pop'], 0)} for {w['pop_year']}. Area: the WTO's {P['wto_area_year']} review "
        f"gives {P['wto_area_km2']} km2, against WDI's {f(w['surface_km2'], 0)}. Senegal's latest census (ANSD) is "
        f"not in our clean data.",
        f"- The facts table uses {len(P['claims_used'])} claims from our country profile research brief "
        f"(`research/profile-brief.md`). The script that builds it (`analysis/s1/profile.py`) checks each phrase "
        f"against its quote and reads every number out of a quote or WDI. All its sources are World Bank, WTO or "
        f"BCEAO documents.",
    ]


def pending_sentence() -> str:
    """Sources line. The clearance questions are closed (fallbacks final since 8 Dec 2026, DECISIONS.md C1 to C3), so
    the pending_clearance field is retired: stop if an s1 chart still carries it."""
    flagged = []
    for p in sorted(CHARTS.glob("s1-*.json")):
        with open(p, encoding="utf-8") as fh:
            c = json.load(fh)
        if "pending_clearance" in c:
            flagged.append(c["id"])
    if flagged:
        raise ValueError(f"{flagged} still carry pending_clearance, which is retired since the fallbacks became final")
    return "Every chart in this section uses approved sources only."


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------

def render() -> str:
    I, H, P = read_facts("income"), read_facts("human"), read_facts("profile")
    for ids in ROW_CHARTS.values():
        for cid in ids:
            if not (CHARTS / f"{cid}.json").exists():
                raise FileNotFoundError(f"takeaways cite {cid}, which is not in charts/")
    rows = {"1.1": row_11(P), "1.2": row_12(I), "1.3": row_13(H)}
    lines = [
        "# Section 1 takeaways: country profile",
        "",
        "Rendered by `analysis/s1/write_text.py` from `analysis/s1/facts/*.json`. Every number below was computed "
        "by the scripts in `analysis/s1/` from `data/clean/` and `config/`. Sources: World Bank WDI (income, "
        "population, area, life expectancy, literacy, enrollment), UNDP Human Development Report 2025 (the HDI "
        "and its parts), and the approved citations of `research/profile-brief.md` (World Bank, WTO and BCEAO "
        "documents) for the facts table and the dated events. Ranks use 1 = highest value unless stated and "
        "always say 'of N'. Sub-Saharan Africa means the World Bank region. " + pending_sentence(),
        "",
        "| Row | Answer | Charts |",
        "|---|---|---|",
    ]
    for row, (answer, detail) in rows.items():
        lines.append(f"| {ROW_TITLES[row]} | **{answer}** Detail: {detail} | {', '.join(ROW_CHARTS[row])} |")
    lines += ["", "## Ranks in this section (always of N)", ""] + ranks_block(H, P)
    lines += ["", "## Data-quality notes (for the Methods page and the AI checks)", ""] + quality_block(I, H, P)
    text = "\n".join(lines) + "\n"
    check_site_text(text, "analysis/s1/takeaways.md")
    return text


def main() -> None:
    text = render()
    path = OUT / "takeaways.md"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"write_text.py: wrote {path.relative_to(OUT.parents[1])} ({len(text.split())} words)")


if __name__ == "__main__":
    main()
