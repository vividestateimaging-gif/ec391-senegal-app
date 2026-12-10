"""r5_cc_sources3.py (T6.3-T5.2 run 2): targeted search of the BCEAO chronology PDF, whose table layout
separates the day-month from the year. Read-only. Run: .venv/bin/python reviews/wave6/scratch/r5_cc_sources3.py
Output: reviews/wave6/scratch/r5_cc_sources3.txt
"""
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import logging
logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r5_cc_sources as base  # noqa: E402

out = []
p = os.path.join(base.ROOT, "data/raw/bceao/t17_bceao_chronologie_evenements_BCEAO_UMOA_ed_oct2025.pdf")
pages = base.pdf_pages(p)
out.append(f"chronology PDF: {len(pages)} pages")


def hits(term, lo, hi, width=170, maxn=6):
    n = 0
    for i in range(lo, min(hi, len(pages))):
        t = base.norm(pages[i])
        start = 0
        while n < maxn:
            j = t.find(term, start)
            if j < 0:
                break
            out.append(f"  [{term}] p{i+1}: ...{t[max(0, j-width): j+width]}...")
            start = j + 1
            n += 1
    if n == 0:
        out.append(f"  [{term}] NOT FOUND in pages {lo+1}-{hi}")


out.append("=== 1960 independence rows (pages 30-45) ===")
for term in ["20 juin", "20 août", "4 avril", "ndépendance du Sénégal", "Indépendance", "éclatement", "Fédération du Mali"]:
    hits(term, 29, 45)
out.append("=== 1994 rows (pages 70-85) ===")
for term in ["10 janvier", "12 janvier", "dévalu", "UEMOA", "Traité"]:
    hits(term, 69, 85, maxn=4)
out.append("=== page 86 full text ===")
if len(pages) >= 86:
    out.append(base.norm(pages[85]))
out.append("=== pages 84-88: union douanière / UEMOA / 2000 ===")
for term in ["ouanière", "Union Douani", "entrée en vigueur", "UEMOA", "janvier"]:
    hits(term, 83, 88, maxn=6)
out.append("=== last 40 pages: ECOWAS exits, AES ===")
lo = max(0, len(pages) - 40)
for term in ["Sahel", "AES", "Burkina", "retrait", "29 janvier", "CEDEAO", "Niger", "Mali"]:
    hits(term, lo, len(pages), maxn=5)
with open(os.path.join(HERE, "r5_cc_sources3.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("wrote", len(out), "lines")
