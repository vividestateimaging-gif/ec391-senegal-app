"""Shared helpers for section 6 (foreign direct investment).

Every number on the site comes from data/clean/ through these scripts. Source URLs and retrieved dates
are read from data/MANIFEST.csv, never typed. Every "% of GDP" divides UNCTAD's US dollar figure by
World Bank WDI GDP (Gate 1 decision G1.3). Ranks use 1 = the highest value relative to GDP and always
come with "of N". The rank rule (economies under 1 million people and UNCTAD-named financial centres
left out) lives in exclusions.py.
"""
from __future__ import annotations

import json
import math
import pathlib
import re

import numpy as np
import pandas as pd

import exclusions as ex

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s6"
FACTS_DIR = OUT / "facts"

SECTION = "6"
FOCUS = "SEN"
SSA_CODE = "SSF"
FIRST_YEAR = 2003          # section range starts with the BACI and greenfield series (G1.5)
PRELIM_YEAR = 2025         # every 2025 FDI value is preliminary (G1.4)
LAST_FINAL = PRELIM_YEAR - 1
WINDOW = 10                # length of the multi-year averages
AVG_FINAL = list(range(LAST_FINAL - WINDOW + 1, LAST_FINAL + 1))     # ten final years
AVG_PRELIM = list(range(PRELIM_YEAR - WINDOW + 1, PRELIM_YEAR + 1))  # ten years ending with the preliminary one
EARLY = list(range(FIRST_YEAR, AVG_FINAL[0]))                         # the years before the ten-year window
USD_M = "USD millions, current prices"
SAME_REL = 0.001           # two sources "agree" when they differ by less than 0.1% (rounding)
DIFF_PTS = 0.05            # a % of GDP "differs" when the gap is at least this many percentage points


def same(a: float, b: float) -> bool:
    return abs(a - b) <= SAME_REL * max(abs(a), abs(b))


def same_text() -> str:
    return f"within {SAME_REL * 100:g}%"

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
    """Focus and default peers first, then every other country in config/peers.json."""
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


# World Bank names with a comma would break a list in a sentence, so the text uses these instead.
_DISPLAY = {"HKG": "Hong Kong (China)", "MAC": "Macao (China)", "EGY": "Egypt", "KOR": "South Korea",
            "IRN": "Iran", "COG": "Republic of Congo", "COD": "DR Congo", "SOM": "Somalia", "YEM": "Yemen",
            "VEN": "Venezuela", "BHS": "The Bahamas", "TUR": "Türkiye", "SXM": "Sint Maarten"}
# names that take "the" in a sentence
_THE = {"GBR", "NLD", "USA", "ARE", "PHL", "CAF", "DOM", "SVK", "KGZ", "COM", "MDV", "MHL", "SLB", "SYC",
        "CYM", "VGB", "TCA"}


def standing(rank: int, n: int) -> str:
    """Plain-English position from a rank of N (1 = highest)."""
    share = (rank - 1) / max(n - 1, 1)
    if rank <= 10:
        return "in the top ten"
    if share <= 0.25:
        return "in the top quarter"
    if share < 0.5:
        return "in the upper half"
    if share <= 0.75:
        return "in the lower half"
    return "in the bottom quarter"


def differs_text(years: list[int]) -> str:
    """Sentence on where UNCTAD's own published % of GDP differs from the WDI-basis figure."""
    if years:
        return f"UNCTAD's published % of GDP differs from ours by {DIFF_PTS:g} points or more in {years_text(years)}."
    return f"UNCTAD's published % of GDP is within {DIFF_PTS:g} points of ours in every year."


def names() -> dict[str, str]:
    """Display names: config/peers.json for peer countries, regions.csv otherwise, comma names shortened."""
    r = regions()
    out = dict(zip(r["iso3"], r["country"]))
    out.update(_DISPLAY)
    for iso, d in peers_config().get("countries", {}).items():
        out[iso] = d.get("name", out.get(iso, iso))
    out[SSA_CODE] = peers_config()["regional_aggregate"]["name"]
    return out


def nm(iso: str, cap: bool = False) -> str:
    """Name for use inside a sentence, with 'the' where English needs it."""
    n = names().get(iso, iso)
    if iso in _THE:
        n = ("The " if cap else "the ") + n
    return n


def poss(iso: str, cap: bool = False) -> str:
    """Possessive: 'the United Kingdom's', 'France's'."""
    return nm(iso, cap) + "'s"


def num_word(n: int) -> str:
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    return words[n] if 0 <= n < len(words) else str(n)


def place_text(pos: int, n: int) -> str:
    """1 of 4 -> 'the highest', 2 -> 'the second highest', 4 of 4 -> 'the lowest'."""
    ords = ["", "", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
    if pos == 1:
        return "the highest"
    if pos == n:
        return "the lowest"
    return f"the {ords[pos]} highest" if pos < len(ords) else f"number {pos}"


# ----------------------------------------------------------------------------
# Sources, read from data/MANIFEST.csv
# ----------------------------------------------------------------------------


def manifest() -> pd.DataFrame:
    return pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)


def _row(path: str) -> pd.Series:
    """The manifest row for a file: exact path first, else the first row under a folder prefix."""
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


def src_unctad() -> dict:
    return source("data/raw/unctadstat/US_FdiFlowsStock.csv",
                  "UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars")


def src_wdi(code: str, label: str) -> dict:
    return source(f"data/raw/wdi/{code}/", f"World Bank WDI, {code} ({label})")


def src_gdp() -> dict:
    return src_wdi("NY.GDP.MKTP.CD", "GDP, current US$, the denominator of every % of GDP")


def src_pop() -> dict:
    return src_wdi("SP.POP.TOTL", "population, used for the 1 million people rank rule")


def src_regions() -> dict:
    return source("data/raw/wdi/country_metadata.json",
                  "World Bank API country metadata (regions used for Sub-Saharan Africa ranks)")


def src_bop() -> dict:
    return source("data/raw/imf/imf_bop_di_flows.csv",
                  "IMF Balance of Payments statistics, direct investment flows by instrument (api.imf.org, BOP 21.0.0)")


def src_iip() -> dict:
    return source("data/raw/imf/imf_iip_di_positions.csv",
                  "IMF International Investment Position, direct investment positions by instrument (api.imf.org, IIP 13.0.0)")


def src_dip() -> dict:
    return source("data/raw/imf/imf_dip_SEN_all_indicators.csv",
                  "IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1)")


def src_oecd() -> dict:
    return source("data/raw/oecd_fdi/oecd_fdi_by_counterpart_SEN.csv",
                  "OECD FDI statistics (BMD4), OECD reporters' positions in Senegal")


def src_bceao(year: int, what: str) -> dict:
    return source(f"data/raw/bceao/bceao_bdp_peg_senegal_{year}.pdf",
                  f"BCEAO, Balance des paiements et position exterieure globale du Senegal {year}: {what}")


def src_wir_table(n: str, what: str) -> dict:
    return source(f"data/raw/unctad_wir/wir26_tab{n}.xlsx", f"UNCTAD World Investment Report 2026, annex table {n}: {what}")


def src_wir2019(what: str) -> dict:
    return source(ex.WIR2019, f"UNCTAD World Investment Report 2019: {what}")


def src_wir2026(what: str) -> dict:
    """The full WIR 2026 report, the file section 7 also cites. Pages are its own PDF pages, as for WIR 2019."""
    return source(ex.WIR2026, f"UNCTAD World Investment Report 2026: {what}")


def src_xr() -> dict:
    return src_wdi("PA.NUS.FCRF", "official exchange rate, CFA francs per US dollar, period average")


def src_imf_bfd() -> dict:
    return source("data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json",
                  "IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP net FDI, % of GDP")


def src_wdi_fdi() -> dict:
    return src_wdi("BX.KLT.DINV.CD.WD", "FDI net inflows, BoP, current US$, used only as a cross-check")


# ----------------------------------------------------------------------------
# Data loaders
# ----------------------------------------------------------------------------


def load(file: str, **kw) -> pd.DataFrame:
    return pd.read_csv(CLEAN / file, keep_default_na=False, na_values=[""], **kw)


def wdi(file: str, code: str) -> pd.DataFrame:
    """Rows iso3, columns year, for one WDI indicator."""
    d = load(file)
    d = d.loc[d["indicator_code"] == code, ["iso3", "year", "value"]].dropna(subset=["value"])
    d["year"] = d["year"].astype(int)
    return d.pivot(index="iso3", columns="year", values="value")


def gdp_usd() -> pd.DataFrame:
    return wdi("macro_gdp.csv", "NY.GDP.MKTP.CD")


def population() -> pd.DataFrame:
    return wdi("macro_social.csv", "SP.POP.TOTL")


def xr_lcu_per_usd() -> pd.DataFrame:
    return wdi("macro_prices.csv", "PA.NUS.FCRF")


def unctad() -> pd.DataFrame:
    return load("fdi_flows_stocks.csv", dtype={"unctad_code": str})


def unctad_usd(measure: str) -> pd.DataFrame:
    """UNCTAD US$ millions for one measure (inflow, outflow, inward_stock, outward_stock): rows iso3, columns year."""
    f = unctad()
    f = f[(f["row_type"] == "economy") & (f["measure"] == measure) & (f["unit"] == USD_M)].dropna(subset=["iso3"])
    f = f.dropna(subset=["value"])
    return f.pivot(index="iso3", columns="year", values="value")


def unctad_pct_published(measure: str) -> pd.DataFrame:
    """UNCTAD's own published % of GDP (for the G1.3 footnote only)."""
    f = unctad()
    f = f[(f["row_type"] == "economy") & (f["measure"] == measure) & (f["unit"] == "percent of GDP")].dropna(subset=["iso3"])
    f = f.dropna(subset=["value"])
    return f.pivot(index="iso3", columns="year", values="value")


def pct_of_wdi_gdp(measure: str) -> pd.DataFrame:
    """UNCTAD US$ (millions) over WDI GDP (US$), in percent. Rows iso3, columns year (G1.3)."""
    usd = unctad_usd(measure)
    g = gdp_usd()
    common_i = usd.index.intersection(g.index)
    common_c = usd.columns.intersection(g.columns)
    return (usd.loc[common_i, common_c] * 1e6 / g.loc[common_i, common_c] * 100).astype(float)


def ssa_ratio(measure: str) -> pd.Series:
    """Sub-Saharan Africa: sum of UNCTAD US$ over the sum of WDI GDP, same economies each year, percent."""
    usd = unctad_usd(measure)
    g = gdp_usd()
    out = {}
    for y in sorted(set(usd.columns) & set(g.columns)):
        # sorted: a set's order changes with each process's string hashing, and so would the float sum's last bits
        both = [i for i in sorted(ssa_isos()) if i in usd.index and i in g.index
                and pd.notna(usd.at[i, y]) and pd.notna(g.at[i, y])]
        if both:
            out[int(y)] = float(usd.loc[both, y].sum() * 1e6 / g.loc[both, y].sum() * 100)
    return pd.Series(out)


def former_codes(measure: str, years: list[int]) -> list[dict]:
    """Economies whose figures in some of `years` come from an older UNCTAD economy that the cleaner maps to today's
    code. Today only Sudan: UNCTAD files it up to 2011 as 'Sudan (...2011)' (code 736) and from 2012 as 'Sudan' (729).
    The cleaner maps both to SDN (Gate 3 decision G3.8), so the Sub-Saharan lines include Sudan in 2003-2011.
    One dict per older label: iso3, UNCTAD's label and the first and last year it covers inside `years`."""
    f = unctad()
    f = f[(f["row_type"] == "economy") & (f["measure"] == measure) & (f["unit"] == USD_M) & f["year"].isin(years)]
    f = f.dropna(subset=["iso3", "value"])
    out = []
    for iso, g in f.groupby("iso3"):
        if g["unctad_code"].nunique() < 2:
            continue
        span = g.groupby("economy")["year"].agg(["min", "max"]).sort_values("max")
        for label, r in span.iloc[:-1].iterrows():  # every label but the latest one
            out.append({"iso3": iso, "label": str(label), "years": [int(r["min"]), int(r["max"])]})
    return out


def former_text(measure: str, years: list[int]) -> str:
    """The note sentence for former_codes, or an empty string."""
    return " ".join(f"UNCTAD lists {nm(d['iso3'])} up to {d['years'][1]} as '{d['label']}', counted here as "
                    f"{nm(d['iso3'])}." for d in former_codes(measure, years))


def first_value_year(measure: str, iso3: str) -> int | None:
    """First year with a UNCTAD US dollar value for one economy."""
    u = unctad_usd(measure)
    if iso3 not in u.index:
        return None
    s = u.loc[iso3].dropna()
    return int(s.index.min()) if len(s) else None


def ssa_coverage(measure: str, year: int) -> dict:
    usd = unctad_usd(measure)
    g = gdp_usd()
    both = [i for i in sorted(ssa_isos()) if i in usd.index and i in g.index
            and pd.notna(usd.at[i, year]) and pd.notna(g.at[i, year])]
    return {"n": len(both), "n_region": len(ssa_isos()), "missing": sorted(ssa_isos() - set(both))}


# ----------------------------------------------------------------------------
# Ranks: 1 = highest value, ties share the better rank, N = economies with a value
# ----------------------------------------------------------------------------


def rule_excluded(year: int) -> dict[str, str]:
    """iso3 -> reason, for the rank rule in a given year (population from that year)."""
    pop = population()
    out: dict[str, str] = {}
    if year in pop.columns:
        small = pop[year].dropna()
        for iso in small[small < ex.POP_MIN].index:
            out[iso] = "under 1 million people"
    for iso in ex.financial_centre_isos():
        out.setdefault(iso, "named financial centre or investment hub")
    return out


def rank_frame(values: pd.Series, apply_rule: bool, rule_year: int, higher_is_better: bool = True) -> pd.DataFrame:
    """Global and Sub-Saharan ranks for a Series indexed by iso3. World Bank aggregates are never ranked.

    With apply_rule, economies under 1 million people (in rule_year) and the named financial centres are
    dropped first. Economies without a WDI population figure are kept only when the rule is off.
    """
    v = values.dropna()
    v = v[~v.index.isin(aggregate_isos())]
    v = v[v.index.isin(set(regions()["iso3"]))]
    if apply_rule:
        pop = population()
        has_pop = set(pop.index[pop[rule_year].notna()]) if rule_year in pop.columns else set()
        drop = set(rule_excluded(rule_year))
        v = v[v.index.isin(has_pop) & ~v.index.isin(drop)]
    g = v.rank(ascending=not higher_is_better, method="min").astype(int)
    ssa = ssa_isos()
    vs = v[v.index.isin(ssa)]
    r = vs.rank(ascending=not higher_is_better, method="min").astype(int)
    out = pd.DataFrame({"value": v, "global": g, "global_n": len(v)})
    out["regional"] = r.reindex(out.index)
    out["regional_n"] = len(vs)
    return out


def rank_of(values: pd.Series, iso3: str, apply_rule: bool, rule_year: int) -> dict:
    rf = rank_frame(values, apply_rule, rule_year)
    if iso3 not in rf.index:
        return {"global": None, "global_n": int(len(rf)), "regional": None,
                "regional_n": int(rf["regional_n"].iloc[0]) if len(rf) else 0, "value": None}
    row = rf.loc[iso3]
    reg = row["regional"]
    return {"global": int(row["global"]), "global_n": int(row["global_n"]),
            "regional": None if pd.isna(reg) else int(reg), "regional_n": int(row["regional_n"]),
            "value": float(row["value"])}


def both_ranks(values: pd.Series, iso3: str, rule_year: int) -> dict:
    """The rule ranks (headline) and the all-economies ranks (sensitivity), plus who sits above Senegal."""
    rule = rank_of(values, iso3, True, rule_year)
    allr = rank_of(values, iso3, False, rule_year)
    rf = rank_frame(values, True, rule_year)
    above = []
    if iso3 in rf.index:
        above = rf[rf["value"] > rf.loc[iso3, "value"]].sort_values("value", ascending=False).index.tolist()
    rfa = rank_frame(values, False, rule_year)
    above_all = []
    if iso3 in rfa.index:
        above_all = rfa[rfa["value"] > rfa.loc[iso3, "value"]].sort_values("value", ascending=False).index.tolist()
    dropped = [i for i in above_all if i not in above]
    ssa = ssa_isos()
    keep = 12  # lists are for the text, which only names a few
    return {"rule": rule, "all": allr,
            "above_rule": above[:keep], "n_above_rule": len(above),
            "above_rule_ssa": [i for i in above if i in ssa][:keep],
            "dropped_above": dropped[:keep], "n_dropped_above": len(dropped)}


def of(rank: int | None, n: int) -> str:
    return "not ranked" if rank is None else f"{rank} of {n}"


def rank_text(r: dict) -> str:
    return f"{of(r['global'], r['global_n'])} worldwide and {of(r['regional'], r['regional_n'])} in Sub-Saharan Africa"


def pop_min_text() -> str:
    m = ex.POP_MIN / 1e6
    return f"{fmt(m, 0)} million" if m == int(m) else f"{fmt(m)} million"


def rule_text() -> str:
    return (f"Ranks: 1 = the highest value relative to GDP. Economies with fewer than {pop_min_text()} people "
            f"(WDI population) and the {len(ex.FINANCIAL_CENTRES)} financial centres and investment hubs that UNCTAD "
            "names in its World Investment Report are left out (listed with sources in the rank rule table). "
            "World Bank aggregates are never ranked.")


# ----------------------------------------------------------------------------
# Chart and facts writers
# ----------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
TEXT_FIELDS = ["title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"]


# Internal ids and process words (G1.3, T2.7, D7, Gate 2, Wave 1 ...) never reach reader-facing text. Plain words
# instead (DECISIONS.md, Gate 2 D11). The same set as analysis/s7/common.py: every id of scripts/find_internal_ids.py,
# including the checklist's extra rows (X1, X2) and two-digit Gate or Wave numbers, plus lowercase gate/wave and the
# process words. The pending_clearance field is meant to hold ids, so the chart walk skips it, and checklist ids are
# allowed inside rubric_rows, as in the finder. test_plain_words.py checks the pattern against the finder's.
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D\d{1,2}|D-ANSD|X\d+|F-\d{8}-\d+|[Gg]ate \d+|[Ww]ave \d+"
                         r"|[Oo]rchestrator|DECISIONS\.md)\b")
CHECKLIST_ROW = re.compile(r"X\d+")


def check_text(s: str, where: str) -> None:
    """Site text rules: no em or en dashes, no semicolons, no internal ids or process words."""
    if "—" in s or "–" in s:
        raise ValueError(f"{where}: em or en dash in {s!r}")
    if ";" in s:
        raise ValueError(f"{where}: semicolon in {s!r}")
    hit = INTERNAL_ID.search(s)
    if hit:
        raise ValueError(f"{where}: internal id or process word {hit.group(0)!r} in {s!r}. Say it in plain words.")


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
    """Stop the build if any chart string outside pending_clearance names an internal id or a process word."""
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
    if not chart["id"].startswith("s6-"):
        raise ValueError(f"chart id {chart['id']} must start with s6-")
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
    check_internal_ids(chart)
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter"}:
        for s in chart["data"]["series"]:
            if s.get("country", True) and not s.get("iso3"):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} lacks iso3")
            s.pop("country", None)
            if len(s["x"]) != len(s["y"]):
                raise ValueError(f"chart {chart['id']} series {s.get('name')} x and y differ in length")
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


def bn(x_millions, nd: int = 1) -> str:
    """US$ millions as 'N.N billion' text."""
    return fmt(float(x_millions) / 1000, nd)


def xy(values: pd.Series, years: list[int]) -> tuple[list, list]:
    """x and y lists for one country over the given years (None where missing)."""
    ys = []
    for y in years:
        v = values.get(y, np.nan)
        ys.append(None if pd.isna(v) else float(v))
    return list(years), ys


def econ_series(name: str, iso3: str, values: pd.Series, years: list[int]) -> dict:
    """One economy's line over every year, the preliminary year included (G1.4). Charts that use it set
    "preliminary_x": [PRELIM_YEAR], so the app draws that year's point lighter (a pale dotted segment and an open
    marker, "(preliminary)" in the tooltip, a key line under the chart) inside the economy's own legend entry. Every
    economy and the regional aggregate get the same treatment, so no 2025 point looks final.

    Until 2026-11-30 each economy had a second series for its 2025 segment, which gave the legend a second
    "<name>, 2025 preliminary" entry per economy (nine entries on s6-inflows-gdp). Gate 3 decision G3.18 asked for one
    legend entry per country (F-20261129-8)."""
    x, y = xy(values, years)
    return {"name": name, "iso3": iso3, "x": x, "y": y}


def prelim_text() -> str:
    """The sentence every chart with preliminary_x uses for the preliminary year."""
    return f"{PRELIM_YEAR} values are preliminary for every economy, so each line's {PRELIM_YEAR} segment is drawn lighter."


def cite(key: str) -> str:
    """'BCEAO 2020 report, PDF p.16' or 'UNCTAD WIR 2019, PDF p.44' for a key in citations.py."""
    import citations as ci
    file, pg, _, _ = ci.CITES[key]
    if "bceao" in file:
        return f"BCEAO {ci.year_of(key)} report, PDF p.{pg}"
    if "wir2019" in file:
        return f"UNCTAD World Investment Report 2019, PDF p.{pg}"
    return f"{file}, PDF p.{pg}"


def cpage(key: str) -> int:
    import citations as ci
    return ci.CITES[key][1]


def src_bceao_cites(keys: list[str], what: str) -> dict:
    """Source entry for one BCEAO report, with the PDF pages of the cited passages."""
    import citations as ci
    years = {ci.year_of(k) for k in keys}
    if len(years) != 1:
        raise ValueError(f"citations {keys} span more than one report")
    pages = sorted({cpage(k) for k in keys})
    return src_bceao(years.pop(), f"{what} (PDF p.{' and p.'.join(str(p) for p in pages)})")


def bceao_annex_pages(measure: str) -> str:
    """PDF pages of BCEAO annex tables behind a measure, read from the clean file's source column."""
    import re
    fc = load("fdi_components.csv")
    d = fc[fc["source"].str.startswith("BCEAO") & (fc["measure"] == measure)]
    pages = sorted({int(p) for s in d["source"] for p in re.findall(r"PDF p\.(\d+)", s)})
    return "PDF p." + "-".join(str(p) for p in ([pages[0], pages[-1]] if len(pages) > 1 else pages))


def years_text(years: list[int]) -> str:
    """[2003, 2004, 2005, 2009] -> '2003-2005 and 2009'. Never prints a gap as one range."""
    ys = sorted(set(int(y) for y in years))
    runs: list[list[int]] = []
    for y in ys:
        if runs and y == runs[-1][-1] + 1:
            runs[-1].append(y)
        else:
            runs.append([y])
    parts = [f"{r[0]}-{r[-1]}" if len(r) > 1 else str(r[0]) for r in runs]
    return names_list(parts)


def names_list(items: list[str]) -> str:
    items = list(items)
    if not items:
        return ""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]
