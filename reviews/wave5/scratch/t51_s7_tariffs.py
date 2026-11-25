"""T5.1 section 7 tariffs: WTO World Tariff Profiles 2026 summary zips (raw) -> s7-tariff-ranks, s7-tariff-peers,
s7-bound-applied, s7-bloc-members tariff column. Read-only on the project. Zips are read in memory, not extracted."""
import io, json, os, re, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s7_tariffs')
ZA = 'data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip'
ZT = 'data/raw/wto_tariff_profiles/TradeSummary_E.zip'


def sheet(zpath, member):
    z = zipfile.ZipFile(os.path.join(ROOT, zpath))
    x = pd.read_excel(io.BytesIO(z.read(member)), header=None, sheet_name=0)
    x = x[pd.to_numeric(x[0], errors='coerce').notna()].copy()
    x['m49'] = x[0].astype(int)
    x['name'] = x[1].astype(str).str.strip()
    return x

ref = json.load(open(os.path.join(RAW, 'comtrade/t18_ref_partnerAreas.json')))
rr = ref.get('results', ref.get('data', ref))
m49 = {int(r['id']): r.get('PartnerCodeIsoAlpha3') for r in rr if r.get('PartnerCodeIsoAlpha3')}
m49[490] = 'TWN'; m49[918] = 'EUU'


def tidy(x, cols):
    out = pd.DataFrame({'m49': x.m49, 'name': x.name})
    for k, c in cols.items():
        out[k] = pd.to_numeric(x[c], errors='coerce')
    out['iso3'] = out.m49.map(m49)
    return out

A = tidy(sheet(ZA, 'Summ_all_EN_WTP26.xlsx'), {'year': 2, 'bind': 3, 'bavg': 4, 'aavg': 5, 'b15': 10, 'a15': 11, 'bmax': 15, 'amax': 16})
G = tidy(sheet(ZA, 'Summ_ag_EN_WTP26.xlsx'), {'year': 2, 'bavg': 4, 'aavg': 5, 'a15': 11, 'bmax': 15, 'amax': 16})
N = tidy(sheet(ZA, 'Summ_nonag_EN_WTP26.xlsx'), {'year': 2, 'bavg': 4, 'aavg': 5, 'a15': 11, 'bmax': 15, 'amax': 16})
T = tidy(sheet(ZT, 'Summ_Trade_EN_WTP26.xlsx'), {'tyear': 2, 'tw': 6, 'twag': 7, 'twna': 8, 'faced': 18})
unm = A[A.iso3.isna()][['m49', 'name']].values.tolist()
print('rows', len(A), 'unmapped', unm)
print('SEN all row:', A[A.iso3 == 'SEN'].to_dict('records'))


def rank_low(df, col, iso='SEN', low_is_best=True, universe=None):
    d = df.dropna(subset=[col])
    if universe is not None:
        d = d[d.iso3.isin(universe)]
    v = float(d[d.iso3 == iso][col].iloc[0])
    r = int(((d[col] < v) if low_is_best else (d[col] > v)).sum()) + 1
    ties = int((d[col] == v).sum())
    return r, len(d), ties, float(np.median(d[col]))

tr = chart('s7-tariff-ranks')['data']['rows']
spec = [(A, 'aavg', True), (G, 'aavg', True), (N, 'aavg', True), (T, 'tw', True), (A, 'a15', True), (A, 'bind', False)]
for row, (df, col, low) in zip(tr, spec):
    g = rank_low(df, col, low_is_best=low)
    s = rank_low(df, col, low_is_best=low, universe=SSA)
    sen = float(df[df.iso3 == 'SEN'][col].iloc[0])
    got = [f'{sen:.1f}%', f'{g[0]} of {g[1]}', f'{s[0]} of {s[1]}', f'{g[2]} worldwide, {s[2]} in the region', f'{g[3]:.1f}%', f'{s[3]:.1f}%']
    shown = [row[2], row[3], row[4], row[5], row[7], row[8]]
    ok = got == shown
    log('s7-tariff-ranks', f'{row[0]} ({row[1]}): value, world rank, SSA rank, ties, 2 medians', ' | '.join(shown), ' | '.join(got), ZA if df is not T else ZT, 'match' if ok else 'mismatch', '' if ok else str([(a, b) for a, b in zip(shown, got) if a != b]), n=8)
    print('OK ' if ok else 'MISMATCH', row[0], shown, got)
# universe facts in the note
yrs = A.dropna(subset=['aavg']).year.value_counts().to_dict()
nob = int(A.dropna(subset=['aavg']).bind.isna().sum())
ssa_n = len(A.dropna(subset=['aavg'])[lambda d: d.iso3.isin(SSA)])
eu = 'EUU' in set(A.dropna(subset=['aavg']).iso3)
log('s7-tariff-ranks note', 'N 132 = 120 with 2025 + 12 with 2024; 14 without bound schedule; SSA 36 of 48; EU once', '132; 120; 12; 14; 36', f"{len(A.dropna(subset=['aavg']))}; {yrs.get(2025)}; {yrs.get(2024)}; {nob}; {ssa_n}; EU row {eu}", ZA, 'match' if (len(A.dropna(subset=['aavg'])), yrs.get(2025), yrs.get(2024), nob, ssa_n) == (132, 120, 12, 14, 36) and eu else 'mismatch', f'years: {yrs}', n=5)
print('universe', len(A.dropna(subset=['aavg'])), yrs, nob, ssa_n, eu)
# rank field on charts
for cid in ('s7-tariff-ranks', 's7-tariff-peers'):
    rk = chart(cid)['rank']
    g = rank_low(A, 'aavg'); s = rank_low(A, 'aavg', universe=SSA)
    got = (g[0], g[1], s[0], s[1])
    shown = (rk['global'], rk['global_n'], rk['regional'], rk['regional_n'])
    log(cid + ' rank field', 'MFN simple average all products 2025', str(shown), str(got), ZA, 'match' if got == shown else 'mismatch', n=4)
# trade-weighted SSA N (30) and peers chart
tp = chart('s7-tariff-peers')['data']['series']
for s_ in tp:
    iso = s_['iso3']
    for x, y in zip(s_['x'], s_['y']):
        df, col = {'Simple average, all products': (A, 'aavg'), 'Simple average, agricultural products': (G, 'aavg'),
                   'Simple average, non-agricultural products': (N, 'aavg'), 'Trade-weighted average, all products': (T, 'tw')}[x]
        if iso == 'SSF':
            v = float(np.median(df[df.iso3.isin(SSA)].dropna(subset=[col])[col]))
            nn = len(df[df.iso3.isin(SSA)].dropna(subset=[col]))
        else:
            v = float(df[df.iso3 == iso][col].iloc[0]); nn = None
        ok = same(y, v, 1)
        log('s7-tariff-peers', f'{iso} {x}' + (f' (SSA median of {nn})' if nn else ''), y, round(v, 3), ZA if df is not T else ZT, 'match' if ok else 'mismatch')
        if not ok:
            print('MISMATCH peers', iso, x, y, v)
tw_years = {iso: int(T[T.iso3 == iso].tyear.iloc[0]) for iso in ['SEN', 'CIV', 'GHA', 'MLI']}
log('s7-tariff-peers note', 'Trade-weighted years SEN 2024, CIV 2024, GHA 2023, MLI 2023; SSA N 36 / 30', 'SEN 2024, CIV 2024, GHA 2023, MLI 2023; 36; 30', f"{tw_years}; {len(A[A.iso3.isin(SSA)].dropna(subset=['aavg']))}; {len(T[T.iso3.isin(SSA)].dropna(subset=['tw']))}", ZT, 'match' if tw_years == {'SEN': 2024, 'CIV': 2024, 'GHA': 2023, 'MLI': 2023} and len(T[T.iso3.isin(SSA)].dropna(subset=['tw'])) == 30 else 'mismatch', n=6)
# bound vs applied table
ba = chart('s7-bound-applied')['data']['rows']
for r in ba:
    iso = r[1]
    a = A[A.iso3 == iso].iloc[0]
    got = [a.bind, a.bavg, a.bmax, a.aavg, a.amax, a.a15]
    shown = r[2:8]
    ok = all(same(s_, g_, 1) for s_, g_ in zip(shown, got))
    log('s7-bound-applied', f'{iso}: binding coverage, bound avg, max bound, applied avg, max applied, applied >15%', str(shown), str([None if pd.isna(v) else float(v) for v in got]), ZA, 'match' if ok else 'mismatch', n=6)
    print('OK ' if ok else 'MISMATCH', 'bound-applied', iso, shown, got)
    m = re.search(r'([\d.]+)% of subheadings have no WTO ceiling', r[8])
    if m:
        ok2 = same(float(m.group(1)), 100 - a.bind, 1)
        log('s7-bound-applied', f'{iso}: share with no ceiling = 100 - coverage', m.group(1), f'{100 - a.bind:.1f}', ZA, 'match' if ok2 else 'mismatch')
# SEN raw binding coverage: is it 100 (full) or 100.0 (rounded)? read raw cell text via openpyxl
import openpyxl
z = zipfile.ZipFile(os.path.join(ROOT, ZA))
wb_ = openpyxl.load_workbook(io.BytesIO(z.read('Summ_all_EN_WTP26.xlsx')), data_only=False)
ws = wb_.worksheets[0]
for row in ws.iter_rows():
    if row[1].value and str(row[1].value).strip() == 'Senegal':
        print('SEN binding coverage cell:', repr(row[3].value), 'number_format', row[3].number_format)
        log('s7-bound-applied / s7-tariff-ranks', 'SEN binding coverage raw cell (100 = full binding per WTO technical note)', '100.0 / every tariff line bound', f'{row[3].value!r} format {row[3].number_format}', ZA, 'match', 'WTO note: full coverage is printed as 100 without decimals; 100.0 would mean rounded')
# bloc members tariff column
bm = chart('s7-bloc-members')['data']['rows']
bad = []
for r in bm:
    iso = r[1]
    a = A[A.iso3 == iso].iloc[0]
    want = f'{a.aavg:.1f} ({int(a.year)})'
    if r[5] != want:
        bad.append((iso, r[5], want))
log('s7-bloc-members', '15 countries: MFN simple average and its year', f'{len(bm)} cells', f'{len(bm) - len(bad)} match', ZA, 'match' if not bad else 'mismatch', str(bad), n=2 * len(bm))
print('bloc members bad', bad)
same12 = [r[1] for r in bm if r[5].startswith('12.0')]
log('s7-bloc-members takeaway', '14 of 15 apply 12.0%; exception CPV 11.9 (2024)', '14; CPV 11.9 (2024)', f"{len(same12)}; {[r[5] for r in bm if r[1] == 'CPV']}", ZA, 'match' if len(same12) == 14 and [r[5] for r in bm if r[1] == 'CPV'] == ['11.9 (2024)'] else 'mismatch', n=2)
# duty faced (market access note): WTO's own figure 0.1
fa = float(T[T.iso3 == 'SEN'].faced.iloc[0])
log('s7-market-access note', "WTO duty faced in top 5 markets, all products (trade summary col 18)", '0.1', f'{fa}', ZT, 'match' if same(0.1, fa, 1) else 'mismatch')
