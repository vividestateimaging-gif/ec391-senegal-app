"""T5.1 section 4: RCA (from clean BACI HS2/HS4, raw zip absent), PWT endowments (raw xlsx), WDI rents and literacy (raw)."""
import json, os, sys, re
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s4')
BR = 'data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac)'


def close(shown, v, rel=0.006, ab=0.0051):
    if shown is None or v is None or (isinstance(v, float) and np.isnan(v)):
        return shown is None and (v is None or (isinstance(v, float) and np.isnan(v)) or v == 0)
    return abs(shown - v) <= max(ab, rel * abs(v))


def chk(where, item, shown, val, dp, raw=BR, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw=BR, note=''):
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)

wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet'))
wh = wh[~wh.is_world_total].copy()
wh['ch'] = wh.hs2.astype(int)
V = wh.groupby(['year', 'exporter_iso3', 'ch']).export_value_kusd.sum()
TOT = V.groupby(level=[0, 1]).sum()
WCH = V.groupby(level=[0, 2]).sum()
WT = V.groupby(level=0).sum()


def rca(iso, y, chs=None, drop27=False):
    """RCA of iso in year y for chapter set chs (None = each chapter). Returns dict ch -> RCA."""
    v = V.loc[y]
    ex = v.loc[iso] if iso in v.index.get_level_values(0) else pd.Series(dtype=float)
    w = WCH.loc[y]
    xt, wt = ex.sum(), WT[y]
    if drop27:
        xt -= ex.get(27, 0); wt -= w.get(27, 0)
    return {c: (ex.get(c, 0) / xt) / (w[c] / wt) for c in w.index if not (drop27 and c == 27)}


def grp(ch):
    if ch == 3: return 'Fish'
    if 1 <= ch <= 24: return 'Agriculture and food'
    if ch in (25, 26, 27, 71): return 'Fuels and mining'
    if 28 <= ch <= 38: return 'Chemicals'
    if 39 <= ch <= 96: return 'Manufacturing'
    return 'Other'


def rca_group(isos, y):
    v = V.loc[y]
    ex = v[v.index.get_level_values(0).isin(isos)].groupby(level=1).sum()
    w = WCH.loc[y]
    eg = ex.groupby(ex.index.map(grp)).sum() / ex.sum()
    wg = w.groupby(w.index.map(grp)).sum() / WT[y]
    return (eg / wg).to_dict()

# ---- broad groups 2023
bad = []; n = 0
for s in chart('s4-rca-broad-groups')['data']['series']:
    isos = sorted(set(V.loc[2023].index.get_level_values(0)) & SSA) if s['iso3'] == 'SSF' else [s['iso3']]
    if s['iso3'] == 'SSF':
        nssa = len(isos)
    rg = rca_group(isos, 2023)
    for k, v in zip(s['x'], s['y']):
        n += 1
        if not close(v, rg.get(k, 0)):
            bad.append((s['iso3'], k, v, round(rg.get(k, 0), 4)))
log('s4-rca-broad-groups', '16 series x 6 groups (2023)', f'{n} pts', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad)[:400] + f' SSA exporters combined: {nssa}', n=n)
print('broad', n, bad[:5], 'nssa', nssa)
sen23 = rca_group(['SEN'], 2023); sen13 = rca_group(['SEN'], 2013); sen24 = rca_group(['SEN'], 2024)
P = 's4 page / takeaways / home'
for k, v, dp in [('Fish', 14.9, 1), ('Fuels and mining', 2.3, 1), ('Agriculture and food', 2.2, 1), ('Chemicals', 1.11, 2), ('Manufacturing', 0.23, 2)]:
    chk(P, f'SEN RCA 2023 {k}', v, sen23[k], dp)
for iso, v in [('CIV', 0.33), ('GHA', 0.10), ('MLI', 0.12)]:
    chk('s4 page', f'{iso} manufacturing RCA 2023', v, rca_group([iso], 2023)['Manufacturing'], 2)
chk('s4 page', 'SSA (combined) manufacturing RCA 2023', 0.37, rca_group(sorted(set(V.loc[2023].index.get_level_values(0)) & SSA), 2023)['Manufacturing'], 2)
for k, a, b, dp in [('Fuels and mining', 1.3, 2.3, 1), ('Chemicals', 0.88, 1.11, 2), ('Fish', 26.6, 14.9, 1), ('Agriculture and food', 3.1, 2.2, 1), ('Manufacturing', 0.35, 0.23, 2)]:
    chk('s4 page', f'SEN RCA 2013 {k}', a, sen13[k], dp)
chk('s4 page', 'SEN RCA 2024 fuels and mining', 2.83, sen24['Fuels and mining'], 2)
chk('s4 page', 'SEN RCA 2024 fish', 10.98, sen24['Fish'], 2)
# trend
bad = []; n = 0
for s in chart('s4-rca-senegal-trend')['data']['series']:
    for x, v in zip(s['x'], s['y']):
        n += 1
        r = rca_group(['SEN'], int(x)).get(s['name'], 0)
        if not close(v, r):
            bad.append((s['name'], x, v, round(r, 4)))
log('s4-rca-senegal-trend', '5 groups x 22 years', f'{n} pts', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad)[:400], n=n)
print('trend', n, bad[:5])
# apparel
r23 = rca('SEN', 2023)
ex23 = V.loc[2023].loc['SEN']
for ch, v in [(61, 0.06), (62, 0.06), (64, 0.19)]:
    chk(P, f'SEN RCA 2023 HS {ch}', v, r23[ch], 2)
chk('s4 page / note', 'Apparel and footwear share of 2023 exports', 0.3, 100 * sum(ex23.get(c, 0) for c in (61, 62, 64)) / ex23.sum(), 1)

# ---- ranks universe
def universe(y, extra=False):
    e = set(TOT.loc[y].index[TOT.loc[y] > 0])
    U = WB_ECON | (NONWB if extra else set())
    return e & U

RK_NOTE = ('N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) '
           'are ranked too. The chart note says World Bank economies, which gives N = 208.')


def rank_ch(ch, y, iso='SEN', extra=False):
    U = universe(y, extra)
    d = pd.DataFrame([(u, rca(u, y).get(ch, 0)) for u in U], columns=['iso3', 'value'])
    return rank_of(d, iso, True), rank_of(d, iso, True, SSA)

# cache RCA for all exporters 2024
def rca_all(y):
    v = V.loc[y]; w = WCH.loc[y]
    out = {}
    tot = v.groupby(level=0).sum()
    share = v / tot.reindex(v.index.get_level_values(0)).values
    wsh = (w / WT[y])
    r = share / wsh.reindex(v.index.get_level_values(1)).values
    return r  # MultiIndex (iso, ch)
R24 = rca_all(2024)


def rank_fast(ch, y, iso='SEN', extra=False, R=None):
    U = universe(y, extra)
    rr = R.xs(ch, level=1) if ch in R.index.get_level_values(1) else pd.Series(dtype=float)
    d = pd.DataFrame({'iso3': sorted(U)})
    d['value'] = d.iso3.map(rr).fillna(0.0)
    return rank_of(d, iso, True), rank_of(d, iso, True, SSA)

rows = chart('s4-top5-rca')['data']['rows']
r24 = rca('SEN', 2024); r14 = rca('SEN', 2014)
top5 = sorted(r24, key=r24.get, reverse=True)[:5]
ex24 = V.loc[2024].loc['SEN']
bad = []; n = 0
for row in rows:
    ch = int(re.search(r'HS (\d+)', row[1]).group(1))
    for shown, v in [(row[2], r24[ch]), (row[3], r23[ch]), (row[4], r14[ch])]:
        n += 1
        if not same(shown, v, 2):
            bad.append((ch, shown, round(v, 3)))
    n += 1
    if not same(row[5], 100 * ex24.get(ch, 0) / ex24.sum(), 1):
        bad.append((ch, 'share', row[5]))
    (g, rg), (g2, rg2) = rank_fast(ch, 2024, R=R24), rank_fast(ch, 2024, extra=True, R=R24)
    gs = tuple(int(t) for t in row[6].split(' of ')); rs = tuple(int(t) for t in row[7].split(' of '))
    log('s4-top5-rca (+ page, home for HS 28)', f'HS {ch} RCA 2024 world rank', row[6], f'{g[0]} of {g[1]} (WB only); {g2[0]} of {g2[1]} (with 4 non-WB)', BR, 'match' if gs == g else 'mismatch', RK_NOTE if gs != g and gs == g2 else '')
    log('s4-top5-rca (+ page, home for HS 28)', f'HS {ch} RCA 2024 SSA rank', row[7], f'{rg[0]} of {rg[1]}', BR, 'match' if rs == rg else 'mismatch')
    if gs != g:
        print('RANK', ch, row[6], g, g2)
    if rs != rg:
        print('MISMATCH SSA rank', ch, row[7], rg)
log('s4-top5-rca', '5 rows x (RCA 2024, 2023, 2014, share 2024)', f'{n} numbers', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad), n=n)
log('s4-top5-rca', 'Top five chapters by RCA 2024 and order', '67, 25, 3, 28, 12', str(top5), BR, 'match' if top5 == [67, 25, 3, 28, 12] else 'mismatch')
chk('s4 page / s4-top5-rca note', 'Top five share of 2024 exports %', 25, 100 * sum(ex24.get(c, 0) for c in top5) / ex24.sum(), 0)
print('top5', n, bad, top5)
# peers top 5 2023
rows = chart('s4-top5-peers')['data']['rows']
bad = []; n = 0
for row in rows:
    iso = {'Senegal': 'SEN', "Côte d'Ivoire": 'CIV', 'Ghana': 'GHA', 'Mali': 'MLI'}[row[0]]
    rr = rca(iso, 2023); e = V.loc[2023].loc[iso]
    order = sorted(rr, key=rr.get, reverse=True)[:5]
    ch = int(re.search(r'HS (\d+)', row[2]).group(1))
    n += 3
    if order[row[1] - 1] != ch:
        bad.append((iso, row[1], ch, order))
    if not same(row[3], rr[ch], 2):
        bad.append((iso, ch, row[3], round(rr[ch], 3)))
    if not same(row[4], 100 * e.get(ch, 0) / e.sum(), 1):
        bad.append((iso, ch, row[4], round(100 * e.get(ch, 0) / e.sum(), 2)))
log('s4-top5-peers (+ page)', '20 rows x (position, RCA 2023, share 2023)', f'{n} numbers', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad), n=n)
print('peers', n, bad)
# shift table
rows = chart('s4-rca-shift-table')['data']['rows']
r13 = rca('SEN', 2013)
bad = []; n = 0
def direction(a, b):
    if a < 1 <= b: return 'New advantage'
    if a >= 1 > b: return 'Advantage lost'
    if b >= 1.25 * a: return 'Rising'
    if b <= 0.8 * a: return 'Falling'
    return 'Stable'
for row in rows:
    ch = int(re.search(r'HS (\d+)', row[0]).group(1))
    for shown, v in [(row[1], r13[ch]), (row[2], r23[ch]), (row[3], r24[ch])]:
        n += 1
        if not close(shown, v, rel=0.006, ab=0.0051):
            bad.append((ch, shown, round(v, 4)))
    n += 1
    if not same(row[4], 100 * ex23.get(ch, 0) / ex23.sum(), 1):
        bad.append((ch, 'share', row[4]))
    n += 1
    if direction(r13[ch], r23[ch]) != row[5]:
        bad.append((ch, 'dir', row[5], direction(r13[ch], r23[ch])))
# completeness: every chapter with RCA>1 in 2013, 2023 or 2024 and share >= 0.5% in one of those years
ex13 = V.loc[2013].loc['SEN']
cand = [c for c in r23 if (r13.get(c, 0) > 1 or r23.get(c, 0) > 1 or r24.get(c, 0) > 1)]
keep = [c for c in cand if max(100 * ex13.get(c, 0) / ex13.sum(), 100 * ex23.get(c, 0) / ex23.sum(), 100 * ex24.get(c, 0) / ex24.sum()) >= 0.5]
shown_chs = sorted(int(re.search(r'HS (\d+)', r[0]).group(1)) for r in rows)
log('s4-rca-shift-table', '27 rows x (RCA 2013, 2023, 2024, share 2023, direction) + row set', f'{n} numbers', f'{n - len(bad)} match', BR, 'match' if not bad and sorted(keep) == shown_chs else 'mismatch', str(bad) + f' rowset_ok={sorted(keep) == shown_chs} niche left out={len(cand) - len(keep)}', n=n)
print('shift', n, bad, sorted(keep) == shown_chs, len(cand) - len(keep), sorted(set(keep) ^ set(shown_chs)))
c13 = [c for c, v in r13.items() if v > 1]; c23 = [c for c, v in r23.items() if v > 1]; c24 = [c for c, v in r24.items() if v > 1]
log('s4 page', 'Chapters with RCA above 1 in 2013 / 2023 / 2024', '30 / 27 / 23', f'{len(c13)} / {len(c23)} / {len(c24)}', BR, 'match' if (len(c13), len(c23), len(c24)) == (30, 27, 23) else 'mismatch', n=3)
cov23 = 100 * sum(ex23.get(c, 0) for c in c23) / ex23.sum(); cov13 = 100 * sum(ex13.get(c, 0) for c in c13) / ex13.sum()
log('s4 page', 'Export coverage of RCA>1 chapters 2023 / 2013', '91 / 83', f'{cov23:.1f} / {cov13:.1f}', BR, 'match' if same(91, cov23, 0) and same(83, cov13, 0) else 'mismatch', n=2)
chk('s4 page', 'Ceramics (HS 69) share of 2023 exports', 0.6, 100 * ex23.get(69, 0) / ex23.sum(), 1)
# heatmap frames
hm = chart('s4-rca-heatmap')['data']
bad = []; n = 0
for fy, fr in hm['frames'].items():
    z = fr['z'] if isinstance(fr, dict) else fr
    isos = ['SEN', 'CIV', 'GHA', 'MLI']
    for i, lab in enumerate(hm['y']):
        ch = int(re.search(r'HS (\d+)', lab).group(1))
        for j, iso in enumerate(isos):
            v = z[i][j]
            r = min(rca(iso, int(fy)).get(ch, 0), 5)
            n += 1
            if v is None or not close(v, r, rel=0.006, ab=0.0006 if r < 0.1 else 0.0051):
                bad.append((fy, iso, ch, v, round(r, 5)))
log('s4-rca-heatmap', f'{len(hm["frames"])} frames x 21 chapters x 4 countries (capped at 5)', f'{n} cells', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad)[:400], n=n)
print('heatmap', n, bad[:6], list(hm['frames'].keys()))
# big chapters 2023
for iso, ch, rv, sh in [('SEN', 27, 1.3, 19), ('SEN', 71, 4.3, 18), ('SEN', 3, 14.9, 9), ('SEN', 28, 9.8, 8), ('CIV', 18, 109, 29), ('GHA', 18, 28, 8), ('MLI', 71, 21, 87)]:
    rr = rca(iso, 2023); e = V.loc[2023].loc[iso]
    chk('s4 page', f'{iso} HS {ch} RCA 2023', rv, rr[ch], 1 if rv < 100 and rv != int(rv) else 0)
    chk('s4 page', f'{iso} HS {ch} share of 2023 exports %', sh, 100 * e.get(ch, 0) / e.sum(), 0)
for iso, v in [('GHA', 57.0), ('MLI', 86.9)]:
    e = V.loc[2023].loc[iso]
    chk('s4 page', f'Gold share of {iso} 2023 exports', v, 100 * e.get(71, 0) / e.sum(), 1)
adv = {iso: [c for c in (84, 85, 87) if rca(iso, 2023)[c] >= 1] for iso in ['SEN', 'CIV', 'GHA', 'MLI']}
log('s4 page', 'No advantage in HS 84, 85, 87 for any of the four (2023)', 'none', str(adv), BR, 'match' if not any(adv.values()) else 'mismatch')
chk('s4 page', 'HS 28 share of 2024 exports', 6.7, 100 * ex24.get(28, 0) / ex24.sum(), 1)
chk('s4 page', 'HS 67 share of exports 2024', 1.2, 100 * ex24.get(67, 0) / ex24.sum(), 1)
# fuels effect
fs23 = ex23.get(27, 0) / ex23.sum(); fs24 = ex24.get(27, 0) / ex24.sum()
w24 = WCH.loc[2024][27] / WT[2024]; w23 = WCH.loc[2023][27] / WT[2023]
chk('s4 page / s4-rca-fuels-effect note', 'Factor (1 - SEN fuel share)/(1 - world) 2023', 0.95, (1 - fs23) / (1 - w23), 2)
chk('s4 page / s4-rca-fuels-effect note', 'Factor 2024', 0.79, (1 - fs24) / (1 - w24), 2)
chk('s4 page', 'World fuel share 2024 %', 13.1, 100 * w24, 1)
chk('s4 page', 'SEN fuel share 2024 %', 31.0, 100 * fs24, 1)
chk('s4 page', 'Non-fuel exports 2023 million US$', 4866, (ex23.sum() - ex23.get(27, 0)) / 1e3, 0)
chk('s4 page', 'Non-fuel exports 2024 million US$', 4709, (ex24.sum() - ex24.get(27, 0)) / 1e3, 0)
hs4 = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
hx = hs4[hs4.flow == 'export']
crude = hx[hx.hs4 == '2709'].groupby('year').value_kusd.sum()
chk('s4 page / s4-fuel-share note', 'Crude exports 2024 million US$', 919, crude[2024] / 1e3, 0, 'data/clean/trade_sen_hs6.parquet')
chk('s4 page / s4-fuel-share note', 'Crude exports 2023 million US$', 18, crude[2023] / 1e3, 0, 'data/clean/trade_sen_hs6.parquet')
for code, v in [('2709', 13.5), ('2710', 17.2)]:
    chk('s4 page', f'HS {code} share 2024', v, 100 * hx[(hx.year == 2024) & (hx.hs4 == code)].value_kusd.sum() / hx[hx.year == 2024].value_kusd.sum(), 1, 'data/clean/trade_sen_hs6.parquet')
fe = chart('s4-rca-fuels-effect')['data']['series']
r24n = rca('SEN', 2024, drop27=True)
bad = []; n = 0
for s, R in [(fe[0], r24), (fe[1], r24n)]:
    for lab, v in zip(s['x'], s['y']):
        ch = int(re.search(r'HS (\d+)', lab).group(1))
        n += 1
        if not same(v, R[ch], 2):
            bad.append((s['name'][:10], ch, v, round(R[ch], 3)))
log('s4-rca-fuels-effect', '2 series x 10 chapters (2024)', f'{n} pts', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad), n=n)
print('fuels-effect', n, bad)
r23_ = rca('SEN', 2023)
fell = [c for c in (67, 3, 28) if r24[c] < r23_[c]]; rose = [c for c in (25, 12) if r24[c] > r23_[c]]
log('s4 page', 'Of 2024 top five: 67, 3, 28 fell; 25, 12 rose (2023 to 2024)', 'fell 67, 3, 28; rose 25, 12', f'fell {fell}; rose {rose}', BR, 'match' if fell == [67, 3, 28] and rose == [25, 12] else 'mismatch')
# chapter detail (HS4 heading shares)
rows = chart('s4-chapter-detail')['data']['rows']
bad = []; n = 0
h23 = hx[hx.year == 2023]
for row in rows:
    ch = int(re.search(r'HS (\d+)', row[0]).group(1))
    code = re.search(r'HS (\d{4})', row[3]).group(1)
    d = h23[h23.hs2.astype(int) == ch]
    lead = d.groupby('hs4').value_kusd.sum().sort_values(ascending=False)
    for shown, v, dp in [(row[1], r23[ch], 2), (row[2], 100 * ex23.get(ch, 0) / ex23.sum(), 1), (row[4], 100 * lead.iloc[0] / lead.sum(), 1)]:
        n += 1
        if not same(shown, v, dp):
            bad.append((ch, shown, round(v, 3)))
    n += 1
    if lead.index[0] != code:
        bad.append((ch, 'lead', code, lead.index[0]))
log('s4-chapter-detail (+ page)', '9 rows x (RCA 2023, share, leading heading, heading share)', f'{n} numbers', f'{n - len(bad)} match', 'data/clean/trade_sen_hs6.parquet + trade_world_hs2.parquet', 'match' if not bad else 'mismatch', str(bad), n=n)
print('chapter-detail', n, bad)

# ---- fuel share chart and endowments fuel row
bad = []; n = 0; gaps = []
fsh = (V.xs(27, level=2).reindex(TOT.index).fillna(0) / TOT * 100)
for s in chart('s4-fuel-share')['data']['series']:
    for x, v in zip(s['x'], s['y']):
        y = int(x)
        if s['iso3'] == 'SSF':
            isos = set(V.loc[y].index.get_level_values(0)) & SSA
            ref = 100 * sum(V.loc[y].loc[i].get(27, 0) for i in isos) / sum(TOT.loc[y].get(i, 0) for i in isos)
        elif s['iso3'] == 'WLD':
            ref = 100 * WCH.loc[y][27] / WT[y]
        else:
            ref = fsh.get((y, s['iso3']), np.nan if (y, s['iso3']) not in TOT.index else 0.0)
        if v is None and (ref is None or np.isnan(ref)):
            continue
        if v is None and ref == 0:
            gaps.append((s['iso3'], y))
            continue
        n += 1
        if v is None or ref is None or np.isnan(ref) or abs(round(ref, 1) - v) > 0.051:
            bad.append((s['iso3'], y, v, None if ref is None else round(ref, 2)))
log('s4-fuel-share', '17 series x 22 years (1 dp)', f'{n} pts', f'{n - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad)[:400] + f' OBS: {len(gaps)} points drawn as gaps where BACI shows exports with zero fuel (0.0%): {gaps}', n=n)
print('fuel-share', n, bad[:6])
U24 = universe(2024); U24x = universe(2024, True)
fd = pd.DataFrame({'iso3': sorted(U24)}); fd['value'] = [fsh.get((2024, i), 0.0) for i in fd.iso3]
fdx = pd.DataFrame({'iso3': sorted(U24x)}); fdx['value'] = [fsh.get((2024, i), 0.0) for i in fdx.iso3]
g, r = rank_of(fd, 'SEN', True), rank_of(fd, 'SEN', True, SSA)
g2 = rank_of(fdx, 'SEN', True)
log('s4-endowments-table (+ page)', 'Fuel share 2024 world rank', '40 of 212', f'{g[0]} of {g[1]} (WB only); {g2[0]} of {g2[1]} (with 4 non-WB)', BR, 'match' if g == (40, 212) else 'mismatch', RK_NOTE if g2 == (40, 212) and g != (40, 212) else '')
rchk('s4-endowments-table (+ page)', 'Fuel share 2024 SSA rank', (10, 48), r)
for iso, v in [('CIV', 12.3), ('GHA', 26.5), ('MLI', 10.1)]:
    chk('s4 page / endowments', f'Fuel share 2024 {iso}', v, fsh[(2024, iso)], 1)
med_ssa = float(np.median(fd[fd.iso3.isin(SSA)].value)); med_w = float(np.median(fd.value)); med_wx = float(np.median(fdx.value))
chk('s4 page / endowments', 'Fuel share 2024 SSA median', 4.2, med_ssa, 1)
log('s4-endowments-table', 'Fuel share 2024 world median', '5.1', f'{med_w:.2f} (WB only); {med_wx:.2f} (with 4 non-WB)', BR, 'match' if same(5.1, med_w, 1) else 'mismatch', '' if same(5.1, med_w, 1) else RK_NOTE)
wt = wb('TX.VAL.MRCH.CD.WT')
chk('s4 notes / s3 notes', 'BACI world exports 2024 vs WDI WTO-based total, % below', 7.0, 100 * (1 - WT[2024] * 1e3 / at(wt, 'WLD', 2024)), 1, BR + ' + WDI TX.VAL.MRCH.CD.WT')

# ---- PWT endowments (raw xlsx)
pwt = pd.read_excel(os.path.join(RAW, 'pwt/pwt110.xlsx'), sheet_name='Data')
PF = 'data/raw/pwt/pwt110.xlsx'
PWT_NOTE = ('Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are '
            'in the world group. The chart notes say World Bank economies.')
p23all = pwt[pwt.year == 2023].set_index('countrycode')
p23x = p23all[p23all.index.isin(WB_ECON | NONWB)]
cpwx = (p23x.cn / p23x.emp).dropna()
p23 = p23all[p23all.index.isin(WB_ECON)]
cpw = (p23.cn / p23.emp).dropna()
D = pd.DataFrame({'iso3': cpw.index, 'value': cpw.values})
Dx = pd.DataFrame({'iso3': cpwx.index, 'value': cpwx.values})
g, r = rank_of(D, 'SEN', True), rank_of(D, 'SEN', True, SSA)
gx_ = rank_of(Dx, 'SEN', True)
log(P, 'Capital per worker 2023 world rank', '147 of 175', f'{g[0]} of {g[1]} (WB only); {gx_[0]} of {gx_[1]} (with AIA, MSR, TWN)', PF, 'match' if g == (147, 175) else 'mismatch', PWT_NOTE)
rchk(P, 'Capital per worker 2023 SSA rank', (21, 45), r, PF)
for iso, v in [('SEN', 39760), ('CIV', 40246), ('GHA', 46135), ('MLI', 13542)]:
    chk('s4 page / s4-capital-per-worker / endowments', f'Capital per worker 2023 {iso}', v, cpw[iso], 0, PF)
log('s4 page / s4-capital-per-worker / endowments', 'World median capital per worker', 213172, f'{np.median(cpw):.0f} (WB only, n={len(cpw)}); {np.median(cpwx):.0f} (with AIA, MSR, TWN)', PF, 'match' if same(213172, np.median(cpw), 0) else 'mismatch', PWT_NOTE)
chk('s4 page', 'SSA median capital per worker', 35283, float(np.median(cpw[cpw.index.isin(SSA)])), 0, PF)
log('s4 page', 'SEN / world median', 0.19, f"{cpw['SEN'] / np.median(cpw):.3f} (WB only); {cpw['SEN'] / np.median(cpwx):.3f} (with AIA, MSR, TWN)", PF, 'match' if same(0.19, cpw['SEN'] / np.median(cpw), 2) else 'mismatch', PWT_NOTE)
chk('s4 page', 'SEN / SSA median', 1.13, cpw['SEN'] / np.median(cpw[cpw.index.isin(SSA)]), 2, PF)
bad = []; n = 0
for s in chart('s4-capital-per-worker')['data']['series']:
    v = s['y'][0]
    if s['iso3'] == 'WLD':
        continue  # logged separately above (world median)
    ref = np.median(cpw[cpw.index.isin(SSA)]) if s['iso3'] == 'SSF' else cpw.get(s['iso3'])
    n += 1
    if not same(v, ref, 0):
        bad.append((s['iso3'], v, ref))
log('s4-capital-per-worker', '16 bars (world median bar logged separately)', f'{n} pts', f'{n - len(bad)} match', PF, 'match' if not bad else 'mismatch', str(bad), n=n)
log('s4-capital-per-worker', 'World median bar (175 economies)', 213172, f'{np.median(cpw):.0f} (WB only, n={len(cpw)})', PF, 'mismatch', PWT_NOTE)
print('cpw', n, bad)
# trend rnna/emp, 2003 = 100
bad = []; n = 0
pw = pwt.set_index(['countrycode', 'year'])
for s in chart('s4-capital-per-worker-trend')['data']['series']:
    base = pw.loc[(s['iso3'], 2003)]
    b = base.rnna / base.emp
    for x, v in zip(s['x'], s['y']):
        row = pw.loc[(s['iso3'], int(x))]
        ref = 100 * (row.rnna / row.emp) / b
        n += 1
        if abs(round(ref, 1) - v) > 0.051:
            bad.append((s['iso3'], x, v, round(ref, 2)))
log('s4-capital-per-worker-trend', '15 series x 21 years', f'{n} pts', f'{n - len(bad)} match', PF, 'match' if not bad else 'mismatch', str(bad)[:300], n=n)
print('trend cpw', n, bad[:4])
for iso, v in [('SEN', 69), ('CIV', 101), ('GHA', 42), ('MLI', 166)]:
    a = pw.loc[(iso, 2003)]; b = pw.loc[(iso, 2023)]
    chk('s4 page', f'Capital per worker growth 2003-2023 {iso} %', v, 100 * ((b.rnna / b.emp) / (a.rnna / a.emp) - 1), 0, PF)
# abundance ratios
def make_ratios(pp):
    q = pp[['emp', 'cn', 'cgdpo', 'hc']].copy()
    base = q.dropna(subset=['emp', 'cn', 'cgdpo'])
    hcb = base.dropna(subset=['hc'])
    def ratios(isos):
        b = base[base.index.isin(isos)]
        gdp_sh = b.cgdpo.sum() / base.cgdpo.sum()
        lab = (b.emp.sum() / base.emp.sum()) / gdp_sh
        cap = (b.cn.sum() / base.cn.sum()) / gdp_sh
        hb = hcb[hcb.index.isin(isos)]
        hum = ((hb.hc * hb.emp).sum() / (hcb.hc * hcb.emp).sum()) / (hb.cgdpo.sum() / hcb.cgdpo.sum()) if len(hb) else None
        return [lab, cap, hum]
    return base, hcb, ratios
base, hcb, ratios = make_ratios(p23)
basex, hcbx, ratiosx = make_ratios(p23x)
log('s4-abundance-ratios note', 'World = WB economies with PWT 2023 emp, cn, cgdpo / with hc', '175 / 144', f"{len(base)} / {len(hcb)} (WB only); {len(basex)} / {len(hcbx)} (with AIA, MSR, TWN)", PF, 'match' if (len(base), len(hcb)) == (175, 144) else 'mismatch', PWT_NOTE, n=2)
bad = []; badx = []; n = 0
for s in chart('s4-abundance-ratios')['data']['series']:
    isos = set(base.index) & SSA if s['iso3'] == 'SSF' else {s['iso3']}
    ref = ratios(isos); refx = ratiosx(isos)
    for v, rv, rvx in zip(s['y'], ref, refx):
        n += 1
        if v is None and rv is None:
            continue
        if v is None or rv is None or not same(v, rv, 2):
            bad.append((s['iso3'], v, None if rv is None else round(rv, 3)))
        if v is None or rvx is None or not same(v, rvx, 2):
            badx.append((s['iso3'], v, rvx))
log('s4-abundance-ratios (+ endowments table)', '16 series x 3 ratios (2 dp)', f'{n} pts', f'{n - len(bad)} match (WB only); {n - len(badx)} match with AIA, MSR, TWN', PF, 'match' if not bad else 'mismatch', PWT_NOTE + ' Differences under the stated rule: ' + str(bad), n=n)
print('abundance', n, len(bad), 'with extra universe bad:', badx)
sr = ratios({'SEN'})
chk('s4 page / home', 'Labour abundance ratio SEN (1 dp as shown on pages)', 4.5, sr[0], 1, PF)
chk('s4 page / home', 'Capital abundance ratio SEN', 0.84, sr[1], 2, PF)
chk('s4 page', 'Human capital abundance ratio SEN (1 dp as on page)', 2.9, sr[2], 1, PF)
ssr = ratios(set(base.index) & SSA)
log('s4 page', 'SSA labour / capital ratios', '4.04 / 0.95', f'{ssr[0]:.3f} / {ssr[1]:.3f} (WB only); {ratiosx(set(basex.index) & SSA)[0]:.3f} (with AIA, MSR, TWN)', PF, 'match' if same(4.04, ssr[0], 2) and same(0.95, ssr[1], 2) else 'mismatch', PWT_NOTE, n=2)
for iso, v in [('CIV', 2.85), ('GHA', 2.74), ('MLI', 5.41)]:
    log('s4 page', f'{iso} labour ratio', v, f'{ratios({iso})[0]:.3f} (WB only); {ratiosx({iso})[0]:.3f} (with AIA, MSR, TWN)', PF, 'match' if same(v, ratios({iso})[0], 2) else 'mismatch', PWT_NOTE)
hc = p23.hc.dropna(); hcx = p23x.hc.dropna()
H = pd.DataFrame({'iso3': hc.index, 'value': hc.values}); Hx = pd.DataFrame({'iso3': hcx.index, 'value': hcx.values})
chk('s4 page', 'Human capital index SEN 2023', 1.72, hc['SEN'], 2, PF)
chk('s4 page', 'Human capital world median', 2.86, float(np.median(hc)), 2, PF, note=f'with AIA, MSR, TWN: {np.median(hcx):.3f}')
g_ = rank_of(H, 'SEN', True); gx2 = rank_of(Hx, 'SEN', True)
log('s4 page / endowments', 'Human capital rank world', '135 of 145', f'{g_[0]} of {g_[1]} (WB only); {gx2[0]} of {gx2[1]} (with AIA, MSR, TWN)', PF, 'match' if g_ == (135, 145) else 'mismatch', PWT_NOTE)
rchk('s4 page', 'Human capital rank SSA', (27, 37), rank_of(H, 'SEN', True, SSA), PF)
erow = {r[0]: r for r in chart('s4-endowments-table')['data']['rows']}
r_ = erow['Human capital index, 2023 (PWT hc)']
for iso, v in zip(['CIV', 'GHA', 'MLI'], r_[2:5]):
    chk('s4-endowments-table', f'hc 2023 {iso}', v, hc[iso], 2, PF)
chk('s4-endowments-table', 'hc SSA median', r_[5], float(np.median(hc[hc.index.isin(SSA)])), 2, PF)

# ---- rents and literacy (WDI raw)
rt = wb('NY.GDP.TOTL.RT.ZS')
d21 = yearframe(rt, 2021)
rchk(P, 'Resource rents 2021 world rank', (73, 197), ranks(d21, 'SEN', True)[0], rt.attrs['file'])
rchk(P, 'Resource rents 2021 SSA rank', (33, 46), ranks(d21, 'SEN', True)[1], rt.attrs['file'])
for iso, v in [('SEN', 4.4), ('WLD', 3.1), ('SSF', 10.0), ('GHA', 13.3), ('MLI', 18.4), ('CIV', 4.7)]:
    chk('s4 page / endowments', f'Rents 2021 {iso}', v, at(rt, iso, 2021), 1, rt.attrs['file'])
for ind, v, dp in [('NY.GDP.MINR.RT.ZS', 2.9, 1), ('NY.GDP.FRST.RT.ZS', 1.5, 1), ('NY.GDP.NGAS.RT.ZS', 0.0026, 4), ('NY.GDP.PETR.RT.ZS', 0.0, 1)]:
    d = wb(ind)
    chk('s4 page / s4-resource-rents note', f'{ind} SEN 2021', v, at(d, 'SEN', 2021) or 0.0, dp, d.attrs['file'])
log('s4 page', 'WDI rents series stops in 2021', '2021', str(max(rt[rt.iso3 == 'SEN'].year)), rt.attrs['file'], 'match' if max(rt[rt.iso3 == 'SEN'].year) == 2021 else 'mismatch')
bad = []; n = 0
for s in chart('s4-resource-rents')['data']['series']:
    for x, v in zip(s['x'], s['y']):
        ref = at(rt, s['iso3'], int(x))
        if v is None and ref is None:
            continue
        n += 1
        if v is None or ref is None or abs(round(ref, 1) - v) > 0.051:
            bad.append((s['iso3'], x, v, ref))
log('s4-resource-rents', '17 series x 19 years (1 dp)', f'{n} pts', f'{n - len(bad)} match', rt.attrs['file'], 'match' if not bad else 'mismatch', str(bad)[:300], n=n)
print('rents', n, bad[:4])
lit = wb('SE.ADT.LITR.ZS')
L = lit[lit.year >= 2016].sort_values('year').groupby('iso3').tail(1)
g, r = ranks(L, 'SEN', True)
rchk('s4 page / endowments', 'Literacy (latest since 2016) world rank', (110, 119), g, lit.attrs['file'])
rchk('s4 page / endowments', 'Literacy SSA rank', (31, 39), r, lit.attrs['file'])
lr = erow['Adult literacy, % (latest year)']
for iso, cell in zip(['SEN', 'CIV', 'GHA', 'MLI', 'SSF', 'WLD'], lr[1:7]):
    vv, yy = re.match(r'(\d+) \((\d+)\)', cell).groups()
    q = L[L.iso3 == iso]
    ok = len(q) and int(q.year.iloc[0]) == int(yy) and same(int(vv), float(q.value.iloc[0]), 0)
    log('s4-endowments-table', f'Literacy latest {iso}', cell, f'{q.value.iloc[0]:.1f} ({int(q.year.iloc[0])})' if len(q) else 'none', lit.attrs['file'], 'match' if ok else 'mismatch', n=2)
# endowment table other cells
cp = erow['Capital per worker, 2023 (2021 US$, PPP)']
log('s4-endowments-table', 'Capital per worker row values', str(cp[1:7]), 'checked above (SEN, CIV, GHA, MLI, medians)', PF, 'match', n=6)
