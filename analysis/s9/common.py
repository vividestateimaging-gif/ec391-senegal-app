"""Shared helpers for section 9 (case study: oil and gas under the CFA peg).

Every number on the page comes from data/clean/ through the scripts in this folder. Source URLs and
retrieved dates are read from data/MANIFEST.csv or from the source columns of the clean files, never
typed. Ranks always say "of N" and use 1 = best, with the direction stated in each chart's note.
"""
from __future__ import annotations

import json
import math
import pathlib
import re

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s9"
FACTS_DIR = OUT / "facts"

SECTION = "9"
FOCUS = "SEN"
SSA_CODE = "SSF"
START_YEAR = 2010          # first year shown on the annual charts
LAST_YEAR = 2025           # last year with IMF and WDI actuals for Senegal
OIL_YEAR = 2024            # year of first oil (verified from policy_case_facts.csv, see first_oil())
PRE_OIL_YEAR = 2023        # last full year before oil
FIRST_FULL_OIL_YEAR = 2025

# Facts the case study does not state because no approved source gives them. A search of every saved raw file
# (F-20261118-4) found the owners' shares only for January 2019 (IMF Country Report 19/28, Table 1) and no first LNG
# cargo date. Barrels per day and export values per barrel are in BCEAO and IMF files, so they are not listed here.
NOT_STATED = ["the owners' shares at first oil", "the first LNG cargo date"]

# ----------------------------------------------------------------------------
# Loaders
# ----------------------------------------------------------------------------


def load(file: str, **kw) -> pd.DataFrame:
    return pd.read_csv(CLEAN / file, keep_default_na=False, na_values=[""], **kw)


def regions() -> pd.DataFrame:
    """World Bank economies. Namibia's ISO2 is 'NA', so keep_default_na=False."""
    return pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)


def aggregate_isos() -> set[str]:
    r = regions()
    return set(r.loc[r["is_aggregate"].astype(int) == 1, "iso3"])


# IMF DataMapper codes that differ from the World Bank's for the same economy. Every Series ranked here is re-keyed with
# this map first, so Kosovo and West Bank and Gaza count as the World Bank economies they are (fix round 1, number-verifier
# finding M3: without the map both dropped out of N, and Taiwan, which has no World Bank region, was counted).
IMF_TO_WB = {"UVK": "XKX", "WBG": "PSE"}


def _has_region(r: pd.DataFrame) -> pd.Series:
    return r["region"].astype(str).str.strip() != ""


def economy_isos() -> set[str]:
    """World Bank economies: regions.csv rows that are not aggregates and have a World Bank region. Rows without a region
    (Taiwan, Reunion and other territories that appear only in some index files) are not World Bank economies and are
    left out of every world rank, as the rank notes say."""
    r = regions()
    keep = (r["is_aggregate"].astype(int) == 0) & _has_region(r)
    return set(r.loc[keep, "iso3"])


def non_wb_isos() -> set[str]:
    """regions.csv rows that are not aggregates but have no World Bank region (not World Bank economies)."""
    r = regions()
    keep = (r["is_aggregate"].astype(int) == 0) & ~_has_region(r)
    return set(r.loc[keep, "iso3"])


def to_wb_codes(values: pd.Series) -> pd.Series:
    """Re-key a Series indexed by IMF codes to World Bank codes (IMF_TO_WB). Stops if two codes would collide."""
    v = values.rename(index=IMF_TO_WB)
    if v.index.has_duplicates:
        dup = sorted(set(v.index[v.index.duplicated()]))
        raise ValueError(f"duplicate codes after mapping IMF codes to World Bank codes: {dup}")
    return v


def imf_non_wb_names() -> list[str]:
    """Names of the regions.csv rows without a World Bank region that carry a value in the IMF file. They are left out of
    the world ranks, and the rank notes name them."""
    codes = set(imf().dropna(subset=["value"])["iso3"].replace(IMF_TO_WB)) & non_wb_isos()
    return [nm(x) for x in sorted(codes)]


def ssa_isos() -> set[str]:
    r = regions()
    keep = (r["region_code"] == SSA_CODE) & (r["is_aggregate"].astype(int) == 0)
    return set(r.loc[keep, "iso3"])


def peers_config() -> dict:
    with open(CONFIG / "peers.json", encoding="utf-8") as fh:
        return json.load(fh)


def peer_isos() -> list[str]:
    p = peers_config()
    return list(p["default_peers"])


def waemu_isos() -> list[str]:
    return list(peers_config()["bloc_facts"]["WAEMU"]["members"])


_DISPLAY = {"HKG": "Hong Kong (China)", "MAC": "Macao (China)", "EGY": "Egypt", "KOR": "South Korea",
            "IRN": "Iran", "COG": "Republic of Congo", "COD": "DR Congo", "VEN": "Venezuela", "TUR": "Türkiye",
            "GMB": "The Gambia", "USA": "United States", "GBR": "United Kingdom", "NLD": "Netherlands"}


def names() -> dict[str, str]:
    r = regions()
    out = dict(zip(r["iso3"], r["country"]))
    out.update(_DISPLAY)
    for iso, d in peers_config().get("countries", {}).items():
        out[iso] = d.get("name", out.get(iso, iso))
    out[SSA_CODE] = peers_config()["regional_aggregate"]["name"]
    out["WAEMU"] = "WAEMU (8 countries)"
    return out


def nm(iso: str) -> str:
    return names().get(iso, iso)


def imf() -> pd.DataFrame:
    d = load("t18_imf_datamapper_checks.csv")
    d["year"] = d["year"].astype(int)
    return d


def imf_series(indicator: str) -> pd.DataFrame:
    """Rows iso3 (IMF codes, aggregates included), columns year, for one DataMapper indicator."""
    d = imf()
    d = d[d["indicator"] == indicator].dropna(subset=["value"])
    return d.pivot(index="iso3", columns="year", values="value")


def imf_source_label(indicator: str) -> str:
    d = imf()
    return str(d.loc[d["indicator"] == indicator, "imf_source"].iloc[0])


def imf_name(indicator: str) -> str:
    d = imf()
    return str(d.loc[d["indicator"] == indicator, "indicator_name"].iloc[0])


def wdi_case(indicator: str) -> pd.DataFrame:
    """Rows iso3, columns year, from the T1.8 WDI case-study table (SEN, peers, EMU, FRA, SSF, WLD)."""
    d = load("t18_wdi_casestudy_checks.csv")
    d = d[d["indicator"] == indicator].dropna(subset=["value"])
    d["year"] = d["year"].astype(int)
    return d.pivot(index="iso3", columns="year", values="value")


def wdi_macro(file: str, code: str) -> pd.DataFrame:
    d = load(file)
    d = d.loc[d["indicator_code"] == code, ["iso3", "year", "value"]].dropna(subset=["value"])
    d["year"] = d["year"].astype(int)
    return d.pivot(index="iso3", columns="year", values="value")


def case_facts() -> pd.DataFrame:
    return load("policy_case_facts.csv")


def case_fact(fact_id: str) -> dict:
    f = case_facts()
    hit = f[f["fact_id"] == fact_id]
    if hit.empty:
        raise KeyError(f"no case fact {fact_id!r}")
    return hit.iloc[0].to_dict()


def first_oil() -> dict:
    """Sangomar first oil, verified by T1.5 against the BCEAO 2024 balance of payments report."""
    return case_fact("oil_first_oil_sangomar")


def first_gas() -> dict:
    """GTA first well opened, same BCEAO report."""
    return case_fact("gas_gta_first_well")


def bceao() -> pd.DataFrame:
    return load("policy_national_bceao.csv")


def mpo(edition: str = "2026-04") -> pd.DataFrame:
    d = load("t16_sen_mpo_vintages.csv")
    d = d[(d["mpo_edition"] == edition) & (d["iso3"] == FOCUS)].copy()
    d["year"] = d["year"].astype(int)
    return d


def mpo_values(variable: str, edition: str = "2026-04") -> tuple[dict[int, float], dict[int, str]]:
    d = mpo(edition)
    d = d[d["variable"] == variable]
    return ({int(y): float(v) for y, v in zip(d["year"], d["value"])},
            {int(y): str(f) for y, f in zip(d["year"], d["year_flag"])})


def flag_spans(flags: dict) -> str:
    """Year flags as short spans for a note: {2023: 'actual', 2024: 'actual', 2025: 'estimate', 2026: 'forecast',
    2027: 'forecast'} gives '2023 to 2024 actual, 2025 estimate, 2026 to 2027 forecast'. Consecutive years with the
    same flag share one span. Nothing is dropped, so a reader still learns the status of every year."""
    fl = {int(y): str(v) for y, v in flags.items()}
    years = sorted(fl)
    parts = []
    i = 0
    while i < len(years):
        j = i
        while j + 1 < len(years) and years[j + 1] == years[j] + 1 and fl[years[j + 1]] == fl[years[i]]:
            j += 1
        span = str(years[i]) if i == j else f"{years[i]} to {years[j]}"
        parts.append(f"{span} {fl[years[i]]}")
        i = j + 1
    return ", ".join(parts)


def ansd() -> pd.DataFrame:
    return load("ansd_bmsce_monthly.csv")


# ----------------------------------------------------------------------------
# Verified timeline facts (data/clean/s9_case_timeline.csv, quotes checked by timeline_facts.py)
# ----------------------------------------------------------------------------


def timeline_rows() -> pd.DataFrame:
    """The timeline clean file as strings, indexed by event_id. Every row's quote was found in its raw file."""
    return load("s9_case_timeline.csv", dtype=str).set_index("event_id")


def timeline_field(event_id: str, field: str) -> str:
    """One field of one verified timeline row. A missing row or an empty field stops the build, so nothing is typed
    as a fallback."""
    tl = timeline_rows()
    if event_id not in tl.index:
        raise KeyError(f"s9_case_timeline.csv has no event {event_id!r}")
    v = tl.loc[event_id, field]
    if v is None or (isinstance(v, float) and math.isnan(v)) or not str(v).strip():
        raise ValueError(f"s9_case_timeline.csv event {event_id!r} has an empty {field!r}")
    return str(v).strip()


def timeline_month(event_id: str) -> str:
    """The event's date column as 'February 2025'. The column must hold at least a year and a month."""
    d = timeline_field(event_id, "date")
    if not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", d):
        raise ValueError(f"event {event_id!r} date {d!r} has no month")
    return month_label(d[:7])


def timeline_revision(event_id: str) -> tuple[str, str]:
    """'from X percent to Y percent' in the event's checked quote, as the strings X and Y. Y must equal the row's
    value column. Used for debt_revision_2023 (IMF press release 25/282: an outside audit firm's reconciliation led
    the authorities to revise end-2023 central government debt), so neither figure is typed in any script."""
    q = timeline_field(event_id, "quote")
    m = re.search(r"from (\d+(?:\.\d+)?) percent to (\d+(?:\.\d+)?) percent", q)
    if not m:
        raise ValueError(f"event {event_id!r} quote has no 'from X percent to Y percent': {q!r}")
    before, after = m.group(1), m.group(2)
    if float(after) != float(timeline_field(event_id, "value")):
        raise ValueError(f"event {event_id!r}: the quote's revised figure {after} differs from the value column")
    return before, after


# ----------------------------------------------------------------------------
# Sources, read from data/MANIFEST.csv
# ----------------------------------------------------------------------------


def manifest() -> pd.DataFrame:
    return pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)


def _row(path: str) -> pd.Series:
    """The manifest row for a file: exact path first, else the first row under a prefix."""
    m = manifest()
    hit = m[m["file"] == path]
    if hit.empty:
        hit = m[m["file"].str.startswith(path)]
    if hit.empty:
        raise KeyError(f"no manifest row for {path!r}")
    return hit.iloc[0]


def source(path: str, name: str) -> dict:
    r = _row(path)
    if not r["url"].startswith("http"):
        raise ValueError(f"manifest row for {path} has no URL")
    return {"name": name, "url": r["url"], "retrieved": r["retrieved"]}


def src_imf(indicator: str, what: str) -> dict:
    return source(f"data/raw/imf/datamapper/imf_datamapper_{indicator}.json",
                  f"IMF DataMapper, {imf_source_label(indicator)}, {indicator}: {what}")


def src_baci() -> dict:
    return source("data/raw/baci/BACI_HS02_V202601.zip",
                  "CEPII BACI HS02 V202601 (2002-2024), Senegal as exporter, values FOB in current US dollars")


def src_comtrade(year: int, what: str) -> dict:
    return source(f"data/raw/comtrade/T1.2_comtrade_preview_SEN_{year}_AG2.json",
                  f"UN Comtrade public preview, Senegal's own report for {year}: {what}")


def src_comtrade_fuels(year: int) -> dict:
    return source(f"data/raw/comtrade/T1.2_comtrade_preview_SEN_{year}_HS2709-2711_X.json",
                  f"UN Comtrade public preview, Senegal's own report for {year}: exports of HS 2709, 2710 and 2711")


def src_wdi_t18(code: str, what: str) -> dict:
    return source(f"data/raw/worldbank/wdi_{code}_2000-2025.json", f"World Bank WDI, {code} ({what})")


def src_wdi_xr() -> dict:
    return source("data/raw/wdi/PA.NUS.FCRF/", "World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US dollar, period average)")


def src_regions() -> dict:
    return source("data/raw/wdi/country_metadata.json",
                  "World Bank API country metadata (regions used for the Sub-Saharan Africa ranks)")


def src_ansd() -> dict:
    return source("data/raw/ansd/pages/ansd_node_13514_2026-11-09.html",
                  "ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page)")


def src_ansd_latest() -> dict:
    return source("data/raw/ansd/bmsce_2026_09.pdf",
                  "ANSD, BMSCE September 2026 (the latest bulletin, which also prints the year-earlier months)")


def src_mpo() -> dict:
    return source("data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf",
                  "World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028)")


def src_mpo_senegal() -> dict:
    return source("data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf",
                  "World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note)")


def src_from_rows(df: pd.DataFrame, name: str) -> dict:
    """Source entry from the source_url and retrieved columns of a clean file (one URL expected)."""
    urls = sorted(set(df["source_url"].dropna()))
    rets = sorted(set(df["retrieved"].dropna()))
    if len(urls) != 1:
        raise ValueError(f"expected one source URL, got {urls}")
    return {"name": name, "url": urls[0], "retrieved": rets[-1]}


def src_press(file: str, name: str) -> dict:
    return source(f"data/raw/imf/press/{file}", name)


def src_country_report(file: str, name: str) -> dict:
    return source(f"data/raw/imf/country-reports/{file}", name)


# ----------------------------------------------------------------------------
# Ranks: 1 = best, ties share the better rank, N = World Bank economies with a value
# ----------------------------------------------------------------------------


def rank_of(values: pd.Series, iso3: str, higher_is_better: bool) -> dict:
    """Global and Sub-Saharan Africa ranks for a Series indexed by iso3 (IMF or World Bank codes). IMF codes are mapped to
    World Bank codes first (IMF_TO_WB). Aggregates and territories without a World Bank region are never ranked."""
    v = to_wb_codes(values.dropna().astype(float))
    v = v[v.index.isin(economy_isos())]
    g = v.rank(ascending=not higher_is_better, method="min").astype(int)
    ssa = v[v.index.isin(ssa_isos())]
    r = ssa.rank(ascending=not higher_is_better, method="min").astype(int)
    out = {"global": None, "global_n": int(len(v)), "regional": None, "regional_n": int(len(ssa)), "value": None}
    if iso3 in v.index:
        out["global"] = int(g[iso3])
        out["value"] = float(v[iso3])
    if iso3 in ssa.index:
        out["regional"] = int(r[iso3])
    return out


def of(rank: int | None, n: int) -> str:
    return "not ranked" if rank is None else f"{rank} of {n}"


def rank_text(r: dict) -> str:
    return f"{of(r['global'], r['global_n'])} worldwide and {of(r['regional'], r['regional_n'])} in Sub-Saharan Africa"


def rank_block(r: dict, year: int, index: str) -> dict:
    return {"global": r["global"], "global_n": r["global_n"], "regional": r["regional"],
            "regional_n": r["regional_n"], "year": year, "index": index}


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources", "note", "takeaway", "rubric_rows", "script"]
TEXT_FIELDS = ["title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"]

# Reader-facing text carries no internal ids (Gate 2, D11). Decision ids (G1.3), task ids (T1.9, T4.1a), fix-task ids,
# Gate 2's D-numbers, the rubric's extra rows (X1, X2), "Wave N", "Gate N" and the data-pull id D-ANSD. The structured
# pending_clearance and rubric_rows fields are meant to hold ids, so the chart walk skips them, and source URLs and the
# script path too (F-20261118-4, same design as the s6 and s7 guards).
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|Wave \d+|Gate \d+)\b")
ID_WALK_SKIP = {"pending_clearance", "rubric_rows", "url", "script"}


def check_text(s: str, where: str) -> None:
    """Site text rules: no em or en dashes, no semicolons, no internal ids."""
    if "—" in s or "–" in s:
        raise ValueError(f"{where}: em or en dash in {s!r}")
    if ";" in s:
        raise ValueError(f"{where}: semicolon in {s!r}")
    m = INTERNAL_ID.search(s)
    if m:
        raise ValueError(f"{where}: internal id {m.group(0)!r} in {s!r} (say it in plain words)")


def check_internal_ids(obj, where: str) -> None:
    """Every string in a chart, except the fields in ID_WALK_SKIP, is free of internal ids."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k not in ID_WALK_SKIP:
                check_internal_ids(v, f"{where}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            check_internal_ids(v, f"{where}[{i}]")
    elif isinstance(obj, str):
        m = INTERNAL_ID.search(obj)
        if m:
            raise ValueError(f"{where}: internal id {m.group(0)!r} in {obj!r} (say it in plain words)")


def _clean(obj):
    if isinstance(obj, dict):
        return {str(k): _clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v) for v in obj]
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        f = float(obj)
        if math.isnan(f) or math.isinf(f):
            return None
        return round(f, 4)
    if isinstance(obj, np.bool_):
        return bool(obj)
    return obj


def write_chart(chart: dict) -> pathlib.Path:
    chart = dict(chart)
    chart.setdefault("section", SECTION)
    missing = [k for k in REQUIRED if chart.get(k) in (None, "", [], {})]
    if missing:
        raise ValueError(f"chart {chart.get('id')} missing {missing}")
    if not chart["id"].startswith("s9-"):
        raise ValueError(f"chart id {chart['id']} must start with s9-")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {chart['id']} missing {k}")
    for k in TEXT_FIELDS:
        if chart.get(k):
            check_text(chart[k], f"{chart['id']}.{k}")
    if chart["type"] == "table":
        for row in chart["data"]["rows"]:
            for cell in row:
                if isinstance(cell, str):
                    check_text(cell, f"{chart['id']} table cell")
            if len(row) != len(chart["data"]["columns"]):
                raise ValueError(f"chart {chart['id']} row length {len(row)} != columns")
    for s in chart["sources"]:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                raise ValueError(f"chart {chart['id']} source missing {k}: {s}")
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter"}:
        for s in chart["data"]["series"]:
            if not s.get("iso3"):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} lacks iso3")
            check_text(s["name"], f"{chart['id']} series name")
            if len(s["x"]) != len(s["y"]):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} x and y differ in length")
    for ev in chart.get("events", []):
        for k in ("label", "description"):
            if ev.get(k):
                check_text(ev[k], f"{chart['id']} event {ev.get('id')}")
    check_internal_ids(chart, chart["id"])
    path = CHARTS / f"{chart['id']}.json"
    CHARTS.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(_clean(chart), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return path


def write_facts(name: str, facts: dict) -> pathlib.Path:
    FACTS_DIR.mkdir(parents=True, exist_ok=True)
    path = FACTS_DIR / f"{name}.json"
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(_clean(facts), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return path


def read_facts(name: str) -> dict:
    with open(FACTS_DIR / f"{name}.json", encoding="utf-8") as fh:
        return json.load(fh)


def read_chart(cid: str) -> dict:
    with open(CHARTS / f"{cid}.json", encoding="utf-8") as fh:
        return json.load(fh)


# ----------------------------------------------------------------------------
# Small text helpers
# ----------------------------------------------------------------------------


def fmt(x, nd: int = 1) -> str:
    """Plain-English number: 1 decimal by default, thousands separators, no '-0.0'."""
    if x is None:
        return "n/a"
    try:
        xf = float(x)
    except (TypeError, ValueError):
        return str(x)
    if math.isnan(xf):
        return "n/a"
    if round(xf, nd) == 0:
        xf = 0.0
    if nd == 0:
        return f"{xf:,.0f}"
    return f"{xf:,.{nd}f}"


def signed(x, nd: int = 1, unit: str = "") -> str:
    """'+1.2' or '-0.8' with an optional unit, for changes and gaps."""
    xf = float(x)
    s = fmt(abs(xf), nd)
    sign = "+" if round(xf, nd) > 0 else ("-" if round(xf, nd) < 0 else "")
    return f"{sign}{s}{unit}"


def xy(values: pd.Series | dict, years: list[int]) -> tuple[list, list]:
    ys = []
    for y in years:
        v = values.get(y, np.nan) if hasattr(values, "get") else np.nan
        ys.append(None if v is None or (isinstance(v, float) and math.isnan(v)) else float(v))
    return list(years), ys


def names_list(items: list[str]) -> str:
    items = list(items)
    if not items:
        return ""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def month_label(period: str) -> str:
    """'2024-06' -> 'June 2024'."""
    y, m = period.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
              "October", "November", "December"]
    return f"{months[int(m) - 1]} {y}"


def short_month(period: str) -> str:
    y, m = period.split("-")
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return f"{months[int(m) - 1]} {y}"


def date_label(iso_date: str) -> str:
    """'2024-06-11' -> '11 June 2024'."""
    y, m, d = iso_date.split("-")
    return f"{int(d)} {month_label(f'{y}-{m}')}"


def months_between(p0: str, p1: str) -> int:
    """Number of months from period p0 to period p1 inclusive ('2024-06', '2025-12' -> 19)."""
    y0, m0 = (int(v) for v in p0.split("-")[:2])
    y1, m1 = (int(v) for v in p1.split("-")[:2])
    return (y1 - y0) * 12 + (m1 - m0) + 1
