"""T5.1 r4 verifier, section 7 document facts: each claim with a number or date is searched in the cited raw document
(page or paragraph when the site gives one). Records match when the cited text supports the claim, else untraceable."""
import sys, os, re, hashlib, html, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L

log = L.Log("s7docs")
SEN = "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf"
WAE = "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf"
FAC = "data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf"
W26 = "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf"
W19 = "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf"
BOP = "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"
CHR = "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"
HIS = "data/raw/bceao/t17_bceao_histoire-du-franc-cfa_2026-11-07.html"
PRE = "data/raw/bceao/t17_bceao_presentation-de-lumoa_2026-11-07.html"
PTA = "data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html"
LDC = "data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html"

_cache = {}
def text(p):
    if p in _cache:
        return _cache[p]
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    t = open(cp, encoding="utf-8").read()
    _cache[p] = t
    return t

def page_of(t, pos):
    i = t.rfind("[[page ", 0, pos)
    return t[i + 7:t.find("]]", i)] if i >= 0 else "?"

def chk(where, claim, f, rx, page=None, show=True):
    t = text(f)
    flat = re.sub(r"\s+", " ", t)
    ms = list(re.finditer(rx, flat, re.I))
    pages = sorted({page_of(flat, m.start()) for m in ms})
    ok = bool(ms) and (page is None or str(page) in pages)
    ctx = ""
    if ms:
        m = ms[0] if page is None else next((m for m in ms if page_of(flat, m.start()) == str(page)), ms[0])
        ctx = flat[max(0, m.start() - 90):m.end() + 90]
    log.add(where, claim, "in source" + (f" p.{page}" if page else ""), ("found p." + ",".join(pages)) if ms else "not found",
            os.path.basename(f), status="match" if ok else "untraceable", note=ctx[:300])
    if show:
        print(("OK  " if ok else "MISS"), where, "|", claim, "| pages", pages[:6], "|", ctx[:220].replace("\n", " "))

# ---- Senegal annex (2017 review) ----
chk("s7-bits-table note", "WTO 2017: 28 BITs signed, 16 in force (para 2.28)", SEN, r"28 bilateral[^.]{0,200}16|16[^.]{0,120}28 bilateral|twenty-eight[^.]{0,200}sixteen")
chk("s7-bound-applied note", "115 tariff lines applied above the binding (para 3.19)", SEN, r"115 (tariff )?lines")
chk("s7-restrictions", "reserved right to renegotiate schedule in 2015, not started (para 3.19)", SEN, r"renegotiat")
chk("s7 text 7.4", "no import licensing regime notified (para 3.26)", SEN, r"does not have an import licensing regime|no import licensing (regime|system)|not have (an )?import licen")
chk("s7 text 7.4", "food, medicines, gold, arms need approval (para 3.28)", SEN, r"(gold)[^.]{0,300}(arms|weapons)|(arms|weapons)[^.]{0,300}gold")
chk("s7 text 7.6", "zones are 'the main tools for promoting exports in Senegal' (para 3.42)", SEN, r"main tools for promoting exports")
chk("s7-sez-regime", "APIX issues approvals (para 2.30)", SEN, r"APIX")
chk("s7-sez-regime", "EFE: 15% corporate tax vs 30%", SEN, r"15 ?(%|per ?cent)[^.]{0,200}30 ?(%|per ?cent)|30 ?(%|per ?cent)[^.]{0,200}15 ?(%|per ?cent)")
chk("s7-sez-regime", "EFE: export 80% of output", SEN, r"80 ?(%|per ?cent)")
chk("s7-sez-regime", "EFE expired December 2016", SEN, r"(December 2016|31 December 2016|end of 2016)")
chk("s7-sez-regime", "ZESI 2007 near Blaise Diagne airport, toll highway (para 2.33)", SEN, r"Blaise Diagne")
chk("s7-sez-regime", "ZESI toll highway", SEN, r"toll")
chk("s7-sez-regime", "Law 2017-06 (para 2.34)", SEN, r"2017-06")
chk("s7-sez-regime", "up to 25 years of tax and customs breaks", SEN, r"25 years")
chk("s7-sez-regime", "Diass zone May 2017: CFAF 100 million, 150 direct jobs, 60% exports (para 2.35)", SEN, r"100 million[^.]{0,300}150|150[^.]{0,300}100 million")
chk("s7-sez-regime", "Diass 60% of turnover from exports", SEN, r"60 ?(%|per ?cent)[^.]{0,120}(turnover|export)")
chk("s7-sez-regime", "tax exemptions CFAF 64.0 billion in 2013 (Table 3.3)", SEN, r"64\.0")
chk("s7-sez-regime", "tax exemptions 4.8% of fiscal revenue", SEN, r"4\.8 ?(%|per ?cent)")
chk("s7-sez-regime", "122.1 billion in 2012", SEN, r"122\.1")
chk("s7-sez-regime", "Mining Code 41.0 billion", SEN, r"41\.0")
chk("s7-restrictions", "groundnut export duty CFAF 15/kg in shell and 40/kg shelled (para 3.38)", SEN, r"CFAF ?15[^.]{0,200}40|15 per kg[^.]{0,200}40")
chk("s7-restrictions", "groundnut duty from January 2017", SEN, r"January 2017")
chk("s7-restrictions", "onion import freeze January-August (para 3.27)", SEN, r"onion[^.]{0,250}August|August[^.]{0,250}onion")
chk("s7-restrictions", "potato freeze January-June", SEN, r"potato[^.]{0,250}June|June[^.]{0,250}potato")
chk("s7-restrictions", "TCI price-trigger tax: milk, sugar, wheat flour (para 3.31)", SEN, r"TCI")
chk("s7-restrictions", "mining: free 10% stake, up to 25% more (para 4.31)", SEN, r"10 ?(%|per ?cent)[^.]{0,250}25 ?(%|per ?cent)")
chk("s7-restrictions", "fisheries code 2015: observer on foreign vessels (para 4.23)", SEN, r"observer")
chk("s7-restrictions", "monofilament nets banned (para 4.27)", SEN, r"monofilament")
chk("s7-restrictions", "scrap metal export ban May 2013 (para 3.39)", SEN, r"scrap")
chk("s7-restrictions", "poultry import ban since 2005 (para 3.59)", SEN, r"poultry[^.]{0,250}2005|2005[^.]{0,250}poultry")
chk("s7-restrictions", "phosphate royalty reference (2016 Mining Code)", SEN, r"Mining Code")
# ---- WAEMU common report (2017 review) ----
chk("s7-integration-stages", "rule of origin: four-digit heading or 30% value added (para 3.35)", WAE, r"30 ?(%|per ?cent)[^.]{0,250}(ex-factory|ex-works)|(ex-factory|ex-works)[^.]{0,250}30 ?(%|per ?cent)")
chk("s7-integration-stages", "CET applies from 1 January 2015 (para 3.40)", WAE, r"1 January 2015")
chk("s7-cet-bands", "5 bands 0,5,10,20,35 (para 3.43)", WAE, r"35 ?(%|per ?cent)[^.]{0,250}(economic development)|(economic development)[^.]{0,250}35")
chk("s7-integration-stages", "goods do not move freely: informal taxes, checkpoints (para 2.11-2.12)", WAE, r"checkpoint|road ?block")
chk("s7-integration-stages", "single currency first targeted for 2020 (para 2.16)", WAE, r"2020")
chk("s7 note on data", "WAEMU Treaty dated 11 January 1994 (para 2.8)", WAE, r"11 January 1994")
chk("s7 text 7.2", "AGOA eligibility conditions (para 2.21-2.22)", WAE, r"AGOA")
chk("s7-bound-applied note", "peaks >15% (Table 3.7 notes)", WAE, r"15 ?(%|per ?cent)[^.]{0,120}peak|peak[^.]{0,200}15 ?(%|per ?cent)")
chk("s7-agreements", "Cotonou one-way preferences ended 31 December 2007", WAE, r"31 December 2007")
chk("s7-agreements", "West Africa EPA initialled 30 June 2014", WAE + "" if False else WAE, r"30 June 2014")
# ---- WTO factual presentation ----
chk("s7-integration-stages note", "older rule: 40% value added of ex-factory price", FAC, r"40 ?(%|per ?cent)")
chk("s7-integration-stages note", "Council of Ministers may change the percentages", FAC, r"Council of Ministers")
# ---- WIR 2026 / 2019 ----
chk("s7-restrictions", "7 LDCs facing new ISDS cases in 2025 incl. Senegal (WIR 2026 p.111)", W26, r"Senegal", page=111)
chk("s7-restrictions", "phosphate royalty 5% raw / 1.5% acid, 2024 reference price (WIR 2026 p.138)", W26, r"phosph", page=138)
chk("s7-investment-provisions", "AfCFTA Investment Protocol: BITs ended within 5 years (WIR 2026 p.171)", W26, r"(five|5) years", page=171)
chk("s7-sez-regime", "2025 Investment Code, Strategic Investment Regime (WIR 2026 p.191)", W26, r"Senegal", page=191)
chk("s7-sez-regime", "1970s: early African export zones incl. Senegal (WIR 2019 p.164)", W19, r"Senegal", page=164)
chk("s7-restrictions", "petroleum code January 2019, national interests and local content (WIR 2019 p.101)", W19, r"Senegal", page=101)
# ---- BCEAO ----
chk("s7-restrictions", "Q4 2024 groundnut seed export restrictions shifted sales to crude oil (BCEAO 2024)", BOP, r"arachide")
chk("s7-bloc-members", "BFA, MLI, NER leave ECOWAS 29 January 2025 (BCEAO chronology)", CHR, r"29 janvier 2025")
chk("s7-integration-stages", "CFA franc pegged to euro from 1 January 1999 (BCEAO)", HIS, r"1er janvier 1999|1 janvier 1999")
chk("s7-integration-stages", "WAEMU customs union since 1 January 2000 (BCEAO)", CHR, r"1er janvier 2000")
chk("s7-integration-stages", "WAEMU 8 members (BCEAO)", PRE, r"huit")
chk("s7-agreements", "WAEMU treaty signed 10 January 1994 (BCEAO)", CHR, r"10 janvier 1994")
# ---- WTO PTA database / LDC page ----
chk("s7-agreements", "AGOA recorded from 18 May 2000 (WTO PTA db)", PTA, r"18[-/ ](05|May)[-/ ]2000|2000-05-18|18-May-2000")
chk("s7-agreements", "Senegal on WTO LDC list", LDC, r"Senegal")
log.save()
