"""T5.1 section 7: s7-cet-bands and s7-market-access from the WTO Senegal tariff profile PDF (raw), distinct-rate count
from the summary zip. Read-only on the project."""
import io, os, re, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s7_wtp')
PDF = 'data/raw/wto_tariff_profiles/SN_e.pdf'
T = docs.text(PDF)
lines = [l.strip() for l in T.split('\n')]


def nums(l):
    return [float(x.replace(',', '')) for x in re.findall(r'-?\d[\d,]*\.?\d*', l)]
# frequency distribution: lines after 'Agricultural products' / 'Non-agricultural products' in Part A.1
i_ag = lines.index('Agricultural products')
i_na = [i for i, l in enumerate(lines) if l == 'Non-agricultural products'][0]
fd = {}
for blk, i0 in (('ag', i_ag), ('na', i_na)):
    for l in lines[i0 + 1:i0 + 4]:
        if l.startswith('MFN applied 2025'):
            fd[(blk, 'lines')] = nums(l)[1:]   # drop the year
        elif l.startswith('Imports 2024'):
            fd[(blk, 'imports')] = nums(l)[1:]
        elif l.startswith('Final bound'):
            fd[(blk, 'bound')] = nums(l)
print(fd)
# ranges: duty-free, 0<=5, 5<=10, 10<=15, 15<=25, 25<=50, 50<=100, >100, NAV ; bands 0, 5, 10, 20, 35 -> idx 0,1,2,4,5
idx = [0, 1, 2, 4, 5]
cb = chart('s7-cet-bands')['data']['series']
keymap = {'Agricultural subheadings, 2025 (% of subheadings)': ('ag', 'lines'), 'Non-agricultural subheadings, 2025 (% of subheadings)': ('na', 'lines'),
          'Agricultural imports, 2024 (% of import value)': ('ag', 'imports'), 'Non-agricultural imports, 2024 (% of import value)': ('na', 'imports')}
for s in cb:
    ref = [fd[keymap[s['name']]][k] for k in idx]
    ok = all(same(a, b, 1) for a, b in zip(s['y'], ref))
    empty = [fd[keymap[s['name']]][k] for k in (3, 6, 7, 8)]
    log('s7-cet-bands', s['name'] + ' (5 bands)', str(s['y']), str(ref) + f'; ranges between bands {empty}', PDF, 'match' if ok and not any(empty) else 'mismatch', '' if not any(empty) else 'non-empty range between bands', n=5)
    print('OK ' if ok else 'MISMATCH', s['name'], s['y'], ref, empty)
# distinct applied rates and max
z = zipfile.ZipFile(os.path.join(ROOT, 'data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip'))
x = pd.read_excel(io.BytesIO(z.read('Summ_all_EN_WTP26.xlsx')), header=None)
x[1] = x[1].astype(str).str.strip()
sen = x[x[1] == 'Senegal'].iloc[0]
log('s7-cet-bands note', 'Senegal distinct MFN applied rates and max applied duty', '5; 35', f'{sen[18]}; {sen[16]}', 'data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip', 'match' if int(sen[18]) == 5 and float(sen[16]) == 35 else 'mismatch', n=2)
print('distinct', sen[18], 'max', sen[16])
# market access table
ma = chart('s7-market-access')['data']['rows']
pb = {}
blk = None
for l in lines[lines.index('Part B Exports to major trading partners and duties faced'):]:
    if l == 'Agricultural products':
        blk = 'Agricultural'
    elif l == 'Non-agricultural products':
        blk = 'Non-agricultural'
    m = re.match(r'^\d\. (.+?) (20\d\d) (.+)$', l)
    if m and blk:
        v = nums(m.group(3))
        pb[(m.group(1), blk)] = dict(year=m.group(2), exp=v[0], hs2=v[1], hs6=v[2], simple=v[3], mfnw=v[4], margin=v[5], tl_df=v[6], val_df=v[7])
    if l == 'Summary':
        break
print(len(pb), list(pb)[:3])
bad = []; n = 0
for r in ma[:-1]:
    p = pb[(r[0], r[1])]
    want = [p['year'], f"{p['exp']:,.0f}", f"{p['mfnw']:.1f}", f"{p['margin']:.1f}", f"{p['mfnw'] - p['margin']:.1f}", f"{p['val_df']:.1f}"]
    shown = r[2:8]
    n += 6
    for a, b in zip(shown, want):
        if a != b:
            bad.append((r[0], r[1], a, b))
log('s7-market-access', '10 market-product rows x 6 (year, exports, MFN weighted, margin, after-pref = MFN - margin, duty-free value %)', f'{n} cells', f'{n - len(bad)} match', PDF, 'match' if not bad else 'mismatch', str(bad), n=n)
print('market access bad', bad)
E = np.array([pb[(r[0], r[1])]['exp'] for r in ma[:-1]])
W = lambda k: float((E * np.array([pb[(r[0], r[1])][k] for r in ma[:-1]])).sum() / E.sum())
tot = ma[-1]
got = [f'{E.sum():,.0f}', f"{W('mfnw'):.1f}", f"{W('margin'):.1f}", f"{W('mfnw') - W('margin'):.1f}", f"{W('val_df'):.1f}"]
ok = got == tot[3:8]
log('s7-market-access', 'Export-weighted total row (exports, MFN, margin, after-pref, duty-free %)', ' | '.join(tot[3:8]), ' | '.join(got), PDF, 'match' if ok else 'mismatch', f"unrounded: MFN {W('mfnw'):.3f}, margin {W('margin'):.3f}, after {W('mfnw') - W('margin'):.3f}, df {W('val_df'):.3f}", n=5)
print('total', tot[3:8], got)
log('s7-market-access takeaway', 'about 6.6% MFN, about 0.1% after preferences, 97% duty-free; Mali non-ag 100% duty-free', '6.6; 0.1; 97; 100', f"{W('mfnw'):.2f}; {W('mfnw') - W('margin'):.2f}; {W('val_df'):.1f}; {pb[('Mali', 'Non-agricultural')]['val_df']}", PDF, 'match' if same(6.6, W('mfnw'), 1) and same(0.1, W('mfnw') - W('margin'), 1) and same(97, W('val_df'), 0) else 'mismatch', n=4)
# restrictions row: Mali 1,315 million in 2023, all duty-free
p = pb[('Mali', 'Non-agricultural')]
log('s7-restrictions', "Mali top non-ag market: 1,315 million US$ in 2023, all duty-free", '1,315; 2023; 100', f"{p['exp']:,.0f}; {p['year']}; {p['val_df']}", PDF, 'match' if p['exp'] == 1315 and p['year'] == '2023' and p['val_df'] == 100 else 'mismatch', n=3)
# bound-applied: 10.8% ag and 0.5% non-ag above 30% ceiling (25<=50 range), ag 20% band 43.8
log('s7-bound-applied / s7-cet-bands / s7-restrictions', '35% band share: 10.8% ag, 0.5% non-ag subheadings; 10.3% ag imports; 20% band 43.8% ag', '10.8; 0.5; 10.3; 43.8', f"{fd[('ag', 'lines')][5]}; {fd[('na', 'lines')][5]}; {fd[('ag', 'imports')][5]}; {fd[('ag', 'lines')][4]}", PDF, 'match' if [fd[('ag', 'lines')][5], fd[('na', 'lines')][5], fd[('ag', 'imports')][5], fd[('ag', 'lines')][4]] == [10.8, 0.5, 10.3, 43.8] else 'mismatch', n=4)
# trade-weighted year label (PDF says 'Trade weighted average 2025' with imports 2024)
m = re.search(r'Trade weighted average (\d{4}) ([\d.]+)', T)
log('s7-tariff-ranks / s7-tariff-peers', 'Trade-weighted average all products 9.2 (site labels it 2024 = import-weight year)', '9.2 (2024)', f'{m.group(2)} (PDF label {m.group(1)}, imports 2024)', PDF, 'match' if m and m.group(2) == '9.2' else 'mismatch', 'OBS: WTO prints the tariff year 2025 on this line; the weights are 2024 imports. Site label 2024 is the weight year.')
