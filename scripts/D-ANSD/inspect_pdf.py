"""D-ANSD helper: look inside a BMSCE PDF.

Usage:
    .venv/bin/python -I scripts/D-ANSD/inspect_pdf.py <pdf> pages            -> page count and the first line of each page
    .venv/bin/python -I scripts/D-ANSD/inspect_pdf.py <pdf> find <word> ...  -> pages whose text contains any word (case-insensitive)
    .venv/bin/python -I scripts/D-ANSD/inspect_pdf.py <pdf> text <n> [<m>]   -> full text of pages n..m (1-based)
    .venv/bin/python -I scripts/D-ANSD/inspect_pdf.py <pdf> words <n> <word> -> words with x/y positions on page n near a word
"""
import sys

import pdfplumber


def main():
    path, mode = sys.argv[1], sys.argv[2]
    with pdfplumber.open(path) as pdf:
        n = len(pdf.pages)
        if mode == "pages":
            print("pages:", n)
            for i, p in enumerate(pdf.pages, 1):
                t = (p.extract_text() or "").strip().splitlines()
                head = " | ".join(t[:2]) if t else "(no text)"
                print(i, len(" ".join(t)), head[:150])
        elif mode == "find":
            words = [w.lower() for w in sys.argv[3:]]
            for i, p in enumerate(pdf.pages, 1):
                t = (p.extract_text() or "").lower()
                hits = [w for w in words if w in t]
                if hits:
                    print(i, hits)
        elif mode == "text":
            a = int(sys.argv[3])
            b = int(sys.argv[4]) if len(sys.argv) > 4 else a
            for i in range(a, b + 1):
                print("=" * 20, "page", i, "of", n)
                print(pdf.pages[i - 1].extract_text())
        elif mode == "words":
            i, key = int(sys.argv[3]), sys.argv[4].lower()
            ws = pdf.pages[i - 1].extract_words()
            rows = [w for w in ws if key in w["text"].lower()]
            for r in rows:
                line = [w for w in ws if abs(w["top"] - r["top"]) < 3]
                print(round(r["top"], 1), [(w["text"], round(w["x0"], 1)) for w in line])


if __name__ == "__main__":
    main()
