"""Section 4, part 3: a test of the Heckscher-Ohlin labour prediction (rubric row 4.4).

Row 4.4 used to say that the labour half of Heckscher-Ohlin "fails" for Senegal and point at trade costs without
testing anything. This script puts Senegal's RCA in the labour-intensive chapters, knitted apparel (HS 61), woven
apparel (HS 62) and footwear (HS 64), beside the same RCA for its three peers and for two labour-abundant exporters
with large apparel and footwear exports, Bangladesh and Viet Nam, and labels each country with its Logistics
Performance Index (LPI) rank, the trade-cost measure section 2 uses. Labour abundance is checked for all six from PWT
(her second measure), not assumed, so Heckscher-Ohlin predicts the same thing for all six.

Same RCA formula and reference year as the rest of section 4: rca.balassa and BACI_LATEST_COMPLETE, imported from
rca.py and common.py. LPI ranks are computed from the overall score (1 = best, ties share the better rank) for the
edition that is Senegal's latest, and checked against the official LPI rank. The build stops if any of the six
differs. Ranks in the newest LPI edition are reported in the note for the countries it covers.

Inputs (data/clean/ and config/ only): trade_world_hs2.parquet and trade_world_hs2_world_totals.csv (through
rca.load_trade), gov_lpi.csv, macro_pwt.csv, regions.csv, config/peers.json, config/class_links.json.
Outputs: charts/s4-labour-rca-lpi.json and analysis/s4/results/labour_test.json (numbers for write_text.py).

Run: .venv/bin/python analysis/s4/labour_test.py
"""
from __future__ import annotations

import json

import pandas as pd

from common import (
    BACI_LATEST_COMPLETE,
    CLEAN,
    FOCUS,
    OUT,
    RCA_FORMULA,
    country_names,
    global_and_ssa_rank,
    lecture_text,
    load_peers,
    load_regions,
    num_word,
    pwt_latest_year,
    r2,
    rca_round,
    save_results,
    series,
    short_label,
    src_baci,
    src_baci_page,
    src_lpi,
    src_pwt,
    src_regions,
    ssa_codes,
    write_chart,
)
from rca import balassa, load_trade

SCRIPT = "analysis/s4/labour_test.py"
CHART_ID = "s4-labour-rca-lpi"
YEAR = BACI_LATEST_COMPLETE  # reference year for cross-country comparisons, as in rca.py
LABOUR_HS2 = ["61", "62", "64"]  # knitted apparel, woven apparel, footwear: the chapters row 4.4 already uses
# Two labour-abundant exporters with large apparel and footwear exports, the benchmark for what the Heckscher-Ohlin
# prediction looks like when it holds. Their labour abundance is checked below from PWT. If one is missing from the
# clean BACI file the chart says so and shows the peers only.
COMPARATORS = ["BGD", "VNM"]
LPI_SCORE = "LP.LPI.OVRL.XQ"
LPI_RANK = "LP.LPI.OVRL.RK"


def and_list(items: list[str]) -> str:
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def fmt_rca(v: float) -> str:
    """The RCA exactly as it is stored in the chart (rca_round), printed without trailing zeros."""
    return f"{rca_round(v):g}"


def combined_rca(ctry: pd.DataFrame, world: pd.DataFrame, chapters: list[str], year: int) -> pd.Series:
    """Balassa RCA of `chapters` taken as one product, for every exporter in `year` (0 if it exports none of them).
    Same formula as rca.balassa: (country exports of the chapters / country total) / (world exports / world total)."""
    c = ctry[ctry["year"] == year]
    tot = c.groupby("iso3")["x_k"].sum()
    part = c[c["hs2"].isin(chapters)].groupby("iso3")["x_k"].sum().reindex(tot.index).fillna(0.0)
    w = world[world["year"] == year]
    w_share = float(w.loc[w["hs2"].isin(chapters), "w_k"].sum() / w["w_k"].sum())
    return (part / tot) / w_share


def labour_ratios() -> tuple[pd.Series, int, int]:
    """Her second abundance measure for labour: share of the world's workers over share of world GDP, PWT's newest
    year, over the same world group as endowments.py (World Bank economies with employment, capital and output)."""
    year = pwt_latest_year()
    economies = set(load_regions()["iso3"])
    pwt = pd.read_csv(CLEAN / "macro_pwt.csv", usecols=["iso3", "year", "indicator_code", "value"])
    pwt = pwt[(pwt["year"] == year) & pwt["iso3"].isin(economies)]
    wide = pwt.pivot_table(index="iso3", columns="indicator_code", values="value")
    wide.columns = [c.replace("PWT.", "") for c in wide.columns]
    base = wide.dropna(subset=["emp", "cn", "cgdpo"])
    ratio = (base["emp"] / base["emp"].sum()) / (base["cgdpo"] / base["cgdpo"].sum())
    e_path = OUT / "results" / "endowments.json"
    if e_path.exists():  # the same number is on s4-abundance-ratios, stop if the two scripts ever disagree
        E = json.loads(e_path.read_text(encoding="utf-8"))
        key = next(k for k in E["abundance_ratios"][FOCUS] if k.startswith("Labour"))
        if r2(ratio[FOCUS]) != E["abundance_ratios"][FOCUS][key]:
            raise ValueError("labour abundance ratio differs from analysis/s4/results/endowments.json")
    return ratio, year, int(len(base))


def lpi_table(countries: list[str], ssa: set[str]) -> tuple[dict, int, int, dict]:
    """LPI overall ranks for `countries` in Senegal's latest edition, from the score, checked against the official rank.
    Returns ({iso3: rank dict or None}, edition, newest edition, {iso3: newest-edition rank dict} for covered codes)."""
    reg_all = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    aggregates = set(reg_all.loc[reg_all["is_aggregate"].astype(str) == "1", "iso3"])
    lpi = pd.read_csv(CLEAN / "gov_lpi.csv", keep_default_na=False, na_values=[""])
    score = lpi[(lpi["indicator_code"] == LPI_SCORE) & lpi["value"].notna()]
    official = lpi[(lpi["indicator_code"] == LPI_RANK) & lpi["value"].notna()]
    if score["iso3"].isin(aggregates).any():
        raise ValueError("gov_lpi.csv holds a World Bank aggregate, drop it before ranking")
    if score.duplicated(["iso3", "year"]).any():
        raise ValueError("gov_lpi.csv has two overall scores for one economy and edition")
    edition = int(score.loc[score["iso3"] == FOCUS, "year"].max())
    newest = int(score["year"].max())

    def ranks(year: int) -> dict:
        s = score[score["year"] == year].set_index("iso3")["value"].astype(float)
        off = official[official["year"] == year].set_index("iso3")["value"].astype(int)
        out = {}
        for c in countries:
            if c not in s.index:
                out[c] = None
                continue
            r = global_and_ssa_rank(s, c, ssa, higher_is_better=True)
            if c in off.index and r["global"] != int(off[c]):
                raise ValueError(f"LPI {year}: our rank for {c} ({r['global']}) differs from the official rank ({int(off[c])})")
            out[c] = {"edition": year, "score": float(s[c]), **r, "official": int(off[c]) if c in off.index else None}
        return out

    return ranks(edition), edition, newest, {c: v for c, v in ranks(newest).items() if v}


def main() -> None:
    peers = load_peers()
    names = country_names(peers)
    reg = load_regions()
    names.update({r.iso3: r.country for r in reg.itertuples() if r.iso3 not in names})
    economies = set(reg["iso3"])
    ssa = ssa_codes(reg)
    lecture = lecture_text("Testing Heckscher-Ohlin")

    ctry, world = load_trade()
    exporters = set(ctry.loc[ctry["year"] == YEAR, "iso3"])
    present = [c for c in COMPARATORS if c in exporters]
    missing = [c for c in COMPARATORS if c not in exporters]
    countries = [FOCUS] + peers["default_peers"] + present
    rca_all = balassa(ctry, world)
    comb = combined_rca(ctry, world, LABOUR_HS2, YEAR)
    comb_econ = comb[comb.index.isin(economies)]
    ratio, pwt_year, n_pwt = labour_ratios()
    lpi, edition, newest, lpi_new = lpi_table(countries, ssa)

    x = [short_label(k) for k in LABOUR_HS2] + [f"HS {', '.join(LABOUR_HS2[:-1])} and {LABOUR_HS2[-1]} together"]
    rows = []
    ser = []
    n_zero = 0
    for c in countries:
        d = rca_all[(rca_all["iso3"] == c) & (rca_all["year"] == YEAR)].set_index("hs2")["rca"]
        vals = [float(d.get(k, 0.0)) for k in LABOUR_HS2] + [float(comb.get(c, 0.0))]
        n_zero += sum(1 for v in vals if v <= 0)
        lp = lpi[c]
        label = f"{names[c]} (LPI {edition} rank {lp['global']} of {lp['global_n']})" if lp else f"{names[c]} (not in LPI {edition})"
        ser.append(series(label, c, x, [rca_round(v) if v > 0 else None for v in vals]))
        rows.append(
            {
                "iso3": c,
                "name": names[c],
                "rca": {k: rca_round(v) for k, v in zip(LABOUR_HS2, vals)},
                "combined": rca_round(vals[-1]),
                "combined_rank": global_and_ssa_rank(comb_econ, c, ssa, higher_is_better=True),
                "labour_ratio": r2(ratio.get(c)),
                "lpi": lp,
                "lpi_newest": lpi_new.get(c),
            }
        )
    by = {r["iso3"]: r for r in rows}
    sen = by[FOCUS]

    # Plain-English reading, all from the numbers above
    ratios = [r["labour_ratio"] for r in rows if r["labour_ratio"] is not None]
    all_labour_abundant = len(ratios) == len(rows) and min(ratios) > 1
    above = [r for r in rows if float(comb.get(r["iso3"], 0.0)) >= 1]
    below = [r for r in rows if float(comb.get(r["iso3"], 0.0)) < 1]
    ranked = [r for r in rows if r["lpi"]]
    worst = max(ranked, key=lambda r: r["lpi"]["global"])
    best = min(ranked, key=lambda r: r["lpi"]["global"])
    lo = min(rows, key=lambda r: float(comb.get(r["iso3"], 0.0)))
    hi = max(rows, key=lambda r: float(comb.get(r["iso3"], 0.0)))
    # A country below 1 that outranks a country above 1 on the LPI breaks a one-to-one link between logistics and RCA.
    counter = None
    if above and below:
        best_below = min([r for r in below if r["lpi"]], key=lambda r: r["lpi"]["global"], default=None)
        worst_above = max([r for r in above if r["lpi"]], key=lambda r: r["lpi"]["global"], default=None)
        if best_below and worst_above and best_below["lpi"]["global"] < worst_above["lpi"]["global"]:
            counter = {"below_1": best_below["iso3"], "above_1": worst_above["iso3"]}
    n_word = num_word(len(rows))

    abundant_txt = (
        f"All {n_word} are labour-abundant by her measure (labour ratio {min(ratios):.1f} to {max(ratios):.1f})"
        if all_labour_abundant
        else "Labour ratios: " + and_list([f"{r['name']} {r['labour_ratio']:.1f}" for r in rows if r["labour_ratio"] is not None])
    )
    rca_txt = (
        f"yet combined RCA in apparel and footwear in {YEAR} runs from {fmt_rca(comb[lo['iso3']])} ({lo['name']}) "
        f"to {fmt_rca(comb[hi['iso3']])} ({hi['name']})"
        + (f", with Senegal at {fmt_rca(comb[FOCUS])}" if FOCUS not in (lo["iso3"], hi["iso3"]) else "")
        + "."
    )
    if worst["iso3"] == FOCUS:
        lpi_txt = f"Senegal also has the worst LPI rank of the {n_word} ({sen['lpi']['global']} of {sen['lpi']['global_n']}, 1 = best)"
    else:
        lpi_txt = (
            f"On the LPI Senegal ranks {sen['lpi']['global']} of {sen['lpi']['global_n']} (1 = best), "
            f"{worst['name']} has the worst rank of the {n_word} ({worst['lpi']['global']})"
        )
    if counter:
        cb, ca = by[counter["below_1"]], by[counter["above_1"]]
        link_txt = (
            f", which is consistent with trade costs holding back labour-intensive exports, but {cb['name']} ranks "
            f"{cb['lpi']['global']} of {cb['lpi']['global_n']} with an RCA of {fmt_rca(comb[cb['iso3']])}, so logistics cannot be the whole story "
            f"and this chart does not prove the link."
        )
    else:
        link_txt = (
            ", and every country above 1 outranks every country below 1 on the LPI, a pattern consistent with trade costs "
            "holding back labour-intensive exports, though six countries cannot prove it."
        )
    takeaway = f"{abundant_txt}, {rca_txt} {lpi_txt}{link_txt}"

    def of_n_list(items: list[tuple[str, int, int]]) -> str:
        """'(of 39): Senegal 28, Ghana 18' when every rank in the list shares one N, else 'Senegal 28 of 39 and Ghana 18 of 40'."""
        ns = {n for _, _, n in items}
        if items and len(ns) == 1:
            return f"(of {ns.pop()}): " + ", ".join(f"{name} {r}" for name, r, _ in items)
        return ": " + and_list([f"{name} {r} of {n}" for name, r, n in items])

    lpi_ssa_txt = of_n_list([(r["name"], r["lpi"]["regional"], r["lpi"]["regional_n"]) for r in rows if r["lpi"] and r["lpi"]["regional"] is not None])
    lpi_new_txt = of_n_list([(by[c]["name"], v["global"], v["global_n"]) for c, v in lpi_new.items()])
    ratios_txt = ", ".join(f"{r['name']} {r['labour_ratio']:.1f}" for r in rows if r["labour_ratio"] is not None)
    comparators_txt = and_list([names[c] for c in present])
    n_rank = int(len(comb_econ))
    rank_txt = ", ".join(
        f"{r['name']} {r['combined_rank']['global']}"
        + (f" ({r['combined_rank']['regional']} of {r['combined_rank']['regional_n']} in Sub-Saharan Africa)" if r["iso3"] == FOCUS else "")
        for r in rows
        if r["combined_rank"]["global"] is not None
    )
    # Kept under 1,500 characters (Gate 3, G3.18). Every fact of the longer wording it replaced is still on the chart: the six
    # combined RCAs are the bars of the last group (the takeaway gives Senegal's and the range), and the note keeps the
    # chapters, the reference year, the log scale and its range, the benchmark countries, the six labour ratios, the LPI
    # definition and edition rule, the Sub-Saharan and newest-edition LPI ranks, the combined-RCA ranks and the lecture caveat.
    note = (
        f"{RCA_FORMULA} HS 61 and 62 are knitted and woven apparel and HS 64 footwear, the labour-intensive goods Heckscher-Ohlin "
        f"expects a labour-abundant country to export"
        + (f", and {comparators_txt} show{'' if len(present) > 1 else 's'} the prediction holding. " if present else ". ")
        + f"The last group treats the three chapters as one product. {YEAR} is the latest complete BACI year. "
        f"Log scale, so values from {fmt_rca(min(v for s in ser for v in s['y'] if v))} to {fmt_rca(max(v for s in ser for v in s['y'] if v))} "
        f"fit one chart, and 1 separates an advantage from none. "
        + (f"{and_list([names.get(c, c) for c in missing])} {'is' if len(missing) == 1 else 'are'} not in the clean BACI file, so only the peers are shown. " if missing else "")
        + f"Labour ratio, her second abundance measure (share of the world's workers over share of world GDP, PWT {pwt_year}, {n_pwt} World Bank economies): {ratios_txt}. "
        + f"LPI = World Bank Logistics Performance Index overall score, rank 1 = best, from the {edition} score (ties share the better rank) "
        f"and equal to the official ranks for all {n_word}. {edition} is Senegal's latest edition (it is not in LPI {newest}). "
        f"Sub-Saharan Africa LPI {edition} ranks {lpi_ssa_txt}. "
        + (f"LPI {newest} ranks where covered {lpi_new_txt}. " if lpi_new else "")
        + f"Combined RCA rank of the {n_rank} World Bank economies exporting in {YEAR} (1 = highest): {rank_txt}. "
        + (f"{n_zero} bar{'s' if n_zero != 1 else ''} missing: the country exported nothing in that chapter. " if n_zero else "")
        + f"{n_word.capitalize()} countries are not a formal test of Heckscher-Ohlin (her lecture of {lecture})."
    )
    write_chart(
        {
            "id": CHART_ID,
            "section": "4",
            "title": f"Testing the labour prediction: RCA in apparel and footwear beside each country's LPI rank, {YEAR}",
            "subtitle": "Senegal and its peers against two labour-abundant exporters that built these industries. Log scale, 1 = same share as the world.",
            "type": "bar",
            "x_label": "HS 2002 chapter (labour-intensive goods)",
            "y_label": "Balassa RCA index, log scale (1 = same share as the world)",
            "units": "RCA index",
            "y_scale": "log",
            "rank": {
                **{k: sen["combined_rank"][k] for k in ("global", "global_n", "regional", "regional_n")},
                "year": YEAR,
                "index": f"RCA in apparel and footwear, HS {', '.join(LABOUR_HS2[:-1])} and {LABOUR_HS2[-1]} combined (1 = highest)",
            },
            "data": {"series": ser},
            "sources": [src_baci(), src_baci_page(), src_lpi(LPI_SCORE, "overall score"), src_lpi(LPI_RANK, "overall rank, used to check our ranks"), src_pwt(), src_regions()],
            "note": note,
            "takeaway": takeaway,
            "rubric_rows": ["4.4"],
            "script": SCRIPT,
        }
    )

    results = {
        "chart": CHART_ID,
        "year": YEAR,
        "chapters": LABOUR_HS2,
        "chapter_labels": x,
        "comparators": COMPARATORS,
        "comparators_missing": missing,
        "pwt_year": pwt_year,
        "n_pwt": n_pwt,
        "all_labour_abundant": bool(all_labour_abundant),
        "labour_ratio_range": [r2(min(ratios)), r2(max(ratios))] if ratios else None,
        "lpi_edition": edition,
        "lpi_newest_edition": newest,
        "n_rca_rank": n_rank,
        "countries": rows,
        "above_1": [r["iso3"] for r in above],
        "below_1": [r["iso3"] for r in below],
        "lowest": lo["iso3"],
        "highest": hi["iso3"],
        "worst_lpi": worst["iso3"],
        "best_lpi": best["iso3"],
        "counterexample": counter,
        "lecture": lecture,
        "takeaway": takeaway,
    }
    save_results("labour_test", results)

    print("Year", YEAR, "LPI edition", edition, "newest", newest, "PWT", pwt_year, "comparators present", present, "missing", missing)
    for r in rows:
        lp = r["lpi"] or {}
        print(
            f"  {r['iso3']} {r['name']:15s} RCA {r['rca']} combined {r['combined']} rank {r['combined_rank']} "
            f"labour ratio {r['labour_ratio']} LPI {lp.get('global')}/{lp.get('global_n')} SSA {lp.get('regional')}/{lp.get('regional_n')} "
            f"official {lp.get('official')} newest {r['lpi_newest']}"
        )
    print("Takeaway:", takeaway)


if __name__ == "__main__":
    main()
