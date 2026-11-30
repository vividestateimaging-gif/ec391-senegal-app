# Grade report: the Senegal Country App graded as Professor Ramondo would (T5.3, round 4)

Written Nov 29 2026, 16:15, from a fresh start. What was graded: the local build in `app/dist/`, identical to the live site deployed at 15:30 today (all 144 chart files and all ten content files hash-match the repo). Her rubric and guidelines: `GUIDELINES_country_app_F26_v2.pdf` (Oct 15), read in full. Weights: data quality 25, depth of trade and FDI analysis 35, case study and country generalities 20. Group management (20) is a confidential survey and is not graded here.

How it was graded: every page opened in Google Chrome at laptop (1440x900) and phone (390x844) size, screenshots in `reviews/wave5/screens/r4_grade_*`, the rendered text of every chart card dumped and checked (`reviews/wave5/scratch/r4_grade_dom_check.md`), every chart file audited against her figure rules (`reviews/wave5/scratch/r4_grade_chart_audit.md`), and all page text read in full.

## 1. Score on the visible 80%

| Criterion | Weight | Score | One line |
|---|---|---|---|
| Data quality (sources used, quality of visuals) | 25 | 22 | Approved sources only, 668 raw files logged with dates, every one of the 144 figures carries axis labels, units, a footnote, dated source links and a takeaway, and the cards look professional at both screen sizes. Deductions: the site opens with a "Pending clearance" banner and 13 cards wait "for our professor's approval", the RCA heatmap prints "5" where the value is 14.9 or 109, the footnote on every card is behind a click, and the AI-checks page she is pointed to is an empty template. |
| Depth of trade and FDI analysis (RCA, GVC, ...) | 35 | 32 | Every row of sections 3 to 7 is answered with our own numbers, and the site goes past the brief: gravity in OLS and PPML with her class benchmarks, HHI with world and regional ranks, an H-O test against Bangladesh and Viet Nam, TiVA against Eora with the disagreement shown, a market-access table, BITs matched to FDI sources. Deductions: FDI stock by sector rests on one year of BCEAO loan flows and a WAEMU-wide stock, outward FDI by sector is not answered, RCA stays at the HS 2-digit chapter level, the NTM inventory is from 2012. |
| Appropriateness of case study and country generalities | 20 | 18 | The case study (oil arriving into a euro peg and a hidden-debt crisis) is distinctive, argued with own data, tied to three lectures and honest about 19 months of evidence. Sections 1 and 2 answer every row with global and regional ranks and say what each rank means for trade and investment. Deductions: the pages are very long (section 3 is 43 laptop screens, 68 on a phone), and the verdict is by construction "nothing yet", with the watch table at the end instead of the centre. |
| Visible total | 80 | 72 | |

Arithmetic: 22 + 32 + 18 = 72 of 80. On a 100 scale: 72 / 80 x 100 = 90.0. (If the group-management survey came in at a typical 18 of 20, the course grade would also land near 90.)

## 2. The five changes that would raise the score most

| Rank | Points | Change | Where |
|---|---|---|---|
| 1 | +1.5 (data quality) | Close every "pending clearance" before she opens the site. Either get her answer on CEPII distances, the ECOWAS, AU and AfCFTA, USTR and Federal Register and FAOLEX texts, and the poverty line (the message drafts are in `approvals/`), or fall back to the approved sources already named on each card and delete every "(pending clearance)" phrase, the yellow banners and the "Waiting for the professor" block on Methods. A grader should never read "waiting for our professor's approval" on a submitted project, least of all in the first box on the home page. **Only Cayden can do this** (he sends the message and reads her answer, then an agent can do the edits). | content/home.md (banner and two sentences), content/s2.md 2.2, content/s3.md, content/gravity.md, content/s7.md (eleven sentences), the 13 chart files with `pending_clearance`, app/src/components/PendingBanner.tsx, the Methods page text |
| 2 | +1.0 (data quality) | Fill AI-CHECKS.md and rebuild. The Prompt Log page says "our critical review of AI output" and then shows "No entries yet". The candidate entries in `reviews/ai-checks/` (including the two from this pass) need Cayden's "Our take", then a copy into AI-CHECKS.md and a rebuild so the site shows them. **Only Cayden can write the takes.** | AI-CHECKS.md, then `npm run build` in app/ |
| 3 | +1.0 (data quality) | Fix the three visible chart defects. (a) The RCA heatmap prints the colour cap, "5", inside every cell above 5, so fish reads 5 while the takeaway says 14.9 and cocoa reads 5 while the text says 109: print the true RCA in the cell and keep the cap for colour only. (b) The radar's bottom axis label ("Regulatory Quality") is clipped at laptop width: give the polar domain more bottom room. (c) Show the first sentence of each footnote under the takeaway without a click (the whole note stays in the fold): her rule is footnotes on the figure, and the fold label "Note, source details and the numbers" hides them. | app/src/lib/figure.ts (heatmap cell text, radar domain), app/src/components/Chart.tsx (chart-foot), charts/s4-rca-heatmap.json |
| 4 | +0.5 (depth) | Take RCA one level down. Compute the Problem Set 1 top five and the 2013-to-2023 shift at HS 4 (BACI HS6 is already in data/clean), so the "industries" are phosphoric acid, frozen fish, cement and groundnuts rather than chapters, and the wigs chapter stops leading the list. Keep the chapter heatmap for the peer comparison. | analysis/s4/rca.py, new charts s4-top5-rca-hs4 and s4-rca-shift-hs4, content/s4.md 4.1 and 4.2 |
| 5 | +0.5 (case study and generalities) | Cut the reading load without cutting evidence. Move each page's "A note on the data" block and the second-tier paragraphs (BACI vs WDI, the Mali and Ghana 2024 cautions, the WAEMU rule-of-origin dispute, the three IMF versus World Bank perimeters, the two poverty-line paragraphs) into a fold under the question they belong to, and put the case study's watch table right after the verdict paragraph. | content/s3.md, s2.md, s6.md, s7.md, s9.md and app/src/components/PageParts.tsx |

Stretch item, not costed because it depends on a source: 6.3 would be stronger with a second sector source. If an approved file gives Senegal's announced greenfield projects by industry (UNCTAD WIR annex) or an investor-by-industry position (OECD FDI by partner and industry), add it next to s6-flows-by-sector. If none exists, say in one sentence on the card that the three obvious sources were searched (the page already does this in the text).

Small fixes that cost nothing: shorten the seven notes over 1,500 characters (gravity-coefficients 3,305, s9-fiscal-balance, s4-labour-rca-lpi, s7-sez-regime, s6-flows-by-sector, s9-rer-under-peg, s9-growth-split) and the two takeaways over 600 characters (s4-chapter-detail, s9-oil-destinations); give the FDI inflow charts one legend entry per country instead of a second "2025 preliminary" entry each (nine legend items on s6-inflows-gdp); remove the "95% confidence intervals are in each bar's label" sentence from gravity-peer-distance-elasticity, since bar charts never draw labels (it is the one console warning on the site); and consider turning the inline chart-id tokens, which appear after almost every sentence, into a smaller superscript or a link on the number itself.

## 3. Rubric rows: answered, partly answered or missing

Answered = her question is answered with our own figure or table and a plain sentence. Partly = answered with a stated data limit or with less than she asked. Missing = not on the site.

| Row | Her requirement | Status | Where on the site |
|---|---|---|---|
| G1 | Own figures from raw data, no copied charts | Answered | 144 chart files built by analysis/ scripts, each card names its file and script, Methods shows the chain raw to clean to chart |
| G2 | Rankings, global and regional | Answered, generously | 42 charts carry a rank line under the takeaway, 17 more rank in the text, every index on /macro has both ranks. The only regional-only rank is the IMF Africa REER (Africa-only series, stated on the card) |
| G3 | Approved sources only | Partly | Every chart source host is on her list or a national source (ANSD, BCEAO). 13 charts and about 14 sentences rest on ECOWAS, AU and AfCFTA, USTR, Federal Register and FAOLEX texts marked "pending clearance" (fix 1) |
| G4 | Markdown file submitted with the link | Due with the link | /prompt-log shows prompt-log/PROMPTS.md (287 entries) and AI-CHECKS.md with a download for each |
| G5 | Axis labels, units, footnotes, source on every figure | Answered | All 98 drawn charts have an x and y label with units, all 144 have units, a note, and sources with URL and date. Footnote folded (fix 3c) |
| G6 | Analyze AI output critically | Missing on the site | AI-CHECKS.md has the template and no entries (fix 2) |
| 1.1 | Geography, population, languages, political system, capital | Answered | /profile 1.1 and s1-facts-table (15 rows, each with its source) |
| 1.2 | Historical trajectory, phases, structural breaks | Answered | /profile 1.2, s1-income-timeline (11 dated events), s1-phases-table, s1-timeline-events, s1-income-peers |
| 1.3 | HDI, life expectancy, literacy, education vs regional average | Answered | /profile 1.3, s1-hdi-trend, s1-human-development-table, s1-life-expectancy, s1-literacy, s1-enrollment |
| 2.1 | GDP current and PPP, per capita, real growth, 20-year series | Answered | /macro 2.1, five line charts 2005 to 2025 plus s2-macro-ranks |
| 2.2 | Poverty $2.15 and Gini | Answered | /macro 2.2, s2-poverty-215 (her line), s2-poverty-300 (current line), s2-gini |
| 2.3 | Doing Business / B-READY rank and score vs region | Answered | /macro 2.3, s2-bready-pillars, s2-bready-topics, s2-doing-business |
| 2.4 | WGI six dimensions, radar or table | Answered | /macro 2.4, s2-wgi-radar and s2-wgi-ranks |
| 2.5 | CPI rank and trend | Answered | /macro 2.5, s2-cpi-trend, s2-cpi-ranks |
| 2.6 | LPI | Answered (2018 data, stated) | /macro 2.6, s2-lpi-components, s2-lpi-ranks, s2-lpi-trend |
| 2.7 | Global and regional rank on each index and what it implies | Answered | /macro 2.7, s2-index-ranks (14 rows, both ranks, one implication each) |
| 3.1 | Openness over time vs peers | Answered | /trade 3.1, s3-openness, s3-openness-rank |
| 3.2 | Trade balance, goods and services separately | Answered | /trade 3.2, s3-goods-balance, s3-services-balance, peer versions, s3-current-account |
| 3.3 | Export and import structure by product | Answered | /trade 3.3, s3-export-structure, s3-import-structure, two top-10 HS4 tables |
| 3.4 | Major trading partners | Answered | /trade 3.4, s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs |
| 3.5 | Geographic concentration | Answered | /trade 3.5, HHI for exports and imports with world and regional ranks, s3-concentration-table |
| 3.6 | 20-year evolution toward manufacturing, services, commodities | Answered | /trade 3.6, s3-composition-shift-table, s3-commodity-shift, s3-services-share, s3-fuel-export-share |
| 3.7 | Does trade follow gravity? | Answered, with own regression | /trade gravity block, gravity-coefficients (OLS and PPML with her benchmarks), five more charts |
| 4.1 | RCA by sector vs 2 to 3 peers | Answered (chapter level) | /comparative-advantage 4.1, s4-rca-heatmap with slider, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers |
| 4.2 | Shift in comparative advantage over the decade | Answered | 4.2, s4-rca-senegal-trend, s4-rca-shift-table, s4-rca-fuels-effect |
| 4.3 | Labor, capital or resource abundant, with K/L and rents | Answered | 4.3, s4-capital-per-worker, s4-abundance-ratios, s4-resource-rents, s4-endowments-table |
| 4.4 | Does RCA match H-O? | Answered | 4.4, s4-labour-rca-lpi plus s4-chapter-detail |
| 4.5 | What exporters look like (optional) | Missing, declared | 4.5 says no approved firm-level source exists. Acceptable, it is optional |
| 5.1 | Value-added vs gross exports, foreign content | Answered | /value-chains 5.1, s5-value-added-vs-gross, s5-foreign-content-share, s5-sectors-foreign-content |
| 5.2 | GVC participation, backward and forward | Answered | 5.2, s5-participation-sen-civ, s5-rank-table, s5-ssa-participation, Eora peers with warnings |
| 5.3 | Upstream or downstream | Answered, disagreement shown | 5.3, s5-forwardness-country, s5-sources-disagree, s5-forward-foreign-industries |
| 5.4 | Most GVC-integrated sectors | Answered | 5.4, s5-wb-sectors-table, s5-forwardness-sectors, s5-sectors-table |
| 6.1 | FDI inflows % GDP, 15 to 20 years | Answered | /fdi 6.1, s6-inflows-gdp 2003 to 2025, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table |
| 6.2 | FDI stock by source country | Answered | 6.2, s6-stock-by-source, s6-stock-source-trend, s6-stock-source-mirror (folded) |
| 6.3 | FDI stock by sector | Partly | 6.3: no source publishes it. 2024 FDI debt inflows by sector (BCEAO) and the WAEMU-wide stock stand in, limit stated on the page and the cards |
| 6.4 | Greenfield vs M&A | Answered | 6.4, s6-greenfield-ma, s6-greenfield-ma-peers |
| 6.5 | What the sector pattern says foreign firms want | Answered, on a thin base | 6.5, s6-fdi-motives (our grouping, stated), s6-debt-share-stock |
| 6.6 | Does Senegal invest abroad, where, which sectors | Partly | 6.6: where yes (s6-outward-destinations), sectors no, stated |
| 6.7 | Outward FDI relative to GDP | Answered | 6.7, s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table |
| 7.1 | WTO membership, average MFN, peaks | Answered | /trade-policy 7.1, s7-tariff-ranks, s7-cet-bands, s7-bound-applied, s7-tariff-peers |
| 7.2 | PTAs with partner, year, scope | Answered | 7.2, s7-agreements (DESTA scope, 23 rows), s7-market-access |
| 7.3 | Regional bloc and stage | Answered | 7.3, s7-integration-stages, s7-bloc-members |
| 7.4 | NTMs from TRAINS | Partly (2012 inventory, stated) | 7.4, s7-ntm-chapters, s7-ntm-coverage, s7-ntm-sectors |
| 7.5 | BITs in force, how many, with whom | Answered | 7.5, s7-bits-table, s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions |
| 7.6 | SEZs and their role in FDI | Partly | 7.6 describes the regimes (s7-sez-regime) and says the FDI role cannot be measured from approved sources |
| 7.7 | Recent restrictions or controversies | Answered | 7.7, s7-restrictions |
| 9.1 | One distinctive policy, shock or episode | Answered | /case-study 9.1, s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-monthly-tonnes |
| 9.2 | Argued with our own data, limits stated | Answered | 9.2, thirteen charts, ten numbered limits, s9-what-to-watch |

Rows she would mark down: 6.3, 6.6, 7.6 (data limits, all stated), G3 and G6 (the two only Cayden can close).

## 4. Charts and pages missing a label, unit, source, takeaway or rank

Checked in all 144 chart files and in the rendered cards (160 cards drawn at laptop size, 160 at phone size, none failed, every drawn chart has both axis titles in the SVG).

- Missing axis label: none. The 46 tables and the radar need none. Two x labels are a bare category word, "Factor" (s4-abundance-ratios) and "Period" (s9-waemu-inflation), acceptable for a category axis.
- Missing unit: none in a y label or a `units` field.
- Missing footnote: none in the files. Presentation: the footnote is inside the fold on every card (fix 3c), and seven notes are essays over 1,500 characters (listed above).
- Missing source, URL or date: none. Every card shows "Source: <name>" with a link in view and every source with its retrieval date in the fold.
- Missing takeaway: none. Two over 600 characters (s4-chapter-detail, s9-oil-destinations).
- Index without a global and a regional rank: none. HDI, the six WGI dimensions, CPI, LPI, B-READY pillars and trade topic, Doing Business, openness, both HHIs, capital per worker, resource rents, GVC participation and forwardness, every FDI ratio, every tariff measure, debt, inflation and the current account carry both. The IMF REER change is regional only, with the reason on the card.
- Misleading figure text: s4-rca-heatmap prints the colour cap "5" in every cell above 5 (fix 3a). Clipped text: s2-wgi-radar bottom axis label at laptop width (fix 3b).
- Charts hidden behind a "More detail" fold and drawn only on click: s3-baci-vs-wdi, s3-structure-2025-comtrade, s3-fuel-exports-comtrade, s3-services-balance-peers, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, s6-stock-source-mirror, s6-rank-exclusions, s5-eora-gap-check, s5-export-coverage. The page text cites all ten as if visible.
- Charts with a "pending clearance" badge: 13 (the six gravity charts on distances, s2-poverty-215 and s2-poverty-300 on the line, s7-agreements, s7-bloc-members, s7-integration-stages, s7-sez-regime, s7-restrictions on official texts). Pages with a yellow pending banner under the lead: Home, Macro, Openness and trade, Trade policy.
- Pages without a "From class" box: Home, Answers by question, Methods, Prompt Log, All charts. Every section page has one (/trade has two, one for trade and one for gravity), each with the lecture date and, where there is one, the reading. No section page is missing it.

## 5. What she would question, in her voice

1. "The first box on your home page tells me you are waiting for my approval of CEPII, ECOWAS and the poverty line. Did you ask me? Decide, state your choice in a footnote, and move on. 'Pending the professor' on a submitted project reads as unfinished." (fix 1)
2. "Your heatmap says fish has an RCA of 5 and the takeaway under it says 14.9. Cocoa for Côte d'Ivoire reads 5 and the text says 109. Which is it? If you cap for colour, print the number." (fix 3a)
3. "One exporter, no importer fixed effects, and then you quote -1.17 against my -1.12 and -1.46 as if they were the same object. Mine come from a world sample with both sets of effects. Say the comparison is loose, and say what multilateral resistance does to a single-exporter elasticity."
4. "The ECOWAS dummy is 13.7 times in OLS and nothing in PPML, and your border and WAEMU dummies cover most of the same 14 partners. You are splitting a handful of countries three ways. Show me one specification with a single West Africa dummy next to the full one."
5. "Why is a wig chapter your top comparative advantage? You explain the arithmetic, fine, but Problem Set 1 asked for industries. HS 67 at 1.2% of exports is a curiosity. Lead with the HS 4 headings you clearly have, and keep the wigs in a footnote." (fix 4)
6. "FDI by sector: you say no source publishes the stock. One year of BCEAO loan data is thin for a conclusion about what foreign firms are looking for, and your motive table is your own grouping. Say more clearly that this is the weakest answer on the site."
7. "Your 2023 inflow ratio is 15.6% of GDP and UNCTAD's own is 13.7%. You footnote that you divide UNCTAD dollars by World Bank GDP. Good. Now tell me why your denominator is the right one when UNCTAD and the IMF use theirs."
8. "2025 FDI is 0.1% of GDP on your chart and 3.3% on the IMF's. Repayment of the Sangomar loans is negative FDI, you say so yourself. Check the instrument split before you publish a chart that ends in a cliff and call it unexplained."
9. "You rank everything, including inflation, the HHI and the current account. I asked for ranks on the indices. A rank on a current account balance where 1 is the largest surplus tells me little. Keep the ranks where they mean something."
10. "TiVA has eight Sub-Saharan economies, so '1 of 8' on foreign content is a weak regional rank, and you choose OECD over Eora because of export coverage. Reasonable, but put the '8' caveat on the rank line, not only in the note."
11. "No Dutch disease after 19 months. Of course not. What would you expect to see first, and when? Your watch table is the right answer, so make it the centre of the page, not the last chart." (fix 5)
12. "The non-oil slowdown overlaps with a fiscal crisis and you cannot separate them. Then 'the live risk is fiscal' is a framing, not a finding. Write 'the fiscal risk has materialized, the Dutch disease risk has not yet'."
13. "Your trade-agreements table lists Yaoundé I from 1963 and two bilateral deals from 1962 and 1963 with status unclear. I asked for the major ones. Three rows and the two one-way preferences would do, with the history in a fold."
14. "The AI checks page is empty. You used AI for every chart. Where did it go wrong, and how did you catch it?" (fix 2)
15. "Every sentence ends with a chart id in parentheses. I see why, but it makes the prose hard to read. A number should link, the sentence should not."
16. "Section 3 is 43 screens long on my laptop. I will not read all of it. Your 'Answers by question' page and the 'Answers question 3.1' label on each card are what will save you. Make the long tails collapsible." (fix 5)

## 6. Visual check (laptop 1440x900 and phone 390x844, Google Chrome)

What she sees. A white header with the flag stripe, a left navigation that opens the current page's parts, a title and one-line lead, on four pages a yellow "Pending clearance" banner, then an "On this page" box that already lists the lead rank for each question, a yellow "From class" box (three lectures shown, the rest behind "Show more"), and the text with chart cards in place. Every card reads the same way: "Answers question 3.1", title, subtitle, a "Compare Senegal with" line where there is a peer switcher, the legend, the plot with labelled axes and units, a green takeaway, a bold rank line, one line with units and the first source as a link, and a fold "Note, all N sources and the numbers" that opens to the footnote, every source with its retrieval date, the numbers as a table with a CSV download, and the chart file and script. Methods renders its formulas as real math (MathML), lists every raw file by publisher with its approval status, and explains the rank rules. Answers by question is a clean rubric map with a takeaway, rank and chart links per row.

On the phone: a Menu button, a parts bar under the header that names the current question, cards that stack, legends moved above the plot as HTML, wide tables that scroll sideways with a hint and keep the first column, the heatmap drops its cell numbers and keeps colour, and the radar keeps all six labels. No page overflows sideways at either size. No chart failed to draw. One console warning (gravity-peer-distance-elasticity has `label` fields that bar charts ignore).

Page length in screens (laptop, then phone): Home 12 and 19, Answers 13 and 23, Profile 19 and 30, Macro 31 and 47, Openness and trade 43 and 68, Comparative advantage 25 and 42, Value chains 23 and 35, FDI 29 and 48, Trade policy 37 and 66, Case study 30 and 51, Methods 13 and 22.

Defects seen: the heatmap's capped cell numbers (s4-rca-heatmap), the clipped "Regulatory Quality" label on the radar at laptop width, nine legend entries on s6-inflows-gdp because each 2025 preliminary segment is its own entry, the pending banner as the first box on Home, folded footnotes, ten folded charts, a 23-row agreements table that runs back to 1959, and inline chart-id tokens after most sentences. The flag stripe cutting through some card images in `reviews/wave5/screens/` is my screenshot tool catching the sticky header, not a site defect.

## 7. AI-check candidates

Two, written to `reviews/ai-checks/T5.3-r4.md`: the heatmap that prints the colour cap as if it were the value (s4-rca-heatmap), and the footnote that promises confidence intervals "in each bar's label" on a bar chart that never draws labels (gravity-peer-distance-elasticity). No wrong number was found in the text read against the chart files, which is the number checker's job in any case.

## Method and files

Read her guidelines (text in `reviews/wave5/scratch/r4_guidelines.txt`), RUBRIC-CHECKLIST.md, SOURCES.md, DECISIONS.md and all ten content files. Audited all 144 chart files with `reviews/wave5/scratch/r4_grade_chart_audit.py` (output `r4_grade_chart_audit.md` and `.csv`). Served `app/dist` on a local port from `reviews/wave5/scratch/r4_grade_shots.mjs`, which opened the 13 routes in Google Chrome at both sizes, saved `reviews/wave5/screens/r4_grade_*` (page tops, full pages, laptop slices, every chart card at laptop size and 22 at phone size) and dumped the rendered text of every card to `reviews/wave5/scratch/r4_grade_dom.json`, summarized by `r4_grade_dom_check.py`. The server closed itself when the run ended. Did not read other tasks' reports, the wave reports, the queue or the inbox.
