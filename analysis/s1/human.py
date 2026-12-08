"""Section 1, row 1.3: human development vs the Sub-Saharan average.

Builds:
  charts/s1-hdi-trend.json                HDI 1990-2023, Senegal vs peers and the UNDP Sub-Saharan aggregate
  charts/s1-life-expectancy.json          life expectancy at birth 2000-2024 (WDI), vs peers and SSF
  charts/s1-literacy.json                 adult literacy, survey years (WDI), vs peers and SSF
  charts/s1-enrollment.json               gross enrollment by level, latest common year (WDI)
  charts/s1-human-development-table.json  scorecard: Senegal vs SSA with global and SSA ranks
  analysis/s1/facts/human.json            every number the takeaways quote

Inputs (data/clean/ only): macro_hdi.csv, macro_social.csv, regions.csv, config/peers.json.
Ranks: 1 = best (highest value), World Bank economies only (aggregates dropped),
Sub-Saharan Africa = the 48 economies with region_code SSF in regions.csv.
Run: .venv/bin/python analysis/s1/human.py
"""
from __future__ import annotations

import pandas as pd

from common import (CLEAN, FOCUS, UNDP_SSA, UNDP_SSA_CHART_CODE, country_names,
                    default_isos, economy_isos, fmt, fmt_signed, rank_of,
                    rank_text, regional_aggregate, regions, regions_source,
                    ssa_isos, switcher_isos, undp_source, wdi_source,
                    write_chart, write_facts)

SCRIPT = "analysis/s1/human.py"

# Ranks for the sparse WDI series compare each economy's latest value in the
# years [Y - WINDOW + 1, Y], where Y is the comparison year. Senegal's own
# value is its value in year Y.
WINDOW = 5

UNDP_ROWS = [
    ("HDR.hdi", "Human Development Index (0 to 1)", 3),
    ("HDR.le", "Life expectancy at birth, years (UNDP)", 1),
    ("HDR.eys", "Expected years of schooling", 1),
    ("HDR.mys", "Mean years of schooling", 1),
    ("HDR.gnipc", "GNI per person, 2021 PPP dollars", 0),
]
WDI_ROWS = [
    ("SP.DYN.LE00.IN", "Life expectancy at birth, years", 1),
    ("SE.ADT.LITR.ZS", "Adult literacy rate, % of people 15 and older", 1),
    ("SE.PRM.ENRR", "Gross enrollment, primary school, %", 1),
    ("SE.SEC.ENRR", "Gross enrollment, secondary school, %", 1),
    ("SE.TER.ENRR", "Gross enrollment, tertiary education, %", 1),
]
LEVELS = [("SE.PRM.ENRR", "Primary"), ("SE.SEC.ENRR", "Secondary"), ("SE.TER.ENRR", "Tertiary")]


# ----------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------

def load_hdi() -> pd.DataFrame:
    return pd.read_csv(CLEAN / "macro_hdi.csv")


def load_social() -> pd.DataFrame:
    return pd.read_csv(CLEAN / "macro_social.csv")


def wide(df: pd.DataFrame, code: str) -> pd.DataFrame:
    """iso3 x year table of one indicator."""
    d = df[df["indicator_code"] == code].dropna(subset=["value"])
    return d.pivot_table(index="iso3", columns="year", values="value", aggfunc="first")


def latest_in_window(w: pd.DataFrame, year: int, window: int = WINDOW) -> pd.Series:
    """Each economy's latest value in [year - window + 1, year]."""
    cols = [c for c in w.columns if year - window + 1 <= c <= year]
    return w[cols].ffill(axis=1).iloc[:, -1] if cols else pd.Series(dtype=float)


def latest_year_in_window(w: pd.DataFrame, year: int, window: int = WINDOW) -> pd.Series:
    cols = [c for c in w.columns if year - window + 1 <= c <= year]
    sub = w[cols]
    return sub.apply(lambda r: r.last_valid_index(), axis=1)


# ----------------------------------------------------------------------------
# Scorecard rows
# ----------------------------------------------------------------------------

def undp_row(hdi: pd.DataFrame, code: str, label: str, nd: int) -> dict:
    w = wide(hdi, code)
    year = int(max(c for c in w.columns if pd.notna(w.loc[FOCUS, c])))
    if pd.isna(w.loc[UNDP_SSA, year]):
        raise ValueError(f"UNDP SSA aggregate has no {code} in {year}")
    vals = w[year]
    r = rank_of(vals, FOCUS, higher_is_better=True)
    peers = {iso: (float(vals[iso]) if iso in vals.index and pd.notna(vals[iso]) else None)
             for iso in default_isos()}
    return {"code": code, "label": label, "nd": nd, "year": year, "source": "UNDP HDR 2025",
            "sen": float(vals[FOCUS]), "ssa": float(vals[UNDP_SSA]),
            "ssa_name": "UNDP aggregate", "gap": float(vals[FOCUS] - vals[UNDP_SSA]),
            "rank": r, "peers": peers}


def wdi_row(so: pd.DataFrame, code: str, label: str, nd: int) -> dict:
    agg = regional_aggregate()["code"]
    w = wide(so, code)
    common = [c for c in w.columns if pd.notna(w.loc[FOCUS, c]) and pd.notna(w.loc[agg, c])]
    year = int(max(common))
    sen_latest = int(max(c for c in w.columns if pd.notna(w.loc[FOCUS, c])))
    vals = latest_in_window(w, year)
    r = rank_of(vals, FOCUS, higher_is_better=True)
    yrs = latest_year_in_window(w, year)
    ranked = vals.dropna()
    ranked = ranked[ranked.index.isin(economy_isos())]
    peers = {}
    for iso in default_isos():
        if iso in vals.index and pd.notna(vals[iso]):
            peers[iso] = {"value": float(vals[iso]), "year": int(yrs[iso])}
        else:
            peers[iso] = None
    return {"code": code, "label": label, "nd": nd, "year": year, "source": "World Bank WDI",
            "sen": float(w.loc[FOCUS, year]), "ssa": float(w.loc[agg, year]),
            "ssa_name": "World Bank aggregate", "gap": float(w.loc[FOCUS, year] - w.loc[agg, year]),
            "rank": r, "rank_window": [year - WINDOW + 1, year],
            "rank_years_used": sorted({int(y) for y in yrs[ranked.index].dropna()}),
            "sen_latest_year": sen_latest, "sen_latest": float(w.loc[FOCUS, sen_latest]),
            "peers": peers}


# ----------------------------------------------------------------------------
# Charts
# ----------------------------------------------------------------------------

def series_from_wide(w: pd.DataFrame, iso: str, name: str, code: str | None = None, nd: int = 3) -> dict | None:
    if iso not in w.index:
        return None
    s = w.loc[iso].dropna()
    if s.empty:
        return None
    return {"name": name, "iso3": code or iso, "x": [int(y) for y in s.index],
            "y": [round(float(v), nd) for v in s.values]}


def chart_hdi(hdi: pd.DataFrame, row: dict, extra: dict) -> None:
    w = wide(hdi, "HDR.hdi")
    names = country_names()
    series = []
    for iso in switcher_isos():
        s = series_from_wide(w, iso, names[iso])
        if s:
            series.append(s)
    series.append(series_from_wide(w, UNDP_SSA, "Sub-Saharan Africa (UNDP)", UNDP_SSA_CHART_CODE))
    r = row["rank"]
    y = row["year"]
    if row["gap"] >= 0:
        raise ValueError("Senegal's HDI is no longer below the Sub-Saharan aggregate, rewrite the s1-hdi-trend takeaway")
    takeaway = (
        f"Senegal's HDI was {fmt(row['sen'], 3)} in {y}, below the Sub-Saharan average of {fmt(row['ssa'], 3)}. "
        f"It ranks {rank_text(r, 'global')} worldwide and {rank_text(r, 'regional')} in Sub-Saharan Africa "
        f"(1 = highest)."
    )
    if extra["rank_mismatches_all_economies"] != 0:
        raise ValueError("our HDI ranks no longer match UNDP's for every economy, rewrite the note")
    note = (
        f"Human Development Index (UNDP HDR 2025), a 0 to 1 summary of life expectancy, schooling and income. "
        f"Ranks are ours, computed from the {y} HDI values of the {r['global_n']} economies that have one. They "
        f"match UNDP's published ranks for all {extra['official_rank_n']} economies (Senegal "
        f"{extra['official_rank']} of {extra['official_rank_n']}). "
        f"The Sub-Saharan rank uses the {r['regional_n']} economies of the World Bank's Sub-Saharan Africa region. "
        f"The regional line is UNDP's own Sub-Saharan Africa aggregate. Change {extra['first_year']} to {y}: "
        f"Senegal {fmt_signed(extra['sen_change'], 3)}, Sub-Saharan Africa {fmt_signed(extra['ssa_change'], 3)}. "
        f"The switcher adds other WAEMU and ECOWAS members."
    )
    write_chart({
        "id": "s1-hdi-trend",
        "title": f"Human Development Index, {extra['first_year']}-{y}",
        "type": "line",
        "x_label": "Year",
        "y_label": "HDI, 0 to 1 (higher is better)",
        "units": "index, 0 to 1",
        "peer_switcher": True,
        "rank": {"global": r["global"], "global_n": r["global_n"], "regional": r["regional"],
                 "regional_n": r["regional_n"], "year": y, "index": "HDI"},
        "data": {"series": series},
        "sources": [undp_source(), regions_source()],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.3", "G2"],
        "script": SCRIPT,
    })


def chart_life(so: pd.DataFrame, row: dict, extra: dict) -> None:
    agg = regional_aggregate()["code"]
    w = wide(so, "SP.DYN.LE00.IN")
    names = country_names()
    series = []
    for iso in switcher_isos():
        s = series_from_wide(w, iso, names[iso], nd=2)
        if s:
            series.append(s)
    series.append(series_from_wide(w, agg, regional_aggregate()["name"], nd=2))
    r = row["rank"]
    y = row["year"]
    takeaway = (
        f"A Senegalese baby born in {y} could expect to live {fmt(row['sen'], 1)} years, "
        f"{fmt(row['gap'], 1)} years longer than the Sub-Saharan average of {fmt(row['ssa'], 1)}. "
        f"Senegal ranks {rank_text(r, 'global')} worldwide and {rank_text(r, 'regional')} in Sub-Saharan Africa."
    ) if row["gap"] > 0 else (
        f"Life expectancy at birth in Senegal was {fmt(row['sen'], 1)} years in {y}, against "
        f"{fmt(row['ssa'], 1)} for Sub-Saharan Africa. Senegal ranks {rank_text(r, 'global')} worldwide and "
        f"{rank_text(r, 'regional')} in Sub-Saharan Africa."
    )
    note = (
        f"Life expectancy at birth in years (WDI SP.DYN.LE00.IN). Sub-Saharan Africa is the World Bank aggregate "
        f"({agg}). Rank 1 = longest life expectancy, among the {r['global_n']} economies with a {y} value, "
        f"aggregates dropped. Senegal's gap over the region was {fmt(extra['gap_first'], 1)} years in "
        f"{extra['first_year']} and {fmt(row['gap'], 1)} in {y}. UNDP's figure for {extra['undp_year']} is "
        f"{fmt(extra['undp_value'], 1)} years, a different estimate used inside the HDI."
    )
    write_chart({
        "id": "s1-life-expectancy",
        "title": f"Life expectancy at birth, {extra['first_year']}-{y}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Life expectancy at birth, years",
        "units": "years",
        "peer_switcher": True,
        "rank": {"global": r["global"], "global_n": r["global_n"], "regional": r["regional"],
                 "regional_n": r["regional_n"], "year": y, "index": "Life expectancy at birth"},
        "data": {"series": series},
        "sources": [wdi_source("SP.DYN.LE00.IN"), regions_source()],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.3", "G2"],
        "script": SCRIPT,
    })


def chart_literacy(so: pd.DataFrame, row: dict, extra: dict) -> None:
    agg = regional_aggregate()["code"]
    w = wide(so, "SE.ADT.LITR.ZS")
    names = country_names()
    series = []
    for iso in default_isos():
        s = series_from_wide(w, iso, names[iso], nd=1)
        if s:
            series.append(s)
    series.append(series_from_wide(w, agg, regional_aggregate()["name"], nd=1))
    sen = w.loc[FOCUS].dropna()
    sen_years = [int(c) for c in sen.index]
    r = row["rank"]
    y = row["year"]
    first = min(sen_years)
    if row["gap"] >= 0:
        raise ValueError("Senegal's literacy is no longer below the region, rewrite the takeaway")
    takeaway = (
        f"Only {fmt(row['sen'], 0)}% of Senegalese adults could read and write in {y}, against "
        f"{fmt(row['ssa'], 0)}% across Sub-Saharan Africa, a gap of {fmt(abs(row['gap']), 0)} points. "
        f"Senegal ranks {rank_text(r, 'global')} worldwide and {rank_text(r, 'regional')} in Sub-Saharan Africa."
    )
    note = (
        f"Adult literacy rate, % of people aged 15 and older (WDI SE.ADT.LITR.ZS). Points are survey or census "
        f"years only. Senegal has {len(sen_years)} values from {first} to {max(sen_years)}, and they jump between "
        f"surveys (from {fmt(extra['drop_from'], 1)}% in {extra['drop_from_year']} to {fmt(extra['drop_to'], 1)}% in "
        f"{extra['drop_to_year']}), so read the trend loosely. Sub-Saharan Africa is the World Bank aggregate "
        f"({agg}). Ranks compare each economy's latest value from {row['rank_window'][0]} to {row['rank_window'][1]} "
        f"({r['global_n']} economies worldwide, {r['regional_n']} in Sub-Saharan Africa), 1 = highest literacy. "
        f"Only {extra['hic_ranked']} of the {r['global_n']} are high-income economies, because most rich "
        f"economies report no literacy rate, so the global rank compares mostly developing economies."
    )
    write_chart({
        "id": "s1-literacy",
        "title": f"Adult literacy rate, {int(min(w.columns))}-{int(max(w.columns))}",
        "type": "scatter",
        "x_label": "Year",
        "y_label": "Adult literacy rate, % of people 15 and older",
        "units": "percent of people aged 15 and older",
        "rank": {"global": r["global"], "global_n": r["global_n"], "regional": r["regional"],
                 "regional_n": r["regional_n"], "year": y, "index": "Adult literacy rate"},
        "data": {"series": series},
        "sources": [wdi_source("SE.ADT.LITR.ZS"), regions_source()],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.3", "G2"],
        "script": SCRIPT,
    })


def year_runs(years: list[int]) -> str:
    """[2016, 2017, 2018, 2021] -> '2016 to 2018 and 2021'."""
    runs, start, prev = [], None, None
    for y in sorted(years):
        if start is None:
            start = prev = y
        elif y == prev + 1:
            prev = y
        else:
            runs.append((start, prev))
            start = prev = y
    if start is not None:
        runs.append((start, prev))
    parts = [f"{a} to {b}" if a != b else f"{a}" for a, b in runs]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def missing_years(so: pd.DataFrame, code: str, iso: str = FOCUS) -> list[int]:
    """Years inside an economy's own first-to-last span with no value."""
    have = wide(so, code).loc[iso].dropna()
    lo, hi = int(have.index.min()), int(have.index.max())
    return [y for y in range(lo, hi + 1) if y not in set(int(x) for x in have.index)]


def last_gap_edges(so: pd.DataFrame, code: str, iso: str = FOCUS) -> dict | None:
    """Values just before and just after an economy's latest run of missing years."""
    gaps = missing_years(so, code, iso)
    if not gaps:
        return None
    end = start = gaps[-1]
    while start - 1 in gaps:
        start -= 1
    s = wide(so, code).loc[iso].dropna()
    s.index = [int(x) for x in s.index]
    return {"gap": [start, end], "before_year": start - 1, "before": float(s[start - 1]),
            "after_year": end + 1, "after": float(s[end + 1])}


def gaps_sentence(gaps: dict[str, list[int]]) -> str:
    """Senegal's missing years for primary and secondary enrollment, as one sentence."""
    names = dict(LEVELS)
    prim, sec = gaps["SE.PRM.ENRR"], gaps["SE.SEC.ENRR"]
    if not prim and not sec:
        return "Senegal's primary and secondary series have no missing years."
    if prim == sec:
        return f"Senegal has no primary or secondary data for {year_runs(prim)}."
    bits = [f"no {names[c].lower()} data for {year_runs(g)}" for c, g in gaps.items() if g]
    return "Senegal has " + " and ".join(bits) + "."


def chart_enrollment(so: pd.DataFrame, rows: dict) -> None:
    agg = regional_aggregate()["code"]
    names = country_names()
    names[agg] = regional_aggregate()["name"]
    isos = default_isos() + [agg]
    labels = [f"{lab} ({rows[code]['year']})" for code, lab in LEVELS]
    series, years_used = [], {}
    for iso in isos:
        ys, used = [], []
        for code, lab in LEVELS:
            w = wide(so, code)
            yr = rows[code]["year"]
            if iso in (FOCUS, agg):
                v = w.loc[iso, yr]
                ys.append(round(float(v), 1))
                used.append(yr)
            else:
                vals = latest_in_window(w, yr)
                yrs = latest_year_in_window(w, yr)
                if iso in vals.index and pd.notna(vals[iso]):
                    ys.append(round(float(vals[iso]), 1))
                    used.append(int(yrs[iso]))
                else:
                    ys.append(None)
                    used.append(None)
        series.append({"name": names[iso], "iso3": iso, "x": labels, "y": ys})
        years_used[iso] = used
    prim, sec, ter = (rows[c] for c, _ in LEVELS)
    if not (prim["gap"] < -5 and abs(sec["gap"]) < 3 and ter["gap"] > 0):
        raise ValueError("the enrollment pattern changed with the data, rewrite the s1-enrollment takeaway")
    takeaway = (
        f"Senegal enrolls fewer children than the regional average in primary school ({fmt(prim['sen'], 0)}% "
        f"against {fmt(prim['ssa'], 0)}%) and about the same share in secondary ({fmt(sec['sen'], 0)}% against "
        f"{fmt(sec['ssa'], 0)}%), but a larger share of the age group in tertiary education "
        f"({fmt(ter['sen'], 0)}% against {fmt(ter['ssa'], 0)}%)."
    )
    off = []
    for iso in default_isos()[1:]:
        for (code, lab), yu in zip(LEVELS, years_used[iso]):
            if yu is None:
                off.append(f"{names[iso]} {lab.lower()}: no value")
            elif yu != rows[code]["year"]:
                off.append(f"{names[iso]} {lab.lower()}: {yu}")
    gaps = {code: missing_years(so, code) for code in ("SE.PRM.ENRR", "SE.SEC.ENRR")}
    note = (
        f"Gross enrollment ratio: pupils at a level, of any age, as a % of the official age group (WDI SE.PRM.ENRR, "
        f"SE.SEC.ENRR, SE.TER.ENRR). It can pass 100 when older or repeating pupils enroll. Each level uses the "
        f"latest year in which both Senegal and the Sub-Saharan aggregate ({agg}) have data. Peers use their latest "
        f"value in the {WINDOW} years up to that year"
        + (", with these exceptions: " + ", ".join(off) if off else "") + ". "
        + gaps_sentence(gaps)
    )
    write_chart({
        "id": "s1-enrollment",
        "title": "Gross school enrollment by level, latest year",
        "type": "bar",
        "x_label": "Level of education (year compared)",
        "y_label": "Gross enrollment ratio, %",
        "units": "percent of the official age group",
        "data": {"series": series},
        "sources": [wdi_source(c) for c, _ in LEVELS],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.3"],
        "script": SCRIPT,
    })
    rows["_enrollment_years_used"] = years_used
    rows["_enrollment_gaps"] = gaps
    rows["_enrollment_gaps_sentence"] = gaps_sentence(gaps)


def chart_table(table_rows: list[dict], extra: dict, undp_le: dict) -> None:
    out = []
    for row in table_rows:
        nd = row["nd"]
        out.append([
            row["label"],
            row["year"],
            round(row["sen"], nd) if nd else round(row["sen"]),
            round(row["ssa"], nd) if nd else round(row["ssa"]),
            round(row["gap"], nd) if nd else round(row["gap"]),
            rank_text(row["rank"], "global"),
            rank_text(row["rank"], "regional"),
            f"{row['source']} ({row['ssa_name']} for Sub-Saharan Africa)",
        ])
    hdi = next(r for r in table_rows if r["code"] == "HDR.hdi")
    mys = next(r for r in table_rows if r["code"] == "HDR.mys")
    le = next(r for r in table_rows if r["code"] == "SP.DYN.LE00.IN")
    # The takeaway makes three claims. Check each one instead of assuming it.
    worst_ssa = max(table_rows, key=lambda r: r["rank"]["regional"] / r["rank"]["regional_n"])
    best_ssa = min(table_rows, key=lambda r: r["rank"]["regional"] / r["rank"]["regional_n"])
    if not (extra["gni_minus_hdi"] < 0 and worst_ssa["code"] == "HDR.mys" and best_ssa["code"] == "SP.DYN.LE00.IN"):
        raise ValueError("the scorecard story changed with the data, rewrite the s1-human-development-table takeaway")
    takeaway = (
        f"Senegal ranks {extra['gni_rank']} of {extra['gni_rank_n']} on income per person but "
        f"{hdi['rank']['global']} of {hdi['rank']['global_n']} on the HDI, and schooling explains the gap: mean "
        f"years of schooling is {fmt(mys['sen'], 1)} against {fmt(mys['ssa'], 1)} in the region "
        f"({rank_text(mys['rank'], 'regional')} in Sub-Saharan Africa). Health is the strength, with life "
        f"expectancy {rank_text(le['rank'], 'regional')} in the region."
    )
    # N differs by row. Describe it from the rows instead of assuming one N per source.
    undp_n = sorted({r["rank"]["global_n"] for r in table_rows if r["source"].startswith("UNDP")})
    undp_n_text = (f"{undp_n[0]} economies" if len(undp_n) == 1
                   else f"{undp_n[0]} to {undp_n[-1]} economies, depending on the indicator")
    wdi_rows = [r for r in table_rows if r["source"] == "World Bank WDI"]
    wdi_hi = max(wdi_rows, key=lambda r: r["rank"]["global_n"])
    wdi_lo = min(wdi_rows, key=lambda r: r["rank"]["global_n"])
    short = lambda r: r["label"].split(",")[0].lower()  # noqa: E731
    note = (
        "Ranks: 1 = highest value, World Bank economies only, Sub-Saharan Africa = the "
        f"{len(ssa_isos())} economies of the World Bank's Sub-Saharan Africa region. UNDP rows rank every economy in the "
        f"HDR 2025 file with a value that year ({undp_n_text}). WDI rows rank every economy with a value in the "
        f"{WINDOW} years up to the year shown, so N depends on how many economies report: "
        f"{wdi_hi['rank']['global_n']} for {short(wdi_hi)} but only {wdi_lo['rank']['global_n']} for "
        f"{short(wdi_lo)}. The year shown is the latest year in which "
        "both Senegal and the regional aggregate have data. Gap = Senegal minus the Sub-Saharan aggregate. "
        f"Income vs HDI: Senegal's GNI per person rank minus its HDI rank is {extra['gni_minus_hdi']} "
        "(a negative number means a worse HDI rank than income rank). UNDP and WDI estimate life expectancy "
        f"separately. The table shows WDI's figure. UNDP's {undp_le['year']} figure, used inside the HDI, is "
        f"{fmt(undp_le['sen'], 1)} years ({rank_text(undp_le['rank'], 'global')} worldwide, "
        f"{rank_text(undp_le['rank'], 'regional')} in Sub-Saharan Africa)."
    )
    columns = ["Indicator", "Year", "Senegal", "Sub-Saharan Africa", "Senegal minus Sub-Saharan Africa",
               "Senegal's global rank (of N)", "Senegal's Sub-Saharan rank (of N)", "Source"]
    sources = [undp_source()] + [wdi_source(c) for c, _, _ in WDI_ROWS] + [regions_source()]
    write_chart({
        "id": "s1-human-development-table",
        "title": "Human development scorecard: Senegal vs Sub-Saharan Africa",
        "type": "table",
        "units": "units as named in each row",
        "rank": {"global": hdi["rank"]["global"], "global_n": hdi["rank"]["global_n"],
                 "regional": hdi["rank"]["regional"], "regional_n": hdi["rank"]["regional_n"],
                 "year": hdi["year"], "index": "HDI"},
        "data": {"columns": columns, "rows": out},
        "sources": sources,
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.3", "G2"],
        "script": SCRIPT,
    })


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------

def main() -> None:
    hdi = load_hdi()
    so = load_social()

    undp = {code: undp_row(hdi, code, label, nd) for code, label, nd in UNDP_ROWS}
    wdi = {code: wdi_row(so, code, label, nd) for code, label, nd in WDI_ROWS}

    # Our HDI ranks against UNDP's published ranks, for every economy.
    w = wide(hdi, "HDR.hdi")
    year = undp["HDR.hdi"]["year"]
    vals = w[year].dropna()
    vals = vals[vals.index.isin(economy_isos())]
    ours = vals.round(3).rank(ascending=False, method="min")
    official = hdi[(hdi["indicator_code"] == "HDR.hdi_rank") & (hdi["year"] == year)].set_index("iso3")["value"]
    both = pd.concat([ours.rename("ours"), official.rename("official")], axis=1).dropna()
    mismatch = both[both["ours"] != both["official"]]
    if int(official[FOCUS]) != undp["HDR.hdi"]["rank"]["global"]:
        raise ValueError(f"our HDI rank {undp['HDR.hdi']['rank']} differs from UNDP's {official[FOCUS]}")

    # Income rank vs HDI rank (UNDP's "GNI per capita rank minus HDI rank").
    g = wide(hdi, "HDR.gnipc")[year]
    g = g[g.index.isin(vals.index)].dropna()
    gni_rank = g.rank(ascending=False, method="min")
    gni_minus_hdi = int(gni_rank[FOCUS] - official[FOCUS])
    peers_gap = {iso: int(gni_rank[iso] - official[iso]) for iso in default_isos() if iso in official.index}

    hw = wide(hdi, "HDR.hdi")
    sen_hdi = hw.loc[FOCUS].dropna()
    ssa_hdi = hw.loc[UNDP_SSA].dropna()
    first = int(max(sen_hdi.index.min(), ssa_hdi.index.min()))
    # SSA rank over time (N changes with coverage, so it is reported with its N).
    ssa_rank_by_year = {}
    for yr in [first, 2000, 2010, year]:
        if yr in hw.columns:
            rr = rank_of(hw[yr], FOCUS)
            ssa_rank_by_year[yr] = rr
    hdi_extra = {
        "official_rank": int(official[FOCUS]), "official_rank_n": int(official.notna().sum()),
        "rank_mismatches_all_economies": int(len(mismatch)),
        "first_year": first,
        "sen_first": float(sen_hdi[first]), "ssa_first": float(ssa_hdi[first]),
        "sen_change": float(sen_hdi[year] - sen_hdi[first]), "ssa_change": float(ssa_hdi[year] - ssa_hdi[first]),
        "gap_first": float(sen_hdi[first] - ssa_hdi[first]),
        "ssa_median_48": float(vals[vals.index.isin(ssa_isos())].median()),
        "ranks_over_time": ssa_rank_by_year,
    }
    chart_hdi(hdi, undp["HDR.hdi"], hdi_extra)

    le = wdi["SP.DYN.LE00.IN"]
    lw = wide(so, "SP.DYN.LE00.IN")
    agg = regional_aggregate()["code"]
    le_first = int(min(c for c in lw.columns if pd.notna(lw.loc[FOCUS, c]) and pd.notna(lw.loc[agg, c])))
    le_extra = {"first_year": le_first,
                "gap_first": float(lw.loc[FOCUS, le_first] - lw.loc[agg, le_first]),
                "sen_first": float(lw.loc[FOCUS, le_first]), "ssa_first": float(lw.loc[agg, le_first]),
                "undp_year": undp["HDR.le"]["year"], "undp_value": undp["HDR.le"]["sen"]}
    chart_life(so, le, le_extra)

    lit = wdi["SE.ADT.LITR.ZS"]
    litw = wide(so, "SE.ADT.LITR.ZS")
    sen_lit = litw.loc[FOCUS].dropna()
    diffs = sen_lit.diff().dropna()
    drop_to_year = int(diffs.idxmin())
    drop_from_year = int(sen_lit.index[list(sen_lit.index).index(drop_to_year) - 1])
    ranked = latest_in_window(litw, lit["year"]).dropna()
    ranked = ranked[ranked.index.isin(economy_isos())]
    reg = regions()
    hic = set(reg.loc[reg["income_code"] == "HIC", "iso3"])
    lit_extra = {"drop_from_year": drop_from_year, "drop_from": float(sen_lit[drop_from_year]),
                 "drop_to_year": drop_to_year, "drop_to": float(sen_lit[drop_to_year]),
                 "hic_ranked": int(len(set(ranked.index) & hic)), "hic_total": int(len(hic & economy_isos()))}
    chart_literacy(so, lit, lit_extra)
    enroll_rows = {code: wdi[code] for code, _ in LEVELS}
    chart_enrollment(so, enroll_rows)

    table_rows = [undp["HDR.hdi"], wdi["SP.DYN.LE00.IN"], undp["HDR.eys"], undp["HDR.mys"],
                  wdi["SE.ADT.LITR.ZS"], wdi["SE.PRM.ENRR"], wdi["SE.SEC.ENRR"], wdi["SE.TER.ENRR"],
                  undp["HDR.gnipc"]]
    table_extra = {"gni_rank": int(gni_rank[FOCUS]), "gni_rank_n": int(len(g)),
                   "gni_minus_hdi": gni_minus_hdi, "peers_gni_minus_hdi": peers_gap}
    chart_table(table_rows, table_extra, undp["HDR.le"])

    write_facts("human", {"undp": undp, "wdi": wdi, "hdi_extra": hdi_extra, "life_extra": le_extra,
                          "table_extra": table_extra, "literacy_extra": lit_extra,
                          "enrollment_years_used": enroll_rows.get("_enrollment_years_used"),
                          "enrollment_gaps": enroll_rows.get("_enrollment_gaps"),
                          "enrollment_gaps_sentence": enroll_rows.get("_enrollment_gaps_sentence"),
                          "enrollment_gap_edges": {c: last_gap_edges(so, c) for c in ("SE.PRM.ENRR", "SE.SEC.ENRR")}})

    print("human.py: wrote 5 charts and facts/human.json")
    for code, r in {**undp, **wdi}.items():
        extra = f" window {r.get('rank_window')} years used {r.get('rank_years_used')}" if "rank_window" in r else ""
        print(f"  {code} {r['year']}: SEN {r['sen']:.3f} SSA {r['ssa']:.3f} gap {r['gap']:+.3f} "
              f"rank {rank_text(r['rank'], 'global')} / {rank_text(r['rank'], 'regional')}{extra}")
        print(f"      peers {r['peers']}")
    print(f"  HDI rank check: mismatches with UNDP over {len(both)} economies = {len(mismatch)}")
    if len(mismatch):
        print(mismatch.head(10))
    print(f"  HDI {first}: SEN {hdi_extra['sen_first']:.3f} SSA {hdi_extra['ssa_first']:.3f}; change SEN "
          f"{hdi_extra['sen_change']:+.3f} SSA {hdi_extra['ssa_change']:+.3f}; SSA median of 48 {hdi_extra['ssa_median_48']:.3f}")
    print(f"  SEN SSA rank over time: { {y: (r['regional'], r['regional_n'], r['global'], r['global_n']) for y, r in ssa_rank_by_year.items()} }")
    print(f"  GNI rank {table_extra['gni_rank']} of {table_extra['gni_rank_n']}, GNI-HDI {gni_minus_hdi}, peers {peers_gap}")
    print(f"  life expectancy gap {le_first}: {le_extra['gap_first']:.2f} ({le_extra['sen_first']:.2f} vs {le_extra['ssa_first']:.2f})")
    print(f"  enrollment years used: {enroll_rows.get('_enrollment_years_used')}")
    print("  Senegal literacy by year:", {int(k): round(float(v), 1) for k, v in wide(so, 'SE.ADT.LITR.ZS').loc[FOCUS].dropna().items()})
    for code, _ in LEVELS:
        s = wide(so, code)
        print(f"  {code} SEN:", {int(k): round(float(v), 1) for k, v in s.loc[FOCUS].dropna().items() if int(k) % 4 == 0 or int(k) >= 2019})
        print(f"  {code} SSF:", {int(k): round(float(v), 1) for k, v in s.loc[agg].dropna().items() if int(k) % 4 == 0 or int(k) >= 2019})


if __name__ == "__main__":
    main()
