"""Section 6, rows 6.3 and 6.5: FDI by sector (2024 flows, BCEAO, the only sector data) and what foreign firms
are looking for.

No approved source gives Senegal's FDI stock by sector (T1.4 checked IMF DIP, OECD and the WIR sector tables).
The only sector split is BCEAO's 2024 report: net FDI flows into six named sectors, the rest not broken down.
The motive table is our reading of that split, BCEAO's own explanations and the debt and source-country
evidence computed in instruments.py and sources.py.

Writes charts/s6-flows-by-sector.json, charts/s6-fdi-motives.json and analysis/s6/facts/sectors.json.
Run: .venv/bin/python analysis/s6/sectors.py   (after instruments.py and sources.py)
"""
from __future__ import annotations

import common as c

SCRIPT = "analysis/s6/sectors.py"
# Our classification of BCEAO's sector names (class concepts: resource-, market- and efficiency-seeking FDI)
MOTIVE = {
    "Hydrocarbons": "resource",
    "Mining": "resource",
    "Telecommunications services": "market",
    "Construction": "market",
    "Energy": "market",
    "Industry": "unclear",
}


def main() -> None:
    f = c.fmt
    s = c.load("fdi_by_sector.csv")
    year = int(s.loc[s["measure"] == "net_fdi_inflow_by_sector", "year"].max())
    sec = s[(s["measure"] == "net_fdi_inflow_by_sector") & (s["year"] == year)].sort_values("value", ascending=False)
    tot = float(s.loc[(s["measure"] == "net_fdi_inflow_total_all_sectors") & (s["year"] == year), "value"].iloc[0])
    prev = float(s.loc[(s["measure"] == "net_fdi_inflow_total_all_sectors") & (s["year"] == year - 1), "value"].iloc[0])
    debt = float(s.loc[(s["measure"] == "fdi_inflow_debt_instruments") & (s["year"] == year), "value"].iloc[0])
    unit = sec["unit"].iloc[0]
    if set(sec["sector"]) != set(MOTIVE):
        raise ValueError(f"sector names changed: {sorted(sec['sector'])}")
    named = float(sec["value"].sum())
    rest = tot - named

    # gross inflows for the same year from BCEAO's annex (XOF millions), to show the share on that basis too
    fc = c.load("fdi_components.csv")
    gross = float(fc[fc["source"].str.startswith("BCEAO") & (fc["measure"] == "bop_di_inflow")
                     & (fc["instrument"] == "total") & (fc["year"] == year)]["value"].iloc[0]) / 1000
    rate = float(c.xr_lcu_per_usd().at[c.FOCUS, year])

    shares = {r.sector: r.value / tot * 100 for r in sec.itertuples()}
    by_motive = {}
    for m in ("resource", "market", "unclear"):
        names_m = [k for k, v in MOTIVE.items() if v == m]
        by_motive[m] = {"sectors": names_m, "value": float(sec[sec["sector"].isin(names_m)]["value"].sum())}
        by_motive[m]["share"] = by_motive[m]["value"] / tot * 100
    ins = c.read_facts("instruments")
    src = c.read_facts("sources")
    facts = {
        "year": year, "unit": unit, "total": tot, "total_prev": prev, "fall_pct": (prev - tot) / prev * 100,
        "debt_inflow": debt, "named_sum": named, "named_share": named / tot * 100, "rest": rest, "rest_share": rest / tot * 100,
        "gross_inflow_bn": gross, "named_share_of_gross": named / gross * 100, "rate": rate,
        "total_usd_m": tot * 1000 / rate,
        "sectors": [{"sector": r.sector, "value": float(r.value), "share": shares[r.sector], "usd_m": r.value * 1000 / rate,
                     "motive": MOTIVE[r.sector]} for r in sec.itertuples()],
        "by_motive": by_motive,
    }
    c.write_facts("sectors", facts)

    # ------------------------------------------------------------ chart: 2024 flows by sector
    labels = list(sec["sector"]) + ["Other sectors, not broken down by BCEAO"]
    vals = [shares[k] for k in sec["sector"]] + [rest / tot * 100]
    top2 = list(sec["sector"])[:2]
    c.write_chart({
        "id": "s6-flows-by-sector",
        "title": f"Where FDI went in {year}: net FDI flows by sector",
        "subtitle": f"Share of BCEAO's {year} net FDI total, the only sector data for Senegal",
        "type": "bar",
        "x_label": "Sector (BCEAO's names)",
        "y_label": f"Share of {year} net FDI, %",
        "units": f"percent of net FDI in {year}",
        "data": {"series": [{"name": f"Senegal, {year}", "iso3": c.FOCUS, "x": labels, "y": vals}]},
        "sources": [c.src_bceao_cites(["bceao2024_sectors", "bceao2024_extractive", "bceao2024_telecoms"],
                                      "financial account text, net FDI flows by sector"),
                    c.src_xr()],
        "note": (f"BCEAO names six sectors and their net FDI flows in {year}, in billions of CFA francs: "
                 f"{', '.join(f'{r.sector.lower()} {f(r.value)}' for r in sec.itertuples())}. They are shares of BCEAO's "
                 f"total net direct investment of {f(tot)} billion ({f(tot * 1000 / rate)} million US dollars at WDI's "
                 f"{year} rate), which is inflows minus Senegal's small outward investment. Against gross inflows "
                 f"({f(gross)} billion) the six sectors are {f(named / gross * 100)}%. The rest is not broken down. "
                 f"This is one year of flows, not the stock: no approved source gives Senegal's FDI stock by sector, so the "
                 f"sector picture is partial. BCEAO links the extractive flows to the Boto mine and the Grand Tortue "
                 f"Ahmeyim field and the telecoms flows to the national digital strategy ({c.cite('bceao2024_extractive')})."),
        "takeaway": (f"In {year}, {sec['sector'].iloc[0].lower()} ({f(shares[top2[0]])}%) and "
                     f"{sec['sector'].iloc[1].lower()} ({f(shares[top2[1]])}%) took the largest shares of net FDI. "
                     f"Extractives (hydrocarbons and mining) took {f(by_motive['resource']['share'])}% and sectors that sell "
                     f"to Senegal's own market (telecoms, construction and energy) {f(by_motive['market']['share'])}%."),
        "rubric_rows": ["6.3", "6.5"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ table: what foreign firms are looking for
    rmk = src["rise"]
    new_txt = (f", and {c.names_list([c.nm(k) for k in rmk['new_listed']])}, not listed separately in {rmk['from_year']}, "
               f"held large stakes by {rmk['to_year']}" if rmk["new_listed"] else "")
    rows = [
        ["Resource-seeking (oil, gas and minerals)", "Hydrocarbons, mining", f(by_motive["resource"]["share"]),
         (f"Intercompany debt was more than half of FDI inflows every year since {ins['debt_over_half_since']}, and BCEAO says "
          f"the loans went mostly to oil and gas projects ({c.cite('bceao2021_summary')}). BCEAO links {year} extractive flows "
          f"to the Boto mine and the Grand Tortue Ahmeyim field. In Senegal's own reports, holdings recorded under "
          f"{c.names_list([c.nm(k) for k in rmk['grew']])} rose fastest from {rmk['from_year']} to {rmk['to_year']}{new_txt}.")],
        ["Market-seeking (horizontal FDI, selling in Senegal)", "Telecommunications services, construction, energy",
         f(by_motive["market"]["share"]),
         (f"These sectors mostly sell to buyers in Senegal. BCEAO links telecoms to the national digital "
          f"strategy ({c.cite('bceao2024_telecoms')}) and also names banks and hotels ({c.cite('bceao2022_text')}).")],
        ["Unclear", "Industry", f(by_motive["unclear"]["share"]),
         "BCEAO does not say whether these plants sell at home or export, so we do not assign a motive."],
        ["Efficiency-seeking (vertical FDI, an export platform as with Intel in Costa Rica)", "None named", "not identified",
         "No sector in BCEAO's list points to foreign firms using Senegal as a low-cost base to export."],
        ["Not broken down", "Other sectors", f(facts["rest_share"]), "BCEAO gives no split for the rest."],
    ]
    c.write_chart({
        "id": "s6-fdi-motives",
        "title": "What foreign firms are looking for in Senegal",
        "subtitle": f"Our reading of BCEAO's {year} sector split and the {ins['build_years'][0]}-{ins['build_years'][1]} build-up",
        "type": "table",
        "units": f"percent of {year} net FDI",
        "data": {"columns": ["Motive (class concept)", f"Sectors in BCEAO's {year} list", f"Share of {year} net FDI, %",
                             "Evidence"], "rows": rows},
        "sources": [c.src_bceao_cites(["bceao2024_sectors", "bceao2024_extractive", "bceao2024_telecoms"],
                                      "financial account text, net FDI flows by sector"),
                    c.src_bceao_cites(["bceao2021_summary", "bceao2021_text"], "summary and financial account text"),
                    c.src_bceao_cites(["bceao2022_summary", "bceao2022_text"], "summary and financial account text"),
                    c.src_bop(), c.src_dip()],
        "note": (f"The motive for each sector is our classification, not BCEAO's. Resource-seeking firms go where the oil, gas "
                 f"or ore is. Market-seeking firms (horizontal multinationals) produce in Senegal to sell there. Efficiency-seeking "
                 f"firms (vertical multinationals) move one stage of production to cut costs and export. Shares are of BCEAO's "
                 f"{year} net FDI total. One year of sector flows is a thin base, so the debt and investor-country evidence "
                 f"carries much of the argument."),
        "takeaway": (f"Foreign firms in Senegal are mainly resource-seeking, with a market-seeking second leg: extractives took "
                     f"{f(by_motive['resource']['share'])}% of {year} net FDI and the oil and gas build-up was financed by "
                     f"parent-company loans, while telecoms, construction and energy, which sell to Senegal's own market, took "
                     f"{f(by_motive['market']['share'])}%. Nothing in the data shows the export-platform FDI of the Costa Rica "
                     f"and Intel case."),
        "rubric_rows": ["6.5", "6.3"],
        "script": SCRIPT,
    })
    print("sectors:", year, "resource", round(by_motive["resource"]["share"], 1), "market", round(by_motive["market"]["share"], 1),
          "unclear", round(by_motive["unclear"]["share"], 1), "rest", round(facts["rest_share"], 1))


if __name__ == "__main__":
    main()
