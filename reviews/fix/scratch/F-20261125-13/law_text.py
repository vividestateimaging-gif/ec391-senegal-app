"""F-20261125-13 scratch: print the text of the 2017 zone laws (read only) to see whether they list target sectors.

Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-13/law_text.py <pdf> [<pdf> ...]
"""
import re
import sys

from pypdf import PdfReader

for path in sys.argv[1:]:
    print("=" * 100)
    print(path)
    r = PdfReader(path)
    for i, pg in enumerate(r.pages, 1):
        t = pg.extract_text() or ""
        t = re.sub(r"[ \t]+", " ", t)
        print(f"----- page {i} ({len(t)} chars)")
        print(t)
