"""Probe: HHI rank universe (212 vs 208) and manufactures definition. Read-only."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
bt = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
d = bt[bt.year == 2024]
ex = set(d.exporter_iso3)
print('exporters 2024', len(ex), 'in WB_ECON', len(ex & WB_ECON))
print('exporters not WB econ:', sorted(ex - WB_ECON))
print('  of which non-WB economies in regions.csv:', sorted((ex - WB_ECON) & NONWB))
print('  of which aggregates:', sorted((ex - WB_ECON) & AGG))
print('  unknown codes:', sorted(ex - WB_ECON - NONWB - AGG))
nm = d.drop_duplicates('exporter_iso3').set_index('exporter_iso3').exporter_name
for c in sorted(ex - WB_ECON):
    print('   ', c, nm.get(c))
print('WB econ with no BACI exports 2024:', sorted(WB_ECON - ex))

cfg = pd.read_csv(os.path.join(ROOT, 'config/product_groups.csv'), dtype=str, keep_default_na=False)
print(cfg.commodity_or_manufacture.value_counts().to_dict())
man_cfg = set(int(c) for c in cfg[cfg.commodity_or_manufacture.str.startswith('Manuf')].hs2)
rule = set(c for c in range(28, 97) if c != 71 and not (74 <= c <= 81))
print('config manufactures not in note rule:', sorted(man_cfg - rule), ' note rule not in config:', sorted(rule - man_cfg))
print(cfg[['hs2', 'commodity_or_manufacture', 'broad_group', 'sub_group']].to_string()[:200])
hs = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
X = hs[hs.flow == 'export'].copy(); X['ch'] = X.hs2.astype(int)
wh = pd.read_parquet(os.path.join(CLEAN, 'trade_world_hs2.parquet')); wh = wh[~wh.is_world_total]; wh['ch'] = wh.hs2.astype(int)
s = {x['iso3']: dict(zip(x['x'], x['y'])) for x in chart('s3-commodity-shift')['data']['series']}
for iso in ['SEN', 'CIV', 'GHA', 'MLI']:
    for y in (2003, 2013, 2024):
        if iso == 'SEN':
            dd = X[X.year == y]; v = 'value_kusd'
        else:
            dd = wh[(wh.exporter_iso3 == iso) & (wh.year == y)]; v = 'export_value_kusd'
        a = 100 * dd[dd.ch.isin(man_cfg)][v].sum() / dd[v].sum()
        b = 100 * dd[dd.ch.isin(rule)][v].sum() / dd[v].sum()
        # alternative: SEN from world hs2 file too
        dw = wh[(wh.exporter_iso3 == iso) & (wh.year == y)]
        c = 100 * dw[dw.ch.isin(man_cfg)].export_value_kusd.sum() / dw.export_value_kusd.sum()
        print(iso, y, 'shown', s[iso].get(y), 'config', round(a, 4), 'note-rule', round(b, 4), 'config on world_hs2', round(c, 4))
