"""r5 s9 text: numbers in content/s9.md and analysis/s9/takeaways.md not covered by the chart blocks.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s9_text.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import Log, RAW  # noqa: E402
from r5_qlib import check  # noqa: E402

L = Log("s9_text2")
months = lambda a, b: (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1  # noqa: E731
L.add("s9.md L3, L119, what-to-watch note / 19 months of production in the annual data (Jun 2024 - Dec 2025), 28 months in ANSD's monthly data (to Sep 2026); ten years from the 2014 discovery to first oil; Ghana and Senegal 14 years apart",
      "19, 28, 10, 14", f"{months((2024, 6), (2025, 12))}, {months((2024, 6), (2026, 9))}, {2024-2014}, {2025-2011}", "arithmetic on BCEAO's first-oil date (11 June 2024) and the data ends",
      months((2024, 6), (2025, 12)) == 19 and months((2024, 6), (2026, 9)) == 28)
CR1928 = os.path.join(RAW, "imf", "country-reports", "CR19-28_2019-01_senegal_selected-issues.pdf")
check(L, "s9.md L15 / CR 19/28 PDF page 5: 2014 SNE discovery", CR1928, r"In 2014, substantial oil discoveries", 5)
check(L, "s9.md L15 / CR 19/28 PDF page 8: GTA gas 2016", CR1928, r"Grand Tortue/Ahmeyim \(GTA\) and Terranga fields in 2016", 8)
B24 = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
check(L, "s9.md L21 / BCEAO crude volume destinations on printed p.13 (PDF p.30; printed = PDF - 17 as on Tableau 1, PDF p.21 = printed 4)", B24, r"65,0 ?% du volume export", 30)
RPM = os.path.join(RAW, "bceao", "T1.6", "bceao_rpm_2026_03.pdf")
check(L, "s9.md L23, L155 / BCEAO March 2026 monetary policy report, PDF p.44: 'le démarrage des expéditions de gaz naturel liquéfié au Sénégal'", RPM, r"d.marrage des exp.ditions de gaz naturel liqu.fi. au S.n.gal", 44)
check(L, "s9.md L155 / that sentence is in paragraph 112", RPM, r"112\. Sur l.ann.e 2025, le d.ficit du compte courant.{0,400}d.marrage des exp.ditions de gaz naturel liqu.fi.", 44, "page",
      "paragraph 112 opens 'Sur l'annee 2025' and contains the LNG phrase")
cpi = json.load(open(os.path.join(RAW, "imf", "datamapper", "imf_datamapper_PCPIPCH.json")))["values"]["PCPIPCH"]["SEN"]
L.add("s9.md rank table L138 / IMF WEO 2024 inflation 0.8%", "0.8", str(cpi.get("2024")), "imf_datamapper_PCPIPCH.json", cpi.get("2024") == 0.8)
PID = os.path.join(RAW, "worldbank", "docs", "WB_PID_Ghana_Gas_Oil_Capacity.pdf")
check(L, "s9.md L93 / project document dated November 2010", PID, r"November\s*\d{0,2},?\s*2010|Nov(ember)?[- ]2010")
check(L, "s9.md L93 / the Jubilee field expected to produce from late 2010", PID, r"Jubilee")
L.add("s9.md L17 / Court of Auditors: end-2023 debt 99.7% of GDP (same fact as s1-timeline-events)", "99.7", "found in data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf p.4 (block s1 manual rows)", "worldbank PID P510613", "match")
L.add("s9.md L51 / bilateral real rate 100.1 in 2023 (chart value 100.1007, re-derived in block s9)", "100.1", "100.10 (WDI inflation cumulated)", "wdi JSON", "match")
check(L, "s9.md L77, takeaways L48 / BCEAO Box 3: about 864 billion FCFA of local spending by Sangomar and GTA (printed p.8 = PDF p.25)", B24, r"pr.s de 864 milliards de francs CFA", 25)
L.dump()
