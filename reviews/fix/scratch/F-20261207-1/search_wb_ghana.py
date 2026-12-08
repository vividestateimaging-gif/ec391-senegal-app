"""Print page count, size, sha256 and the pages of the two new World Bank Ghana files that date the oil start or discuss
Dutch disease, with the same normalisation timeline_facts.py uses, so a quote can be chosen for a checked timeline row.
Read-only. Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/search_wb_ghana.py
"""
import hashlib
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw" / "worldbank" / "docs"


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


for name, pats in (("WB_Ghana_Economic_Update_3_2018.pdf",
                    [r"commercial quantit", r"Dutch disease", r"December 2010", r"Jubilee", r"oil production (started|began|commenced)",
                     r"started oil production", r"real exchange rate", r"real appreciation", r"cedi"]),
                   ("WB_PID_Ghana_Gas_Oil_Capacity.pdf", [r"December 2010", r"Jubilee", r"oil production", r"first oil"])):
    path = RAW / name
    data = path.read_bytes()
    r = PdfReader(str(path))
    print("=" * 100)
    print(name, "bytes:", len(data), "pages:", len(r.pages), "sha256:", hashlib.sha256(data).hexdigest())
    print("first page:", norm(r.pages[0].extract_text())[:500])
    seen = set()
    for i, page in enumerate(r.pages):
        txt = norm(page.extract_text())
        for pat in pats:
            for m in re.finditer(pat, txt, flags=re.I):
                key = (i, m.start() // 300)
                if key in seen:
                    continue
                seen.add(key)
                s, e = max(0, m.start() - 300), min(len(txt), m.end() + 300)
                print(f"[pdf p.{i + 1}] ({pat}) ...{txt[s:e]}...")
                print("-" * 60)
