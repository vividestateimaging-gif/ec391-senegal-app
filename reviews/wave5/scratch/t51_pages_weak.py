"""T5.1: page tokens matched only via a data value of an uncited chart. Keep those that also appear among the values
shown in results.csv rows (explicitly verified); print the rest with context for manual review. Read-only."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import ROOT, SCR
import pandas as pd
d = pd.read_csv(os.path.join(SCR, 't51_pages_sectiondata.csv'), keep_default_na=False)
res = pd.read_csv(os.path.join(SCR, 'results.csv'), dtype=str, keep_default_na=False)
NUM = re.compile(r'-?\d[\d,]*(?:\.\d+)?')
verified = set()
for s in list(res.shown) + list(res.rederived) + list(res.item):
    for t in NUM.findall(s):
        verified.add(t.rstrip(',')); verified.add(t.replace(',', '').rstrip(','))
d['in_results'] = d.token.map(lambda t: t in verified or t.replace(',', '') in verified)
print('data-only section matches', len(d), 'also in verified results', d.in_results.sum())
rest = d[~d.in_results]
rest.to_csv(os.path.join(SCR, 't51_pages_weak_rest.csv'), index=False)
for r in rest.itertuples():
    i = r.text.find(r.token)
    print(f'{r.file}:{r.line} [{r.token}] via {r.matched} :: ...{r.text[max(0, i - 120):i + 80]}...')
