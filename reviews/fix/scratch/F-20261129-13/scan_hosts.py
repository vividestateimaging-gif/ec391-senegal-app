"""F-20261129-13: check the claims in the Methods "About our sources" note.

1. Every web address the site shows (chart files, page text, config) is on a
   host of the Approved list that app/src/pages/methods/manifest.ts mirrors
   from SOURCES.md. None is on a not-cleared or dropped host.
2. Which charts cite each final fallback (for the chart links in the note).

Run: .venv/bin/python reviews/fix/scratch/F-20261129-13/scan_hosts.py
Reads only. Writes nothing.
"""
import json
import pathlib
import re
import sys
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parents[4]

APPROVED = [
    "worldbank.org", "transparency.org", "transparencycdn.org", "undp.org", "imf.org", "oecd.org",
    "unctad.org", "wto.org", "designoftradeagreements.org", "comtrade.un.org", "comtradeapi.un.org",
    "cepii.fr", "oec.world", "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com", "fdimarkets.com",
    "ansd.sn", "bceao.int",
]
NOT_CLEARED = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org"]
DROPPED = ["wcoomd.org", "naciscdn.org"]

URL = re.compile(r"https?://[^\s)\]\"'<>]+")


def within(host, domain):
    return host == domain or host.endswith("." + domain)


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def scan(label, text, bad):
    for url in URL.findall(text):
        host = (urlparse(url).hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        if any(within(host, d) for d in NOT_CLEARED):
            bad.append((label, "NOT CLEARED", url))
        elif any(within(host, d) for d in DROPPED):
            bad.append((label, "DROPPED", url))
        elif not any(within(host, d) for d in APPROVED):
            bad.append((label, "NOT ON APPROVED LIST", url))


def main():
    bad = []
    n_charts = 0
    charts = {}
    for p in sorted((ROOT / "charts").glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        charts[p.stem] = c
        n_charts += 1
        for s in strings(c):
            scan(f"charts/{p.name}", s, bad)
        if "pending_clearance" in c:
            bad.append((f"charts/{p.name}", "RETIRED FIELD", "pending_clearance"))
    n_pages = 0
    for p in sorted((ROOT / "content").glob("*.md")):
        n_pages += 1
        scan(f"content/{p.name}", p.read_text(encoding="utf-8"), bad)
    for p in sorted((ROOT / "config").glob("*.json")):
        for s in strings(json.loads(p.read_text(encoding="utf-8"))):
            scan(f"config/{p.name}", s, bad)

    print(f"Scanned {n_charts} chart files, {n_pages} page text files and config/*.json")
    if bad:
        for row in bad:
            print("  ", " | ".join(row))
    else:
        print("  every web address is on an approved host, none on a not-cleared or dropped host, no retired field")

    # Which charts cite each final fallback.
    probes = {
        "BCEAO chronology (ECOWAS exit)": lambda s: "bceao" in s["url"].lower() and "chronolog" in s["name"].lower(),
        "WTO RTA database (AfCFTA)": lambda s: "rtais.wto.org" in s["url"].lower(),
        "WTO preference database (AGOA)": lambda s: "ptadb.wto.org" in s["url"].lower() or "preference" in s["name"].lower(),
        "WTO 2017 review (zone law)": lambda s: "s362" in s["url"].lower(),
        "World Bank CPF FY20-24 (France dummy)": lambda s: "608781583719225540" in s["url"],
        "World Bank API coordinates (distances)": lambda s: "api.worldbank.org/v2/country" in s["url"].lower(),
    }
    for label, test in probes.items():
        ids = [cid for cid, c in charts.items() if any(test(s) for s in c.get("sources", []))]
        print(f"{label}: {', '.join(ids) or 'none'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
