#!/bin/zsh
# r2: batch regex searches of saved source documents for the dated / legal claims on the site.
# Output: reviews/wave5/scratch/r2_docsearch_out.txt
ROOT=/Users/caydenkhullar/Projects/ec391-senegal-app
PY="$ROOT/.venv/bin/python -I $ROOT/reviews/wave5/scratch/r2_text.py"
OUT=$ROOT/reviews/wave5/scratch/r2_docsearch_out.txt
: > $OUT
s() { echo "\n######## $1" >> $OUT; shift; $PY "$@" >> $OUT 2>&1; }

# A. BCEAO 2024 balance of payments report (Senegal)
BOP=data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf
s "A1 BOP24 first oil / GTA / LNG dates" $BOP '11 juin 2024' '31 d.cembre 2024' 'premi.re huile|premier baril|first oil' 'GNL' 'Sangomar'
s "A2 BOP24 Box 3 partners and local spend" $BOP 'Woodside' 'MODEC' 'Subsea' '775' '864' 'Encadr. 3|Encadre 3'
s "A3 BOP24 China crude share, local content, intergenerational fund" $BOP '65,0' 'contenu local' 'interg.n.rationnel' '10 ?%' 'loi.{0,40}2019' 'loi.{0,40}2022'
s "A4 BOP24 FDI debt inflows, net FDI, sectors" $BOP '1 ?694,6' '1 ?963,1' '24,0 ?%' '20,9 ?%' '17,6 ?%' '13,1 ?%' '9,4 ?%' '7,4 ?%' 'Boto' 'strat.gie num.rique|Sénégal Numérique|Senegal Numerique'
s "A5 BOP24 repayment of Sangomar debt, primary income, groundnut seed, CA 2024, growth" $BOP 'remboursement' 'revenu primaire' 'graine' 'arachide' '11,3 ?%' '6,1 ?%' 'flux nets d.IDE'
# OCR pages (if the PDF text extraction is poor)
for p in 21 24 27 28 34; do s "A6 BOP24 OCR page $p" data/raw/bceao/ocr_bop2024/page_$p.txt '11 juin' '31 d.cembre' 'Woodside' '775' '864' '65,0' 'interg' 'remboursement' '1 ?694' '1 ?963' 'Boto'; done

# B. IMF Country Report 19/28 Selected Issues
CR19=data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf
s "B1 CR19/28 discoveries and start date" $CR19 'In 2014' 'Greater Tortue' 'expected to start in 2022' 'SNE' '2016'
s "B2 CR19/28 Table 1 ownership" $CR19 'Cairn' 'Woodside' 'FAR' 'Petrosen' 'Kosmos' 'BP \(60' '60%' '40%' '35%' '15%' '30%'
s "B3 CR19/28 revenue projections" $CR19 '0\.5 percent of GDP' '0\.9 percent' '1\.5 percent of GDP' '3 percent of GDP' '2030' 'Table 3' '25 years' '1\.6 percent'

# C. IMF PR 25/282
PR25=data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html
s "C1 PR25/282 debt revision" $PR25 '74\.4' '111\.0' '118\.8' 'audit' 'reconcil' 'Court of Auditors|Cour des Comptes'
# IMF PR 26/282 (Sep 2026) non-hydrocarbon growth Q1 2026
s "C2 PR26/282 non-hydrocarbon growth 4.7" data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt '4\.7' 'non-hydrocarbon' 'first quarter'
# IMF CR 23/250 Annex IV revenue law
s "C3 CR23/250 2022 revenue law, intergenerational fund 10%" data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf 'intergenerational' 'stabilization fund' '10 percent' 'Annex IV' 'local content'

# D. World Bank PID P510613 (Court of Auditors)
PID=data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf
s "D1 PID Court of Auditors 99.7 / 12.3" $PID '99\.7' '12\.3' 'Court of Auditors|Cour des Comptes' 'February 2025|12 February|Feb'

# E. WTO member page + LDC list
s "E1 WTO member page dates" data/raw/wto/T1.6/wto_senegal_member_page.htm '1 January 1995' '27 September 1963' 'Member of WTO' 'GATT'
s "E2 WTO member info (docs copy)" data/raw/wto_docs/wto_member_information_senegal.html '1 January 1995' '27 September 1963'
s "E3 WTO LDC list" data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html 'Senegal' 'least.developed'

# F. WTO RTA factual presentation WAEMU + any rta files
s "F1 WTO RTA factual presentation WAEMU" data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf '10 January 1994' '1 August 1994' '1 January 2000' 'customs union' '40' 'value added' 'rules of origin'

# G. BCEAO chronology / histoire du franc CFA / presentation UMOA
CHR=data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf
s "G1 BCEAO chronology key dates" $CHR '29 janvier 2025' 'CEDEAO' '12 janvier 1994' '10 janvier 1994' '1er janvier 1999|1 janvier 1999' '655,957' 'd.valuation' 'Dakar'
s "G2 BCEAO histoire du franc CFA" data/raw/bceao/t17_bceao_histoire-du-franc-cfa_2026-11-07.html '655,957' '1999' '1994' '50 ?FCFA|100 ?FCFA|100 F ?CFA|50 F ?CFA' 'd.valuation'
s "G3 BCEAO presentation UMOA" data/raw/bceao/t17_bceao_presentation-de-lumoa_2026-11-07.html 'huit|8 ' 'Dakar' '10 janvier 1994' 'si.ge'

# H. WTO TPR 2017 Senegal annex (s362-07) and main WAEMU report (s362-00)
TPR7=data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf
TPR0=data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf
s "H1 TPR annex: constitution, PM, geography" $TPR7 'January 2001' 'Prime Minister' '700 km' '180,000' 'Cabo Verde|Cape Verde' 'westernmost' 'tropical' 'Wolof' 'Dakar region'
s "H2 TPR annex: CET 2015, bindings, 115 lines, renegotiate" $TPR7 '1 January 2015' '115 tariff lines|115 lines|115' 'bound' 'renegotiat' 'Article XXVIII'
s "H3 TPR annex: SEZ law 2017-06, Diass, free export enterprise" $TPR7 '2017-06' '15%' '25 years' 'Diass' '100 million' '150' '60%' '80%' 'December 2016' 'free export enterprise' 'Special Integrated Economic Zone|special integrated economic zone' 'agribusiness' 'main tools for promoting exports' 'APIX'
s "H4 TPR annex: restrictions" $TPR7 'poultry' '2005' 'onion' 'potato' 'groundnut' 'CFAF 15' 'CFAF 40' 'scrap' 'May 2013' 'Mining Code' '5%' '1\.5%' '10%' '25%' 'Fisheries Code|fisheries code' 'observer' 'monofilament' 'import licensing' 'safeguard' 'wheat flour' 'not notified|notified'
s "H5 TPR annex: BITs 28/16, tax exemptions 122.1 / 64.0 / 4.8% / 41.0" $TPR7 '28 ?BIT|28 bilateral|bilateral investment' '16 ' '122\.1' '64\.0' '4\.8%' '41\.0'
s "H6 TPR main: WAEMU treaty 11 January 1994, rules of origin 30%, AGOA, ECOWAS free movement, single currency 2020" $TPR0 '11 January 1994' '10 January 1994' '30%' 'four-digit|4-digit|tariff heading' 'AGOA' 'eligib' 'free movement' '1980' 'single currency' '2020' '1 January 2015'

# I. WTO tariff profile Senegal 2026 and peers
s "I1 WTO tariff profile SN" data/raw/wto_tariff_profiles/SN_e.pdf '12\.0' '100' '30\.0|30' '38\.6' '15\.7' '11\.5' '9\.2' '10\.8' '0\.5'
s "I2 WTO tariff profile CI/GH/ML binding coverage" data/raw/wto_tariff_profiles/CI_e.pdf '33\.6'
s "I3 GH" data/raw/wto_tariff_profiles/GH_e.pdf '14\.9'
s "I4 ML" data/raw/wto_tariff_profiles/ML_e.pdf '40\.0'

# K. UNCTAD WIR 2019 (zones 1970s), WIR 2026 (2025 Investment Code, 7 LDCs ISDS, financial centres)
s "K1 WIR 2019 Senegal zones 1970s" data/raw/unctad_wir/t17_unctad_wir2019_en.pdf 'Senegal' '1970s'
s "K2 WIR 2026 Senegal" data/raw/unctad_wir/t17_unctad_wir2026_en.pdf 'Senegal' 'Strategic Investment' 'Socially Responsible' 'least developed countries.{0,120}(ISDS|arbitration|cases)' 'seven LDCs|7 LDCs|seven least developed'
s "K3 WIR 2026 financial centres list" data/raw/unctad_wir/t17_unctad_wir2026_en.pdf 'financial cent' 'investment hub' 'Mauritius' 'Luxembourg' 'Netherlands' 'United Kingdom'

# L. WTO PTA database pages
s "L1 WTO PTA db Senegal beneficiary" data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html 'Everything But Arms|EBA' 'AGOA|African Growth' '18 May 2000|18/05/2000|2000' 'Cotonou' '31 December 2007|31/12/2007|2007' 'Samoa' 'Yaound|Lom' 'end date|End date|Expiry|expir'
s "L2 WTO PTA db all list" data/raw/wto/t17_wto_ptadb_all_pta_list_2026-11-07.html 'Everything But Arms' 'African Growth' 'Cotonou' 'Samoa' 'Yaound|Lom'
s "L3 WTO Senegal country page (t17)" data/raw/wto/t17_wto_senegal_country_page_2026-11-07.html '1 January 1995' '27 September 1963' 'West Africa|EPA' 'initialled|30 June 2014'

# M. Pending-clearance sources
s "M1 AU treaty page: Senegal ratification 12 March 2019, in force 30 May 2019, signed 21 March 2018" data/raw/african_union/au_treaty_agreement-establishing-african-continental-free-trade-area.html 'Senegal' '12/03/2019|12 March 2019' '30/05/2019|30 May 2019' '21/03/2018|21 March 2018'
s "M2 AU investment protocol page: 19 Feb 2023, Senegal" data/raw/african_union/au_treaty_protocol-agreement-establishing-african-continental-free-trade-area-investment.html '19/02/2023|19 February 2023' 'Senegal' 'five years|5 years' 'in force'
s "M3 AfCFTA secretariat tariff offer status Sep 2026: Senegal" data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt 'S.n.gal' 'Ghana' 'Nigeria' 'adopt' 'national|nationale|gazett'
s "M4 AfCFTA secretariat tariff offer status Jul 2026" data/raw/afcfta_secretariat/status_of_tariff_offers_july_2026.txt 'Senegal' 'Ghana' 'Nigeria' 'gazett|national law|domestic'
s "M5 AfCFTA guided trade initiative" data/raw/afcfta_secretariat/guided_trade_initiative.txt 'Ghana' 'Nigeria' 'Senegal' 'trading under'
s "M6 AfCFTA SEZ regulation Feb 2023" data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p1.txt 'rules of origin' 'February 2023|2023' 'Council of Ministers'
s "M7 FAOLEX Law 2017-07: 3% turnover, approval loss" data/raw/sez_official/faolex_sen165641.pdf '3 ?%' 'chiffre d.affaires' 'agr.ment' '2017-07' '2017-06'
s "M8 FAOLEX Law 2017-06" data/raw/sez_official/faolex_sen165640.pdf '2017-06' '2017-07' 'services' 'agro' 'p.che|halieut' '3 ?%'
s "M9 ECOWAS 2025-01-29 press statement: goods treatment" data/raw/ecowas/2025-01-29_press_statement_withdrawal_en.txt 'goods' 'until further notice' 'free movement' 'passport'
s "M10 ECOWAS 2026-07-20 final communique: chair, bilateral trade deals" data/raw/ecowas/2026-07-20_final_communique_69th_summit.txt 'Faye|FAYE' 'Chair|Chairman|Chairperson' 'bilateral' 'customs union' 'undermin'
s "M11 ECOWAS 2026-07-19 key decisions: chair" data/raw/ecowas/2026-07-19_key_decisions_69th_summit.txt 'Faye|FAYE' 'Chair'
s "M12 Federal Register 2026-19191 / USTR page: AGOA extension PL 119-103, 31 Dec 2028, Senegal 2026" data/raw/us_gov_agoa/federal_register_2026-19191.pdf '119-103|119–103' 'December 31, 2028|2028' 'Senegal'
s "M13 USTR AGOA page" data/raw/us_gov_agoa/ustr_agoa_page.txt '2028' '119-103|119–103' 'Senegal' 'poultry'
s "M14 FR 2026-08347 (April 2026?) poultry" data/raw/us_gov_agoa/federal_register_2026-08347.pdf 'poultry' 'unjustified' 'Senegal'
s "M15 FR 2026-10398" data/raw/us_gov_agoa/federal_register_2026-10398.pdf 'poultry' 'unjustified' 'Senegal'
s "M16 FR 2026-13177" data/raw/us_gov_agoa/federal_register_2026-13177.pdf 'poultry' 'unjustified' 'Senegal' '2028'
s "M17 FR 2025-09795" data/raw/us_gov_agoa/federal_register_2025-09795.pdf 'Senegal' '2028' 'poultry'

# O. World Bank CPF FY20-24
CPF=data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf
s "O1 CPF: oil 473 million barrels, 2035 upper-middle, coup, 1976, Dakar region, gateway" $CPF '473 million' 'upper.middle' '2035' 'coup' '1976' 'multi.party' 'Dakar region|Dakar.{0,60}0\.3' 'gateway' 'Bamako' 'European and North American|close to'
s "O2 WB country overview: president, population" data/raw/worldbank/T1.6/wb_senegal_country_overview.html 'Faye' '18,032,473|18 032 473' 'Diomaye'

# P. HIPC / MDRI
s "P1 IMF PR 04/78 HIPC completion point April 2004" data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html 'completion point' 'April 19, 2004|April 2004' 'HIPC'
s "P2 WB HIPC completion 2004 doc" data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf 'completion point' '2004' 'MDRI|Multilateral Debt Relief'
s "P3 IEG CAE 2006: MDRI 2005, devaluation, terms of trade, French franc appreciation" data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf 'MDRI|Multilateral Debt Relief' '2005' 'terms of trade' 'French franc' 'appreciat' 'devalu' 'spending cuts|expenditure'

# Q. First SAL news release 1980
s "Q1 WB SAL1 news release" data/raw/worldbank/T1.6/wb_sal1_news_release_1980.pdf 'December' '1980' 'first' 'West Africa' 'structural adjustment' 'harvest' 'oil'
s "Q2 IEG Senegal 1960-87: independence 1960, SAL 1980, harvests, oil" data/raw/worldbank/T1.6/wb_ieg_senegal_1960_87.pdf 'December 1980|1980' 'independen' 'harvest' 'oil price' 'first'

# WB MPO April 2026 (capacity quote) and SEU 2024-06
s "R1 WB MPO Apr 2026: already at capacity" data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf 'already at capacity' 'eases from its 2025 peak' '2\.2' '6\.2' '5\.5'
s "R2 WB SEU June 2024" data/raw/worldbank/T1.6/wb_seu_2024_06.pdf 'Sangomar' 'June 2024|11 June' 'first oil'
# WB PER 2012 (Dakar region share?)
s "R3 WB PER 2012 fr: Dakar 0,3" data/raw/worldbank/T1.6/wb_per_2012_fr.pdf '0,3 ?%' 'Dakar.{0,80}quart|quart.{0,80}Dakar' 'Wolof'

echo "DONE" >> $OUT
wc -l $OUT
