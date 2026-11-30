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
# keeps the same lists (its APPROVED and PENDING).
APPROVED_DOMAINS = [
    "worldbank.org", "imf.org", "oecd.org", "unctad.org", "wto.org",
    "comtrade.un.org", "comtradeapi.un.org", "cepii.fr", "oec.world",
    "rug.nl", "wiod.org",
    "worldmrio.com", "designoftradeagreements.org", "transparency.org",
    "undp.org", "fdimarkets.com", "ansd.sn", "bceao.int",
    "dataverse.nl", "transparencycdn.org",
    # pending Ramondo (Gate 1, G1.8 and G1.9): remove if she says no
    "ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org",
]


def rubric_ids():
    path = ROOT / "RUBRIC-CHECKLIST.md"
    if not path.exists():
        return set()
    return set(re.findall(r"^\|\s*([0-9]+\.[0-9]+|G[0-9]+|X[0-9]+)\s*\|",
                          path.read_text(encoding="utf-8"), re.M))


def approved(url):
    host = (urlparse(url).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in APPROVED_DOMAINS)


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

    for i, s in enumerate(c.get("sources") or []):
        if not isinstance(s, dict):
            errs.append(f"sources[{i}] must be an object")
            continue
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                errs.append(f"sources[{i}] missing '{k}'")
        if s.get("url") and not approved(s["url"]):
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
