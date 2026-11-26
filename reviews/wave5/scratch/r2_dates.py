"""List every day-month-year date string in chart text fields (title, subtitle, note, takeaway, table cells),
grouped by date, with the chart ids that carry it. Helps catch one-off date typos."""
import re, json, glob, os
from collections import defaultdict
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
pat = re.compile(r'\b(\d{1,2}(?:st|nd|rd|th)? (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4})\b|\b((?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4})\b|\b(\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4})\b')
hits = defaultdict(set)
for f in sorted(glob.glob(ROOT + '/charts/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    texts = [d.get(k, '') for k in ('title', 'subtitle', 'note', 'takeaway')]
    if d.get('type') == 'table':
        for r in d['data'].get('rows', []):
            texts += [c for c in r if isinstance(c, str)]
    for t in texts:
        for m in pat.finditer(t):
            s = next(g for g in m.groups() if g)
            hits[s].add(d['id'])
for k in sorted(hits, key=lambda s: (s.split()[-1], s)):
    print(k, '->', ', '.join(sorted(hits[k])))
print('--- content/*.md and takeaways dates ---')
hits2 = defaultdict(set)
for f in sorted(glob.glob(ROOT + '/content/*.md')) + sorted(glob.glob(ROOT + '/analysis/*/takeaways.md')):
    t = open(f, encoding='utf-8').read()
    for m in pat.finditer(t):
        s = next(g for g in m.groups() if g)
        hits2[s].add(os.path.relpath(f, ROOT))
for k in sorted(hits2, key=lambda s: (s.split()[-1], s)):
    print(k, '->', ', '.join(sorted(hits2[k])))
