"""Section 6: FDI by instrument (new equity, reinvested earnings, intercompany debt), the oil and gas loans story.

Flows: IMF balance of payments for 2003 to the last IMF year (Senegal ends 2023), then BCEAO's 2024 report annex
(CFA francs, converted to US dollars at WDI's official period-average rate). Positions: IMF IIP to 2021, IMF DIP
official totals for 2022, BCEAO annex for end-2023 and end-2024. BCEAO's own words on where the loans went are
cited by report and PDF page (citations.py, checked by verify_citations.py).

Writes charts/s6-inflows-by-instrument.json, charts/s6-debt-share-stock.json and analysis/s6/facts/instruments.json.
Run: .venv/bin/python analysis/s6/instruments.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s6/instruments.py"
NAMES = c.names()
INSTR = [("equity_excl_reinvested_earnings", "New equity"), ("reinvested_earnings", "Reinvested earnings"),
         ("debt_instruments", "Intercompany debt")]


def bop(fc: pd.DataFrame, iso: str) -> pd.DataFrame:
    d = fc[fc["source"].str.startswith("IMF BOP") & (fc["measure"] == "bop_di_inflow") & (fc["iso3"] == iso)]
    return d.pivot_table(index="year", columns="instrument", values="value")


def bceao(fc: pd.DataFrame, measure: str) -> pd.DataFrame:
    d = fc[fc["source"].str.startswith("BCEAO") & (fc["measure"] == measure) & (fc["iso3"] == c.FOCUS)]
    return d.pivot_table(index="year", columns="instrument", values="value")


def iip_positions(fc: pd.DataFrame, iso: str) -> pd.DataFrame:
    """IMF IIP inward direct investment position: years in rows, equity_total and debt_instruments in columns."""
    d = fc[fc["source"].str.startswith("IMF IIP") & (fc["measure"] == "iip_di_inward_position") & (fc["iso3"] == iso)]
    return d.pivot_table(index="year", columns="instrument", values="value").dropna()


def iip_share(fc: pd.DataFrame, iso: str) -> pd.Series:
    p = iip_positions(fc, iso)
    return p["debt_instruments"] / (p["debt_instruments"] + p["equity_total"]) * 100


RESCALE_TOL = 1e-6  # equity and debt grew by the same factor (relative difference), so the year repeats the share


def rescaled_copy(p: pd.DataFrame, year: int) -> dict:
    """Is `year` the year before it with equity and debt both multiplied by one factor? Then its debt share repeats the
    earlier share and the year adds no new figure (Ghana's 2025 IIP positions are its 2024 ones times 1.41)."""
    prev = max(y for y in p.index if y < year)
    r_eq = float(p.at[year, "equity_total"] / p.at[prev, "equity_total"])
    r_debt = float(p.at[year, "debt_instruments"] / p.at[prev, "debt_instruments"])
    return {"year": int(year), "previous": int(prev), "factor_equity": r_eq, "factor_debt": r_debt,
            "rescaled": abs(r_eq - r_debt) <= RESCALE_TOL * max(abs(r_eq), abs(r_debt))}


def dip_share(year: int) -> tuple[float, float, float]:
    """Debt share of Senegal's inward position from the IMF DIP official world totals (Senegal's own report)."""
    fb = c.load("fdi_by_source.csv")
    d = fb[(fb["iso3"] == c.FOCUS) & fb["source"].str.startswith("IMF DIP") & fb["data_type"].str.startswith("official")
           & (fb["counterpart_type"] == "world total") & (fb["year"] == year)]
    debt = float(d.loc[d["measure"] == "inward_position_debt", "value"].iloc[0])
    eq = float(d.loc[d["measure"] == "inward_position_equity", "value"].iloc[0])
    tot = float(d.loc[d["measure"] == "inward_position", "value"].iloc[0])
    return debt / (debt + eq) * 100, debt + eq, tot


def main() -> None:
    fc = c.load("fdi_components.csv")
    xr = c.xr_lcu_per_usd().loc[c.FOCUS]
    sen = bop(fc, c.FOCUS)
    imf_last = int(sen["total"].dropna().index.max())
    bf = bceao(fc, "bop_di_inflow")                      # XOF millions
    b_years = [int(y) for y in bf.index if y > imf_last]
    years = list(range(c.FIRST_YEAR, max(b_years) + 1))

    # flows by instrument, US$ millions
    flows = {}
    for y in years:
        if y <= imf_last:
            flows[y] = {k: float(sen.at[y, k]) for k, _ in INSTR} | {"total": float(sen.at[y, "total"]), "src": "IMF"}
        else:
            rate = float(xr[y])
            flows[y] = {k: float(bf.at[y, k]) / rate for k, _ in INSTR} | {"total": float(bf.at[y, "total"]) / rate,
                                                                           "src": "BCEAO", "rate": rate}
    share = {y: v["debt_instruments"] / v["total"] * 100 for y, v in flows.items()}
    eq_new = {y: v["equity_excl_reinvested_earnings"] for y, v in flows.items()}

    # overlap year: IMF vs BCEAO converted (same concept, different publisher)
    ov = imf_last
    ov_bceao = float(bf.at[ov, "total"]) / float(xr[ov])
    ov_debt_bceao = float(bf.at[ov, "debt_instruments"]) / float(bf.at[ov, "total"]) * 100

    # IMF totals against UNCTAD's (the GDP chart uses UNCTAD)
    un = c.unctad_usd("inflow").loc[c.FOCUS]
    imf_vs_unctad = [y for y in years if y <= imf_last and not c.same(flows[y]["total"], float(un[y]))]

    early = [y for y in c.EARLY if y in flows]
    early_share = sum(flows[y]["debt_instruments"] for y in early) / sum(flows[y]["total"] for y in early) * 100
    since = next(y for y in years if all(share[z] > 50 for z in years if z >= y))
    peak_y = max(years, key=lambda y: share[y])
    peak_usd_y = max(years, key=lambda y: flows[y]["debt_instruments"])
    debt_build = sum(flows[y]["debt_instruments"] for y in years if since <= y <= imf_last)
    eq_build = sum(eq_new[y] for y in years if since <= y <= imf_last)

    peers = c.peer_isos()[1:]
    peer_share = {}
    for iso in peers:
        p = bop(fc, iso).dropna(subset=["debt_instruments", "total"])
        p = p[p["total"] != 0]
        peer_share[iso] = {int(y): float(p.at[y, "debt_instruments"] / p.at[y, "total"] * 100) for y in p.index}

    # positions: debt share of the inward stock
    sen_iip = iip_share(fc, c.FOCUS)
    iip_last = int(sen_iip.index.max())
    dip_y = iip_last + 1
    dip_s, _, _ = dip_share(dip_y)
    dip_check_s, dip_check_sum, dip_check_tot = dip_share(iip_last)
    bp = bceao(fc, "iip_di_inward_position")
    stock = {int(y): float(v) for y, v in sen_iip.items() if y >= c.FIRST_YEAR}
    stock[dip_y] = dip_s
    gap_bceao = {}
    for y in bp.index:
        y = int(y)
        if y > dip_y:
            debt, eq, tot = (float(bp.at[y, k]) for k in ("debt_instruments", "equity_total", "total"))
            stock[y] = debt / (debt + eq) * 100
            gap_bceao[str(y)] = tot - debt - eq
    stock_years = sorted(stock)
    peer_stock = {iso: {int(y): float(v) for y, v in iip_share(fc, iso).items() if y >= c.FIRST_YEAR} for iso in peers}

    facts = {
        "years": [years[0], years[-1]],
        "imf_last": imf_last,
        "bceao_years": b_years,
        "flows_usd_m": {str(y): v for y, v in flows.items()},
        "debt_share": {str(y): v for y, v in share.items()},
        "early_years": [early[0], early[-1]],
        "early_debt_share": early_share,
        "debt_over_half_since": since,
        "debt_peak_share_year": peak_y,
        "debt_peak_usd_year": peak_usd_y,
        "build_years": [since, imf_last],
        "build_debt_usd_m": debt_build,
        "build_new_equity_usd_m": eq_build,
        "imf_vs_unctad_years": imf_vs_unctad,
        "overlap": {"year": ov, "imf_total": flows[ov]["total"], "bceao_total_usd": ov_bceao,
                    "imf_debt_share": share[ov], "bceao_debt_share": ov_debt_bceao, "rate": float(xr[ov])},
        "peer_debt_share": {iso: {str(y): v for y, v in d.items()} for iso, d in peer_share.items()},
        "stock_debt_share": {str(y): v for y, v in stock.items()},
        "stock_sources": {"iip_last": iip_last, "dip_year": dip_y, "bceao_years": sorted(int(y) for y in bp.index if y > dip_y)},
        "dip_vs_iip_check": {"year": iip_last, "dip_share": dip_check_s, "iip_share": float(sen_iip[iip_last]),
                             "dip_debt_plus_equity": dip_check_sum, "dip_total": dip_check_tot},
        "bceao_position_gap_xof_m": gap_bceao,
        "peer_stock_debt_share": {iso: {str(y): v for y, v in d.items()} for iso, d in peer_stock.items()},
    }
    c.write_facts("instruments", facts)
    f = c.fmt

    # ------------------------------------------------------------ chart: flows by instrument
    series = [{"name": label, "iso3": c.FOCUS, "x": years, "y": [flows[y][k] for y in years]} for k, label in INSTR]
    last = years[-1]
    diff_txt = (f"IMF totals for {c.years_text(imf_vs_unctad)} differ from UNCTAD's, which the GDP chart uses."
                if imf_vs_unctad else "IMF totals equal UNCTAD's in every year shown.")
    note = (
        f"Direct investment liabilities (inflows) by instrument, million US dollars. {years[0]}-{imf_last}: IMF balance of "
        f"payments. {c.names_list([str(y) for y in b_years])}: BCEAO's {last} report annex "
        f"({c.bceao_annex_pages('bop_di_inflow')}), converted from CFA francs at WDI's official rate "
        f"({f(flows[last]['rate'], 2)} CFA francs per dollar in {last}). For {ov} the two sources agree: BCEAO's total "
        f"converts to {f(ov_bceao)} million against the IMF's {f(flows[ov]['total'])} million. Intercompany debt is loans "
        f"between a foreign parent and its Senegalese affiliate. A negative bar is a net repayment. Where the loans went, "
        f"in BCEAO's words: subsidiaries of multinationals in gold and oil exploration and production "
        f"({c.cite('bceao2019_debt_gold_oil')}), oil and gas projects ({c.cite('bceao2020_summary')}), mostly oil and gas "
        f"projects ({c.cite('bceao2021_summary')}), hydrocarbon projects, with direct investment also in banks, hotels and "
        f"mining ({c.cite('bceao2022_summary')} and p.{c.cpage('bceao2022_text')}). The {last} report says debt "
        f"inflows fell after the {imf_last} peak as production started and repayment of the Sangomar project's debt began "
        f"({c.cite('bceao2024_repayment')}). No split exists yet for {c.PRELIM_YEAR}. {diff_txt}"
    )
    takeaway = (
        f"Intercompany debt was {f(early_share)}% of Senegal's FDI inflows over {early[0]}-{early[-1]}, but more than half "
        f"in every year since {since}, peaking at {f(share[peak_y])}% in {peak_y} and still {f(share[last])}% in {last}. "
        f"From {since} to {imf_last} parent companies lent {c.bn(debt_build)} billion US dollars to their Senegalese "
        f"affiliates against {c.bn(eq_build)} billion of new equity, and BCEAO says the loans went mostly to oil and gas projects."
    )
    c.write_chart({
        "id": "s6-inflows-by-instrument",
        "title": f"Senegal's FDI inflows by instrument, {years[0]}-{last}",
        "subtitle": "New equity, reinvested earnings and intercompany debt, million US dollars",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "FDI inflows, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": series},
        "sources": [c.src_bop(),
                    c.src_bceao(last, f"annex tables of direct investment flows ({c.bceao_annex_pages('bop_di_inflow')}) "
                                      f"and financial account text (PDF p.{c.cpage('bceao2024_repayment')})"),
                    c.src_xr(),
                    c.src_bceao_cites(["bceao2019_debt_gold_oil"], "financial account text"),
                    c.src_bceao_cites(["bceao2020_summary", "bceao2020_text"], "summary and financial account text"),
                    c.src_bceao_cites(["bceao2021_summary", "bceao2021_text"], "summary and financial account text"),
                    c.src_bceao_cites(["bceao2022_summary", "bceao2022_text"], "summary and financial account text"),
                    c.src_unctad()],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["6.1", "6.5"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: debt share of the inward stock vs peers
    # Every series stays inside Senegal's years, so the title's window is what is plotted and each peer's "latest" figure
    # is its latest inside the window. A peer year after Senegal's last one is left out, and the note says whether it is
    # new data. Ghana's 2025 IIP positions are its 2024 ones times one factor, so its 2025 share only repeats 2024's
    # (Gate 3 decision G3.9: cite Ghana's 2024 value).
    w0, sl = stock_years[0], stock_years[-1]
    s_series = [{"name": NAMES[c.FOCUS], "iso3": c.FOCUS, "x": stock_years, "y": [stock[y] for y in stock_years]}]
    yrs_in = sorted(y for y in set(stock_years) | {y for d in peer_stock.values() for y in d} if w0 <= y <= sl)
    for iso in peers:
        d = peer_stock[iso]
        s_series.append({"name": NAMES[iso], "iso3": iso, "x": yrs_in, "y": [d.get(y) for y in yrs_in]})
    s0 = c.AVG_FINAL[0]
    peer_latest = {iso: max(y for y in d if y <= sl) for iso, d in peer_stock.items() if any(y <= sl for y in d)}
    beyond = {iso: [rescaled_copy(iip_positions(fc, iso), y) for y in sorted(d) if y > sl]
              for iso, d in peer_stock.items() if any(y > sl for y in d)}
    above_all = all(stock[sl] > peer_stock[iso][peer_latest[iso]] for iso in peer_latest)
    peer_txt = ", ".join(f"{NAMES[iso]} {f(peer_stock[iso][peer_latest[iso]])}% in {peer_latest[iso]}"
                         for iso in peers if iso in peer_latest)
    compare = "above every peer's latest figure" if above_all else "compared with the peers' latest figures"
    beyond_txt = []
    for iso in peers:
        for b in beyond.get(iso, []):
            if b["rescaled"]:
                beyond_txt.append(f"{NAMES[iso]}'s {b['year']} IMF positions are its {b['previous']} equity and debt both "
                                  f"multiplied by {f(b['factor_equity'], 2)}, which only repeats the {b['previous']} share.")
            else:
                beyond_txt.append(f"{NAMES[iso]}'s {b['year']} figure is left out.")
    facts_stock = {"start_year": s0, "start": stock[s0], "last_year": sl, "last": stock[sl], "above_all_peers": above_all,
                   "window": [w0, sl],
                   "peer_latest": {iso: {"year": peer_latest[iso], "share": peer_stock[iso][peer_latest[iso]]} for iso in peer_latest},
                   "peer_beyond_window": beyond}
    facts["stock_summary"] = facts_stock
    c.write_facts("instruments", facts)
    c.write_chart({
        "id": "s6-debt-share-stock",
        "title": f"Debt share of the inward FDI stock, {w0}-{sl}",
        "subtitle": "Intercompany debt as a share of equity plus debt in the inward direct investment position",
        "type": "line",
        "x_label": "Year (end of year)",
        "y_label": "Intercompany debt, % of inward FDI position",
        "units": "percent of the inward direct investment position",
        "peer_switcher": True,
        "data": {"series": s_series},
        "sources": [c.src_iip(), c.src_dip(),
                    c.src_bceao(sl, f"international investment position annex ({c.bceao_annex_pages('iip_di_inward_position')})")],
        "note": (f"Debt share = intercompany debt / (equity + intercompany debt) in the inward direct investment position, end "
                 f"of year. Senegal: IMF IIP to {iip_last}, IMF DIP official totals for {dip_y} (in {iip_last} the DIP gives "
                 f"{f(dip_check_s)}% against the IIP's {f(float(sen_iip[iip_last]))}%), BCEAO's annex for "
                 f"{c.names_list([str(y) for y in facts['stock_sources']['bceao_years']])}. BCEAO's position totals are larger than "
                 f"equity plus debt by up to {f(max(gap_bceao.values()) / 1000)} billion CFA francs, a gap BCEAO does not "
                 f"explain, so the share uses equity plus debt. Peers: IMF IIP, years as reported up to {sl}, Senegal's last "
                 f"year." + "".join(" " + t for t in beyond_txt)),
        "takeaway": (f"Intercompany debt rose from {f(stock[s0])}% of Senegal's inward FDI stock at the end of {s0} to "
                     f"{f(stock[sl])}% at the end of {sl}, {compare} ({peer_txt}). Most of the foreign stake in Senegal is now "
                     f"loans to be repaid, so inflows fall once projects start producing, as BCEAO reports for {sl}."),
        "rubric_rows": ["6.5"],
        "script": SCRIPT,
    })
    print("instruments: debt share", {y: round(share[y], 1) for y in years[-6:]}, "stock", {y: round(stock[y], 1) for y in stock_years[-5:]})


if __name__ == "__main__":
    main()
