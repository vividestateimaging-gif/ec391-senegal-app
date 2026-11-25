"""Print lines of a PDF that match a regex, with page numbers. Usage:
python -I pdfgrep.py <pdf> <regex> [context_chars] [pages e.g. 1-20]
Pages are 1-based PDF page indexes."""
import re, sys
from pypdf import PdfReader

pdf, pattern = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != '-' else 160
pages = None
if len(sys.argv) > 4:
    a, b = sys.argv[4].split('-')
    pages = range(int(a), int(b) + 1)
r = PdfReader(pdf)
print(f"[{pdf.split('/')[-1]}: {len(r.pages)} pages]")
rx = re.compile(pattern, re.I)
hits = 0
for i, p in enumerate(r.pages, start=1):
    if pages and i not in pages:
        continue
    try:
        t = p.extract_text() or ''
    except Exception as e:
        print(f"p{i}: extract error {e}")
        continue
    t1 = re.sub(r'\s+', ' ', t)
    for m in rx.finditer(t1):
        s = max(0, m.start() - ctx)
        e = min(len(t1), m.end() + ctx)
        print(f"p{i}: ...{t1[s:e]}...")
        hits += 1
        if hits > 60:
            print("[truncated at 60 hits]")
            sys.exit(0)
print(f"[{hits} hits]")
