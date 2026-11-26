"""r2 T5.1: section 2 governance, CPI, LPI, B-READY, Doing Business, poverty and Gini re-derived from data/raw.
Writes reviews/wave5/scratch/r2_results_s2_gov.csv."""
import sys, json
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from r2_lib import *
from r2_xlsx_strict import sheet_df

R = []


def rec(where, what, shown, derived, raw, ok, note=''):
    R.append(dict(where=where, what=what, shown=shown, derived=derived, raw=raw, match='match' if ok else 'MISMATCH', note=note))


eco = economies(); ss = ssa(); reg = regions().set_index('iso3')
rk = lambda r: f'{r[0]} of {r[1]}'

# ======================= WGI =======================
WX = f'{ROOT}/data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx'
dims = [('va', 'Voice and Accountability'), ('pv', 'Political Stability'), ('ge', 'Government Effectiveness'),
        ('rq', 'Regulatory Quality'), ('rl', 'Rule of Law'), ('cc', 'Control of Corruption')]
W = {}
for code, nm in dims:
    d = pd.read_excel(WX, sheet_name=code, na_values=['..'])
    d = d.rename(columns={'Economy (code)': 'iso3', 'Year': 'year', 'Governance estimate (approx. -2.5 to +2.5)': 'est', 'Governance score (0-100)': 'sc'})
    W[code] = d[['iso3', 'year', 'est', 'sc']]
wr = chart('s2-wgi-ranks')['data']['rows']
radar = chart('s2-wgi-radar')
rad = {s['iso3']: s['values'] for s in radar['data']['series']}
for (code, nm), row in zip(dims, wr):
    d = W[code]
    y25 = d[(d.year == 2025)].dropna(subset=['est']).set_index('iso3')
    g = rank_of(y25.est.to_dict(), 'SEN')
    s25 = y25[y25.index.isin(ss)]
    r = rank_of(s25.est.to_dict(), 'SEN')
    # score-based rank identical?
    g2 = rank_of(y25.sc.to_dict(), 'SEN')
    avg = s25.sc.mean()
    y05 = d[(d.year == 2005)].dropna(subset=['est']).set_index('iso3'); s05 = y05[y05.index.isin(ss)]
    r05 = rank_of(s05.est.to_dict(), 'SEN')
    peers = [rk(rank_of(s25.est.to_dict(), p)) for p in ['CIV', 'GHA', 'MLI']]
    der = [nm, f"{y25.loc['SEN', 'est']:.2f}", f"{y25.loc['SEN', 'sc']:.1f}", f'{avg:.1f}', rk(g), rk(r), rk(r05)] + peers
    ok = der == row
    rec('s2-wgi-ranks/home/s2-index-ranks', f'WGI {nm} 2025 row (10 cells)', ' | '.join(row[1:]), ' | '.join(der[1:]), 'data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx', ok, f'score-rank {rk(g2)}; SSA n with score {len(s25)}')
    # radar values for every series
    for iso, vals in rad.items():
        i = [x for x, _ in dims].index(code)
        tv = avg if iso == 'SSF' else y25.loc[iso, 'sc']
        if round(tv, 1) != round(vals[i], 1):
            rec('s2-wgi-radar', f'radar {iso} {nm}', vals[i], round(tv, 3), 'wgi xlsx', False)
rec('s2-wgi-radar', 'radar values (96) checked', '96 values', 'see any MISMATCH rows', 'wgi xlsx', True)
# above SSA avg on all six; above all three peers on GE and CC
above = sum(1 for code, _ in dims if W[code].query('year==2025').set_index('iso3').loc['SEN', 'sc'] > W[code].query('year==2025').set_index('iso3').sc[lambda s: s.index.isin(ss)].mean())
rec('s2-wgi-radar', 'dimensions above SSA average', '6 of 6', above, 'wgi xlsx', above == 6)
for code in ['ge', 'cc']:
    t = W[code].query('year==2025').set_index('iso3').sc
    rec('s2-wgi-radar', f'{code} SEN above CIV, GHA, MLI', 'yes', str({i: round(t[i], 1) for i in ['SEN', 'CIV', 'GHA', 'MLI']}), 'wgi xlsx', all(t['SEN'] > t[i] for i in ['CIV', 'GHA', 'MLI']))
# peers text: Ghana above SEN regionally on other four; CIV above on RQ (8 of 48)
other4 = ['va', 'pv', 'rq', 'rl']
gh = all(rank_of(W[c].query('year==2025').set_index('iso3').est[lambda s: s.index.isin(ss)].dropna().to_dict(), 'GHA')[0] < rank_of(W[c].query('year==2025').set_index('iso3').est[lambda s: s.index.isin(ss)].dropna().to_dict(), 'SEN')[0] for c in other4)
rec('s2.md', 'Ghana ranks above SEN on VA, PV, RQ, RL', 'yes', gh, 'wgi xlsx', gh)
# Rule of law line
rl = W['rl'].dropna(subset=['sc'])
c = chart('s2-wgi-rule-of-law'); bad = []
for s in c['data']['series']:
    for x, y in zip(s['x'], s['y']):
        if s['iso3'] == 'SSF':
            t = rl[(rl.year == x) & (rl.iso3.isin(ss))].sc.mean()
        else:
            q = rl[(rl.year == x) & (rl.iso3 == s['iso3'])].sc
            t = q.iloc[0] if len(q) else None
        if y is None and t is None:
            continue
        if t is None or y is None or round(t, dp_of(y)) != y and abs(t - y) > 0.051:
            bad.append((s['iso3'], x, y, t))
rec('s2-wgi-rule-of-law', 'RL score lines (336 values)', '336 values', f'{len(bad)} differ', 'wgi xlsx', not bad, str(bad[:5]))
rl_r = {}
for yv in range(2005, 2026):
    q = W['rl'][(W['rl'].year == yv) & (W['rl'].iso3.isin(ss))].dropna(subset=['est']).set_index('iso3').est
    if 'SEN' in q.index:
        rl_r[yv] = rank_of(q.to_dict(), 'SEN')
best = min(rl_r.items(), key=lambda kv: (kv[1][0] / kv[1][1], kv[0]))
rec('s2-wgi-rule-of-law', 'RL SSA rank 2005 / 2025 / best year', '7 of 47 / 10 of 48 / 2005', f'{rk(rl_r[2005])} / {rk(rl_r[2025])} / {best[0]} ({rk(best[1])})', 'wgi xlsx', rl_r[2005] == (7, 47) and rl_r[2025] == (10, 48) and min(v[0] for v in rl_r.values()) == 7 and [k for k, v in rl_r.items() if v[0] == 7] == [2005], str({k: rk(v) for k, v in rl_r.items()}))
# improved since 2005 on 4 of 6
imp = []
for code, nm in dims:
    a = rank_of(W[code].query('year==2005').set_index('iso3').est[lambda s: s.index.isin(ss)].dropna().to_dict(), 'SEN')[0]
    b = rank_of(W[code].query('year==2025').set_index('iso3').est[lambda s: s.index.isin(ss)].dropna().to_dict(), 'SEN')[0]
    if b < a:
        imp.append(nm)
rec('s2-wgi-ranks', 'regional rank improved since 2005', '4 of 6: VA, PV, GE, CC', imp, 'wgi xlsx', sorted(imp) == sorted(['Voice and Accountability', 'Political Stability', 'Government Effectiveness', 'Control of Corruption']))

# ======================= CPI =======================
CX = f'{ROOT}/data/raw/ti_cpi/CPI2025_Results.xlsx'
cp = sheet_df(CX, 'CPI Historical', 3)
cp = cp.rename(columns={'ISO3': 'iso3', 'Year': 'year', 'CPI score': 'score', 'Rank': 'rank', 'Number of sources': 'nsrc', 'Lower CI': 'lo', 'Upper CI': 'hi'})
cp = cp[cp.iso3.notna() & cp.score.notna()]
cp['year'] = cp.year.astype(float).astype(int); cp['score'] = cp.score.astype(float)
rows = chart('s2-cpi-ranks')['data']['rows']
bad = []; tib = []
for row in rows:
    y = int(row[0]); d = cp[cp.year == y].set_index('iso3')
    g = rank_of(d.score.to_dict(), 'SEN', higher_better=True)
    dss = d[d.index.isin(ss)]
    r = rank_of(dss.score.to_dict(), 'SEN')
    sen = d.loc['SEN']
    der = [str(y), f"{sen.score:.0f}", f"{float(sen.lo):.0f} to {float(sen.hi):.0f}", f'{dss.score.mean():.0f}', rk(g), rk(r), f"{float(sen.nsrc):.0f}"]
    if der != row:
        bad.append((row, der))
    # TI rank check (all countries)
    ours = d.score.rank(ascending=False, method='min')
    diff = (ours - d['rank'].astype(float)).abs()
    if (diff > 0).any():
        tib.append((y, int((diff > 0).sum())))
rec('s2-cpi-ranks', 'CPI table 2012-2025 (98 cells)', '14 rows', f'{len(bad)} rows differ', 'data/raw/ti_cpi/CPI2025_Results.xlsx (CPI Historical)', not bad, str(bad[:3]))
rec('s2-cpi-ranks', 'our ranks = TI published ranks, all years', '0 differences', f'{len(tib)} years differ {tib}', 'CPI Historical', not tib)
nrange = cp.groupby('year').size()
rec('s2-cpi-trend', 'number of countries 2012-2025 range', '168 to 182', f'{nrange.min()} to {nrange.max()}', 'CPI Historical', (nrange.min(), nrange.max()) == (168, 182), str(nrange.to_dict()))
s = cp[cp.iso3 == 'SEN'].set_index('year')
rec('s2-cpi-trend', 'SEN 2025 CI', '44.1 to 47.9', f"{float(s.loc[2025, 'lo'])} to {float(s.loc[2025, 'hi'])}", 'CPI Historical', round(float(s.loc[2025, 'lo']), 1) == 44.1 and round(float(s.loc[2025, 'hi']), 1) == 47.9)
since15 = s.loc[2015:2025].score
rec('s2.md', 'reached 44 by 2015, 43 to 46 since', '44; 43-46', f'{s.loc[2015, "score"]:.0f}; {since15.min():.0f}-{since15.max():.0f}', 'CPI Historical', s.loc[2015, 'score'] == 44 and since15.min() == 43 and since15.max() == 46)
d25 = cp[cp.year == 2025].set_index('iso3'); d25s = d25[d25.index.isin(ss)]
for iso, sc_, rr in [('CIV', 43, '10 of 48'), ('GHA', 43, '10 of 48'), ('MLI', 28, '27 of 48')]:
    q = rank_of(d25s.score.to_dict(), iso)
    rec('s2-cpi-trend/takeaways', f'{iso} CPI 2025', f'{sc_}; {rr}', f'{d25.loc[iso, "score"]:.0f}; {rk(q)}', 'CPI Historical', d25.loc[iso, 'score'] == sc_ and rk(q) == rr)
c = chart('s2-cpi-trend'); bad = []
for sr in c['data']['series']:
    for x, y in zip(sr['x'], sr['y']):
        d = cp[cp.year == x]
        t = d[d.iso3.isin(ss)].score.mean() if sr['iso3'] == 'SSF' else (d[d.iso3 == sr['iso3']].score.iloc[0] if (d.iso3 == sr['iso3']).any() else None)
        if (t is None) != (y is None) or (t is not None and abs(round(t, dp_of(y)) - y) > 1e-9 and abs(t - y) > 0.051):
            bad.append((sr['iso3'], x, y, t))
rec('s2-cpi-trend', 'CPI lines (224 values)', '224 values', f'{len(bad)} differ', 'CPI Historical', not bad, str(bad[:5]))

# ======================= LPI =======================
def lpi_json(code):
    j = json.load(open(f'{ROOT}/data/raw/lpi/{code}_source66.json'))
    rows = [(r['countryiso3code'], int(r['date']), r['value']) for r in j[1] if r['value'] is not None]
    return pd.DataFrame(rows, columns=['iso3', 'year', 'v'])


comp = [('Overall LPI', 'OVRL'), ('Customs', 'CUST'), ('Infrastructure', 'INFR'), ('International shipments', 'ITRN'),
        ('Logistics competence', 'LOGS'), ('Tracking and tracing', 'TRAC'), ('Timeliness', 'TIME')]
lr = chart('s2-lpi-ranks')['data']['rows']
L = {k: lpi_json(f'LP.LPI.{k}.XQ') for _, k in comp}
for (nm, k), row in zip(comp, lr):
    d = L[k]; d = d[(d.year == 2018) & d.iso3.isin(eco)].set_index('iso3').v
    ds = d[d.index.isin(ss)]
    g = rank_of(d.to_dict(), 'SEN'); r = rank_of(ds.to_dict(), 'SEN')
    der = [nm, f"{d['SEN']:.2f}", f'{ds.mean():.2f}', rk(g), rk(r)] + [rk(rank_of(ds.to_dict(), p)) for p in ['CIV', 'GHA', 'MLI']]
    rec('s2-lpi-ranks/home', f'LPI 2018 {nm} row', ' | '.join(row[1:]), ' | '.join(der[1:]), f'data/raw/lpi/LP.LPI.{k}.XQ_source66.json', der == row)
# official rank cross-check for SEN
ofr = wdi_wide('LP.LPI.OVRL.RK', sub='lpi')
rec('s2-lpi-ranks', 'official SEN 2018 overall rank (CSV)', 141, ofr.loc['SEN'].get(2018), 'data/raw/lpi/LP.LPI.OVRL.RK', ofr.loc['SEN'].get(2018) == 141)
lb = wdi_wide('LP.LPI.OVRL.RK.LB', sub='lpi'); ub = wdi_wide('LP.LPI.OVRL.RK.UB', sub='lpi')
rec('s2-lpi-components', 'rank range 2018', '115 to 159', f"{lb.loc['SEN'].get(2018)} to {ub.loc['SEN'].get(2018)}", 'LP.LPI.OVRL.RK.LB/UB', (lb.loc['SEN'].get(2018), ub.loc['SEN'].get(2018)) == (115, 159))
# components below SSA avg count
below = 0
for nm, k in comp[1:]:
    d = L[k]; d = d[(d.year == 2018) & d.iso3.isin(eco)].set_index('iso3').v
    if d['SEN'] < d[d.index.isin(ss)].mean():
        below += 1
rec('s2-lpi-ranks', 'components below SSA avg', '5 of 6', below, 'LPI json', below == 5)
# components chart bars
c = chart('s2-lpi-components'); bad = []
for sr in c['data']['series']:
    for x, y in zip(sr['x'], sr['y']):
        k = dict((a.split(' (')[0] if '(' in a else a, b) for a, b in comp)
        code = None
        for nm, kk in comp:
            if x.lower().startswith(nm.lower().split(' ')[0][:6]):
                code = kk
        if x.lower().startswith('overall'):
            code = 'OVRL'
        d = L[code]; d = d[(d.year == 2018) & d.iso3.isin(eco)].set_index('iso3').v
        t = d[d.index.isin(ss)].mean() if sr['iso3'] == 'SSF' else d.get(sr['iso3'])
        if (t is None) != (y is None) or (t is not None and abs(t - y) > 0.006):
            bad.append((sr['iso3'], x, y, t))
rec('s2-lpi-components', 'bars (105 values)', '105 values', f'{len(bad)} differ', 'LPI json', not bad, str(bad[:4]))
# trend + edition ranks
o = L['OVRL']; o = o[o.iso3.isin(eco)]
er = {}
for y in sorted(o.year.unique()):
    d = o[o.year == y].set_index('iso3').v
    if 'SEN' in d.index:
        er[y] = (rk(rank_of(d.to_dict(), 'SEN')), rk(rank_of(d[d.index.isin(ss)].to_dict(), 'SEN')), round(d['SEN'], 2))
shown_g = {2007: '101 of 150', 2010: '58 of 155', 2012: '110 of 155', 2014: '101 of 160', 2016: '132 of 160', 2018: '141 of 160'}
shown_r = {2007: '16 of 39', 2010: '2 of 36', 2012: '17 of 38', 2014: '11 of 42', 2016: '26 of 40', 2018: '28 of 39'}
okg = all(er[y][0] == shown_g[y] for y in shown_g) and all(er[y][1] == shown_r[y] for y in shown_r)
rec('s2-lpi-trend', 'SEN global and SSA rank by edition (12 ranks)', str(shown_g) + str(shown_r), str(er), 'LPI json', okg)
rec('s2-lpi-trend', 'peak 2.86 in 2010, low 2.25 in 2018, 6 editions', '2.86 / 2.25 / 6', f"{er[2010][2]} / {er[2018][2]} / {len(er)}", 'LPI json', er[2010][2] == 2.86 and er[2018][2] == 2.25 and len(er) == 6 and max(v[2] for v in er.values()) == 2.86)
d23 = o[o.year == 2023]
rec('s2-lpi-trend', 'LPI 2023 coverage (all / SSA)', '139 / 26', f'{len(d23)} / {d23.iso3.isin(ss).sum()}', 'LPI json', (len(d23), d23.iso3.isin(ss).sum()) == (139, 26))
c = chart('s2-lpi-trend'); bad = []
for sr in c['data']['series']:
    for x, y in zip(sr['x'], sr['y']):
        d = o[o.year == x].set_index('iso3').v
        t = d[d.index.isin(ss)].mean() if sr['iso3'] == 'SSF' else d.get(sr['iso3'])
        if (t is None) != (y is None) or (t is not None and abs(t - y) > 0.006):
            bad.append((sr['iso3'], x, y, t))
rec('s2-lpi-trend', 'trend lines (105 values)', '105 values', f'{len(bad)} differ', 'LPI json', not bad, str(bad[:4]))

# ======================= B-READY =======================
br_codes = [('Pillar 1: Regulatory Framework', 'IC.BRE.P1.RF'), ('Pillar 2: Public Services', 'IC.BRE.P2.PS'), ('Pillar 3: Operational Efficiency', 'IC.BRE.P3.OE'),
            ('Topic: Business Entry', 'IC.BRE.BE.OS'), ('Topic: Business Location', 'IC.BRE.BL.OS'), ('Topic: Utility Services', 'IC.BRE.US.OS'),
            ('Topic: Labor', 'IC.BRE.LB.OS'), ('Topic: Financial Services', 'IC.BRE.FS.OS'), ('Topic: International Trade', 'IC.BRE.IT.OS'),
            ('Topic: Taxation', 'IC.BRE.TX.OS'), ('Topic: Dispute Resolution', 'IC.BRE.DR.OS'), ('Topic: Market Competition', 'IC.BRE.MC.OS'),
            ('Topic: Business Insolvency', 'IC.BRE.BI.OS'), ('International Trade, pillar 1: regulations', 'IC.BRE.IT.P1'),
            ('International Trade, pillar 2: public services', 'IC.BRE.IT.P2'), ('International Trade, pillar 3: efficiency of importing and exporting', 'IC.BRE.IT.P3')]
bt = chart('s2-bready-topics')['data']['rows']
BR = {}
for (nm, code), row in zip(br_codes, bt):
    w = wdi_wide(code)
    yr = max(w.columns)
    v = w[yr].dropna(); v = v[v.index.isin(eco)]
    BR[code] = v
    vs = v[v.index.isin(ss)]
    g = rank_of(v.to_dict(), 'SEN'); r = rank_of(vs.to_dict(), 'SEN')
    der = [nm, f"{v['SEN']:.1f}", f'{vs.mean():.1f}', f'{v.mean():.1f}', rk(g), rk(r), f"{v['CIV']:.1f}", f"{v['GHA']:.1f}", f"{v['MLI']:.1f}"]
    rec('s2-bready-topics/home', f'B-READY {nm} ({yr}) row', ' | '.join(row[1:]), ' | '.join(der[1:]), f'data/raw/wdi/{code}', der == row, f'N={len(v)}, SSA N={len(vs)}')
bp = chart('s2-bready-pillars'); bad = []
for sr in bp['data']['series']:
    for x, y in zip(sr['x'], sr['y']):
        code = {'Regulatory Framework': 'IC.BRE.P1.RF', 'Public Services': 'IC.BRE.P2.PS', 'Operational Efficiency': 'IC.BRE.P3.OE'}[x]
        v = BR[code]
        t = v[v.index.isin(ss)].mean() if sr['iso3'] == 'SSF' else v.get(sr['iso3'])
        if t is None or abs(t - y) > 1e-3:
            bad.append((sr['iso3'], x, y, t))
rec('s2-bready-pillars', 'pillar bars (33 values)', '33 values', f'{len(bad)} differ', 'data/raw/wdi/IC.BRE.P*', not bad, str(bad[:4]))
cov = BR['IC.BRE.P1.RF'].index.isin(ss).sum()
rec('s2-bready-pillars/home', 'B-READY SSA coverage', '27 of 48', f'{cov} of {len(ss)}', 'IC.BRE.P1.RF', cov == 27)
# pillar where furthest below the all-100 average
gaps = {c: BR[c]['SEN'] - BR[c].mean() for c in ['IC.BRE.P1.RF', 'IC.BRE.P2.PS', 'IC.BRE.P3.OE']}
rec('s2-bready-pillars', 'pillar furthest below 100-economy average', 'Public Services', min(gaps, key=gaps.get), 'IC.BRE', min(gaps, key=gaps.get) == 'IC.BRE.P2.PS', str({k: round(v, 2) for k, v in gaps.items()}))
# SEN beats CIV, GHA, MLI on OE; trails CIV and GHA on RF and PS
oe = BR['IC.BRE.P3.OE']; rf = BR['IC.BRE.P1.RF']; ps = BR['IC.BRE.P2.PS']
ok = all(oe['SEN'] > oe[p] for p in ['CIV', 'GHA', 'MLI']) and all(rf['SEN'] < rf[p] and ps['SEN'] < ps[p] for p in ['CIV', 'GHA'])
rec('s2.md', 'beats peers on OE, trails CIV and GHA on RF and PS', 'yes', ok, 'IC.BRE', ok)

# ======================= Doing Business =======================
def db_json(code):
    j = json.load(open(f'{ROOT}/data/raw/doing_business/{code}.json'))
    out = []
    for r in j[1]:
        out.append((r['countryiso3code'], r['country']['id'], r['country']['value'], int(r['date']), r['value']))
    return pd.DataFrame(out, columns=['iso3', 'id2', 'name', 'year', 'v'])


names = regions().set_index('iso3').country


def national(df, year):
    d = df[(df.year == year) & df.v.notna()]
    # national records: name equals the regions.csv name, or the only record for that iso3
    keep = []
    for iso, g in d.groupby('iso3'):
        if len(g) == 1:
            keep.append(g.iloc[0])
        else:
            m = g[g.name == names.get(iso, '')]
            if len(m) == 1:
                keep.append(m.iloc[0])
            else:
                keep.append(g.iloc[0]); print('ambiguous', iso, g.name.tolist())
    return pd.DataFrame(keep).set_index('iso3').v


ease_rk = national(db_json('IC.BUS.EASE.XQ'), 2019)
ease_sc = national(db_json('IC.BUS.EASE.DFRN.XQ.DB1719'), 2019)
tab_rk = national(db_json('TRD.ACRS.BRDR.RK.DB19'), 2019)
tab_sc = national(db_json('TRD.ACRS.BRDR.DB1619.DFRN'), 2019)
print('DB ranked', len(ease_rk), 'scored', len(ease_sc), 'TAB ranked', len(tab_rk), 'scored', len(tab_sc))
dbrows = chart('s2-doing-business')['data']['rows']
ssr = ease_rk[ease_rk.index.isin(ss)]; sstr = tab_rk[tab_rk.index.isin(ss)]
for row in dbrows[:5]:
    iso = {'Senegal': 'SEN', "Côte d'Ivoire": 'CIV', 'Ghana': 'GHA', 'Mali': 'MLI'}.get(row[0], 'MUS')
    der = [row[0], f'{ease_sc[iso]:.1f}', f'{int(ease_rk[iso])} of {len(ease_rk)}', rk(rank_of(ssr.to_dict(), iso, higher_better=False)),
           f'{tab_sc[iso]:.1f}', f'{int(tab_rk[iso])} of {len(tab_rk)}', rk(rank_of(sstr.to_dict(), iso, higher_better=False))]
    rec('s2-doing-business', f'DB 2020 row {row[0]}', ' | '.join(row[1:]), ' | '.join(der[1:]), 'data/raw/doing_business/*.json', der == row)
avg_e = ease_sc[ease_sc.index.isin(ss)].mean(); avg_t = tab_sc[tab_sc.index.isin(ss)].mean()
rec('s2-doing-business', 'SSA average ease / TAB score', f'{dbrows[5][1]} / {dbrows[5][4]}', f'{avg_e:.1f} / {avg_t:.1f}', 'doing_business json', f'{avg_e:.1f}' == dbrows[5][1] and f'{avg_t:.1f}' == dbrows[5][4], f'n={ease_sc.index.isin(ss).sum()}')
best = ssr.idxmin()
rec('s2-doing-business', 'best in SSA', 'Mauritius', best, 'doing_business json', best == 'MUS')
rer = ease_sc[ease_sc.index.isin(ease_rk.index)].rank(ascending=False, method='min')
rec('s2-doing-business', 're-rank scores of ranked = official', '0 differences', int((rer != ease_rk.reindex(rer.index)).sum()), 'doing_business json', int((rer != ease_rk.reindex(rer.index)).sum()) == 0)
allr = ease_sc.rank(ascending=False, method='min')
rec('s2 takeaways', 're-rank all 191 scores puts SEN at', 124, int(allr['SEN']), 'doing_business json', int(allr['SEN']) == 124 and len(ease_sc) == 191)

# ======================= poverty and Gini =======================
pov = wdi_wide('SI.POV.DDAY'); gini = wdi_wide('SI.POV.GINI')
arch = json.load(open(f'{ROOT}/data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json'))
ar = []
for r in arch['source']['data']:
    v = {x['concept']: x['id'] for x in r['variable']}
    if r['value'] is not None:
        ar.append((v['Country'], int(v['Time'][2:]), r['value']))
arw = pd.DataFrame(ar, columns=['iso3', 'year', 'v']).pivot(index='iso3', columns='year', values='v')


def latest_from(tab, y0=2015):
    cols = [c for c in tab.columns if c >= y0]
    lv = tab[cols].ffill(axis=1).iloc[:, -1].dropna()
    return lv[lv.index.isin(eco)]


for cid, tab, shown, rshown, ssa_y, ssa_shown in [('s2-poverty-300', pov, 17.9, ('114 of 151', '11 of 44'), 2021, 46.2), ('s2-poverty-215', arw, 9.9, ('102 of 140', '7 of 40'), 2019, 36.7)]:
    lv = latest_from(tab)
    g = rank_of(lv.to_dict(), 'SEN', higher_better=False); r = rank_of(lv[lv.index.isin(ss)].to_dict(), 'SEN', higher_better=False)
    rec(cid + '/home', 'SEN 2021 rate; ranks', f'{shown}; {rshown[0]}; {rshown[1]}', f"{tab.loc['SEN', 2021]:.2f}; {rk(g)}; {rk(r)}", 'SI.POV.DDAY' if cid.endswith('300') else 'wdi_archive v202504', round(tab.loc['SEN', 2021], 1) == shown and rk(g) == rshown[0] and rk(r) == rshown[1])
    rec(cid + '/home', f'SSA rate {ssa_y}', ssa_shown, round(tab.loc['SSF', ssa_y], 3), 'raw', round(tab.loc['SSF', ssa_y], 1) == ssa_shown, f"last SSF year {tab.loc['SSF'].dropna().index.max()}")
    c = chart(cid); bad = []
    for sr in c['data']['series']:
        for x, y in zip(sr['x'], sr['y']):
            t = tab.loc[sr['iso3']].get(x, np.nan)
            if y is None:
                continue
            if pd.isna(t) or round(t, 1) != y:
                bad.append((sr['iso3'], x, y, t))
        # every non-null raw value from the chart's first year should be plotted
        raw_years = [y for y, v in tab.loc[sr['iso3']].dropna().items() if y >= 2000]
        shown_years = [x for x, y in zip(sr['x'], sr['y']) if y is not None]
        if sr['iso3'] != 'SSF' and [y for y in raw_years if y >= min(shown_years)] != shown_years:
            bad.append((sr['iso3'], 'years', shown_years, raw_years))
    rec(cid, 'plotted values', f'{sum(1 for s in c["data"]["series"] for y in s["y"] if y is not None)} values', f'{len(bad)} differ', 'raw', not bad, str(bad[:4]))
for yy, sh in [(2011, 53.3), (2018, 19.1)]:
    rec('s2-poverty-300', f'SEN {yy}', sh, round(pov.loc['SEN', yy], 2), 'SI.POV.DDAY', round(pov.loc['SEN', yy], 1) == sh)
for yy, sh in [(2011, 41.0), (2018, 9.2)]:
    rec('s2-poverty-215', f'SEN {yy}', sh, round(arw.loc['SEN', yy], 2), 'wdi_archive', round(arw.loc['SEN', yy], 1) == sh)
lv = latest_from(gini)
g = rank_of(lv.to_dict(), 'SEN', higher_better=False); r = rank_of(lv[lv.index.isin(ss)].to_dict(), 'SEN', higher_better=False)
med = lv[lv.index.isin(ss)].median()
rec('s2-gini/home', 'Gini 2021; ranks; SSA median (n)', '36.2; 90 of 151; 14 of 44; 38.4 (44)', f"{gini.loc['SEN', 2021]:.2f}; {rk(g)}; {rk(r)}; {med:.2f} ({lv.index.isin(ss).sum()})", 'SI.POV.GINI', round(gini.loc['SEN', 2021], 1) == 36.2 and rk(g) == '90 of 151' and rk(r) == '14 of 44' and round(med, 1) == 38.4)
rec('s2-gini', 'Gini 2018', 38.3, round(gini.loc['SEN', 2018], 2), 'SI.POV.GINI', round(gini.loc['SEN', 2018], 1) == 38.3)
c = chart('s2-gini'); bad = []
for sr in c['data']['series']:
    for x, y in zip(sr['x'], sr['y']):
        if y is None:
            continue
        t = gini.loc[sr['iso3']].get(x, np.nan)
        if pd.isna(t) or round(t, 1) != y:
            bad.append((sr['iso3'], x, y, t))
rec('s2-gini', 'plotted values', 'all', f'{len(bad)} differ', 'SI.POV.GINI', not bad, str(bad))

df = pd.DataFrame(R)
df.to_csv('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r2_results_s2_gov.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 120); pd.set_option('display.max_rows', 500)
print(df[['where', 'what', 'shown', 'derived', 'match']].to_string())
print(df[df.match != 'match'][['where', 'what', 'shown', 'derived', 'note']].to_string())
