"""Read-only: strip the tags of a saved HTML file, collapse whitespace and print each passage around a pattern.

Usage (from the repo root, -I because it reads a downloaded file):
    .venv/bin/python -I reviews/fix/scratch/F-20261207-2/html_find.py <html path> <regex> [<width>]
"""
from __future__ import annotations

import html
import re
import sys


def main(path: str, pattern: str, width: int) -> None:
    raw = open(path, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    hits = list(re.finditer(pattern, text, re.I))
    print(f"{len(hits)} hits in {len(text)} characters")
    last = -1
    for m in hits:
        if m.start() < last:
            continue
        a, b = max(0, m.start() - width), min(len(text), m.end() + width)
        print(f"--- at {m.start()}: ...{text[a:b]}...")
        last = b


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 400)
