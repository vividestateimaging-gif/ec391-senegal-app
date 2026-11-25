"""T5.1 section 1 document facts: numbers in s1-facts-table and s1-timeline-events found in the cited raw files
(quote search, whitespace/apostrophe-normalised), plus WDI-based items in the timeline. Read-only."""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s1_docs')


def norm(s):
    s = unicodedata.normalize('NFKC', str(s))
    s = s.replace('’', "'").replace('‘', "'").replace('–', '-').replace('—', '-').replace('­', '').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()
cache = {}


def has(rel, pat):
    if rel not in cache:
        cache[rel] = norm(docs.text(rel))
    return bool(re.search(pat, cache[rel]))
checks = [
    ('s1-facts-table', 'Coast 700 km and EEZ 180,000 km2 (WTO TPR 2003) [C05]', 'data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc', r'700 kilometres of coastline and its exclusive economic zone \(eez\) covers 180,000 km2'),
    ('s1-facts-table note', 'World Bank country page population 18,032,473; nearly a quarter in Dakar region, 0.3% of territory [C11]', 'data/raw/worldbank/T1.6/wb_senegal_country_overview.html', r'18,032,473 people, nearly a quarter of whom live in the dakar region \(which accounts for only 0\.3%'),
    ('s1-facts-table note', "WTO 2017 review area 196,712 km2", 'data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf', r'196[ ,.]?712'),
    ('s1-facts-table', 'Constitution of January 2001 [C16]', 'data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf', r'constitution of the republic of senegal was adopted in january 2001'),
    ('s1-facts-table', 'Multi-party democracy since 1976, never a coup [C21] (text layer prints "1 976")', 'data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf', r'never experienced a military coup.{0,160}multi\s?-\s?party\s+democracy\s+in\s+1\s?976'),
    ('s1-facts-table', 'WTO member since 1 January 1995; GATT since 27 September 1963 [C48]', 'data/raw/wto/T1.6/wto_senegal_member_page.htm', r'wto member since 1 january 1995 and a member of gatt since 27 september 1963'),
    ('s1-facts-table / s1-timeline-events', 'CFA franc 655.957 per euro since 1 January 1999 [C49]', 'data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html', r'655,957 fcfa = 1 euro'),
    ('s1-facts-table', 'WAEMU of 8 countries (BCEAO list) [C23]', 'data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html', r"le bénin, le burkina, la côte d'ivoire, la guinée-bissau, le mali, le niger, le sénégal et le togo"),
    ('s1-facts-table', 'President Bassirou Diomaye Faye [C27]', 'data/raw/worldbank/T1.6/wb_senegal_country_overview.html', r'bassirou diomaye (diakhar )?faye'),
    ('s1-timeline-events', 'Mali Federation independence 20 June 1960, break-up 20 August 1960, 4 April kept (BCEAO chronology)', 'data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf', r'20 juin'),
    ('s1-timeline-events', 'Break-up 20 August 1960 (BCEAO chronology)', 'data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf', r'20 août'),
    ('s1-timeline-events', '4 April independence day (BCEAO chronology)', 'data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf', r'4 avril'),
    ('s1-timeline-events', 'Devaluation 12 January 1994: 50 to 100 per French franc (BCEAO CFA history)', 'data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html', r'0,01 ff|0\.01 ff|1 fcfa = 0,01'),
]
for where, item, rel, pat in checks:
    if not os.path.exists(os.path.join(ROOT, rel)):
        log(where, item, 'see item', 'raw file missing', rel, 'untraceable'); print('MISSING', rel); continue
    ok = has(rel, pat)
    log(where, item, 'see item', 'found' if ok else 'NOT found', rel, 'match' if ok else 'mismatch')
    print('OK ' if ok else 'CHECK', item)
# timeline: each event's evidence quotes found in its raw files
tl = pd.read_csv(os.path.join(CLEAN, 't16_timeline_events.csv'))
bad = []; n = 0
for r in tl.itertuples():
    files = [f.strip() for f in re.split(r'[;|]', str(r.raw_files)) if f.strip()]
    quotes = [q.strip() for q in re.split(r'\s*\|\s*|\s*;;\s*', str(r.evidence_quotes)) if q.strip()]
    for q in quotes:
        n += 1
        nq = norm(q).strip('"').strip("'")
        nq = re.sub(r'^\[?[a-z0-9_ ]+\]?\s*:\s*', '', nq) if ':' in nq[:20] else nq
        nsp = lambda s: s.replace(' ', '')   # PDF text layers split digits and words ('1 976', '200 4', 'PSE , adopted')
        found = any(nsp(nq[:80]) in nsp(cache.setdefault(f, norm(docs.text(f))) if os.path.exists(os.path.join(ROOT, f)) else '') for f in files)
        if not found:
            bad.append((r.event_id, q[:70], files))
log('s1-timeline-events', 'Evidence quotes behind the 11 events found in their raw files', f'{n} quotes', f'{n - len(bad)} found', 'data/clean/t16_timeline_events.csv raw_files', 'match' if not bad else 'mismatch', str(bad[:4]), n=n)
print('timeline quotes', n, 'not found', len(bad))
for b in bad:
    print('   ', b)
# WDI-based timeline numbers: external debt 35% of GNI (2005) to 17% (2006); growth 1.3% in 2020
ed = json.load(open(os.path.join(RAW, 'wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json')))[1]
edv = {int(x['date']): x['value'] for x in ed if x['value'] is not None}
log('s1-timeline-events', 'External debt % of GNI 2005 -> 2006 (WDI DT.DOD.DECT.GN.ZS)', '35 -> 17', f'{edv[2005]:.1f} -> {edv[2006]:.1f}', 'data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json', 'match' if round(edv[2005]) == 35 and round(edv[2006]) == 17 else 'mismatch', n=2)
gr = wb('NY.GDP.MKTP.KD.ZG')
log('s1-timeline-events', 'Real GDP growth 2020 (WDI) 1.3%', '1.3', f'{at(gr, "SEN", 2020):.2f}', gr.attrs['file'], 'match' if same(1.3, at(gr, 'SEN', 2020), 1) else 'mismatch')
print('ext debt', edv.get(2005), edv.get(2006), 'growth 2020', at(gr, 'SEN', 2020))
