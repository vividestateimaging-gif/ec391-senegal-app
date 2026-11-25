"""T5.1 step 9b: for each live-vs-repo difference, list the numbers that appear only on the live site and only in the
repo (notes, takeaways, data values, page lines). Reads scratch/live_t51/ downloads. Run with -I. Read-only."""
import json, os, re, sys
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from lib import ROOT, SCR
OUT = os.path.join(SCR, 'live_t51')
NUM = re.compile(r'(?<![\w.])-?\d[\d,]*(?:\.\d+)?')


def nums(s):
    return [t.rstrip(',') for t in NUM.findall(s)]


def flat(d):
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            out += flat(v)
    elif isinstance(d, list):
        for v in d:
            out += flat(v)
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        out.append(round(float(d), 4))
    elif isinstance(d, str):
        out += nums(d)
    return out
for fn in sorted(os.listdir(OUT)):
    if not fn.startswith('charts__'):
        continue
    live = json.load(open(os.path.join(OUT, fn)))
    cid = fn[len('charts__'):-5]
    repo = json.load(open(os.path.join(ROOT, 'charts', cid + '.json')))
    if live == repo:
        continue
    print('==', cid)
    for k in sorted(set(live) | set(repo)):
        if live.get(k) == repo.get(k):
            continue
        if k in ('note', 'takeaway', 'title', 'subtitle'):
            a, b = nums(str(live.get(k, ''))), nums(str(repo.get(k, '')))
            ol = [x for x in a if x not in b]; orp = [x for x in b if x not in a]
            print(f'   {k}: numbers only live {ol[:12]} | only repo {orp[:12]}')
        elif k == 'data':
            a, b = flat(live.get(k)), flat(repo.get(k))
            sa, sb = set(map(str, a)), set(map(str, b))
            print(f'   data: {len(a)} live values vs {len(b)} repo; only live {sorted(sa - sb)[:10]} | only repo {sorted(sb - sa)[:10]}')
        else:
            print(f'   {k}: live {str(live.get(k))[:120]} | repo {str(repo.get(k))[:120]}')
for fn in sorted(os.listdir(OUT)):
    if fn.startswith('diff__'):
        print('==', fn)
        for line in open(os.path.join(OUT, fn)).read().split('\n')[:12]:
            print('   ', line[:300])
