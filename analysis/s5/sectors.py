"""Section 5, part 2: sector charts for Senegal.

TiVA 2025 by exporting industry (export share and foreign content), the World Bank GVC database
by exporting sector (GVC-related trade and forwardness, OECD tables), and TiVA's forward measure
split by the foreign exporting industry. Charts: s5-sectors-table, s5-sectors-foreign-content,
s5-forwardness-sectors, s5-wb-sectors-table, s5-forward-foreign-industries.
Numbers for the text: analysis/s5/results/sectors.json.

Run: .venv/bin/python analysis/s5/sectors.py
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402

from common import (  # noqa: E402
    DEF_FORWARDNESS, FAMILY_WARNING, FOCUS, WB_TIVA, clean_name, cmp_word, global_and_ssa_rank, lc, load_baci_hs2,
    load_forward_by_foreign_industry, load_regions, load_wb_country_year, load_wb_sector, r1, r2, save_results,
    series, src_baci, src_tiva_levels_industry, src_tiva_shares_industry, src_wb_guide, src_wb_gvc, ssa_codes,
    tiva_sector_base, tiva_sector_total, write_chart,
)

SCRIPT = "analysis/s5/sectors.py"
TOP_N = 10
MIN_SHARE = 1.0  # percent of exports: sectors below this are too small to call integrated or upstream
MIDDLE = "in the middle"


def lean(f: float) -> str:
    """Which way a sector leans, read at the two decimals the charts show: above 0 upstream, below 0 downstream,
    and an index that rounds to 0.00 sits in the middle. Labels and counts use this one rule, so no sector is
    called downstream on a third decimal the reader never sees."""
    v = r2(f)
    return "upstream" if v > 0 else ("downstream" if v < 0 else MIDDLE)

# Short labels for TiVA industry codes (names only, shortened from the official ISIC wording).
SHORT_TIVA = {
    "A01": "Crop and animal production",
    "A03": "Fishing and aquaculture",
    "B07": "Mining of metal ores",
    "B08": "Other mining and quarrying",
    "C10T12": "Food, beverages and tobacco",
    "C13T15": "Textiles, apparel and leather",
    "C19": "Coke and refined petroleum",
    "C20": "Chemicals",
    "C23": "Other non-metallic mineral products",
    "C241_2431": "Basic iron and steel",
    "C242_2432": "Precious and non-ferrous metals",
    "C31T33": "Furniture and other manufacturing",
    "D": "Electricity and gas supply",
    "G": "Wholesale and retail trade",
    "H49": "Land transport",
    "H52": "Warehousing and transport support",
    "I": "Accommodation and food services",
    "J61": "Telecommunications",
    "K": "Financial and insurance activities",
    "M": "Professional, scientific and technical services",
    "N": "Administrative and support services",
}


def short_tiva(code: str, name: str) -> str:
    return SHORT_TIVA.get(code, clean_name(name))


def short_wb(name: str) -> str:
    """'13-Manufacture of coke and refined petroleum products' -> 'Manufacture of coke and refined petroleum products'."""
    return clean_name(re.sub(r"^\d+-", "", str(name)))


def main() -> None:
    reg = load_regions()
    ssa = ssa_codes(reg)

    # ------------------------------------------------ TiVA industries, Senegal
    base = tiva_sector_base(FOCUS)
    total = tiva_sector_total(FOCUS)
    y0, y1 = int(base["year"].min()), int(base["year"].max())
    b1 = base[base["year"] == y1].copy()
    b0 = base[base["year"] == y0].set_index("sector_code")
    t1 = total[total["year"] == y1].iloc[0]
    print(f"TiVA base industries in {y1}: {len(b1)}, shares sum to {b1['sector_share_of_exports'].sum():.3f}%")
    print(f"TiVA base exports sum {b1['gross_exports'].sum():.2f} vs total {t1['gross_exports']:.2f} USD million")

    b1 = b1.sort_values("sector_share_of_exports", ascending=False)
    top = b1.head(TOP_N).copy()
    top["label"] = [short_tiva(c, n) for c, n in zip(top["sector_code"], top["sector_name"])]
    top["share_first"] = [float(b0.loc[c, "sector_share_of_exports"]) if c in b0.index else None for c in top["sector_code"]]
    top_cov = float(top["sector_share_of_exports"].sum())
    fva_total = float(t1["backward_share"])

    # BACI cross-check of the "basic iron and steel" surprise (T1.3): HS 72-73 share of Senegal's goods exports
    baci = load_baci_hs2()
    bs = baci[(baci["exporter_iso3"] == FOCUS) & (baci["year"] == y1) & (~baci["is_world_total"])]
    baci_goods = float(bs["export_value_kusd"].sum()) / 1000.0
    baci_steel = float(bs[bs["hs2"].isin(["72", "73"])]["export_value_kusd"].sum()) / 1000.0
    steel_share_baci = baci_steel / baci_goods * 100.0
    steel_row = b1[b1["sector_code"] == "C241_2431"].iloc[0]
    steel_share_tiva_goods = float(steel_row["gross_exports"]) / float(b1[b1["sector_code"].str.match(r"^[ABC]")]["gross_exports"].sum()) * 100.0
    print(f"BACI {y1}: iron and steel (HS 72-73) {baci_steel:.1f} of {baci_goods:.1f} USD million goods exports = {steel_share_baci:.2f}%")
    print(f"TiVA {y1}: basic iron and steel {steel_row['gross_exports']:.1f} USD million = {steel_row['sector_share_of_exports']:.2f}% of all exports, {steel_share_tiva_goods:.2f}% of goods industries")
    # Verdict written from the numbers, not assumed: compare TiVA's USD value with BACI's.
    steel_ratio = float(steel_row["gross_exports"]) / baci_steel
    if abs(steel_ratio - 1.0) <= 0.25:
        steel_verdict = (f"so the industry is real and the two sources agree in size (TiVA USD {baci_fmt(steel_row['gross_exports'])} million vs "
                         f"BACI USD {baci_fmt(baci_steel)} million)")
    elif steel_ratio > 1.0:
        steel_verdict = f"so the industry is real but TiVA's estimate (USD {baci_fmt(steel_row['gross_exports'])} million) runs above BACI's (USD {baci_fmt(baci_steel)} million)"
    else:
        steel_verdict = f"so the industry is real and TiVA's estimate (USD {baci_fmt(steel_row['gross_exports'])} million) runs below BACI's (USD {baci_fmt(baci_steel)} million)"

    big = b1[b1["sector_share_of_exports"] >= MIN_SHARE]
    hi = big.sort_values("backward_share", ascending=False).iloc[0]
    lo = big.sort_values("backward_share", ascending=True).iloc[0]

    cols = ["Industry (TiVA code)", f"Share of Senegal's exports {y1}, %", f"Share in {y0}, %",
            f"Foreign content of the industry's exports {y1}, %", f"Exports {y1}, USD million", f"Domestic value added {y1}, USD million"]
    rows = [[f"{r['label']} ({r['sector_code']})", r1(r["sector_share_of_exports"]), r1(r["share_first"]), r1(r["backward_share"]),
             r0_(r["gross_exports"]), r0_(r["dva"])] for _, r in top.iterrows()]
    rows.append(["All industries (_T)", r1(t1["sector_share_of_exports"]), r1(total[total["year"] == y0].iloc[0]["sector_share_of_exports"]),
                 r1(t1["backward_share"]), r0_(t1["gross_exports"]), r0_(t1["dva"])])
    t0, t1r, t2 = top.iloc[0], top.iloc[1], top.iloc[2]
    tbl_take = (
        f"Senegal's three largest export industries in {y1} are {lc(t0['label'])} ({r1(t0['sector_share_of_exports'])}% of exports, {r1(t0['backward_share'])}% foreign content), "
        f"{lc(t1r['label'])} ({r1(t1r['sector_share_of_exports'])}%, {r1(t1r['backward_share'])}% foreign) and {lc(t2['label'])} ({r1(t2['sector_share_of_exports'])}%, {r1(t2['backward_share'])}% foreign). "
        f"Among industries with at least {r0_(MIN_SHARE)}% of exports, foreign content is highest in {lc(short_tiva(hi['sector_code'], hi['sector_name']))} ({r1(hi['backward_share'])}%) "
        f"and lowest in {lc(short_tiva(lo['sector_code'], lo['sector_name']))} ({r1(lo['backward_share'])}%), against {r1(fva_total)}% for the whole economy."
    )
    tiva_ind_srcs = [src_tiva_levels_industry(), src_tiva_shares_industry()]
    write_chart({
        "id": "s5-sectors-table",
        "section": "5",
        "title": f"Senegal's top {TOP_N} export industries and their foreign content, {y1} (OECD TiVA)",
        "type": "table",
        "units": "percent of gross exports and USD million (current)",
        "data": {"columns": cols, "rows": rows},
        "sources": tiva_ind_srcs + [src_baci()],
        "note": (
            f"TiVA's 50 base industries, exporting industry of Senegal, partner World. Share of exports = the industry's gross exports over Senegal's total gross exports. "
            f"Foreign content = the industry's foreign value added over its own gross exports (EXGR_FVA share). The top {TOP_N} industries cover {r1(top_cov)}% of exports. "
            f"Cross-check of one surprise we found when reviewing the TiVA data: TiVA puts basic iron and steel at {r1(steel_row['sector_share_of_exports'])}% of Senegal's exports, while CEPII BACI shows HS 72-73 iron and steel "
            f"at {r1(steel_share_baci)}% of goods exports in {y1}, {steel_verdict}. {FAMILY_WARNING}"
        ),
        "takeaway": tbl_take,
        "rubric_rows": ["5.4", "5.1"],
        "script": SCRIPT,
    })

    write_chart({
        "id": "s5-sectors-foreign-content",
        "section": "5",
        "title": f"Export share and foreign content of Senegal's top {TOP_N} export industries, {y1} (OECD TiVA)",
        "type": "bar",
        "x_label": "Exporting industry (TiVA)",
        "y_label": "Percent",
        "units": "percent (of Senegal's exports, and of the industry's own exports)",
        "data": {"series": [
            series("Share of Senegal's gross exports, %", FOCUS, top["label"].tolist(), [r1(v) for v in top["sector_share_of_exports"]]),
            series("Foreign value added, % of the industry's exports", FOCUS, top["label"].tolist(), [r1(v) for v in top["backward_share"]]),
        ]},
        "sources": tiva_ind_srcs,
        "note": (
            f"Industries ordered by their share of Senegal's gross exports in {y1}. The two bars have different denominators: the first is the industry's share of all Senegalese exports, "
            f"the second is the foreign share inside that industry's own exports. Economy-wide foreign content is {r1(fva_total)}%. "
            "A refinery that imports crude and exports fuel shows high foreign content, a mine that digs and ships ore shows low foreign content."
        ),
        "takeaway": (
            f"Foreign content varies widely across Senegal's big export industries: {r1(hi['backward_share'])}% in {lc(short_tiva(hi['sector_code'], hi['sector_name']))} "
            f"but {r1(lo['backward_share'])}% in {lc(short_tiva(lo['sector_code'], lo['sector_name']))}. The largest industry, {lc(t0['label'])}, has {r1(t0['backward_share'])}% foreign content, "
            f"{cmp_word(abs(float(t0['backward_share']) - fva_total), 5.0).replace('below', 'close to').replace('above', 'well away from').replace('equal to', 'close to')} the economy-wide {r1(fva_total)}%."
        ),
        "rubric_rows": ["5.4", "5.1"],
        "script": SCRIPT,
    })

    # ------------------------------------------- World Bank sectors (OECD tables)
    wbs = load_wb_sector()
    w = wbs[(wbs["iso3"] == FOCUS) & (wbs["wb_source_table"] == WB_TIVA)]
    wy1 = int(w["year"].max())
    w1 = w[w["year"] == wy1].copy()
    w1["label"] = [short_wb(n) for n in w1["sect_name"]]
    wbc = load_wb_country_year()
    wc1 = wbc[(wbc["iso3"] == FOCUS) & (wbc["wb_source_table"] == WB_TIVA) & (wbc["year"] == wy1)].iloc[0]
    print(f"WB sectors {wy1}: {len(w1)}, export shares sum {w1['sector_share_of_exports'].sum():.2f}%, gvc sum {w1['gvc'].sum():.1f} vs country {wc1['gvc']:.1f}")

    wbig = w1[w1["sector_share_of_exports"] >= MIN_SHARE].copy()
    n_big = len(wbig)
    wbig_fw = wbig.sort_values("forwardness", ascending=False)
    wbig_lean = wbig["forwardness"].map(lambda v: lean(float(v)))
    n_up = int((wbig_lean == "upstream").sum())
    n_down = int((wbig_lean == "downstream").sum())
    n_mid = int((wbig_lean == MIDDLE).sum())
    top_up, top_down = wbig_fw.iloc[0], wbig_fw.iloc[-1]

    def find(sub: str) -> pd.Series | None:
        m = wbig[wbig["sect_name"].str.contains(sub, case=False, regex=False)]
        return m.iloc[0] if len(m) else None

    ores, refin, food, chem = find("metal ores"), find("refined petroleum"), find("food products"), find("chemicals")
    pattern_holds = (ores is not None and refin is not None and food is not None
                     and ores["forwardness"] > 0 and refin["forwardness"] < 0 and food["forwardness"] < 0)
    pattern_txt = ""
    if pattern_holds:
        pattern_txt = (
            f" Mining of metal ores sits upstream ({r2(ores['forwardness'])}): its ore is processed and re-exported by others. "
            f"Refined petroleum ({r2(refin['forwardness'])}) and food processing ({r2(food['forwardness'])}) sit downstream, because they process imported crude and farm inputs."
        )
    if chem is not None:
        chem_where = {"upstream": "lean upstream", "downstream": "lean downstream", MIDDLE: "sit in the middle"}[lean(float(chem["forwardness"]))]
        pattern_txt += f" Chemicals {chem_where} at {r2(chem['forwardness'])}."
    mid_count_txt = f", and {n_mid} {'sits' if n_mid == 1 else 'sit'} in the middle (0.0 when rounded)" if n_mid else ""

    write_chart({
        "id": "s5-forwardness-sectors",
        "section": "5",
        "title": f"Upstream or downstream by sector: World Bank forwardness index, Senegal, {wy1} (OECD tables)",
        "type": "bar",
        "x_label": f"Exporting sector (sectors with at least {r0_(MIN_SHARE)}% of Senegal's exports)",
        "y_label": "Forwardness index, -1 (downstream) to 1 (upstream)",
        "units": "index from -1 to 1",
        "data": {"series": [
            series("Forwardness", FOCUS, wbig_fw["label"].tolist(), [r2(v) for v in wbig_fw["forwardness"]]),
        ]},
        "sources": [src_wb_gvc(), src_wb_guide()],
        "note": (
            f"{DEF_FORWARDNESS} Computed by the World Bank from the OECD inter-country input-output tables (the same tables behind TiVA), traced in Senegal's exporting sector. "
            f"Only the {n_big} sectors with at least {r0_(MIN_SHARE)}% of Senegal's exports are shown, ordered from most upstream to most downstream. "
            "A sector leans upstream when its index is above 0 and downstream when it is below 0, read at two decimals. An index that rounds to 0.00 sits in the middle. "
            f"Country-wide forwardness is {r2(wc1['forwardness'])} in {wy1}. {FAMILY_WARNING}"
        ),
        "takeaway": (
            f"Of Senegal's {n_big} export sectors with at least {r0_(MIN_SHARE)}% of exports in {wy1}, {n_up} lean upstream (forwardness above 0), led by {lc(top_up['label'])} ({r2(top_up['forwardness'])}), "
            f"{'' if n_mid else 'and '}{n_down} lean downstream, led by {lc(top_down['label'])} ({r2(top_down['forwardness'])}){mid_count_txt}.{pattern_txt}"
        ),
        "rubric_rows": ["5.3", "5.4"],
        "script": SCRIPT,
    })

    # Most GVC-integrated sectors: by GVC-related trade in USD and as a share of the sector's exports
    wbig_val = wbig.sort_values("gvc", ascending=False)
    wbig_sh = wbig.sort_values("gvc_share", ascending=False)
    wcols = [f"Sector (World Bank, OECD tables, {wy1})", "Share of Senegal's exports, %", "GVC-related trade, USD million",
             "GVC-related trade, % of sector exports", "Pure backward, %", "Pure forward, %", "Two-sided, %", "Forwardness (-1 to 1)", "Leans"]

    wrows = [[r["label"], r1(r["sector_share_of_exports"]), r0_(r["gvc"]), r1(r["gvc_share"]), r1(r["pure_backward_share"]),
              r1(r["pure_forward_share"]), r1(r["two_sided_share"]), r2(r["forwardness"]), lean(float(r["forwardness"]))]
             for _, r in wbig_val.iterrows()]
    wrows.append(["Whole economy", r0_(100.0), r0_(wc1["gvc"]), r1(wc1["gvc_share"]), r1(wc1["pure_backward_share"]),
                  r1(wc1["pure_forward_share"]), r1(wc1["two_sided_share"]), r2(wc1["forwardness"]), lean(float(wc1["forwardness"]))])
    v0, v1, v2 = wbig_val.iloc[0], wbig_val.iloc[1], wbig_val.iloc[2]
    s0, s1 = wbig_sh.iloc[0], wbig_sh.iloc[1]
    gvc_top3_share = float(wbig_val.head(3)["gvc"].sum()) / float(wc1["gvc"]) * 100.0
    write_chart({
        "id": "s5-wb-sectors-table",
        "section": "5",
        "title": f"Most GVC-integrated sectors of Senegal, {wy1} (World Bank GVC database, OECD tables)",
        "type": "table",
        "units": "USD million (current), percent of sector exports, index from -1 to 1",
        "data": {"columns": wcols, "rows": wrows},
        "sources": [src_wb_gvc(), src_wb_guide()],
        "note": (
            "GVC-related trade = exports that cross at least two borders (Borin and Mancini method, WDR 2020). Pure backward = made with imported inputs and sold to the final buyer. "
            "Pure forward = purely domestic value added that the buyer processes and exports again. Two-sided = made with imported inputs and re-exported by the buyer. "
            f"{DEF_FORWARDNESS} 'Leans' reads the index at two decimals: above 0 upstream, below 0 downstream, and 0.00 in the middle. "
            f"Sectors with at least {r0_(MIN_SHARE)}% of Senegal's exports, ordered by GVC-related trade in USD. "
            f"The World Bank's export total for Senegal on these tables runs below TiVA's own (see s5-sources-disagree). {FAMILY_WARNING}"
        ),
        "takeaway": (
            f"By value, Senegal's most GVC-integrated sectors in {wy1} are {lc(v0['label'])} (USD {r0_(v0['gvc']):,.0f} million of GVC-related trade, {r1(v0['gvc_share'])}% of its exports), "
            f"{lc(v1['label'])} (USD {r0_(v1['gvc']):,.0f} million, {r1(v1['gvc_share'])}%) and {lc(v2['label'])} (USD {r0_(v2['gvc']):,.0f} million, {r1(v2['gvc_share'])}%), together {r1(gvc_top3_share)}% of Senegal's GVC-related trade. "
            f"As a share of the sector's own exports the most integrated are {lc(s0['label'])} ({r1(s0['gvc_share'])}%) and {lc(s1['label'])} ({r1(s1['gvc_share'])}%). "
            f"Economy-wide, {r1(wc1['gvc_share'])}% of exports are GVC-related."
        ),
        "rubric_rows": ["5.4", "5.3"],
        "script": SCRIPT,
    })

    # Country-level forwardness rank among WB TiVA-table economies (latest year)
    wb_last = wbc[(wbc["wb_source_table"] == WB_TIVA) & (wbc["year"] == wy1)]
    wb_last = wb_last[wb_last["iso3"].isin(set(reg["iso3"]))].set_index("iso3")
    fw_rank = global_and_ssa_rank(wb_last["forwardness"], FOCUS, ssa)
    gvc_rank = global_and_ssa_rank(wb_last["gvc_share"], FOCUS, ssa)

    # ---------------------------- TiVA forward measure by foreign exporting industry
    fwd = load_forward_by_foreign_industry()
    f = fwd[(fwd["iso3"] == FOCUS) & (fwd["industry_level"] == "base (TiVA 50 industries)")]
    fy1 = int(f["year"].max())
    f1 = f[f["year"] == fy1].sort_values("dvx_share_of_total_exports", ascending=False)
    f_total = fwd[(fwd["iso3"] == FOCUS) & (fwd["year"] == fy1) & (fwd["industry_level"] == "total")].iloc[0]
    print(f"forward by foreign industry {fy1}: base sum {f1['dvx_share_of_total_exports'].sum():.3f} vs total {f_total['dvx_share_of_total_exports']:.3f}")
    ftop = f1.head(8).copy()
    ftop["label"] = [short_tiva(c, n) for c, n in zip(ftop["foreign_export_industry_code"], ftop["foreign_export_industry_name"])]
    frows = [[r["label"], r2(r["dvx_share_of_total_exports"]), r1(r["dvx"])] for _, r in ftop.iterrows()]
    frows.append(["All foreign industries", r2(f_total["dvx_share_of_total_exports"]), r1(f_total["dvx"])])
    ftop_cov = float(ftop["dvx_share_of_total_exports"].sum()) / float(f_total["dvx_share_of_total_exports"]) * 100.0
    f0, f1r, f2 = ftop.iloc[0], ftop.iloc[1], ftop.iloc[2]
    write_chart({
        "id": "s5-forward-foreign-industries",
        "section": "5",
        "title": f"Where Senegal's forward participation goes: foreign exporting industries that carry Senegalese value added, {fy1} (OECD TiVA)",
        "type": "table",
        "units": "percent of Senegal's gross exports and USD million (current)",
        "data": {"columns": ["Foreign exporting industry (TiVA)", "Senegalese value added carried, % of Senegal's gross exports", "USD million"], "rows": frows},
        "sources": [src_tiva_shares_industry(), src_tiva_levels_industry()],
        "note": (
            "TiVA's FEXGR_DVA by industry splits Senegal's forward participation by the industry of the FOREIGN exporter that embodies Senegalese value added, not by Senegal's own industry "
            "(OECD coverage workbook: 'VA source country, exporting industry'). So this table says inside which foreign industries' exports Senegal's value added travels. "
            "It cannot say which Senegalese industry is upstream (the World Bank sector forwardness chart does that). USD values = share x Senegal's gross exports, since TiVA publishes no DVX level."
        ),
        "takeaway": (
            f"Senegal's value added travels onward mostly inside other countries' exports of {lc(f0['label'])} ({r2(f0['dvx_share_of_total_exports'])}% of Senegal's gross exports), "
            f"{lc(f1r['label'])} ({r2(f1r['dvx_share_of_total_exports'])}%) and {lc(f2['label'])} ({r2(f2['dvx_share_of_total_exports'])}%). "
            f"These eight foreign industries carry {r1(ftop_cov)}% of Senegal's {r1(f_total['dvx_share_of_total_exports'])}% forward participation."
        ),
        "rubric_rows": ["5.3"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------- results
    def tiva_rec(r: pd.Series) -> dict:
        return {"code": r["sector_code"], "label": r["label"], "share": r1(r["sector_share_of_exports"]), "share_first": r1(r["share_first"]),
                "fva_share": r1(r["backward_share"]), "exports": r1(r["gross_exports"]), "dva": r1(r["dva"])}

    def wb_rec(r: pd.Series) -> dict:
        return {"sector_num": int(r["sector_num"]), "label": r["label"], "share": r1(r["sector_share_of_exports"]), "gvc_usd": r1(r["gvc"]),
                "gvc_share": r1(r["gvc_share"]), "pure_backward": r1(r["pure_backward_share"]), "pure_forward": r1(r["pure_forward_share"]),
                "two_sided": r1(r["two_sided_share"]), "forwardness": r2(r["forwardness"]), "leans": lean(float(r["forwardness"]))}

    save_results("sectors", {
        "tiva": {
            "year": y1, "first_year": y0, "top_n": TOP_N, "top": [tiva_rec(r) for _, r in top.iterrows()], "top_coverage": r1(top_cov),
            "fva_total": r1(fva_total), "min_share": MIN_SHARE,
            "highest_fva_big": {"code": hi["sector_code"], "label": short_tiva(hi["sector_code"], hi["sector_name"]), "fva_share": r1(hi["backward_share"]), "share": r1(hi["sector_share_of_exports"])},
            "lowest_fva_big": {"code": lo["sector_code"], "label": short_tiva(lo["sector_code"], lo["sector_name"]), "fva_share": r1(lo["backward_share"]), "share": r1(lo["sector_share_of_exports"])},
            "n_big": int(len(big)),
            "steel_check": {"tiva_share_all": r1(steel_row["sector_share_of_exports"]), "tiva_share_goods_industries": r1(steel_share_tiva_goods),
                            "tiva_usd": r1(steel_row["gross_exports"]), "baci_hs72_73_usd": r1(baci_steel), "baci_goods_usd": r1(baci_goods), "baci_share": r2(steel_share_baci)},
        },
        "wb": {
            "year": wy1, "min_share": MIN_SHARE, "n_big": n_big, "n_up": n_up, "n_down": n_down, "n_mid": n_mid,
            "by_forwardness": [wb_rec(r) for _, r in wbig_fw.iterrows()],
            "by_gvc_value": [wb_rec(r) for _, r in wbig_val.iterrows()],
            "by_gvc_share": [wb_rec(r) for _, r in wbig_sh.iterrows()],
            "top3_value_share_of_gvc": r1(gvc_top3_share),
            "pattern_holds": bool(pattern_holds),
            "ores": None if ores is None else wb_rec(ores), "refining": None if refin is None else wb_rec(refin),
            "food": None if food is None else wb_rec(food), "chemicals": None if chem is None else wb_rec(chem),
            "country": {"gvc_share": r1(wc1["gvc_share"]), "pure_backward": r1(wc1["pure_backward_share"]), "pure_forward": r1(wc1["pure_forward_share"]),
                        "two_sided": r1(wc1["two_sided_share"]), "forwardness": r2(wc1["forwardness"]), "gross_exports": r1(wc1["gross_exports"]), "gvc_usd": r1(wc1["gvc"])},
            "forwardness_rank": fw_rank, "gvc_share_rank": gvc_rank,
        },
        "forward_foreign": {"year": fy1, "top": [{"code": r["foreign_export_industry_code"], "label": r["label"], "share": r2(r["dvx_share_of_total_exports"]), "usd": r1(r["dvx"])} for _, r in ftop.iterrows()],
                            "total_share": r2(f_total["dvx_share_of_total_exports"]), "top_coverage": r1(ftop_cov)},
    })


def r0_(x) -> float:
    v = float(round(float(x), 0))
    return 0.0 if v == 0 else v


def baci_fmt(x) -> str:
    return f"{int(round(float(x))):,}"


if __name__ == "__main__":
    main()
