# Grade report: EC391 Senegal Country App, graded as Professor Ramondo would

Task T5.3, round 3 (r3). Written 29 November 2026 by the ramondo-grader checker, which started fresh with no build history.

**What was graded.** The local build in `app/dist/` (built 29 November 2026 11:36 UTC), served on 127.0.0.1:4199 by `reviews/wave5/scratch/r3_shots.mjs` and its resumable twin `r3_shots2.mjs` (the first job was cut off by a usage limit after the All charts page, so the second job re-ran all 12 routes and saved the DOM report after every page) and opened in Google Chrome through `playwright-core` at laptop (1440 x 900) and phone (390 x 844) sizes. Screenshots: `reviews/wave5/screens/r3_*.png` (the Prompt Log sections she will read, AI checks, other tools and how we check AI output, were shot separately by `r3_shot_aichecks.mjs`). Every one of the 144 chart files was audited by `reviews/wave5/scratch/r3_chart_audit.mjs` (output `r3_chart_audit.md`), and every page text in `content/*.md` was read against those files. Her guidelines PDF (`GUIDELINES_country_app_F26_v2.pdf`) was read through a text extraction (`r3_guidelines_text.txt`), and every requirement in it matches a row of `RUBRIC-CHECKLIST.md`. The live Vercel URL was not judged, as instructed.

**Rendering check** (DOM report `reviews/wave5/scratch/r3_dom_report.json`, summary `r3_dom_summary.md`, 24 passes: 12 routes at two sizes). All 12 routes load at both sizes. 149 chart cards across the nine content pages (144 chart files, the home page repeats five), every one in the ready state, 0 in an error state at either size, and every rendered card carries its takeaway, units line, footnote and at least one source link. Every section page has a From class box with 3 to 7 items (the trade page has two, one for the gravity block). Home, Methods, Prompt Log and All charts have none, which is right. The All charts route is an index table of all 144 files grouped by page, with type and file name, readable on the phone. Em dashes and semicolons: 0 on every route. Internal task ids: none in page or chart text. They appear only inside the verbatim prompts on the Prompt Log page (T1.1, T2.3 and so on), which a raw log cannot avoid. Two things a reader will notice: the WGI radar (`s2-wgi-radar`) shows no axis titles on screen because it is a polar chart (dimension names around the rim, a 0 to 100 scale, and the units line under it), and the phrase "pending clearance" appears 36 times in the body of the trade policy page and 10 times on the trade page. One browser console warning (series labels on `gravity-peer-distance-elasticity`, a bar chart) is not visible to her.

---

## 1. Score on the visible 80%

| Criterion | Weight | Score | Why |
|---|---|---|---|
| Data quality (sources used, quality of visuals) | 25 | **22.5** | Every chart is built by project code from a raw file in the manifest, and every chart card shows axis labels with units, a takeaway, units, a footnote, and each source with a link and download date. Only approved sources, with 13 charts on five not-yet-cleared official sources marked as pending. Visuals are clean and consistent on laptop and phone. Deductions: pages are very heavy (the trade page is 32 charts and 45,000 px tall, chart notes run to 1,000 to 3,300 characters), the AI-checks file shown on the Prompt Log page has no entries, and section 7's agreements, bloc, integration, restrictions and SEZ tables rest partly on sources she has not cleared. |
| Depth of trade and FDI analysis (RCA, GVC, ...) | 35 | **31.5** | RCA at chapter and broad-group level against three peers with world and regional ranks, a ten-year shift table, the oil-in-the-denominator effect, a Heckscher-Ohlin test with Bangladesh and Viet Nam as the benchmark, PWT endowments, TiVA plus Eora plus World Bank GVC measures with a "sources disagree" box and sector detail, FDI by instrument, source (official and mirror), greenfield versus M&A, motives and outward FDI with a stated rank rule, a gravity regression (OLS as in her problem set, PPML as the check, residuals, peers, class benchmarks), and a full policy section (bound versus applied, CET bands, market access, DESTA scope, NTMs, BITs, SEZ regime, restrictions). Deductions: FDI stock by sector is a proxy (2024 debt inflows plus the WAEMU bloc stock), outward FDI has no sector split, the SEZ role in FDI cannot be measured, the gravity model has no multilateral-resistance or remoteness control, and the OEC ECI cross-check her data tip names is not used. |
| Appropriateness of case study and country generalities | 20 | **18.0** | The case study (oil arriving under the CFA peg into a hidden-debt crisis) is distinctive to Senegal, argued from ANSD monthly data, Senegal's own Comtrade report, BCEAO, IMF and World Bank files, with the peg's effect on the Dutch disease test spelled out, ten stated limits and a what-to-watch table. The profile and macro pages answer every generalities row with a global and regional rank. Deductions: the verdict rests on 19 months of production and no comparison case is used, although Ghana, a peer on every other page, started oil in 2011 with a floating currency and would show what the shut nominal channel looks like when it is open. |
| Group management (confidential survey) | 20 | not graded here | |

**Arithmetic.** 22.5 + 31.5 + 18.0 = 72.0 of 80 visible points. **72.0 / 80 = 90.0 out of 100 on the visible 80%.**

Downside if nothing changes: if she rejects the five pending official sources and reads the empty AI-checks section as "no critical review", data quality drops to about 20.5 and the visible score to about 87.5.

---

## 2. The five changes that would raise the score most

Ranked by points gained on the visible 80%. "Only Cayden" marks what an agent cannot do.

| Rank | Points | Change | Where |
|---|---|---|---|
| 1 | +1.5 (data quality) | **Fill `AI-CHECKS.md`.** The Prompt Log page shows "AI checks" with no entries and a note that candidates wait in the repository. She grades whether AI output was analyzed critically, and an empty file reads as "it was not". Add "Our take" to at least the 10 to 15 strongest candidates in `reviews/ai-checks/` and rebuild. **Only Cayden** can write the takes. | `AI-CHECKS.md` (rendered on `/prompt-log`) |
| 2 | +1.0 (data quality, readability) | **Lighten the pages.** Move secondary or cross-check charts behind a collapsed "More detail" block or to the All charts page, and shorten chart notes to about 400 characters with a "Read the full note" toggle. First targets: on the trade page `s3-baci-vs-wdi`, `s3-structure-2025-comtrade`, `s3-fuel-exports-comtrade`, `s3-services-balance-peers`, `gravity-distance-elasticity-by-year`, `gravity-peer-distance-elasticity`; on the FDI page `s6-stock-source-mirror`, `s6-rank-exclusions`; on the GVC page `s5-eora-gap-check`, `s5-export-coverage`. | `app/src/components/Chart.tsx` (note toggle), `app/src/lib/pages.ts` or `content/s3.md`, `s5.md`, `s6.md` (placement) |
| 3 | +1.0 (case study) | **Add a comparison case to the Dutch disease test.** Ghana's first oil (Jubilee, December 2010) under a floating cedi: plot Ghana's IMF real effective exchange rate, inflation gap and manufacturing share of GDP for 2008 to 2016 beside Senegal's 2022 to 2025, from the same IMF Africa REO and WDI files already in `data/clean/`. It shows the nominal channel the peg shuts, which is the whole point of the "peg twist". One chart, one paragraph. | new chart in `analysis/s9/peg.py` (e.g. `s9-ghana-comparison`), text in `content/s9.md` under "What Dutch disease is" |
| 4 | +0.5 (depth) | **Two cheap depth adds she named in class or in the guidelines.** (a) An OEC Economic Complexity Index rank for Senegal, global and Sub-Saharan, as a one-line cross-check in section 4 (OEC is approved for cross-checks only, so cite the number, never copy a chart). (b) A remoteness control (GDP-weighted average distance of each partner to all other economies) as one more column in `gravity-coefficients`, so the distance elasticity has a multilateral-resistance check. | `analysis/s4/` (new small script, `content/s4.md` 4.1), `analysis/gravity/gravity.py` and `charts/gravity-coefficients.json` |
| 5 | +0.5 (data quality) | **Fix the three visible inconsistencies** listed in `reviews/ai-checks/T5.3-r3.md`: the two "manufactures" shares on the trade page (40.6 to 20.4 versus 41.1 to 22.3, two definitions, no sentence linking them), the 2025 growth rank given as 20 of 186 on the macro page and 21 of 194 on the case study page, and the one takeaway with no number (`s7-integration-stages`). | `content/s3.md` 3.6, `content/s2.md` 2.1 or `content/s9.md`, `analysis/s7/agreements.py` |

Also worth +0.5 but **only Cayden** can do it: get Professor Ramondo's answers on the three pending items (poverty line, CEPII distances, official texts). A yes removes the "pending clearance" label from 13 charts; a no means the fallbacks in `DECISIONS.md` must be switched in before she grades.

---

## 3. Every rubric row: answered, partly answered or missing

Status: **answered** (fully, with the required ranks where an index is involved), **partly** (answered with a stated gap), **weak** (answered but on thin or old data), **missing**.

### Guiding principles
| Row | Requirement | Status | Where on the site |
|---|---|---|---|
| G1 | Own figures from raw data, no copied charts | answered | Every chart card ends with "Chart file charts/x.json, made by analysis/y.py". Methods page, "How the numbers are built". |
| G2 | Rankings, global and regional | answered | 42 charts carry a rank line (global and Sub-Saharan, "of N", direction stated). Rank tables: `s2-index-ranks`, `s2-macro-ranks`, `s3-openness-rank`, `s3-concentration-table`, `s4-top5-rca`, `s5-rank-table`, `s6-rank-table`, `s7-tariff-ranks`, case study "Ranks used on this page". |
| G3 | Approved sources only | partly | All 144 charts cite approved hosts, except 5 section-7 charts that also cite ECOWAS, AU/AfCFTA, USTR/Federal Register and FAOLEX (pending her clearance, labelled). Methods page lists the three pending questions. |
| G4 | Markdown file submitted with the link | partly | `PROMPTS.md`, `OTHER-TOOLS.md` and `AI-CHECKS.md` are on the Prompt Log page with download links. Not yet submitted (due 10 December). |
| G5 | Label axes, units, footnotes, source on every figure/table | answered | Checked on all 144 files and on the rendered cards: axis titles with units on every non-table chart, units line, note, sources with retrieval dates. |
| G6 | Analyze AI output critically, keep prompts | **weak** | Prompt log is on the site (826 KB). `AI-CHECKS.md` has zero entries; the page says candidates wait in the repository. `OTHER-TOOLS.md` is an empty template. |

### 1. Country profile
| Row | Status | Where |
|---|---|---|
| 1.1 Geography, population, language, political system, capital | answered | `s1-facts-table` (15 rows, sourced), text 1.1. Election details deliberately left out (D9). |
| 1.2 Historical trajectory, phases, structural breaks | answered | `s1-income-timeline`, `s1-growth-decomposition`, `s1-phases-table`, `s1-timeline-events` (11 dated, quoted events), `s1-income-peers`. |
| 1.3 HDI, life expectancy, literacy, education vs region | answered | `s1-hdi-trend` (169 of 193, 27 of 48), `s1-human-development-table`, `s1-life-expectancy` (6 of 48), `s1-literacy` (101 of 108, 29 of 35), `s1-enrollment`. |

### 2. Macro, business climate, governance
| Row | Status | Where |
|---|---|---|
| 2.1 GDP USD and PPP, per capita, real growth, 20-year series | answered | `s2-gdp-levels`, `s2-gdp-peers`, `s2-gdp-per-capita-usd`, `s2-gdp-per-capita-ppp`, `s2-real-growth` (2005 to 2025), `s2-macro-ranks`. |
| 2.2 Population below $2.15/day, Gini | answered, pending her preference | `s2-poverty-215` (her line, 9.9% in 2021, 102 of 140, 7 of 40) and `s2-poverty-300` (World Bank's current line) in separate charts, $3.00 shown first. `s2-gini` (36.2, 90 of 151, 14 of 44). |
| 2.3 B-READY / Doing Business rank and score vs region | answered | `s2-bready-pillars`, `s2-bready-topics` (ranks of 100 and of 27 for every pillar and topic), `s2-doing-business` as old context with the discontinuation stated. |
| 2.4 WGI six dimensions, radar or table | answered | `s2-wgi-radar`, `s2-wgi-ranks` (all six, global and regional, 2005 comparison, peers), `s2-wgi-rule-of-law`. |
| 2.5 CPI rank and trend | answered | `s2-cpi-trend` (2012 to 2025), `s2-cpi-ranks` (65 of 182, 6 of 48, with confidence intervals). |
| 2.6 LPI | weak (data) | `s2-lpi-components`, `s2-lpi-ranks` (141 of 160, 28 of 39, 2018), `s2-lpi-trend`. Senegal is not in LPI 2023, stated. |
| 2.7 Global and regional rank on each index plus implications | answered | `s2-index-ranks` (14 rows, each with a "what it means for trade and investment" cell), the top-quarter rule stated on the page and the Methods page. |

### 3. Openness and trade patterns
| Row | Status | Where |
|---|---|---|
| 3.1 Openness over time vs peers | answered | `s3-openness` (71.1%, 107 of 172, 18 of 42), `s3-openness-rank`, `s3-exports-imports-gdp`. |
| 3.2 Trade balance, goods and services separately | answered | `s3-goods-balance`, `s3-services-balance`, peer versions, `s3-current-account`. |
| 3.3 Export and import structure by product | answered | `s3-export-structure`, `s3-import-structure`, `s3-top-exports`, `s3-top-imports` (official HS names), `s3-composition-shift-table`, `s3-structure-2025-comtrade`. |
| 3.4 Major trading partners | answered | `s3-export-partners`, `s3-import-partners` (BACI vs Senegal's own report), `s3-partner-shares`, `s3-export-destinations-blocs`. |
| 3.5 Geographic concentration | answered | `s3-partner-hhi-exports` (62 of 208, 8 of 48), `s3-partner-hhi-imports` (19 of 208, 1 of 48), `s3-concentration-table`. |
| 3.6 20-year evolution: manufacturing, services, commodities | answered, one wording gap | `s3-composition-shift-table`, `s3-commodity-shift`, `s3-services-share`, `s3-fuel-export-share`, `s3-fuel-exports-comtrade`. Two "manufactures" definitions on the page (see section 5 of this report). |
| 3.7 Does trade follow gravity | answered, distances pending | `gravity-coefficients` (OLS and PPML), `gravity-predicted-vs-observed`, `gravity-distance-scatter`, `gravity-distance-elasticity-by-year`, `gravity-partner-residuals`, `gravity-peer-distance-elasticity`. Capital-to-capital distances are the fallback until CEPII is cleared. |

### 4. Specialization and comparative advantage
| Row | Status | Where |
|---|---|---|
| 4.1 RCA by sector vs 2-3 peers | answered | `s4-rca-heatmap` (slider 2003 to 2024), `s4-rca-broad-groups`, `s4-top5-rca` (world and regional rank per chapter), `s4-top5-peers`, `s4-chapter-detail`. |
| 4.2 Has comparative advantage shifted, which direction | answered | `s4-rca-shift-table` (27 chapters, new and lost advantages), `s4-rca-senegal-trend`, `s4-rca-fuels-effect`. |
| 4.3 Labor, capital or resource abundant, with K/L and rents | answered | `s4-capital-per-worker` (145 of 173, 21 of 45), `s4-capital-per-worker-trend`, `s4-abundance-ratios`, `s4-resource-rents` (73 of 197, 33 of 46), `s4-fuel-share`, `s4-endowments-table`. |
| 4.4 Does RCA match H-O | answered | Text 4.4 plus `s4-labour-rca-lpi` (Bangladesh and Viet Nam benchmark, LPI beside RCA). Honest "partly" verdict. |
| 4.5 What exporters look like (optional) | missing (no data, stated) | Text 4.5 says no approved firm-level source exists. |

### 5. Global value chains
| Row | Status | Where |
|---|---|---|
| 5.1 Value added vs gross exports, foreign content | answered | `s5-value-added-vs-gross`, `s5-foreign-content-share` (27.0%, 42 of 80, 1 of 8), `s5-sectors-foreign-content`, `s5-sectors-table`. |
| 5.2 GVC participation, backward and forward | answered | `s5-participation-sen-civ`, `s5-rank-table` (54 of 80, 4 of 8), `s5-ssa-participation`, `s5-eora-peers`, `s5-eora-peers-split`, `s5-export-coverage`, `s5-eora-gap-check`. |
| 5.3 Upstream or downstream | answered | `s5-forwardness-country` (-0.15, 47 of 80, 8 of 8), `s5-sources-disagree` box, `s5-forward-foreign-industries`. |
| 5.4 Most GVC-integrated sectors | answered | `s5-wb-sectors-table` (19 sectors), `s5-forwardness-sectors`, `s5-sectors-table`. |

### 6. Foreign direct investment
| Row | Status | Where |
|---|---|---|
| 6.1 FDI inflows % GDP, 15-20 years | answered | `s6-inflows-gdp` (2003 to 2025, 2025 preliminary and drawn apart), `s6-inflows-usd`, `s6-inflows-by-instrument`, `s6-rank-table`, `s6-rank-exclusions`. |
| 6.2 FDI stock by source country | answered | `s6-stock-by-source` (official 2022 and mirror 2024), `s6-stock-source-trend`, `s6-stock-source-mirror`, `s6-inward-stock-gdp` (64.1%, 35 of 144, 10 of 41). |
| 6.3 FDI stock by sector | **partly** | No source publishes Senegal's stock by sector (search listed). Proxies: `s6-flows-by-sector` (2024 intercompany-loan inflows by sector) and `s6-waemu-stock-by-sector` (the bloc). |
| 6.4 Greenfield vs M&A | answered | `s6-greenfield-ma`, `s6-greenfield-ma-peers` (3.6% of GDP, 37 of 142, 16 of 41). |
| 6.5 What foreign firms are looking for | answered | `s6-fdi-motives` (own grouping, stated), `s6-debt-share-stock`. Resource-seeking first, market-seeking second, no export platform. |
| 6.6 Does Senegal invest abroad, where, which sectors | **partly** | `s6-outward-destinations` answers where (80% in Sub-Saharan Africa). No sector split exists, stated. |
| 6.7 Outward FDI relative to GDP, significant income? | answered | `s6-outward-stock-gdp` (3.5%, 86 of 129, 12 of 32), `s6-outflows-gdp`. Answer: small, host far more than owner. |

### 7. Trade policy and agreements
| Row | Status | Where |
|---|---|---|
| 7.1 WTO membership, MFN average, peaks | answered | `s7-tariff-ranks` (12.0%, 95 of 132, 10 of 36, peaks 38.6%), `s7-tariff-peers`, `s7-bound-applied`, `s7-cet-bands`, `s7-market-access`. |
| 7.2 PTAs: partner, year, scope | answered, part pending | `s7-agreements` (20 rows, DESTA scope and depth, WTO dates). AfCFTA trading status and AGOA extension rest on pending sources. |
| 7.3 Regional bloc and stage of integration | answered, part pending | `s7-integration-stages`, `s7-bloc-members`, `s7-cet-bands`. |
| 7.4 NTMs: SPS, TBT, licensing | **weak (2012 data)** | `s7-ntm-chapters`, `s7-ntm-coverage`, `s7-ntm-sectors`, plus the 2017 WTO review on licensing. The inventory is 14 years old, stated. |
| 7.5 BITs in force: how many, which partners | answered | `s7-bits-table` (29 signed, 21 in force, every partner), `s7-bits-timeline`, `s7-bits-fdi-sources`, `s7-investment-provisions`. |
| 7.6 SEZs and their role in FDI | **partly** | `s7-sez-regime` gives the regimes and terms. No source measures zone FDI, stated. Indirect evidence from the 2024 sector split. |
| 7.7 Recent restrictions or controversies | answered, part pending | `s7-restrictions` (14 rows, newest first). |

### 9. Case study
| Row | Status | Where |
|---|---|---|
| 9.1 One policy, shock or episode distinctive to Senegal | answered | Oil and gas under the CFA peg into a hidden-debt crisis. `s9-timeline`, `s9-export-mix`, `s9-oil-destinations`, `s9-monthly-ramp`, `s9-monthly-tonnes`. |
| 9.2 Argued with own data, limits stated | answered | `s9-rer-under-peg`, `s9-inflation-gap`, `s9-waemu-inflation`, `s9-growth-split`, `s9-sector-shares`, `s9-debt`, `s9-fiscal-balance`, `s9-current-account`, `s9-what-to-watch`. Ten limits listed, a ranks table for every rank used. |

**Rows that are weak or partly answered, in one list:** G3 (five charts on pending sources), G4 (not yet submitted), G6 (empty AI checks), 2.2 (her $2.15 line shown second), 2.6 (2018 data), 3.7 (fallback distances), 4.5 (optional, no data), 6.3 (proxy), 6.6 (no sectors), 7.2, 7.3, 7.7 (part pending), 7.4 (2012 inventory), 7.6 (no FDI measure).

---

## 4. Charts and pages missing a label, unit, footnote, source, takeaway or rank

**Missing axis label, unit, footnote, source or takeaway: none.** All 144 chart files have x and y labels (categorical axes carry the category name, which is right), a units line, a footnote of at least 195 characters, a takeaway, and at least one approved source with a retrieval date. The rendered cards show all of them (checked on the screenshots of every section page and on the DOM of every chart card).

Things that fall just short of the site's own standard:
- `s7-integration-stages`: the only takeaway of 144 with no number in it.
- `s9-rer-under-peg`: global rank is null (the IMF series covers Africa only). The card says so. Regional rank 25 of 42 is given.
- `s9-growth-split` non-oil growth: regional rank only (34 of 43), no global series exists. Stated.
- `s9-waemu-inflation`: rank of 8 WAEMU countries only, by design.
- `s7-ntm-chapters`, `s7-ntm-coverage`, `s7-ntm-sectors`: no rank at all, with the reason stated (inventories are not comparable across countries).
- `s2-wgi-radar`: no axis titles on screen (a polar chart: the six dimension names sit around the rim, the 0 to 100 scale on the radial axis, and the units line under the chart gives the scale), and the rank line under it shows only Rule of Law; the other five ranks are in `s2-wgi-ranks` just below. Fine, but a reader of the radar alone sees one rank.
- `s5-foreign-content-share` and `s5-participation-sen-civ`: no rank line on their own cards (no rank object in the file). The ranks are stated in the foreign-content takeaway (42 of 80, 1 of 8) and in `s5-rank-table` directly below (backward 42 of 80 and 1 of 8, forward 51 of 80 and 7 of 8, total 54 of 80 and 4 of 8), so the page answers G2, but a rank object on the two line charts would put the rank where the card shows it.
- "pending clearance" is written 36 times in the body of the trade policy page and 10 times on the trade page. Honest, but it reads as a page that is not finished. One banner per section ("the dated facts in this section rest on official texts awaiting clearance") would say the same thing once.
- `s2-bready-pillars`: no overall rank because the World Bank publishes none; pillar ranks are in `s2-bready-topics`.
- `gravity-*` charts: every one lists the same 11 sources, including documents used only for a dummy variable. Correct but noisy.
- `s1-income-timeline` and `s1-timeline-events` list 24 sources each. Correct but heavy.
- Very heavy pages: trade 32 charts (44,939 px at laptop width, 71,709 px on a phone), trade policy 17 charts (35,901 px, 58,267 px on a phone), macro 21 charts (31,292 px, 50,096 px), FDI 18 charts (30,304 px, 49,452 px), case study 14 charts (30,898 px, 50,993 px). On a phone the tallest single cards are all tables: `gravity-coefficients` 4,430 px, `s7-agreements` 4,295 px, `s6-rank-exclusions` 3,981 px, `s1-timeline-events` 3,663 px, `s9-timeline` 3,641 px, `s7-restrictions` 3,548 px, `s2-index-ranks` 3,495 px, `s7-sez-regime` 3,486 px, `s9-what-to-watch` 3,471 px, `s1-facts-table` 3,372 px.

**Every index without a global and regional rank:** none among the indices she names (HDI, B-READY, WGI, CPI, LPI, openness, HHI, RCA, GVC participation, forwardness, FDI ratios, tariffs, debt, current account, inflation all have both). The only measures with one rank are the Africa-only IMF series above, with the reason given.

**Pages without a "From class" box:** Home, Methods, Prompt Log and All charts, which are not course sections. Every section page (1 to 7 and the case study) has one, and the gravity block on page 3 has its own.

---

## 5. What she would question (in her voice)

1. "I asked for the $2.15 line. You show it second, under the World Bank's new $3.00 line. Which one is your poverty number?" (Both are on the page; the choice is pending her reply. Until she answers, the $2.15 chart should at least sit first on the macro page.)
2. "Your distance elasticity is -1.17 with OLS and -0.61 with PPML. That is a factor of two. Which do you believe, and why is there no control for multilateral resistance? With one exporter you could still add remoteness." (The page explains why importer fixed effects are impossible, but offers no remoteness column.)
3. "Why capital-to-capital great-circle distances? You know CEPII exists, you asked me, and you built everything on the fallback. What changes if I say yes?" (The answer should be one sentence on the gravity page: which coefficients move and by how much, once CEPII is in hand.)
4. "You call Senegal downstream from the OECD tables and upstream from Eora, and pick OECD because its export base is bigger. TiVA's Senegal tables are estimates too. What in Senegal's actual trade, crude in, refined out, phosphate out, supports your pick?" (The sector tables do support it; the sources-disagree box could say so in one line.)
5. "FDI stock by sector: you show the WAEMU bloc's stock and one year of parent-company loans. That is not Senegal's stock by sector. Say plainly that the question cannot be answered with public data, and say what the loans tell you anyway." (The page does both, but the heading '6.3 FDI by sector' promises more than it delivers. The limit should be in the heading.)
6. "Your world FDI rank leaves out 48 economies by a rule you wrote yourselves. I see you also show the rank for all economies. Good. Lead with the all-economy rank and give yours as the refinement, not the other way round."
7. "UNCTAD says 36.6 million dollars of FDI in 2025, the IMF says 3.3% of GDP. You chart the first and footnote the second. Why not the reverse, given the BCEAO's own explanation about loan repayments?" (The page offers the repayment hypothesis and labels it as such. Fine, but the chart's visual drop to zero is what a reader remembers.)
8. "Nineteen months of production and the headline says 'no Dutch disease visible'. What would you expect to see after nineteen months if it were happening? If the answer is 'nothing yet', the headline is not a finding." (The page's own verdict section says this. The home page headline is firmer than the evidence.)
9. "Ghana is your peer on every other page and it started producing oil in 2010 with a floating cedi. Why is Ghana not your comparison for what the peg shuts off?" (This is the clearest missing piece of the case study.)
10. "Your NTM evidence is a 2012 inventory. The WTO's I-TIP and the SPS and TBT notification databases are approved and current. Did you look?" (The page uses the 2017 TPR for licensing but nothing after 2017.)
11. "RCA at the chapter level puts wigs first. You explain the arithmetic, and you keep it because the problem set ranks on RCA alone. Fine. But your 'top five' table should also show the top five by export value with an RCA above 1, so the reader sees both lists." (`s4-chapter-detail` does part of this.)
12. "Your section 7 cites the ECOWAS Commission, the AU, USTR and FAOLEX. I did not clear those. Every sentence that uses them says 'pending clearance', which is honest, but if I say no, what is left?" (`DECISIONS.md` G1.9 has the fallbacks; the page should state the fallback fact next to each pending one, which it mostly does.)
13. "Where is your critical review of AI output? The Prompt Log page says you have none yet. Your 'How we check AI output' section describes four layers, a validator, check scripts, three fresh checker agents and the group, and the file that should hold what they caught shows 'No entries yet'. Either the checks caught nothing, which I do not believe, or the record is not on the site. The same page shows 'No entries yet' under 'Prompts in other AI tools': if none were used, say so in one sentence instead of leaving a template. And of your 263 logged prompts, 127 are the same line, 'Run one round of the EC391 work queue'. What did the humans actually ask for?" (Fix 1 above. Only Cayden can write the takes. The prompt log browser does let her filter to the 136 human prompts, and the kickoff prompts are substantive, but the first screen she sees is the repeated queue line. Screenshots: `reviews/wave5/screens/r3_prompt-log_laptop_aichecks.png`, `r3_prompt-log_laptop_othertools.png`, `r3_prompt-log_laptop_howwecheck.png`.)
14. "BACI imports run 31 to 56 percent above the World Bank's for Senegal and you say partners over-report. Have you checked whether goods in transit to Mali explain it? Your own gravity residuals put Mali at 86 times its prediction before the dummies." (The data note lists transit as a possibility, not a finding. A one-line check with Mali's import partners in BACI would settle it.)
15. "Twenty-one rank tables and a hundred and forty-four charts. If I want the one number for each question, where do I look?" (The home page's five findings and the "Answers question x.y" line on each card do this. A one-screen summary table of every rubric row with its number and chart link, on the home page or Methods page, would make the grading path explicit.)

---

## 6. Candidate AI-check entries

Three candidates written to `reviews/ai-checks/T5.3-r3.md` (two cross-page inconsistencies and one takeaway below the site's own standard). No number quoted in the page text was found to differ from its chart file.

## 7. Things only Cayden can do

1. Write "Our take" on the AI-check candidates so `AI-CHECKS.md` has entries before the build that is submitted.
2. Get Professor Ramondo's answers on the poverty line, CEPII distances and the official texts (ECOWAS, AU/AfCFTA, USTR, FAOLEX), or switch to the fallbacks in `DECISIONS.md` before submission.
3. Paste any prompts used in other AI tools into `prompt-log/OTHER-TOOLS.md` (it is an empty template on the site) or state on the Prompt Log page that none were used.
4. Submit the Markdown files with the link on 10 December and show the draft at office hours (rubric extras X6, X7).

## Files written by this round
- `reviews/grade-report.md` (this report)
- `reviews/ai-checks/T5.3-r3.md`
- `reviews/wave5/T5.3-r3.md` (progress file)
- `reviews/wave5/scratch/r3_chart_audit.mjs`, `r3_chart_audit.md`, `r3_shots.mjs`, `r3_shots2.mjs` (resumable re-run of all 12 routes), `r3_shot_aichecks.mjs`, `r3_promptlog_sections.json`, `r3_wait.mjs`, `r3_dom_report.json`, `r3_dom_summary.mjs`, `r3_dom_summary.md`, `r3_pdf_text.mjs`, `r3_guidelines_text.txt`
- `reviews/wave5/screens/r3_*.png`
