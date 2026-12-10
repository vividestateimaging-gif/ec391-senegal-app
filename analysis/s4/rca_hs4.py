"""Section 4, part 1b: Balassa RCA one level down, at the HS 2002 four-digit heading (Gate 3, G3.16).

The chapter tables in rca.py follow Problem Set 1 at the HS 2 level, where a "product" is a chapter that can bundle
unrelated goods (chapter 25 holds salt, cement and phosphates, chapter 28 every inorganic chemical). This script repeats
the top five and the decade shift at the heading level, where each row is one industry (phosphoric acid, groundnuts,
titanium ores). The chapter heatmap and tables stay for the peer comparison and the world ranks, because the clean HS 4
file covers Senegal and the 14 other West African economies in config/peers.json only, not every BACI exporter.

Inputs (data/clean/ and config/ only):
  trade_world_hs4.parquet            exports by exporter x HS4 x year for the 15 economies in config/peers.json, plus
                                     world rows by HS4 (built from the BACI HS6 file by the T1.2 cleaner)
  trade_world_hs4_world_totals.csv   the world rows (cross-check)
  trade_world_hs2.parquet            cross-check: every HS 4 total must equal the HS 2 total rca.py ranks on
  trade_sen_hs6.parquet, hs_names.csv  heading names through common.HeadingNamer: the plain short name for the label
                                     (checked against the data, DF9) and the official name for the next column
  config/peers.json, config/product_groups.csv
  analysis/s4/results/rca.json       the chapter table's manufacturing niche (the hairpieces chapter), written by rca.py

Outputs: charts/s4-top5-rca-hs4.json, charts/s4-rca-shift-hs4.json, analysis/s4/results/rca_hs4.json.

Run: .venv/bin/python analysis/s4/rca_hs4.py   (after rca.py)
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from common import (
    BACI_LATEST,
    BACI_LATEST_COMPLETE,
    CLEAN,
    FOCUS,
    HAIRPIECES_HS4,
    OUT,
    HeadingNamer,
    NOTE_LATEST,
    RCA_FORMULA,
    START_YEAR,
    country_names,
    hairpieces_sentence,
    load_peers,
    load_product_groups,
    num_word,
    plain_label_notes,
    r1,
    rca_round,
    save_results,
    short_label,
    src_baci,
    src_baci_page,
    src_hs_names,
    write_chart,
)
from rca import FALL_FACTOR, PRIMARY_GROUPS, RISE_FACTOR, balassa, direction  # one RCA formula and one direction rule for both levels

SCRIPT = "analysis/s4/rca_hs4.py"
LATEST = BACI_LATEST
LATEST_COMPLETE = BACI_LATEST_COMPLETE
DECADE_AGO = LATEST - 10
DECADE_AGO_COMPLETE = LATEST_COMPLETE - 10
MIN_SHARE_TOP5 = 0.01  # top five: headings that are at least 1% of Senegal's exports, so every row is an industry
MIN_SHARE_SHIFT = 0.01  # shift table: headings that reached 1% of exports in one of the three years shown
NAME_LIST_MAX = 3  # how many headings a takeaway names before "and k more in the table"
PHOSPHORIC_ACID_HS2 = "28"  # rca.py counts chapter 28 (phosphoric acid from local phosphate rock) with the primary groups


# ----------------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------------
def load_hs4() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Exporter x HS4 x year rows and world x HS4 x year rows, cross-checked against the world csv and the HS 2 file."""
    h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
    h4 = h4[h4["year"] >= START_YEAR].copy()
    h4["hs4"] = h4["hs4"].astype(str).str.zfill(4)
    h4["hs2"] = h4["hs2"].astype(str).str.zfill(2)
    assert (h4["hs4"].str[:2] == h4["hs2"]).all(), "an hs4 code does not start with its hs2 chapter"
    world = h4[h4["is_world_total"]][["year", "hs4", "export_value_kusd"]].rename(columns={"export_value_kusd": "w_k"})
    ctry = h4[~h4["is_world_total"]][["year", "exporter_iso3", "hs4", "export_value_kusd"]].rename(
        columns={"exporter_iso3": "iso3", "export_value_kusd": "x_k"}
    )
    assert (ctry["x_k"] > 0).all(), "the clean HS 4 file should list positive flows only"
    # The world csv equals the parquet world rows (T1.2 wrote both).
    wt = pd.read_csv(CLEAN / "trade_world_hs4_world_totals.csv", dtype={"hs2": str, "hs4": str})
    wt = wt[wt["year"] >= START_YEAR].copy()
    wt["hs4"] = wt["hs4"].str.zfill(4)
    chk = world.merge(wt[["year", "hs4", "export_value_kusd"]], on=["year", "hs4"], how="outer", indicator=True)
    assert (chk["_merge"] == "both").all(), "world rows differ between the HS 4 parquet and csv"
    assert np.allclose(chk["w_k"], chk["export_value_kusd"]), "world totals csv differs from the parquet world rows"
    # Every exporter-year total and every world total at HS 4 equals the HS 2 total rca.py uses (same BACI cleaner),
    # so the shares in both tables have the same denominator.
    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[h2["year"] >= START_YEAR]
    t2 = h2[~h2["is_world_total"]].groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
    t4 = ctry.groupby(["iso3", "year"])["x_k"].sum()
    t4.index.names = ["exporter_iso3", "year"]
    both = pd.concat([t4.rename("hs4"), t2.reindex(t4.index).rename("hs2")], axis=1)
    rel = ((both["hs4"] - both["hs2"]).abs() / both["hs2"]).max()
    assert rel < 1e-6, f"HS 4 exporter totals differ from the HS 2 totals by {rel:.2e}"
    w2 = h2[h2["is_world_total"]].groupby("year")["export_value_kusd"].sum()
    w4 = world.groupby("year")["w_k"].sum()
    assert np.allclose(w4, w2.reindex(w4.index)), "HS 4 world totals differ from the HS 2 world totals"
    return ctry, world


# Names on the page, in the labels and in the takeaways are the plain short names of common.HS4_SHORT_NAMES, read
# through HeadingNamer.plain_name, which checks each against the official name and the lead six-digit line (DF9). The
# "takeaway name" rule this replaces (fix F-20261129-7) cut the lead line's description at its first colon or comma,
# which gave "False beards" for HS 6704, "Metals" for gold and "Oils" for crude oil.


def and_list(items: list[str]) -> str:
    if not items:
        return "none"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def short_list(items: list[str]) -> str:
    """Up to NAME_LIST_MAX names, then 'and k more in the table' (takeaways are capped at 600 characters)."""
    if len(items) <= NAME_LIST_MAX:
        return and_list(items)
    return ", ".join(items[:NAME_LIST_MAX]) + f" and {len(items) - NAME_LIST_MAX} more in the table"


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
def main() -> None:
    peers = load_peers()
    names = country_names(peers)
    pg = load_product_groups()
    grp = dict(zip(pg["hs2"], pg["broad_group"]))
    ctry, world = load_hs4()

    # The HS 4 file holds the economies of config/peers.json: Senegal and the 14 other West African economies, which
    # were the 15 ECOWAS members of 2024 (three left in January 2025, recorded as ecowas_exit in the config).
    file_countries = sorted(peers["countries"])
    ecowas_2024 = {c for c, v in peers["countries"].items() if "ECOWAS" in v["blocs"] or v.get("ecowas_exit")}
    assert ecowas_2024 == set(file_countries), "config/peers.json countries are no longer the ECOWAS members of 2024: reword the notes"
    for y in (DECADE_AGO_COMPLETE, DECADE_AGO, LATEST_COMPLETE, LATEST):
        found = sorted(set(ctry.loc[ctry["year"] == y, "iso3"]))
        assert found == file_countries, f"{y}: the HS 4 file holds {found}, not the {len(file_countries)} economies of config/peers.json"
    n_file = len(file_countries)
    group_txt = f"the {n_file} West African economies in our HS 4 data (the ECOWAS members of {LATEST})"

    rca4 = balassa(ctry, world, key="hs4")
    assert rca4["w_k"].notna().all(), "a heading Senegal or a peer exports has no world row"

    def pick(iso3: str, year: int) -> pd.DataFrame:
        return rca4[(rca4["iso3"] == iso3) & (rca4["year"] == year)].set_index("hs4")

    def file_rank(hs4: str, year: int) -> tuple[int, int]:
        """Senegal's rank on RCA in `hs4` among the file's exporters that year (1 = highest, RCA 0 if not exported)."""
        yr = rca4[rca4["year"] == year]
        vals = yr[yr["hs4"] == hs4].set_index("iso3")["rca"].reindex(file_countries).fillna(0.0)
        return int(vals.rank(ascending=False, method="min")[FOCUS]), int(len(vals))

    def is_primary(hs4: str) -> bool:
        """Same rule as the chapter table: a primary group chapter, or chapter 28 (phosphoric acid from local rock)."""
        return grp[hs4[:2]] in PRIMARY_GROUPS or hs4[:2] == PHOSPHORIC_ACID_HS2

    s13 = pick(FOCUS, DECADE_AGO_COMPLETE)
    s14 = pick(FOCUS, DECADE_AGO)
    s23 = pick(FOCUS, LATEST_COMPLETE)
    s24 = pick(FOCUS, LATEST)
    srcs = [src_baci(), src_baci_page(), src_hs_names()]
    naming_txt = (
        "Short names are ours, checked word by word against the official HS 2002 heading name (UN Comtrade's list, in the "
        "next column) and Senegal's largest six-digit line under the heading."
    )
    official_col = "Official HS 2002 name (shortened as in section 3's product tables)"
    results: dict = {
        "years": {"start": START_YEAR, "latest": LATEST, "latest_complete": LATEST_COMPLETE, "decade_ago": DECADE_AGO, "decade_ago_complete": DECADE_AGO_COMPLETE},
        "file_exporters": file_countries,
        "n_file_exporters": n_file,
        "min_share_top5_pct": 100 * MIN_SHARE_TOP5,
        "min_share_shift_pct": 100 * MIN_SHARE_SHIFT,
    }

    # ------------------------------------------------------------------ top five (Problem Set 1 method, one level down)
    namer24 = HeadingNamer(LATEST)
    strict = s24.sort_values("rca", ascending=False)  # the Problem Set 1 ordering: RCA alone
    strict_pos = {k: i for i, k in enumerate(strict.index, start=1)}
    top5 = strict[strict["share"] >= MIN_SHARE_TOP5].head(5)
    cut = strict.index.get_loc(top5.index[-1])
    skipped = [k for k in strict.index[:cut] if float(strict.loc[k, "share"]) < MIN_SHARE_TOP5]

    def heading_name(namer: HeadingNamer, code: str, frame: pd.DataFrame) -> str:
        # The HS6 file that picks the six-digit line must agree with the HS4 file that gives the RCA (same BACI cleaner).
        hs6_total = namer.heading_total_kusd(code)
        hs4_total = float(frame["x_k"].get(code, 0.0))
        if abs(hs6_total - hs4_total) > 1e-6 * max(hs4_total, 1.0):
            raise ValueError(f"HS {code} in {namer.year}: trade_sen_hs6 sums to {hs6_total} kUSD, trade_world_hs4 has {hs4_total}")
        return namer.short_name(code)

    rows5 = []
    res5 = []
    for i, (k, row) in enumerate(top5.iterrows(), start=1):
        name = heading_name(namer24, k, s24)  # the official name shortened by section 3's rule (official-name column)
        plain = namer24.plain_name(k)  # the plain short name for the label, checked against the data (DF9)
        rk, rn = file_rank(k, LATEST)
        rows5.append(
            [
                i,
                f"HS {k} {plain}",
                name,
                short_label(k[:2], pg),
                rca_round(row["rca"]),
                rca_round(float(s23["rca"].get(k, 0.0))),
                rca_round(float(s14["rca"].get(k, 0.0))),
                r1(100 * row["share"]),
                f"{rk} of {rn}",
            ]
        )
        res5.append(
            {
                "rank": i,
                "hs4": k,
                "short_name": plain,
                "name": name,
                "name_official": namer24.full_name(k),
                "hs2": k[:2],
                "chapter_label": short_label(k[:2], pg),
                "rca_latest": rca_round(row["rca"]),
                "rca_latest_complete": rca_round(float(s23["rca"].get(k, 0.0))),
                "rca_decade_ago": rca_round(float(s14["rca"].get(k, 0.0))),
                "share_pct": r1(100 * row["share"]),
                "position_on_rca_alone": strict_pos[k],
                "file_rank": rk,
                "file_rank_n": rn,
                "primary": is_primary(k),
            }
        )
    top5_share = float(top5["share"].sum())
    skipped_res = [
        {"hs4": k, "short_name": namer24.plain_name(k), "name": heading_name(namer24, k, s24), "rca": rca_round(strict.loc[k, "rca"]), "share_pct": r1(100 * float(strict.loc[k, "share"])), "position_on_rca_alone": strict_pos[k]}
        for k in skipped
    ]
    strict5 = [{"hs4": k, "short_name": namer24.plain_name(k), "name": heading_name(namer24, k, s24), "rca": rca_round(v["rca"]), "share_pct": r1(100 * float(v["share"]))} for k, v in strict.head(5).iterrows()]
    # The hairpieces chapter leads the chapter table (D13). Its heading comes from rca.py's results, never typed here.
    R = json.loads((OUT / "results" / "rca.json").read_text(encoding="utf-8"))
    niche_hs2 = [n["hs2"] for n in R.get("top5_niche", [])]
    niche = None
    for d in R["chapter_detail"]:
        if d["hs2"] in niche_hs2:
            k = d["lead_hs4"]
            niche = {
                "hs2": d["hs2"],
                "chapter_label": d["label"],
                "hs4": k,
                "short_name": namer24.plain_name(k),
                "name": heading_name(namer24, k, s24),
                "rca": rca_round(float(s24["rca"].get(k, 0.0))),
                "share_pct": r1(100 * float(s24["share"].get(k, 0.0))),
                "position_on_rca_alone": strict_pos.get(k),
            }
            break
    results["top5"] = res5
    results["top5_share_pct"] = r1(100 * top5_share)
    results["strict_top5"] = strict5
    results["skipped_above_floor"] = skipped_res
    results["chapter_niche_heading"] = niche
    n_primary = sum(1 for r in res5 if r["primary"])
    results["top5_primary_count"] = n_primary

    def ordinal(n: int) -> str:
        suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
        return f"{n}{suffix}"

    # A heading named only in the note (skipped under the floor) gets its official name there, since it has no table row.
    skipped_txt = and_list([f"HS {s['hs4']} {s['short_name']} (officially '{s['name']}', RCA {s['rca']:g}, {s['share_pct']}% of exports)" for s in skipped_res])
    top5_names_txt = and_list([f"HS {r['hs4']} {r['short_name']} (RCA {r['rca_latest']:.0f})" for r in res5])
    top5_takeaway = (
        f"At the heading level Senegal's five strongest industries in {LATEST} are {top5_names_txt}, together {100 * top5_share:.0f}% of its exports. "
        + (
            f"All five rest on natural resources or farmland. "
            if n_primary == len(res5)
            else f"{num_word(n_primary).capitalize()} of the five rest on natural resources or farmland. "
        )
        + (
            f"The {niche['short_name'].lower()} heading HS {niche['hs4']}, which leads the chapter table through HS {niche['hs2']}, is only {ordinal(niche['position_on_rca_alone'])} on RCA alone at HS 4 (RCA {niche['rca']:g}, {niche['share_pct']}% of exports)."
            if niche and niche["position_on_rca_alone"]
            else ""
        )
    )
    # The takeaway names the niche heading, so its official name goes in this note too (DF8).
    niche_note = " " + hairpieces_sentence(LATEST, level="heading") if niche and niche["hs4"] == HAIRPIECES_HS4 else ""
    write_chart(
        {
            "id": "s4-top5-rca-hs4",
            "section": "4",
            "title": f"Senegal's top five industries by RCA at the HS 4 heading level, {LATEST}",
            "subtitle": "The Problem Set 1 method one level below the chapter: each row is one industry, not a bundle of goods.",
            "type": "table",
            "units": "RCA index, % of exports, and rank (1 = highest RCA)",
            "data": {
                "columns": [
                    "Rank",
                    "HS 4 heading (our short name)",
                    official_col,
                    "HS chapter",
                    f"RCA {LATEST}",
                    f"RCA {LATEST_COMPLETE}",
                    f"RCA {DECADE_AGO}",
                    f"Share of exports {LATEST} (%)",
                    f"Rank among {n_file} West African exporters {LATEST}",
                ],
                "rows": rows5,
            },
            "sources": srcs,
            "note": (
                f"{RCA_FORMULA} The chapter table's method one level down: the five highest RCAs among four-digit headings of at least "
                f"{100 * MIN_SHARE_TOP5:.0f}% of Senegal's {LATEST} exports, so every row is an industry rather than a single tariff line. "
                + (
                    f"On RCA alone {skipped_txt} {'ranks' if len(skipped_res) == 1 else 'rank'} above them but {'is' if len(skipped_res) == 1 else 'are'} under the floor. "
                    if skipped_res
                    else "No heading under the floor ranks above them on RCA alone. "
                )
                + f"Together the five are {100 * top5_share:.1f}% of {LATEST} exports. "
                f"Ranks are among {group_txt}, RCA 0 where an economy does not export the heading, and world and Sub-Saharan ranks are in the chapter table. "
                f"{naming_txt} {LATEST} is the newest and least complete BACI year, so treat its values as provisional." + niche_note
            ),
            "takeaway": top5_takeaway,
            "rubric_rows": ["4.1", "4.2"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ shift table (headings above 1 in any of three years)
    namer23 = HeadingNamer(LATEST_COMPLETE)
    cands = sorted(set(s13[s13["rca"] > 1].index) | set(s23[s23["rca"] > 1].index) | set(s24[s24["rca"] > 1].index))
    tbl = []
    res_shift = []
    moves: dict[str, tuple[float, float]] = {}  # hs4 -> unrounded RCA in DECADE_AGO_COMPLETE and LATEST_COMPLETE, for the takeaway's counts
    for k in cands:
        shares = [float(s["share"].get(k, 0.0)) for s in (s13, s23, s24)]
        if max(shares) < MIN_SHARE_SHIFT:
            continue  # smaller headings (under 1% of exports in all three years) are left out, see the note
        a, b, c = (float(s["rca"].get(k, 0.0)) for s in (s13, s23, s24))
        moves[k] = (a, b)
        name = heading_name(namer23, k, s23)  # the official name shortened by section 3's rule (official-name column)
        plain = namer23.plain_name(k)  # the plain short name for the label, checked against the data (DF9)
        tbl.append([f"HS {k} {plain}", name, short_label(k[:2], pg), rca_round(a), rca_round(b), rca_round(c), r1(100 * shares[1]), direction(a, b)])
        res_shift.append(
            {
                "hs4": k,
                "short_name": plain,
                "name": name,
                "hs2": k[:2],
                "chapter_label": short_label(k[:2], pg),
                "rca_from": rca_round(a),
                "rca_to": rca_round(b),
                "rca_latest": rca_round(c),
                "share_to_pct": r1(100 * shares[1]),
                "share_max_pct": r1(100 * max(shares)),
                "direction": direction(a, b),
            }
        )
    order = sorted(range(len(tbl)), key=lambda i: -(tbl[i][4] or 0))  # column 4 is the RCA of LATEST_COMPLETE
    tbl = [tbl[i] for i in order]
    res_shift = [res_shift[i] for i in order]
    n13, n23, n24 = (int((s["rca"] > 1).sum()) for s in (s13, s23, s24))
    share13, share23, share24 = (float(s.loc[s["rca"] > 1, "share"].sum()) for s in (s13, s23, s24))
    results["rca_above_1"] = {
        str(DECADE_AGO_COMPLETE): {"headings": n13, "export_share_pct": r1(100 * share13)},
        str(LATEST_COMPLETE): {"headings": n23, "export_share_pct": r1(100 * share23)},
        str(LATEST): {"headings": n24, "export_share_pct": r1(100 * share24)},
    }
    results["n_headings_sen_latest_complete"] = int(len(s23))
    results["shift_table"] = res_shift
    results["n_small_left_out"] = int(len(cands) - len(tbl))
    by_dir = {d: [r for r in res_shift if r["direction"] == d] for d in ("New advantage", "Advantage lost", "Rising", "Falling", "Stable")}
    results["by_direction"] = {d: [r["hs4"] for r in rs] for d, rs in by_dir.items()}

    # The takeaway's counts are threshold counts over every row of the table, whatever its label. The label rule tests
    # the crossing of the 1 line first, so a heading that crossed it reads New advantage or Advantage lost and never
    # Rising or Falling, yet it moved too: the new advantages rose from zero or near it and the lost ones fell to near
    # zero. Until Dec 10 2026 this script counted the Rising and Falling labels (8 and 13) for a sentence that says
    # "rose by a quarter or more" and "fell by a fifth or more", which the thresholds put at 10 and 16 (fix F-20261210-1).
    assert (RISE_FACTOR, FALL_FACTOR) == (1.25, 0.8), "the note and the takeaway say a quarter and a fifth: reword them with the factors"
    rose = [r["hs4"] for r in res_shift if moves[r["hs4"]][1] >= RISE_FACTOR * moves[r["hs4"]][0]]
    fell = [r["hs4"] for r in res_shift if moves[r["hs4"]][1] <= FALL_FACTOR * moves[r["hs4"]][0]]
    assert not set(rose) & set(fell), f"headings both rose by a quarter and fell by a fifth (RCA 0 in both years?): {sorted(set(rose) & set(fell))}"
    stable = [r["hs4"] for r in res_shift if r["hs4"] not in rose and r["hs4"] not in fell]
    assert len(rose) + len(fell) + len(stable) == len(tbl), "the three threshold counts do not add up to the table"
    assert set(results["by_direction"]["Rising"]) <= set(rose) and set(results["by_direction"]["Falling"]) <= set(fell), "a Rising or Falling label disagrees with the thresholds"
    new_rose = [k for k in results["by_direction"]["New advantage"] if k in rose]
    lost_fell = [k for k in results["by_direction"]["Advantage lost"] if k in fell]

    def n_of(n: int, word: str) -> str:
        return f"{n} {word}" if n == 1 else f"{n} {word}s"

    def counting(part: list[str], whole: list[str], word: str) -> str:
        """', counting the 2 new advantages' when every one of them passed the threshold, ', counting 1 of the 2 new
        advantages' when some did, and nothing when none did or there are none."""
        if not part:
            return ""
        if len(part) == len(whole):
            return f", counting the {n_of(len(whole), word)}"
        return f", counting {len(part)} of the {n_of(len(whole), word)}"

    count_sentence = (
        f"Of the {len(tbl)} industries in the table, {len(rose)} rose by a quarter or more between {DECADE_AGO_COMPLETE} and {LATEST_COMPLETE}"
        f"{counting(new_rose, results['by_direction']['New advantage'], 'new advantage')}, and {len(fell)} fell by a fifth or more"
        f"{counting(lost_fell, results['by_direction']['Advantage lost'], 'lost advantage')}."
        + (f" The other {len(stable)} {'was' if len(stable) == 1 else 'were'} stable." if stable else "")
    )
    results["threshold_counts"] = {
        "from": DECADE_AGO_COMPLETE,
        "to": LATEST_COMPLETE,
        "rise_factor": RISE_FACTOR,
        "fall_factor": FALL_FACTOR,
        "rows": len(tbl),
        "rose_quarter_or_more": rose,
        "fell_fifth_or_more": fell,
        "stable": stable,
        "new_advantages_in_rose": new_rose,
        "lost_advantages_in_fell": lost_fell,
        "sentence": count_sentence,
    }

    def clause_list(rs: list[dict]) -> str:
        return short_list([f"HS {r['hs4']} {r['short_name']}" for r in rs])

    write_chart(
        {
            "id": "s4-rca-shift-hs4",
            "section": "4",
            "title": f"Where Senegal's comparative advantage moved at the HS 4 heading level, {DECADE_AGO_COMPLETE} to {LATEST_COMPLETE} (and {LATEST})",
            "type": "table",
            "units": "RCA index and % of Senegal's goods exports",
            "data": {
                "columns": [
                    "HS 4 heading (our short name)",
                    official_col,
                    "HS chapter",
                    f"RCA {DECADE_AGO_COMPLETE}",
                    f"RCA {LATEST_COMPLETE}",
                    f"RCA {LATEST}",
                    f"Export share {LATEST_COMPLETE} (%)",
                    f"Direction {DECADE_AGO_COMPLETE} to {LATEST_COMPLETE}",
                ],
                "rows": tbl,
            },
            "sources": srcs,
            "note": (
                f"{RCA_FORMULA} Lists every four-digit heading with RCA above 1 in {DECADE_AGO_COMPLETE}, {LATEST_COMPLETE} or {LATEST} that reached at least "
                f"{100 * MIN_SHARE_SHIFT:.0f}% of Senegal's exports in one of those years ({len(cands) - len(tbl)} smaller headings left out). "
                f"Senegal had {n13} headings above 1 in {DECADE_AGO_COMPLETE}, {n23} in {LATEST_COMPLETE} and {n24} in {LATEST}, covering "
                f"{100 * share13:.0f}%, {100 * share23:.0f}% and {100 * share24:.0f}% of its exports. "
                f"Direction: New advantage and Advantage lost mark crossings of the 1 line, the same rule as the chapter table. "
                f"For the other rows, Rising if RCA grew by a quarter or more, Falling if it lost a fifth or more, otherwise Stable. "
                f"Rows are sorted by the {LATEST_COMPLETE} RCA. {naming_txt} {NOTE_LATEST}"
                + plain_label_notes([r[0] for r in tbl], LATEST_COMPLETE)
            ),
            "takeaway": (
                f"At the heading level Senegal had {n13} industries above 1 in {DECADE_AGO_COMPLETE} and {n23} in {LATEST_COMPLETE}, covering {100 * share23:.0f}% of its exports. "
                f"New advantages since {DECADE_AGO_COMPLETE}: {clause_list(by_dir['New advantage'])}. "
                f"Lost: {clause_list(by_dir['Advantage lost'])}. "
                + count_sentence
            ),
            "rubric_rows": ["4.2"],
            "script": SCRIPT,
        }
    )

    save_results("rca_hs4", results)

    # Console summary for the progress file
    print("HS 4 file exporters:", n_file, file_countries)
    print("Top 5 on RCA alone:", [(s["hs4"], s["name"], s["rca"], s["share_pct"]) for s in strict5])
    print("Skipped (under the floor):", [(s["hs4"], s["name"], s["rca"], s["share_pct"], s["position_on_rca_alone"]) for s in skipped_res])
    print("Top 5 table:")
    for r in rows5:
        print("  ", r)
    print("Top 5 share %:", results["top5_share_pct"], "| primary:", n_primary)
    print("Chapter niche heading at HS 4:", niche)
    print("Headings above 1:", results["rca_above_1"], "| Senegal headings in", LATEST_COMPLETE, ":", len(s23))
    print("Shift table rows:", len(tbl), "| left out:", results["n_small_left_out"])
    for r in tbl:
        print("  ", r)
    print("By direction:", {d: len(v) for d, v in results["by_direction"].items()})
    print("By threshold:", {k: len(v) for k, v in results["threshold_counts"].items() if isinstance(v, list)}, "|", count_sentence)


if __name__ == "__main__":
    main()
