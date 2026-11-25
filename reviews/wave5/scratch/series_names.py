"""Print series names, iso3, first/last x,y for given charts. Read-only. Usage: series_names.py id1 id2 ..."""
import json, os, sys
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
for cid in sys.argv[1:]:
    c = json.load(open(os.path.join(ROOT, 'charts', cid + '.json')))
    print('==', cid, '|', c.get('type'), '| y_label:', c.get('y_label'), '| units:', c.get('units'))
    for s in c['data'].get('series', []):
        xs, ys = s.get('x', []), s.get('y', [])
        extra = {k: v for k, v in s.items() if k not in ('x', 'y', 'name', 'iso3')}
        print(f"   {s.get('iso3')} | {s.get('name')} | n={len(ys)} | {list(zip(xs, ys))[:2]} .. {list(zip(xs, ys))[-2:]} | {str(extra)[:200]}")
