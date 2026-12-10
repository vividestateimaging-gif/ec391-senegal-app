"""r5: check that each data/MANIFEST.csv file exists on disk; list missing ones.
Also list data/clean files and whether they have a manifest row. Read-only."""
import os, glob
import pandas as pd

ROOT = os.getcwd()
man = pd.read_csv(os.path.join(ROOT, "data", "MANIFEST.csv"), dtype=str, keep_default_na=False)
missing = []
for _, r in man.iterrows():
    p = os.path.join(ROOT, r["file"])
    if not os.path.exists(p):
        missing.append((r["file"], r["url"][:110], r["retrieved"]))
print("manifest rows:", len(man), "missing on disk:", len(missing))
for m in missing:
    print("  MISSING", m)

files = set(man["file"])
print("\nclean files without a manifest row:")
for f in sorted(glob.glob(os.path.join(ROOT, "data", "clean", "*"))):
    rel = os.path.relpath(f, ROOT)
    if rel not in files and not rel.endswith("README.md"):
        print("  ", rel)
