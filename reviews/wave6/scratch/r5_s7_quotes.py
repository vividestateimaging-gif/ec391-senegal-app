"""r5 s7 quotes: cited facts with page/paragraph numbers in s7 (and s6-rank-exclusions WIR pages), searched in the saved raw files.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s7_quotes.py"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import Log, RAW  # noqa: E402
from r5_quote import text_of  # noqa: E402

L = Log("s7_text")
SEN = os.path.join(RAW, "wto", "T1.6", "wto_tpr_s362_annex7_senegal_2017.pdf")
WAE = os.path.join(RAW, "wto", "t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf")
FP = os.path.join(RAW, "wto_docs", "WTO_RTA_factual_presentation_WAEMU.pdf")
W26 = os.path.join(RAW, "unctad_wir", "t17_unctad_wir2026_en.pdf")
W19 = os.path.join(RAW, "unctad_wir", "t17_unctad_wir2019_en.pdf")
CHR = os.path.join(RAW, "bceao", "BCEAO_Chronologie_UMOA_ed_oct_2025.pdf")
B24 = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
PTA = os.path.join(RAW, "wto", "t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html")
LDC = os.path.join(RAW, "wto", "t17_wto_ldc_members_page_2026-11-07.html")
AU = os.path.join(RAW, "african_union", "36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf")
AFS = os.path.join(RAW, "afcfta_secretariat", "etat_des_lieux_offres_tarifaires_septembre_2026.txt")
PL = os.path.join(RAW, "us_public_law_119_103", "PLAW-119publ103.pdf")
FAO = os.path.join(RAW, "sez_official", "faolex_sen165641.pdf")
SIP = os.path.join(RAW, "imf_waemu_afcfta", "imf_sip_2025_071_elibrary_fulltext.html")

_cache = {}


def doc(path):
    if path not in _cache:
        t = text_of(path).replace(" ", " ").replace(" ", " ")
        parts = re.split(r"\[\[page (\d+)\]\]", t)
        if len(parts) > 1:
            pages = {int(parts[i]): re.sub(r"\s+", " ", parts[i + 1]) for i in range(1, len(parts) - 1, 2)}
        else:
            pages = {0: re.sub(r"\s+", " ", t)}
        full = ""
        offs = []
        for p in sorted(pages):
            offs.append((len(full), p))
            full += pages[p] + " "
        _cache[path] = (pages, full, offs)
    return _cache[path]


def para_at(full, pos):
    ms = list(re.finditer(r"(?<![\d.,])(\d{1,2}\.\d{1,3})\.\s{1,3}(?=[A-Z(\"'])", full[:pos]))
    return ms[-1].group(1) if ms else None


def page_at(offs, pos):
    p = None
    for o, pg in offs:
        if o <= pos:
            p = pg
    return p


def check(where, path, pat, want=None, kind="page", note=""):
    pages, full, offs = doc(path)
    hits = list(re.finditer(pat, full, flags=re.I))
    locs = sorted({(para_at(full, m.start()) if kind == "para" else page_at(offs, m.start())) for m in hits}, key=lambda x: str(x))
    ok = bool(hits) and (want is None or any(str(w) in [str(x) for x in locs] for w in (want if isinstance(want, (list, tuple)) else [want])))
    ctx = ""
    if hits:
        m = hits[0]
        ctx = full[max(0, m.start() - 90): m.end() + 90]
    L.add(where, f"{kind} {want}" if want is not None else "stated", f"{len(hits)} hits at {kind}s {locs[:8]}: ...{ctx}...", os.path.relpath(path, os.getcwd()), ok, note)


# --- WTO TPR 2017, Senegal annex (paragraphs)
check("s7-restrictions / groundnut export duty CFAF 15/kg in shell, 40/kg shelled, from January 2017", SEN, r"CFAF\s?15[^.]{0,160}CFAF\s?40|15\s?(?:CFA|CFAF)[^.]{0,120}40", "3.38", "para")
check("s7-restrictions / onion imports frozen January-August, potato January-June", SEN, r"January to August for onions", "3.27", "para")
check("s7-restrictions / price-trigger import tax (TCI) on milk, juices, sugar, tomatoes, wheat flour", SEN, r"(TCI|conjunctural import tax)", "3.31", "para")
check("s7-restrictions / state gets free 10% stake in mining companies, up to 25% more", SEN, r"10\s?%[^.]{0,200}25\s?%|free[^.]{0,80}10\s?%", "4.31", "para")
check("s7-bound-applied note + s7-restrictions / 115 tariff lines applied above the binding; right to renegotiate in 2015", SEN, r"115 (tariff )?lines", "3.19", "para")
check("s7-restrictions / 2015 Maritime Fisheries Code: licence, observer, monofilament ban", SEN, r"monofilament", ["4.23", "4.27"], "para")
check("s7-restrictions / scrap metal export ban since May 2013", SEN, r"scrap metal[^.]{0,120}May 2013", "3.39", "para")
check("s7-restrictions / poultry import ban since 2005", SEN, r"poultry[^.]{0,200}2005|2005[^.]{0,200}poultry", "3.59", "para")
check("s7-bits-table note / WTO 2017 review: 28 BITs signed, 16 in force", SEN, r"28[^.]{0,160}16[^.]{0,60}(in force|force)", "2.28", "para")
check("s7-sez-regime / free export enterprise: firms had to export 80% of output", SEN, r"80\s?%", ["2.30", "2.25", "3.4"], "para")
check("s7-sez-regime / EFE corporate tax 15% against 30% normally", SEN, r"15\s?%[^.]{0,200}30\s?%|30\s?%[^.]{0,200}15\s?%", ["2.30", "2.25", "3.4"], "para")
check("s7-sez-regime / ZESI 2007 near Blaise Diagne airport, toll highway, weak governance", SEN, r"Blaise Diagne", "2.33", "para")
check("s7-sez-regime / tax exemptions CFAF 64.0 billion in 2013 (4.8% of fiscal revenue)", SEN, r"64\.0", "3.44", "para")
check("s7-sez-regime / exemptions peaked at 122.1 billion (2012); Mining Code 41.0 billion (Table 3.3)", SEN, r"122\.1[^\n]{0,400}|41\.0", None, "page")
check("s7-sez-regime / Law 2017-06 (January 2017): several zones, target sectors; up to 25 years, 15% tax", SEN, r"up to 25 ?ye ?ars", "2.34", "para")
check("s7-sez-regime / Diass zone May 2017: CFAF 100 million, 150 direct jobs, 60% of turnover exported", SEN, r"CFAF 100 million[^.]{0,200}150 direct jobs", "2.35", "para")
check("s7-sez-regime / Diass 60% of turnover from exports", SEN, r"60\s?%", "2.35", "para")
check("s7.md L145 / free zone and SEZ regimes 'the main tools for promoting exports in Senegal'", SEN, r"main tools for promoting exports", "3.42", "para")
check("s7.md L145 / APIX issues approvals under the Investment Code and the EFE regime", SEN, r"APIX", "2.30", "para")
check("s7.md L99 / Senegal notified it has no import licensing regime", SEN, r"import licensing", "3.26", "para")
check("s7.md L99 / approval needed to import food, medicines, gold, arms", SEN, r"(medicine|pharmaceutical)[^.]{0,300}(gold|arms)|(gold|arms)[^.]{0,300}(medicine|pharmaceutical)", "3.28", "para")
check("s7-market-access note / end-2016: 348 Senegalese firms approved, 1,478 products", SEN, r"348[^.]{0,200}1,?478", "3.15", "para")
check("s7-market-access note / zone firms import inputs duty-free", SEN, r"free of all duties and taxes levied at the customs cordon", "2.34", "para")
# --- WTO TPR 2017, WAEMU common report
check("s7-market-access note / goods inside WAEMU pay the normal duty unless they originate", WAE, r"origin", ["3.24", "3.34"], "para")
check("s7-market-access + s7-integration-stages / rule of origin: change of 4-digit heading or 30% value added", WAE, r"30\s?%", "3.35", "para")
check("s7-market-access note / goods with duty-free inputs qualify only once duties paid", WAE, r"unless the MFN duties and taxes due have been pai ?d", "3.36", "para")
check("s7-market-access note / 'considerably limit its scope'", WAE, r"considerably limit", "3.48", "para")
check("s7-cet-bands note / ECOWAS CET has 5 bands (0, 5, 10, 20, 35%)", WAE, r"35\s?%", "3.43", "para")
check("s7-cet-bands note + s7-integration-stages / CET in effect from 1 January 2015", WAE, r"1 January 2015", "3.40", "para")
check("s7-integration-stages / goods still do not move freely: informal taxes, checkpoints", WAE, r"(checkpoint|road block|roadblock|harass)", ["2.11", "2.12"], "para")
check("s7-integration-stages / single currency first targeted for 2020", WAE, r"2020", "2.16", "para")
check("s7.md L55 / EBA for LDCs; US can declare a country ineligible for AGOA", WAE, r"(AGOA|Growth and Opportunity)", ["2.21", "2.22"], "para")
check("s7.md L173 / WTO 2017 review dates the WAEMU Treaty 11 January 1994", WAE, r"11 January 1994", "2.8", "para")
check("s7-bound-applied note / applied rates above 15% are international peaks (Table 3.7 notes)", WAE, r"International tariff peaks are duties that exceed 15", 40, "page")
check("s7-agreements / Cotonou one-way EU trade preferences ended on 31 December 2007 (WTO review)", WAE, r"31 December 2007", None, "page")
import pandas as _pd  # noqa: E402
_rta = _pd.read_excel(os.path.join(RAW, "wto_rta", "WTO_RTA_AllRTAs_export_2026-11-07.xlsx"))
_rem = str(_rta[_rta["RTA Name"] == "EU - West Africa EPA"]["Remarks"].iloc[0])
L.add("s7-agreements / West Africa EPA initialled on 30 June 2014; WTO lists it as under negotiation", "30 June 2014", _rem[:200], "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx (Remarks)",
      "on 30 June 2014 it has initialled an Economic Partnership Agreement" in _rem, "the WTO TPR 2017 (WAEMU report, para 2.20) says 'In June 2014, one such EPA was signed'; the site's 'initialled' follows the WTO RTA record")
L.add("s7-agreements / CEAO signed 1973 (DESTA year, per the note's date rule)", "1973", "DESTA year 1973; BCEAO chronology (cited in the same row) dates the CEAO treaty signature to 3 June 1972, in force January 1974 (PDF p.50)",
      "desta_list_of_treaties_02_03.csv + BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "flag",
      "Traces to DESTA as the note's rule says, but the row's own BCEAO source gives a different signing year. Low stakes (historical row); a footnote or 'DESTA' label would remove the ambiguity")
check("s7-integration-stages note / WTO factual presentation: 40% value added rule; Council of Ministers may change percentages", FP, r"40\s?%", None, "page")
check("s7-integration-stages note / Council of Ministers may change these percentages", FP, r"Council of Ministers", None, "page")
# --- UNCTAD WIR 2026 / 2019 (PDF pages)
check("s7-restrictions / Senegal among 7 LDCs with new investor-state cases in 2025", W26, r"Senegal", 111, "page")
check("s7-restrictions / 2016 Mining Code: 5% royalty on raw phosphate, 1.5% on phosphoric acid; reference price since 2024", W26, r"phosph", 138, "page")
check("s7-sez-regime / 2025 New Investment Code: Strategic Investment Regime, Socially Responsible Investment regime", W26, r"Socially Responsible Investment|Strategic Investment Regime", 191, "page")
check("s7-investment-provisions note / AfCFTA Investment Protocol: BITs between parties ended within 5 years", W26, r"(five|5) years", 171, "page")
check("s6-rank-exclusions / WIR 2026 ch. I: conduit flows through major European financial centres (Switzerland, Ireland)", W26, r"conduit", 17, "page")
check("s6-rank-exclusions / WIR 2026 ch. I: United Kingdom a large market and an investment hub", W26, r"United Kingdom", 30, "page")
check("s7-sez-regime / Senegal among early African countries with export zones (1970s)", W19, r"Senegal", 164, "page")
check("s7-restrictions / January 2019 petroleum code: national interests and local content", W19, r"Senegal[^.]{0,300}(petroleum|local content)", 101, "page")
check("s6-rank-exclusions / WIR 2019 annex table 1 note a: Caribbean financial centres", W19, r"Anguilla", 230, "page")
check("s6-rank-exclusions / WIR 2019 ch. I: Netherlands, Luxembourg, Hong Kong, Singapore as investment hubs", W19, r"hub", 44, "page")
check("s6-rank-exclusions / WIR 2019 ch. I: Mauritius plays the hub role in Africa", W19, r"Mauritius", 45, "page")
check("s6-rank-exclusions / WIR 2019 ch. II: Cyprus a conduit for FDI from third countries", W19, r"Cyprus", 73, "page")
# --- BCEAO
check("s7-bloc-members etc. / Burkina Faso, Mali and Niger leave ECOWAS on 29 January 2025 (BCEAO chronology)", CHR, r"29 janvier . Le Burkina Faso, le Mali et le Niger quittent", 125, "page")
check("s7-integration-stages note / WAEMU customs union from 1 January 2000 (chronology, PDF p.86)", CHR, r"Entr.e en vigueur de l.Union Douani.re de l.UEMOA", 86, "page")
check("s7-agreements / CEAO succeeded UDEAO (BCEAO chronology)", CHR, r"UDEAO", None, "page")
check("s7-restrictions / Q4 2024 groundnut seed export restrictions shifted sales to crude groundnut oil (BCEAO 2024)", B24, r"restriction . l.exportation des graines d.arachide", 28, "page")
# --- WTO PTA database and LDC page
check("s7-agreements / WTO records AGOA from 18 May 2000; Senegal still a beneficiary", PTA, r"18[ /.-]?(May|05)[ /.-]?2000|2000-05-18", None, "page")
check("s7-agreements / EU GSP (which includes EBA) listed for Senegal with no end date", PTA, r"European Union\s+Generalized System of Preferences - European Union\s+GSP 2 01-Jul-1971\s+\d", None, "page",
      "the row has a start date and no end date (the Russian GSP row, by contrast, shows one); EBA itself is a sub-scheme, not named on the page")
check("s7-agreements / Senegal on the WTO least-developed-country list", LDC, r"Senegal", None, "page")
# --- official texts (labelled on the site)
check("s7-agreements (official text) / Senegal ratified AfCFTA on 12 March 2019 (African Union list)", AU, r"Senegal[^A-Z]{0,120}(12/03/2019|12 March 2019|2019-03-12)", None, "page", "official text, outside the approved list, labelled on the site")
_afs = open(AFS, encoding="utf-8").read()
_steps = {m.group(1): m.group(2) for m in re.finditer(r"Étape (\d\d)\n(.*?)(?=\n—)", _afs, flags=re.S)}
_s4 = _steps.get("04", ""); _s5 = _steps.get("05", "")
_bloc = {"Sénégal", "Bénin", "Burkina Faso", "Cap-Vert", "Côte d’Ivoire", "Ghana", "Guinée", "Guinée-Bissau", "Libéria", "Mali", "Niger", "Nigeria", "Sierra Leone", "Gambie", "Togo"}
_trading = sorted(c for c in _bloc if re.search(r"(^|\n)" + re.escape(c) + r"(\n|$)", _s4))
_sen5 = bool(re.search(r"(^|\n)Sénégal(\n|$)", _s5))
L.add("s7-agreements, s7-integration-stages (official text) / Senegal adopted its tariff schedule but has not put it into national law (AfCFTA Secretariat, Sept 2026)", "not yet in national law",
      f"Sénégal in step 05 ('adopté des LPCT mais ... pas encore domestiquées'): {_sen5}; in step 04 (trading): {'Sénégal' in _trading}",
      os.path.relpath(AFS, os.getcwd()), _sen5 and "Sénégal" not in _trading, "official text, outside the approved list, labelled on the site")
L.add("s7-bloc-members, s7.md L73 (official text) / of the 15 West African countries in the bloc table, only Ghana and Nigeria trade under the AfCFTA", "Ghana, Nigeria", f"bloc countries in step 04: {_trading}",
      os.path.relpath(AFS, os.getcwd()), _trading == ["Ghana", "Nigeria"], "official text, labelled")
check("s7-agreements (official text) / AGOA extended to 31 December 2028 by Public Law 119-103", PL, r"(2028)", None, "page", "official text, labelled")
check("s7-agreements (official text) / Public Law 119-103 approved 2 September 2026", PL, r"Approved September 2, 2026", None, "page", "official text, labelled")
check("s7-sez-regime (official text) / Law 2017-07: 3% tax on turnover inside Senegal", FAO, r"3\s?%", None, "page", "official text, labelled")
check("s7.md L45 / IMF SIP: AfCFTA 'remains work in progress' in WAEMU members (para 15)", SIP, r"work in progress", None, "page")
L.dump()
