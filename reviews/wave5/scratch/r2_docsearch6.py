"""r2: last check. (a) WTO TPR 2017 WAEMU report: 'international peaks' definition (cited by s7-bound-applied).
(b) Built site: em dashes / semicolons in the copied page text and chart files under app/dist.
Run: .venv/bin/python -I reviews/wave5/scratch/r2_docsearch6.py"""
import sys, os, glob, json, re
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = f'{ROOT}/reviews/wave5/scratch'
sys.path.insert(0, SCR)
from r2_text import search
OUT = open(f'{SCR}/r2_docsearch6_out.txt', 'w', encoding='utf-8')
TPR0 = f'{ROOT}/data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf'
for pat in ('international peaks?.{0,250}', 'Table 3\\.7.{0,300}', 'exceeding 15%.{0,200}|above 15%.{0,200}|higher than 15%.{0,200}'):
    n, hits = search(TPR0, pat, ctx=120, maxn=2)
    OUT.write(f'--- {pat!r}: {n} hits\n')
    for pg, txt in hits:
        OUT.write(f'   p{pg}: ..{txt}..\n')
OUT.write('\n=== app/dist scan ===\n')
dist = f'{ROOT}/app/dist'
OUT.write(f'dist exists: {os.path.isdir(dist)}\n')
md = glob.glob(f'{dist}/**/*.md', recursive=True)
js = glob.glob(f'{dist}/**/*.json', recursive=True)
OUT.write(f'{len(md)} md files, {len(js)} json files under dist\n')
em = 0; semi = 0
for f in md:
    t = open(f, encoding='utf-8', errors='ignore').read()
    if '—' in t:
        em += 1; OUT.write(f'EM DASH in {os.path.relpath(f, ROOT)}\n')
    for i, line in enumerate(t.split('\n'), 1):
        if ';' in line:
            semi += 1; OUT.write(f'SEMICOLON {os.path.relpath(f, ROOT)}:{i}: {line.strip()[:160]}\n')
for f in js:
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if not isinstance(d, dict) or 'id' not in d:
        continue
    fields = [str(d.get(k, '')) for k in ('title', 'subtitle', 'note', 'takeaway', 'x_label', 'y_label')]
    if d.get('type') == 'table':
        fields += [str(c) for r in d.get('data', {}).get('rows', []) for c in r]
    for v in fields:
        if '—' in v or ';' in v:
            OUT.write(f'CHART TEXT {d["id"]}: {v[:160]}\n')
OUT.write(f'md files with em dash: {em}, md lines with semicolon: {semi}\n')
# content copies in dist match the source content files?
for f in md:
    name = os.path.basename(f)
    src = f'{ROOT}/content/{name}'
    if os.path.exists(src):
        same = open(src, encoding='utf-8').read() == open(f, encoding='utf-8').read()
        OUT.write(f'{name}: dist copy identical to content/ -> {same}\n')
OUT.write('DONE\n')
OUT.close()
print('ok')
