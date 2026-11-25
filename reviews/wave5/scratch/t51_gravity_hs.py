"""T5.1 gravity takeaways: main HS chapter share for the partners named (2020-2024 window and 2024), plus the ratio
numbers in the takeaways read from the verified chart series. Read-only."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('gravity_hs')
h = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
X = h[h.flow == 'export'].copy(); X['hs2'] = X.hs2.astype(str)
BR = 'data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac)'


def top(iso, years):
    d = X[(X.partner_iso3 == iso) & X.year.isin(years)]
    s = d.groupby('hs2').value_kusd.sum()
    return s.idxmax(), 100 * s.max() / s.sum()
items = [('gravity-partner-residuals takeaway', 'AUS', range(2020, 2025), '71', 98), ('gravity-partner-residuals takeaway', 'IND', range(2020, 2025), '28', 76),
         ('gravity-partner-residuals takeaway', 'ARE', range(2020, 2025), '71', 96), ('gravity-predicted-vs-observed takeaway', 'MLI', [2024], '27', 61),
         ('gravity-predicted-vs-observed takeaway', 'CHN', [2024], '27', 57), ('gravity-predicted-vs-observed takeaway', 'IND', [2024], '28', 67)]
for where, iso, yrs, ch, sh in items:
    c, s = top(iso, list(yrs))
    log(where, f'{iso}: main HS chapter and its share ({min(yrs)}-{max(yrs)})', f'HS {ch}, {sh}%', f'HS {c}, {s:.1f}%', BR, 'match' if c == ch and round(s) == sh else 'mismatch', n=2)
    print(iso, c, round(s, 1))
pr = chart('gravity-partner-residuals')['data']['series']
val = {(s['name'][:4], iso): v for s in pr for iso, v in zip(s['x'], s['y'])}
want = [('Size', 'AUS', 403, 0), ('Size', 'IND', 185, 0), ('Size', 'ARE', 93, 0), ('Size', 'MLI', 86.0, 1), ('Full', 'MLI', 1.5, 1), ('Size', 'CIV', 17.6, 1), ('Full', 'CIV', 1.5, 1), ('Size', 'BFA', 14.3, 1), ('Full', 'BFA', 1.3, 1)]
bad = [(k, i, v, val.get((k, i))) for k, i, v, dp in want if not same(v, val.get((k, i)), dp)]
log('gravity-partner-residuals takeaway', 'Ratios quoted: AUS 403, IND 185, ARE 93; MLI 86.0 -> 1.5, CIV 17.6 -> 1.5, BFA 14.3 -> 1.3 (from the series verified in t51_gravity)', '9 numbers', f'{9 - len(bad)} match', BR, 'match' if not bad else 'mismatch', str(bad), n=9)
print('ratio bad', bad)
