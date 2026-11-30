"""Section 4, part 3: render analysis/s4/takeaways.md and a reference page draft analysis/s4/page_draft.md.

Every number in both files comes from analysis/s4/results/rca.json and
results/endowments.json, written by rca.py and endowments.py. Nothing is typed.
The site page, content/s4.md, is hand-edited Markdown since T3.4 (Wave 3). This script no longer
writes to content/, so a re-run cannot undo page edits. page_draft.md is a reference only.

Run: .venv/bin/python analysis/s4/write_text.py   (after rca.py and endowments.py)
"""
from __future__ import annotations

import json
import pathlib

from common import FOCUS, OUT, ROOT, country_names, lecture_text, load_peers, load_product_groups, num_word


def load(name: str) -> dict:
    return json.loads((OUT / "results" / f"{name}.json").read_text(encoding="utf-8"))


def check_style(text: str, where: str) -> None:
    if "—" in text or ";" in text:
        raise ValueError(f"{where} contains an em dash or semicolon")


def fmt_list(items: list[str]) -> str:
    if not items:
        return "none"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def main() -> None:
    R = load("rca")
    E = load("endowments")
    L = load("labour_test")  # the Heckscher-Ohlin labour test (s4-labour-rca-lpi)
    H = load("rca_hs4")  # RCA one level down, at the HS 4 heading (s4-top5-rca-hs4, s4-rca-shift-hs4)
    names = country_names(load_peers())
    civ, gha, mli = names["CIV"], names["GHA"], names["MLI"]

    y0 = R["years"]["start"]
    yl = R["years"]["latest"]  # newest BACI year
    yc = R["years"]["latest_complete"]  # reference year
    yd = yc - 10  # a decade before the reference year
    ypwt = E["years"]["pwt"]
    yrent = E["years"]["rents"]
    # Lecture dates from config/class_links.json (they used to be typed here)
    lec_rca = lecture_text("Direct test of comparative advantage")  # the lecture that warned RCA is descriptive
    lec_abundance = lecture_text("Measuring factor abundance")
    lec_ho_test = lecture_text("Testing Heckscher-Ohlin")

    bg = R["broad_group_rca"]
    sen_bg = bg[str(yc)]["SEN"]
    sen_bg_old = bg[str(yd)]["SEN"]
    sen_bg_new = bg[str(yl)]["SEN"]
    peers = R["peers_latest_complete"]
    above1 = R["rca_above_1"]
    fuel = R["fuel"]
    top5 = R["top5_latest"]
    top5c = R["top5_latest_complete"]
    tops = R["top_by_country"]
    big = R["sen_biggest_advantages"]
    shift = R["shift_table"]
    new_adv = [r["chapter"] for r in shift if r["direction"] == "New advantage"]
    lost_adv = [r["chapter"] for r in shift if r["direction"] == "Advantage lost"]
    rising = [r["chapter"] for r in shift if r["direction"] == "Rising"]
    falling = [r["chapter"] for r in shift if r["direction"] == "Falling"]
    lab_rca = R["sen_labour_intensive_rca"]
    chem = R["chemicals_split"]
    assert chem["year"] == yc, "the chemicals split must be for the year row 4.1 describes"

    kl = E["capital_per_worker"]
    klr = E["capital_per_worker_rank"]
    hc = E["human_capital"]
    hcr = E["human_capital_rank"]
    ab = E["abundance_ratios"]["SEN"]
    ab_ssf = E["abundance_ratios"]["SSF"]
    lab_key, cap_key, hum_key = list(ab.keys())
    rents = E["rents_pct_gdp"]
    rr = E["rents_rank"]
    comp = E["rents_components_sen"]
    fs = E["fuel_share_pct"]
    fsr = E["fuel_share_rank"]
    lit = E["literacy"]
    litr = E["literacy_rank"]
    growth = E["capital_per_worker_growth_pct"]

    def rk(r: dict, which: str) -> str:
        return f"{r[which]} of {r[which + '_n']}"

    def pct_small(v: float, label: str) -> str:
        if v == 0:
            return f"no {label} rents"
        if v < 0.01:
            return f"{label} under 0.01%"
        return f"{label} at {v:.1f}%"

    def grew(v: float) -> str:
        return f"grew {v:.0f}%" if v >= 0 else f"fell {abs(v):.0f}%"

    detail = {d["hs2"]: d for d in R["chapter_detail"]}

    def heading(d: dict) -> str:
        """A lead heading as section 3 writes it: the code, then the official HS 2002 name shortened by the shared rule."""
        return f"HS {d['lead_hs4']} ({d['lead_name']})"

    def inside(hs2: str) -> str:
        d = detail.get(hs2)
        return f"{heading(d)}, {d['lead_share_of_chapter_pct']:.0f}% of the chapter" if d else ""

    inside_list = fmt_list([f"{heading(d)} is {d['lead_share_of_chapter_pct']:.0f}% of {d['label']}" for d in R["chapter_detail"][:5]])

    comtrade = fuel.get("comtrade_latest")
    comtrade_txt = (
        f" Senegal's own report to UN Comtrade puts fuels at {comtrade['share_pct']:.0f}% of {comtrade['year']} exports (data/clean/trade_sen_fuels_hs27.csv, Comtrade rows), so the shift continued after BACI ends."
        if comtrade
        else ""
    )

    def rank_pair(r: dict) -> str:
        return f"ranks {rk(r, 'global')} worldwide and {rk(r, 'regional')} in Sub-Saharan Africa"

    top5_labels = fmt_list([t["label"] for t in top5])
    top5c_labels = fmt_list([t["label"] for t in top5c])
    biggest = max(top5, key=lambda t: t["share_pct"])
    niche = R["top5_niche"]
    peer_tops = fmt_list([f"{names[c]} in {tops[c]['label']} (RCA {tops[c]['rca']:.0f})" for c in ("CIV", "GHA", "MLI")])
    pg = load_product_groups()
    grp = dict(zip(pg["hs2"], pg["broad_group"]))
    top5_peers = R["top5_peers"]
    n_groups_sen = len({grp[t["hs2"]] for t in top5_peers["SEN"]})
    peer_anchors = fmt_list([f"{names[c]} by {top5_peers[c][0]['label']} and {top5_peers[c][1]['label']}" for c in ("CIV", "GHA", "MLI")])
    direction_word = "toward minerals and fuels and away from fish and farm goods" if ("Fuels and mining" in R["trend_direction"]["rising"] and "Fish" in R["trend_direction"]["falling"]) else "see the trend chart"

    # Labour test numbers (all from results/labour_test.json). RCA values print as stored (no trailing zeros).
    lab_by = {r["iso3"]: r for r in L["countries"]}
    lab_sen = lab_by["SEN"]
    lab_cmp = [lab_by[c] for c in L["comparators"] if c in lab_by]
    lab_lo, lab_hi = L["labour_ratio_range"]
    lab_ed = L["lpi_edition"]
    lab_n = num_word(len(L["countries"]))

    def g(v: float) -> str:
        return f"{v:g}"

    def lpi_of(r: dict) -> str:
        return f"{r['lpi']['global']} of {r['lpi']['global_n']}" if r.get("lpi") else f"not in LPI {lab_ed}"

    lab_cmp_txt = fmt_list([f"{r['name']} {g(r['combined'])} (LPI {lpi_of(r)})" for r in lab_cmp]) if lab_cmp else "no benchmark exporter (missing from the clean BACI file)"
    lab_six_txt = fmt_list([f"{r['name']} {g(r['combined'])} (LPI {lpi_of(r)})" for r in L["countries"]])
    lab_worst = lab_by[L["worst_lpi"]]
    lab_lpi_txt = (
        f"Senegal also has the worst LPI rank of the {lab_n} ({lpi_of(lab_sen)} in {lab_ed}, 1 = best)"
        if L["worst_lpi"] == "SEN"
        else f"Senegal ranks {lpi_of(lab_sen)} on the LPI {lab_ed} (1 = best, {lab_worst['name']} is the worst of the {lab_n} at {lab_worst['lpi']['global']})"
    )
    lab_counter = L["counterexample"]
    lab_counter_txt = (
        f", and {lab_by[lab_counter['below_1']]['name']} ranks {lpi_of(lab_by[lab_counter['below_1']])} with an RCA of {g(lab_by[lab_counter['below_1']]['combined'])}, so logistics cannot be the whole story"
        if lab_counter
        else ""
    )
    lab_abundant_txt = (
        f"all {lab_n} countries compared are labour-abundant by her measure (labour ratio {lab_lo:.1f} to {lab_hi:.1f})"
        if L["all_labour_abundant"]
        else "the countries compared differ in labour abundance (see the chart note)"
    )

    # HS 4 numbers (all from results/rca_hs4.json, written by rca_hs4.py)
    h5 = H["top5"]
    h_n_file = H["n_file_exporters"]
    h_floor = H["min_share_top5_pct"]
    # Rubric rows use the short takeaway names (the lead six-digit line's description where the official name is long, as
    # the chart notes explain), the supporting numbers the full shortened official names.
    h5_txt = fmt_list([f"HS {t['hs4']} {t['takeaway_name']} (RCA {t['rca_latest']:g}, {t['share_pct']}% of exports)" for t in h5])
    h5_ranks_txt = ", ".join(f"HS {t['hs4']} {t['name']} {t['file_rank']} of {t['file_rank_n']}" for t in h5)
    h_primary_txt = "all five" if H["top5_primary_count"] == len(h5) else f"{num_word(H['top5_primary_count'])} of the five"
    h_strict_txt = fmt_list([f"HS {t['hs4']} {t['name']} (RCA {t['rca']:g}, {t['share_pct']}% of exports)" for t in H["strict_top5"]])
    h_skip = H["skipped_above_floor"]
    h_skip_names = fmt_list([f"HS {t['hs4']} {t['name']} (RCA {t['rca']:g}, {t['share_pct']}% of exports)" for t in h_skip])
    h_skip_verb = "ranks" if len(h_skip) == 1 else "rank"
    h_skip_txt = (
        f" {h_skip_names} {h_skip_verb} above the table's five on RCA alone but under the {h_floor:.0f}% floor."
        if h_skip
        else f" No heading under the {h_floor:.0f}% floor ranks above the table's five on RCA alone."
    )
    h_wigs = H.get("chapter_niche_heading")

    def ordinal(n: int) -> str:
        suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
        return f"{n}{suffix}"

    h_wigs_txt = (
        f" The wigs heading HS {h_wigs['hs4']} ({h_wigs['name']}), which leads the chapter table through {h_wigs['chapter_label']}, is {ordinal(h_wigs['position_on_rca_alone'])} on RCA alone at HS 4 (RCA {h_wigs['rca']:g}, {h_wigs['share_pct']}% of exports)."
        if h_wigs and h_wigs.get("position_on_rca_alone")
        else ""
    )
    h_above = H["rca_above_1"]
    h_shift = H["shift_table"]
    h_new = [f"HS {r['hs4']} {r['takeaway_name']}" for r in h_shift if r["direction"] == "New advantage"]
    h_lost = [f"HS {r['hs4']} {r['takeaway_name']}" for r in h_shift if r["direction"] == "Advantage lost"]
    h_rising = [f"HS {r['hs4']} {r['name']}" for r in h_shift if r["direction"] == "Rising"]
    h_falling = [f"HS {r['hs4']} {r['name']}" for r in h_shift if r["direction"] == "Falling"]

    # ------------------------------------------------------------------ takeaways.md
    tk = f"""# Section 4 takeaways: specialization and comparative advantage

Written by `analysis/s4/write_text.py` from the numbers in `analysis/s4/results/`. Data: CEPII BACI HS02 V202601 ({y0} to {yl}, {yl} provisional), PWT 11.0 ({ypwt}), WDI rents (to {yrent}). RCA is Balassa's index: a product's share of Senegal's exports over its share of world exports, above 1 means revealed comparative advantage.

| Row | Answer | Charts |
|---|---|---|
| 4.1 RCA by sector vs peers | In {yc} Senegal has a revealed comparative advantage in fish (RCA {sen_bg['Fish']:.1f}), fuels and mining ({sen_bg['Fuels and mining']:.1f}), agriculture and food ({sen_bg['Agriculture and food']:.1f}) and chemicals ({sen_bg['Chemicals']:.2f}, where phosphoric acid is {chem['phosphoric_acid_share_of_chemicals_pct']:.0f}% of chemical exports), and none in manufacturing ({sen_bg['Manufacturing']:.2f}), a wider base than {civ} and {gha} (cocoa) or {mli} (gold). Its largest top-five chapter in {yl}, {biggest['label']}, ranks {rk(biggest, 'global')} economies worldwide and {rk(biggest, 'regional')} in Sub-Saharan Africa on {yl} RCA. One level down, at the HS 4 heading, its five strongest industries in {yl} (among headings of at least {h_floor:.0f}% of exports) are {h5_txt}, together {H['top5_share_pct']:.0f}% of exports, {h_primary_txt} resting on natural resources or farmland. | s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-rca-hs4, s4-top5-peers, s4-chapter-detail |
| 4.2 Shift over the decade | Yes, {direction_word}: between {yd} and {yc} fuels and mining rose from RCA {sen_bg_old['Fuels and mining']:.1f} to {sen_bg['Fuels and mining']:.1f} and chemicals from {sen_bg_old['Chemicals']:.2f} to {sen_bg['Chemicals']:.2f}, while fish fell from {sen_bg_old['Fish']:.1f} to {sen_bg['Fish']:.1f} and agriculture and food from {sen_bg_old['Agriculture and food']:.1f} to {sen_bg['Agriculture and food']:.1f}. First oil in {yl} took fuels to {fuel['sen_share_pct'][str(yl)]:.0f}% of exports and mechanically cut every non-fuel RCA by {fuel['nonfuel_rca_cut_pct_latest']:.0f}% through the denominator (against {fuel['nonfuel_rca_cut_pct_latest_complete']:.0f}% in {yc}). At the HS 4 heading, {h_above[str(yd)]['headings']} industries were above 1 in {yd} and {h_above[str(yc)]['headings']} in {yc}, covering {h_above[str(yc)]['export_share_pct']:.0f}% of exports. New since {yd}: {fmt_list(h_new)}. Lost: {fmt_list(h_lost)}. | s4-rca-senegal-trend, s4-rca-shift-table, s4-rca-shift-hs4, s4-rca-fuels-effect, s4-fuel-share |
| 4.3 Labour-, capital- or resource-abundant | Labour-abundant and capital-scarce: capital per worker is {kl['SEN']:,.0f} US$ ({ypwt}), {E['kl_ratio_to_world_median']:.2f} times the world median, and {rank_pair(klr)}, while Senegal's share of the world's workers is {ab[lab_key]:.1f} times its share of world GDP against {ab[cap_key]:.2f} for capital. Only mildly resource-rich before oil: rents were {rents['SEN']:.1f}% of GDP in {yrent} ({rank_pair(rr)}, 1 = highest), but fuels reached {fs['SEN']:.0f}% of goods exports in {yl} ({rank_pair(fsr)}). | s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share, s4-endowments-table |
| 4.4 Does RCA match Heckscher-Ohlin | Partly: with natural resources counted as factors the fit is good, since Senegal exports what uses its coast, phosphate rock, limestone, farmland and now oil intensively. The labour half fails, and we tested it instead of asserting it: {lab_abundant_txt}, yet in {yc} Senegal's RCA in apparel and footwear (HS 61, 62 and 64 together) was {g(lab_sen['combined'])}, rank {rk(lab_sen['combined_rank'], 'global')} worldwide and {rk(lab_sen['combined_rank'], 'regional')} in Sub-Saharan Africa (1 = highest), against {lab_cmp_txt}. {lab_lpi_txt}, which is consistent with trade costs holding back labour-intensive exports but does not prove it{lab_counter_txt}. | s4-labour-rca-lpi, s4-abundance-ratios, s4-endowments-table, s4-rca-broad-groups, s4-chapter-detail |
| 4.5 What exporters look like (optional) | No data: `data/clean/` has no firm-level or exporter-level file (number of exporters, size, survival), so this row is not answered. A data-puller request is listed in `reviews/wave2/T2.5.md`. | none |

## Supporting numbers
- 4.1: Senegal's biggest chapters with RCA above 1 in {yc} are {fmt_list([f"{b['label']} (RCA {b['rca']:.1f}, {b['share_pct']:.0f}% of exports)" for b in big])}. Peers' top chapters by RCA (at least 1% of exports): {peer_tops}. Problem Set 1 top five for {yl}: {top5_labels} (s4-top5-rca). Inside the chapters: {inside_list} (s4-chapter-detail). At the HS 4 heading (s4-top5-rca-hs4), the first five on RCA alone in {yl} are {h_strict_txt}.{h_skip_txt}{h_wigs_txt} The HS 4 file covers Senegal and the {h_n_file - 1} other West African economies in config/peers.json only, so the HS 4 ranks are among those {h_n_file}.
- 4.2: new advantages since {yd}: {fmt_list(new_adv)}. Lost: {fmt_list(lost_adv)}. Chapters above 1: {above1[str(yd)]['chapters']} in {yd}, {above1[str(yc)]['chapters']} in {yc}, {above1[str(yl)]['chapters']} in {yl}, covering {above1[str(yd)]['export_share_pct']:.0f}%, {above1[str(yc)]['export_share_pct']:.0f}% and {above1[str(yl)]['export_share_pct']:.0f}% of exports (s4-rca-shift-table). Manufacturing RCA {sen_bg_old['Manufacturing']:.2f} in {yd}, {sen_bg['Manufacturing']:.2f} in {yc}. At the HS 4 heading (s4-rca-shift-hs4): headings above 1 were {h_above[str(yd)]['headings']} in {yd}, {h_above[str(yc)]['headings']} in {yc} and {h_above[str(yl)]['headings']} in {yl}, covering {h_above[str(yd)]['export_share_pct']:.0f}%, {h_above[str(yc)]['export_share_pct']:.0f}% and {h_above[str(yl)]['export_share_pct']:.0f}% of exports. Rising: {fmt_list(h_rising)}. Falling: {fmt_list(h_falling)}. The table keeps headings that reached {H['min_share_shift_pct']:.0f}% of exports in one of the three years ({H['n_small_left_out']} smaller ones left out).
- 4.3: human capital (PWT hc {hc['SEN']:.2f}) {rank_pair(hcr)}. Education-weighted labour ratio {ab[hum_key]:.1f} (above 1 only because workers are many, not well schooled). World rents {rents['WLD']:.1f}%, Sub-Saharan Africa {rents['SSF']:.1f}%, {gha} {rents['GHA']:.1f}%, {mli} {rents['MLI']:.1f}%. Capital per worker {grew(growth['SEN'])} over {y0} to {ypwt}.
- 4.4: apparel and footwear are {R['sen_labour_intensive_share_pct']:.1f}% of Senegal's exports, with chapter RCAs of {fmt_list([f"{v:.2f}" for v in lab_rca.values()])} (HS 61, 62, 64) and manufacturing as a whole at {sen_bg['Manufacturing']:.2f}. Peers' manufacturing RCA: {civ} {peers['CIV']['manufacturing_rca']:.2f}, {gha} {peers['GHA']['manufacturing_rca']:.2f}, {mli} {peers['MLI']['manufacturing_rca']:.2f}. Labour test (s4-labour-rca-lpi), {yc} RCA for HS 61, 62 and 64 together with the LPI {lab_ed} rank (1 = best): {lab_six_txt}. LPI {lab_ed} is used for all {lab_n} because it is Senegal's latest edition. Our check is a comparison across {lab_n} countries, not a formal test ({lec_ho_test} lecture).

## Ranks used (1 = best, "of N" = World Bank economies with data)
- Capital per worker, {ypwt} (PWT cn/emp): {rk(klr, 'global')} worldwide, {rk(klr, 'regional')} in Sub-Saharan Africa (1 = most capital per worker).
- Human capital index, {ypwt} (PWT hc): {rk(hcr, 'global')} worldwide, {rk(hcr, 'regional')} in Sub-Saharan Africa.
- Natural resource rents, {yrent} (% of GDP): {rk(rr, 'global')} worldwide, {rk(rr, 'regional')} in Sub-Saharan Africa (1 = highest share).
- Fuel share of goods exports, {yl} (BACI HS 27): {rk(fsr, 'global')} worldwide, {rk(fsr, 'regional')} in Sub-Saharan Africa (1 = highest share).
- RCA of Senegal's top-five chapters, {yl}, among economies exporting that year: {", ".join(f"{t['label']} {rk(t, 'global')} worldwide and {rk(t, 'regional')} in the region" for t in top5)}.
- RCA of Senegal's top-five HS 4 headings, {yl}, among the {h_n_file} West African economies in the clean HS 4 file (the ECOWAS members of {yl}, 1 = highest, s4-top5-rca-hs4): {h5_ranks_txt}. World and Sub-Saharan ranks at the HS 4 level would need BACI HS 4 exports for every exporter, which data/clean holds at the chapter level only (listed as a data request).
- Adult literacy (latest year from {litr['window_from']}): {rk(litr, 'global')} worldwide, {rk(litr, 'regional')} in Sub-Saharan Africa.
- RCA in apparel and footwear (HS 61, 62 and 64 together), {yc}, among economies exporting that year: {rk(lab_sen['combined_rank'], 'global')} worldwide, {rk(lab_sen['combined_rank'], 'regional')} in Sub-Saharan Africa (1 = highest, s4-labour-rca-lpi).
- Logistics Performance Index {lab_ed} (Senegal's latest edition): {lpi_of(lab_sen)} worldwide, {lab_sen['lpi']['regional']} of {lab_sen['lpi']['regional_n']} in Sub-Saharan Africa (1 = best, s4-labour-rca-lpi, same as section 2).

## Caveats carried on the charts
- BACI is used for shares and RCA, WDI for trade levels. BACI's Senegal imports run far above WDI, exports are closer (s3-baci-vs-wdi).
- {yl} is the least complete BACI year, so {yc} is the reference year for cross-country comparisons and {yl} is shown for the oil effect.
- Chapter 71 (gold) is counted in fuels and mining as a primary commodity after UNCTAD, chemicals count as manufactures in UNCTAD but are shown as their own group here.
- PWT values are in 2021 US$ at PPP. WDI rents end in {yrent}, before oil and gas production.
- RCA is descriptive (her {lec_rca} caveat): it shows what Senegal sells abroad, not why.
"""

    # ------------------------------------------------------------------ content/s4.md
    page = f"""# Specialization and comparative advantage

Reference draft rendered by `analysis/s4/write_text.py` from the computed results. Not shown on the site: the page is `content/s4.md`, hand-edited.

Which goods is Senegal relatively good at selling abroad, has that changed over the past decade, and does the pattern fit what its endowments predict? We answer with Balassa's revealed comparative advantage (RCA) index, computed from CEPII BACI trade data for {y0} to {yl}, and with factor endowments from the Penn World Table and the World Bank. RCA = (Senegal's exports of a product / Senegal's total exports) divided by (world exports of that product / world total exports). A value above 1 means Senegal's export basket leans toward that product more than the world's does (s4-rca-heatmap). As the {lec_rca} lecture warned, RCA is descriptive. It says what a country sells, not why.

## What Senegal is relatively good at

[[chart:s4-rca-heatmap]]

Senegal's advantages are spread across resource-based goods rather than concentrated in one crop or mineral. In {yc}, the latest complete BACI year, its biggest export chapters with RCA above 1 were {fmt_list([f"{b['label']} (RCA {b['rca']:.1f}, {b['share_pct']:.0f}% of exports)" for b in big])} (s4-rca-heatmap). The peers look different: {peer_tops} (s4-top5-peers). None of the four countries has an advantage in machinery, electrical equipment or vehicles (s4-rca-heatmap).

[[chart:s4-rca-broad-groups]]

Grouping the {R['n_chapters']} HS chapters into {num_word(R['n_groups'])} broad groups makes the pattern plain. In {yc} Senegal's RCA was {sen_bg['Fish']:.1f} in fish, {sen_bg['Agriculture and food']:.1f} in agriculture and food, {sen_bg['Fuels and mining']:.1f} in fuels and mining and {sen_bg['Chemicals']:.2f} in chemicals, but only {sen_bg['Manufacturing']:.2f} in manufacturing (s4-rca-broad-groups). Manufacturing is weak for every peer too: {civ} {peers['CIV']['manufacturing_rca']:.2f}, {gha} {peers['GHA']['manufacturing_rca']:.2f}, {mli} {peers['MLI']['manufacturing_rca']:.2f} (s4-rca-broad-groups). Senegal's chemicals advantage is {inside('28')}, made from its phosphate rock, so it is a processed natural resource rather than a sign of a broad chemicals industry (s4-chapter-detail).

[[chart:s4-top5-rca]]

Ranking every chapter by RCA, as in Problem Set 1, gives Senegal's top five for {yl}: {top5_labels} (s4-top5-rca). {num_word(R['top5_primary_count']).capitalize()} of the five rest on natural resources or farmland. {("The exception is " + fmt_list([f"{n['label']}, a niche worth {n['share_pct']}% of exports" for n in niche]) + ".") if niche else ""} The largest of the five, {biggest['label']}, is {biggest['share_pct']}% of exports and ranks {rk(biggest, 'global')} economies worldwide and {rk(biggest, 'regional')} in Sub-Saharan Africa on RCA (s4-top5-rca). In {yc} the top five were {top5c_labels} (s4-top5-rca).

[[chart:s4-chapter-detail]]

Chapter names hide what Senegal actually ships. The four-digit detail shows that {inside_list} (s4-chapter-detail). So each advantage is one or two specific products tied to the coast, the phosphate basin, limestone quarries or groundnut farms, which matters for the Heckscher-Ohlin reading below.

[[chart:s4-top5-peers]]

Senegal's top five in {yc} span {num_word(n_groups_sen)} of the {num_word(R['n_groups'])} broad groups. The peers' lists are anchored by one or two commodities: {peer_anchors} (s4-top5-peers). A very high RCA on a tiny export share is a niche, so the table shows the two columns side by side.

## Has comparative advantage shifted over the decade?

[[chart:s4-rca-senegal-trend]]

Yes, {direction_word} (s4-rca-senegal-trend). Between {yd} and {yc} Senegal's RCA in fuels and mining rose from {sen_bg_old['Fuels and mining']:.1f} to {sen_bg['Fuels and mining']:.1f} and in chemicals from {sen_bg_old['Chemicals']:.2f} to {sen_bg['Chemicals']:.2f}. Fish fell from {sen_bg_old['Fish']:.1f} to {sen_bg['Fish']:.1f} and agriculture and food from {sen_bg_old['Agriculture and food']:.1f} to {sen_bg['Agriculture and food']:.1f}. Manufacturing stayed far below 1 throughout ({sen_bg_old['Manufacturing']:.2f} to {sen_bg['Manufacturing']:.2f}) (s4-rca-senegal-trend). In {yl} fuels and mining reached {sen_bg_new['Fuels and mining']:.1f} as crude oil arrived (s4-rca-senegal-trend).

[[chart:s4-rca-shift-table]]

Chapter by chapter, Senegal had {above1[str(yd)]['chapters']} chapters above 1 in {yd}, {above1[str(yc)]['chapters']} in {yc} and {above1[str(yl)]['chapters']} in {yl}, so the list is getting shorter. But the advantaged chapters covered {above1[str(yc)]['export_share_pct']:.0f}% of exports in {yc} against {above1[str(yd)]['export_share_pct']:.0f}% in {yd}, so exports are concentrating in them (s4-rca-shift-table). New advantages since {yd}: {fmt_list(new_adv)}. Advantages lost: {fmt_list(lost_adv)}. Rising: {fmt_list(rising)}. Falling: {fmt_list(falling)} (s4-rca-shift-table). The direction is toward minerals, fuels and processed phosphates, and away from fish, several food products and the few light manufactures Senegal used to sell.

[[chart:s4-rca-fuels-effect]]

First oil changes the arithmetic of every other RCA. Fuels (HS 27) went from {fuel['sen_share_pct'][str(yc)]:.1f}% of Senegal's exports in {yc} to {fuel['sen_share_pct'][str(yl)]:.1f}% in {yl}, when crude oil (HS 2709) jumped to {fuel['split'][str(yl)]['crude_2709_musd']:.0f} million US$ from {fuel['split'][str(yc)]['crude_2709_musd']:.0f} million (s4-fuel-share). Because RCA divides each product by total exports, a bigger total shrinks every other product's share. Removing fuels from both Senegal's and the world's totals shows the size of that effect: every non-fuel RCA is multiplied by (1 minus Senegal's fuel share) over (1 minus the world's fuel share), which was {fuel['denominator_factor'][str(yc)]:.2f} in {yc} and {fuel['denominator_factor'][str(yl)]:.2f} in {yl} (s4-rca-fuels-effect). So oil alone cut Senegal's non-fuel RCAs by about {fuel['extra_cut_from_oil_pct']:.0f}% between the two years with no change in what its farms, boats and plants sold. Non-fuel exports were {R['nonfuel_totals_musd'][str(yc)]:,.0f} million US$ in {yc} and {R['nonfuel_totals_musd'][str(yl)]:,.0f} million in {yl} (s4-rca-fuels-effect). Of the {yl} top five, {fmt_list([t['label'] for t in top5 if t['rca_latest'] < t['rca_latest_complete']])} fell between {yc} and {yl}, while {fmt_list([t['label'] for t in top5 if t['rca_latest'] > t['rca_latest_complete']])} rose despite the smaller factor (s4-top5-rca). Read the drops with that in mind, and remember that {yl} is the least complete BACI year.

## Endowments: labour, capital or resources?

[[chart:s4-capital-per-worker]]

Her first abundance measure is a factor per worker. Senegal's capital stock per worker was {kl['SEN']:,.0f} US$ in {ypwt} (2021 prices at PPP), against a world median of {kl['World_median']:,.0f} and a Sub-Saharan median of {kl['SSA_median']:,.0f} (s4-capital-per-worker). It ranks {rk(klr, 'global')} economies worldwide and {rk(klr, 'regional')} in Sub-Saharan Africa, about level with {civ} ({kl['CIV']:,.0f}), below {gha} ({kl['GHA']:,.0f}) and far above {mli} ({kl['MLI']:,.0f}) (s4-capital-per-worker).

[[chart:s4-capital-per-worker-trend]]

Capital per worker has been rising. Senegal's {grew(growth['SEN'])} between {y0} and {ypwt}, while {civ}'s {grew(growth['CIV'])}, {gha}'s {grew(growth['GHA'])} and {mli}'s {grew(growth['MLI'])} (s4-capital-per-worker-trend). Heckscher-Ohlin links a rising capital-labour ratio to a shift toward capital-intensive goods, and the {yl} shift toward oil, cement and phosphoric acid is at least consistent with that, since those are capital-intensive processes (s4-rca-senegal-trend).

[[chart:s4-abundance-ratios]]

Her second measure compares a country's share of the world supply of a factor with its share of world GDP. Senegal has {ab[lab_key]:.1f} times as large a share of the world's workers as of world GDP, {ab[hum_key]:.1f} times for education-weighted labour, but only {ab[cap_key]:.2f} times for physical capital (s4-abundance-ratios). The region as a whole shows the same shape (labour {ab_ssf[lab_key]:.1f}, capital {ab_ssf[cap_key]:.2f}). On this measure Senegal is labour-abundant and capital-scarce. Its human capital per worker is low all the same: the PWT index is {hc['SEN']:.2f} against a world median of {hc['World_median']:.2f}, rank {rk(hcr, 'global')} worldwide and {rk(hcr, 'regional')} in the region, and adult literacy is {lit['SEN']['value']:.0f}% ({lit['SEN']['year']}) against {lit['SSF']['value']:.0f}% for Sub-Saharan Africa (s4-endowments-table). The education-weighted ratio is above 1 only because Senegal has so many workers, not because they are highly schooled.

[[chart:s4-resource-rents]]

Is Senegal resource-rich? Before oil, only mildly. Natural resource rents were {rents['SEN']:.1f}% of GDP in {yrent}, above the world's {rents['WLD']:.1f}% but well below Sub-Saharan Africa's {rents['SSF']:.1f}%, {gha}'s {rents['GHA']:.1f}% and {mli}'s {rents['MLI']:.1f}% (s4-resource-rents). Senegal ranks {rk(rr, 'global')} economies worldwide and {rk(rr, 'regional')} in the region. Its rents were minerals ({comp['mineral']:.1f}% of GDP, phosphates and gold) and forests ({comp['forest']:.1f}%), with {pct_small(comp['gas'], 'gas')} and {pct_small(comp['oil'], 'oil')} (s4-resource-rents). Averaged over {y0} to {yrent}, Senegal's rents were {E['rents_sen_avg_2003_2021']:.1f}% of GDP.

[[chart:s4-fuel-share]]

The WDI rents series ends in {yrent}, before production started, so for later years we use the trade data. Fuels were {fs['SEN']:.0f}% of Senegal's goods exports in {yl}, against {fs['CIV']:.0f}% for {civ}, {fs['GHA']:.0f}% for {gha} and {fs['MLI']:.0f}% for {mli}, and Senegal ranks {rk(fsr, 'global')} economies worldwide and {rk(fsr, 'regional')} in Sub-Saharan Africa on that share (s4-endowments-table). Before {yl} most of Senegal's fuel exports were refined products from the Dakar refinery (HS 2710). In {yl} crude oil was {fuel['split'][str(yl)]['crude_2709_share_pct']}% of exports and refined products {fuel['split'][str(yl)]['refined_2710_share_pct']}% (s4-fuel-share).{comtrade_txt}

[[chart:s4-endowments-table]]

## Does the pattern fit Heckscher-Ohlin?

Partly. Heckscher-Ohlin says a country exports the goods that use its abundant factors intensively. Taking natural resources as factors, as the {lec_abundance} lecture did, the fit is good: Senegal's fish, phosphates and phosphoric acid, cement and salt, groundnuts and now crude oil all use its coast, phosphate rock, limestone, farmland and oil fields intensively (s4-top5-rca, s4-endowments-table). The {yl} move toward oil is the textbook case of a new endowment tilting production and exports toward the good that uses it.

The two-factor version, capital against labour, fits poorly. By both of her measures Senegal is labour-abundant and capital-scarce, so the model predicts exports of labour-intensive manufactures such as clothing and footwear. Senegal's RCA in apparel and footwear (HS 61, 62 and 64) is {fmt_list([f"{v:.2f}" for v in lab_rca.values()])}, and those chapters are {R['sen_labour_intensive_share_pct']:.1f}% of its exports (s4-rca-broad-groups). Its peers show the same gap. This is the familiar Sub-Saharan puzzle rather than a Senegalese one: labour is plentiful but its human capital is low (rank {rk(hcr, 'global')}, s4-endowments-table), the logistics and institutional weaknesses documented in section 2 raise the cost of exporting manufactures, and the domestic market is small, so the labour advantage does not turn into manufactured exports.

[[chart:s4-labour-rca-lpi]]

We test that reading instead of asserting it. {L['takeaway']} Senegal's combined RCA ranks {rk(lab_sen['combined_rank'], 'global')} economies worldwide and {rk(lab_sen['combined_rank'], 'regional')} in Sub-Saharan Africa, where 1 is the highest (s4-labour-rca-lpi). LPI {lab_ed} is used for all {lab_n} countries because it is Senegal's latest edition. A comparison across {lab_n} countries is suggestive, not a formal test, in the spirit of the {lec_ho_test} lecture on testing H-O.

## What Senegal's exporters look like

No firm-level data on exporters (how many there are, how large, how long they survive) is in our approved data, so this optional question is left open.

## Data notes

- Trade shares and RCA use CEPII BACI, which reconciles each flow between the exporter's and the importer's reports. For Senegal, BACI exports are close to WDI but BACI imports run well above Senegal's official figures, so levels of trade come from WDI in section 3 and only shares come from BACI here (G1.5, T1.2).
- {yl} is the newest and least complete BACI year, so cross-country comparisons use {yc} and {yl} is shown only for the oil effect.
- Product groups follow config/product_groups.csv: {", ".join(f"{g} ({r})" for g, r in R['group_ranges'].items())}. Gold (HS 71) counts as a primary commodity in fuels and mining after UNCTAD, and chemicals are shown as their own group.
- PWT 11.0 values are in 2021 US$ at purchasing power parity. Capital per worker across countries uses capital at current PPPs (cn/emp), and the growth index uses constant national prices (rnna/emp), as PWT recommends.
- Ranks always say "of N", where N is the number of World Bank economies with data, and 1 is the highest value.
"""

    check_style(tk, "takeaways.md")
    check_style(page, "page_draft.md")
    (OUT / "takeaways.md").write_text(tk, encoding="utf-8")
    (OUT / "page_draft.md").write_text(page, encoding="utf-8")  # reference only, never content/s4.md (T3.4)
    print("wrote", OUT / "takeaways.md", "and", OUT / "page_draft.md")


if __name__ == "__main__":
    main()
