"""Peek at word positions in an ANSD BMSCE table row (to design a column parser). Read-only.
Usage: .venv/bin/python -I reviews/wave6/scratch/r5_ansd_peek.py <pdf> <page> <row label>"""
import sys

import pdfplumber

pdf, page, label = sys.argv[1], int(sys.argv[2]), sys.argv[3]
with pdfplumber.open(pdf) as p:
    pg = p.pages[page - 1]
    words = pg.extract_words(x_tolerance=1, y_tolerance=2, keep_blank_chars=False)
    lab = [w for w in words if w["text"] == label.split()[0]]
    for w0 in lab:
        row = sorted([w for w in words if abs(w["top"] - w0["top"]) < 2.5], key=lambda w: w["x0"])
        print("ROW top", round(w0["top"], 1))
        prev = None
        for w in row:
            gap = None if prev is None else round(w["x0"] - prev["x1"], 2)
            print(f"   {w['text']!r:>14} x0={w['x0']:.1f} x1={w['x1']:.1f} gap={gap}")
            prev = w
    hdr = [w for w in words if w["text"].lower().startswith(("sept", "juin", "juil", "août", "aout", "janv", "févr", "fevr", "mars", "avr", "mai", "oct", "nov", "déc", "dec"))]
    print("HEADER", [(w["text"], round(w["x0"], 1), round(w["x1"], 1), round(w["top"], 1)) for w in hdr[:12]])
