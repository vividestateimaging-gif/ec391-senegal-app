"""T5.1 section 6 part 4: remaining numbers in s6 chart notes and takeaways. Read-only on the project."""
import json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s6d')


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 3), raw, 'match' if ok else 'mismatch', note, n)
    print('OK ' if ok else 'MISMATCH', where, item, shown, val)


def flag(where, item, shown, got, ok, raw, note='', n=1):
    log(where, item, shown, got, raw, 'match' if ok else 'mismatch', note, n)
    print('OK ' if ok else 'MISMATCH', where, item, shown, got)

# 1. gross inflows 2024 and six-sector share
fc = pd.read_csv(os.path.join(CLEAN, 'fdi_components.csv'))
pdf24 = 'data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf'
T = docs.text(pdf24)
SP = r'[\s   ]*'
has = lambda pat: bool(re.search(pat, T))
gross = 2012260.8
flag('s6-flows-by-sector note', 'BCEAO gross DI inflows 2024 (annex p.56, 2 012 260,8 m XOF) in PDF text', '2,012.3 bn', 'found' if has('2' + SP + '012' + SP + '260,8') else 'not found', has('2' + SP + '012' + SP + '260,8'), pdf24)
chk('s6-flows-by-sector note', 'Gross inflows 2024 bn XOF', 2012.3, gross / 1e3, 1, pdf24)
six = 406.3 + 354.8 + 298.1 + 222.1 + 159.5 + 125.7
chk('s6-flows-by-sector note', 'Six sectors as % of gross inflows', 77.8, 100 * six / (gross / 1e3), 1, pdf24)

# 2. M&A negative years and years with deals but no value
def wir(t, first_year):
    x = pd.read_excel(os.path.join(ROOT, f'data/raw/unctad_wir/wir26_tab{t}.xlsx'), header=None)
    out = {}
    for _, r in x.iterrows():
        nm = str(r.iloc[0]).strip()
        vals = pd.to_numeric(r.iloc[1:], errors='coerce').values
        if nm == 'Senegal':
            out = dict(zip(range(first_year, first_year + len(vals)), vals))
            raw_cells = dict(zip(range(first_year, first_year + len(vals)), r.iloc[1:].tolist()))
            return out, raw_cells
    return out, {}
MAV, MAVraw = wir('05', 1990)
MAN, MANraw = wir('07', 1990)
neg = [y for y in range(2003, 2026) if pd.notna(MAV.get(y)) and MAV[y] < 0]
flag('s6-greenfield-ma note', 'Net M&A value negative years 2003-2025', '2010, 2016', str(neg), neg == [2010, 2016], 'data/raw/unctad_wir/wir26_tab05.xlsx', n=2)
novalue = [y for y in range(2003, 2026) if pd.notna(MAN.get(y)) and MAN[y] != 0 and (pd.isna(MAV.get(y)) or MAV[y] == 0)]
want = [2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025]
flag('s6-greenfield-ma note', 'Years with net deals counted but no value', '2003, 2005, 2008, 2014, 2018-2019, 2022, 2025', f'{novalue} (value cells: {[MAVraw.get(y) for y in novalue]}; deal counts: {[MAN.get(y) for y in novalue]})', novalue == want, 'data/raw/unctad_wir/wir26_tab05.xlsx + tab07', n=8)
pos = [y for y in range(2003, 2026) if pd.notna(MAV.get(y)) and MAV[y] > 0]
flag('s6-greenfield-ma note', 'Positive net M&A years', '2007, 2013, 2020-2021, 2024', str(pos), pos == [2007, 2013, 2020, 2021, 2024], 'data/raw/unctad_wir/wir26_tab05.xlsx', n=5)

# 3. IMF REO net FDI 2025
reo = json.load(open(os.path.join(RAW, 'imf/datamapper/imf_datamapper_BFD_GDP.json')))
vals = reo['values']['BFD_GDP']['SEN']
chk('s6-inflows-gdp / s6-inflows-usd notes / s6 page', "IMF AFR REO net FDI % of GDP, SEN 2025", 3.3, float(vals['2025']), 1, 'data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json')

# 4. UNCTAD published % vs ours (inward stock, outward stock, outflows)
ref = json.load(open(os.path.join(RAW, 'comtrade/t18_ref_partnerAreas.json')))
UR = 'data/raw/unctadstat/US_FdiFlowsStock.csv'
u = pd.read_csv(os.path.join(ROOT, UR), low_memory=False)
s = u[u['Economy Label'] == 'Senegal']
gdp = wb('NY.GDP.MKTP.CD')
V = 'Millions of US$ at current prices'
P = 'Percentage of Gross Domestic Product'
for flow, dirn, label, claim in [('Stock', 'Inward', 's6-inward-stock-gdp note', 'gap >= 0.05 in 2019-2025'),
                                 ('Stock', 'Outward', 's6-outward-stock-gdp note', 'gap >= 0.05 in 2019-2025'),
                                 ('Flow', 'Outward', 's6-outflows-gdp note', 'within 0.05 in every year')]:
    q = s[(s['Flow Label'] == flow) & (s['Direction Label'] == dirn)].set_index('Year')
    gaps = {}
    for y in range(2003, 2026):
        g = at(gdp, 'SEN', y)
        if y in q.index and g and pd.notna(q.loc[y, V]) and pd.notna(q.loc[y, P]):
            gaps[y] = 100 * q.loc[y, V] * 1e6 / g - q.loc[y, P]
    big = [y for y, v in gaps.items() if abs(v) >= 0.05]
    if claim.startswith('gap'):
        ok = all(y in big for y in range(2019, 2026))
    else:
        ok = not big
    flag(label, f'UNCTAD published % of GDP vs ours ({flow} {dirn}): {claim}', claim, f'years with gap >= 0.05: {big}', ok, UR + ' + WDI GDP', f'max abs gap {max(abs(v) for v in gaps.values()):.3f}')

# 5. DIP confidential lists and stock numbers
DIP = 'data/raw/imf/imf_dip_SEN_all_indicators.csv'
d = pd.read_csv(os.path.join(ROOT, DIP))
nm = {r.iso3: r.country for r in REG.itertuples()}


def conf(ind, y, dv='SCC'):
    q = d[(d.INDICATOR == ind) & (d.DV_TYPE == dv) & (d.TIME_PERIOD == y) & (d.STATUS == 'C')]
    return sorted(set(q.COUNTERPART_COUNTRY))
oc = conf('OTWD_D_NETAL_FALL_ALL', 2024)
want_o = {'ARG', 'AUS', 'BEL', 'CHE', 'CZE', 'HKG', 'HUN', 'LTU', 'ROU', 'SGP', 'SWE', 'UGA', 'USA'}
flag('s6-outward-destinations note', 'Destinations keeping 2024 outward figure confidential (13)', ', '.join(sorted(want_o)), ', '.join(oc), set(oc) == want_o, DIP, n=13)
ic = conf('INWD_D_NETLA_FALL_ALL', 2024)
want_i = {'AUT', 'BEL', 'CHE', 'EST', 'GBR', 'HKG', 'JPN', 'SWE'}
flag('s6-stock-by-source note', 'Investor economies keeping 2024 inward figure confidential (8)', ', '.join(sorted(want_i)), ', '.join(ic), set(ic) == want_i, DIP, n=8)
sc = 1e6


def dv_(ind, y, t='O'):
    q = d[(d.INDICATOR == ind) & (d.DV_TYPE == t) & (d.TIME_PERIOD == y)]
    return (q.set_index('COUNTERPART_COUNTRY').OBS_VALUE / sc)
o11 = dv_('INWD_D_NETLA_FALL_ALL', 2011); o19 = dv_('INWD_D_NETLA_FALL_ALL', 2019); o22 = dv_('INWD_D_NETLA_FALL_ALL', 2022)
chk('s6-stock-source-trend note', 'Total all economies 2011 USD m', 1227.4, o11['G001'], 1, DIP)
chk('s6-stock-source-trend takeaway', 'UK 2022 USD m', 2405, o22['GBR'], 0, DIP)
chk('s6-stock-source-trend takeaway', 'Australia 2022 USD m', 2075, o22['AUS'], 0, DIP)
chk('s6-stock-source-trend takeaway', 'Netherlands 2022 USD m', 1171, o22['NLD'], 0, DIP)
p22 = dv_('INWD_D_NETLA_FALL_ALL', 2022, 'SCC')
chk('s6-stock-source-mirror takeaway', 'Netherlands derived 2022 USD m', 18.1, p22.get('NLD'), 1, DIP)
chk('s6-stock-source-mirror takeaway', "Netherlands official 2022 USD m", 1171.0, o22['NLD'], 1, DIP)
# top 5 at end-2022 (trend chart: 'the 5 largest investors at the end of 2022')
ec22 = o22[[k for k in o22.index if len(k) == 3 and k.isalpha() and k in WB_ECON]].sort_values(ascending=False)
top5 = list(ec22.index[:5])
tr = [s_.get('iso3') or s_.get('name') for s_ in chart('s6-stock-source-trend')['data']['series']]
flag('s6-stock-source-trend', 'Series = 5 largest investors end-2022 (+ unattributed)', str(tr), str(top5), set(top5) <= set(tr), DIP, n=5)
# top 8 of each view in stock-by-source
sb = chart('s6-stock-by-source')['data']['series']
p24 = dv_('INWD_D_NETLA_FALL_ALL', 2024, 'SCC')
ec24 = p24[[k for k in p24.index if len(k) == 3 and k.isalpha() and k in WB_ECON]].sort_values(ascending=False)
top8o = [nm[k] for k in ec22.index[:8]]; top8p = [nm[k] for k in ec24.index[:8]]
xs = sb[0]['x']
flag('s6-stock-by-source note', 'x categories = union of top 8 of each view', str(xs), f'official top8 {top8o}; derived top8 {top8p}', set(top8o) | set(top8p) <= set(xs) | {"Cote d'Ivoire"}, DIP, 'names compared with WB names', n=1)
# outward: partners' 2024 add France, Mali and Guinea
oo22 = dv_('OTWD_D_NETAL_FALL_ALL', 2022); op24 = dv_('OTWD_D_NETAL_FALL_ALL', 2024, 'SCC')
e22 = oo22[[k for k in oo22.index if k in WB_ECON]].sort_values(ascending=False)
e24 = op24[[k for k in op24.index if k in WB_ECON]].sort_values(ascending=False)
print('outward official 2022 top 10', list(e22.round(1).head(10).items()))
print('outward derived 2024 top 10', list(e24.round(1).head(10).items()))
od = chart('s6-outward-destinations')['data']['series']
print('chart x', od[0]['x'])
top3 = list(e24.index[:3])
flag('s6-outward-destinations takeaway', "Partners' 2024 reports led by France, Mali, Guinea", 'FRA, MLI, GIN', f'derived 2024 top 3: {top3}; official 2022 rank of FRA, MLI, GIN: {[list(e22.index).index(k) + 1 if k in e22.index else None for k in ["FRA", "MLI", "GIN"]]}', top3 == ['FRA', 'MLI', 'GIN'], DIP,
     "OBS wording: 'add France, Mali and Guinea' is loose, Mali (5th) and Guinea (6th) are already in Senegal's own 2022 list; only France is new", n=3)
# 6. page citations in the instruments note
for rel, pg, pat in [('data/raw/bceao/bceao_bdp_peg_senegal_2019.pdf', '38', r'filiales.{0,200}(or|p[ée]trol)'),
                     ('data/raw/bceao/bceao_bdp_peg_senegal_2020.pdf', '16', r'p[ée]trol|gazi'),
                     ('data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf', '17', r'p[ée]trol|gazi'),
                     ('data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf', '16', r'hydrocarbure'),
                     ('data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf', '41', r'banque|h[ôo]tel|mini[eè]r'),
                     ('data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf', '44', r'remboursement')]:
    t = docs.text(rel)
    a = t.find(f'[[page {pg}]]'); b = t.find('[[page', a + 5)
    seg = t[a:b]
    m = re.search(pat, seg, re.I | re.S)
    flag('s6-inflows-by-instrument note', f'{os.path.basename(rel)} cited PDF p.{pg} has /{pat}/', f'p.{pg}', re.sub(r'\s+', ' ', seg[max(0, m.start() - 120):m.end() + 120]) if m else 'no hit on page', bool(m), rel)
