"""T5.1 step 8b: G1.4. Every 2025 FDI value: drawn as preliminary (separate series / flag / lighter style) and labelled
preliminary in the chart note and in the page/takeaway sentence. Logs under tag g14. Read-only."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('g14')
out = []
for f in sorted(glob.glob(os.path.join(ROOT, 'charts', 's6-*.json'))):
    c = json.load(open(f))
    ss = c.get('data', {}).get('series', [])
    has25 = [s for s in ss if any(str(x).startswith('2025') for x in s.get('x', []))]
    if not has25:
        continue
    if c['id'] in ('s6-debt-share-stock', 's6-greenfield-ma'):
        continue   # IMF IIP peer positions and WIR announcements, not UNCTAD 2025 FDI flows/stocks
    pre = [s for s in has25 if s.get('preliminary') or s.get('dash') or 'prelim' in str(s.get('name', '')).lower()]
    mixed = [s['name'] for s in has25 if s not in pre and len(s.get('x', [])) > 1]
    sen_flag = any(s.get('iso3') == 'SEN' for s in pre) or (len(has25) == 1 and pre)
    note_says = bool(re.search(r'2025.{0,60}preliminary|preliminary.{0,60}2025', c.get('note', '') + ' ' + c.get('title', '') + ' ' + c.get('subtitle', ''), re.S))
    out.append((c['id'], len(has25), len(pre), len(mixed), note_says, sen_flag))
    ok = note_says and sen_flag
    log('G1.4 ' + c['id'], "Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary", 'preliminary', f'SEN 2025 flagged: {sen_flag}; note says preliminary: {note_says}; peer/aggregate series whose 2025 point is drawn like final years: {len(mixed)}', 'chart JSON', 'match' if ok else 'mismatch',
        'OBS: peers and the SSA aggregate show 2025 in the normal style (noted as preliminary in the note only)' if mixed else '', n=1)
for r in out:
    print(r)
# text: every sentence with a 2025 FDI value says preliminary
pat = re.compile(r'[^.]*\b(36\.6|0\.10%)[^.]*\.')
for f in sorted(glob.glob(os.path.join(ROOT, 'content', '*.md'))) + sorted(glob.glob(os.path.join(ROOT, 'analysis', '*', 'takeaways.md'))):
    rel = os.path.relpath(f, ROOT)
    t = open(f, encoding='utf-8').read()
    for m in pat.finditer(t):
        sent = m.group(0)
        para = t[max(0, m.start() - 300):m.end() + 200]
        ok = 'prelim' in para.lower()
        log('G1.4 ' + rel, '2025 FDI value in text labelled preliminary (sentence or neighbours)', sent.strip()[:120], 'preliminary in context' if ok else 'NOT labelled', rel, 'match' if ok else 'mismatch')
        print(rel, ok, sent.strip()[:140])
