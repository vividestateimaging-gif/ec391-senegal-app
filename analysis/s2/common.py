"""Shared helpers for section 2 (macro, business climate, governance).

Every number on the site comes from data/clean/ through these scripts. Source URLs and
retrieved dates are read from data/MANIFEST.csv, never typed. Ranks use 1 = best and
always come with "of N".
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


def db_statement() -> dict:
    """The World Bank statement that discontinued Doing Business, as quoted in the raw README.

    Returns the URL, the statement date (from the URL path) and the quote, all read from
    data/raw/doing_business/README.md (written when the data were pulled), so none is typed.
    """
    text = (RAW / "doing_business" / "README.md").read_text(encoding="utf-8")
    url = re.search(r"https://www\.worldbank\.org/en/news/statement/[^\s)]+", text).group(0)
    quote = re.search(r'"(after data irregularities[^"]+)"', text).group(1)
    y, m, d = re.search(r"/statement/(\d{4})/(\d{2})/(\d{2})/", url).groups()
    retrieved = _row("data/raw/doing_business/IC.BUS.EASE.XQ.json")["retrieved"]
    return {"url": url, "quote": quote, "date": f"{y}-{m}-{d}", "year": int(y),
            "source": {"name": "World Bank statement: World Bank Group to Discontinue Doing Business Report",
                       "url": url, "retrieved": retrieved}}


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


def standing(rank: int, n: int) -> str:
    """Plain-English position from a rank of N (1 = best)."""
    share = (rank - 1) / max(n - 1, 1)
    if share <= 0.25:
        return "in the top quarter"
    if share < 0.5:
        return "in the upper half"
    if share <= 0.75:
        return "in the lower half"
    return "in the bottom quarter"


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
TEXT_FIELDS = ["title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"]


def check_text(s: str, where: str) -> None:
    """Site text rules: no em dashes, no semicolons."""
    if "—" in s or "–" in s:
        raise ValueError(f"{where}: em or en dash in {s!r}")
    if ";" in s:
        raise ValueError(f"{where}: semicolon in {s!r}")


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
