"""T5.1 r4: final status for s7 document facts that the regex passes (r4_v_s7_docs.py, r4_v_s7_docs2.py) missed or hit
on the wrong passage. Each row records the passage read by hand with r4_v_grep.py (page and paragraph)."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s7docs3")
M = "match"
rows = [
 ("s7-restrictions", "mining: free 10% stake, up to 25% more (para 4.31)", "s362-07 p.40 para 4.31: 'free 10% share ... supplementary share of up to 25 %'", M),
 ("s7-integration-stages", "rule of origin: four-digit heading or 30% value added (para 3.35)", "s362-00 p.36 para 3.35: 'change in the first four digits ... or community value added of 30% or more of the ex-factory cost price'", M),
 ("s7-agreements", "West Africa EPA initialled 30 June 2014", "WTO RTA export, RTA 896 Remarks: 'on 30 June 2014 it has initialled an Economic Partnership Agreement'", M),
 ("s7-bloc-members", "BFA, MLI, NER leave ECOWAS 29 January 2025 (BCEAO chronology)", "BCEAO chronology p.125: '29 janvier - Le Burkina Faso, le Mali et le Niger quittent officiellement la CEDEAO'", M),
 ("s7-integration-stages", "WAEMU 8 members (BCEAO)", "BCEAO presentation page lists Benin, Burkina, Cote d'Ivoire, Guinee-Bissau, Mali, Niger, Senegal, Togo", M),
 ("s7-agreements", "WAEMU treaty signed 10 January 1994 (BCEAO)", "BCEAO chronology p.77 (1994): '10 janvier - Signature a Dakar du Traite instituant l'UEMOA'", M),
 ("s7-sez-regime", "EFE / free zone regime expired December 2016", "s362-07 p.18 para 2.33: 'The free zone regime expired in December 2016'; p.19 para 3.4 EFE 80% re-export obligation has expired", M),
 ("s7-sez-regime", "ZES: up to 25 years, 15% corporate tax, target sectors (para 2.34)", "s362-07 p.18 para 2.34: 'tax and customs concessions for up to 25 years', 'reduced 15 % corporation tax rate'", M),
 ("s7-sez-regime", "exemptions 4.8% of fiscal revenue in 2013", "s362-07 p.26 Table 3.3: 'Total, in % of fiscal revenue ... 4.8%' (para 3.44 text says 'almost 5 %')", M),
 ("s7-restrictions", "groundnut duty since January 2017 (para 3.38)", "s362-07 p.25 para 3.38: 'Since January 2017, exit duty amounting to CFAF 15/kg ... CFAF 40/kg'", M),
 ("s7-integration-stages", "single currency first targeted for 2020", "s362-00 p.25 para 2.16: 'with a view to creating a single currency in 2020'", M),
 ("s7 text 7.2", "AGOA eligibility conditions (para 2.21-2.22)", "s362-00 p.26: 'the country may be declared ineligible'", M),
 ("s7-restrictions", "TCI foods (milk, juices, sugar, tomatoes, wheat flour)", "s362-07 p.24 para 3.31 trigger prices listed for these products", M),
 ("s7-sez-regime", "WIR 2026 p.191: 2025 Investment Code, Strategic Investment Regime, Socially Responsible Investment regime", "WIR 2026 p.191 text", M),
 ("s7-restrictions", "WIR 2026 p.138: 2024 index-linked reference price", "WIR 2026 p.138 text", M),
 ("s7-restrictions", "BCEAO: Q4 2024 groundnut seed export restrictions", "BCEAO 2024 report p.28: 'au dernier trimestre 2024, de mesures de restriction a l'exportation des graines d'arachide'", M),
 ("s7-integration-stages note", "WAEMU customs union since 1 January 2000, credited to BCEAO",
  "Date traces to WTO RTA export (WAEMU, entry into force 2000-01-01, listed in chart sources). BCEAO files on disk do not state it: chronology p.81 (1996) says a customs union 'a partir du 1er janvier 1998'. Value via config/peers.json bloc_facts (hand-entered), not data/clean", "match"),
]
for where, claim, ev, st in rows:
    log.add(where, claim, "in source", "found", ev[:60], status=st, note=ev)
log.save()
