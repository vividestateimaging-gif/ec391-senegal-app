"""T5.1 section 9 ANSD: every point of s9-monthly-ramp and s9-monthly-tonnes is looked up in the raw BMSCE bulletin page
that the clean file cites (value printed on the row of the product label), then the note numbers are recomputed. Read-only."""
import os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s9_ansd')
C = pd.read_csv(os.path.join(CLEAN, 'ansd_bmsce_monthly.csv'))


def fmt_sp(v):
    s = f'{int(round(v)):,}'.replace(',', ' ')
    return s


def page_text(f, p):
    t = docs.text(f)
    a = t.find(f'[[page {p}]]'); b = t.find('[[page', a + 5)
    return re.sub(r'\s+', ' ', t[a:b if b > 0 else len(t)])


def in_row(f, p, label, v):
    seg = page_text(f, p)
    hits = [m.start() for m in re.finditer(re.escape(label), seg)]
    target = fmt_sp(v)
    for h in hits:
        row = seg[h + len(label):h + len(label) + 160]
        row = re.split(r'\s[A-Z][A-Z]{3,}', ' ' + row)[0]
        if re.search(r'(^|\s)' + re.escape(target) + r'(\s|$)', ' ' + row + ' '):
            return True, row[:120]
        if v == 0 and re.search(r'(^|\s)-(\s|$)', ' ' + row + ' '):
            return True, 'zero printed as "-": ' + row[:100]
    return False, (seg[hits[0] + len(label):hits[0] + len(label) + 120] if hits else 'label not on page')

charts = {'s9-monthly-ramp': {'Crude oil': 'exports_crude_oil', 'Liquefied natural gas': 'exports_lng', 'Other petroleum products': 'exports_other_petroleum_products'},
          's9-monthly-tonnes': {'Crude oil exports': 'exports_crude_oil', 'LNG exports': 'exports_lng', 'Crude oil imports (refinery)': 'imports_crude_oil'}}
vals = {}
for cid, mp in charts.items():
    meas = 'value' if cid.endswith('ramp') else 'net_weight'
    bad_c = []; bad_r = []; n = 0
    for s in chart(cid)['data']['series']:
        ser = mp[s['name']]
        for x, y in zip(s['x'], s['y']):
            if y is None:
                continue
            n += 1
            q = C[(C.series == ser) & (C.period == x) & (C.measure == meas)]
            if len(q) != 1:
                bad_c.append((ser, x, y, 'no clean row')); continue
            q = q.iloc[0]
            cv = q.value / 1e3
            vals[(cid, ser, x)] = y
            if abs(cv - y) > 0.0006:
                bad_c.append((ser, x, y, cv))
            ok, row = in_row(q.bulletin_file, int(q.pdf_page), q.row_label_fr, q.value)
            if not ok:
                bad_r.append((ser, x, q.value, os.path.basename(q.bulletin_file), int(q.pdf_page), row))
    log(cid, f'every point vs clean file ({meas})', f'{n} pts', f'{n - len(bad_c)} match', 'data/clean/ansd_bmsce_monthly.csv', 'match' if not bad_c else 'mismatch', str(bad_c[:6]), n=n)
    log(cid, 'every point found on the row of the cited raw bulletin page', f'{n} pts', f'{n - len(bad_r)} found', 'data/raw/ansd/bmsce_*.pdf', 'match' if not bad_r else 'mismatch', str(bad_r[:4]), n=n)
    print(cid, n, 'clean bad', bad_c[:4], 'raw not found', len(bad_r))
    for b_ in bad_r:
        print('   NOT FOUND', b_)
# note numbers
V = lambda ser, meas: C[(C.series == ser) & (C.measure == meas)].set_index('period').value
cv, ct_, lv, lt, ov, ot, mt = V('exports_crude_oil', 'value') / 1e3, V('exports_crude_oil', 'net_weight') / 1e3, V('exports_lng', 'value') / 1e3, V('exports_lng', 'net_weight') / 1e3, V('exports_other_petroleum_products', 'value') / 1e3, V('exports_other_petroleum_products', 'net_weight') / 1e3, V('imports_crude_oil', 'net_weight') / 1e3
tot = V('exports_total', 'value') / 1e9
per = lambda y, m0=1, m1=12: [f'{y}-{m:02d}' for m in range(m0, m1 + 1)]
S = lambda s, ps: float(sum(s.get(p, 0) for p in ps))
P = 's9-monthly-* notes / page'


def chk(item, shown, val, dp, note=''):
    ok = same(shown, val, dp)
    log(P, item, shown, None if val is None else round(val, max(dp, 0) + 3), 'data/clean/ansd_bmsce_monthly.csv (points traced to raw above)', 'match' if ok else 'mismatch', note)
    print('OK ' if ok else 'MISMATCH', item, shown, val)
chk('Crude exports 2025, million tonnes', 5.12, S(ct_, per(2025)) / 1e3, 2)
chk('Crude exports 2025, billion FCFA', 1528, S(cv, per(2025)), 0)
chk('Crude Jan-Sep 2026, million tonnes', 4.29, S(ct_, per(2026, 1, 9)) / 1e3, 2)
chk('Crude Jan-Sep 2025, million tonnes', 3.79, S(ct_, per(2025, 1, 9)) / 1e3, 2)
chk('Tonnes Jan-Sep 2026 vs 2025, %', 13.1, 100 * (S(ct_, per(2026, 1, 9)) / S(ct_, per(2025, 1, 9)) - 1), 1)
chk('Value Jan-Sep 2026 vs 2025, %', 33.0, 100 * (S(cv, per(2026, 1, 9)) / S(cv, per(2025, 1, 9)) - 1), 1)
uv = lambda ps: S(cv, ps) / S(ct_, ps)
chk('Average value per kg Jan-Sep 2026 vs 2025, %', 17.5, 100 * (uv(per(2026, 1, 9)) / uv(per(2025, 1, 9)) - 1), 1)
for y, v in [(2023, 1.32), (2024, 1.18), (2025, 1.42)]:
    chk(f'Crude imports {y}, million tonnes', v, S(mt, per(y)) / 1e3, 2)
chk('Pre-first-oil crude Jun-Dec 2023, bn FCFA', 10.7, S(cv, per(2023, 6, 12)), 1)
chk('Pre-first-oil crude Jan-May 2024, bn FCFA', 8.4, S(cv, per(2024, 1, 5)), 1)
for p, v in [('2024-06', 2.2), ('2024-07', 0.2), ('2024-08', 0.5), ('2024-09', 117.5)]:
    chk(f'Crude {p}, bn FCFA', v, cv.get(p), 1)
chk('Crude 2024-09, thousand tonnes', 333, ct_.get('2024-09'), 0)
first10 = next(p for p in sorted(cv.index) if cv[p] / tot.get(p, np.inf) > 0.10)
log(P, 'First month crude > 10% of exports', '2024-09', first10, 'data/clean/ansd_bmsce_monthly.csv', 'match' if first10 == '2024-09' else 'mismatch')
chk('Other petroleum products 2024-07, bn FCFA', 163.5, ov.get('2024-07'), 1)
for p, v in [('2024-07', 549), ('2024-06', 556), ('2024-08', 553)]:
    chk(f'Other products unit value {p}, FCFA per kg', v, 1e3 * ov[p] / ot[p], 0)
chk('Crude unit value 2024-09, FCFA per kg', 353, 1e3 * cv['2024-09'] / ct_['2024-09'], 0)
fl = next(p for p in sorted(lv.index) if lv[p] > 0)
log(P, 'First positive LNG month; value and tonnes', '2025-05; 9.0 bn; 36 kt', f'{fl}; {lv[fl]:.2f}; {lt[fl]:.1f}', 'data/clean/ansd_bmsce_monthly.csv', 'match' if fl == '2025-05' and same(9.0, lv[fl], 1) and same(36, lt[fl], 0) else 'mismatch', n=3)
c25 = [cv[p] for p in per(2025) if p in cv]
log(P, 'Crude months in 2025 ranged 36 to 303 bn FCFA', '36; 303', f'{min(c25):.1f}; {max(c25):.1f}', 'data/clean/ansd_bmsce_monthly.csv', 'match' if same(36, min(c25), 0) and same(303, max(c25), 0) else 'mismatch', n=2)
chk('Crude + LNG share of 2025 exports, %', 28.3, 100 * (S(cv, per(2025)) + S(lv, per(2025))) / S(tot, per(2025)), 1)
chk('Crude + LNG share of Jan-Sep 2026 exports, %', 34.5, 100 * (S(cv, per(2026, 1, 9)) + S(lv, per(2026, 1, 9))) / S(tot, per(2026, 1, 9)), 1)
chk('Plateau note: crude months in production (11 Jun 2024 to end-2025 = 19, to Sep 2026 = 28)', 28, len(per(2024, 6, 12)) + 12 + 9, 0, 'months Jun 2024 - Sep 2026 inclusive')
# exports_total for the months used in shares: check against Tableau 1 on the cited page
bad = []
for p in per(2025) + per(2026, 1, 9):
    q = C[(C.series == 'exports_total') & (C.period == p) & (C.measure == 'value')].iloc[0]
    seg = page_text(q.bulletin_file, int(q.pdf_page))
    digits = re.sub(r'\D', '', seg)
    if str(int(q.value)) not in digits:
        bad.append((p, q.value, os.path.basename(q.bulletin_file), int(q.pdf_page)))
log(P, 'Monthly total exports (Tableau 1, FCFA) 2025-01..2026-09 found on cited raw page', '21 months', f'{21 - len(bad)} found', 'data/raw/ansd/bmsce_*.pdf', 'match' if not bad else 'mismatch', str(bad[:4]), n=21)
print('totals not found', bad[:4])
