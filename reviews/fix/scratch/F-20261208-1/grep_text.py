"""Print keyword contexts from a downloaded HTML or PDF file (read only, untrusted data).

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/grep_text.py <file> <regex> [width]
HTML: tags stripped. PDF: pypdf text per page, with the PDF page number printed.
"""
import html
import logging
import re
import sys

logging.getLogger("pypdf").setLevel(logging.ERROR)  # font warnings are noise here


def html_text(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    txt = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
    return [(0, re.sub(r"\s+", " ", txt))]


def pdf_text(path):
    from pypdf import PdfReader
    out = []
    for i, pg in enumerate(PdfReader(path).pages, 1):
        out.append((i, re.sub(r"\s+", " ", pg.extract_text() or "")))
    return out


def main():
    path, pat = sys.argv[1], sys.argv[2]
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    pages = pdf_text(path) if path.lower().endswith(".pdf") else html_text(path)
    n = 0
    for pno, txt in pages:
        for m in re.finditer(pat, txt, flags=re.I):
            a, b = max(0, m.start() - width), min(len(txt), m.end() + width)
            print(f"--- page {pno} at {m.start()}: ...{txt[a:b]}...")
            n += 1
    print(f"\n{n} hit(s) in {len(pages)} page(s)")


if __name__ == "__main__":
    main()
