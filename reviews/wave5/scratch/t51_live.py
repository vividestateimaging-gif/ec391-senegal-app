"""T5.1 step 9: live site vs repo. Downloads the live /data/index.json and every chart, content and config file it
lists into reviews/wave5/scratch/live_t51/ (a new folder, downloads only), then compares each with the repo copy.
Run: .venv/bin/python -I reviews/wave5/scratch/t51_live.py"""
import difflib, json, os, sys, urllib.request
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from lib import ROOT, SCR, log, start
start('live')
BASE = 'https://ec391-senegal-app.vercel.app/data/'
OUT = os.path.join(SCR, 'live_t51')
os.makedirs(OUT, exist_ok=True)


def get(path):
    url = BASE + '/'.join(urllib.parse.quote(p) for p in path.split('/'))
    with urllib.request.urlopen(url, timeout=60) as r:
        body = r.read()
    fn = os.path.join(OUT, path.replace('/', '__'))
    open(fn, 'wb').write(body)
    return body
import urllib.parse
idx = json.loads(get('index.json'))
print('live index generated', idx.get('generated'), 'mode', idx.get('mode'), 'charts', len(idx.get('charts', [])), 'content', len(idx.get('content', [])))
repo_ids = {f[:-5] for f in os.listdir(os.path.join(ROOT, 'charts')) if f.endswith('.json')}
live_ids = {c['id'] for c in idx.get('charts', [])}
log('live site', 'Chart set: live vs repo', f'{len(repo_ids)} in repo', f'{len(live_ids)} live; only in repo: {sorted(repo_ids - live_ids)}; only live: {sorted(live_ids - repo_ids)}', BASE + 'index.json', 'live-same' if repo_ids == live_ids else 'live-diff', 'live vs repo (not counted)', n=0)
diffs = []
for c in idx.get('charts', []):
    try:
        live = json.loads(get(c['file']))
    except Exception as e:
        diffs.append((c['id'], f'fetch failed {e}')); continue
    rp = os.path.join(ROOT, 'charts', c['id'] + '.json')
    if not os.path.exists(rp):
        diffs.append((c['id'], 'not in repo')); continue
    repo = json.load(open(rp))
    if live != repo:
        keys = sorted(k for k in set(live) | set(repo) if live.get(k) != repo.get(k))
        diffs.append((c['id'], keys))
paths = [f'content/{n}.md' for n in idx.get('content', [])] + [f'config/{n}.json' for n in idx.get('config', [])]
for p in paths:
    try:
        body = get(p).decode('utf-8')
    except Exception as e:
        diffs.append((p, f'fetch failed {e}')); continue
    rp = os.path.join(ROOT, p)
    if not os.path.exists(rp):
        diffs.append((p, 'not in repo')); continue
    rt = open(rp, encoding='utf-8').read()
    if p.endswith('.json'):
        try:
            same_json = json.loads(body) == json.loads(rt)
        except Exception:
            same_json = False
        if same_json:
            continue
    if body != rt:
        d = [l for l in difflib.unified_diff(rt.splitlines(), body.splitlines(), lineterm='', n=0) if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
        open(os.path.join(OUT, 'diff__' + p.replace('/', '__') + '.txt'), 'w').write('\n'.join(d))
        diffs.append((p, f'{len(d)} changed lines'))
print('differences', len(diffs))
for d in diffs:
    print(' ', d)
log('live site', 'Charts and content identical to repo', f'{len(idx.get("charts", []))} charts, {len(idx.get("content", []))} content, {len(idx.get("config", []))} config', f'{len(diffs)} differ: {diffs[:12]}', BASE, 'live-same' if not diffs else 'live-diff', 'live vs repo (not counted); details in scratch/live_t51/diff__*.txt', n=0)
for item, live_v, repo_v in [('s2 page and s2-index-ranks takeaway: SSA top-quarter count', '9 of 12', '7 of 12 (re-derived: rank / N <= 0.25)'),
                             ('s4 page and 7 s4 chart notes: BACI 2024 world exports below WDI WTO-based total', '7.1%', '7.0% (re-derived 7.046)'),
                             ('s5-forwardness-sectors takeaway: sectors leaning downstream', '9 lean downstream', '8 downstream and 1 in the middle (0.0 rounded), re-derived'),
                             ('s9-timeline and s9 page: dated events; owners and shares', '16 events; page says no approved source gives operators or shares', '19 events incl. IMF CR 19/28 Table 1 owners and BCEAO Box 3 partners (quotes verified)'),
                             ('content headings', '"## X1 ..." and "## X2 ..." heading prefixes', 'no prefixes'),
                             ('s9 page GDP-basis paragraph', 'exception "listed for the group\'s review"', 'exception reviewed and kept (D2)')]:
    log('live site (lags repo, built 2026-11-21)', item, live_v, repo_v, BASE, 'live-diff', 'redeploy needed', n=0)
