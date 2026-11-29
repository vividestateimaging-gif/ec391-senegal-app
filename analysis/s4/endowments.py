"""Section 4, part 2: factor endowments for the Heckscher-Ohlin check.

Her two abundance measures (her factor-abundance lecture, dated in config/class_links.json): (1) a factor per
worker, for example capital per worker, and (2) a country's share of the world supply of a
factor compared with its share of world GDP (above 1 = abundant in that factor).

Inputs (data/clean/ and config/ only):
  macro_pwt.csv        PWT 11.0: cn, rnna, emp, hc, cgdpo and the per-worker ratios (2021 US$)
  macro_resources.csv  WDI natural resource rents, % of GDP (ends 2021)
  macro_social.csv     WDI adult literacy (context row in the table)
  trade_world_hs2.parquet  fuel (HS 27) share of exports, the post-2021 resource indicator (T1.1 flag)
  regions.csv, config/peers.json

Outputs: charts/s4-capital-per-worker.json, s4-capital-per-worker-trend.json,
  s4-abundance-ratios.json, s4-resource-rents.json, s4-endowments-table.json,
  and analysis/s4/results/endowments.json.

Run: .venv/bin/python analysis/s4/endowments.py
"""
from __future__ import annotations

import pandas as pd

from common import (
    BACI_LATEST,
    CLEAN,
    FOCUS,
    FUEL_HS2,
    NOTE_LATEST,
    PWT_KL_CODE,
    START_YEAR,
    country_names,
    first_oil_year,
    global_and_ssa_rank,
    lecture_text,
    load_peers,
    load_regions,
    peer_codes,
    pwt_latest_year,
    r0,
    r1,
    r2,
    rents_last_year,
    save_results,
    series,
    src_baci,
    src_first_oil,
    src_pwt,
    src_regions,
    src_wdi,
    ssa_codes,
    write_chart,
)

SCRIPT = "analysis/s4/endowments.py"
PWT_YEAR = pwt_latest_year()  # newest PWT 11.0 year with capital per worker, computed from macro_pwt.csv (was typed)
RENTS_YEAR = rents_last_year()  # last year of WDI rents, computed from macro_resources.csv (was typed)
TRADE_YEAR = BACI_LATEST  # newest BACI year, computed in common.py from the world totals (was typed)
FIRST_OIL_YEAR = first_oil_year()  # from the dated event in t16_timeline_events.csv, quoted from BCEAO (was typed)
ABUNDANCE_LECTURE = lecture_text("Measuring factor abundance")  # from config/class_links.json (was typed)
INDEX_BASE = START_YEAR


def and_list(items: list[str]) -> str:
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def rank_text(r: dict, which: str) -> str:
    n = r[f"{which}_n"]
    v = r[which]
    return f"{v} of {n}" if v is not None else f"no data (of {n})"


def main() -> None:
    peers = load_peers()
    names = country_names(peers)
    codes = peer_codes(peers)
    default = [FOCUS] + peers["default_peers"]
    reg = load_regions()
    economies = set(reg["iso3"])
    ssa = ssa_codes(reg)
    results: dict = {"years": {"pwt": PWT_YEAR, "rents": RENTS_YEAR, "trade": TRADE_YEAR}}

    # ------------------------------------------------------------------ PWT
    pwt_all = pd.read_csv(CLEAN / "macro_pwt.csv")
    # PWT also covers codes with no World Bank region in regions.csv. They are left out of every world group here,
    # and the capital-per-worker note names them so the stated rule (World Bank economies) and the counts agree.
    has_kl = pwt_all[(pwt_all["year"] == PWT_YEAR) & (pwt_all["indicator_code"] == PWT_KL_CODE) & pwt_all["value"].notna()]
    pwt_not_wb = sorted(set(has_kl.loc[~has_kl["iso3"].isin(economies), "country"]))
    results["pwt_not_wb"] = pwt_not_wb
    pwt = pwt_all[pwt_all["iso3"].isin(economies)]
    wide = pwt.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value")
    wide.columns = [c.replace("PWT.", "") for c in wide.columns]
    xs = wide.xs(PWT_YEAR, level="year")
    # Cross-check the T1.1 ratio against its parts.
    chk = xs.dropna(subset=["cn", "emp", "cn_per_emp"])
    assert ((chk["cn"] * 1e6 / (chk["emp"] * 1e6) / chk["cn_per_emp"] - 1).abs() < 1e-6).all(), "cn_per_emp is not cn/emp"

    kl = xs["cn_per_emp"].dropna()
    hc = xs["hc"].dropna()
    kl_rank = global_and_ssa_rank(kl, FOCUS, ssa)
    hc_rank = global_and_ssa_rank(hc, FOCUS, ssa)
    kl_ssa = kl[kl.index.isin(ssa)]
    hc_ssa = hc[hc.index.isin(ssa)]
    medians = {
        "kl_ssa_median": float(kl_ssa.median()),
        "kl_world_median": float(kl.median()),
        "hc_ssa_median": float(hc_ssa.median()),
        "hc_world_median": float(hc.median()),
        "n_kl": int(len(kl)),
        "n_kl_ssa": int(len(kl_ssa)),
        "n_hc": int(len(hc)),
        "n_hc_ssa": int(len(hc_ssa)),
    }
    results["capital_per_worker"] = {c: r0(kl.get(c)) for c in default}
    results["capital_per_worker"].update({"SSA_median": r0(medians["kl_ssa_median"]), "World_median": r0(medians["kl_world_median"])})
    results["capital_per_worker_rank"] = kl_rank
    results["human_capital"] = {c: r2(hc.get(c)) for c in default}
    results["human_capital"].update({"SSA_median": r2(medians["hc_ssa_median"]), "World_median": r2(medians["hc_world_median"])})
    results["human_capital_rank"] = hc_rank
    results["medians_n"] = {k: v for k, v in medians.items() if k.startswith("n_")}
    results["kl_ratio_to_ssa_median"] = r2(kl[FOCUS] / medians["kl_ssa_median"])
    results["kl_ratio_to_world_median"] = r2(kl[FOCUS] / medians["kl_world_median"])
    results["kl_vs_peers"] = {c: r2(kl[FOCUS] / kl[c]) for c in default if c != FOCUS}

    # Chart 1: capital per worker, PWT_YEAR, bar with one series per country (so the switcher works)
    cat = [f"Capital per worker, {PWT_YEAR}"]
    ser = [series(names.get(c, c), c, cat, [r0(kl[c])]) for c in codes if c in kl.index]
    ser.append(series(f"Sub-Saharan Africa median ({medians['n_kl_ssa']} economies)", "SSF", cat, [r0(medians["kl_ssa_median"])]))
    ser.append(series(f"World median ({medians['n_kl']} economies)", "WLD", cat, [r0(medians["kl_world_median"])]))
    write_chart(
        {
            "id": "s4-capital-per-worker",
            "section": "4",
            "title": f"Capital per worker, {PWT_YEAR}: Senegal, peers, region and world",
            "type": "bar",
            "x_label": "Measure (one bar per economy, pick others with the switcher)",
            "y_label": "Capital stock per person engaged, 2021 US$ at current PPPs",
            "units": "2021 US$ per worker (PPP)",
            "peer_switcher": True,
            "rank": {"global": kl_rank["global"], "global_n": kl_rank["global_n"], "regional": kl_rank["regional"], "regional_n": kl_rank["regional_n"], "year": PWT_YEAR, "index": "capital per worker (PWT 11.0, 1 = most capital per worker)"},
            "data": {"series": ser},
            "sources": [src_pwt(), src_regions()],
            "note": (
                "Her first abundance measure: a factor per worker. Capital per worker = PWT capital stock at current PPPs (cn) divided by persons engaged (emp), "
                "the ratio saved in our clean data as PWT.cn_per_emp, which is the PWT variable meant for comparing levels across countries in one year. "
                f"Medians are over the {medians['n_kl']} World Bank economies with {PWT_YEAR} data ({medians['n_kl_ssa']} in Sub-Saharan Africa). "
                + (f"PWT also covers {and_list(pwt_not_wb)}, which are not World Bank economies and are left out of the medians and ranks. " if pwt_not_wb else "")
                + "Rank 1 = highest capital per worker."
            ),
            "takeaway": (
                f"Senegal's {kl[FOCUS]:,.0f} US$ of capital per worker is {results['kl_ratio_to_world_median']:.2f} times the world median and "
                f"{results['kl_ratio_to_ssa_median']:.2f} times the Sub-Saharan median. It ranks {rank_text(kl_rank, 'global')} economies worldwide and "
                f"{rank_text(kl_rank, 'regional')} in Sub-Saharan Africa, close to {names['CIV']} and below {names['GHA']}, well above {names['MLI']}."
            ),
            "rubric_rows": ["4.3"],
            "script": SCRIPT,
        }
    )

    # Chart 2: capital per worker over time, index START_YEAR = 100 (rnna/emp, constant national prices, within-country change)
    years = list(range(START_YEAR, PWT_YEAR + 1))
    trend = wide["rnna_per_emp"].unstack("iso3").reindex(years)
    ser_t = []
    growth = {}
    for c in codes:
        if c not in trend.columns or pd.isna(trend.loc[INDEX_BASE, c]):
            continue
        idx = 100 * trend[c] / trend.loc[INDEX_BASE, c]
        ser_t.append(series(names.get(c, c), c, years, [r1(v) if pd.notna(v) else None for v in idx]))
        growth[c] = r1(idx.loc[PWT_YEAR] - 100)
    results["capital_per_worker_growth_pct"] = {c: growth[c] for c in default if c in growth}
    sen_g = growth[FOCUS]
    peers_g = ", ".join(f"{names[c]} {growth[c]:+.0f}%" for c in default if c != FOCUS and c in growth)
    write_chart(
        {
            "id": "s4-capital-per-worker-trend",
            "section": "4",
            "title": f"Capital deepening: capital per worker, index {INDEX_BASE} = 100",
            "type": "line",
            "x_label": "Year",
            "y_label": f"Capital stock per person engaged, index ({INDEX_BASE} = 100)",
            "units": f"index, {INDEX_BASE} = 100",
            "peer_switcher": True,
            "data": {"series": ser_t},
            "sources": [src_pwt()],
            "note": (
                "Built from PWT capital stock at constant 2021 national prices per person engaged (PWT.rnna_per_emp), the variable PWT recommends for change over time within a country. "
                f"Each line is indexed to its own {INDEX_BASE} value, so the chart compares growth rates, not levels (levels are in the bar chart). "
                "Heckscher-Ohlin links a rising capital-labour ratio to a shift toward capital-intensive exports."
            ),
            "takeaway": (
                f"Senegal's capital per worker rose {sen_g:+.0f}% between {INDEX_BASE} and {PWT_YEAR} ({peers_g}). "
                f"The economy is deepening its capital, but from a low base, so its revealed advantages have stayed in resource-based goods."
            ),
            "rubric_rows": ["4.3", "4.2"],
            "script": SCRIPT,
        }
    )

    # Chart 3: her second measure, share of world factor supply over share of world GDP
    base = xs.dropna(subset=["emp", "cn", "cgdpo"])
    base = base.assign(skilled=base["hc"] * base["emp"])  # effective (education-weighted) labour
    base_h = base.dropna(subset=["hc"])

    def ratio(frame: pd.DataFrame, factor: str, members: list[str] | None = None) -> float:
        f = frame[factor]
        g = frame["cgdpo"]
        if members is None:
            return float("nan")
        sel = frame.index.isin(members)
        return float((f[sel].sum() / f.sum()) / (g[sel].sum() / g.sum()))

    factors = [("Labour (persons engaged)", "emp", base), ("Physical capital (capital stock)", "cn", base), ("Human capital (hc x persons engaged)", "skilled", base_h)]
    ser_r = []
    ratios: dict = {}
    for c in codes + ["SSF"]:
        members = sorted(ssa) if c == "SSF" else [c]
        vals = []
        for _, col, frame in factors:
            if c != "SSF" and c not in frame.index:
                vals.append(None)
                continue
            vals.append(r2(ratio(frame, col, members)))
        if all(v is None for v in vals):
            continue
        ratios[c] = dict(zip([f[0] for f in factors], vals))
        label = names.get(c, c) if c != "SSF" else f"Sub-Saharan Africa ({int(base.index.isin(ssa).sum())} economies combined)"
        ser_r.append(series(label, c, [f[0] for f in factors], vals))
    results["abundance_ratios"] = {c: ratios[c] for c in default + ["SSF"] if c in ratios}
    results["abundance_n"] = {"labour_capital": int(len(base)), "human_capital": int(len(base_h))}
    sen_r = ratios[FOCUS]
    lab, cap, hum = (sen_r[f[0]] for f in factors)
    results["ho_flags"] = {"labour_abundant": bool(lab > 1), "capital_scarce": bool(cap < 1), "human_capital_scarce": bool(hum < 1)}
    write_chart(
        {
            "id": "s4-abundance-ratios",
            "section": "4",
            "title": f"Factor abundance, {PWT_YEAR}: share of world factor supply over share of world GDP",
            "type": "bar",
            "x_label": "Factor",
            "y_label": "(Country share of world factor) / (country share of world GDP), ratio",
            "units": "ratio (1 = same share of the factor as of world GDP)",
            "peer_switcher": True,
            "data": {"series": ser_r},
            "sources": [src_pwt(), src_regions()],
            "note": (
                f"Her second abundance measure (lecture of {ABUNDANCE_LECTURE}): a country is abundant in a factor when its share of the world supply of that factor is larger than its share of world GDP. "
                f"World = the {len(base)} World Bank economies with PWT {PWT_YEAR} employment, capital and output data ({len(base_h)} for human capital). "
                "Capital = PWT capital stock at current PPPs (cn), GDP = output-side real GDP at current PPPs (cgdpo), human capital = PWT index hc (years of schooling and returns) times persons engaged."
            ),
            "takeaway": (
                f"Senegal's share of the world's workers is {lab:.1f} times its share of world GDP ({hum:.1f} times for education-weighted labour), but its share of the world's capital stock is only {cap:.2f} times. "
                f"By her measure it is labour-abundant and capital-scarce, like its peers, so Heckscher-Ohlin predicts exports of labour-intensive goods."
            ),
            "rubric_rows": ["4.3", "4.4"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ resource rents (WDI, to 2021)
    res = pd.read_csv(CLEAN / "macro_resources.csv")
    tot = res[res["indicator_code"] == "NY.GDP.TOTL.RT.ZS"].pivot_table(index="year", columns="iso3", values="value")
    tot = tot.reindex(range(START_YEAR, RENTS_YEAR + 1))
    r21 = tot.loc[RENTS_YEAR]
    r21_econ = r21[r21.index.isin(economies)].dropna()
    rents_rank = global_and_ssa_rank(r21_econ, FOCUS, ssa, higher_is_better=True)
    results["rents_pct_gdp"] = {c: r1(r21.get(c)) for c in default + ["SSF", "WLD"]}
    results["rents_rank"] = rents_rank
    results["rents_ssa_median"] = r1(r21_econ[r21_econ.index.isin(ssa)].median())
    comp = res[(res["iso3"] == FOCUS) & (res["year"] == RENTS_YEAR)].set_index("indicator_code")["value"]
    def r4(x) -> float:  # 4 decimals so tiny gas rents (0.0026% of GDP) do not round to zero
        return float(round(float(x), 4))

    results["rents_components_sen"] = {
        "oil": r4(comp.get("NY.GDP.PETR.RT.ZS")),
        "gas": r4(comp.get("NY.GDP.NGAS.RT.ZS")),
        "mineral": r4(comp.get("NY.GDP.MINR.RT.ZS")),
        "forest": r4(comp.get("NY.GDP.FRST.RT.ZS")),
        "coal": r4(comp.get("NY.GDP.COAL.RT.ZS")),
        "total": r4(comp.get("NY.GDP.TOTL.RT.ZS")),
    }
    sen_rents_avg = float(tot[FOCUS].mean())
    results["rents_sen_avg_2003_2021"] = r1(sen_rents_avg)
    ser_res = []
    for c in codes + ["SSF", "WLD"]:
        if c not in tot.columns:
            continue
        label = names.get(c, c)
        ser_res.append(series(label, c, list(tot.index), [r1(v) if pd.notna(v) else None for v in tot[c]]))
    write_chart(
        {
            "id": "s4-resource-rents",
            "section": "4",
            "title": f"Natural resource rents, % of GDP, {START_YEAR} to {RENTS_YEAR}",
            "type": "line",
            "x_label": "Year",
            "y_label": "Total natural resource rents, % of GDP",
            "units": "percent of GDP",
            "peer_switcher": True,
            "rank": {"global": rents_rank["global"], "global_n": rents_rank["global_n"], "regional": rents_rank["regional"], "regional_n": rents_rank["regional_n"], "year": RENTS_YEAR, "index": "natural resource rents % of GDP (WDI, 1 = highest share)"},
            "data": {"series": ser_res},
            "sources": [src_wdi("NY.GDP.TOTL.RT.ZS", "total natural resources rents, % of GDP"), src_regions(), src_first_oil()],
            "note": (
                "Rents = the value of extracted oil, gas, coal, minerals and forest products minus their production cost, as a share of GDP (World Bank method). "
                f"The WDI series stops in {RENTS_YEAR}, before Senegal's first oil in {FIRST_OIL_YEAR} (BCEAO) and gas, so later years use the fuel share of exports from BACI instead (see the fuels chart). "
                f"Senegal's {RENTS_YEAR} rents are mineral {results['rents_components_sen']['mineral']:.1f}% (phosphates, gold), forest {results['rents_components_sen']['forest']:.1f}%, "
                f"gas {results['rents_components_sen']['gas']:.4f}% and oil {results['rents_components_sen']['oil']:.1f}% of GDP. Rank 1 = highest rents share."
            ),
            "takeaway": (
                f"At {r21[FOCUS]:.1f}% of GDP in {RENTS_YEAR}, Senegal's resource rents were above the world's {r21['WLD']:.1f}% but well below Sub-Saharan Africa's {r21['SSF']:.1f}% "
                f"and below {names['GHA']} ({r21['GHA']:.1f}%) and {names['MLI']} ({r21['MLI']:.1f}%). It ranks {rank_text(rents_rank, 'global')} worldwide and {rank_text(rents_rank, 'regional')} in the region, "
                f"so before oil Senegal was only mildly resource-rich."
            ),
            "rubric_rows": ["4.3"],
            "script": SCRIPT,
        }
    )

    # ------------------------------------------------------------------ fuel share of exports (BACI), latest year, for the table and ranks
    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[(~h2["is_world_total"]) & (h2["year"] == TRADE_YEAR) & (h2["exporter_iso3"].isin(economies))]
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    totals = h2.groupby("exporter_iso3")["export_value_kusd"].sum()
    fuels = h2[h2["hs2"] == FUEL_HS2].groupby("exporter_iso3")["export_value_kusd"].sum().reindex(totals.index).fillna(0.0)
    fuel_share = 100 * fuels / totals
    fuel_rank = global_and_ssa_rank(fuel_share, FOCUS, ssa, higher_is_better=True)
    results["fuel_share_pct"] = {c: r1(fuel_share.get(c)) for c in default}
    results["fuel_share_pct"].update({"SSA_median": r1(fuel_share[fuel_share.index.isin(ssa)].median()), "World_median": r1(fuel_share.median())})
    results["fuel_share_rank"] = fuel_rank

    # ------------------------------------------------------------------ literacy (context)
    soc = pd.read_csv(CLEAN / "macro_social.csv")
    lit = soc[soc["indicator_code"] == "SE.ADT.LITR.ZS"].dropna(subset=["value"])
    lit_latest = lit.sort_values("year").groupby("iso3").tail(1).set_index("iso3")
    lit_econ = lit_latest[lit_latest.index.isin(economies)]
    lit_recent = lit_econ[lit_econ["year"] >= RENTS_YEAR - 5]  # keep comparisons to the last few years
    lit_rank = global_and_ssa_rank(lit_recent["value"], FOCUS, ssa, higher_is_better=True)
    results["literacy"] = {c: {"value": r1(lit_latest.loc[c, "value"]), "year": int(lit_latest.loc[c, "year"])} for c in default + ["SSF", "WLD"] if c in lit_latest.index}
    results["literacy_rank"] = {**lit_rank, "window_from": RENTS_YEAR - 5}

    def lit_cell(c: str, tag: str = "") -> str | None:
        if c not in lit_latest.index:
            return None
        return f"{lit_latest.loc[c, 'value']:.0f} ({int(lit_latest.loc[c, 'year'])}{', ' + tag if tag else ''})"

    def tagged(v, fmt: str, tag: str) -> str | None:
        """Region and world cells say what they are: a median across economies, a WDI aggregate, or the region treated
        as one economy (grade report, smaller items: the fuel-share chart's World is an aggregate, this table's a median)."""
        if v is None or pd.isna(v):
            return None
        return f"{float(v):{fmt}} ({tag})"

    MEDIAN, AGG, ONE = "median", "WDI aggregate", "region as one economy"

    # ------------------------------------------------------------------ endowment scorecard (table)
    cols = ["Endowment measure", names[FOCUS], names["CIV"], names["GHA"], names["MLI"], "Sub-Saharan Africa (what the cell is)", "World (what the cell is)", f"{names[FOCUS]} rank, world", f"{names[FOCUS]} rank, Sub-Saharan Africa"]
    rows = [
        [f"Capital per worker, {PWT_YEAR} (2021 US$, PPP)", *[r0(kl.get(c)) for c in default], tagged(medians["kl_ssa_median"], ",.0f", MEDIAN), tagged(medians["kl_world_median"], ",.0f", MEDIAN), rank_text(kl_rank, "global"), rank_text(kl_rank, "regional")],
        [f"Human capital index, {PWT_YEAR} (PWT hc)", *[r2(hc.get(c)) for c in default], tagged(medians["hc_ssa_median"], ".2f", MEDIAN), tagged(medians["hc_world_median"], ".2f", MEDIAN), rank_text(hc_rank, "global"), rank_text(hc_rank, "regional")],
        [f"Labour abundance ratio, {PWT_YEAR}", *[ratios[c][factors[0][0]] for c in default], tagged(ratios["SSF"][factors[0][0]], ".2f", ONE), "1 (by construction)", None, None],
        [f"Capital abundance ratio, {PWT_YEAR}", *[ratios[c][factors[1][0]] for c in default], tagged(ratios["SSF"][factors[1][0]], ".2f", ONE), "1 (by construction)", None, None],
        [f"Human capital abundance ratio, {PWT_YEAR}", *[ratios[c][factors[2][0]] for c in default], tagged(ratios["SSF"][factors[2][0]], ".2f", ONE), "1 (by construction)", None, None],
        [f"Natural resource rents, {RENTS_YEAR} (% of GDP)", *[r1(r21.get(c)) for c in default], tagged(r21.get("SSF"), ".1f", AGG), tagged(r21.get("WLD"), ".1f", AGG), rank_text(rents_rank, "global"), rank_text(rents_rank, "regional")],
        [f"Fuel (HS 27) share of goods exports, {TRADE_YEAR} (%)", *[r1(fuel_share.get(c)) for c in default], tagged(results["fuel_share_pct"]["SSA_median"], ".1f", MEDIAN), tagged(results["fuel_share_pct"]["World_median"], ".1f", MEDIAN), rank_text(fuel_rank, "global"), rank_text(fuel_rank, "regional")],
        ["Adult literacy, % (latest year)", *[lit_cell(c) for c in default], lit_cell("SSF", AGG), lit_cell("WLD", AGG), rank_text(lit_rank, "global"), rank_text(lit_rank, "regional")],
    ]
    write_chart(
        {
            "id": "s4-endowments-table",
            "section": "4",
            "title": "Endowment scorecard: is Senegal labour-abundant, capital-abundant or resource-rich?",
            "type": "table",
            "units": "mixed, stated in each row (ranks: 1 = highest value)",
            "data": {"columns": cols, "rows": rows},
            "sources": [
                src_pwt(),
                src_wdi("NY.GDP.TOTL.RT.ZS", "total natural resources rents, % of GDP"),
                src_wdi("SE.ADT.LITR.ZS", "adult literacy rate"),
                src_baci(),
                src_regions(),
            ],
            "note": (
                "Abundance ratios = country share of the world supply of the factor divided by its share of world GDP (her second measure), computed over the World Bank economies with PWT data, "
                "so the World cell is 1 by construction and the Sub-Saharan Africa cell treats the region as one economy. Every other region and world cell says what it is: "
                "(median) is the median across World Bank economies with data, (WDI aggregate) is the World Bank's own regional or world figure. "
                "So the fuel-share World cell here is a median across economies, not the world's own fuel share, which the fuels chart draws as an aggregate line. "
                f"Fuel share ranks are among the {fuel_rank['global_n']} World Bank economies exporting in {TRADE_YEAR}. Literacy ranks use each economy's latest value from {RENTS_YEAR - 5} on "
                f"({lit_rank['global_n']} economies). {NOTE_LATEST}"
            ),
            "takeaway": (
                f"Senegal is labour-abundant (labour ratio {lab:.1f}) and capital-scarce (capital ratio {cap:.2f}), with capital per worker ranked {rank_text(kl_rank, 'global')} worldwide. "
                f"Its resource rents were modest before oil ({r21[FOCUS]:.1f}% of GDP, rank {rank_text(rents_rank, 'regional')} in the region), but fuels reached {fuel_share[FOCUS]:.0f}% of exports in {TRADE_YEAR}, "
                f"rank {rank_text(fuel_rank, 'regional')} in Sub-Saharan Africa."
            ),
            "rubric_rows": ["4.3", "4.4"],
            "script": SCRIPT,
        }
    )

    save_results("endowments", results)
    print("Years:", results["years"], "first oil", FIRST_OIL_YEAR, "abundance lecture", ABUNDANCE_LECTURE)
    print("PWT codes not World Bank economies (left out):", pwt_not_wb)
    print("K/L:", results["capital_per_worker"], kl_rank)
    print("hc:", results["human_capital"], hc_rank)
    print("ratios:", results["abundance_ratios"])
    print("rents:", results["rents_pct_gdp"], rents_rank, "SSA median", results["rents_ssa_median"])
    print("fuel share:", results["fuel_share_pct"], fuel_rank)
    print("literacy:", results["literacy"], lit_rank)
    print("K/L growth:", results["capital_per_worker_growth_pct"])


if __name__ == "__main__":
    main()
