# Rubric Checklist

Every requirement in Ramondo's updated guidelines (GUIDELINES_country_app_F26_v2.pdf, posted Oct 15), one row each.
Status: `todo`, `draft`, `done`, `verified` (V1 checked the numbers). Nothing ships until every row is `verified`.
"Where" = the chart id in `charts/` or the takeaway file that answers it.

Statuses last updated at the T2.10 Wave 2 merge (Mon Nov 9 2026). `draft` = answered in `analysis/<section>/takeaways.md` with charts that pass the validator, not yet written up as page text or checked by Wave 5. Rows still `todo` say why. "Pending G1.x" = rests on a source waiting for Ramondo, with the `DECISIONS.md` fallback in use.

## Rubric weights
| Criterion | Weight |
|---|---|
| Data quality (sources used, quality of visuals) | 25% |
| Depth of trade and FDI analysis (RCA, GVC, ...) | 35% |
| Appropriateness of case study and country generalities | 20% |
| Group management (confidential self-assessment survey) | 20% |

## Guiding principles (apply to everything)
| # | Requirement | Status | Where |
|---|---|---|---|
| G1 | Construct our own figures and tables from raw data. No copied charts | draft | 142 chart files, each written by a script in `analysis/` from `data/clean/`. validate_charts.py passes 142/142. Wave 5 (T5.1) re-derives the numbers |
| G2 | Rankings, e.g. "ranks 4th in its region on Rule of Law (WGI)" | draft | Global and Sub-Saharan ranks with "of N" and direction in the takeaways of s1 to s7 and s9, e.g. s2-index-ranks, s3-openness-rank, s4-endowments-table, s5-rank-table, s6-rank-table, s7-tariff-ranks, s9-debt |
| G3 | Only sources approved in class or pre-cleared with her | draft | SOURCES.md. validate_charts.py checks every source URL against the approved domains. Fallbacks final as of Tue Dec 8 (DECISIONS.md C1 to C3), so no chart relies on an uncleared source and none carries a pending flag: both World Bank poverty lines shown (C1), distances from World Bank capital coordinates and no CEPII Gravity (C2), official texts not used (C3), with the 11 section 7 facts that rested only on them cut and the BCEAO and WTO fallbacks kept. The section 7 build and check_numbers.py stop on any official-text host (F-20261129-12) |
| G4 | Submit the Markdown file alongside the website link | todo | Not yet: prompt-log/PROMPTS.md is filling automatically and goes in with the link at T7 |
| G5 | Label axes, units, footnotes, source on every figure/table | draft | validate_charts.py requires axis labels, units, source, URL, date and takeaway on all 142 charts. How the app shows them is checked in T4.1 and Wave 5 |
| G6 | Analyze AI output critically, keep prompts in Markdown | todo | Not yet: AI-CHECKS.md has no entries. 82 candidates in `reviews/ai-checks/` wait for Cayden's "Our take" at Gate 2. PROMPTS.md logs every prompt |

## 1. Country profile
| # | Requirement | Status | Where |
|---|---|---|---|
| 1.1 | Geography, population, official language(s), political system, capital | draft | s1-facts-table, `analysis/s1/takeaways.md`. Election details left off (G1.10) |
| 1.2 | Historical trajectory: development phases, structural breaks | draft | s1-income-timeline, s1-timeline-events, s1-phases-table, s1-growth-decomposition, s1-income-peers |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average | draft | s1-human-development-table, s1-hdi-trend, s1-life-expectancy, s1-literacy, s1-enrollment |

## 2. Macro, business climate, governance and institutions
| # | Requirement | Status | Where |
|---|---|---|---|
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series | draft | s2-gdp-levels, s2-gdp-peers, s2-gdp-per-capita-usd, s2-gdp-per-capita-ppp, s2-real-growth, s2-macro-ranks, `analysis/s2/takeaways.md` |
| 2.2 | Population below $2.15/day, Gini | draft | s2-poverty-215 and s2-poverty-300 (pending G1.6, both lines shown), s2-gini |
| 2.3 | B-READY / Doing Business rank and score vs region | draft | s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks |
| 2.4 | WGI six dimensions, radar or table | draft | s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks |
| 2.5 | Corruption Perceptions Index rank and trend | draft | s2-cpi-trend, s2-cpi-ranks, s2-index-ranks |
| 2.6 | Logistics Performance Index | draft | s2-lpi-trend, s2-lpi-ranks, s2-lpi-components (Senegal's latest LPI is 2018) |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment | draft | s2-index-ranks plus each index chart above, `analysis/s2/takeaways.md`. Gate 2: which "top quarter" counting rule to use |

## 3. Openness and trade patterns
| # | Requirement | Status | Where |
|---|---|---|---|
| 3.1 | Openness (X+M)/GDP over time vs regional peers | draft | s3-openness, s3-openness-rank, s3-exports-imports-gdp, `analysis/s3/takeaways.md` |
| 3.2 | Trade balance, goods and services charted separately | draft | s3-goods-balance, s3-services-balance, s3-goods-balance-peers, s3-services-balance-peers, s3-current-account, s3-exports-imports-gdp, s3-services-share |
| 3.3 | Export and import structure by product | draft | s3-export-structure, s3-import-structure, s3-top-exports, s3-top-imports, s3-fuel-export-share, s3-structure-2025-comtrade, s3-composition-shift-table, s3-baci-vs-wdi |
| 3.4 | Major trading partners | draft | s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs, s3-baci-vs-wdi |
| 3.5 | Geographic concentration: depends on one or two partners? | draft | s3-partner-hhi-exports, s3-partner-hhi-imports, s3-concentration-table, s3-partner-shares |
| 3.6 | 20-year evolution: toward/away from manufacturing, services, commodities? | draft | s3-composition-shift-table, s3-commodity-shift, s3-services-share, s3-fuel-export-share, s3-fuel-exports-comtrade, s3-structure-2025-comtrade |
| 3.7 | Does trade follow gravity? (our regression) | draft | gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, `analysis/gravity/takeaways.md`. Pending G1.8 (distances use the fallback) |

## 4. Specialization and comparative advantage
| # | Requirement | Status | Where |
|---|---|---|---|
| 4.1 | RCA by sector, compared with 2-3 regional peers | draft | s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-chapter-detail, s4-rca-fuels-effect, `analysis/s4/takeaways.md` |
| 4.2 | Has comparative advantage shifted over the past decade? Which direction? | draft | s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend |
| 4.3 | Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP) | draft | s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share |
| 4.4 | Does RCA match the Heckscher-Ohlin prediction? | draft | s4-abundance-ratios, s4-endowments-table, s4-chapter-detail |
| 4.5 | What exporters look like (optional, if data exists) | todo | Optional, no data: `data/clean/` has no exporter-level file. Stated in `analysis/s4/takeaways.md` |

## 5. Position in global value chains
| # | Requirement | Status | Where |
|---|---|---|---|
| 5.1 | Value-added vs gross exports: size of foreign content | draft | s5-value-added-vs-gross, s5-foreign-content-share, s5-sectors-foreign-content, s5-sectors-table, s5-rank-table, `analysis/s5/takeaways.md` |
| 5.2 | GVC participation: backward + forward | draft | s5-participation-sen-civ, s5-ssa-participation, s5-rank-table, s5-eora-peers, s5-eora-peers-split, s5-eora-gap-check, s5-export-coverage |
| 5.3 | Upstream or downstream? | draft | s5-forwardness-country, s5-forwardness-sectors, s5-forward-foreign-industries, s5-participation-sen-civ, s5-sources-disagree, s5-wb-sectors-table |
| 5.4 | Most GVC-integrated sectors | draft | s5-sectors-table, s5-sectors-foreign-content, s5-forwardness-sectors, s5-wb-sectors-table |

## 6. Foreign direct investment
| # | Requirement | Status | Where |
|---|---|---|---|
| 6.1 | FDI inflows % GDP, 15-20 year series | draft | s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions, `analysis/s6/takeaways.md`. 2025 shown as preliminary (G1.4). Gate 2: the rank rule |
| 6.2 | FDI stock by source country | draft | s6-stock-by-source, s6-stock-source-mirror, s6-stock-source-trend, s6-inward-stock-gdp, s6-rank-table |
| 6.3 | FDI stock by sector | draft | Partly answered: s6-flows-by-sector, s6-waemu-stock-by-sector, s6-fdi-motives. No source publishes Senegal's stock by sector (BCEAO, OECD, IMF DIP and UNCTADstat searched), so BCEAO's 2024 FDI debt inflows by sector and the WAEMU-wide stock by sector stand in, with the limit stated |
| 6.4 | Greenfield vs M&A if available | draft | s6-greenfield-ma, s6-greenfield-ma-peers, s6-rank-table |
| 6.5 | What does the sector pattern say foreign firms are looking for? | draft | s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend. Gate 2: the motive grouping |
| 6.6 | Does Senegal invest abroad? Where, which sectors? | draft | Partly answered: s6-outward-destinations, s6-outward-stock-gdp. Where yes. Which sectors: no approved source splits outward FDI by sector, stated |
| 6.7 | Outward FDI relative to GDP | draft | s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table |

## 7. Trade policy and major agreements
| # | Requirement | Status | Where |
|---|---|---|---|
| 7.1 | WTO membership, average MFN applied tariff, peak tariffs | draft | s7-tariff-peers, s7-tariff-ranks, s7-bound-applied, s7-cet-bands, s7-market-access, `analysis/s7/takeaways.md` |
| 7.2 | PTAs: partner, year in force, scope (goods / services / investment) | draft | s7-agreements (pending G1.9), s7-market-access |
| 7.3 | Regional bloc and stage of integration (FTA, CU, common market) | draft | s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands |
| 7.4 | Non-tariff measures (TRAINS): SPS, TBT, licensing | draft | s7-ntm-coverage, s7-ntm-chapters, s7-ntm-sectors. Senegal's inventory is from 2012, flagged as old |
| 7.5 | BITs in force: how many, which partners | draft | s7-bits-table, s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions |
| 7.6 | SEZs / export processing zones and their role in FDI | draft | s7-sez-regime (pending G1.9), s7-bits-fdi-sources |
| 7.7 | Recent restrictions or controversies | draft | s7-restrictions (pending G1.9) |

## 9. Case study (her numbering skips 8)
| # | Requirement | Status | Where |
|---|---|---|---|
| 9.1 | One policy, shock or episode distinctive to Senegal | draft | s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, `analysis/s9/takeaways.md` |
| 9.2 | Argued with our own data, limits stated | draft | 13 s9 charts (s9-export-mix, s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account, s9-oil-destinations, s9-what-to-watch). 10 limits stated in `analysis/s9/takeaways.md` |

## Our extras
| # | Extra | Status | Where |
|---|---|---|---|
| X1 | Gravity regression (OLS + PPML) with plain-English results | draft | gravity-* (6 charts), `analysis/gravity/takeaways.md`. Pending G1.8 |
| X2 | Dutch disease with the CFA peg twist | draft | s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-fiscal-balance, s9-monthly-tonnes, s9-what-to-watch |
| X3 | "From class" callout in every section | todo | Not yet: config/class_links.json has the Wave 1 links. T4.1 puts them on the pages and T6.0 refreshes them after Nov 24 |
| X4 | Peer switcher + year slider | todo | Not yet: T4.2 (Wave 4) |
| X5 | Methods page with formulas and data dictionary | todo | Not yet: T4.3 (Wave 4) |
| X6 | Draft shown to Ramondo at office hours | todo | Not yet: T6.1 prepares it. reviews/ramondo-feedback.md |
| X7 | Submitted Sat Dec 5 (fallback Tue Dec 8, deadline Fri Dec 11) | todo | Not yet: T7, then Cayden uploads |
