"""Find UNCTAD economies (2024 inward flow) whose mapped ISO3 is not a WB economy, and WB economies with GDP but no mapped UNCTAD row. Read-only."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
ref = json.load(open(os.path.join(ROOT, 'data/raw/comtrade/t18_ref_partnerAreas.json')))
rr = ref.get('results', ref.get('data', ref))
m49 = {int(r['id']): r.get('PartnerCodeIsoAlpha3') for r in rr if r.get('PartnerCodeIsoAlpha3')}
u = pd.read_csv(os.path.join(ROOT, 'data/raw/unctadstat/US_FdiFlowsStock.csv'), low_memory=False)
d = u[(u.Year == 2024) & (u['Flow Label'] == 'Flow') & (u['Direction Label'] == 'Inward') & u['Millions of US$ at current prices'].notna()].copy()
d['iso3'] = d.Economy.map(m49)
x = d[~d.iso3.isin(WB_ECON)][['Economy', 'Economy Label', 'iso3']]
print(x[x.Economy < 900].to_string())
g = wb('NY.GDP.MKTP.CD'); g24 = set(g[(g.year == 2024) & g.iso3.isin(WB_ECON)].iso3)
print('WB economies with 2024 GDP but no UNCTAD 2024 inflow under my map:', sorted(g24 - set(d.iso3)))
print(u[u['Economy Label'].str.contains('Kosovo|Sudan|Serbia|Channel|Isle', na=False)][['Economy', 'Economy Label']].drop_duplicates().to_string())
