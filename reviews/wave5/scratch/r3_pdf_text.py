"""Extract the text of Ramondo's guidelines PDF (read-only) to stdout.

Tries pypdf, then pdfminer, then PyMuPDF. Prints which library worked.
Run: .venv/bin/python -I reviews/wave5/scratch/r3_pdf_text.py
"""
import sys

PDF = ("/Users/caydenkhullar/Library/Mobile Documents/com~apple~CloudDocs/"
       "School (Jun sem 1) working icloud/EC391 - International Trade/materials/"
       "Guidelines Country Team App (UPDATED)/GUIDELINES_country_app_F26_v2.pdf")


def try_pypdf():
    from pypdf import PdfReader  # noqa
    r = PdfReader(PDF)
    out = []
    for i, p in enumerate(r.pages):
        out.append(f"\n===== PAGE {i + 1} =====\n")
        out.append(p.extract_text() or "")
    return "pypdf", "".join(out)


def try_pdfminer():
    from pdfminer.high_level import extract_text  # noqa
    return "pdfminer", extract_text(PDF)


def try_fitz():
    import fitz  # noqa
    doc = fitz.open(PDF)
    out = []
    for i, p in enumerate(doc):
        out.append(f"\n===== PAGE {i + 1} =====\n")
        out.append(p.get_text())
    return "pymupdf", "".join(out)


for fn in (try_pypdf, try_pdfminer, try_fitz):
    try:
        lib, text = fn()
        print(f"[extracted with {lib}]")
        print(text)
        sys.exit(0)
    except Exception as e:  # noqa
        print(f"[{fn.__name__} failed: {type(e).__name__}: {e}]", file=sys.stderr)

print("[no PDF library available]")
sys.exit(1)
