"""T5.1 r4: second pass on s7 document facts whose first regex hit the wrong passage. Prints the passage for each."""
import os, re, hashlib, sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s7docs2")
SEN = "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf"
WAE = "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf"
W26 = "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf"
BOP = "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"
CHR = "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"
def flat(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    return re.sub(r"\s+", " ", open(os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt"), encoding="utf-8").read())
def page_of(t, pos):
    i = t.rfind("[[page ", 0, pos)
    return t[i + 7:t.find("]]", i)] if i >= 0 else "?"
def chk(where, claim, f, rx, ctx=160):
    t = flat(f)
    m = re.search(rx, t, re.I)
    if m:
        print("OK  ", where, "|", claim, "| p." + page_of(t, m.start()), "|", t[max(0, m.start() - ctx):m.end() + ctx])
    else:
        print("MISS", where, "|", claim)
    log.add(where, claim, "in source", ("found p." + page_of(t, m.start())) if m else "not found", os.path.basename(f),
            status="match" if m else "untraceable", note=(t[max(0, m.start() - ctx):m.end() + ctx][:300] if m else ""))
chk("s7-sez-regime", "EFE regime expired December 2016", SEN, r"expired[^.]{0,120}(December )?2016|2016[^.]{0,120}expired|31 December 2016")
chk("s7-sez-regime", "ZES: up to 25 years of breaks", SEN, r"(ZES|special economic zone)[^.]{0,400}25 years|25 years[^.]{0,300}(ZES|zone)")
chk("s7-sez-regime", "ZES: 15% corporate tax", SEN, r"(ZES|special economic zone)[^.]{0,400}15 ?%|15 ?%[^.]{0,300}(ZES|special economic zone)")
chk("s7-sez-regime", "exemptions 4.8% of fiscal revenue (2013)", SEN, r"4\.8 ?%[^.]{0,200}(fiscal|tax) revenue|(fiscal|tax) revenue[^.]{0,200}4\.8")
chk("s7-sez-regime", "Diass zone created May 2017", SEN, r"Diass[^.]{0,250}May 2017|May 2017[^.]{0,250}Diass")
chk("s7-sez-regime", "ZESI set up in 2007", SEN, r"ZESI[^.]{0,250}2007|2007[^.]{0,250}ZESI")
chk("s7-sez-regime", "APIX issues approvals under the Investment Code and EFE regime", SEN, r"APIX[^.]{0,300}approv|approv[^.]{0,300}APIX")
chk("s7-restrictions", "TCI covers milk, fruit juices, sugar, tomatoes, wheat flour", SEN, r"milk[^.]{0,300}(flour|sugar)|(sugar|flour)[^.]{0,300}milk")
chk("s7-restrictions", "TCI could be problematic under WTO safeguard rules", SEN, r"safeguard")
chk("s7-integration-stages", "single currency first targeted for 2020", WAE, r"single currency[^.]{0,300}2020|2020[^.]{0,300}single currency")
chk("s7 text 7.2", "AGOA: country may be declared ineligible (para 2.21-2.22)", WAE, r"declared ineligible")
chk("s7-integration-stages", "goods still do not move freely (para 2.11-2.12)", WAE, r"(free movement of goods|move freely)[^.]{0,300}")
chk("s7-integration-stages", "informal taxes / illegal levies", WAE, r"illegal (trade )?levies|informal (taxes|levies|payments)")
chk("s7-restrictions", "WIR 2026 p.138: 2024 royalty uses higher of reference price and declared price", W26, r"reference price")
chk("s7-sez-regime", "WIR 2026 p.191: 2025 Investment Code, Strategic Investment Regime, Socially Responsible regime", W26, r"Strategic Investment")
chk("s7-restrictions", "BCEAO: Q4 2024 groundnut seed export restrictions shifted to crude groundnut oil", BOP, r"restriction[^.]{0,300}arachide|arachide[^.]{0,300}restriction")
chk("s7-integration-stages", "WAEMU customs union / CET from 1 January 2000 (BCEAO chronology)", CHR, r"(union douani[eè]re|tarif ext[ée]rieur commun|TEC)[^.]{0,300}2000|1er janvier 2000[^.]{0,200}(TEC|tarif|union douani)")
log.save()
