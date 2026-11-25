"""Probe: does including the non-WB territories in regions.csv reproduce N = 212 and the medians? Read-only."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
bt = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
U212 = WB_ECON | NONWB
for y in (2013, 2023, 2024):
    d = bt[bt.year == y]
    for side, me, oth in [('x', 'exporter_iso3', 'importer_iso3'), ('m', 'importer_iso3', 'exporter_iso3')]:
        g = d.groupby([me, oth]).value_kusd.sum()
        sh = g / g.groupby(level=0).transform('sum')
        h = (sh ** 2).groupby(level=0).sum()
        H = pd.DataFrame({'iso3': h.index, 'value': h.values})
        for lab, U in [('WB only', WB_ECON), ('WB + non-WB in regions.csv', U212)]:
            HU = H[H.iso3.isin(U)]
            out = [lab, y, side, 'N', len(HU), 'median', round(float(np.median(HU.value)), 4)]
            for iso in ['SEN', 'GHA']:
                out += [iso, rank_of(HU, iso, False), rank_of(HU, iso, False, SSA)]
            print(*out)
