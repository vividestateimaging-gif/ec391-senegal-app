"""Usage: r2_pdfgrep.py <file> <term1> [term2 ...]
Extracts text from a PDF (pypdf) or reads a text/html file, then prints each term with
the page number and 160 characters of context around the first two hits. Case-insensitive.
Whitespace in the file text is collapsed so quotes spanning line breaks still match."""
import sys, re, os, html

def pages_of(path):
    if path.lower().endswith('.pdf'):
        from pypdf import PdfReader
        r = PdfReader(path)
        for i, p in enumerate(r.pages, 1):
            try:
                yield i, p.extract_text() or ''
            except Exception as e:
                yield i, ''
    else:
        raw = open(path, 'rb').read().decode('utf-8', errors='replace')
        if path.lower().endswith(('.htm', '.html')):
            raw = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', raw, flags=re.S | re.I)
            raw = re.sub(r'<[^>]+>', ' ', raw)
            raw = html.unescape(raw)
        yield 1, raw

def norm(s):
    return re.sub(r'\s+', ' ', s)

path = sys.argv[1]; terms = sys.argv[2:]
print('FILE:', path, '(%d bytes)' % os.path.getsize(path))
found = {t: 0 for t in terms}
for pno, txt in pages_of(path):
    t2 = norm(txt)
    low = t2.lower()
    for term in terms:
        tl = norm(term).lower()
        start = 0
        while found[term] < 2:
            k = low.find(tl, start)
            if k < 0:
                break
            found[term] += 1
            a = max(0, k - 160); b = min(len(t2), k + len(tl) + 160)
            print('  [p.%d] %s ::: ...%s...' % (pno, term, t2[a:b]))
            start = k + len(tl)
for term, n in found.items():
    if n == 0:
        print('  NOT FOUND:', term)
