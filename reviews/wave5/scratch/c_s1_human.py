import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s1_human')

HF = 'data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv'
h = pd.read_csv(os.path.join(ROOT, HF), encoding='latin-1')
ctry = h[~h.iso3.str.startswith('ZZ')].copy()
ssa_undp = h[h.iso3 == 'ZZJ.SSA'].iloc[0]
sen = h[h.iso3 == 'SEN'].iloc[0]

def hrank(var, year, iso='SEN', universe=None):
    col = f'{var}_{year}'
    d = ctry[['iso3', col]].rename(columns={col: 'value'}).dropna()
    if universe is not None:
        d = d[d.iso3.isin(universe)]
    return rank_of(d, iso, True)

# HDI
g = hrank('hdi', 2023); r = hrank('hdi', 2023, universe=SSA)
pub = int(sen['hdi_rank_2023'])
# check our ranks equal UNDP published ranks for all
d = ctry[['iso3', 'hdi_2023', 'hdi_rank_2023']].dropna()
d['ours'] = d.hdi_2023.rank(ascending=False, method='min').astype(int)
nmatch = int((d.ours == d.hdi_rank_2023.astype(int)).sum())
print('HDI 2023', sen.hdi_2023, 'SSA', ssa_undp.hdi_2023, 'rank', g, r, 'published', pub, 'ours==published', nmatch, 'of', len(d))
for where in ['home (economy table)', 's1 page 1.3', 's1-hdi-trend', 's1-human-development-table']:
    log(where, 'HDI 2023', '0.530', f'{sen.hdi_2023:.3f}', HF, 'match' if same(0.530, sen.hdi_2023, 3) else 'mismatch')
    log(where, 'HDI SSA (UNDP aggregate) 2023', '0.568', f'{ssa_undp.hdi_2023:.3f}', HF, 'match' if same(0.568, ssa_undp.hdi_2023, 3) else 'mismatch')
    log(where, 'HDI rank world / SSA 2023 (1 = highest)', '169 of 193 / 27 of 48', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', HF + ' + regions.csv', 'match' if g == (169, 193) and r == (27, 48) else 'mismatch', 'UNDP published rank ' + str(pub), n=2)
log('s1 page 1.3 / s1-hdi-trend note', 'Our HDI ranks match UNDP published ranks for all 193', '193 of 193', f'{nmatch} of {len(d)}', HF, 'match' if nmatch == len(d) == 193 else 'mismatch')
ch = sen.hdi_2023 - sen.hdi_1990; chs = ssa_undp.hdi_2023 - ssa_undp.hdi_1990
gap90 = ssa_undp.hdi_1990 - sen.hdi_1990; gap23 = ssa_undp.hdi_2023 - sen.hdi_2023
print('HDI 1990', sen.hdi_1990, 'change', ch, 'SSA change', chs, 'gaps', gap90, gap23)
log('s1 page 1.3', 'HDI 1990', '0.377', f'{sen.hdi_1990:.3f}', HF, 'match' if same(0.377, sen.hdi_1990, 3) else 'mismatch')
log('s1 page 1.3 / s1-hdi-trend note', 'HDI change 1990-2023 SEN / SSA', '+0.153 / +0.163', f'{ch:.3f} / {chs:.3f}', HF, 'match' if same(0.153, ch, 3) and same(0.163, chs, 3) else 'mismatch', n=2)
log('s1 page 1.3', 'HDI gap to SSA 1990 -> 2023', '0.028 -> 0.038', f'{gap90:.3f} -> {gap23:.3f}', HF, 'match' if same(0.028, gap90, 3) and same(0.038, gap23, 3) else 'mismatch', n=2)
hist = []
for y, shown in [(1990, (20, 31)), (2000, (27, 40)), (2010, (29, 47)), (2023, (27, 48))]:
    rr = hrank('hdi', y, universe=SSA)
    hist.append((y, shown, rr))
print('SSA ranks over time', hist)
log('s1 page 1.3', 'HDI SSA rank 1990/2000/2010/2023', '20 of 31, 27 of 40, 29 of 47, 27 of 48', ', '.join(f'{a} of {b}' for _, _, (a, b) in hist), HF, 'match' if all(s == r_ for _, s, r_ in hist) else 'mismatch', n=8)
# full HDI series compare
tot = ok_t = 0; bads = []
for s in chart('s1-hdi-trend')['data']['series']:
    iso = 'ZZJ.SSA' if s['iso3'] == 'SSA' else s['iso3']
    row = h[h.iso3 == iso].iloc[0]
    ref = {y: row.get(f'hdi_{y}') for y in range(1990, 2024) if pd.notna(row.get(f'hdi_{y}'))}
    n, ok, bad = cmp_series(s['x'], s['y'], ref, 3, tol=0.0006)
    tot += n; ok_t += ok
    if bad: bads.append((s['iso3'], bad[:2]))
log('s1-hdi-trend', 'All 16 HDI series', f'{tot} pts', f'{ok_t} match', HF, 'match' if ok_t == tot else 'mismatch', str(bads), n=tot)
print('hdi series', tot, ok_t, bads)

# table UNDP rows
le_u = sen.le_2023; eys = sen.eys_2023; mys = sen.mys_2023; gni = sen.gnipc_2023
g_le = hrank('le', 2023); r_le = hrank('le', 2023, universe=SSA)
g_e = hrank('eys', 2023); r_e = hrank('eys', 2023, universe=SSA)
g_m = hrank('mys', 2023); r_m = hrank('mys', 2023, universe=SSA)
g_g = hrank('gnipc', 2023); r_g = hrank('gnipc', 2023, universe=SSA)
print('UNDP LE', le_u, g_le, r_le, 'EYS', eys, ssa_undp.eys_2023, g_e, r_e, 'MYS', mys, ssa_undp.mys_2023, g_m, r_m, 'GNI', gni, ssa_undp.gnipc_2023, g_g, r_g)
log('s1-human-development-table (+ s1 page 1.3)', 'Expected years of schooling SEN / SSA / gap 2023', '9.1 / 10.3 / -1.2', f'{eys:.2f} / {ssa_undp.eys_2023:.2f} / {eys-ssa_undp.eys_2023:.2f}', HF, 'match' if same(9.1, eys, 1) and same(10.3, ssa_undp.eys_2023, 1) and same(-1.2, eys - ssa_undp.eys_2023, 1) else 'mismatch', n=3)
log('s1-human-development-table (+ s1 page 1.3)', 'EYS rank world / SSA', '177 of 195 / 34 of 48', f'{g_e[0]} of {g_e[1]} / {r_e[0]} of {r_e[1]}', HF, 'match' if g_e == (177, 195) and r_e == (34, 48) else 'mismatch', n=2)
log('s1-human-development-table (+ s1 page 1.3, takeaway)', 'Mean years of schooling SEN / SSA / gap 2023', '2.9 / 6.2 / -3.2', f'{mys:.2f} / {ssa_undp.mys_2023:.2f} / {mys-ssa_undp.mys_2023:.2f}', HF, 'match' if same(2.9, mys, 1) and same(6.2, ssa_undp.mys_2023, 1) and same(-3.2, mys - ssa_undp.mys_2023, 1) else 'mismatch', n=3)
log('s1-human-development-table (+ s1 page 1.3, takeaway)', 'MYS rank world / SSA', '185 of 193 / 41 of 48', f'{g_m[0]} of {g_m[1]} / {r_m[0]} of {r_m[1]}', HF, 'match' if g_m == (185, 193) and r_m == (41, 48) else 'mismatch', n=2)
log('s1-human-development-table (+ s1 page 1.3)', 'GNI per person 2021 PPP SEN / SSA / gap', '4202 / 4352 / -150', f'{gni:.1f} / {ssa_undp.gnipc_2023:.1f} / {gni-ssa_undp.gnipc_2023:.1f}', HF, 'match' if same(4202, gni, 0) and same(4352, ssa_undp.gnipc_2023, 0) and same(-150, gni - ssa_undp.gnipc_2023, 0) else 'mismatch', n=3)
log('s1-human-development-table (+ s1 page 1.3, takeaway)', 'GNI per person rank world / SSA', '157 of 193 / 19 of 48', f'{g_g[0]} of {g_g[1]} / {r_g[0]} of {r_g[1]}', HF, 'match' if g_g == (157, 193) and r_g == (19, 48) else 'mismatch', n=2)
log('s1-human-development-table note (+ s1 page 1.3)', 'UNDP life expectancy 2023 and ranks', '68.7, 138 of 195, 6 of 48', f'{le_u:.2f}, {g_le[0]} of {g_le[1]}, {r_le[0]} of {r_le[1]}', HF, 'match' if same(68.7, le_u, 1) and g_le == (138, 195) and r_le == (6, 48) else 'mismatch', n=3)
mys_share = mys / ssa_undp.mys_2023 * 100; eys_share = eys / ssa_undp.eys_2023 * 100
log('s1 page 1.3', 'MYS as % of regional; EYS as % of regional', '48 / 88', f'{mys_share:.1f} / {eys_share:.1f}', HF, 'match' if same(48, mys_share, 0) and same(88, eys_share, 0) else 'mismatch', n=2)
# income minus HDI rank for SEN and peers (UNDP ranks over all countries with both)
out = {}
for iso in ['SEN', 'CIV', 'GHA', 'MLI']:
    gr = hrank('gnipc', 2023, iso)[0]; hr = hrank('hdi', 2023, iso)[0]
    out[iso] = gr - hr
print('GNI rank minus HDI rank', out)
log('s1 page 1.3 / table note', 'GNI rank minus HDI rank SEN, CIV, GHA, MLI', '-12, -21, -8, -10', ', '.join(str(out[i]) for i in ['SEN', 'CIV', 'GHA', 'MLI']), HF, 'match' if [out[i] for i in ['SEN', 'CIV', 'GHA', 'MLI']] == [-12, -21, -8, -10] else 'mismatch', n=4)

# WDI life expectancy
le = wdi('SP.DYN.LE00.IN'); LF = 'data/raw/wdi/SP.DYN.LE00.IN/' + os.path.basename(wdi_file('SP.DYN.LE00.IN'))
L = le[le.iso3 == 'SEN'].set_index('year').value; LS = le[le.iso3 == 'SSF'].set_index('year').value
g, r = ranks(le[le.year == 2024], 'SEN', True)
print('LE 2024', L[2024], LS[2024], 'gap', L[2024] - LS[2024], 'gap 2000', L[2000] - LS[2000], 'ranks', g, r)
for where in ['s1 page 1.3', 's1-life-expectancy', 's1-human-development-table']:
    log(where, 'Life expectancy 2024 SEN / SSA / gap', '68.9 / 62.8 / 6.1', f'{L[2024]:.2f} / {LS[2024]:.2f} / {L[2024]-LS[2024]:.2f}', LF, 'match' if same(68.9, L[2024], 1) and same(62.8, LS[2024], 1) and same(6.1, L[2024] - LS[2024], 1) else 'mismatch', n=3)
    log(where, 'Life expectancy rank world / SSA 2024 (1 = longest)', '161 of 217 / 6 of 48', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', LF, 'match' if g == (161, 217) and r == (6, 48) else 'mismatch', n=2)
log('s1 page 1.3 / s1-life-expectancy note', 'Gap over region 2000', '6.0', f'{L[2000]-LS[2000]:.2f}', LF, 'match' if same(6.0, L[2000] - LS[2000], 1) else 'mismatch')
tot = ok_t = 0; bads = []
for s in chart('s1-life-expectancy')['data']['series']:
    ref = le[le.iso3 == s['iso3']].set_index('year').value.to_dict()
    n, ok, bad = cmp_series(s['x'], s['y'], ref, 2, tol=0.006)
    tot += n; ok_t += ok
    if bad: bads.append((s['iso3'], bad[:2]))
log('s1-life-expectancy', 'All 16 series', f'{tot} pts', f'{ok_t} match', LF, 'match' if ok_t == tot else 'mismatch', str(bads), n=tot)
print('le series', tot, ok_t, bads)

# literacy: latest value 2019-2023 per economy
lit = wdi('SE.ADT.LITR.ZS'); LIT = 'data/raw/wdi/SE.ADT.LITR.ZS/' + os.path.basename(wdi_file('SE.ADT.LITR.ZS'))
w = lit[(lit.year >= 2019) & (lit.year <= 2023)].sort_values('year').groupby('iso3').tail(1)
g, r = ranks(w, 'SEN', True)
hi = REG.set_index('iso3').income_code
nhi = int(w[w.iso3.isin(WB_ECON)].iso3.map(hi).eq('HIC').sum())
sl = lit[lit.iso3 == 'SEN'].set_index('year').value; ss = lit[lit.iso3 == 'SSF'].set_index('year').value
print('lit SEN 2023', sl.get(2023), 'SSF 2023', ss.get(2023), 'ranks', g, r, 'HIC in N', nhi, 'SEN pts', len(sl), sl.index.min(), sl.index.max(), '2011', sl.get(2011), '2013', sl.get(2013))
civ = lit[lit.iso3 == 'CIV'].set_index('year').value; gha = lit[lit.iso3 == 'GHA'].set_index('year').value; mli = lit[lit.iso3 == 'MLI'].set_index('year').value
print('CIV', civ.to_dict(), 'GHA', gha.to_dict(), 'MLI', mli.to_dict())
log('s1 page 1.3 / s1-literacy / table', 'Literacy 2023 SEN / SSA / gap', '50 (50.4) / 68 (68.4) / 18 (-18.1)', f'{sl[2023]:.2f} / {ss[2023]:.2f} / {sl[2023]-ss[2023]:.2f}', LIT, 'match' if same(50.4, sl[2023], 1) and same(68.4, ss[2023], 1) and same(-18.1, sl[2023] - ss[2023], 1) else 'mismatch', n=3)
log('s1 page 1.3 / s1-literacy / table', 'Literacy rank world / SSA (latest 2019-2023)', '101 of 108 / 29 of 35', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', LIT, 'match' if g == (101, 108) and r == (29, 35) else 'mismatch', n=2)
log('s1 page 1.3 / s1-literacy note', 'High-income economies among the 108', '16', str(nhi), LIT + ' + regions.csv', 'match' if nhi == 16 else 'mismatch')
sl2 = sl[sl.index >= 2000]  # chart window starts 2000 (raw also has a 1988 value)
log('s1 page 1.3 / s1-literacy note', 'SEN literacy 2011 -> 2013; 11 values 2002-2023', '51.8 -> 43.5; 11, 2002-2023', f'{sl.get(2011):.2f} -> {sl.get(2013):.2f}; {len(sl2)}, {sl2.index.min()}-{sl2.index.max()}', LIT, 'match' if same(51.8, sl[2011], 1) and same(43.5, sl[2013], 1) and len(sl2) == 11 and sl2.index.min() == 2002 and sl2.index.max() == 2023 else 'mismatch', 'raw also has a 1988 value, outside the 2000+ chart window', n=4)
log('s1 page 1.3', 'CIV literacy 2021, GHA 2021', '50, 76', f'{civ.get(2021)}, {gha.get(2021)}', LIT, 'match' if same(50, civ.get(2021), 0) and same(76, gha.get(2021), 0) else 'mismatch', n=2)
mli_in = [y for y in mli.index if 2019 <= y <= 2023]
log('s1 page 1.3', 'Mali has no literacy value 2019-2023', 'none', str(mli_in), LIT, 'match' if not mli_in else 'mismatch')
tot = ok_t = 0; bads = []
for s in chart('s1-literacy')['data']['series']:
    ref = lit[lit.iso3 == s['iso3']].set_index('year').value.to_dict()
    n, ok, bad = cmp_series(s['x'], s['y'], ref, 1, tol=0.06)
    tot += n; ok_t += ok
    if bad: bads.append((s['iso3'], bad[:2]))
log('s1-literacy', 'All 5 series', f'{tot} pts', f'{ok_t} match', LIT, 'match' if ok_t == tot else 'mismatch', str(bads), n=tot)
print('lit series', tot, ok_t, bads)

# enrollment
for ind, lab, yr, sh_s, sh_r, gsh, rsh in [('SE.PRM.ENRR', 'primary', 2024, 85.3, 97.1, (173, 191), (34, 41)), ('SE.SEC.ENRR', 'secondary', 2023, 44.1, 45.7, (160, 175), (21, 34)), ('SE.TER.ENRR', 'tertiary', 2021, 14.7, 9.3, (129, 153), (11, 27))]:
    e = wdi(ind); EF = f'data/raw/wdi/{ind}/' + os.path.basename(wdi_file(ind))
    S_ = e[e.iso3 == 'SEN'].set_index('year').value; R_ = e[e.iso3 == 'SSF'].set_index('year').value
    common = sorted(set(S_.index) & set(R_.index)); ly = max(common)
    w = e[(e.year >= yr - 4) & (e.year <= yr)].sort_values('year').groupby('iso3').tail(1)
    g, r = ranks(w, 'SEN', True)
    print(lab, 'latest common', ly, S_[yr], R_[yr], g, r)
    log('s1 page 1.3 / s1-enrollment / table', f'Gross enrollment {lab} {yr} SEN / SSA / gap', f'{sh_s} / {sh_r} / {sh_s-sh_r:.1f}', f'{S_[yr]:.2f} / {R_[yr]:.2f} / {S_[yr]-R_[yr]:.2f}', EF, 'match' if ly == yr and same(sh_s, S_[yr], 1) and same(sh_r, R_[yr], 1) else 'mismatch', f'latest common year {ly}', n=3)
    log('s1 page 1.3 / table', f'Enrollment {lab} rank world / SSA (latest in 5 yrs to {yr})', f'{gsh[0]} of {gsh[1]} / {rsh[0]} of {rsh[1]}', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', EF, 'match' if g == gsh and r == rsh else 'mismatch', n=2)
    if lab == 'secondary':
        log('s1 page 1.3 / s1-enrollment note', 'Secondary 2015 -> 2019; gap years', '50.5 -> 44.5; none 2003,2007,2009,2016-18', f'{S_.get(2015):.2f} -> {S_.get(2019):.2f}; missing {[y for y in range(2000, 2024) if y not in S_.index]}', EF, 'match' if same(50.5, S_[2015], 1) and same(44.5, S_[2019], 1) and [y for y in range(2000, 2024) if y not in S_.index] == [2003, 2007, 2009, 2016, 2017, 2018] else 'mismatch', n=3)
    if lab == 'primary':
        miss = [y for y in range(2000, 2025) if y not in S_.index]
        log('s1-enrollment note', 'Primary missing years', '2016-2018', str(miss), EF, 'match' if miss == [2016, 2017, 2018] else 'mismatch')
# enrollment chart bars
ch = chart('s1-enrollment')['data']['series']
tot = ok_t = 0; bads = []
levels = {'Primary (2024)': ('SE.PRM.ENRR', 2024), 'Secondary (2023)': ('SE.SEC.ENRR', 2023), 'Tertiary (2021)': ('SE.TER.ENRR', 2021)}
for s in ch:
    for x, y in zip(s['x'], s['y']):
        ind, yr = levels[x]
        e = wdi(ind)
        q = e[(e.iso3 == s['iso3']) & (e.year <= yr) & (e.year >= yr - 4)].sort_values('year')
        v = q.value.iloc[-1] if len(q) else None
        if y is None and v is None:
            continue
        tot += 1
        if v is not None and y is not None and abs(round(v, 1) - y) < 0.051:
            ok_t += 1
        else:
            bads.append((s['iso3'], x, y, v, q.year.iloc[-1] if len(q) else None))
log('s1-enrollment', 'All bars (5 series x 3 levels)', f'{tot} pts', f'{ok_t} match', 'data/raw/wdi/SE.*.ENRR', 'match' if ok_t == tot else 'mismatch', str(bads), n=tot)
print('enrol bars', tot, ok_t, bads)
