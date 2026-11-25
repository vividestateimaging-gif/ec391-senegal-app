# Grade report: the Senegal Country App as Professor Ramondo would grade it

Task T5.3, Wave 5. Written 2026-11-25 by an independent checker agent that started with no build history.

What was graded: the repo's current build (`app/dist`, data copied into the site on November 25, 2026), served locally with `npm run preview` on port 4173. The live site at https://ec391-senegal-app.vercel.app lags the repo (section 6), so it was not the basis of the grade. Every page was rendered in Google Chrome at 1440x900 (laptop) and 390x844 (phone). Screenshots are in `reviews/wave5/screens/` (`local-laptop-*`, `localphone-phone-*`), the rendered-DOM audits in `reviews/wave5/scratch/dom-local.json` and `dom-localphone.json`, the chart-file audit in `reviews/wave5/scratch/chart-audit.json`, the table-width check in `reviews/wave5/scratch/table_overflow.mjs`, and the live-vs-repo comparison in `reviews/wave5/scratch/live_diff.mjs`.

One limit of this grading session: the guidelines PDF could not be re-read as text (no PDF renderer on the Mac, Python denied), so each rubric row below is taken from `RUBRIC-CHECKLIST.md`, which mirrors the guidelines row by row with her weights. The numbers themselves were not re-derived here (that is T5.1); this report grades what she sees.

## 1. Score on the visible 80 percent

| Criterion | Weight | Score | Where the points went |
|---|---|---|---|
| Data quality (sources used, quality of visuals) | 25 | 21 | -1.5 the site's "AI checks" section reads "No entries yet" and "Prompts in other AI tools" is empty (her principle G6). -1 thirteen charts and 37 "(pending clearance)" tags still rest on sources she has not approved (G3), and two sentences tell the reader a choice is "pending our professor's guidance". -1 tables cut off at the right edge with no scroll cue on the home page, the case study ranks table and the Methods data dictionary (G5). -0.5 notes of 100 to 250 words under nearly every chart and pages of 10,000 to 15,000 words of rendered text. |
| Depth of trade and FDI analysis (RCA, GVC, FDI, policy, gravity) | 35 | 31 | -2 row 6.3, FDI stock by sector, is not answered (one year of BCEAO net flows stands in). -1 row 6.6, outward FDI by sector, is not answered. -1 row 7.6, the role of special economic zones in FDI, is "cannot measure" with no count of zone firms, exports or jobs. Everything else in sections 3 to 7 is answered with our own figures, peers and ranks, and the gravity regression goes beyond what she asked. |
| Appropriateness of case study and country generalities | 20 | 18 | -1 the case study verdict ("no Dutch disease visible yet, the live risk is fiscal") rests on 19 months of annual data and 28 months of monthly data, which the page admits in ten listed limits; she will push on it. -1 readability and thinness in places: the case study is 12,000 words with 14 charts, and the profile's "political system" is one sentence (republic, 2001 constitution, president's name) by decision G1.10. |
| Group management (confidential survey) | 20 | not visible | Cannot be graded from the site. |
| Visible total | 80 | 70 | |

Arithmetic: 21 + 31 + 18 = 70 of the 80 visible points. 70 / 80 = 0.875, so the visible part scores **88 out of 100** (87.5 before rounding). If the group survey came in at the same level, the course grade would be about 88.

Per-page view of what she sees (figures and rendered words from the DOM audit):

| Page | Figures (plots + tables) | Rendered words | Verdict |
|---|---|---|---|
| Home | 5 (repeats) | 5,234 | Two glance tables and an index table with global and regional ranks, five headline findings. The index table is cut off on the right. |
| 1 Country profile | 11 (7 + 4) | 7,215 | All three rows answered with ranks. Political detail thin by decision. |
| 2 Macro and governance | 21 (14 + 7) | 11,475 | All seven rows answered. Both poverty lines shown. Clear "what it means" per index. |
| 3 Openness and trade (with gravity) | 32 (26 + 6) | 14,876 | All seven rows answered. OLS and PPML gravity. The longest page on the site. |
| 4 Comparative advantage | 14 (9 + 5) | 7,472 | 4.1 to 4.4 answered, 4.5 (optional) has no data. Wigs in the top five explained. |
| 5 Value chains | 16 (10 + 6) | 7,948 | All four rows answered, sources-disagree box. Regional ranks are "of 8". |
| 6 FDI | 17 (12 + 5) | 9,847 | 6.1, 6.2, 6.4, 6.5, 6.7 answered; 6.3 and 6.6 partly. Rank rule shown both ways. |
| 7 Trade policy | 17 (6 + 11) | 13,378 | 7.1 to 7.5 and 7.7 answered, 7.6 weak, 7.4 on 2012 data. 30 "(pending clearance)" tags. |
| Case study | 14 (12 + 2) | 12,279 | Both rows answered, class-linked, limits listed. Long. |
| Methods | 0 | 4,065 | Formulas, rank rules, choices, data dictionary (648 files), AI use. |
| Prompt Log | 0 | 5,197 | 173 prompts with filters. AI checks: "No entries yet". |
| All charts | 0 | 1,927 | Index of all 142 chart files by page. |

## 2. The five changes that would raise the score most

Ranked by points gained on the visible 80.

1. **+2 (depth, row 6.3): answer "FDI stock by sector" with more than one year of flows.** Today `content/s6.md` section 6.3 opens with "Partly answered" and `charts/s6-flows-by-sector.json` holds BCEAO's 2024 net flows only. Two approved routes: (a) BCEAO's earlier annual balance-of-payments reports for Senegal (2019 to 2023) for a sector table in each year, charted as a multi-year stacked bar (new `charts/s6-flows-by-sector-trend.json`, built from `analysis/s6/`); (b) OECD FDI statistics (BMD4), inward positions in Senegal reported by OECD investors by industry, which is on the approved list and gives a stock by sector for the OECD share. If neither exists, say in the first line of 6.3 exactly which databases were searched (IMF CDIS, OECD BMD4, UNCTADstat, BCEAO) so the gap reads as a data limit, not an omission. Same treatment for 6.6 outward sectors.
2. **+1.5 (data quality, G6): put entries into `AI-CHECKS.md` before she opens the Prompt Log page.** The site renders the file and today it says "No entries yet", right under the sentence "Ramondo requires us to analyze AI output critically". The candidates already exist in `reviews/ai-checks/`. Cayden writes "Our take" on the ones that matter (one candidate from this report is in `reviews/ai-checks/T5.3.md`) and moves them in. Also replace "No entries yet" in `prompt-log/OTHER-TOOLS.md` with either the prompts used in other tools or an explicit "No other AI tool was used for this project".
3. **+1.5 (data quality, G3): close the three clearance questions and delete the "(pending clearance)" tags.** The tags appear 30 times on the trade policy page, 4 on the trade page (gravity block), 2 on the home page and 1 on the macro page, and 13 charts carry the yellow "Pending clearance" box (6 gravity charts, `s2-poverty-300`, `s2-poverty-215`, `s7-agreements`, `s7-integration-stages`, `s7-bloc-members`, `s7-sez-regime`, `s7-restrictions`). Only Cayden can ask her (office hours, X6). If she has not answered by December 10, switch to the approved fallback wording in `content/home.md`, `content/s2.md`, `content/gravity.md`, `content/s7.md` and the `pending_clearance` fields of those 13 chart files, and drop the sentences "pending our professor's guidance". A public site should not carry a question addressed to its grader.
4. **+1 (data quality, G5): stop tables from being cut off.** At 1440 px the home page index table ("How Senegal ranks on governance, business climate and logistics", `content/home.md`) is 818 px in a 750 px column, so its "What it means for trade and investment" column ends mid-word; the case study "Ranks used on this page" table (`content/s9.md`) and the Methods data dictionary (22 tables, 979 to 1376 px in an 898 px column, visible when a publisher group is opened) do the same, and on a phone every table does. The container has `overflow-x: auto`, but macOS hides the scrollbar, so the table just looks truncated. Fix in the app's table styles (`app/src`): let long cells wrap, or show a visible scrollbar or edge fade with a "scroll sideways" hint. Shorten the "What it means" cells in `content/home.md` or move them to a list under the table.
5. **+1 (depth row 7.6, plus readability across criteria): put a number on the special economic zones, and cut the text.** For 7.6, the 2017 WTO Trade Policy Review (Senegal annex, paras 3.42 to 3.45, already an approved source on file) describes the free-export enterprises and the Diass zone; add whatever counts it gives (approved firms, exports, jobs) to `charts/s7-sez-regime.json` and `content/s7.md`, and say in one line that no approved source gives zone FDI after 2017. For readability, move chart notes longer than about 80 words behind a "Details" toggle in the chart card (`app/src`), delete rank sentences that the rank line under the chart already prints, and cut `content/s3.md`, `content/s7.md` and `content/s9.md` by a quarter. The takeaway boxes already carry the argument.

Smaller fixes, each worth less than half a point: add an axis note to `charts/s2-wgi-radar.json` (the only chart with no axis titles in the rendered DOM); remove "(see s7-ntm-sectors)" from the takeaway of `charts/s7-ntm-coverage.json` (an internal id rendered as plain text inside a chart); drop the `label` fields on the bar series of `charts/gravity-peer-distance-elasticity.json` (the app logs a console warning that labels are only used by scatter charts); explain in one line why the same 6.7 percent growth for 2025 ranks "20 of 186" on the macro page (WDI) and "22 of 193" on the case study page (IMF); the year slider promised in X4 exists only on `s4-rca-heatmap`, and the peer switcher is on 40 of the 96 plot charts and on none of the trade policy charts.

## 3. Every rubric row: answered, partly answered or missing

"Where" names the page section and the chart ids she can click.

| Row | Requirement | Status | Where |
|---|---|---|---|
| G1 | Own figures and tables from raw data | Answered | 142 chart files, each with "Chart file ... made by analysis/..." under it; Methods, "How the numbers are built"; All charts index |
| G2 | Rankings with "of N" and direction | Answered | 41 rank lines under charts, `s2-index-ranks`, `s2-macro-ranks`, `s6-rank-table`, `s9` ranks table; exceptions stated (section 4 below) |
| G3 | Only approved or pre-cleared sources | Partly | 13 charts and 37 text tags rest on sources pending her clearance (CEPII gravity, ECOWAS, AU and AfCFTA, USTR and Federal Register, FAOLEX, poverty line); Methods, "Waiting for the professor" |
| G4 | Submit the Markdown file with the link | Partly | Prompt Log page renders `prompt-log/PROMPTS.md` (173 entries) with a download link; the file goes in with the link at submission |
| G5 | Axes, units, footnotes, source on every figure and table | Answered, with one layout defect | Every chart card shows title, axis titles, units, note, sources with URL and download date, takeaway; `s2-wgi-radar` has no axis titles (polar); tables cut off (section 4) |
| G6 | Analyze AI output critically, keep prompts in Markdown | Missing on the site | Prompt Log page: "AI checks: No entries yet", "Prompts in other AI tools: No entries yet"; the "How we check AI output" text is there |
| 1.1 | Geography, population, language, political system, capital | Answered | 1.1, `s1-facts-table`; election details left off by decision G1.10 |
| 1.2 | Historical trajectory, phases, breaks | Answered | 1.2, `s1-income-timeline`, `s1-growth-decomposition`, `s1-phases-table`, `s1-timeline-events`, `s1-income-peers` |
| 1.3 | HDI, life expectancy, literacy, education vs region | Answered | 1.3, `s1-hdi-trend`, `s1-human-development-table`, `s1-life-expectancy`, `s1-literacy`, `s1-enrollment`, ranks on all |
| 2.1 | GDP (USD, PPP), per capita, real growth, 20 years | Answered | 2.1, six charts 2005 to 2025, `s2-macro-ranks` |
| 2.2 | Poverty $2.15, Gini | Answered (both lines) | 2.2, `s2-poverty-215`, `s2-poverty-300`, `s2-gini`; which line leads is pending |
| 2.3 | B-READY or Doing Business vs region | Answered | 2.3, `s2-bready-pillars`, `s2-bready-topics`, `s2-doing-business` (old context) |
| 2.4 | WGI six dimensions | Answered | 2.4, `s2-wgi-radar`, `s2-wgi-ranks`, `s2-wgi-rule-of-law` |
| 2.5 | CPI rank and trend | Answered | 2.5, `s2-cpi-trend`, `s2-cpi-ranks` |
| 2.6 | LPI | Answered with 2018 data (Senegal not in LPI 2023, stated) | 2.6, `s2-lpi-components`, `s2-lpi-ranks`, `s2-lpi-trend` |
| 2.7 | Global and regional rank per index, implications | Answered | 2.7, `s2-index-ranks`, top-quarter rule stated |
| 3.1 | Openness over time vs peers | Answered | 3.1, `s3-openness`, `s3-openness-rank`, `s3-exports-imports-gdp` |
| 3.2 | Goods and services balances separately | Answered | 3.2, `s3-goods-balance`, `s3-services-balance`, peers, `s3-current-account` |
| 3.3 | Export and import structure | Answered | 3.3, `s3-export-structure`, `s3-import-structure`, `s3-top-exports`, `s3-top-imports` |
| 3.4 | Major partners | Answered | 3.4, `s3-export-partners`, `s3-import-partners`, `s3-partner-shares`, `s3-export-destinations-blocs` |
| 3.5 | Concentration | Answered | 3.5, `s3-partner-hhi-exports`, `s3-partner-hhi-imports`, `s3-concentration-table` |
| 3.6 | 20-year shift: manufacturing, services, commodities | Answered | 3.6, `s3-composition-shift-table`, `s3-commodity-shift`, `s3-services-share`, `s3-fuel-export-share`, Comtrade 2025 charts |
| 3.7 | Gravity, our regression | Answered | 3.7 on the trade page, `gravity-coefficients` (OLS and PPML), five more gravity charts; distances are the fallback pending CEPII |
| 4.1 | RCA by sector vs 2 to 3 peers | Answered | 4.1, `s4-rca-heatmap`, `s4-rca-broad-groups`, `s4-top5-rca`, `s4-top5-peers`, `s4-chapter-detail` |
| 4.2 | Shift over the decade | Answered | 4.2, `s4-rca-senegal-trend`, `s4-rca-shift-table`, `s4-rca-fuels-effect` |
| 4.3 | Labour, capital or resource rich, with K/L and rents | Answered | 4.3, `s4-capital-per-worker`, `s4-capital-per-worker-trend`, `s4-abundance-ratios`, `s4-resource-rents`, `s4-fuel-share`, `s4-endowments-table` |
| 4.4 | Match with Heckscher-Ohlin | Answered | 4.4, "resource half fits, labour half fails", regional pattern shown |
| 4.5 | What exporters look like (optional) | Missing, stated | 4.5: no approved firm-level source |
| 5.1 | Value added vs gross exports | Answered | 5.1, `s5-value-added-vs-gross`, `s5-foreign-content-share`, `s5-sectors-foreign-content` |
| 5.2 | Backward and forward participation | Answered | 5.2, `s5-participation-sen-civ`, `s5-rank-table`, `s5-ssa-participation`, Eora charts with warning |
| 5.3 | Upstream or downstream | Answered, with the sources disagreeing | 5.3, `s5-forwardness-country`, `s5-sources-disagree`, `s5-forward-foreign-industries` |
| 5.4 | Most integrated sectors | Answered | 5.4, `s5-wb-sectors-table`, `s5-forwardness-sectors`, `s5-sectors-table` |
| 6.1 | FDI inflows % GDP, 15 to 20 years | Answered | 6.1, `s6-inflows-gdp`, `s6-inflows-usd`, `s6-inflows-by-instrument`, `s6-rank-table` (2003 to 2025, 2025 preliminary) |
| 6.2 | Stock by source country | Answered | 6.2, `s6-stock-by-source`, `s6-stock-source-trend`, `s6-stock-source-mirror`, `s6-inward-stock-gdp` |
| 6.3 | Stock by sector | Partly | 6.3, `s6-flows-by-sector`: 2024 net flows only, no stock, earlier years "in words only" |
| 6.4 | Greenfield vs M&A | Answered | 6.4, `s6-greenfield-ma`, `s6-greenfield-ma-peers` |
| 6.5 | What foreign firms look for | Answered (own grouping, stated) | 6.5, `s6-fdi-motives`, `s6-debt-share-stock` |
| 6.6 | Outward FDI: where, which sectors | Partly | 6.6, `s6-outward-destinations`: where yes, sectors "no data" |
| 6.7 | Outward FDI relative to GDP | Answered | 6.7, `s6-outward-stock-gdp`, `s6-outflows-gdp` |
| 7.1 | WTO, MFN average, peaks | Answered | 7.1, `s7-tariff-ranks`, `s7-cet-bands`, `s7-bound-applied`, `s7-tariff-peers` |
| 7.2 | PTAs: partner, year, scope | Answered | 7.2, `s7-agreements`, `s7-market-access`; AfCFTA trading status pending clearance |
| 7.3 | Bloc and integration stage | Answered | 7.3, `s7-integration-stages`, `s7-bloc-members` |
| 7.4 | NTMs: SPS, TBT, licensing | Answered with 2012 data, flagged | 7.4, `s7-ntm-chapters`, `s7-ntm-coverage`, `s7-ntm-sectors` |
| 7.5 | BITs in force, partners | Answered | 7.5, `s7-bits-table`, `s7-bits-timeline`, `s7-bits-fdi-sources`, `s7-investment-provisions` |
| 7.6 | SEZs and their role in FDI | Weak | 7.6, `s7-sez-regime`: regime described, role in FDI "we cannot measure it", indirect evidence only |
| 7.7 | Recent restrictions and controversies | Answered | 7.7, `s7-restrictions` |
| 9.1 | One distinctive policy, shock or episode | Answered | 9.1, `s9-timeline`, `s9-export-mix`, `s9-oil-destinations`, `s9-monthly-ramp`, `s9-monthly-tonnes` |
| 9.2 | Argued with own data, limits stated | Answered | 9.2, verdict, "What to watch", ten limits, ranks table; 14 charts |
| X1 | Gravity regression | Answered | six gravity charts, OLS headline, PPML check |
| X2 | Dutch disease with the peg twist | Answered | `s9-rer-under-peg`, `s9-inflation-gap`, `s9-waemu-inflation`, `s9-growth-split`, `s9-sector-shares`, `s9-fiscal-balance`, `s9-what-to-watch` |
| X3 | "From class" in every section | Answered | every section page has a box (the trade page has two, one for gravity); none on Home, Methods, Prompt Log, All charts |
| X4 | Peer switcher and year slider | Partly | switcher on 40 of 96 plot charts (none on trade policy); year slider only on `s4-rca-heatmap` |
| X5 | Methods page with formulas and data dictionary | Answered | Methods page |
| X6 | Draft shown to Ramondo | Not visible | `reviews/ramondo-feedback.md` is the record |
| X7 | Submitted December 10 | Pending | |

## 4. Charts and pages missing a label, unit, source or takeaway, indices without both ranks, pages without "From class"

Checked two ways: the chart files (`scripts/validate_charts.py` rules, re-audited in `reviews/wave5/scratch/chart-audit.json`) and the rendered DOM of every page at both sizes.

Charts missing an axis label, unit, footnote, source or takeaway: **none of the 142**, with one qualification. `s2-wgi-radar` renders with no x or y axis title because it is a polar chart; its six spokes are labeled and the units line says "score 0 to 100". Every other chart shows title, axis titles, units, note, sources with URL and download date, and a takeaway. Every table chart shows the same metadata under the table.

Indices without a global and a regional rank:

- `s9-rer-under-peg` (real effective exchange rate change): regional rank only, 25 of 42, because the IMF publishes the series for Africa only and WDI has no REER for Senegal. Stated on the chart and in the limits.
- `s9-growth-split`, non-oil growth: regional rank only, 34 of 43, same reason (IMF Africa REO). Stated in the ranks table.
- `s9-waemu-inflation`: WAEMU rank only, 7 of 8 and 2 of 8, by construction. Stated.
- B-READY: no overall rank exists; each pillar and the International Trade topic carry both ranks (`s2-bready-topics`, `s2-index-ranks`).
- Non-tariff measures (`s7-ntm-*`): no rank, because inventories are not comparable across countries. Stated.
- Export shares, monthly trade values and sector shares on the case study page: no rank by choice, with the reason stated.
- `gravity-peer-distance-elasticity`: no rank (not an index), stated.

All other indices carry both ranks with "of N" and the direction of 1.

Pages without a "From class" box: Home, Methods, Prompt Log, All charts. None is a section, so this matches X3. Every section page has one (sections 1 to 7, the gravity block on the trade page, the case study).

Other visual defects she would see:

- Tables cut off at the right edge with no scroll cue (details in section 2, fix 4, and in `reviews/ai-checks/T5.3.md`): home page index table and, on a phone, both glance tables; case study ranks table; Methods data dictionary when a group is opened; every "Show the numbers as a table" view wider than its card (for example `s3-baci-vs-wdi` at 1779 px, `s9-current-account` at 2016 px, `s7-cet-bands` at 1916 px, in an 854 px card).
- `s7-ntm-coverage`: the takeaway ends with "(see s7-ntm-sectors)", an internal id rendered as plain text.
- Chart notes are long (often 100 to 250 words) and repeat the page text; the case study and trade policy pages are 30,000 to 35,000 px tall on a laptop.
- `gravity-peer-distance-elasticity`: a console warning on load ("label is only used by scatter charts"), invisible to her but a schema slip.

## 5. What she would question, in her voice

Sources

- "'Pending clearance' appears 37 times, and two sentences say a choice is pending my guidance. Which of these did you ask me, and when? If I had not answered by the deadline, what would the site say?"
- "My guideline says $2.15 a day. You lead with $3.00. Showing both is fine, but pick the headline yourself and defend it in one sentence."
- "CEPII is the standard gravity dataset, and you know it. Why are your distances capital-to-capital from World Bank coordinates, with Côte d'Ivoire's point in Abidjan and Mali's 115 km from Bamako?"
- "Your non-tariff measures are from 2012 and your trade policy facts from a 2017 review. The WTO has SPS and TBT notifications for Senegal every year since. Did you look?"
- "UNCTAD says 36.6 million dollars of FDI in 2025; the IMF says 3.3 percent of GDP, about forty times more. That is not a footnote. Which one do you believe, and why?"
- "The AI checks file on your Prompt Log page says 'No entries yet'. You tell me your agents wrote 82 candidates. Where is the critical review I asked for?"

Methods

- "Problem Set 1 gives a distance elasticity of -1.17 in OLS and -0.61 in PPML, and PPML is only borderline. Which is your estimate? And a land border multiplying exports by 9.5 and ECOWAS by 13.7, with five neighbours and 14 members, how much of that is Mali alone?"
- "A regional rank 'of 8' in TiVA is not a ranking. And TiVA and Eora flip your upstream-downstream answer. Why does export coverage settle it rather than the method?"
- "You invented a rank rule for FDI that drops 48 economies. You show both, good, but why should the rule change Senegal's world rank from 20 to 8 and not its regional rank?"
- "Your Dutch disease test is a CPI ratio against the euro area. Senegal also trades with China, India, Mali and Nigeria, and the IMF's real effective rate rose 8.2 percent. A real appreciation that comes through the euro still hurts the fish exporter. Why is that 'not Dutch disease'?"
- "WGI 'score 0 to 100' is your rescaling of the estimate, and your regional averages are unweighted means that you computed. Say so once, clearly, and tell me the margin of error before you call 6 of 48 a strength."
- "Your top-five RCA list is led by wigs at 1.2 percent of exports. I know how RCA works. Is the chapter-level ranking the right headline, or the broad groups?"

Claims

- "Labour-abundant, capital-scarce, and no labour-intensive exports. You call it a regional pattern and stop. You rank 141 of 160 on logistics and your tariff peaks are on finished goods. Connect them, with a number, in the Heckscher-Ohlin section."
- "Nineteen months is not enough to say 'no Dutch disease'. Your own non-oil growth fell from 6.2 to 2.2 percent and you attribute it to the debt crisis. How do you know? What evidence would change your mind?"
- "Debt: 99.7, 111.0, 118.8, 120.6, 127.7 and 128 percent of GDP appear across sections 1 and 9. I understand the perimeters differ. Put them in one table on the case study page."
- "The same 6.7 percent growth in 2025 ranks 20 of 186 on one page and 22 of 193 on another. One source per measure, or one line explaining why."
- "'Political system: a republic under the 2001 constitution.' You can name the president and nothing about the 2024 change of government or why a Court of Auditors audit happened? Official sources exist for that."
- "You say Senegal 'cannot set its own tariff'. Then the question is what Senegal argued for inside ECOWAS. And applying rates above your WTO binding on 11 percent of agricultural lines: has anyone complained at the WTO?"
- "Special economic zones: 'we cannot measure it' is not an answer. The 2017 review you cite describes the free-export enterprises. Give me a number."
- "Every page is 10,000 to 15,000 words. Your takeaway boxes are good and I will read them with the charts. The notes under the charts repeat the text. Cut them."

## 6. Live site versus repo

Compared with `reviews/wave5/scratch/live_diff.mjs` on 2026-11-25: 159 data files checked, 112 identical, **47 differ**, 0 missing. The JS and CSS bundles are identical (`/assets/index-4l6JEDh5.js`, `/assets/index-CKKJYoS1.css`), so the live site runs the same code with older data (its data stamp is November 21, 2026; the repo build's is November 25). The live build predates the November 24 fixes to sections 2, 3 and gravity, 4, 5 and 9 and the class-links refresh. Until Cayden redeploys, she would see the old versions of:

- Content: `gravity.md`, `s2.md`, `s4.md`, `s5.md`, `s9.md` (home, s1, s3, s6, s7 identical).
- Config: `class_links.json` (live 16,243 chars, repo 18,898; the live "From class" boxes are the older set).
- Charts (38): `gravity-coefficients`, `gravity-distance-elasticity-by-year`, `gravity-distance-scatter`, `gravity-partner-residuals`, `gravity-peer-distance-elasticity`, `gravity-predicted-vs-observed`, `s2-index-ranks`, `s2-poverty-215`, `s2-poverty-300`, `s2-wgi-radar`, `s3-current-account`, `s3-fuel-export-share`, `s3-goods-balance-peers`, `s3-services-balance-peers`, `s4-capital-per-worker`, `s4-endowments-table`, `s4-fuel-share`, `s4-rca-fuels-effect`, `s4-rca-heatmap`, `s4-rca-senegal-trend`, `s4-rca-shift-table`, `s4-top5-rca`, `s5-eora-gap-check`, `s5-eora-peers-split`, `s5-export-coverage`, `s5-foreign-content-share`, `s5-forwardness-country`, `s5-forwardness-sectors`, `s5-participation-sen-civ`, `s5-rank-table`, `s5-sectors-table`, `s5-sources-disagree`, `s5-ssa-participation`, `s5-wb-sectors-table`, `s9-current-account`, `s9-debt`, `s9-monthly-ramp`, `s9-timeline`.
- Docs: `MANIFEST.csv`, `PROMPTS.md` (live 464,313 chars, repo 495,029), and `index.json`.

Every defect in sections 2 and 4 (table clipping, pending tags, empty AI checks) is on the live site too, since the code is the same and those files are identical or older there.

## 7. What only Cayden can do

1. Ask Professor Ramondo the three clearance questions (poverty line, CEPII Gravity, official texts of ECOWAS, AU and AfCFTA, USTR and Federal Register, FAOLEX) and relay her answer, or decide on the fallback by December 10, so the 37 "(pending clearance)" tags and the 13 yellow boxes can go.
2. Write "Our take" on the AI-check candidates in `reviews/ai-checks/` and move them into `AI-CHECKS.md`, and settle `prompt-log/OTHER-TOOLS.md` (entries or an explicit "none used"), so the Prompt Log page stops saying "No entries yet".
3. Redeploy the current build to Vercel before the group or Ramondo opens the link (47 data files differ today).
4. Decide whether to loosen G1.10 and add official-source political detail (the 2024 change of government, the Court of Auditors audit) to section 1.1.
5. Show her the draft (X6) and record her reaction in `reviews/ramondo-feedback.md`.

## 8. How this grade was made, and what was blocked

- Read, read-only: `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `DECISIONS.md`, `config/class_links.json`, `AI-CHECKS.md`, all of `content/*.md`, and the 142 chart files through the audit script.
- Rendered every page of the repo build at 1440x900 and 390x844 in Google Chrome with Playwright (`reviews/wave5/scratch/shoot.mjs`), saved 155 laptop tiles and 181 phone tiles under `reviews/wave5/screens/`, and audited the rendered DOM (`dom_summary.mjs`): 142 figures ready, 0 errors, no horizontal page overflow at either size, load times 2 to 8 seconds per page.
- Measured table widths against their containers on every page (`table_overflow.mjs`) and compared the live site's data files with the repo build (`live_diff.mjs`).
- Blocked in this session: rendering or extracting text from the guidelines PDF (no `pdftoppm`; the Python route was denied), so rubric rows come from `RUBRIC-CHECKLIST.md`; Python in general, so no number was re-derived here (T5.1 covers that).
- The local preview server was started with `npm run preview` on port 4173 for the screenshots. Stopping it was blocked (`pkill` by the checker guard, `lsof` by permissions), so it ends on its own when its 90-minute background timeout expires. If port 4173 is still busy, Cayden can stop the `vite preview` process by hand.
