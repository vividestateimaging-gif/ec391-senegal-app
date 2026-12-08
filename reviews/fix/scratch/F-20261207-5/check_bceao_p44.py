"""Read-only: print paragraph 112 of the saved BCEAO March 2026 monetary policy report (F-20261207-5, decision 3).

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261207-5/check_bceao_p44.py <pdf path>
Prints which PDF pages hold the LNG quote, then the text of PDF page 44 from the paragraph number "112" to the
end of the quote's sentence, so the page and paragraph can be read, not assumed.
"""

import re
import sys
import unicodedata

from pypdf import PdfReader

QUOTE = "démarrage des expéditions de gaz naturel liquéfié au Sénégal"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).replace("’", "'")
    return re.sub(r"\s+", " ", s)


def main(path: str) -> int:
    reader = PdfReader(path)
    pages = [norm(p.extract_text() or "") for p in reader.pages]
    hits = [i + 1 for i, t in enumerate(pages) if norm(QUOTE) in t]
    print(f"PDF pages: {len(pages)}. Pages holding the quote: {hits}")
    t = pages[43]
    q = t.find(norm(QUOTE))
    m = [x.start() for x in re.finditer(r"(?<!\d)112(?!\d)", t)]
    print(f"PDF page 44: quote at character {q}, '112' at characters {m}")
    start = max(0, (m[0] if m else q) - 20)
    print("--- page 44 text from paragraph 112 to the quote ---")
    print(t[start:q + len(QUOTE) + 120])
    return 0 if hits == [44] and m and m[0] < q else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
