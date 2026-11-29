"""Check which year row and column a chronology entry sits in, from word positions and table rules.

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/layout_check.py \
        data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf 125 "29 janvier" "CEDEAO"

Arguments: PDF path, 1-indexed PDF page, the first words of the entry, and a word that ends it.
Prints the column headers with their x range, the year labels in the DATES column with their
vertical position, the horizontal rules that split the rows, the entry's bounding box, and the
text of the entry's column cropped between the rules around it.
"""
import re
import sys

import pdfplumber

HEADERS = ["DATES", "VIE", "EMISSION", "ETATS", "AFRIQUE"]


def main() -> None:
    pdf_path, page_no, start, end_word = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    with pdfplumber.open(pdf_path) as doc:
        page = doc.pages[page_no - 1]
        print(f"PDF page {page_no}: width {page.width:.1f}, height {page.height:.1f}")
        words = page.extract_words(keep_blank_chars=False, use_text_flow=False)

        print("\nColumn header words (top 15% of the page):")
        heads = [w for w in words if w["top"] < page.height * 0.15 and w["text"].isupper()]
        for w in heads:
            print(f"  {w['text']:<12} x0={w['x0']:.1f} x1={w['x1']:.1f} top={w['top']:.1f}")

        print("\nYear labels (4-digit words in the left 12% of the page):")
        years = [w for w in words if re.fullmatch(r"(19|20)\d\d", w["text"]) and w["x0"] < page.width * 0.12]
        for w in years:
            print(f"  {w['text']} x0={w['x0']:.1f} top={w['top']:.1f} bottom={w['bottom']:.1f}")

        hrules = sorted(
            {round(e["top"], 1) for e in page.edges
             if e.get("orientation") == "h" and (e["x1"] - e["x0"]) > page.width * 0.5}
        )
        print(f"\nHorizontal rules wider than half the page (top): {hrules}")

        first = start.split()[0]
        second = start.split()[1] if len(start.split()) > 1 else None
        cands = []
        for i, w in enumerate(words):
            if w["text"] == first and (second is None or (i + 1 < len(words) and words[i + 1]["text"].startswith(second))):
                cands.append(w)
        for w in cands:
            print(f"\nEntry start '{start}': x0={w['x0']:.1f} top={w['top']:.1f}")
            above = [r for r in hrules if r <= w["top"]]
            below = [r for r in hrules if r > w["top"]]
            top_rule = above[-1] if above else 0
            bottom_rule = below[0] if below else page.height
            print(f"  between rules {top_rule} and {bottom_rule}")
            in_band = [y for y in years if top_rule <= y["top"] <= bottom_rule]
            print(f"  year labels inside that band: {[y['text'] for y in in_band]}")
            col_heads = sorted([h for h in heads if h["text"].split()[0] in HEADERS or h["text"] in HEADERS], key=lambda h: h["x0"])
            col = None
            for h in col_heads:
                if h["x0"] <= w["x0"] + 2:
                    col = h["text"]
            print(f"  nearest header to the left: {col}")
            # crop the column: from entry x0 to the next header to the right (or page edge)
            rights = [h["x0"] for h in col_heads if h["x0"] > w["x0"] + 5]
            x1 = min(rights) - 1 if rights else page.width
            crop = page.crop((w["x0"] - 2, top_rule, x1, bottom_rule))
            text = crop.extract_text() or ""
            print("  ---- cropped column text ----")
            print(text)
            flat = re.sub(r"\s+", " ", text)
            m = re.search(re.escape(start) + r".*?" + re.escape(end_word) + r"\)?\.?", flat)
            print("  ---- entry, whitespace collapsed ----")
            print("  " + (m.group(0) if m else "(not matched)"))


if __name__ == "__main__":
    main()
