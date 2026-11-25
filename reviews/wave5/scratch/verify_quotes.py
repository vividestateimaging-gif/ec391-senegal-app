"""Open the saved copies of cited sources and search for the exact words the site relies on.
Read-only on data/raw. Caches extracted text under reviews/wave5/scratch/text_cache/.
Run: .venv/bin/python -I reviews/wave5/scratch/verify_quotes.py
"""
import os, re, sys, html, unicodedata

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
RAW = os.path.join(ROOT, "data/raw")
CACHE = os.path.join(ROOT, "reviews/wave5/scratch/text_cache")
os.makedirs(CACHE, exist_ok=True)


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("­", "")
    s = re.sub(r"[‐-―]", "-", s)
    return re.sub(r"\s+", " ", s)


def extract(path):
    key = re.sub(r"[^A-Za-z0-9]+", "_", os.path.relpath(path, RAW)) + ".txt"
    cp = os.path.join(CACHE, key)
    if os.path.exists(cp):
        return open(cp, encoding="utf-8").read()
    if not os.path.exists(path):
        return None
    text = ""
    if path.lower().endswith(".pdf"):
        try:
            from pypdf import PdfReader
            r = PdfReader(path)
            parts = []
            for i, p in enumerate(r.pages):
                try:
                    parts.append(f"\n[[page {i+1}]]\n" + (p.extract_text() or ""))
                except Exception as e:
                    parts.append(f"\n[[page {i+1} error {e}]]\n")
            text = "".join(parts)
        except Exception as e:
            text = f"EXTRACT ERROR {e}"
    elif path.lower().endswith((".html", ".htm")):
        raw = open(path, encoding="utf-8", errors="replace").read()
        raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
        text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    else:
        text = open(path, encoding="utf-8", errors="replace").read()
    text = norm(text)
    open(cp, "w", encoding="utf-8").write(text)
    return text


CHECKS = [
    ("BCEAO chronology (Oct 2025)", "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
     ["dévalué de 50%", "Signature à Dakar du Traité", "Entrée en vigueur de l'Union Douanière", "Fédération du Mali",
      "4 avril", "20 juin", "20 août", "Alliance des États du Sahel", "29 janvier 2025", "retrait", "producteur de pétrole",
      "Guinée-Bissau", "2 mai 1997", "1er janvier 1999", "655,957", "1er août 1994"]),
    ("BCEAO BOP 2024 Senegal", "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf",
     ["First Oil de Sangomar", "11 juin", "Grand Tortue Ahmeyim (GTA, 31 décembre)", "31 décembre", "Loi n°2019-04",
      "775 milliards", "864", "Woodside, MODEC et Subsea7", "65,0%", "Boto", "numérique", "16,4 millions de barils",
      "graines d'arachide", "6,1%", "remboursement", "Sangomar", "huile brute d'arachide", "Fonds de stabilisation", "intergénérationnel", "10%"]),
    ("BCEAO Histoire du franc CFA", "bceao/T1.6/bceao_histoire_du_franc_cfa.html",
     ["1er janvier 1999", "655,957", "12 janvier 1994", "1 FCFA = 0,01 FF", "50%", "Dakar"]),
    ("BCEAO UMOA presentation", "bceao/bceao_presentation_umoa.html",
     ["le Bénin, le Burkina", "Dakar", "siège", "huit", "8"]),
    ("WTO TPR 2017 Senegal annex (s362-07)", "wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf",
     ["January 2001", "Constitution", "Prime Minister", "import licensing", "28 bilateral", "16 of which", "115 tariff lines",
      "main tools for promoting exports", "onion", "potato", "poultry", "2005", "2017-06", "Diass", "100 million", "150 direct jobs",
      "60%", "15 per kg", "40 per kg", "scrap", "May 2013", "473 million barrels", "Emerging Senegal Plan", "2035", "10%", "25%",
      "monofilament", "observer", "renegotiat", "APIX", "15%", "30%", "25 years", "agribusiness", "Blaise Diagne", "toll", "3.38", "3.26", "3.28", "3.42", "2.30", "2.34", "2.35", "4.31", "3.59", "3.19", "not yet a producer of petroleum"]),
    ("WTO TPR 2017 WAEMU main report (s362-00)", "wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
     ["1 January 2015", "single currency", "2020", "11 January 1994", "40%", "30%", "checkpoints", "Everything But Arms", "AGOA",
      "rule of law", "workers' rights", "2.21", "2.22", "2.8", "3.40", "2.16", "2.11", "2.12", "common external tariff", "CET"]),
    ("WTO RTA factual presentation WAEMU", "wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf",
     ["at least 40% of the ex-factory price", "40%", "30%", "ex-factory", "value added", "1 August 1994", "1 January 2000", "10 January 1994"]),
    ("WTO Senegal member page", "wto_docs/wto_member_information_senegal.html",
     ["1 January 1995", "27 September 1963"]),
    ("WTO LDC page", "wto/t17_wto_ldc_members_page_2026-11-07.html", ["Senegal"]),
    ("WTO PTA db Senegal beneficiary", "wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html",
     ["Everything But Arms", "African Growth and Opportunity Act", "18 May 2000", "18/05/2000", "AGOA"]),
    ("World Bank CPF FY20-24", "worldbank/T1.6/wb_cpf_fy20_24.pdf",
     ["multi-party democracy since 1976", "1976", "military coup", "Wolof", "independence from France in 1960", "gateway",
      "landlocked", "Dakar-Bamako", "Bamako", "Grand Tortue", "straddling the maritime border", "off-shore oil and gas discoveries",
      "European and North American markets", "tropical", "Gambia"]),
    ("World Bank Senegal overview page", "worldbank/T1.6/wb_senegal_country_overview.html",
     ["Bassirou Diomaye", "Dakar region", "0.3", "quarter", "18,032,473", "Mauritania", "Cabo Verde", "Gambia", "westernmost", "Sahel", "elected on March 24, 2024"]),
    ("World Bank PID P510613 (Apr 2025)", "worldbank/T1.6/wb_pid_p510613_2025_04.pdf",
     ["12.3 percent", "99.7 percent", "February", "Court of Auditors", "Court of Accounts", "2019"]),
    ("World Bank MPO April 2026 SSA", "worldbank/T1.6/wb_mpo_ssa_2026_04.pdf",
     ["already at capacity, eases from its 2025 peak", "already at capacity"]),
    ("World Bank MPO Senegal April 2026 (2-page)", "worldbank/docs/WB_MPO_Senegal_April2026.pdf",
     ["already at capacity, eases from its 2025 peak", "118.9", "118.2", "5.5", "6.2", "2.2", "12.5", "122.7", "111.0"]),
    ("World Bank MPO April 2025 SSA", "worldbank/T1.6/wb_mpo_ssa_2025_04.pdf",
     ["12th February", "Court of Auditors", "99.7 percent"]),
    ("World Bank SAL news release 1980", "worldbank/T1.6/wb_sal1_news_release_1980.pdf",
     ["first time that the World Bank has provided this type of assistance to a West African nation", "December 18", "December 22", "approved", "bad crop", "oil price"]),
    ("World Bank IEG CAE 2006", "worldbank/T1.6/wb_ieg_cae_2006.pdf",
     ["1FF = 50CFAF", "completion point", "terms of trade", "French franc appreciated", "could not devalue", "spending cuts", "independence from France in 1960"]),
    ("HIPC completion point document 2004", "worldbank/T1.6/wb_hipc_completion_point_2004.pdf",
     ["March 26, 2004", "completion point", "April", "Executive Boards", "June 2000"]),
    ("World Bank PER 2012 (French)", "worldbank/T1.6/wb_per_2012_fr.pdf", ["PPTE (2004) et IADM (2005)", "IADM"]),
    ("World Bank SEU June 2024", "worldbank/T1.6/wb_seu_2024_06.pdf", ["GTA field, poised to commence production in 2025", "2025"]),
    ("BCEAO RPM March 2026", "bceao/T1.6/bceao_rpm_2026_03.pdf", ["gaz naturel liquéfié", "démarrage des expéditions", "Sénégal"]),
    ("IMF PR 25/282 (Aug 2025)", "imf/press/pr25282_2025-08-26_staff-visit-senegal.html",
     ["74.4 percent to 111.0 percent", "118.8", "February 12, 2025", "audit", "reconciliation", "end-2023", "end-2024"]),
    ("IMF PR 26/282 (Sep 2026)", "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.html",
     ["6.7 percent", "2.2 percent", "4.7 percent", "US$2.2 billion", "36-month", "first quarter of 2026"]),
    ("IMF PR 26/216 (Jun 2026)", "imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html",
     ["13.4 percent of GDP in 2024 to 6.4 percent", "6.4 percent"]),
    ("IMF CR 19/28 Selected Issues", "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf",
     ["SNE", "In 2014, substantial oil discoveries", "Greater Tortue", "2016", "production is expected to start in 2022",
      "Cairn Energy PLC (40%)", "Woodside (35%)", "FAR (15%)", "Petrosen (10%)", "Kosmos (30%)", "BP (60%)", "0.5", "1.6 percent of GDP", "1.6", "shared between Senegal and Mauritania"]),
    ("IMF CR 23/250 (Jul 2023)", "imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf",
     ["intergenerational", "10 percent", "stabilization fund", "In 2022, the law on the management of hydrocarbons", "Annex IV"]),
    ("IMF CR 23/435 (Dec 2023)", "imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf",
     ["Oil production is expected to be delayed in the Sangomar field", "second half of 2024"]),
    ("IMF PR 24/226 (Jun 2024)", "imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html", ["June 26, 2023"]),
    ("ECOWAS press statement 29 Jan 2025", "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf",
     ["29th January 2025", "ETLS", "Trade Liberalization Scheme", "until further notice"]),
    ("ECOWAS press statement 29 Jan 2025 (txt)", "ecowas/2025-01-29_press_statement_withdrawal_en.txt",
     ["29th January 2025", "ETLS", "until further notice"]),
    ("ECOWAS key decisions 19 Jul 2026", "ecowas/2026-07-19_key_decisions_69th_summit.txt",
     ["CHAIRMANSHIP", "Senegal", "Faye", "19 July 2026"]),
    ("ECOWAS final communique 20 Jul 2026", "ecowas/Final-Communique_-ENG.pdf",
     ["undermining the ECOWAS Customs Union", "bilateral", "Guinea-Bissau", "6 December 2026", "6th December"]),
    ("ECOWAS final communique 20 Jul 2026 (txt)", "ecowas/2026-07-20_final_communique_69th_summit.txt",
     ["undermining", "bilateral", "Customs Union"]),
    ("ECOWAS Guinea-Bissau communique 27 Nov 2025", "ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf",
     ["suspend Guinea-Bissau from all ECOWAS decision-making bodies", "27", "November 2025"]),
    ("ECOWAS Guinea-Bissau communique 27 Nov 2025 (txt)", "ecowas/2025-11-27_final_communique_extraordinary_summit_guinea_bissau.txt",
     ["suspend", "decision-making"]),
    ("AU AfCFTA status list", "african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf",
     ["30th MAY 2019", "Senegal", "12/03/2019", "02/04/2019", "21/03/2018", "54"]),
    ("AfCFTA Secretariat tariff offers Sep 2026", "afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt",
     ["Sénégal", "pas encore domestiquées", "Ghana", "Nigeria", "notifié", "Gambie", "Sierra Leone"]),
    ("Federal Register 2026-19191 (AGOA to 2028)", "us_gov_agoa/federal_register_2026-19191.pdf",
     ["December 31, 2028", "119-103", "Public Law"]),
    ("Federal Register 2026-13177 (2026 designations)", "us_gov_agoa/federal_register_2026-13177.pdf", ["Senegal", "2026"]),
    ("Federal Register 2026-08347 (USTR poultry)", "us_gov_agoa/federal_register_2026-08347.pdf",
     ["unjustified ban on U.S. exports of uncooked poultry", "Senegal"]),
    ("FAOLEX Loi 2017-07", "sez_official/faolex_sen165641.pdf",
     ["taux de 15%", "taxe supplémentaire de 3%", "retrait", "agrément", "exportation", "2017-07", "25 ans"]),
    ("FAOLEX Loi 2017-06", "sez_official/faolex_sen165640.pdf", ["2017-06", "06 janvier 2017", "zones économiques spéciales"]),
    ("AfCFTA SEZ regulation (ocr p3)", "sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt",
     ["Goods produced in Special Economic Arrangements or Zones shall be treated as", "rules of origin", "originating"]),
    ("UNCTAD WIR 2019", "unctad_wir/t17_unctad_wir2019_en.pdf",
     ["Senegal", "petroleum code", "Petroleum Code", "national interests", "local content", "export processing zones", "Mauritius", "regional investment hub", "Cyprus", "conduit"]),
    ("UNCTAD WIR 2026", "unctad_wir/t17_unctad_wir2026_en.pdf",
     ["Senegal", "least developed countries", "Mining Code", "phosph", "1.5 per cent", "5 per cent", "Strategic Investment", "Socially Responsible", "Investment Code", "Investment Protocol", "five years", "terminat"]),
    ("UNCTAD WIR 2026 ch1", "unctad_wir/wir2026_ch01_en.pdf",
     ["United Kingdom", "hub", "conduit", "Switzerland", "Ireland", "financial centres"]),
    ("UNCTAD IIA navigator BITs", "unctad_iia/senegal_iia_navigator_bits.csv", ["Morocco", "Canada", "In force", "Signed"]),
    ("UNCTAD IIA navigator TIPs", "unctad_iia/tips/senegal_iia_navigator_tips.csv", ["In force", "Signed"]),
    ("WTO TPR 2003 Senegal ch1 (doc)", "wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc", ["700 km", "180,000", "Cabo Verde", "Cape Verde", "Gambia"]),
]


def ctx(text, needle, width=110):
    i = text.lower().find(norm(needle).lower())
    if i < 0:
        return None
    a, b = max(0, i - width), min(len(text), i + len(needle) + width)
    # find page marker before
    pm = text.rfind("[[page ", 0, i)
    page = text[pm:pm + 14].strip("[] ") if pm >= 0 else ""
    return f"({page}) ...{text[a:b]}..."


only = sys.argv[1:]  # optional filter on label substrings
for label, rel, needles in CHECKS:
    if only and not any(o.lower() in label.lower() for o in only):
        continue
    path = os.path.join(RAW, rel)
    print(f"\n### {label}\n    file: data/raw/{rel}")
    text = extract(path)
    if text is None:
        print("    FILE MISSING")
        continue
    print(f"    chars: {len(text)}")
    for n in needles:
        c = ctx(text, n)
        if c is None:
            print(f"  - MISSING  '{n}'")
        else:
            print(f"  - found    '{n}': {c}")
