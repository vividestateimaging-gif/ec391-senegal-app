"""D-ANSD helper: try pdfplumber table extraction on one page.

Usage:
    .venv/bin/python -I scripts/D-ANSD/inspect_tables.py <pdf> <page> [lines|text] [rowfilter]
"""
import sys

import pdfplumber


def main():
    path, page = sys.argv[1], int(sys.argv[2])
    strategy = sys.argv[3] if len(sys.argv) > 3 else "lines"
    filt = sys.argv[4].lower() if len(sys.argv) > 4 else ""
    with pdfplumber.open(path) as pdf:
        p = pdf.pages[page - 1]
        print("lines:", len(p.lines), "rects:", len(p.rects), "chars:", len(p.chars))
        settings = {"vertical_strategy": strategy, "horizontal_strategy": strategy}
        tables = p.extract_tables(settings)
        print("tables found:", len(tables))
        for ti, t in enumerate(tables):
            print("--- table", ti, "rows", len(t))
            for row in t:
                line = " | ".join("" if c is None else c.replace("\n", " ") for c in row)
                if not filt or filt in line.lower():
                    print(line)


if __name__ == "__main__":
    main()
