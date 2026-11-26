"""Section 6, row 6.2: the inward FDI stock and who holds it.

- s6-inward-stock-gdp: UNCTAD inward stock over WDI GDP, 2003-2025, Senegal against peers (2025 preliminary).
- s6-stock-by-source: Senegal's own report (IMF DIP official, end-2022, the latest) against partners' reports
  (IMF DIP derived, end-2024), top economies.
- s6-stock-source-trend: Senegal's own report by economy, 2011-2022, gaps left where Senegal did not report or did
  not list the economy.
- s6-stock-source-mirror: same year (2022), Senegal's report against each partner's report.
Values the IMF publishes as 0.0 (flag "reported zero" in the clean file) are drawn as zeros, and each note names them.

The DIP records the immediate investor, not the ultimate owner. UNCTAD names the Netherlands and Mauritius as
investment hubs (citations.py), so their positions may belong to firms based elsewhere.

Writes the four charts and analysis/s6/facts/sources.json.
Run: .venv/bin/python analysis/s6/sources.py
"""
from __future__ import annotations

import pandas as pd

import common as c
import exclusions as ex

SCRIPT = "analysis/s6/sources.py"
NAMES = c.names()
TOP = 8          # economies per view in the bar chart
TREND_TOP = 5    # economies in the trend chart
HUBS = [iso for iso, _, (reason, _, _, _) in ex.FINANCIAL_CENTRES if "hub" in reason]
REPORTED_ZERO = "reported zero"   # the clean file's flag on a value the IMF publishes as 0.0


def dip(measure: str, data_type: str) -> pd.DataFrame:
    fb = c.load("fdi_by_source.csv")
    return fb[(fb["iso3"] == c.FOCUS) & fb["source"].str.startswith("IMF DIP") & fb["data_type"].str.startswith(data_type)
              & (fb["measure"] == measure)].copy()


def imf_zeros_kept() -> bool:
    """True when the clean file keeps the values the IMF publishes as 0.0 (flag "reported zero"), so a missing IMF
    partner row means no figure, not a hidden zero. Reads the flag, not the values: a tiny value can round to 0.0."""
    fb = c.load("fdi_by_source.csv")
    return bool((fb.loc[fb["source"].str.startswith("IMF DIP"), "flag"] == REPORTED_ZERO).any())


def check_zero_flags(d: pd.DataFrame, what: str) -> None:
    """Stop if a 0.0 lacks the flag, or the flag sits on another value: the notes call every zero a reported zero."""
    odd = d[(d["value"] == 0) != (d["flag"] == REPORTED_ZERO)]
    if len(odd):
        raise ValueError(f"{what}: {len(odd)} rows where a 0.0 and the '{REPORTED_ZERO}' flag disagree, "
                         f"for example {odd[['year', 'counterpart', 'value', 'flag']].head(3).values.tolist()}")


def view(d: pd.DataFrame, year: int) -> dict:
    """Total, not-specified, economies (value or confidential flag) for one year."""
    y = d[d["year"] == year]
    tot = float(y.loc[y["counterpart_type"] == "world total", "value"].iloc[0])
    ns = y.loc[y["counterpart_type"] == "not specified (incl. confidential)", "value"]
    eco = y[(y["counterpart_type"] == "economy") & y["counterpart_iso3"].notna()]
    vals = {r.counterpart_iso3: (None if pd.isna(r.value) else float(r.value)) for r in eco.itertuples()}
    conf = sorted(r.counterpart_iso3 for r in eco.itertuples() if isinstance(r.flag, str) and "confidential" in r.flag)
    return {"total": tot, "not_specified": float(ns.iloc[0]) if len(ns) else None, "values": vals, "confidential": conf}


def top(v: dict, n: int) -> list[str]:
    """The n economies with the largest positions. A reported zero is never among the largest."""
    vals = {k: x for k, x in v["values"].items() if x is not None and x != 0}
    return sorted(vals, key=lambda k: -vals[k])[:n]


def status(k: str, v: dict) -> tuple[str, float | None]:
    """How a partner appears in a derived view: confidential, a reported zero, a value, or not reported."""
    if k in v["confidential"]:
        return "confidential", None
    if v["values"].get(k) == 0:
        return "zero", 0.0
    if v["values"].get(k) is not None:
        return "value", v["values"][k]
    return "not reported", None


def zero_who(off_zero: list[str], der_zero: list[str], off_year: int, der_year: int) -> str:
    """Who reports zero: 'Indonesia reports zero for the end of 2024', 'Senegal reports zero for X for the end of 2022'."""
    parts = []
    if der_zero:
        parts.append(f"{c.names_list([c.nm(k) for k in der_zero])} {'reports' if len(der_zero) == 1 else 'report'} "
                     f"zero for the end of {der_year}")
    if off_zero:
        parts.append(f"Senegal reports zero for {c.names_list([c.nm(k) for k in off_zero])} for the end of {off_year}")
    return c.names_list(parts)


def gap_phrase(keys: list[str], v: dict) -> str:
    """'the United Kingdom keeps its figure confidential and Australia reports only 0.6 million'."""
    conf = [k for k in keys if status(k, v)[0] == "confidential"]
    zero = [k for k in keys if status(k, v)[0] == "zero"]
    vals = [k for k in keys if status(k, v)[0] == "value"]
    none = [k for k in keys if status(k, v)[0] == "not reported"]
    parts = []
    if conf:
        who = c.names_list([c.nm(k) for k in conf])
        parts.append(f"{who} {'keeps its figure' if len(conf) == 1 else 'keep their figures'} confidential")
    if zero:
        parts.append(f"{c.names_list([c.nm(k) for k in zero])} {'reports' if len(zero) == 1 else 'report'} zero")
    for k in vals:
        parts.append(f"{c.nm(k)} reports only {c.fmt(status(k, v)[1])} million US dollars")
    if none:
        who = c.names_list([c.nm(k) for k in none])
        parts.append(f"{who} {'does' if len(none) == 1 else 'do'} not report")
    return c.names_list(parts)


def main() -> None:
    f = c.fmt
    off = dip("inward_position", "official")
    der = dip("inward_position", "derived")
    off_last = int(off["year"].max())
    der_last = int(der["year"].max())
    off_years = sorted(int(y) for y in off["year"].unique())
    # The clean file keeps the values the IMF publishes as 0.0, flagged "reported zero" (it used to drop them, so a
    # gap could be either). A 0.0 passes through view() as 0 and is drawn as a zero. The notes below say what a gap
    # and a zero mean, and name the zeros each chart shows. If a clean file ever drops the zeros again (no flag), the
    # notes switch back to "not listed, or reported as zero".
    zeros_kept = imf_zeros_kept()
    check_zero_flags(off, "Senegal's own reports (official, inward)")
    check_zero_flags(der, "partners' reports (derived, inward)")
    o = view(off, off_last)
    d = view(der, der_last)
    d_same = view(der, off_last)
    o_first = view(off, off_years[0])

    # ------------------------------------------------------------ shares and the shift in sources
    o_share = {k: v / o["total"] * 100 for k, v in o["values"].items() if v is not None}
    d_share = {k: v / d["total"] * 100 for k, v in d["values"].items() if v is not None}
    o_top, d_top = top(o, TOP), top(d, TOP)
    trend_iso = top(o, TREND_TOP)
    fra0, fra1 = o_first["values"].get("FRA"), o["values"].get("FRA")
    hubs_in_off = [h for h in HUBS if o["values"].get(h)]
    hub_share = sum(o_share.get(h, 0) for h in hubs_in_off)
    # the build-up starts the year intercompany debt became more than half of inflows (instruments.py)
    build_start = c.read_facts("instruments")["debt_over_half_since"]
    rise_from = max(y for y in off_years if y <= build_start)
    o_rise = view(off, rise_from)
    grew = [k for k in trend_iso if k != "FRA" and o_rise["values"].get(k) is not None]
    new_listed = [k for k in trend_iso if k != "FRA" and o_rise["values"].get(k) is None]
    big3 = o_top[:3]
    der_missing = [k for k in big3 if k not in d_top[:2]]
    same_missing = [k for k in big3 if status(k, d_same)[0] != "value"]

    # ------------------------------------------------------------ stock relative to GDP (UNCTAD over WDI GDP)
    pct = c.pct_of_wdi_gdp("inward_stock")
    usd = c.unctad_usd("inward_stock")
    pub = c.unctad_pct_published("inward_stock")
    ssa = c.ssa_ratio("inward_stock")
    years = list(range(c.FIRST_YEAR, c.PRELIM_YEAR + 1))
    sen = pct.loc[c.FOCUS]
    r_last = c.both_ranks(pct[c.LAST_FINAL], c.FOCUS, c.LAST_FINAL)
    r_pre = c.both_ranks(pct[c.PRELIM_YEAR], c.FOCUS, c.PRELIM_YEAR)
    un_vs_dip = {str(y): {"unctad": float(usd.at[c.FOCUS, y]), "dip_official": view(off, y)["total"]} for y in off_years}
    diff = (sen - pub.loc[c.FOCUS]).reindex(years)
    differs = [y for y in years if pd.notna(diff[y]) and abs(diff[y]) >= c.DIFF_PTS]

    facts = {
        "official_year": off_last, "derived_year": der_last, "official_years": off_years, "zeros_kept": zeros_kept,
        "official_total": o["total"], "official_not_specified": o["not_specified"],
        "official_not_specified_share": o["not_specified"] / o["total"] * 100,
        "official_top": [{"iso3": k, "name": NAMES.get(k, k), "value": o["values"][k], "share": o_share[k]} for k in o_top],
        "derived_total": d["total"],
        "derived_top": [{"iso3": k, "name": NAMES.get(k, k), "value": d["values"][k], "share": d_share[k]} for k in d_top],
        "derived_confidential": d["confidential"],
        "derived_confidential_names": [NAMES.get(k, k) for k in d["confidential"]],
        "derived_same_year_total": d_same["total"],
        "derived_same_year_confidential": d_same["confidential"],
        "france": {"first_year": off_years[0], "first": fra0, "first_share": fra0 / o_first["total"] * 100,
                   "last": fra1, "last_share": o_share["FRA"]},
        "rise": {"from_year": rise_from, "to_year": off_last, "build_start": build_start,
                 "by_iso": {k: {"from": o_rise["values"].get(k), "to": o["values"].get(k)} for k in trend_iso},
                 "grew": grew, "new_listed": new_listed,
                 "total_from": o_rise["total"], "total_to": o["total"]},
        "big3_official": big3,
        "big3_status_derived_last": {k: status(k, d)[0] for k in big3},
        "big3_status_derived_same_year": {k: status(k, d_same)[0] for k in big3},
        "australia_derived_last": d["values"].get("AUS"),
        "hubs_in_official": hubs_in_off, "hub_share_official": hub_share,
        "unctad_vs_dip": un_vs_dip,
        "stock_pct": {str(y): float(sen[y]) for y in years},
        "stock_usd": {str(y): float(usd.at[c.FOCUS, y]) for y in years},
        "ssa_stock_pct": {str(y): float(ssa[y]) for y in years if y in ssa.index},
        "peers_stock_pct_last": {iso: float(pct.at[iso, c.LAST_FINAL]) for iso in c.peer_isos()[1:]},
        "unctad_pub_differs_years": differs,
        "unctad_pub_last": float(pub.at[c.FOCUS, c.LAST_FINAL]),
        "rank_last": r_last, "rank_prelim": r_pre,
    }

    # ------------------------------------------------------------ mirror table (same year)
    mirror_iso = list(dict.fromkeys(top(o, TOP) + [k for k in top(d_same, TOP) if k not in top(o, TOP)]))
    rows = []
    mirror = {}
    for k in mirror_iso:
        ov = o["values"].get(k)
        if k in d_same["confidential"]:
            dv_txt, dv = "confidential", None
        elif k in d_same["values"] and d_same["values"][k] is not None:
            dv = d_same["values"][k]
            dv_txt = f(dv)
        else:
            dv_txt, dv = "not reported", None
        ratio = (f"{f(ov / dv, 1)} times" if ov and dv and dv > 0 else "")
        mirror[k] = {"official": ov, "derived": dv, "derived_text": dv_txt}
        hub = " (UNCTAD-named hub)" if k in HUBS else ""
        rows.append([NAMES.get(k, k) + hub, f(ov) if ov is not None else "not listed", dv_txt, ratio])
    rows.append(["Total, all economies", f(o["total"]), f(d_same["total"]),
                 f"{f(o['total'] / d_same['total'], 1)} times"])
    # a 0.0 cell is a reported zero, not a small figure rounded down: the note names who reports it
    mirror_zero = zero_who([k for k in mirror_iso if mirror[k]["official"] == 0],
                           [k for k in mirror_iso if mirror[k]["derived"] == 0], off_last, off_last)
    facts["mirror"] = mirror
    facts["mirror_year"] = off_last
    # in which years each big investor's own report is confidential, reported as zero, or has a figure (derived view)
    flags = {}
    for k in big3:
        dk = der[der["counterpart_iso3"] == k]
        conf_y = sorted(int(y) for y, fl in zip(dk["year"], dk["flag"]) if isinstance(fl, str) and "confidential" in fl)
        val_y = sorted(int(y) for y, v in zip(dk["year"], dk["value"]) if pd.notna(v) and v != 0)
        zero_y = sorted(int(y) for y, v in zip(dk["year"], dk["value"]) if pd.notna(v) and v == 0)
        flags[k] = {"confidential_years": conf_y, "value_years": val_y, "zero_years": zero_y}
    facts["derived_flags_big3"] = flags
    c.write_facts("sources", facts)

    # ------------------------------------------------------------ chart: inward stock % of GDP
    # every economy and the regional aggregate: final years, then a separate preliminary 2025 series (G1.4)
    series = c.split_prelim(NAMES[c.FOCUS], c.FOCUS, sen, years)
    for iso in [i for i in c.switcher_isos() if i != c.FOCUS]:
        if iso in pct.index:
            series += c.split_prelim(NAMES.get(iso, iso), iso, pct.loc[iso], years)
    series += c.split_prelim(f"{NAMES[c.SSA_CODE]} (sum of economies)", c.SSA_CODE, ssa, years)
    uv = un_vs_dip[str(off_last)]
    c.write_chart({
        "id": "s6-inward-stock-gdp",
        "title": f"Inward FDI stock relative to GDP, {years[0]}-{years[-1]} ({c.PRELIM_YEAR} preliminary)",
        "subtitle": "UNCTAD inward stock over World Bank GDP, end of year",
        "type": "line",
        "x_label": "Year (end of year)",
        "y_label": "Inward FDI stock, % of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "preliminary_x": [c.PRELIM_YEAR],
        "data": {"series": series},
        "sources": [c.src_unctad(), c.src_gdp(), c.src_dip(), c.src_pop(), c.src_regions()],
        "note": (f"UNCTAD inward FDI stock (positions at the end of the year, at book value), current US dollars, over WDI GDP. "
                 f"Sub-Saharan Africa is the sum over the sum for the World Bank's Sub-Saharan economies with both figures. "
                 f"Stocks from different publishers differ: for the end of {off_last} UNCTAD has {f(uv['unctad'])} million US "
                 f"dollars for Senegal, Senegal's own report to the IMF {f(uv['dip_official'])} million. "
                 f"{c.differs_text(differs)} {c.PRELIM_YEAR} is "
                 f"preliminary for every economy, so each economy's {c.PRELIM_YEAR} segment is a separate, lighter series. "
                 f"Book value misses know-how, brands and technology, so the stock understates what foreign firms "
                 f"bring. {c.rule_text()}"),
        "takeaway": (f"The stock of foreign direct investment in Senegal reached {f(sen[c.LAST_FINAL])}% of GDP at the end of "
                     f"{c.LAST_FINAL}, up from {f(sen[c.AVG_FINAL[0]])}% in {c.AVG_FINAL[0]}, and ranks "
                     f"{c.rank_text(r_last['rule'])}. Sub-Saharan Africa's was {f(ssa[c.LAST_FINAL])}%."),
        "rank": {"global": r_last["rule"]["global"], "global_n": r_last["rule"]["global_n"],
                 "regional": r_last["rule"]["regional"], "regional_n": r_last["rule"]["regional_n"],
                 "year": c.LAST_FINAL, "index": "Inward FDI stock, % of GDP (1 = highest)"},
        "rubric_rows": ["6.2"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: stock by source, official vs derived
    cats = list(dict.fromkeys(o_top + d_top))
    labels = [NAMES.get(k, k) for k in cats] + ["Not specified, incl. confidential"]
    y_off = [o["values"].get(k) for k in cats] + [o["not_specified"]]
    y_der = [d["values"].get(k) for k in cats] + [None]
    # a bar of exactly 0 has no length, so the site draws a '0' at the axis in its place, and nothing for a missing bar.
    # The note says so and names who reports each zero, so a reader can tell a zero from a missing figure.
    bar_zero = zero_who([k for k in cats if o["values"].get(k) == 0], [k for k in cats if d["values"].get(k) == 0],
                        off_last, der_last)
    top_o = facts["official_top"]
    c.write_chart({
        "id": "s6-stock-by-source",
        "title": f"Who holds FDI in Senegal: Senegal's report (end-{off_last}) and partners' reports (end-{der_last})",
        "subtitle": "Inward direct investment position by immediate investor economy, million US dollars",
        "type": "bar",
        "x_label": "Investor economy (immediate investor)",
        "y_label": "Inward FDI position, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": [
            {"name": f"Senegal's own report, end-{off_last}", "iso3": c.FOCUS, "x": labels, "y": y_off},
            {"name": f"Partners' reports (derived), end-{der_last}", "iso3": c.FOCUS, "x": labels, "y": y_der},
        ]},
        "sources": [c.src_dip(), c.src_oecd(),
                    c.src_wir2019(f"regional investment hubs (PDF p.{c.cpage('wir2019_hubs')}-{c.cpage('wir2019_mauritius_hub')})")],
        "note": (f"Official data are what Senegal's central bank reports about foreign money invested in Senegal. Derived (mirror) "
                 f"data flip the view: the IMF adds up what every other country says its own companies have invested in Senegal. "
                 f"Senegal's own reports stop at {off_last} and skip {c.years_text([y for y in range(off_years[0], off_last + 1) if y not in off_years])}, "
                 f"so the latest view is the derived one. It misses investors whose home countries keep the figure confidential "
                 f"({c.names_list([c.nm(k) for k in d['confidential']])} in {der_last}). Both views record the immediate investor, "
                 f"the company that holds the shares, not the ultimate owner. UNCTAD names the Netherlands and Mauritius as "
                 f"regional investment hubs ({c.cite('wir2019_hubs')}-{c.cpage('wir2019_mauritius_hub')}), so money recorded "
                 f"under them may come from firms based elsewhere. The chart shows the top {TOP} economies of each view. "
                 + ("A missing bar means that view has no figure for the economy: it is not listed, or its figure is "
                    "confidential." + (f" A figure of zero shows as a '0' at the axis: {bar_zero}." if bar_zero else "")
                    if zeros_kept else
                    "A missing bar means that view has no separate figure for the economy: not listed, reported as zero, "
                    "or confidential.")),
        "takeaway": (f"In Senegal's own report for {off_last}, {c.names_list([c.nm(t['iso3']) + ' (' + f(t['share']) + '%)' for t in top_o[:4]])} "
                     f"held the most FDI, and {f(facts['official_not_specified_share'])}% was not attributed to any economy. "
                     f"Partners' reports for {der_last} put "
                     f"{c.names_list([c.nm(k) + ' (' + f(d_share[k]) + '%)' for k in d_top[:2]])} first, but "
                     f"{gap_phrase(der_missing, d)}."),
        "rubric_rows": ["6.2"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: the shift in sources (official, by year)
    years_o = list(range(off_years[0], off_last + 1))
    t_series = []
    for k in trend_iso:
        vals = [None if yy not in off_years else view(off, yy)["values"].get(k) for yy in years_o]
        t_series.append({"name": NAMES.get(k, k), "iso3": k, "x": years_o, "y": vals})
    ns_vals = [None if yy not in off_years else view(off, yy)["not_specified"] for yy in years_o]
    t_series.append({"name": "Not specified, incl. confidential", "country": False, "x": years_o, "y": ns_vals})
    # the reported zeros the trend draws, named in the note: 'Australia in 2011-2012 and the Netherlands in 2012'
    trend_zero = {s["iso3"]: [x for x, v in zip(s["x"], s["y"]) if v == 0] for s in t_series[:len(trend_iso)]}
    trend_zero_txt = c.names_list([f"{c.nm(k)} in {c.years_text(ys)}" for k, ys in trend_zero.items() if ys])
    facts["trend_zero_points"] = {k: ys for k, ys in trend_zero.items() if ys}
    rise = facts["rise"]["by_iso"]
    grew_parts = ([f"{c.poss(grew[0])} holdings rose from {f(rise[grew[0]]['from'], 0)} to "
                   f"{f(rise[grew[0]]['to'], 0)} million"] if grew else [])
    grew_parts += [f"{c.poss(k)} from {f(rise[k]['from'], 0)} to {f(rise[k]['to'], 0)} million" for k in grew[1:]]
    grew_txt = c.names_list(grew_parts)
    new_txt = (f", and {c.names_list([c.nm(k) for k in new_listed])}, not listed separately in {rise_from}, "
               f"reached {c.names_list([f(rise[k]['to'], 0) for k in new_listed])} million" if new_listed else "")
    c.write_chart({
        "id": "s6-stock-source-trend",
        "title": f"Senegal's inward FDI stock by investor economy, {years_o[0]}-{off_last}",
        "subtitle": f"Senegal's own reports to the IMF, the {TREND_TOP} largest investors at the end of {off_last}",
        "type": "line",
        "x_label": "Year (end of year)",
        "y_label": "Inward FDI position, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": t_series},
        "sources": [c.src_dip()],
        "note": (f"IMF DIP, official data reported by Senegal, by immediate investor. Senegal did not report for "
                 f"{c.years_text([y for y in years_o if y not in off_years])}, so the lines break there. "
                 + ("In the years it reported, an economy with no point was not listed separately"
                    + (f", and a point at zero is a figure Senegal reported as zero ({trend_zero_txt}). " if trend_zero_txt
                       else ". ")
                    if zeros_kept else
                    "An economy with no point in a year has no separate figure that year: it was not listed, or reported "
                    "as zero. ")
                 + f"Shares are of the total for all economies "
                 f"({f(o_first['total'])} million US dollars in {off_years[0]}, {f(o['total'])} million in {off_last})."),
        "takeaway": (f"France's holdings grew from {f(fra0, 0)} million US dollars in {off_years[0]} to {f(fra1, 0)} million in "
                     f"{off_last}, but its share fell from {f(facts['france']['first_share'])}% to {f(facts['france']['last_share'])}%. "
                     f"During the debt-financed oil and gas build-up from {rise_from} to {off_last}, {grew_txt}{new_txt}."),
        "rubric_rows": ["6.2", "6.5"],
        "script": SCRIPT,
    })
    c.write_facts("sources", facts)

    # ------------------------------------------------------------ table: same-year mirror comparison
    c.write_chart({
        "id": "s6-stock-source-mirror",
        "title": f"The same stock seen from both sides, end-{off_last}",
        "subtitle": "Senegal's report against each investor economy's own report, million US dollars",
        "type": "table",
        "units": "million current US dollars",
        "data": {"columns": ["Investor economy", f"Senegal's report, end-{off_last}",
                             f"Investor economy's report, end-{off_last}", "Senegal's figure relative to the partner's"],
                 "rows": rows},
        "sources": [c.src_dip(), c.src_oecd(),
                    c.src_wir2019(f"regional investment hubs (PDF p.{c.cpage('wir2019_hubs')}-{c.cpage('wir2019_mauritius_hub')})")],
        "note": (f"Both columns are IMF DIP for the end of {off_last}: official (reported by Senegal) and derived (reported by "
                 f"each partner). 'Confidential' means the partner reports a figure but does not publish it. 'Not reported' means "
                 f"no figure. " + (f"A 0.0 is a reported zero, not a small figure rounded down: {mirror_zero}. " if mirror_zero
                                   else "")
                 + f"The two sides can differ because of confidentiality, different valuation, and because a firm may "
                 f"route its stake through a holding company in a third economy. Senegal's {off_last} report is its latest."),
        "takeaway": (f"For the end of {off_last}, Senegal records {f(o['total'])} million US dollars of FDI but its partners report "
                     f"only {f(d_same['total'])} million. Of the {c.num_word(len(big3))} largest investors in Senegal's report, "
                     f"{gap_phrase(same_missing, d_same)}, and "
                     f"{c.nm('NLD')} reports {f(d_same['values'].get('NLD'))} million against Senegal's "
                     f"{f(o['values'].get('NLD'))} million, a gap that fits UNCTAD's description of it as an investment hub."),
        "rubric_rows": ["6.2"],
        "script": SCRIPT,
    })
    print("sources: official", off_last, round(o["total"], 1), [(t["iso3"], round(t["share"], 1)) for t in top_o[:6]],
          "derived", der_last, round(d["total"], 1), "stock rank", r_last["rule"])


if __name__ == "__main__":
    main()
