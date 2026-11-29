"""Search the BCEAO chronology PDF for the ECOWAS exit and the WAEMU treaty entry into force.

Usage (from the repo root, isolated mode because the PDF is downloaded data):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/search_chronology.py \
        data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf reviews/fix/scratch/F-20261129-1/extracted

Prints pages 124 and 125 (1-indexed PDF pages) from both pypdf and pdfplumber, then every
page and line in the whole file that matches the search patterns. Writes the full text of
every page (both extractors) into the output folder for later reference.
"""
import re
import sys
import unicodedata
from pathlib import Path

import pdfplumber
from pypdf import PdfReader

PATTERNS = {
    "cedeao": r"CEDEAO",
    "ecowas": r"ECOWAS",
    "retrait": r"retrait",
    "sortie": r"sortie",
    "quitt": r"quitt",
    "29 janvier 2025": r"29\s*janvier\s*2025",
    "janvier 2025": r"janvier\s*2025",
    "2025": r"\b2025\b",
    "AES": r"\bAES\b",
    "alliance": r"Alliance\s+des",
    "confederation": r"Conf[ée]d[ée]ration",
    "burkina": r"Burkina",
    "niger": r"\bNiger\b",
    "aout 1994": r"ao[uû]t\s*1994",
    "1er aout": r"1\s*(er)?\s*ao[uû]t",
    "entree en vigueur": r"[Ee]ntr[ée]e\s+en\s+vigueur",
    "traite uemoa": r"Trait[ée].{0,80}UEMOA",
}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s or "")


def main() -> None:
    pdf = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)

    reader = PdfReader(str(pdf))
    n = len(reader.pages)
    print(f"File: {pdf} | pages (pypdf): {n}")
    pypdf_pages = [p.extract_text() or "" for p in reader.pages]

    with pdfplumber.open(str(pdf)) as doc:
        print(f"pages (pdfplumber): {len(doc.pages)}")
        plumber_pages = [p.extract_text() or "" for p in doc.pages]

    with open(out / "chronology_pypdf.txt", "w", encoding="utf-8") as fh:
        for i, t in enumerate(pypdf_pages, start=1):
            fh.write(f"\n===== PDF page {i} =====\n{t}\n")
    with open(out / "chronology_pdfplumber.txt", "w", encoding="utf-8") as fh:
        for i, t in enumerate(plumber_pages, start=1):
            fh.write(f"\n===== PDF page {i} =====\n{t}\n")

    for pg in (124, 125):
        if pg <= n:
            print(f"\n######## PDF page {pg} (pypdf) ########")
            print(pypdf_pages[pg - 1])
            print(f"\n######## PDF page {pg} (pdfplumber) ########")
            print(plumber_pages[pg - 1])

    print("\n######## Whole-file pattern search (pdfplumber lines, pypdf as check) ########")
    for key, pat in PATTERNS.items():
        rx = re.compile(pat, re.IGNORECASE if key not in ("AES",) else 0)
        hits = []
        for i, t in enumerate(plumber_pages, start=1):
            for line in t.splitlines():
                if rx.search(line):
                    hits.append((i, line.strip()))
        pypdf_hit_pages = sorted({i for i, t in enumerate(pypdf_pages, start=1) if rx.search(norm(t))})
        print(f"\n--- {key!r}: {len(hits)} line hits (pdfplumber), pypdf pages {pypdf_hit_pages}")
        for i, line in hits[:60]:
            print(f"  p.{i}: {line}")


if __name__ == "__main__":
    main()
