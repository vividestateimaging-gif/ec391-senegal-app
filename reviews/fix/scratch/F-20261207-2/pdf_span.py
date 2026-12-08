"""Read-only: print the text of a saved PDF between two patterns (pages joined, whitespace collapsed), with the PDF
page where each numbered paragraph starts.

Usage (from the repo root, -I because it reads a downloaded PDF):
    .venv/bin/python -I reviews/fix/scratch/F-20261207-2/pdf_span.py <pdf path> <start regex> <end regex>
"""
from __future__ import annotations

import re
import sys

from pypdf import PdfReader

PARA = re.compile(r"(?<![\d.])(\d\.\d{1,2})\.\s+[A-Z]")


def main(path: str, start: str, end: str) -> None:
    pages = [re.sub(r"\s+", " ", p.extract_text() or "") for p in PdfReader(path).pages]
    offsets, pos = [], 0
    for t in pages:
        offsets.append(pos)
        pos += len(t) + 1
    text = " ".join(pages)
    s = re.search(start, text)
    if not s:
        raise SystemExit(f"start pattern {start!r} not found")
    e = re.search(end, text[s.end():])
    stop = s.end() + e.start() if e else len(text)

    def page_of(i: int) -> int:
        return max(k for k, o in enumerate(offsets) if o <= i) + 1

    print(f"from PDF page {page_of(s.start())} to {page_of(stop)}")
    for m in PARA.finditer(text, s.start(), stop):
        print(f"  para {m.group(1)} starts on PDF page {page_of(m.start())}")
    print()
    print(text[s.start():stop])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
