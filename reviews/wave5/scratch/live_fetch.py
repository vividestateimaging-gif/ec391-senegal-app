"""Download the data files the live site serves (index.json, content/*.md, charts/*.json) into
reviews/wave5/scratch/live/ and compare them with the repo. Writes only under reviews/wave5/scratch/.
Run: .venv/bin/python -I reviews/wave5/scratch/live_fetch.py
"""
import os, json, urllib.request, difflib, hashlib

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
LIVE = "https://ec391-senegal-app.vercel.app/data/"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/live")
os.makedirs(OUT, exist_ok=True)


def get(path):
    url = LIVE + "/".join(urllib.request.quote(p) for p in path.split("/"))
    req = urllib.request.Request(url, headers={"User-Agent": "claim-checker/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    if body.lstrip().lower().startswith((b"<!doctype html", b"<html")):
        return None
    return body


idx_raw = get("index.json")
if idx_raw is None:
    print("index.json not served (SPA fallback)"); raise SystemExit
idx = json.loads(idx_raw)
open(os.path.join(OUT, "index.json"), "wb").write(idx_raw)
print("generated:", idx.get("generated"), "| mode:", idx.get("mode"))
print("content list:", idx.get("content"))
print("config:", idx.get("config"))
print("docs:", idx.get("docs"))
charts = idx.get("charts", [])
print("charts in index:", len(charts))
if charts:
    print("example chart entry:", charts[0])

summary = {"same": [], "differ": [], "missing_live": [], "missing_repo": []}


def compare(live_path, repo_rel):
    body = get(live_path)
    rp = os.path.join(ROOT, repo_rel)
    if body is None:
        summary["missing_live"].append(live_path); return
    lp = os.path.join(OUT, live_path.replace("/", "__"))
    open(lp, "wb").write(body)
    if not os.path.exists(rp):
        summary["missing_repo"].append(repo_rel); return
    repo = open(rp, "rb").read()
    if hashlib.sha256(repo).hexdigest() == hashlib.sha256(body).hexdigest():
        summary["same"].append(repo_rel)
    else:
        # for JSON compare parsed objects (ignore whitespace)
        if repo_rel.endswith(".json"):
            try:
                if json.loads(repo) == json.loads(body):
                    summary["same"].append(repo_rel); return
            except Exception:
                pass
        summary["differ"].append(repo_rel)
        a = repo.decode("utf-8", "replace").splitlines()
        b = body.decode("utf-8", "replace").splitlines()
        d = list(difflib.unified_diff(a, b, "repo/" + repo_rel, "live/" + live_path, n=0, lineterm=""))
        open(os.path.join(OUT, "diff__" + repo_rel.replace("/", "__") + ".txt"), "w").write("\n".join(d))


# content files: index lists names like "home" or "home.md"? handle both
for c in idx.get("content", []):
    name = c if c.endswith(".md") else c + ".md"
    compare("content/" + name, "content/" + name)
# repo content not in index
for f in sorted(os.listdir(os.path.join(ROOT, "content"))):
    if f.endswith(".md") and f != "README.md":
        if f not in [(c if c.endswith(".md") else c + ".md") for c in idx.get("content", [])]:
            summary["missing_live"].append("content/" + f + " (not in live index)")

for ch in charts:
    f = ch.get("file")
    if not f:
        continue
    live_path = f if f.startswith("charts/") else "charts/" + f
    repo_rel = "charts/" + os.path.basename(f)
    compare(live_path, repo_rel)
repo_ids = {x for x in os.listdir(os.path.join(ROOT, "charts")) if x.endswith(".json")}
live_ids = {os.path.basename(ch.get("file", "")) for ch in charts}
for x in sorted(repo_ids - live_ids):
    summary["missing_live"].append("charts/" + x + " (not in live index)")

for cfg in ("config/peers.json", "config/class_links.json"):
    compare(cfg, cfg)

print("\nSAME:", len(summary["same"]))
print("DIFFER:", summary["differ"])
print("MISSING ON LIVE:", summary["missing_live"])
print("MISSING IN REPO:", summary["missing_repo"])
