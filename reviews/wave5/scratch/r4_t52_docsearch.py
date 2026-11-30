"""T5.2-r4: open the saved copies of the sources behind the site's dated, legal and
institutional claims and print the exact words around each fact.

Run from the repo root:  .venv/bin/python -I reviews/wave5/scratch/r4_t52_docsearch.py
Writes only under reviews/wave5/scratch/r4_t52_doc/:
  <key>.txt            cached plain text of each source (PDF via pypdf, HTML tags stripped)
  <key>.hits.md        matches with context for that source
  _index.md            one line per (source, pattern): number of matches (0 = check by hand)
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "reviews" / "wave5" / "scratch" / "r4_t52_doc"
OUT.mkdir(exist_ok=True)

try:
    from pypdf import PdfReader
except Exception:  # pragma: no cover
    PdfReader = None

FILES = {
    "tpr_sen": RAW / "wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
    "tpr_waemu": RAW / "wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
    "rta_waemu": RAW / "wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf",
    "bceao_bop24": RAW / "bceao/BCEAO_BOP_PEG_2024_Senegal.pdf",
    "bceao_chrono": RAW / "bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
    "bceao_rpm_2026_03": RAW / "bceao/T1.6/bceao_rpm_2026_03.pdf",
    "bceao_hist": RAW / "bceao/t18_bceao_histoire-du-franc-cfa.html",
    "bceao_umoa": RAW / "bceao/t17_bceao_presentation-de-lumoa_2026-11-07.html",
    "imf_cr1928": RAW / "imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf",
    "imf_cr23250": RAW / "imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf",
    "imf_pr25282": RAW / "imf/press/pr25282_2025-08-26_staff-visit-senegal.html",
    "imf_pr26282": RAW / "imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt",
    "imf_pr0478": RAW / "imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html",
    "wb_cpf": RAW / "worldbank/T1.6/wb_cpf_fy20_24.pdf",
    "wb_ieg2006": RAW / "worldbank/T1.6/wb_ieg_cae_2006.pdf",
    "wb_sal1980": RAW / "worldbank/T1.6/wb_sal1_news_release_1980.pdf",
    "wb_hipc2004": RAW / "worldbank/T1.6/wb_hipc_completion_point_2004.pdf",
    "wb_oed1989": RAW / "worldbank/T1.6/wb_ieg_senegal_1960_87.pdf",
    "wb_mpo_apr2026": RAW / "worldbank/docs/WB_MPO_Senegal_April2026.pdf",
    "wb_overview": RAW / "worldbank/T1.6/wb_senegal_country_overview.html",
    "wb_db_statement": RAW / "doing_business/wb_statement_2021-09-16/world-bank-group-to-discontinue-doing-business-report.html",
    "wto_member": RAW / "wto/T1.6/wto_senegal_member_page.htm",
    "wto_ldc": RAW / "wto/t17_wto_ldc_members_page_2026-11-07.html",
    "wto_pta_sen": RAW / "wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html",
    "wto_tpr2003": RAW / "wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc",
    "fr_19191": RAW / "us_gov_agoa/federal_register_2026-19191.pdf",
    "fr_08347": RAW / "us_gov_agoa/federal_register_2026-08347.pdf",
    "ecowas_press": RAW / "ecowas/2025-01-29_press_statement_withdrawal_en.txt",
    "ecowas_69_key": RAW / "ecowas/2026-07-19_key_decisions_69th_summit.txt",
    "ecowas_69_final": RAW / "ecowas/2026-07-20_final_communique_69th_summit.txt",
    "afcfta_status": RAW / "afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt",
    "au_afcfta": RAW / "african_union/au_treaty_agreement-establishing-african-continental-free-trade-area.html",
    "au_invest": RAW / "african_union/au_treaty_protocol-agreement-establishing-african-continental-free-trade-area-investment.html",
    "afcfta_sez1": RAW / "sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p1.txt",
    "afcfta_sez2": RAW / "sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p2.txt",
    "faolex_06": RAW / "sez_official/faolex_sen165640.pdf",
    "faolex_07": RAW / "sez_official/faolex_sen165641.pdf",
    "wir2026": RAW / "unctad_wir/t17_unctad_wir2026_en.pdf",
    "wir2019": RAW / "unctad_wir/t17_unctad_wir2019_en.pdf",
    "sn_tariff": RAW / "wto_tariff_profiles/SN_e.pdf",
    "wgi_method": RAW / "wgi/methodology_2025/The_Worldwide_Governance_Indicators_2025_Methodology_Revision.pdf",
    "cpi_method": RAW / "ti_cpi/methodology/how-cpi-scores-are-calculated.html",
    "pip_ehcvm": RAW / "pip/microdata_catalog/microdata_catalog_4297_SEN_2018_EHCVM.html",
    "bceao_bulletin_sep26": RAW / "bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf",
}

# (source key, label of the site claim, regex pattern)
SEARCHES = [
    ("tpr_sen", "constitution of January 2001 / PM", r"January 2001|Constitution of|Prime Minister"),
    ("tpr_sen", "CFA 655.957 / BCEAO Dakar", r"655\.957|655,957|headquarter"),
    ("tpr_sen", "ECOWAS CET since 1 Jan 2015", r"1 January 2015|common external tariff.{0,80}2015|CET.{0,60}2015"),
    ("tpr_sen", "no import licensing regime (3.26) / approval list (3.28)", r"licensing regime|does not have an import licen|gold.{0,40}arms|arms.{0,60}gold"),
    ("tpr_sen", "onion and potato freezes", r"onion|potato"),
    ("tpr_sen", "poultry ban 2005", r"poultry"),
    ("tpr_sen", "free export enterprise 15% vs 30%, 80% exports, expired Dec 2016", r"free export|EFE|80 per cent|80%|December 2016"),
    ("tpr_sen", "Diass zone May 2017, CFAF 100 million, 150 jobs, 60%", r"Diass|100 million|150 (direct )?jobs|60 per cent|60%"),
    ("tpr_sen", "Law 2017-06 January 2017, 25 years, 15%", r"2017-06|2017-07|25 years|Special Economic Zone"),
    ("tpr_sen", "2007 special integrated zone, Blaise Diagne, toll", r"Blaise Diagne|integrated|toll"),
    ("tpr_sen", "tax exemptions 122.1 / 64.0 / 4.8% / 41.0 Mining Code", r"122\.1|64\.0|4\.8 per cent|4\.8%|41\.0"),
    ("tpr_sen", "APIX approvals (2.30) / main tools for promoting exports (3.42)", r"APIX|main tools for promoting exports"),
    ("tpr_sen", "groundnut export duty Jan 2017 CFAF 15 / 40 per kg", r"groundnut|CFAF 15|CFAF 40|15 per kg|40 per kg"),
    ("tpr_sen", "scrap metal export ban May 2013", r"scrap|ferrous"),
    ("tpr_sen", "2016 Mining Code royalty 5% / 1.5%, free 10% stake, up to 25%", r"Mining Code|royalt|phosphoric acid.{0,80}1\.5|free (of charge )?10|10 per cent.{0,80}free|25 per cent"),
    ("tpr_sen", "Petroleum Code Jan 2019 (should not be in a 2017 review)", r"Petroleum Code|petroleum code|local content"),
    ("tpr_sen", "115 tariff lines above binding / 30% ceiling / renegotiate 2015", r"115 (tariff )?lines|bound at 30|30 per cent|renegotiat|Article XXVIII"),
    ("tpr_sen", "2015 Maritime Fisheries Code, observer, monofilament", r"Maritime Fisheries Code|observer|monofilament"),
    ("tpr_sen", "price-trigger import tax milk sugar wheat flour / safeguard", r"trigger|conjunctural|safeguard|wheat flour"),
    ("tpr_sen", "area 196,712 km2", r"196[ ,.]?712|196,710"),
    ("tpr_sen", "most SPS measures not notified to WTO", r"not been notified|notified to the WTO|notification"),
    ("tpr_sen", "28 BITs signed 16 in force", r"28 (bilateral )?(investment )?(treat|agreement)|16 (of which|are|have entered|in force)|investment (promotion and )?protection agreements"),
    ("tpr_waemu", "footnote 14 list of 15 ECOWAS members / Mauritania", r"Benin, Burkina Faso|Cabo Verde|Mauritania"),
    ("tpr_waemu", "AGOA and EBA conditions (2.21-2.22)", r"AGOA|Everything but Arms|Everything But Arms|rule of law|workers"),
    ("tpr_waemu", "WAEMU Treaty dated 11 January 1994 (2.8)", r"11 January 1994|10 January 1994"),
    ("tpr_waemu", "rules of origin 30% / four-digit heading (3.35)", r"30 per cent|30%|tariff heading|ex-factory|ex factory"),
    ("tpr_waemu", "goods do not move freely, informal taxes, checkpoints", r"checkpoint|roadblock|informal (taxes|levies|charges)|free movement of goods"),
    ("tpr_waemu", "customs union 1 Jan 2000, CET since 1 Jan 2015", r"1 January 2000|1 January 2015"),
    ("tpr_waemu", "ECOWAS free movement protocol 8 April 1980 / single currency 2020", r"8 April 1980|1980|single currency|2020"),
    ("tpr_waemu", "ECOWAS revised treaty 24 July 1993 / 23 August 1995", r"24 July 1993|1993|23 August 1995"),
    ("tpr_waemu", "West Africa EPA initialled 30 June 2014 / Cotonou end 2007", r"30 June 2014|initial|Cotonou|31 December 2007"),
    ("rta_waemu", "40% value added, Council of Ministers may change", r"40 per cent|40%|Council of Ministers"),
    ("rta_waemu", "dates 10 Jan 1994, 1 Aug 1994, 1 Jan 2000", r"10 January 1994|1 August 1994|1 January 2000"),
    ("bceao_bop24", "First oil 11 June 2024 Sangomar", r"11 juin|First Oil|Sangomar"),
    ("bceao_bop24", "first GTA well 31 Dec 2024", r"31 d[ée]cembre|Tortue|GTA"),
    ("bceao_bop24", "Woodside MODEC Subsea7 775 bn", r"Woodside|MODEC|Subsea|775"),
    ("bceao_bop24", "Box 3 local spending 864 bn, local content law 2019", r"864|contenu local|loi.{0,40}2019"),
    ("bceao_bop24", "crude by volume China 65.0 Italy 16.2 Netherlands 9.0 Spain 8.3", r"65,0|16,2|Italie|Pays-Bas|Espagne"),
    ("bceao_bop24", "Boto mine, GTA, national digital strategy", r"Boto|num[ée]rique|digital"),
    ("bceao_bop24", "repayment of Sangomar debt began 2024", r"rembourse|remboursement"),
    ("bceao_bop24", "debt inflows 1,694.6 vs net FDI 1,963.1", r"1 ?694,6|1 ?963,1"),
    ("bceao_bop24", "sector shares hydrocarbons 24.0 telecoms 20.9 mining 17.6 industry 13.1 construction 9.4 energy 7.4", r"24,0|20,9|17,6|13,1|9,4 ?%|7,4"),
    ("bceao_bop24", "primary income balance -3.7 / -5.5 % of GDP", r"revenu primaire|revenus primaires"),
    ("bceao_bop24", "groundnut seed export restriction Q4 2024, shift to crude oil", r"arachide|graines"),
    ("bceao_chrono", "WAEMU treaty signed 10 Jan 1994 Dakar", r"10 janvier 1994"),
    ("bceao_chrono", "devaluation 12 Jan 1994 50%", r"12 janvier 1994|d[ée]valuation"),
    ("bceao_chrono", "euro peg 1 Jan 1999 655.957", r"1er janvier 1999|655,957"),
    ("bceao_chrono", "exit of BFA MLI NER 29 Jan 2025", r"29 janvier 2025|retrait"),
    ("bceao_chrono", "customs union 1 Jan 2000 / treaty in force 1 Aug 1994", r"1er janvier 2000|1er ao[uû]t 1994|union douani"),
    ("bceao_chrono", "AES created 16 Sep 2023 / Guinea-Bissau joined WAEMU 2 May 1997", r"16 septembre 2023|Alliance des [EÉ]tats du Sahel|2 mai 1997"),
    ("bceao_hist", "655.957 since 1 Jan 1999 / 1994 devaluation", r"655,957|655\.957|1er janvier 1999|1999|12 janvier 1994|50 ?%"),
    ("bceao_umoa", "8 member states list", r"huit|8 [EÉ]tats|Bénin|Togo"),
    ("bceao_rpm_2026_03", "first LNG shipment 2025", r"GNL|gaz naturel liqu|cargaison"),
    ("imf_cr1928", "SNE discovered 2014, GTA 2016 shared with Mauritania", r"2014|SNE|Tortue|Mauritania"),
    ("imf_cr1928", "production expected 2022", r"2022"),
    ("imf_cr1928", "owners: Cairn 40 Woodside 35 FAR 15 Petrosen 10, Kosmos 30 BP 60", r"Cairn|Woodside|FAR|Petrosen|Kosmos|BP "),
    ("imf_cr1928", "revenue 0.5% 2022, 0.9% 2023, 1.5% avg 25 years, 3% peak 2030, 1.6% 2024-2040", r"0\.5 percent|0\.9 percent|1\.5 percent|25 years|2030|1\.6 percent|peak"),
    ("imf_cr23250", "intergenerational fund at least 10 percent", r"intergenerational|at least 10 percent|stabilization fund"),
    ("imf_pr25282", "74.4 to 111.0, 118.8 end-2024, reconciliation audit firm", r"74\.4|111\.0|118\.8|reconciliation|audit"),
    ("imf_pr26282", "non-hydrocarbon growth 4.7 percent Q1 2026", r"4\.7|non-hydrocarbon|first quarter"),
    ("imf_pr0478", "HIPC completion point April 2004", r"completion point|April 2004"),
    ("wb_cpf", "location westernmost, Sahel, gateway, close to markets", r"westernmost|Sahel|gateway|North American"),
    ("wb_cpf", "French official, Wolof", r"Wolof|official language"),
    ("wb_cpf", "never a military coup, multi-party since 1976", r"military coup|coup|1976|multi-?party"),
    ("wb_cpf", "Plan Senegal Emergent 2014, upper-middle-income by 2035", r"Emergent|2035|upper-middle"),
    ("wb_cpf", "473 million barrels", r"473|barrels"),
    ("wb_cpf", "Dakar-Bamako corridor", r"Bamako|corridor"),
    ("wb_cpf", "independence from France 1960", r"independence"),
    ("wb_cpf", "quarter of population in Dakar region, 0.3% of territory", r"0\.3|quarter of"),
    ("wb_cpf", "borders list, Gambia enclave, Cabo Verde", r"enclave|Cabo Verde|Gambia River|Mauritania"),
    ("wb_cpf", "page 9 independence quote", r"independence from France"),
    ("wb_ieg2006", "1994 devaluation causes: terms of trade, French franc appreciation, could not devalue alone", r"terms of trade|French franc|appreciat|parity|50 percent|January 1994"),
    ("wb_ieg2006", "independence 1960 (p.15)", r"independence from France"),
    ("wb_sal1980", "SAL approved 18 Dec 1980, first West African", r"December 18|18 December|first|West Africa"),
    ("wb_hipc2004", "HIPC completion point 2004", r"completion point|April 2004|2004"),
    ("wb_oed1989", "first structural adjustment loan 1980", r"structural adjustment|1980"),
    ("wb_mpo_apr2026", "already at capacity / eases from 2025 peak / 2.2% 2026 / CA 6.2% 2026", r"at capacity|2025 peak|6\.2|2\.2 percent"),
    ("wb_mpo_apr2026", "debt 111.0 / 122.7 / 118.9, CA -12.5 / -5.5, Court of Auditors 99.7 / 12.3", r"111\.0|122\.7|118\.9|12\.5|5\.5|99\.7|12\.3|Court of Auditors|audit"),
    ("wb_overview", "President Faye", r"Faye|President"),
    ("wb_overview", "Dakar region quarter of population 0.3% of territory", r"0\.3|quarter|Dakar region"),
    ("wb_overview", "borders / westernmost / population 18,032,473", r"Mauritania|Cabo Verde|westernmost|18[,.]032[,.]473|million"),
    ("wb_db_statement", "16 Sept 2021 discontinue, quote on irregularities", r"September 16, 2021|discontinu|reported internally in June 2020"),
    ("wto_member", "WTO member 1 Jan 1995, GATT 27 Sep 1963", r"1 January 1995|27 September 1963"),
    ("wto_ldc", "Senegal on LDC list", r"Senegal"),
    ("wto_pta_sen", "AGOA 18 May 2000, EBA no end date, Senegal beneficiary", r"AGOA|African Growth|18 May 2000|Everything|EBA|end date|Senegal"),
    ("wto_tpr2003", "700 km coast, EEZ 180,000 km2, borders", r"700 km|180[ ,]?000|Mauritania|Gambia|Cabo Verde|Cape Verde"),
    ("fr_19191", "AGOA extended to 31 Dec 2028 by Public Law 119-103, Senegal designated 2026", r"119-103|December 31, 2028|2028|Senegal|2026"),
    ("fr_08347", "USTR April 2026 poultry quote", r"unjustified ban|uncooked poultry|Senegal"),
    ("ecowas_press", "goods keep ECOWAS treatment until further notice", r"until further notice|free trade|tariff|29 January 2025|January 29"),
    ("ecowas_69_key", "Senegal's president chairs ECOWAS since 19 July 2026", r"Faye|Senegal|Chair|chair"),
    ("ecowas_69_final", "bilateral trade deals risk undermining customs union", r"bilateral|undermin|customs union"),
    ("afcfta_status", "Senegal ratified 12 March 2019, schedule adopted, not in national law, not trading; Ghana and Nigeria trading", r"S[ée]n[ée]gal|12 mars 2019|12 March 2019|Ghana|Nigeria|ratif"),
    ("au_afcfta", "signed 21 March 2018, in force 30 May 2019, 54 signatories, Senegal ratification 12/03/2019", r"21 March 2018|21/03/2018|30 May 2019|30/05/2019|54|Senegal|12/03/2019|12 March 2019"),
    ("au_invest", "Investment Protocol adopted/signed 19 Feb 2023, BITs terminated within 5 years", r"19 February 2023|19/02/2023|February 2023|five years|5 years|terminat"),
    ("afcfta_sez1", "SEZ goods get preferences only if rules of origin met", r"rules of origin|preferential|special economic"),
    ("afcfta_sez2", "SEZ goods get preferences only if rules of origin met", r"rules of origin|preferential|special economic"),
    ("faolex_06", "Law 2017-06: targets agribusiness, services, IT, tourism, medical, manufacturing, 25 years", r"agro|services|touris|m[ée]dic|25 ans|15 ?%|industrie"),
    ("faolex_07", "Law 2017-07: 3% tax on domestic turnover, approval withdrawn", r"3 ?%|retrait|agr[ée]ment|60 ?%|chiffre d'affaires"),
    ("wir2026", "Senegal among 7 LDCs with new ISDS cases 2025", r"Senegal|seven LDCs|7 LDCs|least developed countr.{0,80}(arbitration|ISDS|cases)"),
    ("wir2026", "2025 Investment Code, Strategic Investment Regime, Socially Responsible", r"Strategic Investment|Socially Responsible|Investment Code"),
    ("wir2026", "financial centres and investment hubs list, UK both", r"financial centres|investment hubs|United Kingdom"),
    ("wir2019", "Senegal early export zones 1970s", r"Senegal"),
    ("sn_tariff", "12.0 simple avg, 100% bound, 30 max bound, 38.6 peaks, 15.7 agri, 11.5 non-agri, 9.2 weighted, 35 max applied", r"12\.0|100|30\.0|38\.6|15\.7|11\.5|9\.2|35"),
    ("wgi_method", "percentile ranks retired", r"percentile"),
    ("cpi_method", "scores comparable from 2012, ranks move with country count", r"2012|rank"),
    ("pip_ehcvm", "EHCVM harmonized WAEMU survey 2018", r"EHCVM|harmoni|WAEMU|UEMOA|2018"),
    ("bceao_bulletin_sep26", "WAEMU inflation 2025 average 0.0, Senegal 1.4, Sept 2026 1.0 vs 1.9", r"inflation|Sénégal|S[ée]n[ée]gal"),
]


def pdf_text(path):
    if PdfReader is None:
        return None
    try:
        reader = PdfReader(str(path))
    except Exception as e:
        return f"[pdf open failed: {e}]"
    parts = []
    for i, page in enumerate(reader.pages, 1):
        try:
            t = page.extract_text() or ""
        except Exception as e:
            t = f"[page {i} failed: {e}]"
        parts.append(f"\n[[page {i}]]\n{t}")
    return "".join(parts)


def html_text(path):
    raw = path.read_bytes().decode("utf-8", errors="replace")
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return html.unescape(raw)


def doc_text(path):
    b = path.read_bytes()
    # try utf-16 runs (Word 97 stores text as UTF-16LE in many files), then latin-1 printable runs
    t16 = b.decode("utf-16le", errors="ignore")
    t8 = b.decode("latin-1", errors="ignore")
    runs16 = re.findall(r"[\x20-\x7e -ɏ]{6,}", t16)
    runs8 = re.findall(r"[\x20-\x7e -ÿ]{6,}", t8)
    return "\n".join(runs16) + "\n=====latin1=====\n" + "\n".join(runs8)


def load(key):
    cache = OUT / f"{key}.txt"
    if cache.exists():
        return cache.read_text()
    path = FILES[key]
    if not path.exists():
        txt = f"[missing file: {path}]"
    elif path.suffix.lower() == ".pdf":
        txt = pdf_text(path) or "[no pdf library]"
    elif path.suffix.lower() in (".html", ".htm"):
        txt = html_text(path)
    elif path.suffix.lower() == ".doc":
        txt = doc_text(path)
    else:
        txt = path.read_bytes().decode("utf-8", errors="replace")
    cache.write_text(txt)
    return txt


WS = re.compile(r"\s+")


def ctx(text, m, width=260):
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    s = WS.sub(" ", text[a:b])
    # page marker
    pg = text.rfind("[[page ", 0, m.start())
    page = ""
    if pg >= 0:
        pm = re.match(r"\[\[page (\d+)\]\]", text[pg:pg + 20])
        if pm:
            page = f" (pdf page {pm.group(1)})"
    return f"...{s}...{page}"


only = set(sys.argv[1:])
index = ["# docsearch index: source | claim | matches", ""]
hits_by_key = {}
for key, label, pat in SEARCHES:
    if only and key not in only:
        continue
    text = load(key)
    rx = re.compile(pat, re.I)
    ms = list(rx.finditer(text))
    index.append(f"- {key} | {label} | {len(ms)}")
    L = hits_by_key.setdefault(key, [f"# {key}: {FILES[key].relative_to(ROOT)}", f"chars: {len(text)}", ""])
    L.append(f"## {label}  (pattern: {pat})  matches: {len(ms)}")
    shown = 0
    last_end = -10_000
    for m in ms:
        if m.start() - last_end < 400:  # skip clustered repeats
            continue
        L.append(f"- {ctx(text, m)}")
        last_end = m.end()
        shown += 1
        if shown >= 6:
            break
    L.append("")
for key, L in hits_by_key.items():
    (OUT / f"{key}.hits.md").write_text("\n".join(L))
(OUT / "_index.md").write_text("\n".join(index) + "\n")
print("\n".join(index))
