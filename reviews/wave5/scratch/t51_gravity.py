"""T5.1 gravity: re-estimate every number in the six gravity charts with my own code. Trade from the clean BACI
bilateral totals (raw zip not on Mac), coordinates from the raw World Bank country JSON, GDP from the raw WDI CSV.
Read-only on the project."""
import json, os, sys, math
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('gravity')
BT = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
meta = json.load(open(os.path.join(RAW, 'worldbank/T1.2_wb_country_metadata.json')))[1]
coord = {r['id']: (float(r['latitude']), float(r['longitude'])) for r in meta if r.get('latitude') not in (None, '') and r.get('longitude') not in (None, '')}
gdp = wb('NY.GDP.MKTP.CD')
G = gdp.pivot_table(index='iso3', columns='year', values='value')
R_ = 'data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldbank/T1.2_wb_country_metadata.json + WDI NY.GDP.MKTP.CD'
BORDER = {'MRT', 'MLI', 'GIN', 'GNB', 'GMB'}
ECOWAS = {'BEN', 'BFA', 'CPV', 'CIV', 'GMB', 'GHA', 'GIN', 'GNB', 'LBR', 'MLI', 'NER', 'NGA', 'SLE', 'TGO', 'SEN'}
WAEMU = {'BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO', 'SEN'}


def hav(a, b):
    (la1, lo1), (la2, lo2) = coord[a], coord[b]
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def panel(exp_iso):
    imp_by_year = BT[BT.year.between(2003, 2024)].groupby('year').importer_iso3.unique()
    flows = BT[(BT.exporter_iso3 == exp_iso) & BT.year.between(2003, 2024)].groupby(['year', 'importer_iso3']).value_kusd.sum()
    rows = []
    dropped_val = 0.0; tot_val = 0.0
    for y, imps in imp_by_year.items():
        for p in imps:
            if p == exp_iso or not isinstance(p, str):
                continue
            v = float(flows.get((y, p), 0.0))
            tot_val += v
            g = G.loc[p, y] if p in G.index and y in G.columns else np.nan
            if p not in coord or pd.isna(g):
                dropped_val += v
                continue
            rows.append((p, y, v, g))
    d = pd.DataFrame(rows, columns=['p', 'year', 'x', 'gdp'])
    d['dist'] = d.p.map(lambda p: hav(exp_iso, p))
    d['lgdp'] = np.log(d.gdp); d['ldist'] = np.log(d.dist)
    d['border'] = d.p.isin(BORDER).astype(int); d['france'] = (d.p == 'FRA').astype(int)
    d['ecowas'] = d.p.isin(ECOWAS).astype(int); d['waemu'] = d.p.isin(WAEMU).astype(int)
    return d, dropped_val, tot_val

d, dv, tv = panel('SEN')
pos = d[d.x > 0].copy(); pos['ly'] = np.log(pos.x)
print('partners', d.p.nunique(), 'partner-years', len(d), 'zeros', int((d.x == 0).sum()), 'positive', len(pos), 'positive partners', pos.p.nunique(), 'dropped share %', 100 * dv / tv)
log('gravity notes', 'Sample: 201 partners, 4362 partner-years, 907 zeros (21%), 3455 positive, 193 OLS partners; dropped 0.19% of exports',
    '201; 4362; 907; 21%; 3455; 193; 0.19%', f"{d.p.nunique()}; {len(d)}; {int((d.x == 0).sum())}; {100 * (d.x == 0).mean():.1f}%; {len(pos)}; {pos.p.nunique()}; {100 * dv / tv:.2f}%", R_,
    'match' if (d.p.nunique(), len(d), int((d.x == 0).sum()), len(pos), pos.p.nunique()) == (201, 4362, 907, 3455, 193) and round(100 * dv / tv, 2) == 0.19 else 'mismatch', n=7)
core = smf.ols('ly ~ lgdp + ldist + C(year)', data=pos).fit(cov_type='cluster', cov_kwds={'groups': pos.p})
full = smf.ols('ly ~ lgdp + ldist + border + france + ecowas + waemu + C(year)', data=pos).fit(cov_type='cluster', cov_kwds={'groups': pos.p})
full_hc1 = smf.ols('ly ~ lgdp + ldist + border + france + ecowas + waemu + C(year)', data=pos).fit(cov_type='HC1')
dd = d.copy(); dd['xm'] = dd.x / 1e3
pp = smf.glm('xm ~ lgdp + ldist + border + france + ecowas + waemu + C(year)', data=dd, family=sm.families.Poisson()).fit(cov_type='cluster', cov_kwds={'groups': dd.p})
pp_hc1 = smf.glm('xm ~ lgdp + ldist + border + france + ecowas + waemu + C(year)', data=dd, family=sm.families.Poisson()).fit(cov_type='HC1')
stars = lambda pv: '***' if pv < 0.01 else '**' if pv < 0.05 else '*' if pv < 0.1 else ''
cell = lambda m, k, se_m=None: f"{m.params[k]:.2f} ({(se_m or m).bse[k]:.2f}){stars((se_m or m).pvalues[k])}"
rows = chart('gravity-coefficients')['data']['rows']
want = {
    0: [cell(core, 'lgdp'), cell(full, 'lgdp'), cell(pp, 'lgdp')],
    1: [cell(core, 'ldist'), cell(full, 'ldist'), cell(pp, 'ldist')],
    2: ['', cell(full, 'border'), cell(pp, 'border')],
    3: ['', cell(full, 'france', full_hc1), cell(pp, 'france', pp_hc1)],
    4: ['', cell(full, 'ecowas'), cell(pp, 'ecowas')],
    5: ['', cell(full, 'waemu'), cell(pp, 'waemu')],
}
r2pp = float(np.corrcoef(pp.fittedvalues, dd.xm)[0, 1] ** 2)
want[7] = [str(int(core.nobs)), str(int(full.nobs)), str(int(pp.nobs))]
want[9] = [f'{core.rsquared:.2f}', f'{full.rsquared:.2f}', f'{r2pp:.2f}']
bad = []; n = 0
for i, w in want.items():
    for j, val in enumerate(w):
        n += 1
        if rows[i][1 + j] != val:
            bad.append((rows[i][0][:25], j, rows[i][1 + j], val))
log('gravity-coefficients', 'Table cells: coefficients, SEs, stars, N, R2 (OLS clustered by partner, France HC1, PPML)', f'{n} cells', f'{n - len(bad)} match', R_, 'match' if not bad else 'mismatch', str(bad), n=n * 2)
print('coef table bad', bad)
print('core', core.params[['lgdp', 'ldist']].round(3).to_dict(), 'full', full.params[['lgdp', 'ldist', 'border', 'france', 'ecowas', 'waemu']].round(3).to_dict(), 'ppml', pp.params[['lgdp', 'ldist', 'border', 'france', 'ecowas', 'waemu']].round(3).to_dict())
# plain-English numbers
pe = [(f'{100 * (1.1 ** full.params["lgdp"] - 1):.1f}', '8.2'), (f'{100 * (1 - 1.1 ** full.params["ldist"]):.1f}', '10.5'), (f'{100 * (1 - 2 ** full.params["ldist"]):.0f}', '55'),
      (f'{math.exp(full.params["border"]):.2f}', '9.47'), (f'{math.exp(full.params["france"]):.2f}', '10.00'), (f'{math.exp(full.params["ecowas"]):.2f}', '13.71'),
      (f'{math.exp(full.params["waemu"]):.2f}', '4.94'), (f'{math.exp(full.params["ecowas"] + full.params["waemu"]):.1f}', '67.7'),
      (f'{math.exp(pp.params["border"]):.0f}', '12'), (f'{math.exp(pp.params["waemu"]):.0f}', '5'), (f'{full.params["ldist"] / -0.46:.1f}', '2.5')]
badp = [(w, g) for g, w in pe if g != w]
log('gravity-coefficients (+ takeaway)', 'Plain-English: 8.2%, 10.5%, 55%, x9.47, x10.00, x13.71, x4.94, x67.7, PPML x12 and x5, 2.5 times Feyrer', ', '.join(w for _, w in pe), ', '.join(g for g, _ in pe), R_, 'match' if not badp else 'mismatch', str(badp), n=len(pe))
print('plain english bad', badp)
# year-by-year
yr = {}
for y in range(2003, 2025):
    s = pos[pos.year == y]
    m1 = smf.ols('ly ~ lgdp + ldist', data=s).fit(cov_type='HC1')
    m2 = smf.ols('ly ~ lgdp + ldist + border + france + ecowas + waemu', data=s).fit(cov_type='HC1')
    yr[y] = (m1.params['ldist'], m1.params['ldist'] - 1.959964 * m1.bse['ldist'], m1.params['ldist'] + 1.959964 * m1.bse['ldist'], m2.params['ldist'])
S = chart('gravity-distance-elasticity-by-year')['data']['series']
refs = [{y: v[0] for y, v in yr.items()}, {y: v[1] for y, v in yr.items()}, {y: v[2] for y, v in yr.items()}, {y: v[3] for y, v in yr.items()}]
bad = []; n = 0
for s, ref in zip(S[:4], refs):
    for x, v in zip(s['x'], s['y']):
        n += 1
        if abs(ref[int(x)] - v) > 0.0006:
            bad.append((s['name'][:20], x, v, round(ref[int(x)], 4)))
log('gravity-distance-elasticity-by-year', '4 series x 22 years (core, 95% band, full)', f'{n} pts', f'{n - len(bad)} match', R_, 'match' if not bad else 'mismatch', str(bad[:6]) + f' series names: {[s["name"] for s in S[:4]]}', n=n)
print('by-year bad', bad[:6], [s['name'] for s in S])
cv_ = [v[0] for v in yr.values()]; fv_ = [v[3] for v in yr.values()]
log('gravity-distance-elasticity-by-year takeaway', 'Core range -2.85 to -1.86; yearly averages core -2.41, full -1.23; 5.2 times Feyrer', '-2.85; -1.86; -2.41; -1.23; 5.2', f'{min(cv_):.2f}; {max(cv_):.2f}; {np.mean(cv_):.2f}; {np.mean(fv_):.2f}; {core.params["ldist"] / -0.46:.1f}', R_,
    'match' if [round(min(cv_), 2), round(max(cv_), 2), round(np.mean(cv_), 2), round(np.mean(fv_), 2), round(core.params['ldist'] / -0.46, 1)] == [-2.85, -1.86, -2.41, -1.23, 5.2] else 'mismatch', n=5)
# 2024 scatter
s24 = pos[pos.year == 2024]
m = smf.ols('ly ~ ldist', data=s24).fit(cov_type='HC1')
log('gravity-distance-scatter', '2024 exports on distance only: slope, HC1 SE, R2, partners', '-1.81; 0.34; 11%; 157', f"{m.params['ldist']:.2f}; {m.bse['ldist']:.2f}; {100 * m.rsquared:.0f}%; {len(s24)}", R_, 'match' if [round(m.params['ldist'], 2), round(m.bse['ldist'], 2), round(100 * m.rsquared), len(s24)] == [-1.81, 0.34, 11, 157] else 'mismatch', n=4)
near = list(s24.sort_values('dist').p.head(5))
log('gravity-distance-scatter takeaway', 'Five nearest partners', 'GMB, GNB, MRT, CPV, GIN', ', '.join(near), R_, 'match' if near == ['GMB', 'GNB', 'MRT', 'CPV', 'GIN'] else 'mismatch')
eco = s24[s24.ecowas == 1]
log('gravity-distance-scatter takeaway', 'ECOWAS partners: share of export-market GDP and of exports, 2024', '0.5%; 33%', f'{100 * eco.gdp.sum() / s24.gdp.sum():.2f}%; {100 * eco.x.sum() / s24.x.sum():.1f}%', R_, 'match' if round(100 * eco.gdp.sum() / s24.gdp.sum(), 1) == 0.5 and round(100 * eco.x.sum() / s24.x.sum()) == 33 else 'mismatch', n=2)
sc = chart('gravity-distance-scatter')['data']['series']
bad = []; n = 0
lk = s24.set_index('p')
for s in sc[:2]:
    for iso, xv, yv in zip(s.get('iso3s', [None] * len(s['x'])) if False else [None] * len(s['x']), s['x'], s['y']):
        pass
pts = [(p.get('iso3'), x, y) for s in sc[:2] for p, x, y in zip([{}] * len(s['x']), s['x'], s['y'])]
# match points by (distance, exports) pairs to the panel
ref = [(r.dist, r.x / 1e3) for r in s24.itertuples()]
shown = [(x, y) for s in sc[:2] for x, y in zip(s['x'], s['y'])]
miss = []; tenth = 0
for x, y in shown:
    best = min(ref, key=lambda t: abs(t[1] - y) + abs(t[0] - x) / 1e4)
    if abs(best[1] - y) > 0.0006 or abs(best[0] - x) > 0.15:
        miss.append((x, y, round(best[0], 2), round(best[1], 4)))
    elif round(best[0], 1) != x:
        tenth += 1
log('gravity-distance-scatter', '157 bubbles (distance km, exports US$ m)', f'{len(shown)} pts', f'{len(shown) - len(miss)} match', R_, 'match' if not miss and len(shown) == len(ref) else 'mismatch',
    str(miss[:5]) + f' OBS: {tenth} distances differ from mine by 0.1 km in the last shown digit (Earth radius or rounding choice), exports identical', n=2 * len(shown))
print('scatter miss', len(miss), miss[:5], 'tenth-km diffs', tenth)
# peers as exporters
pe_ = chart('gravity-peer-distance-elasticity')['data']['series']
for iso, (b, se, g, r2, nn) in {'SEN': (-2.37, 0.21, 0.77, 0.39, 3455), 'CIV': (-2.65, 0.24, 1.07, 0.50, 3466), 'GHA': (-2.32, 0.19, 1.32, 0.56, 3347), 'MLI': (-1.56, 0.32, 0.93, 0.33, 2861)}.items():
    dpi, _, _ = panel(iso)
    pp_ = dpi[dpi.x > 0].copy(); pp_['ly'] = np.log(pp_.x)
    mm = smf.ols('ly ~ lgdp + ldist + C(year)', data=pp_).fit(cov_type='cluster', cov_kwds={'groups': pp_.p})
    got = (round(mm.params['ldist'], 2), round(mm.bse['ldist'], 2), round(mm.params['lgdp'], 2), round(mm.rsquared, 2), int(mm.nobs))
    bar = [s for s in pe_ if s.get('iso3') == iso][0]
    lo, hi = mm.params['ldist'] - 1.959964 * mm.bse['ldist'], mm.params['ldist'] + 1.959964 * mm.bse['ldist']
    okbar = abs(bar['y'][0] - mm.params['ldist']) < 0.0006 and abs(bar['ci_low'][0] if isinstance(bar['ci_low'], list) else bar['ci_low'] - lo) < 0.006
    log('gravity-peer-distance-elasticity', f'{iso} as exporter: distance coef, SE, GDP coef, R2, N; bar and 95% CI', f'{(b, se, g, r2, nn)}; bar {bar["y"][0]}', f'{got}; CI {lo:.3f} to {hi:.3f}', R_,
        'match' if got == (b, se, g, r2, nn) and abs(bar['y'][0] - mm.params['ldist']) < 0.0006 else 'mismatch', f"chart ci {bar.get('ci_low')} {bar.get('ci_high')}", n=6)
    print('peer', iso, got, 'shown', (b, se, g, r2, nn), 'bar', bar['y'], bar.get('ci_low'), bar.get('ci_high'), 'mine CI', round(lo, 3), round(hi, 3))
# Natural Earth cross-check (raw zip, dBase read in memory)
import struct, zipfile, io
z = zipfile.ZipFile(os.path.join(RAW, 'naturalearth/T1.2_ne_10m_populated_places_simple_v5.1.2.zip'))
raw = z.read('ne_10m_populated_places_simple.dbf')
nrec, hlen, rlen = struct.unpack('<IHH', raw[4:12])
fields = []; off = 32
while raw[off] != 0x0D:
    name = raw[off:off + 11].split(b'\x00')[0].decode(); ftype = chr(raw[off + 11]); flen = raw[off + 16]
    fields.append((name, ftype, flen)); off += 32
recs = []
for i in range(nrec):
    rec = raw[hlen + i * rlen: hlen + (i + 1) * rlen]
    pos_ = 1; row = {}
    for name, ftype, flen in fields:
        row[name] = rec[pos_:pos_ + flen].decode('utf-8', errors='ignore').strip(); pos_ += flen
    if row.get('name') in ('Bamako', 'Abidjan', 'Yamoussoukro'):
        recs.append(row)
pt = {r['name']: (float(r['latitude']), float(r['longitude'])) for r in recs if r.get('adm0_a3') in ('MLI', 'CIV')}
def hav_pts(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))
dm = hav_pts(coord['MLI'], pt['Bamako']); dca = hav_pts(coord['CIV'], pt['Abidjan']); dcy = hav_pts(coord['CIV'], pt['Yamoussoukro'])
log('gravity notes', "Mali's WB point 115 km from Bamako; CIV point labelled Yamoussoukro sits at Abidjan (Natural Earth cross-check, not an approved source)", '115 km; at Abidjan', f'{dm:.0f} km; {dca:.1f} km from Abidjan, {dcy:.0f} km from Yamoussoukro', 'data/raw/naturalearth/T1.2_ne_10m_populated_places_simple_v5.1.2.zip', 'match' if round(dm) == 115 and dca < 10 else 'mismatch', n=2)
print('NE', pt, dm, dca, dcy)
# BACI vs WDI goods exports/imports (2003-2024)
sen_x = BT[(BT.exporter_iso3 == 'SEN') & BT.year.between(2003, 2024)].groupby('year').value_kusd.sum() * 1e3
sen_m = BT[(BT.importer_iso3 == 'SEN') & BT.year.between(2003, 2024)].groupby('year').value_kusd.sum() * 1e3
cand = []
for ind_x, ind_m in [('BX.GSR.MRCH.CD', 'BM.GSR.MRCH.CD'), ('TX.VAL.MRCH.CD.WT', 'TM.VAL.MRCH.CD.WT')]:
    wx = wb(ind_x); wm = wb(ind_m)
    gx = [100 * (sen_x[y] / at(wx, 'SEN', y) - 1) for y in sen_x.index if at(wx, 'SEN', y)]
    gm = [100 * (sen_m[y] / at(wm, 'SEN', y) - 1) for y in sen_m.index if at(wm, 'SEN', y)]
    print(ind_x, 'median export gap', round(np.median(gx), 1), 'import gap range', round(min(gm), 1), round(max(gm), 1), len(gx), len(gm))
    ok = round(np.median(gx)) == 6 and round(min(gm)) == 31 and round(max(gm)) == 56
    cand.append((ok, ind_x, ind_m, gx, gm))
ok, ind_x, ind_m, gx, gm = sorted(cand, key=lambda c: not c[0])[0]
log('gravity notes', f'BACI vs WDI ({ind_x}/{ind_m}): exports median gap +6%; imports 31% to 56% above', '+6%; 31% to 56%', f'{np.median(gx):+.1f}%; {min(gm):.1f}% to {max(gm):.1f}% (years {len(gx)}/{len(gm)})', R_ + ' + WDI ' + ind_x, 'match' if ok else 'mismatch',
    'WDI BoP goods series (BX/BM.GSR.MRCH.CD, 2003-2023) reproduces it; WDI merchandise trade (TX/TM.VAL) gives +8.2% and 12.9% to 38.9%, so the note should name the BoP goods series', n=3)
# predicted vs observed 2024 (full OLS, 2024 year effect)
p24 = pos[pos.year == 2024].copy()
p24['pred'] = np.exp(full.predict(p24))
r2 = float(np.corrcoef(np.log(p24.pred), p24.ly)[0, 1] ** 2)
ratio = p24.x / p24.pred
log('gravity-predicted-vs-observed', 'R2 2024 0.45; 34 partners > 10x above; 30 > 10x below', '0.45; 34; 30', f'{r2:.2f}; {(ratio > 10).sum()}; {(ratio < 0.1).sum()}', R_, 'match' if (round(r2, 2), int((ratio > 10).sum()), int((ratio < 0.1).sum())) == (0.45, 34, 30) else 'mismatch', n=3)
pv = chart('gravity-predicted-vs-observed')['data']['series'][0]
ref_pairs = sorted((round(r.pred / 1e3, 4), round(r.x / 1e3, 4)) for r in p24.itertuples())
shown_pairs = sorted((round(x, 4), round(y, 4)) for x, y in zip(pv['x'], pv['y']))
miss = [a for a, b in zip(shown_pairs, ref_pairs) if abs(a[0] - b[0]) > 0.0006 * max(1, a[0]) or abs(a[1] - b[1]) > 0.0006]
log('gravity-predicted-vs-observed', '157 points (predicted, observed US$ m)', f'{len(shown_pairs)} pts', f'{len(shown_pairs) - len(miss)} match', R_, 'match' if not miss and len(shown_pairs) == len(ref_pairs) else 'mismatch', str(miss[:5]), n=2 * len(shown_pairs))
print('pred-obs miss', len(miss), miss[:4])
for iso, v in [('MLI', 1.6), ('CHN', 64.0), ('IND', 119.0)]:
    rv = float(ratio[p24.p == iso].iloc[0])
    log('gravity-predicted-vs-observed takeaway', f'{iso} observed / predicted 2024', v, f'{rv:.2f}', R_, 'match' if same(v, rv, 1) else 'mismatch')
# residual ratios 2020-2024
w = pos[pos.year.between(2020, 2024)].copy()
w['r_core'] = w.ly - core.predict(w); w['r_full'] = w.ly - full.predict(w)
agg = w.groupby('p').agg(tot=('x', 'sum'), n=('x', 'size'), rc=('r_core', 'mean'), rf=('r_full', 'mean'))
top = agg[agg.n >= 3].sort_values('tot', ascending=False).head(20)
pr = chart('gravity-partner-residuals')['data']['series']
bad = []
for s, col in zip(pr, ['rc', 'rf']):
    for iso, v in zip(s['x'], s['y']):
        rv = math.exp(top.loc[iso, col]) if iso in top.index else np.nan
        if not (abs(rv - v) <= 0.0006 * max(1, abs(v))):
            bad.append((s['name'][:12], iso, v, round(rv, 3)))
log('gravity-partner-residuals', '20 partners x 2 models (exp of mean log residual 2020-2024)', '40 pts', f'{40 - len(bad)} match', R_, 'match' if not bad and set(pr[0]['x']) == set(top.index) else 'mismatch', str(bad[:6]), n=40)
print('residuals bad', bad[:6], set(pr[0]['x']) ^ set(top.index))
