"""Search saved raw PDFs and text files for (a) the BCEAO March 2026 LNG sentence on PDF page 44 and (b) any
approved-source statement of when Ghana's oil production started. Read-only.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/search_pdfs.py [bceao|ghana|all]
"""
import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"
which = sys.argv[1] if len(sys.argv) > 1 else "all"


def flat(txt):
    return re.sub(r"\s+", " ", txt or "")


if which in ("all", "bceao"):
    path = RAW / "bceao/T1.6/bceao_rpm_2026_03.pdf"
    r = PdfReader(str(path))
    print("pages:", len(r.pages))
    for p in (43, 44, 45):
        txt = flat(r.pages[p - 1].extract_text())
        for m in re.finditer(r"gaz naturel liqu", txt, flags=re.I):
            s, e = max(0, m.start() - 700), min(len(txt), m.end() + 300)
            print(f"[pdf p.{p}] ...{txt[s:e]}...")
            print("-" * 80)
    # paragraph number check: look for '112' near the quote on page 44
    txt44 = flat(r.pages[43].extract_text())
    for m in re.finditer(r"\b11[0-4]\b\.", txt44):
        print("para marker on p.44:", txt44[max(0, m.start() - 10):m.end() + 120])

if which in ("all", "ghana"):
    pats = [r"Ghana[^.]{0,200}(oil|p[ée]trol|Jubilee)", r"(oil|p[ée]trol|Jubilee)[^.]{0,200}Ghana", r"Jubilee"]
    pdfs = sorted(list((RAW / "imf").rglob("*.pdf")) + list((RAW / "imf_country_reports").rglob("*.pdf"))
                  + list((RAW / "worldbank").rglob("*.pdf")) + list((RAW / "bceao").rglob("*.pdf"))
                  + list((RAW / "wto_docs").rglob("*.pdf")) + list((RAW / "unctad_wir").rglob("*.pdf")))
    for path in pdfs:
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
            for pat in pats:
                for m in re.finditer(pat, txt, flags=re.I):
                    s, e = max(0, m.start() - 250), min(len(txt), m.end() + 250)
                    print(f"{path.relative_to(ROOT)} [pdf p.{i + 1}] ...{txt[s:e]}...")
                    print("-" * 80)
    # text and html files
    for path in sorted(RAW.rglob("*")):
        if path.suffix.lower() in (".txt", ".html", ".md", ".csv", ".json") and path.stat().st_size < 50_000_000:
            try:
                txt = path.read_text(encoding="utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                continue
            if "Jubilee" in txt or re.search(r"Ghana[^.\n]{0,120}(first oil|oil production|started producing)", txt, flags=re.I):
                for m in re.finditer(r"Jubilee|Ghana[^.\n]{0,120}(first oil|oil production|started producing)", txt, flags=re.I):
                    f = flat(txt)
                    print(f"{path.relative_to(ROOT)} ... {re.sub(r'<[^>]+>', ' ', txt[max(0, m.start() - 200):m.end() + 200])}")
                    print("-" * 80)
                    break
