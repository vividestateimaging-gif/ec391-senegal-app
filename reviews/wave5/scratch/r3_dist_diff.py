"""Compare the built site data (app/dist/data) with the repo sources (charts/, content/, data/MANIFEST.csv)."""
import os, json, filecmp, hashlib
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
D = os.path.join(ROOT, "app/dist/data")

def h(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

src_charts = sorted(f for f in os.listdir(os.path.join(ROOT, "charts")) if f.endswith(".json"))
dist_charts = sorted(f for f in os.listdir(os.path.join(D, "charts")) if f.endswith(".json"))
print("charts in repo:", len(src_charts), "in dist:", len(dist_charts))
print("only in repo:", sorted(set(src_charts) - set(dist_charts)))
print("only in dist:", sorted(set(dist_charts) - set(src_charts)))
diff = []
for f in sorted(set(src_charts) & set(dist_charts)):
    a = json.load(open(os.path.join(ROOT, "charts", f)))
    b = json.load(open(os.path.join(D, "charts", f)))
    if a != b:
        diff.append(f)
print("charts whose JSON content differs:", diff)

src_c = sorted(f for f in os.listdir(os.path.join(ROOT, "content")) if f.endswith(".md") and f != "README.md")
dist_c = sorted(f for f in os.listdir(os.path.join(D, "content")) if f.endswith(".md"))
print("content in repo:", src_c)
print("content in dist:", dist_c)
for f in src_c:
    p = os.path.join(D, "content", f)
    if not os.path.exists(p):
        print("missing in dist:", f)
    elif h(p) != h(os.path.join(ROOT, "content", f)):
        print("content differs:", f)
print("manifest same:", h(os.path.join(D, "docs/MANIFEST.csv")) == h(os.path.join(ROOT, "data/MANIFEST.csv")))
print("other entries in dist/data/charts:", [f for f in os.listdir(os.path.join(D, "charts")) if not f.endswith(".json")])
idx = json.load(open(os.path.join(D, "index.json")))
print("index.json type:", type(idx).__name__, (list(idx.keys())[:20] if isinstance(idx, dict) else len(idx)))
