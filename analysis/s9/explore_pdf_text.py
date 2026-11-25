"""Print passages of the raw PDFs and HTML press releases that the case study timeline cites (read-only helper).
Run: .venv/bin/python -I analysis/s9/explore_pdf_text.py
"""
import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"


def pdf_pages(path, pages):
    r = PdfReader(str(path))
    out = {}
    for p in pages:
        if p - 1 < len(r.pages):
            out[p] = r.pages[p - 1].extract_text() or ""
    return out


def show(path, pages, patterns):
    print("=" * 100)
    print(path.relative_to(ROOT), "pdf pages", pages)
    for p, txt in pdf_pages(path, pages).items():
        flat = re.sub(r"\s+", " ", txt)
        for pat in patterns:
            for m in re.finditer(pat, flat, flags=re.I):
                s = max(0, m.start() - 160)
                e = min(len(flat), m.end() + 220)
                print(f"  [pdf p.{p}] ...{flat[s:e]}...")


def show_html(path, patterns):
    print("=" * 100)
    print(path.relative_to(ROOT))
    txt = path.read_text(encoding="utf-8", errors="replace")
    txt = re.sub(r"<script.*?</script>", " ", txt, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    flat = re.sub(r"\s+", " ", txt)
    for pat in patterns:
        for m in re.finditer(pat, flat, flags=re.I):
            s = max(0, m.start() - 200)
            e = min(len(flat), m.end() + 260)
            print(f"  ...{flat[s:e]}...")


which = sys.argv[1] if len(sys.argv) > 1 else "all"

if which in ("all", "mpo"):
    show(RAW / "worldbank/docs/WB_MPO_Senegal_April2026.pdf", [1, 2], [r"capacity", r"peak", r"hydrocarbon production", r"plateau"])
if which in ("all", "bceao"):
    show(RAW / "bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", list(range(10, 20)), [r"11 juin", r"31 d.cembre", r"First Oil", r"contenu local", r"2019-04"])
if which in ("all", "cr19"):
    show(RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", [4, 5, 6, 7, 8, 9, 10, 11, 12], [r"2014", r"Tcf", r"billion barrels", r"Mauritania"])
if which in ("all", "cr23"):
    show(RAW / "imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf", list(range(48, 56)), [r"intergenerational", r"stabilization fund", r"10 percent"])
    show(RAW / "imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf", [6, 7, 8, 9, 10], [r"second half of 2024", r"delay", r"postpon"])
if which in ("all", "more"):
    show(RAW / "bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", list(range(14, 30)), [r"2019-04", r"loi n", r"864", r"65,0"])
    show(RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", [11, 12, 13], [r"ydrocarbon revenue", r"Table 3"])
    show_html(RAW / "bceao/t18_bceao_histoire-du-franc-cfa.html", [r"655,957", r"1er janvier 1999", r"12 janvier 1994"])
if which in ("all", "cr19rev"):
    # Fix round 1 (claims-report failed claim 3): the IMF's 2019 revenue plan beyond the first production years.
    # Table 3 (PDF p.12) gives the first-year ratios, paragraph 35 (PDF p.22) the 25-year average and the 2030 peak.
    show(RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", [11, 12],
         [r"of which hydrocarbon", r"Fiscal Accounts", r"Table 3"])
    show(RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", list(range(20, 25)),
         [r"peak production", r"25-year", r"1\.5 percent", r"3 percent of GDP"])
    for p, txt in pdf_pages(RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", [12, 22]).items():
        print("-" * 100)
        print(f"FULL TEXT of pdf page {p}:")
        print(txt)
if which in ("all", "press"):
    show_html(RAW / "imf/press/pr25282_2025-08-26_staff-visit-senegal.html", [r"111\.0", r"118\.8", r"Court of Auditors", r"February"])
    show_html(RAW / "imf/press/pr26282_2026-09-01_sla-ecf-senegal.html", [r"6\.7 percent", r"2\.2 percent", r"first full year", r"36-month", r"staff-level"])
    show_html(RAW / "imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html", [r"June 2023", r"approved", r"first oil", r"Sangomar"])
