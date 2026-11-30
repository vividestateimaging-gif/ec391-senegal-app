"""The peg twist: s9-rer-under-peg (IMF REER and NEER plus our bilateral real rate against the euro area),
s9-inflation-gap (Senegal minus euro area inflation, with the pegged peers), s9-waemu-inflation (BCEAO monthly
bulletin: inflation across the eight CFA franc countries). Writes analysis/s9/facts/peg.json.
Run: .venv/bin/python analysis/s9/peg.py
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/peg.py"
YEARS = list(range(c.START_YEAR, c.LAST_YEAR + 1))
BASE = 2010
EMU = "EMU"
PEG_PEERS = ["CIV", "MLI"]      # default peers that share the CFA franc peg
REER_FROM = 2022                # the brief's comparison window for the effective rates
BMS_NAMES = {"Bénin": "BEN", "Burkina": "BFA", "Côte d'Ivoire": "CIV", "Guinée-Bissau": "GNB", "Mali": "MLI",
             "Niger": "NER", "Sénégal": "SEN", "Togo": "TGO", "UEMOA": "WAEMU"}


def cumulate(infl: pd.Series, base: int, years: list[int]) -> dict[int, float]:
    """CPI level index (base = 100) from annual inflation rates in percent."""
    out = {base: 100.0}
    for y in range(base + 1, years[-1] + 1):
        out[y] = out[y - 1] * (1 + float(infl[y]) / 100)
    return {y: v for y, v in out.items() if y in years}


def main() -> None:
    f = c.fmt
    reer, neer = c.imf_series("EREER"), c.imf_series("ENEER")
    infl = c.wdi_case("FP.CPI.TOTL.ZG")
    sen_i, emu_i = infl.loc[c.FOCUS], infl.loc[EMU]
    cpi_sen, cpi_emu = cumulate(sen_i, BASE, YEARS), cumulate(emu_i, BASE, YEARS)
    bilateral = {y: cpi_sen[y] / cpi_emu[y] * 100 for y in YEARS}
    gap = {y: float(sen_i[y] - emu_i[y]) for y in YEARS}
    peer_gap = {p: {y: float(infl.loc[p, y] - emu_i[y]) for y in YEARS} for p in PEG_PEERS}

    r_sen = {y: float(reer.loc[c.FOCUS, y]) for y in YEARS}
    n_sen = {y: float(neer.loc[c.FOCUS, y]) for y in YEARS}
    L = c.LAST_YEAR
    # robustness: the same bilateral rate against France alone, from WDI's published CPI indexes (2010 = 100)
    cpi_idx = c.wdi_case("FP.CPI.TOTL")
    fra_bilateral = {y: float(cpi_idx.loc[c.FOCUS, y] / cpi_idx.loc["FRA", y] * 100) for y in YEARS}
    chg = {"reer_pct": (r_sen[L] / r_sen[REER_FROM] - 1) * 100, "neer_pct": (n_sen[L] / n_sen[REER_FROM] - 1) * 100,
           "bilateral_pct": (bilateral[L] / bilateral[REER_FROM] - 1) * 100,
           "bilateral_fra_pct": (fra_bilateral[L] / fra_bilateral[REER_FROM] - 1) * 100,
           "reer_oil_pct": (r_sen[L] / r_sen[c.PRE_OIL_YEAR] - 1) * 100,
           "bilateral_oil_pct": (bilateral[L] / bilateral[c.PRE_OIL_YEAR] - 1) * 100}

    def direction(x: float) -> str:
        return "about flat" if abs(x) < 1 else ("up" if x > 0 else "down")

    fra_level = "above" if fra_bilateral[L] > 100 else "below"
    # REER change since REER_FROM across the IMF Africa file: 1 = smallest real appreciation (most competitiveness kept)
    reer_chg = (reer[L] / reer[REER_FROM] - 1) * 100
    rk_reer = c.rank_of(reer_chg, c.FOCUS, higher_is_better=False)
    # inflation 2025 across the WEO: 1 = lowest inflation
    pcpi = c.imf_series("PCPIPCH")
    rk_infl = c.rank_of(pcpi[L], c.FOCUS, higher_is_better=False)
    rk_infl_prev = c.rank_of(pcpi[c.OIL_YEAR], c.FOCUS, higher_is_better=False)
    weo_infl = {y: float(pcpi.loc[c.FOCUS, y]) for y in (c.PRE_OIL_YEAR, c.OIL_YEAR, L)}

    fo = c.first_oil()
    ev = [{"id": "first_oil", "x": c.OIL_YEAR, "date": fo["date_or_period"], "label": "First oil (June 2024)",
           "description": f"Sangomar first oil on {c.date_label(fo['date_or_period'])} (BCEAO).", "priority": "core",
           "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]

    # ---- chart 1: the three exchange rate measures ----------------------------------------------------------------
    # Kept under 1,500 characters (Gate 3, G3.18) with every figure, rank and source intact. The page gives the cited
    # version of the euro area's weight in Senegal's imports (s3-import-partners), so the note no longer repeats it.
    note = (f"Index numbers, {BASE} = 100. A rise means Senegal got more expensive relative to its trading partners (a real "
            f"appreciation). The IMF real and nominal effective rates are from its Africa Regional Economic Outlook database "
            f"(annual, trade-weighted, weights not in the file). Our bilateral real rate against the euro area is Senegal's "
            f"consumer price level divided by the euro area's, both cumulated from World Bank WDI inflation rates from {BASE}. "
            f"The nominal term drops out because the CFA franc has been fixed at 655.957 per euro since 1999. From {REER_FROM} to "
            f"{L} the real effective rate rose {f(chg['reer_pct'])}% and the nominal effective rate {f(chg['neer_pct'])}%, while the "
            f"bilateral real rate against the euro area moved {c.signed(chg['bilateral_pct'])}%. Since {c.PRE_OIL_YEAR}, the last year "
            f"before oil, the real effective rate is {c.signed(chg['reer_oil_pct'])}% and the bilateral rate "
            f"{c.signed(chg['bilateral_oil_pct'])}%. Senegal's {REER_FROM}-{L} real appreciation ranks "
            f"{c.of(rk_reer['regional'], rk_reer['regional_n'])} among Sub-Saharan economies in the IMF Africa file (1 = smallest rise). "
            f"No global rank is possible: the IMF publishes this series for Africa only and WDI has no REER for Senegal. The bilateral "
            f"line covers the euro area only, so it misses the naira, cedi, dollar and yuan. The dotted check line is the same "
            f"bilateral rate against France alone, from WDI's published CPI indexes: {f(fra_bilateral[L])} in {L}, "
            f"{c.signed(chg['bilateral_fra_pct'])}% since {REER_FROM}, {direction(chg['bilateral_fra_pct'])} against France and "
            f"{fra_level} its {BASE} level. France's inflation ran below the euro area average in 2022 and 2023, so the two bilateral "
            f"lines differ.")
    take = (f"A real appreciation did happen: the IMF real effective rate rose {f(chg['reer_pct'])}% from {REER_FROM} to {L}. "
            f"But the nominal effective rate rose more ({f(chg['neer_pct'])}%), and against the euro area, where the peg shuts the "
            f"nominal channel, Senegal got slightly cheaper ({c.signed(chg['bilateral_pct'])}%). The appreciation came through the euro "
            f"and partner currencies, not through Senegalese prices.")
    c.write_chart({
        "id": "s9-rer-under-peg",
        "title": f"The peg twist: Senegal's effective and bilateral real exchange rates, {YEARS[0]}-{L}",
        "subtitle": f"IMF real and nominal effective rates, our bilateral real rate against the euro area, and a France-only check, {BASE} = 100",
        "type": "line", "x_label": "Year", "y_label": f"Index, {BASE} = 100 (up = Senegal more expensive)",
        "units": f"index, {BASE} = 100",
        "events": ev,
        "rank": {"global": None, "global_n": 0, "regional": rk_reer["regional"], "regional_n": rk_reer["regional_n"],
                 "year": L, "index": f"Real effective exchange rate change {REER_FROM}-{L}, IMF Africa REO (1 = smallest real appreciation, Sub-Saharan Africa only)"},
        "data": {"series": [
            {"name": "Real effective exchange rate (IMF)", "iso3": c.FOCUS, "x": YEARS, "y": [r_sen[y] for y in YEARS]},
            {"name": "Nominal effective exchange rate (IMF)", "iso3": c.FOCUS, "x": YEARS, "y": [n_sen[y] for y in YEARS], "dash": "dot"},
            {"name": "Bilateral real rate vs euro area (ours, from WDI CPIs)", "iso3": c.FOCUS, "x": YEARS, "y": [bilateral[y] for y in YEARS]},
            {"name": "Bilateral real rate vs France (check, WDI CPI indexes)", "iso3": c.FOCUS, "x": YEARS, "y": [fra_bilateral[y] for y in YEARS], "dash": "dot"},
        ]},
        "sources": [c.src_imf("EREER", "real effective exchange rate, 2010 = 100"),
                    c.src_imf("ENEER", "nominal effective exchange rate, 2010 = 100"),
                    c.src_wdi_t18("FP.CPI.TOTL.ZG", "inflation, consumer prices, annual %, Senegal and the euro area"),
                    c.src_wdi_t18("FP.CPI.TOTL", "consumer price index, 2010 = 100, Senegal and France"),
                    c.src_regions()],
        "note": note, "takeaway": take, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    # ---- chart 2: inflation gap -----------------------------------------------------------------------------------
    names = c.names()
    note2 = (f"Bars and lines are the consumer price inflation rate of each CFA franc country minus the euro area's, in percentage "
             f"points, from World Bank WDI (FP.CPI.TOTL.ZG). With the nominal rate fixed to the euro, a positive gap is the only way "
             f"the real exchange rate against the euro area can rise, so this is the Dutch disease price channel. Senegal's gap was "
             f"{c.signed(gap[c.PRE_OIL_YEAR])} points in {c.PRE_OIL_YEAR}, {c.signed(gap[c.OIL_YEAR])} in {c.OIL_YEAR} and "
             f"{c.signed(gap[L])} in {L} (Senegal {f(sen_i[L])}% against the euro area's {f(emu_i[L])}%). Senegal's {L} inflation of "
             f"{f(weo_infl[L])}% in the IMF World Economic Outlook ranks {c.rank_text(rk_infl)} (1 = lowest inflation), after "
             f"{c.rank_text(rk_infl_prev)} in {c.OIL_YEAR}. Food weighs heavily in Senegal's CPI, so single-year swings can come from "
             f"harvests and import prices rather than oil money, and the 2022-2023 spike was imported inflation shared with the euro area.")
    take2 = (f"The price channel has not opened. Senegal's inflation ran {f(abs(gap[c.OIL_YEAR]))} points below the euro area's in "
             f"{c.OIL_YEAR} and {f(abs(gap[L]))} points below in {L}, which ranks it {c.rank_text(rk_infl)} on {L} inflation "
             f"(1 = lowest). Oil money has not yet shown up as faster domestic price rises.")
    series2 = [{"name": "Senegal minus euro area", "iso3": c.FOCUS, "x": YEARS, "y": [gap[y] for y in YEARS]}]
    for p in PEG_PEERS:
        series2.append({"name": f"{names[p]} minus euro area", "iso3": p, "x": YEARS, "y": [peer_gap[p][y] for y in YEARS], "dash": "dot"})
    c.write_chart({
        "id": "s9-inflation-gap",
        "title": f"The Dutch disease price channel: inflation gap with the euro area, {YEARS[0]}-{L}",
        "subtitle": "Consumer price inflation minus euro area inflation, percentage points, three CFA franc countries",
        "type": "bar", "x_label": "Year", "y_label": "Inflation gap with the euro area, percentage points",
        "units": "percentage points",
        "events": ev,
        "rank": c.rank_block(rk_infl, L, "Inflation, average consumer prices, IMF WEO (1 = lowest)"),
        "data": {"series": series2},
        "sources": [c.src_wdi_t18("FP.CPI.TOTL.ZG", "inflation, consumer prices, annual %"),
                    c.src_imf("PCPIPCH", "inflation, average consumer prices, all economies, used for the ranks"),
                    c.src_regions()],
        "note": note2, "takeaway": take2, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    # ---- chart 3: WAEMU inflation from the BCEAO monthly bulletin -----------------------------------------------
    bc = c.bceao()
    bms = bc[bc["table"] == "BMS_T2.3.2.1_inflation"].copy()
    bms["iso3"] = bms["item"].map(BMS_NAMES)
    if bms["iso3"].isna().any():
        raise ValueError(f"unmapped BMS items: {sorted(set(bms.loc[bms['iso3'].isna(), 'item']))}")
    cols = sorted(set(bms["year"]))
    annual = [y for y in cols if len(y) == 4]
    months = [y for y in cols if len(y) == 7]
    latest = months[-1]
    cats = annual + [latest]
    labels = [f"{y} average" for y in annual] + [f"{c.month_label(latest)} (year on year)"]
    piv = bms.pivot(index="iso3", columns="year", values="value")
    order = [i for i in c.waemu_isos() if i in piv.index] + ["WAEMU"]
    series3 = []
    for iso in order:
        series3.append({"name": names.get(iso, iso), "iso3": iso, "x": labels, "y": [float(piv.loc[iso, k]) for k in cats]})
    countries = [i for i in order if i != "WAEMU"]
    rk_w = {}
    for k in cats:
        v = piv.loc[countries, k].astype(float)
        rk_w[k] = {"rank": int(v.rank(method="min")[c.FOCUS]), "n": int(len(v)), "sen": float(v[c.FOCUS]), "waemu": float(piv.loc["WAEMU", k])}
    y25 = annual[-1]

    def rel(k: str) -> str:
        s, w = round(rk_w[k]["sen"], 1), round(rk_w[k]["waemu"], 1)
        return "above" if s > w else ("below" if s < w else "equal to")

    above_any = any(rel(k) == "above" for k in (y25, latest))
    note3 = (f"Consumer price inflation in the eight WAEMU countries, which all use the CFA franc, from BCEAO's monthly statistical "
             f"bulletin of {c.month_label(latest)}: annual averages for {c.names_list(annual)} and the year-on-year rate for "
             f"{c.month_label(latest)}. Within a monetary union the nominal rate between members is fixed, so a country whose prices rise "
             f"faster than its neighbours' loses competitiveness against them, and a spending effect from oil money would show up here "
             f"first. In {y25} Senegal's inflation ({f(rk_w[y25]['sen'])}%) was {rel(y25)} the WAEMU average of {f(rk_w[y25]['waemu'])}% "
             f"and ranked {rk_w[y25]['rank']} of {rk_w[y25]['n']} WAEMU countries (1 = lowest). In {c.month_label(latest)} "
             f"({f(rk_w[latest]['sen'])}%) it was {rel(latest)} the average of {f(rk_w[latest]['waemu'])}% and ranked "
             f"{rk_w[latest]['rank']} of {rk_w[latest]['n']}. Several WAEMU countries had falling prices in {y25}, which pulls the zone "
             f"average down. The bulletin's table gives only these periods, so this is a spot check, not a monthly series.")
    if above_any:
        take3 = (f"Inside the CFA franc zone the picture is mixed. Senegal's {y25} inflation of {f(rk_w[y25]['sen'])}% was {rel(y25)} the "
                 f"WAEMU average of {f(rk_w[y25]['waemu'])}% and ranked {rk_w[y25]['rank']} of {rk_w[y25]['n']} (1 = lowest), while in "
                 f"{c.month_label(latest)} it was {f(rk_w[latest]['sen'])}% against {f(rk_w[latest]['waemu'])}% and ranked "
                 f"{rk_w[latest]['rank']} of {rk_w[latest]['n']}. One year above the zone average at a very low level is a point to watch, not yet a trend.")
    else:
        take3 = (f"Inside the CFA franc zone Senegal's prices are not running ahead of its neighbours': its {y25} inflation ranked "
                 f"{rk_w[y25]['rank']} of {rk_w[y25]['n']} WAEMU countries (1 = lowest) and its {c.month_label(latest)} rate ranked "
                 f"{rk_w[latest]['rank']} of {rk_w[latest]['n']}. A spending effect from oil money would show up here first, and it has not.")
    c.write_chart({
        "id": "s9-waemu-inflation",
        "title": f"Inflation across the CFA franc zone: WAEMU countries, {annual[0]}-{y25} averages and {c.month_label(latest)}",
        "subtitle": "BCEAO monthly statistical bulletin, consumer prices, percent",
        "type": "bar", "x_label": "Period", "y_label": "Consumer price inflation, percent",
        "units": "percent",
        "data": {"series": series3},
        "sources": [c.src_from_rows(bms, f"BCEAO, Bulletin mensuel des statistiques, {c.month_label(latest)}, Tableau 2.3.2.1 (inflation by WAEMU member)")],
        "note": note3, "takeaway": take3, "rubric_rows": ["X2", "9.2"], "script": SCRIPT,
    })

    c.write_facts("peg", {
        "years": [YEARS[0], L], "base": BASE, "reer_from": REER_FROM,
        "reer": r_sen, "neer": n_sen, "bilateral": bilateral, "bilateral_fra": fra_bilateral, "cpi_sen": cpi_sen, "cpi_emu": cpi_emu,
        "infl_sen": {y: float(sen_i[y]) for y in YEARS}, "infl_emu": {y: float(emu_i[y]) for y in YEARS},
        "gap": gap, "peer_gap": peer_gap, "changes": chg, "rank_reer_change": rk_reer,
        "weo_infl": weo_infl, "rank_infl": rk_infl, "rank_infl_prev": rk_infl_prev,
        "waemu": {"cats": cats, "latest_month": latest, "ranks": rk_w,
                  "values": {iso: {k: float(piv.loc[iso, k]) for k in cats} for iso in order}},
    })
    print("s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation written")


if __name__ == "__main__":
    main()
