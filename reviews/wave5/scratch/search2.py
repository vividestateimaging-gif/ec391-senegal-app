"""Second targeted search pass. Run: .venv/bin/python -I reviews/wave5/scratch/search2.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_quotes as vq  # noqa: E402  (its CHECKS loop prints once; harmless)

SEARCHES = [
    ("unctad_wir/t17_unctad_wir2026_en.pdf", r".{0,300}(within five years|five years of|Protocol on Investment).{0,350}", 6),
    ("imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r".{0,700}of which hydrocarbon - - - 0\.5%.{0,60}", 2),
    ("imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r"Table 2\..{0,300}", 3),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,250}(Law No\. 95-35|corporation tax rate of 30|rate of 30 ?%|30 ?% rate).{0,250}", 5),
    ("bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r".{0,300}(406,3|354,8|298,1|222,1|159,5|125,7).{0,300}", 8),
    ("bceao/bceao_bdp_peg_senegal_2019.pdf", r".{0,250}filiales.{0,300}", 5),
    ("bceao/bceao_bdp_peg_senegal_2020.pdf", r".{0,250}(pétroliers|gaziers).{0,250}", 4),
    ("bceao/bceao_bdp_peg_senegal_2021.pdf", r".{0,250}(pétroliers|gaziers).{0,250}", 4),
    ("bceao/bceao_bdp_peg_senegal_2022.pdf", r".{0,250}(banques|hôtel|hotel|hôtelier).{0,250}", 4),
    ("unctad_wir/t17_unctad_wir2019_en.pdf", r".{0,300}(regional investment hub|investment hubs|Cyprus).{0,300}", 6),
    ("unctad_wir/wir2026_ch01_en.pdf", r".{0,300}(Switzerland|Ireland|United Kingdom).{0,300}", 6),
    ("worldbank/T1.6/wb_mpo_ssa_2025_04.pdf", r".{0,300}12th February.{0,400}", 2),
    ("bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r".{0,300}(revenu primaire|revenus primaires).{0,300}", 4),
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
