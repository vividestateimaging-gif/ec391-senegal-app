import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s1_facts')

def apijson(path):
    d = json.load(open(os.path.join(RAW, path)))
    rows = d[1] if isinstance(d, list) else d
    return {int(r['date']): r['value'] for r in rows if r.get('value') is not None}

pop = wdi('SP.POP.TOTL')
pf = 'data/raw/wdi/SP.POP.TOTL/' + os.path.basename(wdi_file('SP.POP.TOTL'))
sen = pop[pop.iso3 == 'SEN'].set_index('year').value
p25, p60 = sen[2025], sen[1960]
d25 = pop[pop.year == 2025]
g, r = ranks(d25, 'SEN', True)
print('pop 2025', p25, 'pop 1960', p60, 'ratio', p25 / p60, 'ranks', g, r)
print('N WB econ with 2025 pop:', len(d25[d25.iso3.isin(WB_ECON)]))
for where in ['home (at a glance)', 's1-facts-table']:
    log(where, 'Population 2025 (million)', '18.9', f'{p25/1e6:.3f}', pf, 'match' if same(18.9, p25 / 1e6, 1) else 'mismatch')
    log(where, 'Population rank SSA 2025 (1 = largest)', '22 of 48', f'{r[0]} of {r[1]}', pf, 'match' if (r == (22, 48)) else 'mismatch')
    log(where, 'Population rank world 2025', '68 of 217', f'{g[0]} of {g[1]}', pf, 'match' if (g == (68, 217)) else 'mismatch')
log('s1-facts-table', 'Population 1960 (million)', '3.3', f'{p60/1e6:.3f}', pf, 'match' if same(3.3, p60 / 1e6, 1) else 'mismatch')
log('s1-facts-table', 'Population 2025 / 1960', '5.7', f'{p25/p60:.3f}', pf, 'match' if same(5.7, p25 / p60, 1) else 'mismatch')
log('s1-facts-table (note)', 'WDI population 2025 exact', '18,931,966', f'{p25:,.0f}', pf, 'match' if round(p25) == 18931966 else 'mismatch')

srf = apijson('wdi/T1.6/SEN_AG.SRF.TOTL.K2.json'); lnd = apijson('wdi/T1.6/SEN_AG.LND.TOTL.K2.json')
urb = apijson('wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json')
print('surface 2024', srf.get(2024), 'land 2024', lnd.get(2024), 'urban 2025', urb.get(2025), 'urban 1960', urb.get(1960))
for where in ['home (at a glance)', 's1-facts-table']:
    log(where, 'Area km2 (2024)', '196,710', f'{srf[2024]:,.0f}', 'data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json', 'match' if round(srf[2024]) == 196710 else 'mismatch')
log('s1-facts-table', 'Land area km2 (2024)', '192,530', f'{lnd[2024]:,.0f}', 'data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json', 'match' if round(lnd[2024]) == 192530 else 'mismatch')
dens = sen[2024] / lnd[2024]
log('s1-facts-table', 'Density 2024 (per km2 land)', '96', f'{dens:.2f}', 'SP.POP.TOTL + AG.LND.TOTL.K2 raw', 'match' if same(96, dens, 0) else 'mismatch')
log('s1-facts-table', 'Urban share 2025 %', '55.8', f'{urb[2025]:.3f}', 'data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json', 'match' if same(55.8, urb[2025], 1) else 'mismatch')
log('s1-facts-table', 'Urban share 1960 %', '22.6', f'{urb[1960]:.3f}', 'data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json', 'match' if same(22.6, urb[1960], 1) else 'mismatch')
print('dens', dens)
