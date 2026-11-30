"""Read-only: every host in data/MANIFEST.csv, classified by the Methods page's old and new approval lists.

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-11/manifest_hosts.py
The lists below copy app/src/pages/methods/manifest.ts (OLD = before F-20261129-11, NEW = after).
"""
import csv
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[4]
OLD_APPROVED = ["worldbank.org", "imf.org", "oecd.org", "unctad.org", "wto.org", "un.org", "cepii.fr", "oec.world",
                "upenn.edu", "rug.nl", "wiod.org", "worldmrio.com", "designoftradeagreements.org", "transparency.org",
                "undp.org", "fdimarkets.com", "ansd.sn", "bceao.int", "dataverse.nl", "transparencycdn.org"]
NEW_APPROVED = ["worldbank.org", "imf.org", "oecd.org", "unctad.org", "wto.org", "comtrade.un.org",
                "comtradeapi.un.org", "cepii.fr", "oec.world", "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com",
                "designoftradeagreements.org", "transparency.org", "transparencycdn.org", "undp.org", "fdimarkets.com",
                "ansd.sn", "bceao.int"]
PENDING = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org"]
DROPPED = ["wcoomd.org", "naciscdn.org"]


def within(host, domain):
    return host == domain or host.endswith("." + domain)


def status(host, approved):
    if any(within(host, d) for d in approved):
        return "approved"
    if any(within(host, d) for d in PENDING):
        return "pending"
    if any(within(host, d) for d in DROPPED):
        return "dropped"
    return "unlisted"


hosts = Counter()
with open(ROOT / "data" / "MANIFEST.csv", newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        url = (row.get("url") or "").strip()
        if not url.lower().startswith(("http://", "https://")):
            continue
        host = (urlparse(url).hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        hosts[host] += 1

changed = 0
for host, n in sorted(hosts.items()):
    old, new = status(host, OLD_APPROVED), status(host, NEW_APPROVED)
    flag = "" if old == new else "   <-- CHANGES"
    changed += old != new
    print(f"{host:40s} {n:4d} rows  old={old:9s} new={new}{flag}")
print(f"{len(hosts)} hosts, {sum(hosts.values())} web rows, {changed} hosts change status")
# Which old-list entries does no manifest host use, and does any host rely on un.org or upenn.edu?
for d in OLD_APPROVED:
    used = [h for h in hosts if within(h, d)]
    if not used:
        print(f"old approved entry not used by any manifest host: {d}")
for h in hosts:
    if within(h, "un.org") or within(h, "upenn.edu"):
        print(f"host under un.org or upenn.edu: {h}")
