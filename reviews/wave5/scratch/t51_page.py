"""Print the text of one page of a saved raw document (from the docs cache), optionally only lines matching a regex.
Usage: .venv/bin/python reviews/wave5/scratch/t51_page.py <rel path> <page> [regex] [context chars]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import docs
rel, pg = sys.argv[1], sys.argv[2]
t = docs.text(rel)
a = t.find(f'[[page {pg}]]')
b = t.find('[[page', a + 5)
seg = t[a:b if b > 0 else len(t)]
if len(sys.argv) > 3:
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    for m in re.finditer(sys.argv[3], seg, re.I | re.S):
        print('...', re.sub(r'\s+', ' ', seg[max(0, m.start() - w):m.end() + w]), '...\n')
else:
    print(seg[:6000])
