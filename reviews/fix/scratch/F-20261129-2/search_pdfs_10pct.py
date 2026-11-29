"""Search the saved IMF Country Report 23/250 and the BCEAO 2024 balance of payments report for the intergenerational
fund rule (10 percent), with pypdf (and pdfplumber as a cross-check if installed). Prints page index (1-based PDF page),
the printed page number found at the top or bottom of that page, and the sentence around each hit.
Usage: .venv/bin/python -I reviews/fix/scratch/F-20261129-2/search_pdfs_10pct.py
Reads only. Writes reviews/fix/scratch/F-20261129-2/pdf_search_results.txt.
"""
import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent / "pdf_search_results.txt"

FILES = [
    "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf",
    "data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf",
    "data/raw/imf_country_reports/IMF_CR_2023_1SENEA2023003_Senegal_first_reviews.pdf",
    "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf",
    "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf",
]
PATTERNS = [
    r"intergenerational", r"interg[ée]n[ée]ration", r"10 percent of oil", r"at least 10 percent",
    r"10 ?% des recettes", r"au moins 10", r"fonds interg", r"Fonds de stabilisation",
]


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def printed_page(text: str) -> str:
    """Guess the printed page number: a bare integer on the first or last non-empty line."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    cands = []
    for l in (lines[:3] + lines[-3:]) if lines else []:
        m = re.fullmatch(r"(\d{1,3})", l)
        if m:
            cands.append(m.group(1))
        m2 = re.search(r"INTERNATIONAL MONETARY FUND\s+(\d{1,3})$", l)
        if m2:
            cands.append(m2.group(1))
        m3 = re.match(r"^(\d{1,3})\s+INTERNATIONAL MONETARY FUND", l)
        if m3:
            cands.append(m3.group(1))
    return "/".join(cands) if cands else "?"


lines_out = []
for rel in FILES:
    p = ROOT / rel
    if not p.exists():
        lines_out.append(f"MISSING {rel}")
        continue
    r = PdfReader(str(p))
    lines_out.append(f"=== {rel} ({len(r.pages)} PDF pages)")
    for i, page in enumerate(r.pages, start=1):
        raw = page.extract_text() or ""
        t = norm(raw)
        for pat in PATTERNS:
            for m in re.finditer(pat, t, flags=re.I):
                a, b = max(0, m.start() - 260), min(len(t), m.end() + 260)
                lines_out.append(f"  PDF page {i} (printed {printed_page(raw)}) pattern {pat!r}: ...{t[a:b]}...")

try:
    import pdfplumber  # noqa: F401
    lines_out.append("pdfplumber: installed")
    with pdfplumber.open(str(ROOT / FILES[0])) as pdf:
        pg = pdf.pages[53]
        t = norm(pg.extract_text() or "")
        for pat in PATTERNS[:4]:
            for m in re.finditer(pat, t, flags=re.I):
                a, b = max(0, m.start() - 260), min(len(t), m.end() + 260)
                lines_out.append(f"  pdfplumber cross-check PDF page 54 pattern {pat!r}: ...{t[a:b]}...")
except ImportError:
    lines_out.append("pdfplumber: not installed (pypdf only)")

OUT.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
print("\n".join(lines_out))
