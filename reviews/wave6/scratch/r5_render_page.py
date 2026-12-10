"""r5_render_page: render one PDF page to a PNG under reviews/wave6/scratch/ (for by-eye checks of charts in PDFs).
Usage: .venv/bin/python -I reviews/wave6/scratch/r5_render_page.py <pdf> <page (1-based)> <out name> [scale] [crop: l,t,r,b fractions]"""
import os
import sys

import pypdfium2 as pdfium

SCR = os.path.dirname(os.path.abspath(__file__))
pdf, page, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
scale = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
doc = pdfium.PdfDocument(pdf)
img = doc[page - 1].render(scale=scale).to_pil()
if len(sys.argv) > 5:
    l, t, r, b = [float(x) for x in sys.argv[5].split(",")]
    w, h = img.size
    img = img.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
out = os.path.join(SCR, name if name.startswith("r5_") else "r5_" + name)
img.save(out)
print(out, img.size)
