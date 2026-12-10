"""r5_pages: print the extracted text of given pages of a saved PDF (uses r5_quote's cache).
Usage: .venv/bin/python -I reviews/wave6/scratch/r5_pages.py <pdf> <page> [<page> ...] [--grep REGEX]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_quote import text_of  # noqa: E402

args = sys.argv[1:]
grep = None
if "--grep" in args:
    i = args.index("--grep"); grep = args[i + 1]; del args[i:i + 2]
path, pages = args[0], [int(p) for p in args[1:]]
t = text_of(path)
parts = re.split(r"\[\[page (\d+)\]\]", t)
pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
for p in pages:
    txt = pg.get(p, "")
    print(f"===== page {p} ({len(txt)} chars)")
    if grep:
        for m in re.finditer(grep, txt, flags=re.I):
            a, b = max(0, m.start() - 300), min(len(txt), m.end() + 300)
            print("  ..." + txt[a:b].replace("\n", " ") + "...")
    else:
        print(txt)
