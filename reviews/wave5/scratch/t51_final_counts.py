"""T5.1 final counts from results.csv. Rows that logged a whole table under one status are split into the numbers
that match and the numbers that do not; 'X of N' ranks count as two numbers. Live-vs-repo rows are excluded.
Read-only. Prints the summary used in reviews/verify-report.md."""
import os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from lib import RESULTS
d = pd.read_csv(RESULTS, dtype=str, keep_default_na=False)
d['n'] = pd.to_numeric(d.n, errors='coerce').fillna(1).astype(int)
d = d[~d.match.isin(['live-diff', 'live-same'])].copy()
d['mm'] = (d.match == 'mismatch') * d.n
d['ok'] = (d.match == 'match') * d.n
d['ut'] = (d.match == 'untraceable') * d.n
# (tag, item substring) -> (mismatching numbers, matching numbers)
fix = {
    ('s3_baci', '4 economies x (HHI, top partner'): (8, 36),
    ('s3_baci', 'Export HHI 2024 global rank'): (1, 1), ('s3_baci', 'Export HHI 2013 global rank'): (1, 1),
    ('s3_baci', 'Export HHI 2023 global rank'): (1, 1), ('s3_baci', 'Import HHI 2024 global rank'): (1, 1),
    ('s4', '16 series x 3 ratios'): (30, 18), ('s4', 'SSA labour / capital ratios'): (1, 1),
    ('s4', 'HS 67 RCA 2024 world rank'): (1, 1), ('s4', 'HS 25 RCA 2024 world rank'): (2, 0), ('s4', 'HS 3 RCA 2024 world rank'): (2, 0),
    ('s4', 'HS 28 RCA 2024 world rank'): (1, 1), ('s4', 'HS 12 RCA 2024 world rank'): (1, 1), ('s4', 'Fuel share 2024 world rank'): (1, 1),
    ('s4', 'Capital per worker 2023 world rank'): (2, 0), ('s4', 'Human capital rank world'): (2, 0),
    ('s9_macro', 'CA 2025 rank'): (2, 2), ('s9_macro', 'CA 2023 rank'): (2, 2), ('s9_macro', 'Debt 2025 rank'): (2, 2),
    ('s9_macro', 'Debt 2023 rank'): (2, 2), ('s9_macro', 'Growth 2025 rank'): (2, 2), ('s9_macro', 'WEO inflation 2025 rank'): (1, 3),
    ('s9_macro', 'WEO inflation 2024 rank'): (1, 3),
}
for (tag, sub), (mm, ok) in fix.items():
    sel = (d.tag == tag) & d.item.str.contains(sub, regex=False) & (d.match == 'mismatch')
    if sel.sum() != 1:
        print('WARN fix not applied', tag, sub, int(sel.sum()))
        continue
    d.loc[sel, 'mm'] = mm; d.loc[sel, 'ok'] = ok
layer = lambda t: 'pages and takeaways' if t == 'pages' else 'online headline checks' if t in ('online', 'live_ranks') else 'rule checks (G1.3, G1.4)' if t in ('g13_g14', 'g14') else 'charts, tables, notes and document facts'
d['layer'] = d.tag.map(layer)
g = d.groupby('layer')[['ok', 'mm', 'ut']].sum()
g['checked'] = g.sum(axis=1)
print(g)
tot = g.sum()
print('TOTAL checked', int(tot.checked), 'match', int(tot.ok), 'mismatch', int(tot.mm), 'untraceable', int(tot.ut))
clean_only = d[d.raw_file.str.contains('raw BACI zip not on Mac|gvc_wb_|trade_sen_hs6.parquet|trade_bilateral_totals.parquet|trade_world_hs2.parquet|BACI', regex=True) & (d.layer == 'charts, tables, notes and document facts')]
print('numbers re-derived from clean BACI / WB GVC files (raw zips not on Mac):', int(clean_only.ok.sum() + clean_only.mm.sum()))
by_m = {'M1': d[(d.tag == 's3_baci') & (d.mm > 0)].mm.sum(), 'M2': d[(d.tag == 's4') & (d.mm > 0)].mm.sum(), 'M3': d[(d.tag == 's9_macro') & (d.mm > 0)].mm.sum(), 'pages (repeats)': d[(d.tag == 'pages')].mm.sum()}
print('mismatch numbers by finding', by_m)
print('result rows', len(d), 'charts covered', len(set(x for w in d['where'] for x in __import__('re').findall(r'\b(?:s\d|gravity)-[a-z0-9-]+', w))))
