"""Probe SSA aggregate in s6 charts: which Sudan code reproduces the early years. Read-only."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
ref = json.load(open(os.path.join(ROOT, 'data/raw/comtrade/t18_ref_partnerAreas.json')))
rr = ref.get('results', ref.get('data', ref))
m49 = {int(r['id']): r.get('PartnerCodeIsoAlpha3') for r in rr if r.get('PartnerCodeIsoAlpha3')}
m49[412] = 'XKX'
print('736 ->', m49.get(736), ' 729 ->', m49.get(729), ' 728 ->', m49.get(728))
u = pd.read_csv(os.path.join(ROOT, 'data/raw/unctadstat/US_FdiFlowsStock.csv'), low_memory=False)
V = 'Millions of US$ at current prices'
g = wb('NY.GDP.MKTP.CD'); G = g.pivot_table(index='year', columns='iso3', values='value') / 1e6
shown = {s['iso3']: dict(zip(s['x'], s['y'])) for s in chart('s6-inflows-gdp')['data']['series'] if s['iso3'] == 'SSF'}['SSF']
for drop in [None, 736, 729]:
    d = u[(u['Flow Label'] == 'Flow') & (u['Direction Label'] == 'Inward') & u[V].notna()].copy()
    if drop:
        d = d[d.Economy != drop]
    d['iso3'] = d.Economy.map(m49)
    S = d.groupby(['Year', 'iso3'])[V].sum().unstack()
    out = []
    for y in range(2003, 2012):
        a = S.loc[y].dropna(); b = G.loc[y].dropna()
        k = sorted(set(a.index) & set(b.index) & SSA)
        out.append((y, round(100 * a[k].sum() / b[k].sum(), 4), shown.get(y)))
    print('drop', drop, out)
