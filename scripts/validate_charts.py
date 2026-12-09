#!/usr/bin/env python3
"""Check every chart JSON in charts/ against charts/SCHEMA.md.

Exit code 1 if anything fails, so the app build stops.
Usage: python3 scripts/validate_charts.py
"""
import datetime
import json
import pathlib
import re
import sys
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHARTS = ROOT / "charts"

REQUIRED = ["id", "section", "title", "type", "units", "data", "sources",
            "note", "takeaway", "rubric_rows", "script"]
AXES_NOT_NEEDED = {"table", "radar", "treemap"}
TYPES = {"line", "bar", "stacked_bar", "scatter", "heatmap", "radar", "table", "treemap"}
SECTIONS = {"1", "2", "3", "4", "5", "6", "7", "9", "gravity", "home"}

# Domains of the Approved sources in SOURCES.md. Add a domain here only after
# the source is approved there. Only UN Comtrade is approved at the United
# Nations, so its two hosts are listed instead of all of un.org
# (comtradeapi.un.org is its data service). Penn World Tables is on rug.nl and
# dataverse.nl, so upenn.edu is not listed. app/src/pages/methods/manifest.ts
# mirrors this list (its APPROVED list) and keeps the official-text hosts in a
# list of their own. The official texts were never cleared (DECISIONS.md C3), so
# none of them is approved here.
APPROVED_DOMAINS = [
    "worldbank.org", "imf.org", "oecd.org", "unctad.org", "wto.org",
    "comtrade.un.org", "comtradeapi.un.org", "cepii.fr", "oec.world",
    "rug.nl", "wiod.org",
    "worldmrio.com", "designoftradeagreements.org", "transparency.org",
    "undp.org", "fdimarkets.com", "ansd.sn", "bceao.int",
    "dataverse.nl", "transparencycdn.org",
]

# The exception for three section 7 facts (Cayden, Tue Dec 8 2026, DECISIONS.md
# R1 to R3, SOURCES.md "Exception"): Senegal's AfCFTA status, AGOA's end date
# and the zone tax may cite official texts on these hosts, and only on a source
# marked "outside_approved_list": true, in a chart whose note carries
# OFFICIAL_TEXT_LABEL. The label must also follow the restored fact in the
# chart's text, and it may not appear in a chart with no marked source. ECOWAS
# and USTR texts stay out even when marked (R2). Every number in a chart must
# still come from an approved source: the label marks dates and legal terms only.
OFFICIAL_TEXT_DOMAINS = ["congress.gov", "govinfo.gov", "au.int", "au-afcfta.org", "faolex.fao.org"]
OUTSIDE_FIELD = "outside_approved_list"
OFFICIAL_TEXT_LABEL = "(official text, outside the course's approved source list)"


def rubric_ids():
    path = ROOT / "RUBRIC-CHECKLIST.md"
    if not path.exists():
        return set()
    return set(re.findall(r"^\|\s*([0-9]+\.[0-9]+|G[0-9]+|X[0-9]+)\s*\|",
                          path.read_text(encoding="utf-8"), re.M))


def within(url, domains):
    host = (urlparse(url).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in domains)


def approved(url):
    return within(url, APPROVED_DOMAINS)


def text_strings(obj):
    """Every string in a chart, sources left out (the label is looked for in the reader-facing text)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k != "sources":
                yield from text_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from text_strings(v)
    elif isinstance(obj, str):
        yield obj


def check(path, ids):
    errs = []
    try:
        c = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"not valid JSON ({exc})"]

    for k in REQUIRED:
        v = c.get(k)
        if v in (None, "", [], {}):
            errs.append(f"missing or empty '{k}'")
    if c.get("id") and c["id"] != path.stem:
        errs.append(f"id '{c['id']}' does not match file name '{path.stem}'")
    if c.get("type") and c["type"] not in TYPES:
        errs.append(f"unknown type '{c['type']}'")
    if c.get("section") is not None and str(c["section"]) not in SECTIONS:
        errs.append(f"unknown section '{c['section']}'")
    if c.get("type") not in AXES_NOT_NEEDED:
        for k in ("x_label", "y_label"):
            if not c.get(k):
                errs.append(f"missing '{k}' (axes must be labeled with units)")

    marked = []
    for i, s in enumerate(c.get("sources") or []):
        if not isinstance(s, dict):
            errs.append(f"sources[{i}] must be an object")
            continue
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                errs.append(f"sources[{i}] missing '{k}'")
        flag = s.get(OUTSIDE_FIELD)
        if OUTSIDE_FIELD in s and flag is not True:
            errs.append(f"sources[{i}] '{OUTSIDE_FIELD}' must be true when present, not {flag!r}")
        if s.get("url"):
            if flag is True:
                if within(s["url"], OFFICIAL_TEXT_DOMAINS):
                    marked.append(i)
                else:
                    errs.append(f"sources[{i}] is marked '{OUTSIDE_FIELD}' but is not on a host allowed for the "
                                f"official-text exception ({', '.join(OFFICIAL_TEXT_DOMAINS)}): {s['url']}")
            elif within(s["url"], OFFICIAL_TEXT_DOMAINS):
                errs.append(f"sources[{i}] is an official text outside the approved list, so it needs "
                            f"\"{OUTSIDE_FIELD}\": true and the label in the note: {s['url']}")
            elif not approved(s["url"]):
                errs.append(f"sources[{i}] url not in an approved domain: {s['url']}")
        if s.get("retrieved"):
            r = s["retrieved"]
            ok = isinstance(r, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", r)
            if ok:
                try:
                    datetime.date.fromisoformat(r)
                except ValueError:
                    ok = False
            if not ok:
                errs.append(f"sources[{i}] retrieved must be YYYY-MM-DD")

    note = c.get("note") if isinstance(c.get("note"), str) else ""
    rest = {k: v for k, v in c.items() if k != "note"}
    labeled = any(OFFICIAL_TEXT_LABEL in t for t in text_strings(rest))
    if marked and OFFICIAL_TEXT_LABEL not in note:
        errs.append(f"sources {marked} are official texts outside the approved list, so the note must carry the line "
                    f"{OFFICIAL_TEXT_LABEL}")
    if marked and not labeled:
        errs.append(f"sources {marked} are official texts outside the approved list, so the restored fact in the chart "
                    f"text must be followed by {OFFICIAL_TEXT_LABEL}")
    if not marked and (labeled or OFFICIAL_TEXT_LABEL in note):
        errs.append(f"the chart carries {OFFICIAL_TEXT_LABEL} but no source is marked '{OUTSIDE_FIELD}'")

    if ids:
        for r in c.get("rubric_rows") or []:
            if r not in ids:
                errs.append(f"rubric row '{r}' not found in RUBRIC-CHECKLIST.md")

    script = c.get("script")
    if script and not (ROOT / script).exists():
        errs.append(f"script '{script}' does not exist")
    return errs


def main():
    files = sorted(CHARTS.glob("*.json"))
    if not files:
        print("No chart files yet.")
        return 0
    ids = rubric_ids()
    bad = 0
    for f in files:
        errs = check(f, ids)
        if errs:
            bad += 1
            print(f"FAIL {f.name}")
            for e in errs:
                print(f"   - {e}")
    print(f"\n{len(files) - bad}/{len(files)} chart files pass.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
