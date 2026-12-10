"""r5_cc_sources2.py (T6.3-T5.2 run 2): follow-up source checks. Read-only on data/.
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_cc_sources2.py
Output: reviews/wave6/scratch/r5_cc_sources2.txt
"""
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import logging
logging.disable(logging.CRITICAL)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r5_cc_sources as base  # noqa: E402

base.OUT = os.path.join(HERE, "r5_cc_sources2.txt")
base.out_lines.clear()
say = base.say
check = base.check


def main():
    check("BCEAO chronology PDF (exits, customs union, treaty, devaluation, independence, Mauritania)",
          "data/raw/bceao/t17_bceao_chronologie_evenements_BCEAO_UMOA_ed_oct2025.pdf",
          ["29 janvier 2025", "1er janvier 2000", "10 janvier 1994", "12 janvier 1994", "Fédération du Mali",
           "20 août 1960", "20 juin 1960", "4 avril", "Alliance des Etats du Sahel", "Mauritanie", "union douanière",
           "Union douanière", "retrait", "CEDEAO"], max_hits=2)
    # ANSD May 2025 diagnostics
    p = os.path.join(base.ROOT, "data/raw/ansd/bmsce_2025_05.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"ANSD BMSCE May 2025 diagnostics: {len(pages)} pages, chars per page: {[len(x) for x in pages]}")
    for i, pg in enumerate(pages):
        t = base.norm(pg)
        for term in ["Gaz", "GNL", "naturel", "liquéfié", "liquefie", "pétrole brut", "Pétrole brut"]:
            j = t.find(term)
            if j >= 0:
                say(f"  p{i+1} [{term}]: ...{t[max(0, j-120): j+160]}...")
    check("ANSD BMSCE June 2025 (LNG line)", "data/raw/ansd/bmsce_2025_06.pdf",
          ["Gaz naturel", "GNL", "liquéfié"], max_hits=2)
    check("ANSD BMSCE Sept 2026 (LNG line)", "data/raw/ansd/bmsce_2026_09.pdf",
          ["Gaz naturel", "GNL", "liquéfié"], max_hits=2)
    # WB CPF: France independence wording and IEG p.15
    check("WB CPF FY20-24 (independence wording, p.9)", "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf",
          ["independence", "France", "coup", "democra"], max_hits=2)
    check("WB IEG CAE 2006 (independence wording)", "data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf",
          ["independence", "appreciat", "burden"], max_hits=2)
    # WIR 2026 targeted pages: print page text snippets around Senegal on pages 110-112, 137-139, 170-172, 190-192, 29-31
    p = os.path.join(base.ROOT, "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"WIR 2026 PDF: {len(pages)} pages. Targeted pages (PDF numbering):")
    for pn in (30, 111, 138, 171, 191):
        if pn - 1 < len(pages):
            t = base.norm(pages[pn - 1])
            for term in ["Senegal", "United Kingdom", "five years", "phosph", "Strategic", "least developed"]:
                j = t.find(term)
                if j >= 0:
                    say(f"  PDF p{pn} [{term}]: ...{t[max(0, j-200): j+260]}...")
    p = os.path.join(base.ROOT, "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"WIR 2019 PDF: {len(pages)} pages. Targeted pages (PDF numbering):")
    for pn in (101, 164):
        if pn - 1 < len(pages):
            t = base.norm(pages[pn - 1])
            for term in ["Senegal"]:
                start = 0
                hits = 0
                while hits < 3:
                    j = t.find(term, start)
                    if j < 0:
                        break
                    say(f"  PDF p{pn} [{term}]: ...{t[max(0, j-220): j+260]}...")
                    start = j + 1
                    hits += 1
    # WTO TPR 2017 WAEMU report: footnote 14 ECOWAS list, para 2.21-2.22 AGOA, para 3.35 rule of origin
    check("WTO TPR 2017 WAEMU report (ECOWAS member list, AGOA conditions, origin rule)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
          ["Cabo Verde", "Cape Verde", "eligib", "rule of law", "value added", "tariff heading", "accredit",
           "approved", "Yaound", "Cotonou", "Samoa", "initialled", "30 June 2014"], max_hits=2)
    check("WTO TPR 2017 Senegal annex (SEZ 2.34, Diass 2.35, EFE, exemptions table, BIT count para 2.28, PSE)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
          ["special economic zone", "Diass", "free export", "exemption", "treaties", "Emerging Senegal", "PSE",
           "oil", "constitution", "Constitution"], max_hits=2)
    # WTO PTA db AGOA date
    check("WTO PTA database page (AGOA, EBA entries)", "data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html",
          ["Growth", "Arms", "May", "2001", "Generalized", "GSP"], max_hits=3)
    check("WTO PTA all list page", "data/raw/wto/t17_wto_ptadb_all_pta_list_2026-11-07.html",
          ["African Growth", "Everything"], max_hits=2)
    # DESTA list: Mauritania row and AfCFTA row full text
    check("DESTA list of treaties (Mauritania row, AfCFTA row)", "data/raw/desta/desta_list_of_treaties_02_03.csv",
          ["Mauritania", "Continental"], width=200, max_hits=3)
    check("DESTA dyadic withdrawal (Mauritania 2000)", "data/raw/desta/desta_dyadic_withdrawal_02_03.csv",
          ["Mauritania"], width=150, max_hits=2)
    # AU status list: full text (small PDF)
    p = os.path.join(base.ROOT, "data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"AU status list PDF: {len(pages)} pages")
    for i, pg in enumerate(pages):
        t = base.norm(pg)
        j = t.find("Senegal")
        if j >= 0:
            say(f"  p{i+1}: ...{t[max(0, j-300): j+200]}...")
        if i == 0:
            say(f"  p1 head: {t[:600]}")
    # AfCFTA tracker: Senegal paragraph and the list of trading countries
    p = os.path.join(base.ROOT, "data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt")
    with open(p, encoding="utf-8", errors="replace") as fh:
        t = base.norm(fh.read())
    say("=" * 100)
    say(f"AfCFTA tracker text: {len(t)} chars")
    for term in ["Sénégal", "Senegal", "Ghana", "Nigeria", "Côte d", "Guinée", "Togo", "Bénin", "Mali", "Gambie", "Cabo", "Liberia", "Sierra", "Niger", "Burkina"]:
        start = 0
        hits = 0
        while hits < 2:
            j = t.find(term, start)
            if j < 0:
                break
            say(f"  [{term}]: ...{t[max(0, j-200): j+220]}...")
            start = j + 1
            hits += 1
    say("  FULL TEXT (first 6000 chars):")
    say("  " + t[:6000])
    # Public law full relevant text
    p = os.path.join(base.ROOT, "data/raw/us_public_law_119_103/PLAW-119publ103.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"Public Law 119-103 PDF: {len(pages)} pages")
    for i, pg in enumerate(pages[:3]):
        say(f"  p{i+1}: {base.norm(pg)[:1500]}")
    # FAOLEX law: articles with 3% and retrait
    p = os.path.join(base.ROOT, "data/raw/sez_official/faolex_sen165641.pdf")
    pages = base.pdf_pages(p)
    say("=" * 100)
    say(f"FAOLEX Law 2017-07 PDF: {len(pages)} pages, chars {[len(x) for x in pages]}")
    for i, pg in enumerate(pages):
        t = base.norm(pg)
        for term in ["3%", "3 %", "trois pour cent", "retrait", "seuil", "exportation", "marché national", "territoire douanier national"]:
            j = t.find(term)
            if j >= 0:
                say(f"  p{i+1} [{term}]: ...{t[max(0, j-220): j+260]}...")
    # Public law: full text of the AGOA section (PDF p15) and the approval line (p24)
    say("=" * 100)
    say("Public Law 119-103, PDF page 15 full text and page 24 tail:")
    if len(pages) >= 15:
        say("  P15: " + base.norm(pages[14]))
    if len(pages) >= 24:
        say("  P24 tail: " + base.norm(pages[23])[-600:])
    # CPF: language wording
    check("WB CPF FY20-24 (language wording)", "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf",
          ["language", "lingua", "spoken", "French", "Wolof"], max_hits=3)
    check("WB CPF FY20-24 (Cabo Verde sea border, footnote 6)", "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf",
          ["Verde", "maritime", "sea border"], max_hits=2, width=220)
    # WB overview: president name variants
    check("WB overview (president name variants)", "data/raw/worldbank/T1.6/wb_senegal_country_overview.html",
          ["Faye", "Diomaye", "President", "Political Situation", "Verde"], max_hits=2)
    # Senegal annex paragraphs 3.27, 3.28, 2.30, 3.44 and the exemptions share row
    check("WTO TPR 2017 Senegal annex (3.27 freezes, 3.28 approvals, 2.30 EFE, fiscal revenue share)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
          ["3.27.", "3.28.", "2.30.", "2.33.", "2.34.", "in % of fiscal revenue", "frozen", "suspend", "August",
           "3.44.", "4.23.", "3.31.", "3.59.", "3.15."], max_hits=1, width=260)
    # WAEMU report: peaks, origin rule, free movement, AGOA eligibility para 2.22, footnote 14
    check("WTO TPR 2017 WAEMU report (peaks, origin rule, free movement, 2.22, 3.24, 3.34, 3.35, 3.36, 2.11, 2.16)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
          ["peak", "3.35.", "3.36.", "3.24.", "3.34.", "2.22.", "2.11.", "2.12.", "2.16.", "free movement",
           "Table 3.7", "fifteen", "15 member"], max_hits=1, width=300)
    check("WTO PTA db Senegal page (EU GSP row)", "data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html",
          ["European Union", "Generalized System of Preferences - European"], max_hits=2, width=200)
    # MDRI 2005
    check("WB PER 2012 (MDRI / IADM 2005)", "data/raw/worldbank/T1.6/wb_per_2012_fr.pdf",
          ["IADM", "multilat", "2005", "PPTE"], max_hits=1)
    check("WB IEG 2006 (MDRI)", "data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf",
          ["MDRI", "Multilateral Debt Relief", "HIPC"], max_hits=1)
    # TI CPI methodology on ranks
    check("TI CPI methodology (ranks warning)", "data/raw/ti_cpi/methodology/how-cpi-scores-are-calculated.html",
          ["rank", "2012"], max_hits=2)
    # Eora exclusions, EHCVM
    check("UNCTAD-Eora GVC page (Benin, Burkina Faso, Guinea)", "data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html",
          ["Benin", "Burkina", "Guinea"], max_hits=1)
    check("PIP microdata catalog EHCVM 2018", "data/raw/pip/microdata_catalog/microdata_catalog_4297_SEN_2018_EHCVM.html",
          ["EHCVM", "UEMOA", "WAEMU", "harmoni"], max_hits=1)
    # WIR 2026 p191 context before "Investment Code"
    p = os.path.join(base.ROOT, "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf")
    pg = base.pdf_pages(p)
    if len(pg) >= 191:
        t = base.norm(pg[190])
        j = t.find("Investment Code")
        say("=" * 100)
        say("WIR 2026 PDF p191 around 'Investment Code': ..." + t[max(0, j - 400): j + 200] + "...")
    # Her gravity slides: the class benchmarks quoted on the gravity page
    slides = ("/Users/caydenkhullar/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/"
              "EC391 - International Trade/materials/Class Material- Lecture notes and readings/"
              "7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf")
    say("=" * 100)
    say("Ramondo gravity slides (read-only): benchmarks -1.12, -1.46, 0.98, 1.00, Feyrer -0.46")
    if os.path.exists(slides):
        sp = base.pdf_pages(slides)
        say(f"  {len(sp)} slides")
        for i, s in enumerate(sp):
            t = base.norm(s)
            for term in ["1.12", "1.46", "0.98", "1.00", "0.46", "Feyrer", "Suez"]:
                j = t.find(term)
                if j >= 0:
                    say(f"  slide {i+1} [{term}]: ...{t[max(0, j-150): j+150]}...")
    else:
        say("  !! slides file not found at the expected path")
    with open(base.OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(base.out_lines) + "\n")
    print(f"wrote {base.OUT} ({len(base.out_lines)} lines)")


if __name__ == "__main__":
    main()
