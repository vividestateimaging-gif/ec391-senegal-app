"""D-ANSD helper: survey the layout of every BMSCE PDF.

For each bulletin, find the pages holding Tables 1, 11, 12, 19 and 20 (by their titles),
print the month header of Table 11 and every row label that mentions petrol, gas or total.

Usage:
    .venv/bin/python -I scripts/D-ANSD/survey_layout.py data/raw/ansd
"""
import glob
import os
import re
import sys

import pdfplumber

TITLES = {
    "T1": re.compile(r"TABLEAU\s*1\s*:", re.I),
    "T2": re.compile(r"TABLEAU\s*2\s*:", re.I),
    "T11": re.compile(r"TABLEAU\s*11\s*:", re.I),
    "T12": re.compile(r"TABLEAU\s*12\s*:", re.I),
    "T19": re.compile(r"TABLEAU\s*19\s*:", re.I),
    "T20": re.compile(r"TABLEAU\s*20\s*:", re.I),
}
KEY = re.compile(r"PETROL|GAZ|TOTAL|HYDROCARB|COMBUSTIBLE", re.I)


def main(folder):
    for path in sorted(glob.glob(os.path.join(folder, "bmsce_*.pdf"))):
        name = os.path.basename(path)
        with pdfplumber.open(path) as pdf:
            where = {}
            for i, p in enumerate(pdf.pages, 1):
                t = p.extract_text() or ""
                for k, rx in TITLES.items():
                    if k not in where and rx.search(t[:400]):
                        where[k] = i
            print("#", name, "pages", len(pdf.pages), where)
            if "T11" in where:
                p = pdf.pages[where["T11"] - 1]
                tabs = p.extract_tables({"vertical_strategy": "lines", "horizontal_strategy": "lines"})
                if not tabs:
                    print("   T11: no table found by lines")
                    continue
                t = max(tabs, key=len)
                print("   header:", [c for c in t[0] if c])
                for row in t:
                    lab = (row[0] or "").replace("\n", " ")
                    if KEY.search(lab):
                        print("   ", lab, "|", " | ".join("" if c is None else c for c in row[1:6]))


if __name__ == "__main__":
    main(sys.argv[1])
