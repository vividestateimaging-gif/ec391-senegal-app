"""Section 1, row 1.2: Senegal's long view, 1960-2025.

Builds:
  charts/s1-income-timeline.json        real GDP per person 1960-2025 with the dated events
  charts/s1-timeline-events.json        the dated events as a table, with income in each event year
  charts/s1-phases-table.json           five development phases: GDP, population and per-person growth
  charts/s1-growth-decomposition.json   real GDP, population and GDP per person, 1960 = 100
  charts/s1-income-peers.json           real GDP per person vs West African peers and Sub-Saharan Africa
  analysis/s1/facts/income.json         every number the takeaways quote

Inputs (data/clean/ only): t16_sen_longrun_wdi.csv, t16_timeline_events.csv,
macro_longrun.csv, regions.csv (through common.py), config/peers.json.
Run: .venv/bin/python analysis/s1/income.py
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

from common import (CLEAN, FOCUS, country_names, default_isos, fmt, fmt_signed,
                    manifest_row, millions, month_year, regional_aggregate,
                    regions_source, switcher_isos, wdi_last_updated, wdi_source,
                    wdi_t16_source, write_chart, write_facts)

SCRIPT = "analysis/s1/income.py"

# The five phases of the brief (research/profile-brief.md, section 6). Each
# phase opens with the timeline events listed here. Its first year is read
# from t16_timeline_events.csv, so no year is typed.
PHASES = [
    ("Independence and the groundnut economy", ["E01"]),
    ("Crisis and structural adjustment", ["E02"]),
    ("Devaluation, recovery and debt relief", ["E03"]),
    ("Plan Senegal Emergent", ["E05"]),
    ("Oil, gas and a debt reckoning", ["E07", "E08"]),
]

# Events of t16_timeline_events.csv that the site leaves off. G1.10 is strict
# (Gate 2, D9): the profile names the president and says nothing more about
# elections, so E06 (the March 2024 presidential election) is not shown. The
# president's name is in s1-facts-table, from the World Bank country overview.
# Phase 5 opens on first oil and the audit, and still starts in 2024.
LEFT_OFF = {"E06"}

# Short readable names for the source codes used in t16_timeline_events.csv.
SOURCE_SHORT = {
    "BCEAO-CHRONO": "BCEAO chronology",
    "BCEAO-CFA": "BCEAO history of the CFA franc",
    "BCEAO-BDP24": "BCEAO balance of payments report",
    "BCEAO-RPM2409": "BCEAO monetary policy report",
    "BCEAO-RPM2603": "BCEAO monetary policy report of March 2026",
    "ANSD-BMSCE2605": "ANSD monthly trade bulletin",
    "WB-CPF20": "World Bank Country Partnership Framework",
    "WB-SAL80": "World Bank news release",
    "WB-IEG89": "World Bank OED evaluation",
    "WB-PROJ": "World Bank projects database",
    "WB-CAE06": "World Bank IEG evaluation",
    "WB-HIPC04": "IMF and IDA HIPC completion point document",
    "IMF-PR0478": "IMF press release",
    "WB-PER12": "World Bank public expenditure review",
    "WB-OV": "World Bank country overview",
    "WB-PID25": "World Bank program information document",
    "WB-MPO2404": "World Bank Macro Poverty Outlook",
    "WB-MPO2504": "World Bank Macro Poverty Outlook",
    "WB-MPO2604": "World Bank Macro Poverty Outlook",
    "WB-SEU24": "World Bank Senegal Economic Update",
    "WTO-TPR17": "WTO Trade Policy Review",
    "WTO-MEM": "WTO member page",
    "WDI": "World Bank WDI",
}

# A paragraph and PDF page that the profile data script checked on the page itself, printed at the end of a source's
# name in t16_timeline_events.csv (its PINPOINTS). The Sources cell of that event repeats it after the short name.
# Since Cayden's decision 3 of Dec 1 (DF3, reversing Gate 3's G3.1) E12 cites BCEAO's March 2026 report this way.
PINPOINT = re.compile(r" \((paragraph \d+, PDF page \d+)\)$")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ----------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------

def load_longrun() -> pd.DataFrame:
    lr = pd.read_csv(CLEAN / "t16_sen_longrun_wdi.csv")
    assert (lr["iso3"] == FOCUS).all()
    return lr.set_index("year").sort_index()


def load_events() -> pd.DataFrame:
    ev = pd.read_csv(CLEAN / "t16_timeline_events.csv", dtype={"date": str})
    if not ev["evidence_checked_by_script"].astype(str).eq("True").all():
        raise ValueError("an event in t16_timeline_events.csv failed T1.6's quote check")
    ev = ev[~ev["event_id"].isin(LEFT_OFF)].copy()
    ev["year"] = ev["year"].astype(int)
    ev["sort_key"] = ev["date"].str.pad(10, side="right", fillchar="0")
    return ev.sort_values(["sort_key", "event_id"]).reset_index(drop=True)


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------

def date_text(date: str, precision: str) -> str:
    parts = date.split("-")
    if precision == "year":
        return parts[0]
    if precision == "month":
        return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"
    if precision == "day":
        return f"{int(parts[2])} {MONTHS[int(parts[1]) - 1]} {parts[0]}"
    raise ValueError(f"unknown date precision {precision}")


def strip_year_tag(label: str) -> str:
    """'Independence (1960)' -> 'Independence'."""
    return re.sub(r"\s*\([^)]*\)\s*$", "", label).strip()


def event_description(row: pd.Series) -> str:
    return str(row["description"]).strip()


def event_sources(row: pd.Series) -> list[dict]:
    """Full source entries for one event, URL and date from data/MANIFEST.csv."""
    out = []
    for raw in [s.strip() for s in str(row["raw_files"]).split("|")]:
        m = re.search(r"data/raw/wdi/T1\.6/SEN_(.+)\.json$", raw)
        if m:
            out.append(wdi_t16_source(m.group(1)))
            continue
        mr = manifest_row(raw)
        out.append({"name": mr["source"], "url": mr["url"], "retrieved": mr["retrieved"]})
    return out


def cagr(a: float, b: float, years: int) -> float:
    """Compound yearly growth in percent from a to b over `years` years."""
    return ((b / a) ** (1.0 / years) - 1.0) * 100.0


def join_labels(labels: list[str]) -> str:
    """'A', 'First oil', 'Audit ...' -> 'A, first oil, audit ...' (keeps acronyms such as CFA)."""
    out = []
    for i, lab in enumerate(labels):
        if i > 0 and len(lab) > 1 and lab[0].isupper() and lab[1].islower():
            lab = lab[0].lower() + lab[1:]
        out.append(lab)
    return ", ".join(out)


def dedupe_sources(sources: list[dict]) -> list[dict]:
    seen, out = set(), []
    for s in sources:
        key = (s["name"], s["url"])
        if key not in seen:
            seen.add(key)
            out.append(s)
    return out


# ----------------------------------------------------------------------------
# Facts
# ----------------------------------------------------------------------------

def timeline_facts(lr: pd.DataFrame) -> dict:
    pc = lr["gdp_pc_const2015_usd"].dropna()
    pop = lr["population"].dropna()
    g = lr["gdp_real_growth_pct"]
    y0, y1 = int(pc.index.min()), int(pc.index.max())
    pc0, pc1 = float(pc[y0]), float(pc[y1])
    low_year = int(pc.idxmin())
    low = float(pc.min())

    after_low = pc[pc.index > low_year]
    back_above_first = int(after_low[after_low > pc0].index.min())
    above = pc > pc0
    for_good = None
    for y in sorted(pc.index, reverse=True):
        if bool(above[y]):
            for_good = int(y)
        else:
            break
    dips_after_first = [int(y) for y in after_low.index
                        if back_above_first < y < for_good and pc[y] <= pc0]
    # The slide below the 1960 level: first year after y0 below it, and the
    # highest level reached between then and the low point.
    first_below = int(pc[(pc.index > y0) & (pc < pc0)].index.min())
    years_below = int((pc[pc.index > y0] < pc0).sum())

    gdp = pc * pop  # constant 2015 US$, since NY.GDP.PCAP.KD = real GDP / population
    gdp_mult = float(gdp[y1] / gdp[y0])
    pop_mult = float(pop[y1] / pop[y0])
    n = y1 - y0
    compounded = float(np.prod(1 + g.loc[y0 + 1:y1] / 100.0))

    return {
        "first_year": y0, "last_year": y1,
        "pc_first": pc0, "pc_last": pc1,
        "pc_change_pct": (pc1 / pc0 - 1) * 100,
        "low_year": low_year, "pc_low": low,
        "pc_change_since_low_pct": (pc1 / low - 1) * 100,
        "pc_low_vs_first_pct": (low / pc0 - 1) * 100,
        "first_year_below_first": first_below,
        "years_below_first_level": years_below,
        "back_above_first_year": back_above_first,
        "pc_back_above_year": float(pc[back_above_first]),
        "pc_back_above_vs_first_pct": (float(pc[back_above_first]) / pc0 - 1) * 100,
        "dips_below_after_first_return": dips_after_first,
        "above_for_good_from": for_good,
        "pop_first": float(pop[y0]), "pop_last": float(pop[y1]),
        "pop_multiple": pop_mult,
        "gdp_multiple": gdp_mult,
        "cagr_gdp": cagr(gdp[y0], gdp[y1], n),
        "cagr_pop": cagr(pop[y0], pop[y1], n),
        "cagr_pc": cagr(pc0, pc1, n),
        "growth_2020": float(g.get(2020)) if 2020 in g.index else None,
        "check_gdp_multiple_from_growth_rates": compounded,
        "check_gdp_multiple_gap_pct": (compounded / gdp_mult - 1) * 100,
    }


def phase_facts(lr: pd.DataFrame, ev: pd.DataFrame) -> list[dict]:
    pc = lr["gdp_pc_const2015_usd"]
    pop = lr["population"]
    g = lr["gdp_real_growth_pct"]
    gdp = pc * pop
    last_year = int(pc.dropna().index.max())
    first_year = int(pc.dropna().index.min())
    ev_year = dict(zip(ev["event_id"], ev["year"]))
    ev_label = dict(zip(ev["event_id"], ev["label"].map(strip_year_tag)))

    starts = [min(ev_year[e] for e in ids) for _, ids in PHASES]
    if starts != sorted(starts) or starts[0] != first_year:
        raise ValueError(f"phase start years are out of order or do not begin in {first_year}: {starts}")
    out = []
    for i, (name, ids) in enumerate(PHASES):
        start = starts[i]
        end = starts[i + 1] - 1 if i + 1 < len(PHASES) else last_year
        base = start if i == 0 else start - 1  # chain phases: each starts from the previous phase's last year
        n = end - base
        inside = sorted(e for e, y in ev_year.items() if start <= y <= end and e not in ids)
        out.append({
            "phase": i + 1, "name": name, "start": start, "end": end, "base_year": base, "years": n,
            "opening_events": ids,
            "opening_break": join_labels([ev_label[e] for e in ids]),
            "other_events": inside,
            "pc_base": float(pc[base]), "pc_end": float(pc[end]),
            "pc_change_pct": (float(pc[end]) / float(pc[base]) - 1) * 100,
            "cagr_gdp": cagr(gdp[base], gdp[end], n),
            "cagr_pop": cagr(pop[base], pop[end], n),
            "cagr_pc": cagr(pc[base], pc[end], n),
            "mean_growth_simple": float(g.loc[base + 1:end].mean()),
        })
    return out


# ----------------------------------------------------------------------------
# Charts
# ----------------------------------------------------------------------------

def phase_of_year(year: int, phases: list[dict]) -> str:
    for p in phases:
        if p["start"] <= year <= p["end"]:
            return f"{p['phase']}. {p['name']}"
    raise ValueError(f"year {year} is outside every phase")


def chart_timeline(lr: pd.DataFrame, ev: pd.DataFrame, tf: dict, phases: list[dict]) -> None:
    pc = lr["gdp_pc_const2015_usd"].dropna()
    years = [int(y) for y in pc.index]
    events = []
    ev_sources = []
    per_year: dict[int, int] = {}
    for _, row in ev.iterrows():
        y = int(row["year"])
        srcs = event_sources(row)
        ev_sources += srcs
        events.append({
            "id": row["event_id"],
            "x": y,
            "date": date_text(row["date"], row["date_precision"]),
            "label": strip_year_tag(row["label"]),
            "description": event_description(row),
            "priority": row["priority"],
            "y": round(float(pc[y]), 1),
            "same_year_index": per_year.get(y, 0),
            "phase": phase_of_year(y, phases),
            "sources": [s["name"] for s in srcs],
        })
        per_year[y] = per_year.get(y, 0) + 1
    n_core = sum(e["priority"] == "core" for e in events)
    n_opt = len(events) - n_core
    dips = tf["dips_below_after_first_return"]
    dips_text = " and ".join(str(d) for d in dips)
    wdi_date = month_year(wdi_last_updated())
    takeaway = (
        f"Real income per person in {tf['last_year']} was only {fmt(tf['pc_change_pct'], 0)}% above its "
        f"{tf['first_year']} level. It slid to a low in {tf['low_year']}, the year of the CFA franc devaluation, "
        f"first got back above the {tf['first_year']} level in {tf['back_above_first_year']} and has stayed above it "
        f"only since {tf['above_for_good_from']}."
    )
    note = (
        f"Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD), Senegal, {tf['first_year']} to "
        f"{tf['last_year']}. The {tf['first_year']} level was {fmt(tf['pc_first'], 0)} dollars and the "
        f"{tf['last_year']} level {fmt(tf['pc_last'], 0)}. The low point was {fmt(tf['pc_low'], 0)} dollars in "
        f"{tf['low_year']}, {fmt(abs(tf['pc_low_vs_first_pct']), 0)}% below {tf['first_year']}. Income first passed "
        f"the {tf['first_year']} level again in {tf['back_above_first_year']}, fell back below it in {dips_text}, and "
        f"has stayed above it since {tf['above_for_good_from']}. Event markers: {len(events)} dated events "
        f"({n_core} core, {n_opt} optional) from the timeline of our country profile research brief, each backed "
        f"by a quote that our profile data script checked against the saved source file. The table "
        f"s1-timeline-events lists them with their sources. "
        f"The {tf['last_year']} value comes from the WDI release of {wdi_date} and may be revised."
    )
    sources = [wdi_t16_source("NY.GDP.PCAP.KD")] + ev_sources
    write_chart({
        "id": "s1-income-timeline",
        "title": f"Senegal's real income per person, {tf['first_year']}-{tf['last_year']}, with key events",
        "subtitle": f"Real GDP per person in constant 2015 US dollars, with {len(events)} dated events",
        "type": "line",
        "x_label": "Year",
        "y_label": "Real GDP per person, constant 2015 US$",
        "units": "constant 2015 US dollars per person",
        "data": {"series": [{"name": "Senegal", "iso3": FOCUS, "x": years,
                             "y": [round(float(v), 1) for v in pc.values]}]},
        "events": events,
        "reference_lines": [{"axis": "y", "value": round(tf["pc_first"], 1),
                             "label": f"{tf['first_year']} level"}],
        "sources": dedupe_sources(sources),
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.2"],
        "script": SCRIPT,
    })


def chart_events_table(lr: pd.DataFrame, ev: pd.DataFrame, tf: dict, phases: list[dict]) -> None:
    pc = lr["gdp_pc_const2015_usd"]
    rows, sources = [], []
    pinned = 0
    for _, row in ev.iterrows():
        y = int(row["year"])
        codes = [c.strip() for c in str(row["source_codes"]).split("|")]
        names = [n.strip() for n in str(row["source_names"]).split("|")]
        missing = [c for c in codes if c not in SOURCE_SHORT]
        if missing:
            raise KeyError(f"add a short name for source codes {missing}")
        if len(names) != len(codes):
            raise ValueError(f"event {row['event_id']}: {len(codes)} source codes but {len(names)} source names")
        short = []
        for c, n in zip(codes, names):
            pin = PINPOINT.search(n)
            label = SOURCE_SHORT[c] + (f" ({pin.group(1)})" if pin else "")
            if label not in short:
                short.append(label)
            pinned += bool(pin)
        sources += event_sources(row)
        rows.append([
            date_text(row["date"], row["date_precision"]),
            strip_year_tag(row["label"]),
            event_description(row),
            phase_of_year(y, phases),
            round(float(pc[y]), 0),
            round((float(pc[y]) / tf["pc_first"] - 1) * 100, 1),
            ", ".join(short),
        ])
    # The takeaway's claims are checked here, not assumed.
    devaluation_year = int(ev.loc[ev["event_id"] == "E03", "year"].iloc[0])
    first_oil_year = int(ev.loc[ev["event_id"] == "E07", "year"].iloc[0])
    if tf["low_year"] != devaluation_year:
        raise ValueError("the income low point is no longer the devaluation year, rewrite the takeaway")
    if first_oil_year <= tf["above_for_good_from"]:
        raise ValueError("first oil no longer comes after income is back above 1960, rewrite the takeaway")
    gap_years = first_oil_year - tf["above_for_good_from"]
    takeaway = (
        f"Income per person bottomed out in {tf['low_year']}, the year of the CFA franc devaluation, at "
        f"{fmt(tf['pc_low'], 0)} dollars, {fmt(abs(tf['pc_low_vs_first_pct']), 0)}% below {tf['first_year']}. "
        f"It climbed back above the {tf['first_year']} level for good in {tf['above_for_good_from']}, "
        f"{gap_years} years before first oil, so the recovery did not come from oil."
    )
    pin_sentence = (" A paragraph and PDF page after a source's name show where its quote sits, and the script "
                    "checked the quote on that page." if pinned else "")
    note = (
        f"{len(rows)} dated events from the timeline of our country profile research brief. Each one is backed "
        f"by quotes that our profile data script checked against the saved source file.{pin_sentence} Real GDP "
        f"per person is WDI NY.GDP.PCAP.KD in constant 2015 US dollars for the event's year. "
        f"'vs {tf['first_year']}' = income that year divided by the {tf['first_year']} level, minus one. Phases "
        f"follow section 6 of the research brief. Full source titles, links and download dates are listed under "
        f"the chart."
    )
    columns = ["Date", "Event", "What happened", "Phase",
               "Real GDP per person that year (constant 2015 US$)",
               f"Real GDP per person vs {tf['first_year']}, %", "Sources"]
    write_chart({
        "id": "s1-timeline-events",
        "title": f"{len(rows)} dates that shaped Senegal's economy, {ev['year'].min()}-{ev['year'].max()}",
        "type": "table",
        "units": "constant 2015 US dollars per person and percent",
        "data": {"columns": columns, "rows": rows},
        "sources": dedupe_sources([wdi_t16_source("NY.GDP.PCAP.KD")] + sources),
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.2"],
        "script": SCRIPT,
    })


def chart_phases(phases: list[dict], tf: dict) -> None:
    rows = []
    for p in phases:
        span = f"{p['start']} to {p['end']}"
        rows.append([
            f"{p['phase']}. {p['name']}",
            span,
            p["opening_break"],
            round(p["cagr_gdp"], 1),
            round(p["cagr_pop"], 1),
            round(p["cagr_pc"], 1),
            round(p["pc_end"], 0),
            round(p["pc_change_pct"], 1),
        ])
    best = max(phases, key=lambda p: p["cagr_pc"])
    falling = [p for p in phases if p["cagr_pc"] < 0]
    pop_faster = [p for p in phases if p["cagr_pop"] > p["cagr_gdp"]]
    # The takeaway below states these facts, so check them instead of assuming them.
    story_holds = (
        [p["phase"] for p in falling] == [1, 2]
        and [p["phase"] for p in pop_faster] == [1, 2]
        and all(p["cagr_pc"] > 0 for p in phases[2:])
        and best["phase"] == len(phases)
    )
    if not story_holds:
        raise ValueError("the phase story changed with the data, rewrite the s1-phases-table takeaway")
    takeaway = (
        f"From {phases[0]['start']} to {phases[1]['end']} population grew faster than the economy, so income per "
        f"person fell. It has risen in every phase since the {phases[2]['start']} devaluation, fastest in the oil "
        f"years ({fmt(best['cagr_pc'], 1)}% a year, {best['start']} to {best['end']}) after "
        f"{fmt(phases[3]['cagr_pc'], 1)}% a year under the Plan Senegal Emergent."
    )
    note = (
        "Growth rates are compound yearly rates between the last year of the previous phase and the last year of "
        f"the phase (phase 1 starts from {phases[0]['start']}), so the three growth columns fit together: "
        "(1 + GDP growth) = (1 + population growth) x (1 + per-person growth). Real GDP is WDI real GDP per person "
        "(NY.GDP.PCAP.KD, constant 2015 US$) times population (SP.POP.TOTL). Phase years and names follow "
        "section 6 of our country profile research brief, and each phase opens on the dated events in "
        "s1-timeline-events. "
        f"Phase 5 covers only {phases[-1]['years']} years of data."
    )
    columns = ["Phase", "Years", "The break that opens it",
               "Real GDP growth, % a year", "Population growth, % a year",
               "Real GDP per person growth, % a year",
               "Real GDP per person at the end (constant 2015 US$)",
               "Change in real GDP per person over the phase, %"]
    write_chart({
        "id": "s1-phases-table",
        "title": f"Five development phases, {phases[0]['start']}-{phases[-1]['end']}",
        "type": "table",
        "units": "percent a year, constant 2015 US dollars and percent",
        "data": {"columns": columns, "rows": rows},
        "sources": [wdi_t16_source("NY.GDP.PCAP.KD"), wdi_t16_source("SP.POP.TOTL")],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.2"],
        "script": SCRIPT,
    })


def chart_decomposition(lr: pd.DataFrame, tf: dict) -> None:
    pc = lr["gdp_pc_const2015_usd"].dropna()
    pop = lr["population"].dropna()
    years = [int(y) for y in pc.index]
    y0 = tf["first_year"]
    gdp = pc * pop
    idx = lambda s: [round(float(v / s[y0] * 100), 1) for v in s.values]  # noqa: E731
    takeaway = (
        f"Between {y0} and {tf['last_year']} the economy grew {fmt(tf['gdp_multiple'], 1)} times in real terms, "
        f"but the population grew {fmt(tf['pop_multiple'], 1)} times, from {millions(tf['pop_first'])} million to "
        f"{millions(tf['pop_last'])} million. That is why income per person rose only "
        f"{fmt(tf['pc_change_pct'], 0)}%."
    )
    note = (
        f"Index, {y0} = 100. Real GDP = WDI real GDP per person (NY.GDP.PCAP.KD, constant 2015 US$) times "
        f"population (SP.POP.TOTL). Average yearly growth {y0} to {tf['last_year']}: real GDP "
        f"{fmt(tf['cagr_gdp'], 1)}%, population {fmt(tf['cagr_pop'], 1)}%, real GDP per person "
        f"{fmt(tf['cagr_pc'], 1)}% (compound rates). Check: compounding WDI's yearly real GDP growth rates "
        f"(NY.GDP.MKTP.KD.ZG) gives the same multiple, {fmt(tf['check_gdp_multiple_from_growth_rates'], 2)} "
        f"against {fmt(tf['gdp_multiple'], 2)}."
    )
    write_chart({
        "id": "s1-growth-decomposition",
        "title": f"Why income per person barely grew: GDP vs population, {y0}-{tf['last_year']}",
        "type": "line",
        "x_label": "Year",
        "y_label": f"Index, {y0} = 100",
        "units": f"index, {y0} = 100",
        "data": {"series": [
            {"name": "Real GDP", "iso3": FOCUS, "x": years, "y": idx(gdp)},
            {"name": "Population", "iso3": FOCUS, "x": years, "y": idx(pop)},
            {"name": "Real GDP per person", "iso3": FOCUS, "x": years, "y": idx(pc)},
        ]},
        "sources": [wdi_t16_source("NY.GDP.PCAP.KD"), wdi_t16_source("SP.POP.TOTL"),
                    wdi_t16_source("NY.GDP.MKTP.KD.ZG")],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.2"],
        "script": SCRIPT,
    })


def peer_facts_and_chart(lr: pd.DataFrame) -> dict:
    ml = pd.read_csv(CLEAN / "macro_longrun.csv")
    agg = regional_aggregate()["code"]
    code = "NY.GDP.PCAP.KD"
    d = ml[ml["indicator_code"] == code].dropna(subset=["value"])
    # Senegal must agree with T1.6's file (same WDI series, two downloads).
    sen = d[d["iso3"] == FOCUS].set_index("year")["value"]
    gap = (sen - lr["gdp_pc_const2015_usd"].reindex(sen.index)).abs().max()
    if gap > 1e-6:
        raise ValueError(f"macro_longrun.csv and t16_sen_longrun_wdi.csv disagree for Senegal (max gap {gap})")
    names = country_names()
    names[agg] = regional_aggregate()["name"]
    order = [c for c in switcher_isos() if c in set(d["iso3"])] + [agg]
    series, stats = [], {}
    for iso in order:
        s = d[d["iso3"] == iso].set_index("year")["value"].sort_index()
        series.append({"name": names[iso], "iso3": iso,
                       "x": [int(y) for y in s.index], "y": [round(float(v), 1) for v in s.values]})
        y_first, y_last = int(s.index.min()), int(s.index.max())
        stats[iso] = {"name": names[iso], "first_year": y_first, "last_year": y_last,
                      "first": float(s.iloc[0]), "last": float(s.iloc[-1]),
                      "change_pct": (float(s.iloc[-1]) / float(s.iloc[0]) - 1) * 100,
                      "cagr": cagr(float(s.iloc[0]), float(s.iloc[-1]), y_last - y_first)}
    y0, y1 = stats[FOCUS]["first_year"], stats[FOCUS]["last_year"]
    ssf = d[d["iso3"] == agg].set_index("year")["value"]
    sen_s = d[d["iso3"] == FOCUS].set_index("year")["value"]
    ratio = (sen_s / ssf).dropna()
    # West African economies (peers.json) with data in the first year
    full = {iso: st for iso, st in stats.items() if iso != agg and st["first_year"] == y0}
    beat_sen = sorted(iso for iso, st in full.items() if iso != FOCUS and st["change_pct"] > stats[FOCUS]["change_pct"])
    facts = {
        "stats": stats,
        "sen_to_ssf_first": float(ratio[y0]) * 100, "sen_to_ssf_last": float(ratio[y1]) * 100,
        "sen_to_ssf_max_year": int(ratio.idxmax()), "sen_to_ssf_max": float(ratio.max()) * 100,
        "sen_to_ssf_min_year": int(ratio.idxmin()), "sen_to_ssf_min": float(ratio.min()) * 100,
        "west_africa_with_first_year": sorted(full),
        "west_africa_grew_more_than_sen": beat_sen,
        "check_max_gap_vs_t16": float(gap),
    }
    defaults = ["CIV", "GHA", "MLI"]
    peer_bits = []
    for iso in defaults:
        st = stats[iso]
        since = "" if st["first_year"] == y0 else f" (since {st['first_year']})"
        peer_bits.append(f"{st['name']} {fmt_signed(st['change_pct'], 0)}%{since}")
    # A first draft said Senegal "started richer than the region and lost that lead". The data say
    # otherwise (it was just below the regional level at both ends), so the text is chosen by the data.
    tracks_region = abs(facts["sen_to_ssf_first"] - 100) < 5 and abs(facts["sen_to_ssf_last"] - 100) < 5
    facts["tracks_region"] = tracks_region
    if tracks_region:
        takeaway = (
            f"Senegal's stagnation is the region's story too: its real income per person was "
            f"{fmt(facts['sen_to_ssf_first'], 0)}% of the Sub-Saharan level in {y0} and "
            f"{fmt(facts['sen_to_ssf_last'], 0)}% in {y1}, as the region gained only "
            f"{fmt(stats[agg]['change_pct'], 0)}% against Senegal's {fmt(stats[FOCUS]['change_pct'], 0)}%. "
            f"Peers did better: " + ", ".join(peer_bits) + "."
        )
    else:
        takeaway = (
            f"Senegal's real income per person was {fmt(facts['sen_to_ssf_first'], 0)}% of the Sub-Saharan level "
            f"in {y0} and {fmt(facts['sen_to_ssf_last'], 0)}% in {y1}. Change since {y0}: Senegal "
            f"{fmt_signed(stats[FOCUS]['change_pct'], 0)}%, Sub-Saharan Africa "
            f"{fmt_signed(stats[agg]['change_pct'], 0)}%, " + ", ".join(peer_bits) + "."
        )
    if tracks_region and not all(stats[i]["change_pct"] > stats[FOCUS]["change_pct"] for i in defaults):
        raise ValueError("'Peers did better' no longer holds for every default peer, rewrite the takeaway")
    late = [f"{st['name']} from {st['first_year']}" for iso, st in stats.items() if st["first_year"] != y0]
    default_names = ", ".join(names[i] for i in default_isos())
    note = (
        f"Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD). Sub-Saharan Africa is the World "
        f"Bank aggregate ({agg}). Default view: {default_names} and the aggregate. The switcher "
        f"adds the other WAEMU and ECOWAS members. Series start later where WDI has no earlier data: "
        + ", ".join(late) + f". Of the {len(full) - 1} other West African economies with data back to {y0}, "
        f"{len(beat_sen)} gained more than Senegal by {y1}. Senegal's values match exactly a second, separate "
        f"WDI download made for our country profile research."
    )
    write_chart({
        "id": "s1-income-peers",
        "title": f"Real income per person: Senegal vs West African peers, {y0}-{y1}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Real GDP per person, constant 2015 US$",
        "units": "constant 2015 US dollars per person",
        "peer_switcher": True,
        "data": {"series": series},
        "sources": [wdi_source(code), regions_source()],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.2"],
        "script": SCRIPT,
    })
    return facts


def main() -> None:
    lr = load_longrun()
    ev = load_events()
    tf = timeline_facts(lr)
    phases = phase_facts(lr, ev)

    # Numbers that T1.6 typed into event descriptions, re-checked against the data.
    checks = {}
    e11 = ev.loc[ev["event_id"] == "E11", "description"].iloc[0]
    m = re.search(r"falls to ([0-9.]+)% in 2020", e11)
    checks["E11_growth_2020_text"] = float(m.group(1)) if m else None
    checks["E11_growth_2020_data"] = round(tf["growth_2020"], 1)
    checks["E11_matches"] = checks["E11_growth_2020_text"] == checks["E11_growth_2020_data"]
    e04 = ev.loc[ev["event_id"] == "E04", "description"].iloc[0]
    m = re.search(r"from ([0-9.]+)% of GNI in (\d{4}) to ([0-9.]+)% in (\d{4})", e04)
    debt = lr["external_debt_stocks_pct_gni"]
    if m:
        checks["E04_text"] = [float(m.group(1)), int(m.group(2)), float(m.group(3)), int(m.group(4))]
        checks["E04_data"] = [round(float(debt[int(m.group(2))]), 0), round(float(debt[int(m.group(4))]), 0)]
        checks["E04_matches"] = (checks["E04_text"][0] == checks["E04_data"][0]
                                 and checks["E04_text"][2] == checks["E04_data"][1])
    bad = [k for k, v in checks.items() if k.endswith("_matches") and v is not True]
    if bad:
        raise ValueError(f"event text disagrees with the data: {bad} {checks}")

    chart_timeline(lr, ev, tf, phases)
    chart_events_table(lr, ev, tf, phases)
    chart_phases(phases, tf)
    chart_decomposition(lr, tf)
    peers_f = peer_facts_and_chart(lr)

    write_facts("income", {"timeline": tf, "phases": phases, "peers": peers_f, "event_text_checks": checks,
                           "events": [{"id": r["event_id"], "year": int(r["year"]), "priority": r["priority"],
                                       "label": strip_year_tag(r["label"])} for _, r in ev.iterrows()],
                           "events_left_off": sorted(LEFT_OFF)})
    print("income.py: wrote 5 charts and facts/income.json")
    print(f"  per person {tf['first_year']} {tf['pc_first']:.1f} -> {tf['last_year']} {tf['pc_last']:.1f} "
          f"({tf['pc_change_pct']:.2f}%), low {tf['low_year']} {tf['pc_low']:.1f}, back above "
          f"{tf['back_above_first_year']}, for good from {tf['above_for_good_from']}, dips {tf['dips_below_after_first_return']}")
    print(f"  GDP x{tf['gdp_multiple']:.2f}, population x{tf['pop_multiple']:.2f}, compounded growth x"
          f"{tf['check_gdp_multiple_from_growth_rates']:.2f} (gap {tf['check_gdp_multiple_gap_pct']:.3f}%)")
    for p in phases:
        print(f"  phase {p['phase']} {p['start']}-{p['end']} base {p['base_year']}: GDP {p['cagr_gdp']:.2f} "
              f"pop {p['cagr_pop']:.2f} pc {p['cagr_pc']:.2f} simple mean {p['mean_growth_simple']:.2f} "
              f"pc_end {p['pc_end']:.0f} change {p['pc_change_pct']:.1f}% other {p['other_events']}")
    print(f"  SEN/SSF {peers_f['sen_to_ssf_first']:.1f}% -> {peers_f['sen_to_ssf_last']:.1f}%, max "
          f"{peers_f['sen_to_ssf_max']:.1f} ({peers_f['sen_to_ssf_max_year']}), min {peers_f['sen_to_ssf_min']:.1f} "
          f"({peers_f['sen_to_ssf_min_year']})")
    for iso, st in peers_f["stats"].items():
        print(f"    {iso} {st['first_year']}-{st['last_year']} {st['first']:.0f} -> {st['last']:.0f} "
              f"({st['change_pct']:.1f}%)")
    print(f"  grew more than SEN: {peers_f['west_africa_grew_more_than_sen']}")
    print(f"  checks: {checks}")


if __name__ == "__main__":
    main()
