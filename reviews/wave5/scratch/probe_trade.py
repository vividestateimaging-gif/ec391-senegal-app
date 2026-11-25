"""Probe clean trade files: columns, dtypes, a few rows. Read-only."""
import os, sys, glob
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
for f in ['data/clean/trade_sen_hs6.parquet', 'data/clean/trade_bilateral_totals.parquet', 'data/clean/trade_world_hs2.parquet',
          'data/clean/trade_sen_partner_year.csv', 'data/clean/trade_sen_comtrade_preview.csv', 'data/clean/trade_sen_fuels_hs27.csv',
          'data/clean/trade_peers_totals.csv', 'data/clean/macro_trade.csv', 'data/clean/trade_sen_baci_vs_wdi.csv']:
    p = os.path.join(ROOT, f)
    d = pd.read_parquet(p) if f.endswith('.parquet') else pd.read_csv(p, keep_default_na=False)
    print('=' * 80); print(f, d.shape); print(d.dtypes.to_dict()); print(d.head(3).to_string()[:900])
print(sorted(os.listdir(os.path.join(ROOT, 'data/raw/comtrade'))))
print(open(os.path.join(ROOT, 'config/product_groups.csv')).read()[:3000])
