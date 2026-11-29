"""Render one PDF page to PNG for visual checks. Usage: r3_render_page.py <rel pdf> <page 1-based> <out name> [zoom]"""
import sys, os
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
zoom = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
dst = os.path.join(ROOT, "reviews/wave5/scratch/r3_out", out)
try:
    import fitz
    doc = fitz.open(os.path.join(ROOT, pdf))
    pg = doc[page - 1]
    pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    pix.save(dst)
    print("fitz ok", dst)
except ImportError:
    import pdfplumber
    with pdfplumber.open(os.path.join(ROOT, pdf)) as p:
        im = p.pages[page - 1].to_image(resolution=int(72 * zoom))
        im.save(dst)
        print("pdfplumber ok", dst)
