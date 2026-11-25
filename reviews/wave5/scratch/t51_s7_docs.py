"""T5.1 section 7 document numbers: dates, rates and counts in s7-restrictions, s7-sez-regime, s7-integration-stages,
s7-bloc-members, s7-agreements, s7-bound-applied and s7-cet-bands notes, checked in the cited raw documents. Read-only."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import docs
start('s7_docs')
A = 'data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf'
W = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf'
U26 = 'data/raw/unctad_wir/t17_unctad_wir2026_en.pdf'
U19 = 'data/raw/unctad_wir/t17_unctad_wir2019_en.pdf'
B24 = 'data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf'
CH = 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf'


def norm(s):
    return re.sub(r'\s+', ' ', s)


def para(rel, num):
    t = docs.text(rel)
    hits = [m.start() for m in re.finditer(re.escape(num) + r'\.\s', t)]
    for h in hits:
        seg = t[h:h + 2500]
        nxt = re.search(r'\n\s*\d\.\d{1,2}\.\s', seg[6:])
        seg = seg[:6 + nxt.start()] if nxt else seg
        if len(seg) > 80:
            return norm(seg)
    return ''


def page(rel, pg):
    t = docs.text(rel)
    a = t.find(f'[[page {pg}]]'); b = t.find('[[page', a + 5)
    return norm(t[a:b if b > 0 else len(t)]) if a >= 0 else ''


def whole(rel):
    return norm(docs.text(rel))

checks = [
    # (where, item shown, rel, locator kind, locator, [patterns])
    ('s7-restrictions', 'Groundnut export duty since January 2017: CFAF 15/kg in shell, CFAF 40/kg shelled (TPR annex para 3.38)', A, 'para', '3.38', [r'January 2017', r'CFAF 15\s?/kg', r'CFAF 40\s?/kg', r'in the shell', r'shelled']),
    ('s7-restrictions', 'Scrap metal export ban since May 2013 (para 3.39)', A, 'para', '3.39', [r'scrap metal', r'May 2013']),
    ('s7-restrictions', 'Onion imports frozen January-August, potatoes January-June (para 3.27)', A, 'para', '3.27', [r'onion', r'potato', r'January', r'August', r'June']),
    ('s7-restrictions', 'TCI on milk, fruit juices, sugar, tomatoes, wheat flour; safeguard concern (para 3.31)', A, 'para', '3.31', [r'milk', r'juice', r'sugar', r'tomato', r'flour', r'safeguard']),
    ('s7-restrictions', 'State free 10% stake, up to 25% more, 2016 code (para 4.31)', A, 'para', '4.31', [r'free 10\s?%', r'25\s?%']),
    ('s7-restrictions', '115 tariff lines above binding; right to renegotiate reserved in 2015 (para 3.19)', A, 'para', '3.19', [r'115', r'2015', r'renegotiat']),
    ('s7-restrictions', 'Maritime Fisheries Code 2015: licence, observer, monofilament ban (para 4.23)', A, 'para', '4.23', [r'2015']),
    ('s7-restrictions', 'Maritime Fisheries Code: observer and monofilament (para 4.27)', A, 'para', '4.27', [r'observer|monofilament']),
    ('s7-restrictions', 'Poultry import ban since 2005; health rules not notified (para 3.59)', A, 'para', '3.59', [r'2005', r'poultry']),
    ('s7-sez-regime', 'EFE status named (para 2.30)', A, 'para', '2.30', [r'Free Export Enterprises \(EFE\)']),
    ('s7-sez-regime', 'EFE 15% corporate tax against 30% normally (para 2.25)', A, 'para', '2.25', [r'25% to 30%', r'reduced 15% rate for free export enterprises']),
    ('s7-sez-regime', 'EFE law of 1995 (footnote 20: Law No. 95-35 of 21 December 1995)', A, 'whole', None, [r'Law No\. 95-35 of 21 December 1995 establishing the status of free export enterprise']),
    ('s7-sez-regime', 'Free zone (EFE) regime expired December 2016; ZESI 2007, near the new airport, toll highway (para 2.33)', A, 'para', '2.33', [r'expired in December 2016', r'2007', r'airport', r'toll']),
    ('s7-sez-regime', 'ZES replaced ZESI in 2017: agribusiness, ICT, tourism, medical, manufacturing; up to 25 years; 15% tax (para 2.34)', A, 'para', '2.34', [r'replaced in 2017', r'agribusiness', r'information and communication', r'tourism', r'medical', r'manufacturing', r'25 ye\s?ars', r'15\s?%']),
    ('s7-sez-regime', 'Law 2017-06 of 6 January 2017 (footnote 22) and Law 2017-07 (footnote 23)', A, 'whole', None, [r'Law No\. 2017-06 of 6 January 2017 on special economic zones', r'Law No\. 2017-07 of 6 January 2017']),
    ('s7-sez-regime', 'Diass zone May 2017: CFAF 100 million, 150 jobs, 60% exports (para 2.35)', A, 'para', '2.35', [r'May 2017', r'CFAF 100 million', r'150', r'60\s?%']),
    ('s7-cet-bands note', 'ECOWAS CET took effect 1 January 2015 (WAEMU report para 3.40)', W, 'para', '3.40', [r'1 January 2015']),
    ('s7-cet-bands note', 'Five bands 0, 5, 10, 20, 35% (WAEMU report para 3.43)', W, 'para', '3.43', [r'0\s?%|0,', r'5\s?%|5,', r'10\s?%', r'20\s?%', r'35\s?%']),
    ('s7-integration-stages', 'Goods do not move freely: informal taxes, checkpoints (WAEMU report para 2.11-2.12)', W, 'para', '2.12', [r'checkpoint|check-point|road block|roadblock|informal']),
    ('s7-integration-stages', 'Single currency first targeted for 2020 (WAEMU report para 2.16)', W, 'para', '2.16', [r'2020']),
    ('s7-restrictions', 'Senegal among 7 LDCs facing new ISDS cases in 2025 (WIR 2026 PDF p.111)', U26, 'page', '111', [r'Senegal', r'\b7\b|seven']),
    ('s7-restrictions', 'Phosphate royalty 5% raw vs 1.5% acid, 2016 code, 2024 reference price (WIR 2026 PDF p.138)', U26, 'page', '138', [r'Senegal', r'5\s?(per cent|%)', r'1\.5\s?(per cent|%)', r'2016', r'2024', r'phosph']),
    ('s7-sez-regime', '2025 Investment Code: Strategic Investment Regime, Socially Responsible Investment (WIR 2026 PDF p.191)', U26, 'page', '191', [r'Senegal', r'2025|Investment Code', r'[Ss]trategic', r'[Ss]ocially [Rr]esponsible']),
    ('s7-restrictions', 'Petroleum code changed January 2019, local content (WIR 2019 PDF p.101)', U19, 'page', '101', [r'Senegal', r'January 2019|2019', r'local content|national interest']),
    ('s7-sez-regime', 'Senegal EPZs since the 1970s (WIR 2019 PDF p.164)', U19, 'page', '164', [r'Senegal', r'1970s']),
    ('s7-restrictions', 'Groundnut seed export restriction Q4 2024 (BCEAO BoP 2024, PDF p.28)', B24, 'page', '28', [r'dernier trimestre 2024', r'restriction à l.exportation des graines d.arachide']),
    ('s7-integration-stages / s7-bloc-members / s7-agreements', 'BF, ML, NE leave ECOWAS 29 January 2025 (BCEAO chronology, 2025 entries, PDF p.125)', CH, 'page', '125', [r'29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des États de l.Afrique de l.Ouest']),
    ('s7-agreements / s7-integration-stages', 'WAEMU treaty signed 10 January 1994, in force 1 August 1994 (BCEAO chronology, 1994 entries, PDF p.77)', CH, 'page', '77', [r'1994', r'10 janvier – Signature à Dakar du Traité instituant l.Union Economique et Monétaire Ouest Africaine', r'1er août – Entrée en vigueur du Traité de l.UEMOA']),
    ('s7-agreements / s7-integration-stages', 'WAEMU customs union in force 1 January 2000 (BCEAO chronology, 2000 entries, PDF p.86)', CH, 'page', '86', [r'2000', r'1er janvier – Entrée en vigueur de l.Union Douanière de l.UEMOA']),
    ('s7-integration-stages', 'Euro peg from 1 January 1999 (BCEAO CFA history page)', 'data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html', 'whole', None, [r'1er janvier 1999|1 janvier 1999', r'655,957']),
    ('s7-integration-stages', 'WAEMU origin rule: value added >= 40% of ex-factory price (WTO factual presentation)', 'data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf', 'whole', None, [r'value added is at least 40% of the ex\s?-\s?factory price']),
    ('s7-agreements', 'AGOA: WTO record 18 May 2000', 'data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html', 'whole', None, [r'18[-/ ](May|05)[-/ ]2000|2000-05-18|18\.05\.2000']),
    ('s7-agreements', 'AGOA extended to 31 December 2028 by Public Law 119-103 (pending clearance)', 'data/raw/us_gov_agoa/federal_register_2026-19191.pdf', 'whole', None, [r'119\s?[–-]\s?103', r'December 31, 2028|31 December 2028']),
    ('s7-agreements', 'USTR designated Senegal for 2026 (pending clearance)', 'data/raw/us_gov_agoa/federal_register_2026-13177.pdf', 'whole', None, [r'Senegal', r'2026']),
    ('s7-restrictions', 'USTR April 2026 calls poultry ban unjustified (pending clearance)', 'data/raw/us_gov_agoa/federal_register_2026-08347.pdf', 'whole', None, [r'unjustified ban on U\.S\. exports of uncooked poultry']),
    ('s7-integration-stages', "Senegal's president chairs ECOWAS since 19 July 2026 (pending clearance)", 'data/raw/ecowas/2026-07-19_key_decisions_69th_summit.html', 'whole', None, [r'19 JULY 2026', r'PRESIDENT OF THE REPUBLIC OF SENEGAL, HAS ASSUMED THE CHAIRMANSHIP']),
    ('s7-restrictions', 'ECOWAS July 2026 warning on bilateral trade deals (pending clearance)', 'data/raw/ecowas/Final-Communique_-ENG.pdf', 'whole', None, [r'bilateral', r'(?i:customs union)', r'19 July 2026']),
    ('s7-restrictions', 'ECOWAS: AES goods keep ECOWAS free-trade treatment until further notice (pending clearance)', 'data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf', 'whole', None, [r'[Tt]rade [Ll]iberali[sz]ation [Ss]cheme|ETLS', r'until further notice']),
    ('s7-sez-regime', 'Loi 2017-07: 3% tax on domestic-market turnover (pending clearance)', 'data/raw/sez_official/faolex_sen165641.pdf', 'whole', None, [r'taxe supplémentaire de 3\s?%', r'2017.07']),
    ('s7-sez-regime', 'AfCFTA Council of Ministers rule on SEZ goods, February 2023 (pending clearance)', 'data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt', 'whole', None, [r'[Ss]pecial [Ee]conomic [Zz]one', r'[Rr]ules? of [Oo]rigin']),
    ('s7-agreements', 'Senegal signed AfCFTA 21 March 2018, ratified 12 March 2019 (AU status list, pending clearance)', 'data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf', 'whole', None, [r'Senegal 21/03/2018 12/03/2019']),
    ('s7-bloc-members', 'Guinea-Bissau suspended from ECOWAS decision-making bodies, 27 November 2025 (pending clearance)', 'data/raw/ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf', 'whole', None, [r'suspend G\s?uinea-Bissau from all ECOWAS decision\s?-making bodies']),
    ('s7-agreements', 'One-way EU (Cotonou) preferences ended 31 December 2007 (WTO review, WAEMU report)', W, 'page', '26', [r'non -reciprocal basis up to 31 December 2007|non-reciprocal basis up to 31 December 2007']),
]
import pandas as _pd
_r = _pd.read_excel(os.path.join(ROOT, 'data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx'))
_rem = str(_r[_r['RTA ID'] == 896].Remarks.iloc[0])
log('s7-agreements', 'EC West African States EPA initialled 30 June 2014 (WTO RTA 896 remarks)', '30 June 2014', _rem[:160], 'data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx', 'match' if 'on 30 June 2014 it has initialled' in _rem else 'mismatch')
for where, item, rel, kind, loc, pats in checks:
    if not os.path.exists(os.path.join(ROOT, rel)):
        log(where, item, 'see item', 'raw file missing', rel, 'untraceable')
        print('MISSING FILE', rel)
        continue
    seg = para(rel, loc) if kind == 'para' else page(rel, loc) if kind == 'page' else whole(rel)
    miss = [p for p in pats if not re.search(p, seg)]
    ok = bool(seg) and not miss
    log(where, item, 'see item', ('all found' if ok else f'missing {miss}') + f' | {seg[:220]}', rel, 'match' if ok else 'mismatch', '', n=len(pats))
    print('OK ' if ok else 'CHECK', item[:90], '| missing', miss, '|', seg[:260] if not ok else '')
