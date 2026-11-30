"""T5.1 r4 verifier: compact manifest view grouped by raw folder."""
import pandas as pd, os, sys
m = pd.read_csv("data/MANIFEST.csv", dtype=str, keep_default_na=False)
m["folder"] = m.file.str.split("/").str[:3].str.join("/")
pat = sys.argv[1] if len(sys.argv) > 1 else None
for f, g in m.groupby("folder"):
    if pat and pat not in f:
        continue
    print(f"== {f} ({len(g)} rows) dates={sorted(g.retrieved.unique())}")
    for _, r in g.iterrows():
        ex = "OK" if os.path.exists(r.file) else "MISSING"
        print(f"   {r.file[len(f)+1:][:95]} | {r.retrieved} | {ex} | {r.url[:90]}")
