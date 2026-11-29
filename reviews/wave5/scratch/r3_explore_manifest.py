import pandas as pd, os, sys
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
m = pd.read_csv(os.path.join(ROOT, "data/MANIFEST.csv"), dtype=str, keep_default_na=False)
out = os.path.join(ROOT, "reviews/wave5/scratch/r3_out/manifest_list.txt")
with open(out, "w") as f:
    f.write(f"{m.shape}\n{list(m.columns)}\n")
    for i, r in m.iterrows():
        exists = os.path.exists(os.path.join(ROOT, r["file"]))
        f.write(f"{i}|{r['file']}|{r['source'][:60]}|{r['url'][:150]}|{r['retrieved']}|{r['rows']}|{r['task']}|exists={exists}\n")
print("rows", len(m))
# duplicates
d = m[m.duplicated("file", keep=False)]
print("dup files", len(d))
print(d[["file", "retrieved"]].to_string())
# missing files
miss = [r["file"] for _, r in m.iterrows() if not os.path.exists(os.path.join(ROOT, r["file"]))]
print("missing on disk", len(miss))
for x in miss:
    print("  ", x)
# files on disk in data/raw and data/clean not in manifest
listed = set(m["file"])
unl = []
for base in ["data/raw", "data/clean"]:
    for dp, dn, fn in os.walk(os.path.join(ROOT, base)):
        for f in fn:
            if f.startswith("."):
                continue
            rel = os.path.relpath(os.path.join(dp, f), ROOT)
            if rel not in listed:
                unl.append(rel)
print("on disk not in manifest", len(unl))
for x in unl:
    print("  ", x)
