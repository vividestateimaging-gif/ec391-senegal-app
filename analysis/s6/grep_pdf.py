"""Print the lines of a PDF in data/raw that match a regular expression, with page numbers
(exploration only, writes nothing). Context lines before and after each match are shown.

Reads untrusted downloaded PDFs, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/grep_pdf.py data/raw/unctad_wir/t17_unctad_wir2019_en.pdf "financial cent" 2
"""
import logging
import pathlib
import re
import sys

from pypdf import PdfReader

logging.disable(logging.WARNING)
ROOT = pathlib.Path(__file__).resolve().parents[2]
path = ROOT / sys.argv[1]
if ROOT / "data" / "raw" not in path.resolve().parents:
    raise SystemExit("only files under data/raw/")
pat = re.compile(sys.argv[2], re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 1
reader = PdfReader(str(path))
for i, page in enumerate(reader.pages, start=1):
    try:
        lines = (page.extract_text() or "").splitlines()
    except Exception as exc:  # noqa: BLE001
        print(f"p.{i}: extract failed {exc}")
        continue
    for j, line in enumerate(lines):
        if pat.search(line):
            lo, hi = max(0, j - ctx), min(len(lines), j + ctx + 1)
            print(f"--- p.{i} line {j}")
            for k in range(lo, hi):
                print(("> " if k == j else "  ") + lines[k].strip()[:240])
