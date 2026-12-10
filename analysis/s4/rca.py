"""Section 4, part 1: revealed comparative advantage (Balassa RCA) from CEPII BACI.

Inputs (data/clean/ and config/ only):
  trade_world_hs2.parquet          exports by exporter x HS2 x year, plus world rows
  trade_world_hs2_world_totals.csv world rows (used as a cross-check)
  trade_sen_fuels_hs27.csv         crude (2709) vs refined (2710) split for the note
  config/product_groups.csv        HS2 -> broad_group (G1.9: WITS and UNCTAD groups only)
  regions.csv                      Sub-Saharan Africa membership for ranks
  config/peers.json                focus, default peers, switcher countries

Outputs: charts/s4-rca-heatmap.json, s4-rca-broad-groups.json, s4-rca-senegal-trend.json,
  s4-rca-shift-table.json, s4-top5-rca.json, s4-top5-peers.json, s4-rca-fuels-effect.json,
  s4-fuel-share.json, and analysis/s4/results/rca.json (numbers for write_text.py).

Run: .venv/bin/python analysis/s4/rca.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import (
    BACI_LATEST,
    BACI_LATEST_COMPLETE,
    CLEAN,
    FOCUS,
    FRAME_YEARS,
    FUEL_HS2,
    HAIRPIECES_HS2,
    HeadingNamer,
    NOTE_LATEST,
    RCA_FORMULA,
    START_YEAR,
    country_names,
    global_and_ssa_rank,
    group_ranges,
    load_peers,
    load_product_groups,
    load_regions,
    num_word,
    peer_codes,
    plain_label_notes,
    r1,
    rca_round,
    rents_last_year,
    save_results,
    series,
    short_label,
    src_baci,
    src_baci_page,
    src_hs_names,
    src_regions,
    src_unctad_groups,
    src_wits_groups,
    ssa_codes,
    write_chart,
)

SCRIPT = "analysis/s4/rca.py"
HEATMAP_CAP = 5.0  # cap for the heatmap colour scale only (the cells print the true RCA), stated in the note
MIN_SHARE_SHIFT = 0.005  # shift table: keep chapters that reached 0.5% of exports in at least one of the years shown
PRIMARY_GROUPS = {"Agriculture and food", "Fish", "Fuels and mining"}
GROUP_ORDER = ["Agriculture and food", "Fish", "Fuels and mining", "Chemicals", "Manufacturing", "Other"]
LATEST = BACI_LATEST  # newest BACI year, computed in common.py from the world totals (it used to be typed)
LATEST_COMPLETE = BACI_LATEST_COMPLETE  # reference year for cross-country comparisons, the newest year being the least complete
DECADE_AGO = LATEST - 10
DECADE_AGO_COMPLETE = LATEST_COMPLETE - 10
PHOSPHORIC_ACID_HS4 = "2809"  # HS 2002 heading for phosphoric acid (its name is checked against data/clean/hs_names.csv below)


# ----------------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------------
def load_trade() -> tuple[pd.DataFrame, pd.DataFrame]:
    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[h2["year"] >= START_YEAR].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    world = h2[h2["is_world_total"]][["year", "hs2", "export_value_kusd"]].rename(columns={"export_value_kusd": "w_k"})
    ctry = h2[~h2["is_world_total"]][["year", "exporter_iso3", "hs2", "export_value_kusd"]].rename(
        columns={"exporter_iso3": "iso3", "export_value_kusd": "x_k"}
    )
    # Cross-check: world rows equal the sum over exporters (T1.2 built both).
    chk = ctry.groupby(["year", "hs2"])["x_k"].sum().rename("sum_x").reset_index().merge(world, on=["year", "hs2"])
    rel = ((chk["sum_x"] - chk["w_k"]).abs() / chk["w_k"]).max()
    assert rel < 1e-6, f"world rows differ from the sum of exporters by {rel:.2e}"
    wt = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str})
    wt = wt[wt["year"] >= START_YEAR]
    chk2 = world.merge(wt, on=["year", "hs2"])
    assert np.allclose(chk2["w_k"], chk2["export_value_kusd"]), "world totals csv differs from parquet world rows"
    return ctry, world


def add_ssa_aggregate(ctry: pd.DataFrame, ssa: set[str]) -> pd.DataFrame:
    agg = ctry[ctry["iso3"].isin(ssa)].groupby(["year", "hs2"], as_index=False)["x_k"].sum()
    agg["iso3"] = "SSF"
    return pd.concat([ctry, agg[["year", "iso3", "hs2", "x_k"]]], ignore_index=True)


def balassa(ctry: pd.DataFrame, world: pd.DataFrame, key: str = "hs2", exclude_hs2: str | None = None) -> pd.DataFrame:
    """Balassa RCA by `key` (hs2 or broad_group). exclude_hs2 drops a chapter from
    numerators and denominators alike (used for the no-fuels variant)."""
    c = ctry
    w = world
    if exclude_hs2 is not None:
        c = c[c["hs2"] != exclude_hs2]
        w = w[w["hs2"] != exclude_hs2]
    c = c.groupby(["year", "iso3", key], as_index=False)["x_k"].sum()
    w = w.groupby(["year", key], as_index=False)["w_k"].sum()
    c["x_tot"] = c.groupby(["year", "iso3"])["x_k"].transform("sum")
    w["w_tot"] = w.groupby("year")["w_k"].transform("sum")
    df = c.merge(w, on=["year", key], how="left")
    df["share"] = df["x_k"] / df["x_tot"]
    df["w_share"] = df["w_k"] / df["w_tot"]
    df["rca"] = df["share"] / df["w_share"]
    return df


def rca_rank(df_all: pd.DataFrame, year: int, hs2: str, code: str, economies: set[str], ssa: set[str]) -> dict:
    """Rank of `code`'s RCA in chapter hs2 among World Bank economies that export
    anything that year (RCA = 0 if the economy does not export the chapter)."""
    yr = df_all[(df_all["year"] == year) & (df_all["iso3"].isin(economies))]
    exporters = yr["iso3"].unique()
    vals = yr[yr["hs2"] == hs2].set_index("iso3")["rca"].reindex(exporters).fillna(0.0)
    return global_and_ssa_rank(vals, code, ssa, higher_is_better=True)


def rank_text(r: dict, which: str) -> str:
    n = r[f"{which}_n"]
    v = r[which]
    return f"{v} of {n}" if v is not None else f"no data (of {n})"


RISE_FACTOR = 1.25  # Rising: RCA grew by a quarter or more (the chart notes say "a quarter")
FALL_FACTOR = 0.8  # Falling: RCA lost a fifth or more (the chart notes say "a fifth")


def direction(r_old: float, r_new: float) -> str:
    """Direction label of both shift tables. A crossing of the 1 line is labelled first, so a heading that crossed it
    reads New advantage or Advantage lost whatever its growth, never Rising or Falling. A count of headings that "rose
    by a quarter or more" must therefore test the thresholds over every row, not count the labels (rca_hs4.py does)."""
    if r_old < 1 <= r_new:
        return "New advantage"
    if r_old >= 1 > r_new:
        return "Advantage lost"
    if r_new >= RISE_FACTOR * r_old:
        return "Rising"
    if r_new <= FALL_FACTOR * r_old:
        return "Falling"
    return "Stable"


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
def main() -> None:
    peers = load_peers()
    names = country_names(peers)
    codes = peer_codes(peers)  # SEN first, then CIV, GHA, MLI, then the rest
    default = [FOCUS] + peers["default_peers"]
    reg = load_regions()
    economies = set(reg["iso3"])
    ssa = ssa_codes(reg)
    pg = load_product_groups()
    grp = dict(zip(pg["hs2"], pg["broad_group"]))
    ranges = group_ranges(pg)
    groups_txt = ", ".join(f"{g} ({ranges[g]})" for g in GROUP_ORDER)
    n_groups = len(set(grp.values()))

    ctry, world = load_trade()
    # World group for the ranks: BACI exporter codes that are World Bank economies (regions.csv rows with a region).
    # The other codes (territories and unspecified areas) are counted so the note can say how many were left out.
    exporters_latest = set(ctry.loc[ctry["year"] == LATEST, "iso3"])
    n_econ_latest = len(exporters_latest & economies)
    n_dropped_latest = len(exporters_latest - economies)
    ctry = add_ssa_aggregate(ctry, ssa)
    n_ssa_baci = ctry[ctry["iso3"].isin(ssa)]["iso3"].nunique()

    rca_all = balassa(ctry, world)
    rca_nf = balassa(ctry, world, exclude_hs2=FUEL_HS2)
    ctry_g = ctry.assign(broad_group=ctry["hs2"].map(grp))
    world_g = world.assign(broad_group=world["hs2"].map(grp))
    assert ctry_g["broad_group"].notna().all(), "an HS2 chapter is missing from product_groups.csv"
    rca_grp = balassa(ctry_g, world_g, key="broad_group")

    years = list(range(START_YEAR, LATEST + 1))
    srcs_rca = [src_baci(), src_baci_page()]
    srcs_grp = srcs_rca + [src_wits_groups(), src_unctad_groups()]

    def pick(df: pd.DataFrame, iso3: str, year: int) -> pd.DataFrame:
        return df[(df["iso3"] == iso3) & (df["year"] == year)].set_index("hs2")

    results: dict = {
        "years": {"start": START_YEAR, "latest": LATEST, "latest_complete": LATEST_COMPLETE},
        "n_chapters": int(len(pg)),
        "n_groups": int(n_groups),
        "group_ranges": ranges,
    }

    # ------------------------------------------------------------------ fuel shares
    # Fuel share for every exporter-year. RCA rows exist only for chapters an economy exported, so an economy that
    # exported goods but no fuels has no HS 27 row: its share is 0, not missing (it used to be drawn as a gap).
    fuel_rows = rca_all[rca_all["hs2"] == FUEL_HS2][["year", "iso3", "share"]]
    fuel_w = rca_all[rca_all["hs2"] == FUEL_HS2].groupby("year")["w_share"].first()
    fuel = rca_all[["year", "iso3"]].drop_duplicates().merge(fuel_rows, on=["year", "iso3"], how="left")
    fuel["share"] = fuel["share"].fillna(0.0)
    fuel["w_share"] = fuel["year"].map(fuel_w)
    fuel_sen = fuel[fuel["iso3"] == FOCUS].set_index("year").sort_index()
    factor = (1 - fuel_sen["share"]) / (1 - fuel_sen["w_share"])  # RCA_all / RCA_no_fuel for non-fuel chapters
    results["fuel"] = {
        "sen_share_pct": {int(y): r1(100 * v) for y, v in fuel_sen["share"].items()},
        "world_share_pct": {int(y): r1(100 * v) for y, v in fuel_sen["w_share"].items()},
        "denominator_factor": {int(y): rca_round(v) for y, v in factor.items()},
        "nonfuel_rca_cut_pct_latest": r1(100 * (1 - factor.loc[LATEST])),
        "nonfuel_rca_cut_pct_latest_complete": r1(100 * (1 - factor.loc[LATEST_COMPLETE])),
        "extra_cut_from_oil_pct": r1(100 * (1 - factor.loc[LATEST] / factor.loc[LATEST_COMPLETE])),
    }
    tot = rca_all[(rca_all["iso3"] == FOCUS)].groupby("year")["x_tot"].first()
    results["totals_musd"] = {int(y): r1(v / 1000) for y, v in tot.items()}
    nonfuel_tot = rca_nf[(rca_nf["iso3"] == FOCUS)].groupby("year")["x_tot"].first()
    results["nonfuel_totals_musd"] = {int(y): r1(v / 1000) for y, v in nonfuel_tot.items()}

    fuels_csv = pd.read_csv(CLEAN / "trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    fb = fuels_csv[fuels_csv["source"].str.contains("BACI") & (fuels_csv["partner"] == "World")]
    crude = {}
    for y in (LATEST_COMPLETE, LATEST):
        row = fb[(fb["year"] == y)].set_index("hs_code")
        crude[int(y)] = {
            "crude_2709_share_pct": r1(row.loc["2709", "share_of_total_exports_pct"]),
            "refined_2710_share_pct": r1(row.loc["2710", "share_of_total_exports_pct"]),
            "crude_2709_musd": r1(row.loc["2709", "value_usd"] / 1e6),
            "refined_2710_musd": r1(row.loc["2710", "value_usd"] / 1e6),
        }
    results["fuel"]["split"] = crude
    # Senegal's own report to UN Comtrade for the year after BACI ends (text only, cited to the source)
    fc = fuels_csv[fuels_csv["source"].str.contains("Comtrade") & (fuels_csv["partner"] == "World") & (fuels_csv["hs_code"] == FUEL_HS2)]
    if not fc.empty:
        last = fc.sort_values("year").iloc[-1]
        results["fuel"]["comtrade_latest"] = {"year": int(last["year"]), "share_pct": r1(last["share_of_total_exports_pct"]), "source": str(last["source"])}

    # ------------------------------------------------------------------ top chapter of each peer (used in several takeaways)
    top_by_country = {}
    for c in default:
        d = pick(rca_all, c, LATEST_COMPLETE).sort_values("rca", ascending=False)
        d_big = d[d["share"] >= 0.01]  # top RCA among chapters that are at least 1% of exports
        k = d_big.index[0]
        top_by_country[c] = {"hs2": k, "label": short_label(k, pg), "rca": float(d_big["rca"].iloc[0]), "share_pct": 100 * float(d_big["share"].iloc[0])}
    machinery = ["84", "85", "87"]
    no_peer_in_machinery = all(float(pick(rca_all, c, LATEST_COMPLETE)["rca"].get(k, 0.0)) < 1 for c in default for k in machinery)
    results["top_by_country"] = {c: {**v, "rca": rca_round(v["rca"]), "share_pct": r1(v["share_pct"])} for c, v in top_by_country.items()}
    results["no_peer_in_machinery"] = bool(no_peer_in_machinery)
    peer_tops = ", ".join(
        f"{names[c]} in {top_by_country[c]['label']} (RCA {top_by_country[c]['rca']:.0f}, {top_by_country[c]['share_pct']:.0f}% of exports)" for c in default if c != FOCUS
    )
    sen_big = pick(rca_all, FOCUS, LATEST_COMPLETE)
    sen_big = sen_big[sen_big["rca"] > 1].sort_values("share", ascending=False).head(4)
    big_adv_txt = ", ".join(f"{short_label(k, pg)} (RCA {v['rca']:.1f}, {100 * v['share']:.0f}% of exports)" for k, v in sen_big.iterrows())
    results["sen_biggest_advantages"] = [{"hs2": k, "label": short_label(k, pg), "rca": rca_round(v["rca"]), "share_pct": r1(100 * v["share"])} for k, v in sen_big.iterrows()]

    # ------------------------------------------------------------------ heatmap rows
    sel: set[str] = set()
    for c in default:
        d23 = pick(rca_all, c, LATEST_COMPLETE)
        sel |= set(d23[(d23["rca"] >= 1) & (d23["share"] >= 0.01)].index)
    for y in (LATEST_COMPLETE, LATEST):
        sel |= set(pick(rca_all, FOCUS, y).sort_values("share", ascending=False).head(10).index)
    sen23 = pick(rca_all, FOCUS, LATEST_COMPLETE)["rca"]
    rows = sorted(sel, key=lambda k: -float(sen23.get(k, 0.0)))
    row_labels = [short_label(k, pg) for k in rows]

    def frame(year: int, cap: float | None) -> list[list[float | None]]:
        """One matrix (rows x countries) of RCA values for `year`, capped at `cap` for the colour scale or uncapped (None)."""
        z = []
        for k in rows:
            line = []
            for c in default:
                v = float(pick(rca_all, c, year)["rca"].get(k, 0.0))
                line.append(rca_round(min(v, cap) if cap is not None else v))
            z.append(line)
        return z

    # Gate 3 (G3.15): the colour scale is capped at HEATMAP_CAP so one deep red does not flatten every other cell, but the
    # value printed in a cell is the true RCA. data.z and data.frames stay capped (colour), data.text and data.text_frames
    # carry the true values, same shape and keys, and data.z_cap says where the colour stops. Until this fix the chart file
    # held only the capped values, so the site printed "5" where the RCA was 14.9 or 109 (reviews/ai-checks/T5.3-r4.md).
    frames = {str(y): frame(y, HEATMAP_CAP) for y in FRAME_YEARS}
    true_frames = {str(y): frame(y, None) for y in FRAME_YEARS}
    # The highest true value on the opening frame, named in the note as the example of a capped cell.
    open_true = true_frames[str(LATEST_COMPLETE)]
    i_max, j_max = max(((i, j) for i in range(len(rows)) for j in range(len(default))), key=lambda ij: open_true[ij[0]][ij[1]])
    cap_example = f"{names[default[j_max]]}'s {row_labels[i_max]} at {open_true[i_max][j_max]:g}"
    n_capped_open = sum(1 for line in open_true for v in line if v >= HEATMAP_CAP)
    sen_top_label = row_labels[0]
    write_chart(
        {
            "id": "s4-rca-heatmap",
            "section": "4",
            "title": "Revealed comparative advantage by HS chapter, Senegal and peers",
            "subtitle": f"Balassa RCA, {FRAME_YEARS[0]} to {FRAME_YEARS[-1]} (use the slider). Colour centred on 1 and capped at {HEATMAP_CAP:g}, cell numbers are the true values.",
            "type": "heatmap",
            "x_label": "Country",
            "y_label": f"HS 2002 chapter (colour capped at RCA {HEATMAP_CAP:g}, numbers not capped)",
            "units": "RCA index (1 = same export share as the world)",
            "year_slider": True,
            # The main view is the latest complete year, the year the rows, note and takeaway describe (the app's slider opens on it too).
            "data": {
                "x": [names[c] for c in default],
                "y": row_labels,
                "z": frames[str(LATEST_COMPLETE)],
                "frames": frames,
                "text": true_frames[str(LATEST_COMPLETE)],
                "text_frames": true_frames,
                "z_cap": HEATMAP_CAP,
                "zmid": 1,
            },
            "sources": srcs_rca,
            "note": (
                f"{RCA_FORMULA} Chapters shown: every chapter where {', '.join(names[c] for c in default)} has RCA of 1 or more "
                f"and at least 1% of its exports in {LATEST_COMPLETE}, plus Senegal's ten largest export chapters in {LATEST_COMPLETE} and {LATEST}. "
                f"The chart opens on {LATEST_COMPLETE}, the latest complete BACI year. "
                f"Rows are sorted by Senegal's {LATEST_COMPLETE} RCA. The colour scale stops at {HEATMAP_CAP:g}, so every cell of {HEATMAP_CAP:g} or more gets the same deepest shade "
                f"({n_capped_open} cells in {LATEST_COMPLETE}), while the number printed in each cell is the true RCA, up to {cap_example} in {LATEST_COMPLETE}. "
                f"Exports are CEPII BACI mirror-reconciled values. {NOTE_LATEST}"
                + plain_label_notes(row_labels, LATEST_COMPLETE)
            ),
            "takeaway": (
                f"Senegal's biggest export chapters with RCA above 1 in {LATEST_COMPLETE} are {big_adv_txt}. "
                f"Its peers are far more concentrated: {peer_tops}. "
                + ("None of the four has an advantage in machinery, electrical equipment or vehicles (HS 84, 85, 87)." if no_peer_in_machinery else "")
            ),
            "rubric_rows": ["4.1", "4.2"],
            "script": SCRIPT,
        }
    )
    results["heatmap_rows"] = rows

    # ------------------------------------------------------------------ broad groups (bar, peer switcher)
    g_latest = rca_grp[rca_grp["year"] == LATEST_COMPLETE]
    ser = []
    for c in codes + ["SSF"]:
        d = g_latest[g_latest["iso3"] == c].set_index("broad_group")["rca"]
        if d.empty:
            continue
        label = names.get(c, c) if c != "SSF" else f"Sub-Saharan Africa ({n_ssa_baci} BACI exporters combined)"
        ser.append(series(label, c, GROUP_ORDER, [rca_round(d.get(g, 0.0)) for g in GROUP_ORDER]))
    sen_g = g_latest[g_latest["iso3"] == FOCUS].set_index("broad_group")["rca"]
    results["broad_group_rca"] = {
        str(y): {
            c: {g: rca_round(v) for g, v in rca_grp[(rca_grp["year"] == y) & (rca_grp["iso3"] == c)].set_index("broad_group")["rca"].items()}
            for c in default + ["SSF"]
        }
        for y in (DECADE_AGO_COMPLETE, LATEST_COMPLETE, LATEST)
    }
    above = [g for g in GROUP_ORDER if sen_g.get(g, 0) >= 1 and g != "Other"]
    below = [g for g in GROUP_ORDER if sen_g.get(g, 0) < 1 and g != "Other"]
    # Apparel and footwear (HS 61, 62, 64), the labour-intensive chapters of the Heckscher-Ohlin check (row 4.4).
    # Printed in the note so the page can cite this chart for them (T3.4). Rounded once, from unrounded values.
    lab_ch = ("61", "62", "64")
    lab_sen = pick(rca_all, FOCUS, LATEST_COMPLETE)
    lab_rca_txt = ", ".join(f"{float(lab_sen['rca'].get(k, 0.0)):.2f}" for k in lab_ch[:-1]) + f" and {float(lab_sen['rca'].get(lab_ch[-1], 0.0)):.2f}"
    lab_share_txt = f"{100 * float(sum(lab_sen['share'].get(k, 0.0) for k in lab_ch)):.1f}"
    write_chart(
        {
            "id": "s4-rca-broad-groups",
            "section": "4",
            "title": f"RCA by broad product group, {LATEST_COMPLETE}",
            "subtitle": "Senegal, its peers and Sub-Saharan Africa as a whole. Pick other West African countries with the switcher.",
            "type": "bar",
            "x_label": "Broad product group (HS 2002 chapters grouped by sector, listed in the note)",
            "y_label": "Balassa RCA index (1 = same share as the world)",
            "units": "RCA index",
            "peer_switcher": True,
            "data": {"series": ser},
            "sources": srcs_grp,
            "note": (
                f"{RCA_FORMULA} Our broad groups: {groups_txt}. Gold (HS 71) is counted as a primary commodity after UNCTAD. {LATEST_COMPLETE} is the latest complete BACI year. "
                f"The Sub-Saharan Africa bar treats all {n_ssa_baci} Sub-Saharan exporters in BACI as one economy. "
                f"Inside manufacturing, Senegal's RCA in the labour-intensive apparel and footwear chapters (HS 61, 62 and 64) "
                f"was {lab_rca_txt} in {LATEST_COMPLETE}, together {lab_share_txt}% of its exports."
            ),
            "takeaway": (
                f"In {LATEST_COMPLETE} Senegal has a revealed comparative advantage in {', '.join(above)} "
                f"(RCA {', '.join(f'{sen_g[g]:.1f}' for g in above)}) and none in {', '.join(below)} "
                f"(RCA {', '.join(f'{sen_g[g]:.2f}' for g in below)})."
            ),
            "rubric_rows": ["4.1"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ Senegal trend by broad group (line)
    sen_trend = rca_grp[rca_grp["iso3"] == FOCUS].pivot(index="year", columns="broad_group", values="rca").reindex(years)
    lines = [series(g, None, years, [rca_round(v) for v in sen_trend[g].fillna(0.0)]) for g in GROUP_ORDER if g != "Other"]
    ch = {g: (sen_trend.loc[LATEST_COMPLETE, g], sen_trend.loc[DECADE_AGO_COMPLETE, g]) for g in GROUP_ORDER if g != "Other"}
    rising = [g for g, (new, old) in ch.items() if new >= 1.25 * old]
    falling = [g for g, (new, old) in ch.items() if new <= 0.8 * old]
    results["trend_direction"] = {"rising": rising, "falling": falling, "from": DECADE_AGO_COMPLETE, "to": LATEST_COMPLETE}
    write_chart(
        {
            "id": "s4-rca-senegal-trend",
            "section": "4",
            "title": f"Senegal's RCA by broad product group, {START_YEAR} to {LATEST}",
            "type": "line",
            "x_label": "Year",
            "y_label": "Balassa RCA index (1 = same share as the world)",
            "units": "RCA index",
            "data": {"series": lines},
            "sources": srcs_grp,
            "note": (
                f"{RCA_FORMULA} Same groups as the bar chart. The Fuels and mining line mixes refined petroleum from the Dakar refinery, "
                f"phosphates, cement and gold until {LATEST_COMPLETE}, and adds crude oil (HS 2709) in {LATEST}. {NOTE_LATEST}"
            ),
            "takeaway": (
                f"Between {DECADE_AGO_COMPLETE} and {LATEST_COMPLETE} Senegal's advantage rose in {', '.join(rising) if rising else 'no group'} "
                f"and fell in {', '.join(falling) if falling else 'no group'}. Manufacturing stayed far below 1 throughout "
                f"(RCA {sen_trend.loc[LATEST_COMPLETE, 'Manufacturing']:.2f} in {LATEST_COMPLETE})."
            ),
            "rubric_rows": ["4.2"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ shift table (Senegal, RCA > 1 in any of three years)
    s13 = pick(rca_all, FOCUS, DECADE_AGO_COMPLETE)
    s23 = pick(rca_all, FOCUS, LATEST_COMPLETE)
    s24 = pick(rca_all, FOCUS, LATEST)
    chapters = sorted(set(s13[s13["rca"] > 1].index) | set(s23[s23["rca"] > 1].index) | set(s24[s24["rca"] > 1].index))
    tbl = []
    for k in chapters:
        shares = [float(s["share"].get(k, 0.0)) for s in (s13, s23, s24)]
        if max(shares) < MIN_SHARE_SHIFT:
            continue  # niche chapters (under 0.5% of exports in all three years) are left out, see the note
        a, b, c = float(s13["rca"].get(k, 0.0)), float(s23["rca"].get(k, 0.0)), float(s24["rca"].get(k, 0.0))
        tbl.append([short_label(k, pg), rca_round(a), rca_round(b), rca_round(c), r1(100 * float(s23["share"].get(k, 0.0))), direction(a, b)])
    tbl.sort(key=lambda r: -(r[2] or 0))
    n13 = int((s13["rca"] > 1).sum())
    n23 = int((s23["rca"] > 1).sum())
    n24 = int((s24["rca"] > 1).sum())
    share13 = float(s13.loc[s13["rca"] > 1, "share"].sum())
    share23 = float(s23.loc[s23["rca"] > 1, "share"].sum())
    share24 = float(s24.loc[s24["rca"] > 1, "share"].sum())
    results["rca_above_1"] = {
        str(DECADE_AGO_COMPLETE): {"chapters": n13, "export_share_pct": r1(100 * share13)},
        str(LATEST_COMPLETE): {"chapters": n23, "export_share_pct": r1(100 * share23)},
        str(LATEST): {"chapters": n24, "export_share_pct": r1(100 * share24)},
    }
    results["shift_table"] = [{"chapter": r[0], "rca_from": r[1], "rca_to": r[2], "rca_latest": r[3], "share_to_pct": r[4], "direction": r[5]} for r in tbl]
    new_adv = [r[0] for r in tbl if r[5] == "New advantage"]
    lost_adv = [r[0] for r in tbl if r[5] == "Advantage lost"]
    write_chart(
        {
            "id": "s4-rca-shift-table",
            "section": "4",
            "title": f"Where Senegal's comparative advantage moved, {DECADE_AGO_COMPLETE} to {LATEST_COMPLETE} (and {LATEST})",
            "type": "table",
            "units": "RCA index and % of Senegal's goods exports",
            "data": {
                "columns": ["HS chapter", f"RCA {DECADE_AGO_COMPLETE}", f"RCA {LATEST_COMPLETE}", f"RCA {LATEST}", f"Export share {LATEST_COMPLETE} (%)", f"Direction {DECADE_AGO_COMPLETE} to {LATEST_COMPLETE}"],
                "rows": tbl,
            },
            "sources": srcs_rca,
            "note": (
                f"{RCA_FORMULA} Lists every chapter with RCA above 1 in {DECADE_AGO_COMPLETE}, {LATEST_COMPLETE} or {LATEST} that reached at least "
                f"{100 * MIN_SHARE_SHIFT:.1f}% of Senegal's exports in one of those years ({len(chapters) - len(tbl)} niche chapters left out). "
                f"Direction: Rising if RCA grew by a quarter or more, Falling if it lost a fifth or more, otherwise Stable. "
                f"New advantage and Advantage lost mark crossings of the 1 line. {NOTE_LATEST}"
                + plain_label_notes([r[0] for r in tbl], LATEST_COMPLETE)
            ),
            "takeaway": (
                f"Senegal had {n13} chapters above 1 in {DECADE_AGO_COMPLETE} and {n23} in {LATEST_COMPLETE}, covering {100 * share23:.0f}% of its exports. "
                + (f"New advantages: {', '.join(new_adv)}. " if new_adv else "")
                + (f"Lost: {', '.join(lost_adv)}." if lost_adv else "No advantage was lost.")
            ),
            "rubric_rows": ["4.2"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ top 5 (Problem Set 1, Q1 method)
    top5 = s24.sort_values("rca", ascending=False).head(5)
    s14 = pick(rca_all, FOCUS, DECADE_AGO)
    rows5 = []
    res5 = []
    for i, (k, row) in enumerate(top5.iterrows(), start=1):
        rk = rca_rank(rca_all, LATEST, k, FOCUS, economies, ssa)
        rows5.append(
            [
                i,
                short_label(k, pg),
                rca_round(row["rca"]),
                rca_round(float(s23["rca"].get(k, 0.0))),
                rca_round(float(s14["rca"].get(k, 0.0))),
                r1(100 * row["share"]),
                rank_text(rk, "global"),
                rank_text(rk, "regional"),
            ]
        )
        res5.append({"rank": i, "hs2": k, "label": short_label(k, pg), "rca_latest": rca_round(row["rca"]), "rca_latest_complete": rca_round(float(s23["rca"].get(k, 0.0))), "rca_decade_ago": rca_round(float(s14["rca"].get(k, 0.0))), "share_pct": r1(100 * row["share"]), **rk})
    results["top5_latest"] = res5
    top5_share = float(top5["share"].sum())
    results["top5_latest_share_pct"] = r1(100 * top5_share)
    # also the top 5 of the latest complete year, for the text
    top5c = s23.sort_values("rca", ascending=False).head(5)
    results["top5_latest_complete"] = [{"hs2": k, "label": short_label(k, pg), "rca": rca_round(v["rca"]), "share_pct": r1(100 * v["share"])} for k, v in top5c.iterrows()]
    primary5 = [r for r in res5 if grp[r["hs2"]] in PRIMARY_GROUPS or r["hs2"] == "28"]  # HS 28 is phosphoric acid made from local phosphate rock
    niche5 = [r for r in res5 if r not in primary5]
    biggest = max(res5, key=lambda r: r["share_pct"])
    primary_txt = ", ".join(r["label"] for r in primary5)
    niche_txt = ", ".join("{} at {}% of exports".format(r["label"], r["share_pct"]) for r in niche5)
    niche_lead = "The other one is a niche: " if len(niche5) == 1 else "The others are niches: "
    top5_takeaway = (
        f"{num_word(len(primary5)).capitalize()} of Senegal's five strongest RCAs in {LATEST} rest on natural resources or farmland ({primary_txt}). "
        + (f"{niche_lead}{niche_txt}. " if niche5 else "")
        + f"The largest of the five, {biggest['label']}, ranks {rank_text(biggest, 'global')} economies worldwide and {rank_text(biggest, 'regional')} in Sub-Saharan Africa."
    )
    results["top5_primary_count"] = len(primary5)
    results["top5_niche"] = niche5
    write_chart(
        {
            "id": "s4-top5-rca",
            "section": "4",
            "title": f"Senegal's top five industries by RCA, {LATEST} (Problem Set 1 method)",
            "type": "table",
            "units": "RCA index, % of exports, and rank (1 = highest RCA)",
            "data": {
                "columns": ["Rank", "HS chapter", f"RCA {LATEST}", f"RCA {LATEST_COMPLETE}", f"RCA {DECADE_AGO}", f"Share of exports {LATEST} (%)", f"World rank {LATEST}", f"Sub-Saharan Africa rank {LATEST}"],
                "rows": rows5,
            },
            "sources": srcs_rca + [src_regions()],
            "note": (
                f"{RCA_FORMULA} Ranked as in Problem Set 1, Q1: compute RCA for every HS2 chapter and keep the five highest. "
                f"Ranks compare Senegal's RCA in that chapter with every World Bank economy that exported anything in {LATEST}, "
                f"{n_econ_latest} economies (RCA counted as 0 if the economy does not export the chapter). "
                f"The {n_dropped_latest} other BACI exporter codes, territories and unspecified areas that are not World Bank economies, are left out. "
                f"Sub-Saharan Africa follows the World Bank region list. "
                f"Together the five chapters are {100 * top5_share:.0f}% of Senegal's {LATEST} exports. {NOTE_LATEST}"
                + plain_label_notes([r[1] for r in rows5], LATEST)
            ),
            "takeaway": top5_takeaway,
            "rubric_rows": ["4.1", "4.2"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ top 5 for each peer (latest complete year)
    rows_p = []
    res_p = {}
    for c in default:
        d = pick(rca_all, c, LATEST_COMPLETE).sort_values("rca", ascending=False).head(5)
        res_p[c] = []
        for i, (k, row) in enumerate(d.iterrows(), start=1):
            rows_p.append([names[c], i, short_label(k, pg), rca_round(row["rca"]), r1(100 * row["share"])])
            res_p[c].append({"rank": i, "hs2": k, "label": short_label(k, pg), "rca": rca_round(row["rca"]), "share_pct": r1(100 * row["share"])})
    results["top5_peers"] = res_p
    write_chart(
        {
            "id": "s4-top5-peers",
            "section": "4",
            "title": f"Top five industries by RCA, Senegal and peers, {LATEST_COMPLETE}",
            "type": "table",
            "units": "RCA index and % of each country's goods exports",
            "data": {"columns": ["Country", "Rank", "HS chapter", f"RCA {LATEST_COMPLETE}", f"Share of exports {LATEST_COMPLETE} (%)"], "rows": rows_p},
            "sources": srcs_rca,
            "note": (
                f"{RCA_FORMULA} Same Problem Set 1 method applied to each country in {LATEST_COMPLETE}, the latest complete BACI year. "
                f"A very high RCA on a small share means a niche product, so read the two columns together."
                + plain_label_notes([r[2] for r in rows_p], LATEST_COMPLETE)
            ),
            "takeaway": (
                f"Senegal's top five in {LATEST_COMPLETE} span {len({grp[r['hs2']] for r in res_p[FOCUS]})} broad groups ({', '.join(sorted({grp[r['hs2']] for r in res_p[FOCUS]}))}), "
                f"a wider base than its peers: " + ", ".join(f"{names[c]} tops out in {res_p[c][0]['label']} (RCA {res_p[c][0]['rca']:.0f})" for c in default if c != FOCUS) + "."
            ),
            "rubric_rows": ["4.1"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ what sits inside Senegal's main chapters (HS4 detail table)
    h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
    h4 = h4[(h4["exporter_iso3"] == FOCUS) & (h4["year"] == LATEST_COMPLETE)].copy()
    h4["hs2"] = h4["hs2"].astype(str).str.zfill(2)
    h4["hs4"] = h4["hs4"].astype(str).str.zfill(4)
    sen_total_h4 = float(h4["export_value_kusd"].sum())
    detail_chapters = [k for k in dict.fromkeys(list(top5c.index) + list(sen_big.index) + [k for k in top5.index] + ["26", "12"])]
    detail_chapters = [k for k in detail_chapters if k in s23.index][:10]
    # Heading names: the official HS 2002 names in data/clean/hs_names.csv, shortened with section 3's rule (the part
    # covering the heading's largest six-digit line in Senegal's exports this year is kept). The typed dictionary this
    # replaced is described in common.py (fix F-20261126-12).
    namer = HeadingNamer(LATEST_COMPLETE)
    acid_name = namer.short_name(PHOSPHORIC_ACID_HS4)
    if "phosphoric acid" not in acid_name.lower():
        raise ValueError(f"HS {PHOSPHORIC_ACID_HS4} is named {acid_name!r} in data/clean/hs_names.csv, not phosphoric acid: check the code")
    rows_d = []
    res_d = []
    for k in detail_chapters:
        ch = h4[h4["hs2"] == k].sort_values("export_value_kusd", ascending=False)
        ch_total = float(ch["export_value_kusd"].sum())
        lead = ch.iloc[0]
        code = lead["hs4"]
        lead_kusd = float(lead["export_value_kusd"])
        # The HS6 file that picks the six-digit line must agree with the HS4 file that gives the shares (same BACI cleaner).
        hs6_total = namer.heading_total_kusd(code)
        if abs(hs6_total - lead_kusd) > 1e-6 * lead_kusd:
            raise ValueError(f"HS {code} in {LATEST_COMPLETE}: trade_sen_hs6 sums to {hs6_total} kUSD, trade_world_hs4 has {lead_kusd}")
        name = namer.short_name(code)  # the official name shortened by section 3's rule, for the official-name column
        plain = namer.plain_name(code)  # the plain short name for the label, checked against the data (DF9)
        lead6, lead6_share = namer.lead_line(code)
        rows_d.append(
            [
                short_label(k, pg),
                rca_round(float(s23["rca"].get(k, 0.0))),
                r1(100 * ch_total / sen_total_h4),
                f"HS {code} {plain}",
                name,
                r1(100 * lead_kusd / ch_total),
            ]
        )
        res_d.append(
            {
                "hs2": k,
                "label": short_label(k, pg),
                "lead_hs4": code,
                "lead_short_name": plain,
                "lead_name": name,
                "lead_name_official": namer.full_name(code),
                "lead_hs6": lead6,
                "lead_hs6_description": namer.hs6_description(lead6),
                "lead_hs6_share_of_heading_pct": r1(lead6_share),
                "lead_share_of_chapter_pct": r1(100 * lead_kusd / ch_total),
                "chapter_share_pct": r1(100 * ch_total / sen_total_h4),
            }
        )
    results["chapter_detail"] = res_d
    # How much of the whole chemicals group is phosphoric acid (takeaway 4.1). HS 28 is almost all phosphoric acid,
    # but the group also holds fertilisers, cosmetics and other chapters, so the group share is smaller.
    chem_hs2 = {k for k, g in grp.items() if g == "Chemicals"}
    chem_kusd = float(h4[h4["hs2"].isin(chem_hs2)]["export_value_kusd"].sum())
    acid_kusd = float(h4[h4["hs4"] == PHOSPHORIC_ACID_HS4]["export_value_kusd"].sum())
    results["chemicals_split"] = {
        "year": LATEST_COMPLETE,
        "chemicals_share_of_exports_pct": r1(100 * chem_kusd / sen_total_h4),
        "phosphoric_acid_share_of_exports_pct": r1(100 * acid_kusd / sen_total_h4),
        "phosphoric_acid_share_of_chemicals_pct": r1(100 * acid_kusd / chem_kusd),
    }
    primary_d = [d for d in res_d if grp[d["hs2"]] in PRIMARY_GROUPS or d["hs2"] == "28"][:5]
    manuf_d = [d for d in res_d if grp[d["hs2"]] == "Manufacturing"]

    def heading_ref(d: dict) -> str:
        """'HS 0303 (Frozen fish)': the code and the plain short name (the official name is in the table's own column)."""
        return f"HS {d['lead_hs4']} ({d['lead_short_name']})"

    chapter_labels_d = [r[0] for r in rows_d]
    write_chart(
        {
            "id": "s4-chapter-detail",
            "section": "4",
            "title": f"What is inside Senegal's main RCA chapters, {LATEST_COMPLETE}",
            "type": "table",
            "units": "RCA index and % shares",
            "data": {
                "columns": [
                    "HS chapter",
                    f"RCA {LATEST_COMPLETE}",
                    "Chapter share of Senegal's exports (%)",
                    "Leading 4-digit heading (our short name)",
                    "Official HS 2002 name of the heading (shortened as the note explains)",
                    "Heading's share of the chapter (%)",
                ],
                "rows": rows_d,
            },
            "sources": srcs_rca + [src_hs_names()],
            "note": (
                "For each chapter in Senegal's top five by RCA or by export weight, the four-digit HS 2002 heading with the largest export value and its weight inside the chapter, from the BACI HS4 file. "
                "Heading short names are ours, each checked word by word against the official HS 2002 heading name (UN Comtrade's list) and the description of "
                f"Senegal's largest six-digit line under the heading in {LATEST_COMPLETE}. The official name is in the next column, shortened as section 3's product tables "
                "shorten it: of several semicolon-separated parts the one covering that six-digit line, with parentheses and trailing qualifiers dropped. "
                "This is what the chapter-level RCA actually stands for: chapter 28, for example, is almost entirely phosphoric acid, not a broad chemicals industry."
                + "".join(
                    f" Within HS {d['lead_hs4']}, the manufacturing niche, Senegal's largest six-digit line in {LATEST_COMPLETE} is HS {d['lead_hs6']} ({d['lead_hs6_description']})."
                    for d in manuf_d
                    if d["hs2"] != HAIRPIECES_HS2
                )
                + plain_label_notes(chapter_labels_d, LATEST_COMPLETE)
            ),
            "takeaway": (
                "Each chapter-level advantage is really one or two products (the table names every heading). "
                + " ".join(f"{heading_ref(d)} is {d['lead_share_of_chapter_pct']:.0f}% of {d['label']}." for d in primary_d)
                + " "
                + " ".join(
                    f"The manufacturing entry, {d['label']}, is {d['lead_share_of_chapter_pct']:.0f}% {heading_ref(d)}, a niche at {d['chapter_share_pct']}% of exports."
                    for d in manuf_d
                )
            ),
            "rubric_rows": ["4.1", "4.4"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ fuels effect (with vs without HS 27), latest year
    nf24 = pick(rca_nf, FOCUS, LATEST)
    top_nf = s24[s24.index != FUEL_HS2].sort_values("share", ascending=False).head(10).index.tolist()
    labels_nf = [short_label(k, pg) for k in top_nf]
    with_f = [rca_round(float(s24["rca"].get(k, 0.0))) for k in top_nf]
    without_f = [rca_round(float(nf24["rca"].get(k, 0.0))) for k in top_nf]
    f24 = float(factor.loc[LATEST])
    f23 = float(factor.loc[LATEST_COMPLETE])
    write_chart(
        {
            "id": "s4-rca-fuels-effect",
            "section": "4",
            "title": f"Oil in the denominator: Senegal's non-fuel RCA with and without HS 27, {LATEST}",
            "type": "bar",
            "x_label": "HS 2002 chapter (Senegal's ten largest non-fuel export chapters)",
            "y_label": "Balassa RCA index (1 = same share as the world)",
            "units": "RCA index",
            "data": {
                "series": [
                    series("All products in the denominator", None, labels_nf, with_f),
                    series("Fuels (HS 27) removed from Senegal's and the world's totals", None, labels_nf, without_f),
                ]
            },
            "sources": srcs_rca,
            "note": (
                f"{RCA_FORMULA} Removing fuels drops HS 27 from Senegal's total and from the world total. For every non-fuel chapter the two bars differ by the same factor, "
                f"(1 - Senegal's fuel share) / (1 - world fuel share) = {f24:.2f} in {LATEST} and {f23:.2f} in {LATEST_COMPLETE}. "
                f"Fuels were {100 * fuel_sen.loc[LATEST, 'share']:.1f}% of Senegal's {LATEST} exports (crude oil HS 2709 {crude[LATEST]['crude_2709_share_pct']}%, refined products HS 2710 {crude[LATEST]['refined_2710_share_pct']}%) "
                f"against {100 * fuel_sen.loc[LATEST, 'w_share']:.1f}% for the world. "
                f"Senegal's non-fuel exports (every chapter except HS 27) were {nonfuel_tot.loc[LATEST_COMPLETE] / 1000:,.0f} million US$ in {LATEST_COMPLETE} "
                f"and {nonfuel_tot.loc[LATEST] / 1000:,.0f} million in {LATEST}. {NOTE_LATEST}"
            ),
            "takeaway": (
                f"First oil cut every non-fuel RCA by about {100 * (1 - f24):.0f}% in {LATEST} purely through the denominator, against {100 * (1 - f23):.0f}% in {LATEST_COMPLETE}. "
                f"That is a {results['fuel']['extra_cut_from_oil_pct']:.0f}% mechanical drop with no change in what Senegal's farms, boats or plants actually sell abroad."
            ),
            "rubric_rows": ["4.1", "4.2"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ fuel share of exports (line, peer switcher)
    ser_f = []
    for c in codes + ["SSF"]:
        d = fuel[fuel["iso3"] == c].set_index("year")["share"].reindex(years)
        if d.notna().sum() == 0:
            continue
        label = names.get(c, c) if c != "SSF" else f"Sub-Saharan Africa ({n_ssa_baci} BACI exporters combined)"
        ser_f.append(series(label, c, years, [r1(100 * v) if pd.notna(v) else None for v in d]))
    w = fuel_sen["w_share"].reindex(years)
    # The world line is HS 27 over all BACI exporters' combined exports, an aggregate. The endowment table's World cell
    # for the fuel share is a median across economies, so both labels say which they are (grade report, smaller items).
    ser_f.append(series("World (all BACI exporters combined)", "WLD", years, [r1(100 * v) for v in w]))
    # Points where a switcher country exported goods but no fuels: drawn as 0, listed in the results for the record.
    zero_pts = fuel[fuel["iso3"].isin(codes + ["SSF"]) & (fuel["share"] == 0)].sort_values(["iso3", "year"])
    results["fuel"]["zero_fuel_points"] = [[str(r.iso3), int(r.year)] for r in zero_pts.itertuples()]
    write_chart(
        {
            "id": "s4-fuel-share",
            "section": "4",
            "title": f"Fuels (HS 27) as a share of goods exports, {START_YEAR} to {LATEST}",
            "type": "line",
            "x_label": "Year",
            "y_label": "HS 27 exports / total goods exports, %",
            "units": "percent of goods exports",
            "peer_switcher": True,
            "data": {"series": ser_f},
            "sources": srcs_rca,
            "note": (
                f"Before {LATEST} Senegal's fuel exports were refined products from the Dakar refinery (HS 2710), made from imported crude, plus small amounts of crude. "
                f"In {LATEST} crude oil (HS 2709) reached {crude[LATEST]['crude_2709_musd']:.0f} million US$ from {crude[LATEST_COMPLETE]['crude_2709_musd']:.0f} million in {LATEST_COMPLETE}. "
                f"WDI resource rents stop in {rents_last_year()}, so this share is the trade-based resource indicator for later years. "
                f"Shares are rounded to one decimal, so 0 means fuels were absent or under 0.05% of the economy's exports that year "
                f"({len(zero_pts)} points among the countries in the switcher had no fuel exports at all). "
                f"A gap means the economy has no exports in BACI that year. "
                f"The World line is an aggregate, HS 27 over the combined exports of every BACI exporter, not a median across economies "
                f"(the endowment scorecard's World cell for the fuel share is the median, so the two differ). {NOTE_LATEST}"
            ),
            "takeaway": (
                f"Fuels went from {fuel_sen.loc[LATEST_COMPLETE, 'share'] * 100:.0f}% of Senegal's exports in {LATEST_COMPLETE} to {fuel_sen.loc[LATEST, 'share'] * 100:.0f}% in {LATEST}, "
                f"far above the world's {fuel_sen.loc[LATEST, 'w_share'] * 100:.0f}%, and the first year Senegal exported more crude than it refined for others."
                if crude[LATEST]["crude_2709_share_pct"] > crude[LATEST]["refined_2710_share_pct"]
                else f"Fuels went from {fuel_sen.loc[LATEST_COMPLETE, 'share'] * 100:.0f}% of Senegal's exports in {LATEST_COMPLETE} to {fuel_sen.loc[LATEST, 'share'] * 100:.0f}% in {LATEST}, "
                f"far above the world's {fuel_sen.loc[LATEST, 'w_share'] * 100:.0f}%, with crude oil now almost as large as the refinery's products."
            ),
            "rubric_rows": ["4.3", "4.2"],
            "script": SCRIPT,
        }
    )
    results["fuel"]["peer_share_pct_latest_complete"] = {c: r1(100 * float(fuel[(fuel["iso3"] == c) & (fuel["year"] == LATEST_COMPLETE)]["share"].iloc[0])) for c in default if not fuel[(fuel["iso3"] == c) & (fuel["year"] == LATEST_COMPLETE)].empty}

    # ------------------------------------------------------------------ peers: RCA above 1 counts and manufacturing RCA for the text
    results["peers_latest_complete"] = {}
    for c in default:
        d = pick(rca_all, c, LATEST_COMPLETE)
        g = g_latest[g_latest["iso3"] == c].set_index("broad_group")["rca"]
        results["peers_latest_complete"][c] = {
            "name": names[c],
            "chapters_above_1": int((d["rca"] > 1).sum()),
            "manufacturing_rca": rca_round(g.get("Manufacturing", 0.0)),
            "fish_rca": rca_round(g.get("Fish", 0.0)),
            "fuels_mining_rca": rca_round(g.get("Fuels and mining", 0.0)),
            "agri_rca": rca_round(g.get("Agriculture and food", 0.0)),
            "chem_rca": rca_round(g.get("Chemicals", 0.0)),
        }
    # Senegal: RCA of labour-intensive manufacturing chapters (apparel 61-62, footwear 64) for the H-O verdict
    lab = ["61", "62", "64"]
    results["sen_labour_intensive_rca"] = {k: rca_round(float(s23["rca"].get(k, 0.0))) for k in lab}
    results["sen_labour_intensive_share_pct"] = r1(100 * float(sum(s23["share"].get(k, 0.0) for k in lab)))
    results["ssa_in_baci"] = int(n_ssa_baci)
    results["n_economies_latest"] = int(rca_all[(rca_all["year"] == LATEST) & (rca_all["iso3"].isin(economies))]["iso3"].nunique())
    assert results["n_economies_latest"] == n_econ_latest, "the rank note's N differs from the ranked set"
    results["n_baci_codes_not_wb_latest"] = int(n_dropped_latest)

    save_results("rca", results)

    # Console summary for the progress file
    print("Senegal fuel share %:", {y: results["fuel"]["sen_share_pct"][y] for y in (DECADE_AGO_COMPLETE, LATEST_COMPLETE, LATEST)})
    print("Denominator factor:", {y: results["fuel"]["denominator_factor"][y] for y in (LATEST_COMPLETE, LATEST)})
    print("Top 5 latest:", [(r["label"], r["rca_latest"], r["share_pct"], r["global"], r["global_n"], r["regional"], r["regional_n"]) for r in res5])
    print("Top 5 latest complete:", [(r["label"], r["rca"], r["share_pct"]) for r in results["top5_latest_complete"]])
    print("RCA>1:", results["rca_above_1"])
    print("Broad groups latest complete:", results["broad_group_rca"][str(LATEST_COMPLETE)][FOCUS])
    print("Trend:", results["trend_direction"])
    print("Peers:", results["peers_latest_complete"])
    print("Heatmap rows:", row_labels)
    print("World group:", results["n_economies_latest"], "economies in", LATEST, "/", results["n_baci_codes_not_wb_latest"], "BACI codes not World Bank economies")
    print("Zero fuel points (switcher):", results["fuel"]["zero_fuel_points"])
    print("Shift table:")
    for r in tbl:
        print("  ", r)


if __name__ == "__main__":
    main()
