"""Shared helpers for section 7 (trade policy).

Every number on the site comes from data/clean/ (or config/) through these scripts. Facts quoted from
research/policy-brief.md are read by regex in brief_facts.py, with the verbatim sentence and the brief's
citation tag, so no number is typed. Source URLs and retrieved dates come from the clean files' own
source columns or from data/MANIFEST.csv. Ranks use 1 = best as stated and always say "of N".

G1.9 switch. Facts that rest only on official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the
Federal Register, Senegal's Journal officiel via FAOLEX, the US public law on AGOA) go through official(). Ramondo
never answered on these texts, so under G3.13 the fallbacks became final on 8 Dec 2026 (DECISIONS.md C3). The same
evening Cayden made an exception for three facts only (DECISIONS.md R1 to R3): Senegal's AfCFTA status, AGOA's end
date and the zone tax. They come back, each followed inline by LABEL below, with their chart sources marked
"outside_approved_list": true and LABEL in the chart note. Everything else C3 cut stays cut (R2).
G19_STATUS below is "restored":
  "restored" (the build) the items whose key is in RESTORED are shown with LABEL, and their sources are added marked.
             Every other item is dropped with its source, so only the approved fallback stays (BCEAO chronology,
             WTO RTA and preference databases, WTO 2017 review).
  "final"    kept only so test_g19_modes.py can check that the site still builds without the three facts, as it did
             before the exception: every item is dropped.
write_chart() stops if a chart cites an official text without marking it, marks a source on a host the exception
does not allow, carries a marked source without LABEL in its note or without a labeled fact, or carries LABEL with no
marked source. scripts/validate_charts.py applies the same host and note rules to every chart.
Retired: "pending" (items tagged "(pending clearance)", charts flagged pending_clearance ["G1.9"], and write_chart()
stops if a chart still carries that field), "rejected", and "cleared" (official texts shown as approved sources,
which the validator now refuses).
"""
from __future__ import annotations

import json
import math
import pathlib
import re
from urllib.parse import urlparse

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
OUT = ROOT / "analysis" / "s7"
FACTS_DIR = OUT / "facts"
BRIEF = ROOT / "research" / "policy-brief.md"

SECTION = "7"
FOCUS = "SEN"
SSA_CODE = "SSF"

# ---------------------------------------------------------------------------------------------
# G1.9: official texts not cleared, fallbacks final since 8 Dec 2026 (DECISIONS.md C3), except three facts restored
# with a label the same evening (DECISIONS.md R1 to R3).
# ---------------------------------------------------------------------------------------------
G19_STATUS = "restored"  # "restored" (the build) | "final" (test_g19_modes.py only)
G19_MODES = ("restored", "final")
# Hosts of every official text the section has met (SOURCES.md, "Not cleared, fallbacks final", and the public law).
OFFICIAL_HOSTS = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "congress.gov", "faolex.fao.org")
# R3: the hosts a marked source may use (the same list as scripts/validate_charts.py OFFICIAL_TEXT_DOMAINS). ECOWAS
# and USTR texts stay out (R2).
RESTORED_HOSTS = ("congress.gov", "govinfo.gov", "au.int", "au-afcfta.org", "faolex.fao.org")
# R3: the words that follow every restored fact, always the same, and the field that marks its chart sources.
LABEL = "(official text, outside the course's approved source list)"
OUTSIDE_FIELD = "outside_approved_list"
# R1: the only items shown in "restored" mode, by official() key. The "only Ghana and Nigeria" sentence may come back
# "if it fits in one sentence" (R1), so it is the fourth key. Every other key (the ECOWAS chair, the USTR designation and
# poultry quote, the ECOWAS exit and summit texts, the AfCFTA zone-goods rule, the AfCFTA stage column, the zone law's
# own target list, a Guinea-Bissau suspension) is dropped.
RESTORED = {
    "afcfta_senegal_stage": "Senegal's AfCFTA ratification date and trading status (African Union, AfCFTA Secretariat)",
    "afcfta_trading_west_africa": "which West African countries trade under the AfCFTA so far (AfCFTA Secretariat)",
    "agoa_extension": "AGOA's end date and the public law that set it (Public Law 119-103)",
    "sez_law_terms": "the zone tax on sales inside Senegal and the export-threshold rule (Law 2017-07)",
}

_pending_log: list[dict] = []  # every official-text item met, so takeaways.md can list what was restored or left out
_written: dict[str, str] = {}  # chart id -> script that wrote it


def restored(key: str) -> bool:
    """True if the item with this key is shown in the current mode (one of the three restored facts)."""
    if G19_STATUS not in G19_MODES:
        raise ValueError(f"G19_STATUS must be one of {G19_MODES}, not {G19_STATUS!r}")
    return G19_STATUS == "restored" and key in RESTORED


def official(text: str, key: str, chart_id: str, source: dict | list[dict]) -> str | None:
    """Text that rests only on an official text (G1.9). Returns the text to show, followed by LABEL, or None to drop it.

    Only the restored keys are shown, and only in "restored" mode. Each call is logged with whether it was shown, and
    write_pending() saves the log, so takeaways.md can list the facts restored and the facts left out with their
    sources. The caller adds the sources with marked() when the text is shown.
    """
    sources = [source] if isinstance(source, dict) else list(source)
    show = restored(key)
    item = {"key": key, "chart": chart_id, "text": text, "source": " and ".join(s["name"] for s in sources),
            "url": " ".join(s["url"] for s in sources), "status": "restored" if show else "left out"}
    if not any(p["key"] == key and p["chart"] == chart_id for p in _pending_log):
        _pending_log.append(item)
    return f"{text} {LABEL}" if show else None


def marked(*sources: dict) -> list[dict]:
    """Chart sources for a restored fact: copies marked as official text outside the approved list (R3)."""
    for s in sources:
        if not any(official_host(s["url"], d) for d in RESTORED_HOSTS):
            raise ValueError(f"{s['name']}: {s['url']} is not on a host the exception allows {RESTORED_HOSTS}")
    return [{**s, OUTSIDE_FIELD: True} for s in sources]


def official_host(url: str, domain: str | None = None) -> bool:
    """True if a URL is on one of the official-text hosts (or on the one domain given)."""
    host = (urlparse(url).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in ((domain,) if domain else OFFICIAL_HOSTS))


def para(cite: str) -> str:
    """'W3 para 2.11 to 2.12' -> 'para 2.11 to 2.12' (the brief tag removed)."""
    return re.sub(r"^[WDBU]\d+\s*", "", cite)


def pending_for(chart_id: str) -> list[dict]:
    return [p for p in _pending_log if p["chart"] == chart_id]


def pending_log() -> list[dict]:
    return list(_pending_log)


# ---------------------------------------------------------------------------------------------
# Loaders, peers, regions, names
# ---------------------------------------------------------------------------------------------


def load(file: str, **kw) -> pd.DataFrame:
    return pd.read_csv(CLEAN / file, keep_default_na=False, na_values=[""], **kw)


def peers_config() -> dict:
    with open(CONFIG / "peers.json", encoding="utf-8") as fh:
        return json.load(fh)


def peer_isos() -> list[str]:
    p = peers_config()
    return [p["focus"]] + list(p["default_peers"])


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
    """Display names: config/peers.json for West African countries, regions.csv otherwise."""
    r = regions()
    out = dict(zip(r["iso3"], r["country"]))
    for iso, d in peers_config().get("countries", {}).items():
        out[iso] = d.get("name", out.get(iso, iso))
    out[SSA_CODE] = peers_config()["regional_aggregate"]["name"]
    return out


# World Bank names with a comma read badly inside a list sentence ("Korea, Rep., Egypt, Arab Rep. and ...").
LIST_NAMES = {"Korea, Rep.": "Republic of Korea", "Egypt, Arab Rep.": "Egypt", "Taiwan, China": "Taiwan (China)",
              "Turkiye": "Türkiye"}


def list_name(name: str) -> str:
    return LIST_NAMES.get(name, name)


def list_counted(names_in_order: list[str]) -> str:
    """'A, B, A, C' -> 'A (2 treaties), B and C', keeping first-seen order."""
    seen: dict[str, int] = {}
    for n in names_in_order:
        seen[list_name(n)] = seen.get(list_name(n), 0) + 1
    return names_list([f"{k} ({v} treaties)" if v > 1 else k for k, v in seen.items()])


# ---------------------------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------------------------


def manifest() -> pd.DataFrame:
    return pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)


def manifest_rows(path: str) -> pd.DataFrame:
    m = manifest()
    return m[m["file"] == path]


def manifest_source(path: str, name: str) -> dict:
    """URL and retrieved date of a raw file, from its data/MANIFEST.csv row (must have a URL)."""
    hit = manifest_rows(path)
    hit = hit[hit["url"].str.startswith("http")]
    if hit.empty:
        raise KeyError(f"no manifest row with a URL for {path}")
    r = hit.iloc[-1]
    return {"name": name, "url": r["url"], "retrieved": r["retrieved"]}


def clean_source(df: pd.DataFrame, name: str, url_col: str = "source_url", date_col: str = "retrieved") -> dict:
    """One source from the source columns of a clean file. All rows must share one URL and date."""
    pairs = df[[url_col, date_col]].drop_duplicates()
    if len(pairs) != 1:
        raise ValueError(f"{name}: expected one url/date pair, found {pairs.values.tolist()}")
    url, date = pairs.iloc[0]
    return {"name": name, "url": str(url), "retrieved": str(date)}


def row_source(row: pd.Series, name: str) -> dict:
    return {"name": name, "url": str(row["source_url"]), "retrieved": str(row["retrieved"])}


def dedupe_sources(sources: list[dict]) -> list[dict]:
    out, seen = [], set()
    for s in sources:
        k = (s["name"], s["url"])
        if k not in seen:
            seen.add(k)
            out.append(s)
    return out


# ---------------------------------------------------------------------------------------------
# research/policy-brief.md: citation tags -> raw files -> manifest URL and date
# ---------------------------------------------------------------------------------------------


def brief_text() -> str:
    return BRIEF.read_text(encoding="utf-8")


def brief_source_table() -> dict[str, dict]:
    """Parse the brief's Sources table: tag -> {title, url, raw}."""
    text = brief_text()
    part = text.split("\n## Sources", 1)[1]
    out = {}
    for line in part.splitlines():
        m = re.match(r"^\|\s*([WDBU]\d+)\s*\|\s*(.+?)\s*\|\s*(https?://\S+?)\s*\|\s*`([^`]+)`\s*\|", line)
        if m:
            out[m.group(1)] = {"title": m.group(2), "url": m.group(3), "raw": m.group(4)}
    if not out:
        raise ValueError("could not parse the Sources table of research/policy-brief.md")
    return out


def brief_source(tag: str) -> dict:
    """Chart source for a brief citation tag such as 'W2'. URL and date from the manifest row of the raw file."""
    t = brief_source_table()[tag]
    s = manifest_source(t["raw"], t["title"])
    if s["url"] != t["url"]:
        raise ValueError(f"brief tag {tag}: brief URL {t['url']} differs from manifest URL {s['url']}")
    return s


# ---------------------------------------------------------------------------------------------
# Ranks: 1 = best as stated, ties share the best rank of their group, N = economies with a value
# ---------------------------------------------------------------------------------------------


def rank_info(values: pd.Series, iso3: str, lower_is_better: bool) -> dict:
    """Global and Sub-Saharan Africa rank of one economy, with the size and span of its tie group.

    World Bank aggregates are dropped. Entities outside the World Bank list (the EU, code EUN, in the
    WTO tariff data) stay in the global N because they are part of the source's own coverage.
    """
    v = values.dropna().astype(float).round(6)
    v = v[~v.index.isin(aggregate_isos())]
    if iso3 not in v.index:
        raise KeyError(f"{iso3} has no value")
    asc = lower_is_better

    def one(series: pd.Series) -> dict:
        lo = series.rank(ascending=asc, method="min").astype(int)
        hi = series.rank(ascending=asc, method="max").astype(int)
        tie = int((series == series[iso3]).sum())
        return {"rank": int(lo[iso3]), "n": int(len(series)), "tie": tie, "last": int(hi[iso3])}

    g = one(v)
    vs = v[v.index.isin(ssa_isos())]
    r = one(vs)
    return {"value": float(v[iso3]), "global": g["rank"], "global_n": g["n"], "global_tie": g["tie"],
            "global_last": g["last"], "regional": r["rank"], "regional_n": r["n"], "regional_tie": r["tie"],
            "regional_last": r["last"], "median_all": float(v.median()), "median_ssa": float(vs.median()),
            "n_ssa_region": len(ssa_isos())}


def of(rank: int, n: int) -> str:
    return f"{rank} of {n}"


def tie_text(info: dict, scope: str = "global") -> str:
    tie = info[f"{scope}_tie"]
    if tie <= 1:
        return "no tie"
    return f"shared by {tie} economies, positions {info[scope]} to {info[scope + '_last']}"


# ---------------------------------------------------------------------------------------------
# Text, numbers, chart and facts writers
# ---------------------------------------------------------------------------------------------

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
TEXT_FIELDS = ["title", "subtitle", "note", "takeaway", "x_label", "y_label", "units"]


def check_text(s: str, where: str) -> None:
    """Site text rules: no em or en dashes, no semicolons."""
    if "—" in s or "–" in s:
        raise ValueError(f"{where}: em or en dash in {s!r}")
    if ";" in s:
        raise ValueError(f"{where}: semicolon in {s!r}")


# Gate 2, D11: readers can't decode internal ids (decision and task numbers) or build-process words, so chart text
# and every line of takeaways.md (whose notes feed the Methods page) must not carry them. The ids are those of
# scripts/find_internal_ids.py (G1.x, T1.x and T4.1a, D-ANSD, Gate 2's D-numbers, fix-task ids, the checklist's extra
# rows X1 and X2, "Wave N", "Gate N"), plus lowercase "wave N" and "gate N" and the process words "orchestrator" and
# "DECISIONS.md". The structured pending_clearance field is meant to hold ids, so it is skipped, and checklist ids
# (X1, X2) are allowed inside rubric_rows, as in the finder.
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|[Gg]ate \d+|[Ww]ave \d+"
                         r"|[Oo]rchestrator|DECISIONS\.md)\b")
CHECKLIST_ROW = re.compile(r"X\d+")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")


def _chart_strings(obj, path: str = ""):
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


# Cayden's decision of 1 Dec 2026 (plain words everywhere): readers can't use file paths either, so chart text names a
# file in plain words ("the same data section 6 uses"), never by its path. The fields that are addresses by design are
# left out: "script" (the app builds the repo link from it), each source's "url" and "retrieved", and "id",
# "rubric_rows" and "pending_clearance".
FILE_PATH = re.compile(r"\b(?:data|config|analysis|research|reviews|scripts|charts|content|app|queue|inbox)/[\w./%-]*"
                       r"|\b[\w-]+\.(?:csv|json|py|md|parquet|pdf|xlsx|zip|txt)\b")
PATH_FIELDS_SKIPPED = {"id", "script", "url", "retrieved", "rubric_rows", "pending_clearance"}


def _reader_strings(obj, path: str = ""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k not in PATH_FIELDS_SKIPPED:
                yield from _reader_strings(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            yield from _reader_strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


def check_file_paths(chart: dict) -> None:
    """Stop the build if any reader-facing chart string names a file path or a file name."""
    for where, s in _reader_strings(chart):
        hit = FILE_PATH.search(s)
        if hit:
            raise ValueError(f"chart {chart.get('id')}{where}: file path {hit.group(0)!r} in {s!r}. Say it in plain "
                             f"words.")


def check_internal_ids_line(line: str, where: str) -> None:
    """Stop the build if a line of takeaways.md names an internal id or a process word.

    URLs and markdown link targets are addresses, not prose, so they are left out first, as in
    scripts/find_internal_ids.py. Inline code is still checked, which is stricter than the finder.
    """
    prose = URL.sub("", LINK_TARGET.sub("]", line))
    hit = INTERNAL_ID.search(prose)
    if hit:
        raise ValueError(f"{where}: internal id or process word {hit.group(0)!r} in {line!r}. Say it in plain words.")


def fmt(x, nd: int = 1) -> str:
    """Plain-English number: 1 decimal by default, thousands separators, no '-0.0'."""
    if x is None:
        return "n/a"
    xf = float(x)
    if round(xf, nd) == 0:
        xf = 0.0
    if nd == 0:
        return f"{xf:,.0f}"
    return f"{xf:,.{nd}f}"


def pct(x, nd: int = 1) -> str:
    return fmt(x, nd) + "%"


_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def word(n: int) -> str:
    """A computed count written as a word when small ('four'), else digits."""
    return _WORDS.get(int(n), str(int(n)))


def names_list(items: list[str]) -> str:
    items = list(items)
    if not items:
        return ""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def iso_date(d: str) -> str:
    """'2019-05-30' -> '30 May 2019', '1988-02' -> 'February 1988', '1993' -> '1993'."""
    d = str(d)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        ts = pd.Timestamp(d)
        return f"{ts.day} {ts.strftime('%B')} {ts.year}"
    if re.fullmatch(r"\d{4}-\d{2}", d):
        ts = pd.Timestamp(d + "-01")
        return f"{ts.strftime('%B')} {ts.year}"
    if re.fullmatch(r"\d{4}(\.0)?", d):
        return d[:4]
    raise ValueError(f"unrecognised date {d!r}")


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


def check_official(chart: dict) -> None:
    """R3 in one chart: an official-text source must be marked, a marked source must sit on an allowed host (and only in
    "restored" mode), a chart with a marked source must carry LABEL in its note and after at least one fact in its
    text, and LABEL may not appear without a marked source."""
    cid = chart["id"]
    marked_src = []
    for s in chart["sources"]:
        flag = s.get(OUTSIDE_FIELD)
        if OUTSIDE_FIELD in s and flag is not True:
            raise ValueError(f"chart {cid}: {OUTSIDE_FIELD} must be true when present, not {flag!r} ({s['name']})")
        if flag is True:
            if G19_STATUS != "restored":
                raise ValueError(f"chart {cid}: a marked official-text source in {G19_STATUS!r} mode: {s['url']}")
            if not any(official_host(s["url"], d) for d in RESTORED_HOSTS):
                raise ValueError(f"chart {cid}: marked source on a host the exception does not allow: {s['url']}")
            marked_src.append(s)
        elif official_host(s["url"]):
            raise ValueError(f"chart {cid} cites an official text without marking it as outside the approved list: "
                             f"{s['url']}")
    in_note = LABEL in chart["note"]
    rest = {k: v for k, v in chart.items() if k not in ("note", "sources")}
    in_text = any(LABEL in s for _, s in _chart_strings(rest))
    if marked_src and not (in_note and in_text):
        raise ValueError(f"chart {cid}: a marked official-text source needs {LABEL!r} after the restored fact and in "
                         f"the note (in the note: {in_note}, after a fact: {in_text})")
    if (in_note or in_text) and not marked_src:
        raise ValueError(f"chart {cid}: carries {LABEL!r} but no source is marked as official text")


def write_chart(chart: dict) -> pathlib.Path:
    chart = dict(chart)
    chart.setdefault("section", SECTION)
    cid = chart["id"]
    if not cid.startswith("s7-"):
        raise ValueError(f"chart id {cid} must start with s7-")
    missing = [k for k in REQUIRED if chart.get(k) in (None, "", [], {})]
    if missing:
        raise ValueError(f"chart {cid} missing {missing}")
    if chart["type"] not in {"table", "radar", "treemap"}:
        for k in ("x_label", "y_label"):
            if not chart.get(k):
                raise ValueError(f"chart {cid} missing {k}")
    for k in TEXT_FIELDS:
        if chart.get(k):
            check_text(chart[k], f"{cid}.{k}")
    if chart["type"] == "table":
        ncol = len(chart["data"]["columns"])
        for c in chart["data"]["columns"]:
            check_text(c, f"{cid} column")
        for row in chart["data"]["rows"]:
            if len(row) != ncol:
                raise ValueError(f"chart {cid} row length {len(row)} != {ncol} columns: {row}")
            for cell in row:
                if isinstance(cell, str):
                    check_text(cell, f"{cid} table cell")
    if chart["type"] in {"line", "bar", "stacked_bar", "scatter", "radar"}:
        for s in chart["data"]["series"]:
            if not s.get("iso3"):
                raise ValueError(f"chart {cid} series {s.get('name')} lacks iso3")
            check_text(s["name"], f"{cid} series name")
    for s in chart["sources"]:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                raise ValueError(f"chart {cid} source missing {k}: {s}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s["retrieved"]):
            raise ValueError(f"chart {cid} source date {s['retrieved']!r}")
    chart["sources"] = dedupe_sources(chart["sources"])
    # Clearances are final (DECISIONS.md C1 to C3, 8 Dec 2026): the pending_clearance field is retired. Official texts
    # appear only for the three restored facts, marked and labeled (R1 to R3).
    if "pending_clearance" in chart:
        raise ValueError(f"chart {cid}: pending_clearance is retired since the fallbacks became final. Drop the field.")
    check_official(chart)
    check_internal_ids(chart)
    check_file_paths(chart)
    _written[cid] = chart["script"]
    path = CHARTS / f"{cid}.json"
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(_clean(chart), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return path


def write_facts(name: str, facts: dict) -> pathlib.Path:
    FACTS_DIR.mkdir(parents=True, exist_ok=True)
    path = FACTS_DIR / f"{name}.json"
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(_clean(facts), fh, indent=1, ensure_ascii=False, sort_keys=False)
        fh.write("\n")
    return path


def read_facts(name: str) -> dict:
    with open(FACTS_DIR / f"{name}.json", encoding="utf-8") as fh:
        return json.load(fh)


def write_pending(name: str, script: str) -> None:
    """Write the G1.9 items met by the charts of one script to facts/pending_<name>.json (the file name is kept from
    the pending days). Each item's status says whether it was restored with LABEL or left out."""
    items = [p for p in _pending_log if _written.get(p["chart"]) == script]
    write_facts(f"pending_{name}", {"g19_status": G19_STATUS, "script": script, "items": items})
