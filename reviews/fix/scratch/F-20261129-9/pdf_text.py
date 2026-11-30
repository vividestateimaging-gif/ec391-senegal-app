"""Read-only: print the text of a saved PDF, page by page, whitespace flattened (fix F-20261129-9).

Run from the repo root (it reads a downloaded PDF, hence -I):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-9/pdf_text.py data/raw/ecowas/<file>.pdf
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[4]
for i, pg in enumerate(PdfReader(str(REPO / sys.argv[1])).pages, start=1):
    print(f"--- PDF page {i}")
    print(re.sub(r"\s+", " ", pg.extract_text() or ""))
