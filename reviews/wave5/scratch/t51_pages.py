"""T5.1 pages and takeaways: every number token in content/*.md and analysis/*/takeaways.md is matched against the
numbers of the charts the same paragraph cites (text fields, table cells, data values at the token's precision).
Unmatched tokens are written to scratch/t51_pages_unmatched.csv for manual re-derivation. Read-only on the project.
Usage: .venv/bin/python reviews/wave5/scratch/t51_pages.py"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import ROOT, SCR
import pandas as pd
NUM = re.compile(r'(?<![\w.])-?\d[\d,]*(?:\.\d+)?')
CID = re.compile(r'\b((?:s\d|gravity)-[a-z0-9-]+)\b')
charts = {}
for f in glob.glob(os.path.join(ROOT, 'charts', '*.json')):
    c = json.load(open(f))
    charts[c['id']] = c


def tokens(s):
    out = []
    for m in NUM.finditer(s):
        t = m.group(0).rstrip(',')
        out.append(t)
    return out


def chart_numbers(c):
    txt = ' '.join(str(c.get(k, '')) for k in ('title', 'subtitle', 'note', 'takeaway', 'x_label', 'y_label', 'units'))
    txt += ' ' + json.dumps(c.get('rank', {}))
    d = c.get('data', {})
    vals = set()
    if 'rows' in d:
        txt += ' ' + ' '.join(str(x) for r in d['rows'] for x in r)
        for r in d['rows']:
            for x in r:
                if isinstance(x, (int, float)):
                    vals.add(float(x))
    for s in d.get('series', []):
        txt += ' ' + str(s.get('name', ''))
        for k in ('x', 'y', 'ci_low', 'ci_high', 'gdp_usd_bn', 'exports_musd_window', 'main_product_share_pct'):
            v = s.get(k)
            if isinstance(v, list):
                for x in v:
                    if isinstance(x, (int, float)) and x is not None:
                        vals.add(float(x))
            elif isinstance(v, (int, float)):
                vals.add(float(v))
    toks = set(tokens(txt))
    return toks, vals
CN = {cid: chart_numbers(c) for cid, c in charts.items()}


def numeric(t):
    return float(t.replace(',', ''))


def dp(t):
    return len(t.split('.')[1]) if '.' in t else 0


def matched(tok, cids):
    for cid in cids:
        toks, vals = CN.get(cid, (set(), set()))
        if tok in toks or tok.lstrip('-') in toks or ('-' + tok) in toks:
            return cid
        v = numeric(tok)
        p = dp(tok)
        for x in vals:
            for cand in (x, abs(x), x * 100, x / 1e3, x / 1e6, x / 1e9):
                if abs(round(cand, p) - abs(v)) < 10 ** (-p) / 2 + 1e-9 or abs(round(cand, p) - v) < 10 ** (-p) / 2 + 1e-9:
                    return cid + ' (data)'
    return None
files = sorted(glob.glob(os.path.join(ROOT, 'content', '*.md'))) + sorted(glob.glob(os.path.join(ROOT, 'analysis', '*', 'takeaways.md')))
rows = []
for f in files:
    rel = os.path.relpath(f, ROOT)
    sec = os.path.basename(f).replace('.md', '') if 'content' in rel else rel.split('/')[1]
    sec_charts = [cid for cid in charts if cid.startswith(sec + '-')] if sec not in ('home', 'methods', 'about', 'index') else list(charts)
    for i, para in enumerate(open(f, encoding='utf-8').read().split('\n')):
        if not para.strip():
            continue
        cited = CID.findall(para)
        cited = [c for c in cited if c in charts]
        for tok in tokens(para):
            if CID.search(tok):
                continue
            m = matched(tok, cited) if cited else None
            how = 'cited chart'
            if not m:
                m = matched(tok, sec_charts)
                how = 'section chart' if m else ''
            rows.append(dict(file=rel, line=i + 1, token=tok, matched=m or '', how=how, cited=';'.join(cited), text=para[:400]))
df = pd.DataFrame(rows)
out = os.path.join(SCR, 't51_pages_tokens.csv')
df.to_csv(out, index=False)
un = df[df.matched == '']
un.to_csv(os.path.join(SCR, 't51_pages_unmatched.csv'), index=False)
print('tokens', len(df), 'matched to cited chart', (df.how == 'cited chart').sum(), 'to section chart', (df.how == 'section chart').sum(), 'unmatched', len(un))
print(un.groupby('file').size())
