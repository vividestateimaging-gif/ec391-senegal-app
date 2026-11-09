"""Check that every text citation in analysis/s6/citations.py is on its cited PDF page.

Whitespace and typographic apostrophes are normalised before matching. Also checks each file has a row in
data/MANIFEST.csv. Prints PASS/FAIL. Exit code 1 on any failure. Not part of the build (it reads raw PDFs).
Reads untrusted downloaded PDFs, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/verify_citations.py
"""
from __future__ import annotations

import logging
import pathlib
import re
import sys

import pandas as pd
from pypdf import PdfReader

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import citations as ci  # noqa: E402

logging.disable(logging.WARNING)
ROOT = HERE.parents[1]


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


man = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
cache: dict[tuple[str, int], str] = {}
fails = 0
for key, (file, pg, phrase, what) in ci.CITES.items():
    if (file, pg) not in cache:
        reader = PdfReader(str(ROOT / file))
        cache[(file, pg)] = norm(reader.pages[pg - 1].extract_text() or "")
    found = norm(phrase) in cache[(file, pg)]
    listed = bool((man["file"] == file).any())
    ok = found and listed
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + f"{key}: {file} PDF p.{pg} phrase found={found}, manifest={listed} ({what})")
print(f"\n{fails} check(s) failed")
sys.exit(1 if fails else 0)
