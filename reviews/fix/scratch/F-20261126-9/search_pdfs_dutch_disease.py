"""Scratch (F-20261126-9): search every saved raw PDF for "Dutch disease" (and the French names) and print the file,
PDF page index and surrounding text. Decides whether the naming sentence in content/s9.md can cite an approved saved
source (claims-report failed item 2) or must be dropped.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261126-9/search_pdfs_dutch_disease.py
"""
import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"
PAT = re.compile(r"dutch[\s-]*disease|syndrome\s+hollandais|maladie\s+hollandaise|mal\s+hollandais|dutch\s+disease", re.I)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


pdfs = sorted(RAW.rglob("*.pdf")) + sorted(RAW.rglob("*.PDF"))
print("pdf files:", len(pdfs))
hits = 0
for path in pdfs:
    rel = path.relative_to(ROOT)
    try:
        r = PdfReader(str(path))
        n = len(r.pages)
    except Exception as e:  # noqa: BLE001
        print("!! cannot open", rel, e)
        continue
    file_hits = 0
    for i in range(n):
        try:
            t = norm(r.pages[i].extract_text() or "")
        except Exception as e:  # noqa: BLE001
            print("!! page error", rel, i + 1, e)
            continue
        for m in PAT.finditer(t):
            a, b = max(0, m.start() - 300), min(len(t), m.end() + 300)
            print(f"HIT {rel} page {i + 1}: ...{t[a:b]}...")
            hits += 1
            file_hits += 1
    print(f"scanned {rel} ({n} pages, {file_hits} hits)")
    sys.stdout.flush()
print("total hits:", hits)
