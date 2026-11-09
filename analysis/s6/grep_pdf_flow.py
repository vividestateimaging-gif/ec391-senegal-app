"""Print text around each match of a regular expression in a PDF in data/raw, with whitespace
collapsed (some BCEAO pages extract one word per line). Exploration only, writes nothing.

Reads untrusted downloaded PDFs, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/grep_pdf_flow.py data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf "Woodside" 400 [first_page last_page]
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
width = int(sys.argv[3]) if len(sys.argv) > 3 else 300
reader = PdfReader(str(path))
first = int(sys.argv[4]) if len(sys.argv) > 4 else 1
last = int(sys.argv[5]) if len(sys.argv) > 5 else len(reader.pages)
for i in range(first, last + 1):
    try:
        text = reader.pages[i - 1].extract_text() or ""
    except Exception as exc:  # noqa: BLE001
        print(f"p.{i}: extract failed {exc}")
        continue
    flat = re.sub(r"\s+", " ", text)
    for m in pat.finditer(flat):
        lo, hi = max(0, m.start() - width), min(len(flat), m.end() + width)
        print(f"--- PDF p.{i} of {len(reader.pages)}")
        print(flat[lo:hi])
