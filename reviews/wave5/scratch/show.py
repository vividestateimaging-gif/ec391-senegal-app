"""Print, for one section, each chart's script, clean/raw inputs, rank field and data shape. Read-only.
Usage: .venv/bin/python reviews/wave5/scratch/show.py s2 [chart-id-substring]"""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from lib import ROOT, SCR

sec = sys.argv[1]
sub = sys.argv[2] if len(sys.argv) > 2 else ''
inv = pd.read_csv(os.path.join(SCR, 'inventory.csv'), keep_default_na=False)
inv = inv[inv.chart.str.startswith(sec + '-') & inv.chart.str.contains(sub)]
for _, r in inv.iterrows():
    c = json.load(open(os.path.join(ROOT, 'charts', r.chart + '.json')))
    print('=' * 100)
    print(r.chart, '|', c.get('type'), '| script', r.script)
    print('  clean:', r.clean_files)
    print('  raw  :', r.raw_files[:400])
    if c.get('rank'):
        print('  RANK :', json.dumps(c['rank']))
    d = c.get('data', {})
    if 'series' in d:
        ss = d['series']
        print(f"  {len(ss)} series: " + ', '.join(f"{s.get('iso3') or s.get('name')}({len(s.get('y', []))})" for s in ss))
        for s in ss[:3]:
            xs = s.get('x', [])
            ys = s.get('y', [])
            print(f"  series {s.get('name')!r} iso3={s.get('iso3')} n={len(ys)} x[{xs[:1]}..{xs[-1:]}] y[{ys[:1]}..{ys[-1:]}] keys={sorted(k for k in s if k not in ('x','y'))}")
    elif 'rows' in d:
        print('  table cols', d.get('columns'), 'rows', len(d['rows']))
    else:
        print('  data keys', list(d.keys())[:10])
    for k in ('pending_clearance', 'preliminary', 'highlight'):
        if c.get(k):
            print(f'  {k}:', c[k])
