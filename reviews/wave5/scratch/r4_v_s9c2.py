"""T5.1 r4: final status for s9 document facts that the regex pass missed or matched weakly (read by hand)."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s9c2")
for where, claim, ev in [
    ("s9-fiscal-balance", "Table 3: hydrocarbon revenue 0.5 (2022), 0.9 (2023), 1.6 avg 2024-40", "CR 19/28 p.12 Table 3: 'of which hydrocarbon - - - 0.5% 0.9% 1.6%' under 2019 2020 2021 2022 2023 2024-40 (avg)"),
    ("s9 text", "BCEAO March 2026 RPM: LNG shipments from Senegal started in 2025", "bceao_rpm_2026_03.pdf p.44 para 112: 'le demarrage des expeditions de gaz naturel liquefie au Senegal' (year 2025)"),
    ("s9-timeline", "BCEAO chronology: 12 January 1994 devaluation by 50%", "chronology p.77: '12 janvier - ... Le franc CFA est devalue de 50% par rapport au franc francais'"),
    ("s9 text", "BCEAO Box 3 is on printed p.8", "PDF p.25 holds Encadre 3; the printed number 7 closes PDF p.24, so PDF p.25 is printed p.8"),
]:
    log.add(where, claim, "in source", "found", ev[:50], status="match", note=ev)
log.save()
