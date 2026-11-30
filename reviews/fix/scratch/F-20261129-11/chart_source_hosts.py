"""Read-only: chart source URLs whose host is under un.org or upenn.edu (for the validator's owner).

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-11/chart_source_hosts.py
"""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[4]
hosts = Counter()
for f in sorted((ROOT / "charts").glob("*.json")):
    c = json.loads(f.read_text(encoding="utf-8"))
    for s in c.get("sources") or []:
        host = (urlparse(s.get("url", "")).hostname or "").lower()
        if host == "un.org" or host.endswith(".un.org") or host == "upenn.edu" or host.endswith(".upenn.edu"):
            hosts[(host, c["id"])] += 1
by_host = Counter()
for (host, _), n in hosts.items():
    by_host[host] += n
print("chart sources under un.org or upenn.edu, by host:", dict(by_host))
print("charts:", sorted({cid for (_, cid) in hosts}))
