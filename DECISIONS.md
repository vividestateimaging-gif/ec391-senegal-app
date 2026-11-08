# Decisions Log

Every decision that changes what we build. Agents follow this file. Newest at the bottom.

## Gate 1 (approved by Cayden, Sun Nov 8 2026)

Context: `reviews/wave1-report.md`. Items marked **pending Ramondo** use the fallback until she replies, and switch when she does.

| # | Decision | What agents do |
|---|---|---|
| G1.1 | **Case study = Option A: oil and gas under the CFA peg**, framed as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." Fallback B (EU fisheries) only if Ramondo rejects A | Build section 9 from `research/case-study-options.md`. State the limits (about 18 months of production). The group can object in Packet 1 by Wed Nov 11 |
| G1.2 | **Value chains: OECD TiVA 2025 is the main source** for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Add a "the sources disagree" box | Never call Senegal "upstream" from Eora alone. Regional ranks in TiVA are "of 8 Sub-Saharan economies" |
| G1.3 | **GDP basis = World Bank WDI for every "% of GDP"**, including FDI (recompute UNCTAD USD flows over WDI GDP) | Footnote where UNCTAD's published % differs |
| G1.4 | **2025 FDI shown, labeled preliminary** (inflow $36.6M, unexplained) | Chart the 2025 point in a lighter style, with a note |
| G1.5 | **Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity.** Senegal series start in **2003** | Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point |
| G1.6 | **Poverty: show both lines**, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. **Pending Ramondo** on which she prefers | Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM) |
| G1.7 | **Business climate: B-READY 2025 is the main measure**, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities | B-READY has no overall rank, so show pillar scores vs peers |
| G1.8 | **Gravity distances: CEPII Gravity dataset, pending Ramondo.** Fallback now: great-circle distance between capitals from World Bank coordinates, dropping the 17 partners without coordinates (under 1% of trade) | Build on the fallback. Swap in CEPII if cleared. Flag CIV's point (labeled Yamoussoukro, sits at Abidjan) |
| G1.9 | **Official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo.** Dropped: the WCO HS table (use WITS section names) and Natural Earth (check only). Added as approved hosts: dataverse.nl (Penn World Tables) and transparencycdn.org (TI CPI) | Until cleared, every fact from these carries `pending_clearance` in its note and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA) |
| G1.10 | **Election details left off** (vote shares, seats, party names exist only in news) | Profile says who is president (World Bank source) and nothing more |
| G1.11 | **Class dates accepted as inferred:** gravity Oct 27, intertemporal Oct 8, Tohoku Oct 20, Fort Oct 22 | Cayden can correct any of these later. Re-run class links after the institutions and trade policy lectures |

## Also settled in Wave 1

- BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals. No API key is needed for now.
- Peer set and bloc dates in `config/peers.json` are verified (T1.5). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.
- WGI ranks are computed from the estimate (the percentile was retired). Every rank says "of N" and uses 1 as best.
- Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023.
- Investment treaties: saved from the UNCTAD IIA Navigator on Nov 8 (Cayden passed the browser check in his Chrome). 29 BITs, 21 in force, plus 15 treaties with investment provisions, in `data/clean/policy_bits.csv`. The 2017 WTO count (28 signed, 16 in force) is now just history.
- ANSD loads from Cayden's Mac. Its monthly foreign trade bulletins (BMSCE) run through September 2026. Queue task D-ANSD pulls them for the case study.
