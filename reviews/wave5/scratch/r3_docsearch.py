"""Search every PDF/HTML/TXT under a raw folder for a regex. Usage: r3_docsearch.py <rel folder> <regex> [width]"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from r3_docs import text_of
from r3_lib import ROOT

folder, pat = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 150
for dp, dn, fn in os.walk(os.path.join(ROOT, folder)):
    for f in sorted(fn):
        if not f.lower().endswith((".pdf", ".html", ".htm", ".txt", ".md")):
            continue
        rel = os.path.relpath(os.path.join(dp, f), ROOT)
        try:
            t = text_of(rel)
        except Exception as e:
            print("ERR", rel, e)
            continue
        ms = list(re.finditer(pat, t, re.I))
        if ms:
            print(f"== {rel}: {len(ms)} match(es)")
            for m in ms[:3]:
                a = max(0, m.start() - w)
                print("   ...", t[a:m.end() + w], "...")
