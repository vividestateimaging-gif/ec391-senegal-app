# Rubric Checklist

Every requirement in Ramondo's updated guidelines (GUIDELINES_country_app_F26_v2.pdf, posted Oct 15), one row each.
Status: `todo`, `draft`, `done`, `verified` (V1 checked the numbers). Nothing ships until every row is `verified`.
"Where" = the chart id in `charts/` or the takeaway file that answers it.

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
| G1 | Construct our own figures and tables from raw data. No copied charts | todo | validate_charts.py |
| G2 | Rankings, e.g. "ranks 4th in its region on Rule of Law (WGI)" | todo | |
| G3 | Only sources approved in class or pre-cleared with her | todo | SOURCES.md |
| G4 | Submit the Markdown file alongside the website link | todo | prompt-log/ |
| G5 | Label axes, units, footnotes, source on every figure/table | todo | validate_charts.py |
| G6 | Analyze AI output critically, keep prompts in Markdown | todo | AI-CHECKS.md, PROMPTS.md |

## 1. Country profile
| # | Requirement | Status | Where |
|---|---|---|---|
| 1.1 | Geography, population, official language(s), political system, capital | todo | |
| 1.2 | Historical trajectory: development phases, structural breaks | todo | |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average | todo | |

## 2. Macro, business climate, governance and institutions
| # | Requirement | Status | Where |
|---|---|---|---|
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series | todo | |
| 2.2 | Population below $2.15/day, Gini | todo | |
| 2.3 | B-READY / Doing Business rank and score vs region | todo | |
| 2.4 | WGI six dimensions, radar or table | todo | |
| 2.5 | Corruption Perceptions Index rank and trend | todo | |
| 2.6 | Logistics Performance Index | todo | |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment | todo | |

## 3. Openness and trade patterns
| # | Requirement | Status | Where |
|---|---|---|---|
| 3.1 | Openness (X+M)/GDP over time vs regional peers | todo | |
| 3.2 | Trade balance, goods and services charted separately | todo | |
| 3.3 | Export and import structure by product | todo | |
| 3.4 | Major trading partners | todo | |
| 3.5 | Geographic concentration: depends on one or two partners? | todo | |
| 3.6 | 20-year evolution: toward/away from manufacturing, services, commodities? | todo | |
| 3.7 | Does trade follow gravity? (our regression) | todo | |

## 4. Specialization and comparative advantage
| # | Requirement | Status | Where |
|---|---|---|---|
| 4.1 | RCA by sector, compared with 2-3 regional peers | todo | |
| 4.2 | Has comparative advantage shifted over the past decade? Which direction? | todo | |
| 4.3 | Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP) | todo | |
| 4.4 | Does RCA match the Heckscher-Ohlin prediction? | todo | |
| 4.5 | What exporters look like (optional, if data exists) | todo | |

## 5. Position in global value chains
| # | Requirement | Status | Where |
|---|---|---|---|
| 5.1 | Value-added vs gross exports: size of foreign content | todo | |
| 5.2 | GVC participation: backward + forward | todo | |
| 5.3 | Upstream or downstream? | todo | |
| 5.4 | Most GVC-integrated sectors | todo | |

## 6. Foreign direct investment
| # | Requirement | Status | Where |
|---|---|---|---|
| 6.1 | FDI inflows % GDP, 15-20 year series | todo | |
| 6.2 | FDI stock by source country | todo | |
| 6.3 | FDI stock by sector | todo | |
| 6.4 | Greenfield vs M&A if available | todo | |
| 6.5 | What does the sector pattern say foreign firms are looking for? | todo | |
| 6.6 | Does Senegal invest abroad? Where, which sectors? | todo | |
| 6.7 | Outward FDI relative to GDP | todo | |

## 7. Trade policy and major agreements
| # | Requirement | Status | Where |
|---|---|---|---|
| 7.1 | WTO membership, average MFN applied tariff, peak tariffs | todo | |
| 7.2 | PTAs: partner, year in force, scope (goods / services / investment) | todo | |
| 7.3 | Regional bloc and stage of integration (FTA, CU, common market) | todo | |
| 7.4 | Non-tariff measures (TRAINS): SPS, TBT, licensing | todo | |
| 7.5 | BITs in force: how many, which partners | todo | |
| 7.6 | SEZs / export processing zones and their role in FDI | todo | |
| 7.7 | Recent restrictions or controversies | todo | |

## 9. Case study (her numbering skips 8)
| # | Requirement | Status | Where |
|---|---|---|---|
| 9.1 | One policy, shock or episode distinctive to Senegal | todo | |
| 9.2 | Argued with our own data, limits stated | todo | |

## Our extras
| # | Extra | Status | Where |
|---|---|---|---|
| X1 | Gravity regression (OLS + PPML) with plain-English results | todo | |
| X2 | Dutch disease with the CFA peg twist | todo | |
| X3 | "From class" callout in every section | todo | config/class_links.json |
| X4 | Peer switcher + year slider | todo | |
| X5 | Methods page with formulas and data dictionary | todo | |
| X6 | Draft shown to Ramondo at office hours | todo | reviews/ramondo-feedback.md |
| X7 | Submitted Thu Dec 10 | todo | |
