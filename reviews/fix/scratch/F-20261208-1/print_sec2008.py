"""Throwaway: print section 2008 (AGOA extension) of the saved Public Law 119-103, to check which date is AGOA's general
end date and which belongs to the regional apparel provision.

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/print_sec2008.py
Reads data/raw/us_public_law_119_103/PLAW-119publ103.pdf (read only).
"""
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
pdf = ROOT / "data" / "raw" / "us_public_law_119_103" / "PLAW-119publ103.pdf"
pages = [p.extract_text() or "" for p in PdfReader(str(pdf)).pages]
txt = "\n".join(pages)
m = re.search(r"SEC\. 2008\. EXTENSION OF AFRICAN GROWTH AND OPPORTUNITY ACT\.(.*?)SEC\. 2009\.", txt, flags=re.S)
print(m.group(0) if m else "section 2008 not found")
print("---- pages carrying it:", [i + 1 for i, p in enumerate(pages) if "SEC. 2008" in p or "506B" in p])
