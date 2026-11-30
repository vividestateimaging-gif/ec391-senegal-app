"""T5.2-r4: every web host cited in data/MANIFEST.csv, with how SOURCES.md classes it.
Run from the repo root: .venv/bin/python reviews/wave5/scratch/r4_t52_manifest_hosts.py
"""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APPROVED = [
    "worldbank.org", "transparency.org", "transparencycdn.org", "undp.org", "imf.org", "oecd.org", "unctad.org",
    "wto.org", "designoftradeagreements.org", "comtrade.un.org", "comtradeapi.un.org", "cepii.fr", "oec.world",
    "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com", "fdimarkets.com", "ansd.sn", "bceao.int",
]
PENDING = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org"]
DROPPED = ["wcoomd.org", "naciscdn.org"]


def cls(host):
    for lst, name in ((APPROVED, "approved"), (PENDING, "pending"), (DROPPED, "dropped")):
        if any(host == d or host.endswith("." + d) for d in lst):
            return name
    return "NOT ON ANY LIST"


hosts = Counter()
files = defaultdict(list)
with (ROOT / "data" / "MANIFEST.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        u = (row.get("url") or "").strip()
        m = re.match(r"https?://([^/]+)/?", u)
        if not m:
            continue
        h = m.group(1).lower()
        if h.startswith("www."):
            h = h[4:]
        hosts[h] += 1
        files[h].append(row.get("file", ""))
for h, n in sorted(hosts.items(), key=lambda kv: (cls(kv[0]), kv[0])):
    print(f"{cls(h):16s} {n:4d}  {h}")
    if cls(h) not in ("approved",):
        for fn in files[h][:6]:
            print(f"                       - {fn}")
