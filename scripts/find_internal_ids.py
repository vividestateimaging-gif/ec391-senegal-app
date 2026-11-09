"""List chart files whose reader-facing text cites internal ids (G1.6, T1.3, D-ANSD ...).

Usage: python3 scripts/find_internal_ids.py
Skips the pending_clearance field, which is meant to hold ids. Standard library only.
"""

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+|D-ANSD)\b")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "pending_clearance":
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v, path + "[]")
    elif isinstance(obj, str):
        yield path, obj


by_section = Counter()
for f in sorted((ROOT / "charts").glob("*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    hits = {}
    for path, text in strings(data):
        for m in INTERNAL_ID.findall(text):
            hits.setdefault(path.lstrip("."), set()).add(m)
    if hits:
        by_section[data.get("section")] += 1
        where = "; ".join("%s: %s" % (k, ", ".join(sorted(v))) for k, v in sorted(hits.items()))
        print("%s  %s" % (f.stem, where))
print("files by section:", dict(by_section), "total:", sum(by_section.values()))
