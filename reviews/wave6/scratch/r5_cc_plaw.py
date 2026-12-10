"""r5_cc_plaw.py (T6.3-T5.2 run 2): print PDF pages 15 and 24 of Public Law 119-103 in full, to read the
AGOA extension section word for word. Read-only. Run: .venv/bin/python reviews/wave6/scratch/r5_cc_plaw.py
"""
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import logging
logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r5_cc_sources as base  # noqa: E402

p = os.path.join(base.ROOT, "data/raw/us_public_law_119_103/PLAW-119publ103.pdf")
pages = base.pdf_pages(p)
print("pages:", len(pages))
for pn in (15, 24):
    t = base.norm(pages[pn - 1])
    print("=" * 80)
    print(f"PDF page {pn}:")
    print(t)
