"""Scan section 9 reader-facing text for internal ids and process words (F-20261118-4, read-only).

Usage: .venv/bin/python scripts/F-20261118-4/scan_s9_text.py
Walks every string in charts/s9-*.json except the structured pending_clearance and rubric_rows fields, plus
analysis/s9/takeaways.md and content/s9.md line by line, and prints each hit with its path. Writes nothing.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# Case-sensitive ids, then case-insensitive process words.
IDS = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|Wave \d+|Gate \d+)\b")
WORDS = re.compile(r"\b(?:gate|wave|pending|review|reviewed|Cayden|Ramondo|listed for|DECISIONS|orchestrator|agent|queue|"
                   r"checklist|rubric)\b", re.I)
SKIP_KEYS = {"pending_clearance", "rubric_rows"}


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path.lstrip("."), obj


def report(where, text):
    for pat, kind in ((IDS, "id"), (WORDS, "word")):
        for m in pat.finditer(text):
            s = max(0, m.start() - 70)
            print(f"{where} [{kind} {m.group(0)}]: ...{text[s:m.end() + 70]}...")


for f in sorted((ROOT / "charts").glob("s9-*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    for path, text in strings(data):
        report(f"{f.name}:{path}", text)
for rel in ("analysis/s9/takeaways.md", "content/s9.md"):
    for i, line in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), 1):
        report(f"{rel}:{i}", line)
