"""r2: (a) condense r2_docsearch_out.txt to r2_docsearch_out_short.txt (2 hits per pattern, ~110 chars each side),
(b) run extra searches into r2_docsearch2_out.txt. Run: .venv/bin/python -I reviews/wave5/scratch/r2_docsearch2.py"""
import sys, os, re, glob
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = f'{ROOT}/reviews/wave5/scratch'
sys.path.insert(0, SCR)
from r2_text import search

# (a) condense
src = open(f'{SCR}/r2_docsearch_out.txt', encoding='utf-8').read().split('\n')
out = []
hits_for_pat = 0
for line in src:
    if line.startswith('--- '):
        hits_for_pat = 0
        out.append(line)
    elif line.startswith('   p'):
        hits_for_pat += 1
        if hits_for_pat > 2:
            continue
        m = re.match(r'   (p\S+): \.\.\.(.*)\.\.\.$', line)
        if m:
            body = m.group(2)
            c = len(body) // 2
            out.append(f'   {m.group(1)}: ..{body[max(0, c - 115):c + 115]}..')
        else:
            out.append(line[:260])
    else:
        out.append(line)
open(f'{SCR}/r2_docsearch_out_short.txt', 'w', encoding='utf-8').write('\n'.join(out))

# (b) extra searches
OUT = open(f'{SCR}/r2_docsearch2_out.txt', 'w', encoding='utf-8')


def s(label, path, *pats, ctx=110, maxn=2):
    OUT.write(f'\n######## {label}\n   FILE {path}\n')
    full = path if path.startswith('/') else os.path.join(ROOT, path)
    if not os.path.exists(full):
        OUT.write('   MISSING FILE\n')
        return
    for pat in pats:
        try:
            n, hits = search(full, pat, ctx=ctx, maxn=maxn)
        except Exception as e:
            OUT.write(f'--- {pat!r}: ERROR {e}\n')
            continue
        OUT.write(f'--- {pat!r}: {n} hits\n')
        for pg, txt in hits:
            OUT.write(f'   p{pg}: ..{txt}..\n')
    OUT.flush()


# AU AfCFTA status list PDF
s('X1 AU AfCFTA status list PDF: Senegal row, totals', 'data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf', 'Senegal.{0,120}', 'TOTAL|Total', '21/03/2018', '30/05/2019|30 May 2019|entry into force|entered into force')
# WTO TPR 2003 chapter I (.doc): geography claims
s('X2 WTO TPR 2003 ch1: Gambia enclave, 700 km, EEZ 180,000, Cabo Verde', 'data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc', 'enclave', '700 ?km', '180,000|180 000', 'Cape Verde|Cabo Verde', 'westernmost', 'Mauritania')
# WB country overview: Dakar region, 0.3%, president, population
s('X3 WB overview: Dakar region quarter 0.3%, Faye, population', 'data/raw/worldbank/T1.6/wb_senegal_country_overview.html', 'Dakar', '0\\.3', 'quarter', 'Faye', '18,032,473', 'Gambia', 'Mauritania')
# UNCTAD IIA saved files
for f in sorted(glob.glob(f'{ROOT}/data/raw/unctad_iia/**/*', recursive=True)):
    if os.path.isfile(f) and os.path.getsize(f) < 3_000_000:
        s(f'X4 IIA file {os.path.relpath(f, ROOT)}', f, 'AfCFTA.{0,80}Investment|Protocol on Investment.{0,80}', 'Samoa.{0,80}', 'Movement of Persons.{0,80}', '29 BITs|21 .{0,20}in force|Total.{0,40}')
# Mauritania withdrawal from ECOWAS: WTO TPR main, RTA factual, WTO RTA export
s('X5 TPR main: Mauritania ECOWAS withdrawal', 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf', 'Mauritania.{0,160}')
s('X6 WTO RTA factual WAEMU: Mauritania', 'data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf', 'Mauritania.{0,160}')
for f in sorted(glob.glob(f'{ROOT}/data/raw/wto_rta/*')):
    if os.path.isfile(f) and os.path.getsize(f) < 5_000_000:
        s(f'X7 WTO RTA export {os.path.relpath(f, ROOT)}', f, 'Mauritania.{0,120}', 'ECOWAS.{0,200}', 'WAEMU.{0,200}', 'African Continental.{0,200}', 'West Africa.{0,200}')
# BCEAO chronology: Mauritania, ECOWAS 1975, AES creation 16 Sep 2023
s('X8 BCEAO chronology: Mauritanie, AES, CEDEAO', 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf', 'Mauritanie.{0,160}', 'AES|Alliance des .tats du Sahel.{0,120}', '16 septembre 2023', 'Guin.e-Bissau.{0,100}1997')
# DESTA readme / codebook: depth rule
s('X9 DESTA codebook depth rule', 'data/raw/desta/t17_desta_codebook_02_00.pdf', 'depth.{0,200}', 'seven|7 ')
# t16 brief evidence csv (project quote file) for claim ids C01-C49
for f in glob.glob(f'{ROOT}/data/clean/*brief_evidence*') + glob.glob(f'{ROOT}/research/*brief_evidence*') + glob.glob(f'{ROOT}/data/**/t16_brief_evidence*', recursive=True):
    s(f'X10 brief evidence {os.path.relpath(f, ROOT)}', f, 'C11,.{0,300}', 'C15,.{0,300}', 'C16,.{0,300}', 'C17,.{0,300}', 'C21,.{0,300}', 'C23,.{0,300}', 'C03,.{0,300}', 'C05,.{0,300}', 'C01,.{0,300}', 'C09,.{0,300}', 'C02,.{0,300}', 'C04,.{0,300}')
# s1 timeline events csv: MDRI 2005 source, SAL date, independence
for f in glob.glob(f'{ROOT}/data/**/t16_timeline_events*', recursive=True) + glob.glob(f'{ROOT}/research/**/t16_timeline_events*', recursive=True):
    s(f'X11 timeline events {os.path.relpath(f, ROOT)}', f, 'MDRI.{0,300}', 'E04.{0,400}', 'E02.{0,400}', 'E01.{0,400}', 'Mali Federation.{0,200}', 'LNG.{0,300}')
# IMF PR 24/226 (approval date 26 June 2023)
s('X12 IMF PR24/226 approval date', 'data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html', 'June 26, 2023', 'approved')
# IMF CR 23/435 production delay
s('X13 IMF CR23/435 delay', 'data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf', 'expected to be delayed', 'second half of 2024|mid-2024|2024')
# IMF PR 26/282 envelope 2.2 bn, 36-month
s('X14 IMF PR26/282 envelope', 'data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt', '2\\.2 billion', '36.month', 'staff-level agreement')
# WB MPO April 2026 Senegal two-page note
for f in glob.glob(f'{ROOT}/data/raw/worldbank/**/*2026*', recursive=True):
    if f.lower().endswith('.pdf'):
        s(f'X15 WB MPO 2026 {os.path.relpath(f, ROOT)}', f, 'already at capacity.{0,120}', 'Senegal.{0,60}2\\.2', '118\\.9|118\\.2', '6\\.2 percent|6\\.2%|-6\\.2|6\\.2 ')
OUT.write('\nDONE\n')
OUT.close()
print('ok')
