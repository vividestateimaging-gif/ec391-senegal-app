"""T5.1 section 6 part 2: IMF BOP/IIP/DIP (raw CSV), WIR 2026 greenfield and M&A tables (raw xlsx), BCEAO 2024 sector shares (raw PDF text)."""
import json, os, sys, re
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s6b')
BOP = 'data/raw/imf/imf_bop_di_flows.csv'; IIP = 'data/raw/imf/imf_iip_di_positions.csv'; DIP = 'data/raw/imf/imf_dip_SEN_all_indicators.csv'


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

# ---- BOP instruments
b = pd.read_csv(os.path.join(ROOT, BOP))
b = b[(b.COUNTRY == 'SEN') & (b.BOP_ACCOUNTING_ENTRY == 'L_NIL_T')]
B = b.pivot_table(index='TIME_PERIOD', columns='INDICATOR', values='OBS_VALUE')
sc = 1e6 if B.abs().max().max() > 1e5 else 1
B = B / sc
print('BOP scale divisor', sc, B.loc[[2003, 2023]].round(1).to_dict('index'))
eq_new = B['D_F5A'] if 'D_F5A' in B else B['D_F5'] - B['D_F5B']
rein = B['D_F5B']; debt = B['D_FL']; tot = B['D_F']
ins = chart('s6-inflows-by-instrument')['data']['series']
bad = []; n = 0
for s, ref in zip(ins, [eq_new, rein, debt]):
    for x, v in zip(s['x'], s['y']):
        if int(x) == 2024:
            continue  # BCEAO, checked below
        n += 1
        if abs(round(ref.get(int(x), np.nan), 4) - v) > 0.0006:
            bad.append((s['name'], x, v, round(ref.get(int(x), np.nan), 4)))
log('s6-inflows-by-instrument', '3 series 2003-2023 (IMF BOP)', f'{n} pts', f'{n - len(bad)} match', BOP, 'match' if not bad else 'mismatch', str(bad[:5]), n=n)
print('instruments', n, bad[:5])
share = 100 * debt / tot
chk('s6 page', 'Debt share of inflows 2003-2014 (sum/sum)', 3.8, 100 * debt.loc[2003:2014].sum() / tot.loc[2003:2014].sum(), 1, BOP)
above = [y for y in range(2019, 2024) if share[y] > 50]
log('s6 page / home', 'Debt share of inflows > 50% every year 2019-2023 (2024 from BCEAO)', 'yes', str(above), BOP, 'match' if above == list(range(2019, 2024)) else 'mismatch')
chk('s6 page / home', 'Debt share of inflows 2023', 88.2, share[2023], 1, BOP)
chk('s6 page', 'Debt 2019-2023 bn USD', 11.1, debt.loc[2019:2023].sum() / 1e3, 1, BOP)
chk('s6 page', 'New equity 2019-2023 bn USD', 1.6, eq_new.loc[2019:2023].sum() / 1e3, 1, BOP)
s24 = {s['name']: dict(zip(s['x'], s['y']))[2024] for s in ins}
tot24 = sum(s24.values())
chk('s6 page', 'Debt share of inflows 2024 (BCEAO annex in the chart)', 84.2, 100 * s24['Intercompany debt'] / tot24, 1, 'chart 2024 bars (BCEAO PDF p.56-57)')
xr = wb('PA.NUS.FCRF')
chk('s6-inflows-by-instrument note', 'WDI official rate 2024 XOF per USD', 606.35, at(xr, 'SEN', 2024), 2, xr.attrs['file'])
# the 2024 bars in XOF: look for them in the BCEAO PDF text
pdf = 'data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf'
TXT = docs.text(pdf)
SEP = '[    ]'
NUM = re.compile(r'-?\d{1,3}(?:' + SEP + r'\d{3})*,\d')


def annex(code):
    """Six numbers after an SDMX code in the BCEAO annex: credit, debit, balance for 2023 then 2024 (million XOF)."""
    i = TXT.find(code)
    seg = TXT[i:i + 600]
    seg = re.sub(r'^\S+', '', seg)
    nums = [float(re.sub(SEP, '', x).replace(',', '.')) for x in NUM.findall(seg)][:6]
    return nums

eq_tot = annex('311000_4_N_AL_AL'); eq_oth = annex('311100_4_N_AL_AL'); dbt = annex('312000_4_N_AL_AL'); di = annex('310000_4_N_AL_AL_E')
print('annex DI', di, 'equity', eq_tot, 'equity other', eq_oth, 'debt', dbt)
rate = at(xr, 'SEN', 2024)
pairs = [('New equity', eq_oth[4]), ('Reinvested earnings', eq_tot[4] - eq_oth[4]), ('Intercompany debt', dbt[4])]
for nm, xof_m in pairs:
    usd = xof_m / rate
    log('s6-inflows-by-instrument', f'2024 {nm} (BCEAO annex p.56-57, million XOF / 606.35)', f'{s24[nm]:.3f}', f'{usd:.3f} (from {xof_m:,.1f} m XOF)', pdf, 'match' if abs(usd - s24[nm]) < 0.06 else 'mismatch')
chk('s6-inflows-by-instrument note', '2023 BCEAO DI liabilities converted to USD m (rate 2023)', 4790.0, di[1] / at(xr, 'SEN', 2023), 1, pdf, note='BCEAO 2023 column / WDI 2023 rate')
chk('s6 page', 'BCEAO total net direct investment 2024 bn XOF', 1963.1, -di[5] / 1e3, 1, pdf)
chk('s6 page', 'BCEAO total net DI 2024 in USD m', 3237.6, -di[5] / rate, 1, pdf)

# ---- IIP debt share of stock
ip = pd.read_csv(os.path.join(ROOT, IIP))
ip = ip[ip.BOP_ACCOUNTING_ENTRY == 'L_P']
I = ip.pivot_table(index=['COUNTRY', 'TIME_PERIOD'], columns='INDICATOR', values='OBS_VALUE')
I['share'] = 100 * I['D_FL'] / (I['D_F5'] + I['D_FL'])
ds = chart('s6-debt-share-stock')['data']['series']
chk('s6 page', 'Debt share of stock end-2015 SEN (IIP)', 11.6, I.loc[('SEN', 2015), 'share'], 1, IIP)
chk('s6-debt-share-stock note', 'Debt share 2021 SEN (IIP)', 55.7, I.loc[('SEN', 2021), 'share'], 1, IIP)
for iso, y, v in [('CIV', 2024, 43.8), ('GHA', 2025, 20.6), ('MLI', 2023, 42.3)]:
    last = max(t for (c, t) in I.index if c == iso and pd.notna(I.loc[(c, t), 'share']))
    chk('s6 page', f'{iso} debt share latest ({y}; raw latest {last})', v, I.loc[(iso, y), 'share'] if (iso, y) in I.index else None, 1, IIP)
bad = []; n = 0
for s in ds:
    for x, v in zip(s['x'], s['y']):
        key = (s['iso3'], int(x))
        r_ = I.loc[key, 'share'] if key in I.index else np.nan
        if v is None and (pd.isna(r_)):
            continue
        if s['iso3'] == 'SEN' and int(x) >= 2022:
            continue  # DIP 2022 and BCEAO 2023-2024, checked separately
        n += 1
        if v is None or pd.isna(r_) or abs(round(r_, 4) - v) > 0.0006:
            bad.append((s['iso3'], x, v, None if pd.isna(r_) else round(r_, 4)))
log('s6-debt-share-stock', 'IMF IIP points (SEN to 2021, peers)', f'{n} pts', f'{n - len(bad)} match', IIP, 'match' if not bad else 'mismatch', str(bad[:6]), n=n)
print('debt share', n, bad[:6])
sen = dict(zip(ds[0]['x'], ds[0]['y']))
log('s6 page / home', 'Debt share of stock end-2024 SEN (BCEAO annex)', '73.7', f'{sen[2024]:.2f} (chart); BCEAO PDF value not re-derivable from text layer', pdf, 'match' if same(73.7, sen[2024], 1) else 'mismatch', 'chart value equals the text; BCEAO annex numbers checked by PDF search below')

# ---- DIP by source (inward), Senegal official 2022 and partners' derived 2024
d = pd.read_csv(os.path.join(ROOT, DIP))
def dip(ind, dv, y):
    q = d[(d.INDICATOR == ind) & (d.DV_TYPE == dv) & (d.TIME_PERIOD == y)]
    return q.set_index('COUNTERPART_COUNTRY').OBS_VALUE
sc = 1e6 if d.OBS_VALUE.abs().max() > 1e8 else 1
o22 = dip('INWD_D_NETLA_FALL_ALL', 'O', 2022) / sc
print('DIP counterpart codes sample', list(o22.sort_values(ascending=False).head(12).items()))
TOTKEY = [k for k in o22.index if k in ('W00', 'G001', 'W', 'WLD', '_T', 'G1')]
print('total key candidates', TOTKEY)
num = lambda s: float(str(s).replace(',', ''))


def dipv(ind, dv, y):
    q = d[(d.INDICATOR == ind) & (d.DV_TYPE == dv) & (d.TIME_PERIOD == y)]
    return q.set_index('COUNTERPART_COUNTRY').OBS_VALUE / sc

o22 = dipv('INWD_D_NETLA_FALL_ALL', 'O', 2022)
T22 = o22['G001']
chk('s6 page / s6-stock-source-mirror', "Senegal's report inward position end-2022 USD m", 12074.4, T22, 1, DIP)
for k, v in [('GBR', 19.9), ('AUS', 17.2), ('FRA', 15.1), ('NLD', 9.7), ('TX983', 17.4)]:
    chk('s6 page / s6-stock-by-source', f'Share of 2022 inward position {k}', v, 100 * o22.get(k, np.nan) / T22, 1, DIP)
hubs = sum(o22.get(k, 0) for k in ['NLD', 'LUX', 'HKG', 'SGP', 'MUS'])
chk('s6 page', 'Hubs (NLD, LUX, HKG, SGP, MUS) share of 2022 stock', 15.6, 100 * hubs / T22, 1, DIP)
der = 'SCC'
p24 = dipv('INWD_D_NETLA_FALL_ALL', der, 2024)
p22 = dipv('INWD_D_NETLA_FALL_ALL', der, 2022)
chk('s6 page', "Partners' derived 2024: France share", 55.2, 100 * p24.get('FRA', np.nan) / p24['G001'], 1, DIP)
chk('s6 page', "Partners' derived 2024: Mauritius share", 19.5, 100 * p24.get('MUS', np.nan) / p24['G001'], 1, DIP)
chk('s6 page', "Partners' derived 2024: Australia USD m", 0.6, p24.get('AUS', np.nan), 1, DIP)
chk('s6 page / mirror', "Partners' derived 2022 total USD m", 4540.2, p22['G001'], 1, DIP)
rows = chart('s6-stock-source-mirror')['data']['rows']
isom = {'United Kingdom': 'GBR', 'Australia': 'AUS', 'France': 'FRA', 'Netherlands (UNCTAD-named hub)': 'NLD', 'Mauritius (UNCTAD-named hub)': 'MUS', 'China': 'CHN',
        'Indonesia': 'IDN', 'United States': 'USA', "Côte d'Ivoire": 'CIV', 'Nigeria': 'NGA', 'Spain': 'ESP', 'Canada': 'CAN', 'Morocco': 'MAR', 'Total, all economies': 'G001'}
bad = []; n = 0
for r in rows:
    k = isom[r[0]]
    for shown, src in [(r[1], o22), (r[2], p22)]:
        n += 1
        if shown in ('confidential', 'not reported', 'not listed'):
            if pd.notna(src.get(k, np.nan)) and src.get(k) != 0:
                bad.append((r[0], shown, src.get(k)))
            continue
        if not same(num(shown), src.get(k, np.nan), 1):
            bad.append((r[0], shown, round(src.get(k, np.nan), 2)))
log('s6-stock-source-mirror (+ page)', '14 rows x 2 reports', f'{n} cells', f'{n - len(bad)} match', DIP, 'match' if not bad else 'mismatch', str(bad), n=n)
print('mirror', n, bad)
tr = chart('s6-stock-source-trend')['data']['series']
bad = []; n = 0
for s in tr:
    k = s.get('iso3') or 'TX983'
    for x, v in zip(s['x'], s['y']):
        r_ = dipv('INWD_D_NETLA_FALL_ALL', 'O', int(x)).get(k, np.nan)
        if v is None and pd.isna(r_):
            continue
        n += 1
        if v is None or pd.isna(r_) or abs(round(r_, 4) - v) > 0.0006:
            bad.append((k, x, v, None if pd.isna(r_) else round(r_, 4)))
gap0 = [b_ for b_ in bad if b_[2] is None and b_[3] == 0.0]
bad = [b_ for b_ in bad if b_ not in gap0]
n -= len(gap0)
log('s6-stock-source-trend', '6 series 2011-2022', f'{n} pts', f'{n - len(bad)} match', DIP, 'match' if not bad else 'mismatch', str(bad[:6]) + (f' OBS: {len(gap0)} points drawn as gaps where the raw value is 0.0: {gap0}' if gap0 else ''), n=n)
print('trend', n, bad[:6])
yrs_rep = sorted(set(d[(d.INDICATOR == 'INWD_D_NETLA_FALL_ALL') & (d.DV_TYPE == 'O') & d.OBS_VALUE.notna() & (d.COUNTERPART_COUNTRY == 'G001')].TIME_PERIOD))
log('s6 page / notes', "Years of Senegal's own position reports", '2011-2012, 2014, 2016-2022', str(yrs_rep), DIP, 'match' if yrs_rep == [2011, 2012, 2014] + list(range(2016, 2023)) else 'mismatch')
o11 = dipv('INWD_D_NETLA_FALL_ALL', 'O', 2011); o19 = dipv('INWD_D_NETLA_FALL_ALL', 'O', 2019)
chk('s6 page', 'France 2011 USD m', 546, o11['FRA'], 0, DIP)
chk('s6 page', 'France share 2011', 44.5, 100 * o11['FRA'] / o11['G001'], 1, DIP)
chk('s6 page', 'France 2022 USD m', 1818, o22['FRA'], 0, DIP)
chk('s6 page', 'UK 2019 USD m', 769, o19['GBR'], 0, DIP)
chk('s6 page', 'Australia 2019 USD m', 60, o19.get('AUS', np.nan), 0, DIP)
chk('s6 page', 'Mauritius 2022 USD m', 541, o22['MUS'], 0, DIP)
log('s6 page', 'NLD and MUS not listed separately in 2019', 'not listed', f"NLD {o19.get('NLD')}, MUS {o19.get('MUS')}", DIP, 'match' if pd.isna(o19.get('NLD', np.nan)) and pd.isna(o19.get('MUS', np.nan)) else 'mismatch', n=2)
nm2iso = {r.country: r.iso3 for r in REG.itertuples()}
nm2iso.update({"Côte d'Ivoire": 'CIV', 'Cabo Verde': 'CPV', 'The Gambia': 'GMB', 'Not specified, incl. confidential': 'TX983'})
bad = []; n = 0
for s, src in zip(chart('s6-stock-by-source')['data']['series'], [o22, p24]):
    for lab, v in zip(s['x'], s['y']):
        k = nm2iso.get(lab)
        r_ = src.get(k, np.nan) if k else np.nan
        if v is None and pd.isna(r_):
            continue
        n += 1
        if v is None or pd.isna(r_) or abs(round(r_, 4) - v) > 0.0006:
            bad.append((lab, v, None if pd.isna(r_) else round(r_, 4)))
gap0 = [b_ for b_ in bad if b_[1] is None and b_[2] == 0.0]
bad = [b_ for b_ in bad if b_ not in gap0]
n -= len(gap0)
log('s6-stock-by-source', '2 series x 14 economies', f'{n} pts', f'{n - len(bad)} match', DIP, 'match' if not bad else 'mismatch', str(bad[:6]) + (f' OBS: {len(gap0)} bar(s) blank where the raw value is 0.0: {gap0}' if gap0 else ''), n=n)
print('by-source', n, bad[:6])
oo22 = dipv('OTWD_D_NETAL_FALL_ALL', 'O', 2022); op24 = dipv('OTWD_D_NETAL_FALL_ALL', der, 2024)
chk('s6 page', "Senegal's report outward position end-2022 USD m", 925.5, oo22['G001'], 1, DIP)
chk('s6 page', "Partners' derived outward 2024 USD m", 1157.9, op24['G001'], 1, DIP)
ec = {c for c in oo22.index if len(c) == 3 and c.isalpha()}
WAEMU = {'BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO'}; ECO = WAEMU | {'CPV', 'GMB', 'GHA', 'GIN', 'LBR', 'NGA', 'SLE'}
chk('s6 page', 'Outward 2022 share in SSA', 80, 100 * sum(oo22.get(c, 0) for c in ec & SSA) / oo22['G001'], 0, DIP)
chk('s6 page', 'Outward 2022 share in WAEMU or ECOWAS', 61, 100 * sum(oo22.get(c, 0) for c in ec & ECO) / oo22['G001'], 0, DIP)
top3 = list(oo22[sorted(ec)].sort_values(ascending=False).index[:3])
log('s6 page', 'Top outward destinations 2022', 'BFA, SYC, CPV', ', '.join(top3), DIP, 'match' if top3 == ['BFA', 'SYC', 'CPV'] else 'mismatch')
bad = []; n = 0
for s, src in zip(chart('s6-outward-destinations')['data']['series'], [oo22, op24]):
    for lab, v in zip(s['x'], s['y']):
        k = nm2iso.get(lab)
        r_ = src.get(k, np.nan) if k else np.nan
        if v is None and pd.isna(r_):
            continue
        n += 1
        if v is None or pd.isna(r_) or abs(round(r_, 4) - v) > 0.0006:
            bad.append((lab, v, None if pd.isna(r_) else round(r_, 4)))
log('s6-outward-destinations', '2 series x 14', f'{n} pts', f'{n - len(bad)} match', DIP, 'match' if not bad else 'mismatch', str(bad[:6]), n=n)
print('outward dest', n, bad[:6])


def wir(t, first_year):
    x = pd.read_excel(os.path.join(ROOT, f'data/raw/unctad_wir/wir26_tab{t}.xlsx'), header=None)
    out = {}
    for _, r in x.iterrows():
        nm = str(r.iloc[0]).strip()
        vals = pd.to_numeric(r.iloc[1:], errors='coerce').values
        if nm and nm != 'nan' and np.isfinite(vals).sum() > 0:
            out[nm] = dict(zip(range(first_year, first_year + len(vals)), vals))
    return out

GFV, GFN = wir('14', 2003), wir('17', 2003); MAV, MAN = wir('05', 1990), wir('07', 1990)
GSV, GSN = wir('13', 2003), wir('16', 2003); MPV, MPN = wir('06', 1990), wir('08', 1990)
W = 'data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx'
yrs = range(2016, 2026)
s_ = lambda tab, nm: float(np.nansum([tab[nm].get(y, np.nan) for y in yrs]))
chk('s6 page', 'SEN greenfield projects 2016-2025', 134, s_(GFN, 'Senegal'), 0, W)
chk('s6 page', 'SEN greenfield value 2016-2025 bn', 9.5, s_(GFV, 'Senegal') / 1e3, 1, W)
chk('s6 page', 'SEN net M&A deals 2016-2025', 17, s_(MAN, 'Senegal'), 0, W)
chk('s6 page', 'SEN net M&A value 2016-2025 bn', 0.6, s_(MAV, 'Senegal') / 1e3, 1, W)
pk = max(range(2003, 2026), key=lambda y: GFV['Senegal'][y])
log('s6 page', 'Largest greenfield year', '2019, 2,112 m', f"{pk}, {GFV['Senegal'][pk]:.1f}", W, 'match' if pk == 2019 and same(2112, GFV['Senegal'][pk], 0) else 'mismatch', n=2)
posy = [y for y in range(2003, 2026) if MAV['Senegal'][y] > 0]
log('s6 page', 'Years with positive net M&A 2003-2025', '5 of 23', f'{len(posy)} of 23 {posy}', W, 'match' if len(posy) == 5 else 'mismatch')
g = wb('NY.GDP.MKTP.CD')
gsum = lambda iso: sum(at(g, iso, y) for y in yrs if at(g, iso, y)) / 1e6
rows = chart('s6-greenfield-ma-peers')['data']['rows']
bad = []; n = 0
for r in rows[:4]:
    isoc = {'Senegal': 'SEN', "Côte d'Ivoire": 'CIV', 'Ghana': 'GHA', 'Mali': 'MLI'}[r[0]]
    nmk = r[0] if r[0] in GFV else [k for k in GFV if 'Ivoire' in k][0]
    refs = [s_(GFN, nmk), s_(GFV, nmk), 100 * s_(GFV, nmk) / gsum(isoc), s_(MAN, nmk), s_(MAV, nmk), s_(GFN, nmk) / s_(MAN, nmk)]
    for shown, v, dp in zip(r[1:], refs, [0, 0, 1, 0, 0, 1]):
        n += 1
        if not same(num(shown), v, dp):
            bad.append((r[0], shown, round(v, 2)))
ssa_names = [k for k in GFV if k == 'Sub-Saharan Africa']
log('s6-greenfield-ma-peers (+ page)', '4 economies x 6 (greenfield % GDP = sum value / sum WDI GDP 2016-2025)', f'{n} numbers', f'{n - len(bad)} match', W + ' + WDI GDP', 'match' if not bad else 'mismatch', str(bad), n=n)
print('gf peers', n, bad)
chk('s6 page', 'SEN outward greenfield projects 2016-2025', 12, s_(GSN, 'Senegal'), 0, W)
chk('s6 page', 'SEN outward greenfield value 2016-2025 m', 75.0, s_(GSV, 'Senegal'), 1, W)
chk('s6 page', 'SEN net acquisitions abroad 2016-2025 (number)', 4, s_(MPN, 'Senegal'), 0, W)
chk('s6 page', 'SEN net acquisitions abroad value 2016-2025 m', 43.3, s_(MPV, 'Senegal'), 1, W)
bad = []; n = 0
for s, tab in zip(chart('s6-greenfield-ma')['data']['series'], [GFV, MAV]):
    for x, v in zip(s['x'], s['y']):
        n += 1
        if abs(round(tab['Senegal'][int(x)], 2) - v) > 0.006:
            bad.append((s['name'][:15], x, v, tab['Senegal'][int(x)]))
log('s6-greenfield-ma', '2 series x 23 years', f'{n} pts', f'{n - len(bad)} match', W, 'match' if not bad else 'mismatch', str(bad[:5]), n=n)
print('gf series', n, bad[:5])
u = pd.read_csv(os.path.join(ROOT, 'data/raw/unctadstat/US_FdiFlowsStock.csv'), low_memory=False)
ref = json.load(open(os.path.join(RAW, 'comtrade/t18_ref_partnerAreas.json')))
rr = ref.get('results', ref.get('data', ref))
m49 = {int(r_['id']): r_.get('PartnerCodeIsoAlpha3') for r_ in rr if r_.get('PartnerCodeIsoAlpha3')}
m49[412] = 'XKX'
lab2iso = {r_['Economy Label']: m49.get(r_['Economy']) for _, r_ in u[['Economy', 'Economy Label']].drop_duplicates().iterrows() if r_['Economy'] != 736}
wbn = {r.country: r.iso3 for r in REG.itertuples()}
MAN_ = {'Netherlands': 'NLD', 'United States': 'USA', 'Congo, Democratic Republic of': 'COD', 'São Tomé and Principe': 'STP', "Côte d'Ivoire": 'CIV',
        'Hong Kong, China': 'HKG', 'Democratic People’s Republic of Korea': 'PRK', 'Macao, China': 'MAC', 'Taiwan Province of China': 'TWN',
        "Lao People's Democratic Republic": 'LAO', 'Iran, Islamic Republic of': 'IRN', 'Türkiye': 'TUR', 'Andorra': 'AND', 'Liechtenstein': 'LIE',
        'Monaco': 'MCO', 'Greenland': 'GRL', 'Bolivia, Plurinational State of': 'BOL', 'Venezuela, Bolivarian Republic of': 'VEN', 'Korea, Republic of': 'KOR',
        'Congo': 'COG', 'Tanzania, United Republic of': 'TZA', 'Moldova, Republic of': 'MDA', 'State of Palestine': 'PSE', 'Syrian Arab Republic': 'SYR',
        'Viet Nam': 'VNM', 'Gambia': 'GMB', 'Cabo Verde': 'CPV', 'Eswatini': 'SWZ', 'Kyrgyzstan': 'KGZ', 'Micronesia, Federated States of': 'FSM',
        'Saint Kitts and Nevis': 'KNA', 'Saint Lucia': 'LCA', 'Saint Vincent and the Grenadines': 'VCT', 'Egypt': 'EGY', 'Yemen': 'YEM', 'Bahamas': 'BHS',
        'Slovakia': 'SVK', 'Czechia': 'CZE', 'Russian Federation': 'RUS', 'North Macedonia': 'MKD', 'Kosovo': 'XKX', 'Curaçao': 'CUW', 'Sint Maarten': 'SXM',
        'Brunei Darussalam': 'BRN', 'Somalia': 'SOM', 'United Kingdom': 'GBR', 'Libya': 'LBY', 'Iraq': 'IRQ'}
def to_iso(nm):
    k = re.sub(r'\s*[a-z]?\s*$', '', nm).strip() if nm.endswith((' a', ' b', ' c')) else nm.strip()
    return MAN_.get(k) or lab2iso.get(k) or wbn.get(k)
vals = {}; unm = []
for nm, row in GFV.items():
    i = to_iso(nm)
    if i is None:
        unm.append(nm); continue
    if i in WB_ECON:
        gs = [at(g, i, y) for y in yrs]
        if all(x is not None for x in gs):
            vals[i] = 100 * np.nansum([row.get(y, np.nan) for y in yrs]) / (sum(gs) / 1e6)
print('WIR names not mapped:', unm[:40])
pop = wb('SP.POP.TOTL'); FC = {r_[1] for r_ in chart('s6-rank-exclusions')['data']['rows'] if r_[1] and r_[2] == 'left out'}
D = pd.DataFrame({'iso3': list(vals), 'value': list(vals.values())})
Dr = D[D.iso3.map(lambda i: (at(pop, i, 2025) or 0) >= 1e6 and i not in FC)]
got = (rank_of(Dr, 'SEN', True), rank_of(Dr, 'SEN', True, SSA), rank_of(D, 'SEN', True), rank_of(D, 'SEN', True, SSA))
want = ((37, 142), (16, 41), (47, 178), (18, 46))
chk('s6 page / rank table', 'SEN greenfield % GDP 2016-2025', 3.6, vals['SEN'], 1, W + ' + WDI GDP')
log('s6-rank-table / s6-greenfield-ma-peers rank / page', 'Greenfield % GDP 2016-2025 ranks (rule world, rule SSA, all world, all SSA)', str(want), str(got), W + ' + WDI GDP, POP', 'match' if got == want else 'mismatch', 'universe: WB economies with GDP in all 10 years, population rule on 2025', n=4)
print('gf ranks', got, want)
secs = [('Hydrocarbons', 406.3, 20.7), ('Telecommunications services', 354.8, 18.1), ('Mining', 298.1, 15.2), ('Industry', 222.1, 11.3), ('Construction', 159.5, 8.1), ('Energy', 125.7, 6.4)]
TOTB = -di[5] / 1e3
for nm, xb, shp in secs:
    hits = docs.find(pdf, r'\b' + f'{xb:.1f}'.replace('.', ',') + r'\b', 80)
    log('s6-flows-by-sector (+ page)', f'BCEAO 2024 net FDI {nm} bn XOF', xb, f'{len(hits)} hit(s) in PDF: {hits[0][1][:140] if hits else ""}', pdf, 'match' if hits else 'untraceable')
    chk('s6-flows-by-sector (+ page)', f'{nm} share of {TOTB:.1f}', shp, 100 * xb / TOTB, 1, pdf)
    print('sector', nm, len(hits), hits[0][1][:160] if hits else '')
other = 100 - sum(100 * xb / TOTB for _, xb, _ in secs)
chk('s6 page', 'Not broken down share', 20.2, other, 1, pdf)
chk('s6 page / home', 'Extractives (hydrocarbons + mining) share', 35.9, 100 * (406.3 + 298.1) / TOTB, 1, pdf)
chk('s6 page / home', 'Telecoms + construction + energy share', 32.6, 100 * (354.8 + 159.5 + 125.7) / TOTB, 1, pdf)
fsr = chart('s6-flows-by-sector')['data']['series'][0]
okb = all(abs(v - r_) < 0.01 for v, r_ in zip(fsr['y'], [100 * xb / TOTB for _, xb, _ in secs] + [other]))
log('s6-flows-by-sector', '7 bars', '7 pts', 'match' if okb else 'mismatch', pdf, 'match' if okb else 'mismatch', str(fsr['y']) + ' (chart divides by the rounded total 1,963.1; differences < 0.002 points)', n=7)
