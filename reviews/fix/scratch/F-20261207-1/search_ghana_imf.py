"""Print the pages of the saved IMF Country Report 11/128 (Ghana, June 2011) that state when oil production started, plus
any Dutch disease or real exchange rate discussion. Also checks the World Bank June 2024 Senegal update page 21 quote on
Ghana and the BCEAO 2024 report page 20 cedi quote with the same normalisation timeline_facts.py uses. Read-only.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/search_ghana_imf.py
"""
import hashlib
import logging
import pathlib
import re

from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)
ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


path = RAW / "imf/country-reports/CR11-128_2011-06_ghana_article-iv.pdf"
data = path.read_bytes()
print("bytes:", len(data), "sha256:", hashlib.sha256(data).hexdigest())
r = PdfReader(str(path))
print("pages:", len(r.pages))
print("first page start:", norm(r.pages[0].extract_text())[:400])
pats = [r"oil producer", r"late[- ]2010", r"December 2010", r"Jubilee", r"production (started|began|commenced|start)",
        r"Dutch disease", r"real (effective )?exchange rate", r"real appreciation"]
for i, page in enumerate(r.pages):
    txt = norm(page.extract_text())
    for pat in pats:
        for m in re.finditer(pat, txt, flags=re.I):
            s, e = max(0, m.start() - 220), min(len(txt), m.end() + 220)
            print(f"[pdf p.{i + 1}] ({pat}) ...{txt[s:e]}...")
            print("-" * 60)

print("=" * 80)
wb = RAW / "worldbank/T1.6/wb_seu_2024_06.pdf"
t21 = norm(PdfReader(str(wb)).pages[20].extract_text())
q = "countries like Ghana have experienced fiscal challenges, including budget mismanagement and increased debt due to premature spending and borrowing based on expected oil revenues"
print("WB SEU June 2024 p.21 quote present:", norm(q) in t21)
i = t21.find("resource curse")
print(t21[max(0, i - 600):i + 500])
print("=" * 80)
bc = RAW / "bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf"
t20 = norm(PdfReader(str(bc)).pages[19].extract_text())
q2 = "le FCFA s'est apprécié face au naira nigérian (+140,7 %), au cedi ghanéen (+27,9 %)"
print("BCEAO 2024 p.20 cedi quote present:", norm(q2) in t20)
i = t20.find("cedi")
print(t20[max(0, i - 400):i + 300])
