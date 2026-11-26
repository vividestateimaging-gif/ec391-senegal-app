"""F-20261125-13 scratch: search the 2017 zone laws (read only) for sector words, to settle where BCEAO's
fishing and services sectors fall against the law's target list. Prints each hit with its context.

Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-13/law_search.py <pdf> [<pdf> ...]
"""
import re
import sys

from pypdf import PdfReader

WORDS = [r"p[êe]che", r"halieut", r"poisson", r"mer\b", r"maritim", r"agro", r"agricol", r"agricult",
         r"services?\b", r"secteurs?", r"minier", r"\bmines?\b", r"hydrocarbure", r"p[ée]trol", r"[ée]nergi",
         r"construction", r"immobili", r"r[ée]sidentiel", r"t[ée]l[ée]com", r"technologies", r"manufactur",
         r"notamment", r"toute activit[ée]"]

for path in sys.argv[1:]:
    txt = " ".join((pg.extract_text() or "") for pg in PdfReader(path).pages)
    txt = re.sub(r"\s+", " ", txt)
    print("=" * 100)
    print(path, len(txt), "characters")
    for w in WORDS:
        hits = list(re.finditer(w, txt, flags=re.I))
        print(f"--- {w}: {len(hits)} hit(s)")
        for h in hits:
            a, b = max(0, h.start() - 160), min(len(txt), h.end() + 160)
            print("   ...", txt[a:b], "...")
