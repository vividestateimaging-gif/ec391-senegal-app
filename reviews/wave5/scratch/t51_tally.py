"""T5.1: tally results.csv by tag and match status. Read-only.
Args: [tag|ALLBAD] [all]  -> list rows (non-match only unless 'all'), compact one line each."""
import os, sys
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
df = pd.read_csv(os.path.join(ROOT, 'reviews/wave5/scratch/results.csv'), dtype=str, keep_default_na=False)
df['n'] = pd.to_numeric(df['n'], errors='coerce').fillna(1).astype(int)
print(df.groupby(['tag', 'match']).n.sum().unstack(fill_value=0))
print('rows', len(df), 'numbers', df.n.sum())
if len(sys.argv) > 1:
    t = sys.argv[1]
    sub = df[(df.tag == t)] if t != 'ALLBAD' else df[df.match != 'match']
    if not (len(sys.argv) > 2 and sys.argv[2] == 'all'):
        sub = sub[sub.match != 'match']
    for _, r in sub.iterrows():
        print(f"[{r.tag}] {r['where'][:40]} | {r['item'][:70]} | shown={r.shown[:60]} | got={r.rederived[:70]} | {r.match} n={r.n} | {r.note[:150]}")
