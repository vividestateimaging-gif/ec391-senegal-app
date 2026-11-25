"""T5.1 step 7: every chart rank field: N, region N, says what 1 means, and is covered by a rank row in results.csv.
Read-only."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
res = pd.read_csv(RESULTS, dtype=str, keep_default_na=False)
out = []
for f in sorted(glob.glob(os.path.join(ROOT, 'charts', '*.json'))):
    c = json.load(open(f))
    rk = c.get('rank')
    if not rk:
        continue
    cid = c['id']
    idx = rk.get('index', '')
    one = bool(re.search(r'1 = ', idx))
    g = f"{rk.get('global')} of {rk.get('global_n')}"; r = f"{rk.get('regional')} of {rk.get('regional_n')}"
    hits = res[res['where'].str.contains(cid, regex=False) | res.item.str.contains(cid, regex=False)]
    rank_hits = hits[hits.item.str.contains('rank', case=False) | hits.shown.str.contains(' of ')]
    cov = len(rank_hits) > 0
    if not cov:
        # rank checked under page / table labels: look for the exact 'X of N' string in shown values
        cov = res.shown.str.contains(re.escape(g)).any() or res.shown.str.contains(re.escape(str(rk.get('global')) + ', ' + str(rk.get('global_n')))).any()
    bad = rank_hits[rank_hits.match != 'match']
    out.append((cid, g, r, rk.get('year'), one, cov, len(bad), idx[:90]))
df = pd.DataFrame(out, columns=['chart', 'global', 'regional', 'year', 'says_1_means', 'covered', 'mismatch_rows', 'index'])
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 90); pd.set_option('display.max_rows', 100)
print(df.to_string())
print('rank fields', len(df), 'missing 1= text', int((~df.says_1_means).sum()), 'not covered', int((~df.covered).sum()))
