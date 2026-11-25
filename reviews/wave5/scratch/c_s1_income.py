import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s1_income')

pc = wdi('NY.GDP.PCAP.KD'); pop = wdi('SP.POP.TOTL'); gz = wdi('NY.GDP.MKTP.KD.ZG')
fpc = 'data/raw/wdi/NY.GDP.PCAP.KD/' + os.path.basename(wdi_file('NY.GDP.PCAP.KD'))
fpop = 'data/raw/wdi/SP.POP.TOTL/' + os.path.basename(wdi_file('SP.POP.TOTL'))
S = pc[pc.iso3 == 'SEN'].set_index('year').value
P = pop[pop.iso3 == 'SEN'].set_index('year').value
G = S * P

# --- s1-income-timeline full series
s = series('s1-income-timeline', 'SEN')
n, ok, bad = cmp_series(s['x'], s['y'], S.to_dict(), 0, tol=0.6)
log('s1-income-timeline', 'SEN real GDP per person series 1960-2025 (66 points)', f'{n} pts', f'{ok} match', fpc, 'match' if ok == n else 'mismatch', str(bad[:3]) if bad else '', n=n)
print('timeline', n, ok, bad[:3], s['y'][:3])

v60, v94, v25 = S[1960], S[1994], S[2025]
low = S.loc[1960:2025].idxmin()
# "first got back above" = first year above 1960 after the first year below it (1961 was 1152.5, then below from 1962)
first_below = min(y for y in range(1961, 2026) if S[y] <= v60)
first_above = min(y for y in range(first_below, 2026) if S[y] > v60)
stayed = min(y for y in range(1961, 2026) if all(S[z] > v60 for z in range(y, 2026)))
below_after = [y for y in range(first_above, 2026) if S[y] <= v60]
print('1960', v60, '1994', v94, '2025', v25, 'low', low, 'first above', first_above, 'stayed since', stayed, 'below after first', below_after)
for where in ['s1 page 1.2', 's1-income-timeline (note, takeaway)', 'home (economy table)']:
    log(where, 'Real GDP per person 2025 vs 1960, %', '37', f'{(v25/v60-1)*100:.2f}', fpc, 'match' if same(37, (v25 / v60 - 1) * 100, 0) else 'mismatch')
    log(where, 'Low year', '1994', str(low), fpc, 'match' if low == 1994 else 'mismatch')
    log(where, 'Stayed above 1960 level since', '2014', str(stayed), fpc, 'match' if stayed == 2014 else 'mismatch')
log('s1 page 1.2 / s1-income-timeline', 'First back above 1960 level', '2010', str(first_above), fpc, 'match' if first_above == 2010 else 'mismatch')
log('s1-income-timeline (note)', 'Fell back below in', '2011 and 2013', str(below_after), fpc, 'match' if below_after == [2011, 2013] else 'mismatch')
for lab, sh, val in [('1960 level', 1151, v60), ('1994 level', 935, v94), ('2025 level', 1582, v25)]:
    log('s1 page 1.2 / s1-income-timeline note', f'Real GDP per person {lab} (2015 US$)', str(sh), f'{val:.1f}', fpc, 'match' if same(sh, val, 0) else 'mismatch')
log('s1 page 1.2 / s1-income-timeline note / s1-timeline-events', '1994 vs 1960, %', '-19 (table -18.8)', f'{(v94/v60-1)*100:.2f}', fpc, 'match' if same(-18.8, (v94 / v60 - 1) * 100, 1) else 'mismatch')

# --- growth decomposition
mult_g = G[2025] / G[1960]; mult_p = P[2025] / P[1960]; mult_pc = S[2025] / S[1960]
cg = (mult_g ** (1 / 65) - 1) * 100; cp = (mult_p ** (1 / 65) - 1) * 100; cpc = (mult_pc ** (1 / 65) - 1) * 100
zg = gz[gz.iso3 == 'SEN'].set_index('year').value
comp = 1.0
for y in range(1961, 2026):
    comp *= 1 + zg[y] / 100
print('mult GDP', mult_g, 'pop', mult_p, 'pc', mult_pc, 'cagr', cg, cp, cpc, 'compounded ZG', comp)
log('s1 page 1.2 / s1-growth-decomposition', 'Real GDP multiple 1960-2025', '7.8', f'{mult_g:.3f}', fpc + ' x SP.POP.TOTL', 'match' if same(7.8, mult_g, 1) else 'mismatch')
log('s1-growth-decomposition (note)', 'Compounded NY.GDP.MKTP.KD.ZG multiple', '7.79', f'{comp:.3f}', 'data/raw/wdi/NY.GDP.MKTP.KD.ZG bulk CSV', 'match' if same(7.79, comp, 2) else 'mismatch')
log('s1-growth-decomposition (note)', 'Real GDP CAGR 1960-2025 %', '3.2', f'{cg:.3f}', fpc, 'match' if same(3.2, cg, 1) else 'mismatch')
log('s1-growth-decomposition (note)', 'Population CAGR 1960-2025 %', '2.7', f'{cp:.3f}', fpop, 'match' if same(2.7, cp, 1) else 'mismatch')
log('s1 page 1.2 / s1-growth-decomposition', 'Real GDP per person CAGR 1960-2025 %', '0.5', f'{cpc:.3f}', fpc, 'match' if same(0.5, cpc, 1) else 'mismatch')
for nm, ref in [('Real GDP', G / G[1960] * 100), ('Population', P / P[1960] * 100), ('Real GDP per person', S / S[1960] * 100)]:
    s = series('s1-growth-decomposition', name=nm)
    n, ok, bad = cmp_series(s['x'], s['y'], ref.to_dict(), 1, tol=0.06)
    log('s1-growth-decomposition', f'{nm} index series (1960=100)', f'{n} pts', f'{ok} match', fpc, 'match' if ok == n else 'mismatch', str(bad[:3]) if bad else '', n=n)
    print(nm, n, ok, bad[:2])

# --- phases table
phases = [('1', 1960, 1979), ('2', 1979, 1993), ('3', 1993, 2013), ('4', 2013, 2023), ('5', 2023, 2025)]
rows = chart('s1-phases-table')['data']['rows']
for (ph, a, b), row in zip(phases, rows):
    yrs = b - a
    gg = ((G[b] / G[a]) ** (1 / yrs) - 1) * 100
    gp = ((P[b] / P[a]) ** (1 / yrs) - 1) * 100
    gpc = ((S[b] / S[a]) ** (1 / yrs) - 1) * 100
    endv = S[b]; chg = (S[b] / S[a] - 1) * 100
    vals = [(row[3], gg, 1), (row[4], gp, 1), (row[5], gpc, 1), (row[6], endv, 0), (row[7], chg, 1)]
    allok = all(same(sh, v, dp) for sh, v, dp in vals)
    log('s1-phases-table (+ s1 page 1.2 phase list)', f'Phase {ph} ({a}-{b}): GDP g, pop g, pc g, end level, change', str([row[3], row[4], row[5], row[6], row[7]]), str([round(gg, 2), round(gp, 2), round(gpc, 2), round(endv, 1), round(chg, 2)]), fpc, 'match' if allok else 'mismatch', n=5)
    print(ph, [row[3], row[4], row[5], row[6], row[7]], [round(gg, 2), round(gp, 2), round(gpc, 2), round(endv, 1), round(chg, 2)])

# --- events table values
ev = chart('s1-timeline-events')['data']['rows']
yrs = {'1960': 1960, '18 Dec 1980': 1980, '12 Jan 1994': 1994, '1 Jan 1995': 1995, '1 Jan 1999': 1999, 'Mar 2004': 2004, '2014': 2014, '2020': 2020, '11 Jun 2024': 2024, '12 Feb 2025': 2025, '2025': 2025}
okc = 0; badl = []
for r in ev:
    y = yrs[r[0]]
    a = same(r[4], S[y], 0); b = same(r[5], (S[y] / v60 - 1) * 100, 1)
    if a and b:
        okc += 1
    else:
        badl.append((r[0], r[4], round(S[y], 1), r[5], round((S[y] / v60 - 1) * 100, 2)))
log('s1-timeline-events', 'Income level and vs-1960 % for 11 events', '22 numbers', f'{okc*2} match', fpc, 'match' if not badl else 'mismatch', str(badl), n=22)
print('events', okc, badl)
z20 = zg[2020]
log('s1-timeline-events / s1 page 1.2', 'Real GDP growth 2020 %', '1.3', f'{z20:.3f}', 'data/raw/wdi/NY.GDP.MKTP.KD.ZG bulk CSV', 'match' if same(1.3, z20, 1) else 'mismatch')

# external debt % GNI
d = json.load(open(os.path.join(RAW, 'wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json')))
rows_ = d[1] if isinstance(d, list) else d
ed = {int(r['date']): r['value'] for r in rows_ if r.get('value') is not None}
print('ext debt 2005', ed.get(2005), '2006', ed.get(2006))
log('s1-timeline-events / s1 page 1.2', 'External debt % GNI 2005 -> 2006', '35 -> 17', f'{ed.get(2005):.2f} -> {ed.get(2006):.2f}', 'data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json', 'match' if same(35, ed[2005], 0) and same(17, ed[2006], 0) else 'mismatch', n=2)

# --- income peers
SS = pc[pc.iso3 == 'SSF'].set_index('year').value
r60 = S[1960] / SS[1960] * 100; r25 = S[2025] / SS[2025] * 100; gss = (SS[2025] / SS[1960] - 1) * 100
print('ratio 1960', r60, '2025', r25, 'SSA gain', gss)
log('s1 page 1.2 / s1-income-peers', 'SEN as % of SSA level 1960', '99', f'{r60:.2f}', fpc, 'match' if same(99, r60, 0) else 'mismatch')
log('s1 page 1.2 / s1-income-peers', 'SEN as % of SSA level 2025', '98', f'{r25:.2f}', fpc, 'match' if same(98, r25, 0) else 'mismatch')
log('s1 page 1.2 / s1-income-peers', 'SSA gain 1960-2025 %', '39', f'{gss:.2f}', fpc, 'match' if same(39, gss, 0) else 'mismatch')
for iso, sh, start in [('CIV', 67, 1960), ('GHA', 105, 1960), ('MLI', 82, 1967)]:
    X = pc[pc.iso3 == iso].set_index('year').value
    gg = (X[2025] / X[start] - 1) * 100
    log('s1 page 1.2 / s1-income-peers', f'{iso} gain {start}-2025 %', str(sh), f'{gg:.2f}', fpc, 'match' if same(sh, gg, 0) else 'mismatch')
    print(iso, gg, 'first year', X.index.min())
# West Africa: ECOWAS + WAEMU members other than SEN with data from 1960
wa = ['BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO', 'CPV', 'GMB', 'GHA', 'GIN', 'LBR', 'NGA', 'SLE']
sen_gain = v25 / v60 - 1
cnt60 = []; more = []
for iso in wa:
    X = pc[pc.iso3 == iso].set_index('year').value
    if 1960 in X.index and 2025 in X.index:
        cnt60.append(iso)
        if X[2025] / X[1960] - 1 > sen_gain:
            more.append(iso)
print('with 1960 data', cnt60, 'gained more', more)
log('s1 page 1.2 / s1-income-peers note', 'Other West African economies with data back to 1960 / gained more than SEN', '9 / 6', f'{len(cnt60)} / {len(more)}', fpc, 'match' if (len(cnt60), len(more)) == (9, 6) else 'mismatch', 'with data: ' + ','.join(cnt60) + '; more: ' + ','.join(more), n=2)
# first years
fy = {iso: int(pc[pc.iso3 == iso].year.min()) for iso in ['GNB', 'MLI', 'CPV', 'GMB', 'GIN']}
print('first years', fy)
log('s1-income-peers (note)', 'Series start years GNB 1970, MLI 1967, CPV 1980, GMB 1966, GIN 1970', '1970,1967,1980,1966,1970', ','.join(str(fy[i]) for i in ['GNB', 'MLI', 'CPV', 'GMB', 'GIN']), fpc, 'match' if [fy[i] for i in ['GNB', 'MLI', 'CPV', 'GMB', 'GIN']] == [1970, 1967, 1980, 1966, 1970] else 'mismatch', n=5)
# full peer series
tot = 0; okt = 0; badp = []
for s in chart('s1-income-peers')['data']['series']:
    X = pc[pc.iso3 == s['iso3']].set_index('year').value.to_dict()
    n, ok, bad = cmp_series(s['x'], s['y'], X, 0, tol=0.6)
    tot += n; okt += ok
    if bad:
        badp.append((s['iso3'], bad[:2]))
log('s1-income-peers', 'All 16 series, real GDP per person', f'{tot} pts', f'{okt} match', fpc, 'match' if okt == tot else 'mismatch', str(badp), n=tot)
print('peers', tot, okt, badp)
