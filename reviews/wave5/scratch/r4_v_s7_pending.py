"""T5.1 r4: s7 facts pending clearance (G1.9): check each against its saved raw file."""
import os, re, sys, hashlib, html
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s7pend")
def text(p):
    if p.endswith((".txt", ".html", ".htm")):
        raw = open(p, "rb").read().decode("utf-8", "replace")
        if p.endswith((".html", ".htm")):
            raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
            raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
        return re.sub(r"\s+", " ", raw)
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return re.sub(r"\s+", " ", open(cp, encoding="utf-8").read())
def chk(where, claim, f, rx, ctx=170):
    t = text(f)
    m = re.search(rx, t, re.I)
    print("OK  " if m else "MISS", where, "|", claim, "|", (t[max(0, m.start() - ctx):m.end() + ctx] if m else ""))
    log.add(where, claim, "in source", "found" if m else "not found", os.path.basename(f), status="match" if m else "untraceable",
            note=(t[max(0, m.start() - ctx):m.end() + ctx][:300] if m else ""))
AU = "data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf"
chk("s7-agreements (pending)", "Senegal ratified AfCFTA 12 March 2019 (AU status list)", AU, r"Senegal[^A-Z]{0,120}12/03/2019|Senegal.{0,200}2019")
chk("s7-bloc-members note (pending)", "AU status list dated 22 May 2026", AU, r"22/05/2026|22 May 2026|May 22, 2026")
ET = "data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt"
chk("s7-agreements (pending)", "Senegal: schedule adopted, not yet in national law (Secretariat)", ET, r"S[ée]n[ée]gal")
chk("s7-bloc-members (pending)", "Ghana trading under AfCFTA (Secretariat)", ET, r"Ghana")
chk("s7-bloc-members (pending)", "Nigeria trading under AfCFTA (Secretariat)", ET, r"Nig[ée]ria")
chk("s7-agreements (pending)", "AGOA extended to 31 December 2028 by Public Law 119-103", "data/raw/us_gov_agoa/federal_register_2026-19191.pdf", r"119-103[^.]{0,300}2028|2028[^.]{0,300}119-103")
chk("s7-agreements (pending)", "Senegal designated for AGOA in 2026", "data/raw/us_gov_agoa/federal_register_2026-13177.pdf", r"Senegal")
chk("s7-integration-stages (pending)", "Senegal's president chairs ECOWAS since 19 July 2026", "data/raw/ecowas/2026-07-19_key_decisions_69th_summit.txt", r"Senegal|Faye")
chk("s7-restrictions (pending)", "ECOWAS: goods keep free-trade treatment until further notice", "data/raw/ecowas/2025-01-29_press_statement_withdrawal_en.txt", r"until further notice")
chk("s7-restrictions (pending)", "July 2026 summit: bilateral trade deals risk undermining customs union", "data/raw/ecowas/2026-07-20_final_communique_69th_summit.txt", r"bilateral[^.]{0,300}(customs union|CET)")
chk("s7-restrictions (pending)", "USTR April 2026: 'an unjustified ban on U.S. exports of uncooked poultry'", "data/raw/us_gov_agoa/federal_register_2026-08347.pdf", r"unjustified ban on U\.?S\.? exports of uncooked poultry")
chk("s7-sez-regime (pending)", "Loi 2017-07: 3% tax on turnover sold in Senegal", "data/raw/sez_official/faolex_sen165641.pdf", r"3 ?%|trois pour cent")
chk("s7-sez-regime (pending)", "Loi 2017-07: approval withdrawn if export threshold missed", "data/raw/sez_official/faolex_sen165641.pdf", r"retrait|retir")
chk("s7-sez-regime (pending)", "Loi 2017-06: services among targets; agribusiness named", "data/raw/sez_official/faolex_sen165640.pdf", r"agro|services")
chk("s7-sez-regime (pending)", "AfCFTA Feb 2023 regulation: SEZ goods need AfCFTA rules of origin", "data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p1.txt", r"rules? of origin")
chk("s7 takeaways data-quality", "AfCFTA in force 22 May 2019 on one AU web page", "data/raw/african_union/au_treaty_agreement-establishing-african-continental-free-trade-area.html", r"22 May,? 2019|May 22,? 2019|22/05/2019")
log.save()
