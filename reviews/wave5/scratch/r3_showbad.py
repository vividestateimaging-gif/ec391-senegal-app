"""Compact list of non-match rows. Usage: r3_showbad.py <section> [width]"""
import sys, os
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
sec = sys.argv[1]; w = int(sys.argv[2]) if len(sys.argv) > 2 else 260
d = pd.read_csv(os.path.join(ROOT, f"reviews/wave5/scratch/r3_out/results_{sec}.csv"), dtype=str, keep_default_na=False)
for _, r in d[~d.status.isin(["match", "info"])].iterrows():
    print(f"- [{r.status}] {r['where'][:60]} | {r['item'][:90]} | shown {r.shown[:50]} | derived {r.derived[:50]} | {r.note[:w]}")
