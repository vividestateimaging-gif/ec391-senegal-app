"""r2: fifth search batch (independence dates, class deck numbers, chart-note provenance for methodology claims).
Run: .venv/bin/python -I reviews/wave5/scratch/r2_docsearch5.py"""
import sys, os, glob, json, re
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = f'{ROOT}/reviews/wave5/scratch'
sys.path.insert(0, SCR)
from r2_text import search
OUT = open(f'{SCR}/r2_docsearch5_out.txt', 'w', encoding='utf-8')


def s(label, path, *pats, ctx=130, maxn=2):
    OUT.write(f'\n######## {label}\n   FILE {path}\n')
    full = path if path.startswith('/') else os.path.join(ROOT, path)
    if not os.path.exists(full):
        OUT.write('   MISSING FILE\n')
        return
    for pat in pats:
        try:
            n, hits = search(full, pat, ctx=ctx, maxn=maxn)
        except Exception as e:
            OUT.write(f'--- {pat!r}: ERROR {e}\n')
            continue
        OUT.write(f'--- {pat!r}: {n} hits\n')
        for pg, txt in hits:
            OUT.write(f'   p{pg}: ..{txt}..\n')
    OUT.flush()


CHR = 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf'
s('Q1 BCEAO chronology: independence 1960 (Mali Federation, 20 June, 20 August, 4 April)', CHR, 'F.d.ration du Mali.{0,300}', '20 juin.{0,250}', '20 ao.t.{0,250}', '4 avril.{0,250}', 'ind.pendance du S.n.gal.{0,250}|S.n.gal.{0,80}ind.pendan.{0,200}')
# Class gravity deck (read-only class material)
deck = os.path.expanduser('~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Class Material- Lecture notes and readings/7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf')
s('Q2 class gravity deck: -1.12, -1.46, 0.98, 1.00, 0.77, 0.63, Feyrer -0.46', deck, '1\\.12.{0,160}', '1\\.46.{0,160}', '0\\.98.{0,160}', '0\\.77.{0,160}', '0\\.63.{0,160}', '0\\.46.{0,160}', 'Feyrer.{0,200}', 'Suez.{0,200}')
if not os.path.exists(deck):
    base = os.path.expanduser('~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/')
    OUT.write('deck not found at expected path; candidates:\n')
    for f in glob.glob(base + '**/*ravity*.pdf', recursive=True):
        OUT.write('   ' + f + '\n')
# CEPII BACI page: FOB
s('Q3 CEPII BACI page: FOB valuation', 'data/raw/baci/cepii_baci_page_2026-11-07.html', 'FOB.{0,250}|f\\.o\\.b.{0,250}', 'CIF.{0,250}|insurance.{0,200}|freight.{0,200}')
s('Q3b BACI README (project)', 'data/raw/baci/README.md', 'FOB.{0,250}|CIF.{0,250}|insurance.{0,200}')
# chart-note provenance for methodology claims
OUT.write('\n######## Q4 chart notes: where the 38.6% peaks figure, EHCVM, WGI percentile and TI rank warning live\n')
pats = {'38.6': r'38\.6', 'peak': r'[Pp]eak', 'EHCVM': r'EHCVM|ESPS', 'percentile': r'percentile', 'TI rank warning': r'number of countries|Transparency International (warns|says|notes)', '$3.00 2025': r'replaced|moved to|\$3\.00.{0,80}2025|2025.{0,80}\$3\.00', 'bunker': r'bunker', 'FOB': r'FOB|shipping and insurance|f\.o\.b'}
for f in sorted(glob.glob(f'{ROOT}/charts/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    blob = ' '.join(str(d.get(k, '')) for k in ('title', 'subtitle', 'note', 'takeaway'))
    if d.get('type') == 'table':
        blob += ' ' + ' '.join(' '.join(str(c) for c in r) for r in d['data'].get('rows', []))
    for lab, p in pats.items():
        for m in re.finditer(p, blob):
            a = max(0, m.start() - 160); b = min(len(blob), m.end() + 200)
            OUT.write(f'   [{lab}] {d["id"]}: ..{blob[a:b]}..\n')
            break
OUT.write('\n######## Q5 content/takeaways: "international peak" and "above 15%" sentences\n')
for f in sorted(glob.glob(f'{ROOT}/content/*.md')) + sorted(glob.glob(f'{ROOT}/analysis/*/takeaways.md')):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'[^.\n]*(international peak|above 15%|38\.6)[^.\n]*\.', t):
        OUT.write(f'   {os.path.relpath(f, ROOT)}: {m.group(0).strip()[:300]}\n')
OUT.write('\nDONE\n')
OUT.close()
print('ok')
