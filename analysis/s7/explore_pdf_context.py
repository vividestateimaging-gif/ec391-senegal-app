"""Print text around keywords in the saved 2017 WTO review PDFs (read only, for checking the brief). Prints only.

Run: .venv/bin/python -I analysis/s7/explore_pdf_context.py <w2|w3> <keyword> [width]
"""
from __future__ import annotations

import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = {"w2": ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
         "w3": ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf"}
which, kw = sys.argv[1], sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 400
for i, pg in enumerate(PdfReader(str(FILES[which])).pages, start=1):
    t = re.sub(r"\s+", " ", pg.extract_text() or "")
    for m in re.finditer(re.escape(kw), t, flags=re.I):
        print(f"--- PDF p.{i}: ...{t[max(0, m.start() - width // 2): m.end() + width]}...")
