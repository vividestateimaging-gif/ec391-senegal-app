"""F-20261126-8 scratch: print the lines of the WTO tariff profile technical notes that mention weighting or years.
Prints only. Run: .venv/bin/python -I reviews/fix/scratch/F-20261126-8/notes_text.py data/raw/wto_tariff_profiles/TariffProfileTechnicalNotes_E.htm
"""
import html
import re
import sys

raw = open(sys.argv[1], encoding="latin-1").read()
text = re.sub(r"<style.*?</style>", " ", raw, flags=re.S | re.I)
text = re.sub(r"<[^>]+>", " ", text)
text = html.unescape(text)
text = re.sub(r"[ \t\r\f\v]+", " ", text)
text = re.sub(r"\n\s*\n+", "\n", text)
cells = [c.strip() for c in text.split("\n") if c.strip()]
for i, c in enumerate(cells):
    if re.search(r"weight|trade year|import", c, re.I):
        ctx = " | ".join(cells[max(0, i - 2): i + 3])
        print(f"[{i}] {ctx[:600]}")
