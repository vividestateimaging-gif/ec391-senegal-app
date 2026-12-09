"""Throwaway: print the sentences of the saved May 2026 proclamation (Federal Register 2026-10398) that set AGOA's general
end date, to write check_numbers.py's regex against the real text.

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/print_proclamation.py
Reads data/raw/us_gov_agoa/federal_register_2026-10398.pdf (read only).
"""
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
pdf = ROOT / "data" / "raw" / "us_gov_agoa" / "federal_register_2026-10398.pdf"
flat = re.sub(r"\s+", " ", " ".join(p.extract_text() or "" for p in PdfReader(str(pdf)).pages))
for m in re.finditer(r"[^.]{0,400}(?:remain in effect through|section 506B|section 112\(g\))[^.]{0,300}\.", flat):
    print("-", m.group(0).strip(), "\n")
