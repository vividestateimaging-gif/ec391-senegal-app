"""Shared helpers for section 1 (country profile).

Every number on the site comes from data/clean/ or config/ through these
scripts. Source URLs and retrieved dates are read from data/MANIFEST.csv,
never typed. Ranks use 1 = best and always carry "of N".
"""
from __future__ import annotations

import json
import math
import pathlib
import re

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s1"
FACTS_DIR = OUT / "facts"

SECTION = "1"
FOCUS = "SEN"

# UNDP's Sub-Saharan Africa aggregate in macro_hdi.csv, and the code the
# chart files give it (the app draws "SSA" as an aggregate, gray and dashed).
UNDP_SSA = "ZZJ.SSA"
UNDP_SSA_CHART_CODE = "SSA"
UNDP_WORLD = "ZZK.WORLD"


# ----------------------------------------------------------------------------
# Peers and regions
# ----------------------------------------------------------------------------

def peers() -> dict:
    with open(CONFIG / "peers.json", encoding="utf-8") as fh:
        return json.load(fh)


def default_isos() -> list[str]:
    """Senegal first, then the default peers (CIV, GHA, MLI)."""
    p = peers()
    return [p["focus"]] + list(p["default_peers"])


def switcher_isos() -> list[str]:
    """Every country in config/peers.json (the peer switcher's choices), Senegal first."""
    p = peers()
    rest = [c for c in p["countries"] if c != p["focus"]]
    return [p["focus"]] + rest


def regional_aggregate() -> dict:
    return peers()["regional_aggregate"]


def regions() -> pd.DataFrame:
    """World Bank economies. Namibia's ISO2 is 'NA', so keep_default_na=False."""
    return pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)


def economies() -> pd.DataFrame:
    """Economies only (World Bank aggregates dropped)."""
    r = regions()
    return r[r["is_aggregate"].astype(int) == 0].copy()


def economy_isos() -> set[str]:
    return set(economies()["iso3"])


def ssa_isos() -> set[str]:
    e = economies()
    return set(e.loc[e["region_code"] == "SSF", "iso3"])


def country_names() -> dict[str, str]:
    """Display names: peers.json names first (with accents), then regions.csv."""
    r = regions()
    names = dict(zip(r["iso3"], r["country"]))
    for iso, c in peers()["countries"].items():
        names[iso] = c["name"]
    return names


# ----------------------------------------------------------------------------
# Manifest sources (URL and retrieved date are never typed)
# ----------------------------------------------------------------------------

_MANIFEST: pd.DataFrame | None = None


def manifest() -> pd.DataFrame:
    global _MANIFEST
    if _MANIFEST is None:
        _MANIFEST = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
    return _MANIFEST


def manifest_row(file_fragment: str) -> pd.Series:
    m = manifest()
    hit = m[m["file"].str.contains(file_fragment, regex=False)]
    if hit.empty:
        raise KeyError(f"no manifest row whose file contains {file_fragment!r}")
    return hit.iloc[0]


def source(file_fragment: str, name: str) -> dict:
    row = manifest_row(file_fragment)
    if not row["url"].startswith("http"):
        raise ValueError(f"manifest url for {file_fragment} is not a web address: {row['url']}")
    return {"name": name, "url": row["url"], "retrieved": row["retrieved"]}


WDI_LABELS = {
    "NY.GDP.PCAP.KD": "GDP per capita, constant 2015 US$",
    "SP.POP.TOTL": "Population, total",
    "NY.GDP.MKTP.KD.ZG": "GDP growth, annual %",
    "PA.NUS.FCRF": "Official exchange rate, CFA francs per US$",
    "DT.DOD.DECT.GN.ZS": "External debt stocks, % of GNI",
    "AG.SRF.TOTL.K2": "Surface area, sq. km",
    "AG.LND.TOTL.K2": "Land area, sq. km",
    "SP.URB.TOTL.IN.ZS": "Urban population, % of total",
    "SP.DYN.LE00.IN": "Life expectancy at birth, years",
    "SE.ADT.LITR.ZS": "Literacy rate, adult total, % of people ages 15 and above",
    "SE.PRM.ENRR": "School enrollment, primary, % gross",
    "SE.SEC.ENRR": "School enrollment, secondary, % gross",
    "SE.TER.ENRR": "School enrollment, tertiary, % gross",
}


def wdi_t16_source(code: str, label: str | None = None) -> dict:
    """A Senegal WDI series saved by T1.6 (data/raw/wdi/T1.6/SEN_<code>.json)."""
    label = label or WDI_LABELS[code]
    return source(f"data/raw/wdi/T1.6/SEN_{code}.json", f"World Bank WDI, {code} ({label}), Senegal")


def wdi_last_updated() -> str:
    """WDI release date as recorded in the manifest notes of T1.6's WDI files (YYYY-MM-DD)."""
    notes = manifest_row("data/raw/wdi/T1.6/SEN_NY.GDP.PCAP.KD.json")["notes"]
    m = re.search(r"WDI last updated (\d{4}-\d{2}-\d{2})", notes)
    if not m:
        raise ValueError("WDI release date not found in the manifest notes")
    return m.group(1)


def month_year(iso_date: str) -> str:
    """'2026-10-08' -> 'October 2026'."""
    import datetime
    d = datetime.date.fromisoformat(iso_date)
    return d.strftime("%B %Y")


def wdi_source(code: str, label: str | None = None) -> dict:
    """A WDI series pulled by T1.1 for every economy (data/raw/wdi/<code>/)."""
    label = label or WDI_LABELS[code]
    return source(f"data/raw/wdi/{code}/", f"World Bank WDI, {code} ({label})")


def regions_source() -> dict:
    return source("data/raw/wdi/country_metadata.json",
                  "World Bank API country metadata (regions, aggregates, capital, income group)")


def undp_source() -> dict:
    return source("data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv",
                  "UNDP Human Development Report 2025, composite indices time series 1990-2023")


# ----------------------------------------------------------------------------
# Ranks
# ----------------------------------------------------------------------------

def rank_of(values: pd.Series, iso3: str, higher_is_better: bool = True) -> dict:
    """Rank one economy in a Series indexed by iso3 (one value per economy).

    Aggregates are dropped here (only World Bank economies from regions.csv
    are kept). Ties share the best rank (method "min"). 1 = best.
    """
    v = values.dropna()
    v = v[v.index.isin(economy_isos())]
    asc = not higher_is_better
    ranks = v.rank(ascending=asc, method="min")
    ssa = ssa_isos()
    v_ssa = v[v.index.isin(ssa)]
    ranks_ssa = v_ssa.rank(ascending=asc, method="min")
    return {
        "global": int(ranks[iso3]) if iso3 in ranks.index else None,
        "global_n": int(len(v)),
        "regional": int(ranks_ssa[iso3]) if iso3 in ranks_ssa.index else None,
        "regional_n": int(len(v_ssa)),
    }


def rank_text(r: dict, scope: str) -> str:
    """'169 of 193' style text for one scope ('global' or 'regional')."""
    if r.get(scope) is None:
        return "not ranked"
    return f"{r[scope]} of {r[scope + '_n']}"


# ----------------------------------------------------------------------------
# Text rules for site text (no em dashes, no semicolons, no internal ids, no election details)
# ----------------------------------------------------------------------------

BANNED = {"—": "em dash", ";": "semicolon", "–": "en dash"}

# Gate 2, D11: readers can't decode internal ids such as G1.10 or T1.6, so site text says it in plain
# words. The same set as analysis/s7/common.py: every id of scripts/find_internal_ids.py (G1.x, T1.x and T4.1a,
# D-ANSD, Gate 2's D-numbers, fix-task ids, the checklist's extra rows X1 and X2, "Wave N", "Gate N"), plus lowercase
# "wave N" and "gate N" and the process words "orchestrator" and "DECISIONS.md". Only the pending_clearance field may
# hold ids, and checklist ids (X1, X2) are allowed inside rubric_rows, as in the finder.
# The last branch catches the research brief's claim ids in square brackets ("[C24]", "[C01, C09]"), the finder's
# CLAIM_ID pattern, which s1-facts-table printed in its Source column until the grader's Nov 26 review. Bare
# C-numbers are left alone (OECD TiVA industry codes such as "C20" are public codes).
# analysis/s1/test_internal_ids.py checks that this pattern still catches everything the finder's two patterns catch.
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|[Gg]ate \d+|[Ww]ave \d+"
                         r"|[Oo]rchestrator|DECISIONS\.md)\b"
                         r"|\[C\d{2,3}\b[^\]]*\]")
CHECKLIST_ROW = re.compile(r"X\d+")

# G1.10, kept strict at Gate 2 (D9): section 1 names the president (World Bank country overview) and says
# nothing more about elections. No rules for electing the president (vote, term, term limit, referendum),
# no election dates, no Prime Minister's name, no vote shares, seats or parties. Plain "president" and
# "Prime Minister" (the office) are allowed. Every chart text and takeaways.md pass through this check.
ELECTION_DETAIL = re.compile(
    r"\b(?:(?:re-?)?elect(?:ed|ion|ions|oral)?|vot(?:e|es|ed|ing|ers?)|ballots?|referend(?:um|ums|a)|"
    r"suffrage|terms? (?:in a row|of office)|consecutive terms?|term limits?|first round|run-?offs?|"
    r"seats|PASTEF|Sonko)\b",
    re.IGNORECASE,
)


def check_site_text(text: str, where: str) -> None:
    for ch, label in BANNED.items():
        if ch in text:
            raise ValueError(f"{where}: site text contains a {label}: {text!r}")
    ids = sorted(set(INTERNAL_ID.findall(text)))
    if ids:
        raise ValueError(f"{where}: site text cites internal ids {ids}, say it in plain words (Gate 2, D11)")
    hits = sorted({m.group(0) for m in ELECTION_DETAIL.finditer(text)})
    if hits:
        raise ValueError(f"{where}: site text gives election details {hits}. G1.10 is strict (Gate 2, D9): "
                         f"name the president and nothing more")


def _walk_ids(obj, where: str, rubric: bool = False) -> None:
    """D11 over every string of a chart file, as scripts/find_internal_ids.py reads it.

    pending_clearance is skipped, and inside rubric_rows the checklist ids (X1, X2) are allowed.
    """
    if isinstance(obj, str):
        ids = sorted({m for m in INTERNAL_ID.findall(obj) if not (rubric and CHECKLIST_ROW.fullmatch(m))})
        if ids:
            raise ValueError(f"{where}: chart text cites internal ids {ids}, say it in plain words (Gate 2, D11)")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k != "pending_clearance":
                _walk_ids(v, f"{where}.{k}", rubric or k == "rubric_rows")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            _walk_ids(v, f"{where}[{i}]", rubric)


# Cayden's decision 10 of Dec 1 (DF10, plain words everywhere): no file path in reader-facing chart text either. A
# path is a repo folder followed by "/" or a file name with a data, code or document extension. The script field and
# the url and retrieved fields of sources keep theirs, and pending_clearance is skipped as in _walk_ids.
FILE_PATH = re.compile(r"(?<![\w.:/-])(?:config|data|analysis|scripts|charts|content|reviews|research|app)/"
                       r"|\b[\w-]+\.(?:csv|json|parquet|py|md|pdf|xlsx?|zip|txt|html?|doc)\b")
PATH_KEYS_SKIPPED = {"script", "url", "retrieved", "pending_clearance"}


def _walk_paths(obj, where: str) -> None:
    if isinstance(obj, str):
        hits = sorted({m.group(0) for m in FILE_PATH.finditer(obj)})
        if hits:
            raise ValueError(f"{where}: chart text names files {hits}, say it in plain words (decision 10 of Dec 1)")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k not in PATH_KEYS_SKIPPED:
                _walk_paths(v, f"{where}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            _walk_paths(v, f"{where}[{i}]")


def _walk_text(obj, where: str) -> None:
    if isinstance(obj, str):
        check_site_text(obj, where)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _walk_text(v, f"{where}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            _walk_text(v, f"{where}[{i}]")


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
SERIES_TYPES = {"line", "bar", "stacked_bar", "scatter"}


def _clean(obj, nd: int = 4):
    """Make numpy / pandas scalars JSON-safe and round floats."""
    import numpy as np

    if isinstance(obj, dict):
        return {k: _clean(v, nd) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v, nd) for v in obj]
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        f = float(obj)
        if math.isnan(f) or math.isinf(f):
            return None
        return round(f, nd)
    if isinstance(obj, np.bool_):
        return bool(obj)
    return obj


def write_chart(chart: dict) -> pathlib.Path:
    chart = dict(chart)
    chart.setdefault("section", SECTION)
    missing = [k for k in REQUIRED if chart.get(k) in (None, "", [], {})]
    if missing:
        raise ValueError(f"chart {chart.get('id')} missing {missing}")
    if not chart["id"].startswith("s1-"):
        raise ValueError(f"section 1 charts must be named s1-*: {chart['id']}")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {chart['id']} missing {k}")
    seen = set()
    for s in chart["sources"]:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                raise ValueError(f"chart {chart['id']} source missing {k}: {s}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s["retrieved"]):
            raise ValueError(f"chart {chart['id']} bad retrieved date: {s}")
        if (s["name"], s["url"]) in seen:
            raise ValueError(f"chart {chart['id']} repeats a source: {s}")
        seen.add((s["name"], s["url"]))
    if chart["type"] in SERIES_TYPES:
        for s in chart["data"]["series"]:
            if not s.get("iso3"):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} lacks iso3")
            if len(s["x"]) != len(s["y"]):
                raise ValueError(f"chart {chart['id']} series {s['name']} x and y differ in length")
    if chart["type"] == "table":
        n = len(chart["data"]["columns"])
        for i, row in enumerate(chart["data"]["rows"]):
            if len(row) != n:
                raise ValueError(f"chart {chart['id']} row {i} has {len(row)} cells, expected {n}")
    for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"):
        if chart.get(k):
            check_site_text(chart[k], f"{chart['id']}.{k}")
    if chart["type"] == "table":
        _walk_text(chart["data"], f"{chart['id']}.data")
    if "events" in chart:
        _walk_text(chart["events"], f"{chart['id']}.events")
    _walk_ids(chart, chart["id"])
    _walk_paths(chart, chart["id"])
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
        json.dump(_clean(facts, nd=6), fh, indent=1, ensure_ascii=False, sort_keys=True)
        fh.write("\n")
    return path


def read_facts(name: str) -> dict:
    with open(FACTS_DIR / f"{name}.json", encoding="utf-8") as fh:
        return json.load(fh)


# ----------------------------------------------------------------------------
# Number formatting for site text
# ----------------------------------------------------------------------------

def fmt(x, nd: int = 1) -> str:
    """Plain-English number with thousands separators. 1 decimal by default."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    xf = float(x)
    if round(xf, nd) == 0:
        xf = 0.0  # avoid printing "-0.0"
    if nd == 0:
        return f"{xf:,.0f}"
    return f"{xf:,.{nd}f}"


def fmt_signed(x, nd: int = 1) -> str:
    """Signed number with a plain minus sign, e.g. '+1.2' or '-0.7'."""
    s = fmt(x, nd)
    if s.startswith("-") or s in ("0", "0.0", "0.00"):
        return s
    return "+" + s


def millions(x, nd: int = 1) -> str:
    return fmt(float(x) / 1e6, nd)
