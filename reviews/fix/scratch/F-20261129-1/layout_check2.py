"""Second layout check: table rules with their extents, and the entry's cell cropped by those rules.

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/layout_check2.py \
        data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf 125 "29 janvier"

Prints every horizontal rule (top, x0, x1) and vertical rule (x, top, bottom), the year labels
of the DATES column, the cell that holds the entry (bounded by the nearest rules on each side),
the text of that cell, and the text of the DATES cell on the same rows.
"""
import re
import sys

import pdfplumber


def main() -> None:
    pdf_path, page_no, start = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    with pdfplumber.open(pdf_path) as doc:
        page = doc.pages[page_no - 1]
        edges = page.edges
        h = sorted({(round(e["top"], 1), round(e["x0"], 1), round(e["x1"], 1))
                    for e in edges if e.get("orientation") == "h" and e["x1"] - e["x0"] > 5})
        v = sorted({(round(e["x0"], 1), round(e["top"], 1), round(e["bottom"], 1))
                    for e in edges if e.get("orientation") == "v" and e["bottom"] - e["top"] > 5})
        print(f"PDF page {page_no}")
        print("Horizontal rules (top, x0, x1):")
        for r in h:
            print("  ", r)
        print("Vertical rules (x, top, bottom):")
        for r in v:
            print("  ", r)

        words = page.extract_words()
        years = [w for w in words if re.fullmatch(r"(19|20)\d\d", w["text"]) and w["x0"] < 80]
        print("Year labels:", [(w["text"], round(w["top"], 1), round(w["bottom"], 1)) for w in years])

        first, second = start.split()[0], start.split()[1]
        for i, w in enumerate(words[:-1]):
            if w["text"] == first and words[i + 1]["text"].startswith(second):
                x, y = w["x0"], w["top"]
                lefts = [r[0] for r in v if r[0] <= x and r[1] <= y <= r[2]]
                rights = [r[0] for r in v if r[0] > x and r[1] <= y <= r[2]]
                tops = [r[0] for r in h if r[0] <= y and r[1] <= x <= r[2]]
                bottoms = [r[0] for r in h if r[0] > y and r[1] <= x <= r[2]]
                cell = (max(lefts) if lefts else 0, max(tops) if tops else 0,
                        min(rights) if rights else page.width, min(bottoms) if bottoms else page.height)
                print(f"\nEntry '{start}' at x0={x:.1f} top={y:.1f}. Cell bounded by rules: {cell}")
                text = page.crop(cell).extract_text() or ""
                print("---- cell text ----")
                print(text)
                print("---- cell text, whitespace collapsed ----")
                print(re.sub(r"\s+", " ", text))
                # DATES column cell(s) on the rows of this entry
                dates_right = min([r[0] for r in v if r[0] > 20], default=80)
                for yy in years:
                    print(f"Year label {yy['text']} centre {(yy['top'] + yy['bottom']) / 2:.1f}")
                d_tops = [r[0] for r in h if r[0] <= y and r[1] <= 50 <= r[2]]
                d_bottoms = [r[0] for r in h if r[0] > y and r[1] <= 50 <= r[2]]
                dcell = (0, max(d_tops) if d_tops else 0, dates_right, min(d_bottoms) if d_bottoms else page.height)
                print(f"DATES cell spanning the entry's height: {dcell}")
                print("DATES cell text:", re.sub(r"\s+", " ", page.crop(dcell).extract_text() or ""))


if __name__ == "__main__":
    main()
