"""Print the text pypdf and pdfplumber extract from one PDF page, and whether a phrase is in each (normalized as
scripts/t16_profile_data.py does). Usage: .venv/bin/python -I reviews/fix/scratch/F-20261129-5/dump_page.py <pdf> <page> <phrase>
"""
import re
import sys
import unicodedata


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ")
    s = re.sub(r"[‐‑‒–—―­-]", "", s)
    s = re.sub(r"\s+", "", s)
    return s.lower()


def main() -> None:
    path, page, phrase = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    from pypdf import PdfReader
    t1 = PdfReader(path).pages[page - 1].extract_text() or ""
    print(f"== pypdf page {page}: {len(t1)} chars, phrase found: {norm(phrase) in norm(t1)}")
    print(t1[:1500])
    try:
        import pdfplumber
    except ImportError:
        print("== pdfplumber not installed")
        return
    with pdfplumber.open(path) as pdf:
        t2 = pdf.pages[page - 1].extract_text() or ""
    print(f"\n== pdfplumber page {page}: {len(t2)} chars, phrase found: {norm(phrase) in norm(t2)}")
    for line in t2.splitlines():
        if "GAZ" in line.upper() or "HUILES BRUTES" in line.upper() or "Tableau" in line or "TABLEAU" in line.upper():
            print("   ", line)


if __name__ == "__main__":
    main()
