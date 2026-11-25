"""Probe heatmap chart structure and PWT sheet names. Read-only."""
import json, os, sys
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
c = json.load(open(os.path.join(ROOT, 'charts/s4-rca-heatmap.json')))['data']
print('x', c['x'][:20]); print('y', c['y'][:40]); print('z shape', len(c['z']), len(c['z'][0]), c['z'][0][:6]); print('zmid', c.get('zmid'))
f = c['frames']
print('frames type', type(f), (list(f.keys())[:5] if isinstance(f, dict) else [ (k if not isinstance(k, dict) else list(k.keys())) for k in f[:2]]))
if isinstance(f, list):
    print(json.dumps(f[0])[:600])
x = pd.ExcelFile(os.path.join(ROOT, 'data/raw/pwt/pwt110.xlsx'))
print(x.sheet_names)
d = pd.read_excel(x, 'Data', nrows=3)
print(list(d.columns))
