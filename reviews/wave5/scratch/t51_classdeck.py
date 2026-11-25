"""T5.1: read slides 8 and 27 of Ramondo's gravity deck (class material, read-only) and log the benchmark numbers
the gravity section quotes. Writes only to reviews/wave5/scratch/results.csv."""
import os, re, sys
import pypdf
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('classdeck')
P = os.path.expanduser('~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Class Material- Lecture notes and readings/7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf')
r = pypdf.PdfReader(P)
print('pages', len(r.pages))
txt = {i + 1: re.sub(r'\s+', ' ', (p.extract_text() or '')) for i, p in enumerate(r.pages)}
for pg in (8, 27):
    print(f'--- slide {pg}:', txt.get(pg, '')[:1500])
hits = {k: [pg for pg, t in txt.items() if k in t] for k in ['-1.12', '-1.46', '0.98', '0.77', '0.63', '-0.46', '−1.12', '−1.46', '−0.46']}
print(hits)
s8 = txt.get(8, ''); s27 = txt.get(27, '')
want8 = [('-1.12', r'[-−–]\s?1\.12'), ('-1.46', r'[-−–]\s?1\.46'), ('0.98', r'0\.98'), ('1.00', r'1\.00'), ('0.77', r'0\.77'), ('0.63', r'0\.63')]
miss8 = [k for k, p in want8 if not re.search(p, s8)]
log('gravity charts / content/gravity.md / analysis/gravity/takeaways.md / home', "Ramondo gravity deck slide 8: distance -1.12 (2000), -1.46 (2024); GDP 0.98, 1.00; R2 0.77, 0.63", '6 numbers', 'all on slide 8' if not miss8 else f'missing on slide 8: {miss8}', 'class material: 51 CAS_EC_391_gravity.pdf (not a data source)', 'match' if not miss8 else 'mismatch', n=6)
ok27 = bool(re.search(r'[-−–]\s?0\.46|0\.46', s27))
log('gravity charts / content/gravity.md', "Feyrer Suez sea-distance elasticity -0.46 (slide 27)", '-0.46', 'on slide 27' if ok27 else 'not on slide 27', 'class material: 51 CAS_EC_391_gravity.pdf', 'match' if ok27 else 'mismatch')
