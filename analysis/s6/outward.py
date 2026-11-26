"""Section 6, rows 6.6 and 6.7: does Senegal invest abroad, where, and how much relative to GDP.

- s6-outward-stock-gdp and s6-outflows-gdp: UNCTAD outward stock and outflows over WDI GDP, 2003-2025
  (2025 preliminary), Senegal against peers and Sub-Saharan Africa.
- s6-outward-destinations: Senegal's own report (IMF DIP official, end-2022) against partners' reports
  (IMF DIP derived, end-2024), by destination economy.
No approved source splits Senegal's outward FDI by sector, so "which sectors" is answered as no data.

Writes the three charts and analysis/s6/facts/outward.json.
Run: .venv/bin/python analysis/s6/outward.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s6/outward.py"
NAMES = c.names()
TOP = 8
YEARS = list(range(c.FIRST_YEAR, c.PRELIM_YEAR + 1))


def dip(measure: str, data_type: str) -> pd.DataFrame:
    fb = c.load("fdi_by_source.csv")
    return fb[(fb["iso3"] == c.FOCUS) & fb["source"].str.startswith("IMF DIP") & fb["data_type"].str.startswith(data_type)
              & (fb["measure"] == measure)].copy()


def view(d: pd.DataFrame, year: int) -> dict:
    y = d[d["year"] == year]
    tot = float(y.loc[y["counterpart_type"] == "world total", "value"].iloc[0])
    ns = y.loc[y["counterpart_type"] == "not specified (incl. confidential)", "value"]
    ssa = y.loc[(y["counterpart_type"] == "group or territory") & (y["counterpart"] == "Sub-Saharan Africa"), "value"]
    eco = y[(y["counterpart_type"] == "economy") & y["counterpart_iso3"].notna()]
    vals = {r.counterpart_iso3: (None if pd.isna(r.value) else float(r.value)) for r in eco.itertuples()}
    conf = sorted(r.counterpart_iso3 for r in eco.itertuples() if isinstance(r.flag, str) and "confidential" in r.flag)
    return {"total": tot, "not_specified": float(ns.iloc[0]) if len(ns) else None,
            "ssa_group": float(ssa.iloc[0]) if len(ssa) else None, "values": vals, "confidential": conf}


def bloc_members(year: int) -> set[str]:
    """WAEMU or ECOWAS members in a given year, from config/peers.json (exit dates applied)."""
    p = c.peers_config()
    out = set(p["bloc_facts"]["WAEMU"]["members"]) | set(p["bloc_facts"]["ECOWAS"]["members"])
    for iso, d in p["countries"].items():
        if d.get("ecowas_exit") and int(d["ecowas_exit"][:4]) > year:
            out.add(iso)
    return out


def ratio_chart(measure: str) -> dict:
    """Series, ranks and published-% differences for one UNCTAD measure over WDI GDP."""
    pct = c.pct_of_wdi_gdp(measure)
    usd = c.unctad_usd(measure)
    pub = c.unctad_pct_published(measure)
    ssa = c.ssa_ratio(measure)
    sen = pct.loc[c.FOCUS]
    # every economy and the regional aggregate: final years, then a separate preliminary 2025 series (G1.4)
    series = c.split_prelim(NAMES[c.FOCUS], c.FOCUS, sen, YEARS)
    for iso in [i for i in c.switcher_isos() if i != c.FOCUS]:
        if iso in pct.index:
            series += c.split_prelim(NAMES.get(iso, iso), iso, pct.loc[iso], YEARS)
    series += c.split_prelim(f"{NAMES[c.SSA_CODE]} (sum of economies)", c.SSA_CODE, ssa, YEARS)
    r_last = c.both_ranks(pct[c.LAST_FINAL], c.FOCUS, c.LAST_FINAL)
    full = pct[c.AVG_FINAL]
    avg = full[full.notna().sum(axis=1) == len(c.AVG_FINAL)].mean(axis=1)
    r_avg = c.both_ranks(avg, c.FOCUS, c.AVG_FINAL[-1])
    diff = (sen - pub.loc[c.FOCUS]).reindex(YEARS)
    differs = [y for y in YEARS if pd.notna(diff[y]) and abs(diff[y]) >= c.DIFF_PTS]
    return {"series": series, "pct": pct, "usd": usd, "ssa": ssa, "sen": sen, "rank_last": r_last, "rank_avg": r_avg,
            "avg": avg, "differs": differs, "pub": pub}


def main() -> None:
    f = c.fmt
    stock = ratio_chart("outward_stock")
    flow = ratio_chart("outflow")
    ss, fs = stock["sen"], flow["sen"]
    su, fu = stock["usd"].loc[c.FOCUS], flow["usd"].loc[c.FOCUS]
    inflow_pct = c.pct_of_wdi_gdp("inflow").loc[c.FOCUS]
    instock_pct = c.pct_of_wdi_gdp("inward_stock").loc[c.FOCUS]

    off = dip("outward_position", "official")
    der = dip("outward_position", "derived")
    off_last, der_last = int(off["year"].max()), int(der["year"].max())
    o, d = view(off, off_last), view(der, der_last)
    blocs = bloc_members(off_last)
    blocs_d = bloc_members(der_last)
    o_vals = {k: v for k, v in o["values"].items() if v is not None}
    d_vals = {k: v for k, v in d["values"].items() if v is not None}
    # the largest destinations: a value the IMF publishes as zero (flag "reported zero") is never among them
    o_top = sorted([k for k in o_vals if o_vals[k] != 0], key=lambda k: -o_vals[k])[:TOP]
    d_top = sorted([k for k in d_vals if d_vals[k] != 0], key=lambda k: -d_vals[k])[:TOP]
    o_bloc = sum(v for k, v in o_vals.items() if k in blocs)
    d_bloc = sum(v for k, v in d_vals.items() if k in blocs_d)
    # which of the partners' largest destinations Senegal's own report does not list at all
    d_top3 = d_top[:3]
    d_top3_new = [k for k in d_top3 if k not in o_vals]
    d_new = [k for k in d_top if k not in o_vals]
    # what was searched for a sector split (sectors.py runs first)
    searched = c.read_facts("sectors")["searched"]

    gm = c.load("fdi_greenfield_ma.csv")
    def tot(measure: str) -> float:
        x = gm[(gm["iso3"] == c.FOCUS) & (gm["measure"] == measure) & gm["year"].isin(c.AVG_PRELIM)]
        return float(x["value"].sum())
    abroad = {"gf_n": tot("greenfield_number_by_source"), "gf_v": tot("greenfield_value_by_source"),
              "ma_n": tot("ma_net_purchases_number"), "ma_v": tot("ma_net_purchases_value")}

    facts = {
        "stock_pct": {str(y): float(ss[y]) for y in YEARS}, "stock_usd": {str(y): float(su[y]) for y in YEARS},
        "flow_pct": {str(y): float(fs[y]) for y in YEARS}, "flow_usd": {str(y): float(fu[y]) for y in YEARS},
        "flow_avg_final": float(flow["avg"][c.FOCUS]), "stock_ssa_last": float(stock["ssa"][c.LAST_FINAL]),
        "flow_ssa_avg_final": float(flow["ssa"][c.AVG_FINAL].mean()),
        "stock_rank_last": stock["rank_last"], "flow_rank_last": flow["rank_last"], "flow_rank_avg": flow["rank_avg"],
        "stock_peers_last": {iso: float(stock["pct"].at[iso, c.LAST_FINAL]) for iso in c.peer_isos()[1:]},
        "inflow_vs_outflow_last": {"inflow_pct": float(inflow_pct[c.LAST_FINAL]), "outflow_pct": float(fs[c.LAST_FINAL])},
        "instock_vs_outstock_last": {"in": float(instock_pct[c.LAST_FINAL]), "out": float(ss[c.LAST_FINAL])},
        "stock_pub_differs": stock["differs"], "flow_pub_differs": flow["differs"],
        "official_year": off_last, "official_total": o["total"], "official_not_specified": o["not_specified"],
        "official_ssa_group": o["ssa_group"], "official_ssa_share": o["ssa_group"] / o["total"] * 100,
        "official_bloc_share": o_bloc / o["total"] * 100,
        "official_top": [{"iso3": k, "name": NAMES.get(k, k), "value": o_vals[k], "share": o_vals[k] / o["total"] * 100}
                         for k in o_top],
        "derived_year": der_last, "derived_total": d["total"], "derived_ssa_group": d["ssa_group"],
        "derived_ssa_share": d["ssa_group"] / d["total"] * 100, "derived_bloc_share": d_bloc / d["total"] * 100,
        "derived_top": [{"iso3": k, "name": NAMES.get(k, k), "value": d_vals[k], "share": d_vals[k] / d["total"] * 100}
                        for k in d_top],
        "derived_confidential": d["confidential"],
        "derived_top3": d_top3, "derived_top3_new": d_top3_new, "derived_new_in_top": d_new,
        "unctad_vs_dip_outward": {"year": off_last, "unctad": float(su[off_last]), "dip": o["total"]},
        "abroad_window": [c.AVG_PRELIM[0], c.AVG_PRELIM[-1]], "abroad": abroad,
        "sectors": "no data",
    }
    c.write_facts("outward", facts)
    rs, rf, ra = stock["rank_last"], flow["rank_last"], flow["rank_avg"]

    # ------------------------------------------------------------ chart: outward stock % of GDP
    c.write_chart({
        "id": "s6-outward-stock-gdp",
        "title": f"Senegal's outward FDI stock relative to GDP, {YEARS[0]}-{YEARS[-1]} ({c.PRELIM_YEAR} preliminary)",
        "subtitle": "UNCTAD outward stock over World Bank GDP, end of year",
        "type": "line",
        "x_label": "Year (end of year)",
        "y_label": "Outward FDI stock, % of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "preliminary_x": [c.PRELIM_YEAR],
        "data": {"series": stock["series"]},
        "rank": {"global": rs["rule"]["global"], "global_n": rs["rule"]["global_n"], "regional": rs["rule"]["regional"],
                 "regional_n": rs["rule"]["regional_n"], "year": c.LAST_FINAL,
                 "index": "Outward FDI stock, % of GDP (1 = highest)"},
        "sources": [c.src_unctad(), c.src_gdp(), c.src_dip(), c.src_pop(), c.src_regions()],
        "note": (f"UNCTAD outward FDI stock (what Senegalese firms own abroad, at book value), current US dollars, over WDI GDP. "
                 f"For the end of {off_last} UNCTAD has {f(su[off_last])} million US dollars and Senegal's own report to the IMF "
                 f"{f(o['total'])} million. {c.differs_text(stock['differs'])} {c.PRELIM_YEAR} is preliminary for every "
                 f"economy, so each economy's {c.PRELIM_YEAR} segment is a separate, lighter series. "
                 f"{c.rule_text()}"),
        "takeaway": (f"Senegal does invest abroad, but little: its outward FDI stock was {f(ss[c.LAST_FINAL])}% of GDP at the "
                     f"end of {c.LAST_FINAL} ({f(su[c.LAST_FINAL])} million US dollars), against an inward stock of "
                     f"{f(instock_pct[c.LAST_FINAL])}%. It ranks {c.rank_text(rs['rule'])}."),
        "rubric_rows": ["6.7", "6.6"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: outflows % of GDP
    c.write_chart({
        "id": "s6-outflows-gdp",
        "title": f"Senegal's FDI outflows relative to GDP, {YEARS[0]}-{YEARS[-1]} ({c.PRELIM_YEAR} preliminary)",
        "subtitle": "UNCTAD outflows over World Bank GDP",
        "type": "line",
        "x_label": "Year",
        "y_label": "FDI outflows, % of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "preliminary_x": [c.PRELIM_YEAR],
        "data": {"series": flow["series"]},
        "rank": {"global": ra["rule"]["global"], "global_n": ra["rule"]["global_n"], "regional": ra["rule"]["regional"],
                 "regional_n": ra["rule"]["regional_n"], "year": f"{c.AVG_FINAL[0]}-{c.AVG_FINAL[-1]}",
                 "index": "FDI outflows, % of GDP, ten-year average (1 = highest)"},
        "sources": [c.src_unctad(), c.src_gdp(), c.src_pop(), c.src_regions()],
        "note": (f"UNCTAD outward FDI flows (new investment abroad by Senegalese firms, net of disinvestment), current US dollars, "
                 f"over WDI GDP. Yearly outflows are small and swing, so the rank uses the {c.AVG_FINAL[0]}-{c.AVG_FINAL[-1]} "
                 f"average (economies with all {c.num_word(len(c.AVG_FINAL))} years). In {c.LAST_FINAL} alone Senegal ranked "
                 f"{c.rank_text(rf['rule'])}. {c.differs_text(flow['differs'])} {c.PRELIM_YEAR} is preliminary for every "
                 f"economy, so each economy's {c.PRELIM_YEAR} segment is a separate, lighter series. "
                 f"{c.rule_text()}"),
        "takeaway": (f"Senegal's FDI outflows averaged {f(flow['avg'][c.FOCUS], 2)}% of GDP over {c.AVG_FINAL[0]}-{c.AVG_FINAL[-1]}, "
                     f"against {f(facts['flow_ssa_avg_final'], 2)}% for Sub-Saharan Africa, and were {f(fu[c.LAST_FINAL])} million "
                     f"US dollars in {c.LAST_FINAL}, only {f(float(fs[c.LAST_FINAL]) / float(inflow_pct[c.LAST_FINAL]) * 100)}% of "
                     f"that year's inflows. The ten-year average ranks {c.rank_text(ra['rule'])}."),
        "rubric_rows": ["6.7"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: destinations
    cats = list(dict.fromkeys(o_top + d_top))
    labels = [NAMES.get(k, k) for k in cats] + ["Not specified, incl. confidential"]
    c.write_chart({
        "id": "s6-outward-destinations",
        "title": f"Where Senegal invests abroad: Senegal's report (end-{off_last}) and partners' reports (end-{der_last})",
        "subtitle": "Outward direct investment position by destination economy, million US dollars",
        "type": "bar",
        "x_label": "Destination economy (immediate)",
        "y_label": "Outward FDI position, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": [
            {"name": f"Senegal's own report, end-{off_last}", "iso3": c.FOCUS, "x": labels,
             "y": [o["values"].get(k) for k in cats] + [o["not_specified"]]},
            {"name": f"Partners' reports (derived), end-{der_last}", "iso3": c.FOCUS, "x": labels,
             "y": [d["values"].get(k) for k in cats] + [None]},
        ]},
        "sources": [c.src_dip(), c.src_wir_table("13", "value of announced greenfield FDI projects by source"),
                    c.src_wir_table("16", "number of announced greenfield FDI projects by source"),
                    c.src_wir_table("06", "value of net cross-border M&A purchases by economy of purchaser"),
                    c.src_wir_table("08", "number of net cross-border M&A purchases by economy of purchaser")],
        "note": (f"IMF DIP outward positions by destination. Official: Senegal's own report, latest end-{off_last}, total "
                 f"{f(o['total'])} million US dollars. Derived: what each destination economy reports as investment from "
                 f"Senegal, end-{der_last}, total {f(d['total'])} million, missing destinations that keep figures confidential "
                 f"({c.names_list([c.nm(k) for k in d['confidential']])}). WAEMU and ECOWAS membership is for the year shown "
                 f"(config/peers.json). "
                 + (f"Of the {c.num_word(len(d_top))} largest destinations in the partners' reports, Senegal's own report "
                    f"does not list {c.names_list([c.nm(k) for k in d_new])}. " if d_new else "")
                 + f"No source splits Senegal's outward FDI by sector. We searched "
                 f"{searched['text']}. Over "
                 f"{c.AVG_PRELIM[0]}-{c.AVG_PRELIM[-1]} Senegalese firms announced {f(abroad['gf_n'], 0)} greenfield projects "
                 f"abroad worth {f(abroad['gf_v'])} million US dollars and made {f(abroad['ma_n'], 0)} net cross-border "
                 f"acquisitions worth {f(abroad['ma_v'])} million (UNCTAD), but these tables give no sector by country either."),
        "takeaway": (f"Senegal's outward FDI is mostly regional: in its own {off_last} report, "
                     f"{f(facts['official_ssa_share'], 0)}% is in Sub-Saharan Africa and {f(facts['official_bloc_share'], 0)}% in "
                     f"WAEMU or ECOWAS countries, led by {c.names_list([c.nm(k) for k in o_top[:3]])}. Partners' reports for "
                     f"{der_last} put {c.names_list([c.nm(k) for k in d_top3])} first, and "
                     + (f"of these only {c.names_list([c.nm(k) for k in d_top3_new])} "
                        f"{'is' if len(d_top3_new) == 1 else 'are'} missing from Senegal's own report."
                        if d_top3_new else "all of them are in Senegal's own report too.")
                     + " No source says which sectors the money goes to."),
        "rubric_rows": ["6.6"],
        "script": SCRIPT,
    })
    print("outward: stock", round(ss[c.LAST_FINAL], 2), "rank", rs["rule"], "flows avg", round(flow["avg"][c.FOCUS], 3), ra["rule"],
          "official ssa share", round(facts["official_ssa_share"], 1), "bloc", round(facts["official_bloc_share"], 1))


if __name__ == "__main__":
    main()
