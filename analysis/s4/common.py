"""Shared helpers for section 4 (comparative advantage and Heckscher-Ohlin).

Every number on the site is computed here or in rca.py / endowments.py from
files in data/clean/ and config/. Source URLs and retrieval dates are copied
from data/MANIFEST.csv, never typed.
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
OUT = ROOT / "analysis" / "s4"
MANIFEST = ROOT / "data" / "MANIFEST.csv"

FOCUS = "SEN"
START_YEAR = 2003  # G1.5: Senegal's BACI series start in 2003 (2002 is incomplete)
FRAME_YEARS = [2003, 2008, 2013, 2018, 2023, 2024]
FUEL_HS2 = "27"

RCA_FORMULA = (
    "Balassa RCA = (country exports of product k / country total exports) "
    "divided by (world exports of k / world total exports). RCA above 1 means "
    "revealed comparative advantage."
)

def baci_world_gap_pct(year: int) -> float:
    """How far BACI's world exports in `year` fall below WDI's WTO-based world merchandise exports
    (TX.VAL.MRCH.CD.WT, WLD), in percent. Computed from data/clean so the 2024 caveat traces to files
    (it used to be typed in from the BACI data-pull report)."""
    baci = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str})
    baci_usd = 1000 * float(baci.loc[baci["year"] == year, "export_value_kusd"].sum())
    wdi = pd.read_csv(CLEAN / "macro_trade.csv", usecols=["iso3", "year", "indicator_code", "value"])
    row = wdi[(wdi["iso3"] == "WLD") & (wdi["year"] == year) & (wdi["indicator_code"] == "TX.VAL.MRCH.CD.WT")]
    return 100 * (1 - baci_usd / float(row["value"].iloc[0]))


NOTE_2024 = (
    f"2024 is the newest and least complete BACI year (world exports {baci_world_gap_pct(2024):.1f}% below "
    "WDI's WTO-based total), so treat 2024 values as provisional."
)

RENTS_CODE = "NY.GDP.TOTL.RT.ZS"  # WDI total natural resources rents, % of GDP


def rents_last_year() -> int:
    """Last year of WDI total natural resource rents for Senegal in data/clean/macro_resources.csv.

    The s4-fuel-share note says the rents series stops in this year, and endowments.py ranks rents in it. Both used to
    type it (CLAUDE.md rule 1). Stops the build if Senegal's series ends before the series as a whole, because the
    notes would then name the wrong year for "the series stops".
    """
    d = pd.read_csv(CLEAN / "macro_resources.csv", usecols=["iso3", "year", "indicator_code", "value"])
    d = d[(d["indicator_code"] == RENTS_CODE) & d["value"].notna()]
    last = int(d.loc[d["iso3"] == FOCUS, "year"].max())
    if last != int(d["year"].max()):
        raise ValueError(f"Senegal's rents end in {last} but the series runs to {int(d['year'].max())}: reword the notes")
    return last


# ----------------------------------------------------------------------------
# Loaders
# ----------------------------------------------------------------------------
def load_peers() -> dict:
    return json.loads((CONFIG / "peers.json").read_text(encoding="utf-8"))


def peer_codes(peers: dict | None = None) -> list[str]:
    """Focus country first, then default peers, then the rest of peers.json."""
    peers = peers or load_peers()
    order = [peers["focus"]] + [c for c in peers["default_peers"]]
    for c in peers["countries"]:
        if c not in order:
            order.append(c)
    return order


def country_names(peers: dict | None = None) -> dict[str, str]:
    peers = peers or load_peers()
    names = {c: v["name"] for c, v in peers["countries"].items()}
    agg = peers.get("regional_aggregate", {})
    if agg:
        names[agg["code"]] = agg["name"]
    names.setdefault("WLD", "World")
    return names


def load_regions() -> pd.DataFrame:
    """World Bank economies only (aggregates dropped). Namibia's ISO2 is 'NA'."""
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    reg["is_aggregate"] = reg["is_aggregate"].astype(str)
    return reg[reg["is_aggregate"] == "0"].copy()


def ssa_codes(reg: pd.DataFrame | None = None) -> set[str]:
    reg = reg if reg is not None else load_regions()
    return set(reg.loc[reg["region_code"] == "SSF", "iso3"])


def load_product_groups() -> pd.DataFrame:
    """HS2 chapter grouping. G1.9: use broad_group, sub_group, wits_sector and
    hs2_name only (the WCO hs_section columns are dropped)."""
    pg = pd.read_csv(CONFIG / "product_groups.csv", dtype={"hs2": str}, keep_default_na=False)
    return pg[["hs2", "hs2_name", "wits_sector", "broad_group", "sub_group", "commodity_or_manufacture"]]


# Short chapter labels for the site. hs2_name keeps the official HS wording
# (with semicolons); these are shortened labels only, no numbers.
SHORT_NAMES = {
    "01": "Live animals",
    "02": "Meat",
    "03": "Fish and seafood",
    "04": "Dairy, eggs, honey",
    "05": "Other animal products",
    "06": "Live plants, cut flowers",
    "07": "Vegetables",
    "08": "Fruit and nuts",
    "09": "Coffee, tea, spices",
    "10": "Cereals",
    "11": "Milling products, flour",
    "12": "Oil seeds (groundnuts)",
    "13": "Gums and resins",
    "14": "Vegetable plaiting materials",
    "15": "Animal and vegetable oils",
    "16": "Prepared meat and fish",
    "17": "Sugar",
    "18": "Cocoa",
    "19": "Cereal and flour preparations",
    "20": "Prepared vegetables and fruit",
    "21": "Misc. edible preparations",
    "22": "Beverages",
    "23": "Food residues, animal feed",
    "24": "Tobacco",
    "25": "Salt, stone, cement, phosphates",
    "26": "Ores, slag and ash",
    "27": "Mineral fuels and oils",
    "28": "Inorganic chemicals (phosphoric acid)",
    "29": "Organic chemicals",
    "30": "Pharmaceuticals",
    "31": "Fertilisers",
    "32": "Dyes, paints",
    "33": "Perfumery, cosmetics",
    "34": "Soap, washing preparations",
    "35": "Glues, enzymes",
    "36": "Explosives, matches",
    "37": "Photographic goods",
    "38": "Misc. chemical products",
    "39": "Plastics",
    "40": "Rubber",
    "41": "Raw hides and leather",
    "42": "Leather articles",
    "43": "Furskins",
    "44": "Wood",
    "45": "Cork",
    "46": "Basketware",
    "47": "Wood pulp",
    "48": "Paper and paperboard",
    "49": "Printed books",
    "50": "Silk",
    "51": "Wool",
    "52": "Cotton",
    "53": "Other vegetable fibres",
    "54": "Man-made filaments",
    "55": "Man-made staple fibres",
    "56": "Wadding, felt, ropes",
    "57": "Carpets",
    "58": "Special woven fabrics",
    "59": "Coated textile fabrics",
    "60": "Knitted fabrics",
    "61": "Knitted apparel",
    "62": "Woven apparel",
    "63": "Other textile articles",
    "64": "Footwear",
    "65": "Headgear",
    "66": "Umbrellas",
    "67": "Feathers, artificial flowers, hair articles",
    "68": "Stone and cement articles",
    "69": "Ceramics",
    "70": "Glass",
    "71": "Gold, precious stones",
    "72": "Iron and steel",
    "73": "Iron and steel articles",
    "74": "Copper",
    "75": "Nickel",
    "76": "Aluminium",
    "78": "Lead",
    "79": "Zinc",
    "80": "Tin",
    "81": "Other base metals",
    "82": "Tools and cutlery",
    "83": "Misc. base metal articles",
    "84": "Machinery",
    "85": "Electrical equipment",
    "86": "Railway equipment",
    "87": "Vehicles",
    "88": "Aircraft",
    "89": "Ships and boats",
    "90": "Instruments, medical devices",
    "91": "Clocks and watches",
    "92": "Musical instruments",
    "93": "Arms and ammunition",
    "94": "Furniture, lighting",
    "95": "Toys and sports goods",
    "96": "Misc. manufactured articles",
    "97": "Works of art",
}


# HS 2002 four-digit headings that dominate Senegal's main chapters. Names only
# (the clean HS4 file carries codes, not names). Shortened from the HS wording.
HS4_NAMES = {
    "0303": "frozen fish",
    "0302": "fresh or chilled fish",
    "0307": "molluscs (octopus, cuttlefish)",
    "0306": "crustaceans",
    "1202": "groundnuts (peanuts)",
    "1508": "groundnut oil",
    "1604": "prepared or preserved fish",
    "1605": "prepared crustaceans and molluscs",
    "2501": "salt",
    "2510": "natural calcium phosphates",
    "2523": "cement",
    "2614": "titanium ores (ilmenite)",
    "2615": "zirconium ores (zircon)",
    "2709": "crude petroleum",
    "2710": "refined petroleum products",
    "2711": "petroleum gas",
    "2809": "phosphoric acid",
    "3105": "compound fertilisers",
    "6704": "wigs and other articles of human hair",
    "7108": "gold, unwrought or semi-manufactured",
    "7204": "iron and steel scrap",
}

NUM_WORDS = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def num_word(n: int) -> str:
    return NUM_WORDS.get(int(n), str(n))


def compress_ranges(codes: Iterable[str]) -> str:
    """'01','02','04','05','06' -> 'HS 01-02, 04-06'. Codes are two-digit strings."""
    nums = sorted(int(c) for c in codes)
    out = []
    start = prev = None
    for n in nums:
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            out.append(f"{start:02d}" if start == prev else f"{start:02d}-{prev:02d}")
            start = prev = n
    if start is not None:
        out.append(f"{start:02d}" if start == prev else f"{start:02d}-{prev:02d}")
    return "HS " + ", ".join(out)


def group_ranges(pg: pd.DataFrame) -> dict[str, str]:
    return {g: compress_ranges(d["hs2"]) for g, d in pg.groupby("broad_group")}


def short_label(hs2: str, pg: pd.DataFrame | None = None) -> str:
    name = SHORT_NAMES.get(hs2)
    if name is None and pg is not None:
        row = pg.loc[pg["hs2"] == hs2, "hs2_name"]
        name = row.iloc[0].split(";")[0].split(",")[0] if len(row) else hs2
    return f"HS {hs2} {name}"


# ----------------------------------------------------------------------------
# Manifest sources (URL and retrieved date copied, never typed)
# ----------------------------------------------------------------------------
def _manifest_rows() -> list[dict]:
    with MANIFEST.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def source_from_manifest(file_path: str, name: str) -> dict:
    """Return {name, url, retrieved} for a manifest row, matched on its file path."""
    for row in _manifest_rows():
        if row["file"] == file_path:
            return {"name": name, "url": row["url"], "retrieved": row["retrieved"]}
    raise KeyError(f"{file_path} is not in data/MANIFEST.csv")


def src_baci() -> dict:
    return source_from_manifest(
        "data/raw/baci/BACI_HS02_V202601.zip",
        "CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year",
    )


def src_baci_page() -> dict:
    return source_from_manifest("data/raw/baci/cepii_baci_page_2026-11-07.html", "CEPII BACI documentation page")


def src_wits_groups() -> dict:
    return source_from_manifest(
        "data/raw/wits/T1.2_wits_ProductMetadataforSector.xlsx",
        "WITS product metadata (HS sector groups), used for config/product_groups.csv",
    )


def src_unctad_groups() -> dict:
    return source_from_manifest(
        "data/raw/unctadstat_t12/T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf",
        "UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split",
    )


def src_pwt() -> dict:
    return source_from_manifest(
        "data/raw/pwt/pwt110.xlsx",
        "Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP",
    )


def src_wdi(indicator: str, label: str) -> dict:
    for row in _manifest_rows():
        if row["file"].startswith(f"data/raw/wdi/{indicator}/"):
            return {"name": f"World Bank WDI, {indicator} ({label})", "url": row["url"], "retrieved": row["retrieved"]}
    raise KeyError(f"no WDI manifest row for {indicator}")


def src_regions() -> dict:
    return source_from_manifest(
        "data/raw/wdi/country_metadata.json",
        "World Bank API country metadata (regions used for Sub-Saharan Africa ranks)",
    )


# ----------------------------------------------------------------------------
# Ranks: 1 = best (highest value unless higher_is_better=False), always "of N"
# ----------------------------------------------------------------------------
def rank_of(values: pd.Series, code: str, higher_is_better: bool = True) -> tuple[int | None, int]:
    """values: Series indexed by iso3 (economies only), NaN dropped. Returns (rank, N)."""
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


# ----------------------------------------------------------------------------
# Chart writer
# ----------------------------------------------------------------------------
def r2(x) -> float | None:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    return float(round(float(x), 2))


def r1(x) -> float | None:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    return float(round(float(x), 1))


def r0(x) -> float | None:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    return float(round(float(x), 0))


def rca_round(x) -> float | None:
    """RCA values: 2 decimals, 3 significant digits when small so 0.004 does not show as 0."""
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    x = float(x)
    if abs(x) < 0.1:
        return float(f"{x:.3g}")
    return float(round(x, 2))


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
        txt = chart[k]
        if "—" in txt or ";" in txt:
            raise ValueError(f"chart {chart['id']} {k} contains an em dash or semicolon")
    path = CHARTS / f"{chart['id']}.json"
    path.write_text(json.dumps(chart, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    return path


def save_results(name: str, obj: dict) -> None:
    """Numbers for write_text.py (takeaways and page text are rendered from these)."""
    path = OUT / "results" / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")


def series(name: str, iso3: str | None, x: Iterable, y: Iterable) -> dict:
    s = {"name": name, "x": list(x), "y": list(y)}
    if iso3:
        s["iso3"] = iso3
    return s
