"""Read-only: print every passage of a saved PDF that matches a pattern, with its PDF page and the numbered paragraph
it sits in (the last 'N.NN. Capital' before it on its page), so page text can quote the source's own words.

Usage (from the repo root, -I because it reads a downloaded PDF):
    .venv/bin/python -I reviews/fix/scratch/F-20261207-2/pdf_find.py <pdf path> <regex> [chars of context, default 700]
"""
from __future__ import annotations

import re
import sys

from pypdf import PdfReader

PARA = re.compile(r"(?<![\d.])(\d\.\d{1,2})\.\s+[A-Z]")


def main(path: str, pattern: str, width: int) -> None:
    pages = [re.sub(r"\s+", " ", p.extract_text() or "") for p in PdfReader(path).pages]
    n = 0
    for i, t in enumerate(pages, 1):
        for m in re.finditer(pattern, t, flags=re.I):
            n += 1
            paras = [x.group(1) for x in PARA.finditer(t[:m.start()])]
            print(f"\n--- PDF page {i}, para {paras[-1] if paras else '?'} (match {m.group(0)!r})")
            print(t[max(0, m.start() - width): m.end() + width])
    print(f"\n{n} matches in {len(pages)} pages")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 700)
