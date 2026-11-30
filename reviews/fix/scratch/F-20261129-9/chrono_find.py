"""Read-only: list the BCEAO chronology pages whose text matches a pattern, with a short context (fix F-20261129-9).

Run from the repo root (it reads a downloaded PDF, hence -I):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-9/chrono_find.py "Signature à Dakar du Traité"
Then chrono_rows.py <page> shows which year row each hit sits in.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[4]
PDF = REPO / "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"

pat = re.compile(sys.argv[1], flags=re.I)
for i, pg in enumerate(PdfReader(str(PDF)).pages, start=1):
    flat = re.sub(r"\s+", " ", pg.extract_text() or "")
    for m in pat.finditer(flat):
        a, b = max(0, m.start() - 120), min(len(flat), m.end() + 120)
        print(f"PDF page {i}: ...{flat[a:b]}...")
