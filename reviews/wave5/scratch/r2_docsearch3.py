"""r2: third search batch (details not pinned down by r2_docsearch.py / r2_docsearch2.py).
Run: .venv/bin/python -I reviews/wave5/scratch/r2_docsearch3.py -> r2_docsearch3_out.txt"""
import sys, os
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = f'{ROOT}/reviews/wave5/scratch'
sys.path.insert(0, SCR)
from r2_text import search
OUT = open(f'{SCR}/r2_docsearch3_out.txt', 'w', encoding='utf-8')


def s(label, path, *pats, ctx=130, maxn=2):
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


CR19 = 'data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf'
CR23 = 'data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf'
BOP = 'data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf'
CHR = 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf'
TPR7 = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf'
TPR0 = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf'
WIR19 = 'data/raw/unctad_wir/t17_unctad_wir2019_en.pdf'
WIR26 = 'data/raw/unctad_wir/t17_unctad_wir2026_en.pdf'

s('N1 CR23/250 Annex IV: revenue sharing rule 10%', CR23, 'revenue sharing rule.{0,250}', 'allocated to the intergenerational', 'local content|Loi.{0,40}2019')
s('N2 CR19/28: average over production period, 2024-2040, Table 3 revenue row', CR19, 'on average over the production period.{0,200}', '2024.{0,6}20?40', 'Fiscal revenue.{0,200}', 'hydrocarbon revenue.{0,200}', '0\\.5.{0,60}0\\.9|½.{0,120}')
s('N3 BOP24: 1.694,6 debt inflows, intergenerational', BOP, '1\\.694,6.{0,120}', '84,2', 'fonds interg|g.n.rations futures|Fonds de stabilisation')
s('N4 BCEAO RPM Mar 2026: GNL first cargo', 'data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf', 'GNL.{0,200}', 'gaz naturel liqu.{0,200}', 'Grand Tortue.{0,200}')
s('N5 BCEAO RPM Sep 2024: first oil', 'data/raw/bceao/T1.6/bceao_rpm_2024_09.pdf', 'Sangomar.{0,200}', 'premi.re.{0,40}p.trole|first oil|11 juin')
s('N6 BCEAO chronology: 1994 devaluation, WAEMU treaty, AES exit', CHR, 'd.valu. de 50.{0,200}', 'Trait. de l.UEMOA.{0,200}|Union Economique et Mon.taire Ouest Africaine.{0,200}', 'retrait.{0,250}', 'Alliance des .tats du Sahel.{0,250}|AES\\b.{0,250}', 'Burkina Faso, du Mali et du Niger.{0,250}|Burkina Faso, le Mali et le Niger.{0,250}', 'arrimage|euro.{0,120}1999|1999.{0,120}euro', '655,957|655.957')
s('N7 TPR annex: ZESI 2007 detail, 25 years, freezes, licensing, free stake, fiscal revenue share, EFE law, fisheries licence', TPR7,
  'Blaise Diagne.{0,200}', 'governance.{0,200}', 'twenty-five|25-year|period of 25|for 25 years|up to 25', 'January to August|January to June|from January', 'does not have an import licensing|no import licensing|import licensing regime|licensing regime', 'medicines|pharmaceutical.{0,120}gold|arms', 'TCI|conjunctural import tax|import adjustment', 'as a percentage of|% of tax revenue|of fiscal revenue|of total revenue|of revenue', 'Law No. 95-34|free export enterprise.{0,120}1995|1995.{0,120}free export', 'industrial fishing.{0,200}', 'free of charge.{0,200}|10% .{0,120}State|State.{0,120}10%', '4\\.31\\..{0,300}', '3\\.26\\..{0,300}', '3\\.27\\..{0,300}', '3\\.28\\..{0,300}', '3\\.31\\..{0,300}', '2\\.33\\..{0,400}', '2\\.34\\..{0,400}', '3\\.44\\..{0,300}')
s('N8 TPR main: checkpoints, Cotonou end 2007, Yaounde/Lome, EPA initialled, Mauritania', TPR0, 'checkpoints?.{0,200}', 'informal.{0,150}', '31 December 2007.{0,150}|2007.{0,80}preferen', 'Yaound.{0,200}|Lom. Convention.{0,200}', 'initialled.{0,200}|30 June 2014.{0,200}', 'Mauritania.{0,200}', '2\\.8\\..{0,300}', '2\\.21\\..{0,300}', '2\\.22\\..{0,400}', '3\\.40\\..{0,300}', '2\\.11\\..{0,300}', '2\\.12\\..{0,300}', '2\\.16\\..{0,300}')
s('N9 WIR 2019: Senegal zones 1970s (p164), financial centres note a (p230), hubs (p44-45), Cyprus (p73)', WIR19, '197\\ds?.{0,250}Senegal|Senegal.{0,250}197\\ds', 'financial centres in the Caribbean.{0,300}|Caribbean financial cent.{0,300}', 'regional investment hubs?.{0,300}|investment hubs?.{0,200}Netherlands|Netherlands.{0,200}hub', 'Mauritius.{0,200}hub|hub.{0,200}Mauritius', 'Cyprus.{0,200}', 'In January 2019, Senegal.{0,200}')
s('N10 WIR 2026: Strategic Investment Regime, 5-year BIT rule, royalty reference price, Switzerland/Ireland, UK hub', WIR26, 'Strategic Investment Regime.{0,300}', 'Senegal.{0,300}Investment Code|Investment Code.{0,300}Senegal', 'within five years.{0,250}|five years of.{0,250}|5 years.{0,200}', 'Senegal.{0,300}royalt|royalt.{0,300}Senegal|reference price.{0,250}', 'Switzerland and Ireland.{0,250}', 'United Kingdom.{0,250}hub|hub.{0,250}United Kingdom|large market.{0,250}')
s('N11 WIR 2026 ch01: Switzerland Ireland (p5), UK (p18)', 'data/raw/unctad_wir/wir2026_ch01_en.pdf', 'Switzerland and Ireland.{0,250}', 'United Kingdom.{0,250}hub|hub.{0,250}United Kingdom|both a large market.{0,250}|large market and.{0,250}')
s('N12 WTO PTA db beneficiary: EU rows, end dates', 'data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html', 'European Union.{0,250}', 'Everything.{0,120}', 'Beneficiary of:.{0,600}')
s('N13 Tariff profile technical notes: trade weighted year, international peaks', 'data/raw/wto_tariff_profiles/TariffProfileTechnicalNotes_E.htm', 'Trade weighted average.{0,400}', 'international peak.{0,250}|peaks.{0,250}', 'preceding year|previous year.{0,200}')
s('N14 BCEAO presentation UMOA: members', 'data/raw/bceao/t17_bceao_presentation-de-lumoa_2026-11-07.html', 'B.nin.{0,250}', 'huit|8 .tats|8 pays|Etats membres.{0,200}')
s('N15 WB CPF: Wolof, gateway, 1976, coup, 473, 2035, European', 'data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf', 'Wolof.{0,200}', 'gateway.{0,200}', '1976.{0,200}', 'coup.{0,200}', '473.{0,200}', '2035.{0,200}', 'European.{0,200}|North American.{0,200}', 'Bamako.{0,200}', 'Mali Federation|federation.{0,200}', 'independen.{0,200}')
s('N16 WB IEG CAE 2006: devaluation causes, MDRI', 'data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf', 'terms of trade.{0,250}', 'French franc.{0,250}', 'burden of adjustment.{0,250}|adjustment fell.{0,250}', 'MDRI.{0,250}|Multilateral Debt Relief.{0,250}', 'completion point.{0,200}', 'private.{0,100}reform|reform.{0,100}private')
s('N17 WB SAL news release 1980', 'data/raw/worldbank/T1.6/wb_sal1_news_release_1980.pdf', 'December.{0,200}', 'first.{0,250}', 'West Africa.{0,200}', 'harvest.{0,200}|drought.{0,200}', 'oil.{0,200}')
s('N18 WB OED 1960-87: SAL approval date, harvests, oil price', 'data/raw/worldbank/T1.6/wb_ieg_senegal_1960_87.pdf', 'December 1980.{0,200}|December 18, 1980.{0,200}|18 December.{0,200}', 'first SAL.{0,200}|first structural.{0,250}|first.{0,60}sub-Saharan.{0,200}|first.{0,60}West Africa.{0,200}', 'harvest.{0,200}', 'oil price.{0,200}|oil shock.{0,200}')
s('N19 IMF PR 04/78 HIPC', 'data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html', 'completion point.{0,250}', 'June 2000.{0,200}|decision point.{0,200}')
s('N20 WB HIPC completion point document 2004', 'data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf', 'completion point.{0,200}', 'decision point.{0,200}', 'June 2000.{0,150}')
s('N21 WB PER 2012 fr: MDRI 2005/2006', 'data/raw/worldbank/T1.6/wb_per_2012_fr.pdf', 'IADM.{0,250}|MDRI.{0,250}|all.gement de la dette multilat.{0,250}', '2005.{0,120}2006|2006.{0,120}2005', 'PPTE.{0,200}')
s('N22 WB MPO SSA Apr 2024: 2020 growth 1.3 / COVID', 'data/raw/worldbank/T1.6/wb_mpo_ssa_2024_04.pdf', 'Senegal.{0,400}COVID|COVID.{0,200}Senegal', '1\\.3 percent.{0,150}')
s('N23 WB SEU Jun 2024: Sangomar first oil', 'data/raw/worldbank/T1.6/wb_seu_2024_06.pdf', 'first oil.{0,200}|Sangomar.{0,200}', 'LNG.{0,200}|liquefied.{0,200}')
s('N24 DESTA codebook: depth index', 'data/raw/desta/desta_codebook_02_00.pdf', 'depth.{0,300}', 'Rasch|additive.{0,200}')
s('N25 DESTA explanatory notes indices', 'data/raw/desta/explanatory_notes_indices_final.pdf', 'depth.{0,300}', 'seven.{0,200}|7 .{0,100}')
s('N26 Comtrade README (bunkers)', 'data/raw/comtrade/README-T1.8.md', 'bunker.{0,200}')
s('N27 BACI readme: CIF/FOB', 'data/raw/baci/Readme.txt', 'FOB.{0,200}|CIF.{0,200}', 'insurance.{0,200}')
s('N28 Eora page: excluded countries', 'data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html', 'Benin.{0,200}|Burkina.{0,200}', 'quality.{0,200}', 'nowcast.{0,200}|provisional.{0,200}')
s('N29 UNCTADstat SITC groupings: gold as primary commodity', 'data/raw/unctadstat_t12/T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf', 'gold.{0,200}|971.{0,200}', 'Primary commodities.{0,200}')
s('N30 PWT readme: rgdpna recommendation', 'data/raw/pwt/README.md', 'rnna|cn|recommend.{0,200}|constant national prices.{0,200}')
s('N31 ECOWAS 2025-01-29 statement full', 'data/raw/ecowas/2025-01-29_press_statement_withdrawal_en.txt', 'until further notice.{0,300}', 'goods.{0,300}', 'January 29, 2025|29 January 2025|29th January')
s('N32 ECOWAS 2026-07-20 communique: chair Faye and bilateral', 'data/raw/ecowas/2026-07-20_final_communique_69th_summit.txt', 'Faye.{0,300}|FAYE.{0,300}', 'bilateral.{0,300}', 'Chair.{0,300}')
s('N33 ECOWAS 2026-07-19 key decisions: chair Faye', 'data/raw/ecowas/2026-07-19_key_decisions_69th_summit.txt', 'Faye.{0,300}|FAYE.{0,300}', 'Chair.{0,300}')
s('N34 FR 2026-19191: AGOA extension', 'data/raw/us_gov_agoa/federal_register_2026-19191.pdf', 'Public Law 119.{0,250}|119-103.{0,250}', '2028.{0,250}', 'Senegal.{0,250}')
s('N35 FR 2026-13177: AGOA 2026 designations', 'data/raw/us_gov_agoa/federal_register_2026-13177.pdf', 'Senegal.{0,250}', '2026.{0,200}eligib|eligib.{0,200}2026', '2028.{0,200}')
s('N36 FR 2026-08347: poultry', 'data/raw/us_gov_agoa/federal_register_2026-08347.pdf', 'unjustified ban.{0,250}', 'Senegal.{0,250}', 'April.{0,100}2026')
s('N37 AfCFTA SEZ regulation p1-p3: rules of origin', 'data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt', 'rules of origin.{0,300}', 'preferential.{0,300}', 'Council of Ministers.{0,200}', 'February 2023|2023')
s('N38 FAOLEX Law 2017-07: 3% domestic turnover, approval withdrawal', 'data/raw/sez_official/faolex_sen165641.pdf', '3 ?%.{0,250}|trois pour cent.{0,250}|3 pour cent.{0,250}', 'retrait.{0,250}|retir.{0,250}', 'march. local.{0,250}|march. national.{0,250}|territoire douanier national.{0,250}')
s('N39 FAOLEX Law 2017-06: target sectors incl services, agro', 'data/raw/sez_official/faolex_sen165640.pdf', 'services.{0,250}', 'agro.{0,250}', 'secteurs?.{0,250}')
s('N40 ECOWAS press statement PDF 29 Jan 2025: goods treatment', 'data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf', 'goods.{0,300}', 'until further notice.{0,250}', 'January 29|29 January|29th', 'passport.{0,200}')
s('N41 ECOWAS 2025-01-30 page: goods', 'data/raw/ecowas/2025-01-30_withdrawal_now_a_reality.txt', 'goods.{0,300}', 'until further notice.{0,250}')
s('N42 ECOWAS 2025-04-23 council: goods', 'data/raw/ecowas/2025-04-23_council_ministers_withdrawal_modalities.txt', 'goods.{0,300}', 'until further notice.{0,250}', 'trade.{0,250}')
s('N43 ECOWAS final communique 69th summit PDF: chair, bilateral deals', 'data/raw/ecowas/Final-Communique_-ENG.pdf', 'FAYE.{0,300}|Faye.{0,300}', 'bilateral.{0,300}', 'customs union.{0,300}', 'undermin.{0,300}', 'Chairman.{0,200}')
s('N44 ECOWAS Final-Communique_Summit_ENG.pdf', 'data/raw/ecowas/Final-Communique_Summit_ENG.pdf', 'FAYE.{0,300}|Faye.{0,300}', 'bilateral.{0,300}', 'customs union.{0,300}', 'HELD ON.{0,120}')
s('N45 IMF CR23/435: second half of 2024', 'data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf', 'second half of 2024.{0,200}|H2 2024.{0,200}|2024H2.{0,200}', 'delayed.{0,250}')
s('N46 CPF: upper middle income / emerging by 2035', 'data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf', 'upper.{0,200}', 'emerg.{0,160}2035|2035.{0,160}emerg', 'Plan S.n.gal .mergent.{0,250}|PSE.{0,250}', 'barrels.{0,200}')
s('N47 TPR annex: PSE 2035 wording', TPR7, 'PSE.{0,250}', '2035.{0,200}', 'oil.{0,100}2014|2014.{0,120}oil|discover.{0,200}')
for y in (2020, 2021):
    s(f'N48 BCEAO BoP {y}: IDE description', f'data/raw/bceao/bceao_bdp_peg_senegal_{y}.pdf', 'IDE.{0,250}(hydrocarbure|p.trol|gaz)|(hydrocarbure|p.trol|gaz).{0,250}IDE', 'investissements directs .trangers.{0,300}')
s('N49 TPR main para 2.20 EPA', TPR0, '2\\.20\\..{0,600}', 'initial.{0,200}')
OUT.write('\nDONE\n')
OUT.close()
print('ok')
