"""Search the FAOLEX copy of Loi 2017-07 (sen165641) for the rule that a firm loses its approval
if it misses the export threshold.

Usage (from the repo root, isolated mode because the PDF is downloaded data):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/search_faolex.py \
        data/raw/sez_official/faolex_sen165641.pdf reviews/fix/scratch/F-20261129-1/extracted

Writes the full text of every page (pypdf and pdfplumber) to the output folder and prints every
line that matches the search patterns, with its PDF page.
"""
import re
import sys
from pathlib import Path

import pdfplumber
from pypdf import PdfReader

PATTERNS = {
    "agrement": r"agr[ée]ment",
    "retrait": r"retrai",
    "retir": r"retir",
    "perte": r"\bperd|perte",
    "decheance": r"d[ée]ch[ée]an",
    "seuil": r"seuil",
    "export": r"export",
    "pourcentage": r"\d+\s*%|pour\s*cent",
    "chiffre d'affaires": r"chiffre\s+d.affaires",
    "sanction": r"sanction",
    "15%": r"15\s*%",
    "3%": r"\b3\s*%",
}


def main() -> None:
    pdf = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(pdf))
    pypdf_pages = [p.extract_text() or "" for p in reader.pages]
    with pdfplumber.open(str(pdf)) as doc:
        plumber_pages = [p.extract_text() or "" for p in doc.pages]
    print(f"File: {pdf} | pages: pypdf {len(pypdf_pages)}, pdfplumber {len(plumber_pages)}")
    print("Characters per page (pypdf):", [len(t) for t in pypdf_pages])
    stem = pdf.stem
    with open(out / f"{stem}_pypdf.txt", "w", encoding="utf-8") as fh:
        for i, t in enumerate(pypdf_pages, start=1):
            fh.write(f"\n===== PDF page {i} =====\n{t}\n")
    with open(out / f"{stem}_pdfplumber.txt", "w", encoding="utf-8") as fh:
        for i, t in enumerate(plumber_pages, start=1):
            fh.write(f"\n===== PDF page {i} =====\n{t}\n")
    for key, pat in PATTERNS.items():
        rx = re.compile(pat, re.IGNORECASE)
        hits = [(i, line.strip()) for i, t in enumerate(plumber_pages, start=1) for line in t.splitlines() if rx.search(line)]
        print(f"\n--- {key!r}: {len(hits)} line hits")
        for i, line in hits[:40]:
            print(f"  p.{i}: {line}")


if __name__ == "__main__":
    main()
