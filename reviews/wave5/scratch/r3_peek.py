"""Print the structure of a JSON or CSV raw file (first records). Usage: r3_peek.py <relative path> [n]"""
import sys, os, json
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
p = os.path.join(ROOT, sys.argv[1])
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
if p.endswith(".json"):
    j = json.load(open(p))
    def show(o, depth=0, key="root"):
        pad = "  " * depth
        if isinstance(o, dict):
            print(f"{pad}{key}: dict keys={list(o.keys())[:30]}")
            for k in list(o.keys())[:12]:
                if depth < 4:
                    show(o[k], depth + 1, k)
        elif isinstance(o, list):
            print(f"{pad}{key}: list len={len(o)}")
            for i, x in enumerate(o[:n]):
                if depth < 4:
                    show(x, depth + 1, f"[{i}]")
        else:
            s = repr(o)
            print(f"{pad}{key}: {s[:300]}")
    show(j)
else:
    with open(p, encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f):
            if i >= n:
                break
            print(line.rstrip()[:600])
