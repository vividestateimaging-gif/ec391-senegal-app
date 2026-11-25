"""Print every match of a regex (case-insensitive) in a saved raw document with context and page.
Usage: .venv/bin/python reviews/wave5/scratch/t51_ctx.py <rel path> <regex> [width] [max hits]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import docs
rel, pat = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 250
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 8
for pg, ctx in docs.find(rel, pat, w)[:mx]:
    print(pg, '|', ctx, '\n')
