"""Print the text of chosen pages of a PDF in data/raw (exploration only, writes nothing).

Reads untrusted downloaded PDFs, so run in isolated mode, with the PDF path relative to the
project root and the 1-based page numbers as arguments:
Run: .venv/bin/python -I analysis/s6/show_pdf_pages.py data/raw/unctad_wir/wir2026_ch01_en.pdf 3 5
"""
import logging
import pathlib
import sys

from pypdf import PdfReader

logging.disable(logging.WARNING)
ROOT = pathlib.Path(__file__).resolve().parents[2]
path = ROOT / sys.argv[1]
if ROOT / "data" / "raw" not in path.resolve().parents:
    raise SystemExit("only files under data/raw/")
reader = PdfReader(str(path))
for p in sys.argv[2:]:
    i = int(p)
    print(f"===== {sys.argv[1]} PDF page {i} of {len(reader.pages)}")
    print(reader.pages[i - 1].extract_text())
