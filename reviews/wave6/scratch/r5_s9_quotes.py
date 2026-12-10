"""r5 s9 quotes: s9-timeline (19 rows) and the quoted facts in s9 notes; WAEMU inflation table (BCEAO bulletin Sep 2026).
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s9_quotes.py"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import Log, RAW, chart, close, rank_of  # noqa: E402
from r5_qlib import check, doc  # noqa: E402

L = Log("s9_text")
CR1928 = os.path.join(RAW, "imf", "country-reports", "CR19-28_2019-01_senegal_selected-issues.pdf")
CR23250 = os.path.join(RAW, "imf", "country-reports", "CR23-250_2023-07_senegal_program-request.pdf")
CR23435 = os.path.join(RAW, "imf", "country-reports", "CR23-435_2023-12_senegal_first-reviews.pdf")
PR24226 = os.path.join(RAW, "imf", "press", "pr24226_2024-06-18_2nd-reviews-mission-senegal.html")
PR25282 = os.path.join(RAW, "imf", "press", "pr25282_2025-08-26_staff-visit-senegal.html")
PR26216 = os.path.join(RAW, "imf_country_reports", "imf_pr26216_senegal_staff_visit_2026-06-22.txt")
PR26282 = os.path.join(RAW, "imf_country_reports", "imf_pr26282_senegal_sla_ecf_2026-09-01.txt")
B24 = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
CHR = os.path.join(RAW, "bceao", "BCEAO_Chronologie_UMOA_ed_oct_2025.pdf")
HIST = os.path.join(RAW, "bceao", "T1.6", "bceao_histoire_du_franc_cfa.html")
MPO = os.path.join(RAW, "worldbank", "docs", "WB_MPO_Senegal_April2026.pdf")
GEU = os.path.join(RAW, "worldbank", "docs", "WB_Ghana_Economic_Update_3_2018.pdf")
PID = os.path.join(RAW, "worldbank", "docs", "WB_PID_Ghana_Gas_Oil_Capacity.pdf")
SEU = os.path.join(RAW, "worldbank", "T1.6", "wb_seu_2024_06.pdf")
BUL = os.path.join(RAW, "bceao", "BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf")

T = "s9-timeline"
check(L, f"{T} / 12 January 1994: CFA franc devalued 50%", CHR, r"franc CFA est d.valu. de 50 ?%")
check(L, f"{T} / 1 January 1999: euro peg 655.957", HIST, r"655,957")
check(L, f"{T} / 2014 oil discovery in the SNE field", CR1928, r"In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field")
check(L, f"{T} / 2016 GTA gas, shared with Mauritania", CR1928, r"Grand Tortue/Ahmeyim \(GTA\) and Terranga fields in 2016")
check(L, f"{T} / 2019 local content law (Loi n.2019-04), BCEAO Box 3 printed p.8", B24, r"Loi n.\s?2019-04 sur le contenu local")
check(L, f"{T} / January 2019: production expected to start in 2022", CR1928, r"production is expected to start in 2022")
check(L, f"{T} / IMF Table 1: Cairn 40%, Woodside 35%, FAR 15%, Petrosen 10%", CR1928, r"Cairn Energy PLC \(40 ?%\)[^A-Z]{0,10}Woodside \(35 ?%\)[^A-Z]{0,10}FAR \(15 ?%\)[^A-Z]{0,10}Petrosen \(10 ?%\)")
check(L, f"{T} / IMF Table 1: Kosmos 30%, BP 60%, Petrosen 10%", CR1928, r"Kosmos \(30 ?%\)[^A-Z]{0,10}BP \(60 ?%\)[^A-Z]{0,10}Petrosen \(10 ?%\)")
check(L, f"{T} / 2022 hydrocarbon revenue law (CR 23/250 Annex IV)", CR23250, r"In 2022, the law on the management of hydrocarbons created a new fiscal framework")
check(L, f"{T} / 26 June 2023 board approval (PR 24/226)", PR24226, r"approved by the IMF Executive Board on June 26, 2023")
check(L, f"{T} / Dec 2023: oil production delayed in Sangomar (CR 23/435)", CR23435, r"Oil production is expected to be delayed in the Sangomar field")
check(L, f"{T} / Woodside, MODEC, Subsea7: more than 775 bn FCFA local spending (BCEAO 2024)", B24, r"Woodside, MODEC et Subsea7 totalisent plus de 775 milliards")
check(L, f"{T} / first oil 11 June 2024 (BCEAO 2024)", B24, r"First Oil de Sangomar \(11 juin\)")
check(L, f"{T} / first GTA well 31 December 2024 (BCEAO 2024)", B24, r"Grand Tortue Ahmeyim \(GTA, 31 d.cembre\)")
check(L, f"{T} / Court of Auditors report published 12 February 2025 (PR 25/282)", PR25282, r"published on February 12, 2025")
check(L, f"{T} + s9-debt / central government debt revised 74.4 -> 111.0% of GDP at end-2023 (PR 25/282)", PR25282, r"from 74\.4 percent to 111\.0 percent of GDP at end-2023")
check(L, "s9-debt note / 118.8% at end-2024 (PR 25/282)", PR25282, r"118\.8")
check(L, f"{T} + s9-growth-split + s9-monthly-tonnes / WB: 'as hydrocarbon production, already at capacity, eases from its 2025 peak'", MPO, r"as hydrocarbon production, already at capacity, eases from its 2025 peak")
check(L, f"{T} / 1 Sep 2026 SLA: financial envelope about US$2.2 billion (PR 26/282)", PR26282, r"Financial envelope: about US\$2\.2 billion")
check(L, "s9-growth-split note / 'In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year' (PR 26/282)", PR26282, r"In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4\.7 percent year-on-year")
check(L, "s9-growth-split note / BCEAO 2024 growth 6.1%", B24, r"6,1 ?%")
check(L, "s9-fiscal-balance note / IMF staff deficit 13.4% (2024) and 6.4% (2025) (PR 26/216)", PR26216, r"13\.4[^.]{0,200}6\.4|6\.4[^.]{0,200}13\.4")
check(L, "s9-fiscal-balance note / CR 19/28: hydrocarbon revenue 0.5% of GDP (2022), 0.9% (2023)", CR1928, r"0\.5[^.]{0,120}0\.9|0\.9[^.]{0,120}0\.5")
check(L, "s9-fiscal-balance note / CR 19/28 para 35: about 1.5% over 25 years, around 3% at the 2030 peak", CR1928, r"1\.5 percent of GDP[^.]{0,80}25-year period")
check(L, "s9-fiscal-balance note / CR 19/28: around 3% at the 2030 peak", CR1928, r"3 percent of GDP[^.]{0,120}2030|2030[^.]{0,120}3 percent")
check(L, "s9-fiscal-balance note / CR 19/28 Table 3: 1.6% a year on average over 2024-2040", CR1928, r"2024.{0,4}40|2024-2040|2024.2040")
check(L, "s9-fiscal-balance note / CR 23/250 Annex IV: at least 10% of oil and gas revenue to the intergenerational fund", CR23250, r"(at least|minimum of) 10 percent[^.]{0,200}intergenerational|intergenerational[^.]{0,200}10 percent")
check(L, "s9-ghana-real-rate note / WB 2018: 'two large depreciations against the U.S. dollar (34 percent in 2014 and 16 percent in 2015)' (PDF p.26)", GEU, r"34 percent in 2014 and 16 percent in 2015", 26)
check(L, "s9-ghana-real-rate note / BCEAO: CFA franc up 27.9% against the cedi over 2024", B24, r"27,9 ?%")
check(L, "s9-ghana-oil-exports note / WB 2018: 'the same year in which Ghana started oil production in commercial quantities'", GEU, r"the same year in which Ghana started oil production in commercial quantities")
check(L, "s9-ghana-before-after note / WB PID: first oil expected in late 2010", PID, r"(end|late|fourth quarter|Q4)[^.]{0,40}2010|2010[^.]{0,80}(first oil|production)")
check(L, "s9-ghana-before-after note / WB 2018: 'This could be an early sign of Dutch Disease in the economy'", GEU, r"This could be an early sign of Dutch Disease in the economy")
check(L, "s9-ghana-before-after note / WB June 2024 SEU: 'countries like Ghana have experienced fiscal challenges'", SEU, r"countries like Ghana have experienced fiscal challenges")
check(L, "s9-oil-destinations note / BCEAO: crude volume China 65.0%, Italy 16.2%, Netherlands 9.0%, Spain 8.3%", B24, r"65,0 ?% du volume export.[^.]{0,120}16,2 ?%[^.]{0,60}9,0 ?%[^.]{0,60}8,3 ?%")
check(L, "s9-current-account note / BCEAO CA 11.3% (2024) vs 19.8% (2023) of GDP", B24, r"11,3 ?% du PIB contre 19,8 ?%")
check(L, "s9-ghana-oil-exports note / IMF: 2025 is oil production's first full year", PR26282, r"first full year")

# WAEMU inflation table (BCEAO bulletin Sep 2026, Tableau 2.3.2.1, PDF p.60)
pages, full, offs = doc(BUL)
seg = full[full.find("Tableau 2.3.2.1"): full.find("Tableau 2.3.2.2")]
names = {"Bénin": "BEN", "Burkina": "BFA", "Côte d'Ivoire": "CIV", "Guinée-Bissau": "GNB", "Mali": "MLI", "Niger": "NER", "Sénégal": "SEN", "Togo": "TGO", "UEMOA": "WAEMU"}
tab = {}
for nm, iso in names.items():
    m = re.search(re.escape(nm) + r" " + " ".join([r"(-?\d+,\d)"] * 8), seg)
    if m:
        vals = [float(x.replace(",", ".")) for x in m.groups()]
        tab[iso] = [vals[0], vals[1], vals[2], vals[7]]
c = chart("s9-waemu-inflation")
bad = []
for s in c["data"]["series"]:
    ref = tab.get(s["iso3"])
    if ref is None or not all(close(a, b, dec=1) for a, b in zip(s["y"], ref)):
        bad.append((s["iso3"], s["y"], ref))
L.add("s9-waemu-inflation / 9 series x 4 periods (2023-2025 averages, Sep 2026 y/y)", "36 bars", bad or "all equal", "bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf Tableau 2.3.2.1 (PDF p.60)", not bad and len(tab) == 9)
m8 = {k: v for k, v in tab.items() if k != "WAEMU"}
r25 = rank_of({k: v[2] for k, v in m8.items()}, "SEN", False)
r26 = rank_of({k: v[3] for k, v in m8.items()}, "SEN", False)
L.add("s9-waemu-inflation takeaway / 2025: 1.4% vs WAEMU 0.0%, rank 7 of 8; Sep 2026: 1.0% vs 1.9%, rank 2 of 8 (1 = lowest)", "7/8, 2/8", f"{r25}, {r26}", "BCEAO bulletin", r25 == (7, 8) and r26 == (2, 8))
L.dump()
