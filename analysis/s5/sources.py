"""Section 5, part 3: the sources disagree, Eora for Ghana and Mali, and export-coverage checks.

Charts: s5-forwardness-country, s5-sources-disagree, s5-eora-peers, s5-eora-peers-split,
s5-export-coverage, s5-eora-gap-check. Numbers for the text: analysis/s5/results/sources.json.

Run: .venv/bin/python analysis/s5/sources.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402

from common import (  # noqa: E402
    DEF_FORWARDNESS, EORA, EORA_WARNING, FAMILY_WARNING, FOCUS, MAIN_PAIR, TIVA, WB_EORA, WB_TIVA, default_peers,
    display_names, eora_country_year, global_and_ssa_rank, load_baci_hs2, load_crosscheck, load_peers, load_regions,
    load_wb_country_year, r1, r2, rank_text, save_results, series, src_baci, src_eora_main, src_eora_page, src_regions,
    src_tiva_levels, src_tiva_shares, src_wb_guide, src_wb_gvc, src_wdi_exports, tiva_country_year, write_chart,
)

SCRIPT = "analysis/s5/sources.py"
MEASURES = [("backward_share", "Backward"), ("forward_share", "Forward"), ("participation", "Total GVC participation")]


def verdict_fva(back: float, fwd: float) -> str:
    if back > fwd:
        return "backward above forward: leans downstream"
    if fwd > back:
        return "forward above backward: leans upstream"
    return "balanced"


def verdict_fw(f: float) -> str:
    if f > 0:
        return "forwardness above 0: leans upstream"
    if f < 0:
        return "forwardness below 0: leans downstream"
    return "forwardness 0: neutral"


def main() -> None:
    peers = load_peers()
    reg = load_regions()
    econ = set(reg["iso3"])
    ssa = set(reg.loc[reg["region_code"] == "SSF", "iso3"])
    four = default_peers(peers)  # SEN, CIV, GHA, MLI

    tiva = tiva_country_year()
    eora = eora_country_year(real_only=True)
    names = display_names(pd.concat([tiva, eora]), peers)
    ty0, ty1 = int(tiva["year"].min()), int(tiva["year"].max())
    ey0, ey1 = int(eora["year"].min()), int(eora["year"].max())  # 1990-2015 (real Eora years)
    overlap = ey1  # last year with TiVA, Eora and both World Bank tables

    wb = load_wb_country_year()
    wb = wb[wb["iso3"].isin(econ)]
    wbt = wb[wb["wb_source_table"] == WB_TIVA]
    wbe = wb[wb["wb_source_table"] == WB_EORA]
    wy1 = int(wbt["year"].max())
    wey1 = int(wbe["year"].max())

    def wb_row(tbl: pd.DataFrame, code: str, year: int) -> pd.Series:
        r = tbl[(tbl["iso3"] == code) & (tbl["year"] == year)]
        if len(r) != 1:
            raise ValueError(f"WB {code} {year}: {len(r)} rows")
        return r.iloc[0]

    def cy_row(tbl: pd.DataFrame, code: str, year: int) -> pd.Series:
        r = tbl[(tbl["iso3"] == code) & (tbl["year"] == year)]
        if len(r) != 1:
            raise ValueError(f"{code} {year}: {len(r)} rows")
        return r.iloc[0]

    # ------------------------------------- chart 1: WB forwardness, two tables
    def fw_series(tbl: pd.DataFrame, code: str, label: str) -> dict:
        d = tbl[tbl["iso3"] == code].sort_values("year")
        return series(f"{names[code]}: {label}", code, [int(v) for v in d["year"]], [r2(v) for v in d["forwardness"]])

    sen_t = wbt[wbt["iso3"] == FOCUS]
    sen_e = wbe[wbe["iso3"] == FOCUS]
    sen_t_neg = int((sen_t["forwardness"] < 0).sum())
    sen_e_pos = int((sen_e["forwardness"] > 0).sum())
    fw_t1 = float(wb_row(wbt, FOCUS, wy1)["forwardness"])
    fw_e1 = float(wb_row(wbe, FOCUS, wey1)["forwardness"])
    fw_t_ov = float(wb_row(wbt, FOCUS, overlap)["forwardness"])
    fw_e_ov = float(wb_row(wbe, FOCUS, overlap)["forwardness"])
    civ_t1 = float(wb_row(wbt, "CIV", wy1)["forwardness"])
    wb_last = wbt[wbt["year"] == wy1].set_index("iso3")
    fw_rank = global_and_ssa_rank(wb_last["forwardness"], FOCUS, ssa)
    fw_rank_civ = global_and_ssa_rank(wb_last["forwardness"], "CIV", ssa)
    write_chart({
        "id": "s5-forwardness-country",
        "section": "5",
        "title": f"Upstream or downstream? World Bank forwardness index for Senegal and {names['CIV']} on two input-output tables",
        "type": "line",
        "x_label": "Year",
        "y_label": "Forwardness index, -1 (downstream) to 1 (upstream)",
        "units": "index from -1 to 1",
        "peer_switcher": False,  # Cote d'Ivoire is the only default peer on the OECD tables, so there is no choice to offer
        "data": {"series": [
            fw_series(wbt, FOCUS, f"OECD tables ({ty0}-{wy1})"),
            fw_series(wbe, FOCUS, f"Eora tables ({ey0}-{wey1})"),
            fw_series(wbt, "CIV", f"OECD tables ({ty0}-{wy1})"),
            fw_series(wbe, "CIV", f"Eora tables ({ey0}-{wey1})"),
        ]},
        "rank": {"global": fw_rank["global"], "global_n": fw_rank["global_n"], "regional": fw_rank["regional"], "regional_n": fw_rank["regional_n"],
                 "year": wy1, "index": "World Bank forwardness, OECD tables (1 = most upstream)"},
        "sources": [src_wb_gvc(), src_wb_guide()],
        "note": (
            f"{DEF_FORWARDNESS} The World Bank applies the same formula to two sets of input-output tables: the OECD inter-country tables behind TiVA, and the Eora26 tables. "
            f"For Senegal the sign flips with the table, so the upstream-or-downstream verdict depends on the data source, not the formula. The OECD-based result is our main reading, because OECD TiVA is the main value chain source on this site. "
            f"Rank among the {fw_rank['global_n']} economies on the OECD tables in {wy1}: Senegal {fw_rank['global']} of {fw_rank['global_n']} worldwide and {fw_rank['regional']} of {fw_rank['regional_n']} in Sub-Saharan Africa (1 = most upstream). "
            f"{EORA_WARNING}"
        ),
        "takeaway": (
            f"On the OECD tables Senegal's forwardness is negative in {sen_t_neg} of {len(sen_t)} years ({r2(fw_t1)} in {wy1}), so it leans downstream, processing imported inputs. "
            f"On the Eora tables it is positive in {sen_e_pos} of {len(sen_e)} years ({r2(fw_e1)} in {wey1}), which would say upstream. In the overlap year {overlap} the two readings are {r2(fw_t_ov)} and {r2(fw_e_ov)}. "
            f"We follow the OECD reading, our main source: downstream-leaning, ranked {rank_text(fw_rank)} on forwardness in {wy1} (1 = most upstream). {names['CIV']} is at {r2(civ_t1)} on the OECD tables."
        ),
        "rubric_rows": ["5.3", "G2"],
        "script": SCRIPT,
    })

    # ------------------------------------- chart 2: the sources disagree table
    cc = load_crosscheck()

    def cover(src: str, code: str, year: int) -> float | None:
        r = cc[(cc["source"] == src) & (cc["iso3"] == code) & (cc["year"] == year)]
        return None if r.empty or pd.isna(r.iloc[0]["ratio_to_wdi_pct"]) else float(r.iloc[0]["ratio_to_wdi_pct"])

    def wdi(code: str, year: int) -> float | None:
        r = cc[(cc["iso3"] == code) & (cc["year"] == year) & cc["wdi_exports"].notna()]
        return None if r.empty else float(r.iloc[0]["wdi_exports"])

    t_ov, e_ov, t_l = cy_row(tiva, FOCUS, overlap), cy_row(eora, FOCUS, overlap), cy_row(tiva, FOCUS, ty1)
    wt_ov, we_ov, wt_l = wb_row(wbt, FOCUS, overlap), wb_row(wbe, FOCUS, overlap), wb_row(wbt, FOCUS, wy1)
    wdi_ov, wdi_l = wdi(FOCUS, overlap), wdi(FOCUS, ty1)
    wb_cov_t_ov = float(wt_ov["gross_exports"]) / wdi_ov * 100.0
    wb_cov_e_ov = float(we_ov["gross_exports"]) / wdi_ov * 100.0
    wb_cov_t_l = float(wt_l["gross_exports"]) / wdi_l * 100.0
    wb_vs_tiva_l = float(wt_l["gross_exports"]) / float(t_l["gross_exports"]) * 100.0
    wb_vs_tiva_ov = float(wt_ov["gross_exports"]) / float(t_ov["gross_exports"]) * 100.0
    part_gap = float(e_ov["participation"]) - float(t_ov["participation"])  # Eora minus TiVA in the overlap year, in points

    cols = ["Source (method)", "Input-output table", "Year", "Backward or pure backward, % of exports", "Forward or pure forward, % of exports",
            "Total participation or GVC-related trade, % of exports", "Forwardness (-1 to 1)", "Verdict", "Source exports as % of WDI exports"]
    rows = [
        ["OECD TiVA 2025 (FVA and DVX shares)", "OECD ICIO", overlap, r1(t_ov["backward_share"]), r1(t_ov["forward_share"]), r1(t_ov["participation"]), "-",
         verdict_fva(t_ov["backward_share"], t_ov["forward_share"]), r1(cover(TIVA, FOCUS, overlap))],
        ["UNCTAD-Eora (FVA and DVX shares)", "Eora26", overlap, r1(e_ov["backward_share"]), r1(e_ov["forward_share"]), r1(e_ov["participation"]), "-",
         verdict_fva(e_ov["backward_share"], e_ov["forward_share"]), r1(cover(EORA, FOCUS, overlap))],
        ["World Bank GVC (Borin-Mancini)", "OECD ICIO", overlap, r1(wt_ov["pure_backward_share"]), r1(wt_ov["pure_forward_share"]), r1(wt_ov["gvc_share"]),
         r2(wt_ov["forwardness"]), verdict_fw(wt_ov["forwardness"]), r1(wb_cov_t_ov)],
        ["World Bank GVC (Borin-Mancini)", "Eora26", overlap, r1(we_ov["pure_backward_share"]), r1(we_ov["pure_forward_share"]), r1(we_ov["gvc_share"]),
         r2(we_ov["forwardness"]), verdict_fw(we_ov["forwardness"]), r1(wb_cov_e_ov)],
        ["OECD TiVA 2025 (FVA and DVX shares)", "OECD ICIO", ty1, r1(t_l["backward_share"]), r1(t_l["forward_share"]), r1(t_l["participation"]), "-",
         verdict_fva(t_l["backward_share"], t_l["forward_share"]), r1(cover(TIVA, FOCUS, ty1))],
        ["World Bank GVC (Borin-Mancini)", "OECD ICIO", wy1, r1(wt_l["pure_backward_share"]), r1(wt_l["pure_forward_share"]), r1(wt_l["gvc_share"]),
         r2(wt_l["forwardness"]), verdict_fw(wt_l["forwardness"]), r1(wb_cov_t_l)],
    ]
    write_chart({
        "id": "s5-sources-disagree",
        "section": "5",
        "title": f"The sources disagree on Senegal's position: four readings in {overlap} and the latest OECD-based readings",
        "type": "table",
        "units": "percent of gross exports, index from -1 to 1",
        "data": {"columns": cols, "rows": rows},
        "sources": [src_tiva_shares(), src_eora_main(), src_wb_gvc(), src_wdi_exports()],
        "note": (
            f"{overlap} is the last year covered by all four readings (Eora's table estimates stop there). Backward/forward (TiVA, Eora) and pure backward/pure forward (World Bank) are different formulas, "
            f"so compare rows within one method. {FAMILY_WARNING} {DEF_FORWARDNESS} 'Source exports as % of WDI' = the source's gross exports over WDI exports of goods and services: "
            f"a low value means the source misses much of the country's trade. The World Bank's OECD-table export total for Senegal is {r1(wb_vs_tiva_l)}% of TiVA's own in {wy1} ({r1(wb_vs_tiva_ov)}% in {overlap}), a second small gap to keep in mind. "
            "The OECD-based readings are the main ones on this site, and Senegal is never called upstream from Eora alone."
        ),
        "takeaway": (
            f"Total participation differs by {r1(abs(part_gap))} points across sources ({r1(t_ov['participation'])}% in TiVA, {r1(e_ov['participation'])}% in Eora, {overlap}), but the split flips: "
            f"the OECD-based readings put backward above forward ({r1(t_ov['backward_share'])}% vs {r1(t_ov['forward_share'])}%, forwardness {r2(wt_ov['forwardness'])}), so Senegal leans downstream, "
            f"while the Eora-based readings put forward above backward ({r1(e_ov['backward_share'])}% vs {r1(e_ov['forward_share'])}%, forwardness {r2(we_ov['forwardness'])}), which would say upstream. "
            f"Eora covers only {r1(cover(EORA, FOCUS, overlap))}% of Senegal's WDI exports against {r1(cover(TIVA, FOCUS, overlap))}% for TiVA, so we trust the OECD reading."
        ),
        "rubric_rows": ["5.3", "G6"],
        "script": SCRIPT,
    })

    # ------------------------------------- chart 3: Eora participation, four peers
    def e_series(code: str, col: str) -> dict:
        d = eora[eora["iso3"] == code].sort_values("year")
        return series(names[code], code, [int(v) for v in d["year"]], [r1(v) for v in d[col]])

    e_last = eora[eora["year"] == ey1].set_index("iso3")
    e_first = eora[eora["year"] == ey0].set_index("iso3")
    e_order = e_last.loc[four].sort_values("participation", ascending=False).index.tolist()
    all_fwd_above = bool((e_last.loc[four, "forward_share"] > e_last.loc[four, "backward_share"]).all())
    eora_all = eora_country_year(real_only=False)
    e_nowcast_year = int(eora_all["year"].max())
    e_nc = cy_row(eora_all, FOCUS, e_nowcast_year)
    e_ranks = {c: global_and_ssa_rank(e_last["participation"], c, ssa) for c in four}
    e_ranks_b = {c: global_and_ssa_rank(e_last["backward_share"], c, ssa) for c in four}
    e_ranks_f = {c: global_and_ssa_rank(e_last["forward_share"], c, ssa) for c in four}
    e_n = e_ranks[FOCUS]["global_n"]
    e_n_ssa = e_ranks[FOCUS]["regional_n"]
    gha, mli = e_last.loc["GHA"], e_last.loc["MLI"]

    # Is gold the export Eora misses? (T1.3's open question) BACI HS 71 vs Eora's export total, computed here
    # so the Eora takeaways below can cite it. BACI is used for product mix only (G1.5).
    baci = load_baci_hs2()
    bb = baci[(baci["year"] == overlap) & (~baci["is_world_total"]) & baci["exporter_iso3"].isin(four)]
    goods = bb.groupby("exporter_iso3")["export_value_kusd"].sum() / 1000.0
    gold = bb[bb["hs2"] == "71"].groupby("exporter_iso3")["export_value_kusd"].sum() / 1000.0
    by_chapter = bb.groupby(["exporter_iso3", "hs2"])["export_value_kusd"].sum()
    gap_rows, gap_res = [], {}
    for c in four:
        e_x = float(cy_row(eora, c, overlap)["gross_exports"])
        w_x = wdi(c, overlap)
        g_tot = float(goods.get(c, 0.0))
        g_gold = float(gold.get(c, 0.0))
        gold_share = g_gold / g_tot * 100.0 if g_tot else None
        below_gold = bool(e_x < g_gold)
        top_chapter = str(by_chapter.loc[c].idxmax()) if c in by_chapter.index.get_level_values(0) else None
        gap_rows.append([names[c], c, overlap, r0_(e_x), r0_(w_x), r1(e_x / w_x * 100.0), r0_(g_tot), r0_(g_gold), r1(gold_share), "yes" if below_gold else "no"])
        gap_res[c] = {"eora_exports": r1(e_x), "wdi_exports": r1(w_x), "eora_pct_wdi": r1(e_x / w_x * 100.0), "baci_goods": r1(g_tot), "baci_hs71": r1(g_gold),
                      "hs71_share_of_goods": r1(gold_share), "eora_below_gold_alone": below_gold,
                      "top_hs2_chapter": top_chapter, "hs71_is_top_chapter": top_chapter == "71"}
    gha_r, mli_r = gap_res["GHA"], gap_res["MLI"]
    gold_txt = (f"HS 71 gold was {r1(gha_r['hs71_share_of_goods'])}% of Ghana's and {r1(mli_r['hs71_share_of_goods'])}% of Mali's goods exports in {overlap} in BACI, "
                f"see s5-eora-gap-check")

    def gold_weight(name: str, r: dict) -> str:
        """How big gold is in a country's exports, from the BACI shares. 'Most' only above half, never assumed."""
        if r["hs71_share_of_goods"] is not None and r["hs71_share_of_goods"] > 50.0:
            return f"most of {name}'s goods exports"
        if r["hs71_is_top_chapter"]:
            return f"{name}'s largest export chapter"
        return f"a large part of {name}'s exports"

    write_chart({
        "id": "s5-eora-peers",
        "section": "5",
        "title": f"GVC participation of Senegal and its peers, {ey0}-{ey1} (UNCTAD-Eora, the only source with Ghana and Mali)",
        "type": "line",
        "x_label": "Year",
        "y_label": "GVC participation (backward + forward), % of gross exports",
        "units": "percent of gross exports",
        "peer_switcher": True,
        "data": {"series": [e_series(c, "participation") for c in four]},
        "sources": [src_eora_main(), src_eora_page(), src_wdi_exports()],
        "note": (
            f"{EORA_WARNING} Participation = (FVA + DVX) / gross exports, where Eora's gross exports equal DVA + FVA by definition. "
            f"Rank on participation in {ey1} among the {e_n} Eora economies with data (1 = highest): Senegal {e_ranks[FOCUS]['global']}, {names['CIV']} {e_ranks['CIV']['global']}, "
            f"Ghana {e_ranks['GHA']['global']}, Mali {e_ranks['MLI']['global']}. Among {e_n_ssa} Sub-Saharan economies: Senegal {e_ranks[FOCUS]['regional']}, {names['CIV']} {e_ranks['CIV']['regional']}, "
            f"Ghana {e_ranks['GHA']['regional']}, Mali {e_ranks['MLI']['regional']}. Eora's own exclusion list drops Benin, Burkina Faso and Guinea for data quality, so they could not be added as peers here."
        ),
        "takeaway": (
            f"In Eora's data {names[e_order[0]]} shows the highest participation of the four in {ey1} ({r1(e_last.loc[e_order[0], 'participation'])}%), then "
            f"{names[e_order[1]]} {r1(e_last.loc[e_order[1], 'participation'])}%, {names[e_order[2]]} {r1(e_last.loc[e_order[2], 'participation'])}% and {names[e_order[3]]} {r1(e_last.loc[e_order[3], 'participation'])}%. "
            f"Ghana's is mostly forward ({r1(gha['forward_share'])}%), consistent with raw gold feeding other countries' exports ({gold_txt}). "
            f"Senegal ranks {rank_text(e_ranks[FOCUS])} in Eora (1 = highest). These numbers rest on export totals that cover only part of each country's trade (s5-export-coverage), so read them as rough."
        ),
        "rubric_rows": ["5.2", "G2"],
        "script": SCRIPT,
    })

    x_labels = [m[1] for m in MEASURES]
    write_chart({
        "id": "s5-eora-peers-split",
        "section": "5",
        "title": f"Backward vs forward participation, Senegal and peers, {ey1} (UNCTAD-Eora)",
        "type": "bar",
        "x_label": "Measure",
        "y_label": "Percent of gross exports",
        "units": "percent of gross exports",
        "peer_switcher": True,
        "data": {"series": [series(names[c], c, x_labels, [r1(e_last.loc[c, col]) for col, _ in MEASURES]) for c in four]},
        "sources": [src_eora_main(), src_eora_page()],
        "note": (
            f"{EORA_WARNING} {'Eora shows every one of the four with forward above backward, including Senegal' if all_fwd_above else 'Eora shows Senegal with forward above backward'}, "
            f"while OECD TiVA shows Senegal with backward above forward (s5-sources-disagree). We never call Senegal upstream from Eora alone. Ranks on backward in {ey1} among {e_n} Eora economies (1 = highest): "
            f"Senegal {e_ranks_b[FOCUS]['global']}, Ghana {e_ranks_b['GHA']['global']}, Mali {e_ranks_b['MLI']['global']}. On forward: Senegal {e_ranks_f[FOCUS]['global']}, "
            f"Ghana {e_ranks_f['GHA']['global']}, Mali {e_ranks_f['MLI']['global']}."
        ),
        "takeaway": (
            f"Ghana and Mali, which TiVA does not cover, look upstream in Eora: Ghana {r1(gha['forward_share'])}% forward vs {r1(gha['backward_share'])}% backward, "
            f"Mali {r1(mli['forward_share'])}% vs {r1(mli['backward_share'])}%. Raw gold is {gold_weight('Ghana', gha_r)} and {gold_weight('Mali', mli_r)} ({gold_txt}), "
            f"which fits a forward position: other countries refine and re-export it. Both show little foreign content in their own exports "
            f"(backward rank {e_ranks_b['GHA']['global']} and {e_ranks_b['MLI']['global']} of {e_n}, 1 = highest). "
            f"Eora also puts Senegal at {r1(e_last.loc[FOCUS, 'forward_share'])}% forward vs {r1(e_last.loc[FOCUS, 'backward_share'])}% backward, "
            f"the reading TiVA contradicts."
        ),
        "rubric_rows": ["5.2"],
        "script": SCRIPT,
    })

    # ------------------------------------- chart 5: export coverage vs WDI
    def cov_series(src: str, code: str, label: str, max_year: int | None) -> dict:
        d = cc[(cc["source"] == src) & (cc["iso3"] == code) & cc["ratio_to_wdi_pct"].notna()].sort_values("year")
        if max_year is not None:
            d = d[d["year"] <= max_year]
        return series(f"{names[code]}: {label}", code, [int(v) for v in d["year"]], [r1(v) for v in d["ratio_to_wdi_pct"]])

    cov_rows = [cov_series(TIVA, c, "TiVA", None) for c in MAIN_PAIR] + [cov_series(EORA, c, "Eora", ey1) for c in four]
    cov_stats = {}
    for src, label in [(TIVA, "tiva"), (EORA, "eora")]:
        for c in four:
            d = cc[(cc["source"] == src) & (cc["iso3"] == c) & cc["ratio_to_wdi_pct"].notna()]
            if label == "eora":
                d = d[d["year"] <= ey1]
            if d.empty:
                continue
            cov_stats[f"{c}_{label}"] = {"min": r1(d["ratio_to_wdi_pct"].min()), "max": r1(d["ratio_to_wdi_pct"].max()),
                                         "mean": r1(d["ratio_to_wdi_pct"].mean()), "last_year": int(d["year"].max()), "last": r1(d.sort_values("year").iloc[-1]["ratio_to_wdi_pct"])}
    st, se = cov_stats["SEN_tiva"], cov_stats["SEN_eora"]
    sg, sm = cov_stats["GHA_eora"], cov_stats["MLI_eora"]
    write_chart({
        "id": "s5-export-coverage",
        "section": "5",
        "title": "Data quality check: each GVC source's gross exports as a share of WDI exports of goods and services",
        "type": "line",
        "x_label": "Year",
        "y_label": "Source gross exports / WDI exports of goods and services, %",
        "units": "percent of WDI exports",
        "peer_switcher": True,
        "data": {"series": cov_rows},
        "sources": [src_tiva_levels(), src_eora_main(), src_wdi_exports()],
        "note": (
            "A GVC share is only as good as the export total under it. This chart divides each source's gross exports by WDI exports of goods and services (NE.EXP.GNFS.CD) for the same year. "
            f"TiVA covers {st['min']}-{st['max']}% of Senegal's WDI exports over {ty0}-{ty1}. Eora covers {se['min']}-{se['max']}% for Senegal, {sg['min']}-{sg['max']}% for Ghana and "
            f"{sm['min']}-{sm['max']}% for Mali over {ey0}-{ey1}. Eora's 2016-2018 values (provisional and nowcast) are not shown. Neither source will match WDI exactly, since input-output tables "
            "are balanced to national accounts and re-exports are treated differently, but a ratio far below 100% means the source misses much of the country's trade."
        ),
        "takeaway": (
            f"TiVA's export base for Senegal is {st['last']}% of WDI exports in {st['last_year']} (average {st['mean']}%), while Eora's is only {se['last']}% in {se['last_year']} (average {se['mean']}%). "
            f"For Ghana Eora covers {sg['mean']}% on average and for Mali {sm['mean']}%, so the Ghana and Mali GVC shares rest on a small slice of their real exports. This is why TiVA is our main source."
        ),
        "rubric_rows": ["5.2", "G6"],
        "script": SCRIPT,
    })

    # ------------------------------------- chart 6: is gold the missing export? (table, computed above)
    below = [names[c] for c in ["GHA", "MLI"] if gap_res[c]["eora_below_gold_alone"]]
    if len(below) == 2:
        gap_lead = "Yes for both Ghana and Mali"
    elif len(below) == 1:
        gap_lead = f"Yes for {below[0]} only"
    else:
        gap_lead = "Not on its own"
    write_chart({
        "id": "s5-eora-gap-check",
        "section": "5",
        "title": f"Is gold the export Eora misses? Eora export totals vs WDI and BACI gold exports, {overlap}",
        "type": "table",
        "units": "USD million (current) and percent",
        "data": {"columns": ["Economy", "ISO3", "Year", "Eora gross exports, USD million", "WDI exports of goods and services, USD million", "Eora as % of WDI",
                             "BACI goods exports, USD million", "BACI HS 71 (gold, precious stones), USD million", "HS 71 as % of BACI goods exports", "Eora total below gold exports alone?"],
                 "rows": gap_rows},
        "sources": [src_eora_main(), src_wdi_exports(), src_baci()],
        "note": (
            "Our review of the value chain data asked whether gold explains Eora's low export totals for Ghana and Mali. BACI records exports by product, so HS 71 (gold, precious stones and metals) can be compared with Eora's total. "
            f"BACI is used here for product mix only (trade totals on this site come from WDI), and its totals are partner-reported, so they also differ from WDI. {EORA_WARNING}"
        ),
        "takeaway": (
            f"{gap_lead}: in {overlap} Mali's Eora export total (USD {r0_(mli_r['eora_exports']):,.0f} million) is "
            f"{'below' if mli_r['eora_below_gold_alone'] else 'above'} its BACI gold exports alone (USD {r0_(mli_r['baci_hs71']):,.0f} million, {r1(mli_r['hs71_share_of_goods'])}% of goods exports), "
            f"and Ghana's (USD {r0_(gha_r['eora_exports']):,.0f} million) is {'below' if gha_r['eora_below_gold_alone'] else 'above'} its gold exports (USD {r0_(gha_r['baci_hs71']):,.0f} million, {r1(gha_r['hs71_share_of_goods'])}%). "
            f"Eora's input-output tables miss much of the gold trade, so Ghana's and Mali's GVC shares describe only part of their exports."
        ),
        "rubric_rows": ["5.2", "G6"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------- results
    save_results("sources", {
        "years": {"tiva": [ty0, ty1], "eora_real": [ey0, ey1], "wb_tiva": [int(wbt["year"].min()), wy1], "wb_eora": [int(wbe["year"].min()), wey1], "overlap": overlap},
        "forwardness": {
            "sen_oecd_last": r2(fw_t1), "sen_eora_last": r2(fw_e1), "sen_oecd_overlap": r2(fw_t_ov), "sen_eora_overlap": r2(fw_e_ov),
            "sen_oecd_negative_years": sen_t_neg, "sen_oecd_n_years": int(len(sen_t)), "sen_eora_positive_years": sen_e_pos, "sen_eora_n_years": int(len(sen_e)),
            "civ_oecd_last": r2(civ_t1), "sen_rank_oecd_last": fw_rank, "civ_rank_oecd_last": fw_rank_civ,
            "sen_oecd_min": r2(sen_t["forwardness"].min()), "sen_oecd_max": r2(sen_t["forwardness"].max()),
            "sen_eora_min": r2(sen_e["forwardness"].min()), "sen_eora_max": r2(sen_e["forwardness"].max()),
        },
        "disagree": {
            "tiva_overlap": {"backward": r1(t_ov["backward_share"]), "forward": r1(t_ov["forward_share"]), "participation": r1(t_ov["participation"]), "cover": r1(cover(TIVA, FOCUS, overlap))},
            "eora_overlap": {"backward": r1(e_ov["backward_share"]), "forward": r1(e_ov["forward_share"]), "participation": r1(e_ov["participation"]), "cover": r1(cover(EORA, FOCUS, overlap))},
            "wb_oecd_overlap": {"pure_backward": r1(wt_ov["pure_backward_share"]), "pure_forward": r1(wt_ov["pure_forward_share"]), "gvc_share": r1(wt_ov["gvc_share"]), "forwardness": r2(wt_ov["forwardness"]), "cover": r1(wb_cov_t_ov)},
            "wb_eora_overlap": {"pure_backward": r1(we_ov["pure_backward_share"]), "pure_forward": r1(we_ov["pure_forward_share"]), "gvc_share": r1(we_ov["gvc_share"]), "forwardness": r2(we_ov["forwardness"]), "cover": r1(wb_cov_e_ov)},
            "wb_oecd_last": {"year": wy1, "pure_backward": r1(wt_l["pure_backward_share"]), "pure_forward": r1(wt_l["pure_forward_share"]), "gvc_share": r1(wt_l["gvc_share"]), "two_sided": r1(wt_l["two_sided_share"]), "forwardness": r2(wt_l["forwardness"]), "cover": r1(wb_cov_t_l)},
            "wb_vs_tiva_exports_pct_last": r1(wb_vs_tiva_l), "wb_vs_tiva_exports_pct_overlap": r1(wb_vs_tiva_ov),
            "participation_gap_points": r1(abs(part_gap)), "participation_gap_eora_minus_tiva": r1(part_gap),
        },
        "eora": {
            "year": ey1, "first_year": ey0, "n_econ": e_n, "n_ssa": e_n_ssa,
            "last": {c: {"backward": r1(e_last.loc[c, "backward_share"]), "forward": r1(e_last.loc[c, "forward_share"]), "participation": r1(e_last.loc[c, "participation"])} for c in four},
            "first": {c: {"backward": r1(e_first.loc[c, "backward_share"]), "forward": r1(e_first.loc[c, "forward_share"]), "participation": r1(e_first.loc[c, "participation"])} for c in four},
            "ranks_participation": e_ranks, "ranks_backward": e_ranks_b, "ranks_forward": e_ranks_f,
            "order_by_participation": e_order, "all_four_forward_above_backward": all_fwd_above,
            "sen_nowcast": {"year": e_nowcast_year, "status": str(e_nc["data_status"]), "backward": r1(e_nc["backward_share"]),
                            "forward": r1(e_nc["forward_share"]), "participation": r1(e_nc["participation"])},
        },
        "coverage": cov_stats,
        "gold_check": {"year": overlap, **gap_res},
        "names": {c: names[c] for c in four},
    })


def r0_(x) -> float:
    v = float(round(float(x), 0))
    return 0.0 if v == 0 else v


if __name__ == "__main__":
    main()
