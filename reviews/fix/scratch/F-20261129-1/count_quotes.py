"""Count each final quote in the whitespace-normalized text of every page (pypdf), so each quote is shown to be
unique in its file and on the page we cite.

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/count_quotes.py data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf data/raw/sez_official/faolex_sen165641.pdf
"""
import logging
import re
import sys

from pypdf import PdfReader

logging.disable(logging.WARNING)

QUOTES = {
    0: ["29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des "
        "États de l'Afrique de l'Ouest (CEDEAO)",
        "Entrée en vigueur du Traité de l'UEMOA",
        "Entrée en vigueur du Traité",
        "quittent"],
    1: ["L’agrément accordé aux entreprises exonérées peut faire l’objet de retrait pour non­respect des critères "
        "d’éligibilité, notamment celui relatif au seuil d’exportation",
        "Les modalités de retrait dudit agrément sont définies par voie réglementaire",
        "seuil d’exportation"],
}


def main() -> None:
    for i, path in enumerate(sys.argv[1:3]):
        pages = [re.sub(r"\s+", " ", p.extract_text() or "") for p in PdfReader(path).pages]
        print(path, f"({len(pages)} pages)")
        for q in QUOTES[i]:
            hits = [(n + 1, t.count(q)) for n, t in enumerate(pages) if q in t]
            print(f"  {sum(k for _, k in hits)} hit(s) on PDF page(s) {[n for n, _ in hits]}: {q[:90]}")


if __name__ == "__main__":
    main()
