"""Scan section 3 reader-facing text for file paths and internal ids (decision DF10, plain words).

Usage: .venv/bin/python reviews/fix/scratch/F-20261207-4/scan_plain_words.py

Looks at every string in charts/s3-*.json except provenance fields (script, pending_clearance, source url,
retrieved, id, section, rubric_rows), every line of content/s3.md, and every line of analysis/s3/takeaways.md
with inline code removed (inline-code provenance paths may stay there, per the task notes).
Standard library only.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SKIP_KEYS = {"script", "pending_clearance", "url", "retrieved", "id", "section", "rubric_rows"}
PATH_LIKE = re.compile(
    r"(?:config/|data/clean|data/raw|analysis/|scripts/|charts/|app/|class_links|product_groups|peers\.json"
    r"|\b[\w\-]+\.(?:csv|json|py|md)\b)"
)
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+|E12)\b")
CODE = re.compile(r"`[^`]*`")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v, path + "[]")
    elif isinstance(obj, str):
        yield path.lstrip("."), obj


def hits(text):
    return sorted(set(PATH_LIKE.findall(text) + INTERNAL_ID.findall(text)))


def main():
    total = 0
    for f in sorted((ROOT / "charts").glob("s3-*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for path, text in strings(data):
            h = hits(text)
            if h:
                total += 1
                snippet = text if len(text) <= 160 else text[:157] + "..."
                print("%s  %s  %s\n    %s" % (f.name, path, ", ".join(h), snippet))
    for rel in ("content/s3.md", "analysis/s3/takeaways.md"):
        f = ROOT / rel
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            prose = CODE.sub("", line) if rel.endswith("takeaways.md") else line
            h = hits(prose)
            if h:
                total += 1
                print("%s line %d  %s" % (rel, i, ", ".join(h)))
    print("total hits:", total)
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
