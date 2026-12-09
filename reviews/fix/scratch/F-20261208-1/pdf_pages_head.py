"""Print the page count and the first N characters of each page of a downloaded PDF (read only, untrusted data).

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/pdf_pages_head.py <file.pdf> [chars]
"""
import logging
import re
import sys

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)  # font warnings are noise here

path = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 600
pages = PdfReader(path).pages
print(f"{len(pages)} page(s)")
for i, pg in enumerate(pages, 1):
    t = re.sub(r"\s+", " ", pg.extract_text() or "")
    print(f"--- page {i} ({len(t)} chars): {t[:n]}")
