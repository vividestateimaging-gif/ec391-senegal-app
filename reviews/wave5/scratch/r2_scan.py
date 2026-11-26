"""Scans for G1.10 election details, G1.2 upstream wording, em dashes and semicolons in site text.
Also lists pending_clearance flags per chart and any (pending clearance) text markers."""
import re, json, glob, os
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
EM = '—'; EN = '–'

def text_files():
    fs = sorted(glob.glob(ROOT + '/content/*.md')) + sorted(glob.glob(ROOT + '/analysis/*/takeaways.md'))
    for sub in ('pages', 'components', 'lib'):
        fs += sorted(glob.glob(ROOT + '/app/src/' + sub + '/**/*.ts*', recursive=True))
    fs += sorted(glob.glob(ROOT + '/app/src/*.tsx'))
    return fs

print('=== G1.10 election words (content, takeaways, app/src) ===')
pat = re.compile(r'elect(ed|ion|oral|ions)\b|vote share|\bseats\b|Sonko|24 March 2024|March 24, 2024|parliament', re.I)
for f in text_files():
    for i, line in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
        if pat.search(line):
            print(os.path.relpath(f, ROOT), i, '::', line.strip()[:200])
print('=== G1.10 election words in charts ===')
for f in sorted(glob.glob(ROOT + '/charts/*.json')):
    blob = open(f, encoding='utf-8').read()
    for m in pat.finditer(blob):
        s = max(0, m.start() - 80); print(os.path.basename(f), '::', blob[s:m.end() + 80].replace('\n', ' '))

print('=== G1.2 upstream wording (s5 and home) ===')
for f in [ROOT + '/content/s5.md', ROOT + '/content/home.md', ROOT + '/analysis/s5/takeaways.md'] + sorted(glob.glob(ROOT + '/charts/s5-*.json')):
    blob = open(f, encoding='utf-8').read()
    for m in re.finditer(r'[^.\n]*\bupstream\b[^.\n]*', blob, re.I):
        t = m.group(0).strip()
        if re.search(r'Senegal (is|was|sits|leans) upstream|Senegal.*\bupstream\b.*Eora', t, re.I):
            print(os.path.relpath(f, ROOT), '::', t[:220])

print('=== em dashes / en dashes / semicolons in content and takeaways ===')
for f in sorted(glob.glob(ROOT + '/content/*.md')) + sorted(glob.glob(ROOT + '/analysis/*/takeaways.md')):
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        if EM in line or ';' in line:
            print(os.path.relpath(f, ROOT), i, 'EM' if EM in line else 'SEMI', '::', line.strip()[:160])

print('=== em dashes / semicolons inside chart text fields ===')
for f in sorted(glob.glob(ROOT + '/charts/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    fields = {k: d.get(k, '') for k in ('title', 'subtitle', 'note', 'takeaway', 'x_label', 'y_label')}
    if d.get('type') == 'table':
        for i, r in enumerate(d['data'].get('rows', [])):
            for j, c in enumerate(r):
                if isinstance(c, str):
                    fields['row%dc%d' % (i, j)] = c
        for j, c in enumerate(d['data'].get('columns', [])):
            fields['col%d' % j] = str(c)
    for s in d.get('data', {}).get('series', []) or []:
        fields['series:' + str(s.get('name'))] = str(s.get('name'))
    for k, v in fields.items():
        if isinstance(v, str) and (';' in v or EM in v):
            print(d['id'], k, '::', v[:200].replace('\n', ' '))

print('=== em dashes / semicolons in app/src user-visible strings (JSX text and quoted strings) ===')
for f in text_files():
    if not f.endswith(('.tsx', '.ts')):
        continue
    for i, line in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
        if EM in line:
            print(os.path.relpath(f, ROOT), i, 'EM ::', line.strip()[:160])
        # semicolons inside quoted strings or JSX text only (rough): look for ; followed by a letter and space inside quotes or > <
        for m in re.finditer(r'["\'`>][^"\'`<\n]*;\s+[a-z][^"\'`<\n]*["\'`<]', line):
            print(os.path.relpath(f, ROOT), i, 'SEMI? ::', m.group(0)[:160])

print('=== pending_clearance flags per chart ===')
for f in sorted(glob.glob(ROOT + '/charts/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if d.get('pending_clearance'):
        print(d['id'], d['pending_clearance'])
print('=== (pending clearance) text markers per file ===')
for f in sorted(glob.glob(ROOT + '/content/*.md')) + sorted(glob.glob(ROOT + '/analysis/*/takeaways.md')):
    n = open(f, encoding='utf-8').read().count('pending clearance')
    if n:
        print(os.path.relpath(f, ROOT), n)
