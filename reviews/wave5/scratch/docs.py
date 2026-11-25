"""Extract text from saved raw documents (PDF, HTML, DOC, XLSX) into a cache under scratch/text/, and search it."""
import hashlib, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import ROOT, SCR

CACHE = os.path.join(SCR, 'text')
os.makedirs(CACHE, exist_ok=True)


def text(rel):
    p = os.path.join(ROOT, rel)
    key = hashlib.md5(rel.encode()).hexdigest()[:16]
    c = os.path.join(CACHE, key + '.txt')
    if os.path.exists(c):
        return open(c, encoding='utf-8').read()
    ext = rel.lower().rsplit('.', 1)[-1]
    t = ''
    if ext == 'pdf':
        import pypdf
        r = pypdf.PdfReader(p)
        parts = []
        for i, pg in enumerate(r.pages):
            try:
                parts.append(f'\n[[page {i+1}]]\n' + (pg.extract_text() or ''))
            except Exception as e:
                parts.append(f'\n[[page {i+1} error {e}]]\n')
        t = ''.join(parts)
    elif ext in ('html', 'htm', 'xml'):
        raw = open(p, 'rb').read().decode('utf-8', errors='ignore')
        raw = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', raw))
    elif ext == 'doc':
        b = open(p, 'rb').read()
        a = b.decode('latin-1', errors='ignore')
        u = b.decode('utf-16-le', errors='ignore')
        t = a + '\n' + u
    elif ext in ('txt', 'md', 'csv', 'json', 'js'):
        t = open(p, 'rb').read().decode('utf-8', errors='ignore')
    elif ext in ('xlsx', 'xls'):
        import pandas as pd
        xs = pd.read_excel(p, sheet_name=None, header=None)
        t = '\n'.join(f'[[sheet {k}]]\n' + v.astype(str).to_csv(index=False) for k, v in xs.items())
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    open(c, 'w', encoding='utf-8').write(t)
    return t


def find(rel, pattern, width=160, flags=re.I | re.S):
    t = text(rel)
    out = []
    for m in re.finditer(pattern, t, flags):
        a = max(0, m.start() - width); b = min(len(t), m.end() + width)
        pg = t.rfind('[[page', 0, m.start())
        pgs = t[pg:pg + 14] if pg >= 0 else ''
        out.append((pgs.strip(), re.sub(r'\s+', ' ', t[a:b])))
    return out
