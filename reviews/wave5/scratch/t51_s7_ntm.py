"""T5.1 section 7 NTM charts from WITS raw HTML pages. Read-only on the project."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s7_ntm')
DA = 'data/raw/wits_ntm/wits_ntm_dataavailability.html'
t = re.sub(r'\s+', ' ', docs.text(DA))
counts = {}
for iso, nm in [('SEN', 'Senegal'), ('CIV', "Cote d'Ivoire|Côte d'Ivoire|Cote d&#39;Ivoire"), ('GHA', 'Ghana')]:
    m = re.search(r'(?:' + nm + r') ' + iso + r' (\d{4}) ((?:[A-Z] \(\d+\) ?)+)', t)
    yr = m.group(1)
    counts[iso] = (yr, {k: int(v) for k, v in re.findall(r'([A-Z]) \((\d+)\)', m.group(2))})
print(counts)
ch = chart('s7-ntm-chapters')['data']['series']
letters = ['A', 'B', 'C', 'D', 'E', 'F', 'P']
for s in ch:
    iso = s['iso3']; yr, c = counts[iso]
    ref = [float(c.get(k, 0)) for k in letters]
    ok = ref == s['y'] and yr in s['name']
    other = {k: v for k, v in c.items() if k not in letters}
    log('s7-ntm-chapters', f'{iso} ({yr}) counts by chapter A-F, P', str(s['y']), str(ref) + (f' other chapters not shown: {other}' if other else ''), DA, 'match' if ok else 'mismatch', n=7)
    print('OK ' if ok else 'MISMATCH', iso, s['y'], ref, other)
yr, c = counts['SEN']
tot = sum(c.values())
log('s7-ntm-chapters takeaway', 'SEN 2012: SPS share of 2,575 records; TBT share; E count and share', '50%; 2,575; 4%; 21; 0.8%', f"{100 * c['A'] / tot:.1f}%; {tot}; {100 * c['B'] / tot:.1f}%; {c['E']}; {100 * c['E'] / tot:.2f}%", DA, 'match' if tot == 2575 and round(100 * c['A'] / tot) == 50 and round(100 * c['B'] / tot) == 4 and c['E'] == 21 and round(100 * c['E'] / tot, 1) == 0.8 else 'mismatch', n=5)
# coverage pages
cov = chart('s7-ntm-coverage')['data']['series']
R = {}
for s in cov:
    iso = s['iso3']
    rel = f'data/raw/wits_ntm/wits_ntm_summary_{iso}.html'
    tt = re.sub(r'\s+', ' ', docs.text(rel))
    mi = re.search(r'Importations of .{0,40}? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%', tt)
    me = re.search(r'Exports of .{0,40}? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%', tt)
    ref = [float(mi.group(1)), float(mi.group(2)), float(me.group(1)), float(me.group(2))]
    R[iso] = ref
    ok = all(same(a, b, 2) for a, b in zip(s['y'], ref))
    log('s7-ntm-coverage', f'{iso} import/export coverage and frequency ratios', str(s['y']), str(ref), rel, 'match' if ok else 'mismatch', n=4)
    print('OK ' if ok else 'MISMATCH', iso, s['y'], ref)
log('s7-ntm-coverage takeaway', 'SEN 48% value, 29% products; CIV 22%; GHA 51%', '48; 29; 22; 51', f"{R['SEN'][0]}; {R['SEN'][1]}; {R['CIV'][0]}; {R['GHA'][0]}", 'WITS summary pages', 'match' if [round(R['SEN'][0]), round(R['SEN'][1]), round(R['CIV'][0]), round(R['GHA'][0])] == [48, 29, 22, 51] else 'mismatch', n=4)
# sectors
rel = 'data/raw/wits_ntm/wits_ntm_summary_SEN.html'
tt = re.sub(r'\s+', ' ', docs.text(rel))
seg = tt[tt.find('Non-Tariff Measure by Sector'):]
sec = {}
for nm in ['Animal', 'Fuels', 'Vegetable', 'Textiles and Clothing', 'Transportation', 'Food Products', 'Hides and Skins', 'Footwear', 'Chemicals', 'Minerals', 'Mach and Elec', 'Wood', 'Stone and Glass', 'Miscellaneous', 'Metals']:
    m = re.search(re.escape(nm) + r' ([\d.]+)% ([\d.]+)%', seg)
    sec[nm] = (float(m.group(1)), float(m.group(2)))
ss = chart('s7-ntm-sectors')['data']['series']
xs = [x if x != 'Machinery and electrical' else 'Mach and Elec' for x in ss[0]['x']]
bad = []
for i, x in enumerate(xs):
    for j in (0, 1):
        if not same(ss[j]['y'][i], sec[x][j], 2):
            bad.append((x, j, ss[j]['y'][i], sec[x][j]))
log('s7-ntm-sectors', '15 sectors x coverage and frequency', '30 values', f'{30 - len(bad)} match', rel, 'match' if not bad else 'mismatch', str(bad), n=30)
print('sectors bad', bad)
v = [sec['Animal'][0], sec['Fuels'][0], sec['Vegetable'][0]]
log('s7-ntm-sectors takeaway', 'animal, fuel, vegetable >= 99.5%; textiles 91%; chemicals 3.3%; machinery 2.3%; metals 0.0%', '>=99.5; 91; 3.3; 2.3; 0.0', f"{v}; {sec['Textiles and Clothing'][0]}; {sec['Chemicals'][0]}; {sec['Mach and Elec'][0]}; {sec['Metals'][0]}", rel, 'match' if min(v) >= 99.5 and round(sec['Textiles and Clothing'][0]) == 91 and round(sec['Chemicals'][0], 1) == 3.3 and round(sec['Mach and Elec'][0], 1) == 2.3 and round(sec['Metals'][0], 1) == 0.0 else 'mismatch', n=5)
mli = re.sub(r'\s+', ' ', docs.text('data/raw/wits_ntm/wits_ntm_summary_MLI.html'))
log('s7-ntm notes', 'WITS has no NTM data for Mali', 'no data', 'MLI in data availability: ' + str(bool(re.search(r' MLI \d{4} ', t))) + '; MLI summary page has ratios: ' + str('coverage ratio of' in mli), DA, 'match' if not re.search(r' MLI \d{4} ', t) and 'coverage ratio of' not in mli else 'mismatch')
