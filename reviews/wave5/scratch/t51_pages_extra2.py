"""T5.1 pages, second batch of leftovers. Read-only on the project."""
import json, math, os, sys
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('pages_extra2')


def chk(where, item, shown, val, dp, raw, note='', n=1):
    ok = same(shown, val, dp)
    log(where, item, shown, None if val is None else round(val, max(dp, 0) + 3), raw, 'match' if ok else 'mismatch', note, n)
    print('OK ' if ok else 'MISMATCH', where, item, shown, val)
# gravity PPML p-values and dropped-partner shares (same construction as t51_gravity.py)
BT = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
meta = json.load(open(os.path.join(RAW, 'worldbank/T1.2_wb_country_metadata.json')))[1]
coord = {r['id']: (float(r['latitude']), float(r['longitude'])) for r in meta if r.get('latitude') not in (None, '')}
G = wb('NY.GDP.MKTP.CD').pivot_table(index='iso3', columns='year', values='value')


def hav(a, b):
    (la1, lo1), (la2, lo2) = coord[a], coord[b]
    p1, p2 = math.radians(la1), math.radians(la2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))
imps = BT[BT.year.between(2003, 2024)].groupby('year').importer_iso3.unique()
fl = BT[(BT.exporter_iso3 == 'SEN') & BT.year.between(2003, 2024)].groupby(['year', 'importer_iso3', 'importer_name']).value_kusd.sum().reset_index()
rows = []; dropped = {}
tot = fl.value_kusd.sum()
for y, ps in imps.items():
    for p in ps:
        if p == 'SEN' or not isinstance(p, str):
            continue
        v = float(fl[(fl.year == y) & (fl.importer_iso3 == p)].value_kusd.sum())
        g = G.loc[p, y] if p in G.index and y in G.columns else np.nan
        if p not in coord or pd.isna(g):
            nm = fl[fl.importer_iso3 == p].importer_name.iloc[0] if (fl.importer_iso3 == p).any() else p
            dropped[nm] = dropped.get(nm, 0) + v
            continue
        rows.append((p, y, v, g))
d = pd.DataFrame(rows, columns=['p', 'year', 'x', 'gdp'])
d['lgdp'] = np.log(d.gdp); d['ldist'] = np.log(d.p.map(lambda p: hav('SEN', p)))
B_ = {'MRT', 'MLI', 'GIN', 'GNB', 'GMB'}; E_ = {'BEN', 'BFA', 'CPV', 'CIV', 'GMB', 'GHA', 'GIN', 'GNB', 'LBR', 'MLI', 'NER', 'NGA', 'SLE', 'TGO'}; W_ = {'BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO'}
d['border'] = d.p.isin(B_).astype(int); d['france'] = (d.p == 'FRA').astype(int); d['ecowas'] = d.p.isin(E_).astype(int); d['waemu'] = d.p.isin(W_).astype(int)
d['xm'] = d.x / 1e3
pp = smf.glm('xm ~ lgdp + ldist + border + france + ecowas + waemu + C(year)', data=d, family=sm.families.Poisson()).fit(cov_type='cluster', cov_kwds={'groups': d.p})
chk('analysis/gravity/takeaways.md', 'PPML distance p-value', 0.06, pp.pvalues['ldist'], 2, 'gravity re-estimate (see t51_gravity.py)')
chk('analysis/gravity/takeaways.md', 'PPML ECOWAS p-value', 0.14, pp.pvalues['ecowas'], 2, 'gravity re-estimate')
chk('analysis/gravity/takeaways.md', 'PPML France multiple exp(0.41)', 1.5, math.exp(pp.params['france']), 1, 'gravity re-estimate')
ds = sorted(((v / tot * 100, k) for k, v in dropped.items()), reverse=True)
print('dropped partners', ds[:5])
oth = [s for s, k in ds if 'Other Asia' in k or 'Taiwan' in k]
gib = [s for s, k in ds if 'Gibraltar' in k]
log('analysis/gravity/takeaways.md', 'Largest dropped partners: Other Asia nes 0.11%, Gibraltar 0.05% of exports', '0.11; 0.05', f"{oth[0] if oth else None:.3f}; {gib[0] if gib else None:.3f}; top {[(k, round(s, 3)) for s, k in ds[:3]]}", 'data/clean/trade_bilateral_totals.parquet + WB coordinates + WDI GDP',
    'match' if oth and gib and round(oth[0], 2) == 0.11 and round(gib[0], 2) == 0.05 else 'mismatch', n=2)
# s3 WDI identity: net goods and services = goods net + services net (max relative gap)
gns = wb('BN.GSR.GNFS.CD'); gn = wb('BN.GSR.MRCH.CD'); sx = wb('BX.GSR.NFSV.CD'); sm_ = wb('BM.GSR.NFSV.CD')
gaps = []
for y in range(2003, 2026):
    a = at(gns, 'SEN', y); parts = [at(gn, 'SEN', y), at(sx, 'SEN', y), at(sm_, 'SEN', y)]
    if a is not None and all(p is not None for p in parts):
        gaps.append(abs(a - (parts[0] + parts[1] - parts[2])) / abs(a) * 100)
chk('analysis/s3/takeaways.md', 'WDI identity max relative gap, % (BN.GSR.GNFS.CD vs BN.GSR.MRCH.CD + services net)', 0.006, max(gaps), 3, gns.attrs['file'], f'{len(gaps)} years; with exports minus imports instead of BN.GSR.MRCH.CD the gap is ~0')
# s5 TiVA participation 2022 Cameroon, Angola
sh = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv'))
part = lambda iso: float(sh[(sh.MEASURE == 'EXGR_FVA') & (sh.REF_AREA == iso) & (sh.TIME_PERIOD == 2022)].OBS_VALUE.iloc[0] + sh[(sh.MEASURE == 'FEXGR_DVA') & (sh.REF_AREA == iso) & (sh.TIME_PERIOD == 2022)].OBS_VALUE.iloc[0])
for iso, v in [('CMR', 44.3), ('AGO', 43.7), ('COD', 61.3), ('NGA', 57.0), ('ZAF', 50.3), ('CIV', 38.5), ('STP', 23.9)]:
    chk('analysis/s5/takeaways.md', f'TiVA participation 2022 {iso}', v, part(iso), 1, 'data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv')
# s9 bilateral real rate 2023
pi = {}
for r in json.load(open(os.path.join(RAW, 'worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json')))[1]:
    if r['value'] is not None:
        pi.setdefault(r['countryiso3code'], {})[int(r['date'])] = r['value']
v = 100.0
for y in range(2011, 2024):
    v *= (1 + pi['SEN'][y] / 100) / (1 + pi['EMU'][y] / 100)
chk('analysis/s9/takeaways.md / content/s9.md', 'Bilateral real rate vs euro area 2023 (2010 = 100)', 100.1, v, 1, 'data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json')
