"""Probe FDI raw layouts. Read-only."""
import os, glob
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
for f in ['data/raw/unctadstat/US_FdiFlowsStock.csv', 'data/raw/imf/imf_bop_di_flows.csv', 'data/raw/imf/imf_iip_di_positions.csv',
          'data/raw/imf/imf_dip_SEN_all_indicators.csv', 'data/raw/imf/imf_dip_peers_totals.csv']:
    d = pd.read_csv(os.path.join(ROOT, f), low_memory=False)
    print('=' * 70); print(f, d.shape); print(list(d.columns)[:30]); print(d.head(2).to_string()[:900])
    for c in d.columns:
        if d[c].dtype == object and 1 < d[c].nunique() < 40:
            print('   ', c, list(d[c].unique())[:40])
print(sorted(os.listdir(os.path.join(ROOT, 'data/raw/unctad_wir'))))
print(open(os.path.join(ROOT, 'data/raw/unctadstat/README_T1.4.md')).read())
