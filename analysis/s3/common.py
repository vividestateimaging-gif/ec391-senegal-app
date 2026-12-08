"""Shared helpers for section 3 (openness and trade patterns).

Every number on the site comes from data/clean/ or config/ through these
scripts. Sources (URL and retrieved date) are read from data/MANIFEST.csv,
never typed.
"""
from __future__ import annotations

import json
import pathlib
import re

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s3"
FACTS_DIR = OUT / "facts"

SECTION = "3"
FOCUS = "SEN"
START_YEAR = 2003  # BACI 2002 is incomplete for Senegal (T1.2, G1.5)

# ----------------------------------------------------------------------------
# Peers and regions
# ----------------------------------------------------------------------------

def peers() -> dict:
    with open(CONFIG / "peers.json", encoding="utf-8") as fh:
        return json.load(fh)


def peer_isos() -> list[str]:
    p = peers()
    return [p["focus"]] + list(p["default_peers"])


def regions() -> pd.DataFrame:
    """World Bank economies. Namibia's ISO2 is 'NA', so keep_default_na=False."""
    return pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)


def economies() -> pd.DataFrame:
    """World Bank economies: not an aggregate and assigned to a World Bank region.

    regions.csv also lists codes that turn up in index or trade files but are not World Bank
    economies (no region, for example Taiwan, Anguilla, Cook Islands). They are dropped here, so
    every world rank in this section is "of N World Bank economies" (verify-report M1, fix round 1).
    """
    r = regions()
    return r[(r["is_aggregate"].astype(int) == 0) & (r["region"] != "")].copy()


def ssa_isos() -> set[str]:
    e = economies()
    return set(e.loc[e["region_code"] == "SSF", "iso3"])


def country_names() -> dict[str, str]:
    r = regions()
    names = dict(zip(r["iso3"], r["country"]))
    return names


# ----------------------------------------------------------------------------
# Manifest sources
# ----------------------------------------------------------------------------

def manifest() -> pd.DataFrame:
    return pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)


def _row_by_file_contains(fragment: str) -> pd.Series:
    m = manifest()
    hit = m[m["file"].str.contains(fragment, regex=False)]
    if hit.empty:
        raise KeyError(f"no manifest row whose file contains {fragment!r}")
    return hit.iloc[0]


def wdi_source(code: str, label: str | None = None) -> dict:
    """Source entry for a WDI indicator pulled by T1.1 (data/raw/wdi/<code>/)."""
    row = _row_by_file_contains(f"data/raw/wdi/{code}/")
    name = f"World Bank WDI, {code}" + (f" ({label})" if label else "")
    return {"name": name, "url": row["url"], "retrieved": row["retrieved"]}


def baci_source() -> dict:
    row = _row_by_file_contains("data/raw/baci/BACI_HS02_V202601.zip")
    return {
        "name": "CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB",
        "url": row["url"],
        "retrieved": row["retrieved"],
    }


def comtrade_source(fragment: str, label: str) -> dict:
    """Source entry for one saved Comtrade keyless preview file (T1.2)."""
    row = _row_by_file_contains(fragment)
    return {"name": f"UN Comtrade public preview, Senegal as reporter ({label})",
            "url": row["url"], "retrieved": row["retrieved"]}


def wits_groups_source() -> dict:
    row = _row_by_file_contains("T1.2_wits_ProductMetadataforSector.xlsx")
    return {"name": "WITS product metadata, HS sector groups (basis of this site's product groups)",
            "url": row["url"], "retrieved": row["retrieved"]}


def unctad_groups_source() -> dict:
    row = _row_by_file_contains("DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf")
    return {"name": "UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation)",
            "url": row["url"], "retrieved": row["retrieved"]}


def hs_names_source() -> dict:
    """Source entry for the UN Comtrade HS 2002 classification list behind data/clean/hs_names.csv."""
    row = _row_by_file_contains("T1.2_comtrade_reference_H2.json")
    return {"name": "UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names)",
            "url": row["url"], "retrieved": row["retrieved"]}


def regions_source() -> dict:
    row = _row_by_file_contains("data/raw/wdi/country_metadata.json")
    return {"name": "World Bank API country metadata (regions, aggregates)",
            "url": row["url"], "retrieved": row["retrieved"]}


def ansd_bulletin_source(bulletin_file: str) -> dict:
    """Source entry for one saved ANSD monthly trade bulletin (BMSCE), by its data/raw path."""
    row = _row_by_file_contains(bulletin_file)
    return {"name": row["source"], "url": row["url"], "retrieved": row["retrieved"]}


# ----------------------------------------------------------------------------
# Data loaders
# ----------------------------------------------------------------------------

def macro_trade() -> pd.DataFrame:
    return pd.read_csv(CLEAN / "macro_trade.csv")


def wdi_series(df: pd.DataFrame, code: str) -> pd.DataFrame:
    """Return iso3, year, value for one indicator, dropping missing values."""
    s = df[df["indicator_code"] == code][["iso3", "country", "year", "value"]].dropna(subset=["value"])
    return s.sort_values(["iso3", "year"]).reset_index(drop=True)


def gdp_usd() -> pd.DataFrame:
    """WDI GDP in current USD (G1.3: every % of GDP uses WDI GDP)."""
    g = pd.read_csv(CLEAN / "macro_gdp.csv")
    g = g[g["indicator_code"] == "NY.GDP.MKTP.CD"][["iso3", "year", "value"]].dropna()
    return g.rename(columns={"value": "gdp_usd"})


def product_groups() -> pd.DataFrame:
    """HS2 chapter grouping. hs_section columns are not used (G1.9)."""
    pg = pd.read_csv(CONFIG / "product_groups.csv", dtype={"hs2": str})
    pg["hs2"] = pg["hs2"].str.zfill(2)
    return pg[["hs2", "hs2_name", "wits_sector", "unctad_group_hs2_approx", "commodity_or_manufacture",
               "broad_group", "sub_group"]]


def hs2_ranges(codes) -> str:
    """Compress HS2 chapter codes into plain ranges: ['28', '29', '30', '47'] -> '28 to 30 and 47'."""
    nums = sorted({int(x) for x in codes})
    if not nums:
        return ""
    runs, start, prev = [], nums[0], nums[0]
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        runs.append(f"{start:02d}" if start == prev else f"{start:02d} to {prev:02d}")
        if n is not None:
            start = prev = n
    if len(runs) == 1:
        return runs[0]
    return ", ".join(runs[:-1]) + " and " + runs[-1]


def sen_hs6() -> pd.DataFrame:
    return pd.read_parquet(CLEAN / "trade_sen_hs6.parquet")


def hs_names() -> pd.DataFrame:
    """HS 2002 code names: chapters, headings and subheadings from UN Comtrade's classification list, plus
    CEPII BACI's six-digit descriptions (built by analysis/s3/build_hs_names.py, fix F-20261126-4).

    Required. Until this file existed the product tables fell back to config sub-group names, which the
    grade report flagged, so a missing file is now an error rather than a silent fallback.
    """
    p = CLEAN / "hs_names.csv"
    if not p.exists():
        raise FileNotFoundError(f"{p} is missing. Run .venv/bin/python analysis/s3/build_hs_names.py first.")
    return pd.read_csv(p, dtype=str, keep_default_na=False)


# Qualifier phrases that follow the product words in an HS heading name. The name is cut before the first one.
# "other than" is deliberately absent: "Petroleum oils ..., other than crude" needs it to differ from "..., crude".
_HEADING_QUALIFIERS = re.compile(
    r",?\s+(?:whether or not\b|excluding\b|not containing\b|not elsewhere specified\b|n\.e\.s\.?)|,\s+including\b",
    re.IGNORECASE)
_PARENS = re.compile(r"\s*\([^)]*\)")


def short_heading_name(full_name: str, lead_line_description: str | None = None) -> str:
    """Shorten an official HS 2002 heading name mechanically, with no product knowledge typed in.

    1. Where the name has several parts separated by semicolons, keep the part that covers the heading's
       largest six-digit line: the first part containing the first word of that line's CEPII description
       (for HS 2809 "Diphosphorus pentaoxide; phosphoric acid; polyphosphoric acids ..." with lead line 280920
       "Phosphoric acid and polyphosphoric acids" that is "phosphoric acid"). Otherwise keep the first part.
    2. Drop text in parentheses (cross-references such as "(other than those of heading 87.02)").
    3. Cut before the qualifiers "whether or not", "excluding", ", including", "not containing",
       "not elsewhere specified" and "n.e.s.".
    4. Capitalise the first letter.
    """
    name = str(full_name).strip().rstrip(".")
    parts = [p.strip() for p in name.split(";") if p.strip()] or [name]
    chosen = parts[0]
    if len(parts) > 1 and lead_line_description:
        first_word = re.sub(r"[^a-z0-9-]", "", str(lead_line_description).split()[0].lower())
        if first_word:
            for p in parts:
                if re.search(rf"\b{re.escape(first_word)}\b", p, re.IGNORECASE):
                    chosen = p
                    break
    short = _PARENS.sub("", chosen)
    m = _HEADING_QUALIFIERS.search(short)
    if m and m.start() > 0:
        short = short[:m.start()]
    short = re.sub(r"\s+", " ", short).strip(" ,;:.")
    if not short:
        short = chosen
    return short[0].upper() + short[1:]


# ----------------------------------------------------------------------------
# Ranks
# ----------------------------------------------------------------------------

def rank_of(values: pd.Series, iso3: str, ascending: bool) -> dict:
    """Rank one economy within a Series indexed by iso3 (values for one year).

    ascending=False means the highest value gets rank 1.
    Returns the global rank of N and the Sub-Saharan Africa rank of N
    (SSA membership from regions.csv). Aggregates must already be dropped.
    """
    v = values.dropna()
    ranks = v.rank(ascending=ascending, method="min").astype(int)
    ssa = ssa_isos()
    v_ssa = v[v.index.isin(ssa)]
    ranks_ssa = v_ssa.rank(ascending=ascending, method="min").astype(int)
    out = {"global": int(ranks.get(iso3)) if iso3 in ranks.index else None,
           "global_n": int(len(v)),
           "regional": int(ranks_ssa.get(iso3)) if iso3 in ranks_ssa.index else None,
           "regional_n": int(len(v_ssa))}
    return out


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]


def _clean(obj, nd=4):
    """Make numpy / pandas scalars JSON-safe and round floats to nd decimals (nd=None keeps full precision).

    Charts keep nd=4. Facts keep full precision (nd=None), so every number printed in text is rounded
    exactly once, by fmt(), from the unrounded value (T3.4 fix for the double rounding found in round 5).
    """
    import math

    import numpy as np

    if isinstance(obj, dict):
        return {k: _clean(v, nd) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v, nd) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        f = float(obj)
        if math.isnan(f) or math.isinf(f):
            return None
        return round(f, nd) if nd is not None else f
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, pd.Timestamp):
        return str(obj.date())
    return obj


def write_chart(chart: dict) -> pathlib.Path:
    chart = dict(chart)
    chart.setdefault("section", SECTION)
    missing = [k for k in REQUIRED if chart.get(k) in (None, "", [], {})]
    if missing:
        raise ValueError(f"chart {chart.get('id')} missing {missing}")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {chart['id']} missing {k}")
    for s in chart["sources"]:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                raise ValueError(f"chart {chart['id']} source missing {k}: {s}")
    # Every country series carries its iso3
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter"}:
        for s in chart["data"]["series"]:
            if "iso3" not in s:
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
        json.dump(_clean(facts, nd=None), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return path


def fmt(x, nd=1) -> str:
    """Plain-English number: 1 decimal by default, thousands separators."""
    if x is None:
        return "n/a"
    try:
        xf = float(x)
    except (TypeError, ValueError):
        return str(x)
    if round(xf, nd) == 0:
        xf = 0.0  # avoid printing "-0.0"
    if nd == 0:
        return f"{xf:,.0f}"
    return f"{xf:,.{nd}f}"
