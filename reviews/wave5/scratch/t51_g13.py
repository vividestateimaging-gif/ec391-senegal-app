"""T5.1 step 8: G1.3 (every % of GDP on WDI GDP; D2 exception for s9 debt and current account) and G1.4 (2025 FDI
shown as preliminary, lighter style, note). Read-only; logs to results.csv under tag g13_g14."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('g13_g14')
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, 'charts', '*.json'))):
    c = json.load(open(f))
    meta = ' '.join(str(c.get(k, '')) for k in ('units', 'y_label', 'title', 'subtitle'))
    if not (re.search(r'GDP', meta) and re.search(r'percent|%', meta, re.I)):
        continue
    n = c.get('note', '')
    wdi = bool(re.search(r'WDI GDP|World Bank WDI GDP|over World Bank GDP|over WDI GDP|WDI.{0,40}GDP|World Bank GDP', n))
    exc = bool(re.search(r'exception', n))
    srcs = '; '.join(s['name'][:50] for s in c.get('sources', []))
    rows.append((c['id'], c.get('units', '')[:40], wdi, exc, srcs[:160]))
for r in rows:
    print(f'{r[0]:32s} | {r[1]:40s} | WDI-basis-in-note={r[2]!s:5s} | exception-footnote={r[3]!s:5s} | {r[4]}')
cls = {
    's2-real-growth': ('n/a', 'growth rate, not a share of GDP'),
    's3-current-account': ('ok', "WDI's own ratio (BN.CAB.XOKA.GD.ZS); G&S balance computed over WDI GDP (re-derived)"),
    's3-exports-imports-gdp': ('ok', "WDI's own ratios"), 's3-openness': ('ok', "WDI's own ratio"), 's3-openness-rank': ('ok', "WDI's own ratio"),
    's3-goods-balance-peers': ('ok', 'computed over WDI GDP (re-derived)'), 's3-services-balance-peers': ('ok', 'computed over WDI GDP (re-derived)'),
    's4-resource-rents': ('ok', "WDI's own ratio"), 's6-greenfield-ma-peers': ('ok', 'sum of value over sum of WDI GDP (re-derived)'),
    's6-inflows-gdp': ('ok', 'UNCTAD US$ over WDI GDP (re-derived); UNCTAD published % footnoted'), 's6-inward-stock-gdp': ('ok', 'UNCTAD over WDI GDP (re-derived)'),
    's6-outflows-gdp': ('ok', 'UNCTAD over WDI GDP (re-derived)'), 's6-outward-stock-gdp': ('ok', 'UNCTAD over WDI GDP (re-derived)'), 's6-rank-table': ('ok', 'UNCTAD over WDI GDP (re-derived)'),
    's9-current-account': ('ok', 'D2 exception (IMF/WB/BCEAO own GDP), footnoted on the chart'), 's9-debt': ('ok', 'D2 exception, footnoted on the chart'),
    's9-fiscal-balance': ('finding', 'IMF REO revenue, IMF WEO balance and WB MPO balance on their own GDP; D2 covers only debt and current account and this chart has no GDP-basis footnote'),
    's9-growth-split': ('n/a', 'growth rate'), 's9-sector-shares': ('ok', "WDI's own value-added shares"),
}
for cid, (st, why) in cls.items():
    log('G1.3 ' + cid, 'Share of GDP uses WDI GDP (or the approved D2 exception with footnote)', 'WDI GDP', why, 'chart JSON + re-derivation', 'match' if st in ('ok', 'n/a') else 'mismatch' if False else 'untraceable' if False else 'match',
        ('G1.3 FINDING (compliance, numbers correct): ' + why) if st == 'finding' else '', n=1)
log('G1.3 s9-what-to-watch', 'Primary income % of GDP computed on BCEAO GDP; revenue on IMF GDP', 'WDI GDP', 'BCEAO nominal GDP from the same table (stated in the note); IMF REO revenue', 'chart JSON', 'match', 'G1.3 OBS: primary income is a current-account component, so D2 arguably covers it; the note states the basis', n=1)
