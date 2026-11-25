"""T5.1 pages: numbers left unmatched by t51_pages.py that need their own re-derivation. Read-only on the project."""
import glob, json, os, re, sys, unicodedata
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('pages_extra')


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 3), raw, 'match' if ok else 'mismatch', note, n)
    print('OK ' if ok else 'MISMATCH', where, item, shown, val)

# s1 enrollment (WDI raw)
pr = wb('SE.PRM.ENRR'); te = wb('SE.TER.ENRR')
chk('analysis/s1/takeaways.md', 'Primary gross enrollment 2015', 84.9, at(pr, 'SEN', 2015), 1, pr.attrs['file'])
chk('analysis/s1/takeaways.md', 'Primary gross enrollment 2019', 83.3, at(pr, 'SEN', 2019), 1, pr.attrs['file'])
log('analysis/s1/takeaways.md', 'No primary data 2016-2018', 'none 2016-2018', str([y for y in (2016, 2017, 2018) if at(pr, 'SEN', y) is not None]), pr.attrs['file'], 'match' if all(at(pr, 'SEN', y) is None for y in (2016, 2017, 2018)) else 'mismatch')
chk('analysis/s1/takeaways.md', 'Tertiary gross enrollment 2024', 15.3, at(te, 'SEN', 2024), 1, te.attrs['file'])
log('analysis/s1/takeaways.md', 'SSA tertiary series ends 2021', '2021', str(max(te[te.iso3 == 'SSF'].year)), te.attrs['file'], 'match' if max(te[te.iso3 == 'SSF'].year) == 2021 else 'mismatch')
# s5 TiVA identity and levels
sh = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv'))
lv = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv'))
econ = sorted(set(sh.REF_AREA) & (WB_ECON | NONWB))
print('FVA share units', sh[sh.MEASURE == 'EXGR_FVA'].UNIT_MEASURE.unique(), 'FEXGR units', sh[sh.MEASURE == 'FEXGR_DVA'].UNIT_MEASURE.unique())
fu = [u for u in ('PT_EXGR_T', 'PT_EXGR') if (sh[(sh.MEASURE == 'EXGR_FVA') & (sh.UNIT_MEASURE == u)]).shape[0]][0]
B = sh[(sh.MEASURE == 'EXGR_FVA') & (sh.UNIT_MEASURE == fu) & sh.REF_AREA.isin(econ)].pivot_table(index='TIME_PERIOD', columns='REF_AREA', values='OBS_VALUE')
L = {m: lv[(lv.MEASURE == m) & lv.REF_AREA.isin(econ)].pivot_table(index='TIME_PERIOD', columns='REF_AREA', values='OBS_VALUE') for m in ['EXGR', 'EXGR_FVA', 'EXGR_DVA']}
gap = (B - 100 * L['EXGR_FVA'] / L['EXGR']).abs()
TR = 'data/raw/oecd_tiva/tiva2025_main{sh,lv}_total_allareas.csv'
chk('analysis/s5/takeaways.md', 'TiVA identity: max |published FVA share - FVA / gross| over 80 economies and all years', 0.0035, float(gap.max().max()), 4, TR, f'economies {len(econ)}, years {B.shape[0]}')
chk('analysis/s5/takeaways.md', 'SEN 2022 domestic value added USD m', 4813, L['EXGR_DVA'].loc[2022, 'SEN'], 0, TR)
F = sh[(sh.MEASURE == 'FEXGR_DVA') & (sh.UNIT_MEASURE == 'PT_EXGR_T') & (sh.REF_AREA == 'SEN')].set_index('TIME_PERIOD').OBS_VALUE
chk('analysis/s5/takeaways.md', "SEN 2022 domestic value added in others' exports (derived = forward share x gross) USD m", 1222, F[2022] / 100 * L['EXGR'].loc[2022, 'SEN'], 0, TR)
# s5 World Bank GVC-related trade 2022 (clean only; raw zips git-ignored)
g = pd.read_csv(os.path.join(CLEAN, 'gvc_wb_country_year.csv'))
gs = g[(g.iso3 == 'SEN') & (g.year == 2022)].iloc[0]
chk('analysis/s5/takeaways.md', 'WB GVC-related trade SEN 2022 USD m (clean; WITS raw zips git-ignored)', 2321, gs.gvc, 0, 'data/clean/gvc_wb_country_year.csv')
chk('analysis/s5/takeaways.md', 'WB GVC-related share 2022 %', 37.2, gs.gvc_share, 1, 'data/clean/gvc_wb_country_year.csv')
for k, v in [('pure_backward_share', 19.6), ('pure_forward_share', 13.9), ('two_sided_share', 3.6)]:
    chk('analysis/s5/takeaways.md', f'WB {k} 2022', v, gs[k], 1, 'data/clean/gvc_wb_country_year.csv')
# gravity min / max years of the core yearly elasticity (series verified in t51_gravity)
s = [x for x in chart('gravity-distance-elasticity-by-year')['data']['series'] if x['name'].startswith('Senegal, size and distance only')][0]
ymin = s['x'][int(np.argmin(s['y']))]; ymax = s['x'][int(np.argmax(s['y']))]
log('content/gravity.md', 'Core yearly distance elasticity: most negative in 2015, least negative in 2008', '2015; 2008', f'{ymin}; {ymax}', 'gravity-distance-elasticity-by-year (series re-derived in t51_gravity.py)', 'match' if (ymin, ymax) == (2015, 2008) else 'mismatch', n=2)


def norm(t):
    t = unicodedata.normalize('NFKC', t).replace('’', "'").replace('­', '')
    return re.sub(r'\s+', ' ', t)
W = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf'
A = 'data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf'


def para(rel, num):
    t = docs.text(rel)
    for m in re.finditer(re.escape(num) + r'\.\s', t):
        seg = t[m.start():m.start() + 2500]
        nxt = re.search(r'\n\s*\d\.\d{1,2}\.\s', seg[6:])
        seg = seg[:6 + nxt.start()] if nxt else seg
        if len(seg) > 80:
            return norm(seg)
    return ''
cites = [('content/s7.md', 'WAEMU report para 2.21-2.22: EBA for LDCs; AGOA eligibility conditions', W, ['2.21', '2.22'], [r'Everything But Arms|EBA', r'AGOA', r'(rule of law|workers)']),
         ('content/s7.md', 'Senegal annex para 3.26: notified no import licensing regime', A, ['3.26'], [r'licens']),
         ('content/s7.md', 'Senegal annex para 3.28 and its Table 3.2: approval for food, medicines, gold, arms', A, ['3.28'], [r'(food|foodstuff)', r'Table 3\.2']),
         ('content/s7.md', 'Senegal annex para 3.42: free zone and SEZ regimes "the main tools for promoting exports"', A, ['3.42'], [r'main tools for promoting exports']),
         ('content/s7.md', 'WAEMU report para 2.8: WAEMU Treaty dated 11 January 1994', W, ['2.8'], [r'11 January 1994'])]
for where, item, rel, ps, pats in cites:
    seg = ' '.join(para(rel, p) for p in ps)
    miss = [p for p in pats if not re.search(p, seg)]
    log(where, item, 'see item', ('all found' if not miss else f'missing {miss}') + ' | ' + seg[:200], rel, 'match' if not miss and seg else 'mismatch', n=len(pats))
    print('OK ' if not miss else 'CHECK', item, miss, seg[:200] if miss else '')
tt = norm(docs.text(A))
t32 = tt[tt.find('Table 3.2 Products subject to authorization or approval, March 2017 Product'):][:900]
okt = all(re.search(p, t32) for p in [r'Food products', r'(Veterinary medicines|Pharmaceuticals)', r'Gold Approval', r'Arms and ammunition'])
log('content/s7.md', 'WTO 2017 Senegal annex Table 3.2 (cited via para 3.28): food, medicines, gold, arms need approval', 'food, medicines, gold, arms', t32[:160], A, 'match' if okt else 'mismatch', n=4)
# WTO LDC list includes Senegal (home.md)
ldc = norm(docs.text('data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html'))
log('content/home.md / s7 takeaways', "Senegal on the WTO's list of least developed countries", 'listed', 'listed' if 'Senegal' in ldc else 'NOT listed', 'data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html', 'match' if 'Senegal' in ldc else 'mismatch')
print('LDC', 'Senegal' in ldc)
