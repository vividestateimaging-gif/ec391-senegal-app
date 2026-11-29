"""T1.5: bloc membership table and dated policy/case-study facts, each tied to a verbatim quote in a downloaded file.

Outputs:
  data/clean/policy_blocs.csv       country x bloc (ECOWAS, WAEMU, AES, AfCFTA, AGOA, WTO) with dates and sources
  data/clean/policy_case_facts.csv  dated facts and headline numbers for the case study and the policy page
Every row carries `quote` and `source_file`. The script extracts the text of each source file and stops if a quote
is not found in it, so no fact can enter the table without its source text.
Usage: python3 -I scripts/t15_policy/build_blocs_facts.py <repo_root>
"""
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw"
RET = "2026-11-07"
_cache = {}

U = {  # source_file -> URL
    "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf":
        "https://www.ecowas.int/wp-content/uploads/2025/01/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf",
    "ecowas/2025-01-30_withdrawal_now_a_reality.html":
        "https://www.ecowas.int/burkina-faso-mali-and-nigers-withdrawal-from-ecowas-is-now-a-reality/",
    "ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf":
        "https://www.ecowas.int/wp-content/uploads/2025/11/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf",
    "ecowas/Final-Communique_-ENG.pdf": "https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf",
    "ecowas/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2.ocr.txt":
        "https://www.ecowas.int/wp-content/uploads/2026/01/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2.jpg",
    "ecowas/ENG-COMMUNIQUE_1st-JOINT-ECOWAS-AES-MTG_DKR.ocr-page1.txt":
        "https://www.ecowas.int/wp-content/uploads/2026/10/ENG-COMMUNIQUE_1st-JOINT-ECOWAS-AES-MTG_DKR.pdf",
    "ecowas/2026-07-19_key_decisions_69th_summit.html":
        "https://www.ecowas.int/key-decisions-of-the-69th-ecowas-summit-of-heads-of-state-and-government-held-on-19-july-2026-in-freetown-sierra-leone/",
    "bceao/bceao_presentation_umoa.html": "https://www.bceao.int/fr/content/presentation-de-lumoa",
    "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf":
        "https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf",
    "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf":
        "https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf",
    "african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf":
        "https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf",
    "african_union/au_treaty_agreement-establishing-african-continental-free-trade-area.html":
        "https://au.int/en/treaties/agreement-establishing-african-continental-free-trade-area",
    "afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.html":
        "https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/",
    "afcfta_secretariat/status_of_tariff_offers_july_2026.html": "https://au-afcfta.org/status-of-tariff-offers-july-2026/",
    "us_gov_agoa/federal_register_2026-13177.pdf": "https://www.govinfo.gov/content/pkg/FR-2026-06-30/pdf/2026-13177.pdf",
    "us_gov_agoa/federal_register_2026-10398.pdf": "https://www.govinfo.gov/content/pkg/FR-2026-05-22/pdf/2026-10398.pdf",
    "us_gov_agoa/federal_register_2026-08347.pdf": "https://www.govinfo.gov/content/pkg/FR-2026-04-29/pdf/2026-08347.pdf",
    "us_gov_agoa/federal_register_2026-19191.pdf": "https://www.govinfo.gov/content/pkg/FR-2026-09-18/pdf/2026-19191.pdf",
    "wto_docs/wto_member_information_senegal.html": "https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm",
    "wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf": "https://rtais.wto.org/rtadocs/97/FactualDocs/English/WAEMU.pdf",
    "wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf": "https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf",
    "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.html":
        "https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement",
    "imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html":
        "https://www.imf.org/en/news/articles/2026/06/22/pr26216-senegal-imf-staff-concludes-visit",
    "imf_country_reports/IMF_CR_2023_1SENEA2023003_Senegal_first_reviews.pdf":
        "https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023003.pdf",
    "sez_official/faolex_sen165640.pdf": "https://faolex.fao.org/docs/pdf/sen165640.pdf",
    "sez_official/faolex_sen165641.pdf": "https://faolex.fao.org/docs/pdf/sen165641.pdf",
    "sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt":
        "https://au-afcfta.org/wp-content/uploads/2025/04/EN-FINAL-MINISTERIAL-REGULATION-ON-SEZ-FEB-23.pdf",
    "wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx": "https://rtais.wto.org/UI/ExportAllRTAList.aspx",
}


def text_of(rel):
    if rel in _cache:
        return _cache[rel]
    p = RAW / rel
    if p.suffix == ".pdf":
        t = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True, check=True).stdout
    elif p.suffix == ".html":
        t = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "lxml").get_text(" ")
    elif p.suffix == ".xlsx":
        t = " ".join(str(x) for x in pd.read_excel(p, sheet_name=None, header=None)["AllRTAs"].values.ravel())
    else:
        t = p.read_text(encoding="utf-8", errors="ignore")
    _cache[rel] = re.sub(r"\s+", " ", t)
    return _cache[rel]


def verify(rows):
    for r in rows:
        q = re.sub(r"\s+", " ", r["quote"])
        if q not in text_of(r["source_file"]):
            raise SystemExit(f"QUOTE NOT FOUND in {r['source_file']}: {q}")
        r["source_url"] = U[r["source_file"]]
        r["source_file"] = "data/raw/" + r["source_file"]
        r["retrieved"] = RET
    return rows


NAMES = {"SEN": "Senegal", "BEN": "Benin", "BFA": "Burkina Faso", "CIV": "Cote d'Ivoire", "GNB": "Guinea-Bissau",
         "MLI": "Mali", "NER": "Niger", "TGO": "Togo", "CPV": "Cabo Verde", "GMB": "The Gambia", "GHA": "Ghana",
         "GIN": "Guinea", "LBR": "Liberia", "NGA": "Nigeria", "SLE": "Sierra Leone"}
WAEMU = ["BEN", "BFA", "CIV", "GNB", "MLI", "NER", "SEN", "TGO"]
AES = ["BFA", "MLI", "NER"]
AGOA_2026_YES = ["BEN", "CPV", "CIV", "GMB", "GHA", "GNB", "LBR", "NGA", "SEN", "SLE", "TGO"]
AGOA_2026_NO = ["BFA", "GIN", "MLI", "NER"]
# Each country's entry as printed in USTR's notice of 30 Jun 2026 (2026 designated list, then not-designated list)
AGOA_LINE = {"BEN": "2. Benin", "CPV": "4. Cabo Verde", "CIV": "9. Cote d’Ivoire", "GMB": "13. The Gambia", "GHA": "14. Ghana",
             "GNB": "15. Guinea-Bissau", "LBR": "18. Liberia", "NGA": "25. Nigeria", "SEN": "28. Senegal",
             "SLE": "29. Sierra Leone", "TGO": "32. Togo", "BFA": "1. Burkina Faso", "GIN": "8. Guinea", "MLI": "9. Mali",
             "NER": "10. Niger"}
# AfCFTA AU status list, 22 May 2026: signature, ratification, deposit (DD/MM/YYYY as printed)
AFCFTA = {"BEN": ("07/07/2019", "-", "-"), "BFA": ("21/03/2018", "27/05/2019", "29/05/2019"),
          "CPV": ("21/03/2018", "13/11/2020", "05/02/2022"), "CIV": ("21/03/2018", "13/11/2018", "23/11/2018"),
          "GMB": ("21/03/2018", "11/04/2019", "16/04/2019"), "GHA": ("21/03/2018", "07/05/2018", "10/05/2018"),
          "GNB": ("08/02/2019", "08/08/2022", "31/08/2022"), "GIN": ("21/03/2018", "31/07/2018", "16/10/2018"),
          "LBR": ("21/03/2018", "04/09/2024", "08/10/2024"), "MLI": ("21/03/2018", "11/01/2019", "01/02/2019"),
          "NGA": ("07/07/2019", "03/12/2020", "05/12/2020"), "NER": ("21/03/2018", "28/05/2018", "19/06/2018"),
          "SEN": ("21/03/2018", "12/03/2019", "02/04/2019"), "SLE": ("02/07/2018", "19/04/2019", "30/04/2019"),
          "TGO": ("21/03/2018", "09/01/2019", "02/04/2019")}
AU_LIST = "african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf"
AFCFTA_SEP = "afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.html"
AFCFTA_STAGE = {}  # filled from the September 2026 page


def afcfta_stages():
    s = BeautifulSoup((RAW / AFCFTA_SEP).read_text(encoding="utf-8", errors="ignore"), "lxml")
    lines = [l.strip() for l in s.get_text("\n").splitlines() if l.strip()]
    fr = {"BEN": "Bénin", "BFA": "Burkina Faso", "CPV": "Cap-Vert", "CIV": "Côte d’Ivoire", "GMB": "Gambie", "GHA": "Ghana",
          "GNB": "Guinée-Bissau", "GIN": "Guinée", "LBR": "Libéria", "MLI": "Mali", "NGA": "Nigéria", "NER": "Niger",
          "SEN": "Sénégal", "SLE": "Sierra Leone", "TGO": "Togo"}
    stage, title, out = None, None, {}
    for i, l in enumerate(lines):
        if re.match(r"^Étape 0\d$", l):
            stage, title = l, lines[i + 2]
            continue
        if stage and (l.startswith("—") or l.startswith("À ce jour")):
            stage = None
        if stage:
            for iso, name in fr.items():
                if l == name or (iso == "CIV" and l.startswith("Côte d")) or (iso == "LBR" and l.startswith("Lib")) or \
                        (iso == "NGA" and l.startswith("Nig") and "Niger" != l):
                    out.setdefault(iso, []).append(title)
    return out


def blocs():
    rows = []
    PS = "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf"
    for iso in NAMES:
        base = {"iso3": iso, "country": NAMES[iso]}
        # ECOWAS
        if iso in AES:
            # Quote changed 2026-11-29 (fix F-20261129-1, reviews/fix/F-20261129-1.md): the exit is quoted from the BCEAO
            # chronology, an approved source and the fallback G1.9 names for the ECOWAS exits. PDF page 125 (printed page
            # 122), table row "2025", column "ETATS MEMBRES DE L'UMOA". The row gives the year, the entry gives the day.
            # The ECOWAS press statement (PS, pending clearance) gives the same date. It stays quoted in
            # policy_case_facts.csv (ecowas_aes_exit, ecowas_etls_continues_aes), and the note below keeps its facts.
            rows.append({**base, "bloc": "ECOWAS", "status": "former member", "date_joined": "", "date_left": "2025-01-29",
                         "suspension": "", "status_as_of": "2026-11-07",
                         "note": "Exit date from the BCEAO chronology (PDF page 125, 2025 row, entry dated 29 janvier). The "
                                 "ECOWAS Commission press statement of 29 Jan 2025 (pending clearance) gives the same date. "
                                 "Goods from the three states still treated under the ECOWAS Trade Liberalization Scheme until "
                                 "further notice; ECOWAS negotiates with the AES as one bloc (ECOWAS, pending clearance)",
                         "quote": "29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté "
                                  "Économique des États de l'Afrique de l'Ouest (CEDEAO)",
                         "source_file": "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"})
        elif iso == "GNB":
            rows.append({**base, "bloc": "ECOWAS", "status": "member, suspended from decision-making bodies", "date_joined": "",
                         "date_left": "", "suspension": "since 2025-11-27 (coup of 26 Nov 2025); no lifting found up to 2026-11-07",
                         "status_as_of": "2026-11-07",
                         "note": "July 2026 summit: transition with referendum 30 Aug 2026 and general elections 6 Dec 2026",
                         "quote": "to suspend Guinea-Bissau from all ECOWAS decision-making bodies",
                         "source_file": "ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf"})
        elif iso == "GIN":
            rows.append({**base, "bloc": "ECOWAS", "status": "member", "date_joined": "", "date_left": "",
                         "suspension": "suspended after the September 2021 coup; lifted and fully reintegrated on 2026-01-28",
                         "status_as_of": "2026-11-07",
                         "note": "DESTA v2.3 omits Guinea from ECOWAS member lists; WTO RTA database lists Guinea as a party",
                         "quote": "Fully reintegrate the Republic of Guinea in all ECOWAS decision-making",
                         "source_file": "ecowas/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2.ocr.txt"})
        else:
            rows.append({**base, "bloc": "ECOWAS", "status": "member", "date_joined": "", "date_left": "", "suspension": "",
                         "status_as_of": "2026-11-07",
                         "note": "Listed as a current ECOWAS party in the WTO RTA database (RTA 36), whose list still also shows "
                                 "Burkina Faso, Mali and Niger",
                         "quote": NAMES[iso].replace("Cote d'Ivoire", "Côte d'Ivoire"), "source_file": "wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx"})
        # WAEMU
        if iso in WAEMU:
            rows.append({**base, "bloc": "WAEMU (UEMOA/UMOA)", "status": "member",
                         "date_joined": "1997-05-02" if iso == "GNB" else "1994-01-10 (treaty signed; in force 1994-08-01; customs union 2000-01-01)",
                         "date_left": "", "suspension": "", "status_as_of": "2026-11-07",
                         "note": "BCEAO UMOA page retrieved 2026-11-07 lists the 8 current members; the AES states remain in WAEMU",
                         "quote": "le Bénin, le Burkina, la Côte-d’Ivoire, la Guinée Bissau, le Mali, le Niger, le Sénégal et le Togo",
                         "source_file": "bceao/bceao_presentation_umoa.html"})
        else:
            rows.append({**base, "bloc": "WAEMU (UEMOA/UMOA)", "status": "not a member", "date_joined": "", "date_left": "",
                         "suspension": "", "status_as_of": "2026-11-07", "note": "",
                         "quote": "le Bénin, le Burkina, la Côte-d’Ivoire, la Guinée Bissau, le Mali, le Niger, le Sénégal et le Togo",
                         "source_file": "bceao/bceao_presentation_umoa.html"})
        if iso in AES:
            rows.append({**base, "bloc": "AES (Alliance/Confederation of Sahel States)", "status": "member",
                         "date_joined": "2023-09-16", "date_left": "", "suspension": "", "status_as_of": "2026-11-07", "note": "",
                         "quote": "Création de l'Alliance des États du Sahel (AES) par le Burkina Faso, le Mali et le Niger",
                         "source_file": "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"})
        # AfCFTA
        sig, rat, dep = AFCFTA[iso]
        stages = AFCFTA_STAGE.get(iso, [])
        trading = any("notifié" in s for s in stages)
        domesticated = any("domestiquées (offres" in s for s in stages)
        rows.append({**base, "bloc": "AfCFTA", "status": ("ratified" if rat != "-" else "signed, not ratified") +
                                                         ("; trading under AfCFTA (notified)" if trading else
                                                          "; schedule domesticated, not yet notified as trading" if domesticated else
                                                          "; tariff schedule adopted, not yet domesticated" if stages else ""),
                     "date_joined": f"signed {sig}; ratified {rat}; deposited {dep} (DD/MM/YYYY)", "date_left": "",
                     "suspension": "", "status_as_of": "2026-05-22 (AU list); Sep 2026 (Secretariat stages)",
                     "note": " | ".join(stages), "quote": "ENTERED INTO FORCE ON 30th MAY 2019", "source_file": AU_LIST})
        # AGOA
        rows.append({**base, "bloc": "AGOA (US preference)", "status": "designated for 2026" if iso in AGOA_2026_YES else "not designated for 2026",
                     "date_joined": "", "date_left": "", "suspension": "", "status_as_of": "2026-06-30 (2026 designations); 2026-09-18 (law)",
                     "note": "Quote is the country's line in USTR's 2026 designated or not-designated list. AGOA was extended through "
                             "31 Dec 2028 by Public Law 119-103 (Federal Register notice 2026-19191, 18 Sep 2026); 2027 designations "
                             "not published as of 2026-11-07",
                     "quote": AGOA_LINE[iso], "source_file": "us_gov_agoa/federal_register_2026-13177.pdf"})
    rows.append({"iso3": "SEN", "country": "Senegal", "bloc": "WTO", "status": "member", "date_joined": "1995-01-01 (GATT since 1963-09-27)",
                 "date_left": "", "suspension": "", "status_as_of": "2026-11-07", "note": "",
                 "quote": "Senegal has been a WTO member since 1 January 1995 and a member of GATT since 27 September 1963",
                 "source_file": "wto_docs/wto_member_information_senegal.html"})
    return verify(rows)


def facts():
    F = [
        ("oil_first_oil_sangomar", "Sangomar first oil", "2024-06-11", "", "date", "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "First Oil de Sangomar (11 juin)"),
        ("oil_first_oil_sangomar_chrono", "Senegal becomes an oil producer (Sangomar)", "2024-06-11", "", "date",
         "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "producteur de pétrole avec la mise en service"),
        ("gas_gta_first_well", "Grand Tortue Ahmeyim (GTA) first well opened", "2024-12-31", "", "date",
         "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "Grand Tortue Ahmeyim (GTA, 31 décembre)"),
        ("crude_exports_2024_volume", "Sangomar crude exports, 2024", "2024", 16.4, "million barrels", "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf",
         "qui ont atteint 16,4 millions de barils, pour une valeur estimée à 472,0 milliards"),
        ("crude_exports_2024_value", "Sangomar crude exports, 2024 (estimated value)", "2024", 472.0, "billion FCFA",
         "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "qui ont atteint 16,4 millions de barils, pour une valeur estimée à 472,0 milliards"),
        ("crude_exports_2024_china_share", "China's share of 2024 crude export volume", "2024", 65.0, "percent",
         "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "absorbe 65,0% du volume exporté"),
        ("real_gdp_growth_2024", "Real GDP growth 2024 (BCEAO)", "2024", 6.1, "percent", "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "a progressé de 6,1%"),
        ("groundnut_export_restriction", "Export restriction on groundnut seeds, Q4 2024", "2024-Q4", "", "event",
         "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf", "mesures de restriction à l’exportation des graines d’arachide"),
        ("real_gdp_growth_2025_imf", "Real GDP growth 2025 (IMF staff)", "2025", 6.7, "percent",
         "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.html", "grew by 6.7 percent in 2025 as oil production entered its first full year"),
        ("nonhydrocarbon_growth_2025_imf", "Non-hydrocarbon GDP growth 2025 (IMF staff)", "2025", 2.2, "percent",
         "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.html", "Non-hydrocarbon GDP growth eased to 2.2 percent in 2025"),
        ("fiscal_deficit_2024_imf", "Overall fiscal deficit 2024 (IMF staff)", "2024", 13.4, "percent of GDP",
         "imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html", "from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025"),
        ("fiscal_deficit_2025_imf", "Overall fiscal deficit 2025 (IMF staff)", "2025", 6.4, "percent of GDP",
         "imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html", "from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025"),
        ("imf_ecf_sla", "IMF staff-level agreement on a 36-month ECF (about US$2.2 billion), subject to Board approval", "2026-09-01", 2.2,
         "billion US$", "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.html", "Financial envelope: about US$2.2 billion"),
        ("cfa_devaluation_1994", "CFA franc devalued 50% against the French franc", "1994-01-12", 50, "percent",
         "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "Le franc CFA est dévalué de 50% par rapport au fran"),
        ("waemu_treaty_signed", "UEMOA Treaty signed in Dakar", "1994-01-10", "", "date", "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
         "Signature à Dakar du Traité instituant l'Union Economique et Monétaire Ouest Africaine (UEMOA)"),
        # Added 2026-11-29 (fix F-20261129-1): PDF page 77 (printed page 74), table row "1994", entry dated "1er août",
        # same column as the signature above. The quote leaves out "1er août" because its "er" is set as a superscript,
        # which a text extractor can split from the "1". The date is in this row instead.
        ("waemu_treaty_in_force", "UEMOA Treaty enters into force (BCEAO chronology, PDF page 77, 1994 row, entry dated 1er août)",
         "1994-08-01", "", "date", "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "Entrée en vigueur du Traité de l'UEMOA"),
        ("waemu_customs_union", "UEMOA customs union enters into force", "2000-01-01", "", "date", "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
         "Entrée en vigueur de l'Union Douanière de l'UEMOA"),
        # Corrected 2026-11-25 (fix F-20261125-4, claim check of 25 Nov 2026): the row first quoted the WTO factual
        # presentation, which summarises the 1994 treaty annex (40%). The 2017 WTO Trade Policy Review gives the rule as
        # it stood then. analysis/s7 reads both rules from the saved PDFs and checks this row against them.
        ("waemu_rules_of_origin", "WAEMU origin rule for industrial goods made with non-WAEMU inputs (WTO Trade Policy Review 2017, "
         "WAEMU report, para 3.35): a change in the first four digits of the HS tariff heading or community value added of at "
         "least 30% of the ex-factory cost price excluding tax", "2017", 30, "percent",
         "wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf", "community value added of 30% or more"),
        ("ecowas_aes_exit", "Burkina Faso, Mali and Niger leave ECOWAS", "2025-01-29", "", "date",
         "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf", "from ECOWAS has become effective today, 29th January 2025"),
        # Added 2026-11-29 (fix F-20261129-1): the same exit in the BCEAO chronology (approved), PDF page 125 (printed
        # page 122), table row "2025". The site credits the exit date to this source.
        ("ecowas_aes_exit_bceao", "Burkina Faso, Mali and Niger officially leave ECOWAS (BCEAO chronology, PDF page 125, 2025 row)",
         "2025-01-29", "", "date", "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
         "29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des États de "
         "l'Afrique de l'Ouest (CEDEAO)"),
        ("ecowas_etls_continues_aes", "Goods from the three states still treated under the ECOWAS Trade Liberalization Scheme", "2025-01-29", "", "event",
         "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf", "in accordance with the ECOWAS Trade Liberalization Scheme (ETLS)"),
        ("ecowas_cu_bilateral_warning", "ECOWAS summit warns bilateral trade agreements by members risk undermining the customs union", "2026-07-19", "",
         "event", "ecowas/Final-Communique_-ENG.pdf", "risks undermining the ECOWAS Customs Union"),
        ("senegal_chairs_ecowas", "Senegal's President takes the ECOWAS chairmanship", "2026-07-19", "", "event",
         "ecowas/2026-07-19_key_decisions_69th_summit.html", "HAS ASSUMED THE CHAIRMANSHIP OF THE ECOWAS AUTHORITY OF HEADS OF STATE AND GOVERNMENT"),
        ("ecowas_aes_dialogue_dakar", "First ECOWAS-AES ministerial dialogue held in Dakar", "2026-10-17", "", "event",
         "ecowas/ENG-COMMUNIQUE_1st-JOINT-ECOWAS-AES-MTG_DKR.ocr-page1.txt", "Dakar, Republic of Senegal, 17 October 2026"),
        ("afcfta_in_force", "AfCFTA enters into force (AU status list; AU web page shows 22 May 2019)", "2019-05-30", "", "date", AU_LIST,
         "ENTERED INTO FORCE ON 30th MAY 2019"),
        ("afcfta_senegal_not_domesticated", "Senegal's AfCFTA tariff schedule adopted but not yet domesticated (Sep 2026)", "2026-09", "", "status",
         AFCFTA_SEP, "Pays qui ont adopté des LPCT mais qui ne les ont pas encore domestiquées"),
        ("agoa_extension_2026", "AGOA duty-free treatment extended through 31 Dec 2026 (Consolidated Appropriations Act, 2026; Proclamation 11030)",
         "2026-05-19", "", "event", "us_gov_agoa/federal_register_2026-10398.pdf", "shall remain in effect through December 31, 2026"),
        ("agoa_extension_2028", "AGOA preferences extended through 31 Dec 2028 by Public Law 119-103 (supersedes the 2026 end date)",
         "2026-09-18", "", "event", "us_gov_agoa/federal_register_2026-19191.pdf",
         "extended preferential treatment under these programs through December 31, 2028"),
        ("agoa_senegal_2026", "Senegal designated as an AGOA beneficiary for 2026", "2026", "", "status",
         "us_gov_agoa/federal_register_2026-13177.pdf", "28. Senegal"),
        ("us_poultry_ban_claim", "USTR says Senegal bans US uncooked poultry (USTR characterization)", "2026-04-29", "", "claim",
         "us_gov_agoa/federal_register_2026-08347.pdf", "Senegal maintains an unjustified ban on U.S. exports of uncooked poultry"),
        ("sez_law_2017_06", "SEZ framework law, Loi n° 2017-06 of 6 Jan 2017", "2017-01-06", "", "law", "sez_official/faolex_sen165640.pdf",
         "Loi n° 2017­06 du 06 janvier 2017 portant sur les zones économiques spéciales (ZES)"),
        ("sez_cit_rate", "Corporate income tax rate for exempt SEZ firms (Loi n° 2017-07)", "2017-01-06", 15, "percent",
         "sez_official/faolex_sen165641.pdf", "impôt sur les sociétés au taux de 15%"),
        ("sez_domestic_sales_tax", "Extra tax on SEZ firms' turnover sold in the national customs territory", "2017-01-06", 3, "percent",
         "sez_official/faolex_sen165641.pdf", "taxe supplémentaire de 3%"),
        ("afcfta_sez_rule", "AfCFTA: SEZ goods count as originating only if they meet AfCFTA rules of origin", "2023-02", "", "rule",
         "sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt",
         "Goods produced in Special Economic Arrangements or Zones shall be treated as"),
        ("imf_2023_hydrocarbon_delay", "IMF (Dec 2023) expected oil production to be delayed in Sangomar and GTA", "2023-12", "", "projection",
         "imf_country_reports/IMF_CR_2023_1SENEA2023003_Senegal_first_reviews.pdf", "Oil production is expected to be delayed in the Sangomar field"),
        ("wto_membership", "Senegal WTO member since 1 Jan 1995, GATT since 27 Sep 1963", "1995-01-01", "", "date",
         "wto_docs/wto_member_information_senegal.html", "Senegal has been a WTO member since 1 January 1995 and a member of GATT since 27 September 1963"),
    ]
    rows = [{"fact_id": a, "fact": b, "date_or_period": c, "value": d, "unit": e, "source_file": f, "quote": g} for a, b, c, d, e, f, g in F]
    return verify(rows)


def main():
    AFCFTA_STAGE.update(afcfta_stages())
    b = pd.DataFrame(blocs())
    b.to_csv(ROOT / "data/clean/policy_blocs.csv", index=False)
    f = pd.DataFrame(facts())
    f.to_csv(ROOT / "data/clean/policy_case_facts.csv", index=False)
    print("policy_blocs.csv:", len(b), "rows | policy_case_facts.csv:", len(f), "rows | all quotes verified in source files")
    print(b[b.iso3.isin(["SEN", "GHA", "MLI", "GNB", "GIN"])][["iso3", "bloc", "status"]].to_string())


if __name__ == "__main__":
    main()
