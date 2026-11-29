"""Scratch (F-20261126-9): find the BCEAO 2024 sentence on crude export volume shares by destination.
Prints every PDF page (1-based index) of the saved BCEAO 2024 Senegal balance of payments report that contains
"65,0%" with the normalized text around it, so the quote for timeline_facts.py is copied from the file, not typed.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261126-9/find_bceao_crude_shares.py
"""
import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
FILES = ["data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf"]


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


for rel in FILES:
    path = ROOT / rel
    print("==", rel, "exists" if path.exists() else "MISSING")
    if not path.exists():
        continue
    r = PdfReader(str(path))
    print("pages:", len(r.pages))
    for i, p in enumerate(r.pages, 1):
        t = norm(p.extract_text() or "")
        for m in re.finditer(r"65,0\s*%", t):
            a, b = max(0, m.start() - 400), min(len(t), m.end() + 400)
            print(f"-- page {i}: ...{t[a:b]}...")
    sys.stdout.flush()
