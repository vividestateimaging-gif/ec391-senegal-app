"""Read-only: print the plain text pypdf extracts from given pages of a saved PDF (whitespace collapsed unless
--raw), to see the reading order.

Usage (from the repo root, -I because it reads a downloaded PDF):
    .venv/bin/python -I reviews/fix/scratch/F-20261207-2/pdf_page_text.py <pdf path> <page> [<page> ...] [--raw]
"""
from __future__ import annotations

import re
import sys

from pypdf import PdfReader


def main(path: str, pages: list[int], raw: bool) -> None:
    reader = PdfReader(path)
    for p in pages:
        t = reader.pages[p - 1].extract_text() or ""
        print(f"===== PDF page {p}")
        print(t if raw else re.sub(r"\s+", " ", t))


if __name__ == "__main__":
    args = [a for a in sys.argv[2:] if a != "--raw"]
    main(sys.argv[1], [int(a) for a in args], "--raw" in sys.argv)
