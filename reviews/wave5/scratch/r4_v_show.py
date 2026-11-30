"""T5.1 r4: compact viewer for r4_v_results_<sec>.csv. usage: r4_v_show.py <sec> [exclude-substring] [only-substring]"""
import sys
import pandas as pd
sec = sys.argv[1]
ex = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
only = sys.argv[3] if len(sys.argv) > 3 else None
d = pd.read_csv(f"reviews/wave5/scratch/r4_v_results_{sec}.csv")
if ex:
    d = d[~(d["where"] + " " + d["item"]).str.contains(ex, regex=False)]
if only:
    d = d[(d["where"] + " " + d["item"]).str.contains(only, regex=False)]
for _, r in d.iterrows():
    print(f"{str(r['where'])[:36]:36} | {str(r['item'])[:58]:58} | {str(r['shown'])[:30]:30} | {str(r['derived'])[:30]:30} | {r['status']}")
