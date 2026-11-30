"""T5.1 r4 verifier, section 9 part C: document facts (IMF country reports and press releases, BCEAO texts, ANSD)."""
import os, re, sys, hashlib, html
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s9c")
def text(p):
    if p.endswith((".txt", ".html", ".htm", ".md")):
        raw = open(p, "rb").read().decode("utf-8", "replace")
        if p.endswith((".html", ".htm")):
            raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
            raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
        return re.sub(r"\s+", " ", raw.replace(" ", " ").replace("\xa0", " "))
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return re.sub(r"\s+", " ", open(cp, encoding="utf-8").read().replace(" ", " ").replace("\xa0", " "))
def page_of(t, pos):
    i = t.rfind("[[page ", 0, pos)
    return t[i + 7:t.find("]]", i)] if i >= 0 else "?"
def chk(where, claim, f, rx, page=None, ctx=150):
    t = text(f)
    ms = list(re.finditer(rx, t, re.I))
    pages = sorted({page_of(t, m.start()) for m in ms})
    ok = bool(ms) and (page is None or str(page) in pages)
    m = (next((m for m in ms if page_of(t, m.start()) == str(page)), ms[0]) if ms else None)
    c = t[max(0, m.start() - ctx):m.end() + ctx] if m else ""
    print("OK  " if ok else "MISS", where, "|", claim, "| p." + ",".join(pages[:5]), "|", c[:240])
    log.add(where, claim, "in source" + (f" p.{page}" if page else ""), ("found p." + ",".join(pages[:5])) if ms else "not found",
            os.path.basename(f), status="match" if ok else "untraceable", note=c[:300])
CR19 = "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf"
CR23 = "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf"
CR435 = "data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf"
P25 = "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html"
P24 = "data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html"
P26 = "data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html"
P216 = "data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt"
BOP = "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"
CHR = "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf"
HIS = "data/raw/bceao/t17_bceao_histoire-du-franc-cfa_2026-11-07.html"
chk("s9-timeline", "2014 oil discovery in SNE field (CR 19/28 p.5)", CR19, r"In 2014, substantial oil discoveries", page=5)
chk("s9-timeline", "2016 gas in GTA, shared with Mauritania (CR 19/28 p.8)", CR19, r"Grand Tortue/Ahmeyim \(GTA\)", page=8)
chk("s9-timeline", "IMF expected production to start in 2022", CR19, r"production is expected to start in 2022")
chk("s9-timeline", "Table 1: Cairn 40%, Woodside 35%, FAR 15%, Petrosen 10%", CR19, r"Cairn Energy PLC \(40%\)[^.]{0,60}Woodside \(35%\)[^.]{0,30}FAR \(15%\)[^.]{0,30}Petrosen \(10%\)")
chk("s9-timeline", "Table 1: Kosmos 30%, BP 60%, Petrosen 10%", CR19, r"Kosmos \(30%\)[^.]{0,30}BP \(60%\)[^.]{0,30}Petrosen \(10%\)")
chk("s9-fiscal-balance", "para 35 quote: around 3 percent of GDP at peak in 2030, about 1.5 percent over 25 years", CR19, r"around 3 percent of GDP at peak production in 2030 and would average about 1\.5 percent of GDP per year over a 25-year period")
chk("s9-fiscal-balance", "Table 3: hydrocarbon revenue 0.5 (2022), 0.9 (2023)", CR19, r"0\.5\s+0\.9")
chk("s9-fiscal-balance", "Table 3: 1.6% of GDP average 2024-2040", CR19, r"1\.6")
chk("s9-timeline/fiscal", "CR 23/250 Annex IV: 'at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year'", CR23, r"at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year")
chk("s9-timeline", "CR 23/250: 'In 2022, the law on the management of hydrocarbons created a new fiscal framework'", CR23, r"In 2022, the law on the management of hydrocarbons created a new fiscal framework")
chk("s9-timeline", "CR 23/435: 'Oil production is expected to be delayed in the Sangomar field'", CR435, r"Oil production is expected to be delayed in the Sangomar field")
chk("s9-timeline", "PR 24/226: arrangements approved June 26, 2023", P24, r"approved by the IMF Executive Board on June 26, 2023")
chk("s9-debt/timeline", "PR 25/282: Court of Auditors report published February 12, 2025", P25, r"published on February 12, 2025")
chk("s9-debt", "PR 25/282: revise central government debt from 74.4 to 111.0 percent at end-2023", P25, r"from 74\.4 percent to 111\.0 percent of GDP at end-2023")
chk("s9-debt", "PR 25/282: central government debt 118.8 percent at end-2024", P25, r"118\.8 percent")
chk("s9-debt", "PR 25/282: outside audit firm reconciliation", P25, r"audit firm|audit company|reconcil")
chk("s9-fiscal-balance", "PR 26/216: deficit from 13.4 percent in 2024 to 6.4 percent in 2025", P216, r"from 13\.4 percent of GDP in 2024 to 6\.4 percent of GDP in 2025")
chk("s9-growth-split", "PR 26/282: non-hydrocarbon growth rebounded to 4.7 percent yoy in Q1 2026", P26, r"rebounded to 4\.7 percent year-on-year")
chk("s9-timeline", "PR 26/282: financial envelope about US$2.2 billion (36-month ECF)", P26, r"about US\$ ?2\.2 billion")
chk("s9-timeline", "PR 26/282: 36-month ECF", P26, r"36-month")
chk("s9-timeline", "BCEAO chronology: 12 January 1994 devaluation by 50%", CHR, r"dévalué de 50%")
chk("s9-timeline", "BCEAO: 655.957 FCFA = 1 euro from 1 January 1999", HIS, r"1er janvier 1999 655,957 FCFA = 1 euro")
chk("s9-timeline", "BCEAO 2024: Loi 2019-04 local content", BOP, r"Loi n°2019-04|Loi n° ?2019-04")
chk("s9-timeline", "BCEAO 2024: Woodside, MODEC, Subsea7, more than 775 bn", BOP, r"Woodside, MODEC et Subsea7 totalisent plus de 775 milliards")
chk("s9-timeline", "BCEAO 2024: 'First Oil de Sangomar (11 juin)'", BOP, r"First Oil de Sangomar \(11 juin\)")
chk("s9-timeline", "BCEAO 2024: 'Grand Tortue Ahmeyim (GTA, 31 décembre)'", BOP, r"GTA, 31 d[ée]cembre")
chk("s9-oil-destinations", "BCEAO 2024 printed p.13: China 65.0% of volume, Italy 16.2, Netherlands 9.0, Spain 8.3", BOP, r"65,0% du volume export[ée], suivie de l.Italie \(16,2%\), des Pays-Bas \(9,0%\) et de l.Espagne \(8,3%\)")
chk("s9-fiscal-balance", "BCEAO Box 3: about 864 bn FCFA local spending", BOP, r"86[34][ ,]?\d? milliards")
chk("s9-growth-split", "BCEAO 2024: growth 6.1%", BOP, r"6,1 ?%")
chk("s9 text", "BCEAO March 2026 monetary policy report: first LNG shipment in 2025", "data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf", r"GNL|gaz naturel liqu")
log.save()
