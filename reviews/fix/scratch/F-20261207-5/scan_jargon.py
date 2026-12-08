"""Read-only: list reader-facing chart fields and page lines that use repo jargon words (F-20261207-5).

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261207-5/scan_jargon.py

Complements scan_plain_words.py. It looks for words that often travel with a file path or an internal id,
so a path written without a slash (for example "the clean file macro_wdi") is not missed. Each hit is a lead.
Fields skipped: id, section, type, script, rubric_rows, pending_clearance and the url/retrieved of sources.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SECTIONS = {"1", "2", "5", "6", "gravity"}
PAGES = ["s1", "s2", "s5", "s6", "gravity", "home"]
WORDS = re.compile(
    r"config|manifest|clean file|csv|json|parquet|\bscript\b|t1\d_|\bqueue\b|checker|\bagent\b|\btask\b|"
    r"\brepo\b|folder|pending|clearance|\bbrief\b|\bclaim\b|\bevent [A-Z]\d|takeaways\.md|\.py\b",
    re.I,
)
URL = re.compile(r"https?://\S+")
SKIP_KEYS = {"id", "section", "type", "script", "rubric_rows", "pending_clearance", "url", "retrieved"}


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, "%s[%d]" % (path, i))
    elif isinstance(obj, str):
        yield path.lstrip("."), obj


def main():
    for f in sorted((ROOT / "charts").glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        if str(data.get("section")) not in SECTIONS:
            continue
        for field, text in strings(data):
            text = URL.sub("", text)
            for m in WORDS.finditer(text):
                a, b = max(0, m.start() - 70), min(len(text), m.end() + 70)
                print("CHART %s  %s  <%s>  ...%s..." % (f.stem, field, m.group(0), text[a:b]))
    for name in PAGES:
        p = ROOT / "content" / (name + ".md")
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            text = URL.sub("", line)
            for m in WORDS.finditer(text):
                a, b = max(0, m.start() - 70), min(len(text), m.end() + 70)
                print("PAGE %s line %d  <%s>  ...%s..." % (p.name, i, m.group(0), text[a:b]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
