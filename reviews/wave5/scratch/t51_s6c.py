"""T5.1 section 6 part 3: BCEAO end-2023/2024 DI positions (PDF p.64), DIP 2022 debt share,
rank-exclusions counts, and page citations in s6-fdi-motives / s6-rank-exclusions. Read-only on the project."""
import os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s6c')
SP = r'[\s   ]*'


def numpat(v):
    """'8948109.8' -> regex allowing any thin/normal space between thousands groups and comma decimal."""
    s = f'{v:,.1f}'
    ip, dp = s.split('.')
    groups = ip.split(',')
    return SP.join(groups) + ',' + dp


def page_of(rel, pat):
    t = docs.text(rel)
    out = []
    for m in re.finditer(pat, t, re.I | re.S):
        pg = t.rfind('[[page', 0, m.start())
        out.append(t[pg + 7:t.find(']]', pg)])
    return out

pdf24 = 'data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf'
vals = {('debt', 2023): 7253516.4, ('debt', 2024): 8948109.8, ('eq', 2023): 2870384.1, ('eq', 2024): 3188051.5,
        ('tot', 2023): 10331208.4, ('tot', 2024): 12343469.2}
found = {}
for k, v in vals.items():
    pgs = page_of(pdf24, numpat(v))
    found[k] = pgs
    log('s6-debt-share-stock (clean fdi_components)', f'BCEAO inward DI position {k[0]} end-{k[1]} XOF m {v:,.1f} on PDF p.64', f'{v:,.1f}', f'found on PDF page(s) {pgs}', pdf24, 'match' if '64' in pgs else 'untraceable', 'text layer search')
    print(k, v, pgs)
# If not in text layer, try OCR files
ch = chart('s6-debt-share-stock')
sen = dict(zip(ch['data']['series'][0]['x'], ch['data']['series'][0]['y']))
for y in (2023, 2024):
    sh = 100 * vals[('debt', y)] / (vals[('debt', y)] + vals[('eq', y)])
    log('s6-debt-share-stock', f'SEN debt share end-{y} (BCEAO annex: debt / (equity + debt))', f'{sen[y]:.4f}', f'{sh:.4f}', pdf24, 'match' if abs(sh - sen[y]) < 0.0006 else 'mismatch')
    print('share', y, sen[y], sh)
gap = max(vals[('tot', y)] - vals[('debt', y)] - vals[('eq', y)] for y in (2023, 2024))
print('gap XOF m', gap, ch['note'][-400:])
m = re.search(r'up to ([\d,.]+) billion', ch['note'])
log('s6-debt-share-stock note', 'BCEAO position total minus (equity + debt), max over 2023-2024, bn XOF', m.group(1) if m else '?', f'{gap / 1000:.3f}', pdf24, 'match' if m and same(float(m.group(1).replace(',', '')), gap / 1000, len(m.group(1).split('.')[1]) if '.' in m.group(1) else 0) else 'mismatch')
# DIP 2022: Senegal's own report, debt share
DIP = 'data/raw/imf/imf_dip_SEN_all_indicators.csv'
d = pd.read_csv(os.path.join(ROOT, DIP))
print(sorted(d.INDICATOR.unique())[:60])
sc = 1e6 if d.OBS_VALUE.abs().max() > 1e8 else 1


def dv(ind, y, cp='G001', t='O'):
    q = d[(d.INDICATOR == ind) & (d.DV_TYPE == t) & (d.TIME_PERIOD == y) & (d.COUNTERPART_COUNTRY == cp)]
    return float(q.OBS_VALUE.iloc[0]) / sc if len(q) else None

inds = sorted(i for i in d.INDICATOR.unique() if i.startswith('INWD'))
print('INWD indicators', inds)
eq22 = dv('INWD_E_NETLA_FALL_ALL', 2022) if 'INWD_E_NETLA_FALL_ALL' in inds else None
db22 = dv('INWD_D_NETLA_FALL_ALL_DBT', 2022) if 'INWD_D_NETLA_FALL_ALL_DBT' in inds else None
print('eq22, db22 candidates', eq22, db22)
for i in inds:
    print(i, dv(i, 2022))
# DIP: F51 = equity, FL = debt instruments, FALL = total
for y in (2021, 2022):
    e_, d_ = dv('INWD_D_NETLA_F51_ALL', y), dv('INWD_D_NETLA_FL_ALL', y)
    sh = 100 * d_ / (e_ + d_)
    shown = sen.get(y)
    if y == 2022:
        log('s6-debt-share-stock', 'SEN debt share end-2022 (IMF DIP official totals: FL / (F51 + FL))', f'{shown:.4f}', f'{sh:.4f}', DIP, 'match' if abs(sh - shown) < 0.0006 else 'mismatch')
    else:
        m = re.search(r'in 2021 the DIP gives ([\d.]+)%', ch['note'])
        log('s6-debt-share-stock note', 'DIP 2021 debt share (cross-check against IIP 55.7)', m.group(1) if m else '?', f'{sh:.3f}', DIP, 'match' if m and same(float(m.group(1)), sh, 1) else 'mismatch')
    print('DIP share', y, shown, sh)
# rank exclusions: how many of the 24 named centres have population < 1m (2024)
pop = wb('SP.POP.TOTL')
FC = [r[1] for r in chart('s6-rank-exclusions')['data']['rows'] if r[1] and r[2] == 'left out']
nodata = [i for i in FC if at(pop, i, 2024) is None]
small = [i for i in FC if at(pop, i, 2024) is not None and at(pop, i, 2024) < 1e6]
log('s6-rank-exclusions note', 'Named centres that also fall under the 1 million population cut (2024)', '15 of 24', f'{len(small)} of {len(FC)}: {small}', pop.attrs['file'], 'match' if (len(small), len(FC)) == (15, 24) else 'mismatch', f'{nodata} have no WDI population (not World Bank economies) and drop out of every rank anyway', n=2)
print('small', len(small), small, 'no WDI pop', nodata)
# page citations (numbers on the page)
cites = [
    ('data/raw/unctad_wir/t17_unctad_wir2019_en.pdf', '230', r'financial cent(er|re)s\s+in\s+the\s+Caribbean', 's6-rank-exclusions: WIR 2019 annex table 1 note a, PDF p.230'),
    ('data/raw/unctad_wir/t17_unctad_wir2019_en.pdf', '44', r'regional investment hub|investment hubs', 's6-rank-exclusions: WIR 2019 ch. I regional hubs, PDF p.44'),
    ('data/raw/unctad_wir/t17_unctad_wir2019_en.pdf', '45', r'Mauritius', 's6-rank-exclusions: WIR 2019 Mauritius hub role, PDF p.45'),
    ('data/raw/unctad_wir/t17_unctad_wir2019_en.pdf', '73', r'conduit', 's6-rank-exclusions: WIR 2019 Cyprus conduit, PDF p.73'),
    ('data/raw/unctad_wir/wir2026_ch01_en.pdf', '5', r'conduit', 's6-rank-exclusions: WIR 2026 ch. I conduit flows, PDF p.5'),
    ('data/raw/unctad_wir/wir2026_ch01_en.pdf', '18', r'United Kingdom', 's6-rank-exclusions: WIR 2026 ch. I UK hub, PDF p.18'),
    ('data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf', '44', r'num[ée]rique', 's6-fdi-motives: BCEAO 2024 digital strategy, PDF p.44'),
    ('data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf', '44', r'mine\s+de\s+BOTO.{0,40}Grand\s+Tortue', 's6-fdi-motives: BCEAO 2024 Boto / GTA linked to 2024 sector flows (p.44)'),
    ('data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf', '17', r'p[ée]trol|gaz|gazier', 's6-fdi-motives: BCEAO 2021 loans to oil and gas, PDF p.17'),
    ('data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf', '41', r'banque|h[ôo]tel', 's6-fdi-motives: BCEAO 2022 banks and hotels, PDF p.41'),
]
for rel, pg, pat, label in cites:
    pgs = page_of(rel, pat)
    ok = pg in pgs
    log(label, f'cited page {pg} contains /{pat}/', f'p.{pg}', f'pages with hits: {sorted(set(pgs), key=lambda s: int(s) if s.isdigit() else 0)[:20]}', rel, 'match' if ok else 'mismatch')
    print(label, ok, sorted(set(pgs), key=lambda s: int(s) if s.isdigit() else 0)[:20])
