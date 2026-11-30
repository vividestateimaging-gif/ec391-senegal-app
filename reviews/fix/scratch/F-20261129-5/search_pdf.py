"""Search a saved PDF for phrases, with the same normalization as scripts/t16_profile_data.py, and print page and context.
Usage: .venv/bin/python -I reviews/fix/scratch/F-20261129-5/search_pdf.py <pdf> <phrase> [<phrase> ...]
"""
import re
import sys
import unicodedata

from pypdf import PdfReader


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ")
    s = re.sub(r"[‐‑‒–—―­-]", "", s)
    s = re.sub(r"\s+", "", s)
    return s.lower()


def main() -> None:
    path, phrases = sys.argv[1], sys.argv[2:]
    reader = PdfReader(path)
    pages = [(p.extract_text() or "") for p in reader.pages]
    print(f"{path}: {len(pages)} pages")
    for phrase in phrases:
        key = norm(phrase)
        hits = 0
        for i, txt in enumerate(pages, start=1):
            n = norm(txt)
            if key in n:
                hits += 1
                # show raw context around a loose match in the raw text
                loose = re.sub(r"\s+", " ", txt)
                m = re.search(re.escape(phrase.split()[0]), loose, flags=re.I)
                start = max(0, (m.start() if m else 0) - 300)
                print(f"\n== '{phrase}': found on PDF page {i} (normalized match)")
                print(loose[start:start + 900])
        if not hits:
            print(f"\n== '{phrase}': NOT found in any page (normalized)")
            # also report pages with a looser keyword
            kw = norm(phrase.split()[0])
            where = [i for i, t in enumerate(pages, start=1) if kw in norm(t)]
            print(f"   pages containing the first word '{phrase.split()[0]}': {where[:20]}")


if __name__ == "__main__":
    main()
