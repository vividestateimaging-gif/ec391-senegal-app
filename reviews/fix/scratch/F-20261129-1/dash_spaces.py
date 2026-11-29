"""Are the spaces around the en dash in the two chronology entries real space characters in the PDF text layer?

Prints the characters of the first line of each entry's cell (pdfplumber chars, which include explicit spaces from
the content stream) with their x positions, so we can see whether "29 janvier – Le" and "1er août – Entrée" carry
explicit U+0020 characters or only positional gaps.

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/dash_spaces.py data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf
"""
import sys

import pdfplumber

CELLS = {125: (441.5, 149.5, 625.9, 204.6), 77: (447.8, 267.9, 635.9, 353.9)}


def main() -> None:
    with pdfplumber.open(sys.argv[1]) as doc:
        for pg, bbox in CELLS.items():
            chars = doc.pages[pg - 1].crop(bbox).chars
            top = min(ch["top"] for ch in chars)
            first = sorted([ch for ch in chars if abs(ch["top"] - top) < 2], key=lambda ch: ch["x0"])
            print(f"PDF page {pg}, first line of the cell ({len(first)} chars):")
            print("  " + "".join(ch["text"] for ch in first))
            for ch in first[:20]:
                print(f"    {ch['text']!r:6} U+{ord(ch['text'][0]):04X} x0={ch['x0']:.1f} x1={ch['x1']:.1f} font={ch['fontname']}")


if __name__ == "__main__":
    main()
