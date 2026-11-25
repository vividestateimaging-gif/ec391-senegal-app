"""T5.1 section 9 macro: IMF WEO / Africa REO DataMapper JSON (raw), WDI JSON (raw), derived indices, ranks, note numbers.
Read-only on the project."""
import json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s9_macro')
DM = 'data/raw/imf/datamapper/imf_datamapper_{}.json'


def imf(ind):
    d = json.load(open(os.path.join(ROOT, DM.format(ind))))['values'][ind]
    return {iso: {int(y): float(v) for y, v in s.items() if v is not None} for iso, s in d.items()}


def wdij(ind):
    d = json.load(open(os.path.join(ROOT, f'data/raw/worldbank/wdi_{ind}_2000-2025.json')))[1]
    out = {}
    for r in d:
        if r['value'] is not None:
            out.setdefault(r['countryiso3code'], {})[int(r['date'])] = float(r['value'])
    return out


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 3), raw, 'match' if ok else 'mismatch', note, n)
    if not ok:
        print('MISMATCH', where, item, shown, val)


def series_cmp(cid, sname, ref, raw, tol=None, dp=4):
    s = [x for x in chart(cid)['data']['series'] if x['name'] == sname][0]
    n = ok = 0; bad = []
    for x, y in zip(s['x'], s['y']):
        if y is None:
            continue
        n += 1
        r = ref.get(int(x))
        t = tol if tol is not None else 10 ** (-dp) * 0.5 + 1e-9
        if r is not None and abs(r - y) <= t:
            ok += 1
        else:
            bad.append((x, y, r))
    log(cid, f'series {sname!r}', f'{n} pts', f'{ok} match', raw, 'match' if ok == n else 'mismatch', str(bad[:5]), n=n)
    if bad:
        print('SERIES MISMATCH', cid, sname, bad[:5])
    return s

CA = imf('BCA_NGDPD'); DEBT = imf('GGXWDG_NGDP'); GR = imf('NGDP_RPCH'); INF = imf('PCPIPCH'); BAL = imf('GGXCNL_NGDP')
BT = imf('BT_GDP'); BX = imf('BX_GDP'); TT = imf('TTT'); FDI = imf('BFD_GDP'); REV = imf('GGRXG_GDP'); NOG = imf('NGDPXO_RPCH')
REER = imf('EREER'); NEER = imf('ENEER')
R = lambda ind: DM.format(ind)
# ---------- series
for iso, nm in [('SEN', 'Current account (IMF WEO)')]:
    series_cmp('s9-current-account', nm, CA['SEN'], R('BCA_NGDPD'), dp=1)
series_cmp('s9-current-account', 'Trade balance, goods and services (IMF Africa REO)', BT['SEN'], R('BT_GDP'))
for s in chart('s9-current-account')['data']['series']:
    if s['iso3'] in ('CIV', 'GHA', 'MLI'):
        series_cmp('s9-current-account', s['name'], CA[s['iso3']], R('BCA_NGDPD'), dp=1)
series_cmp('s9-debt', 'Senegal (IMF WEO, general government)', DEBT['SEN'], R('GGXWDG_NGDP'), dp=1)
for s in chart('s9-debt')['data']['series']:
    if s['iso3'] in ('CIV', 'GHA', 'MLI'):
        series_cmp('s9-debt', s['name'], DEBT[s['iso3']], R('GGXWDG_NGDP'), dp=1)
    if s['iso3'] == 'SSF':
        cands = {k: sum(abs(DEBT.get(k, {}).get(int(x), 1e9) - y) for x, y in zip(s['x'], s['y']) if y is not None) for k in ('SSQ', 'SSA', 'AFQ')}
        best = min(cands, key=cands.get)
        print('SSA debt aggregate candidates', cands)
        series_cmp('s9-debt', s['name'] + f' (IMF code {best})', DEBT[best], R('GGXWDG_NGDP'), dp=1) if False else None
        n = len([y for y in s['y'] if y is not None]); okc = cands[best] < 1e-6
        log('s9-debt', f"series {s['name']!r} = IMF aggregate {best}", f'{n} pts', f'{n if okc else 0} match (sum abs diff {cands[best]:.4f})', R('GGXWDG_NGDP'), 'match' if okc else 'mismatch', n=n)
series_cmp('s9-fiscal-balance', 'Revenue excluding grants (IMF Africa REO)', REV['SEN'], R('GGRXG_GDP'))
series_cmp('s9-fiscal-balance', 'Overall fiscal balance (IMF WEO)', BAL['SEN'], R('GGXCNL_NGDP'), dp=1)
series_cmp('s9-growth-split', 'Real GDP growth (IMF)', GR['SEN'], R('NGDP_RPCH'), dp=1)
series_cmp('s9-growth-split', 'Non-oil real GDP growth (IMF)', NOG['SEN'], R('NGDPXO_RPCH'))
reb = lambda d: {y: 100 * v / d[2010] for y, v in d.items()}
series_cmp('s9-rer-under-peg', 'Real effective exchange rate (IMF)', reb(REER['SEN']), R('EREER'), tol=0.001)
series_cmp('s9-rer-under-peg', 'Nominal effective exchange rate (IMF)', reb(NEER['SEN']), R('ENEER'), tol=0.001)
# WDI-based
pi = wdij('FP.CPI.TOTL.ZG'); cpi = wdij('FP.CPI.TOTL')
WR = 'data/raw/worldbank/wdi_{}_2000-2025.json'


def bil(a, b):
    out = {2010: 100.0}; v = 100.0
    for y in range(2011, 2026):
        v = v * (1 + pi[a][y] / 100) / (1 + pi[b][y] / 100)
        out[y] = v
    return out
B = bil('SEN', 'EMU')
series_cmp('s9-rer-under-peg', 'Bilateral real rate vs euro area (ours, from WDI CPIs)', B, WR.format('FP.CPI.TOTL.ZG'), tol=0.001)
FR = {y: 100 * cpi['SEN'][y] / cpi['FRA'][y] * cpi['FRA'][2010] / cpi['SEN'][2010] for y in range(2010, 2026)}
fr_s = [s for s in chart('s9-rer-under-peg')['data']['series'] if 'France' in s['name']]
if fr_s:
    series_cmp('s9-rer-under-peg', fr_s[0]['name'], FR, WR.format('FP.CPI.TOTL'), tol=0.001)
for s in chart('s9-inflation-gap')['data']['series']:
    ref = {y: pi[s['iso3']][y] - pi['EMU'][y] for y in range(2010, 2026)}
    series_cmp('s9-inflation-gap', s['name'], ref, WR.format('FP.CPI.TOTL.ZG'), tol=0.0006)
man = wdij('NV.IND.MANF.ZS'); agr = wdij('NV.AGR.TOTL.ZS'); srv = wdij('NV.SRV.TOTL.ZS')
for nm, d, ind in [('Manufacturing', man, 'NV.IND.MANF.ZS'), ('Agriculture, forestry and fishing', agr, 'NV.AGR.TOTL.ZS'), ('Services', srv, 'NV.SRV.TOTL.ZS')]:
    series_cmp('s9-sector-shares', nm, d['SEN'], WR.format(ind), tol=0.0006)
# ---------- note and takeaway numbers
P = 's9 charts / page'
chk(P, 'CA 2023 / 2024 / 2025 (WEO)', -19.8, CA['SEN'][2023], 1, R('BCA_NGDPD')); chk(P, 'CA 2024', -11.5, CA['SEN'][2024], 1, R('BCA_NGDPD')); chk(P, 'CA 2025', -1.2, CA['SEN'][2025], 1, R('BCA_NGDPD'))
chk('s9-current-account note', 'Exports of G&S % GDP 2023 (REO)', 22.8, BX['SEN'][2023], 1, R('BX_GDP')); chk('s9-current-account note', 'Exports % GDP 2025', 32.4, BX['SEN'][2025], 1, R('BX_GDP'))
chk('s9-current-account note', 'Terms of trade 2022 (2010 = 100)', 93, TT['SEN'][2022], 0, R('TTT')); chk('s9-current-account note', 'Terms of trade 2025', 121, TT['SEN'][2025], 0, R('TTT'))
chk('s9-current-account note', 'Net FDI % GDP 2023 (REO)', 15.4, FDI['SEN'][2023], 1, R('BFD_GDP')); chk('s9-current-account note', 'Net FDI % GDP 2025', 3.3, FDI['SEN'][2025], 1, R('BFD_GDP'))
for y, v in [(2023, 120.6), (2024, 136.1), (2025, 127.7)]:
    chk('s9-debt note', f'WEO debt {y}', v, DEBT['SEN'][y], 1, R('GGXWDG_NGDP'))
chk('s9-debt takeaway', 'Debt 2025 rounded', 128, DEBT['SEN'][2025], 0, R('GGXWDG_NGDP')); chk('s9-debt takeaway', 'Debt 2019', 80, DEBT['SEN'][2019], 0, R('GGXWDG_NGDP'))
chk('s9-debt note', 'Rise 2019-2025, points (about 48)', 48, DEBT['SEN'][2025] - DEBT['SEN'][2019], 0, R('GGXWDG_NGDP'))
for y, v in [(2023, 19.7), (2024, 19.9), (2025, 20.3)]:
    chk('s9-fiscal-balance note', f'Revenue excl. grants {y}', v, REV['SEN'][y], 1, R('GGRXG_GDP'))
chk('s9-fiscal-balance note', 'Deficit 2024 (WEO)', -13.7, BAL['SEN'][2024], 1, R('GGXCNL_NGDP')); chk('s9-fiscal-balance note', 'Deficit 2025', -6.4, BAL['SEN'][2025], 1, R('GGXCNL_NGDP'))
chk('s9-growth-split note', 'Growth 2024', 6.5, GR['SEN'][2024], 1, R('NGDP_RPCH')); chk('s9-growth-split note', 'Growth 2025', 6.7, GR['SEN'][2025], 1, R('NGDP_RPCH'))
chk('s9-growth-split note', 'Non-oil growth 2024', 3.0, NOG['SEN'][2024], 1, R('NGDPXO_RPCH')); chk('s9-growth-split note', 'Non-oil growth 2025', 2.2, NOG['SEN'][2025], 1, R('NGDPXO_RPCH'))
chk('s9-growth-split note', 'Oil contribution 2024 (roughly 3.5)', 3.5, GR['SEN'][2024] - NOG['SEN'][2024], 1, R('NGDP_RPCH'), 'headline minus non-oil')
chk('s9-growth-split note', 'Oil contribution 2025 (roughly 4.5)', 4.5, GR['SEN'][2025] - NOG['SEN'][2025], 1, R('NGDP_RPCH'), 'headline minus non-oil')
chk('s9-growth-split note', 'Non-oil growth avg 2015-2019', 6.2, np.mean([NOG['SEN'][y] for y in range(2015, 2020)]), 1, R('NGDPXO_RPCH'))
rr = lambda d, a, b: 100 * (d[b] / d[a] - 1)
chk('s9-rer-under-peg', 'REER change 2022-2025 %', 8.2, rr(REER['SEN'], 2022, 2025), 1, R('EREER')); chk('s9-rer-under-peg', 'NEER change 2022-2025 %', 13.3, rr(NEER['SEN'], 2022, 2025), 1, R('ENEER'))
chk('s9-rer-under-peg', 'Bilateral real rate change 2022-2025 %', -2.4, rr(B, 2022, 2025), 1, WR.format('FP.CPI.TOTL.ZG')); chk('s9-rer-under-peg note', 'REER change since 2023 %', 5.7, rr(REER['SEN'], 2023, 2025), 1, R('EREER'))
chk('s9-rer-under-peg note', 'Bilateral change since 2023 %', -2.4, rr(B, 2023, 2025), 1, WR.format('FP.CPI.TOTL.ZG'))
chk('s9-what-to-watch', 'Bilateral index 2025', 97.7, B[2025], 1, WR.format('FP.CPI.TOTL.ZG')); chk('s9-what-to-watch', 'REER index 2025 (2010 = 100)', 101.1, 100 * REER['SEN'][2025] / REER['SEN'][2010], 1, R('EREER'))
chk('s9-rer-under-peg note', 'France-only bilateral 2025', 106.5, FR[2025], 1, WR.format('FP.CPI.TOTL')); chk('s9-rer-under-peg note', 'France-only change since 2022 %', 0.3, rr(FR, 2022, 2025), 1, WR.format('FP.CPI.TOTL'))
for y, v in [(2023, 0.0), (2024, -1.5), (2025, -1.0)]:
    chk('s9-inflation-gap note', f'Gap {y}', v, pi['SEN'][y] - pi['EMU'][y], 1, WR.format('FP.CPI.TOTL.ZG'))
chk('s9-inflation-gap note', 'SEN WDI inflation 2025', 1.5, pi['SEN'][2025], 1, WR.format('FP.CPI.TOTL.ZG')); chk('s9-inflation-gap note', 'Euro area 2025', 2.5, pi['EMU'][2025], 1, WR.format('FP.CPI.TOTL.ZG'))
chk('s9-inflation-gap note', 'SEN WEO inflation 2025', 1.4, INF['SEN'][2025], 1, R('PCPIPCH'))
for nm, d, vals in [('Manufacturing', man, [(2015, 17.0), (2023, 14.5), (2025, 13.2)]), ('Services', srv, [(2015, 51.4), (2023, 49.6), (2025, 46.3)]), ('Agriculture', agr, [(2015, 14.3), (2023, 17.4), (2025, 17.1)])]:
    for y, v in vals:
        chk('s9-sector-shares note', f'{nm} {y}', v, d['SEN'][y], 1, 'data/raw/worldbank/wdi_NV.*_2000-2025.json')
# ---------- ranks
AGGS = {'ADVEC', 'AFQ', 'APQ', 'AS5', 'AZQ', 'CAQ', 'CBQ', 'CMQ', 'DA', 'EAQ', 'EDE', 'EEQ', 'EU', 'EUQ', 'EURO', 'MAE', 'MECA', 'MEQ', 'NAQ', 'NMQ', 'OAE', 'OEMDC', 'PIQ', 'SAQ', 'SEQ', 'SMQ', 'SSA', 'SSQ', 'WE', 'WEOWORLD', 'WEQ', 'WHQ'}
MAP = {'UVK': 'XKX', 'WBG': 'PSE'}
REG_NONAGG = set(REG[REG.is_aggregate == 0].iso3)


def rank(d, y, higher, universe):
    vals = {MAP.get(k, k): v[y] for k, v in d.items() if y in v and k not in AGGS}
    vals = {k: v for k, v in vals.items() if k in universe}
    s = vals['SEN']
    r = sum((v > s) if higher else (v < s) for v in vals.values()) + 1
    return r, len(vals)


def both(d, y, higher):
    out = {}
    for name, U in [('WB economies', WB_ECON), ('regions.csv non-aggregates (incl. non-WB)', REG_NONAGG - set(MAP.values()) | set(MAP.keys()) if False else REG_NONAGG)]:
        g = rank(d, y, higher, U); s = rank(d, y, higher, U & SSA)
        out[name] = (g, s)
    return out


def rank_raw(d, y, higher, universe):
    """IMF codes as they are (no UVK->XKX, WBG->PSE mapping), kept if the code is in the universe."""
    vals = {k: v[y] for k, v in d.items() if y in v and k not in AGGS and k in universe}
    s = vals['SEN']
    return sum((v > s) if higher else (v < s) for v in vals.values()) + 1, len(vals)


def rlog(where, item, shown, d, y, higher, raw):
    o = both(d, y, higher)
    wb_ = o['WB economies']
    site_like = (rank_raw(d, y, higher, REG_NONAGG), rank_raw(d, y, higher, REG_NONAGG & SSA))
    fmt = lambda t: f'{t[0][0]} of {t[0][1]} / {t[1][0]} of {t[1][1]}'
    ok_wb = fmt(wb_) == shown; ok_site = fmt(site_like) == shown
    extra = {k: d.get(k, {}).get(y) for k in ('TWN', 'UVK', 'WBG')}
    log(where, item, shown, f'WB economies (UVK->XKX, WBG->PSE mapped): {fmt(wb_)}; IMF codes matched to regions.csv as-is: {fmt(site_like)}', raw, 'match' if ok_wb else 'mismatch',
        '' if ok_wb else (f'M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ranked; values {extra}, SEN {d["SEN"][y]}' if ok_site else 'not reproduced'), n=4)
    print(('OK ' if ok_wb else 'MISMATCH '), item, shown, '| WB:', fmt(wb_), '| site-like:', fmt(site_like), extra, 'SEN', d['SEN'][y])

rlog('s9-current-account rank / note / takeaway / page', 'CA 2025 rank (1 = largest surplus)', '96 of 192 / 15 of 47', CA, 2025, True, R('BCA_NGDPD'))
rlog('s9-current-account note / takeaway', 'CA 2023 rank', '183 of 192 / 46 of 47', CA, 2023, True, R('BCA_NGDPD'))
rlog('s9-debt rank / takeaway / page', 'Debt 2025 rank (1 = lowest)', '181 of 190 / 45 of 46', DEBT, 2025, False, R('GGXWDG_NGDP'))
rlog('s9-debt note', 'Debt 2023 rank', '179 of 190 / 43 of 46', DEBT, 2023, False, R('GGXWDG_NGDP'))
rlog('s9-growth-split rank / takeaway / page', 'Growth 2025 rank (1 = fastest)', '22 of 193 / 8 of 47', GR, 2025, True, R('NGDP_RPCH'))
rlog('s9-inflation-gap rank / takeaway / page', 'WEO inflation 2025 rank (1 = lowest)', '46 of 193 / 11 of 47', INF, 2025, False, R('PCPIPCH'))
rlog('s9-inflation-gap note', 'WEO inflation 2024 rank', '16 of 193 / 2 of 47', INF, 2024, False, R('PCPIPCH'))
# REO SSA-only ranks
def ssa_rank(vals, higher):
    vals = {MAP.get(k, k): v for k, v in vals.items() if MAP.get(k, k) in SSA}
    s = vals['SEN']
    return sum((v > s) if higher else (v < s) for v in vals.values()) + 1, len(vals)
nog = ssa_rank({k: v[2025] for k, v in NOG.items() if 2025 in v}, True)
log('s9-growth-split note', 'Non-oil growth 2025 SSA rank in IMF Africa file (1 = fastest)', '34 of 43', f'{nog[0]} of {nog[1]}', R('NGDPXO_RPCH'), 'match' if nog == (34, 43) else 'mismatch', n=2)
chg = {k: 100 * (v[2025] / v[2022] - 1) for k, v in REER.items() if 2025 in v and 2022 in v}
rer = ssa_rank(chg, False)
log('s9-rer-under-peg rank / note / what-to-watch', 'REER change 2022-2025 SSA rank (1 = smallest real appreciation)', '25 of 42', f'{rer[0]} of {rer[1]}', R('EREER'), 'match' if rer == (25, 42) else 'mismatch', n=2)
print('REO ranks', nog, rer)
# which non-WB territories are in the WEO universe via regions.csv
extra = sorted(k for k in CA if k not in AGGS and k in REG_NONAGG and k not in WB_ECON)
print('WEO codes in regions.csv but not WB economies:', extra, '| IMF codes not in regions.csv:', sorted(k for k in CA if k not in AGGS and k not in REG_NONAGG))
