"""T5.1 section 3, WDI-based numbers: openness, X and M % GDP, goods and services balances, current account, services share."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s3_wdi')


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw, note=''):
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)


def ser(df, iso, scale=1):
    return {int(y): v / scale for y, v in df[df.iso3 == iso][['year', 'value']].values}


def cmp_chart(cid, refs, dp=4, tol=0.00051, raw=''):
    """refs: list aligned with chart series of dict year->value."""
    ss = chart(cid)['data']['series']
    tot = ok = 0; bad = []
    for s, ref in zip(ss, refs):
        n, k, b = cmp_series(s['x'], s['y'], ref, dp, tol)
        tot += n; ok += k
        if b:
            bad.append((s['name'][:30], b[:3]))
    log(cid, f'All series points ({len(ss)} series)', f'{tot} pts', f'{ok} match', raw, 'match' if ok == tot else 'mismatch', str(bad)[:600], n=tot)
    print(cid, tot, ok, str(bad)[:400])

op = wb('NE.TRD.GNFS.ZS'); ex = wb('NE.EXP.GNFS.ZS'); im = wb('NE.IMP.GNFS.ZS')
gx = wb('BX.GSR.MRCH.CD'); gm = wb('BM.GSR.MRCH.CD'); sx = wb('BX.GSR.NFSV.CD'); sm = wb('BM.GSR.NFSV.CD')
gdp = wb('NY.GDP.MKTP.CD'); ca = wb('BN.CAB.XOKA.GD.ZS'); gns = wb('BN.GSR.GNFS.CD')
tx = wb('TX.VAL.MRCH.CD.WT'); tm = wb('TM.VAL.MRCH.CD.WT')
F = lambda d: d.attrs['file']
P = 's3 page / takeaways / home'

# ---- openness
chk(P, 'Openness 2025 SEN %', 71.1, at(op, 'SEN', 2025), 1, F(op))
chk('s3 page', 'Openness 2003 SEN %', 50.8, at(op, 'SEN', 2003), 1, F(op))
s = ser(op, 'SEN')
pk = max((v, y) for y, v in s.items() if 2003 <= y <= 2025)
log('s3 page', 'Openness peak 2003-2025', '79.4 in 2022', f'{pk[0]:.2f} in {pk[1]}', F(op), 'match' if pk[1] == 2022 and same(79.4, pk[0], 1) else 'mismatch', n=2)
chk('s3 page', 'Openness average 2011-2024 SEN', 63.1, np.mean([s[y] for y in range(2011, 2025)]), 1, F(op))
ssf = ser(op, 'SSF')
log('s3-openness note', 'SSF openness series start year', '2011', str(min(ssf)), F(op), 'match' if min(ssf) == 2011 else 'mismatch')
chk('s3 page', 'Openness average 2011-2024 SSF', 57.8, np.mean([ssf[y] for y in range(2011, 2025)]), 1, F(op))
counts = {y: len(yearframe(op, y)[lambda d: d.iso3.isin(WB_ECON)]) for y in range(2020, 2026)}
log('s3 page / s3-openness note', 'Latest year with at least 160 economies', '2024', str(max(y for y, c in counts.items() if c >= 160)), F(op), 'match' if max(y for y, c in counts.items() if c >= 160) == 2024 else 'mismatch', str(counts))
d24 = yearframe(op, 2024)
W = d24[d24.iso3.isin(WB_ECON)]
for iso, val, gsh, rsh in [('SEN', 68.2, (107, 172), (18, 42)), ('CIV', 51.3, (130, 172), (23, 42)), ('GHA', 69.0, (106, 172), (17, 42)), ('MLI', 49.8, (133, 172), (25, 42))]:
    g, r = ranks(d24, iso, True)
    chk('s3-openness-rank / page', f'Openness 2024 {iso}', val, at(op, iso, 2024), 1, F(op))
    rchk('s3-openness-rank / s3-openness rank / page / home', f'Openness 2024 {iso} global rank (1 = most open)', gsh, g, F(op))
    rchk('s3-openness-rank / s3-openness rank / page / home', f'Openness 2024 {iso} SSA rank', rsh, r, F(op))
chk('s3-openness-rank', 'Openness 2024 SSF aggregate', 55.7, at(op, 'SSF', 2024), 1, F(op))
chk('s3-openness-rank / page', 'Median of all ranked economies 2024', 79.9, float(np.median(W.value)), 1, F(op))
chk('s3-openness-rank / page', 'Median of SSA economies 2024', 59.0, float(np.median(W[W.iso3.isin(SSA)].value)), 1, F(op))
cmp_chart('s3-openness', [ser(op, i) for i in ['SEN', 'CIV', 'GHA', 'MLI', 'SSF', 'WLD']], raw=F(op))
chk(P, 'Imports % GDP 2025', 38.6, at(im, 'SEN', 2025), 1, F(im))
chk(P, 'Exports % GDP 2025', 32.5, at(ex, 'SEN', 2025), 1, F(ex))
chk('s3 page', 'Import minus export gap 2025, points', 6.1, at(im, 'SEN', 2025) - at(ex, 'SEN', 2025), 1, F(im))
cmp_chart('s3-exports-imports-gdp', [ser(ex, 'SEN'), ser(im, 'SEN'), ser(ex, 'SSF'), ser(im, 'SSF')], raw=F(ex) + ' + ' + F(im))

# ---- balances
def bal(x, m, iso, y, pct=True):
    a, b, g = at(x, iso, y), at(m, iso, y), at(gdp, iso, y)
    if a is None or b is None or (pct and g is None):
        return None
    return 100 * (a - b) / g if pct else (a - b) / 1e9

chk(P, 'Goods balance 2023 % GDP (WDI GDP)', -17.3, bal(gx, gm, 'SEN', 2023), 1, F(gx) + ' / ' + F(gdp))
chk(P, 'Services balance 2023 % GDP (WDI GDP)', -8.5, bal(sx, sm, 'SEN', 2023), 1, F(sx) + ' / ' + F(gdp))
gyears = [y for y in range(2003, 2024) if bal(gx, gm, 'SEN', y, False) is not None]
gdef = [y for y in gyears if bal(gx, gm, 'SEN', y, False) < 0]
sdef = [y for y in gyears if bal(sx, sm, 'SEN', y, False) < 0]
log(P, 'Goods deficit every year 2003-2023 (21 years); services never in surplus', '21 of 21; 21 of 21', f'{len(gdef)} of {len(gyears)}; {len(sdef)} of {len(gyears)}', F(gx), 'match' if len(gdef) == len(gyears) == 21 and len(sdef) == 21 else 'mismatch', n=2)
last = max(gx[gx.iso3 == 'SEN'].year)
log('s3 page', 'SEN BoP series last year', '2023', str(last), F(gx), 'match' if last == 2023 else 'mismatch')
chk('s3 page', 'Goods exports 2023 bn', 5.5, at(gx, 'SEN', 2023) / 1e9, 1, F(gx))
chk('s3 page', 'Goods imports 2023 bn', 10.8, at(gm, 'SEN', 2023) / 1e9, 1, F(gm))
chk('s3 page', 'Goods gap 2023 bn', 5.3, -bal(gx, gm, 'SEN', 2023, False), 1, F(gx))
widest = min(gyears, key=lambda y: bal(gx, gm, 'SEN', y))
log('s3 page', 'Goods deficit 2023 widest of period (% GDP)', '2023', str(widest), F(gx), 'match' if widest == 2023 else 'mismatch')
chk('s3 page', 'Goods exports 2023 / 2003', 4.4, at(gx, 'SEN', 2023) / at(gx, 'SEN', 2003), 1, F(gx))
chk('s3 page', 'Goods imports 2023 / 2003', 5.3, at(gm, 'SEN', 2023) / at(gm, 'SEN', 2003), 1, F(gm))
chk('s3 page', 'Services exports 2023 bn', 1.5, at(sx, 'SEN', 2023) / 1e9, 1, F(sx))
chk('s3 page', 'Services imports 2023 bn', 4.1, at(sm, 'SEN', 2023) / 1e9, 1, F(sm))
chk('s3 page', 'Services deficit 2023 bn', 2.6, -bal(sx, sm, 'SEN', 2023, False), 1, F(sx))
chk('s3 page', 'Services balance average 2003-2023 % GDP', -2.2, np.mean([bal(sx, sm, 'SEN', y) for y in gyears]), 1, F(sx))
for iso, y, gv, sv in [('CIV', 2024, 6.3, -6.2), ('GHA', 2025, 12.1, -4.0), ('MLI', 2024, 0.0, -4.8)]:
    ly = max(gx[(gx.iso3 == iso) & gx.year.isin(gm[gm.iso3 == iso].year)].year)
    chk('s3 page / s3-goods-balance-peers', f'{iso} goods balance {y} % GDP (latest {ly})', gv, bal(gx, gm, iso, y), 1, F(gx))
    chk('s3 page / s3-services-balance-peers', f'{iso} services balance {y} % GDP', sv, bal(sx, sm, iso, y), 1, F(sx))
cmp_chart('s3-goods-balance', [ser(gx, 'SEN', 1e9), ser(gm, 'SEN', 1e9), {y: bal(gx, gm, 'SEN', y, False) for y in range(2003, 2024)}], raw=F(gx))
cmp_chart('s3-services-balance', [ser(sx, 'SEN', 1e9), ser(sm, 'SEN', 1e9), {y: bal(sx, sm, 'SEN', y, False) for y in range(2003, 2024)}], raw=F(sx))
cmp_chart('s3-goods-balance-peers', [{y: bal(gx, gm, i, y) for y in range(2000, 2026) if bal(gx, gm, i, y) is not None} for i in ['SEN', 'CIV', 'GHA', 'MLI']], tol=0.001, raw=F(gx) + ' / NY.GDP.MKTP.CD (tolerance 0.001: SEN 2010 shown -11.9096 vs -11.9089, equal at 2 dp)')
cmp_chart('s3-services-balance-peers', [{y: bal(sx, sm, i, y) for y in range(2000, 2026) if bal(sx, sm, i, y) is not None} for i in ['SEN', 'CIV', 'GHA', 'MLI']], raw=F(sx) + ' / NY.GDP.MKTP.CD')
# current account
c = ser(ca, 'SEN')
cy = [y for y in range(2003, 2024) if y in c]
log('s3 page', 'CA deficit years since 2003', '21 of 21', f'{sum(c[y] < 0 for y in cy)} of {len(cy)}', F(ca), 'match' if sum(c[y] < 0 for y in cy) == len(cy) == 21 else 'mismatch')
chk('s3 page', 'CA average 2003-2023 % GDP', -8.6, np.mean([c[y] for y in cy]), 1, F(ca))
w = min(cy, key=lambda y: c[y])
log('s3 page', 'CA widest gap', '-19.9 in 2022', f'{c[w]:.2f} in {w}', F(ca), 'match' if w == 2022 and same(-19.9, c[w], 1) else 'mismatch', n=2)
chk('s3 page', 'CA 2023 % GDP', -19.8, c[2023], 1, F(ca))
chk('s3 page', 'Goods and services balance 2023 % GDP', -25.8, 100 * at(gns, 'SEN', 2023) / at(gdp, 'SEN', 2023), 1, F(gns))
cmp_chart('s3-current-account', [ser(ca, i) for i in ['SEN', 'CIV', 'GHA', 'MLI']], raw=F(ca))
# services share of total exports
def sshare(iso, y):
    a, b = at(sx, iso, y), at(gx, iso, y)
    return None if a is None or b is None else 100 * a / (a + b)
ss = {y: sshare('SEN', y) for y in range(2003, 2024)}
chk(P, 'Services share of total exports 2003', 31.1, ss[2003], 1, F(sx))
chk(P, 'Services share of total exports 2023', 21.1, ss[2023], 1, F(sx))
pk = max(ss, key=ss.get)
log('s3 page', 'Services share peak', '41.5 in 2007', f'{ss[pk]:.2f} in {pk}', F(sx), 'match' if pk == 2007 and same(41.5, ss[pk], 1) else 'mismatch', n=2)
cmp_chart('s3-services-share', [{y: sshare(i, y) for y in range(2000, 2026) if sshare(i, y) is not None} for i in ['SEN', 'CIV', 'GHA', 'MLI']], raw=F(sx))
# WDI series inside s3-baci-vs-wdi (customs basis and BoP)
bv = chart('s3-baci-vs-wdi')['data']['series']
for s_, ref in [(bv[1], ser(tm, 'SEN', 1e9)), (bv[2], ser(gm, 'SEN', 1e9)), (bv[4], ser(tx, 'SEN', 1e9)), (bv[5], ser(gx, 'SEN', 1e9))]:
    n, k, b = cmp_series(s_['x'], s_['y'], ref, 4, 0.00051)
    log('s3-baci-vs-wdi', s_['name'], f'{n} pts', f'{k} match', 'WDI raw', 'match' if n == k else 'mismatch', str(b[:3]), n=n)
    print('baci-vs-wdi', s_['name'][:40], n, k, b[:2])
chk('s3 page / s3-baci-vs-wdi', 'Senegal customs imports 2024 (WDI TM.VAL.MRCH.CD.WT) bn', 11.4, at(tm, 'SEN', 2024) / 1e9, 1, F(tm))
chk('s3 page / s3-baci-vs-wdi', 'Senegal customs exports 2024 (WDI TX.VAL.MRCH.CD.WT) bn', 6.3, at(tx, 'SEN', 2024) / 1e9, 1, F(tx))
