"""T5.1 section 7: BIT and TIP tables from the raw UNCTAD IIA Navigator CSVs, DIP for the top-10 FDI sources,
WTO TPR 2017 para 2.28 and WIR 2026 p.171 citations. Read-only on the project."""
import os, re, sys
from datetime import date
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s7_iia')
BR = 'data/raw/unctad_iia/senegal_iia_navigator_bits.csv'
TR = 'data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv'
b = pd.read_csv(os.path.join(ROOT, BR))
t = pd.read_csv(os.path.join(ROOT, TR))
dt = lambda s: date(int(s[6:]), int(s[3:5]), int(s[:2])) if isinstance(s, str) and len(s) == 10 else None
b['sig'] = b['Date of signature'].map(dt); b['eif'] = b['Date of entry into force'].map(dt)
b['inforce'] = b.Status == 'In force'
iso_map = {'United Arab Emirates': 'ARE', 'Canada': 'CAN', 'Portugal': 'PRT', 'Türkiye': 'TUR', 'Kuwait': 'KWT', 'India': 'IND', 'Spain': 'ESP', 'France': 'FRA',
           'Morocco': 'MAR', 'Mali': 'MLI', 'Mauritius': 'MUS', 'Italy': 'ITA', 'Malaysia': 'MYS', 'South Africa': 'ZAF', 'Qatar': 'QAT', 'Egypt': 'EGY',
           'Taiwan Province of China': 'TWN', 'Argentina': 'ARG', 'Korea, Republic of': 'KOR', 'Tunisia': 'TUN', 'United States of America': 'USA',
           'Romania': 'ROU', 'United Kingdom': 'GBR', 'Netherlands': 'NLD', 'Syrian Arab Republic': 'SYR', 'Sweden': 'SWE', 'Germany': 'DEU', 'Switzerland': 'CHE'}
b['iso3'] = b.Parties.map(iso_map)
reg = dict(zip(REG.iso3, REG.region))
b['region'] = b.iso3.map(lambda i: reg.get(i) or 'No World Bank region')
# table rows
rows = chart('s7-bits-table')['data']['rows']
fmt = lambda d: f'{d.day} {d.strftime("%B")} {d.year}' if d else 'Not in force'
bad = []; n = 0
for r in rows:
    q = b[(b.iso3 == r[1]) & (b.sig.map(fmt) == r[3])]
    if len(q) != 1:
        bad.append((r[0], 'no unique raw row')); continue
    q = q.iloc[0]
    yrs = (q.eif - q.sig).days / 365.25 if q.eif else None
    want = [q.region, fmt(q.sig), fmt(q.eif) if q.eif else 'Not in force', 'In force' if q.inforce else 'Signed, not in force', f'{yrs:.1f}' if yrs is not None else 'n/a']
    shown = [r[2], r[3], r[4], r[5], r[6]]
    n += 5
    for a_, w_ in zip(shown, want):
        if a_ != w_:
            bad.append((r[0], a_, w_))
log('s7-bits-table', '29 BIT rows x (WB region, signed, in force, status, years to entry into force)', f'{n} cells', f'{n - len(bad)} match', BR + ' + regions.csv', 'match' if not bad and len(rows) == len(b) else 'mismatch', str(bad), n=n)
print('bits table bad', bad, len(rows), len(b))
nin = int(b.inforce.sum()); term = b['Termination date'].notna().sum()
eca = int(((b.region == 'Europe & Central Asia') & b.inforce).sum())
early = int((b.sig.map(lambda d: d.year) <= 1997).sum())
early_in = int(((b.sig.map(lambda d: d.year) <= 1997) & b.inforce).sum())
last = b.sort_values('sig').iloc[-1]
log('s7-bits-table title/takeaway', '29 signed; 21 in force; 28 partners; none terminated; 10 of 21 in force ECA; last signed 2015 UAE not in force', '29; 21; 28; 0; 10; 2015 ARE', f"{len(b)}; {nin}; {b.Parties.nunique()}; {term}; {eca}; {last.sig.year} {last.iso3} {last.Status}", BR, 'match' if (len(b), nin, b.Parties.nunique(), term, eca, last.sig.year, last.iso3) == (29, 21, 28, 0, 10, 2015, 'ARE') else 'mismatch', n=6)
log('s7-bits-table takeaway', '11 were signed in 1997 or earlier (of the 21 in force? or of all 29?)', '11', f'all BITs signed <= 1997: {early}; in force and signed <= 1997: {early_in}', BR, 'match' if 11 in (early, early_in) else 'mismatch', 'context: sentence is about the 21 in force' if early_in == 11 else '')
print('early', early, early_in)
latest_eif = max(d for d in b.eif if d)
log('s7-bits-table note', 'All 21 entries into force dated 2016 or earlier; last EIF Canada 2016', '2016; Canada', f"{latest_eif.year}; {b[b.eif == latest_eif].Parties.iloc[0]}", BR, 'match' if latest_eif.year == 2016 and b[b.eif == latest_eif].iso3.iloc[0] == 'CAN' else 'mismatch', n=2)
# timeline
tl = chart('s7-bits-timeline')['data']['series']
sig_cum = [int((b.sig.map(lambda d: d.year) <= y).sum()) for y in tl[0]['x']]
eif_cum = [int(b.eif.map(lambda d: d.year if d else 9999).le(y).sum()) for y in tl[1]['x']]
ok = sig_cum == tl[0]['y'] and eif_cum == tl[1]['y']
log('s7-bits-timeline', '2 cumulative series 1962-2026', f"{len(tl[0]['y']) + len(tl[1]['y'])} pts", 'match' if ok else f'sig diff {[(x, a, c) for x, a, c in zip(tl[0]["x"], tl[0]["y"], sig_cum) if a != c][:5]} eif diff {[(x, a, c) for x, a, c in zip(tl[1]["x"], tl[1]["y"], eif_cum) if a != c][:5]}', BR, 'match' if ok else 'mismatch', n=len(tl[0]['y']) + len(tl[1]['y']))
gaps = [(b.eif[i] - b.sig[i]).days / 365.25 for i in b.index if b.eif[i]]
dec = b.sig.map(lambda d: d.year // 10 * 10).value_counts()
log('s7-bits-timeline note/takeaway', 'gap 8 never ratified; median years to EIF 2.8; 2000s most signings 9 of 29', '8; 2.8; 2000s 9', f"{len(b) - nin}; {np.median(gaps):.2f}; {dec.idxmax()}s {dec.max()} (all decades {dec.sort_index().to_dict()})", BR, 'match' if len(b) - nin == 8 and same(2.8, np.median(gaps), 1) and dec.idxmax() == 2000 and dec.max() == 9 and (dec == 9).sum() == 1 else 'mismatch', n=3)
# FDI sources table: DIP 2022 official, top 10 economies
DIP = 'data/raw/imf/imf_dip_SEN_all_indicators.csv'
d = pd.read_csv(os.path.join(ROOT, DIP))
o22 = d[(d.INDICATOR == 'INWD_D_NETLA_FALL_ALL') & (d.DV_TYPE == 'O') & (d.TIME_PERIOD == 2022)].set_index('COUNTERPART_COUNTRY').OBS_VALUE / 1e6
tot = o22['G001']
ec = o22[[k for k in o22.index if k in WB_ECON]].sort_values(ascending=False).head(10)
fs = chart('s7-bits-fdi-sources')['data']['rows']
bad = []; n = 0
status = {}
for iso in ec.index:
    q = b[b.iso3 == iso]
    if q.inforce.any():
        status[iso] = f"In force since {q[q.inforce].eif.iloc[0].year}"
    elif len(q):
        status[iso] = 'Signed in ' + ' and '.join(str(x.year) for x in sorted(q.sig)) + ', not in force'
    else:
        status[iso] = 'No BIT'
for r, iso in zip(fs, ec.index):
    want = [iso, f'{ec[iso]:,.0f}', f'{100 * ec[iso] / tot:.1f}', status[iso]]
    shown = [r[1], r[2], r[3], r[4]]
    n += 4
    for a_, w_ in zip(shown, want):
        if a_ != w_:
            bad.append((r[0], a_, w_))
log('s7-bits-fdi-sources', 'Top 10 sources: ISO3 order, USD m, share, BIT status', f'{n} cells', f'{n - len(bad)} match', DIP + ' + ' + BR, 'match' if not bad else 'mismatch', str(bad), n=n)
print('fdi sources bad', bad)
cov = [i for i in ec.index if b[(b.iso3 == i) & b.inforce].shape[0]]
uns = 100 * (tot - o22[[k for k in o22.index if len(k) == 3 and k.isalpha() and k not in ('G001',)]].sum()) / tot
txs = 100 * o22.get('TX983', np.nan) / tot
log('s7-bits-fdi-sources takeaway/note', '6 of top 10 with BIT in force holding 51%; Australia 17%; total 12,074; 17% no source', '6; 51; 17; 12,074; 17', f"{len(cov)}; {100 * ec[cov].sum() / tot:.1f}; {100 * ec['AUS'] / tot:.1f}; {tot:,.0f}; {txs:.1f}", DIP, 'match' if len(cov) == 6 and round(100 * ec[cov].sum() / tot) == 51 and round(100 * ec['AUS'] / tot) == 17 and round(tot) == 12074 and round(txs) == 17 else 'mismatch', n=5)
# TIPs table
fmt2 = lambda s: (f'{int(s[:2])} {date(2000, int(s[3:5]), 1).strftime("%B")} {s[6:]}' if isinstance(s, str) and len(s) == 10 else (f'{date(2000, int(s[:2]), 1).strftime("%B")} {s[3:]}' if isinstance(s, str) and len(s) == 7 else None))
ip = chart('s7-investment-provisions')['data']['rows']
bad = []; n = 0
for r in ip:
    q = t[t['Short title'] == r[0]]
    if len(q) != 1:
        bad.append((r[0], 'no raw row')); continue
    q = q.iloc[0]
    st = {'In force': 'In force', 'Signed (not in force)': 'Signed, not in force', 'Terminated': f"Terminated on {fmt2(q['Termination date'])}"}[q.Status]
    want = [fmt2(q['Date of signature']), fmt2(q['Date of entry into force']) or 'Not in force', st]
    shown = [r[2], r[3], r[4]]
    n += 3
    for a_, w_ in zip(shown, want):
        if a_ != w_:
            bad.append((r[0], a_, w_))
log('s7-investment-provisions', '15 TIP rows x (signed, in force, status)', f'{n} cells', f'{n - len(bad)} match', TR, 'match' if not bad and len(ip) == len(t) else 'mismatch', str(bad), n=n)
print('tips bad', bad)
tin = t[t.Status == 'In force']
regional_prefix = tin['Short title'].str.match(r'^(ECOWAS|Revised ECOWAS|WAEMU|AU Treaty|AfCFTA)')
via_bloc = tin['Short title'].str.contains('ECOWAS|WAEMU|AU Treaty|AfCFTA')
log('s7-investment-provisions takeaway', 'TIPs in force; of them through ECOWAS, WAEMU or the AU', '10; 7', f"{len(tin)}; titles naming the bloc first: {int(regional_prefix.sum())}; any title naming ECOWAS/WAEMU/AU/AfCFTA: {int(via_bloc.sum())}", TR, 'match' if len(tin) == 10 and int(regional_prefix.sum()) == 7 else 'mismatch',
    "OBS classification: 7 counts AfCFTA as AU and leaves out the in-force 'United States - WAEMU TIFA (2002)', which Senegal is party to through WAEMU; counting it gives 8", n=2)
# AfCFTA parties with BIT in force: Mauritius, South Africa, Tunisia (all AU members) - from DESTA's AfCFTA list in the project; here check BIT side only
afc = {'MUS', 'ZAF', 'TUN', 'MLI', 'MAR', 'EGY'}
afc_in = sorted(b[b.iso3.isin(afc) & b.inforce].iso3)
log('s7-investment-provisions takeaway', 'BITs in force with other AfCFTA parties', 'MUS, ZAF, TUN (3)', ', '.join(afc_in), BR, 'match' if afc_in == ['MUS', 'TUN', 'ZAF'] else 'mismatch', 'African BIT partners: MUS, ZAF, TUN in force; MLI, MAR, EGY signed not in force', n=3)
# citations
for rel, pg, pat, label in [
    ('data/raw/unctad_wir/t17_unctad_wir2026_en.pdf', '171', r'(within|5|five)\s+years', 's7-investment-provisions note: WIR 2026 PDF p.171 BITs ended within 5 years'),
    ('data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf', None, r'2\.28', 's7-bits-table note: WTO TPR 2017 Senegal annex para 2.28 (28 BITs signed, 16 in force)')]:
    tt = docs.text(rel)
    if pg:
        a = tt.find(f'[[page {pg}]]'); bb = tt.find('[[page', a + 5); seg = tt[a:bb]
        m = re.search(pat, seg, re.I | re.S)
        log(label, f'cited p.{pg} contains /{pat}/', f'p.{pg}', re.sub(r'\s+', ' ', seg[max(0, m.start() - 200):m.end() + 100]) if m else 'no hit', rel, 'match' if m else 'mismatch')
        print(label, bool(m), re.sub(r'\s+', ' ', seg[max(0, m.start() - 200):m.end() + 100]) if m else '')
    else:
        i = tt.find('2.28.')
        seg = re.sub(r'\s+', ' ', tt[i:i + 700])
        m = re.search(r'(\d+|twenty-\w+)\s+(bilateral investment|BIT)', seg, re.I)
        print('2.28:', seg[:700])
        ok = bool(re.search(r'28', seg)) and bool(re.search(r'16', seg))
        log(label, 'para 2.28 mentions 28 signed and 16 in force', '28; 16', seg[:300], rel, 'match' if ok else 'mismatch')
