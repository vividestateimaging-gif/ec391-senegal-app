"""r2: check every chart's sources against data/MANIFEST.csv (url present, retrieved date matches),
that the script exists, and list pending_clearance. Read-only, prints to stdout."""
import json, glob, os
import pandas as pd

ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
man = pd.read_csv(f'{ROOT}/data/MANIFEST.csv', dtype=str, keep_default_na=False)
by_url = {}
for _, r in man.iterrows():
    by_url.setdefault(r['url'].strip(), []).append(r)

problems = []
for p in sorted(glob.glob(f'{ROOT}/charts/*.json')):
    c = json.load(open(p))
    cid = c['id']
    if not os.path.exists(os.path.join(ROOT, c.get('script', ''))):
        problems.append((cid, 'script missing', c.get('script')))
    for s in c.get('sources', []):
        url = (s.get('url') or '').strip()
        ret = s.get('retrieved')
        rows = by_url.get(url)
        if not rows:
            # try loose match: url without trailing slash / query
            cand = [u for u in by_url if u.rstrip('/') == url.rstrip('/')]
            if cand:
                rows = by_url[cand[0]]
                problems.append((cid, 'url matches manifest only after trailing slash normalisation', url))
        if not rows:
            problems.append((cid, 'URL NOT IN MANIFEST', f"{s.get('name')} | {url} | {ret}"))
            continue
        rets = sorted(set(r['retrieved'] for r in rows))
        if ret not in rets:
            problems.append((cid, 'RETRIEVED DATE MISMATCH', f"{s.get('name')} | chart {ret} vs manifest {rets} | {url}"))

pd.set_option('display.width', 300); pd.set_option('display.max_colwidth', 250)
print(pd.DataFrame(problems, columns=['chart', 'issue', 'detail']).to_string())
print('n problems', len(problems))
