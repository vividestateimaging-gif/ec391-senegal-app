"""Find BCEAO 2024 annex rows for direct investment positions (equity, debt). Read-only."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import docs
pdf = 'data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf'
T = docs.text(pdf)
SEP = '[    ]'
NUM = re.compile(r'-?\d{1,3}(?:' + SEP + r'\d{3})*,\d')
for code in ['310000_', '311000_', '312000_', '3100000', 'IIP']:
    for m in re.finditer(code, T):
        pg = T.rfind('[[page', 0, m.start())
        seg = T[m.start():m.start() + 400]
        nums = [float(re.sub(SEP, '', x).replace(',', '.')) for x in NUM.findall(re.sub(r'^\S+', '', seg))][:8]
        print(T[pg:pg + 12], code, seg[:60].replace('\n', ' '), nums)
for pat in [r'Position', r'position extérieure', r'stock d.investissement']:
    hits = docs.find(pdf, pat, 80)
    print(pat, len(hits), [h[0] for h in hits[:12]])
