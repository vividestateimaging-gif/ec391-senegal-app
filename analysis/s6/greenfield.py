"""Section 6, row 6.4: greenfield projects against cross-border M&A, Senegal and peers.

Greenfield values are announced capital spending on new projects (UNCTAD, based on fDi Markets). M&A values are
completed net cross-border deals (sales of local firms to foreign buyers, net of divestments). Neither is balance
of payments FDI, and the two are never added together.

Writes charts/s6-greenfield-ma.json, charts/s6-greenfield-ma-peers.json and analysis/s6/facts/greenfield.json.
Run: .venv/bin/python analysis/s6/greenfield.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s6/greenfield.py"
NAMES = c.names()
WIN = c.AVG_PRELIM   # the ten latest years of project data


def wide(gm: pd.DataFrame, measure: str) -> pd.DataFrame:
    d = gm[(gm["measure"] == measure) & (gm["row_type"] == "economy")].dropna(subset=["iso3"])
    return d.pivot_table(index="iso3", columns="year", values="value")


def main() -> None:
    f = c.fmt
    gm = c.load("fdi_greenfield_ma.csv")
    gv, gn = wide(gm, "greenfield_value_by_destination"), wide(gm, "greenfield_number_by_destination")
    mv, mn = wide(gm, "ma_net_sales_value"), wide(gm, "ma_net_sales_number")
    first_g = int(gv.columns.min())
    years = list(range(max(c.FIRST_YEAR, first_g), int(gv.columns.max()) + 1))
    gdp = c.gdp_usd()

    # greenfield value relative to GDP over the window: sum over sum, only with GDP in every year
    ratio = {}
    for iso in gv.index:
        if iso not in gdp.index:
            continue
        g = gdp.loc[iso, WIN]
        v = gv.loc[iso, WIN]
        if g.notna().all() and v.notna().all():
            ratio[iso] = float(v.sum() * 1e6 / g.sum() * 100)
    ratio = pd.Series(ratio)
    rk = c.both_ranks(ratio, c.FOCUS, WIN[-1])

    peers = c.peer_isos()
    tab = {}
    for iso in peers:
        tab[iso] = {"gf_n": float(gn.loc[iso, WIN].sum()), "gf_v": float(gv.loc[iso, WIN].sum()),
                    "ma_n": float(mn.loc[iso, WIN].sum()), "ma_v": float(mv.loc[iso, WIN].sum()),
                    "gf_pct_gdp": float(ratio.get(iso)) if iso in ratio.index else None}
    # sorted: a set's order changes with each process's string hashing, and the SSF value total sits on a 4-decimal
    # tie, so an unsorted sum flipped its stored value between runs (analysis/s6/explore_sum_order.py)
    ssa = [i for i in sorted(c.ssa_isos()) if i in gv.index]
    tab[c.SSA_CODE] = {"gf_n": float(gn.loc[[i for i in ssa if i in gn.index], WIN].sum().sum()),
                       "gf_v": float(gv.loc[ssa, WIN].sum().sum()),
                       "ma_n": float(mn.loc[[i for i in ssa if i in mn.index], WIN].sum().sum()),
                       "ma_v": float(mv.loc[[i for i in ssa if i in mv.index], WIN].sum().sum()),
                       "gf_pct_gdp": None, "n_economies": len(ssa)}
    sen_y = {y: {"gf_v": float(gv.at[c.FOCUS, y]), "gf_n": float(gn.at[c.FOCUS, y]),
                 "ma_v": float(mv.at[c.FOCUS, y]) if y in mv.columns else None,
                 "ma_n": float(mn.at[c.FOCUS, y]) if y in mn.columns else None} for y in years}
    best_gf_y = max(years, key=lambda y: sen_y[y]["gf_v"])
    ma_pos_years = [y for y in years if (sen_y[y]["ma_v"] or 0) > 0]
    neg_ma = [y for y in years if (sen_y[y]["ma_v"] or 0) < 0]
    deals_no_value = [y for y in years if (sen_y[y]["ma_n"] or 0) > 0 and (sen_y[y]["ma_v"] or 0) == 0]
    facts = {"window": [WIN[0], WIN[-1]], "years": [years[0], years[-1]], "table": tab, "rank": rk,
             "rank_above_names": [NAMES.get(i, i) for i in rk["above_rule"]],
             "sen_by_year": {str(y): v for y, v in sen_y.items()}, "best_gf_year": best_gf_y,
             "ma_positive_years": ma_pos_years, "ma_negative_years": neg_ma,
             "gf_per_ma_deal": tab[c.FOCUS]["gf_n"] / tab[c.FOCUS]["ma_n"] if tab[c.FOCUS]["ma_n"] else None,
             "value_ratio": tab[c.FOCUS]["gf_v"] / tab[c.FOCUS]["ma_v"] if tab[c.FOCUS]["ma_v"] else None}
    c.write_facts("greenfield", facts)

    # ------------------------------------------------------------ chart: Senegal by year
    t = tab[c.FOCUS]
    c.write_chart({
        "id": "s6-greenfield-ma",
        "title": f"Greenfield projects and cross-border acquisitions in Senegal, {years[0]}-{years[-1]}",
        "subtitle": "Announced greenfield project value and net cross-border M&A sales, million US dollars",
        "type": "bar",
        "x_label": "Year",
        "y_label": "Value, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": [
            {"name": "Announced greenfield projects (value)", "iso3": c.FOCUS, "x": years, "y": [sen_y[y]["gf_v"] for y in years]},
            {"name": "Net cross-border M&A sales (value)", "iso3": c.FOCUS, "x": years, "y": [sen_y[y]["ma_v"] for y in years]},
        ]},
        "sources": [c.src_wir_table("14", "value of announced greenfield FDI projects by destination"),
                    c.src_wir_table("17", "number of announced greenfield FDI projects by destination"),
                    c.src_wir_table("05", "value of net cross-border M&A sales by economy of seller"),
                    c.src_wir_table("07", "number of net cross-border M&A sales by economy of seller")],
        "note": (f"Greenfield: capital spending announced for new foreign projects in Senegal (UNCTAD, based on fDi Markets). "
                 f"Announcements may be delayed, scaled down or cancelled. M&A: completed purchases of Senegalese firms by foreign "
                 f"buyers, net of sales by foreign owners. Neither is balance of payments FDI and the two are not added. Net M&A "
                 f"was positive in only {c.num_word(len(ma_pos_years)) if len(ma_pos_years) <= 10 else len(ma_pos_years)} of "
                 f"the {len(years)} years ({c.years_text(ma_pos_years)}) and negative in {c.years_text(neg_ma)}. In "
                 f"{c.years_text(deals_no_value)} UNCTAD counts net deals but records no value for them. "
                 f"Over {WIN[0]}-{WIN[-1]} there were {f(t['gf_n'], 0)} greenfield projects and "
                 f"{f(t['ma_n'], 0)} net M&A deals."),
        "takeaway": (f"Foreign firms enter Senegal mainly by building new operations: over {WIN[0]}-{WIN[-1]}, "
                     f"{f(t['gf_n'], 0)} announced greenfield projects worth {c.bn(t['gf_v'])} billion US dollars against "
                     f"{f(t['ma_n'], 0)} net acquisitions worth {c.bn(t['ma_v'])} billion. The largest greenfield year was "
                     f"{best_gf_y} ({f(sen_y[best_gf_y]['gf_v'], 0)} million)."),
        "rubric_rows": ["6.4"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ table: peers over the window
    rows = []
    for iso in peers + [c.SSA_CODE]:
        d = tab[iso]
        name = NAMES[iso] if iso != c.SSA_CODE else f"{NAMES[c.SSA_CODE]} ({d['n_economies']} economies)"
        rows.append([name, f(d["gf_n"], 0), f(d["gf_v"], 0),
                     f(d["gf_pct_gdp"], 1) if d["gf_pct_gdp"] is not None else "",
                     f(d["ma_n"], 0), f(d["ma_v"], 0),
                     f(d["gf_n"] / d["ma_n"], 1) if d["ma_n"] > 0 else "no net deals"])
    peer_cmp = sorted(peers, key=lambda i: -(tab[i]["gf_pct_gdp"] or 0))
    sen_pos = peer_cmp.index(c.FOCUS) + 1
    others = [i for i in peers if i != c.FOCUS]
    all_more = all(tab[i]["gf_n"] > tab[i]["ma_n"] for i in others)
    peer_line = ("Each peer also had more greenfield projects than net acquisitions."
                 if all_more else "Not every peer had more greenfield projects than net acquisitions.")
    facts["peer_order_gf_pct_gdp"] = peer_cmp
    facts["peers_all_more_greenfield"] = all_more
    c.write_facts("greenfield", facts)
    c.write_chart({
        "id": "s6-greenfield-ma-peers",
        "title": f"Greenfield against M&A, Senegal and peers, {WIN[0]}-{WIN[-1]}",
        "subtitle": "Totals over ten years: announced greenfield projects and net cross-border M&A sales",
        "type": "table",
        "units": "number of projects or deals, million current US dollars, percent of GDP",
        "data": {"columns": ["Economy", "Greenfield projects (number)", "Greenfield value, million US$",
                             "Greenfield value, % of GDP", "Net M&A deals (number)", "Net M&A value, million US$",
                             "Greenfield projects per net M&A deal"],
                 "rows": rows},
        "rank": {"global": rk["rule"]["global"], "global_n": rk["rule"]["global_n"], "regional": rk["rule"]["regional"],
                 "regional_n": rk["rule"]["regional_n"], "year": f"{WIN[0]}-{WIN[-1]}",
                 "index": "Announced greenfield value, % of GDP (1 = highest)"},
        "sources": [c.src_wir_table("14", "value of announced greenfield FDI projects by destination"),
                    c.src_wir_table("17", "number of announced greenfield FDI projects by destination"),
                    c.src_wir_table("05", "value of net cross-border M&A sales by economy of seller"),
                    c.src_wir_table("07", "number of net cross-border M&A sales by economy of seller"),
                    c.src_gdp(), c.src_pop(), c.src_regions()],
        "note": (f"Sums over {WIN[0]}-{WIN[-1]}. Greenfield value % of GDP = announced greenfield value over the sum of WDI GDP for "
                 f"the same years, only for economies with GDP in every year. Net M&A can be negative when foreign owners sell more "
                 f"than foreign buyers buy. Sub-Saharan Africa sums the World Bank's Sub-Saharan economies in the UNCTAD tables. "
                 f"Announced projects are plans, not money spent. {c.rule_text()}"),
        "takeaway": (f"Over {WIN[0]}-{WIN[-1]} announced greenfield projects in Senegal were worth "
                     f"{f(tab[c.FOCUS]['gf_pct_gdp'])}% of GDP, {c.place_text(sen_pos, len(peers))} of the "
                     f"{c.num_word(len(peers))} countries shown, which ranks {c.rank_text(rk['rule'])}. {peer_line}"),
        "rubric_rows": ["6.4"],
        "script": SCRIPT,
    })
    print("greenfield: SEN", {k: round(v, 1) if isinstance(v, float) else v for k, v in tab[c.FOCUS].items()}, "rank", rk["rule"], rk["all"])


if __name__ == "__main__":
    main()
