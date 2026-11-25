"""T5.1 s5 takeaways extras."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s5_extra')
ER = 'data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv'
WBC = 'data/clean/gvc_wb_country_year.csv (WITS raw zips git-ignored, not on Mac)'
eo = pd.read_csv(os.path.join(ROOT, ER)); eo = eo.rename(columns={eo.columns[0]: 'name'})
nm = {'Senegal': 'SEN', 'Ghana': 'GHA', 'Mali': 'MLI', "Cote dIvoire": 'CIV', "Côte d'Ivoire": 'CIV'}
nm2iso = {r.country: r.iso3 for r in REG.itertuples()}
manual = {'Cape Verde': 'CPV', 'DR Congo': 'COD', 'Congo': 'COG', 'Gambia': 'GMB', 'Tanzania': 'TZA', 'Swaziland': 'SWZ', 'Sao Tome and Principe': 'STP',
          'South Sudan': 'SSD', 'Sudan': 'SDN', 'Somalia': 'SOM', 'Ethiopia': 'ETH', 'Eritrea': 'ERI', 'Lesotho': 'LSO'}
eo['iso3'] = eo.name.map(lambda x: nm.get(x, manual.get(x, nm2iso.get(x))))
print('CIV name rows:', list(eo[eo.name.str.contains('Ivoire', na=False)].name))
EXCL = {'Belarus', 'Benin', 'Burkina Faso', 'Congo', 'Eritrea', 'Ethiopia', 'Guinea', 'Guyana', 'Libya', 'Moldova', 'Serbia', 'Sudan', 'Yemen', 'Zimbabwe', 'Former USSR'}
U = eo[(~eo.name.isin(EXCL)) & (eo.name != 'Rest of World')].copy()
U['p'] = 100 * U.GVC2015 / U.VA_exp2015
D = pd.DataFrame({'iso3': U.iso3.fillna(U.name), 'value': U.p})
for iso, g, r in [('GHA', (76, 174), (14, 37)), ('MLI', (155, 174), (36, 37)), ('CIV', (122, 174), (30, 37))]:
    gg, rr = rank_of(D, iso, True), rank_of(D, iso, True, SSA)
    log('s5 takeaways', f'Eora 2015 participation rank {iso} world / SSA', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', f'{gg[0]} of {gg[1]} / {rr[0]} of {rr[1]}', ER, 'match' if (gg, rr) == (g, r) else 'mismatch', n=2)
    print(iso, gg, rr)
s = eo[eo.iso3 == 'SEN'].iloc[0]
vals = (100 * s.FVA2018 / s.VA_exp2018, 100 * s.DVX2018 / s.VA_exp2018, 100 * s.GVC2018 / s.VA_exp2018)
ok = same(11.1, vals[0], 1) and same(31.3, vals[1], 1) and same(42.3, vals[2], 1)
log('s5 takeaways', 'Eora 2018 nowcast SEN backward / forward / participation', '11.1 / 31.3 / 42.3', '%.2f / %.2f / %.2f' % vals, ER, 'match' if ok else 'mismatch', n=3)
wbc = pd.read_csv(os.path.join(CLEAN, 'gvc_wb_country_year.csv'), keep_default_na=False, na_values=[''])
oe = wbc[wbc.wb_source_table == 'tiva']; ew = wbc[wbc.wb_source_table == 'eora']
so = oe[oe.iso3 == 'SEN'].set_index('year'); se = ew[ew.iso3 == 'SEN'].set_index('year')
r1 = (round(so.forwardness.min(), 2), round(so.forwardness.max(), 2)); r2 = (round(se.forwardness.min(), 2), round(se.forwardness.max(), 2))
log('s5 takeaways', 'WB forwardness range SEN, OECD 1995-2022 / Eora 1990-2015', '-0.33 to -0.1 / 0.19 to 0.5', f'{r1} / {r2}', WBC, 'match' if r1 == (-0.33, -0.1) and r2 == (0.19, 0.5) else 'mismatch', n=4)
log('s5 takeaways', 'WB exports SEN 2022 (OECD tables) USD m', '6,240', f'{so.loc[2022].gross_exports:,.0f}', WBC, 'match' if same(6240, so.loc[2022].gross_exports, 0) else 'mismatch')
sh = pd.read_csv(os.path.join(ROOT, 'data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv'))
econ = sorted(set(sh.REF_AREA) & (WB_ECON | NONWB))
d = oe[(oe.year == 2022) & oe.iso3.isin(econ)]
D = pd.DataFrame({'iso3': d.iso3, 'value': d.gvc_share})
g, r = rank_of(D, 'SEN', True), rank_of(D, 'SEN', True, SSA)
log('s5 takeaways', 'WB GVC-related trade share 2022 rank world / SSA', '54 of 80 / 4 of 8', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', WBC, 'match' if (g, r) == ((54, 80), (4, 8)) else 'mismatch', n=2)
print(vals, r1, r2, so.loc[2022].gross_exports, g, r)
