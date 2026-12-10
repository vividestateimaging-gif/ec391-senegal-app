"""r5_unitscan: sentences with a measured value (%, billion, million, points, times) but no year or period in the sentence
or in the previous sentence of the same paragraph. Read-only. Usage: .venv/bin/python -I reviews/wave6/scratch/r5_unitscan.py <md> [<md> ...]"""
import re
import sys

YEAR = re.compile(r"\b(19|20)\d\d\b|\byear\b|\bannual|\bmonth|\bdecade|\bsince\b|\bper year\b|\ba year\b")
VAL = re.compile(r"-?\d[\d,]*\.?\d*\s?(%|percent|billion|million|points?\b|times\b)")
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"\[\[chart:[^\]]+\]\]|https?://\S+", "", text)
    for ln, para in enumerate(text.split("\n"), 1):
        if para.startswith("|") or para.startswith("#"):
            continue
        sents = re.split(r"(?<=[.!?])\s+(?=[A-Z(\"'*])", para)
        for i, s in enumerate(sents):
            if VAL.search(s) and not YEAR.search(s) and not (i > 0 and YEAR.search(sents[i - 1])):
                print(f"{path} L{ln}: {s.strip()[:230]}")
