"""Regex search with context in the cached source texts (built by verify_quotes.py).
DUMP prints the whole text of short files. Read-only.
Run: .venv/bin/python -I reviews/wave5/scratch/search_batch.py > reviews/wave5/scratch/search_batch_out.md
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_quotes import extract, RAW  # noqa: E402

SEARCHES = [
    ("bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", r"choisira le 4 avril.{0,120}|Indépendance de la Fédération du Mali.{0,80}|.{0,80}20 juin - Indép.{0,120}|Changement de parité.{0,220}", 10),
    ("bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", r".{0,120}(retrait|Retrait).{0,60}CEDEAO.{0,160}|.{0,120}CEDEAO.{0,60}(retrait|Retrait).{0,160}|.{0,100}Burkina Faso, (le|du) Mali et (le|du) Niger.{0,200}", 12),
    ("bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", r".{0,60}2 mai.{0,120}Guinée.{0,80}|.{0,60}Guinée-Bissau.{0,40}(adh|UEMOA|UMOA).{0,120}|.{0,80}1er août.{0,120}|.{0,60}(arrimage|Arrimage).{0,160}|.{0,80}\[\[page 12[4-9]\]\].{0,1200}", 12),
    ("ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf", "DUMP", 1),
    ("ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf", r".{0,200}suspen.{0,250}", 6),
    ("ecowas/2026-07-19_key_decisions_69th_summit.txt", "DUMP", 1),
    ("ecowas/2026-07-20_final_communique_69th_summit.txt", "DUMP", 1),
    ("ecowas/Final-Communique_-ENG.pdf", r".{0,250}undermining.{0,250}|.{0,200}6 December 2026.{0,100}", 4),
    ("wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf", "DUMP", 1),
    ("wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html", "DUMP", 1),
    ("wto/t17_wto_ptadb_all_pta_list_2026-11-07.html", r".{0,150}(Everything|Growth and Opportunity|AGOA|Senegal).{0,250}", 10),
    ("worldbank/T1.6/wb_cpf_fy20_24.pdf", r".{0,250}military coup.{0,250}|.{0,200}multi-?party.{0,200}|.{0,150}Dakar-Bamako.{0,200}|.{0,150}Bamako.{0,200}", 8),
    ("worldbank/T1.6/wb_projects_api_SN.json", r".{0,400}1980-12.{0,400}|.{0,300}[Ss]tructural [Aa]djustment.{0,300}", 6),
    ("worldbank/T1.6/wb_sal1_news_release_1980.pdf", "DUMP", 1),
    ("worldbank/T1.6/wb_ieg_cae_2006.pdf", r".{0,300}terms of trade.{0,300}|.{0,300}1FF = 50CFAF.{0,300}|.{0,250}burden of adjustment.{0,250}|.{0,250}appreciat.{0,250}|.{0,250}could not.{0,30}devalu.{0,250}", 12),
    ("worldbank/T1.6/wb_hipc_completion_point_2004.pdf", r".{0,200}completion point.{0,200}", 10),
    ("worldbank/T1.6/wb_per_2012_fr.pdf", r".{0,200}IADM.{0,200}", 6),
    ("imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf", r".{0,300}intergenerational.{0,300}|.{0,250}stabilization fund.{0,250}|.{0,250}at least 10 percent.{0,250}", 10),
    ("imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r".{0,250}0\.5.{0,120}1\.6.{0,250}|.{0,250}1\.6 percent.{0,250}|.{0,250}hydrocarbon revenue.{0,250}|.{0,200}percent of GDP per year.{0,200}", 10),
    ("unctad_wir/t17_unctad_wir2019_en.pdf", r".{0,300}Senegal.{0,400}", 14),
    ("unctad_wir/t17_unctad_wir2026_en.pdf", r".{0,350}Senegal.{0,400}", 30),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,200}(28 bilateral|28 BITs|bilateral investment (treaties|agreements)).{0,300}", 6),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,250}(CFAF 15|15/kg|groundnut).{0,300}", 10),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,200}(115 tariff|115 lines|main tools for promoting exports|licensing regime|monofilament|renegotiat|not yet a producer|Diass|473|2035|APIX).{0,300}", 16),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,250}(poultry|onion|potato|scrap).{0,300}", 10),
    ("wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r".{0,250}(2017-06|2017-07|25 years|free of charge|10% share|expired|December 2016|TCI|safeguard|not been notified).{0,300}", 16),
    ("wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", r".{0,250}(1 January 2015|single currency|11 January 1994|Everything But Arms|AGOA|rule of law|road ?block|harass|illegal|free movement of goods|value added|ex-factory|ex-works).{0,300}", 30),
    ("bceao/T1.6/bceao_rpm_2026_03.pdf", r".{0,250}(gaz naturel liquéfié|démarrage des expéditions).{0,250}", 6),
    ("bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", r".{0,200}(Fonds|fonds).{0,250}|.{0,200}Italie.{0,200}|.{0,250}dernier trimestre 2024.{0,300}", 12),
    ("afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt", "DUMP", 1),
    ("unctad_iia/senegal_iia_navigator_bits.csv", "DUMP", 1),
    ("unctad_iia/tips/senegal_iia_navigator_tips.csv", "DUMP", 1),
    ("worldbank/T1.6/wb_senegal_country_overview.html", r".{0,200}(Dakar region|bordered by|westernmost).{0,250}", 4),
    ("imf/press/pr25282_2025-08-26_staff-visit-senegal.html", "DUMP", 1),
    ("worldbank/docs/WB_MPO_Senegal_April2026.pdf", "DUMP", 1),
    ("imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt", "DUMP", 1),
    ("wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc", r".{0,150}(700 kilometres|180,000).{0,200}", 3),
]

for rel, pat, mx in SEARCHES:
    path = os.path.join(RAW, rel)
    text = extract(path)
    print(f"\n### data/raw/{rel}")
    if text is None:
        print("    FILE MISSING")
        continue
    if pat == "DUMP":
        print(text[:9000])
        continue
    n = 0
    for m in re.finditer(pat, text, flags=re.S):
        n += 1
        if n > mx:
            print(f"    ... more hits beyond {mx}")
            break
        s = m.group(0).replace("\n", " ")
        pm = text.rfind("[[page ", 0, m.start())
        page = text[pm:pm + 12].strip("[] ") if pm >= 0 else ""
        print(f"  [{n}] ({page}) {s}")
    if n == 0:
        print("    NO MATCH")
