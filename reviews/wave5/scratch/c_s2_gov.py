"""T5.1 section 2 indices: WGI, CPI, LPI, B-READY, Doing Business, index-ranks summary. Re-derived from data/raw only."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import xlsx_strict_read as XR
start('s2_gov')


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


def table(cid):
    c = chart(cid)['data']
    return c['columns'], c['rows']


def rk(s):
    a, b = str(s).split(' of ')
    return int(a), int(b)

# ================= WGI =================
DIMS = [('VA', 'Voice and Accountability'), ('PV', 'Political Stability'), ('GE', 'Government Effectiveness'),
        ('RQ', 'Regulatory Quality'), ('RL', 'Rule of Law'), ('CC', 'Control of Corruption')]
cols, rows = table('s2-wgi-ranks')
trow = {r[0]: r for r in rows}
wgi_reg25 = {}
radar = {s['iso3']: s for s in chart('s2-wgi-radar')['data']['series']}
radar_ok = radar_tot = 0; radar_bad = []
for code, lab in DIMS:
    est = wb(f'GOV_WGI_{code}.EST', 'wgi'); sc = wb(f'GOV_WGI_{code}.SC', 'wgi')
    E = est[~est.iso3.isin(AGG)]
    unknown = sorted(set(E.iso3) - set(REG.iso3))
    if unknown:
        print('WGI codes not in regions.csv:', code, unknown)
    e25 = yearframe(E, 2025)
    g = rank_of(e25, 'SEN', True)
    r = rank_of(e25, 'SEN', True, SSA)
    r05 = rank_of(yearframe(E, 2005), 'SEN', True, SSA)
    row = trow[lab]
    chk('s2-wgi-ranks', f'WGI {lab} estimate 2025', float(row[1]), at(est, 'SEN', 2025), 2, est.attrs['file'])
    chk('s2-wgi-ranks / page / home / index-ranks', f'WGI {lab} score 2025', float(row[2]), at(sc, 'SEN', 2025), 1, sc.attrs['file'])
    s25 = yearframe(sc, 2025)
    avg = s25[s25.iso3.isin(SSA)].value.mean()
    chk('s2-wgi-ranks / page', f'WGI {lab} SSA average score 2025 (n={int(s25.iso3.isin(SSA).sum())})', float(row[3]), avg, 1, sc.attrs['file'])
    rchk('s2-wgi-ranks / page / home / index-ranks', f'WGI {lab} global rank 2025', rk(row[4]), g, est.attrs['file'])
    rchk('s2-wgi-ranks / page / home / index-ranks', f'WGI {lab} SSA rank 2025', rk(row[5]), r, est.attrs['file'])
    rchk('s2-wgi-ranks', f'WGI {lab} SSA rank 2005', rk(row[6]), r05, est.attrs['file'])
    for k, iso in [(7, 'CIV'), (8, 'GHA'), (9, 'MLI')]:
        rchk('s2-wgi-ranks / page', f'WGI {lab} {iso} SSA rank 2025', rk(row[k]), rank_of(e25, iso, True, SSA), est.attrs['file'])
    # score-based ranks should equal estimate-based ranks
    gs = rank_of(s25[~s25.iso3.isin(AGG)], 'SEN', True)
    if gs != g:
        print('NOTE score rank differs from estimate rank', lab, gs, g)
    wgi_reg25[lab] = (r, g)
    # radar values
    for iso, s in radar.items():
        vals = s.get('values')
        idx = [d for d in chart('s2-wgi-radar')['data'].get('axes', chart('s2-wgi-radar')['data'].get('categories', []))]
        # values are in DIMS order if the chart has no explicit axes
        v = vals[[d for d, _ in DIMS].index(code)] if vals else None
        ref = avg if iso == 'SSF' else at(sc, iso, 2025)
        radar_tot += 1
        if v is not None and ref is not None and abs(round(ref, 4) - v) < 0.0006:
            radar_ok += 1
        else:
            radar_bad.append((iso, code, v, ref))
    if code == 'RL':
        # best year since 2005, regional ranks by year
        by = {y: rank_of(yearframe(E, y), 'SEN', True, SSA) for y in range(2005, 2026)}
        best = min(v[0] for v in by.values())
        best_years = [y for y, v in by.items() if v[0] == best]
        log('s2 page / s2-wgi-rule-of-law takeaway', 'RL best regional rank year since 2005', '2005 (7 of 47)', f'{best_years} ({best})', est.attrs['file'], 'match' if best_years == [2005] and best == 7 else 'mismatch', str(by))
        # series: scores 2005-2025 for 16 series, SSF = unweighted mean of SSA with a score
        tot = ok = 0; bad = []
        for s in chart('s2-wgi-rule-of-law')['data']['series']:
            for x, y in zip(s['x'], s['y']):
                if y is None:
                    continue
                if s['iso3'] == 'SSF':
                    d = yearframe(sc, int(x)); ref = d[d.iso3.isin(SSA)].value.mean()
                else:
                    ref = at(sc, s['iso3'], int(x))
                tot += 1
                if ref is not None and abs(round(ref, 4) - y) < 0.0006:
                    ok += 1
                else:
                    bad.append((s['iso3'], x, y, ref))
        log('s2-wgi-rule-of-law', 'All 16 series (score 2005-2025, SSF = our mean)', f'{tot} pts', f'{ok} match', sc.attrs['file'], 'match' if ok == tot else 'mismatch', str(bad[:4]), n=tot)
        print('RL series', tot, ok, bad[:4])
log('s2-wgi-radar', 'All radar values (16 series x 6 dims)', f'{radar_tot} pts', f'{radar_ok} match', 'data/raw/wgi/GOV_WGI_*.SC', 'match' if radar_ok == radar_tot else 'mismatch', str(radar_bad[:5]), n=radar_tot)
print('radar', radar_tot, radar_ok, radar_bad[:5])
# above SSA average on all six; above all peers on GE and CC
above = []; peers_beaten = {}
for code, lab in DIMS:
    sc = wb(f'GOV_WGI_{code}.SC', 'wgi'); s25 = yearframe(sc, 2025)
    if at(sc, 'SEN', 2025) > s25[s25.iso3.isin(SSA)].value.mean():
        above.append(code)
    peers_beaten[code] = all(at(sc, 'SEN', 2025) > at(sc, p, 2025) for p in ['CIV', 'GHA', 'MLI'])
log('s2 page / s2-wgi-radar takeaway', 'WGI dims with SEN above SSA average 2025', '6 of 6', f'{len(above)} of 6', 'data/raw/wgi/GOV_WGI_*.SC', 'match' if len(above) == 6 else 'mismatch')
log('s2 page / s2-wgi-radar takeaway', 'Dims where SEN beats all 3 peers', 'GE, CC', str([k for k, v in peers_beaten.items() if v]), 'data/raw/wgi/GOV_WGI_*.SC', 'match' if [k for k, v in peers_beaten.items() if v] == ['GE', 'CC'] else 'mismatch')

# ================= CPI =================
cpi_raw = 'data/raw/ti_cpi/CPI2025_Results.xlsx'
H = XR.read(os.path.join(ROOT, cpi_raw), want=['CPI Historical'])['CPI Historical']
hdr = H[2]
cp = pd.DataFrame([r + [None] * (len(hdr) - len(r)) for r in H[3:]], columns=hdr)
cp = cp[cp['ISO3'].notna()]
cp['year'] = cp['Year'].astype(int)
cp = cp.rename(columns={'ISO3': 'iso3', 'CPI score': 'value'})
cp['value'] = cp['value'].astype(float)
cols, rows = table('s2-cpi-ranks')
diffs_official = 0
for row in rows:
    y = int(row[0])
    d = cp[(cp.year == y) & cp.value.notna()]
    g = rank_of(d, 'SEN', True)
    r = rank_of(d, 'SEN', True, SSA)
    sen = d[d.iso3 == 'SEN'].iloc[0]
    ssa_avg = d[d.iso3.isin(SSA)].value.mean()
    chk('s2-cpi-ranks', f'CPI {y} SEN score', float(row[1]), sen['value'], 0, cpi_raw)
    lo, hi = [float(x) for x in row[2].split(' to ')]
    chk('s2-cpi-ranks', f'CPI {y} CI low', lo, float(sen['Lower CI']), 0, cpi_raw)
    chk('s2-cpi-ranks', f'CPI {y} CI high', hi, float(sen['Upper CI']), 0, cpi_raw)
    chk('s2-cpi-ranks', f'CPI {y} SSA average', float(row[3]), ssa_avg, 0, cpi_raw)
    rchk('s2-cpi-ranks', f'CPI {y} global rank', rk(row[4]), g, cpi_raw)
    rchk('s2-cpi-ranks', f'CPI {y} SSA rank', rk(row[5]), r, cpi_raw)
    chk('s2-cpi-ranks', f'CPI {y} number of sources', float(row[6]), float(sen['Number of sources']), 0, cpi_raw)
    if int(sen['Rank']) != g[0]:
        diffs_official += 1
log('s2-cpi-ranks note', 'Our CPI ranks equal TI published ranks (SEN, all years)', '0 differences', f'{diffs_official} differences', cpi_raw, 'match' if diffs_official == 0 else 'mismatch')
ns = sorted(set(cp[cp.value.notna()].groupby('year').size()))
log('s2 page / s2-cpi-trend note', 'Number of countries scored, min to max 2012-2025', '168 to 182', f'{min(ns)} to {max(ns)}', cpi_raw, 'match' if (min(ns), max(ns)) == (168, 182) else 'mismatch', n=2)
s25 = cp[(cp.year == 2025) & (cp.iso3 == 'SEN')].iloc[0]
log('s2-cpi-trend note', 'SEN 2025 90% CI exact', '44.1 to 47.9', f"{float(s25['Lower CI']):.1f} to {float(s25['Upper CI']):.1f}", cpi_raw, 'match' if (round(float(s25['Lower CI']), 1), round(float(s25['Upper CI']), 1)) == (44.1, 47.9) else 'mismatch', n=2)
sen_sc = cp[cp.iso3 == 'SEN'].set_index('year').value
since15 = sen_sc[sen_sc.index >= 2015]
log('s2 page', 'CPI reached 44 by 2015 and stayed 43-46 since', '44; 43-46', f'{sen_sc[2015]:.0f}; {since15.min():.0f}-{since15.max():.0f}', cpi_raw, 'match' if sen_sc[2015] == 44 and (since15.min(), since15.max()) == (43, 46) else 'mismatch', n=3)
d25 = cp[cp.year == 2025]
for iso, sc_, rr in [('CIV', 43, (10, 48)), ('GHA', 43, (10, 48)), ('MLI', 28, (27, 48))]:
    chk('s2 page / s2-cpi-trend / takeaways', f'CPI 2025 {iso} score', sc_, at(d25, iso, 2025), 0, cpi_raw)
    rchk('s2 page / takeaways', f'CPI 2025 {iso} SSA rank', rr, rank_of(d25, iso, True, SSA), cpi_raw)
best = min(rank_of(cp[cp.year == y], 'SEN', True, SSA)[0] for y in range(2012, 2026))
log('s2-cpi-ranks takeaway', 'Best SSA rank 2012-2025', '6 of 48 (2025)', str(best), cpi_raw, 'match' if best == 6 else 'mismatch')
# trend series
tot = ok = 0; bad = []
for s in chart('s2-cpi-trend')['data']['series']:
    for x, y in zip(s['x'], s['y']):
        if y is None:
            continue
        d = cp[cp.year == int(x)]
        ref = d[d.iso3.isin(SSA)].value.mean() if s['iso3'] == 'SSF' else at(d, s['iso3'], int(x))
        tot += 1
        if ref is not None and abs(round(ref, 4) - y) < 0.0006:
            ok += 1
        else:
            bad.append((s['iso3'], x, y, ref))
log('s2-cpi-trend', 'All 16 series 2012-2025', f'{tot} pts', f'{ok} match', cpi_raw, 'match' if ok == tot else 'mismatch', str(bad[:4]), n=tot)
print('cpi series', tot, ok, bad[:4])

# ================= LPI =================
ISO2 = {r.iso2: r.iso3 for r in REG.itertuples() if r.iso2}
ISO2['TW'] = 'TWN'


def lpi(code):
    """LPI source 66 JSON (full precision). Empty ISO3 mapped from ISO2."""
    fn = f'data/raw/lpi/LP.LPI.{code}.XQ_source66.json'
    d = json.load(open(os.path.join(ROOT, fn)))[1]
    rows = []
    for rec in d:
        if rec['value'] is None:
            continue
        iso = rec['countryiso3code'] or ISO2.get(rec['country']['id'])
        if not iso:
            print('LPI unmapped', rec['country'])
        rows.append((iso, int(rec['date']), float(rec['value'])))
    out = pd.DataFrame(rows, columns=['iso3', 'year', 'value'])
    out.attrs['file'] = fn
    return out

COMP = [('OVRL', 'Overall LPI'), ('CUST', 'Customs'), ('INFR', 'Infrastructure'), ('ITRN', 'International shipments'),
        ('LOGS', 'Logistics competence'), ('TRAC', 'Tracking and tracing'), ('TIME', 'Timeliness')]
cols, rows = table('s2-lpi-ranks')
trow = {r[0]: r for r in rows}
lpi_reg = {}
below = 0
comp_series = {s['iso3']: s for s in chart('s2-lpi-components')['data']['series']}
ctot = cok = 0; cbad = []
for code, lab in COMP:
    sc = lpi(code)
    S = sc[~sc.iso3.isin(AGG)]
    d18 = yearframe(S, 2018)
    row = trow[lab]
    g = rank_of(d18, 'SEN', True); r = rank_of(d18, 'SEN', True, SSA)
    avg = d18[d18.iso3.isin(SSA)].value.mean()
    chk('s2-lpi-ranks', f'LPI 2018 {lab} SEN score', float(row[1]), at(sc, 'SEN', 2018), 2, sc.attrs['file'])
    chk('s2-lpi-ranks', f'LPI 2018 {lab} SSA average (n={int(d18.iso3.isin(SSA).sum())})', float(row[2]), avg, 2, sc.attrs['file'])
    rchk('s2-lpi-ranks / page', f'LPI 2018 {lab} global rank', rk(row[3]), g, sc.attrs['file'])
    rchk('s2-lpi-ranks / page', f'LPI 2018 {lab} SSA rank', rk(row[4]), r, sc.attrs['file'])
    for k, iso in [(5, 'CIV'), (6, 'GHA'), (7, 'MLI')]:
        rchk('s2-lpi-ranks / page', f'LPI 2018 {lab} {iso} SSA rank', rk(row[k]), rank_of(d18, iso, True, SSA), sc.attrs['file'])
    off = wb(f'LP.LPI.{code}.RK', 'lpi')
    o = at(off, 'SEN', 2018)
    if o is not None and int(o) != g[0]:
        print('NOTE official LPI rank differs', lab, o, g)
    if code != 'OVRL' and at(sc, 'SEN', 2018) < avg:
        below += 1
    for iso, s in comp_series.items():
        v = s['y'][[c for c, _ in COMP].index(code)]
        ref = avg if iso == 'SSF' else at(sc, iso, 2018)
        if v is None and ref is None:
            continue
        ctot += 1
        if v is not None and ref is not None and abs(round(ref, 4) - v) < 0.0006:
            cok += 1
        else:
            cbad.append((iso, code, v, ref))
log('s2 page / s2-lpi-ranks takeaway', 'LPI components below SSA average 2018', '5 of 6', f'{below} of 6', 'data/raw/lpi/LP.LPI.*.XQ', 'match' if below == 5 else 'mismatch')
log('s2-lpi-components', 'All bars (15 series x 7 measures)', f'{ctot} pts', f'{cok} match', 'data/raw/lpi/LP.LPI.*.XQ', 'match' if cok == ctot else 'mismatch', str(cbad[:4]), n=ctot)
print('lpi comps', ctot, cok, cbad[:4])
lb = at(wb('LP.LPI.OVRL.RK.LB', 'lpi'), 'SEN', 2018); ub = at(wb('LP.LPI.OVRL.RK.UB', 'lpi'), 'SEN', 2018)
log('s2 page / s2-lpi-components note', 'SEN 2018 LPI rank range (LB, UB)', '115 to 159', f'{lb} to {ub}', 'data/raw/lpi/LP.LPI.OVRL.RK.LB/UB', 'match' if sorted([lb, ub]) == [115, 159] else 'mismatch', n=2)
ov = lpi('OVRL'); O = ov[~ov.iso3.isin(AGG)]
gl = {2007: (101, 150), 2010: (58, 155), 2012: (110, 155), 2014: (101, 160), 2016: (132, 160), 2018: (141, 160)}
rg = {2007: (16, 39), 2010: (2, 36), 2012: (17, 38), 2014: (11, 42), 2016: (26, 40), 2018: (28, 39)}
for y in gl:
    d = yearframe(O, y)
    rchk('s2 page / s2-lpi-trend note', f'LPI {y} global rank', gl[y], rank_of(d, 'SEN', True), ov.attrs['file'])
    rchk('s2-lpi-trend note', f'LPI {y} SSA rank', rg[y], rank_of(d, 'SEN', True, SSA), ov.attrs['file'])
chk('s2 page / s2-lpi-trend', 'LPI 2010 SEN score (peak)', 2.86, at(ov, 'SEN', 2010), 2, ov.attrs['file'])
senl = {y: at(ov, 'SEN', y) for y in gl}
log('s2 page / s2-lpi-trend', 'SEN peak 2010 and lowest 2018 in 6 editions', '2010 peak, 2018 lowest', f'max {max(senl, key=senl.get)}, min {min(senl, key=senl.get)}', ov.attrs['file'], 'match' if max(senl, key=senl.get) == 2010 and min(senl, key=senl.get) == 2018 else 'mismatch')
d23 = yearframe(O, 2023)
log('s2-lpi-trend note', 'LPI 2023 coverage: economies, SSA; SEN absent', '139, 26, absent', f"{len(d23)}, {int(d23.iso3.isin(SSA).sum())}, {'absent' if 'SEN' not in set(d23.iso3) else 'present'}", ov.attrs['file'], 'match' if (len(d23), int(d23.iso3.isin(SSA).sum())) == (139, 26) and 'SEN' not in set(d23.iso3) else 'mismatch', n=3)
tot = ok = 0; bad = []
for s in chart('s2-lpi-trend')['data']['series']:
    for x, y in zip(s['x'], s['y']):
        d = yearframe(O, int(x))
        ref = d[d.iso3.isin(SSA)].value.mean() if s['iso3'] == 'SSF' else at(O, s['iso3'], int(x))
        if y is None and ref is None:
            continue
        tot += 1
        if y is not None and ref is not None and abs(round(ref, 4) - y) < 0.0006:
            ok += 1
        else:
            bad.append((s['iso3'], x, y, ref))
log('s2-lpi-trend', 'All 15 series by edition', f'{tot} pts', f'{ok} match', ov.attrs['file'], 'match' if ok == tot else 'mismatch', str(bad[:4]), n=tot)
print('lpi trend', tot, ok, bad[:4])

# ================= B-READY =================
BR = [('IC.BRE.P1.RF', 'Pillar 1: Regulatory Framework'), ('IC.BRE.P2.PS', 'Pillar 2: Public Services'), ('IC.BRE.P3.OE', 'Pillar 3: Operational Efficiency'),
      ('IC.BRE.BE.OS', 'Topic: Business Entry'), ('IC.BRE.BL.OS', 'Topic: Business Location'), ('IC.BRE.US.OS', 'Topic: Utility Services'),
      ('IC.BRE.LB.OS', 'Topic: Labor'), ('IC.BRE.FS.OS', 'Topic: Financial Services'), ('IC.BRE.IT.OS', 'Topic: International Trade'),
      ('IC.BRE.TX.OS', 'Topic: Taxation'), ('IC.BRE.DR.OS', 'Topic: Dispute Resolution'), ('IC.BRE.MC.OS', 'Topic: Market Competition'),
      ('IC.BRE.BI.OS', 'Topic: Business Insolvency'), ('IC.BRE.IT.P1', 'International Trade, pillar 1: regulations'),
      ('IC.BRE.IT.P2', 'International Trade, pillar 2: public services'), ('IC.BRE.IT.P3', 'International Trade, pillar 3: efficiency of importing and exporting')]
cols, rows = table('s2-bready-topics')
trow = {r[0]: r for r in rows}
bre_reg = {}
pil = {s['iso3']: s for s in chart('s2-bready-pillars')['data']['series']}
ptot = pok = 0; pbad = []
for ind, lab in BR:
    d = wb(ind)
    yrs = sorted(set(d.year))
    y = yrs[-1]
    D = d[(~d.iso3.isin(AGG)) & (d.year == y)]
    row = trow[lab]
    g = rank_of(D, 'SEN', True); r = rank_of(D, 'SEN', True, SSA)
    nssa = int(D.iso3.isin(SSA).sum())
    chk('s2-bready-topics / page / home', f'B-READY {lab} SEN score ({y})', float(row[1]), at(D, 'SEN', y), 1, d.attrs['file'])
    chk('s2-bready-topics / page', f'B-READY {lab} SSA average (n={nssa})', float(row[2]), D[D.iso3.isin(SSA)].value.mean(), 1, d.attrs['file'])
    chk('s2-bready-topics / page', f'B-READY {lab} all-economy average (n={len(D)})', float(row[3]), D.value.mean(), 1, d.attrs['file'])
    rchk('s2-bready-topics / page / home', f'B-READY {lab} global rank', rk(row[4]), g, d.attrs['file'])
    rchk('s2-bready-topics / page / home', f'B-READY {lab} SSA rank', rk(row[5]), r, d.attrs['file'])
    for k, iso in [(6, 'CIV'), (7, 'GHA'), (8, 'MLI')]:
        chk('s2-bready-topics', f'B-READY {lab} {iso} score', float(row[k]), at(D, iso, y), 1, d.attrs['file'])
    bre_reg[lab] = (r, g, y)
    if ind in ('IC.BRE.P1.RF', 'IC.BRE.P2.PS', 'IC.BRE.P3.OE'):
        i = ['IC.BRE.P1.RF', 'IC.BRE.P2.PS', 'IC.BRE.P3.OE'].index(ind)
        for iso, s in pil.items():
            ref = D[D.iso3.isin(SSA)].value.mean() if iso == 'SSF' else at(D, iso, y)
            v = s['y'][i]
            ptot += 1
            if ref is not None and v is not None and abs(round(ref, 4) - v) < 0.0006:
                pok += 1
            else:
                pbad.append((iso, ind, v, ref))
log('s2-bready-pillars', 'All bars (11 series x 3 pillars)', f'{ptot} pts', f'{pok} match', 'data/raw/wdi/IC.BRE.P*', 'match' if pok == ptot else 'mismatch', str(pbad[:4]), n=ptot)
print('bready pillars', ptot, pok, pbad[:4], 'year', bre_reg)
# B-READY SSA coverage 27 of 48
d = wb('IC.BRE.P1.RF'); D = yearframe(d[~d.iso3.isin(AGG)], sorted(set(d.year))[-1])
log('home / s2 page', 'B-READY covers N economies / SSA economies', '100 / 27 of 48', f'{len(D)} / {int(D.iso3.isin(SSA).sum())}', d.attrs['file'], 'match' if (len(D), int(D.iso3.isin(SSA).sum())) == (100, 27) else 'mismatch', n=2)
# topic best/worst regional rank among the ten topics
topics = {lab: v[0][0] for lab, v in bre_reg.items() if lab.startswith('Topic:')}
best = min(topics, key=topics.get); worst = max(topics, key=topics.get)
log('s2 page / s2-bready-topics takeaway', 'Best and worst regional topic', 'Labor 4 of 27; Business Entry 14 of 27', f'{best} {topics[best]}; {worst} {topics[worst]}', 'data/raw/wdi/IC.BRE.*.OS', 'match' if best == 'Topic: Labor' and topics[best] == 4 and worst == 'Topic: Business Entry' and topics[worst] == 14 and list(topics.values()).count(14) == 1 else 'mismatch', str(topics), n=2)

# ================= Doing Business =================
def dbjson(fn):
    d = json.load(open(os.path.join(RAW, 'doing_business', fn)))[1]
    rows = []
    for rec in d:
        iso = rec['countryiso3code'] or ('TWN' if rec['country']['id'] == 'TW' else '')
        rows.append((iso, rec['country']['value'], int(rec['date']), rec['value']))
    return pd.DataFrame(rows, columns=['iso3', 'cname', 'year', 'value'])

rk_ = dbjson('IC.BUS.EASE.XQ.json'); sc_ = dbjson('IC.BUS.EASE.DFRN.XQ.DB1719.json')
trk = dbjson('TRD.ACRS.BRDR.RK.DB19.json'); tsc = dbjson('TRD.ACRS.BRDR.DB1619.DFRN.json')
names = REG.set_index('iso3').country.to_dict()


def national(df, y):
    d = df[(df.year == y) & (df.iso3 != '')]
    d = d[~d.iso3.isin(AGG)]
    # keep the national row: the row whose name is the WB country name, else the only row
    keep = []
    for iso, g in d.groupby('iso3'):
        if len(g) == 1:
            keep.append(g.iloc[0])
        else:
            m = g[g.cname == names.get(iso)]
            keep.append(m.iloc[0] if len(m) else g.iloc[0])
            if not len(m):
                print('DB duplicate without national name', iso, list(g.cname))
    return pd.DataFrame(keep)

R19 = national(rk_, 2019); R19 = R19[R19.value.notna()]
S19 = national(sc_, 2019); T19 = national(trk, 2019); T19 = T19[T19.value.notna()]; TS19 = national(tsc, 2019)
print('DB ranked economies', len(R19), 'scored', int(S19.value.notna().sum()), 'TAB ranked', len(T19))
cols, rows = table('s2-doing-business')
for row in rows:
    lab = row[0]
    if lab.startswith('Sub-Saharan average'):
        ssa_sc = S19[S19.iso3.isin(SSA)].value.astype(float)
        chk('s2-doing-business', f'DB SSA average score (n={ssa_sc.notna().sum()})', float(row[1]), ssa_sc.mean(), 1, 'data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json')
        tssa = TS19[TS19.iso3.isin(SSA)].value.astype(float)
        chk('s2-doing-business', f'DB TAB SSA average score (n={tssa.notna().sum()})', float(row[4]), tssa.mean(), 1, 'data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json')
        continue
    iso = {'Senegal': 'SEN', "Côte d'Ivoire": 'CIV', 'Ghana': 'GHA', 'Mali': 'MLI'}.get(lab, 'MUS')
    chk('s2-doing-business', f'DB {iso} score 2019', float(row[1]), float(S19[S19.iso3 == iso].value.iloc[0]), 1, 'data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json')
    off = int(R19[R19.iso3 == iso].value.iloc[0])
    rchk('s2-doing-business / page / home', f'DB {iso} global rank (official)', rk(row[2]), (off, len(R19)), 'data/raw/doing_business/IC.BUS.EASE.XQ.json')
    reg = R19[R19.iso3.isin(SSA)].copy(); reg['value'] = reg.value.astype(float)
    rchk('s2-doing-business / page', f'DB {iso} SSA rank (order of official ranks)', rk(row[3]), rank_of(reg, iso, False), 'data/raw/doing_business/IC.BUS.EASE.XQ.json')
    chk('s2-doing-business', f'DB {iso} TAB score 2019', float(row[4]), float(TS19[TS19.iso3 == iso].value.iloc[0]), 1, 'data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json')
    toff = int(T19[T19.iso3 == iso].value.iloc[0])
    rchk('s2-doing-business / page', f'DB {iso} TAB global rank', rk(row[5]), (toff, len(T19)), 'data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json')
    treg = T19[T19.iso3.isin(SSA)].copy(); treg['value'] = treg.value.astype(float)
    rchk('s2-doing-business / page', f'DB {iso} TAB SSA rank', rk(row[6]), rank_of(treg, iso, False), 'data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json')
best = R19[R19.iso3.isin(SSA)].sort_values('value').iloc[0].iso3
log('s2-doing-business', 'Best in SSA', 'Mauritius', best, 'data/raw/doing_business/IC.BUS.EASE.XQ.json', 'match' if best == 'MUS' else 'mismatch')

# ================= index-ranks summary =================
cols, rows = table('s2-index-ranks')
quarter = lambda r, n: 'in the top quarter' if r / n <= 0.25 else 'in the upper half' if r / n <= 0.5 else 'in the lower half' if r / n <= 0.75 else 'in the bottom quarter'
qbad = []
for row in rows:
    r, n = rk(row[4])
    if quarter(r, n) != row[5]:
        qbad.append((row[0], row[4], row[5]))
log('s2-index-ranks', 'Place-in-region label for 14 rows (rank / N quarters)', '14 labels', f'{14 - len(qbad)} consistent', 'derived from ranks', 'match' if not qbad else 'mismatch', str(qbad), n=14)
current = [r for r in rows if not r[0].startswith('Doing Business')]
topq = [r[0] for r in current if rk(r[4])[0] / rk(r[4])[1] <= 0.25]
gov = [r for r in current if r[0].startswith('WGI') or r[0].startswith('Corruption')]
gq = [r[0] for r in gov if rk(r[4])[0] / rk(r[4])[1] <= 0.25]
mid = [r[0] for r in current if 0.25 < rk(r[3])[0] / rk(r[3])[1] <= 0.75]
bot = [r[0] for r in current if rk(r[3])[0] / rk(r[3])[1] > 0.75]
log('s2 page / s2-index-ranks takeaway / takeaways', 'Top-quarter count of current measures; governance', '7 of 12; 6 of 7', f'{len(topq)} of {len(current)}; {len(gq)} of {len(gov)}', 'derived from re-derived ranks', 'match' if (len(topq), len(current), len(gq), len(gov)) == (7, 12, 6, 7) else 'mismatch', n=2)
log('s2 page / takeaways', 'Worldwide: middle two quarters count; bottom quarter', '11 of 12; LPI', f'{len(mid)} of {len(current)}; {bot}', 'derived from re-derived ranks', 'match' if len(mid) == 11 and len(bot) == 1 and bot[0].startswith('Logistics') else 'mismatch', n=2)
