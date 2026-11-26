"""F-20261125-9 scratch: print the text of the first page of a PDF (to read a paper's title as printed).

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261125-9/pdf_first_page.py <pdf path>
Reads a downloaded (untrusted) file, so run it in isolated mode. Writes nothing.
"""
import logging
import sys

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
reader = PdfReader(sys.argv[1])
print(f"pages: {len(reader.pages)}")
text = reader.pages[0].extract_text() or ""
print(text[:1500])
for ch, name in (("—", "em dash"), ("–", "en dash"), (":", "colon")):
    print(f"{name} on page 1: {text.count(ch)}")
