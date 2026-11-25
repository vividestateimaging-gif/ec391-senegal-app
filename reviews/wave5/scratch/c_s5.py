"""T5.1 section 5: TiVA (raw OECD CSVs), UNCTAD-Eora (raw CSV), World Bank GVC (clean only: raw zips git-ignored)."""
import json, os, sys, re
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s5')
TR = 'data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv'
TI = 'data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv'
ER = 'data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv'
WBC = 'data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac)'


def chk(where, item, shown, val, dp, raw=TR, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw=TR, note=''):
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)

sh = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv'))
lv = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv'))
econ = sorted(set(sh.REF_AREA) & (WB_ECON | NONWB))
print('TiVA economies', len(econ), 'non-economy codes', sorted(set(sh.REF_AREA) - set(econ)))
TSSA = sorted(set(econ) & SSA)
print('TiVA SSA', TSSA)


def S(measure, unit='PT_EXGR_T'):
    d = sh[(sh.MEASURE == measure) & (sh.UNIT_MEASURE == unit) & sh.REF_AREA.isin(econ)]
    return d.pivot_table(index='TIME_PERIOD', columns='REF_AREA', values='OBS_VALUE')

B = S('EXGR_FVA'); Fw = S('FEXGR_DVA')
if B.empty:
    B = S('EXGR_FVA', 'PT_EXGR'); print('using PT_EXGR for FVA')
Pp = B + Fw
L = {m: lv[(lv.MEASURE == m) & lv.REF_AREA.isin(econ)].pivot_table(index='TIME_PERIOD', columns='REF_AREA', values='OBS_VALUE') for m in ['EXGR', 'EXGR_FVA', 'EXGR_DVA']}
P = 's5 page / takeaways / home'


def rk(df, y, iso, hib=True):
    d = df.loc[y].dropna()
    D = pd.DataFrame({'iso3': d.index, 'value': d.values})
    return rank_of(D, iso, hib), rank_of(D, iso, hib, SSA)

log('s5 page', 'TiVA economies / Sub-Saharan economies', '80 / 8', f'{len(econ)} / {len(TSSA)}', TR, 'match' if (len(econ), len(TSSA)) == (80, 8) else 'mismatch', n=2)
rows = chart('s5-rank-table')['data']['rows']
for row, df in zip(rows, [B, Fw, Pp]):
    lab = row[0].split(' (')[0]
    chk('s5-rank-table / page', f'{lab} SEN 2022', row[1], df.loc[2022, 'SEN'], 1)
    g, r = rk(df, 2022, 'SEN')
    rchk('s5-rank-table / page / home', f'{lab} SEN global rank 2022', tuple(int(t) for t in row[2].split(' of ')), g)
    rchk('s5-rank-table / page / home', f'{lab} SEN SSA rank 2022', tuple(int(t) for t in row[3].split(' of ')), r)
    chk('s5-rank-table / page', f'{lab} CIV 2022', row[4], df.loc[2022, 'CIV'], 1)
    g, r = rk(df, 2022, 'CIV')
    rchk('s5-rank-table / page', f'{lab} CIV global rank', tuple(int(t) for t in row[5].split(' of ')), g)
    rchk('s5-rank-table / page', f'{lab} CIV SSA rank', tuple(int(t) for t in row[6].split(' of ')), r)
    chk('s5-rank-table / page', f'{lab} median of 80', row[7], float(df.loc[2022].median()), 1)
    chk('s5-rank-table / page', f'{lab} median of 8 SSA', row[8], float(df.loc[2022, TSSA].median()), 1)
chk(P, 'FVA level 2022 USD m', 1780, L['EXGR_FVA'].loc[2022, 'SEN'], 0)
chk(P, 'Gross exports 2022 USD m', 6593, L['EXGR'].loc[2022, 'SEN'], 0)
chk('s5 page', 'Domestic share 2022 %', 73.0, 100 - B.loc[2022, 'SEN'], 1)
chk('s5 page', 'FVA share 1995 %', 23.4, B.loc[1995, 'SEN'], 1)
chk('s5 page', 'Gross exports 2022 / 1995', 6.4, L['EXGR'].loc[2022, 'SEN'] / L['EXGR'].loc[1995, 'SEN'], 1)
chk('s5 page', 'DVA in exports 1995 USD m', 787, L['EXGR_DVA'].loc[1995, 'SEN'], 0)
chk('s5 page', 'DVA in exports 2022 USD m', 4813, L['EXGR_DVA'].loc[2022, 'SEN'], 0)
top = B.loc[2022, TSSA].idxmax()
log('s5 page', 'Highest foreign content of the 8 SSA economies (2022)', 'SEN', top, TR, 'match' if top == 'SEN' else 'mismatch')
chk('s5 page', 'Participation 1995 SEN', 36.0, Pp.loc[1995, 'SEN'], 1)
rchk('s5 page', 'Participation 1995 global rank', (35, 80), rk(Pp, 1995, 'SEN')[0])
lo = Pp['SEN'].idxmin()
log('s5 page', 'Participation low', '33.5 in 2016', f"{Pp.loc[lo, 'SEN']:.2f} in {lo}", TR, 'match' if lo == 2016 and same(33.5, Pp.loc[lo, 'SEN'], 1) else 'mismatch', n=2)
yrs_b = int((B['SEN'] > Fw['SEN']).sum()); ny = int(B['SEN'].notna().sum())
log(P, 'Years backward > forward 1995-2022', '28 of 28', f'{yrs_b} of {ny}', TR, 'match' if yrs_b == ny == 28 else 'mismatch')
for iso, v, f in [('COD', 61.3, 42.1), ('NGA', 57.0, 47.8), ('ZAF', 50.3, None)]:
    chk('s5 page', f'{iso} participation 2022', v, Pp.loc[2022, iso], 1)
    if f:
        chk('s5 page', f'{iso} forward 2022', f, Fw.loc[2022, iso], 1)
order = list(Pp.loc[2022, TSSA].sort_values(ascending=False).index[:4])
log('s5 page', 'SSA participation order 2022 (top 4)', 'COD, NGA, ZAF, SEN', ', '.join(order), TR, 'match' if order == ['COD', 'NGA', 'ZAF', 'SEN'] else 'mismatch')
fo = list(Fw.loc[2022, TSSA].sort_values(ascending=False).index[:2])
log('s5 page', 'Highest forward shares (2022)', 'NGA, COD', ', '.join(fo), TR, 'match' if fo == ['NGA', 'COD'] else 'mismatch')
# chart series
def cmp(cid, refs, dp=1, tol=0.051):
    tot = ok = 0; bad = []
    for s, ref in zip(chart(cid)['data']['series'], refs):
        n, k, b = cmp_series(s['x'], s['y'], ref, dp, tol)
        tot += n; ok += k
        if b: bad.append((s['name'][:25], b[:2]))
    log(cid, f'All series ({len(refs)})', f'{tot} pts', f'{ok} match', TR, 'match' if ok == tot else 'mismatch', str(bad)[:400], n=tot)
    print(cid, tot, ok, bad[:3])
cmp('s5-value-added-vs-gross', [L['EXGR_DVA']['SEN'].to_dict(), L['EXGR_FVA']['SEN'].to_dict()], 0, 0.51)
cmp('s5-foreign-content-share', [B['SEN'].to_dict(), B['CIV'].to_dict(), B.median(axis=1).to_dict(), B[TSSA].median(axis=1).to_dict()])
cmp('s5-participation-sen-civ', [B['SEN'].to_dict(), Fw['SEN'].to_dict(), B['CIV'].to_dict(), Fw['CIV'].to_dict()])
bad = []; n = 0
for s in chart('s5-ssa-participation')['data']['series']:
    iso = s.get('iso3')
    vals = [B.loc[2022].median(), Fw.loc[2022].median(), Pp.loc[2022].median()] if iso is None else [B.loc[2022, iso], Fw.loc[2022, iso], Pp.loc[2022, iso]]
    for v, r_ in zip(s['y'], vals):
        n += 1
        if not same(v, r_, 1):
            bad.append((iso, v, round(r_, 2)))
log('s5-ssa-participation', '9 series x 3', f'{n} pts', f'{n - len(bad)} match', TR, 'match' if not bad else 'mismatch', str(bad), n=n)
print('ssa-part', n, bad)

# ---- industries (SEN 2022)
ish = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv'))
ilv = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv'))
def iv(df, m, y, iso='SEN', unit=None):
    d = df[(df.MEASURE == m) & (df.REF_AREA == iso) & (df.TIME_PERIOD == y)]
    if unit:
        d = d[d.UNIT_MEASURE == unit]
    return d.set_index('ACTIVITY').OBS_VALUE
ex22 = iv(ilv, 'EXGR', 2022); ex95 = iv(ilv, 'EXGR', 1995); dva22 = iv(ilv, 'EXGR_DVA', 2022)
fva_pct = iv(ish, 'EXGR_FVA', 2022, unit='PT_EXGR')
rows = chart('s5-sectors-table')['data']['rows']
bad = []; n = 0
for row in rows:
    code = re.search(r'\(([^)]+)\)$', row[0]).group(1)
    refs = [100 * ex22[code] / ex22['_T'], 100 * ex95[code] / ex95['_T'], fva_pct[code], ex22[code], dva22[code]]
    for shown, r_, dp in zip(row[1:], refs, [1, 1, 1, 0, 0]):
        n += 1
        if not same(shown, r_, dp):
            bad.append((code, shown, round(r_, 2)))
log('s5-sectors-table (+ page)', '11 rows x 5', f'{n} numbers', f'{n - len(bad)} match', TI, 'match' if not bad else 'mismatch', str(bad), n=n)
print('sectors', n, bad)
shares = (100 * ex22.drop('_T') / ex22['_T'])
base_codes = [c for c in shares.index if c in set(ish[ish.ACTIVITY.notna()].ACTIVITY)]
# top 10 industries share: TiVA has base industries and aggregates; use the 10 codes shown in the table
top10 = sum(100 * ex22[re.search(r'\(([^)]+)\)$', r[0]).group(1)] / ex22['_T'] for r in rows[:10])
chk('s5 page', 'Top 10 industries share of exports 2022', 78.2, top10, 1, TI)
chk('s5 page', 'Crop and animal production (A01) foreign content 2022', 8.2, fva_pct['A01'], 1, TI)
chk('s5 page', 'Coke and refined petroleum foreign content 2022', 68.2, fva_pct['C19'], 1, TI)
sf = chart('s5-sectors-foreign-content')['data']['series']
code_of = {re.sub(r' \([^)]+\)$', '', r[0]): re.search(r'\(([^)]+)\)$', r[0]).group(1) for r in rows}
bad = []; n = 0
for s, kind in zip(sf, ['share', 'fva']):
    for lab, v in zip(s['x'], s['y']):
        c = code_of[lab]
        r_ = 100 * ex22[c] / ex22['_T'] if kind == 'share' else fva_pct[c]
        n += 1
        if not same(v, r_, 1):
            bad.append((lab, v, round(r_, 2)))
log('s5-sectors-foreign-content', '2 series x 10', f'{n} pts', f'{n - len(bad)} match', TI, 'match' if not bad else 'mismatch', str(bad), n=n)
print('sectors-fc', n, bad)
chk('s5 note', 'TiVA iron and steel (C241_2431) share 2022 / USD m', 2.8, 100 * ex22['C241_2431'] / ex22['_T'], 1, TI)
chk('s5 note', 'TiVA iron and steel USD m', 184, ex22['C241_2431'], 0, TI)
wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet')); wh = wh[(~wh.is_world_total) & (wh.exporter_iso3 == 'SEN') & (wh.year == 2022)]
hs7273 = wh[wh.hs2.isin(['72', '73'])].export_value_kusd.sum()
chk('s5 note', 'BACI HS 72+73 share of goods exports 2022', 2.91, 100 * hs7273 / wh.export_value_kusd.sum(), 2, 'data/clean/trade_world_hs2.parquet')
chk('s5 note', 'BACI HS 72+73 USD m 2022', 204, hs7273 / 1e3, 0, 'data/clean/trade_world_hs2.parquet')
# forward by foreign industry
ffi = iv(ish, 'FEXGR_DVA', 2022, unit='PT_EXGR_T')
rows = chart('s5-forward-foreign-industries')['data']['rows']
print('FEXGR_DVA activities sample', list(ffi.sort_values(ascending=False).head(12).items()))
bad = []; n = 0
name_to_code = {}
names = ish[['ACTIVITY', 'Economic activity']].drop_duplicates().set_index('ACTIVITY')['Economic activity'].to_dict()
for row in rows:
    n += 2
    if row[0] == 'All foreign industries':
        r_ = ffi.get('_T'); usd = r_ / 100 * L['EXGR'].loc[2022, 'SEN']
    else:
        CODES = {'Precious and non-ferrous metals': 'C242_2432', 'Food, beverages and tobacco': 'C10T12', 'Chemicals': 'C20',
                 'Coke and refined petroleum': 'C19', 'Textiles, apparel and leather': 'C13T15',
                 'Manufacture of computer, electronic and optical products': 'C26', 'Wholesale and retail trade': 'G',
                 'Basic iron and steel': 'C241_2431'}
        c = CODES[row[0]]
        r_ = ffi[c]; usd = r_ / 100 * L['EXGR'].loc[2022, 'SEN']
    if not same(row[1], r_, 2):
        bad.append((row[0], row[1], round(r_, 3)))
    if abs(row[2] - usd) > 0.6:
        bad.append((row[0], row[2], round(usd, 1)))
log('s5-forward-foreign-industries (+ page)', '9 rows x (% of gross exports, USD m)', f'{n} numbers', f'{n - len(bad)} match', TI, 'match' if not bad else 'mismatch', str(bad), n=n)
print('ffi', n, bad)
eight = sum(r[1] for r in rows[:8]) / rows[8][1] * 100
chk('s5 page', 'Eight foreign industries share of forward participation', 50.1, eight, 1, TI)

# ---- Eora
eo = pd.read_csv(os.path.join(ROOT, ER))
eo = eo.rename(columns={eo.columns[0]: 'name'})
nm2iso = {r.country: r.iso3 for r in REG.itertuples()}
manual = {"Cote dIvoire": 'CIV', "Côte d'Ivoire": 'CIV', 'Antigua': 'ATG', 'Bahamas': 'BHS', 'Bolivia': 'BOL', 'Cape Verde': 'CPV', 'DR Congo': 'COD', 'Congo': 'COG',
          'Egypt': 'EGY', 'Gambia': 'GMB', 'Iran': 'IRN', 'Kyrgyzstan': 'KGZ', 'Laos': 'LAO', 'Macao SAR': 'MAC', 'Hong Kong': 'HKG', 'Moldova': 'MDA', 'North Korea': 'PRK',
          'South Korea': 'KOR', 'Russia': 'RUS', 'Slovakia': 'SVK', 'Syria': 'SYR', 'Tanzania': 'TZA', 'USA': 'USA', 'UK': 'GBR', 'Venezuela': 'VEN', 'Viet Nam': 'VNM',
          'Yemen': 'YEM', 'Swaziland': 'SWZ', 'Sao Tome and Principe': 'STP', 'Micronesia': 'FSM', 'Brunei': 'BRN', 'Macedonia': 'MKD', 'Turkey': 'TUR', 'Czech Republic': 'CZE',
          'Taiwan': 'TWN', 'Gaza Strip': 'PSE', 'Netherlands Antilles': 'ANT', 'Former USSR': 'SUN', 'Rest of World': 'ROW', 'South Sudan': 'SSD', 'Sudan': 'SDN',
          'Somalia': 'SOM', 'Ethiopia': 'ETH', 'Eritrea': 'ERI', 'Lesotho': 'LSO', 'Liechtenstein': 'LIE', 'St Kitts and Nevis': 'KNA', 'St Lucia': 'LCA'}
eo['iso3'] = eo.name.map(lambda x: manual.get(x, nm2iso.get(x)))
unm = list(eo[eo.iso3.isna()].name)
print('Eora unmapped names', unm)
EXCL = {'Belarus', 'Benin', 'Burkina Faso', 'Congo', 'Eritrea', 'Ethiopia', 'Guinea', 'Guyana', 'Libya', 'Moldova', 'Serbia', 'Sudan', 'Yemen', 'Zimbabwe', 'Former USSR'}
def epart(y):
    d = eo[['name', 'iso3', f'GVC{y}', f'VA_exp{y}', f'FVA{y}', f'DVX{y}']].copy()
    d['p'] = 100 * d[f'GVC{y}'] / d[f'VA_exp{y}']; d['b'] = 100 * d[f'FVA{y}'] / d[f'VA_exp{y}']; d['f'] = 100 * d[f'DVX{y}'] / d[f'VA_exp{y}']
    return d
e15 = epart(2015)
for iso, p, b, f in [('SEN', 43.8, 11.8, 32.0), ('GHA', 51.6, 8.6, 43.0), ('CIV', 42.1, None, None), ('MLI', 35.2, 11.5, 23.6)]:
    r_ = e15[e15.iso3 == iso].iloc[0]
    chk('s5 page / s5-eora-peers-split', f'Eora 2015 {iso} participation', p, r_.p, 1, ER)
    if b is not None:
        chk('s5 page / s5-eora-peers-split', f'Eora 2015 {iso} backward', b, r_.b, 1, ER)
        chk('s5 page / s5-eora-peers-split', f'Eora 2015 {iso} forward', f, r_.f, 1, ER)
U = e15[(~e15.name.isin(EXCL)) & (e15.name != 'Rest of World')]
D = pd.DataFrame({'iso3': U.iso3.fillna(U.name), 'value': U.p})
g = rank_of(D, 'SEN', True); r = rank_of(D, 'SEN', True, SSA)
rchk('s5 page / s5-eora-peers', 'Eora 2015 participation global rank (excluding UNCTAD quality list)', (109, 174), g, ER)
rchk('s5 page / s5-eora-peers', 'Eora 2015 participation SSA rank', (25, 37), r, ER)
bad = []; n = 0
for s in chart('s5-eora-peers')['data']['series']:
    for x, v in zip(s['x'], s['y']):
        d = epart(int(x)); r_ = d[d.iso3 == s['iso3']].p.iloc[0]
        n += 1
        if not same(v, r_, 1):
            bad.append((s['iso3'], x, v, round(r_, 2)))
log('s5-eora-peers', '4 series x 26 years', f'{n} pts', f'{n - len(bad)} match', ER, 'match' if not bad else 'mismatch', str(bad)[:300], n=n)
bad = []; n = 0
for s in chart('s5-eora-peers-split')['data']['series']:
    r_ = e15[e15.iso3 == s['iso3']].iloc[0]
    for v, rv in zip(s['y'], [r_.b, r_.f, r_.p]):
        n += 1
        if not same(v, rv, 1):
            bad.append((s['iso3'], v, round(rv, 2)))
log('s5-eora-peers-split', '4 x 3', f'{n} pts', f'{n - len(bad)} match', ER, 'match' if not bad else 'mismatch', str(bad), n=n)
print('eora split', n, bad)

# ---- export coverage vs WDI exports (raw WDI bulk NE.EXP.GNFS.CD)
wx = wb('NE.EXP.GNFS.CD')
_t13 = json.load(open(os.path.join(ROOT, 'data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json')))[1]
wx13 = pd.DataFrame([(r['countryiso3code'], int(r['date']), r['value']) for r in _t13 if r['value'] is not None], columns=['iso3', 'year', 'value'])
dif = []
for r in wx13.itertuples():
    b = at(wx, r.iso3, r.year)
    if b is not None and abs(b - r.value) > 1:
        dif.append((r.iso3, r.year, r.value, b))
print('t13 JSON vs bulk WDI NE.EXP.GNFS.CD differences:', len(dif), dif[:6])
wx = wx13  # the file the manifest names for this cross-check
def cov(src, iso, y):
    w = at(wx, iso, y)
    if w is None: return None
    if src == 'tiva':
        return 100 * L['EXGR'].loc[y, iso] * 1e6 / w if y in L['EXGR'].index else None
    d = eo[eo.iso3 == iso]
    return 100 * float(d[f'VA_exp{y}'].iloc[0]) * 1e3 / w
bad = []; n = 0
for s, src in zip(chart('s5-export-coverage')['data']['series'], ['tiva', 'tiva', 'eora', 'eora', 'eora', 'eora']):
    for x, v in zip(s['x'], s['y']):
        r_ = cov(src, s['iso3'], int(x))
        n += 1
        if r_ is None or abs(v - r_) > 0.06:  # double-rounding cases (79.946 -> 79.95 -> 80.0) count as equal after rounding
            bad.append((s['name'][:20], x, v, None if r_ is None else round(r_, 2)))
log('s5-export-coverage', '6 series', f'{n} pts', f'{n - len(bad)} match', TR + ' + ' + ER + ' + WDI NE.EXP.GNFS.CD raw', 'match' if not bad else 'mismatch', str(bad)[:400], n=n)
print('coverage', n, bad[:5])
tv = [cov('tiva', 'SEN', y) for y in range(1995, 2023)]
log('s5 note', 'TiVA SEN coverage range 1995-2022', '78.2 to 90.1', f'{min(tv):.2f} to {max(tv):.2f}', TR, 'match' if same(78.2, min(tv), 1) and same(90.1, max(tv), 1) else 'mismatch', n=2)
chk('s5 page', 'TiVA SEN average coverage', 81.7, float(np.mean(tv)), 1, TR)
for iso, lo_, hi_, avg in [('SEN', 43.5, 68.3, None), ('GHA', 26.8, 48.1, 38.5), ('MLI', 15.6, 27.6, 19.9)]:
    ev = [cov('eora', iso, y) for y in range(1990, 2016)]
    log('s5 note', f'Eora {iso} coverage range 1990-2015', f'{lo_} to {hi_}', f'{min(ev):.3f} to {max(ev):.3f}', ER, 'match' if abs(lo_ - min(ev)) < 0.06 and abs(hi_ - max(ev)) < 0.06 else 'mismatch', 'double rounding within 0.06' if not (same(lo_, min(ev), 1) and same(hi_, max(ev), 1)) else '', n=2)
    if avg:
        chk('s5 page', f'Eora {iso} average coverage', avg, float(np.mean(ev)), 1, ER)
chk('s5 page / sources-disagree', 'TiVA SEN coverage 2015', 80.2, cov('tiva', 'SEN', 2015), 1, TR)
chk('s5 page / sources-disagree', 'Eora SEN coverage 2015', 50.4, cov('eora', 'SEN', 2015), 1, ER)
chk('s5-sources-disagree', 'TiVA SEN coverage 2022', 88.9, cov('tiva', 'SEN', 2022), 1, TR)
# gap check table
rows = chart('s5-eora-gap-check')['data']['rows']
wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet')); wh = wh[(~wh.is_world_total) & (wh.year == 2015)]
bad = []; n = 0
for row in rows:
    iso = row[1]
    e_ = float(eo[eo.iso3 == iso]['VA_exp2015'].iloc[0]) / 1e3
    w_ = at(wx, iso, 2015) / 1e6
    b = wh[wh.exporter_iso3 == iso]
    bt_ = b.export_value_kusd.sum() / 1e3; g71 = b[b.hs2 == '71'].export_value_kusd.sum() / 1e3
    for shown, r_, dp in [(row[3], e_, 0), (row[4], w_, 0), (row[5], 100 * e_ / w_, 1), (row[6], bt_, 0), (row[7], g71, 0), (row[8], 100 * g71 / bt_, 1)]:
        n += 1
        if not same(shown, r_, dp):
            bad.append((iso, shown, round(r_, 2)))
    n += 1
    if (row[9] == 'yes') != (e_ < g71):
        bad.append((iso, 'below gold', row[9]))
log('s5-eora-gap-check (+ page)', '4 rows x 7', f'{n} numbers', f'{n - len(bad)} match', ER + ' + WDI raw + data/clean/trade_world_hs2.parquet', 'match' if not bad else 'mismatch', str(bad), n=n)
print('gapcheck', n, bad)
# sources-disagree TiVA rows
chk('s5-sources-disagree / page', 'TiVA 2015 backward', 20.0, B.loc[2015, 'SEN'], 1)
chk('s5-sources-disagree / page', 'TiVA 2015 forward', 16.5, Fw.loc[2015, 'SEN'], 1)
chk('s5-sources-disagree / page', 'TiVA 2015 total', 36.5, Pp.loc[2015, 'SEN'], 1)
chk('s5 page', 'Total participation gap Eora minus TiVA 2015, points', 7.3, e15[e15.iso3 == 'SEN'].p.iloc[0] - Pp.loc[2015, 'SEN'], 1, TR + ' + ' + ER)

# ---- World Bank GVC (clean only)
wbc = pd.read_csv(os.path.join(CLEAN, 'gvc_wb_country_year.csv'), keep_default_na=False, na_values=[''])
print('wb source tables', wbc.wb_source_table.unique())
oe = wbc[wbc.wb_source_table.str.lower().str.contains('tiva|oecd')]
eoW = wbc[wbc.wb_source_table.str.lower().str.contains('eora')]
f22 = oe[oe.year == 2022]
U80 = f22[f22.iso3.isin(econ)]
D = pd.DataFrame({'iso3': U80.iso3, 'value': U80.forwardness})
for iso, v, gsh, rsh in [('SEN', -0.15, (47, 80), (8, 8)), ('CIV', 0.22, (18, 80), (5, 8))]:
    chk('s5 page / s5-forwardness-country', f'WB forwardness 2022 {iso} (OECD tables)', v, float(U80[U80.iso3 == iso].forwardness.iloc[0]), 2, WBC)
    rchk('s5 page / s5-forwardness-country / home', f'WB forwardness 2022 {iso} global rank (1 = most upstream)', gsh, rank_of(D, iso, True), WBC, note=f'WB OECD-table economies 2022 in TiVA set: {len(D)}')
    rchk('s5 page / s5-forwardness-country', f'WB forwardness 2022 {iso} SSA rank', rsh, rank_of(D, iso, True, SSA), WBC)
sen_o = oe[oe.iso3 == 'SEN'].set_index('year').forwardness
log('s5 page', 'WB forwardness (OECD tables) below 0 in all years 1995-2022', '28 of 28 negative', f'{int((sen_o < 0).sum())} of {len(sen_o)}', WBC, 'match' if int((sen_o < 0).sum()) == len(sen_o) == 28 else 'mismatch')
chk('s5-sources-disagree / page', 'WB forwardness 2015 OECD', -0.12, float(sen_o[2015]), 2, WBC)
sen_e = eoW[eoW.iso3 == 'SEN'].set_index('year')
chk('s5-sources-disagree / page', 'WB forwardness 2015 Eora', 0.46, float(sen_e.forwardness[2015]), 2, WBC)
so = oe[oe.iso3 == 'SEN'].set_index('year')
for y, cols_ in [(2015, (15.4, 11.9, 29.8)), (2022, (19.6, 13.9, 37.2))]:
    r_ = so.loc[y]
    for shown, v in zip(cols_, [r_.pure_backward_share, r_.pure_forward_share, r_.gvc_share]):
        chk('s5-sources-disagree / page', f'WB OECD {y} shares', shown, float(v), 1, WBC)
re_ = sen_e.loc[2015]
for shown, v in zip((7.6, 22.8, 32.8), [re_.pure_backward_share, re_.pure_forward_share, re_.gvc_share]):
    chk('s5-sources-disagree', 'WB Eora 2015 shares', shown, float(v), 1, WBC)
chk('s5-sources-disagree', 'WB OECD 2015 exports as % of WDI', 76.0, 100 * float(so.loc[2015].gross_exports) * 1e6 / at(wx, 'SEN', 2015), 1, WBC + ' + WDI raw')
chk('s5-sources-disagree', 'WB Eora 2015 exports as % of WDI', 65.1, 100 * float(re_.gross_exports) * 1e6 / at(wx, 'SEN', 2015), 1, WBC + ' + WDI raw')
chk('s5-sources-disagree', 'WB OECD 2022 exports as % of WDI', 84.1, 100 * float(so.loc[2022].gross_exports) * 1e6 / at(wx, 'SEN', 2022), 1, WBC + ' + WDI raw')
chk('s5 note', 'WB export total / TiVA 2022 %', 94.6, 100 * float(so.loc[2022].gross_exports) / L['EXGR'].loc[2022, 'SEN'], 1, WBC + ' + ' + TR)
bad = []; n = 0
for s in chart('s5-forwardness-country')['data']['series']:
    src = oe if 'OECD' in s['name'] else eoW
    ref = src[src.iso3 == s['iso3']].set_index('year').forwardness.to_dict()
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 2, 0.0051)
    n += k_n
    bad += k_b
log('s5-forwardness-country', '4 series', f'{n} pts', f'{n - len(bad)} match', WBC, 'match' if not bad else 'mismatch', str(bad[:5]), n=n)
print('fwd country', n, bad[:4])
ws = pd.read_csv(os.path.join(CLEAN, 'gvc_wb_sector.csv'), keep_default_na=False, na_values=[''])
w22 = ws[(ws.iso3 == 'SEN') & (ws.year == 2022) & ws.wb_source_table.str.lower().str.contains('tiva|oecd')]
rows = chart('s5-wb-sectors-table')['data']['rows']
bad = []; n = 0
tot_gvc = float(so.loc[2022].gvc); tot_x = float(so.loc[2022].gross_exports)
for row in rows:
    if row[0] == 'Whole economy':
        r_ = so.loc[2022]
        refs = [100.0, r_.gvc, r_.gvc_share, r_.pure_backward_share, r_.pure_forward_share, r_.two_sided_share, r_.forwardness]
    else:
        q = w22[w22.sect_name.str.contains(re.escape(row[0][:25]), case=False)]
        if len(q) == 0:
            q = w22[w22.sect_name.str.lower().str.contains(row[0].lower()[:15])]
        if len(q) != 1:
            bad.append((row[0], 'sector match', len(q))); continue
        r_ = q.iloc[0]
        refs = [100 * r_.gross_exports / tot_x, r_.gvc, r_.gvc_share, r_.pure_backward_share, r_.pure_forward_share, r_.two_sided_share, r_.forwardness]
    for shown, v, dp in zip(row[1:8], refs, [1, 0, 1, 1, 1, 1, 2]):
        n += 1
        if not same(shown, float(v), dp):
            bad.append((row[0][:30], shown, round(float(v), 3)))
log('s5-wb-sectors-table (+ page)', '20 rows x 7', f'{n} numbers', f'{n - len(bad)} match', WBC, 'match' if not bad else 'mismatch', str(bad)[:500], n=n)
print('wb sectors', n, bad[:6])
big3 = sum(float(r[2]) for r in rows[:3]) / tot_gvc * 100
chk('s5 page', 'Top three sectors share of GVC trade 2022', 45.8, big3, 1, WBC)
fs = chart('s5-forwardness-sectors')['data']['series'][0]
sec19 = w22[100 * w22.gross_exports / tot_x >= 1.0]
log('s5 page / s5-forwardness-sectors', 'Sectors with >= 1.0% of exports; upstream / downstream / middle', '19; 10 / 8 / 1', f'{len(sec19)}; {int((sec19.forwardness.round(2) > 0).sum())} / {int((sec19.forwardness.round(2) < 0).sum())} / {int((sec19.forwardness.round(2) == 0).sum())}', WBC, 'match' if len(sec19) == 19 and (int((sec19.forwardness.round(2) > 0).sum()), int((sec19.forwardness.round(2) < 0).sum())) == (10, 8) else 'mismatch', n=4)
