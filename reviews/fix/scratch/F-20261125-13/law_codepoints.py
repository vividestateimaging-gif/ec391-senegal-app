"""F-20261125-13 scratch: show the exact characters around the zone law's target list and Article 12 (read only).

Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-13/law_codepoints.py data/raw/sez_official/faolex_sen165640.pdf
"""
import re
import sys
import unicodedata

from pypdf import PdfReader

txt = " ".join((pg.extract_text() or "") for pg in PdfReader(sys.argv[1]).pages)
txt = re.sub(r"\s+", " ", txt)
for anchor in ("vers le d", "notamment dans les secteurs"):
    i = txt.find(anchor)
    print("=" * 80, anchor, i)
    if i < 0:
        continue
    snippet = txt[i:i + 260]
    print(repr(snippet))
    odd = sorted({ch for ch in snippet if ord(ch) > 127 or ch in ";:"})
    for ch in odd:
        print(f"  U+{ord(ch):04X} {unicodedata.name(ch, '?')}")
