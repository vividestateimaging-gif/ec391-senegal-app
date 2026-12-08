"""Shared helpers for section 4 (comparative advantage and Heckscher-Ohlin).

Every number on the site is computed here or in rca.py / endowments.py from
files in data/clean/ and config/. Source URLs and retrieval dates are copied
from data/MANIFEST.csv, never typed.
"""
from __future__ import annotations

import csv
import importlib.util
import json
import pathlib
import re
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
FUEL_HS2 = "27"

RCA_FORMULA = (
    "Balassa RCA = (country exports of product k / country total exports) "
    "divided by (world exports of k / world total exports). RCA above 1 means "
    "revealed comparative advantage."
)

def baci_world_gaps() -> pd.Series:
    """How far BACI's world exports fall below WDI's WTO-based world merchandise exports (TX.VAL.MRCH.CD.WT, WLD),
    in percent, for every BACI year from START_YEAR. Computed from data/clean so the provisional-year caveat traces
    to files (it used to be typed in from the BACI data-pull report)."""
    baci = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str})
    baci_usd = 1000 * baci[baci["year"] >= START_YEAR].groupby("year")["export_value_kusd"].sum()
    wdi = pd.read_csv(CLEAN / "macro_trade.csv", usecols=["iso3", "year", "indicator_code", "value"])
    wdi = wdi[(wdi["iso3"] == "WLD") & (wdi["indicator_code"] == "TX.VAL.MRCH.CD.WT")].set_index("year")["value"]
    gaps = 100 * (1 - baci_usd / wdi.reindex(baci_usd.index))
    if gaps.isna().any():
        raise ValueError("WDI world merchandise exports are missing for a BACI year")
    return gaps.sort_index()


def baci_world_gap_pct(year: int) -> float:
    return float(baci_world_gaps().loc[year])


_GAPS = baci_world_gaps()
# Newest BACI year, read from the world totals (it used to be typed as a literal in every section 4 script).
BACI_LATEST = int(_GAPS.index.max())
# The notes call it "the newest and least complete BACI year". Stop the build if the data stop supporting that.
if int(_GAPS.idxmax()) != BACI_LATEST:
    raise ValueError(f"the newest BACI year {BACI_LATEST} is not the least complete one ({int(_GAPS.idxmax())} is): reword NOTE_LATEST")
# Reference year for cross-country comparisons: the year before the newest, which CEPII still revises (settled in Wave 1).
BACI_LATEST_COMPLETE = BACI_LATEST - 1
# Heatmap slider: every fifth year from START_YEAR to the reference year, plus the newest year for the oil effect.
FRAME_YEARS = list(range(START_YEAR, BACI_LATEST_COMPLETE + 1, 5)) + [BACI_LATEST]

NOTE_LATEST = (
    f"{BACI_LATEST} is the newest and least complete BACI year (world exports {_GAPS.loc[BACI_LATEST]:.1f}% below "
    f"WDI's WTO-based total), so treat {BACI_LATEST} values as provisional."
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


PWT_KL_CODE = "PWT.cn_per_emp"  # PWT capital stock at current PPPs per person engaged, the cross-country level measure


def pwt_latest_year() -> int:
    """Newest PWT year with capital per worker for Senegal in data/clean/macro_pwt.csv (it used to be typed).

    Stops the build if PWT runs later for other economies, because the endowment charts would then compare years.
    """
    d = pd.read_csv(CLEAN / "macro_pwt.csv", usecols=["iso3", "year", "indicator_code", "value"])
    d = d[(d["indicator_code"] == PWT_KL_CODE) & d["value"].notna()]
    last = int(d.loc[d["iso3"] == FOCUS, "year"].max())
    if last != int(d["year"].max()):
        raise ValueError(f"Senegal's PWT capital per worker ends in {last} but PWT runs to {int(d['year'].max())}")
    return last


FIRST_OIL_FILE = "data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf"  # BCEAO report quoted by the timeline event


def first_oil_year() -> int:
    """Year oil production started at Sangomar, from the dated 'First oil' event in data/clean/t16_timeline_events.csv.

    The event's quote was checked against the BCEAO report in FIRST_OIL_FILE by the T1.6 cleaner. The s4-resource-rents
    note used to type this year.
    """
    ev = pd.read_csv(CLEAN / "t16_timeline_events.csv", keep_default_na=False)
    row = ev[ev["label"].str.startswith("First oil")]
    if len(row) != 1:
        raise ValueError(f"t16_timeline_events.csv has {len(row)} 'First oil' events, expected one")
    if FIRST_OIL_FILE not in str(row["raw_files"].iloc[0]):
        raise ValueError("the 'First oil' event no longer cites the BCEAO report named in FIRST_OIL_FILE")
    return int(row["year"].iloc[0])


def lecture_text(concept_prefix: str, section: str = "4") -> str:
    """Month, day and year (as in the gravity notes) of the config/class_links.json entry of `section` whose concept
    starts with concept_prefix.

    Lecture dates used to be typed in the notes and takeaways. G1.11: Cayden corrects class dates in that file.
    """
    links = json.loads((CONFIG / "class_links.json").read_text(encoding="utf-8"))
    hits = sorted({x["lecture_date"] for x in links if str(x.get("section")) == section and x["concept"].startswith(concept_prefix)})
    if len(hits) != 1:
        raise ValueError(f"class_links.json: {len(hits)} lecture dates for section {section}, concept '{concept_prefix}'")
    d = pd.Timestamp(hits[0])
    return f"{d.strftime('%b')} {d.day} {d.year}"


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
    """World Bank economies only: not an aggregate and assigned to a World Bank region. Namibia's ISO2 is 'NA'.

    regions.csv also lists codes that turn up in BACI or PWT but are not World Bank economies (no region, for
    example Anguilla, Cook Islands, Montserrat, Niue and Taiwan). They are dropped here, so every "of N" in
    section 4 counts World Bank economies, as the notes say (verify-report M2).
    """
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    reg["is_aggregate"] = reg["is_aggregate"].astype(str)
    return reg[(reg["is_aggregate"] == "0") & (reg["region"] != "")].copy()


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
    "67": "Hairpieces, feathers, artificial flowers",  # DF8: hairpieces, checked against the data in hairpieces_sentence()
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


# ----------------------------------------------------------------------------
# Plain short names for HS 4 headings (Cayden's decisions DF8 and DF9, Dec 1 2026)
# ----------------------------------------------------------------------------
# The page and the chart labels use a short plain name for each heading in section 4's tables, and the official
# HS 2002 name stays in the chart: in the column next to the label (the shift table has 29 headings, more than a
# 1,500-character note can hold) and, for chapter 67 and heading 6704, spelled out in the note (hairpieces_sentence).
# Every short name is checked word by word by check_plain_name() against the official heading name in
# data/clean/hs_names.csv and the CEPII description of Senegal's largest six-digit line under the heading that year,
# with hyphens and plurals normalised, so a name the data do not support stops the build (the lesson of fix
# F-20261126-12, when a typed name said "human hair" for a heading that is 98% synthetic). No name is cut at a comma:
# the rule this replaces cut the lead line's description at its first comma, which gave "False beards" for HS 6704,
# "Metals" for gold (HS 7108) and "Oils" for crude oil (HS 2709). The one word in no source is "hairpieces", the
# group's plain word for heading 6704 (DF8), whose official name lists wigs, false beards, eyebrows, eyelashes and
# switches.
HAIRPIECES_HS2 = "67"
HAIRPIECES_HS4 = "6704"
PLAIN_WORDS = {HAIRPIECES_HS2: {"hairpieces"}, HAIRPIECES_HS4: {"hairpieces"}}
FUNCTION_WORDS = {"and", "or", "of", "the", "not", "other", "than", "in", "for", "with", "to"}
HS4_SHORT_NAMES = {
    "0302": "Fresh or chilled fish",
    "0303": "Frozen fish",
    "0304": "Fish fillets",
    "0306": "Shrimps and other crustaceans",
    "0307": "Molluscs",
    "0402": "Concentrated milk and cream",
    "0801": "Cashew nuts",
    "1006": "Rice",
    "1202": "Groundnuts",
    "1508": "Groundnut oil",
    "1604": "Prepared or preserved fish",
    "1901": "Food preparations of flour",
    "2104": "Soups and broths",
    "2401": "Unmanufactured tobacco",
    "2402": "Cigarettes",
    "2403": "Smoking tobacco",
    "2510": "Natural calcium phosphates",
    "2523": "Cement",
    "2614": "Titanium ores",
    "2615": "Zirconium ores",
    "2709": "Crude petroleum oils",
    "2710": "Petroleum oils other than crude",
    "2809": "Phosphoric acid",
    "5506": "Synthetic staple fibres",
    "6704": "Hairpieces",
    "7108": "Gold",
    "7204": "Ferrous waste and scrap",
    "7214": "Hot-rolled steel bars and rods",
    "7215": "Other steel bars and rods",
    "8901": "Cargo ships and other vessels",
}


def name_tokens(text: str) -> set[str]:
    """Lower-case words of a product name, hyphens removed ('Ground-nuts' and 'groundnuts' match), punctuation dropped."""
    return {re.sub(r"[^a-z0-9]", "", w.lower().replace("-", "")) for w in re.split(r"[\s,:;/()]+", str(text or ""))} - {""}


def check_plain_name(code: str, name: str, official: str, lead_description: str | None) -> None:
    """Stop the build unless every word of `name` is in the official HS name or the lead line's description
    (singular or plural), a function word, or a plain word decided for that code (PLAIN_WORDS)."""
    pool = name_tokens(official) | name_tokens(lead_description or "")
    allowed = FUNCTION_WORDS | PLAIN_WORDS.get(str(code), set())
    bad = [w for w in name_tokens(name) if w not in allowed and not (w in pool or w + "s" in pool or w.rstrip("s") in pool)]
    if bad:
        raise ValueError(
            f"HS {code}: the short name {name!r} uses {bad}, which is neither in the official name {official!r} "
            f"nor in the lead line's description {lead_description!r}: fix HS4_SHORT_NAMES or SHORT_NAMES in analysis/s4/common.py"
        )


# ----------------------------------------------------------------------------
# HS 2002 four-digit heading names: data/clean/hs_names.csv through section 3's rule
# ----------------------------------------------------------------------------
# Until fix F-20261126-12 this file held a typed dictionary of 21 heading names ("shortened from the HS wording"),
# which no clean file fed and which section 3 could contradict for the same heading. One of them was wrong on the
# facts: HS 6704 was typed as "wigs and other articles of human hair", while Senegal's largest six-digit line in it is
# 670419, articles of synthetic textile materials. Now every heading name is the official HS 2002 name in
# data/clean/hs_names.csv (UN Comtrade's classification list, built by analysis/s3/build_hs_names.py), shortened by
# analysis/s3/common.py short_heading_name, the same function section 3 uses, so both sections print identical names.


def _load_s3_common():
    """Load analysis/s3/common.py under the module name s3_common.

    Both sections' helper modules are called common.py, so `import common` from a section 4 script can only ever be
    this file. Loading by path under a distinct name avoids retyping (or copying) the shortening rule here.
    """
    path = ROOT / "analysis" / "s3" / "common.py"
    spec = importlib.util.spec_from_file_location("s3_common", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_S3_COMMON = _load_s3_common()
# The one shortening rule for HS heading names on the site (documented in analysis/s3/common.py).
short_heading_name = _S3_COMMON.short_heading_name


def hs_names() -> pd.DataFrame:
    """data/clean/hs_names.csv (code, level, name, name_cepii_baci, ...) through section 3's loader, which stops the
    build if the file is missing rather than falling back to anything typed."""
    return _S3_COMMON.hs_names()


def sen_hs6_exports(year: int) -> pd.DataFrame:
    """Senegal's exports by HS6 line in one year, from data/clean/trade_sen_hs6.parquet, codes zero-padded."""
    d = pd.read_parquet(CLEAN / "trade_sen_hs6.parquet")
    d = d[(d["flow"] == "export") & (d["year"] == year)].copy()
    for col, width in (("hs2", 2), ("hs4", 4), ("hs6", 6)):
        d[col] = d[col].astype(str).str.zfill(width)
    return d


class HeadingNamer:
    """Official HS 2002 heading names, shortened with section 3's rule for one year of Senegal's exports.

    Mirrors hs4_label in analysis/s3/structure.py: where a heading name has several parts separated by semicolons, the
    part kept is the one covering the heading's largest six-digit line in Senegal's exports that year, matched on the
    line's CEPII description (so HS 2809 reads "Phosphoric acid", not "Diphosphorus pentaoxide"). A heading with no
    name in data/clean/hs_names.csv is an error, never a blank.
    """

    def __init__(self, year: int):
        names = hs_names()
        heading = names[names["level"] == "4"]
        self.year = int(year)
        self._full = dict(zip(heading["code"], heading["name"]))
        self._hs6_desc = dict(zip(names["code"], names["name_cepii_baci"]))
        self._sen6 = sen_hs6_exports(year)

    def full_name(self, hs4: str) -> str:
        full = self._full.get(str(hs4))
        if not full:
            raise KeyError(f"HS heading {hs4} has no name in data/clean/hs_names.csv (rebuild it with analysis/s3/build_hs_names.py)")
        return full

    def heading_total_kusd(self, hs4: str) -> float:
        """Senegal's exports under the heading that year in the HS6 file (cross-checked against the HS4 file by the caller)."""
        return float(self._sen6.loc[self._sen6["hs4"] == str(hs4), "value_kusd"].sum())

    def lead_line(self, hs4: str) -> tuple[str | None, float | None]:
        """The heading's largest six-digit line that year and its share of the heading in percent (None, None if no exports)."""
        by6 = self._sen6.loc[self._sen6["hs4"] == str(hs4)].groupby("hs6")["value_kusd"].sum()
        if by6.empty:
            return None, None
        return str(by6.idxmax()), 100 * float(by6.max()) / float(by6.sum())

    def hs6_description(self, hs6: str | None) -> str:
        """CEPII BACI's self-contained description of a six-digit line (data/clean/hs_names.csv name_cepii_baci)."""
        return self._hs6_desc.get(str(hs6), "") if hs6 else ""

    def short_name(self, hs4: str) -> str:
        """The official name shortened by section 3's rule (what the 'Official HS 2002 name' columns print)."""
        lead, _ = self.lead_line(hs4)
        return short_heading_name(self.full_name(hs4), self.hs6_description(lead) or None)

    def plain_name(self, hs4: str) -> str:
        """The plain short name for the page and the chart labels (HS4_SHORT_NAMES), checked against this year's data."""
        name = HS4_SHORT_NAMES.get(str(hs4))
        if name is None:
            raise KeyError(f"HS {hs4} has no plain short name in HS4_SHORT_NAMES (analysis/s4/common.py): add one, it is checked against the data")
        lead, _ = self.lead_line(hs4)
        check_plain_name(str(hs4), name, self.full_name(hs4), self.hs6_description(lead))
        return name

    def line_share_of_heading(self, hs4: str, hs6: str) -> float:
        """One six-digit line's share of the heading in Senegal's exports that year, in percent (0 if absent)."""
        by6 = self._sen6.loc[self._sen6["hs4"] == str(hs4)].groupby("hs6")["value_kusd"].sum()
        return 100 * float(by6.get(str(hs6), 0.0)) / float(by6.sum()) if len(by6) else 0.0

    def heading_share_of_chapter(self, hs4: str) -> float:
        """The heading's share of its chapter in Senegal's exports that year, in percent."""
        chap = self._sen6.loc[self._sen6["hs2"] == str(hs4)[:2]]
        return 100 * float(chap.loc[chap["hs4"] == str(hs4), "value_kusd"].sum()) / float(chap["value_kusd"].sum())

    def largest_heading_of_chapter(self, hs2: str) -> str:
        """The chapter's largest four-digit heading in Senegal's exports that year."""
        by4 = self._sen6.loc[self._sen6["hs2"] == str(hs2)].groupby("hs4")["value_kusd"].sum()
        if by4.empty:
            raise ValueError(f"Senegal has no HS {hs2} exports in {self.year}")
        return str(by4.idxmax())


def chapter_official_name(hs2: str) -> str:
    """The official HS 2002 chapter name from data/clean/hs_names.csv, its semicolons written as commas (site text
    carries no semicolons)."""
    names = hs_names()
    row = names[(names["level"] == "2") & (names["code"] == str(hs2))]
    if len(row) != 1:
        raise KeyError(f"chapter {hs2} has {len(row)} rows in data/clean/hs_names.csv, expected one")
    return str(row["name"].iloc[0]).strip().rstrip(".").replace("; ", ", ").replace(";", ",")


HUMAN_HAIR_HS6 = "670420"  # the one six-digit line of heading 6704 that is of human hair (checked against its description)


def hairpieces_sentence(year: int, level: str = "chapter") -> str:
    """The note sentence behind the label "hairpieces" (DF8): the official names of chapter 67 and heading 6704 and
    the shares in Senegal's exports that year that make hairpieces the honest plain word.

    level "chapter" quotes both official names (for charts that print the chapter label), "heading" quotes the
    heading's (for the HS 4 tables). Stops the build if the data no longer back the word: heading 6704 must be the
    chapter's largest heading, its largest line must be of synthetic textile materials, and the chapter label in
    SHORT_NAMES must pass check_plain_name against the official chapter name.
    """
    namer = HeadingNamer(year)
    chapter_name = chapter_official_name(HAIRPIECES_HS2)
    check_plain_name(HAIRPIECES_HS2, SHORT_NAMES[HAIRPIECES_HS2], chapter_name, None)
    if namer.largest_heading_of_chapter(HAIRPIECES_HS2) != HAIRPIECES_HS4:
        raise ValueError(f"heading {HAIRPIECES_HS4} is no longer chapter {HAIRPIECES_HS2}'s largest heading in {year}: reword the hairpieces notes")
    heading_name = namer.full_name(HAIRPIECES_HS4).strip().rstrip(".").replace("; ", ", ").replace(";", ",")
    lead6, line_share = namer.lead_line(HAIRPIECES_HS4)
    desc = namer.hs6_description(lead6)
    if "synthetic" not in desc.lower() or ":" not in desc:
        raise ValueError(f"line {lead6} ({desc!r}) is not described as synthetic: reword the hairpieces notes")
    material = desc.split(":")[-1].strip()  # "of synthetic textile materials"
    human_desc = namer.hs6_description(HUMAN_HAIR_HS6).lower()
    if "human hair" not in human_desc:
        raise ValueError(f"line {HUMAN_HAIR_HS6} is not the human hair line ({human_desc!r})")
    human_share = namer.line_share_of_heading(HAIRPIECES_HS4, HUMAN_HAIR_HS6)
    heading_share = namer.heading_share_of_chapter(HAIRPIECES_HS4)
    lines_txt = (
        f"{line_share:.0f}% of the heading is line {lead6}, {material}, and {human_share:.1f}% of it is articles of human hair "
        f"(line {HUMAN_HAIR_HS6})."
    )
    if level == "heading":
        return (
            f"Hairpieces is our plain word for heading {HAIRPIECES_HS4}, officially '{heading_name}'. "
            f"In Senegal's {year} exports, {lines_txt}"
        )
    return (
        f"Hairpieces is our plain word for HS {HAIRPIECES_HS2}, officially '{chapter_name}'. In Senegal's {year} exports, "
        f"{heading_share:.0f}% of the chapter is heading {HAIRPIECES_HS4}, officially '{heading_name}', {lines_txt}"
    )


def plain_label_notes(labels: Iterable[str], year: int) -> str:
    """The note text owed by plain labels (DF8): the hairpieces sentence, with a leading space, when a chapter 67 or
    heading 6704 label is among `labels`, else an empty string. Heading labels get the heading-level sentence."""
    labels = [str(x) for x in labels]
    if any(x.startswith(f"HS {HAIRPIECES_HS4} ") for x in labels):
        return " " + hairpieces_sentence(year, level="heading")
    if any(x.startswith(f"HS {HAIRPIECES_HS2} ") for x in labels):
        return " " + hairpieces_sentence(year, level="chapter")
    return ""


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
        "WITS product metadata (HS sector groups), the basis of our broad product groups",
    )


def src_unctad_groups() -> dict:
    return source_from_manifest(
        "data/raw/unctadstat_t12/T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf",
        "UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split",
    )


def src_hs_names() -> dict:
    """The UN Comtrade HS 2002 classification list behind data/clean/hs_names.csv (the same source entry section 3 cites)."""
    return source_from_manifest(
        "data/raw/comtrade/T1.2_comtrade_reference_H2.json",
        "UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names)",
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


def src_first_oil() -> dict:
    return source_from_manifest(
        FIRST_OIL_FILE,
        "BCEAO, Balance des paiements et position extérieure globale du Sénégal 2024 (date of first oil at Sangomar)",
    )


def src_lpi(code: str, label: str) -> dict:
    """Manifest row for a Logistics Performance Index indicator, as section 2 cites it (analysis/s2/common.py).

    Scores come from the World Bank API source 66 JSON (the file the clean step uses). Official ranks have no JSON,
    only the CSV folder. The WDI copy of the scores is in the manifest too but marked not used, so the JSON is tried
    first and the folder only when no JSON row exists.
    """
    json_path = f"data/raw/lpi/{code}_source66.json"
    folder = f"data/raw/lpi/{code}/"
    rows = _manifest_rows()
    hit = next((r for r in rows if r["file"] == json_path), None) or next((r for r in rows if r["file"].startswith(folder)), None)
    if hit is None:
        raise KeyError(f"no LPI manifest row for {code}")
    return {"name": f"World Bank Logistics Performance Index, {code} ({label})", "url": hit["url"], "retrieved": hit["retrieved"]}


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


NOTE_MAX_CHARS = 1500  # Gate 3 (G3.18): no chart note over 1,500 characters
TAKEAWAY_MAX_CHARS = 600  # and no takeaway over 600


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
    for k, limit in (("note", NOTE_MAX_CHARS), ("takeaway", TAKEAWAY_MAX_CHARS)):
        if len(chart[k]) > limit:
            raise ValueError(f"chart {chart['id']} {k} is {len(chart[k])} characters, over the {limit} limit")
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
