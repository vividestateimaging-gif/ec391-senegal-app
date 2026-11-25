"""Probe: PWT 2023 universe with and without the non-WB economies of regions.csv. Read-only."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
pwt = pd.read_excel(os.path.join(RAW, 'pwt/pwt110.xlsx'), sheet_name='Data')
p = pwt[pwt.year == 2023].set_index('countrycode')
print('PWT 2023 codes not WB econ:', sorted(set(p.index) - WB_ECON), ' of which in regions NONWB:', sorted((set(p.index) - WB_ECON) & NONWB))
for lab, U in [('WB only', WB_ECON), ('WB + NONWB', WB_ECON | NONWB), ('all PWT', set(p.index))]:
    q = p[p.index.isin(U)]
    cpw = (q.cn / q.emp).dropna()
    D = pd.DataFrame({'iso3': cpw.index, 'value': cpw.values})
    base = q[['emp', 'cn', 'cgdpo', 'hc']].dropna(subset=['emp', 'cn', 'cgdpo'])
    hcb = base.dropna(subset=['hc'])
    s = base.loc['SEN']
    lab_r = (s.emp / base.emp.sum()) / (s.cgdpo / base.cgdpo.sum())
    cap_r = (s.cn / base.cn.sum()) / (s.cgdpo / base.cgdpo.sum())
    hum_r = ((s.hc * s.emp) / (hcb.hc * hcb.emp).sum()) / (s.cgdpo / hcb.cgdpo.sum())
    hc = q.hc.dropna(); H = pd.DataFrame({'iso3': hc.index, 'value': hc.values})
    print(lab, 'cpw N', len(cpw), 'rank', rank_of(D, 'SEN', True), 'median', round(float(np.median(cpw))), 'base', len(base), len(hcb),
          'ratios', round(lab_r, 3), round(cap_r, 3), round(hum_r, 3), 'hc rank', rank_of(H, 'SEN', True), 'hc median', round(float(np.median(hc)), 3))
