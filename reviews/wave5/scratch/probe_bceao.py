"""Print BCEAO 2024 PDF text for given pages, and search patterns. Read-only (text cache under scratch/text)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import docs
pdf = sys.argv[1]
pages = [int(p) for p in sys.argv[2].split(',')]
t = docs.text(pdf)
for p in pages:
    a = t.find(f'[[page {p}]]'); b = t.find(f'[[page {p + 1}]]')
    print('=' * 30, 'page', p, len(t[a:b]))
    print(t[a:b][:int(sys.argv[3]) if len(sys.argv) > 3 else 3000])
