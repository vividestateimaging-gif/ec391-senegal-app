"""F-20261125-12: render BCEAO 2024 Senegal report PDF p.45 (chart 22, a picture) for a by-eye check of the
eight FDI debt-inflow sectors. The image goes to /tmp, not the repo.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_render45.py
"""
import os

import pypdfium2 as pdfium

ROOT = os.getcwd()
pdf = pdfium.PdfDocument(os.path.join(ROOT, "data", "raw", "bceao", "bceao_bdp_peg_senegal_2024.pdf"))
page = pdf[44]  # PDF p.45
w, h = page.get_size()
img = page.render(scale=2.5).to_pil()
img.save("/tmp/f12_p45.png")
# the upper half usually holds chart 22, save a crop too so the labels are readable
img.crop((0, 0, img.width, int(img.height * 0.55))).save("/tmp/f12_p45_top.png")
print(f"page size {w:.0f} x {h:.0f} pt, image {img.width} x {img.height}, saved /tmp/f12_p45.png and /tmp/f12_p45_top.png")
