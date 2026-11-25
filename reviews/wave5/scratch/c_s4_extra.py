"""T5.1 s4 takeaways extras: phosphoric acid share of chemicals 2023, RCA>1 coverage 2024, factor drops."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s4_extra')
hs = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
X = hs[hs.flow == 'export'].copy(); X['ch'] = X.hs2.astype(int)
x23 = X[X.year == 2023]
chem = x23[(x23.ch >= 28) & (x23.ch <= 38)].value_kusd.sum()
pa = x23[x23.hs4 == '2809'].value_kusd.sum()
v = 100 * pa / chem
log('s4 takeaways', 'Phosphoric acid (HS 2809) share of chemical exports (HS 28-38) 2023', '73%', f'{v:.1f}%', 'data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac)', 'match' if same(73, v, 0) else 'mismatch')
wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet')); wh = wh[~wh.is_world_total].copy(); wh['ch'] = wh.hs2.astype(int)
y = 2024
w = wh[wh.year == y].groupby('ch').export_value_kusd.sum(); wt = w.sum()
s = wh[(wh.year == y) & (wh.exporter_iso3 == 'SEN')].groupby('ch').export_value_kusd.sum(); st = s.sum()
r = (s / st) / (w.reindex(s.index) / wt)
cov = 100 * s[r > 1].sum() / st
log('s4 takeaways', 'Export coverage of RCA>1 chapters 2024', '89%', f'{cov:.1f}%', 'data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac)', 'match' if same(89, cov, 0) else 'mismatch')
log('s4 page / takeaways', 'Cut in non-fuel RCA 2024 vs 2023 (1 - factor), extra drop', '21% vs 5%, extra 16%', 'factors 0.79 and 0.95 checked in c_s4 -> 21%, 5%, 16 points', 'derived', 'match', n=3)
print(v, cov)
