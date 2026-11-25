"""T5.1 section 9 trade: s9-export-mix (BACI clean HS6 2019-2024, raw Comtrade JSON 2025) and s9-oil-destinations
(BACI 2024 by partner). BACI raw zip is not on the Mac, so BACI is re-derived from data/clean/trade_sen_hs6.parquet. Read-only."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s9_trade')
BR = 'data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac)'
CT = os.path.join(RAW, 'comtrade')
ct = lambda fn: json.load(open(os.path.join(CT, fn)))['data']


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 3), raw, 'match' if ok else 'mismatch', note, n)
    print('OK ' if ok else 'MISMATCH', where, item, shown, val)

h = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
X = h[h.flow == 'export'].copy()
X['hs4'] = X.hs4.astype(str); X['hs2'] = X.hs2.astype(str)


def bmix(y):
    d = X[X.year == y]
    v = lambda m: d[m].value_kusd.sum() / 1e6
    crude = v(d.hs4 == '2709'); gas = v(d.hs4 == '2711'); ref = v(d.hs4 == '2710')
    oth = v(d.hs2 == '27') - crude - gas - ref
    fish = v(d.hs2 == '03'); gold = v(d.hs2 == '71'); tot = d.value_kusd.sum() / 1e6
    return [crude, gas, ref, oth, fish, gold, tot - crude - gas - ref - oth - fish - gold], tot


def ctot(y):
    return [r for r in ct(f'T1.2_comtrade_preview_SEN_{y}_TOTAL.json') if r['flowCode'] == 'X' and r['partnerCode'] == 0 and r['cmdCode'] == 'TOTAL'][0]['primaryValue'] / 1e9


def chs4(y):
    return {r['cmdCode']: r['primaryValue'] / 1e9 for r in ct(f'T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json') if r['flowCode'] == 'X' and r['partnerCode'] == 0}


def cag2(y):
    return {int(r['cmdCode']): r['primaryValue'] / 1e9 for r in ct(f'T1.2_comtrade_preview_SEN_{y}_AG2.json') if r['flowCode'] == 'X' and r['partnerCode'] == 0 and r['aggrLevel'] == 2}


def cmix(y):
    h4 = chs4(y); a2 = cag2(y); tot = ctot(y)
    crude, gas, ref = h4.get('2709', 0), h4.get('2711', 0), h4.get('2710', 0)
    oth = a2.get(27, 0) - crude - gas - ref
    fish = a2.get(3, 0); gold = a2.get(71, 0)
    return [crude, gas, ref, oth, fish, gold, tot - crude - gas - ref - oth - fish - gold], tot

S = chart('s9-export-mix')['data']['series']
bad = []; n = 0
for j, x in enumerate(S[0]['x']):
    ref, tot = (bmix(int(x)) if x.isdigit() else cmix(2025))
    for i, s in enumerate(S):
        n += 1
        if abs(s['y'][j] - ref[i]) > 0.00051:
            bad.append((x, s['name'][:20], s['y'][j], round(ref[i], 4)))
log('s9-export-mix', '7 groups x 7 years (BACI 2019-2024, Comtrade 2025)', f'{n} pts', f'{n - len(bad)} match', BR + ' + data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_{TOTAL,AG2,HS2709-2711_X}.json', 'match' if not bad else 'mismatch', str(bad), n=n)
print('export mix bad', bad)
b23, t23 = bmix(2023); b24, t24 = bmix(2024); c25, t25 = cmix(2025)
chk('s9-export-mix takeaway', 'Crude + gas share 2023 (BACI)', 0.4, 100 * (b23[0] + b23[1]) / t23, 1, BR)
chk('s9-export-mix takeaway', 'Crude + gas share 2024 (BACI)', 13.6, 100 * (b24[0] + b24[1]) / t24, 1, BR)
chk('s9-export-mix takeaway', 'Crude + gas share 2025 (Comtrade)', 28.5, 100 * (c25[0] + c25[1]) / t25, 1, 'Comtrade 2025')
chk('s9-export-mix takeaway', 'Total exports 2025 bn (Comtrade)', 10.0, t25, 1, 'Comtrade 2025')
chk('s9-export-mix note', 'Crude alone 2024 share (BACI)', 13.5, 100 * b24[0] / t24, 1, BR)
chk('s9-export-mix note', 'Crude alone 2025 share (Comtrade)', 26.4, 100 * c25[0] / t25, 1, 'Comtrade 2025')
chk('s9-export-mix note', 'BACI total exports 2024 bn', 6.83, t24, 2, BR); chk('s9-export-mix note', 'BACI crude 2024 bn', 0.92, b24[0], 2, BR)
chk('s9-export-mix note', "Senegal's report total 2024 bn", 6.31, ctot(2024), 2, 'Comtrade 2024'); chk('s9-export-mix note', "Senegal's report crude 2024 bn", 0.76, chs4(2024)['2709'], 2, 'Comtrade 2024')
for y, v in [(2023, 4.2), (2024, 4.3), (2025, 5.7)]:
    hh = chs4(y)
    chk('s9-export-mix takeaway / what-to-watch / home', f'Non-oil exports {y} (total - HS 2709, 2710, 2711; Senegal report)', v, ctot(y) - hh.get('2709', 0) - hh.get('2710', 0) - hh.get('2711', 0), 1, f'Comtrade {y}')
g = X[(X.hs4 == '2711') & X.year.between(2019, 2024)]
sh = g.groupby('year').apply(lambda d: 100 * d[d.hs6.astype(str) == '271113'].value_kusd.sum() / d.value_kusd.sum())
chk('s9-export-mix note', 'HS 271113 minimum share of HS 2711, 2019-2024 (at least 98.7)', 98.7, float(sh.min()), 1, BR, f'by year {sh.round(2).to_dict()}')
# destinations
d24 = X[(X.year == 2024) & (X.hs4 == '2709')]
cr = d24.groupby('partner_iso3').value_kusd.sum() / 1e3
tot = cr.sum()
nm = {'China': 'CHN', 'Netherlands': 'NLD', 'Spain': 'ESP', 'United States': 'USA', 'Germany': 'DEU', 'Italy': 'ITA', 'Gibraltar': 'GIB', 'Mali': 'MLI', 'United Kingdom': 'GBR'}
od = chart('s9-oil-destinations')['data']['series']
small = cr[cr / tot < 0.005]
bad = []
for lab, v in zip(od[0]['x'], od[0]['y']):
    r = small.sum() if lab == 'All others' else cr.get(nm[lab], np.nan)
    if abs(r - v) > 0.0006:
        bad.append((lab, v, round(r, 4)))
log('s9-oil-destinations', 'Crude 2024 by partner (9 bars, partners < 0.5% grouped)', '9 pts', f'{9 - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad) + f' grouped: {list(small.index)}', n=9)
print('crude dest bad', bad, list(small.index))
EUROPE = {'NLD', 'ESP', 'DEU', 'ITA', 'GIB', 'GBR', 'FRA', 'PRT', 'BEL'}
eu = cr[[k for k in cr.index if k in EUROPE]].sum()
chk('s9-oil-destinations note', 'BACI crude total 2024 USD m', 919, tot, 0, BR, f'{len(cr)} partners')
log('s9-oil-destinations note', 'Number of crude partners 2024', '13', str(len(cr)), BR, 'match' if len(cr) == 13 else 'mismatch')
chk('s9-oil-destinations', 'China share %', 63.5, 100 * cr['CHN'] / tot, 1, BR); chk('s9-oil-destinations', 'Europe share % (NLD, ESP, DEU, ITA, GIB, GBR)', 27.6, 100 * eu / tot, 1, BR, f'Europe partners present: {[k for k in cr.index if k in EUROPE]}')
chk('s9-oil-destinations note', 'United States share %', 8.2, 100 * cr['USA'] / tot, 1, BR)
ssa_cr = cr[[k for k in cr.index if k in SSA]].sum()
chk('s9-oil-destinations takeaway', 'Sub-Saharan Africa share of crude %', 0.7, 100 * ssa_cr / tot, 1, BR, f'SSA partners: {[k for k in cr.index if k in SSA]}')
chk('s9-oil-destinations takeaway', 'Netherlands share %', 9.4, 100 * cr['NLD'] / tot, 1, BR); chk('s9-oil-destinations takeaway', 'Spain share %', 8.3, 100 * cr['ESP'] / tot, 1, BR)
f24 = X[(X.year == 2024) & (X.hs2 == '03')].groupby('partner_iso3').value_kusd.sum() / 1e3
ft = f24.sum()
fnm = {"Côte d'Ivoire": 'CIV', 'Spain': 'ESP', 'France': 'FRA', 'Italy': 'ITA', 'Guinea': 'GIN', 'China': 'CHN'}
top = list(f24.sort_values(ascending=False).index[:6])
bad = []
for lab, v in zip(od[1]['x'], od[1]['y']):
    r = ft - f24[[fnm[k] for k in fnm]].sum() if lab == 'All others' else f24.get(fnm[lab], np.nan)
    if abs(r - v) > 0.0006:
        bad.append((lab, v, round(r, 4)))
log('s9-oil-destinations', 'Fish 2024 by partner (6 named + all others)', '7 pts', f'{7 - len(bad)} match', BR, 'match' if not bad and set(top) == set(fnm.values()) else 'mismatch', str(bad) + f' top6 {top}', n=7)
print('fish bad', bad, top)
ECA_EU = set(REG[(REG.region_code == 'ECS')].iso3)
chk('s9-oil-destinations note', 'Fish total 2024 USD m', 422, ft, 0, BR)
chk('s9-oil-destinations', 'Fish to SSA %', 38.5, 100 * f24[[k for k in f24.index if k in SSA]].sum() / ft, 1, BR)
eu_f = f24[[k for k in f24.index if k in ECA_EU]].sum()
chk('s9-oil-destinations', "Fish to Europe % (World Bank Europe & Central Asia region)", 40.2, 100 * eu_f / ft, 1, BR, 'Europe = WB ECS region; check definition if mismatch')
chk('s9-oil-destinations takeaway', "Fish: Cote d'Ivoire share %", 23.9, 100 * f24['CIV'] / ft, 1, BR)
