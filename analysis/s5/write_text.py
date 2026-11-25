"""Section 5, part 4: render analysis/s5/takeaways.md from analysis/s5/results/*.json.

Every number in takeaways.md comes from tiva.json, sectors.json and sources.json, written by
tiva.py, sectors.py and sources.py. Nothing is typed. Page text (content/s5.md) is Wave 3 (T3.4).

Run: .venv/bin/python analysis/s5/write_text.py   (after the three analysis scripts)
"""
from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from common import OUT, check_style, cmp_word, lc, rank_text  # noqa: E402


def load(name: str) -> dict:
    return json.loads((OUT / "results" / f"{name}.json").read_text(encoding="utf-8"))


def usd(x: float) -> str:
    return f"USD {int(round(float(x))):,} million"


def pct(x: float) -> str:
    return f"{x}%"


def main() -> None:
    T, S, R = load("tiva"), load("sectors"), load("sources")
    names = {**T["names"], **R["names"]}
    civ = names["CIV"]
    y0, y1 = T["years"]["first"], T["years"]["last"]
    n_econ, n_ssa = T["n_econ"], T["n_ssa"]
    sen0, sen1 = T["sen"][str(y0)], T["sen"][str(y1)]
    civ1 = T["civ"][str(y1)]
    rk = T["ranks_last"]["SEN"]
    rk_civ = T["ranks_last"]["CIV"]
    med, med_ssa = T["median_all_last"], T["median_ssa_last"]
    oil = T["oil_sentence"]

    st = S["tiva"]
    wb = S["wb"]
    ff = S["forward_foreign"]
    top = st["top"]
    hi, lo = st["highest_fva_big"], st["lowest_fva_big"]
    wbc = wb["country"]
    v0, v1, v2 = wb["by_gvc_value"][:3]
    s0, s1 = wb["by_gvc_share"][:2]
    fw = R["forwardness"]
    dis = R["disagree"]
    eo = R["eora"]
    cov = R["coverage"]
    gold = R["gold_check"]
    ov = R["years"]["overlap"]
    ey0, ey1 = eo["first_year"], eo["year"]

    # ----------------------------------------------------------------- 5.1
    rb = rk["backward_share"]
    if rb["regional"] == 1:  # "the highest" only when the computed regional rank says so
        regional_51 = f"the highest of the {rb['regional_n']} Sub-Saharan economies in TiVA (median {pct(med_ssa['backward_share'])})"
    else:
        regional_51 = f"{cmp_word(sen1['backward'], med_ssa['backward_share'])} the Sub-Saharan median of {pct(med_ssa['backward_share'])}"
    a51 = (
        f"**In {y1} foreign value added was {pct(sen1['backward'])} of Senegal's gross exports ({usd(sen1['fva'])} of {usd(sen1['gross_exports'])}), "
        f"so {pct(sen1['dva_share'])} of what Senegal exports is value made in Senegal. Its foreign content ranks {rank_text(rb)} "
        f"(OECD TiVA, 1 = highest), {cmp_word(sen1['backward'], med['backward_share'])} the TiVA median of {pct(med['backward_share'])} and {regional_51}.** "
        f"Detail: the foreign share was {pct(sen0['backward'])} in {y0} and gross exports grew {T['gross_exports_growth_factor']} times, so domestic value added in exports went from "
        f"{usd(sen0['dva'])} to {usd(sen1['dva'])}. {civ} has {pct(civ1['backward'])} foreign content (rank {rank_text(rk_civ['backward_share'])}). "
        f"Inside Senegal the spread is wide: {pct(hi['fva_share'])} in {lc(hi['label'])} but {pct(lo['fva_share'])} in {lc(lo['label'])}, with the largest industry, "
        f"{lc(top[0]['label'])} ({pct(top[0]['share'])} of exports), at {pct(top[0]['fva_share'])}."
    )
    c51 = "s5-value-added-vs-gross, s5-foreign-content-share, s5-rank-table, s5-sectors-table, s5-sectors-foreign-content"

    # ----------------------------------------------------------------- 5.2
    gha, mli = eo["last"]["GHA"], eo["last"]["MLI"]
    a52 = (
        f"**Senegal's GVC participation was {pct(sen1['participation'])} of gross exports in {y1}: {pct(sen1['backward'])} backward plus {pct(sen1['forward'])} forward. "
        f"It ranks {rank_text(rk['participation'])} (1 = highest), {cmp_word(sen1['participation'], med['participation'])} the TiVA median of {pct(med['participation'])} "
        f"and {cmp_word(sen1['participation'], med_ssa['participation'])} the Sub-Saharan median of {pct(med_ssa['participation'])}.** "
        f"Detail: participation rose from {pct(sen0['participation'])} in {y0} (rank {T['ranks_first_sen']['participation']['global']} of {T['ranks_first_sen']['participation']['global_n']}) "
        f"with a low of {pct(T['sen_participation_trough']['value'])} in {T['sen_participation_trough']['year']}. Backward ranks {rank_text(rk['backward_share'])} and forward "
        f"{rank_text(rk['forward_share'])}. {civ}: {pct(civ1['participation'])} (rank {rank_text(rk_civ['participation'])}). The regional leader is "
        f"{names[T['ssa_order_by_participation'][0]]} at {pct(T['ssa_last'][T['ssa_order_by_participation'][0]]['participation'])}. "
        f"Ghana and Mali are not in TiVA. In UNCTAD-Eora ({ey1}, with a warning) Ghana is at {pct(gha['participation'])} ({pct(gha['backward'])} backward, {pct(gha['forward'])} forward) "
        f"and Mali at {pct(mli['participation'])} ({pct(mli['backward'])} backward, {pct(mli['forward'])} forward), but Eora's export base covers only {pct(cov['GHA_eora']['mean'])} of Ghana's "
        f"and {pct(cov['MLI_eora']['mean'])} of Mali's WDI exports on average, against {pct(cov['SEN_tiva']['mean'])} for Senegal in TiVA. "
        f"On the World Bank's measure, {pct(wbc['gvc_share'])} of Senegal's exports crossed at least two borders in {wb['year']}."
    )
    c52 = "s5-participation-sen-civ, s5-ssa-participation, s5-rank-table, s5-eora-peers, s5-eora-peers-split, s5-export-coverage, s5-eora-gap-check"

    # ----------------------------------------------------------------- 5.3
    fr = fw["sen_rank_oecd_last"]
    ores, refin, food, chem = wb["ores"], wb["refining"], wb["food"], wb["chemicals"]
    sector_txt = ""
    if wb["pattern_holds"]:
        sector_txt = (
            f" By sector, {lc(ores['label'])} is upstream ({ores['forwardness']}) while {lc(refin['label'])} ({refin['forwardness']}) and {lc(food['label'])} ({food['forwardness']}) are downstream"
            + (f", with {lc(chem['label'])} {'in the middle' if chem['leans'] == 'in the middle' else 'leaning ' + chem['leans']} ({chem['forwardness']})." if chem else ".")
        )
    f0, f1, f2 = ff["top"][:3]
    a53 = (
        f"**Downstream-leaning on the main source. In OECD TiVA backward exceeds forward in {T['sen_back_above_forward_years']} of {T['years']['n_years']} years "
        f"({pct(sen1['backward'])} vs {pct(sen1['forward'])} in {y1}), and the World Bank forwardness index on the OECD tables is negative in {fw['sen_oecd_negative_years']} of {fw['sen_oecd_n_years']} years "
        f"({fw['sen_oecd_last']} in {R['years']['wb_tiva'][1]}), ranking {rank_text(fr)} (1 = most upstream). Eora-based sources say the opposite "
        f"(forward {pct(dis['eora_overlap']['forward'])} vs backward {pct(dis['eora_overlap']['backward'])}, forwardness {dis['wb_eora_overlap']['forwardness']} in {ov}), so the verdict depends on the source, "
        f"and we never call Senegal upstream from Eora alone.** "
        f"Detail: in the overlap year {ov} the OECD-based readings give backward {pct(dis['tiva_overlap']['backward'])} vs forward {pct(dis['tiva_overlap']['forward'])} and forwardness {dis['wb_oecd_overlap']['forwardness']}, "
        f"while Eora covers only {pct(dis['eora_overlap']['cover'])} of Senegal's WDI exports against {pct(dis['tiva_overlap']['cover'])} for TiVA.{sector_txt} "
        f"Senegal's forward value added travels mostly inside foreign exports of {lc(f0['label'])} ({pct(f0['share'])} of Senegal's gross exports), {lc(f1['label'])} ({pct(f1['share'])}) and {lc(f2['label'])} ({pct(f2['share'])}). "
        f"{civ} leans the other way on the OECD tables (forwardness {fw['civ_oecd_last']}, rank {rank_text(fw['civ_rank_oecd_last'])})."
    )
    c53 = "s5-forwardness-country, s5-sources-disagree, s5-forwardness-sectors, s5-forward-foreign-industries, s5-participation-sen-civ"

    # ----------------------------------------------------------------- 5.4
    sc = st["steel_check"]
    steel_ratio = float(sc["tiva_usd"]) / float(sc["baci_hs72_73_usd"])
    if abs(steel_ratio - 1.0) <= 0.25:
        steel_verdict, steel_end = "is close in size to", "so the industry is real and the two sources agree"
    elif steel_ratio > 1.0:
        steel_verdict, steel_end = "runs above", "so the industry is real but the sources differ on its size"
    else:
        steel_verdict, steel_end = "runs below", "so the industry is real but the sources differ on its size"
    # Same lean rule as sectors.py: an index that rounds to 0.00 sits in the middle.
    mid_names = [lc(r["label"]) for r in wb["by_forwardness"] if r["leans"] == "in the middle"]
    n_mid = wb.get("n_mid", 0)
    assert n_mid == len(mid_names), "n_mid and the sector labels disagree"
    split_txt = (f"{wb['n_up']} lean upstream, {wb['n_down']} downstream and {n_mid} ({', '.join(mid_names)}) "
                 f"{'sits' if n_mid == 1 else 'sit'} in the middle at 0.0" if n_mid else f"{wb['n_up']} lean upstream and {wb['n_down']} downstream")
    a54 = (
        f"**By value, {lc(v0['label'])} ({usd(v0['gvc_usd'])} of GVC-related trade, {pct(v0['gvc_share'])} of its exports), {lc(v1['label'])} ({usd(v1['gvc_usd'])}, {pct(v1['gvc_share'])}) "
        f"and {lc(v2['label'])} ({usd(v2['gvc_usd'])}, {pct(v2['gvc_share'])}) are Senegal's most GVC-integrated sectors in {wb['year']}, together {pct(wb['top3_value_share_of_gvc'])} of its GVC-related trade. "
        f"As a share of the sector's own exports, {lc(s0['label'])} ({pct(s0['gvc_share'])}) and {lc(s1['label'])} ({pct(s1['gvc_share'])}) lead.** "
        f"Detail: in TiVA the biggest export industries in {st['year']} are {lc(top[0]['label'])} ({pct(top[0]['share'])} of exports, {pct(top[0]['fva_share'])} foreign content), "
        f"{lc(top[1]['label'])} ({pct(top[1]['share'])}, {pct(top[1]['fva_share'])}), {lc(top[2]['label'])} ({pct(top[2]['share'])}, {pct(top[2]['fva_share'])}), "
        f"{lc(top[3]['label'])} ({pct(top[3]['share'])}, {pct(top[3]['fva_share'])}) and {lc(top[4]['label'])} ({pct(top[4]['share'])}, {pct(top[4]['fva_share'])}). "
        f"The top {st['top_n']} industries are {pct(st['top_coverage'])} of exports. Of the {wb['n_big']} sectors with at least {int(wb['min_share'])}% of exports, {split_txt}. "
        f"Cross-check of a surprise in the TiVA data: TiVA's basic iron and steel ({pct(sc['tiva_share_all'])} of exports, {usd(sc['tiva_usd'])}) {steel_verdict} BACI's HS 72-73 "
        f"({pct(sc['baci_share'])} of goods exports, {usd(sc['baci_hs72_73_usd'])}), {steel_end}."
    )
    c54 = "s5-wb-sectors-table, s5-sectors-table, s5-sectors-foreign-content, s5-forwardness-sectors"

    # ------------------------------------------------------------ header and body
    header = (
        "# Section 5 takeaways: position in global value chains\n\n"
        f"Rendered by `analysis/s5/write_text.py` from `analysis/s5/results/*.json`. Every number below was computed by the scripts in `analysis/s5/` from `data/clean/` and `config/`. "
        f"Main source: OECD TiVA 2025 for Senegal and {civ} ({y0} to {y1}, {n_econ} economies, {n_ssa} in Sub-Saharan Africa). "
        f"UNCTAD-Eora only for Ghana and Mali ({ey0} to {ey1} table estimates) with a warning. World Bank GVC database (Borin-Mancini, OECD tables) for sector forwardness. "
        "Ranks say 'of N' with 1 = highest (or most upstream for forwardness). No chart in this section rests on a source pending clearance. "
        f"{oil}\n\n"
    )
    table = (
        "| Row | Answer | Charts |\n|---|---|---|\n"
        f"| 5.1 Value-added vs gross exports: size of foreign content | {a51} | {c51} |\n"
        f"| 5.2 GVC participation: backward + forward | {a52} | {c52} |\n"
        f"| 5.3 Upstream or downstream? | {a53} | {c53} |\n"
        f"| 5.4 Most GVC-integrated sectors | {a54} | {c54} |\n\n"
    )

    ssa_list = ", ".join(f"{names[c]} {T['ssa_last'][c]['participation']}" for c in T["ssa_order_by_participation"])
    e_rk = eo["ranks_participation"]
    support = (
        "## Supporting numbers\n"
        f"- 5.1: TiVA identity check, max gap between published FVA share and FVA/gross exports across all {n_econ} economies and years: {T['checks']['max_share_recompute_gap_points']} points. "
        f"Senegal {y1}: gross exports {usd(sen1['gross_exports'])}, domestic value added {usd(sen1['dva'])}, foreign value added {usd(sen1['fva'])}, domestic value added in others' exports (derived) {usd(sen1['dvx'])}.\n"
        f"- 5.2: participation of the {n_ssa} Sub-Saharan economies in TiVA, {y1} (%): {ssa_list}. TiVA median {med['participation']}, Sub-Saharan median {med_ssa['participation']}. "
        f"Eora {ey1} participation ranks (1 = highest, among {eo['n_econ']} economies with data and {eo['n_ssa']} in Sub-Saharan Africa): Senegal {rank_text(e_rk['SEN'])}, Ghana {rank_text(e_rk['GHA'])}, Mali {rank_text(e_rk['MLI'])}, {civ} {rank_text(e_rk['CIV'])}. "
        f"Eora's {eo['sen_nowcast']['year']} value for Senegal ({eo['sen_nowcast']['status'].split(' (')[0]}) keeps the same split: backward {eo['sen_nowcast']['backward']}, forward {eo['sen_nowcast']['forward']}, participation {eo['sen_nowcast']['participation']}.\n"
        f"- 5.3: Senegal's forwardness on the OECD tables runs from {fw['sen_oecd_min']} to {fw['sen_oecd_max']} over {R['years']['wb_tiva'][0]} to {R['years']['wb_tiva'][1]}, and on the Eora tables from {fw['sen_eora_min']} to {fw['sen_eora_max']} over {R['years']['wb_eora'][0]} to {R['years']['wb_eora'][1]}. "
        f"World Bank split for Senegal in {dis['wb_oecd_last']['year']} (OECD tables): pure backward {dis['wb_oecd_last']['pure_backward']}%, pure forward {dis['wb_oecd_last']['pure_forward']}%, two-sided {dis['wb_oecd_last']['two_sided']}%, GVC-related {dis['wb_oecd_last']['gvc_share']}%. "
        f"The eight largest foreign carrier industries hold {pct(ff['top_coverage'])} of Senegal's {pct(ff['total_share'])} forward participation.\n"
        f"- 5.4: GVC-related trade of the whole economy {usd(wbc['gvc_usd'])} on World Bank exports of {usd(wbc['gross_exports'])}, which is {pct(dis['wb_vs_tiva_exports_pct_last'])} of TiVA's own export total for {y1}.\n"
        f"- Gold check ({gold['year']}): Eora's export total is below BACI HS 71 gold exports alone for Ghana ({usd(gold['GHA']['eora_exports'])} vs {usd(gold['GHA']['baci_hs71'])}, gold {pct(gold['GHA']['hs71_share_of_goods'])} of goods exports) "
        f"and Mali ({usd(gold['MLI']['eora_exports'])} vs {usd(gold['MLI']['baci_hs71'])}, gold {pct(gold['MLI']['hs71_share_of_goods'])}). For Senegal gold is {pct(gold['SEN']['hs71_share_of_goods'])} of BACI goods exports and Eora covers {pct(gold['SEN']['eora_pct_wdi'])} of WDI exports.\n\n"
    )
    ranks = (
        "## Ranks used (1 = highest, 'of N' = economies with data, aggregates dropped)\n"
        f"- GVC participation, {y1} (OECD TiVA): {rank_text(rk['participation'])}.\n"
        f"- Backward participation (foreign content), {y1} (OECD TiVA): {rank_text(rk['backward_share'])}.\n"
        f"- Forward participation, {y1} (OECD TiVA): {rank_text(rk['forward_share'])}.\n"
        f"- World Bank forwardness, {R['years']['wb_tiva'][1]} (OECD tables, 1 = most upstream): {rank_text(fr)}.\n"
        f"- World Bank GVC-related trade share, {wb['year']} (OECD tables): {rank_text(wb['gvc_share_rank'])}.\n"
        f"- GVC participation, {ey1} (UNCTAD-Eora, with warning): {rank_text(e_rk['SEN'])}.\n"
        f"- TiVA's regional set is the {n_ssa} Sub-Saharan economies it covers ({', '.join(T['ssa8_names'])}), so regional ranks are 'of {n_ssa}'.\n\n"
    )
    caveats = (
        "## Caveats carried on the charts\n"
        f"- The sources disagree (the box on the page, s5-sources-disagree): OECD-based tables say downstream, Eora-based tables say upstream. Total participation differs by {dis['participation_gap_points']} points ({dis['tiva_overlap']['participation']}% vs {dis['eora_overlap']['participation']}% in {ov}) but the split flips. We follow the OECD reading and never call Senegal upstream from Eora alone.\n"
        f"- Eora warning: its export base is {cov['SEN_eora']['min']} to {cov['SEN_eora']['max']}% of WDI exports for Senegal, {cov['GHA_eora']['min']} to {cov['GHA_eora']['max']}% for Ghana and {cov['MLI_eora']['min']} to {cov['MLI_eora']['max']}% for Mali ({ey0} to {ey1}), against {cov['SEN_tiva']['min']} to {cov['SEN_tiva']['max']}% for Senegal in TiVA. Eora's 2016 to 2017 values are provisional and 2018 is a nowcast, so they are not charted.\n"
        f"- {oil}\n"
        "- TiVA's forward measure by industry is split by the foreign exporting industry, not Senegal's own, so sector upstreamness comes from the World Bank file only. The FVA/DVX family and the World Bank's Borin-Mancini family are never mixed in one chart without saying so.\n"
        f"- The World Bank's OECD-table export total for Senegal is {pct(dis['wb_vs_tiva_exports_pct_last'])} of TiVA's own in {y1}. BACI is used only for product-mix cross-checks, with trade totals from WDI.\n"
        "- Ranks on backward participation are neutral: a high rank means more foreign content, not a better position.\n\n"
    )
    requests = (
        "## Data requests and open items\n"
        "- The six `gvc_*` clean files now have rows in `data/MANIFEST.csv`. Chart sources point at the raw-file rows, where the numbers start.\n"
        "- Optional: intermediate imports as a share of total imports (her 'easy to calculate' offshoring measure) needs a BEC-to-HS6 correspondence, which is not in `data/clean/`. Request for data-puller: UN BEC Rev.4 correspondence from unstats.un.org.\n"
        "- Optional: an OECD TiVA country note for Senegal would be an official cross-check of the TiVA numbers (our data pull could not reach the page by script).\n"
    )

    text = header + table + support + ranks + caveats + requests
    check_style(text, "takeaways.md")
    (OUT / "takeaways.md").write_text(text, encoding="utf-8")
    print(f"wrote {OUT / 'takeaways.md'}")


if __name__ == "__main__":
    main()
