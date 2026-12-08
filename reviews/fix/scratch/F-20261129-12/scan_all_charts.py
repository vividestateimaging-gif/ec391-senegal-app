"""Scan every chart in charts/ for anything that rests on an uncleared source after the clearances closed.

Reports: sources on the six official-text hosts, any source naming the CEPII Gravity dataset (BACI, also on cepii.fr,
is approved), any chart with the old pending-clearance field, and any chart whose JSON says "pending clearance".
Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/scan_all_charts.py
"""
import json
import pathlib
import sys
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parents[4]
OFFICIAL = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org")
bad = []
files = sorted((ROOT / "charts").glob("*.json"))
for f in files:
    ch = json.loads(f.read_text(encoding="utf-8"))
    blob = json.dumps(ch, ensure_ascii=False).lower()
    for s in ch.get("sources", []):
        host = (urlparse(s["url"]).hostname or "").lower()
        if any(host == d or host.endswith("." + d) for d in OFFICIAL):
            bad.append((f.stem, "official-text host", s["url"]))
        if "gravity" in s["name"].lower() and "cepii" in (s["name"] + s["url"]).lower():
            bad.append((f.stem, "CEPII Gravity source", s["name"]))
    if "pending_clearance" in ch:
        bad.append((f.stem, "field", ch["pending_clearance"]))
    if "pending clearance" in blob:
        bad.append((f.stem, "text", "pending clearance"))
for b in bad:
    print(*b, sep=" | ")
print(f"{len(files)} charts scanned, {len(bad)} problems")
sys.exit(1 if bad else 0)
