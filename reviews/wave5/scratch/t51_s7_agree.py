"""T5.1 section 7: s7-agreements and s7-integration-stages numbers (dates, depth, partner counts) from raw DESTA CSVs and
the raw WTO RTA export. Read-only on the project."""
import os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s7_agree')
DL = 'data/raw/desta/desta_list_of_treaties_02_03.csv'
DI = 'data/raw/desta/desta_indices_version_02_03.csv'
RT = 'data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx'
d = pd.read_csv(os.path.join(ROOT, DL), encoding='latin-1', low_memory=False)
di = pd.read_csv(os.path.join(ROOT, DI), encoding='latin-1', low_memory=False)
rta = pd.read_excel(os.path.join(ROOT, RT))
cs = [f'c{i}' for i in range(1, 92)]
d['members'] = d[cs].apply(lambda r: {int(v) for v in r if pd.notna(v)}, axis=1)
sen_rows = d[d.members.map(lambda m: 686 in m)]
base = sen_rows[sen_rows.entry_type == 'base_treaty']
log('s7-agreements note', 'DESTA v2.3 base treaties that include Senegal', '18', str(len(base)), DL, 'match' if len(base) == 18 else 'mismatch')
# partner counts: largest member list over the treaty's entries (base, accessions...), minus Senegal
def maxlist(bt):
    e = d[d.base_treaty == bt]
    union = set().union(*e.members)
    return max(len(m) for m in e.members) - 1, len(union) - 1
dname = {r.name: r.base_treaty for r in base.itertuples()}
rows = chart('s7-agreements')['data']['rows']
name2bt = {'West African Economic and Monetary Union': 688, 'Economic Community of West African States (ECOWAS), revised treaty': 367,
           'African Continental Free Trade Area (AfCFTA)': 988, 'African Economic Community': 3, 'EC West African States EPA': 980, 'Cotonou Agreement': 253,
           'Lome IV': 587, 'Lome III': 586, 'Lome II': 585, 'Lome I': 584, 'Yaounde II': 690, 'Yaounde I': 689,
           'Economic Community of West African States (ECOWAS)': 366, 'West African Economic Community (CEAO)': 780,
           'Customs and Economic Union of West African States (UDEAO)': 726, 'West African Customs Union (UDAO)': 779, 'Morocco Senegal': 769, 'Senegal Tunisia': 776}
bad = []; n = 0; info = []
for r in rows:
    bt = name2bt.get(r[0])
    if bt is None:
        continue
    # depth
    q = di[di.base_treaty == bt]
    dep = str(int(q.depth_index.iloc[0])) if len(q) else 'n/a'
    if bt == 988:
        dep_ok = r[6].startswith('5')
    else:
        dep_ok = r[6] == dep
    n += 1
    if not dep_ok:
        bad.append((r[0], 'depth', r[6], dep))
    # partner count
    m = re.match(r'(\d+) other', r[2])
    if m and bt not in (688, 367):
        mx, un = maxlist(bt)
        n += 1
        if int(m.group(1)) not in (mx, un):
            bad.append((r[0], 'partners', m.group(1), f'max list {mx}, union {un}'))
        info.append((r[0], m.group(1), mx, un))
    # DESTA years when WTO has no record
    b = base[base.base_treaty == bt].iloc[0]
    yr = str(int(b.year)) if pd.notna(b.year) else None
    ey = str(int(b.entryforceyear)) if pd.notna(b.entryforceyear) else 'No date recorded'
    if re.fullmatch(r'\d{4}', r[3]):
        n += 1
        if r[3] != yr:
            bad.append((r[0], 'signed year', r[3], yr))
    if re.fullmatch(r'\d{4}', r[4]) or r[4] == 'No date recorded':
        n += 1
        if r[4] != ey:
            bad.append((r[0], 'in force year', r[4], ey))
print('partner counts (shown, max list, union):', info)
log('s7-agreements', 'DESTA depth (17 coded or n/a), partner counts, DESTA years where WTO has none', f'{n} cells', f'{n - len(bad)} match', DL + ' + ' + DI, 'match' if not bad else 'mismatch', str(bad), n=n)
print('agreements DESTA bad', bad)
# WTO RTA dates
fmt = lambda t: f'{t.day} {t.strftime("%B")} {t.year}'
R = {r['RTA Name']: r for _, r in rta.iterrows()}
wto = {'Economic Community of West African States (ECOWAS), revised treaty': 'Economic Community of West African States (ECOWAS)',
       'African Continental Free Trade Area (AfCFTA)': 'African Continental Free Trade Area (AfCFTA)', 'Lome III': 'Third Convention of Lomé',
       'Lome II': 'Second Convention of Lomé', 'Lome I': 'First Convention of Lomé', 'Yaounde II': 'Yaoundé II', 'Yaounde I': 'Yaoundé I',
       'West African Economic and Monetary Union': 'West African Economic and Monetary Union (WAEMU)'}
bad = []; n = 0
for r in rows:
    k = wto.get(r[0])
    if not k:
        continue
    w = R[k]
    sig = fmt(w['Date of Signature (G)']); eif = fmt(w['Date of Entry into Force (G)'])
    n += 2
    if r[3] != sig:
        bad.append((r[0], 'signed', r[3], sig))
    if eif not in r[4]:
        bad.append((r[0], 'in force', r[4], eif))
    if pd.notna(w['Inactive Date']):
        n += 1
        ina = fmt(w['Inactive Date'])
        if ina not in r[7]:
            bad.append((r[0], 'inactive', r[7], ina))
log('s7-agreements', 'WTO RTA signature, entry into force and inactive dates', f'{n} dates', f'{n - len(bad)} match', RT, 'match' if not bad else 'mismatch', str(bad), n=n)
print('agreements WTO bad', bad)
epa = rta[rta['RTA Name'] == 'EU - West Africa EPA'].Status.iloc[0]
log('s7-agreements', 'EPA status in WTO list', 'under negotiation', epa, RT, 'match' if 'negotiation' in epa.lower() else 'mismatch')
# AfCFTA: 54 signatories in DESTA; integration-stages '54 signatories (DESTA)'
mx, un = maxlist(988)
log('s7-integration-stages / s7-agreements', 'AfCFTA signatories (DESTA) = 54 incl. Senegal; 53 other', '54; 53', f'max list {mx + 1}, union {un + 1}', DL, 'match' if 54 in (mx + 1, un + 1) else 'mismatch', n=2)
# AEC framework in force 12 May 1994 (UNCTAD): TIPs CSV 'AU Treaty (1991)' EIF 12/05/1994
t = pd.read_csv(os.path.join(ROOT, 'data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv'))
au = t[t['Short title'] == 'AU Treaty (1991)'].iloc[0]
log('s7-agreements', 'African Economic Community framework treaty in force since 12 May 1994 (UNCTAD)', '12 May 1994', au['Date of entry into force'], 'data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv', 'match' if au['Date of entry into force'] == '12/05/1994' else 'mismatch')
eco75 = t[t['Short title'] == 'ECOWAS Treaty (1975)'].iloc[0]
log('s7-agreements', 'ECOWAS 1975 terminated 23 August 1995 (UNCTAD)', '23 August 1995', eco75['Termination date'], 'data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv', 'match' if eco75['Termination date'] == '23/08/1995' else 'mismatch')
eco79 = t[t['Short title'].str.startswith('ECOWAS Protocol on Movement')].iloc[0]
log('s7-integration-stages', 'Free movement protocol signed 29 May 1979, in force 8 April 1980 (UNCTAD)', '29 May 1979; 8 April 1980', f"{eco79['Date of signature']}; {eco79['Date of entry into force']}", 'data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv', 'match' if (eco79['Date of signature'], eco79['Date of entry into force']) == ('29/05/1979', '08/04/1980') else 'mismatch', n=2)
# count of agreements in force (WAEMU, ECOWAS, AfCFTA) and members now (8, 12)
log('s7-agreements takeaway', '3 agreements in force (AEC framework not counted); depth 5 / 3 / 2', '3; 5; 3; 2', '3 (WAEMU, ECOWAS revised, AfCFTA: in force in WTO RTA; AEC listed as framework); DESTA 688 -> ' + str(int(di[di.base_treaty == 688].depth_index.iloc[0])) + ', 367 -> ' + str(int(di[di.base_treaty == 367].depth_index.iloc[0])), DI + ' + ' + RT, 'match' if int(di[di.base_treaty == 688].depth_index.iloc[0]) == 3 and int(di[di.base_treaty == 367].depth_index.iloc[0]) == 2 else 'mismatch', 'AfCFTA depth 5 is the project\'s own derivation (stated as such); not re-derived', n=3)
# WAEMU members 8 / ECOWAS 12 (BCEAO list and WTO list less 3 exits)
eco_w = R['Economic Community of West African States (ECOWAS)']
cur = str(eco_w['Current signatories'])
n_eco = len([s for s in re.split(r';\s*', cur) if s.strip()])
log('s7-integration-stages / s7-agreements', 'ECOWAS members in WTO list (15) less 3 exits = 12; 11 others', '12; 11', f'WTO current signatories: {n_eco} -> {n_eco - 3}', RT, 'match' if n_eco - 3 == 12 else 'mismatch', cur[:200], n=2)
wa = R['West African Economic and Monetary Union (WAEMU)']
n_wa = len([s for s in re.split(r';\s*', str(wa['Current signatories'])) if s.strip()])
log('s7-integration-stages / s7-agreements', 'WAEMU members 8; 7 others', '8; 7', f'WTO current signatories: {n_wa}', RT, 'match' if n_wa == 8 else 'mismatch', str(wa['Current signatories'])[:200], n=2)
