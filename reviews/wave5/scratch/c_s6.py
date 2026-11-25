"""T5.1 section 6 part 1: UNCTADstat flows and stocks over WDI GDP, every rank under the FDI rule and for all economies."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s6')
UR = 'data/raw/unctadstat/US_FdiFlowsStock.csv'


def chk(where, item, shown, val, dp, raw=UR, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw=UR, note=''):
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)

ref = json.load(open(os.path.join(RAW, 'comtrade/t18_ref_partnerAreas.json')))
rr = ref.get('results', ref.get('data', ref))
m49 = {}
for r in rr:
    code = r.get('id', r.get('PartnerCode'))
    iso = r.get('PartnerCodeIsoAlpha3') or r.get('partnerCodeIsoAlpha3')
    if iso and code is not None:
        m49[int(code)] = iso
m49[490] = 'TWN'
m49[412] = 'XKX'  # Comtrade reference codes Kosovo as _KS
u = pd.read_csv(os.path.join(ROOT, UR), low_memory=False)
u = u[u.Economy != 736]  # 'Sudan (...2011)'; current-territory Sudan (729) pairs with WDI's SDN GDP
u['iso3'] = u.Economy.map(m49)
unm = u[u.iso3.isna()][['Economy', 'Economy Label']].drop_duplicates()
print('UNCTAD unmapped (aggregates expected):', len(unm), list(unm['Economy Label'])[:12])
V = 'Millions of US$ at current prices'


def ser(flow, direction):
    d = u[(u['Flow Label'] == flow) & (u['Direction Label'] == direction) & u.iso3.notna() & u[V].notna()]
    return d.pivot_table(index='Year', columns='iso3', values=V)

INF = ser('Flow', 'Inward'); OUTF = ser('Flow', 'Outward'); IST = ser('Stock', 'Inward'); OST = ser('Stock', 'Outward')
gdp = wb('NY.GDP.MKTP.CD'); pop = wb('SP.POP.TOTL')
G = gdp[gdp.iso3.isin(WB_ECON)].pivot_table(index='year', columns='iso3', values='value') / 1e6
POP = pop[pop.iso3.isin(WB_ECON)].pivot_table(index='year', columns='iso3', values='value')
excl_rows = chart('s6-rank-exclusions')['data']['rows']
FC = {r[1] for r in excl_rows if r[1] and r[2] == 'left out'}
log('s6 page / s6-rank-exclusions', 'Named financial centres left out (UK kept)', '24', str(len(FC)), 'chart table', 'match' if len(FC) == 24 and 'GBR' not in FC else 'mismatch')


def pct(S, y):
    if y not in S.index or y not in G.index:
        return pd.Series(dtype=float)
    a = S.loc[y].dropna(); b = G.loc[y].dropna()
    k = sorted(set(a.index) & set(b.index))
    return 100 * a[k] / b[k]


def rule_ok(iso, y):
    p = POP.loc[y].get(iso, np.nan) if y in POP.index else np.nan
    return iso not in FC and not (pd.notna(p) and p < 1e6) and pd.notna(p)


def rank_both(vals, y_pop, iso='SEN'):
    D = pd.DataFrame({'iso3': vals.index, 'value': vals.values})
    allr = (rank_of(D, iso, True), rank_of(D, iso, True, SSA))
    Dr = D[D.iso3.map(lambda i: rule_ok(i, y_pop))]
    ruler = (rank_of(Dr, iso, True), rank_of(Dr, iso, True, SSA))
    return ruler, allr

P = 's6 page / takeaways / home'
rows = chart('s6-rank-table')['data']['rows']
parse = lambda s: tuple(int(t) for t in s.split(' of '))


def avg_pct(S, y0, y1, method):
    yrs = range(y0, y1 + 1)
    frames = [pct(S, y) for y in yrs]
    common = set.intersection(*[set(f.index) for f in frames])
    if method == 'mean':
        return pd.Series({i: np.mean([f[i] for f in frames]) for i in common})
    return pd.Series({i: 100 * sum(S.loc[y, i] for y in yrs) / sum(G.loc[y, i] for y in yrs) for i in common})

for row in rows:
    meas, per = row[0], row[1]
    if meas.startswith('Announced greenfield'):
        continue  # checked in part 2 (WIR tables)
    S = INF if meas.startswith('FDI inflows') else IST if meas.startswith('Inward') else OST if meas.startswith('Outward FDI stock') else OUTF
    if '-' in per:
        y0, y1 = int(per[:4]), int(per[-4:])
        best = None
        for method in ['mean', 'ratio']:
            vals = avg_pct(S, y0, y1, method)
            (rg, rr_), (ag, ar) = rank_both(vals, y1)
            got = (round(vals.get('SEN', np.nan), 2), rg, rr_, ag, ar)
            ok = same(float(row[2]), vals['SEN'], len(row[2].split('.')[1]) if '.' in row[2] else 0) and (rg, rr_, ag, ar) == tuple(parse(x) for x in row[3:7])
            if ok:
                best = (method, got); break
            best = best or (method, got)
        method, got = best
        okall = same(float(row[2]), got[0], len(row[2].split('.')[1]) if '.' in row[2] else 0) and tuple(got[1:]) == tuple(parse(x) for x in row[3:7])
        log('s6-rank-table / page / home', f'{meas} {per}: value and 4 ranks', ' | '.join(row[2:7]), f'{got[0]} | {got[1][0]} of {got[1][1]} | {got[2][0]} of {got[2][1]} | {got[3][0]} of {got[3][1]} | {got[4][0]} of {got[4][1]}', UR + ' / WDI GDP, POP', 'match' if okall else 'mismatch', f'average method: {method} of yearly % of GDP' if method == 'mean' else 'average method: sum of flows / sum of GDP', n=5)
        if not okall:
            print('MISMATCH', meas, per, row[2:7], got)
    else:
        y = int(per)
        vals = pct(S, y)
        (rg, rr_), (ag, ar) = rank_both(vals, y)
        dp = len(row[2].split('.')[1]) if '.' in row[2] else 0
        okall = same(float(row[2]), vals['SEN'], dp) and (rg, rr_, ag, ar) == tuple(parse(x) for x in row[3:7])
        log('s6-rank-table / page / home', f'{meas} {per}: value and 4 ranks', ' | '.join(row[2:7]), f'{vals["SEN"]:.3f} | {rg[0]} of {rg[1]} | {rr_[0]} of {rr_[1]} | {ag[0]} of {ag[1]} | {ar[0]} of {ar[1]}', UR + ' / WDI GDP, POP', 'match' if okall else 'mismatch', n=5)
        if not okall:
            print('MISMATCH', meas, per, row[2:7], vals['SEN'], rg, rr_, ag, ar)

# rule counts 2024
v24 = pct(INF, 2024)
popout = [i for i in v24.index if not (pd.notna(POP.loc[2024].get(i, np.nan)) and POP.loc[2024].get(i) >= 1e6)]
fcout = [i for i in v24.index if i in FC and i not in popout]
log('s6 page / s6-rank-table note', '2024: economies with data; removed for population; more as financial centres', '192; 41; 7', f'{len(v24)}; {len(popout)}; {len(fcout)}', UR + ' / WDI', 'match' if (len(v24), len(popout), len(fcout)) == (192, 41, 7) else 'mismatch', n=3)
above = v24[v24 > v24['SEN']].index
gone = [i for i in above if i in popout or i in FC]
log('s6 page', 'Economies above SEN in 2024 all-economy rank that the rule removes', '12 (incl. CYM, GUY, HKG, LUX)', f'{len(gone)}: {sorted(gone)}', UR, 'match' if len(gone) == 12 and {'CYM', 'GUY', 'HKG', 'LUX'} <= set(gone) else 'mismatch')

# levels and averages
sen = pct(INF, 2003)
chk(P, 'Inflows avg % GDP 2003-2014 (mean of yearly)', 1.6, np.mean([pct(INF, y)['SEN'] for y in range(2003, 2015)]), 1)
chk(P, 'Inflows avg % GDP 2015-2024', 6.9, np.mean([pct(INF, y)['SEN'] for y in range(2015, 2025)]), 1)
chk(P, 'Inflows % GDP 2023 (peak)', 15.6, pct(INF, 2023)['SEN'], 1)
chk(P, 'Inflows % GDP 2024', 10.3, pct(INF, 2024)['SEN'], 1)
chk(P, 'Inflows % GDP 2025 (preliminary)', 0.10, pct(INF, 2025)['SEN'], 2)
pk = max(range(2003, 2026), key=lambda y: pct(INF, y)['SEN'])
log('s6 page', 'Peak year of inflows % GDP', '2023', str(pk), UR, 'match' if pk == 2023 else 'mismatch')


def ssa_ratio(S, y):
    a = S.loc[y].dropna() if y in S.index else pd.Series(dtype=float)
    b = G.loc[y].dropna()
    k = sorted(set(a.index) & set(b.index) & SSA)
    return 100 * a[k].sum() / b[k].sum(), len(k)

ss = [ssa_ratio(INF, y)[0] for y in range(2015, 2025)]
chk(P, 'SSA inflows avg % GDP 2015-2024 (mean of yearly sum/sum)', 1.9, np.mean(ss), 1)
log('s6-inflows-gdp note', 'SSA economies with both figures 2024 / 2025', '45 / 45', f'{ssa_ratio(INF, 2024)[1]} / {ssa_ratio(INF, 2025)[1]}', UR, 'match' if (ssa_ratio(INF, 2024)[1], ssa_ratio(INF, 2025)[1]) == (45, 45) else 'mismatch', n=2)
for iso, v in [('CIV', 1.7), ('GHA', 4.0), ('MLI', 2.8)]:
    chk('s6 page', f'{iso} inflows avg % GDP 2015-2024', v, np.mean([pct(INF, y)[iso] for y in range(2015, 2025)]), 1)
chk('s6 page', 'Inflows USD m 2003', 52.5, INF.loc[2003, 'SEN'], 1)
chk('s6 page', 'Inflows USD m 2023', 4790.0, INF.loc[2023, 'SEN'], 1)
chk('s6 page', 'Inflows USD m 2024', 3318.7, INF.loc[2024, 'SEN'], 1)
chk('s6 page', 'Fall 2023 to 2024 %', 31, 100 * (1 - INF.loc[2024, 'SEN'] / INF.loc[2023, 'SEN']), 0)
chk(P, 'Inflows USD m 2025 (preliminary)', 36.6, INF.loc[2025, 'SEN'], 1)
wdi_fdi = wb('BX.KLT.DINV.CD.WD')
chk('s6 page / notes', 'WDI BoP inflow 2025 USD m (World Bank shows the same)', 36.6, at(wdi_fdi, 'SEN', 2025) / 1e6, 1, wdi_fdi.attrs['file'])
chk('s6 page', 'Inward stock % GDP 2024', 64.1, pct(IST, 2024)['SEN'], 1)
chk('s6 page', 'Inward stock % GDP 2015', 19.3, pct(IST, 2015)['SEN'], 1)
chk('s6 page', 'SSA inward stock % GDP 2024 (sum/sum)', 37.9, ssa_ratio(IST, 2024)[0], 1)
chk('s6 page', 'Outward stock USD m 2024', 1110.9, OST.loc[2024, 'SEN'], 1)
chk('s6 page', 'Outward stock % GDP 2024', 3.5, pct(OST, 2024)['SEN'], 1)
chk('s6 page', 'Outflows avg % GDP 2015-2024', 0.36, np.mean([pct(OUTF, y)['SEN'] for y in range(2015, 2025)]), 2)
chk('s6 page', 'SSA outflows avg % GDP 2015-2024', 0.32, np.mean([ssa_ratio(OUTF, y)[0] for y in range(2015, 2025)]), 2)
chk('s6 page', 'Outflows USD m 2024', 81.0, OUTF.loc[2024, 'SEN'], 1)
chk('s6 page', 'Outflows 2024 as % of inflows', 2.4, 100 * OUTF.loc[2024, 'SEN'] / INF.loc[2024, 'SEN'], 1)
(rg, rr_), (ag, ar) = rank_both(pct(OUTF, 2024), 2024)
rchk('s6 page / s6-outflows-gdp note', 'Outflows 2024 world rank (rule)', (81, 131), rg)
rchk('s6 page / s6-outflows-gdp note', 'Outflows 2024 SSA rank (rule)', (17, 35), rr_)
chk('s6 notes', 'UNCTAD inward stock 2022 USD m', 13184.3, IST.loc[2022, 'SEN'], 1)
chk('s6-outward-stock-gdp note', 'UNCTAD outward stock 2022 USD m', 990.9, OST.loc[2022, 'SEN'], 1)
# UNCTAD published % vs ours
up = u[(u.iso3 == 'SEN') & (u['Flow Label'] == 'Flow') & (u['Direction Label'] == 'Inward')].set_index('Year')['Percentage of Gross Domestic Product']
d = {y: pct(INF, y)['SEN'] - up.get(y, np.nan) for y in range(2003, 2026)}
big = [y for y, v in d.items() if abs(v) >= 0.05]
log('s6 notes / s6-inflows-gdp note', 'Years 2019-2024 where UNCTAD published % differs >= 0.05 pts; 2023 UNCTAD value', '2019-2024; 13.7', f'{[y for y in big if 2019 <= y <= 2024]}; {up.get(2023):.2f}', UR, 'match' if all(abs(d[y]) >= 0.05 for y in range(2019, 2025)) and same(13.7, up.get(2023), 1) else 'mismatch', f'all years with gap >= 0.05: {big}', n=2)
dd = {y: INF.loc[y, 'SEN'] - at(wdi_fdi, 'SEN', y) / 1e6 for y in range(2003, 2026) if at(wdi_fdi, 'SEN', y) is not None}
mx = max((abs(v), y) for y, v in dd.items() if y <= 2011)
within = all(abs(dd[y]) / abs(INF.loc[y, 'SEN']) <= 0.001 for y in range(2012, 2026) if y in dd)
log('s6 notes', 'UNCTAD vs WDI BoP inflows: max gap 2003-2011; agree within 0.1% 2012-2025', '123.4 in 2005; yes', f'{mx[0]:.1f} in {mx[1]}; {within}', UR + ' + ' + wdi_fdi.attrs['file'], 'match' if mx[1] == 2005 and same(123.4, mx[0], 1) and within else 'mismatch', n=3)

# series checks
def cmp_pct(cid, S, idx_map=None):
    tot = ok = 0; bad = []
    for s in chart(cid)['data']['series']:
        for x, v in zip(s['x'], s['y']):
            y = int(x)
            if s['iso3'] == 'SSF':
                r_ = ssa_ratio(S, y)[0]
            else:
                p_ = pct(S, y)
                r_ = p_.get(s['iso3'], np.nan)
            if v is None and (r_ is None or np.isnan(r_)):
                continue
            tot += 1
            if v is not None and r_ is not None and not np.isnan(r_) and abs(round(r_, 4) - v) <= 0.00051:
                ok += 1
            else:
                bad.append((s['iso3'], y, v, None if r_ is None or np.isnan(r_) else round(r_, 4)))
    log(cid, 'All series points', f'{tot} pts', f'{ok} match', UR + ' / WDI GDP', 'match' if ok == tot else 'mismatch', str(bad)[:400], n=tot)
    print(cid, tot, ok, bad[:4])
cmp_pct('s6-inflows-gdp', INF)
cmp_pct('s6-inward-stock-gdp', IST)
cmp_pct('s6-outward-stock-gdp', OST)
cmp_pct('s6-outflows-gdp', OUTF)
us = chart('s6-inflows-usd')['data']['series']
n, k, b = cmp_series(us[0]['x'], us[0]['y'], INF['SEN'].to_dict(), 3, 0.0006)
n2, k2, b2 = cmp_series(us[1]['x'], us[1]['y'], INF['SEN'].to_dict(), 3, 0.0006)
log('s6-inflows-usd', 'USD inflows 2003-2024 and 2025 preliminary', f'{n + n2} pts', f'{k + k2} match', UR, 'match' if k + k2 == n + n2 else 'mismatch', str(b + b2), n=n + n2)
prel = [s for s in chart('s6-inflows-gdp')['data']['series'] if s.get('preliminary')]
log('s6-inflows-gdp (G1.4)', '2025 point drawn as a separate preliminary series (dash)', 'yes', f"{len(prel)} series, dash={[s.get('dash') for s in prel]}, x={[s['x'] for s in prel]}", 'chart JSON', 'match' if prel and all(2025 in s['x'] for s in prel) else 'mismatch')
