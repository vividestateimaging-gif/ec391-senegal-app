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


## Gate 3 (approved by Cayden, Sun Nov 29 2026)

Context: `reviews/gate3-questions.md` (items 1 to 18) and `reviews/gate3-review.md`. Cayden's answers: `inbox/processed/gate3-notes.md`. His "Our take" notes went into `AI-CHECKS.md` the same night. Priority if time is short: items 1 to 3, then 15, then 10 to 12, then the rest. Everything lands before Packet 3 goes out on Thu Dec 3.

| # | Decision | What agents do |
|---|---|---|
| G3.1 | **Delete the s9 sentence crediting the BCEAO March 2026 report with the first LNG shipment**, and drop that report from the E12 sources of s1-timeline-events | F-20261129-5 |
| G3.2 | **E12 keeps ANSD and BCEAO's 2024 report as its sources.** The World Bank June 2024 update is cited only for the expectation, if at all | F-20261129-5 |
| G3.3 | **Use DESTA's wording for Mauritania:** DESTA's list of treaties records its ECOWAS withdrawal in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample. No regression change | F-20261129-6 |
| G3.4 | **D2 widened.** Section 9 may use IMF, World Bank or BCEAO GDP for all its ratios (debt, current account, revenue, fiscal balance, exports, trade balance, net FDI, primary income), footnoted on every chart. The IMF's 2025 net FDI of 3.3% of GDP on home and section 6 is covered too, labelled as the IMF's ratio. Reason: switching to WDI GDP means recomputing sections 9 and 6, and WDI has no 2025 levels | Nothing on the site changes. The s9 line "We reviewed this exception and kept it" is now backed by this row |
| G3.5 | s9-fiscal-balance says the WEO deficit is **"close to"** the IMF staff figure, not "matching" | F-20261129-5 |
| G3.6 | **Credit the WTO RTA database** for WAEMU's customs-union date (1 Jan 2000) on s7-integration-stages. Building the bloc dates from `data/clean` instead of `config/peers.json` is skipped for now | F-20261129-9 |
| G3.7 | Add the nine missing B-READY topic sources to s2-bready-topics | F-20261129-9 |
| G3.8 | **Map UNCTAD code 736 to SDN** so the Sub-Saharan FDI line includes Sudan for 2003 to 2011 | F-20261129-8 |
| G3.9 | s6-debt-share-stock **cites Ghana's 2024 value** (its 2025 point is a rescaled copy of 2024) | F-20261129-8 |
| G3.10 | **Add the year** wherever page text gives a number without one (home, s4, s5) | F-20261129-6 (s5), F-20261129-7 (s4), F-20261129-10 (home) |
| G3.11 | s9-debt **names the IMF series** (IMF analytical group, not the WEO region) | F-20261129-5 |
| G3.12 | **All four claim caveats:** home oil and gas wording, s7 7.7 "until ECOWAS settles the terms of its future relationship with them", the s6-rank-exclusions UK row label PDF p.30, and the Methods host list mirrors `SOURCES.md` | F-20261129-10, F-20261129-9, F-20261129-8, F-20261129-11 |
| G3.13 | **Clearances:** Cayden asks Ramondo at office hours on Tue Dec 1 (A1 was never sent, confirmed by Cayden Nov 29 23:32 in `inbox/processed/ramondo-status.md`. He emails her Mon Nov 30 too, so this is the first time she hears them). **If there is no answer by Wed Dec 2 at 6pm, the fallbacks become final** and every pending-clearance tag, banner and "waiting for the professor" line comes off. If her answer arrives, it is applied as a Ramondo reply instead | F-20261129-12 and F-20261129-13 (from Thu Dec 3) |
| G3.14 | "Our take" written by Cayden for 14 candidates, copied into `AI-CHECKS.md` Nov 29. The 11 round-4 candidates (`reviews/ai-checks/T5.1-r4.md`, `T5.2-r4.md`, `T5.3-r4.md`) still have no take | None |
| G3.15 | **Fix the three chart defects:** the RCA heatmap prints the true value (the cap is for colour only), the radar's bottom label is not clipped at laptop width, and each footnote's first sentence shows without a click | F-20261129-7 (heatmap data), F-20261129-11 (app) |
| G3.16 | **RCA at HS 4** for the top five and the decade shift, keeping the chapter heatmap for peers | F-20261129-7 |
| G3.17 | **Fold each "A note on the data" block**, and put the case study's watch table right after the verdict | F-20261129-11 (fold), F-20261129-5 (watch table) |
| G3.18 | **Small fixes:** shorten the seven notes over 1,500 characters (and the two takeaways over 600), one legend entry per country on the FDI charts, drop the confidence-interval sentence from gravity-peer-distance-elasticity | F-20261129-5, -6, -7, -8, -9, -11 |
| G3.19 | **Schedule moved earlier** (Cayden, Nov 29): Packet 2 out Mon Nov 30 (replies by Wed Dec 2, 11:59pm), office hours Tue Dec 1, T6.3 recheck and Packet 3 Thu Dec 3 (replies by Fri Dec 4, 11:59pm, no reply counts as approval), freeze and submit Sat Dec 5, fallback Tue Dec 8, deadline Fri Dec 11, 11:59pm | Queue dates updated |

## D-final: the 12 open decisions (Cayden, Tue Dec 1, 5:32pm. Applied Mon Dec 7)

Context: `inbox/processed/decisions-2026-12-01.md`, from the questions in `queue/NEEDS-YOU.md` (Nov 30). Packet 2 was sent and approved by the group (Cayden, Dec 7). New calendar (Dec 7): office hours Tue Dec 8 9:30 to 11:30am ET, clearances final Tue Dec 8 6pm ET if she has not answered (G3.13 cut-off moved), Packet 3 out Wed Dec 9 with replies by Thu Dec 10 12pm ET, freeze, bundle and upload Thu Dec 10, deadline Fri Dec 11 11:59pm.

| # | Decision | What agents do |
|---|---|---|
| DF1 | **Tighten the s3 bridge** ("the partner patterns of 3.4 and 3.5") | F-20261207-4 |
| DF2 | **Add the BCEAO chronology (PDF p.86) as a second source** for WAEMU's 1 Jan 2000 customs union, next to the WTO (widens G3.6) | F-20261207-2 |
| DF3 | **Restore the BCEAO LNG sentence** in s9 (para 112, PDF p.44 of the March 2026 report). This reverses G3.1, which rested on a checker error. The report also goes back among E12's sources on s1-timeline-events, since G3.1 dropped it for the same reason (orchestrator's reading, Cayden can object) | F-20261207-1 (s9), F-20261207-5 (E12) |
| DF4 | **Skip** the BACI HS 4 re-download. Section 4 HS 4 ranks stay West African only | None |
| DF5 | **Add rules of origin to 7.2**, from approved sources only (WAEMU's 30% community value added rule, WTO 2017 review para 3.35). Nothing that rests on a pending-clearance source | F-20261207-2 |
| DF6 | **Add Ghana as the Dutch disease comparison** in section 9, from data already on approved sources. Skip the complexity rank and remoteness | F-20261207-1 |
| DF7 | **Keep G1.10 strict** (no change of government in section 1) | None |
| DF8 | **Say hairpieces**, not wigs, for HS 67 (D13 still keeps it in the top five) | F-20261207-3 |
| DF9 | **Short names on the page**, official names kept in the chart note | F-20261207-3 |
| DF10 | **Plain words everywhere:** no file paths or internal ids in chart notes, source names, labels, takeaways or page text, and none on the Methods page prose | F-20261207-1 to -6 |
| DF11 | Home page years, the three oil and gas dates and the phosphoric acid sentence are **fine as is** | None |
| DF12 | The World Investment Report 2026 switch for the FDI exclusions table is **fine as is** | None |

## Clearances final (Cayden, Tue Dec 8, 2:15pm ET)

Context: `inbox/processed/ramondo-reply.md`. Ramondo has not answered the source questions. Cayden: "use the fallbacks", now, without waiting for the 6pm cut-off. This applies G3.13. It is not a Ramondo reply, so no source is rejected and nothing leaves the validator's host list by her ruling.

| # | Decision | What agents do |
|---|---|---|
| C1 | **G1.6 final: both poverty lines stay**, $3.00 as main and $2.15 alongside, clearly labeled, never in one chart. No longer pending | F-20261129-12 drops the pending tags and states the choice in one plain footnote |
| C2 | **G1.8 final: gravity distances stay great-circle distances between capitals from World Bank coordinates.** CEPII is not used | F-20261129-12 |
| C3 | **G1.9 final: the official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, FAOLEX) are not relied on.** Facts that rest only on them use the approved fallback in `SOURCES.md` (BCEAO chronology, WTO RTA and preference databases, WTO 2017 review) or are cut | F-20261129-12 |
| C4 | **Methods page disclaimer.** The "waiting for the professor" block is replaced (not just deleted) by a short plain-words "About our sources" note that lists the six items we did not get cleared and says what the site uses instead, true to what F-20261129-12 actually changed. The site-wide pending banner and badges come off | F-20261129-13 |
| C5 | **Group review Wed Dec 9, 3pm ET is a soft deadline, not the submission.** Site final-candidate, redeployed and Packet 3 built by Wed 12pm ET. No freeze (T6.5) or bundle (T7) until Cayden marks P3-SEND done. Deadline stays Fri Dec 11, 11:59pm ET, and Cayden uploads himself (`inbox/processed/group-review.md`) | Queue notes updated |

## Three section 7 facts restored (Cayden, Tue Dec 8, 5:19pm ET)

Context: `inbox/processed/s7-restore-approved.md`. An exception to G3.13 and C3 for these three facts only. Everything else C3 cut stays cut.

| # | Decision | What agents do |
|---|---|---|
| R1 | **Restore three s7 facts.** (1) AfCFTA: Senegal ratified it on 12 March 2019 and does not yet trade under AfCFTA preferences, because its tariff schedule is not yet in national law. Source it first from an approved organization (IMF SIP/2025/071, IMF Country Report 25/111, or a World Bank or WTO document). If one supports it, no disclaimer. Otherwise the AU and AfCFTA Secretariat, with the disclaimer. "Only Ghana and Nigeria of the 15 trade under AfCFTA so far" may come back if it fits in one sentence. (2) AGOA extended to 31 Dec 2028 by Public Law 119-103 (signed 2 Sept 2026), citing the public law (Congress or govinfo), with the disclaimer. (3) Law 2017-07's 3% tax on zone firms' sales inside Senegal and losing approval for missing the export threshold, citing the Journal officiel via FAOLEX, with the disclaimer, and its s7-sez-regime row back | F-20261208-1 |
| R2 | **Leave out:** the ECOWAS chair, the USTR poultry quote (the ban stays, sourced to the WTO), the AfCFTA zone-goods rule, the ECOWAS exit-goods statement, the July 2026 bilateral-deals warning, and the AfCFTA stage column | None |
| R3 | **Disclaimer.** Inline right after each restored fact, always the same words: "(official text, outside the course's approved source list)". The same line in the note of every chart that uses them. The validator and chart schema allow these hosts again for these rows only, and every number in every chart still comes from an approved source. Methods "About our sources" gains one or two plain sentences: three facts in section 7 (AfCFTA status, AGOA's end date, the zone tax) are dates and legal terms from official texts not on the approved list, labeled where they appear, and no number or chart value depends on them | F-20261208-1 (s7, validator, schema), F-20261208-2 (Methods), DEPLOY-1208 |
