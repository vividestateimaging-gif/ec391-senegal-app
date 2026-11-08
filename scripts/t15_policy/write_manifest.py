"""T1.5: write data/manifest/T1.5.csv (file, source, url, retrieved, rows, notes) for every raw and clean file of T1.5.
rows = data rows for CSV/XLSX/JSON, pages for PDF (said in notes), blank for HTML/text. notes carry a SHA-256 prefix.
Usage: python3 -I scripts/t15_policy/write_manifest.py <repo_root>
"""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RET = "2026-11-07"
R = ROOT / "data/raw"

ECOWAS = {
    "2024-01-28_communique_bfa_mli_ner": "https://www.ecowas.int/ecowas-communique-on-burkina-faso-mali-niger/",
    "2025-01-29_press_statement_withdrawal_en": "https://www.ecowas.int/press-statement-withdrawal-burkina_mali_niger/",
    "2025-01-29_communique_retrait_fr": "https://www.ecowas.int/communique-de-presse-cedeao-retrait-burkina_mali_niger/",
    "2025-01-30_withdrawal_now_a_reality": "https://www.ecowas.int/burkina-faso-mali-and-nigers-withdrawal-from-ecowas-is-now-a-reality/",
    "2025-04-23_council_ministers_withdrawal_modalities": "https://www.ecowas.int/extraordinary-session-of-the-ecowas-council-of-ministers-on-the-contingency-plan-and-modalities-on-the-withdrawal-of-burkina-faso-republics-of-mali-and-niger-from-ecowas-holds-in-accra/",
    "2025-06-23_final_communique_67th_summit": "https://www.ecowas.int/final-communique-of-the-67th-ordinary-session-of-the-authority-of-heads-of-state-and-government/",
    "2025-11-27_final_communique_extraordinary_summit_guinea_bissau": "https://www.ecowas.int/final-communique-of-the-extraordinary-virtual-summit-of-the-ecowas-heads-of-state-and-government-on-the-situation-in-guinea-bissau-thursday-27-november-2025/",
    "2025-12-15_final_communique_68th_summit": "https://www.ecowas.int/final-communique-sixty-eighth-ordinary-session-of-the-ecowas-authority-of-heads-of-state-and-government/",
    "2026-01-28_communique_republic_of_guinea": "https://www.ecowas.int/ecowas-communique-on-the-republic-of-guinea/",
    "2026-01-31_communique_guinee_bissau": "https://www.ecowas.int/ecowas-communique-on-guinee-bissau_260131/",
    "2026-03-29_chief_negotiator_aes": "https://www.ecowas.int/ecowas-appoints-h-e-dr-lansana-kouyate-as-chief-negotiator-to-lead-negotiations-with-the-countries-of-the-sahel-states-alliance-aes/",
    "2026-06-29_statement_guinea_bissau": "https://www.ecowas.int/ecowas-statement-on-guinea-bissau/",
    "2026-07-19_key_decisions_69th_summit": "https://www.ecowas.int/key-decisions-of-the-69th-ecowas-summit-of-heads-of-state-and-government-held-on-19-july-2026-in-freetown-sierra-leone/",
    "2026-07-20_final_communique_69th_summit": "https://www.ecowas.int/final-communique-of-the-69th-ordinary-session-of-the-authority-of-heads-of-state-and-government/",
    "2026-10-18_final_communique_ecowas_aes_dialogue_dakar": "https://www.ecowas.int/final-communique-first-session-of-the-ministerial-meeting-of-the-dialogue-on-cooperation-between-ecowas-and-the-aes-confederation-dakar-senegal-17-october-2026/",
    "FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER": "https://www.ecowas.int/wp-content/uploads/2025/01/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf",
    "Final-Communique_Summit_ENG": "https://www.ecowas.int/wp-content/uploads/2025/06/Final-Communique_Summit_ENG.pdf",
    "Final-Communique-on-Guinea-Bissau_ENG_251127_220518": "https://www.ecowas.int/wp-content/uploads/2025/11/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf",
    "Final-Communique_ENG-3_251215_145825": "https://www.ecowas.int/wp-content/uploads/2025/12/Final-Communique_ENG-3_251215_145825.pdf",
    "ENG_ECOWAS-STATEMENT-ON-GUINEA-BISSAU_260629_214641": "https://www.ecowas.int/wp-content/uploads/2026/06/ENG_ECOWAS-STATEMENT-ON-GUINEA-BISSAU_260629_214641.pdf",
    "Final-Communique_-ENG": "https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf",
    "ENG-COMMUNIQUE_1st-JOINT-ECOWAS-AES-MTG_DKR": "https://www.ecowas.int/wp-content/uploads/2026/10/ENG-COMMUNIQUE_1st-JOINT-ECOWAS-AES-MTG_DKR.pdf",
    "Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_1": "https://www.ecowas.int/wp-content/uploads/2026/01/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_1.jpg",
    "Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2": "https://www.ecowas.int/wp-content/uploads/2026/01/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2.jpg",
    "ECOWAS-COMMUNIQUE-ON-GUINEE-BISSAU_260131": "https://www.ecowas.int/wp-content/uploads/2026/01/ECOWAS-COMMUNIQUE-ON-GUINEE-BISSAU_260131.jpg",
}
DESTA = {
    "desta_list_of_treaties_02_03.csv": "/media/filer_public/5e/11/5e11943b-8871-4e8b-bcb2-8188aa83969c/desta_list_of_treaties_02_03.csv",
    "desta_list_of_treaties_02_03_dyads.csv": "/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv",
    "desta_dyadic_withdrawal_02_03.csv": "/media/filer_public/38/c6/38c6e92f-a513-443e-8907-77b570fd2973/desta_dyadic_withdrawal_02_03.csv",
    "desta_version_02_03.csv": "/media/filer_public/53/af/53af422c-29b0-48f9-bf1c-3537f5c028d4/desta_version_02_03.csv",
    "desta_indices_version_02_03.csv": "/media/filer_public/0c/64/0c64ec71-5728-409f-91d8-64c324bf4400/desta_indices_version_02_03.csv",
    "explanatory_notes_indices_final.pdf": "/media/filer_public/bd/45/bd45e689-0b6b-451c-bfc4-064305541d1e/explanatory_notes_indices_final.pdf",
    "desta_codebook_02_00.pdf": "/media/filer_public/e2/46/e246b1d6-0992-4bdc-905d-26cb93a9f7fe/desta_codebook_02_00.pdf",
}
AU = {
    "36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf": "https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf",
}
AFC = {
    "status_of_tariff_offers_july_2026": "https://au-afcfta.org/status-of-tariff-offers-july-2026/",
    "etat_des_lieux_offres_tarifaires_septembre_2026": "https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/",
    "guided_trade_initiative": "https://au-afcfta.org/guided-trade-initiative/",
    "ministerial_regulation_on_sezs": "https://au-afcfta.org/ministerial-regulation-on-sezs/",
    "2025-09-16_sg_meets_senegal_trade_ministry": "https://au-afcfta.org/2025/09/afcfta-secretary-general-meets-senegals-trade-ministry-on-afcfta-implementation/",
    "2025-10-08_sg_meets_president_faye": "https://au-afcfta.org/2025/10/afcfta-secretary-general-meets-president-bassirou-diomaye-faye-to-strengthen-cooperation-on-afcfta-implementation/",
}
AGOA = {
    "ustr_agoa_page": "https://ustr.gov/issue-areas/trade-development/preference-programs/african-growth-and-opportunity-act-agoa",
    "ustr_2024_list_agoa_eligible_ineligible": "https://ustr.gov/sites/default/files/2024%20List%20of%20AGOA%20Eligible%20and%20Ineligible%20Countries%2011162023.pdf",
    "federal_register_2026-10398": "https://www.govinfo.gov/content/pkg/FR-2026-05-22/pdf/2026-10398.pdf",
    "federal_register_2026-08347": "https://www.govinfo.gov/content/pkg/FR-2026-04-29/pdf/2026-08347.pdf",
    "federal_register_2026-13177": "https://www.govinfo.gov/content/pkg/FR-2026-06-30/pdf/2026-13177.pdf",
    "federal_register_2024-00051": "https://www.govinfo.gov/content/pkg/FR-2024-01-04/pdf/2024-00051.pdf",
    "federal_register_2025-09795": "https://www.govinfo.gov/content/pkg/FR-2025-05-30/pdf/2025-09795.pdf",
    "federal_register_2026-19191": "https://www.govinfo.gov/content/pkg/FR-2026-09-18/pdf/2026-19191.pdf",
}
IMF = {
    "imf_pr26282_senegal_sla_ecf_2026-09-01": "https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement",
    "imf_pr26216_senegal_staff_visit_2026-06-22": "https://www.imf.org/en/news/articles/2026/06/22/pr26216-senegal-imf-staff-concludes-visit",
    "imf_senegal_faq": "https://www.imf.org/en/countries/sen/senegal-qandas/index.md",
    "imf_cr_2023-12-19_senegal_first_reviews_page": "https://www.imf.org/en/publications/cr/issues/2023/12/19/senegal-first-reviews-under-the-extended-fund-facility-the-extended-credit-facility-and-the-542659",
    "IMF_CR_2023_1SENEA2023003_Senegal_first_reviews": "https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023003.pdf",
}
BCEAO = {
    "BCEAO_BOP_PEG_2024_Senegal.pdf": "https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf",
    "BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf": "https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf",
    "BCEAO_Note_conjoncture_UEMOA_Septembre_2026.pdf": "https://www.bceao.int/sites/default/files/2026-10/Note%20de%20conjoncture%20%C3%A9conomique%20des%20pays%20de%20l%27UEMOA_Septembre%202026.pdf",
    "BCEAO_Chronologie_UMOA_ed_oct_2025.pdf": "https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf",
    "bceao_presentation_umoa.html": "https://www.bceao.int/fr/content/presentation-de-lumoa",
    "bceao_presentation_umoa.txt": "https://www.bceao.int/fr/content/presentation-de-lumoa",
    "bceao_chronologie_umoa.html": "https://www.bceao.int/index.php/fr/publications/chronologie-des-evenements-marquants-de-lhistoire-de-la-bceao-et-de-lumoa",
    "bceao_chronologie_umoa.txt": "https://www.bceao.int/index.php/fr/publications/chronologie-des-evenements-marquants-de-lhistoire-de-la-bceao-et-de-lumoa",
}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def count(p):
    s = p.suffix.lower()
    try:
        if s == ".csv":
            for enc in ("utf-8", "latin-1"):
                try:
                    return len(pd.read_csv(p, low_memory=False, encoding=enc)), ""
                except UnicodeDecodeError:
                    continue
        if s == ".xlsx":
            return sum(len(d) for d in pd.read_excel(p, sheet_name=None).values()), ""
        if s == ".parquet":
            return len(pd.read_parquet(p)), ""
        if s == ".json":
            d = json.load(open(p))
            return (len(d[1] or []) if isinstance(d, list) and len(d) > 1 else ""), ""
        if s == ".pdf":
            out = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True).stdout
            pages = next((l.split()[-1] for l in out.splitlines() if l.startswith("Pages")), "")
            return "", f"{pages} PDF pages. "
    except Exception as e:  # noqa
        return "", f"(row count failed: {e}) "
    return "", ""


def raw_rows():
    rows = []

    def add(path, source, url, note):
        p = ROOT / path
        n, extra = count(p)
        rows.append([str(path), source, url, RET, n, f"T1.5. {extra}{note} sha256 {sha(p)}"])

    for p in sorted((R / "wto_tariff_profiles").iterdir()):
        if p.name == "README.md":
            continue
        url = f"https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/{p.name}"
        note = {"TariffProfilesSummary_E.zip": "Summary tariff tables WTP 2026, all WTO members (3 xlsx: all, ag, non-ag).",
                "TradeSummary_E.zip": "Summary trade tables WTP 2026 (imports, trade-weighted MFN, duty-free imports, tariffs faced).",
                "TariffProfileTechnicalNotes_E.htm": "Technical notes for the tariff profiles."}.get(p.name, "One-page World Tariff Profile 2026 (MFN applied 2025 for most).")
        add(p.relative_to(ROOT), "WTO, ITC and UNCTAD, World Tariff Profiles 2026", url, note)
    for p in sorted((R / "wdi_tariffs").glob("*.json")):
        url = ("https://api.worldbank.org/v2/country?format=json&per_page=400" if p.stem == "wdi_country_metadata"
               else f"https://api.worldbank.org/v2/country/all/indicator/{p.stem}?format=json&per_page=20000&date=1988:2025")
        add(p.relative_to(ROOT), "World Bank WDI API (source 2)", url, "All economies and aggregates; WDI last updated 2026-10-08.")
    for name, path in DESTA.items():
        add(Path("data/raw/desta") / name, "DESTA v2.3 (Sept 2025), designoftradeagreements.org",
            "https://www.designoftradeagreements.org" + path, "latin-1 encoding for treaty list and dyads." if "treaties" in name else "")
    add(Path("data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx"), "WTO RTA database (RTA-IS)",
        "https://rtais.wto.org/UI/ExportAllRTAList.aspx", "Full RTA list export; sheets AllRTAs and RTA Changes.")
    add(Path("data/raw/wto_docs/wto_member_information_senegal.html"), "WTO member information page",
        "https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm", "Same page also saved by T1.7 (data/raw/wto/).")
    add(Path("data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf"), "WTO RTA database, WAEMU summary fact sheet",
        "https://rtais.wto.org/rtadocs/97/FactualDocs/English/WAEMU.pdf", "")
    for p in sorted((R / "ecowas").iterdir()):
        if p.name == "README.md":
            continue
        stem = p.name.split(".")[0]
        url = ECOWAS.get(stem, "")
        kind = ("text extracted from the saved HTML by scripts/t15_policy/html_to_text.py" if p.suffix == ".txt" and ".ocr" not in p.name
                else "tesseract OCR transcription of the image or scanned PDF" if ".ocr" in p.name else "official ECOWAS page or file")
        add(p.relative_to(ROOT), "ECOWAS Commission (ecowas.int)", url, kind + ".")
    for p in sorted((R / "african_union").iterdir()):
        if p.name == "README.md":
            continue
        url = AU.get(p.name, "https://au.int/en/treaties/" + p.stem.replace("au_treaty_", ""))
        add(p.relative_to(ROOT), "African Union Commission, treaty records", url, "")
    for p in sorted((R / "afcfta_secretariat").iterdir()):
        if p.name == "README.md":
            continue
        add(p.relative_to(ROOT), "AfCFTA Secretariat (au-afcfta.org)", AFC.get(p.stem, ""),
            "text extracted from the saved HTML." if p.suffix == ".txt" else "")
    for p in sorted((R / "us_gov_agoa").iterdir()):
        if p.name == "README.md":
            continue
        add(p.relative_to(ROOT), "USTR / Federal Register (US government, official; not on approved list)", AGOA.get(p.stem, ""),
            "text extracted from the saved HTML." if p.suffix == ".txt" else "")
    for p in sorted((R / "imf_country_reports").iterdir()):
        if p.name == "README.md":
            continue
        add(p.relative_to(ROOT), "IMF (imf.org)", IMF.get(p.stem, ""), "text extracted from the saved HTML." if p.suffix == ".txt" else "")
    for p in sorted((R / "wits_ntm").iterdir()):
        if p.name == "README.md":
            continue
        iso = p.stem.split("_")[-1]
        url = {"wits_ntm_dataavailability": "https://wits.worldbank.org/tariff/non-tariff-measures/en/ntm-dataavailability",
               "wits_ntm_about": "https://wits.worldbank.org/tariff/non-tariff-measures/en/ntm-about"}.get(
            p.stem, f"https://wits.worldbank.org/tariff/non-tariff-measures/en/country/{iso}" if "summary" in p.stem
            else f"https://wits.worldbank.org/tariff/non-tariff-measures/en/type-count/country/{iso}/ntmcode/All")
        add(p.relative_to(ROOT), "World Bank WITS NTM module (UNCTAD TRAINS data)", url,
            "MLI page is a WITS error page (no NTM data)." if iso == "MLI" else "")
    for p in sorted((R / "sez_official").iterdir()):
        if p.name == "README.md":
            continue
        url = ("https://faolex.fao.org/docs/pdf/" + p.name.replace("faolex_", "") if p.name.startswith("faolex")
               else "https://au-afcfta.org/wp-content/uploads/2025/04/EN-FINAL-MINISTERIAL-REGULATION-ON-SEZ-FEB-23.pdf")
        add(p.relative_to(ROOT), "Official legal texts: Journal officiel du Senegal via FAOLEX; AfCFTA Council of Ministers (not on approved list)",
            url, "tesseract OCR transcription of the scanned page." if ".ocr" in p.name else "")
    for name, url in BCEAO.items():
        add(Path("data/raw/bceao") / name, "BCEAO (bceao.int)", url,
            "Duplicate of a file also saved by another agent (see README-T1.5.md)." if name in (
                "BCEAO_BOP_PEG_2024_Senegal.pdf", "BCEAO_Chronologie_UMOA_ed_oct_2025.pdf") else "")
    for p in sorted((R / "bceao/ocr_bop2024").glob("*.txt")):
        add(p.relative_to(ROOT), "BCEAO BOP 2024 Senegal (OCR of image tables)", BCEAO["BCEAO_BOP_PEG_2024_Senegal.pdf"],
            "tesseract fra --psm 6 at 300 dpi, made by scripts/t15_policy/clean_bceao.py.")
    return rows


CLEAN = {
    "policy_tariffs.csv": "Long table: WTO tariff summary measures for all WTO members (all, ag, non-ag) and 22 product groups for 15 ECOWAS/WAEMU members. scripts/t15_policy/clean_wto_tariffs.py",
    "policy_tariffs_freqdist.csv": "Frequency distribution of bound and applied duties and imports by duty band, 15 ECOWAS/WAEMU members. scripts/t15_policy/clean_wto_tariffs.py",
    "policy_tariffs_duties_faced.csv": "Exports to top 5 markets and duties faced (WTP Part B), 15 members. scripts/t15_policy/clean_wto_tariffs.py",
    "policy_tariffs_wdi.csv": "WDI tariff and trade-tax series, all economies, 1988-2025. scripts/t15_policy/clean_wdi_tariffs.py",
    "policy_agreements.csv": "All DESTA v2.3 entries that include Senegal, with depth components, WTO RTA cross-reference and verified status. scripts/t15_policy/clean_agreements.py",
    "policy_agreements_dyads_sen.csv": "Senegal-partner pairs by agreement from DESTA dyads (for PTA dummies). scripts/t15_policy/clean_agreements.py",
    "policy_ntm.csv": "NTM counts by chapter, coverage and frequency ratios, top measures and sectors for SEN, CIV, GHA (WITS). scripts/t15_policy/clean_ntm.py",
    "policy_bits.csv": "Header only until the manual IIA Navigator download is done. scripts/t15_policy/clean_unctad_iia.py",
    "policy_blocs.csv": "Country x bloc membership (ECOWAS, WAEMU, AES, AfCFTA, AGOA, WTO) with dates, quotes and sources. scripts/t15_policy/build_blocs_facts.py",
    "policy_case_facts.csv": "Dated facts and headline numbers (oil start, exports, IMF figures, SEZ law terms), each with a verified quote. scripts/t15_policy/build_blocs_facts.py",
    "policy_national_bceao.csv": "BCEAO BOP 2024 tables 1, 2, 3, 4, 7 (2019-2024, OCR with accounting checks) and WAEMU inflation by country. scripts/t15_policy/clean_bceao.py",
}


def main():
    rows = raw_rows()
    for name, note in CLEAN.items():
        p = ROOT / "data/clean" / name
        n, _ = count(p)
        rows.append([f"data/clean/{name}", "Derived (T1.5 clean step)", "", RET, n, f"T1.5. {note} sha256 {sha(p)}"])
    out = ROOT / "data/manifest/T1.5.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "source", "url", "retrieved", "rows", "notes"])
        w.writerows(rows)
    missing = [r[0] for r in rows if not r[2] and not r[0].startswith("data/clean")]
    print(len(rows), "manifest rows;", "raw rows without URL:", missing or "none")


if __name__ == "__main__":
    main()
