"""Summarise live-vs-repo differences saved by live_fetch.py. Read-only. Prints content diffs in full
and, for charts, which top-level fields differ. Run: .venv/bin/python -I reviews/wave5/scratch/diff_summary.py
"""
import os, json, glob
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
LIVE = os.path.join(ROOT, "reviews/wave5/scratch/live")

print("## Content diffs (repo vs live, unified, 0 context)")
for f in sorted(glob.glob(os.path.join(LIVE, "diff__content__*.txt"))):
    print(f"\n### {os.path.basename(f)}")
    print(open(f).read()[:6000])

print("\n## config diffs")
for f in sorted(glob.glob(os.path.join(LIVE, "diff__config__*.txt"))):
    print(f"\n### {os.path.basename(f)}")
    print(open(f).read()[:3000])

print("\n## Chart diffs: fields that differ")
for f in sorted(glob.glob(os.path.join(LIVE, "charts__*.json"))):
    cid = os.path.basename(f)[len("charts__"):]
    repo = json.load(open(os.path.join(ROOT, "charts", cid)))
    live = json.load(open(f))
    if repo == live:
        continue
    keys = sorted(set(repo) | set(live))
    diff = [k for k in keys if repo.get(k) != live.get(k)]
    print(f"- {cid}: {diff}")
    for k in diff:
        if k in ("note", "takeaway", "title", "subtitle") and isinstance(repo.get(k), str):
            print(f"    repo.{k}: {str(repo.get(k))[:300]}")
            print(f"    live.{k}: {str(live.get(k))[:300]}")
        if k == "data":
            print("    (data arrays differ)")
        if k == "sources":
            print(f"    repo.sources: {[s.get('name') for s in repo.get('sources', [])][:6]}")
            print(f"    live.sources: {[s.get('name') for s in live.get('sources', [])][:6]}")
        if k == "pending_clearance":
            print(f"    repo.pending: {repo.get(k)} live.pending: {live.get(k)}")
