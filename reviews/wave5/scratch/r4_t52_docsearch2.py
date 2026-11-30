"""T5.2-r4: second pass with looser patterns on the cached source texts (r4_t52_doc/<key>.txt)
and on a few extra files (BCEAO OCR annex pages, ECOWAS texts, AU status PDF, IMF CR 23/435, IMF PR 24/226,
WIR 2026 pages, BCEAO 2019-2022 reports).
Run from the repo root: .venv/bin/python -I reviews/wave5/scratch/r4_t52_docsearch2.py
Writes reviews/wave5/scratch/r4_t52_doc/_pass2.md
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "reviews" / "wave5" / "scratch" / "r4_t52_doc"

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None


def pdf_text(path):
    reader = PdfReader(str(path))
    return "".join(f"\n[[page {i}]]\n{(p.extract_text() or '')}" for i, p in enumerate(reader.pages, 1))


def load(key, path=None):
    cache = OUT / f"{key}.txt"
    if cache.exists():
        return cache.read_text()
    if path is None:
        return ""
    if path.suffix.lower() == ".pdf":
        t = pdf_text(path)
    else:
        t = path.read_bytes().decode("utf-8", errors="replace")
        if path.suffix.lower() in (".html", ".htm"):
            import html
            t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
            t = html.unescape(re.sub(r"(?s)<[^>]+>", " ", t))
    cache.write_text(t)
    return t


EXTRA = {
    "ocr_p24": RAW / "bceao/ocr_bop2024/page_24.txt",
    "ocr_p27": RAW / "bceao/ocr_bop2024/page_27.txt",
    "ocr_p28": RAW / "bceao/ocr_bop2024/page_28.txt",
    "ocr_p21": RAW / "bceao/ocr_bop2024/page_21.txt",
    "ocr_p34": RAW / "bceao/ocr_bop2024/page_34.txt",
    "au_status_pdf": RAW / "african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf",
    "imf_cr23435": RAW / "imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf",
    "imf_pr24226": RAW / "imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html",
    "bceao_bop19": RAW / "bceao/bceao_bdp_peg_senegal_2019.pdf",
    "bceao_bop20": RAW / "bceao/bceao_bdp_peg_senegal_2020.pdf",
    "bceao_bop21": RAW / "bceao/bceao_bdp_peg_senegal_2021.pdf",
    "bceao_bop22": RAW / "bceao/bceao_bdp_peg_senegal_2022.pdf",
    "bceao_uemoa24": RAW / "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2024.pdf",
    "bceao_uemoa23": RAW / "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2023.pdf",
    "wb_seu_2024_06": RAW / "worldbank/T1.6/wb_seu_2024_06.pdf",
    "wb_pid_2025": RAW / "worldbank/T1.6/wb_pid_p510613_2025_04.pdf",
    "wb_mpo_ssa_2025_04": RAW / "worldbank/T1.6/wb_mpo_ssa_2025_04.pdf",
    "wto_ldc_unctad": RAW / "unctad/T1.6/unctad_ldc_list.html",
    "ecowas_press_fr": RAW / "ecowas/2025-01-29_communique_retrait_fr.txt",
    "ecowas_withdrawal_reality": RAW / "ecowas/2025-01-30_withdrawal_now_a_reality.txt",
    "ecowas_modalities": RAW / "ecowas/2025-04-23_council_ministers_withdrawal_modalities.txt",
    "ecowas_press_pdf": RAW / "ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf",
    "ecowas_69_final_pdf": RAW / "ecowas/Final-Communique_-ENG.pdf",
}

SEARCHES = [
    ("ecowas_press_pdf", EXTRA["ecowas_press_pdf"], "ECOWAS press statement 29 Jan 2025: goods keep treatment until further notice", r"until further notice|free movement|goods|tariff|recogni[sz]e|passport|29 January|January 29"),
    ("ecowas_69_final_pdf", EXTRA["ecowas_69_final_pdf"], "69th summit communique: bilateral deals undermine customs union, Faye chair", r"bilateral|undermin|customs union|Chair|Senegal|Faye|Guinea-Bissau|suspen"),
    ("bceao_chrono", None, "ECOWAS exit 2025 (loose)", r"2025|CEDEAO.{0,120}(retrait|sortie)|Burkina.{0,80}Mali.{0,80}Niger"),
    ("bceao_chrono", None, "WAEMU treaty Dakar 1994", r"Dakar.{0,80}1994|1994.{0,250}Dakar|Trait[ée].{0,60}UEMOA|UEMOA.{0,60}Trait"),
    ("fr_19191", None, "Public Law 119-103 / 2028 / AGOA / Senegal", r"119.103|2028|Growth and Opportunity|Senegal"),
    ("wto_pta_sen", None, "EU EBA row (end date)", r"European Union.{0,250}|Everything But Arms.{0,150}|Everything but Arms.{0,150}"),
    ("bceao_rpm_2026_03", None, "Senegal gas exports 2025 (loose)", r"GTA|Tortue|gazier|exportations? de gaz|gaz.{0,100}S[ée]n[ée]gal|S[ée]n[ée]gal.{0,150}gaz|p[ée]trol.{0,100}S[ée]n[ée]gal"),
    ("bceao_chrono", None, "WAEMU treaty 10 Jan 1994 (loose)", r"janvier\s+1994|10/01/1994|Trait[ée] de l'UEMOA|UEMOA.{0,80}1994"),
    ("bceao_chrono", None, "euro peg 1999 (loose)", r"1999|euro"),
    ("bceao_chrono", None, "AES 2023 / Guinea-Bissau 1997 (loose)", r"2023|1997|Guin[ée]e-?Bissau|Sahel"),
    ("bceao_chrono", None, "treaty in force 1 Aug 1994", r"ao[uû]t\s+1994|1er ao"),
    ("bceao_chrono", None, "customs union 2000", r"2000"),
    ("ocr_p24", EXTRA["ocr_p24"], "annex FDI totals", r"1 ?694|1 ?963|dette|titres de participation|IDE"),
    ("ocr_p27", EXTRA["ocr_p27"], "annex FDI totals", r"1 ?694|1 ?963|dette|IDE"),
    ("ocr_p28", EXTRA["ocr_p28"], "annex FDI totals", r"1 ?694|1 ?963|dette|IDE"),
    ("ocr_p21", EXTRA["ocr_p21"], "annex", r"1 ?694|1 ?963|IDE|revenu"),
    ("ocr_p34", EXTRA["ocr_p34"], "annex", r"1 ?694|1 ?963|IDE|position"),
    ("au_status_pdf", EXTRA["au_status_pdf"], "Senegal row / signature / ratification dates / totals", r"Senegal|S[ée]n[ée]gal|21/03/2018|30/05/2019|30 May 2019|54|55"),
    ("imf_cr23435", EXTRA["imf_cr23435"], "production delayed", r"delay|second half of 2024|Sangomar"),
    ("imf_pr24226", EXTRA["imf_pr24226"], "Board approval 26 June 2023", r"June 26, 2023|approved"),
    ("bceao_bop19", EXTRA["bceao_bop19"], "2019 FDI words: gold and oil", r"or\b.{0,80}p[ée]trol|aurif|exploration"),
    ("bceao_bop20", EXTRA["bceao_bop20"], "2020 FDI words: oil and gas projects", r"p[ée]trol.{0,60}gaz|hydrocarbure"),
    ("bceao_bop21", EXTRA["bceao_bop21"], "2021 FDI words: oil and gas projects", r"p[ée]trol.{0,60}gaz|hydrocarbure"),
    ("bceao_bop22", EXTRA["bceao_bop22"], "2022 FDI words: hydrocarbons, banks, hotels, mining", r"banque|h[oô]tel|mini|hydrocarbure"),
    ("bceao_uemoa24", EXTRA["bceao_uemoa24"], "WAEMU stock by sector: extractives 35.7 -> 52.6, finance 16.9, manufacturing 8.6, debt 38.1 -> 49.9", r"35,7|52,6|16,9|8,6 ?%|38,1|49,9|extractiv"),
    ("bceao_uemoa23", EXTRA["bceao_uemoa23"], "Senegal share of WAEMU inflows 50.2 (2021) 48.1 (2022)", r"50,2|48,1|S[ée]n[ée]gal.{0,60}%"),
    ("wb_seu_2024_06", EXTRA["wb_seu_2024_06"], "LNG / GTA first gas 2025", r"LNG|liquefied|GTA|Tortue"),
    ("wb_pid_2025", EXTRA["wb_pid_2025"], "Court of Auditors 12 Feb 2025, 99.7, 12.3", r"Court of Auditors|February 12|12 February|99\.7|12\.3"),
    ("wb_mpo_ssa_2025_04", EXTRA["wb_mpo_ssa_2025_04"], "Court of Auditors 99.7 12.3 (Senegal pages)", r"99\.7|12\.3|Court of Auditors|Cour des Comptes"),
    ("ecowas_press_fr", EXTRA["ecowas_press_fr"], "French press statement: free movement, goods, until further notice", r"libre circulation|marchandises|jusqu|nouvel ordre|tarif"),
    ("ecowas_withdrawal_reality", EXTRA["ecowas_withdrawal_reality"], "withdrawal now a reality: goods and services treatment", r"until further notice|free movement|goods|tariff|passport"),
    ("ecowas_modalities", EXTRA["ecowas_modalities"], "withdrawal modalities: goods treatment", r"until further notice|free movement|goods|tariff|ETLS|trade"),
    ("wir2026", None, "WIR 2026 p.171 BIT termination within 5 years", r"within five years|within 5 years|terminat.{0,120}BIT|BIT.{0,120}terminat"),
    ("wir2026", None, "WIR 2026 p.138 Senegal phosphate royalty 5% / 1.5% / reference price", r"phosphat|royalt.{0,120}Senegal|Senegal.{0,200}royalt"),
    ("wir2026", None, "WIR 2026 p.191 Investment Code 2025", r"Senegal.{0,300}Investment Code|Investment Code.{0,300}Senegal"),
    ("wir2019", None, "WIR 2019 p.101 petroleum code Jan 2019 national interests local content", r"petroleum code|Petroleum Code|national interest|local content"),
    ("tpr_sen", None, "Table 3.3 exemptions / para numbers 3.44", r"3\.44|Table 3\.3|exemptions"),
    ("tpr_sen", None, "para 2.28 BITs", r"2\.28|bilateral investment"),
    ("tpr_sen", None, "para 4.31 mining stake", r"4\.31|free of charge|10%"),
    ("tpr_waemu", None, "para 2.11 2.12 2.16 single market, single currency", r"2\.11|2\.12|2\.16|single market|single currency"),
    ("tpr_waemu", None, "para 3.40 3.43 CET bands", r"3\.40|3\.43|five (tariff )?bands|35 per cent|35%"),
    ("tpr_waemu", None, "Table 3.7 international peaks", r"international peak|Table 3\.7"),
    ("wb_cpf", None, "p.9 Dakar-Bamako corridor exact", r"Dakar-Bamako|Dakar.{0,20}Bamako"),
    ("imf_cr1928", None, "pages 5 and 8 markers", r"\[\[page [5-9]\]\]"),
]

WS = re.compile(r"\s+")


def ctx(text, m, width=300):
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    pg = text.rfind("[[page ", 0, m.start())
    page = ""
    if pg >= 0:
        pm = re.match(r"\[\[page (\d+)\]\]", text[pg:pg + 20])
        if pm:
            page = f" (pdf page {pm.group(1)})"
    return "..." + WS.sub(" ", text[a:b]) + "..." + page


out = ["# docsearch pass 2", ""]
for key, path, label, pat in SEARCHES:
    text = load(key, path)
    ms = list(re.compile(pat, re.I).finditer(text))
    out.append(f"## {key} | {label} | matches {len(ms)} | chars {len(text)}")
    last = -10_000
    shown = 0
    for m in ms:
        if m.start() - last < 500:
            continue
        out.append(f"- {ctx(text, m)}")
        last = m.end()
        shown += 1
        if shown >= 5:
            break
    out.append("")
(OUT / "_pass2.md").write_text("\n".join(out))
print("\n".join(l for l in out if l.startswith("## ")))
