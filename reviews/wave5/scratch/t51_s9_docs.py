"""T5.1 section 9 documents: World Bank MPO April 2026 table, BCEAO 2024 Tableau 1 (OCR), BCEAO bulletin Sept 2026
inflation table, s9-timeline quotes and other quoted numbers. Read-only on the project."""
import os, re, sys, unicodedata
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s9_docs')


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('’', "'").replace('‘', "'").replace('–', '-').replace('—', '-').replace('­', '')
    return re.sub(r'\s+', ' ', s).strip().lower()


def num(s):
    return float(s.replace('.', '').replace(',', '.')) if re.search(r',\d', s) else float(s)

# 1. MPO April 2026, Senegal table (SSA volume p.77)
MPO = 'data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf'
t = docs.text(MPO)
a = t.find('[[page 77]]'); seg = re.sub(r'\s+', ' ', t[a:t.find('[[page', a + 5)])
rowv = lambda lab: [float(x) for x in re.search(re.escape(lab) + r' ((?:-?\d+\.\d ?){6})', seg).group(1).split()]
mpo = {'growth': rowv('Real GDP growth, at constant market prices'), 'ca': rowv('Current account balance (% of GDP)'),
       'fiscal': rowv('Fiscal balance (% of GDP)'), 'debt': rowv('Debt (% of GDP)')}
yrs = [2023, 2024, 2025, 2026, 2027, 2028]
print('MPO', mpo)
for cid, key in [('s9-growth-split', 'growth'), ('s9-current-account', 'ca'), ('s9-fiscal-balance', 'fiscal'), ('s9-debt', 'debt')]:
    s = [x for x in chart(cid)['data']['series'] if 'World Bank' in x['name']][0]
    ref = dict(zip(yrs, mpo[key]))
    bad = [(x, y, ref.get(int(x))) for x, y in zip(s['x'], s['y']) if y is not None and not same(y, ref.get(int(x)), 1)]
    log(cid, f"series {s['name']!r} (MPO April 2026 table, SSA volume PDF p.77)", f"{len(s['y'])} pts", f'{len(s["y"]) - len(bad)} match', MPO, 'match' if not bad else 'mismatch', str(bad), n=len(s['y']))
    print(cid, 'MPO bad', bad)
log('s9 notes / page', 'MPO: CA 2024 -12.5, 2025 -5.5, 2026 -6.2; debt 111.0 / 122.7 / 118.9, 2028 118.2; growth 2024 6.1, 2026 2.2; deficit 2028 4.0',
    '-12.5; -5.5; -6.2; 111.0; 122.7; 118.9; 118.2; 6.1; 2.2; -4.0', f"{mpo['ca'][1]}; {mpo['ca'][2]}; {mpo['ca'][3]}; {mpo['debt'][0]}; {mpo['debt'][1]}; {mpo['debt'][2]}; {mpo['debt'][5]}; {mpo['growth'][1]}; {mpo['growth'][3]}; {mpo['fiscal'][5]}", MPO,
    'match' if (mpo['ca'][1:4], mpo['debt'][:3], mpo['debt'][5], mpo['growth'][1], mpo['growth'][3], mpo['fiscal'][5]) == ([-12.5, -5.5, -6.2], [111.0, 122.7, 118.9], 118.2, 6.1, 2.2, -4.0) else 'mismatch', n=10)
# 2. BCEAO 2024 Tableau 1 (OCR of image table, raw OCR file in manifest)
OCR = 'data/raw/bceao/ocr_bop2024/page_21.txt'
o = open(os.path.join(ROOT, OCR), encoding='utf-8').read()
car = [num(x) for x in re.search(r'Compte courant / PIB \(%\) (.+)', o).group(1).split()]
pline = re.sub(r',\s+(\d)', r',\1', re.search(r'Revenu primaire (.+)', o).group(1))
pri = [num(re.sub(r'[^\d,.\-]', '', x)) for x in pline.split() if re.search(r'\d', x)]   # OCR prints '-690, 1' for -690,1
gdp = [num(x) for x in re.search(r'PIB nominal (.+)', o).group(1).split()]
print('BCEAO CA', car, 'primary', pri, 'gdp', gdp)
s = [x for x in chart('s9-current-account')['data']['series'] if 'BCEAO' in x['name']][0]
ref = dict(zip(range(2019, 2025), car))
bad = [(x, y, ref.get(int(x))) for x, y in zip(s['x'], s['y']) if not same(y, ref.get(int(x)), 1)]
log('s9-current-account', "series 'Current account (BCEAO balance of payments)' 2019-2024 (BCEAO 2024 Tableau 1, OCR)", '6 pts', f'{6 - len(bad)} match', OCR, 'match' if not bad else 'mismatch', str(bad), n=6)
p23, p24 = 100 * pri[4] / gdp[4], 100 * pri[5] / gdp[5]
log('s9-what-to-watch', 'BCEAO primary income balance % GDP 2024 / 2023', '-5.5 / -3.7', f'{p24:.2f} / {p23:.2f} (from {pri[5]} / {gdp[5]} and {pri[4]} / {gdp[4]} bn FCFA)', OCR, 'match' if same(-5.5, p24, 1) and same(-3.7, p23, 1) else 'mismatch', n=2)
log('s9-current-account note', 'BCEAO CA 2024 -11.3', '-11.3', str(car[5]), OCR, 'match' if car[5] == -11.3 else 'mismatch')
# 3. BCEAO bulletin Sept 2026, Tableau 2.3.2.1
BUL = 'data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf'
bt = re.sub(r'\s+', ' ', docs.text(BUL))
seg = bt[bt.find("Tableau 2.3.2.1 : Evolution de l'inflation"):]
seg = seg[:seg.find('Tableau 2.3.2.2')]
names = [('Bénin', 'Benin'), ('Burkina', 'Burkina Faso'), ("Côte d'Ivoire", "Côte d'Ivoire"), ('Guinée-Bissau', 'Guinea-Bissau'), ('Mali', 'Mali'), ('Niger', 'Niger'), ('Sénégal', 'Senegal'), ('Togo', 'Togo'), ('UEMOA', 'WAEMU (8 countries)')]
tab = {}
for fr, en in names:
    m = re.search(re.escape(fr) + r' ((?:-?\d+,\d ?){8})', seg)
    v = [num(x) for x in m.group(1).split()]
    tab[en] = [v[0], v[1], v[2], v[7]]   # 2023, 2024, 2025, sept-26
bad = []
for s in chart('s9-waemu-inflation')['data']['series']:
    for a_, b_ in zip(s['y'], tab[s['name']]):
        if not same(a_, b_, 1):
            bad.append((s['name'], a_, b_))
log('s9-waemu-inflation', '9 rows x 4 periods (Tableau 2.3.2.1, bulletin PDF p.60; clean file says p.58)', '36 values', f'{36 - len(bad)} match', BUL, 'match' if not bad else 'mismatch', str(bad), n=36)
print('waemu bad', bad)
ctry = [en for _, en in names[:-1]]
rk = lambda i: sorted(tab[c][i] for c in ctry).index(tab['Senegal'][i]) + 1
log('s9-waemu-inflation / page / what-to-watch', 'SEN rank of 8 (1 = lowest): 2025 and Sept 2026; WAEMU averages 0.0 and 1.9', '7 of 8; 2 of 8; 0.0; 1.9', f"{rk(2)} of 8; {rk(3)} of 8; {tab['WAEMU (8 countries)'][2]}; {tab['WAEMU (8 countries)'][3]}", BUL, 'match' if (rk(2), rk(3), tab['WAEMU (8 countries)'][2], tab['WAEMU (8 countries)'][3]) == (7, 2, 0.0, 1.9) else 'mismatch', n=4)
# 4. s9-timeline rows: quote present in the cited raw file
tl = pd.concat([pd.read_csv(os.path.join(CLEAN, 's9_case_timeline.csv'))[['quote', 'source_file']],
                pd.read_csv(os.path.join(CLEAN, 'policy_case_facts.csv'))[['quote', 'source_file']]], ignore_index=True)
tl = pd.concat([tl, pd.DataFrame({'quote': ['Oil production is expected to be delayed in the Sangomar field', 'Financial envelope: about US$2.2 billion'],
                                  'source_file': ['data/raw/imf/country-reports/' + f for f in os.listdir(os.path.join(RAW, 'imf/country-reports')) if '23-435' in f or '23435' in f][:1] + ['data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html']})], ignore_index=True)
rows = chart('s9-timeline')['data']['rows']
cache = {}
nbad = 0; bad = []
for r in rows:
    q = r[3]
    cands = tl[tl.quote.astype(str).map(norm).str.startswith(norm(q)[:40])]
    files = list(cands.source_file.unique()) if len(cands) else []
    if not files:
        # timeline rows built from other clean facts (BCEAO chronology / CFA page / ANSD)
        files = {'Le franc CFA est dévalué': ['data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf'], 'LNG line first positive': []}.get(next((k for k in ['Le franc CFA est dévalué', 'LNG line first positive'] if q.startswith(k)), ''), [])
    found = False
    for f in files:
        if f not in cache:
            cache[f] = norm(docs.text(f))
        if norm(q) in cache[f]:
            found = True
    if q.startswith('LNG line first positive'):
        found = None
    if found is False:
        bad.append((r[0], q[:60], files))
log('s9-timeline', '19 rows: quote found verbatim (whitespace and apostrophes normalised) in the cited raw file', '19 rows', f'{19 - len(bad) - 1} found, 1 data row (ANSD) checked separately', '; '.join(sorted(cache)), 'match' if not bad else 'mismatch', str(bad), n=19)
print('timeline bad', bad)
# dates and numbers in the timeline text that the quotes carry
chk_pairs = [('12 January 1994', 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf', r'12 janvier - changement de parité du franc cfa'),
             ('IMF PR 24/226: approved June 26, 2023', 'data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html', r'approved by the imf executive board on june 26, 2023'),
             ('IMF PR 25/282: 118.8 percent at end-2024', 'data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html', r'118\.8 percent'),
             ('IMF PR 26/282: US$2.2 billion, 36-month ECF', 'data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html', r'us\$2\.2 billion'),
             ('IMF PR 26/282: 36-month', 'data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html', r'36-month'),
             ('IMF PR 26/282: non-hydrocarbon growth 4.7% y-o-y Q1 2026', 'data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html', r'rebounded to 4\.7 percent'),
             ("IMF staff: deficit 13.4% (2024) to 6.4% (2025)", 'data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html', r'from 13\.4 percent of gdp in 2024 to 6\.4 percent of gdp in 2025'),
             ('IMF CR 19/28: hydrocarbon revenue 0.5% 0.9% 1.6% of GDP', 'data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf', r'of which hydrocarbon - - - 0\.5% 0\.9% 1\.6%'),
             ('IMF CR 23/250: at least 10 percent to the intergenerational fund', 'data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf', r'at least 10 percent of oil and gas revenues allocated to the intergenerational fund'),
             ('BCEAO 2024: China 65.0% of crude volume', 'data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf', r'absorbe 65,0% du volume export'),
             ('BCEAO 2024: real GDP growth 2024 6.1%', 'data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf', r'6,1%'),
             ('WB MPO April 2026 (Senegal doc): growth 2.2% in 2026', 'data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf', r'slow to 2\.2 percent in 2026'),
             ('WB MPO April 2025: Court of Auditors end-2023 debt 99.7%', 'data/raw/worldbank/T1.6/wb_mpo_ssa_2025_04.pdf', r'99\.7')]
for item, f, pat in chk_pairs:
    if not os.path.exists(os.path.join(ROOT, f)):
        log('s9 notes / page / timeline', item, 'see item', 'raw file missing', f, 'untraceable'); print('MISSING', f); continue
    if f not in cache:
        cache[f] = norm(docs.text(f))
    ok = bool(re.search(pat, cache[f]))
    log('s9 notes / page / timeline', item, 'see item', 'found' if ok else 'NOT found', f, 'match' if ok else 'mismatch')
    print('OK ' if ok else 'CHECK', item)
