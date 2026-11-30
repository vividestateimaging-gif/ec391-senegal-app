"""Read-only: positions of the text pieces on PDF page 86 of the BCEAO chronology (fix F-20261129-9).

Prints each text piece that starts a dated entry, or is a year label, with its x and y position on the page
(PDF coordinates: y falls as you go down the page). This shows which year row (1999 or 2000) holds the entry
"1er janvier – Entrée en vigueur de l'Union Douanière de l'UEMOA".
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261129-9/chrono_p86_layout.py
"""
from __future__ import annotations

import re
from pathlib import Path

from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[4]
PDF = REPO / "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"
PAGE = 86
pieces: list[tuple[float, float, str]] = []


def visit(text, cm, tm, font, size):
    t = text.strip()
    if not t:
        return
    # position = text matrix times current matrix (only translation matters here)
    x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
    y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
    pieces.append((round(y, 1), round(x, 1), t))


page = PdfReader(str(PDF)).pages[PAGE - 1]
page.extract_text(visitor_text=visit)
print(f"PDF page {PAGE}: {len(pieces)} text pieces, page box {page.mediabox}")
for y, x, t in sorted(pieces, key=lambda z: (-z[0], z[1])):
    if re.fullmatch(r"(?:19|20)\d{2}", t) or re.match(r"^(?:\d{1,2}(?:er)?(?:-\d{1,2})?\s+\w+|Janvier|Février|Mars)\s*[–-]", t) \
            or "Douani" in t:
        print(f"  y={y:7.1f}  x={x:6.1f}  {t[:90]}")
