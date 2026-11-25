"""T5.1: print text fields (title, subtitle, note, takeaway, rank, axis labels) of charts matching a prefix. Read-only.
Usage: .venv/bin/python reviews/wave5/scratch/t51_text.py <id prefix> [rows]"""
import glob, json, os, sys
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
pre = sys.argv[1]
rows = len(sys.argv) > 2
for f in sorted(glob.glob(os.path.join(ROOT, 'charts', pre + '*.json'))):
    c = json.load(open(f))
    print('=' * 30, c['id'], '|', c.get('type'), '| script', c.get('script'))
    for k in ('title', 'subtitle', 'x_label', 'y_label', 'units', 'note', 'takeaway'):
        if c.get(k):
            print(f'{k}: {c[k]}')
    if c.get('rank'):
        print('rank:', json.dumps(c['rank']))
    for k in ('pending_clearance', 'preliminary'):
        if c.get(k):
            print(f'{k}: {c[k]}')
    if rows and c.get('type') == 'table':
        print('cols:', c['data'].get('columns'))
        for r in c['data'].get('rows', []):
            print('  ', r)
