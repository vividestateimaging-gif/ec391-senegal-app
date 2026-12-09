"""Read-only scan for F-20261208-2.

1. Every chart source marked "outside_approved_list": its chart, name, url, host.
2. Every chart whose note or text carries the official-text label.
3. Every MANIFEST row whose url is on an official-text or not-cleared host,
   grouped by host, with the publisher name the app gives it today.
4. Every web address in charts, content and config on a host that is in
   neither APPROVED_DOMAINS nor OFFICIAL_TEXT_DOMAINS of the validator.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261208-2/scan_official.py
"""
import csv
import json
import pathlib
import re
import sys
from urllib.parse import urlparse

ROOT = pathlib.Path.cwd()
sys.path.insert(0, str(ROOT / "scripts"))
import validate_charts as v  # noqa: E402

LABEL = v.OFFICIAL_TEXT_LABEL
OFFICIAL = v.OFFICIAL_TEXT_DOMAINS
APPROVED = v.APPROVED_DOMAINS
NOT_CLEARED_OLD = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org"]
DROPPED = ["wcoomd.org", "naciscdn.org"]


def host(url):
    return (urlparse(url).hostname or "").lower().removeprefix("www.")


def within(h, domains):
    return any(h == d or h.endswith("." + d) for d in domains)


def strings(obj, skip=("sources",)):
    if isinstance(obj, dict):
        for k, val in obj.items():
            if k not in skip:
                yield from strings(val, skip)
    elif isinstance(obj, list):
        for val in obj:
            yield from strings(val, skip)
    elif isinstance(obj, str):
        yield obj


print("== 1. Marked sources ==")
labeled = []
for f in sorted((ROOT / "charts").glob("*.json")):
    c = json.loads(f.read_text(encoding="utf-8"))
    for i, s in enumerate(c.get("sources") or []):
        if s.get("outside_approved_list"):
            print(f"{c['id']} [{i}] {host(s['url'])} | {s['name']} | {s['url']} | {s['retrieved']}")
    note = c.get("note") or ""
    n_note = note.count(LABEL)
    n_text = sum(t.count(LABEL) for t in strings({k: val for k, val in c.items() if k != "note"}))
    if n_note or n_text:
        labeled.append((c["id"], n_note, n_text))

print("\n== 2. Charts carrying the label (note count, other text count) ==")
for row in labeled:
    print(row)

print("\n== 3. MANIFEST rows on official-text, not-cleared or dropped hosts ==")
with open(ROOT / "data" / "MANIFEST.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
by_host = {}
for n, r in enumerate(rows, start=2):
    url = (r.get("url") or "").strip()
    if not re.match(r"^https?://", url, re.I):
        continue
    h = host(url)
    if within(h, OFFICIAL + NOT_CLEARED_OLD + DROPPED + ["congress.gov"]):
        by_host.setdefault(h, []).append((n, r["file"], r["source"], url, r["retrieved"]))
for h in sorted(by_host):
    print(f"-- {h} ({len(by_host[h])} rows)")
    for n, file, source, url, retrieved in by_host[h]:
        print(f"   row {n}: {file} | {source} | {url} | {retrieved}")

print("\n== 4. Web addresses in charts, content, config outside both validator lists ==")
odd = set()
for folder, pattern in (("charts", "*.json"), ("content", "*.md"), ("config", "*.json")):
    for f in sorted((ROOT / folder).glob(pattern)):
        for url in re.findall(r"https?://[^\s)\]\"'<>]+", f.read_text(encoding="utf-8")):
            h = host(url)
            if not within(h, APPROVED + OFFICIAL):
                odd.add((folder, f.name, h))
for item in sorted(odd):
    print(item)
print(f"{len(odd)} found")

print("\n== 5. Web addresses in content on official-text hosts ==")
for f in sorted((ROOT / "content").glob("*.md")):
    for url in re.findall(r"https?://[^\s)\]\"'<>]+", f.read_text(encoding="utf-8")):
        if within(host(url), OFFICIAL):
            print(f.name, url)
