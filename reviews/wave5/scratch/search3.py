"""Final targeted search pass. Run: .venv/bin/python -I reviews/wave5/scratch/search3.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_quotes as vq  # noqa: E402

SEARCHES = [
    ("wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r".{0,300}(31 December 2007|initialled|Cotonou Agreement).{0,300}", 8),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,300}(corporation tax|corporate tax|rate of 30%|30% rate|2\.25\.).{0,300}", 6),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,200}2\.30\..{0,500}", 2),
    ("bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", r".{0,200}CEDEAO.{0,60}(union douanière|Union Douanière|tarif extérieur|TEC).{0,200}", 4),
]
for rel, pat, mx in SEARCHES:
    text = vq.extract(os.path.join(vq.RAW, rel))
    print(f"\n### data/raw/{rel}")
    if text is None:
        print("    FILE MISSING"); continue
    n = 0
    for m in re.finditer(pat, text, flags=re.S):
        n += 1
        if n > mx:
            print(f"    ... more hits beyond {mx}"); break
        pm = text.rfind("[[page ", 0, m.start())
        page = text[pm:pm + 12].strip("[] ") if pm >= 0 else ""
        print(f"  [{n}] ({page}) {m.group(0)}")
    if n == 0:
        print("    NO MATCH")
