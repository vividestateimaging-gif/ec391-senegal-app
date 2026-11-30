"""Read-only: which year row holds each dated entry on given pages of the BCEAO chronology (fix F-20261129-9).

For each page: every text piece with its position (PDF coordinates, y falls going down the page), plus every
horizontal rule the page draws (thin filled rectangles and stroked lines), which are the borders between year rows.
An entry belongs to the year whose label sits between the same two horizontal rules.
Run from the repo root (it reads a downloaded PDF, hence -I):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-9/chrono_rows.py 85 86
"""
from __future__ import annotations

import sys
from pathlib import Path

from pypdf import PdfReader
from pypdf.generic import ContentStream

REPO = Path(__file__).resolve().parents[4]
PDF = REPO / "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"


def mult(a, b):
    """3x3 affine product of PDF matrices [a b c d e f] (a then b)."""
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def apply(m, x, y):
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def rules(reader: PdfReader, page) -> list[tuple[float, float, float, str]]:
    """Horizontal rules: (y, x0, x1, kind)."""
    out = []
    ops = ContentStream(page.get_contents(), reader).operations
    ctm = [1, 0, 0, 1, 0, 0]
    stack = []
    path: list = []
    cur = None
    for operands, op in ops:
        op = op.decode() if isinstance(op, bytes) else op
        if op == "q":
            stack.append(ctm[:])
        elif op == "Q":
            ctm = stack.pop() if stack else [1, 0, 0, 1, 0, 0]
        elif op == "cm":
            ctm = mult([float(v) for v in operands], ctm)
        elif op == "re":
            x, y, w, h = (float(v) for v in operands)
            path.append(("re", apply(ctm, x, y), apply(ctm, x + w, y + h)))
        elif op == "m":
            cur = apply(ctm, float(operands[0]), float(operands[1]))
        elif op == "l" and cur is not None:
            nxt = apply(ctm, float(operands[0]), float(operands[1]))
            path.append(("line", cur, nxt))
            cur = nxt
        elif op in ("f", "F", "f*", "S", "s", "B", "B*", "b", "b*", "n"):
            if op != "n":
                for kind, p0, p1 in path:
                    (x0, y0), (x1, y1) = p0, p1
                    if kind == "re" and abs(y1 - y0) < 3 and abs(x1 - x0) > 20:
                        out.append((round((y0 + y1) / 2, 1), round(min(x0, x1), 1), round(max(x0, x1), 1), f"rect {op}"))
                    elif kind == "line" and abs(y1 - y0) < 0.5 and abs(x1 - x0) > 20:
                        out.append((round(y0, 1), round(min(x0, x1), 1), round(max(x0, x1), 1), f"line {op}"))
            path = []
            cur = None
    return out


def main(page_numbers: list[int]) -> None:
    reader = PdfReader(str(PDF))
    for pn in page_numbers:
        page = reader.pages[pn - 1]
        pieces: list[tuple[float, float, str]] = []

        def visit(text, cm, tm, font, size):
            t = " ".join(text.split())
            if t:
                x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
                y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
                pieces.append((round(y, 1), round(x, 1), t))

        page.extract_text(visitor_text=visit)
        items = [(y, x, "TEXT", t) for y, x, t in pieces] + [(y, x0, "RULE", f"{kind} to x={x1}") for y, x0, x1, kind in
                                                             rules(reader, page)]
        print(f"\n===== PDF page {pn}, box {page.mediabox}")
        for y, x, kind, t in sorted(items, key=lambda z: (-z[0], z[1])):
            print(f"  y={y:7.1f} x={x:6.1f} {kind:4s} {t[:110]}")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
