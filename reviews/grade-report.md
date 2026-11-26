# Grade report: the Senegal Country App as Professor Ramondo would grade it

Task T5.3, Wave 5, round 2. Written 2026-11-26 by an independent checker agent that started with no build history.
Graded: the local build in `app/dist` (data copied Nov 26 2026), served with `npm run preview`, viewed in Chrome at
1440x900 and 390x844, plus `content/*.md`, `charts/*.json`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `DECISIONS.md`
and her guidelines PDF (`GUIDELINES_country_app_F26_v2.pdf`). Screens and page text: `reviews/wave5/screens/r2_*`.
Scratch: `reviews/wave5/scratch/r2_*`. Progress file: `reviews/wave5/T5.3-r2.md`.

## 1. Score on the visible 80 percent

| Criterion | Weight | Score | Why not full marks |
|---|---|---|---|
| Data quality (sources used, quality of visuals) | 25 | 20 | AI checks page says "No entries yet" (-2). 13 charts rest on sources still pending her clearance (-1). Visible polish defects: clipped wide tables, HS4 labels that are group names, internal claim ids on the first table, a 10-line note repeated under six gravity charts, the FDI page opening with a 26-row exclusion list (-2) |
| Depth of trade and FDI analysis (RCA, GVC, ...) | 35 | 32 | 6.3 and 6.6 only partly answered, no sector split for Senegal's FDI stock or outward FDI (-1.5). GVC regional comparison is "of 8" and Ghana and Mali come only from Eora (-0.5). The Heckscher-Ohlin "labour half fails" is asserted, not tested, and the gravity France dummy rests on one partner with fallback distances (-1) |
| Appropriateness of case study and country generalities | 20 | 18 | Country profile says nothing about the 2024 change of government, the event that produced the debt audit the case study turns on (-1). The case study's verdict rests on 19 months of data and arrives 25,000 pixels down the page (-1) |
| Group management (confidential survey) | 20 | not visible | |

Arithmetic: 20 + 32 + 18 = 70 out of 80. 70 / 80 = 0.875. **Score: 88 / 100 on the visible 80 percent.**
If the five fixes below all land, the same arithmetic gives 76.5 / 80 = 96 / 100.

This is a strong site. Every one of her 36 numbered questions has a chart and a plain answer, every rank says
"of N" and which way is best, every chart names its source, link and download date, and the Methods page shows the
formulas and the rank rules. The deductions are about finish, clearance and one empty file, not about missing work.

## 2. The five changes that would raise the score most

Ranked by points gained. The file or chart to change is named in each.

1. **Fill `AI-CHECKS.md` (+2, data quality). Only Cayden can do this.** The Prompt Log page quotes her requirement
   ("analyze AI output critically") and then shows "No entries yet". 82 candidates sit in `reviews/ai-checks/`.
   Pick the 8 to 12 clearest (a wrong number, a wrong date, a source outside the list, a mislabelled series), add
   "Our take" in his own words, rebuild so the Prompt Log page shows them. This is the single cheapest grade gain
   on the site. Two more candidates from this grade are in `reviews/ai-checks/T5.3-r2.md`.

2. **Finish the chart labels and notes a reader sees (+1.5, data quality).**
   (a) `charts/s3-top-exports.json` and `charts/s3-top-imports.json` (`analysis/s3/structure.py`): print HS4 names,
   not group names. HS 1202 is groundnuts, 1006 rice, 1001 wheat, 2523 cement, 2510 natural calcium phosphates,
   2809 phosphoric acid, 2614 titanium ores, 8703 cars, 8704 trucks, 8905 light vessels and dredgers, 1701 sugar,
   1901 malt extract and food preparations, 2104 soups. Section 4's `s4-chapter-detail` already prints the right
   names from the same data. Delete the "data/clean/hs_names.csv once added" sentence from both notes.
   (b) `charts/s1-facts-table.json` (`analysis/s1/profile.py`): remove the "[C24]", "[C01, C09]" claim ids from the
   Source column (D11).
   (c) The six `charts/gravity-*.json` notes repeat the same 10-line sample paragraph. Keep it once, in
   `gravity-coefficients`, and let the other five say "sample and distance caveats: see the coefficients table".
   (d) `charts/s3-import-partners.json`, `s3-export-partners.json`, `s3-partner-shares.json`: move the 10-partner
   product lists out of the note into the data table toggle.
   (e) App table component: `s7-agreements`, `s7-integration-stages` and `s3-concentration-table` are clipped at
   1440 px with the last column cut mid-word. Wrap the text or split the table so no column is hidden on a laptop.

3. **Get her three clearances at office hours and remove the 13 "pending clearance" boxes (+1, data quality,
   and it removes the downside risk). Only Cayden can do this.** The three items are on the Methods page under
   "Waiting for the professor": the poverty line ($2.15 vs $3.00, `s2-poverty-215` and `s2-poverty-300`), the CEPII
   Gravity dataset (six `gravity-*` charts), and the official texts for dates and legal status (`s7-agreements`,
   `s7-integration-stages`, `s7-bloc-members`, `s7-sez-regime`, `s7-restrictions`). If she says no to the official
   texts, the approved fallbacks are already in place (BCEAO for the ECOWAS exits, WTO for AGOA), so the page text
   only loses the AfCFTA stage column and a few 2026 sentences.

4. **Add the 2024 change of government to the country profile (+1, generalities).** `charts/s1-timeline-events.json`
   and `charts/s1-facts-table.json` (`analysis/s1/profile.py`). G1.10 keeps vote shares and party names off the site,
   and that can stand, but the profile can say from an approved source that a new president took office in April
   2024 and that the new authorities commissioned the Court of Auditors' report of February 2025 (IMF Press
   Release 25/282 and the World Bank country overview are both in `data/raw/`). Without it, the case study's "hidden
   debt surfaced in 2025" has no political cause on the site, and she will ask why.

5. **Test the Heckscher-Ohlin failure instead of asserting it (+1, depth).** `analysis/s4/rca.py`, one new chart.
   Section 4.4 says Senegal is labour-abundant yet exports no labour-intensive manufactures, and offers trade costs
   as "one candidate, not tested". Add one chart: RCA in the labour-intensive chapters (HS 61, 62, 64) for Senegal,
   the three peers and two labour-abundant exporters that did industrialize (for example Bangladesh and Viet Nam,
   both in BACI), next to each country's LPI rank. That turns the paragraph into evidence and uses her Oct 15
   lecture on tests of comparative advantage.

Smaller items worth doing if time allows: move `s6-rank-exclusions` to the end of the FDI page or collapse it so
the page opens with the inflows chart. Make the "World" line in `s4-fuel-share` (aggregate, 13 percent) and the
"World" cell in `s4-endowments-table` (median, 5.1 percent) say which they are in the label. Put the case study
verdict in the first paragraph of the case study page.

## 3. Every rubric row: answered, partly answered or missing

Where = the chart ids on the page that answer it (all verified on the rendered page).

| Row | Requirement | Status | Where, and what is weak |
|---|---|---|---|
| G1 | Own figures from raw data | answered | 143 chart files, each built by a script in `analysis/` from `data/clean/`, every chart names its file and script |
| G2 | Rankings, global and regional | answered | Every index on the site has both, with "of N" and the direction of 1. See section 4 below for the five measures where one rank is impossible and the page says why |
| G3 | Approved sources only | partly | All domains are on the approved list or on the "needs clearance" list. 13 charts carry a visible "pending clearance" box (G1.6: 2, G1.8: 6, G1.9: 5) |
| G4 | Markdown file submitted with the link | not yet | Submission step (T7). The Prompt Log page offers `PROMPTS.md`, `OTHER-TOOLS.md` and `AI-CHECKS.md` as downloads |
| G5 | Axes, units, footnotes, source on every figure | answered | 143 of 143 pass the validator and render with units, note, sources with dates, takeaway |
| G6 | Analyze AI output critically, prompts in Markdown | **missing** | `AI-CHECKS.md` has zero entries and the page says so. `PROMPTS.md` has 221 entries, 114 of them the same one-line queue command. `OTHER-TOOLS.md` is empty |
| 1.1 | Geography, population, language, political system, capital | answered | `s1-facts-table`. Weak: no 2024 transition, president named only |
| 1.2 | Historical trajectory, phases, breaks | answered | `s1-income-timeline`, `s1-timeline-events`, `s1-phases-table`, `s1-growth-decomposition`, `s1-income-peers` |
| 1.3 | HDI, life expectancy, literacy, education vs region | answered | `s1-human-development-table` (global and regional rank per indicator), `s1-hdi-trend`, `s1-life-expectancy`, `s1-literacy`, `s1-enrollment` |
| 2.1 | GDP USD and PPP, per capita, growth, 20 years | answered | `s2-gdp-levels`, `s2-gdp-peers`, `s2-gdp-per-capita-usd`, `s2-gdp-per-capita-ppp`, `s2-real-growth`, `s2-macro-ranks` |
| 2.2 | Poverty $2.15, Gini | answered | `s2-poverty-215`, `s2-poverty-300` (pending G1.6), `s2-gini`, survey-change caveat |
| 2.3 | B-READY / Doing Business vs region | answered | `s2-bready-pillars`, `s2-bready-topics` (of 100 and of 27), `s2-doing-business` as old context |
| 2.4 | WGI six dimensions | answered | `s2-wgi-radar`, `s2-wgi-ranks` (ties named), `s2-wgi-rule-of-law` |
| 2.5 | CPI rank and trend | answered | `s2-cpi-trend`, `s2-cpi-ranks` 2012-2025 with confidence intervals |
| 2.6 | LPI | answered | `s2-lpi-components`, `s2-lpi-ranks`, `s2-lpi-trend` (latest is 2018, stated) |
| 2.7 | Global and regional rank on each index, what it implies | answered | `s2-index-ranks`: 12 rows, each with both ranks, place in region and an implication sentence |
| 3.1 | Openness over time vs peers | answered | `s3-openness`, `s3-openness-rank` (107 of 172, 18 of 42), `s3-exports-imports-gdp` |
| 3.2 | Trade balance, goods and services separately | answered | `s3-goods-balance`, `s3-services-balance`, both peer charts, `s3-current-account` |
| 3.3 | Export and import structure by product | answered | `s3-export-structure`, `s3-import-structure`, `s3-top-exports`, `s3-top-imports`, `s3-composition-shift-table`, `s3-structure-2025-comtrade`. Weak: HS4 labels are group names |
| 3.4 | Major partners | answered | `s3-export-partners`, `s3-import-partners`, `s3-partner-shares`, `s3-export-destinations-blocs` |
| 3.5 | Concentration on one or two partners | answered | `s3-partner-hhi-exports` (62 of 208, 8 of 48), `s3-partner-hhi-imports` (19 of 208, 1 of 48), `s3-concentration-table` |
| 3.6 | 20-year evolution of the mix | answered | `s3-composition-shift-table`, `s3-commodity-shift`, `s3-services-share`, `s3-fuel-export-share`, `s3-fuel-exports-comtrade` |
| 3.7 | Does trade follow gravity | answered | Six `gravity-*` charts, OLS (her PS1 template) plus PPML, class benchmarks, residuals, peers. Weak: fallback distances (G1.8), France dummy on one partner, no importer effects (explained) |
| 4.1 | RCA by sector vs peers | answered | `s4-rca-heatmap`, `s4-rca-broad-groups`, `s4-top5-rca` (world and SSA rank per chapter), `s4-chapter-detail`, `s4-top5-peers` |
| 4.2 | Has RCA shifted, which way | answered | `s4-rca-senegal-trend`, `s4-rca-shift-table`, `s4-rca-fuels-effect` (the oil-in-the-denominator chart is the best idea on the page) |
| 4.3 | Labour, capital or resource abundant, evidence | answered | `s4-capital-per-worker` (145 of 173, 21 of 45), `s4-abundance-ratios` (her second measure), `s4-resource-rents` (73 of 197, 33 of 46), `s4-endowments-table` |
| 4.4 | Does RCA match Heckscher-Ohlin | answered, weak | Text: resource half fits, labour half fails, "suggestive, not a test". No chart tests the failure |
| 4.5 | What exporters look like (optional) | not answered, stated | No firm-level file in the approved data. Said plainly on the page |
| 5.1 | Value added vs gross exports, foreign content | answered | `s5-value-added-vs-gross`, `s5-foreign-content-share` (42 of 80, 1 of 8), `s5-sectors-foreign-content`, `s5-rank-table` |
| 5.2 | GVC participation backward and forward | answered | `s5-participation-sen-civ`, `s5-rank-table`, `s5-ssa-participation`, `s5-eora-peers` (warning), `s5-export-coverage`, `s5-eora-gap-check`. Weak: regional N is 8 |
| 5.3 | Upstream or downstream | answered | `s5-forwardness-country` (47 of 80, 8 of 8), `s5-sources-disagree`, `s5-forward-foreign-industries`. Sources disagree and the page says which it trusts and why |
| 5.4 | Most GVC-integrated sectors | answered | `s5-wb-sectors-table`, `s5-forwardness-sectors`, `s5-sectors-table` |
| 6.1 | FDI inflows % GDP, 15-20 years | answered | `s6-inflows-gdp` (8 of 144, 4 of 40 under the rule, 20 of 192 and 4 of 45 for all), `s6-inflows-usd`, `s6-inflows-by-instrument`, `s6-rank-table`, `s6-rank-exclusions` |
| 6.2 | FDI stock by source country | answered | `s6-stock-by-source` (own report vs mirror), `s6-stock-source-trend`, `s6-stock-source-mirror`, `s6-inward-stock-gdp` (35 of 144, 10 of 41) |
| 6.3 | FDI stock by sector | **partly** | No source publishes it, searched and stated. Stand-ins: `s6-flows-by-sector` (2024 debt inflows by sector) and `s6-waemu-stock-by-sector` (the bloc, not Senegal) |
| 6.4 | Greenfield vs M&A | answered | `s6-greenfield-ma`, `s6-greenfield-ma-peers` (37 of 142, 16 of 41) |
| 6.5 | What foreign firms are looking for | answered | `s6-fdi-motives` (our grouping, stated), `s6-debt-share-stock`. Weak: one year of sector flows |
| 6.6 | Does Senegal invest abroad, where, which sectors | **partly** | Where: `s6-outward-destinations`. Which sectors: no source, stated |
| 6.7 | Outward FDI relative to GDP | answered | `s6-outward-stock-gdp` (86 of 129, 12 of 32), `s6-outflows-gdp` (71 of 124, 11 of 31) |
| 7.1 | WTO, average MFN tariff, peaks | answered | `s7-tariff-ranks` (95 of 132, 10 of 36, ties stated), `s7-cet-bands`, `s7-bound-applied`, `s7-tariff-peers`, `s7-market-access` |
| 7.2 | PTAs: partner, year, scope | answered | `s7-agreements` (20 rows, DESTA scope and depth, status). Pending G1.9 for the AfCFTA and AGOA sentences |
| 7.3 | Regional bloc and stage of integration | answered | `s7-integration-stages`, `s7-bloc-members`, `s7-cet-bands` |
| 7.4 | Non-tariff measures | answered | `s7-ntm-chapters`, `s7-ntm-coverage`, `s7-ntm-sectors`. Inventory is 2012, flagged on every chart. No rank, reason given |
| 7.5 | BITs in force, how many, with whom | answered | `s7-bits-table` (29 signed, 21 in force, counts check), `s7-bits-timeline`, `s7-bits-fdi-sources`, `s7-investment-provisions` |
| 7.6 | SEZs and their role in FDI | **partly** | `s7-sez-regime` describes the regime. "We cannot measure it", with indirect evidence from the 2024 sector split. Honest, but the question is not answered |
| 7.7 | Recent restrictions or controversies | answered | `s7-restrictions` (14 rows, newest first) |
| 9.1 | One policy, shock or episode distinctive to Senegal | answered | Oil and gas under the CFA peg in a debt crisis. `s9-timeline` (19 dated events with the quote checked), `s9-export-mix`, `s9-oil-destinations`, `s9-monthly-ramp`, `s9-monthly-tonnes`, `s9-debt` |
| 9.2 | Argued with own data, limits stated | answered | `s9-rer-under-peg`, `s9-inflation-gap`, `s9-waemu-inflation`, `s9-growth-split`, `s9-sector-shares`, `s9-fiscal-balance`, `s9-current-account`, `s9-what-to-watch`. Ten limits listed. Weak: 19 months of data, 2025 current account differs by 4 points of GDP across sources |
| X1 to X5 | Gravity, Dutch disease twist, From class boxes, peer switcher, Methods page | done | All on the site |
| X6, X7 | Draft shown at office hours, submitted Dec 10 | not yet | Cayden |

## 4. Charts and pages with something missing

**Structural audit (143 chart files, `reviews/wave5/scratch/r2_chart_audit.py` and the rendered pages):** no chart
is missing an axis label, a unit, a footnote, a source with link and date, or a takeaway. Nothing to list.

**Presentation defects she will see** (not schema failures, but they read as unfinished):

| Chart or page | Defect |
|---|---|
| `s1-facts-table` | Source column prints internal claim ids "[C24]", "[C01, C09]", "[C49, C23]" on 13 of 15 rows. First table on the first section page |
| `s3-top-exports`, `s3-top-imports` | Product column shows config sub-groups instead of HS4 names (HS 1202 "Vegetable products" is groundnuts, HS 2523 and 2510 share one label). Note says the names come from a file "once added" |
| `gravity-coefficients`, `gravity-predicted-vs-observed`, `gravity-distance-scatter`, `gravity-distance-elasticity-by-year`, `gravity-partner-residuals`, `gravity-peer-distance-elasticity` | The same 10-line sample and distance paragraph is repeated in all six notes |
| `gravity-partner-residuals` | Log-scale y-axis tick labels read "2 5 1 2 5 10 2 5 100 2 5" (minor ticks without their base) |
| `s3-export-partners`, `s3-import-partners`, `s3-partner-shares` | Note carries a 6 to 10 partner list of product mixes, a wall of text under the chart |
| `s7-agreements`, `s7-integration-stages`, `s3-concentration-table` | Clipped at the right edge at 1440 px, last column cut mid-word, with only a small "scroll sideways" hint. Fine on the phone |
| `s4-fuel-share` vs `s4-endowments-table` | "World" is the BACI aggregate (13 percent) on the chart and the median across economies (5.1 percent) in the table. Same for "Sub-Saharan Africa" (48 exporters combined vs median 4.2 percent). Both are labelled, but the reader has to work |
| `s6-rank-exclusions` | 26 rows of Caribbean islands and investment hubs appear before the first FDI number on the FDI page |
| `s6-greenfield-ma` | Sixteen "0" value labels for years with deals but no recorded value, noisy |
| Section pages | Very long: S3 44,600 px, S7 35,800 px, S2 31,000 px, S9 30,400 px and S6 30,100 px on a laptop. The "On this page" list helps, the verdicts still sit far down |
| Prompt Log page | 114 of 123 human prompts are the same one-line queue command. The substantive prompts are the 98 sent to helper agents, hidden under "Show" filters |

**Indices without a global and a regional rank:** none without a stated reason. Five measures give one rank and
say why: B-READY overall (no overall rank exists, topic ranks of 100 and of 27 are given), IMF real effective
exchange rate change (Africa-only series, 25 of 42 regional), IMF non-oil growth (Africa-only, 34 of 43),
non-tariff measures (inventories not comparable across countries, no rank), WAEMU inflation (8 countries).

**Pages without a "From class" box:** Home, Methods, Prompt Log, All charts. None is a rubric section. Every
section page has one (1, 2, 3 and its gravity block, 4, 5, 6, 7, 9), each with lecture dates and readings.

## 5. What she would question, in her voice

Sources and clearance
- "Three things are 'waiting for the professor'. Nobody asked me. Which poverty line, CEPII distances, and these
  ECOWAS and USTR pages. Ask me at office hours, don't leave thirteen yellow boxes on the site."
- "Your AI checks file says 'No entries yet'. I asked you to analyze AI output critically. Where is it?"
- "Your prompt log is one hundred and fourteen copies of 'run one round of the work queue'. Where are the prompts
  that did the thinking? If they are the ones to the helper agents, say so at the top of the page."
- "BACI imports for Senegal are 30 to 56 percent above the World Bank's. You chose WDI for levels and BACI for
  shares. Good. But then your partner HHI and your gravity sample are all BACI. Does the gap change the ranks?"

Methods
- "No importer fixed effects in the gravity regression. I know you have one exporter. So why not stack Senegal,
  Côte d'Ivoire, Ghana and Mali as exporters and put in exporter and importer effects, as in the problem set?
  You already ran the four regressions for the peer chart."
- "A France dummy identified off one partner is not a coefficient, it is France's residual. Say that in the
  table, not only in the text."
- "Your OLS distance elasticity is -1.17 and your PPML is -0.61. Your ECOWAS effect is 13.7 times in OLS and not
  significant in PPML. Which one do you believe, and why does the headline stay OLS?"
- "Wigs at the top of the RCA list. You explain it well. But if the point of Problem Set 1 was to find where a
  country is strong, why not also show the top five weighted by export value, since you say that in words anyway?"
- "FDI ranks: you drop 48 economies by a rule you wrote. You show both versions, fine. But 'top ten in the world'
  is true only under your rule. The text should lead with the all-economies rank and then say what the rule does."
- "Your GVC 'regional rank' is 4 of 8. That is not a rank, that is a list of eight countries. Say that, and lean
  on the Eora comparison with the warning rather than on 'of 8'."
- "Openness: the text says 71.1 percent in 2025 and the rank is for 2024 at 68.2 percent. Pick one year for the
  headline sentence."
- "Manufactures share: you count cotton as a manufacture and cement as a commodity because you map whole HS
  chapters. Why not use the SITC concordance you already have from UNCTAD?"

Claims
- "Dutch disease in nineteen months. You cannot see it in nineteen months, and you say so. So is this a case
  study or a watch list? Make the first paragraph the verdict: nothing visible, the live risk is the debt."
- "The 2025 current account is -1.2 percent in the IMF and -5.5 percent in the World Bank. That is a four-point
  gap on the number your 'external balance swung first' claim depends on. Which do you use for the rank, and
  would the rank hold with the other?"
- "FDI inflows of 36.6 million in 2025 'unexplained', against 3.3 percent of GDP in the IMF. That is not a
  footnote, that is a finding about the data. Which do you believe?"
- "Who are the new authorities? Your profile names the president and stops. The audit that found 37 points of
  hidden debt came from a change of government. The case study needs that sentence."
- "Your 'resource-seeking 41.6 percent, market-seeking 37.8 percent' grouping is yours, from one year of loans,
  not equity. Say in the takeaway that this is loans only."
- "Senegal 'ranks 1 of 48 in Sub-Saharan Africa' on import diversification. Fine, but a diversified import base for
  a country that buys fuel and rice from everyone is not an achievement. You say 'not a grade' for openness. Say
  it here too."
- "The SEZ question asks about their role in FDI. 'We cannot measure it' is honest. Then tell me what the WTO
  review and APIX do say about approvals and jobs, even if it is from 2017, so the answer is not empty."

## 6. AI-check candidates from this grade

`reviews/ai-checks/T5.3-r2.md`: two entries, both internal build language left in text she reads
(`s1-facts-table` claim ids, `s3-top-exports` and `s3-top-imports` "once added" note with group-name labels).
No wrong number was found. Spot arithmetic checked and correct: openness and HHI ranks, 1/HHI partner counts,
BIT counts (21 in force, 10 ECA, 11 pre-1998, 51 percent of stock covered), gravity exp() conversions, FDI rank
rule arithmetic (192 - 48 = 144), TiVA shares (1,780 / 6,593 = 27.0 percent), capital per worker ratios.

## 7. Only Cayden can do these

1. Write "Our take" on the AI-check candidates and move them into `AI-CHECKS.md` (fix 1).
2. Ask Ramondo the three pending questions and record her answers in `DECISIONS.md` (fix 3).
3. Decide whether a dated sentence on the 2024 change of government is allowed under G1.10 (fix 4).
4. Submit the Markdown files with the link on Dec 10 (G4) and show her the draft at office hours (X6).
