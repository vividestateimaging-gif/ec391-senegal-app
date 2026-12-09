"""Throwaway: find AGOA's general end date before and after Public Law 119-103 in the saved US government texts.

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/scan_agoa_end_dates.py
Reads every PDF and text file in data/raw/us_gov_agoa/ (read only) and prints each sentence that names an end date
(a month, day and year from 2025 to 2028) or the sections that set it (506B, 112(g)).
"""
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
DATE = re.compile(r"(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, "
                  r"20(?:25|26|27|28)")
for p in sorted((ROOT / "data" / "raw" / "us_gov_agoa").iterdir()):
    if p.suffix == ".pdf":
        txt = "\n".join(pg.extract_text() or "" for pg in PdfReader(str(p)).pages)
    elif p.suffix == ".txt":
        txt = p.read_text(encoding="utf-8")
    else:
        continue
    flat = re.sub(r"\s+", " ", txt)
    hits = []
    for s in re.split(r"(?<=[.;])\s+", flat):
        if (DATE.search(s) and re.search(r"AGOA|African Growth|preferen|terminat|expir|extend", s, flags=re.I)) \
                or re.search(r"506B|112\(g\)", s):
            hits.append(s.strip()[:400])
    print(f"== {p.name}: {len(hits)} sentence(s)")
    for h in hits[:12]:
        print("   -", h)
