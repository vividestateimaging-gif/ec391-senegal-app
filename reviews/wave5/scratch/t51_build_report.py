"""T5.1: assemble reviews/verify-report.md = narrative (scratch/t51_report_head.md) + 8a per-chart/page table +
8b every check row from results.csv. Writes only reviews/verify-report.md."""
import glob, json, os, re, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from lib import ROOT, SCR, RESULTS
head = open(os.path.join(SCR, 't51_report_head.md'), encoding='utf-8').read()
d = pd.read_csv(RESULTS, dtype=str, keep_default_na=False)
d['n'] = pd.to_numeric(d.n, errors='coerce').fillna(1).astype(int)
live = d[d.match.isin(['live-diff', 'live-same'])]
d = d[~d.match.isin(['live-diff', 'live-same'])].copy()
CID = re.compile(r'\b((?:s\d|gravity)-[a-z0-9-]+)\b')
charts = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, 'charts')) if f.endswith('.json'))
M = {'s3-concentration-table': 'M1', 's3-partner-hhi-exports': 'M1', 's3-partner-hhi-imports': 'M1',
     's4-top5-rca': 'M2', 's4-endowments-table': 'M2', 's4-capital-per-worker': 'M2', 's4-abundance-ratios': 'M2',
     's9-current-account': 'M3', 's9-debt': 'M3', 's9-growth-split': 'M3', 's9-inflation-gap': 'M3', 's9-what-to-watch': 'M3'}
OBS = {'s3-commodity-shift': 'note definition', 's3-goods-balance': 'page wording (widest)', 's3-fuel-exports-comtrade': 'page wording (first time)',
       's6-outward-destinations': 'takeaway wording', 's7-investment-provisions': 'TIP count 7 vs 8', 's9-fiscal-balance': 'G1.3 footnote',
       's2-cpi-ranks': 'rank direction not stated', 's2-doing-business': 'rank direction not stated', 's2-lpi-components': 'rank direction not stated',
       's2-lpi-trend': 'rank direction not stated', 's2-wgi-radar': 'rank direction not stated', 's2-wgi-rule-of-law': 'rank direction not stated',
       's4-fuel-share': '0.0 drawn as gaps', 's6-stock-source-trend': '0.0 drawn as gaps', 's6-stock-by-source': '0.0 bar blank',
       'gravity-distance-scatter': '0.1 km last digit', 'gravity-coefficients': 'BACI vs WDI series not named', 's3-openness': 'lone 1960 value'}
rows = []
for cid in charts:
    c = json.load(open(os.path.join(ROOT, 'charts', cid + '.json')))
    hit = d[d['where'].str.contains(cid, regex=False) | d.item.str.contains(cid, regex=False)]
    sec = cid.split('-')[0]
    nnum = int(hit.n.sum())
    srcs = '; '.join(sorted({re.sub(r'\s*\(.*', '', r)[:60] for r in hit.raw_file if r}))[:160]
    status = M.get(cid, '')
    status = f'mismatch ({status})' if status else 'match'
    if cid in OBS:
        status += f'; note: {OBS[cid]}'
    how = f'{len(hit)} check rows, {nnum} numbers' if len(hit) else 'checked inside the section rows (see 8b, tag ' + sec + '*)'
    rows.append(f'| {cid} | {c.get("type")} | {c.get("script", "")} | {how} | {srcs} | {status} |')
pages = []
for f in sorted(glob.glob(os.path.join(ROOT, 'content', '*.md'))) + sorted(glob.glob(os.path.join(ROOT, 'analysis', '*', 'takeaways.md'))):
    rel = os.path.relpath(f, ROOT)
    if rel.endswith('README.md'):
        continue
    p = d[(d.tag == 'pages') & (d['where'] == rel)]
    tot = int(p.n.sum())
    mm = int(p[p.match == 'mismatch'].n.sum())
    m_note = '; '.join(p[p.match == 'mismatch'].note)[:220]
    pages.append(f'| {rel} | {tot} | {tot - mm} | {mm} | {m_note} |')


def esc(s, k=170):
    s = str(s).replace('|', '/').replace('\n', ' ')
    return s if len(s) <= k else s[:k - 3] + '...'
order = ['s1', 's2', 's3', 's4', 's5', 's6', 's7', 's9', 'gravity', 'pages', 'classdeck', 'online', 'live_ranks', 'g13_g14', 'g14']
d['ord'] = d.tag.map(lambda t: next((i for i, o in enumerate(order) if t.startswith(o)), 99))
d = d.sort_values(['ord', 'tag'], kind='stable')
full = ['| # | Where (page / chart id) | What | Value shown | Value re-derived | Raw file | Match | n | Note |', '|---|---|---|---|---|---|---|---|---|']
for i, r in enumerate(d.itertuples(), 1):
    full.append(f'| {i} | {esc(r.where, 70)} | {esc(r.item, 120)} | {esc(r.shown, 80)} | {esc(r.rederived, 110)} | {esc(r.raw_file, 90)} | {r.match} | {r.n} | {esc(r.note, 160)} |')
out = head.rstrip() + '\n\n### 8a. One line per chart, page and takeaway file\n\n'
out += '| Chart | Type | Script | Checks | Raw or clean files used | Result |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n\n'
out += '| Page or takeaway file | Numbers | Match | Mismatch (repeats of M1-M3) | Which |\n|---|---|---|---|---|\n' + '\n'.join(pages) + '\n\n'
out += f'### 8b. Every check row ({len(d)} rows)\n\n' + '\n'.join(full) + '\n'
dest = os.path.join(ROOT, 'reviews', 'verify-report.md')
open(dest, 'w', encoding='utf-8').write(out)
print('wrote', dest, len(out), 'chars;', len(rows), 'charts;', len(pages), 'pages;', len(d), 'rows')
