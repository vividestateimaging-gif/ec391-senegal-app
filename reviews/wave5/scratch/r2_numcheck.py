"""Cross-check: every number in a sentence that cites chart ids must appear in one of the cited chart JSON files.
Writes misses to r2_numcheck_out.md. Years and single digits are skipped. Approximate, for manual follow-up."""
import re, json, glob, os
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
charts = {}
for f in glob.glob(ROOT + '/charts/*.json'):
    d = json.load(open(f))
    charts[d['id']] = json.dumps(d, ensure_ascii=False)

def nums(s):
    out = set()
    for m in re.finditer(r'(?<![\w.])-?\d[\d,]*\.?\d*', s):
        t = m.group(0).replace(',', '')
        if t.endswith('.'):
            t = t[:-1]
        if t:
            out.add(t)
    return out

def present(n, blob):
    cands = {n}
    try:
        v = float(n)
        cands.add('%g' % v); cands.add(str(v)); cands.add('%.1f' % v); cands.add('%.2f' % v); cands.add('%.3f' % v)
        if abs(v) >= 1000 and v == int(v):
            cands.add('{:,}'.format(int(v)))
        if v == int(v):
            cands.add(str(int(v)))
    except Exception:
        pass
    for c in cands:
        if re.search(r'(?<![\d.])' + re.escape(c) + r'(?![\d])', blob):
            return True
    return False

files = sorted(glob.glob(ROOT + '/content/*.md')) + sorted(glob.glob(ROOT + '/analysis/*/takeaways.md'))
report = []; total = 0; miss = 0
skip_small = {str(i) for i in range(0, 11)}
for f in files:
    txt = open(f).read()
    for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z*\[])', txt):
        ids = re.findall(r'\b((?:s[1-9]|gravity)-[a-z0-9-]+)\b', sent)
        ids = [i for i in ids if i in charts]
        if not ids:
            continue
        ns = nums(re.sub(r'\((?:s[1-9]|gravity)-[^)]*\)', '', sent))
        ns = {n for n in ns if not re.fullmatch(r'(19|20)\d\d', n)}
        ns = {n for n in ns if n not in skip_small}
        if not ns:
            continue
        blob = ' '.join(charts[i] for i in ids)
        missing = [n for n in sorted(ns) if not present(n, blob)]
        total += len(ns); miss += len(missing)
        if missing:
            report.append(os.path.relpath(f, ROOT) + ' | charts ' + str(ids) + ' | MISSING ' + str(missing) + ' | ' + sent.strip()[:320].replace('\n', ' '))
open(ROOT + '/reviews/wave5/scratch/r2_numcheck_out.md', 'w').write('\n\n'.join(report))
print('numbers checked:', total, ' not found in cited chart json:', miss, ' sentences with misses:', len(report))
