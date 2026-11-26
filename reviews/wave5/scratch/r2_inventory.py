"""r2 inventory of all chart JSONs: id, section, type, rank, sources, script, pending, sizes.
Read-only. Prints to stdout."""
import json, glob, os, sys
import pandas as pd

ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
man = pd.read_csv(f'{ROOT}/data/MANIFEST.csv')
man_urls = set(man.url.astype(str))
rows = []
for p in sorted(glob.glob(f'{ROOT}/charts/*.json')):
    c = json.load(open(p))
    d = c.get('data', {})
    if 'series' in d:
        n = sum(len(s.get('y', s.get('values', []))) for s in d['series'])
        shape = f"series:{len(d['series'])}"
    elif 'rows' in d:
        n = len(d['rows']) * len(d.get('columns', []))
        shape = f"table:{len(d['rows'])}x{len(d.get('columns', []))}"
    elif 'z' in d:
        n = sum(len(r) for r in d['z'])
        shape = f"heat:{len(d['y'])}x{len(d['x'])}"
    elif 'labels' in d:
        n = len(d['labels'])
        shape = 'treemap'
    else:
        n = 0
        shape = '?'
    srcs = c.get('sources', [])
    src_s = ' | '.join(f"{s.get('retrieved')}" for s in srcs)
    url_in_man = [s.get('url') in man_urls for s in srcs]
    rows.append(dict(id=c['id'], sec=c.get('section'), type=c.get('type'), shape=shape, n=n,
                     rank=json.dumps(c.get('rank')) if c.get('rank') else '',
                     pend=','.join(c.get('pending_clearance', []) or []),
                     script=c.get('script'), nsrc=len(srcs), src_ret=src_s,
                     url_in_manifest=f"{sum(url_in_man)}/{len(srcs)}"))
df = pd.DataFrame(rows)
pd.set_option('display.width', 300); pd.set_option('display.max_colwidth', 120); pd.set_option('display.max_rows', 500)
mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
if mode == 'all':
    print(df[['id', 'sec', 'type', 'shape', 'n', 'pend', 'script', 'nsrc', 'url_in_manifest']].to_string())
elif mode == 'rank':
    print(df[df['rank'] != ''][['id', 'rank']].to_string())
elif mode == 'src':
    print(df[['id', 'src_ret', 'url_in_manifest']].to_string())
print('total charts', len(df), 'total values', df.n.sum())
