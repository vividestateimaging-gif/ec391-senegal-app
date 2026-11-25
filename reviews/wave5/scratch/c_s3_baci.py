"""T5.1 section 3, BACI and Comtrade numbers. BACI raw zip is not on this Mac, so BACI is re-derived from data/clean
parquet files (one link short of raw). Comtrade is re-derived from data/raw/comtrade JSON. My own grouping code,
written from the chart-note definitions (HS chapters), not the project's scripts."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s3_baci')
BRAW = 'data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac)'


def chk(where, item, shown, val, dp, raw=BRAW, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 2), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def rchk(where, item, shown, got, raw=BRAW, note=''):
    ok = tuple(shown) == tuple(got)
    log(where, item, f'{shown[0]} of {shown[1]}', f'{got[0]} of {got[1]}', raw, 'match' if ok else 'mismatch', note)
    if not ok:
        print('MISMATCH', where, item, shown, got)


def group(ch):
    ch = int(ch)
    if ch == 3: return 'Fish'
    if 1 <= ch <= 24: return 'Agriculture and food'
    if ch == 27: return 'Fuels (HS 27)'
    if ch in (25, 26, 71): return 'Mining excluding fuels'
    if 28 <= ch <= 38: return 'Chemicals'
    if 39 <= ch <= 96: return 'Manufacturing'
    return 'Other'


def broad(ch):
    g = group(ch)
    return 'Fuels and mining' if g in ('Fuels (HS 27)', 'Mining excluding fuels') else g


def manuf(ch):
    """UNCTAD-style manufactures at HS2. The chart note says 28-96 except 71 and 74-81. The chart values are
    reproduced exactly only with HS 97 counted as a manufacture and HS 47 (pulp) as a commodity, which is what
    config/product_groups.csv does (and is closer to SITC). Recorded as a note-wording observation."""
    ch = int(ch)
    if ch == 97:
        return True
    if ch == 47:
        return False
    return 28 <= ch <= 96 and ch != 71 and not (74 <= ch <= 81)

hs = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
hs['ch'] = hs.hs2.astype(int)
hs['g'] = hs.ch.map(group); hs['b'] = hs.ch.map(broad)
X = hs[hs.flow == 'export']; M = hs[hs.flow == 'import']
TX = X.groupby('year').value_kusd.sum(); TM = M.groupby('year').value_kusd.sum()
YRS = list(range(2003, 2025))


def shares(df, key, tot):
    t = df.groupby(['year', key]).value_kusd.sum().unstack(fill_value=0)
    return t.div(tot, axis=0) * 100

GX = shares(X, 'g', TX); GM = shares(M, 'g', TM); BX = shares(X, 'b', TX); BM = shares(M, 'b', TM)

# ---- composition table
cols, rows = chart('s3-composition-shift-table')['data']['columns'], chart('s3-composition-shift-table')['data']['rows']
bad = []; n = 0
for r in rows:
    G = GX if r[0] == 'Exports' else GM
    key = 'Mining excluding fuels' if r[1].startswith('Mining') else r[1]
    vals = [G.loc[y, key] if key in G.columns else 0.0 for y in (2003, 2013, 2024)]
    for shown, v in zip(r[2:5], vals):
        n += 1
        if not same(shown, v, 1):
            bad.append((r[0], r[1], shown, round(v, 2)))
    n += 1
    if not same(r[5], vals[2] - vals[0], 1):
        bad.append((r[0], r[1], 'chg', r[5], round(vals[2] - vals[0], 2)))
log('s3-composition-shift-table', '14 rows x (2003, 2013, 2024, change)', f'{n} numbers', f'{n - len(bad)} match', BRAW, 'match' if not bad else 'mismatch', str(bad), n=n)
print('composition', n, bad)
# structure charts
for cid, G in [('s3-export-structure', BX), ('s3-import-structure', BM)]:
    tot = ok = 0; b = []
    for s in chart(cid)['data']['series']:
        ref = {y: G.loc[y, s['name']] if s['name'] in G.columns else 0.0 for y in G.index}
        k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 4, 0.00051)
        tot += k_n; ok += k_ok
        if k_b: b.append((s['name'], k_b[:2]))
    log(cid, 'All series points (6 groups x 22 years)', f'{tot} pts', f'{ok} match', BRAW, 'match' if ok == tot else 'mismatch', str(b)[:400], n=tot)
    print(cid, tot, ok, b[:2])
P = 's3 page / takeaways / home'
for k, v in [('Fuels and mining', 53.6), ('Agriculture and food', 17.9), ('Manufacturing', 12.9), ('Chemicals', 9.4), ('Fish', 6.2)]:
    chk(P, f'Export share 2024 {k}', v, BX.loc[2024, k], 1)
chk(P, 'Fuels and mining export share 2003', 13.0, BX.loc[2003, 'Fuels and mining'], 1)
for k, v in [('Manufacturing', 46.2), ('Fuels (HS 27)', 26.8), ('Agriculture and food', 19.1), ('Chemicals', 6.3)]:
    chk('s3 page', f'Import share 2024 {k}', v, GM.loc[2024, k], 1)
chk('s3 page', 'Import manufacturing share 2003', 44.1, GM.loc[2003, 'Manufacturing'], 1)
chk(P, 'Goods exports 2024 BACI bn', 6.8, TX[2024] / 1e6, 1)
chk(P, 'Goods imports 2024 BACI bn', 14.2, TM[2024] / 1e6, 1)
chk('s3 page', 'HS 27 share of exports 2024', 31.0, GX.loc[2024, 'Fuels (HS 27)'], 1)
chk('s3 page', 'Other mining (excl fuels) share 2024', 22.6, GX.loc[2024, 'Mining excluding fuels'], 1)
chk('s3 page', 'Chemicals + manufacturing share 2003', 41.1, GX.loc[2003, 'Chemicals'] + GX.loc[2003, 'Manufacturing'], 1)
chk('s3 page', 'Chemicals + manufacturing share 2024', 22.3, GX.loc[2024, 'Chemicals'] + GX.loc[2024, 'Manufacturing'], 1)
chk('s3 page', 'Fish share 2003', 25.8, GX.loc[2003, 'Fish'], 1)
chk('s3 page', 'Chemicals share 2003 -> 2024', 21.4, GX.loc[2003, 'Chemicals'], 1)
prim = lambda y: 100 - 100 * X[(X.year == y) & X.ch.map(manuf)].value_kusd.sum() / TX[y]
chk(P, 'Primary commodities share 2003', 59.4, prim(2003), 1)
chk(P, 'Primary commodities share 2024', 79.6, prim(2024), 1)
chk(P, 'Manufactures share 2003', 40.6, 100 - prim(2003), 1)
chk(P, 'Manufactures share 2024', 20.4, 100 - prim(2024), 1)

# ---- top HS4 tables
for cid, D, T, top_sh, items in [('s3-top-exports', X, TX, 67.0, {'2710': 17.2, '2709': 13.5, '7108': 12.0}),
                                 ('s3-top-imports', M, TM, 40.3, {'2710': 18.4, '2709': 5.4, '1006': 3.9})]:
    h4 = D.groupby(['year', 'hs4']).value_kusd.sum().unstack(fill_value=0)
    sh = h4.div(T, axis=0) * 100
    top = h4.loc[2024].sort_values(ascending=False).head(10)
    rows = chart(cid)['data']['rows']
    bad = []; n = 0
    if [r[0] for r in rows] != list(top.index):
        bad.append(('order', [r[0] for r in rows], list(top.index)))
    for r in rows:
        code = r[0]
        for shown, v, dp in [(r[3], h4.loc[2024, code] / 1e3, 1), (r[4], sh.loc[2003, code], 2), (r[5], sh.loc[2013, code], 2), (r[6], sh.loc[2024, code], 2)]:
            n += 1
            if not same(shown, v, dp):
                bad.append((code, shown, round(v, 3)))
    log(cid, '10 rows x (2024 value, shares 2003, 2013, 2024) and order', f'{n} numbers', f'{n - len(bad)} match', BRAW, 'match' if not bad else 'mismatch', str(bad), n=n)
    print(cid, n, bad)
    chk('s3 page', f'{cid}: top ten HS4 share 2024', top_sh, 100 * top.sum() / T[2024], 1)
    for code, v in items.items():
        chk(P, f'{cid}: HS {code} share 2024', v, sh.loc[2024, code], 1)
    if cid == 's3-top-exports':
        for y, code, v in [(2003, '2809', 11.0), (2013, '7108', 15.2)]:
            lc = sh.loc[y].idxmax()
            log('s3 page / s3-top-exports note', f'Largest heading {y}', f'HS {code} {v}%', f'HS {lc} {sh.loc[y, lc]:.2f}%', BRAW, 'match' if lc == code and same(v, sh.loc[y, lc], 1) else 'mismatch', n=2)

# ---- partners
PX = X.groupby(['year', 'partner_iso3']).value_kusd.sum().unstack(fill_value=0)
PM = M.groupby(['year', 'partner_iso3']).value_kusd.sum().unstack(fill_value=0)
SX = PX.div(TX, axis=0) * 100; SM = PM.div(TM, axis=0) * 100
t24 = SX.loc[2024].sort_values(ascending=False)
chk('s3 page', 'Top ten destinations share 2024', 73.3, t24.head(10).sum(), 1)
for iso, v in [('MLI', 19.2), ('CHN', 15.0), ('IND', 9.9), ('CHE', 8.8), ('ESP', 4.3)]:
    chk(P, f'Export share 2024 {iso}', v, SX.loc[2024, iso], 1)
log('s3 page', 'Top five destinations 2024 in order', 'MLI, CHN, IND, CHE, ESP', ', '.join(t24.head(5).index), BRAW, 'match' if list(t24.head(5).index) == ['MLI', 'CHN', 'IND', 'CHE', 'ESP'] else 'mismatch')
topyrs = [y for y in YRS if SX.loc[y].idxmax() == 'MLI']
log('s3 page', 'Years Mali was top destination 2003-2024', '20 of 22', f'{len(topyrs)} of 22', BRAW, 'match' if len(topyrs) == 20 else 'mismatch', str(sorted(set(YRS) - set(topyrs))))
for iso, y, v in [('CHN', 2003, 1.5), ('MLI', 2003, 10.3), ('IND', 2003, 12.9)]:
    chk('s3 page', f'Export share {y} {iso}', v, SX.loc[y, iso], 1)
tm24 = SM.loc[2024].sort_values(ascending=False)
chk('s3 page', 'Top ten sources share 2024', 59.9, tm24.head(10).sum(), 1)
for iso, v in [('CHN', 17.7), ('FRA', 9.1), ('RUS', 6.7), ('IND', 4.9), ('BEL', 4.6)]:
    chk('s3 page', f'Import share 2024 {iso}', v, SM.loc[2024, iso], 1)
log('s3 page', 'Top five sources 2024 in order', 'CHN, FRA, RUS, IND, BEL', ', '.join(tm24.head(5).index), BRAW, 'match' if list(tm24.head(5).index) == ['CHN', 'FRA', 'RUS', 'IND', 'BEL'] else 'mismatch')
# chart bars for BACI 2024 and 2013
for cid, S in [('s3-export-partners', SX), ('s3-import-partners', SM)]:
    ss = chart(cid)['data']['series']
    bad = []; n = 0
    for s in ss[:2]:
        y = int(s['name'][-4:])
        for iso, v in zip(s['x_iso3'], s['y']):
            n += 1
            ref = S.loc[y, iso] if iso in S.columns else 0.0
            if abs(round(ref, 4) - v) > 0.00051:
                bad.append((y, iso, v, round(ref, 4)))
    log(cid, 'BACI 2024 and 2013 bars (2 x 10)', f'{n} pts', f'{n - len(bad)} match', BRAW, 'match' if not bad else 'mismatch', str(bad), n=n)
    print(cid, n, bad)
# partner-shares series
tot = ok = 0; bad = []
for s in chart('s3-partner-shares')['data']['series']:
    ref = {y: SX.loc[y, s['iso3']] for y in SX.index}
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 4, 0.00051)
    tot += k_n; ok += k_ok
    if k_b: bad.append((s['iso3'], k_b[:2]))
log('s3-partner-shares', '6 partners x 22 years', f'{tot} pts', f'{ok} match', BRAW, 'match' if ok == tot else 'mismatch', str(bad), n=tot)
print('partner-shares', tot, ok, bad)
# product mix by partner (sub-groups by HS chapter ranges, as named in the chart note)
def sub(ch):
    ch = int(ch)
    if ch == 27: return 'fuels'
    if ch == 25: return 'salt'
    if 6 <= ch <= 14: return 'veg'
    if ch in (28, 29): return 'chem'
    if ch == 71: return 'gold'
    if ch == 3: return 'fish'
    if 16 <= ch <= 24: return 'proc'
    if ch in (84, 85): return 'mach'
    if 50 <= ch <= 63: return 'tex'
    return 'other'
X24 = X[X.year == 2024].copy(); X24['s'] = X24.ch.map(sub)
M24 = M[M.year == 2024].copy(); M24['s'] = M24.ch.map(sub)
mix = []
for df, iso, sg, v in [(X24, 'MLI', 'fuels', 61), (X24, 'MLI', 'salt', 12), (X24, 'CHN', 'fuels', 57), (X24, 'CHN', 'veg', 30), (X24, 'IND', 'chem', 67), (X24, 'IND', 'veg', 12),
                       (X24, 'CHE', 'gold', 93), (X24, 'CHE', 'veg', 3), (X24, 'ESP', 'fuels', 35), (X24, 'ESP', 'fish', 23), (X24, 'USA', 'fuels', 27), (X24, 'USA', 'proc', 21),
                       (M24, 'CHN', 'mach', 23), (M24, 'CHN', 'tex', 14), (M24, 'RUS', 'fuels', 86), (M24, 'BEL', 'fuels', 69), (M24, 'NGA', 'fuels', 94)]:
    d = df[df.partner_iso3 == iso]
    val = 100 * d[d.s == sg].value_kusd.sum() / d.value_kusd.sum()
    chk('s3 page / s3-export-partners note / s3-import-partners', f"{'exports to' if df is X24 else 'imports from'} {iso}: {sg} share 2024", v, val, 0)

# ---- blocs (membership as in the data years; Mauritania out of ECOWAS since 2000)
WAEMU = {'BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO'}
ECO = WAEMU | {'CPV', 'GMB', 'GHA', 'GIN', 'LBR', 'NGA', 'SLE'}
def bloc(iso):
    return 'w' if iso in WAEMU else 'e' if iso in ECO else 's' if iso in SSA else 'r'
bx = X.assign(k=X.partner_iso3.map(bloc)).groupby(['year', 'k']).value_kusd.sum().unstack(fill_value=0).div(TX, axis=0) * 100
bm = M.assign(k=M.partner_iso3.map(bloc)).groupby(['year', 'k']).value_kusd.sum().unstack(fill_value=0).div(TM, axis=0) * 100
tot = ok = 0; bad = []
for s, k in zip(chart('s3-export-destinations-blocs')['data']['series'], ['w', 'e', 's', 'r']):
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], {y: bx.loc[y, k] for y in bx.index}, 4, 0.00051)
    tot += k_n; ok += k_ok
    if k_b: bad.append((k, k_b[:2]))
log('s3-export-destinations-blocs', '4 bloc series x 22 years', f'{tot} pts', f'{ok} match', BRAW, 'match' if ok == tot else 'mismatch', str(bad), n=tot)
print('blocs', tot, ok, bad)
chk(P, 'WAEMU share of exports 2024', 25.9, bx.loc[2024, 'w'], 1)
chk(P, 'ECOWAS share of exports 2024', 33.3, bx.loc[2024, 'w'] + bx.loc[2024, 'e'], 1)
chk('s3 page', 'ECOWAS share of exports 2003', 33.7, bx.loc[2003, 'w'] + bx.loc[2003, 'e'], 1)
chk(P, 'ECOWAS share of imports 2024', 5.5, bm.loc[2024, 'w'] + bm.loc[2024, 'e'], 1)

# ---- HHI and ranks from bilateral totals
bt = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
BT = 'data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac)'


def hhi_table(year, side):
    d = bt[bt.year == year]
    me, other = ('exporter_iso3', 'importer_iso3') if side == 'x' else ('importer_iso3', 'exporter_iso3')
    g = d.groupby([me, other]).value_kusd.sum()
    tot = g.groupby(level=0).sum()
    sh = g / tot.reindex(g.index.get_level_values(0)).values
    h = (sh ** 2).groupby(level=0).sum()
    top = sh.groupby(level=0).apply(lambda s: s.droplevel(0).sort_values(ascending=False).head(2))
    cnt = (g > 0).groupby(level=0).sum()
    out = pd.DataFrame({'iso3': h.index, 'value': h.values})
    out = out[out.iso3.isin(WB_ECON)]
    return out, top, cnt, tot

HHI_NOTE = ('N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories '
            '(Anguilla, Cook Islands, Montserrat, Niue). The chart note says non-WB codes are dropped, which gives N = 208. '
            "Senegal's own rank numbers are the same either way.")
res = {}
for y in YRS:
    res[y] = {'x': hhi_table(y, 'x'), 'm': hhi_table(y, 'm')}
hx = {y: float(res[y]['x'][0].set_index('iso3').value['SEN']) for y in YRS}
hm = {y: float(res[y]['m'][0].set_index('iso3').value['SEN']) for y in YRS}
chk(P, 'Export HHI 2024', 0.087, hx[2024], 3, BT)
chk('s3 page', 'Effective partners 1/HHI exports 2024', 11.5, 1 / hx[2024], 1, BT)
g, r = ranks(res[2024]['x'][0], 'SEN', higher_is_better=False)
rchk(P, 'Export HHI 2024 global rank (1 = most diversified)', (62, 212), g, BT, HHI_NOTE)
rchk(P, 'Export HHI 2024 SSA rank', (8, 48), r, BT)
chk('s3 page / note', 'Median export HHI 2024 of ranked economies', 0.127, float(np.median(res[2024]['x'][0].value)), 3, BT, HHI_NOTE + ' With the 4 territories: 0.1266.')
chk('s3 page', 'Export HHI 2013', 0.056, hx[2013], 3, BT)
rchk('s3 page', 'Export HHI 2013 global rank', (21, 212), ranks(res[2013]['x'][0], 'SEN', False)[0], BT, HHI_NOTE)
pk = max(hx, key=hx.get); lo = min(hx, key=hx.get)
log('s3 page / s3-concentration-table note', 'Export HHI peak / low', '0.105 in 2022 / 0.055 in 2015', f'{hx[pk]:.3f} in {pk} / {hx[lo]:.3f} in {lo}', BT, 'match' if pk == 2022 and lo == 2015 and same(0.105, hx[pk], 3) and same(0.055, hx[lo], 3) else 'mismatch', n=4)
chk('s3 page', 'Export HHI 2023', 0.093, hx[2023], 3, BT)
g, r = ranks(res[2023]['x'][0], 'SEN', False)
rchk('s3 page / notes', 'Export HHI 2023 global rank', (78, 212), g, BT, HHI_NOTE)
rchk('s3 page / notes', 'Export HHI 2023 SSA rank', (13, 48), r, BT)
chk(P, 'Import HHI 2024', 0.060, hm[2024], 3, BT)
chk('s3 page', 'Effective suppliers 1/HHI imports 2024', 16.7, 1 / hm[2024], 1, BT)
g, r = ranks(res[2024]['m'][0], 'SEN', False)
rchk(P, 'Import HHI 2024 global rank', (19, 212), g, BT, HHI_NOTE)
rchk(P, 'Import HHI 2024 SSA rank', (1, 48), r, BT)
# concentration table rows
rows = chart('s3-concentration-table')['data']['rows']
bad = []; n = 0
for row in rows[:4]:
    iso = row[1]
    ox, tx_, cx, _ = res[2024]['x']; om, tm_, cm, _ = res[2024]['m']
    hX = float(ox.set_index('iso3').value[iso]); hM = float(om.set_index('iso3').value[iso])
    tX = tx_[iso]; tM = tm_[iso]
    gX, rX = ranks(ox, iso, False); gM, rM = ranks(om, iso, False)
    checks = [(row[3], hX, 3), (row[5], 100 * tX.iloc[0], 1), (row[6], 100 * tX.iloc[:2].sum(), 1), (row[7], int(cx[iso]), 0),
              (row[10], hM, 3), (row[12], 100 * tM.iloc[0], 1), (row[13], int(cm[iso]), 0)]
    for shown, v, dp in checks:
        n += 1
        if not same(shown, v, dp):
            bad.append((iso, shown, round(v, 4)))
    for shown, got in [(row[8], gX), (row[9], rX), (row[14], gM), (row[15], rM)]:
        n += 1
        if tuple(int(t) for t in shown.split(' of ')) != tuple(got):
            bad.append((iso, shown, got))
    nm = {'MLI': 'Mali', 'CHN': 'China', 'CHE': 'Switzerland', 'UGA': 'Uganda', 'CIV': "Cote d'Ivoire"}
    if nm.get(tX.index[0], tX.index[0]) != row[4] or nm.get(tM.index[0], tM.index[0]) != row[11]:
        bad.append((iso, 'top partner', row[4], tX.index[0], row[11], tM.index[0]))
chk('s3-concentration-table', 'Median import HHI 2024', 0.128, float(np.median(res[2024]['m'][0].value)), 3, BT, HHI_NOTE + ' With the 4 territories: 0.1285.')
log('s3-concentration-table (+ page)', '4 economies x (HHI, top partner, top1, top2, counts, ranks)', f'{n} numbers', f'{n - len(bad)} match', BT, 'match' if not bad else 'mismatch', HHI_NOTE + ' Differences: ' + str(bad), n=n)
print('concentration', n, bad)
# HHI series
for cid, side in [('s3-partner-hhi-exports', 'x'), ('s3-partner-hhi-imports', 'm')]:
    tot = ok = 0; b = []
    for s in chart(cid)['data']['series']:
        ref = {y: float(res[y][side][0].set_index('iso3').value.get(s['iso3'], np.nan)) for y in YRS}
        k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 4, 0.00051)
        tot += k_n; ok += k_ok
        if k_b: b.append((s['iso3'], k_b[:2]))
    log(cid, '4 series x 22 years', f'{tot} pts', f'{ok} match', BT, 'match' if ok == tot else 'mismatch', str(b), n=tot)
    print(cid, tot, ok, b)
mx = bt[bt.exporter_iso3 == 'MLI'].groupby('year').value_kusd.sum()
chk('s3 page / notes', "Mali 2024 BACI exports as % of 2023", 14, 100 * mx[2024] / mx[2023], 0, BT)

# ---- manufactures share for peers (trade_world_hs2)
wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet'))
wh = wh[~wh.is_world_total]
wh['ch'] = wh.hs2.astype(int)
def mshare(iso, y):
    d = wh[(wh.exporter_iso3 == iso) & (wh.year == y)]
    return 100 * d[d.ch.map(manuf)].export_value_kusd.sum() / d.export_value_kusd.sum()
tot = ok = 0; b = []
for s in chart('s3-commodity-shift')['data']['series']:
    if s['iso3'] == 'SEN':
        ref = {y: 100 - prim(y) for y in YRS}
    else:
        ref = {y: mshare(s['iso3'], y) for y in YRS}
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 4, 0.00051)
    tot += k_n; ok += k_ok
    if k_b: b.append((s['iso3'], k_b[:2]))
log('s3-commodity-shift', '4 series x 22 years', f'{tot} pts', f'{ok} match', 'data/clean/trade_world_hs2.parquet + trade_sen_hs6.parquet', 'match' if ok == tot else 'mismatch', str(b), n=tot)
print('commodity-shift', tot, ok, b)
for iso, v in [('CIV', 18.7), ('GHA', 6.1), ('MLI', 19.3)]:
    chk('s3 page', f'Manufactures share 2024 {iso}', v, mshare(iso, 2024), 1, 'data/clean/trade_world_hs2.parquet')
chk('s3 page', 'Mali manufactures share 2003', 95.3, mshare('MLI', 2003), 1, 'data/clean/trade_world_hs2.parquet')
d = wh[(wh.exporter_iso3 == 'MLI')]
for y, ch, v in [(2003, 52, 84.1), (2003, 71, 0.7), (2024, 71, 55.8)]:
    dd = d[d.year == y]
    chk('s3 page / s3-commodity-shift note', f'Mali HS {ch} share {y}', v, 100 * dd[dd.ch == ch].export_value_kusd.sum() / dd.export_value_kusd.sum(), 1, 'data/clean/trade_world_hs2.parquet')
chk('s3 page', 'Mali recorded exports 2003 bn', 0.20, d[d.year == 2003].export_value_kusd.sum() / 1e6, 2, 'data/clean/trade_world_hs2.parquet')

# ---- fuels (BACI)
fx = X[X.ch == 27]
chk('s3 page', 'Fuel share of exports 2003', 8.2, 100 * fx[fx.year == 2003].value_kusd.sum() / TX[2003], 1)
chk('s3 page', 'Fuel share of exports 2023', 18.7, 100 * fx[fx.year == 2023].value_kusd.sum() / TX[2023], 1)
chk('s3 page', 'HS 2710 share of fuel exports 2023', 96.9, 100 * fx[(fx.year == 2023) & (fx.hs4 == '2710')].value_kusd.sum() / fx[fx.year == 2023].value_kusd.sum(), 1)
chk('s3 page', 'Crude exports 2024 bn', 0.92, X[(X.year == 2024) & (X.hs4 == '2709')].value_kusd.sum() / 1e6, 2)
fs = chart('s3-fuel-export-share')['data']['series']
for s, mask in [(fs[0], X.ch == 27), (fs[1], X.hs4 == '2709')]:
    ref = (X[mask].groupby('year').value_kusd.sum() / TX * 100).fillna(0).to_dict()
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], ref, 3, 0.00051)
    log('s3-fuel-export-share', s['name'], f'{k_n} pts', f'{k_ok} match', BRAW, 'match' if k_n == k_ok else 'mismatch', str(k_b[:3]), n=k_n)
    print('fuel-share', s['name'], k_n, k_ok, k_b[:3])

# ---- BACI series in s3-baci-vs-wdi and the gaps
bv = chart('s3-baci-vs-wdi')['data']['series']
for s, T in [(bv[0], TM), (bv[3], TX)]:
    k_n, k_ok, k_b = cmp_series(s['x'], s['y'], (T / 1e6).to_dict(), 4, 0.00051)
    log('s3-baci-vs-wdi', s['name'], f'{k_n} pts', f'{k_ok} match', BRAW, 'match' if k_n == k_ok else 'mismatch', str(k_b[:3]), n=k_n)
gm_ = wb('BM.GSR.MRCH.CD'); gx_ = wb('BX.GSR.MRCH.CD')
gapm = {y: 100 * (TM[y] * 1e3 / at(gm_, 'SEN', y) - 1) for y in range(2003, 2024)}
gapx = {y: 100 * (TX[y] * 1e3 / at(gx_, 'SEN', y) - 1) for y in range(2003, 2024)}
for lab, gp, lo_, hi_, md in [('imports', gapm, 30.8, 56.1, 39.8), ('exports', gapx, -16.9, 26.8, 6.2)]:
    v = list(gp.values())
    ok_ = same(lo_, min(v), 1) and same(hi_, max(v), 1) and same(md, float(np.median(v)), 1)
    log('s3 page / s3-baci-vs-wdi note', f'BACI vs WDI BoP {lab} gap 2003-2023 min, max, median %', f'{lo_}, {hi_}, {md}', f'{min(v):.2f}, {max(v):.2f}, {np.median(v):.2f}', BRAW + ' + WDI BoP raw', 'match' if ok_ else 'mismatch', n=3)
tm_w = wb('TM.VAL.MRCH.CD.WT')
chk('s3 page', 'BACI imports 2024 vs Senegal customs (WDI TM), % higher', 24.4, 100 * (TM[2024] * 1e3 / at(tm_w, 'SEN', 2024) - 1), 1, BRAW + ' + WDI TM.VAL.MRCH.CD.WT')
pt = pd.read_csv(os.path.join(CLEAN, 'trade_peers_totals.csv'), keep_default_na=False)
for iso, md in [('CIV', 22.2), ('GHA', 11.2), ('MLI', 34.2)]:
    imp = bt[bt.importer_iso3 == iso].groupby('year').value_kusd.sum()
    gaps = [100 * (imp[y] * 1e3 / at(gm_, iso, y) - 1) for y in imp.index if 2003 <= y <= 2024 and at(gm_, iso, y)]
    gaps23 = [100 * (imp[y] * 1e3 / at(gm_, iso, y) - 1) for y in imp.index if 2003 <= y <= 2023 and at(gm_, iso, y)]
    m_all, m_23 = float(np.median(gaps)), float(np.median(gaps23))
    ok_ = same(md, m_all, 1) or same(md, m_23, 1)
    log('s3 page / s3-baci-vs-wdi note', f'{iso} median BACI vs BoP import gap %', md, f'{m_all:.2f} (2003-2024) / {m_23:.2f} (2003-2023)', BT + ' + WDI BoP raw', 'match' if ok_ else 'mismatch')
    if not ok_:
        print('MISMATCH peer gap', iso, md, m_all, m_23)

# ---- Comtrade (raw JSON)
CT = os.path.join(RAW, 'comtrade')
def ct(fn):
    return json.load(open(os.path.join(CT, fn)))['data']
def ctot(year, flow):
    for r in ct(f'T1.2_comtrade_preview_SEN_{year}_TOTAL.json'):
        if r['flowCode'] == flow and r['partnerCode'] == 0 and r['cmdCode'] == 'TOTAL':
            return r['primaryValue']
ag = {}
for y in (2024, 2025):
    rows_ = [r for r in ct(f'T1.2_comtrade_preview_SEN_{y}_AG2.json') if r['flowCode'] == 'X' and r['partnerCode'] == 0 and r['aggrLevel'] == 2]
    d = pd.DataFrame([(int(r['cmdCode']), r['primaryValue']) for r in rows_], columns=['ch', 'v'])
    d['b'] = d.ch.map(broad)
    ag[y] = d
    print('comtrade AG2', y, 'sum chapters', d.v.sum() / 1e9, 'TOTAL file', ctot(y, 'X') / 1e9)
CF = 'data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json'
chk('s3 page', 'Comtrade total exports 2025 bn', 10.0, ctot(2025, 'X') / 1e9, 1, CF)
def ctshare(y, key):
    d = ag[y]
    return 100 * d[d.b == key].v.sum() / ctot(y, 'X')
def ctshare_ch(y, ch):
    d = ag[y]
    return 100 * d[d.ch == ch].v.sum() / ctot(y, 'X')
chk('s3 page', 'Comtrade fuels and mining share 2025', 66.1, ctshare(2025, 'Fuels and mining'), 1, CF)
chk('s3 page', 'Comtrade fuels and mining share 2024', 57.4, ctshare(2024, 'Fuels and mining'), 1, CF)
chk(P, 'Comtrade fuels (HS 27) share 2025', 43.2, ctshare_ch(2025, 27), 1, CF)
s25 = chart('s3-structure-2025-comtrade')['data']['series']
bad = []; n = 0
for s, src in zip(s25, ['baci', 2024, 2025]):
    for k, v in zip(s['x'], s['y']):
        ref = BX.loc[2024, k] if src == 'baci' else ctshare(src, k)
        n += 1
        if abs(round(ref, 4) - v) > 0.00051:
            bad.append((src, k, v, round(ref, 4)))
log('s3-structure-2025-comtrade', '3 series x 6 groups', f'{n} pts', f'{n - len(bad)} match', CF + ' + ' + BRAW, 'match' if not bad else 'mismatch', str(bad), n=n)
print('structure-2025', n, bad)
diffs = {k: abs(BX.loc[2024, k] - ctshare(2024, k)) for k in BX.columns}
mk = max(diffs, key=diffs.get)
log('s3 page', 'Largest BACI vs Comtrade 2024 broad-group gap', '3.8 points, fuels and mining', f'{diffs[mk]:.2f}, {mk}', CF + ' + ' + BRAW, 'match' if mk == 'Fuels and mining' and same(3.8, diffs[mk], 1) else 'mismatch', n=2)
# fuels by HS4 from the HS2709-2711 files
fuel = {}
for y in (2023, 2024, 2025):
    for r in ct(f'T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json'):
        if r['partnerCode'] == 0 and r['flowCode'] == 'X':
            fuel[(y, r['cmdCode'])] = (r['primaryValue'], r['netWgt'])
fc = chart('s3-fuel-exports-comtrade')['data']['series']
bad = []; n = 0
for s, code in zip(fc, ['2709', '2710', '2711']):
    for x, v in zip(s['x'], s['y']):
        n += 1
        ref = fuel.get((int(x), code), (0, 0))[0] / 1e9
        if abs(round(ref, 4) - v) > 0.00051:
            bad.append((code, x, v, round(ref, 4)))
log('s3-fuel-exports-comtrade', '3 HS4 x 3 years', f'{n} pts', f'{n - len(bad)} match', 'data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json', 'match' if not bad else 'mismatch', str(bad), n=n)
print('fuel-comtrade', n, bad)
chk('s3 page', 'Comtrade crude 2025 bn', 2.63, fuel[(2025, '2709')][0] / 1e9, 2, 'data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json')
chk('s3 page', 'Comtrade crude share 2025 %', 26.4, 100 * fuel[(2025, '2709')][0] / ctot(2025, 'X'), 1, CF)
chk('s3 page', 'Comtrade HS 2711 exports 2025 bn', 0.21, fuel[(2025, '2711')][0] / 1e9, 2, CF)
chk('s3 page', 'Comtrade HS 2710 exports 2025 bn', 1.46, fuel[(2025, '2710')][0] / 1e9, 2, CF)
chk('s3 page', 'Comtrade crude tonnes 2025 (million)', 5.12, fuel[(2025, '2709')][1] / 1e9, 2, CF, note='netWgt kg / 1e9')
log('s3 page (wording)', 'HS 2711 "appearing for the first time" in 2025', 'first time 2025', f"2023 {fuel.get((2023, '2711'), (0,))[0]/1e6:.1f}m, 2024 {fuel.get((2024, '2711'), (0,))[0]/1e6:.1f}m", CF, 'match', 'number correct; wording: small HS 2711 exports also in 2023 and 2024 (see report observations)')
for s, mode in [(fs[2], 'fuel'), (fs[3], 'crude')]:
    bad = []; n = 0
    for x, v in zip(s['x'], s['y']):
        y = int(x)
        ref = ctshare_ch(y, 27) if mode == 'fuel' else 100 * fuel[(y, '2709')][0] / ctot(y, 'X')
        n += 1
        if abs(round(ref, 3) - v) > 0.0006:
            bad.append((y, v, round(ref, 3)))
    log('s3-fuel-export-share', s['name'], f'{n} pts', f'{n - len(bad)} match', CF, 'match' if not bad else 'mismatch', str(bad), n=n)
    print('fuel-share comtrade', mode, n, bad)
# partner shares in Comtrade 2024
for flow, cid in [('X', 's3-export-partners'), ('M', 's3-import-partners')]:
    rows_ = ct(f'T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_{flow}.json')
    w = [r for r in rows_ if r['partnerCode'] == 0][0]['primaryValue']
    byp = {r['partnerISO']: r['primaryValue'] for r in rows_ if r['partnerCode'] != 0}
    s = chart(cid)['data']['series'][2]
    bad = []; n = 0
    for iso, v in zip(s['x_iso3'], s['y']):
        n += 1
        ref = 100 * byp.get(iso, 0) / w
        if abs(round(ref, 4) - v) > 0.00051:
            bad.append((iso, v, round(ref, 4)))
    log(cid, "Senegal's own report 2024 bars (10)", f'{n} pts', f'{n - len(bad)} match', f'data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_{flow}.json', 'match' if not bad else 'mismatch', str(bad), n=n)
    print(cid, 'comtrade', n, bad)
    if flow == 'X':
        bunk = [r for r in rows_ if 'unker' in (r.get('partnerDesc') or '')]
        bv_ = sum(r['primaryValue'] for r in bunk)
        chk('s3 page / s3-export-partners note', 'Bunkers share of exports 2024 (Comtrade)', 5.7, 100 * bv_ / w, 1, 'data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json', note=str([r['partnerDesc'] for r in bunk]))
    else:
        chk('s3 page', 'China share of imports, Comtrade 2024', 11.8, 100 * byp['CHN'] / w, 1, 'data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json')
        chk('s3 page', 'China imports Comtrade 2024 bn', 1.35, byp['CHN'] / 1e9, 2, 'data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json')
        chk('s3 page', 'China imports BACI 2024 bn', 2.51, PM.loc[2024, 'CHN'] / 1e6, 2)
        gap = TM[2024] * 1e3 - w
        chk('s3 page', 'Total gap BACI minus Senegal report 2024 bn', 2.78, gap / 1e9, 2, BRAW + ' + Comtrade')
        chk('s3 page', 'China piece of the gap bn', 1.16, (PM.loc[2024, 'CHN'] * 1e3 - byp['CHN']) / 1e9, 2)
        chk('s3 page', 'China piece of the gap %', 42, 100 * (PM.loc[2024, 'CHN'] * 1e3 - byp['CHN']) / gap, 0)
        chk('s3 page (note on data)', 'Senegal customs imports 2024 (Comtrade) bn', 11.4, w / 1e9, 1, 'data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json')
