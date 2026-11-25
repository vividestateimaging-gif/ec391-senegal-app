"""T5.1 chain check: for every data/clean file in the manifest, does the build script it names exist in the repo?
Read-only."""
import os, re, sys
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
m = pd.read_csv(os.path.join(ROOT, 'data/MANIFEST.csv'), dtype=str, keep_default_na=False)
clean = m[m.file.str.startswith('data/clean/')]
used = set()
for f in os.listdir(os.path.join(ROOT, 'charts')):
    pass
rows = []
for r in clean.itertuples():
    text = ' '.join(str(x) for x in r[1:])
    scripts = set(re.findall(r'((?:scripts|analysis)/[\w./-]+\.(?:py|mjs|js))', text))
    scratch = re.findall(r'scratch script ([\w.-]+\.py)', text)
    missing = [s for s in scripts if not os.path.exists(os.path.join(ROOT, s))]
    if scratch:
        found = [p for p in scratch if any(p in fs for _, _, fs in os.walk(os.path.join(ROOT, 'scripts')))]
        missing += [f'(scratch) {p}' for p in scratch if p not in found]
    if missing or (not scripts and not scratch):
        rows.append((r.file, sorted(scripts), scratch, missing))
for x in rows:
    print(x)
print('clean rows', len(clean), 'with missing or unnamed builder', len(rows))
