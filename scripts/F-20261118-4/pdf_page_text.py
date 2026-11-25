"""Print the text of one PDF page, or only the lines around a keyword (F-20261118-4, read-only).

Usage: .venv/bin/python -I scripts/F-20261118-4/pdf_page_text.py <pdf> <page, 1-based> [keyword | --layout]
The page number is the PDF page index, not the printed page. --layout prints the whole page with pypdf's layout
mode, which keeps table columns apart. Prints only, writes nothing.
"""
import re
import sys

from pypdf import PdfReader


def main(argv):
    path, page = argv[0], int(argv[1])
    keyword = argv[2] if len(argv) > 2 else None
    reader = PdfReader(path)
    if keyword == "--layout":
        print(reader.pages[page - 1].extract_text(extraction_mode="layout") or "")
        return 0
    text = reader.pages[page - 1].extract_text() or ""
    print(f"{path}: {len(reader.pages)} pages, showing PDF page {page}")
    if not keyword:
        print(text)
        return 0
    flat = re.sub(r"\s+", " ", text)
    hits = [m.start() for m in re.finditer(re.escape(keyword), flat)]
    print(f"{len(hits)} hit(s) for {keyword!r}")
    for h in hits:
        print("---")
        print(flat[max(0, h - 700): h + 400])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
