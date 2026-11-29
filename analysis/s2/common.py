"""Shared helpers for section 2 (macro, business climate, governance).

Every number on the site comes from data/clean/ through these scripts. Source URLs and
retrieved dates are read from data/MANIFEST.csv, never typed. Ranks use 1 = best and
always come with "of N".
"""
from __future__ import annotations

import calendar
import json
import math
import pathlib
import re
from fractions import Fraction

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
RAW = ROOT / "data" / "raw"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s2"
FACTS_DIR = OUT / "facts"

SECTION = "2"
FOCUS = "SEN"
SSA_CODE = "SSF"  # World Bank code for the Sub-Saharan Africa aggregate (used for styling too)

# ----------------------------------------------------------------------------
# Peers, regions, names
# ----------------------------------------------------------------------------


def peers_config() -> dict:
    with open(CONFIG / "peers.json", encoding="utf-8") as fh:
        return json.load(fh)


def peer_isos() -> list[str]:
    p = peers_config()
    return [p["focus"]] + list(p["default_peers"])


def switcher_isos() -> list[str]:
    """Focus and default peers first, then every other country in config/peers.json.

    Line charts carry all of them so the app's peer switcher can add a country.
    """
    first = peer_isos()
    rest = [i for i in peers_config().get("countries", {}) if i not in first]
    return first + rest


def regions() -> pd.DataFrame:
    """World Bank economies. Namibia's ISO2 is 'NA', so keep_default_na=False."""
    return pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)


def aggregate_isos() -> set[str]:
    r = regions()
    return set(r.loc[r["is_aggregate"].astype(int) == 1, "iso3"])


def ssa_isos() -> set[str]:
    r = regions()
    keep = (r["region_code"] == SSA_CODE) & (r["is_aggregate"].astype(int) == 0)
    return set(r.loc[keep, "iso3"])


def names() -> dict[str, str]:
    """Display names: config/peers.json for the peer countries, regions.csv otherwise."""
    r = regions()
    out = dict(zip(r["iso3"], r["country"]))
    for iso, d in peers_config().get("countries", {}).items():
        out[iso] = d.get("name", out.get(iso, iso))
    out[SSA_CODE] = peers_config()["regional_aggregate"]["name"]
    return out


# ----------------------------------------------------------------------------
# Sources, read from data/MANIFEST.csv
# ----------------------------------------------------------------------------


def manifest() -> pd.DataFrame:
    return pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)


def _row(fragment: str) -> pd.Series:
    m = manifest()
    hit = m[m["file"].str.contains(fragment, regex=False)]
    if hit.empty:
        raise KeyError(f"no manifest row whose file contains {fragment!r}")
    return hit.iloc[0]


def source(fragment: str, name: str) -> dict:
    r = _row(fragment)
    return {"name": name, "url": r["url"], "retrieved": r["retrieved"]}


def wdi_source(code: str, label: str) -> dict:
    return source(f"data/raw/wdi/{code}/", f"World Bank WDI, {code} ({label})")


def poverty_archive_source() -> dict:
    return source("data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json",
                  "World Bank WDI Database Archives, version 202504, SI.POV.DDAY ($2.15 a day, 2017 PPP)")


def poverty_footnotes_source() -> dict:
    return source("data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json",
                  "World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year)")


def wgi_source() -> dict:
    return source("data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx",
                  "World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score")


def cpi_source() -> dict:
    return source("data/raw/ti_cpi/CPI2025_Results.xlsx",
                  "Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0)")


def lpi_score_source(code: str, label: str) -> dict:
    return source(f"data/raw/lpi/{code}_source66.json", f"World Bank Logistics Performance Index, {code} ({label})")


def lpi_rank_source(code: str, label: str) -> dict:
    return source(f"data/raw/lpi/{code}/", f"World Bank Logistics Performance Index, {code} ({label})")


def bready_source(code: str, label: str) -> dict:
    return source(f"data/raw/wdi/{code}/", f"World Bank B-READY 2025 via WDI, {code} ({label})")


def db_source(code: str, label: str) -> dict:
    return source(f"data/raw/doing_business/{code}.json", f"World Bank Doing Business (legacy), {code} ({label})")


def regions_source() -> dict:
    return source("data/raw/wdi/country_metadata.json",
                  "World Bank API country metadata (regions used for Sub-Saharan Africa ranks)")


# ----------------------------------------------------------------------------
# Saved provider pages behind the methodology statements in the chart notes
# ----------------------------------------------------------------------------
# Each page is saved untouched under data/raw/ with its own data/MANIFEST.csv row. page_source() reads the source
# name, URL and retrieved date from that row, so none is typed. page_says() stops the build unless the saved page
# still says, word for word, the provider sentence a note rests on.
DB_STATEMENT_PAGE = ("data/raw/doing_business/wb_statement_2021-09-16/"
                     "world-bank-group-to-discontinue-doing-business-report.html")
POVERTY_LINE_PAGE = "data/raw/wdi/poverty_line_2025/june-2025-update-to-global-poverty-lines.html"
EHCVM_PAGE = "data/raw/pip/microdata_catalog/microdata_catalog_4297_SEN_2018_EHCVM.html"
WGI_RELEASE_NOTE_PAGE = "data/raw/wgi/methodology_2025/wdi-release-note-jul-2026.html"
WGI_DOCUMENTATION_PAGE = "data/raw/wgi/methodology_2025/worldwide-governance-indicators-documentation.html"
WGI_METHODOLOGY_PAPER = "data/raw/wgi/methodology_2025/The_Worldwide_Governance_Indicators_2025_Methodology_Revision.pdf"
CPI_METHOD_PAGE = "data/raw/ti_cpi/methodology/how-cpi-scores-are-calculated.html"


def _page_row(file: str) -> pd.Series:
    """The one manifest row whose file is exactly this path (a substring match could pick a neighbour)."""
    m = manifest()
    hit = m[m["file"] == file]
    if len(hit) != 1:
        raise KeyError(f"expected one manifest row for {file!r}, found {len(hit)}")
    return hit.iloc[0]


def page_source(file: str) -> dict:
    """A saved provider page as a chart source: the source name, URL and retrieved date of its own manifest row."""
    r = _page_row(file)
    return {"name": r["source"], "url": r["url"], "retrieved": r["retrieved"]}


def page_says(file: str, *phrases: str) -> None:
    """Stop the build unless the saved page contains every phrase word for word.

    Runs of whitespace become one space on both sides first, because the pages put non-breaking
    spaces between some words. For HTML pages only (the PDF's text is compressed).
    """
    text = re.sub(r"\s+", " ", (ROOT / _page_row(file)["file"]).read_text(encoding="utf-8"))
    for p in phrases:
        if re.sub(r"\s+", " ", p) not in text:
            raise ValueError(f"{file}: the saved page does not say {p!r}, so the chart note that cites it is unsupported")


def db_statement() -> dict:
    """The World Bank statement that discontinued Doing Business.

    The URL and the quote are read from data/raw/doing_business/README.md (written when the data were
    pulled) and the date from the URL path, so none is typed. The chart source is the saved statement
    page's own manifest row. The build stops unless that row has the same URL and the saved page shows
    the date, the quote and the decision to discontinue the report.
    """
    text = (RAW / "doing_business" / "README.md").read_text(encoding="utf-8")
    url = re.search(r"https://www\.worldbank\.org/en/news/statement/[^\s)]+", text).group(0)
    quote = re.search(r'"(after data irregularities[^"]+)"', text).group(1)
    y, m, d = re.search(r"/statement/(\d{4})/(\d{2})/(\d{2})/", url).groups()
    src = page_source(DB_STATEMENT_PAGE)
    if src["url"] != url:
        raise ValueError(f"statement URL {url} differs from the saved page's manifest URL {src['url']}")
    # On the page the quote opens a sentence ("After data irregularities ..."), so compare it with a capital first letter.
    page_says(DB_STATEMENT_PAGE, f"{calendar.month_name[int(m)]} {int(d)}, {y}", quote[0].upper() + quote[1:],
              "decision to discontinue the Doing Business report")
    return {"url": url, "quote": quote, "date": f"{y}-{m}-{d}", "year": int(y), "source": src}


# ----------------------------------------------------------------------------
# Data loaders
# ----------------------------------------------------------------------------


def load(file: str) -> pd.DataFrame:
    return pd.read_csv(CLEAN / file, keep_default_na=False, na_values=[""])


def series(df: pd.DataFrame, code: str) -> pd.DataFrame:
    """iso3, year, value for one indicator, missing values dropped."""
    s = df.loc[df["indicator_code"] == code, ["iso3", "year", "value"]].dropna(subset=["value"])
    s = s.astype({"year": int})
    return s.sort_values(["iso3", "year"]).reset_index(drop=True)


def wide(df: pd.DataFrame, code: str) -> pd.DataFrame:
    """Rows iso3, columns year."""
    return series(df, code).pivot(index="iso3", columns="year", values="value")


def ssa_mean(values: pd.Series) -> tuple[float, int]:
    """Unweighted mean of the Sub-Saharan economies in a Series indexed by iso3."""
    v = values.dropna()
    v = v[v.index.isin(ssa_isos())]
    return float(v.mean()), int(len(v))


# ----------------------------------------------------------------------------
# Ranks: 1 = best, ties share the better rank, N = economies with a value
# ----------------------------------------------------------------------------


def rank_frame(values: pd.Series, higher_is_better: bool = True) -> pd.DataFrame:
    """Global and Sub-Saharan Africa ranks for every economy in a Series indexed by iso3.

    World Bank aggregates are dropped first. Non-WB entities (for example TWN) stay in the
    global N because they are part of the index's own coverage, but have no WB region.
    """
    v = values.dropna()
    v = v[~v.index.isin(aggregate_isos())]
    g = v.rank(ascending=not higher_is_better, method="min").astype(int)
    ssa = ssa_isos()
    vs = v[v.index.isin(ssa)]
    r = vs.rank(ascending=not higher_is_better, method="min").astype(int)
    out = pd.DataFrame({"value": v, "global": g, "global_n": len(v)})
    out["regional"] = r.reindex(out.index)
    out["regional_n"] = len(vs)
    return out


def rank_of(values: pd.Series, iso3: str, higher_is_better: bool = True) -> dict:
    rf = rank_frame(values, higher_is_better)
    if iso3 not in rf.index:
        return {"global": None, "global_n": int(rf["global_n"].iloc[0]) if len(rf) else 0,
                "regional": None, "regional_n": int(rf["regional_n"].iloc[0]) if len(rf) else 0}
    row = rf.loc[iso3]
    reg = row["regional"]
    return {"global": int(row["global"]), "global_n": int(row["global_n"]),
            "regional": None if pd.isna(reg) else int(reg), "regional_n": int(row["regional_n"]),
            "value": float(row["value"])}


def of(rank: int | None, n: int) -> str:
    return "not ranked" if rank is None else f"{rank} of {n}"


# Place in a ranking. "Top quarter" means rank / N of 0.25 or less (DECISIONS.md, Gate 2, D10).
# The same rank / N split gives the other three places, so every rank falls in exactly one.
QUARTER_CUTS = ("0.25", "0.5", "0.75")
PLACES = ("in the top quarter", "in the upper half", "in the lower half", "in the bottom quarter")


def share(rank: int, n: int) -> Fraction:
    """rank / N as an exact fraction (1 = best), so 12 of 48 is exactly 0.25 and equal shares compare equal."""
    return Fraction(int(rank), int(n))


def standing(rank: int, n: int) -> str:
    """Plain-English place from a rank of N (1 = best), by rank / N.

    Top quarter when rank / N is 0.25 or less, upper half up to 0.5, lower half up to 0.75 and
    bottom quarter above 0.75. So 12 of 48 is in the top quarter and 13 of 48 is not.
    """
    s = share(rank, n)
    for cut, place in zip(QUARTER_CUTS, PLACES):
        if s <= Fraction(cut):
            return place
    return PLACES[-1]


def quarter_rule() -> str:
    """The counting rule in plain words for chart notes, built from QUARTER_CUTS."""
    a, b, d = QUARTER_CUTS
    return (f"Place in the region splits each regional ranking into quarters by rank / N, the rank divided by the number "
            f"of economies ranked: top quarter at {a} or less, upper half above {a} up to {b}, lower half above {b} up to "
            f"{d}, and bottom quarter above {d}.")


# ----------------------------------------------------------------------------
# Best and worst picks that keep ties
# ----------------------------------------------------------------------------


def ties_min(items, key) -> list:
    """Every item that shares the smallest key, in input order.

    Python's min() keeps only the first of tied items. That once hid a tie between two WGI dimensions
    at the same regional rank, so every rank-based best or worst pick in section 2 uses this or
    ties_max, and the text names every tied item.
    """
    items = list(items)
    keys = [key(i) for i in items]
    low = min(keys)
    return [i for i, k in zip(items, keys) if k == low]


def ties_max(items, key) -> list:
    """Every item that shares the largest key, in input order (see ties_min)."""
    items = list(items)
    keys = [key(i) for i in items]
    high = max(keys)
    return [i for i, k in zip(items, keys) if k == high]


def only(picks: list, what: str):
    """The single item of a pick on a continuous score. Stops the build if it is tied, so a tie is never hidden."""
    if len(picks) != 1:
        raise ValueError(f"{what} is tied between {picks}: name every tied item before publishing")
    return picks[0]


def and_list(items) -> str:
    """'A', 'A and B', 'A, B and C'."""
    items = [str(i) for i in items]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def tied_ranks(labels: list[str], ranks: list[tuple[int, int]]) -> str:
    """'A (4 of 27)', 'A and B (both 6 of 48)', 'A, B and C (all 8 of 48)', or each label with its own rank."""
    if len(set(ranks)) == 1:
        r, n = ranks[0]
        word = "" if len(labels) == 1 else "both " if len(labels) == 2 else "all "
        return f"{and_list(labels)} ({word}{r} of {n})"
    return and_list([f"{lab} ({r} of {n})" for lab, (r, n) in zip(labels, ranks)])


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
TEXT_FIELDS = ["title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"]
# Internal ids and process words readers can't decode (DECISIONS.md, Gate 2, D11), the same set as analysis/s7/common.py:
# every id of scripts/find_internal_ids.py (G1.x, T1.x and T4.1a, D-ANSD, Gate 2's D-numbers, fix-task ids, the
# checklist's extra rows X1 and X2, "Wave N", "Gate N"), plus lowercase "wave N" and "gate N" and the process words
# "orchestrator" and "DECISIONS.md". The structured pending_clearance field is meant to hold ids, so it is never checked,
# and checklist ids (X1, X2) are allowed inside rubric_rows, as in the finder. analysis/s2/test_internal_ids.py checks
# that this pattern still catches everything the finder's pattern catches.
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|[Gg]ate \d+|[Ww]ave \d+"
                         r"|[Oo]rchestrator|DECISIONS\.md)\b")
CHECKLIST_ROW = re.compile(r"X\d+")


def check_text(s: str, where: str) -> None:
    """Site text rules: no em dashes, no semicolons, no internal ids."""
    if "—" in s or "–" in s:
        raise ValueError(f"{where}: em or en dash in {s!r}")
    if ";" in s:
        raise ValueError(f"{where}: semicolon in {s!r}")
    hit = INTERNAL_ID.search(s)
    if hit:
        raise ValueError(f"{where}: internal id {hit.group(0)!r} in reader-facing text, say it in plain words: {s!r}")


def _chart_strings(obj, path: str = ""):
    """Every string in a chart with its path, except the pending_clearance field."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k != "pending_clearance":
                yield from _chart_strings(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            yield from _chart_strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


def check_internal_ids(chart: dict) -> None:
    """Stop the build if any chart string outside pending_clearance names an internal id or a process word.

    scripts/find_internal_ids.py reads every string of a chart file (series names, sources, rank labels too), so this
    walk does the same. check_text() covers only the text fields and table cells.
    """
    for where, s in _chart_strings(chart):
        for hit in INTERNAL_ID.finditer(s):
            if where.startswith(".rubric_rows") and CHECKLIST_ROW.fullmatch(hit.group(0)):
                continue
            raise ValueError(f"chart {chart.get('id')}{where}: internal id or process word {hit.group(0)!r} in "
                             f"{s!r}. Say it in plain words.")


def _clean(obj):
    """Make numpy / pandas scalars JSON-safe and round floats."""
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
    if not chart["id"].startswith("s2-"):
        raise ValueError(f"chart id {chart['id']} must start with s2-")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {chart['id']} missing {k}")
    for k in TEXT_FIELDS:
        if chart.get(k):
            check_text(chart[k], f"{chart['id']}.{k}")
    if chart["type"] == "table":
        for col in chart["data"]["columns"]:
            check_text(col, f"{chart['id']} table column")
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
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter", "radar"}:
        for s in chart["data"]["series"]:
            if not s.get("iso3"):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} lacks iso3")
    check_internal_ids(chart)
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


def fmt(x, nd: int = 1) -> str:
    """Plain-English number: 1 decimal by default, thousands separators, no '-0.0'."""
    if x is None:
        return "n/a"
    try:
        xf = float(x)
    except (TypeError, ValueError):
        return str(x)
    if round(xf, nd) == 0:
        xf = 0.0
    if nd == 0:
        return f"{xf:,.0f}"
    return f"{xf:,.{nd}f}"


def xy(values: pd.Series, years: list[int], scale: float = 1.0) -> tuple[list, list]:
    """x and y lists for one country over the given years (None where missing)."""
    ys = []
    for y in years:
        v = values.get(y, np.nan)
        ys.append(None if pd.isna(v) else float(v) / scale)
    return list(years), ys
