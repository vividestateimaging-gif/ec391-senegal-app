"""Print the text around the LNG quote on PDF page 44 of BCEAO's March 2026 monetary policy report, so the page sentence
describes the paragraph correctly. Read-only. Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/print_bceao_p44.py
"""
import pathlib
import re

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
PDF = ROOT / "data" / "raw" / "bceao" / "T1.6" / "bceao_rpm_2026_03.pdf"
QUOTE = "expéditions de gaz naturel liquéfié"

reader = PdfReader(str(PDF))
print("pages:", len(reader.pages))
for n in (43, 44, 45):
    text = reader.pages[n - 1].extract_text() or ""
    flat = re.sub(r"\s+", " ", text)
    if QUOTE in flat:
        i = flat.index(QUOTE)
        print(f"--- PDF page {n}: quote found")
        print(flat[max(0, i - 1200): i + 600])
    else:
        print(f"--- PDF page {n}: quote not on this page")
