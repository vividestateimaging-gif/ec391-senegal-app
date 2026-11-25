"""Dry run of candidate internal-id patterns over every chart, takeaways file and page (F-20261118-4, read-only).

Usage: .venv/bin/python scripts/F-20261118-4/dry_run_patterns.py
For each pattern, prints every distinct hit with where it is, so false positives show before a pattern goes into
scripts/check_content.py or scripts/find_internal_ids.py. Chart strings skip pending_clearance, and rubric_rows only
for the X-id pattern. Writes nothing.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERNS = {
    "old (G1.x, T1.x, D-ANSD)": r"\b(?:G\d\.\d+|T\d\.\d+|D-ANSD)\b",
    "T-id with letter (T4.1a)": r"\bT\d\.\d+[a-z]\b",
    "X-id": r"\bX\d+\b",
    "Wave N": r"\bWave \d+\b",
    "Gate N": r"\bGate \d+\b",
    "fix id": r"\bF-\d{8}-\d+\b",
    "D-number": r"\bD\d{1,2}\b",
}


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
        yield path.lstrip("."), obj


hits = defaultdict(set)
for f in sorted((ROOT / "charts").glob("*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    for path, text in strings(data):
        for name, pat in PATTERNS.items():
            if name == "X-id" and path.startswith("rubric_rows"):
                continue
            for m in re.findall(pat, text):
                hits[name].add(f"charts/{f.name}:{path}: {m}")
docs = sorted((ROOT / "analysis").glob("*/takeaways.md")) + sorted((ROOT / "content").glob("*.md"))
for f in docs:
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for name, pat in PATTERNS.items():
            for m in re.findall(pat, line):
                hits[name].add(f"{f.relative_to(ROOT)}:{i}: {m}")
for name in PATTERNS:
    print(f"== {name}: {len(hits[name])} distinct hits")
    for h in sorted(hits[name]):
        print("   " + h)
