"""Section 5, part 1: OECD TiVA 2025 country-level charts (G1.2: the main GVC source for SEN and CIV).

Charts: s5-participation-sen-civ, s5-value-added-vs-gross, s5-foreign-content-share,
s5-ssa-participation, s5-rank-table. Numbers for the text: analysis/s5/results/tiva.json.

Run: .venv/bin/python analysis/s5/tiva.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402

from common import (  # noqa: E402
    DEF_BACKWARD, DEF_FORWARD, DEF_PARTICIPATION, FOCUS, MAIN_PAIR, cmp_word, display_names, eora_country_year,
    event_source, global_and_ssa_rank, load_peers, load_regions, load_timeline_event, r0, r1, rank_text,
    save_results, series, src_regions, src_tiva_levels, src_tiva_shares, ssa_codes, tiva_country_year, write_chart,
)

SCRIPT = "analysis/s5/tiva.py"
MEASURES = [
    ("backward_share", "Backward (foreign value added in own exports)"),
    ("forward_share", "Forward (own value added in others' exports)"),
    ("participation", "Total GVC participation"),
]


def oil_sentence(tiva_last: int, eora_last: int) -> tuple[str, dict, dict]:
    """The 'no GVC data reaches the oil years' sentence, dated from the approved timeline event."""
    ev = load_timeline_event("E07")
    when = pd.Timestamp(ev["date"]).strftime("%B %Y")
    label = str(ev["label"]).split(" (")[0]
    label = label[0].lower() + label[1:]
    txt = (
        f"No GVC source reaches the oil and gas years: TiVA ends in {tiva_last}, Eora's table estimates end in {eora_last}, "
        f"and {label} came in {when}. Nothing here shows the effect of oil on Senegal's value-chain position."
    )
    facts = {"tiva_last": tiva_last, "eora_last": eora_last, "first_oil": when, "event_label": str(ev["label"]), "event_id": "E07"}
    return txt, event_source(ev), facts


def fmt_usd(x: float) -> str:
    return f"{int(round(float(x))):,}"


def main() -> None:
    peers = load_peers()
    reg = load_regions()
    ssa = ssa_codes(reg)
    cy = tiva_country_year()
    names = display_names(cy, peers)
    y0, y1 = int(cy["year"].min()), int(cy["year"].max())
    years = list(range(y0, y1 + 1))
    econ = sorted(cy["iso3"].unique())
    n_econ = len(econ)
    ssa8 = sorted(c for c in econ if c in ssa)
    n_ssa = len(ssa8)
    eora_last = int(eora_country_year(real_only=True)["year"].max())
    oil_txt, oil_src, oil_facts = oil_sentence(y1, eora_last)
    srcs = [src_tiva_levels(), src_tiva_shares()]

    def row(code: str, year: int) -> pd.Series:
        r = cy[(cy["iso3"] == code) & (cy["year"] == year)]
        if len(r) != 1:
            raise ValueError(f"{code} {year}: expected one TiVA row, got {len(r)}")
        return r.iloc[0]

    def yearly(code: str) -> pd.DataFrame:
        d = cy[cy["iso3"] == code].sort_values("year")
        if list(d["year"]) != years:
            raise ValueError(f"{code}: TiVA years are not continuous {y0}-{y1}")
        return d

    sen, civ = yearly(FOCUS), yearly("CIV")
    sen0, sen1, civ0, civ1 = row(FOCUS, y0), row(FOCUS, y1), row("CIV", y0), row("CIV", y1)

    # Check the published shares against the levels (data-quality check, printed)
    recomputed = (cy["fva"] / cy["gross_exports"] * 100 - cy["backward_share"]).abs().max()
    print(f"max |fva/gross_exports - backward_share| across TiVA rows: {recomputed:.4f} points")
    identity = (cy["dva"] + cy["fva"] - cy["gross_exports"]).abs().max()
    print(f"max |dva + fva - gross_exports|: {identity:.4f} USD million")

    # ------------------------------------------------------------------ ranks
    def ranks(code: str, col: str, year: int) -> dict:
        v = cy[cy["year"] == year].set_index("iso3")[col]
        return global_and_ssa_rank(v, code, ssa)

    rk = {code: {col: ranks(code, col, y1) for col, _ in MEASURES} for code in MAIN_PAIR}
    rk_first = {col: ranks(FOCUS, col, y0) for col, _ in MEASURES}
    med_all = {col: float(cy[cy["year"] == y1][col].median()) for col, _ in MEASURES}
    med_ssa = {col: float(cy[(cy["year"] == y1) & cy["iso3"].isin(ssa8)][col].median()) for col, _ in MEASURES}

    # Backward above forward: in how many years?
    sen_back_above = int((sen["backward_share"] > sen["forward_share"]).sum())
    civ_back_above = int((civ["backward_share"] > civ["forward_share"]).sum())
    n_years = len(years)

    # ------------------------------------------- chart 1: SEN and CIV, 1995-2022
    def ser(code: str, col: str, label: str) -> dict:
        d = yearly(code)
        return series(f"{names[code]}: {label}", code, [int(v) for v in d["year"]], [r1(v) for v in d[col]])

    c1_take = (
        f"In {y1} Senegal's backward participation was {r1(sen1['backward_share'])}% of gross exports and its forward "
        f"participation {r1(sen1['forward_share'])}%, so total GVC participation was {r1(sen1['participation'])}% "
        f"(from {r1(sen0['participation'])}% in {y0}). Backward exceeds forward in {sen_back_above} of {n_years} years, "
        f"which points downstream in the OECD data, while {names['CIV']} has backward above forward in {civ_back_above} of {n_years} years."
    )
    write_chart({
        "id": "s5-participation-sen-civ",
        "section": "5",
        "title": f"GVC participation, backward vs forward, Senegal and {names['CIV']}, {y0}-{y1} (OECD TiVA)",
        "type": "line",
        "x_label": "Year",
        "y_label": "Percent of gross exports",
        "units": "percent of gross exports",
        "peer_switcher": False,  # Senegal and Cote d'Ivoire are the only default peers TiVA covers, so there is no choice to offer
        "data": {"series": [
            ser(FOCUS, "backward_share", "backward"),
            ser(FOCUS, "forward_share", "forward"),
            ser("CIV", "backward_share", "backward"),
            ser("CIV", "forward_share", "forward"),
        ]},
        "sources": srcs + [oil_src],
        "note": (
            f"{DEF_BACKWARD} {DEF_FORWARD} {DEF_PARTICIPATION} TiVA publishes both shares directly (EXGR_FVA and FEXGR_DVA). "
            f"Backward above forward points downstream, forward above backward points upstream. Ghana and Mali are not in TiVA (see the Eora charts). {oil_txt}"
        ),
        "takeaway": c1_take,
        "rubric_rows": ["5.2", "5.3"],
        "script": SCRIPT,
    })

    # -------------------------------- chart 2: gross exports split into DVA and FVA
    growth = float(sen1["gross_exports"] / sen0["gross_exports"])
    dva_share1 = 100.0 - float(sen1["backward_share"])
    c2_take = (
        f"In {y1} Senegal exported USD {fmt_usd(sen1['gross_exports'])} million gross, but only USD {fmt_usd(sen1['dva'])} million "
        f"({r1(dva_share1)}%) was value created in Senegal. The other {r1(sen1['backward_share'])}% (USD {fmt_usd(sen1['fva'])} million) was foreign value added, "
        f"imported inputs re-exported inside Senegal's products. Gross exports grew {r1(growth)} times since {y0} and the foreign share moved from "
        f"{r1(sen0['backward_share'])}% to {r1(sen1['backward_share'])}%."
    )
    write_chart({
        "id": "s5-value-added-vs-gross",
        "section": "5",
        "title": f"Senegal's gross exports split into domestic and foreign value added, {y0}-{y1} (OECD TiVA)",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "USD million, current prices",
        "units": "USD million (current)",
        "data": {"series": [
            series("Domestic value added in exports", FOCUS, [int(v) for v in sen["year"]], [r0(v) for v in sen["dva"]]),
            series("Foreign value added in exports", FOCUS, [int(v) for v in sen["year"]], [r0(v) for v in sen["fva"]]),
        ]},
        "sources": [src_tiva_levels(), oil_src],
        "note": (
            "Gross exports = domestic value added (EXGR_DVA) + foreign value added (EXGR_FVA), total economy, partner World. "
            "Gross exports count imported inputs again each time they cross a border, so domestic value added is the better measure of what Senegal earns from exporting (Oct 15 lecture). "
            f"TiVA's gross exports cover goods and services and run below WDI exports of goods and services (see s5-export-coverage). {oil_txt}"
        ),
        "takeaway": c2_take,
        "rubric_rows": ["5.1"],
        "script": SCRIPT,
    })

    # --------------------------- chart 3: foreign content share vs the two medians
    med_all_y = cy.groupby("year")["backward_share"].median()
    med_ssa_y = cy[cy["iso3"].isin(ssa8)].groupby("year")["backward_share"].median()
    b1 = float(sen1["backward_share"])
    c3_take = (
        f"Senegal's foreign content of exports was {r1(b1)}% in {y1}, {cmp_word(b1, med_all['backward_share'])} the median of the {n_econ} TiVA economies "
        f"({r1(med_all['backward_share'])}%) and {cmp_word(b1, med_ssa['backward_share'])} the median of the {n_ssa} Sub-Saharan economies in TiVA ({r1(med_ssa['backward_share'])}%). "
        f"It ranks {rank_text(rk[FOCUS]['backward_share'])} on foreign content (1 = highest), against {r1(civ1['backward_share'])}% for {names['CIV']}."
    )
    write_chart({
        "id": "s5-foreign-content-share",
        "section": "5",
        "title": f"Foreign value added as a share of gross exports, {y0}-{y1} (OECD TiVA)",
        "type": "line",
        "x_label": "Year",
        "y_label": "Foreign value added, % of gross exports",
        "units": "percent of gross exports",
        "peer_switcher": False,  # one TiVA peer (Cote d'Ivoire) plus two medians, so there is no choice to offer
        "data": {"series": [
            ser(FOCUS, "backward_share", "foreign content"),
            ser("CIV", "backward_share", "foreign content"),
            series(f"Median of {n_econ} TiVA economies", None, [int(v) for v in med_all_y.index], [r1(v) for v in med_all_y.values]),
            series(f"Median of {n_ssa} Sub-Saharan economies in TiVA", None, [int(v) for v in med_ssa_y.index], [r1(v) for v in med_ssa_y.values]),
        ]},
        "sources": srcs + [src_regions()],
        "note": (
            f"{DEF_BACKWARD} The same number is the backward participation share. Medians are computed each year across the {n_econ} TiVA economies "
            f"and across the {n_ssa} Sub-Saharan economies in TiVA ({', '.join(names[c] for c in ssa8)}). Sub-Saharan membership from the World Bank region list. "
            "A high foreign share is not good or bad in itself: it shows how much a country's exports lean on imported inputs (and how exposed they are to foreign supply shocks, the Tohoku reading)."
        ),
        "takeaway": c3_take,
        "rubric_rows": ["5.1", "G2"],
        "script": SCRIPT,
    })

    # ------------------- chart 4: the 8 Sub-Saharan economies in TiVA, latest year
    last = cy[cy["year"] == y1].set_index("iso3")
    order = last.loc[ssa8].sort_values("participation", ascending=False).index.tolist()
    fwd_order = last.loc[ssa8].sort_values("forward_share", ascending=False).index.tolist()
    fwd_txt = (
        f"The highest forward shares in the group are {names[fwd_order[0]]} ({r1(last.loc[fwd_order[0], 'forward_share'])}%) and "
        f"{names[fwd_order[1]]} ({r1(last.loc[fwd_order[1], 'forward_share'])}%): raw-material exporters score high on forward participation "
        "because their output is an input to other countries' exports."
    )
    x_labels = [m[1] for m in MEASURES]
    c4_series = [series(names[c], c, x_labels, [r1(last.loc[c, col]) for col, _ in MEASURES]) for c in order]
    c4_series.append(series(f"Median of {n_econ} TiVA economies", None, x_labels, [r1(med_all[col]) for col, _ in MEASURES]))
    sen_part_rk = rk[FOCUS]["participation"]
    c4_take = (
        f"Among the {n_ssa} Sub-Saharan economies in TiVA, Senegal ranks {sen_part_rk['regional']} of {sen_part_rk['regional_n']} on total participation "
        f"({r1(last.loc[FOCUS, 'participation'])}%) in {y1}, {rk[FOCUS]['backward_share']['regional']} of {n_ssa} on backward and "
        f"{rk[FOCUS]['forward_share']['regional']} of {n_ssa} on forward (1 = highest). The regional leader on participation is {names[order[0]]} "
        f"({r1(last.loc[order[0], 'participation'])}%), and the median of all {n_econ} TiVA economies is {r1(med_all['participation'])}%."
    )
    write_chart({
        "id": "s5-ssa-participation",
        "section": "5",
        "title": f"GVC participation of the {n_ssa} Sub-Saharan economies in TiVA, {y1}",
        "type": "bar",
        "x_label": "Measure",
        "y_label": "Percent of gross exports",
        "units": "percent of gross exports",
        "peer_switcher": False,  # all 8 Sub-Saharan TiVA economies must stay on screen for the 'of 8' ranks
        "data": {"series": c4_series},
        "sources": srcs + [src_regions()],
        "note": (
            f"{DEF_BACKWARD} {DEF_FORWARD} {DEF_PARTICIPATION} Countries are ordered by total participation. "
            f"TiVA 2025 covers {n_econ} economies, of which {n_ssa} are in Sub-Saharan Africa (World Bank region list), so regional ranks are 'of {n_ssa}'. "
            f"Ghana and Mali are not in TiVA. {fwd_txt}"
        ),
        "takeaway": c4_take,
        "rubric_rows": ["5.2", "G2"],
        "script": SCRIPT,
    })

    # ------------------------------------------------ chart 5: rank table
    def rk_str(d: dict, key: str) -> str:
        return f"{d[key]} of {d[key + '_n']}"

    rows = []
    for col, label in MEASURES:
        rows.append([
            label, r1(sen1[col]), rk_str(rk[FOCUS][col], "global"), rk_str(rk[FOCUS][col], "regional"),
            r1(civ1[col]), rk_str(rk["CIV"][col], "global"), rk_str(rk["CIV"][col], "regional"),
            r1(med_all[col]), r1(med_ssa[col]),
        ])
    c5_take = (
        f"On total GVC participation Senegal ranks {rank_text(sen_part_rk)} in {y1} (1 = highest). "
        f"It ranks {rank_text(rk[FOCUS]['backward_share'])} on backward participation and {rank_text(rk[FOCUS]['forward_share'])} on forward participation. "
        f"{names['CIV']} ranks {rank_text(rk['CIV']['participation'])} on participation."
    )
    write_chart({
        "id": "s5-rank-table",
        "section": "5",
        "title": f"GVC participation ranks, {y1} (OECD TiVA, 1 = highest)",
        "type": "table",
        "units": "percent of gross exports and rank",
        "data": {
            "columns": [
                "Measure", "Senegal, %", f"Senegal global rank (of {n_econ})", f"Senegal Sub-Saharan rank (of {n_ssa})",
                f"{names['CIV']}, %", f"{names['CIV']} global rank (of {n_econ})", f"{names['CIV']} Sub-Saharan rank (of {n_ssa})",
                f"Median of {n_econ} TiVA economies, %", f"Median of {n_ssa} Sub-Saharan economies, %",
            ],
            "rows": rows,
        },
        "rank": {"global": sen_part_rk["global"], "global_n": sen_part_rk["global_n"], "regional": sen_part_rk["regional"],
                 "regional_n": sen_part_rk["regional_n"], "year": y1, "index": "GVC participation (OECD TiVA)"},
        "sources": srcs + [src_regions()],
        "note": (
            f"Rank 1 = highest value among the {n_econ} TiVA economies, or among the {n_ssa} Sub-Saharan economies in TiVA. "
            "A high rank on backward participation means more foreign content, which is not better or worse in itself. "
            f"{DEF_BACKWARD} {DEF_FORWARD} {DEF_PARTICIPATION}"
        ),
        "takeaway": c5_take,
        "rubric_rows": ["5.1", "5.2", "G2"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------- results
    def vals(r: pd.Series) -> dict:
        return {
            "gross_exports": r1(r["gross_exports"]), "dva": r1(r["dva"]), "fva": r1(r["fva"]), "dvx": r1(r["dvx"]),
            "backward": r1(r["backward_share"]), "forward": r1(r["forward_share"]), "participation": r1(r["participation"]),
            "dva_share": r1(100.0 - float(r["backward_share"])),
        }

    sen_peak = sen.loc[sen["participation"].idxmax()]
    sen_trough = sen.loc[sen["participation"].idxmin()]
    save_results("tiva", {
        "years": {"first": y0, "last": y1, "n_years": n_years},
        "n_econ": n_econ, "n_ssa": n_ssa, "ssa8": ssa8, "ssa8_names": [names[c] for c in ssa8],
        "names": {c: names[c] for c in ssa8 + ["GHA", "MLI"]},
        "sen": {str(y0): vals(sen0), str(y1): vals(sen1)},
        "civ": {str(y0): vals(civ0), str(y1): vals(civ1)},
        "sen_back_above_forward_years": sen_back_above, "civ_back_above_forward_years": civ_back_above,
        "sen_participation_peak": {"year": int(sen_peak["year"]), "value": r1(sen_peak["participation"])},
        "sen_participation_trough": {"year": int(sen_trough["year"]), "value": r1(sen_trough["participation"])},
        "gross_exports_growth_factor": r1(growth),
        "ranks_last": rk, "ranks_first_sen": rk_first,
        "median_all_last": {k: r1(v) for k, v in med_all.items()},
        "median_ssa_last": {k: r1(v) for k, v in med_ssa.items()},
        "ssa_order_by_participation": order, "ssa_order_by_forward": fwd_order,
        "ssa_last": {c: {col: r1(last.loc[c, col]) for col, _ in MEASURES} for c in ssa8},
        "oil": oil_facts, "oil_sentence": oil_txt,
        "checks": {"max_share_recompute_gap_points": r2_(recomputed), "max_identity_gap_usd_m": r2_(identity)},
    })


def r2_(x: float) -> float:
    return float(round(float(x), 4))


if __name__ == "__main__":
    main()
