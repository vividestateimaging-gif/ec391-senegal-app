"""Rubric 3.1: openness (X+M)/GDP over time vs peers and Sub-Saharan Africa.

Source: WDI NE.TRD.GNFS.ZS (G1.5: WDI for openness). Ranks: 1 = most open,
computed across every World Bank economy with data (aggregates dropped) and
across Sub-Saharan Africa (regions.csv). Also the current account (% of GDP)
as context for the trade balance (rubric 3.2, class link Sep 8).
Run: .venv/bin/python analysis/s3/openness.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s3/openness.py"
MIN_ECONOMIES_FOR_RANK = 160  # rank in the latest year where at least this many economies report


def series_for(df: pd.DataFrame, isos: list[str], names: dict, start: int) -> list[dict]:
    out = []
    for iso in isos:
        s = df[(df["iso3"] == iso) & (df["year"] >= start)].sort_values("year")
        if s.empty:
            continue
        out.append({"name": names.get(iso, iso), "iso3": iso,
                    "x": s["year"].astype(int).tolist(), "y": s["value"].tolist()})
    return out


def main() -> dict:
    mt = c.macro_trade()
    names = c.country_names()
    names.setdefault("SSF", "Sub-Saharan Africa (aggregate)")
    names.setdefault("WLD", "World")
    isos = c.peer_isos()
    agg = c.peers()["regional_aggregate"]["code"]
    econ = set(c.economies()["iso3"])

    op = c.wdi_series(mt, "NE.TRD.GNFS.ZS")
    exp = c.wdi_series(mt, "NE.EXP.GNFS.ZS")
    imp = c.wdi_series(mt, "NE.IMP.GNFS.ZS")
    ca = c.wdi_series(mt, "BN.CAB.XOKA.GD.ZS")

    # --- rank year: latest year with a Senegal value and broad coverage
    counts = op[op["iso3"].isin(econ)].groupby("year")["iso3"].nunique()
    sen_years = set(op.loc[op["iso3"] == c.FOCUS, "year"])
    candidates = [y for y, n in counts.items() if n >= MIN_ECONOMIES_FOR_RANK and y in sen_years]
    rank_year = int(max(candidates))

    def ranks_in(year: int) -> dict:
        v = op[(op["year"] == year) & (op["iso3"].isin(econ))].set_index("iso3")["value"]
        return {iso: c.rank_of(v, iso, ascending=False) for iso in isos if iso in v.index}, v

    ranks, v_rank_year = ranks_in(rank_year)
    sen_rank = ranks[c.FOCUS]

    # --- facts for Senegal
    sen = op[op["iso3"] == c.FOCUS].set_index("year")["value"]
    sen = sen[sen.index >= c.START_YEAR]
    ssf = op[op["iso3"] == agg].set_index("year")["value"]
    ssf = ssf[ssf.index >= c.START_YEAR]
    common_years = sorted(set(sen.index) & set(ssf.index))
    latest = int(sen.index.max())
    sen_exp = exp[exp["iso3"] == c.FOCUS].set_index("year")["value"]
    sen_imp = imp[imp["iso3"] == c.FOCUS].set_index("year")["value"]

    peers_latest = {}
    for iso in isos + [agg]:
        s = op[op["iso3"] == iso].set_index("year")["value"]
        peers_latest[iso] = {"year": int(s.index.max()), "value": float(s.iloc[-1]),
                             "value_rank_year": float(s.get(rank_year)) if rank_year in s.index else None}

    facts = {
        "rank_year": rank_year,
        "min_economies_for_rank": MIN_ECONOMIES_FOR_RANK,
        "latest_year": latest,
        "start_year": c.START_YEAR,
        "sen_openness_latest": float(sen.loc[latest]),
        "sen_openness_start": float(sen.loc[c.START_YEAR]),
        "sen_openness_rank_year": float(sen.loc[rank_year]),
        "sen_openness_peak_year": int(sen.idxmax()),
        "sen_openness_peak": float(sen.max()),
        "sen_openness_low_year": int(sen.idxmin()),
        "sen_openness_low": float(sen.min()),
        "sen_openness_mean": float(sen.loc[common_years].mean()),
        "ssf_openness_mean": float(ssf.loc[common_years].mean()),
        "ssf_first_year": int(ssf.index.min()),
        "ssf_last_year": int(ssf.index.max()),
        "ssf_years_with_values": int(ssf.notna().sum()),
        "compared_years": [int(min(common_years)), int(max(common_years))],
        "ssf_openness_latest": float(ssf.loc[latest]) if latest in ssf.index else None,
        "ssf_openness_rank_year": float(ssf.loc[rank_year]) if rank_year in ssf.index else None,
        "years_sen_above_ssf": int((sen.loc[common_years] > ssf.loc[common_years]).sum()),
        "years_compared": len(common_years),
        "sen_exports_gdp_latest": float(sen_exp.loc[latest]),
        "sen_imports_gdp_latest": float(sen_imp.loc[latest]),
        "sen_exports_gdp_rank_year": float(sen_exp.loc[rank_year]),
        "sen_imports_gdp_rank_year": float(sen_imp.loc[rank_year]),
        "sen_rank": sen_rank,
        "peer_ranks": ranks,
        "peers_latest": peers_latest,
        "world_median_rank_year": float(v_rank_year.median()),
        "ssa_median_rank_year": float(v_rank_year[v_rank_year.index.isin(c.ssa_isos())].median()),
    }

    # current account facts, with the goods and services balance (% of WDI GDP) in the same year
    sen_ca = ca[ca["iso3"] == c.FOCUS].set_index("year")["value"]
    sen_ca = sen_ca[sen_ca.index >= c.START_YEAR]
    gs = c.wdi_series(mt, "BN.GSR.GNFS.CD").merge(c.gdp_usd(), on=["iso3", "year"], how="inner")
    gs["gs_gdp"] = gs["value"] / gs["gdp_usd"] * 100
    sen_gs = gs[gs["iso3"] == c.FOCUS].set_index("year")["gs_gdp"]
    ca_latest_year = int(sen_ca.index.max())
    facts["current_account"] = {
        "gs_balance_gdp_same_year": float(sen_gs.get(ca_latest_year)) if ca_latest_year in sen_gs.index else None,
        "sen_latest_year": int(sen_ca.index.max()),
        "sen_latest": float(sen_ca.iloc[-1]),
        "sen_mean": float(sen_ca.mean()),
        "sen_worst_year": int(sen_ca.idxmin()),
        "sen_worst": float(sen_ca.min()),
        "years_in_deficit": int((sen_ca < 0).sum()),
        "years": int(len(sen_ca)),
        "peers_latest": {iso: {"year": int(ca[ca.iso3 == iso]["year"].max()),
                               "value": float(ca[ca.iso3 == iso].sort_values("year")["value"].iloc[-1])}
                         for iso in isos if not ca[ca.iso3 == iso].empty},
    }

    src_open = c.wdi_source("NE.TRD.GNFS.ZS", "Trade, % of GDP")
    src_exp = c.wdi_source("NE.EXP.GNFS.ZS", "Exports of goods and services, % of GDP")
    src_imp = c.wdi_source("NE.IMP.GNFS.ZS", "Imports of goods and services, % of GDP")
    src_ca = c.wdi_source("BN.CAB.XOKA.GD.ZS", "Current account balance, % of GDP")
    src_reg = c.regions_source()

    # --- chart 1: openness lines
    rank_text = (f"Senegal ranks {sen_rank['global']} of {sen_rank['global_n']} economies worldwide and "
                 f"{sen_rank['regional']} of {sen_rank['regional_n']} in Sub-Saharan Africa on openness in {rank_year} "
                 f"(1 = most open).")
    above = "above" if facts["sen_openness_mean"] > facts["ssf_openness_mean"] else "below"
    c.write_chart({
        "id": "s3-openness",
        "title": f"Trade openness, (exports + imports) / GDP, {c.START_YEAR} to {latest}",
        "subtitle": "Senegal vs Cote d'Ivoire, Ghana, Mali and the Sub-Saharan Africa aggregate",
        "type": "line",
        "x_label": "Year",
        "y_label": "(Exports + imports of goods and services) / GDP, %",
        "units": "percent of GDP",
        "peer_switcher": True,
        "data": {"series": series_for(op, isos + [agg, "WLD"], names, c.START_YEAR)},
        "rank": {"global": sen_rank["global"], "global_n": sen_rank["global_n"],
                 "regional": sen_rank["regional"], "regional_n": sen_rank["regional_n"],
                 "year": rank_year, "index": "Trade openness (X+M)/GDP, 1 = most open"},
        "sources": [src_open, src_reg],
        "note": ("Openness = (exports + imports of goods and services) / GDP, national-accounts basis, current prices "
                 "(WDI NE.TRD.GNFS.ZS). Sub-Saharan Africa and World are World Bank aggregates. Ranks are computed "
                 f"across all World Bank economies with data in {rank_year} (aggregates dropped, 1 = most open), the latest "
                 f"year in which at least {MIN_ECONOMIES_FOR_RANK} economies report. Later years have thinner coverage. "
                 f"Within this window ({c.START_YEAR} to {latest}) the Sub-Saharan Africa aggregate has values only from "
                 f"{facts['ssf_first_year']} to {facts['ssf_last_year']}, so the averages in the takeaway cover "
                 f"{facts['compared_years'][0]} to {facts['compared_years'][1]} ({facts['years_compared']} years). Small economies "
                 "tend to look more open than large ones (class, Sep 8)."),
        "takeaway": (f"Senegal's openness was {c.fmt(facts['sen_openness_latest'])}% of GDP in {latest}, up from "
                     f"{c.fmt(facts['sen_openness_start'])}% in {c.START_YEAR}, and averaged {c.fmt(facts['sen_openness_mean'])}% over "
                     f"{facts['compared_years'][0]} to {facts['compared_years'][1]}, {above} the Sub-Saharan aggregate's "
                     f"{c.fmt(facts['ssf_openness_mean'])}%. {rank_text}"),
        "rubric_rows": ["3.1", "G2"],
        "script": SCRIPT,
    })

    # --- chart 2: rank table
    rows = []
    for iso in isos:
        r = ranks[iso]
        rows.append([names.get(iso, iso), iso, rank_year, round(float(v_rank_year[iso]), 1),
                     f"{r['global']} of {r['global_n']}", f"{r['regional']} of {r['regional_n']}"])
    rows.append([names["SSF"], agg, rank_year,
                 round(facts["ssf_openness_rank_year"], 1) if facts["ssf_openness_rank_year"] is not None else None,
                 "aggregate, not ranked", "aggregate, not ranked"])
    rows.append(["Median of all ranked economies", "-", rank_year, round(facts["world_median_rank_year"], 1), "-", "-"])
    rows.append(["Median of Sub-Saharan economies", "-", rank_year, round(facts["ssa_median_rank_year"], 1), "-", "-"])
    c.write_chart({
        "id": "s3-openness-rank",
        "title": f"Openness rank, {rank_year} (1 = most open)",
        "type": "table",
        "units": "percent of GDP and rank",
        "data": {"columns": ["Economy", "ISO3", "Year", "Trade, % of GDP", "Global rank (of N)",
                             "Sub-Saharan Africa rank (of N)"], "rows": rows},
        "sources": [src_open, src_reg],
        "note": ("Rank 1 = highest (exports + imports) / GDP. N = economies with a value that year, World Bank "
                 "aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Openness is a "
                 "size-sensitive ratio, so a high rank is not 'better', it means more of GDP crosses the border."),
        "takeaway": rank_text + (f" Of the three peers, " + ", ".join(
            f"{names.get(i, i)} is {ranks[i]['global']} of {ranks[i]['global_n']}" for i in isos[1:]) + "."),
        "rubric_rows": ["3.1", "G2"],
        "script": SCRIPT,
    })

    # --- chart 3: exports and imports % GDP, Senegal vs SSA aggregate
    ser = []
    for iso, lbl in [(c.FOCUS, "Senegal"), (agg, names["SSF"])]:
        e = exp[(exp.iso3 == iso) & (exp.year >= c.START_YEAR)].sort_values("year")
        m = imp[(imp.iso3 == iso) & (imp.year >= c.START_YEAR)].sort_values("year")
        ser.append({"name": f"{lbl}: exports", "iso3": iso, "x": e.year.astype(int).tolist(), "y": e.value.tolist()})
        ser.append({"name": f"{lbl}: imports", "iso3": iso, "x": m.year.astype(int).tolist(), "y": m.value.tolist()})
    gap_latest = facts["sen_imports_gdp_latest"] - facts["sen_exports_gdp_latest"]
    c.write_chart({
        "id": "s3-exports-imports-gdp",
        "title": f"Exports and imports of goods and services, % of GDP, {c.START_YEAR} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "% of GDP",
        "units": "percent of GDP",
        "data": {"series": ser},
        "sources": [src_exp, src_imp],
        "note": ("National-accounts exports and imports of goods and services over GDP, current prices (WDI "
                 "NE.EXP.GNFS.ZS and NE.IMP.GNFS.ZS). The gap between the two lines is the trade deficit in goods and "
                 "services as a share of GDP."),
        "takeaway": (f"In {latest} Senegal imported {c.fmt(facts['sen_imports_gdp_latest'])}% of GDP and exported "
                     f"{c.fmt(facts['sen_exports_gdp_latest'])}%, a gap of {c.fmt(gap_latest)} points of GDP. "
                     "Senegal's openness is import-heavy."),
        "rubric_rows": ["3.1", "3.2"],
        "script": SCRIPT,
    })

    # --- chart 4: current account % GDP
    cac = facts["current_account"]
    offset_txt = ""
    if cac.get("gs_balance_gdp_same_year") is not None:
        if cac["sen_latest"] > cac["gs_balance_gdp_same_year"]:
            offset_txt = (f" In {cac['sen_latest_year']} the current account deficit ({c.fmt(abs(cac['sen_latest']))}% of GDP) was "
                          f"smaller than the goods and services deficit ({c.fmt(abs(cac['gs_balance_gdp_same_year']))}%), so net "
                          "income and transfers such as remittances offset part of the trade gap.")
        else:
            offset_txt = (f" In {cac['sen_latest_year']} the current account deficit ({c.fmt(abs(cac['sen_latest']))}% of GDP) was at "
                          f"least as large as the goods and services deficit ({c.fmt(abs(cac['gs_balance_gdp_same_year']))}%).")
    c.write_chart({
        "id": "s3-current-account",
        "title": f"Current account balance, % of GDP, {c.START_YEAR} to {cac['sen_latest_year']}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Current account balance, % of GDP",
        "units": "percent of GDP",
        "peer_switcher": True,
        "data": {"series": series_for(ca, isos, names, c.START_YEAR)},
        "sources": [src_ca, c.wdi_source("BN.GSR.GNFS.CD", "Net trade in goods and services, BoP"),
                    c.wdi_source("NY.GDP.MKTP.CD", "GDP, current US$")],
        "note": ("Current account = net exports of goods and services + net primary income + net secondary income "
                 "(transfers, including migrant remittances) (class, Sep 8). WDI BN.CAB.XOKA.GD.ZS. The goods and services "
                 "balance quoted in the takeaway is WDI BN.GSR.GNFS.CD over WDI GDP, the World Bank GDP used for every "
                 "share of GDP on this site. Senegal's series "
                 f"ends in {cac['sen_latest_year']}. No Sub-Saharan Africa aggregate exists for this series."),
        "takeaway": (f"Senegal ran a current account deficit in {cac['years_in_deficit']} of {cac['years']} years since "
                     f"{c.START_YEAR}, averaging {c.fmt(cac['sen_mean'])}% of GDP, with the widest gap of "
                     f"{c.fmt(cac['sen_worst'])}% in {cac['sen_worst_year']}." + offset_txt),
        "rubric_rows": ["3.2"],
        "script": SCRIPT,
    })

    c.write_facts("openness", facts)
    return facts


if __name__ == "__main__":
    f = main()
    print("openness: rank", f["sen_rank"], "latest", f["latest_year"], round(f["sen_openness_latest"], 1))
