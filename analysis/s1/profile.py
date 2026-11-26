"""Section 1, row 1.1: Senegal at a glance.

Builds:
  charts/s1-facts-table.json      geography, population, languages, political system and capital, plus a
                                  few trade basics (currency, blocs, income group, WTO membership)
  analysis/s1/facts/profile.json  every fact and number the takeaways quote

Inputs (data/clean/ and config/ only):
  t16_sen_longrun_wdi.csv   Senegal's WDI area, population and urban share (T1.6)
  macro_social.csv          WDI population of every economy (T1.1), for the population ranks
  t16_brief_evidence.csv    the quote behind each claim id of research/profile-brief.md. T1.6's script
                            matched every quote to its saved raw file.
  t16_timeline_events.csv   the date of the euro peg (event E10)
  regions.csv               capital, region and income group (World Bank country metadata)
  config/peers.json         bloc membership and WAEMU's integration stage (verified by T1.5)

Rules applied here:
  - Text facts come only from the brief's approved citations. Each one is checked against its quote and
    the script stops if a phrase is missing, so the table cannot drift away from its sources.
  - Every number is computed from WDI or read out of a quote by a pattern. None is typed.
  - G1.10, kept strict at Gate 2 (D9): the table names the president and says nothing more about
    elections. The political system row says what the system is (a republic, its constitution, who holds
    executive power) but gives no rules for electing the president (vote, term, term limit, the 2016
    referendum) and no election date, and there is no Prime Minister's name, vote share, seat or party.
    check_site_text in common.py enforces it on every row, the note and the takeaway.
  - Gate 2, D11: reader-facing text says things in plain words, never with internal ids (G1.x, T1.x).
    The brief's claim ids (C24) count as internal ids, so the Source column names each document in plain words
    and nothing more. The claim ids behind each row are kept in facts/profile.json (claims_by_row), which the app
    never loads: row -> source code and claim id -> its quote in t16_brief_evidence.csv -> the saved raw file.
  - No source here is an official text under G1.9, so nothing is pending clearance. A check enforces it.
Run: .venv/bin/python analysis/s1/profile.py
"""
from __future__ import annotations

import datetime
import re

import pandas as pd

from common import (CLEAN, FOCUS, check_site_text, fmt, manifest_row, peers, rank_of, regions,
                    regions_source, wdi_source, wdi_t16_source, write_chart, write_facts)

SCRIPT = "analysis/s1/profile.py"

# The only source codes of the brief this table may cite. All are on the Approved list in SOURCES.md
# (World Bank, WDI, WTO, BCEAO). Any other code stops the script. A document's year is read from its
# source name in t16_brief_evidence.csv (for example "(14 Sep 2017)"), never typed here.
APPROVED_CODES = {
    "WDI-META": "World Bank country metadata",
    "WB-CPF20": "World Bank Country Partnership Framework",
    "WB-OV": "World Bank country overview",
    "WTO-TPR03": "WTO Trade Policy Review",
    "WTO-TPR17": "WTO Trade Policy Review",
    "WTO-MEM": "WTO member page",
    "BCEAO-CFA": "BCEAO history of the CFA franc",
}


# ----------------------------------------------------------------------------
# Claims from the brief, checked against their quotes
# ----------------------------------------------------------------------------

class Claims:
    """Quotes behind the brief's claim ids. need() checks phrases, grab() reads numbers and dates."""

    def __init__(self) -> None:
        self.ev = pd.read_csv(CLEAN / "t16_brief_evidence.csv", dtype=str, keep_default_na=False)
        self.used_files: dict[str, str] = {}  # raw file -> source code, in order of first use
        names = self.ev.drop_duplicates("source_code").set_index("source_code")["source_name"]
        self.source_year = {code: doc_year(name) for code, name in names.items()}

    def label(self, code: str) -> str:
        """Short source name plus the document's year when its source name gives one."""
        y = self.source_year.get(code)
        return f"{APPROVED_CODES[code]} ({y})" if y else APPROVED_CODES[code]

    @staticmethod
    def by_code(cites: list[tuple[str, str]]) -> dict[str, list[str]]:
        """Claim ids grouped by source code, both in order of first use."""
        by_code: dict[str, list[str]] = {}
        for code, cid in cites:
            ids = by_code.setdefault(code, [])
            if cid not in ids:
                ids.append(cid)
        return by_code

    def cell(self, cites: list[tuple[str, str]], computed: str | None = None) -> str:
        """'World Bank WDI (SP.URB.TOTL.IN.ZS), World Bank country overview'. Plain source names, no claim ids (D11).

        The ids go to claim_links(). Two sources in one cell must not share a name, or the reader could not tell
        the documents apart.
        """
        parts = [self.label(c) for c in self.by_code(cites)]
        if len(set(parts)) < len(parts):
            raise ValueError(f"two sources in one Source cell have the same name {parts}, name them apart in "
                             f"APPROVED_CODES")
        if computed:
            parts.insert(0, computed)
        return ", ".join(parts)

    def claim_links(self, cites: list[tuple[str, str]]) -> list[dict]:
        """The claim ids behind one row, by source, for facts/profile.json (not shown on the site)."""
        return [{"source_code": code, "source": self.label(code), "claim_ids": ids}
                for code, ids in self.by_code(cites).items()]

    def _rows(self, cid: str, code: str | None) -> pd.DataFrame:
        r = self.ev[self.ev["claim_id"] == cid]
        if code is not None:
            r = r[r["source_code"] == code]
        if r.empty:
            raise KeyError(f"claim {cid} ({code}) is not in t16_brief_evidence.csv")
        return r

    def _mark(self, cid: str, r: pd.DataFrame) -> list[tuple[str, str]]:
        cites = []
        for _, row in r.iterrows():
            if row["check"] != "quote present in raw file":
                raise ValueError(f"claim {cid} failed T1.6's quote check: {row['check']}")
            if row["source_code"] not in APPROVED_CODES:
                raise ValueError(f"claim {cid} rests on {row['source_code']}, which this table may not cite")
            self.used_files.setdefault(row["raw_file"], row["source_code"])
            if (row["source_code"], cid) not in cites:
                cites.append((row["source_code"], cid))
        return cites

    def need(self, cid: str, *phrases: str, code: str | None = None) -> list[tuple[str, str]]:
        """Each phrase must appear (any case) in one of the claim's quotes."""
        r = self._rows(cid, code)
        hits = []
        for p in phrases:
            m = r[r["quote"].str.lower().str.contains(p.lower(), regex=False)]
            if m.empty:
                raise ValueError(f"claim {cid}: no quote contains {p!r}")
            hits.append(m.iloc[[0]])
        return self._mark(cid, pd.concat(hits).drop_duplicates())

    def grab(self, cid: str, pattern: str, code: str | None = None) -> tuple[re.Match, list[tuple[str, str]]]:
        """Read a number or a date out of the claim's quote."""
        r = self._rows(cid, code)
        for i in range(len(r)):
            m = re.search(pattern, r.iloc[i]["quote"])
            if m:
                return m, self._mark(cid, r.iloc[[i]])
        raise ValueError(f"claim {cid}: no quote matches {pattern!r}")


def doc_year(source_name: str) -> str | None:
    """'... (Feb 2020)', '... (14 Sep 2017)' or '... (2003)' -> the year. '(undated)' -> None."""
    m = re.search(r"\((?:[^()]*\s)?(\d{4})\)\s*$", source_name)
    return m.group(1) if m else None


def full_date(iso: str) -> str:
    """'1999-01-01' -> '1 January 1999'."""
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B')} {d.year}"


# ----------------------------------------------------------------------------
# Numbers from WDI
# ----------------------------------------------------------------------------

def wdi_facts() -> dict:
    lr = pd.read_csv(CLEAN / "t16_sen_longrun_wdi.csv")
    lr = lr[lr["iso3"] == FOCUS].set_index("year").sort_index()

    def latest(col: str) -> tuple[int, float]:
        s = lr[col].dropna()
        return int(s.index.max()), float(s.iloc[-1])

    def first(col: str) -> tuple[int, float]:
        s = lr[col].dropna()
        return int(s.index.min()), float(s.iloc[0])

    area_year, surface = latest("surface_area_km2")
    land_year, land = latest("land_area_km2")
    if land_year != area_year:
        raise ValueError(f"surface area ends in {area_year} but land area in {land_year}")
    pop_year, pop = latest("population")
    pop_y0, pop0 = first("population")
    urb_year, urb = latest("urban_pop_pct")
    urb_y0, urb0 = first("urban_pop_pct")
    pop_area_year = float(lr.loc[area_year, "population"])
    return {
        "area_year": area_year, "surface_km2": surface, "land_km2": land,
        "pop_year": pop_year, "pop": pop, "pop_first_year": pop_y0, "pop_first": pop0,
        "pop_multiple": pop / pop0,
        "density_year": area_year, "pop_density_year": pop_area_year,
        "density_per_km2_land": pop_area_year / land,
        "urban_year": urb_year, "urban_pct": urb, "urban_first_year": urb_y0, "urban_first_pct": urb0,
        "_pop_series": {int(y): float(v) for y, v in lr["population"].dropna().items()},
    }


def population_ranks(pop_t16: dict[int, float]) -> dict:
    """Senegal's population rank (1 = largest) among World Bank economies and in Sub-Saharan Africa."""
    so = pd.read_csv(CLEAN / "macro_social.csv")
    p = so[so["indicator_code"] == "SP.POP.TOTL"].dropna(subset=["value"])
    year = int(p.loc[p["iso3"] == FOCUS, "year"].max())
    vals = p[p["year"] == year].set_index("iso3")["value"]
    # T1.1's all-economy pull and T1.6's Senegal pull are the same WDI release, so they must agree.
    gap = abs(float(vals[FOCUS]) - pop_t16[year])
    if gap > 0.5:
        raise ValueError(f"macro_social.csv and t16_sen_longrun_wdi.csv disagree on Senegal's {year} population")
    r = rank_of(vals, FOCUS, higher_is_better=True)
    return {"year": year, "check_gap_vs_t16": gap, **r}


# ----------------------------------------------------------------------------
# The table
# ----------------------------------------------------------------------------

def build() -> dict:
    cl = Claims()
    w = wdi_facts()
    pr = population_ranks(w.pop("_pop_series"))
    reg = regions().set_index("iso3")
    capital = str(reg.loc[FOCUS, "capital_city"])
    income_group = str(reg.loc[FOCUS, "income_group"])
    region = str(reg.loc[FOCUS, "region"])
    p = peers()
    blocs = list(p["countries"][FOCUS]["blocs"])
    waemu = p["bloc_facts"]["WAEMU"]
    waemu_n = len(waemu["members"])
    waemu_stage = re.sub(r"\s*\([^)]*\)\s*$", "", waemu["integration_stage"]).strip()
    events = pd.read_csv(CLEAN / "t16_timeline_events.csv", dtype=str, keep_default_na=False)
    peg_date = events.loc[events["event_id"] == "E10", "date"].iloc[0]

    rows: list[list[str]] = []
    claims_by_row: list[dict] = []
    facts: dict = {"wdi": w, "population_rank": pr, "capital": capital, "income_group": income_group,
                   "region": region, "blocs": blocs, "waemu_members": waemu_n}

    def add(item: str, fact: str, cites: list[tuple[str, str]], computed: str | None = None) -> None:
        rows.append([item, fact, cl.cell(cites, computed)])
        claims_by_row.append({"item": item, "cites": cl.claim_links(cites)})

    # Capital (World Bank metadata, checked against the brief's quote C24)
    cites = cl.need("C24", f'"capitalCity":"{capital}"')
    add("Capital", capital, cites)

    # Location and climate
    cites = cl.need("C01", "Atlantic Ocean", "westernmost point of Africa and the Sahel")
    cites += cl.need("C09", "close to European and North American markets",
                     "gateway for landlocked countries in West Africa")
    cites += cl.need("C02", "tropical and dry climate")
    add("Location",
        "On the Atlantic Ocean at the westernmost point of Africa and of the Sahel. Its position puts it close "
        "to European and North American markets and makes it a gateway for landlocked countries in West Africa. "
        "The climate is tropical and dry.", cites)

    # Borders
    cites = cl.need("C02", "Mauritania", "Mali", "Guinea", "The Gambia", "Guinea-Bissau")
    cites += cl.need("C03", "enclave", "Gambia River")
    cites += cl.need("C04", "maritime border", "Cabo Verde")
    add("Borders",
        "Land borders with Mauritania, Mali, Guinea, Guinea-Bissau and The Gambia. The Gambia forms an enclave "
        "along the Gambia River. Senegal also shares a sea border with Cabo Verde.", cites)

    # Coastline and sea
    m, cites = cl.grab("C05", r"has ([\d,]+) kilometres of coastline")
    coast_km = m.group(1)
    m2, cites2 = cl.grab("C05", r"exclusive economic zone \(EEZ\) covers ([\d,]+) km2")
    eez_km2 = m2.group(1)
    facts.update({"coast_km": coast_km, "eez_km2": eez_km2})
    add("Coast", f"{coast_km} km of Atlantic coastline and an exclusive economic zone of {eez_km2} km2.",
        cites + cites2)

    # Area (WDI)
    add("Area", f"{fmt(w['surface_km2'], 0)} km2 in total, of which {fmt(w['land_km2'], 0)} km2 is land "
        f"({w['area_year']}).", [], "World Bank WDI (AG.SRF.TOTL.K2, AG.LND.TOTL.K2)")

    # Population (WDI) and its ranks
    add("Population",
        f"{fmt(w['pop'] / 1e6, 1)} million ({w['pop_year']}), {fmt(w['pop_multiple'], 1)} times the "
        f"{fmt(w['pop_first'] / 1e6, 1)} million of {w['pop_first_year']}. By population it ranks "
        f"{pr['regional']} of {pr['regional_n']} in Sub-Saharan Africa and {pr['global']} of {pr['global_n']} "
        f"worldwide ({pr['year']}, 1 = largest).", [], "World Bank WDI (SP.POP.TOTL)")

    add("Population density",
        f"{fmt(w['density_per_km2_land'], 0)} people per km2 of land ({w['density_year']}).", [],
        "World Bank WDI (SP.POP.TOTL, AG.LND.TOTL.K2), computed")

    # Where people live (WDI and the World Bank country page)
    m, cites = cl.grab("C11", rf"population of ([\d,]+) people, nearly a quarter of whom live in the {capital} "
                              r"region \(which accounts for only ([\d.]+)% of the country's territory\)")
    page_pop, capital_region_share = m.group(1), m.group(2)
    facts.update({"wb_page_population": page_pop, "capital_region_territory_pct": capital_region_share})
    add("Where people live",
        f"{fmt(w['urban_pct'], 1)}% live in towns and cities ({w['urban_year']}), up from "
        f"{fmt(w['urban_first_pct'], 1)}% in {w['urban_first_year']}. Nearly a quarter of the population lives in "
        f"the {capital} region, which covers only {capital_region_share}% of the territory.",
        cites, "World Bank WDI (SP.URB.TOTL.IN.ZS)")

    # Languages
    cites = cl.need("C15", "use French as their official language", "state bureaucracy", "education system",
                    "Wolof language remains the dominant form of verbal communication")
    add("Official language",
        "French, used by the state and the school system. Wolof is the language most people speak day to day.",
        cites)

    # Political system: what the system is, in the approved sources' words. G1.10 is strict (Gate 2, D9),
    # so C17's quotes on how the president is elected (vote, term, term limit) and C18's 2016 referendum
    # are not used.
    m, cites = cl.grab("C16", r"Constitution of the Republic of Senegal was adopted in (\w+) (\d{4})")
    const_month, const_year = m.group(1), m.group(2)
    cites += cl.need("C17", "Executive power is vested in the President of the Republic",
                     "Government, led by a Prime Minister")
    m, c21 = cl.grab("C21", r"never experienced a military coup.*multi-party democracy in (\d{4})")
    multiparty_year = m.group(1)
    c21_year = cl.source_year[c21[0][0]]
    if not c21_year:
        raise ValueError("the source of claim C21 has no year in its name, rewrite the political system row")
    facts.update({"constitution": f"{const_month} {const_year}",
                  "multiparty_year": multiparty_year, "no_coup_source_year": c21_year})
    add("Political system",
        f"A republic under the constitution of {const_month} {const_year}. Executive power lies with the "
        f"President and a government led by a Prime Minister. The World Bank noted in {c21_year} that Senegal "
        f"has never had a military coup and has had multi-party democracy since {multiparty_year}.",
        cites + c21)

    # President: the name and nothing more (G1.10, strict since Gate 2, D9). The World Bank quote also
    # gives the election date, which this pattern does not read.
    m, cites = cl.grab("C27", r"President (Bassirou Diomaye)(?: \w+)? (Faye)\b", code="WB-OV")
    president = f"{m.group(1)} {m.group(2)}"
    facts.update({"president": president})
    add("President", president, cites)

    # Currency and monetary policy
    m, cites = cl.grab("C49", r"(\d+),(\d+) FCFA = 1 euro")
    peg_rate = f"{m.group(1)}.{m.group(2)}"
    m_year, c49 = cl.grab("C49", r"1er janvier (\d{4})")
    if m_year.group(1) != peg_date[:4]:
        raise ValueError(f"the euro peg year in the BCEAO quote ({m_year.group(1)}) differs from event E10 ({peg_date})")
    cites += c49
    cites += cl.need("C23", "monetary and foreign exchange policies are set by the Central Bank of West African "
                            "States (BCEAO)", code="WTO-TPR17")
    cites += cl.need("C23", f"siège est fixé à {capital}", code="BCEAO-CFA")
    facts.update({"peg_rate": peg_rate, "peg_date": peg_date})
    add("Currency",
        f"CFA franc, fixed at {peg_rate} francs per euro since {full_date(peg_date)}. Monetary and exchange rate "
        f"policy is set by the regional central bank, the BCEAO, which is based in {capital}.", cites)

    # Regional blocs (config/peers.json, checked against the brief's quotes)
    if blocs != ["WAEMU", "ECOWAS"]:
        raise ValueError(f"config/peers.json lists Senegal's blocs as {blocs}, rewrite the blocs row")
    cites = cl.need("C23", "West African Economic and Monetary Union (WAEMU)",
                    "Economic Community of West African States (ECOWAS)", code="WTO-TPR17")
    m, c23 = cl.grab("C23", r"le Bénin, (.*) qui constituent l'Union Economique et Monétaire Ouest Africaine",
                     code="BCEAO-CFA")
    listed = 1 + len(re.split(r",\s*|\s+et\s+", m.group(1).strip().rstrip(",")))
    if listed != waemu_n:
        raise ValueError(f"BCEAO's quote lists {listed} WAEMU members but config/peers.json has {waemu_n}")
    add("Regional blocs", f"WAEMU, a {waemu_stage} of {waemu_n} countries, and ECOWAS.", cites + c23)

    # Income group and region (World Bank metadata, checked against C24)
    cites = cl.need("C24", income_group)
    add("Income group", f"{income_group} (current World Bank classification), in the World Bank's {region} region.",
        cites)

    # WTO
    m, cites = cl.grab("C48", r"WTO member since (\d{1,2} \w+ \d{4}) and a member of GATT since (\d{1,2} \w+ \d{4})")
    wto_since, gatt_since = m.group(1), m.group(2)
    facts.update({"wto_since": wto_since, "gatt_since": gatt_since})
    add("WTO membership", f"Member since {wto_since}, and of the GATT since {gatt_since}.", cites)

    # Source conflicts for the note (read out of quotes, never typed)
    m, _ = cl.grab("C06", r"area of ([\d,]+) km", code="WTO-TPR17")
    facts["wto_area_km2"] = m.group(1)
    facts["wto_area_year"] = cl.source_year["WTO-TPR17"]

    # The note says bloc membership in config/peers.json was checked against BCEAO and the WTO's
    # regional trade agreements database. Check that peers.json still says so.
    verified = str(p["countries"][FOCUS].get("verified", ""))
    if not ("BCEAO" in verified and "WTO RTA" in verified):
        raise ValueError(f"config/peers.json no longer cites BCEAO and the WTO RTA database for Senegal's "
                         f"blocs ({verified!r}), rewrite the s1-facts-table note")

    # G1.10 guard (strict since Gate 2, D9): no election details in any row. write_chart checks it again.
    for r in rows:
        check_site_text(" ".join(r), f"s1-facts-table row {r[0]!r}")
    facts["rows"] = {r[0]: r[1] for r in rows}
    facts["table_rows"] = rows
    # The claim behind each row, kept out of the chart (D11). The Source column no longer prints the ids, so the
    # count of claims comes from here, not from the cell text.
    facts["claims_by_row"] = claims_by_row
    facts["claims_used"] = sorted({cid for r in claims_by_row for c in r["cites"] for cid in c["claim_ids"]})
    facts["raw_files_used"] = list(cl.used_files)
    return facts


def chart(facts: dict) -> None:
    w, pr, capital = facts["wdi"], facts["population_rank"], facts["capital"]
    if w["urban_pct"] <= 50:
        raise ValueError("the urban share is no longer above half, rewrite the s1-facts-table takeaway")
    takeaway = (
        f"Senegal is a republic of {fmt(w['pop'] / 1e6, 1)} million people ({w['pop_year']}) on the Atlantic at "
        f"Africa's westernmost point, with {capital} as its capital and French as its official language. Its "
        f"population is {fmt(w['pop_multiple'], 1)} times its {w['pop_first_year']} size, and more than half of "
        f"its people now live in towns and cities."
    )
    note = (
        "Text facts come only from approved sources cited in research/profile-brief.md. "
        "analysis/s1/profile.py checks each one against its quote in t16_brief_evidence.csv, and the profile "
        "data script (scripts/t16_profile_data.py) matched every quote to the saved source file. Numbers are "
        "computed from WDI or read out of those quotes. Capital, region and income group come from the World "
        "Bank country metadata in regions.csv, and bloc membership matches config/peers.json, where it was "
        "checked against BCEAO and the WTO's regional trade agreements database. Population "
        f"ranks: 1 = largest, among the {pr['global_n']} World Bank economies with a {pr['year']} value "
        f"(aggregates dropped), and the {pr['regional_n']} Sub-Saharan economies. Density = {w['density_year']} "
        f"population divided by {w['density_year']} land area. Sources differ. The World Bank country page gives "
        f"{facts['wb_page_population']} people without a year, against WDI's {fmt(w['pop'], 0)} for "
        f"{w['pop_year']}. The WTO's {facts['wto_area_year']} review gives an area of {facts['wto_area_km2']} km2, "
        f"against WDI's {fmt(w['surface_km2'], 0)}. Senegal's latest census (ANSD) is not in our clean data, so "
        "WDI's estimate is used."
    )
    sources = [wdi_t16_source("SP.POP.TOTL"), wdi_t16_source("AG.SRF.TOTL.K2"),
               wdi_t16_source("AG.LND.TOTL.K2"), wdi_t16_source("SP.URB.TOTL.IN.ZS"),
               wdi_source("SP.POP.TOTL"), regions_source()]
    for raw in facts["raw_files_used"]:
        mr = manifest_row(raw)
        sources.append({"name": mr["source"], "url": mr["url"], "retrieved": mr["retrieved"]})
    seen, unique = set(), []
    for s in sources:
        if (s["name"], s["url"]) not in seen:
            seen.add((s["name"], s["url"]))
            unique.append(s)
    write_chart({
        "id": "s1-facts-table",
        "title": "Senegal at a glance",
        "type": "table",
        "units": "as stated in each row",
        "data": {"columns": ["Item", "Fact", "Source"], "rows": facts["table_rows"]},
        "sources": unique,
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["1.1"],
        "script": SCRIPT,
    })


def main() -> None:
    facts = build()
    chart(facts)
    write_facts("profile", facts)
    w, pr = facts["wdi"], facts["population_rank"]
    print("profile.py: wrote charts/s1-facts-table.json and facts/profile.json")
    print(f"  area {w['surface_km2']:.0f} km2, land {w['land_km2']:.0f} ({w['area_year']}); population "
          f"{w['pop']:.0f} ({w['pop_year']}), x{w['pop_multiple']:.2f} since {w['pop_first_year']}; density "
          f"{w['density_per_km2_land']:.1f}; urban {w['urban_pct']:.1f}% ({w['urban_year']})")
    print(f"  population rank {pr['year']}: {pr['global']} of {pr['global_n']}, SSA {pr['regional']} of "
          f"{pr['regional_n']} (gap vs t16 {pr['check_gap_vs_t16']})")
    print(f"  claims used: {facts['claims_used']}")
    for item, fact in facts["rows"].items():
        print(f"  {item}: {fact}")


if __name__ == "__main__":
    main()
