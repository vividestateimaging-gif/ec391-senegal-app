"""r2: print charts compactly. usage: r2_dump.py <chart id> [<chart id> ...] [--full]"""
import sys, json
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from r2_lib import chart

full = '--full' in sys.argv
meta = '--meta' in sys.argv
ids = [a for a in sys.argv[1:] if not a.startswith('--')]
KEYS = ['id', 'section', 'title', 'subtitle', 'type', 'x_label', 'y_label', 'units', 'rank',
        'pending_clearance', 'script', 'rubric_rows']


def dump(cid):
    c = chart(cid)
    print('=' * 40)
    for k in KEYS:
        if k in c:
            print(f'{k}: {c[k]}')
    print('takeaway:', c.get('takeaway'))
    print('note:', c.get('note'))
    for s in c.get('sources', []):
        print('  source:', s.get('name'), '|', s.get('url'), '|', s.get('retrieved'))
    d = c['data']
    if meta and 'series' in d:
        print('  series:', [(x.get('name'), x.get('iso3'), len(x.get('y', x.get('values', [])))) for x in d['series']])
    elif 'series' in d:
        for s in d['series']:
            xs = s.get('x', d.get('axes')); ys = s.get('y', s.get('values'))
            extra = {k: v for k, v in s.items() if k not in ('x', 'y', 'values', 'name', 'iso3')}
            if full or len(ys or []) <= 30:
                print(f"  [{s.get('name')}|{s.get('iso3')}] x={xs} y={ys} {extra if extra else ''}")
            else:
                print(f"  [{s.get('name')}|{s.get('iso3')}] n={len(ys)} x0={xs[:3]}..{xs[-3:]} y0={ys[:3]}..{ys[-3:]} {list(extra.keys())}")
        if 'axes' in d:
            print('  axes:', d['axes'])
    elif 'rows' in d:
        print('  columns:', d['columns'])
        for r in d['rows']:
            print('  ', r)
    elif 'z' in d:
        print('  x:', d['x']); print('  y:', d['y'])
        for yy, row in zip(d['y'], d['z']):
            print('  ', yy, row)
        if 'frames' in d:
            print('  frames:', list(d['frames'].keys()))
    else:
        print(json.dumps(d)[:3000])
    other = {k: v for k, v in d.items() if k not in ('series', 'rows', 'columns', 'x', 'y', 'z', 'frames', 'axes')}
    if other:
        print('  data extras:', json.dumps(other)[:1500])
    for k in c:
        if k not in KEYS + ['takeaway', 'note', 'sources', 'data']:
            print(f'{k}: {c[k]}')


for cid in ids:
    dump(cid)
