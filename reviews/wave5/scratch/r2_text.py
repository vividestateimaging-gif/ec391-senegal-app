"""r2: extract text from raw PDFs/HTML/DOC (cached under reviews/wave5/scratch/r2_textcache) and search.
usage: r2_text.py <raw file> <regex> [<regex> ...]   (prints each match with context)"""
import sys, os, re, hashlib, html
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
CACHE = f'{ROOT}/reviews/wave5/scratch/r2_textcache'
os.makedirs(CACHE, exist_ok=True)


def text_of(path):
    full = path if path.startswith('/') else os.path.join(ROOT, path)
    key = hashlib.sha1(full.encode()).hexdigest()[:16]
    cp = os.path.join(CACHE, key + '.txt')
    if os.path.exists(cp):
        return open(cp, encoding='utf-8').read()
    ext = full.lower().rsplit('.', 1)[-1]
    if ext == 'pdf':
        from pypdf import PdfReader
        r = PdfReader(full)
        parts = []
        for i, p in enumerate(r.pages):
            try:
                parts.append(f'\n[[page {i + 1}]]\n' + (p.extract_text() or ''))
            except Exception as e:
                parts.append(f'\n[[page {i + 1} error {e}]]\n')
        t = ''.join(parts)
    elif ext in ('html', 'htm'):
        raw = open(full, 'rb').read().decode('utf-8', errors='ignore')
        raw = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', raw))
    elif ext == 'doc':
        b = open(full, 'rb').read()
        a = b.decode('latin-1')
        u = b.decode('utf-16-le', errors='ignore')
        t = a + '\n=====UTF16=====\n' + u
    else:
        t = open(full, 'rb').read().decode('utf-8', errors='ignore')
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    open(cp, 'w', encoding='utf-8').write(t)
    return t


def search(path, pat, ctx=160, maxn=4):
    t = text_of(path)
    flat = re.sub(r'\s+', ' ', t)
    hits = [m for m in re.finditer(pat, flat, flags=re.I)]
    out = []
    for m in hits[:maxn]:
        s = max(0, m.start() - ctx); e = min(len(flat), m.end() + ctx)
        # page marker before
        pm = re.findall(r'\[\[page (\d+)', flat[:m.start()])
        out.append((pm[-1] if pm else '-', flat[s:e]))
    return len(hits), out


if __name__ == '__main__':
    path = sys.argv[1]
    for pat in sys.argv[2:]:
        n, out = search(path, pat)
        print(f'--- {pat!r}: {n} hits')
        for pg, s in out:
            print(f'   p{pg}: ...{s}...')
