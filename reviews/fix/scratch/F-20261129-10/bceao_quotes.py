"""F-20261129-10: read-only. Print the passages of a saved PDF that mention oil and gas start-up words.

Usage (from the repo root, isolated mode because the PDF is downloaded data):
  .venv/bin/python -I reviews/fix/scratch/F-20261129-10/bceao_quotes.py <pdf path> [word ...]
Default words: GTA, Tortue, puits, GNL, Sangomar, 11 juin, producteurs, premier gaz, first gas, LNG.
Text is extracted with pypdf, whitespace collapsed, and 220 characters on each side of a hit are printed with the
PDF page number (1-based). Writes nothing.
"""
from __future__ import annotations

import re
import sys

from pypdf import PdfReader

WORDS = ["GTA", "Tortue", "puits", "GNL", "Sangomar", "11 juin", "producteurs", "premier gaz", "first gas", "LNG"]


def main() -> None:
    path = sys.argv[1]
    words = sys.argv[2:] or WORDS
    reader = PdfReader(path)
    print(f"{path}: {len(reader.pages)} pages")
    for i, page in enumerate(reader.pages, start=1):
        text = re.sub(r"\s+", " ", page.extract_text() or "")
        for w in words:
            for m in re.finditer(re.escape(w), text, flags=re.I):
                a, b = max(0, m.start() - 220), min(len(text), m.end() + 220)
                print(f"\n[p.{i}] [{w}] ...{text[a:b]}...")


if __name__ == "__main__":
    main()
