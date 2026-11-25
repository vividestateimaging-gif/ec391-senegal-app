"""T5.1 section 2 macro: GDP, PPP, growth, ranks, poverty, Gini. Re-derived from data/raw only."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s2_macro')

gdp = wb('NY.GDP.MKTP.CD'); ppp = wb('NY.GDP.MKTP.PP.CD'); pc = wb('NY.GDP.PCAP.CD'); pcp = wb('NY.GDP.PCAP.PP.CD')
kd = wb('NY.GDP.MKTP.KD'); pckd = wb('NY.GDP.PCAP.KD'); gr = wb('NY.GDP.MKTP.KD.ZG'); pop = wb('SP.POP.TOTL'); fx = wb('PA.NUS.FCRF')
F = lambda d: d.attrs['file']


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw, note=''):
    """shown, got: (rank, N) tuples."""
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)


P = 's2 page / takeaways / home'
# ---- levels 2025
chk(P, 'GDP 2025, bn US$', 37.0, at(gdp, 'SEN', 2025) / 1e9, 1, F(gdp))
chk(P, 'GDP PPP 2025, bn intl $', 103.4, at(ppp, 'SEN', 2025) / 1e9, 1, F(ppp))
chk(P, 'GDP per person 2025, US$', 1955, at(pc, 'SEN', 2025), 0, F(pc))
chk(P, 'GDP per person PPP 2025, intl $', 5463, at(pcp, 'SEN', 2025), 0, F(pcp))
chk('s2-gdp-levels takeaway', 'GDP 2025 / 2005 (current US$)', 3.4, at(gdp, 'SEN', 2025) / at(gdp, 'SEN', 2005), 1, F(gdp))
chk('s2-gdp-levels takeaway', 'PPP GDP / US$ GDP 2025', 2.8, at(ppp, 'SEN', 2025) / at(gdp, 'SEN', 2025), 1, F(ppp))
for iso, sh, dp, lab in [('CIV', 37, 0, '% of CIV'), ('GHA', 32, 0, '% of GHA')]:
    chk('s2 page / s2-gdp-peers takeaway', f'SEN GDP 2025 as {lab}', sh, 100 * at(gdp, 'SEN', 2025) / at(gdp, iso, 2025), dp, F(gdp))
chk('s2 page / s2-gdp-peers takeaway', 'SEN GDP 2025 / MLI', 1.2, at(gdp, 'SEN', 2025) / at(gdp, 'MLI', 2025), 1, F(gdp))

# years where US$ GDP fell while real GDP grew, and XOF/USD rose (CFA weaker)
yrs = []
for y in range(2006, 2026):
    if at(gdp, 'SEN', y) < at(gdp, 'SEN', y - 1) and at(kd, 'SEN', y) > at(kd, 'SEN', y - 1):
        yrs.append(y)
fxup = [y for y in yrs if at(fx, 'SEN', y) is not None and at(fx, 'SEN', y) > at(fx, 'SEN', y - 1)]
log('s2 page / s2-gdp-levels note', 'Years US$ GDP fell while real GDP grew (2006-2025), each with a weaker CFA franc', '2009, 2010, 2012, 2015', f'{yrs}; CFA weaker in {fxup}', F(gdp) + ' + NY.GDP.MKTP.KD + PA.NUS.FCRF', 'match' if yrs == [2009, 2010, 2012, 2015] and fxup == yrs else 'mismatch', n=4)
print('fell years', yrs, fxup)

# ---- 2024 level ranks and table values
for df, lab, scale, sen_sh, ssf_sh, dp, g_sh, r_sh in [
        (gdp, 'GDP, bn current US$', 1e9, 32.2, 1989.9, 1, (109, 200), (14, 46)),
        (ppp, 'GDP PPP, bn intl $', 1e9, 94.3, 7127.9, 1, (102, 195), (14, 46)),
        (pc, 'GDP per capita US$', 1, 1739, 1543, 0, (168, 200), (20, 46)),
        (pcp, 'GDP per capita PPP', 1, 5097, 5526, 0, (160, 195), (20, 46))]:
    d24 = yearframe(df, 2024)
    g, r = ranks(d24, 'SEN', True)
    chk('s2-macro-ranks', f'{lab} 2024 SEN', sen_sh, at(df, 'SEN', 2024) / scale, dp, F(df))
    chk('s2-macro-ranks', f'{lab} 2024 SSF aggregate', ssf_sh, at(df, 'SSF', 2024) / scale, dp, F(df))
    rchk('s2-macro-ranks (+ chart rank fields, page, home)', f'{lab} 2024 global rank (1 = largest/richest)', g_sh, g, F(df))
    rchk('s2-macro-ranks (+ chart rank fields, page, home)', f'{lab} 2024 SSA rank', r_sh, r, F(df))
# coverage claims
n25 = len(yearframe(gdp, 2025)[lambda d: d.iso3.isin(WB_ECON)])
n24 = len(yearframe(gdp, 2024)[lambda d: d.iso3.isin(WB_ECON)])
log('s2-gdp-peers note', 'GDP coverage 2024 vs 2025 (economies)', '200 vs 186', f'{n24} vs {n25}', F(gdp), 'match' if (n24, n25) == (200, 186) else 'mismatch', n=2)
p24 = yearframe(pcp, 2024)[lambda d: d.iso3.isin(WB_ECON)]
p25 = yearframe(pcp, 2025)[lambda d: d.iso3.isin(WB_ECON)]
missing = sorted(set(p24.iso3) - set(p25.iso3))
sen24 = at(pcp, 'SEN', 2024)
richer = [i for i in missing if float(p24[p24.iso3 == i].value.iloc[0]) > sen24]
log('s2-gdp-per-capita-ppp note / takeaways', 'PPP pc coverage 2024 vs 2025; economies without 2025; of them richer than SEN', '195 vs 185; 10; 9', f'{len(p24)} vs {len(p25)}; {len(missing)}; {len(richer)}', F(pcp), 'match' if (len(p24), len(p25), len(missing), len(richer)) == (195, 185, 10, 9) else 'mismatch', str(missing), n=4)

# ---- PPP pc relative, peers
chk('s2 page / s2-gdp-per-capita-ppp takeaway', 'SEN PPP pc 2025 as % of SSF', 94, 100 * at(pcp, 'SEN', 2025) / at(pcp, 'SSF', 2025), 0, F(pcp))
order_ok = at(pcp, 'SEN', 2025) > at(pcp, 'MLI', 2025) and at(pcp, 'SEN', 2025) < at(pcp, 'CIV', 2025) and at(pcp, 'SEN', 2025) < at(pcp, 'GHA', 2025)
log('s2 page / s2-gdp-per-capita-ppp takeaway', 'PPP pc 2025 above MLI, below CIV and GHA', 'yes', str(order_ok), F(pcp), 'match' if order_ok else 'mismatch')
chk('s2 page / s2-gdp-per-capita-usd takeaway', 'SSF GDP per person 2025 US$', 1673, at(pc, 'SSF', 2025), 0, F(pc))
above = [y for y in range(2005, 2026) if at(pc, 'SEN', y) > at(pc, 'SSF', y)]
log('s2 page / s2-gdp-per-capita-usd takeaway', 'Years SEN US$ pc above SSF (claim: every year since 2023)', '2023-2025', str(above), F(pc), 'match' if above and above[0] == 2023 and above == list(range(2023, 2026)) else 'mismatch')

# ---- growth (compound growth of constant 2015 US$ GDP)
def cagr(df, iso, a, b):
    x, y = at(df, iso, a), at(df, iso, b)
    return None if x is None or y is None else 100 * ((y / x) ** (1 / (b - a)) - 1)

chk(P, 'Real GDP growth 2005-2025 % a year SEN', 4.4, cagr(kd, 'SEN', 2005, 2025), 1, F(kd))
chk(P, 'Real GDP growth 2005-2025 % a year SSF', 3.5, cagr(kd, 'SSF', 2005, 2025), 1, F(kd))
chk('s2 page / s2-real-growth takeaway', 'Real GDP growth 2005-2015 SEN', 3.5, cagr(kd, 'SEN', 2005, 2015), 1, F(kd))
chk('s2 page / s2-real-growth takeaway', 'Real GDP growth 2015-2025 SEN', 5.4, cagr(kd, 'SEN', 2015, 2025), 1, F(kd))
chk(P, 'Real GDP per person growth 2005-2025 SEN', 1.7, cagr(pckd, 'SEN', 2005, 2025), 1, F(pckd))
chk('s2-macro-ranks', 'Real GDP per person growth 2005-2025 SSF', 0.8, cagr(pckd, 'SSF', 2005, 2025), 1, F(pckd))
chk('s2 page / s2-real-growth takeaway', 'Population growth 2005-2025 SEN (about)', 2.6, cagr(pop, 'SEN', 2005, 2025), 1, F(pop))
for df, lab, gsh, rsh in [(kd, 'Average real GDP growth 2005-2025', (45, 183), (17, 46)), (pckd, 'Average real GDP per person growth 2005-2025', (89, 183), (21, 46))]:
    rows = []
    for iso in WB_ECON:
        c = cagr(df, iso, 2005, 2025)
        if c is not None:
            rows.append((iso, c))
    d = pd.DataFrame(rows, columns=['iso3', 'value'])
    g, r = ranks(d, 'SEN', True)
    rchk('s2-macro-ranks / s2-real-growth / page / home', lab + ' global rank (1 = fastest)', gsh, g, F(df))
    rchk('s2-macro-ranks / s2-real-growth / page / home', lab + ' SSA rank', rsh, r, F(df))
d25 = yearframe(gr, 2025)
g, r = ranks(d25, 'SEN', True)
chk('s2 page / s2-macro-ranks', 'Real GDP growth 2025 SEN', 6.7, at(gr, 'SEN', 2025), 1, F(gr))
chk('s2-macro-ranks', 'Real GDP growth 2025 SSF', 4.1, at(gr, 'SSF', 2025), 1, F(gr))
rchk('s2 page / s2-macro-ranks', 'Real GDP growth 2025 global rank', (20, 186), g, F(gr))
rchk('s2 page / s2-macro-ranks', 'Real GDP growth 2025 SSA rank', (7, 46), r, F(gr))

# ---- chart series
def series_check(cid, df, scale, dp, tol=None):
    tot = ok = 0; bads = []
    for s in chart(cid)['data']['series']:
        ref = {int(y): v / scale for y, v in df[df.iso3 == s['iso3']][['year', 'value']].values}
        n, k, bad = cmp_series(s['x'], s['y'], ref, dp, tol)
        tot += n; ok += k
        if bad:
            bads.append((s['iso3'], s['name'][:20], bad[:3]))
    log(cid, f'All series points ({len(chart(cid)["data"]["series"])} series)', f'{tot} pts', f'{ok} match', F(df), 'match' if ok == tot else 'mismatch', str(bads)[:500], n=tot)
    print(cid, tot, ok, bads[:3])

lv = chart('s2-gdp-levels')['data']['series']
for s, df in zip(lv, [gdp, ppp]):
    ref = {int(y): v / 1e9 for y, v in df[df.iso3 == 'SEN'][['year', 'value']].values}
    n, k, bad = cmp_series(s['x'], s['y'], ref, 4, tol=0.00051)
    log('s2-gdp-levels', s['name'], f'{n} pts', f'{k} match', F(df), 'match' if n == k else 'mismatch', str(bad[:3]), n=n)
series_check('s2-gdp-peers', gdp, 1e9, 4, tol=0.00051)
series_check('s2-gdp-per-capita-usd', pc, 1, 4, tol=0.00051)
series_check('s2-gdp-per-capita-ppp', pcp, 1, 4, tol=0.00051)
series_check('s2-real-growth', gr, 1, 4, tol=0.00051)

# ---- poverty: current WDI ($3.00, 2021 PPP) and April 2025 archive ($2.15, 2017 PPP)
pov = wb('SI.POV.DDAY'); gini = wb('SI.POV.GINI')
print('current SI.POV.DDAY name:', pov.attrs['indicator_name'])
arch = json.load(open(os.path.join(RAW, 'wdi_archive/SI.POV.DDAY_v202504_all.json')))
rows = []
for rec in arch['source']['data']:
    var = {v['concept']: v for v in rec['variable']}
    if rec['value'] is None:
        continue
    rows.append((var['Country']['id'], int(var['Time']['value']), float(rec['value'])))
pov215 = pd.DataFrame(rows, columns=['iso3', 'year', 'value'])
pov215.attrs['file'] = 'data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json'
names = {v['value'] for rec in arch['source']['data'][:50] for v in rec['variable'] if v['concept'] == 'Series'}
print('archive series label:', names, 'version', {v['value'] for rec in arch['source']['data'][:5] for v in rec['variable'] if v['concept'] == 'Version'})


def latest_since(df, y0=2015):
    d = df[df.year >= y0].sort_values('year').groupby('iso3').tail(1)
    return d[['iso3', 'value', 'year']]

for df, lab, cid, pts, ssf, gsh, rsh in [
        (pov, '$3.00 (2021 PPP)', 's2-poverty-300', {2011: 53.3, 2018: 19.1, 2021: 17.9}, (2021, 46.2), (114, 151), (11, 44)),
        (pov215, '$2.15 (2017 PPP)', 's2-poverty-215', {2011: 41.0, 2018: 9.2, 2021: 9.9}, (2019, 36.7), (102, 140), (7, 40))]:
    for y, v in pts.items():
        chk(f'{cid} / s2 page / takeaways / home', f'Poverty {lab} SEN {y}', v, at(df, 'SEN', y), 1, F(df) if hasattr(df, 'attrs') else '')
    ssf_years = sorted(df[df.iso3 == 'SSF'].year)
    chk(f'{cid} / s2 page / home', f'Poverty {lab} SSF {ssf[0]}', ssf[1], at(df, 'SSF', ssf[0]), 1, df.attrs['file'], note=f'SSF latest year {ssf_years[-1]}')
    if ssf[0] != ssf_years[-1]:
        print('NOTE SSF latest year', lab, ssf_years[-1])
    L = latest_since(df)
    g, r = ranks(L, 'SEN', higher_is_better=False)
    rchk(f'{cid} / s2 page / home', f'Poverty {lab} global rank (latest survey 2015+, 1 = least poor)', gsh, g, df.attrs['file'])
    rchk(f'{cid} / s2 page / home', f'Poverty {lab} SSA rank', rsh, r, df.attrs['file'])
    series_check(cid, df, 1, 1, tol=0.051)

chk('s2-gini / s2 page / home', 'Gini SEN 2021', 36.2, at(gini, 'SEN', 2021), 1, gini.attrs['file'])
chk('s2-gini / s2 page', 'Gini SEN 2018', 38.3, at(gini, 'SEN', 2018), 1, gini.attrs['file'])
L = latest_since(gini)
Ls = L[L.iso3.isin(SSA)]
chk('s2-gini / s2 page / home', 'Gini SSA median (latest survey 2015+)', 38.4, float(np.median(Ls.value)), 1, gini.attrs['file'], note=f'n={len(Ls)}')
log('s2-gini note', 'SSA economies with a Gini survey 2015+', '44', str(len(Ls)), gini.attrs['file'], 'match' if len(Ls) == 44 else 'mismatch')
g, r = ranks(L, 'SEN', higher_is_better=False)
rchk('s2-gini / s2 page / home', 'Gini global rank (1 = most equal)', (90, 151), g, gini.attrs['file'])
rchk('s2-gini / s2 page / home', 'Gini SSA rank', (14, 44), r, gini.attrs['file'])
series_check('s2-gini', gini, 1, 1, tol=0.051)
