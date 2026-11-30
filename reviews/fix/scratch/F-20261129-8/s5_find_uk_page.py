"""F-20261129-8 step 5: find the UK sentence ("dual role as a large market and an investment hub") and the European
conduit sentence in the WIR 2026 chapter I file and in the full WIR 2026 report. Prints the PDF page (1-based) of each
hit and the page's last short lines, where the printed page number usually sits.

Reads downloaded PDFs, so run isolated from the repo root:
  .venv/bin/python -I reviews/fix/scratch/F-20261129-8/s5_find_uk_page.py
"""
import logging
import os
import re
import unicodedata

from pypdf import PdfReader

logging.disable(logging.WARNING)
ROOT = os.getcwd()
FILES = ["data/raw/unctad_wir/wir2026_ch01_en.pdf", "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf"]
PHRASES = ["dual role as a large market and an investment hub", "conduit flows in major european financial centres",
           "united kingdom"]


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", s).lower()


for f in FILES:
    r = PdfReader(os.path.join(ROOT, f))
    print(f"\n{f}: {len(r.pages)} pages")
    texts = [r.pages[i].extract_text() or "" for i in range(len(r.pages))]
    for ph in PHRASES:
        hits = [i + 1 for i, t in enumerate(texts) if ph in norm(t)]
        print(f"  {ph!r}: PDF pages {hits[:12]}{' ...' if len(hits) > 12 else ''}")
    for ph in PHRASES[:2]:
        for i, t in enumerate(texts):
            if ph in norm(t):
                lines = [ln.strip() for ln in t.splitlines() if ln.strip()]
                nums = [ln for ln in lines if re.fullmatch(r"\d{1,3}", ln)]
                print(f"  page {i + 1}: standalone numbers on the page {nums}, first line {lines[0][:60]!r}, "
                      f"last line {lines[-1][:60]!r}")
                k = norm(t).find(ph)
                print(f"    context: ...{norm(t)[max(0, k - 160):k + len(ph) + 20]}...")
