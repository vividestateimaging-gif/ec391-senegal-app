"""T5.1 probe: which gravity-distance-scatter bubbles differ from my (distance, exports) pairs, and how. Read-only."""
import json, os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
BT = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
meta = json.load(open(os.path.join(RAW, 'worldbank/T1.2_wb_country_metadata.json')))[1]
coord = {r['id']: (float(r['latitude']), float(r['longitude'])) for r in meta if r.get('latitude') not in (None, '')}


def hav(a, b, R=6371.0):
    (la1, lo1), (la2, lo2) = coord[a], coord[b]
    p1, p2 = math.radians(la1), math.radians(la2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
f = BT[(BT.exporter_iso3 == 'SEN') & (BT.year == 2024)].groupby('importer_iso3').value_kusd.sum() / 1e3
sc = chart('gravity-distance-scatter')['data']['series']
for s in sc[:2]:
    keys = [k for k in s if k not in ('x', 'y')]
    for i, (x, y) in enumerate(zip(s['x'], s['y'])):
        iso = s['iso3'] if isinstance(s.get('iso3'), str) and len(s['x']) == 1 else None
        lab = s.get('point_name', [None] * len(s['x']))[i] if isinstance(s.get('point_name'), list) else None
        cands = [(p, round(hav('SEN', p), 1), round(v, 4)) for p, v in f.items() if p in coord and abs(v - y) < 0.0006]
        if not cands or all(abs(c[1] - x) > 0.05 for c in cands):
            print(s['name'][:12], lab, x, y, 'candidates by exports:', cands[:3])
print('keys', [k for k in sc[0] if k not in ('x', 'y')], type(sc[0].get('point_name')), str(sc[0].get('point_name'))[:200])
