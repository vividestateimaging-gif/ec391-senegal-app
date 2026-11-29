"""Print the code points of the non-ASCII characters and apostrophes in the candidate quotes, as the PDF text
layer gives them (pypdf, whole page, and pdfplumber, the entry's cell), and check each candidate quote against
both extractions with the builder's own rule (collapse whitespace, then substring match).

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/codepoints.py \
        data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf data/raw/sez_official/faolex_sen165641.pdf
"""
import re
import sys
import unicodedata

import pdfplumber
from pypdf import PdfReader

CHRONO_QUOTES = {
    # (PDF page, cell bbox from layout_check2.py): candidate quotes
    (125, (441.5, 149.5, 625.9, 204.6)): [
        "29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des "
        "États de l'Afrique de l'Ouest (CEDEAO)",
        "Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des États de "
        "l'Afrique de l'Ouest (CEDEAO)",
    ],
    (77, (447.8, 267.9, 635.9, 353.9)): [
        "1er août – Entrée en vigueur du Traité de l'UEMOA",
        "Entrée en vigueur du Traité de l'UEMOA",
    ],
}
FAOLEX_QUOTES = {
    2: [
        "peut faire l’objet de retrait pour non­respect des critères d’éligibilité, notamment celui relatif au "
        "seuil d’exportation",
        "notamment celui relatif au seuil d’exportation",
    ],
}


def ws(s: str) -> str:
    return re.sub(r"\s+", " ", s or "")


def show(label: str, s: str) -> None:
    odd = sorted({ch for ch in s if ord(ch) > 127 or ch in "'`"})
    print(f"  {label}: " + ", ".join(f"{ch!r} U+{ord(ch):04X} {unicodedata.name(ch, '?')}" for ch in odd))


def main() -> None:
    chrono, faolex = sys.argv[1], sys.argv[2]
    r = PdfReader(chrono)
    with pdfplumber.open(chrono) as doc:
        for (pg, bbox), quotes in CHRONO_QUOTES.items():
            t_pypdf = ws(r.pages[pg - 1].extract_text())
            t_cell = ws(doc.pages[pg - 1].crop(bbox).extract_text())
            print(f"\nChronology PDF page {pg}, cell {bbox}")
            print(f"  cell text: {t_cell}")
            show("cell characters", t_cell)
            for q in quotes:
                qq = ws(q)
                print(f"  quote: {qq}")
                show("quote characters", qq)
                print(f"    in pypdf page text: {qq in t_pypdf} | in pdfplumber cell text: {qq in t_cell}")
    r2 = PdfReader(faolex)
    with pdfplumber.open(faolex) as doc:
        for pg, quotes in FAOLEX_QUOTES.items():
            t_pypdf = ws(r2.pages[pg - 1].extract_text())
            t_pl = ws(doc.pages[pg - 1].extract_text())
            i = t_pl.find("agrément accordé")
            print(f"\nFAOLEX sen165641 PDF page {pg}: {t_pl[i - 3:i + 260]}")
            show("page characters near the rule", t_pl[i - 3:i + 260])
            for q in quotes:
                qq = ws(q)
                print(f"  quote: {qq}")
                print(f"    in pypdf page text: {qq in t_pypdf} | in pdfplumber page text: {qq in t_pl}")

    # the apostrophes the builder already uses for chronology quotes that pdftotext matched in Wave 1
    src = open("scripts/t15_policy/build_blocs_facts.py", encoding="utf-8").read()
    for frag in ("Création de l", "Traité instituant l", "Union Douanière de l"):
        j = src.find(frag)
        ch = src[j + len(frag)]
        print(f"\nbuilder quote '{frag}…' is followed by {ch!r} U+{ord(ch):04X}")


if __name__ == "__main__":
    main()
