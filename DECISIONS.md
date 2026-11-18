# Decisions Log

Every decision that changes what we build. Agents follow this file. Newest at the bottom.

## Gate 1 (approved by Cayden, Sun Nov 8 2026)

Context: `reviews/wave1-report.md`. Items marked **pending Ramondo** use the fallback until she replies, and switch when she does.

| # | Decision | What agents do |
|---|---|---|
| G1.1 | **Case study = Option A: oil and gas under the CFA peg**, framed as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." Fallback B (EU fisheries) only if Ramondo rejects A | Build section 9 from `research/case-study-options.md`. State the limits (19 months of production in the annual data, June 2024 to December 2025, and 28 months in ANSD's monthly data to September 2026, as computed. Reworded at Gate 2, D4). The group can object in Packet 1 by Wed Nov 11 |
| G1.2 | **Value chains: OECD TiVA 2025 is the main source** for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Add a "the sources disagree" box | Never call Senegal "upstream" from Eora alone. Regional ranks in TiVA are "of 8 Sub-Saharan economies" |
| G1.3 | **GDP basis = World Bank WDI for every "% of GDP"**, including FDI (recompute UNCTAD USD flows over WDI GDP) | Footnote where UNCTAD's published % differs |
| G1.4 | **2025 FDI shown, labeled preliminary** (inflow $36.6M, unexplained) | Chart the 2025 point in a lighter style, with a note |
| G1.5 | **Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity.** Senegal series start in **2003** | Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point |
| G1.6 | **Poverty: show both lines**, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. **Pending Ramondo** on which she prefers | Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM) |
| G1.7 | **Business climate: B-READY 2025 is the main measure**, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities | B-READY has no overall rank, so show pillar scores vs peers |
| G1.8 | **Gravity distances: CEPII Gravity dataset, pending Ramondo.** Fallback now: great-circle distance between capitals from World Bank coordinates, dropping the 14 partners without coordinates (0.15% of trade. Corrected from 17 at Gate 2, D14, because Hong Kong, Israel and Macao do have coordinates) | Build on the fallback. Swap in CEPII if cleared. Flag CIV's point (labeled Yamoussoukro, sits at Abidjan) |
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

## Gate 2 (approved by Cayden, Wed Nov 18 2026)

Context: Part 1 of `reviews/gate2-review.md`. Cayden's note (`inbox/processed/gate2-notes.md`): "Go with the recommendation on all 18 Gate 2 decisions (D1 to D18)." His "Our take" on the AI-check candidates comes later, so `AI-CHECKS.md` gets no entries yet.

| # | Decision | What agents do |
|---|---|---|
| D1 | **The 2016 gas find names GTA**, quoted from IMF Country Report 19/28, page 8, paragraph 8 | Nothing to change |
| D2 | **Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP**, an exception to G1.3, footnoted on every chart | Keep the footnotes |
| D3 | **Keep both the World Bank "already at capacity" quote and ANSD's 2026 crude tonnes**, side by side | Nothing to change |
| D4 | **Production months are the computed counts** (19 annual, 28 monthly). G1.1 reworded | Nothing on the site changes |
| D5 | **Case study verdict accepted as written:** no Dutch disease visible yet, the live risk is fiscal | Keep it |
| D6 | **ANSD late-2025 totals: the June 2026 re-posting** | Nothing to change |
| D7 | **FDI rank rule approved:** leave out economies under 1 million people and UNCTAD's 24 financial centres (UK kept), with all-economy ranks alongside | The section 6 page states the rule |
| D8 | **FDI motive grouping approved** (our grouping of BCEAO's sector names) | The section 6 page states the grouping |
| D9 | **G1.10 stays strict** | Cut the election rules and the 2024 election date from s1-facts-table, s1-timeline-events and s1-income-timeline, and drop their "no other election details" lines (F-20261118-1) |
| D10 | **"Top quarter" means rank / N of 0.25 or less**, stated on the page | Section 2 recomputes the count and the page uses the swap wording (F-20261118-2) |
| D11 | **No internal ids (G1.x, T1.x) in chart text.** Plain words instead | One fix per section: F-20261118-1 (s1), -2 (s2), -3 (s7), -4 (s9), -5 (s3, s4, s5, gravity) |
| D12 | **Gravity headline is OLS** (her Problem Set 1 template), PPML as the robustness check | The gravity page leads with OLS |
| D13 | **Keep wigs (HS 67) in the top five RCA products** | The section 4 page says why a small product can have a high RCA |
| D14 | **G1.8 corrected to 14 partners** (0.15% of trade) | No chart changes |
| D15 | **Keep Mali as a peer, with the caveat** on its 2003 and 2024 BACI figures | Nothing to change |
| D16 | **Two data fixes:** manifest rows for the six `data/clean/gvc_*` files, and "tonnes" not "thousand tonnes" in `t18_case_study_quick_metrics.csv` | F-20261118-6 |
| D17 | (a) **Name every tied WGI dimension** in section 2 (F-20261118-2). (b) **Keep the Fort and Costa Rica/Intel mentions** on the section 1 and 2 pages. (c) **Leave Guinea-Bissau's suspension off the section 7 page** until Ramondo answers G1.9. (d) **"of these 15" added to the AfCFTA sentence** in the section 7 script (F-20261118-3) | As listed |
| D18 | Nothing else flagged | None |
