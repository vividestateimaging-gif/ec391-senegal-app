"""Shared helpers for section 5 (global value chains).

Every number on the site is computed here or in tiva.py / sectors.py /
sources.py from files in data/clean/ and config/. Source URLs and retrieval
dates are copied from data/MANIFEST.csv (or from the source columns of
data/clean/t16_timeline_events.csv for the oil date), never typed.

Decisions that bind this section (DECISIONS.md):
- G1.2: OECD TiVA 2025 is the main source for SEN and CIV (1995-2022).
  UNCTAD-Eora only for GHA, MLI and the 1990s, always with a warning.
  Never call Senegal "upstream" from Eora alone. TiVA regional ranks are
  "of 8 Sub-Saharan economies".
"""
from __future__ import annotations

import csv
import json
import pathlib
from typing import Iterable

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s5"
MANIFEST = ROOT / "data" / "MANIFEST.csv"

FOCUS = "SEN"
MAIN_PAIR = ["SEN", "CIV"]  # the two default peers that TiVA covers (G1.2)
TIVA = "OECD TiVA 2025 edition"
EORA = "UNCTAD-Eora GVC database (2018 update rev0323)"
EORA_REAL = "Eora MRIO estimate"  # data_status of the real Eora years (1990-2015)
WB_TIVA = "tiva"  # World Bank GVC indicators built on the OECD ICIO tables
WB_EORA = "eora"  # World Bank GVC indicators built on the Eora26 tables

# Plain-English definitions, reused in chart notes (from reviews/wave1/T1.3.md
# and the WITS user guide). Kept here so every chart says the same thing.
DEF_BACKWARD = (
    "Backward participation = foreign value added in a country's own exports, "
    "as a percent of its gross exports (imported inputs that are re-exported inside its products)."
)
DEF_FORWARD = (
    "Forward participation = the country's domestic value added that other countries "
    "use as inputs and export again, as a percent of its gross exports."
)
DEF_PARTICIPATION = "GVC participation = backward plus forward participation."
DEF_FORWARDNESS = (
    "World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, "
    "from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), "
    "below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction."
)
EORA_WARNING = (
    "Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, "
    "so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. "
    "Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted."
)
FAMILY_WARNING = (
    "The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) "
    "use different formulas, so values are compared only within one family."
)


# ----------------------------------------------------------------------------
# Loaders
# ----------------------------------------------------------------------------
def load_peers() -> dict:
    return json.loads((CONFIG / "peers.json").read_text(encoding="utf-8"))


def default_peers(peers: dict | None = None) -> list[str]:
    """Focus country first, then the default peers from config/peers.json."""
    peers = peers or load_peers()
    return [peers["focus"]] + list(peers["default_peers"])


def load_regions() -> pd.DataFrame:
    """World Bank economies only (aggregates dropped). Namibia's ISO2 is 'NA'."""
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    reg["is_aggregate"] = reg["is_aggregate"].astype(str)
    return reg[reg["is_aggregate"] == "0"].copy()


def aggregate_codes() -> set[str]:
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    reg["is_aggregate"] = reg["is_aggregate"].astype(str)
    return set(reg.loc[reg["is_aggregate"] == "1", "iso3"])


def ssa_codes(reg: pd.DataFrame | None = None) -> set[str]:
    reg = reg if reg is not None else load_regions()
    return set(reg.loc[reg["region_code"] == "SSF", "iso3"])


def load_country_year() -> pd.DataFrame:
    return pd.read_csv(CLEAN / "gvc_country_year.csv", keep_default_na=False, na_values=[""])


def tiva_country_year() -> pd.DataFrame:
    cy = load_country_year()
    cy = cy[cy["source"] == TIVA].copy()
    cy = cy[~cy["iso3"].isin(aggregate_codes())]
    cy["year"] = cy["year"].astype(int)
    return cy


def eora_country_year(real_only: bool = True) -> pd.DataFrame:
    cy = load_country_year()
    cy = cy[cy["source"] == EORA].copy()
    cy = cy[~cy["iso3"].isin(aggregate_codes())]
    cy["year"] = cy["year"].astype(int)
    if real_only:
        cy = cy[cy["data_status"] == EORA_REAL]
    return cy


def load_sector() -> pd.DataFrame:
    return pd.read_csv(CLEAN / "gvc_sector.csv", keep_default_na=False, na_values=[""])


def tiva_sector_base(iso3: str) -> pd.DataFrame:
    s = load_sector()
    s = s[(s["source"] == TIVA) & (s["iso3"] == iso3) & (s["sector_level"] == "base (TiVA 50 industries)")].copy()
    s["year"] = s["year"].astype(int)
    return s


def tiva_sector_total(iso3: str) -> pd.DataFrame:
    s = load_sector()
    s = s[(s["source"] == TIVA) & (s["iso3"] == iso3) & (s["sector_code"] == "_T")].copy()
    s["year"] = s["year"].astype(int)
    return s


def eora_sector(iso3: str) -> pd.DataFrame:
    s = load_sector()
    s = s[(s["source"] == EORA) & (s["iso3"] == iso3)].copy()
    s["year"] = s["year"].astype(int)
    return s


def load_wb_country_year() -> pd.DataFrame:
    df = pd.read_csv(CLEAN / "gvc_wb_country_year.csv", keep_default_na=False, na_values=[""])
    df["year"] = df["year"].astype(int)
    return df


def load_wb_sector() -> pd.DataFrame:
    df = pd.read_csv(CLEAN / "gvc_wb_sector.csv", keep_default_na=False, na_values=[""],
                     dtype={"quality_flag": str, "sect_name": str, "sect_group": str})
    df["year"] = df["year"].astype(int)
    return df


def display_names(df: pd.DataFrame, peers: dict | None = None) -> dict[str, str]:
    """iso3 -> name. Data-file names, overridden by config/peers.json spellings (straight apostrophes)."""
    names = dict(zip(df["iso3"], df["country"]))
    peers = peers or load_peers()
    for code, v in peers["countries"].items():
        names[code] = v["name"]
    agg = peers.get("regional_aggregate", {})
    if agg:
        names[agg["code"]] = agg["name"]
    return names


def cmp_word(a: float, b: float) -> str:
    if a > b:
        return "above"
    if a < b:
        return "below"
    return "equal to"


def load_crosscheck() -> pd.DataFrame:
    df = pd.read_csv(CLEAN / "gvc_export_crosscheck.csv", keep_default_na=False, na_values=[""])
    df["year"] = df["year"].astype(int)
    return df


def load_forward_by_foreign_industry() -> pd.DataFrame:
    df = pd.read_csv(CLEAN / "gvc_tiva_forward_by_foreign_industry.csv", keep_default_na=False, na_values=[""])
    df["year"] = df["year"].astype(int)
    return df


def load_baci_hs2() -> pd.DataFrame:
    """BACI exports by exporter x HS2 x year, thousand USD (G1.5: BACI for product mix only)."""
    df = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    return df


def load_timeline_event(event_id: str) -> dict:
    """One row of data/clean/t16_timeline_events.csv (approved source, quote and retrieval date attached)."""
    ev = pd.read_csv(CLEAN / "t16_timeline_events.csv", keep_default_na=False)
    row = ev[ev["event_id"] == event_id]
    if row.empty:
        raise KeyError(f"event {event_id} not in t16_timeline_events.csv")
    return row.iloc[0].to_dict()


def event_source(event: dict) -> dict:
    """First listed source of a timeline event as a chart source entry."""
    names = [s.strip() for s in str(event["source_names"]).split("|")]
    urls = [s.strip() for s in str(event["source_urls"]).split("|")]
    return {"name": names[0], "url": urls[0], "retrieved": str(event["retrieved"])}


def event_year(event: dict) -> int:
    return int(event["year"])


# ----------------------------------------------------------------------------
# Manifest sources (URL and retrieved date copied, never typed)
# ----------------------------------------------------------------------------
def _manifest_rows() -> list[dict]:
    with MANIFEST.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def source_from_manifest(file_path: str, name: str) -> dict:
    for row in _manifest_rows():
        if row["file"] == file_path:
            return {"name": name, "url": row["url"], "retrieved": row["retrieved"]}
    raise KeyError(f"{file_path} is not in data/MANIFEST.csv")


def src_tiva_levels() -> dict:
    return source_from_manifest(
        "data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv",
        "OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy",
    )


def src_tiva_shares() -> dict:
    return source_from_manifest(
        "data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv",
        "OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy",
    )


def src_tiva_levels_industry() -> dict:
    return source_from_manifest(
        "data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv",
        "OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies",
    )


def src_tiva_shares_industry() -> dict:
    return source_from_manifest(
        "data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv",
        "OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies",
    )


def src_eora_main() -> dict:
    return source_from_manifest(
        "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv",
        "UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018",
    )


def src_eora_page() -> dict:
    return source_from_manifest(
        "data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html",
        "UNCTAD-Eora GVC database web page (definitions, year status, exclusion list)",
    )


def src_wb_gvc() -> dict:
    return source_from_manifest(
        "data/raw/wits_gvc/gvc_trade.zip",
        "World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table",
    )


def src_wb_guide() -> dict:
    return source_from_manifest(
        "data/raw/wits_gvc/gvc-data-usage-guide.pdf",
        "World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness)",
    )


def src_wdi_exports() -> dict:
    return source_from_manifest(
        "data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json",
        "World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals",
    )


def src_regions() -> dict:
    return source_from_manifest(
        "data/raw/wdi/country_metadata.json",
        "World Bank API country metadata (regions used for Sub-Saharan Africa ranks)",
    )


def src_baci() -> dict:
    return source_from_manifest(
        "data/raw/baci/BACI_HS02_V202601.zip",
        "CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), goods exports by exporter, HS chapter and year",
    )


# ----------------------------------------------------------------------------
# Ranks: 1 = highest value unless higher_is_better=False, always "of N"
# ----------------------------------------------------------------------------
def rank_of(values: pd.Series, code: str, higher_is_better: bool = True) -> tuple[int | None, int]:
    """values: Series indexed by iso3 (economies only). NaN dropped. Returns (rank, N)."""
    v = values.dropna()
    n = int(len(v))
    if code not in v.index:
        return None, n
    ranked = v.rank(ascending=not higher_is_better, method="min")
    return int(ranked.loc[code]), n


def global_and_ssa_rank(values: pd.Series, code: str, ssa: set[str], higher_is_better: bool = True) -> dict:
    g, gn = rank_of(values, code, higher_is_better)
    sub = values[values.index.isin(ssa)]
    r, rn = rank_of(sub, code, higher_is_better)
    return {"global": g, "global_n": gn, "regional": r, "regional_n": rn}


def rank_text(rk: dict) -> str:
    """G1.2 wording: 'of N economies' worldwide and 'of M Sub-Saharan economies' regionally (M = 8 in TiVA)."""
    return f"{rk['global']} of {rk['global_n']} economies worldwide and {rk['regional']} of {rk['regional_n']} Sub-Saharan economies"


# ----------------------------------------------------------------------------
# Rounding and chart writer
# ----------------------------------------------------------------------------
def _round(x, nd: int) -> float | None:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    v = float(round(float(x), nd))
    return 0.0 if v == 0 else v  # no "-0.0" on the site


def r2(x) -> float | None:
    return _round(x, 2)


def r1(x) -> float | None:
    return _round(x, 1)


def r0(x) -> float | None:
    return _round(x, 0)


def lc(label: str) -> str:
    """Lower-case the first letter of an industry label used mid-sentence."""
    return label[0].lower() + label[1:] if label else label


def check_style(text: str, where: str) -> None:
    if "—" in text or ";" in text:
        raise ValueError(f"{where} contains an em dash or semicolon")


def write_chart(chart: dict) -> pathlib.Path:
    required = ["id", "section", "title", "type", "units", "data", "sources", "note", "takeaway", "rubric_rows", "script"]
    for k in required:
        if k not in chart or chart[k] in (None, "", [], {}):
            raise ValueError(f"chart {chart.get('id')} missing {k}")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {chart['id']} missing {k}")
    for s in chart["sources"]:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                raise ValueError(f"chart {chart['id']} source missing {k}")
    for k in ("note", "takeaway", "title"):
        check_style(chart[k], f"chart {chart['id']} {k}")
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter"}:
        for s in chart["data"]["series"]:
            if len(s["x"]) != len(s["y"]):
                raise ValueError(f"chart {chart['id']} series {s['name']} has x and y of different length")
    path = CHARTS / f"{chart['id']}.json"
    path.write_text(json.dumps(chart, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")
    return path


def save_results(name: str, obj: dict) -> None:
    """Numbers for write_text.py (takeaways are rendered from these, nothing is typed)."""
    path = OUT / "results" / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")


def series(name: str, iso3: str | None, x: Iterable, y: Iterable) -> dict:
    s = {"name": name, "x": list(x), "y": list(y)}
    if iso3:
        s["iso3"] = iso3
    return s


def clean_name(name: str) -> str:
    """Site text has no semicolons: shorten long official industry names at the first semicolon."""
    return name.split(";")[0].strip()
