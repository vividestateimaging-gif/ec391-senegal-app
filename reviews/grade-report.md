# Grade report: EC391 Senegal Country App, graded as Professor Ramondo would

Task T6.3 (final full recheck), part T5.3. Grader: Claude (Fable 5.1), run 2 after a usage-limit cut-off. Date: Tue Dec 9 2026, about 1pm ET.

What was graded: the live site https://ec391-senegal-app.vercel.app (byte-identical to `app/dist/`, deploy commit f252922 of Dec 9 12:12), `content/*.md` (11 files), `charts/*.json` (149 files), and screenshots of all 13 routes at laptop (1440 px) and phone (390 px) width in `reviews/wave6/screens/r5_*` (page tiles, 149 chart cards, 22 phone chart cards). Inputs: her guidelines (text in `reviews/wave6/scratch/r5_guidelines.txt`), `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `DECISIONS.md`. Audit scripts and outputs: `reviews/wave6/scratch/r5_grade_chart_audit.py` (chart files), `r5_shots.mjs` and `r5_grade_render_summary.py` (what the browser shows), `r5_shots_charts.mjs` (the /charts route).

Rendering facts, for the record: 0 console errors, 0 failed requests, 0 horizontal overflow at 390 px, all 149 figures reach state "ready", a From class box on every section page, and the three labeled official-text facts are the only sources outside her list. The live WTO country page was checked today: the latest Trade Policy Review of Senegal is 25 October 2017 (earlier ones 2009 and 2003), so the site's "newest review dates from 2017" holds.

## 1. Score on the visible 80%

| Criterion | Weight | Score | Why not full marks |
|---|---|---|---|
| Data quality (sources used, quality of visuals) | 25 | **23** | Every one of the 149 charts is built by our code from a raw file, with axis labels, units, footnote, source URL and date, takeaway, and a global and regional rank wherever an index is involved. Deductions: three facts rest on official texts she never cleared (labeled, but she said "when in doubt, ask", and the answer was not waited for), the pages are very long and text-dense (the trade page draws 32 charts, the case study runs about 4,900 words), and small inconsistencies a careful reader catches: 12 chart files spell "Cote d'Ivoire" without the accent while the page and the peer switcher use "Côte d'Ivoire", and the same 2025 growth rate carries two world ranks (20 of 186 on the macro page, 21 of 194 on the case study page). |
| Depth of trade and FDI analysis (RCA, GVC, ...) | 35 | **32** | RCA at chapter and HS 4 level with peers and world ranks, the decade shift, the fuel-share arithmetic, a Heckscher-Ohlin test with two abundance measures and a Bangladesh and Viet Nam comparison, TiVA backward and forward participation with the Eora conflict shown, a gravity regression on her Problem Set 1 template with PPML, year-by-year elasticities and residuals, FDI by instrument, source, entry mode and motive with a stated rank rule, tariffs, preferences, rules of origin, BITs and restrictions. Deductions: five rubric rows are only partly answered, all for want of data and all stated honestly: 6.2 names investor countries but not firms (the firm names from IMF 19/28 and BCEAO Box 3 sit on the case study page only), 6.3 shows BCEAO's 2024 debt-inflow split and the WAEMU stock instead of Senegal's stock by sector, 6.6 has no outward sectors, 7.4 rests on a 2012 inventory, 7.6 cannot measure the zones' role in FDI. OEC's Economic Complexity Index, which her guidelines name, is not used. |
| Appropriateness of case study and country generalities | 20 | **18.5** | The case study is distinctive (first oil under a euro peg, into a hidden-debt crisis), argued with own data through each Dutch disease channel, tied to four class concepts, with Ghana as a comparison, eleven stated limits and a what-to-watch table. Sections 1 and 2 answer every generality with a regional comparison and both ranks. Deductions: the case study is long and its verdict is necessarily "nothing yet" after 19 months, and the growth-rank duplication above lives partly here. |
| Group management (confidential survey) | 20 | not graded | Not visible to this grader. |

**Arithmetic:** 23 + 32 + 18.5 = **73.5 of the 80 visible points**, which is **73.5 / 80 x 100 = 91.9, call it 92 of 100** on the part she grades from the site.

Sensitivity: if she rejects the three labeled official-text facts outright, data quality drops by 1 (72.5 of 80, 91 of 100). If she grades the length harshly, another 1 (89 of 100). If the five fixes below land, about 76.5 of 80 (96 of 100).

## 2. The five changes that would raise the score most

Ranked by points gained. "Under 1 hour" means text or config plus a rebuild and redeploy. None of the five needs Cayden himself unless a download asks for a login (noted where that can happen).

| # | Points | Change | Where | Time | Who |
|---|---|---|---|---|---|
| 1 | +1.0 (depth, rows 6.2 and 6.5) | Name the foreign firms. Her row 6.2 asks "which foreign firms are most present?" and the site answers with countries only, while two approved sources already cited on the case study page name the operators: IMF Country Report 19/28, Table 1 (Woodside, Cairn, FAR and Petrosen at Sangomar, BP, Kosmos and Petrosen at GTA, with shares at the time) and BCEAO's 2024 balance of payments report, Box 3 (Woodside, MODEC and Subsea7, with local spending). Add one "Which firms" paragraph to 6.2 and one sentence to 6.5, and add the names to the note of the source chart. | `content/s6.md` section 6.2 and 6.5, `charts/s6-stock-by-source.json` note (via `analysis/s6`) | under 1 hour | agent |
| 2 | +0.75 (data quality, visuals) | Cut the reading load without cutting content. Fold 8 to 12 secondary charts into the existing "More detail" line so each question leads with one or two charts: s3-goods-balance-peers, s3-services-share, s3-partner-hhi-imports, s2-wgi-rule-of-law, s2-lpi-trend, s6-outflows-gdp, s6-stock-source-trend, s7-bits-timeline, s7-investment-provisions, s9-monthly-tonnes, s9-ghana-real-rate, s5-eora-peers-split. Also move the 14 historic rows of the agreements table (Yaounde, Lome, UDAO, UDEAO, CEAO, the 1975 ECOWAS treaty) under the five live ones, or into a second "History" table. | `app/src/lib/pages.ts` (MORE_DETAIL_CHARTS set) for the folds, `analysis/s7` for the agreements table | folds under 1 hour, table split 1 to 2 hours | agent |
| 3 | +0.5 (data quality, polish) | Four consistency fixes in one pass: (a) spell "Côte d'Ivoire" with the accent in the 12 chart files that lack it (s3-openness, s3-openness-rank, s3-exports-imports-gdp is fine, s3-goods-balance-peers, s3-services-balance-peers, s3-commodity-shift, s3-concentration-table, s3-baci-vs-wdi, s3-partner-hhi-exports, s3-partner-hhi-imports, s3-current-account, s3-services-share, gravity-peer-distance-elasticity); (b) one world rank for 2025 growth: keep the WDI rank (20 of 186) on the macro page and make the case study's ranks table say "see section 2" for the headline growth row instead of a second rank from the IMF file; (c) give s1-enrollment a rank field (primary 173 of 191 and 34 of 41 are already in the text) so its card carries the rank line like every other index chart; (d) the s3-openness subtitle names four comparators but the chart draws five (World is drawn too). | `analysis/s3` and `analysis/gravity` label strings, `content/s9.md` ranks table, `charts/s1-enrollment.json` via `analysis/s1`, `charts/s3-openness.json` subtitle | under 1 hour | agent |
| 4 | +0.5 (depth, row 7.4) | Bring the non-tariff picture forward from 2012. Add one small table of Senegal's SPS and TBT notifications to the WTO by year (WTO ePing or I-TIP, on wto.org, an approved host) beside the 2012 TRAINS inventory, so the page shows what Senegal has notified since, and say in one sentence whether the 2012 pattern (food-safety rules dominate, licences rare) still holds. | new chart `s7-ntm-notifications` via `analysis/s7`, `content/s7.md` section 7.4, `data/MANIFEST.csv` | 2 to 3 hours | agent; Cayden only if the WTO portal asks for a login |
| 5 | +0.5 (depth, rows 4.1 and 4.2) | Add the Economic Complexity Index as the cross-check her guidelines name ("OEC for pre-computed RCA and ECI"; `SOURCES.md` approves OEC for exactly this). One table with Senegal's ECI rank and the three peers' for the latest year and ten years earlier, and one sentence in 4.2 on whether complexity fell as exports moved toward minerals and fuels. | new chart `s4-eci-rank` via `analysis/s4`, `content/s4.md` section 4.2, `data/MANIFEST.csv` | 1 to 2 hours | agent; Cayden saves the CSV by hand if oec.world asks for an account |

Smaller wins, each about +0.25 and each under 2 hours: the number of special economic zones in Senegal from UNCTAD's World Investment Report 2019 SEZ tables (already an approved, cited source) for s7-sez-regime, row 7.6; a recheck of bceao.int for the 2025 balance of payments report, which the site says was not posted at download time, to explain the 0.10% of GDP inflow of 2025 (s6-inflows-usd, row 6.1).

Only Cayden can do: upload the site link with `prompt-log/PROMPTS.md` and `AI-CHECKS.md` (row G4), and, if he wants the one-point risk gone, send Ramondo the three labeled official-text facts once more before Friday and drop them if she objects (rows 7.2, 7.3, 7.6, `DECISIONS.md` R1 to R3).

## 3. Every rubric row: answered, partly answered or missing, and where

| Row | Requirement | Status | Where, and what is missing |
|---|---|---|---|
| G1 | Own figures from raw data | answered | 149 charts, each from a script in `analysis/` over `data/clean/`; the Methods page shows the chain and the data dictionary from the manifest |
| G2 | Rankings, global and regional | answered | Every index chart carries "N of M" both ways with "1 = ..." stated: s2-index-ranks, s2-macro-ranks, s3-openness-rank, s3 HHI charts, s4-endowments-table, s4-top5-rca, s5-rank-table, s6-rank-table, s7-tariff-ranks, s9 ranks table |
| G3 | Approved sources only | answered with one exception | All hosts approved except three dates and legal terms from au.int, au-afcfta.org, govinfo.gov and faolex.fao.org, labeled "(official text, outside the course's approved source list)" in s7-agreements, s7-integration-stages, s7-bloc-members, s7-sez-regime and the page text, and explained on Methods |
| G4 | Markdown file with the link | pending | The prompt log and AI checks are on the Prompt Log page and downloadable. Cayden uploads them with the link |
| G5 | Axes, units, footnotes, source on every figure | answered | 149 of 149 chart files carry them, and the render audit shows them on every card |
| G6 | Analyze AI output critically, prompts in Markdown | answered | 346 logged prompts, 40 entries in AI-CHECKS.md with "Our take", shown on the Prompt Log page |
| 1.1 | Geography, population, language, political system, capital | answered | s1-facts-table and 1.1 text, with population ranks |
| 1.2 | Historical trajectory, phases, breaks | answered | s1-income-timeline, s1-growth-decomposition, s1-phases-table, s1-timeline-events, s1-income-peers |
| 1.3 | HDI, life expectancy, literacy, education vs region | answered | s1-hdi-trend, s1-human-development-table, s1-life-expectancy, s1-literacy, s1-enrollment, all with both ranks |
| 2.1 | GDP USD and PPP, per capita, real growth, 20 years | answered | s2-gdp-levels, s2-gdp-peers, s2-gdp-per-capita-usd and -ppp, s2-real-growth, s2-macro-ranks (2005 to 2025) |
| 2.2 | $2.15 poverty, Gini | answered | s2-poverty-215 (her line) and s2-poverty-300 (current line), s2-gini, survey break explained |
| 2.3 | Doing Business or B-READY rank and score vs region | answered | s2-bready-pillars, s2-bready-topics, s2-doing-business as old context |
| 2.4 | WGI six dimensions, radar or table | answered | s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law |
| 2.5 | CPI rank and trend | answered | s2-cpi-trend, s2-cpi-ranks |
| 2.6 | LPI | answered | s2-lpi-components, s2-lpi-ranks, s2-lpi-trend (2018 is Senegal's latest, said so) |
| 2.7 | Global and regional rank on each index, what it implies | answered | s2-index-ranks with an implication column, section 2.7 text, home page table |
| 3.1 | Openness over time vs peers | answered | s3-openness, s3-openness-rank, s3-exports-imports-gdp |
| 3.2 | Trade balance, goods and services separately | answered | s3-goods-balance, s3-services-balance, peers charts, s3-current-account |
| 3.3 | Export and import structure by product | answered | s3-export-structure, s3-import-structure, s3-top-exports, s3-top-imports, 2025 from Comtrade |
| 3.4 | Major trading partners | answered | s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs |
| 3.5 | Geographic concentration | answered | s3-partner-hhi-exports and -imports with both ranks, s3-concentration-table |
| 3.6 | 20-year evolution of the mix | answered | s3-composition-shift-table, s3-commodity-shift, s3-services-share, fuel charts |
| 3.7 | Does trade follow gravity | answered, beyond the brief | gravity-coefficients (OLS on her template, PPML check), predicted vs observed, distance scatter, year-by-year, residuals, peer elasticities |
| 4.1 | RCA by sector vs 2 to 3 peers | answered | s4-rca-heatmap (slider), s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-top5-rca-hs4, s4-chapter-detail |
| 4.2 | Shift over the past decade | answered | s4-rca-senegal-trend, s4-rca-shift-table, s4-rca-shift-hs4, s4-rca-fuels-effect. ECI not used (fix 5) |
| 4.3 | Labour, capital or resource rich, with evidence | answered | s4-capital-per-worker, trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share, s4-endowments-table |
| 4.4 | Does RCA match H-O | answered | 4.4 text, s4-labour-rca-lpi (Bangladesh, Viet Nam, LPI ranks) |
| 4.5 | What exporters look like (optional) | missing, optional | No firm-level data in any approved source, stated on the page |
| 5.1 | Value added vs gross exports, foreign content | answered | s5-value-added-vs-gross, s5-foreign-content-share, s5-sectors-foreign-content |
| 5.2 | GVC participation, backward and forward | answered | s5-participation-sen-civ, s5-rank-table, s5-ssa-participation, Eora peers with warning |
| 5.3 | Upstream or downstream | answered | s5-forwardness-country, s5-sources-disagree box, s5-forward-foreign-industries |
| 5.4 | Most integrated sectors | answered | s5-wb-sectors-table, s5-forwardness-sectors, s5-sectors-table |
| 6.1 | FDI inflows % GDP, 15 to 20 years | answered | s6-inflows-gdp (2003 to 2025), s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table. 2025 point unexplained, labeled preliminary |
| 6.2 | FDI stock by source country, which firms | partly | Countries: s6-stock-by-source, s6-stock-source-trend, s6-stock-source-mirror. Firms: not named on this page (fix 1) |
| 6.3 | FDI stock by sector | partly | No source publishes Senegal's stock by sector (searches listed). Substitutes: s6-flows-by-sector (2024 debt inflows), s6-waemu-stock-by-sector |
| 6.4 | Greenfield vs M&A | answered | s6-greenfield-ma, s6-greenfield-ma-peers |
| 6.5 | What the sector pattern says firms look for | answered | s6-fdi-motives (class concepts), s6-debt-share-stock |
| 6.6 | Invests abroad, where, which sectors | partly | Where: s6-outward-destinations. Sectors: no source, stated |
| 6.7 | Outward FDI relative to GDP | answered | s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table |
| 7.1 | WTO membership, MFN average, peaks | answered | s7-tariff-ranks, s7-tariff-peers, s7-bound-applied, s7-cet-bands, s7-market-access |
| 7.2 | PTAs with partner, year, scope | answered | s7-agreements (DESTA scope and depth), preferences, rules of origin. AfCFTA status and AGOA end date are labeled official-text facts |
| 7.3 | Regional bloc and stage | answered | s7-integration-stages, s7-bloc-members |
| 7.4 | NTMs from TRAINS | partly | s7-ntm-chapters, s7-ntm-coverage, s7-ntm-sectors on the 2012 inventory, flagged as old, licensing from the 2017 WTO review (fix 4) |
| 7.5 | BITs in force, how many, with whom | answered | s7-bits-table (21 of 29, partners listed), s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions |
| 7.6 | SEZs and their role in FDI | partly | s7-sez-regime describes the regime and incentives. The role in attracting FDI cannot be measured from any approved source, stated, with indirect evidence from the 2024 sector split |
| 7.7 | Recent restrictions or controversies | answered | s7-restrictions (export duties and bans, mining code, 2025 arbitration case, ECOWAS exits, poultry ban) |
| 9.1 | One distinctive policy, shock or episode | answered | s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-monthly-tonnes |
| 9.2 | Argued with own data, limits stated | answered | 17 charts, eleven limits, a ranks table, Ghana comparison, what-to-watch table |
| X1 | Gravity regression | done | gravity block on the trade page |
| X2 | Dutch disease with the peg twist | done | case study page |
| X3 | From class box in every section | done | all 8 section pages (the trade page has two, one for gravity) |
| X4 | Peer switcher and year slider | done | 40 charts with the switcher, the RCA heatmap with the slider |
| X5 | Methods page | done | formulas, rank rules, choices, sources, data dictionary, code, AI use |
| X6 | Draft shown to Ramondo | not done | She did not answer the clearance questions (DECISIONS.md C1 to C3) |
| X7 | Submitted | pending | Deadline Fri Dec 11, Cayden uploads |

## 4. Charts and pages missing a label, unit, source, footnote, takeaway or rank

By file (`r5_grade_chart_audit.txt`) and by what the browser renders (`r5_grade_render_summary.txt`):

- Missing axis label, unit, footnote, source URL, download date or takeaway: **none** of the 149 charts. Every card renders its title, question label, takeaway, note, units and sources, and 48 of the 49 tables render with rows (all of them).
- Category x-axis labels with no unit word (acceptable, listed for completeness): gravity-peer-distance-elasticity ("Exporter"), s4-abundance-ratios ("Factor"), s9-monthly-ramp and s9-monthly-tonnes ("Month"), s9-waemu-inflation ("Period").
- Index charts without a global and regional rank in the card itself: **s1-enrollment** (the ranks are in the page text and in s1-human-development-table, but the card has no rank line). Every other index chart carries one: 42 charts have a rank field and 61 carry "N of M" text.
- Ranks that are regional only, with the reason stated on the chart: s9-rer-under-peg (IMF publishes the series for Africa only), s9-growth-split non-oil growth (same), s9-waemu-inflation (the 8 WAEMU countries), s4-top5-rca-hs4 (our HS 4 data cover 15 West African exporters), s5 TiVA ranks (8 Sub-Saharan economies in TiVA).
- No rank by design, with the reason stated: the three s7 NTM charts (inventories are not comparable across countries), s9 export shares and monthly values.
- Pages without a From class box: Home, Answers by question, Methods, Prompt Log, All charts. These are summary and reference pages. All 8 section pages have one.
- Cosmetic: "Cote d'Ivoire" without the accent in 12 chart files (list in fix 3); the s3-openness subtitle omits the World line the chart draws.
- Rendering: no errors, no overflow at phone width, long tables get a "scroll sideways" hint on phones. The element screenshots in `reviews/wave6/screens/r5_chart_*.png` show a flag-stripe band across the top of tall cards. That is a capture artifact of the sticky header, not a site defect. The page tiles show the real view.

## 5. What she would question, in her voice

1. "You cite the African Union, the AfCFTA Secretariat, a US public law and FAOLEX. I never cleared those." The site labels each of the three facts and explains them on Methods, and no number depends on them. Have the answer ready: they were asked for on Nov 30 and Dec 8, they are dates and legal terms, and they can be cut in ten minutes if she objects.
2. "FDI inflows of 15.6% of GDP in 2023 and 0.1% in 2025. One of those is wrong." The 2023 figure is UNCTAD's dollars over World Bank GDP (UNCTAD's own ratio is 13.7%, footnoted). The 2025 figure is preliminary and the site says no approved source explains it, with repayment of the Sangomar loans as a hypothesis. A recheck of BCEAO's 2025 report would settle it (small win above).
3. "Why great-circle distances between capitals instead of CEPII's gravity dataset? And where is the common-language dummy?" Because CEPII Gravity is not on her list and was not cleared, and no approved file lists official languages. She may well say she would have cleared it. The France dummy comes from two World Bank documents, which is defensible.
4. "Your size-and-distance elasticity is -2.4, almost twice my -1.1 to -1.5." The page answers it: the West African neighbourhood loads onto distance until the border and bloc dummies are in, after which it is -1.17, between her two numbers, and PPML gives -0.61. Good answer, keep it.
5. "Hairpieces as Senegal's strongest comparative advantage?" Decision D13 keeps HS 67 in the Problem Set 1 top five and the page explains why a 1.2% product can top an RCA ranking, then repeats the ranking at HS 4 with a 1% floor where phosphoric acid leads. Good answer.
6. "Is Senegal upstream or downstream? You show both." TiVA says downstream in all 28 years, Eora says upstream, and the site follows TiVA because its export base covers 80% of Senegal's exports against 50% for Eora. Good answer, and the kind of source criticism she asks for.
7. "This is WAEMU's FDI stock by sector, not Senegal's." Correct, and labeled as such in the chart title. The honest answer is that no publisher splits Senegal's stock by sector; the 2024 loan split is the nearest thing.
8. "Which foreign firms? You name countries." Fix 1. The names are already on the case study page from approved sources.
9. "Your non-tariff measures are from 2012." TRAINS has nothing newer for Senegal, which the page says. Fix 4 adds what Senegal has notified to the WTO since.
10. "Where is the Economic Complexity Index? I named OEC in the guidelines." Fix 5.
11. "Section 2 ranks 2025 growth 20 of 186 and the case study ranks it 21 of 194." Both pages explain the two files (WDI and IMF), but one headline rank is cleaner. Fix 3b.
12. "No Dutch disease after 19 months is not a finding." The page says exactly that, calls it a verdict so far, lists eleven limits and gives the indicators that would change it. She may still prefer a tighter page: the what-to-watch table and the verdict paragraph are the core, and the rest could sit lower.
13. "Why are the case study ratios on IMF GDP when everything else is on World Bank GDP?" Decision G3.4, footnoted on every chart: the IMF and World Bank publish 2025 debt and current account only as shares of GDP. Fine, but expect the question.
14. "Doing Business was discontinued for data manipulation. Why show it?" Only as dated context next to B-READY, with the World Bank's own statement quoted. Fine.
15. "Mali's 2024 BACI data are incomplete, yet Mali is in your 2024 charts." Caveated on every chart that uses it (D15). Fine.
16. "The pages are long. Which single chart answers each question?" The Answers by question page does this, and each section lead gives the one-line answer. Fix 2 would make the section pages themselves read that way.

## 6. AI-check candidates

This recheck found no AI output on the site that is wrong, as opposed to weak. The checks run and cleared are listed in `reviews/ai-checks/T6.3-T5.3.md` (arithmetic behind the gravity percent effects, the HHI and RCA numbers quoted in the text against the chart cards, the WTO review date against the WTO site, the WTO membership and GATT dates, the agreement dates, the devaluation and peg facts, the Doing Business and LPI ranks). One borderline item is recorded there as a weakness, not an error: section 6 says no approved source gives the home countries of the firms behind the oil project, while the case study page names the firms from approved sources. The statement is narrowly true (names, not home countries) but under-uses evidence the project already holds (fix 1).
