"""Search saved raw PDFs, HTML and text files for 'cedi' (Ghana's currency) and for Ghana oil statements in IMF and
World Bank files, printing the file, PDF page and context. Read-only.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/search_cedi.py
"""
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"
PAT = re.compile(r"\bcedi", re.I)


def flat(t):
    return re.sub(r"\s+", " ", t or "")


for sub in ("imf", "imf_country_reports", "worldbank", "bceao", "wto_docs", "unctad_wir", "wto"):
    base = RAW / sub
    if not base.exists():
        continue
    for path in sorted(base.rglob("*")):
        if path.suffix.lower() == ".pdf":
            try:
                r = PdfReader(str(path))
            except Exception as ex:  # noqa: BLE001
                print("could not read", path, ex)
                continue
            for i, page in enumerate(r.pages):
                try:
                    txt = flat(page.extract_text())
                except Exception:  # noqa: BLE001
                    continue
                for m in PAT.finditer(txt):
                    s, e = max(0, m.start() - 200), min(len(txt), m.end() + 200)
                    print(f"{path.relative_to(ROOT)} [pdf p.{i + 1}] ...{txt[s:e]}...")
                    print("-" * 60)
                    break
        elif path.suffix.lower() in (".html", ".txt"):
            txt = flat(re.sub(r"<[^>]+>", " ", path.read_text(encoding="utf-8", errors="replace")))
            for m in PAT.finditer(txt):
                s, e = max(0, m.start() - 200), min(len(txt), m.end() + 200)
                print(f"{path.relative_to(ROOT)} ...{txt[s:e]}...")
                print("-" * 60)
                break
