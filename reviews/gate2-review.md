# Gate 2 review sheet (for Fri Nov 13, about 1 hour)

Built Mon Nov 9, 12:47 by `scripts/build_gate2_review.py` for queue task G2-REVIEW. Background: `reviews/wave2-report.md`.

Wave 2 answered every rubric question from 1.1 to 9.2 with our own charts (142 chart files, all passing the validator). Gate 2 is where you read those answers as a reader would and decide the open calls. Nothing waits on you before then. The queue keeps writing pages in the meantime and has written each open call so it is easy to change. Pages drafted so far: `content/s1.md`, `s2.md`, `s7.md` and `s9.md` (Wave 3), plus the section 3 and 4 drafts. Each writer's progress file in `reviews/wave3/` lists every sentence that depends on a call below, with the wording to swap in.

## How to use this sheet

1. **Part 1, the decisions (about 20 minutes).** 18 calls, each with our recommendation. Write your answer after "Your call:".
2. **Part 2, every takeaway (about 20 minutes).** One headline answer per rubric row, copied word for word from the section's takeaways file. For each: do you understand it, do you believe it, and does it answer her question? Write a note only where the answer is no. The full detail is in the file named under each section.
3. **Part 3, every AI-check candidate (about 20 minutes).** 94 candidates, each a time an AI output was wrong and how we caught it. For each: keep it for `AI-CHECKS.md` (yes or no) and write "Our take" in your own words (one or two sentences on why it happened and what it teaches about using AI for data work). The rubric row G6 "analyze AI output critically" stays open until `AI-CHECKS.md` has entries, and only your words can go in "Our take".
4. **Hand it back.** Save your filled-in copy as `inbox/gate2-notes.md` (or paste only your answers there) and restart the queue. The next round turns each kept candidate into an `AI-CHECKS.md` entry with your words as "Our take", and each flag into a fix task. Re-running the script overwrites this file, so write in the copy.

## Part 1. Decisions only you can make (about 20 minutes)

Each item says what is open, what we recommend and why. Write your answer after **Your call:**. Items 1 to 5 are about the case study, which carries most of the 20% case study criterion.

**D1. Confirm the 2016 gas find (section 9).** Round 3 queued a fix to stop naming the GTA field for the 2016 gas find, because the IMF page it cited (Country Report 19/28, page 5) does not name it. The Wave 2 merge searched the whole report and found that page 8, paragraph 8 does: "large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016." So the fact was kept and its quote moved to page 8, where the script checks it. This departed from the queued instruction.

We recommend: confirm. Candidate T2.10-1 in Part 3 records it.

**Your call:**

**D2. The GDP basis of the section 9 ratios (G1.3).** G1.3 says every "% of GDP" uses World Bank WDI GDP. Section 9's debt and current account ratios use the IMF's, the World Bank's or BCEAO's own GDP instead, footnoted on every chart, because no approved file gives Senegal's 2024 and 2025 debt stock or current account in a currency to divide by WDI GDP.

We recommend: approve the footnoted exception. The other choice is a data task to find those levels.

**Your call:**

**D3. "Oil output is already at capacity" (section 9, what to watch).** The World Bank's April 2026 Macro Poverty Outlook says oil output is "already at capacity" and "eases from its 2025 peak". ANSD's crude tonnes for January to September 2026 are 13.1% above the same months of 2025. The page reports both.

We recommend: keep both, side by side, since the forecast was published before most of the 2026 months were in. The other choice is to drop the quote.

**Your call:**

**D4. "About 18 months" in G1.1.** The computed count of production months is 19 in the annual data (June 2024 to December 2025) and 28 in ANSD's monthly data (to September 2026). The site uses the computed counts.

We recommend: update G1.1's wording to match. Nothing on the site changes.

**Your call:**

**D5. The case study verdict.** "No Dutch disease is visible after 19 months of oil. The live risk is fiscal: debt 127.7% of GDP in 2025, 181 of 190 worldwide (1 = lowest)." Do you believe it, and is it the argument you want to make to Ramondo?

**Your call:**

**D6. Which version of three late-2025 ANSD totals.** ANSD posted three late-2025 monthly totals twice. We use the June 2026 re-posting, which matches ANSD's own year-to-date total and UN Comtrade. The oil and gas lines are the same in both versions.

We recommend: keep the June 2026 version.

**Your call:**

**D7. The FDI rank rule (section 6).** FDI ranks leave out economies under 1 million people and 24 financial centres named by UNCTAD (the UK stays in), with the all-economy ranks shown alongside. In 2024 that gives 8 of 144 under the rule and 20 of 192 for all economies.

We recommend: approve, because tax-haven flows swamp small-country FDI ratios and both ranks are shown.

**Your call:**

**D8. Why foreign firms invest (section 6).** The split of 2024 inflows into "resource-seeking" and "market-seeking" is our own grouping of BCEAO's sector names.

We recommend: approve, with the grouping stated on the page.

**Your call:**

**D9. How strictly to read G1.10 (section 1).** G1.10 says the profile names the president "and nothing more" about elections. The facts table (s1-facts-table) and the section 1 takeaway also say how the president is elected (direct vote, five-year term, two terms at most, the 2016 referendum). The facts table adds "elected in 2024", and both section 1 timelines (s1-timeline-events, s1-income-timeline) give the 24 March 2024 election. Each of them then says it gives no other election details, which contradicts itself (candidate T3.1-1). The page text (`content/s1.md`) follows G1.10 strictly. The looser wording is ready to paste in `reviews/wave3/T3.1.md`.

We recommend: keep G1.10 strict and ask the section 1 analyst to cut the election rules and the election date from those three charts, so they match the page. Or loosen G1.10 to allow the rules for electing a president and the 2024 election date, which come from World Bank, WTO or BCEAO documents, not from news. Either way, the "no other election details" lines go.

**Your call:**

**D10. The "top quarter" count (section 2).** Section 2 says Senegal is in the top quarter of Sub-Saharan Africa on 9 of 12 index measures. It counts a rank as top quarter when (rank minus 1) / (N minus 1) is 0.25 or less, so 7 of 27 counts. Counting rank / N of 0.25 or less, as most readers would, gives 7 of 12 (an orchestrator recount in round 2, not yet in a chart).
The page (`content/s2.md`, section 2.7) leads with the ranks themselves and states the current rule in plain words. The swap wording for either choice is in `reviews/wave3/T3.1.md`.

We recommend: use rank / N, say the rule on the page, and have the section 2 analyst recompute the count.

**Your call:**

**D11. Internal ids in chart text.** 34 chart files, in every section, show our internal ids (for example "G1.8" or "T1.2") to readers: 33 in their notes, and 3 section 5 charts in the takeaway line under the chart. Readers can't decode them. `python3 scripts/find_internal_ids.py` lists them (gravity 6, section 1: 4, 2: 2, 3: 3, 4: 8, 5: 8, 7: 1, 9: 2). The Wave 2 report named only sections 1, 2 and 7. The page text written in Wave 3 was asked to use plain words instead.

We recommend: plain words in the charts too, as one small fix task per section after Gate 2.

**Your call:**

**D12. The gravity headline (section 3).** Her Problem Set 1 template is OLS: distance elasticity -1.17 and GDP elasticity 0.82 (R squared 0.45, 193 partners). PPML keeps the zero-trade partners and gives a distance elasticity of -0.61 (p = 0.06).

We recommend: OLS as the headline because it is her template, with PPML as the robustness check.

**Your call:**

**D13. Wigs in the top five RCA products (section 4).** Wigs and hair articles (HS 67) are in Senegal's top five RCA list but are a 1.2% niche of exports.

We recommend: keep them, since that is her Problem Set 1 method, and say on the page why a small product can have a high RCA. The other choice is a minimum export share filter.

**Your call:**

**D14. Fix the "17 partners" in G1.8.** G1.8 says 17 partners lack capital coordinates (under 1% of trade). The gravity analyst found it is 14 (0.15% of trade), because Hong Kong, Israel and Macao do have coordinates.

We recommend: correct G1.8 to 14. No chart changes.

**Your call:**

**D15. Mali's trade data (section 3).** Mali's BACI figures look unreliable in 2003 and 2024 (for example, a 2003 "95.3% manufactures" that is an artefact). Section 3 keeps Mali as a peer with a caveat on those charts.

We recommend: keep Mali with the caveat.

**Your call:**

**D16. Two small data fixes before the Wave 5 checks.** (a) None of the six `data/clean/gvc_*` files has its own row in `data/MANIFEST.csv` (candidate S4-2). Their raw files are listed and section 5's chart sources point at the raw rows, but the step from clean file to raw file is not written down, and the Wave 5 number checker will look for it. (b) `data/clean/t18_case_study_quick_metrics.csv` labels crude exports "thousand tonnes" when the values are tonnes (candidates D-ANSD-1 and T2.9-3). No chart uses that row.

We recommend: yes to both, as one short data-puller fix task.

**Your call:**

**D17. Four small things the page writers found (sections 1, 2 and 7).** (a) Section 2 says Senegal's best regional WGI rank is Government Effectiveness (6 of 48), but Control of Corruption ties at 6 of 48. The script keeps the first of two tied items without saying so (candidate T3.1-2, `analysis/s2/governance.py` line 62). The page already names both. (b) The section 1 and 2 pages mention three lectures that `config/class_links.json` files under other sections: Fort (Oct 22, filed under section 5) on the section 1 page, and Costa Rica and Intel (Oct 29, filed under section 6) on the section 2 page. The sentences to delete, if you want them gone, are under "Checked, left as is" in `reviews/wave3/T3.1.md`. (c) The s7-bloc-members chart shows Guinea-Bissau's suspension from ECOWAS decision-making, marked pending clearance as G1.9 allows. The section 7 page leaves it out, because `SOURCES.md` says to leave the suspensions out until the ECOWAS texts are cleared. The sentence to add if Ramondo clears them is ready in `reviews/wave3/T3.2.md`. (d) "Only Ghana and Nigeria trade under the AfCFTA so far" (the s7-bloc-members takeaway and row 7.3 of the section 7 takeaways) is true only of the 15 West African countries in that chart. The page now says so (candidate T3.2-1).

We recommend: (a) yes, as one small fix to the section 2 script (name every tied dimension, and check the other "best" and "worst" picks), together with the D11 fixes. (b) keep them, since each answers that page's question. (c) keep the page as it is until Ramondo answers. (d) yes, add "of these 15" in the section 7 script with the D11 fixes, so no other page can lift the sentence without its scope.

**Your call:**

**D18. Anything else.** Write any other flag here (a takeaway you don't believe, a page you want changed). Each becomes a fix task.

**Your call:**

### Waiting on Ramondo (nothing for you to decide)
- G1.6 poverty line: both lines are shown.
- G1.8 CEPII distances: the gravity charts use World Bank capital coordinates.
- G1.9 official texts: 11 section 7 facts carry "(pending clearance)". If she has replied, paste her reply into `inbox/ramondo-reply.md`.

## Part 2. Every takeaway, row by row
Each line is the headline answer copied from the takeaways file, with the charts behind it. Ranks always say "of N" and give the direction. Write a note only where you don't understand it, don't believe it, or it doesn't answer her question.

### Section 1: Country profile

Full detail: `analysis/s1/takeaways.md`

**1.1 Geography, population, official language(s), political system, capital**
> Senegal is a republic of 18.9 million people (2025) on 196,710 km2 at Africa's westernmost point, on the Atlantic. Its capital is Dakar, its official language is French and its president is Bassirou Diomaye Faye.

Charts: s1-facts-table

Your note:

**1.2 Historical trajectory: development phases, structural breaks**
> Real income per person in 2025 was only 37% above its 1960 level. It slid to a low in 1994, the year of the CFA franc devaluation, first got back above the 1960 level in 2010 and has stayed above it only since 2014.

Charts: s1-income-timeline, s1-timeline-events, s1-phases-table, s1-growth-decomposition, s1-income-peers

Your note:

**1.3 HDI, life expectancy, literacy, access to education vs regional average**
> Senegal's HDI was 0.530 in 2023, below the Sub-Saharan average of 0.568, and ranks 169 of 193 worldwide and 27 of 48 in Sub-Saharan Africa. Health is a strength (life expectancy 68.9 years against 62.8, 6 of 48 in the region), but education is weak: adult literacy is 50% against 68% and mean years of schooling 2.9 against 6.2.

Charts: s1-hdi-trend, s1-life-expectancy, s1-literacy, s1-enrollment, s1-human-development-table

Your note:

### Section 2: Macro, business climate, governance

Full detail: `analysis/s2/takeaways.md`

**2.1 GDP, GDP per capita, real growth, 20-year series**
> Senegal's GDP was 37.0 billion US dollars in 2025, or 103.4 billion international dollars at PPP. GDP per person was 1,955 dollars (5,463 at PPP), and real GDP grew 4.4% a year from 2005 to 2025, against 3.5% for Sub-Saharan Africa.

Charts: s2-gdp-levels, s2-gdp-peers, s2-gdp-per-capita-usd, s2-gdp-per-capita-ppp, s2-real-growth, s2-macro-ranks

Your note:

**2.2 Population below $2.15 a day, Gini**
> At $2.15 a day (2017 PPP), 9.9% of Senegal's population was poor in 2021 (102 of 140 worldwide and 7 of 40 in Sub-Saharan Africa, 1 = least poor). The Gini index was 36.2 in 2021 (90 of 151 worldwide and 14 of 44 in Sub-Saharan Africa, 1 = most equal), below the Sub-Saharan median of 38.4.

Charts: s2-poverty-215, s2-poverty-300, s2-gini

Your note:

**2.3 B-READY and Doing Business rank and score vs region**
> B-READY 2025, the current World Bank measure, has no overall score or rank. Senegal's pillar scores (0 to 100) are Regulatory Framework 67.4 (5 of 27 in the region, 48 of 100 worldwide), Public Services 44.0 (10 of 27 in the region, 70 of 100 worldwide), Operational Efficiency 56.7 (7 of 27 in the region, 61 of 100 worldwide), above the Sub-Saharan average on all three. In the last Doing Business (2020, now discontinued) it ranked 123 of 190 worldwide and 16 of 48 in Sub-Saharan Africa.

Charts: s2-bready-pillars, s2-bready-topics, s2-doing-business

Your note:

**2.4 WGI six dimensions**
> Senegal ranks 10 of 48 in Sub-Saharan Africa on Rule of Law (119 of 215 worldwide) and scores above the Sub-Saharan average on all six WGI dimensions in 2025. Its best regional rank is Government Effectiveness (6 of 48) and its weakest is Political Stability (16 of 48).

Charts: s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law

Your note:

**2.5 Corruption Perceptions Index rank and trend**
> Senegal's CPI score rose from 36 in 2012 to 46 in 2025 (0 = highly corrupt, 100 = very clean), above the Sub-Saharan average of 32. In 2025 it ranks 65 of 182 worldwide and 6 of 48 in Sub-Saharan Africa, up from 94 of 176 and 16 of 47 in 2012.

Charts: s2-cpi-trend, s2-cpi-ranks

Your note:

**2.6 Logistics Performance Index**
> Senegal's latest LPI is 2018, because it is not covered by LPI 2023. It scored 2.25 out of 5 and ranked 141 of 160 worldwide and 28 of 39 in Sub-Saharan Africa, below the Sub-Saharan average of 2.45.

Charts: s2-lpi-components, s2-lpi-ranks, s2-lpi-trend

Your note:

**2.7 Global and regional rank on each index, and what it implies**
> Senegal is in the top quarter of Sub-Saharan Africa on 9 of 12 current index measures, including 6 of 7 governance measures, but in the lower half on the Logistics Performance Index (28 of 39, 2018). For trade and investment, institutions are a regional strength and moving goods is the weak link.

Charts: s2-index-ranks, s2-macro-ranks, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks, s2-bready-topics, s2-doing-business

Your note:

### Section 3: Openness and trade patterns

Full detail: `analysis/s3/takeaways.md`

**3.1 Openness vs peers**
> Senegal's trade was 71.1% of GDP in 2025, above the Sub-Saharan Africa aggregate on average over 2011 to 2024 and rising since 2003. On openness it ranks 107 of 172 worldwide and 18 of 42 in Sub-Saharan Africa in 2024 (1 = most open).

Charts: s3-openness, s3-openness-rank, s3-exports-imports-gdp

Your note:

**3.2 Trade balance, goods and services separately**
> Senegal runs deficits in both goods and services: goods -17.3% of GDP and services -8.5% of GDP in 2023, with no surplus year in either since 2003, the widest goods deficit among the four economies.

Charts: s3-goods-balance, s3-services-balance, s3-goods-balance-peers, s3-services-balance-peers, s3-current-account

Your note:

**3.3 Export and import structure**
> Exports are mostly primary commodities: fuels, gold and other mining were 53.6% of goods exports in 2024, then agriculture and food (17.9%), manufacturing (12.9%), chemicals (9.4%). Imports are led by manufacturing (46.2%), fuels (26.8%), agriculture and food (19.1%).

Charts: s3-export-structure, s3-top-exports, s3-import-structure, s3-top-imports, s3-structure-2025-comtrade

Your note:

**3.4 Major trading partners**
> Top export destinations in 2024: Mali, China, India, Switzerland, Spain. Top import sources: China, France, Russian Federation, India, Belgium. ECOWAS partners took 33.3% of exports but supplied only 5.5% of imports.

Charts: s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs

Your note:

**3.5 Geographic concentration**
> No. Its top destination (Mali) took 19.2% of exports and the top two 34.2% in 2024, so no single partner dominates. Export HHI 0.087 (about 11.5 equal-sized partners) ranks 62 of 212 worldwide and 8 of 48 in Sub-Saharan Africa (1 = most diversified).

Charts: s3-partner-hhi-exports, s3-partner-hhi-imports, s3-concentration-table

Your note:

**3.6 Twenty-year evolution**
> Toward commodities, away from manufacturing, not toward services. Primary commodities went from 59.4% of goods exports in 2003 to 79.6% in 2024, and fuels plus other mining from 12.9% to 53.6%.

Charts: s3-composition-shift-table, s3-commodity-shift, s3-services-share, s3-fuel-export-share, s3-fuel-exports-comtrade, s3-structure-2025-comtrade

Your note:

**3.7 Gravity**
> Answered by the gravity section (T2.4, `analysis/gravity/`, charts `gravity-*`).

Charts: gravity-*

Your note:

### Gravity (on the section 3 page)

Full detail: `analysis/gravity/takeaways.md`

**3.7 Does Senegal's trade follow gravity?**
> Yes. In her Problem Set 1 Q2 template (OLS of log exports on log partner GDP, log distance and the dummies, pooled 2003 to 2024 with year effects), a partner with 10% more GDP buys 8.2% more from Senegal and a partner 10% farther from Dakar buys 10.5% less. The distance elasticity is -1.17 (clustered SE 0.34) and the GDP elasticity 0.82 (SE 0.07), both clear at the 1% level, with R squared 0.45 over 3,455 positive partner-years and 193 partners [gravity-coefficients].

Charts: gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, `analysis/gravity/takeaways.md`. Pending G1.8 (distances use the fallback)

Your note:

**X1 Gravity regression (OLS plus PPML) with plain-English results**
> Two estimators, same regressors, same 2003 to 2024 sample [gravity-coefficients]:
> - **OLS, her template** (log exports, 3,455 positive flows, 193 partners, year effects, SEs clustered by partner): GDP 0.82, distance -1.17, border 2.25, France 2.30, ECOWAS 2.62, WAEMU 1.60. R squared 0.45.
> - **PPML, robustness** (exports in levels, all 4,362 partner-years including the 907 zeros, 201 partners): GDP 0.72, distance -0.61 (p = 0.06), border 2.48, France 0.41, ECOWAS 0.72 (p = 0.14), WAEMU 1.61. Squared correlation of fitted and actual exports 0.61.
> - **OLS, size and distance only** (comparable to her slide 8): GDP 0.77, distance -2.37, R squared 0.39.

Charts: gravity-* (6 charts), `analysis/gravity/takeaways.md`. Pending G1.8

Your note:

### Section 4: Comparative advantage

Full detail: `analysis/s4/takeaways.md`

**4.1 RCA by sector vs peers**
> In 2023 Senegal has a revealed comparative advantage in fish (RCA 14.9), fuels and mining (2.3), agriculture and food (2.2) and chemicals (1.11, almost all phosphoric acid), and none in manufacturing (0.23), a wider base than Côte d'Ivoire and Ghana (cocoa) or Mali (gold). Its largest top-five chapter in 2024, HS 28 Inorganic chemicals (phosphoric acid), ranks 8 of 212 economies worldwide and 3 of 48 in Sub-Saharan Africa on 2024 RCA.

Charts: s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-chapter-detail

Your note:

**4.2 Shift over the decade**
> Yes, toward minerals and fuels and away from fish and farm goods: between 2013 and 2023 fuels and mining rose from RCA 1.3 to 2.3 and chemicals from 0.88 to 1.11, while fish fell from 26.6 to 14.9 and agriculture and food from 3.1 to 2.2. First oil in 2024 took fuels to 31% of exports and mechanically cut every non-fuel RCA by 21% through the denominator (against 5% in 2023).

Charts: s4-rca-senegal-trend, s4-rca-shift-table, s4-rca-fuels-effect, s4-fuel-share

Your note:

**4.3 Labour-, capital- or resource-abundant**
> Labour-abundant and capital-scarce: capital per worker is 39,760 US$ (2023), 0.19 times the world median, and ranks 147 of 175 worldwide and 21 of 45 in Sub-Saharan Africa, while Senegal's share of the world's workers is 4.5 times its share of world GDP against 0.84 for capital. Only mildly resource-rich before oil: rents were 4.4% of GDP in 2021 (ranks 73 of 197 worldwide and 33 of 46 in Sub-Saharan Africa, 1 = highest), but fuels reached 31% of goods exports in 2024 (ranks 40 of 212 worldwide and 10 of 48 in Sub-Saharan Africa).

Charts: s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share, s4-endowments-table

Your note:

**4.4 Does RCA match Heckscher-Ohlin**
> Partly: with natural resources counted as factors the fit is good, since Senegal exports what uses its coast, phosphate rock, limestone, farmland and now oil intensively. The capital-versus-labour prediction fails, because a labour-abundant country should export labour-intensive manufactures, yet Senegal's RCA in apparel and footwear (HS 61, 62, 64) is 0.06, 0.06 and 0.19 and manufacturing as a whole is 0.23 (human capital ranks 135 of 145 worldwide).

Charts: s4-abundance-ratios, s4-endowments-table, s4-rca-broad-groups, s4-chapter-detail

Your note:

**4.5 What exporters look like (optional)**
> No data: `data/clean/` has no firm-level or exporter-level file (number of exporters, size, survival), so this row is not answered. A data-puller request is listed in `reviews/wave2/T2.5.md`.

Charts: none

Your note:

### Section 5: Global value chains

Full detail: `analysis/s5/takeaways.md`

**5.1 Value-added vs gross exports: size of foreign content**
> In 2022 foreign value added was 27.0% of Senegal's gross exports (USD 1,780 million of USD 6,593 million), so 73.0% of what Senegal exports is value made in Senegal. Its foreign content ranks 42 of 80 economies worldwide and 1 of 8 Sub-Saharan economies (OECD TiVA, 1 = highest), below the TiVA median of 27.4% and the highest of the 8 Sub-Saharan economies in TiVA (median 13.4%).

Charts: s5-value-added-vs-gross, s5-foreign-content-share, s5-rank-table, s5-sectors-table, s5-sectors-foreign-content

Your note:

**5.2 GVC participation: backward + forward**
> Senegal's GVC participation was 45.5% of gross exports in 2022: 27.0% backward plus 18.5% forward. It ranks 54 of 80 economies worldwide and 4 of 8 Sub-Saharan economies (1 = highest), below the TiVA median of 50.1% and above the Sub-Saharan median of 44.9%.

Charts: s5-participation-sen-civ, s5-ssa-participation, s5-rank-table, s5-eora-peers, s5-eora-peers-split, s5-export-coverage, s5-eora-gap-check

Your note:

**5.3 Upstream or downstream?**
> Downstream-leaning on the main source. In OECD TiVA backward exceeds forward in 28 of 28 years (27.0% vs 18.5% in 2022), and the World Bank forwardness index on the OECD tables is negative in 28 of 28 years (-0.15 in 2022), ranking 47 of 80 economies worldwide and 8 of 8 Sub-Saharan economies (1 = most upstream). Eora-based sources say the opposite (forward 32.0% vs backward 11.8%, forwardness 0.46 in 2015), so the verdict depends on the source, and per G1.2 we never call Senegal upstream from Eora alone.

Charts: s5-forwardness-country, s5-sources-disagree, s5-forwardness-sectors, s5-forward-foreign-industries, s5-participation-sen-civ

Your note:

**5.4 Most GVC-integrated sectors**
> By value, manufacture of coke and refined petroleum products (USD 430 million of GVC-related trade, 62.7% of its exports), manufacture of chemicals and chemical products (USD 366 million, 39.4%) and manufacture of food products, beverages and tobacco products (USD 266 million, 24.9%) are Senegal's most GVC-integrated sectors in 2022, together 45.8% of its GVC-related trade. As a share of the sector's own exports, mining of metal ores (68.4%) and manufacture of coke and refined petroleum products (62.7%) lead.

Charts: s5-wb-sectors-table, s5-sectors-table, s5-sectors-foreign-content, s5-forwardness-sectors

Your note:

### Section 6: FDI

Full detail: `analysis/s6/takeaways.md`

**6.1 FDI inflows % GDP, 15-20 year series**
> FDI inflows into Senegal averaged 1.6% of GDP a year in 2003-2014, rose to a peak of 15.6% in 2023 and were 10.3% in 2024, against 1.9% for Sub-Saharan Africa over 2015-2024. In 2024 Senegal ranked 8 of 144 worldwide and 4 of 40 in Sub-Saharan Africa on inflows relative to GDP (1 = highest).

Charts: s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions

Your note:

**6.2 FDI stock by source country**
> In Senegal's own report for 2022, the United Kingdom (19.9%), Australia (17.2%), France (15.1%) and the Netherlands (9.7%) held the most FDI, and 17.4% was not attributed to any economy. Partners' reports for 2024 put France (55.2%) and Mauritius (19.5%) first, but the United Kingdom keeps its figure confidential and Australia reports only 0.6 million US dollars.

Charts: s6-stock-by-source, s6-stock-source-trend, s6-stock-source-mirror, s6-inward-stock-gdp, s6-rank-table

Your note:

**6.3 FDI stock by sector**
> Partly answered. No approved source gives Senegal's FDI stock by sector. The only sector data are BCEAO's 2024 net FDI flows: hydrocarbons 20.7%, telecommunications services 18.1%, mining 15.2%, industry 11.3%, construction 8.1% and energy 6.4%, with 20.2% not broken down.

Charts: s6-flows-by-sector

Your note:

**6.4 Greenfield vs M&A if available**
> Greenfield dominates. Over 2016-2025, 134 announced greenfield projects worth 9.5 billion US dollars chose Senegal, against 17 net cross-border acquisitions worth 0.6 billion. Announced greenfield value was 3.6% of GDP and ranks 37 of 142 worldwide and 16 of 41 in Sub-Saharan Africa.

Charts: s6-greenfield-ma, s6-greenfield-ma-peers

Your note:

**6.5 What does the sector pattern say foreign firms are looking for?**
> Foreign firms in Senegal are mainly resource-seeking, with a market-seeking second leg: extractives took 35.9% of 2024 net FDI and the oil and gas build-up was financed by parent-company loans, while telecoms, construction and energy, which sell to Senegal's own market, took 32.6%. Nothing in the data shows the export-platform FDI of the Costa Rica and Intel case.

Charts: s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend

Your note:

**6.6 Does Senegal invest abroad? Where, which sectors?**
> Yes, but little: the outward stock was 1,110.9 million US dollars at the end of 2024 (3.5% of GDP), and 80% of what Senegal reports for 2022 is in Sub-Saharan Africa, led by Burkina Faso, the Seychelles and Cabo Verde. No approved source says which sectors.

Charts: s6-outward-destinations, s6-outward-stock-gdp

Your note:

**6.7 Outward FDI relative to GDP**
> Outward FDI is small relative to GDP. The outward stock was 3.5% of GDP at the end of 2024, ranking 86 of 129 worldwide and 12 of 32 in Sub-Saharan Africa, and outflows averaged 0.36% of GDP over 2015-2024, ranking 71 of 124 worldwide and 11 of 31 in Sub-Saharan Africa.

Charts: s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table

Your note:

### Section 7: Trade policy

Full detail: `analysis/s7/takeaways.md`

**7.1 WTO membership, average MFN applied tariff, peak tariffs**
> Senegal has been a WTO member since 1 January 1995 (GATT since 27 September 1963) and is on the WTO's list of least developed countries. Its average MFN applied tariff is 12.0% (2025), the ECOWAS common external tariff, which ranks 95 of 132 worldwide and 10 of 36 in Sub-Saharan Africa (1 = lowest, a rank shared with the 14 other economies on the same rate).

Charts: s7-tariff-ranks, s7-tariff-peers, s7-bound-applied, s7-cet-bands

Your note:

**7.2 PTAs: partner, year in force, scope**
> Senegal trades under 3 agreements in force: WAEMU and ECOWAS, both customs unions covering goods, and the AfCFTA, the only one whose text also covers services and investment (DESTA depth 5 of 7, against 3 for WAEMU and 2 for ECOWAS). It has no reciprocal deal with the EU or the US and relies on one-way preferences instead, because the West Africa EPA is not in force.

Charts: s7-agreements, s7-market-access

Your note:

**7.3 Regional bloc and stage of integration**
> WAEMU is Senegal's deepest bloc, a customs union plus a monetary union, so Senegal sets neither its own tariff nor its own exchange rate. ECOWAS is a customs union with the same tariff but no common currency, and the AfCFTA is only a free trade area, which Senegal has ratified but does not yet trade under (pending clearance).

Charts: s7-integration-stages, s7-bloc-members, s7-cet-bands

Your note:

**7.4 Non-tariff measures (TRAINS): SPS, TBT, licensing**
> In Senegal's latest UNCTAD inventory (2012, 14 years old when pulled), 50% of 2,575 non-tariff measure records were food-safety (SPS) rules, 4% product standards (TBT) and 0.8% licences, quotas or bans. They covered 48% of import value and 29% of imported products.

Charts: s7-ntm-chapters, s7-ntm-coverage, s7-ntm-sectors, s7-restrictions

Your note:

**7.5 BITs in force: how many, which partners**
> Senegal has 21 bilateral investment treaties in force out of 29 signed (28 partners), plus 15 other treaties with investment provisions (10 in force), per the UNCTAD IIA Navigator.

Charts: s7-bits-table, s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions

Your note:

**7.6 SEZs and export processing zones, role in FDI**
> Senegal has offered export zones since the 1970s and replaced its one-zone 2007 scheme with a broader zone law in January 2017 (a 15% corporate tax and duty-free inputs for up to 25 years). No approved source measures FDI in the zones. In 2024, hydrocarbons, mining, construction and energy, none of them on the zone law's target list, took 50% of net FDI inflows and industry 11%, so the zones cannot have been the main destination of foreign investment.

Charts: s7-sez-regime, s7-bits-fdi-sources

Your note:

**7.7 Recent restrictions or controversies**
> A common thread is keeping raw materials at home for local processing: a groundnut export duty since January 2017 and a seed export restriction in Q4 2024, a scrap metal export ban since May 2013, and phosphate royalties that favour processed acid. The newest controversies are a 2025 investor-state case and the exit of Mali, its biggest regional market, from ECOWAS. On imports, the oldest sore points are tariffs above Senegal's WTO ceiling and a poultry ban that the US now calls unjustified (pending clearance).

Charts: s7-restrictions, s7-bound-applied

Your note:

### Section 9: Case study

Full detail: `analysis/s9/takeaways.md`

**9.1 One policy, shock or episode distinctive to Senegal**
> The episode: Senegal became an oil and gas exporter in 2024, inside a currency union whose franc has been fixed to the euro since 1999, and the first oil money arrived during a hidden-debt crisis.

Charts: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, `analysis/s9/takeaways.md`

Your note:

**9.2 Argued with our own data, limits stated**
> Our data show five things. The export shock is large and visible. The external balance swung first. The price channel of Dutch disease has not opened. Growth outside oil slowed, but the debt crisis makes that unreadable. The budget shows no windfall yet. Every claim below is computed from approved raw files, and the limits follow.

Charts: 13 s9 charts (s9-export-mix, s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account, s9-oil-destinations, s9-what-to-watch). 10 limits stated in `analysis/s9/takeaways.md`

Your note:

**X2 Dutch disease with the CFA peg twist**
> The peg shuts the nominal channel, so Dutch disease would have to show up in domestic prices (a real appreciation against the euro area) and in resources moving into oil and non-traded sectors. We tested both. Neither shows yet. The real appreciation that did happen came through the euro and partner currencies, and the live risk is fiscal, not industrial.

Charts: s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-fiscal-balance, s9-monthly-tonnes, s9-what-to-watch

Your note:

## Part 3. Every AI-check candidate
Copied word for word from `reviews/ai-checks/`. Each one is a time an AI output (an agent's, the orchestrator's, or a Wave 1 brief's) turned out wrong. Ids such as T2.3-1 mean the first candidate in `reviews/ai-checks/T2.3.md`. The "not an error, but worth recording" notes (in T3.3, T2.9 and T1.8) are not candidates and are left out.

| File | Candidates |
|---|---|
| `reviews/ai-checks/T3.1.md` | 5 |
| `reviews/ai-checks/T3.2.md` | 4 |
| `reviews/ai-checks/T3.3.md` | 1 |
| `reviews/ai-checks/G2-REVIEW.md` | 2 |
| `reviews/ai-checks/T2.1.md` | 4 |
| `reviews/ai-checks/T2.2.md` | 3 |
| `reviews/ai-checks/T2.3.md` | 11 |
| `reviews/ai-checks/T2.4.md` | 7 |
| `reviews/ai-checks/T2.5.md` | 5 |
| `reviews/ai-checks/T2.6.md` | 3 |
| `reviews/ai-checks/T2.7.md` | 5 |
| `reviews/ai-checks/T2.8.md` | 5 |
| `reviews/ai-checks/T2.9.md` | 6 |
| `reviews/ai-checks/T2.10.md` | 4 |
| `reviews/ai-checks/D-ANSD.md` | 4 |
| `reviews/ai-checks/S4.md` | 2 |
| `reviews/ai-checks/T1.1.md` | 5 |
| `reviews/ai-checks/T1.2.md` | 2 |
| `reviews/ai-checks/T1.3.md` | 2 |
| `reviews/ai-checks/T1.4.md` | 3 |
| `reviews/ai-checks/T1.5.md` | 3 |
| `reviews/ai-checks/T1.6.md` | 2 |
| `reviews/ai-checks/T1.7.md` | 2 |
| `reviews/ai-checks/T1.8.md` | 2 |
| `reviews/ai-checks/T1.9.md` | 1 |
| `reviews/ai-checks/T1.10.md` | 1 |
| **Total** | **94** |

### `reviews/ai-checks/T3.1.md`

**T3.1-1. Section 1 text says "by decision G1.10, no other election details" right after giving election details** (2026-11-09)

- *Section:* 1
- *What the AI said or produced:* Three places in section 1 claim to follow G1.10 while breaking it. 1. `analysis/s1/takeaways.md`, row 1.1: "The President is elected by direct universal vote with an absolute majority of votes cast, for five years and at most two terms in a row (the 2016 referendum cut the term from seven to five years)." The same cell ends: "By decision G1.10 the profile names the president and gives no other election details." 2. `charts/s1-facts-table.json`: the Political system row has the same election sentence, the President row says "Bassirou Diomaye Faye, elected in 2024.", and the note ends "By decision G1.10 the table names the president and gives no other election details." 3. `charts/s1-timeline-events.json`, row "24 Mar 2024": "Bassirou Diomaye Faye wins the presidential election on 24 March 2024 and becomes Senegal's fifth president." Its note says "The March 2024 entry names the president only, by decision G1.10." The same text is event E06 in `charts/s1-income-timeline.json`.
- *What was actually true:* `DECISIONS.md` G1.10 says "Election details left off" and "Profile says who is president (World Bank source) and nothing more." How the president is elected, the term, the term limit, the 2016 referendum, the election year and the election date are all election details. Gate 2 may still decide that some of them are fine (they come from the WTO's 2017 review and the World Bank, not from news). But under any reading, the sentences that say "no other election details" describe the text wrongly.
- *How we caught it:* The queue's task note for T3.1 flagged the takeaway. While drafting `content/s1.md` I checked the chart notes against the chart rows and found the same pattern in the facts table and the timeline.
- *Fix:* `content/s1.md` follows the strict reading. It describes the political system (a republic under the January 2001 constitution, a President and a government led by a Prime Minister) and names the president from the World Bank country overview, with no election method or date. A ready alternative for a looser reading is in `reviews/wave3/T3.1.md`. The chart files and the takeaway are unchanged, because they belong to the section-analyst. After Gate 2, either drop the election sentences from `analysis/s1/profile.py` and the E06 text, or keep them and delete the "no other election details" claims.
- *Status on Nov 9 (orchestrator):* Still open. See decision D9.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.1-2. "Its strongest regional rank is Government Effectiveness (6 of 48)" hides a tie with Control of Corruption** (2026-11-09)

- *Section:* 2
- *What the AI said or produced:* The `charts/s2-wgi-radar.json` takeaway says "Its strongest regional rank is Government Effectiveness (6 of 48) and its weakest is Political Stability (16 of 48)." Row 2.4 of `analysis/s2/takeaways.md` says the same ("Its best regional rank is Government Effectiveness (6 of 48)"). My first draft of `content/s2.md` copied it.
- *What was actually true:* Control of Corruption is also 6 of 48 in Sub-Saharan Africa in 2025 (`charts/s2-wgi-ranks.json`, `charts/s2-index-ranks.json`). Senegal's best regional rank is a tie between the two. The cause is in `analysis/s2/governance.py`, line 62: `best = min(DIMS, key=lambda d: reg_rank[d] / reg_n[d])`. Python's `min` returns the first of the tied items, and Government Effectiveness comes before Control of Corruption in the list, so the tie was dropped without a word.
- *How we caught it:* Re-reading my draft of section 2.4 against the rank table it cites, then reading the line in `governance.py` that picks the "strongest" dimension.
- *Fix:* `content/s2.md` now says "Its best regional ranks are Government Effectiveness and Control of Corruption (both 6 of 48)". For the section-analyst: make `governance.py` name every tied dimension, and check the other "best" and "worst" picks that use `min` or `max` the same way.
- *Status on Nov 9 (orchestrator):* Still open. See decision D17.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.1-3. My first draft said Senegal was above the regional average "on every measure" of B-READY** (2026-11-09)

- *Section:* 2
- *What the AI said or produced:* The first sentence of section 2.3 in my first draft of `content/s2.md`: "Above the regional average on every measure, with public services the weak spot."
- *What was actually true:* `charts/s2-bready-topics.json` shows Senegal below the 27-economy Sub-Saharan average on the Business Entry topic (58.6 against 60.9) and on the regulations pillar of the International Trade topic (50.2 against 50.3). Only the three main pillars are all above the average, which is what the takeaway says ("above the Sub-Saharan average on all three").
- *How we caught it:* Re-reading the draft line by line against the table, after the checker had passed it. The checker only tests that numbers exist somewhere, so it cannot catch a word like "every".
- *Fix:* The sentence now reads "Good by regional standards, with public services the weak spot", and "above the Sub-Saharan average" is said only of the three pillars. A near miss of the same kind: my plan for section 2.5 called the CPI and the WGI's Control of Corruption "two independent measures" that agree. No source we hold shows they are independent, so the page says only that the WGI measure "gives the same regional rank, 6 of 48".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.1-4. The profile brief cites claim C39 for words that none of its checked quotes contain** (2026-11-09)

- *Section:* 1
- *What the AI said or produced:* `research/profile-brief.md`, section 6, phase 2: "In the mid-1980s the fixed exchange rate became a problem. The CFA zone's terms of trade (export prices compared with import prices) kept getting worse and the French franc rose sharply against the dollar, so the fixed rate no longer fit [WB-CAE06, C39]. ... So the adjustment had to come from cutting spending, and that did not restore competitiveness [WB-CAE06, C39]."
- *What was actually true:* `data/clean/t16_brief_evidence.csv` holds three quotes for C39 (lines 77 to 79), all from the World Bank IEG Senegal Country Assistance Evaluation (2006): "the fixed parity with the French franc had become incompatible with the sustained deterioration of the CFA zone's terms of trade", "the sharp appreciation of the French franc against the", and "As Senegal could not independently undertake a devaluation of the nominal exchange rate, the burden of adjustment fell heavily on expenditure reduction". None of them says "did not restore competitiveness" or "mid-1980s". The second stops before naming the currency, so "against the dollar" is not checked either. A search of the evidence file for "competitiv" finds only two World Bank project names (claim C78). The 2006 report is an OCR scan and may still say these things, but the quote check that the brief relies on does not cover them.
- *How we caught it:* Before using the claim on the page, I read the quotes behind it in the evidence file.
- *Fix:* `content/s1.md` uses only the quoted parts: the parity "no longer fit the CFA zone's steadily worsening terms of trade", "the French franc appreciated sharply", and Senegal "could not devalue on its own, so the burden of adjustment fell heavily on spending cuts". The only words it adds follow from the fixed parity itself: the French franc's rise took the CFA franc with it. The brief is unchanged (it is T1.6's file). A person could read paragraph 1.6 of the 2006 evaluation and either add quotes for the extra words or drop them from the brief.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.1-5. Two different 2025 debt figures are each credited to "the audit"** (2026-11-09)

- *Section:* 1 and 9
- *What the AI said or produced:* The `charts/s9-debt.json` takeaway says "The 2025 audit raised the end-2023 central government figure from 74.4% to 111.0% of GDP". The `charts/s1-timeline-events.json` row for 12 Feb 2025 says "The Court of Auditors publishes its audit of 2019 to 2023 public finances. It puts end-2023 debt at 99.7% of GDP".
- *What was actually true:* These are two separate exercises, both about central government debt at end-2023. The Court of Auditors' report of 12 February 2025 gave 99.7% (World Bank Program Information Document P510613 and the April 2025 Macro Poverty Outlook, as cited in s1-timeline-events, quotes on lines 141 and 142 of `data/clean/t16_brief_evidence.csv`). The 111.0% came from a later reconciliation. IMF Press Release 25/282 (26 August 2025), saved as `data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html`, says on line 121: "Forvis Mazars, an international audit firm, conducted a comprehensive reconciliation exercise that led the authorities to revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023." The same release dates the Court of Auditors' report to 12 February 2025 (line 116). The two also start from different earlier figures: the World Bank document says 99.7% was 20 points above the official figure, while the IMF says 111.0% was revised from 74.4%. Section 9 of `research/profile-brief.md` already warns about this. Read side by side, the two pages give two numbers for "the audit" of end-2023 debt.
- *How we caught it:* Writing phase 5 of `content/s1.md`, which cites s9-debt for what came after the audit. On the resume pass (2026-11-09) I checked the wording against the saved press release, which the orchestrator pointed to.
- *Fix:* `content/s1.md` names "the Court of Auditors' audit", cites its 99.7% and 12.3% to s1-timeline-events, and adds that "later revisions put the debt higher still (s9-debt)". For the section 9 owner: say which exercise produced the 111.0%, for example "After a reconciliation by the audit firm Forvis Mazars, the authorities raised the end-2023 central government figure from 74.4% to 111.0% of GDP (IMF Press Release 25/282)", and keep it apart from the Court of Auditors' 99.7%. Done the same day: T3.3 rewrote the s9-debt takeaway to say that "After the Court of Auditors' report of February 2025, a reconciliation by an outside audit firm led the authorities to revise the end-2023 central government figure from 74.4% to 111.0% of GDP (IMF press release, August 2025)". Two corrections to our own work, made on 2026-11-09. First, the first version of this entry called the 111.0% "the IMF's August 2025 revision" and suggested that wording for section 9. The press release says the authorities made the revision after the Forvis Mazars exercise and the IMF reported it, so the entry repeated the kind of misattribution it was flagging. Second, the s1 sentence with 99.7% and 12.3% first cited only s9-debt, which holds neither number. `scripts/check_content.py` passed it because it only tests that a number appears in some chart. The orchestrator's `scripts/check_cited_numbers.py`, which looks for each number in the charts its own sentence cites, caught it.
- *Status on Nov 9 (orchestrator):* Fixed in the 12:24 restart of round 4. T3.3 reworded the s9-debt note and takeaway, `analysis/s9/takeaways.md` and `content/s9.md`: the Court of Auditors' report (99.7%) and the audit firm's reconciliation (111.0%) are now two separate steps, and `analysis/s9/check_numbers.py` fails if "the 2025 audit" comes back. The section 1 page now cites s1-timeline-events for 99.7%.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T3.2.md`

**T3.2-1. Page draft said only Ghana and Nigeria trade under the AfCFTA, dropping "of the 15 West African countries"** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The attempt 1 draft of `content/s7.md` (7.3) said "The Secretariat's tracker (s7-bloc-members) shows only Ghana and Nigeria trading under the AfCFTA so far (pending clearance)." Read alone, that says only two countries in all of Africa trade under the AfCFTA.
- *What was actually true:* The AfCFTA column in `charts/s7-bloc-members.json` covers only the 15 West African countries in that table. Of those 15, Ghana and Nigeria are marked "Trading under it". The chart says nothing about the rest of Africa. The chart takeaway and the 7.3 row of `analysis/s7/takeaways.md` carry the same sentence right after "14 of these 15 countries", so it is correct where it sits but loses its scope when lifted out.
- *How we caught it:* Line-by-line read of the page against the chart rows. `scripts/check_content.py` passed it because the sentence had no number to test.
- *Fix:* The page now says "only Ghana and Nigeria, of the 15 West African countries in the bloc table, trade under the AfCFTA so far (pending clearance)". Suggested for the section-analyst: add "of these 15" to the takeaway sentence so the home page (T3.5) can't lift it without its scope.
- *Status on Nov 9 (orchestrator):* Fixed on the page. The chart and the takeaway still lack the scope. See decision D17 (d).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.2-2. Page draft tied the unnamed 2025 investor-state case to oil and gas** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The attempt 1 draft's "What this means" paragraph for 7.7 said "The extractive rules and the 2025 case concern the sector that draws the largest share of foreign investment: hydrocarbons took 20.7% of net FDI in 2024".
- *What was actually true:* The only approved source for the case, UNCTAD's World Investment Report 2026 (PDF p.111), counts Senegal among 7 least developed countries facing new investor-state cases in 2025. It does not name the investor or the sector. `charts/s7-restrictions.json` says "The investor is not named in an approved source we hold." The link to oil and gas exists only in news reports listed under "Needs an approved source" in `research/policy-brief.md` (N5, and UNCTAD's case page X2, not saved). The brief's own news-based line ("at the moment oil and gas investment is Senegal's biggest FDI story") is the likely way this got into the draft, even though the draft kept the investor's name off.
- *How we caught it:* Asked of each sentence in the 7.7 paragraph which approved source supports it. Nothing in the charts or approved sources links the case to a sector.
- *Fix:* The page now says "No approved source we hold names the investor or says what the case is about" and, in "What this means", "Investors will also watch the 2025 arbitration case, though no approved source we hold says which sector it concerns". The extractive-sector point now rests only on the petroleum code, mining stake and phosphate royalties (s7-restrictions) and the 2024 FDI split (s6-flows-by-sector).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.2-3. Page draft said "no new treaty since 2015" when the chart said "no new BIT"** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The attempt 1 draft (7.5, "What this means for investors") said "The network is also old: no new treaty has been signed since 2015 (s7-bits-table)."
- *What was actually true:* `charts/s7-bits-table.json` says Senegal "has not signed a new BIT since 2015". Other investment treaties came later: the ECOWAS Common Investment Code (signed 22 December 2019) and the AfCFTA Investment Protocol (signed 19 February 2023), both in `charts/s7-investment-provisions.json`, which the same section places a few lines further down.
- *How we caught it:* Compared the sentence with the takeaway of the chart it cites, then with the other treaty table in the same section.
- *Fix:* Now "Senegal has signed no new BIT since 2015", here and in the timeline paragraph.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T3.2-4. Small wording slips in the page draft that said more than the charts** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* In the attempt 1 draft of `content/s7.md`: (a) "the BCEAO saw groundnut sales shift toward crude oil" (7.7). (b) "The exception is Viet Nam" for preferences (7.2). (c) Imports face tariffs "not higher than in its neighbours" (7.1). (d) "The three formed the Alliance of Sahel States" (7.3). (e) "now that oil exports have begun", with no citation (7.3).
- *What was actually true:* (a) `s7-restrictions` says "crude groundnut oil". A reader would take "crude oil" as petroleum. (b) `s7-market-access` shows India's farm imports from Senegal still pay 0.7% after preferences, so Viet Nam (no preference, 5.0%) is the main exception, not the only one. (c) `s7-bloc-members` puts Cabo Verde at 11.9%, below Senegal's 12.0%. (d) The chart only marks the three as AES members. The founding claim appears only in the brief's glossary, with no source. (e) `CLAUDE.md` requires an approved source for any oil start-up fact. `s9-export-mix` supports it (crude oil and gas were 13.6% of exports in 2024).
- *How we caught it:* Line-by-line read against the chart rows, plus the `CLAUDE.md` rule on oil facts.
- *Fix:* (a) "crude groundnut oil". (b) "The main exception is Viet Nam". (c) Names Cabo Verde at 11.9%. (d) "are members of". (e) "now that Senegal exports oil (s9-export-mix)".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T3.3.md`

**T3.3-1. Two section 3 charts round the same 2024 crude share two ways (13.4% and 13.5%), and section 9 cites one of them** (2026-11-09)

- *Section:* 3, and the cross-reference in 9 (`content/s9.md`, "Crude alone was 13.5% in 2024 on BACI")
- *What the AI said or produced:* `charts/s3-top-exports.json` says HS 2709 "was second at 13.4%" of 2024 exports (its data value is 13.45), and `content/s3.md` section 3.3 prints 13.4%. `charts/s3-fuel-export-share.json` gives 13.5% for the same share (data value 13.454). Section 9 (the s9-export-mix note and `content/s9.md`) says 13.5%, citing s3-fuel-export-share.
- *What was actually true:* Both figures come from the same BACI 2024 numbers (crude 0.9186 billion US dollars of 6.83 billion, 13.45%). The gap is rounding only: one script formats a value already cut to two decimals (13.45 to 13.4), the other formats the fuller value (13.454 to 13.5). Neither is wrong, but a reader moving between the section 3 and section 9 pages sees two figures for one share.
- *How we caught it:* While writing `content/s9.md`, matching the "crude alone" sentence against the product paragraph of `content/s3.md`.
- *Fix:* Not made here, because section 3's scripts, charts and page belong to other tasks. Suggest the section 3 scripts round from the unrounded share in both charts (or print 13.5% in both), then re-run `analysis/s3` and update `content/s3.md`. Section 9 keeps 13.5%, which is what its own build computes and what s3-fuel-export-share shows.
- *Status on Nov 9 (orchestrator):* Queued for T3.4, which writes the section 3 page.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/G2-REVIEW.md`

**G2-REVIEW-1. The orchestrator told three page writers that 13 chart files cite internal ids in their notes. It is 34 files, and 4 of the 13 were false hits** (2026-11-09)

- *Section:* all (chart notes), and the Wave 3 prompts for T3.1, T3.2 and T3.3
- *What the AI said or produced:* The round 4 prompts to the page writers said "13 chart files in sections 1, 2, 7 and 9 cite internal ids such as G1.6 or T1.3 in their notes", and the T3.2 prompt said "Five s7 charts cite internal ids ... in their notes". The count came from a `grep` over whole chart files in four sections. The Wave 2 report had also named only sections 1, 2 and 7 for this issue.
- *What was actually true:* Four of the 13 (s7-bloc-members, s7-integration-stages, s7-restrictions, s7-sez-regime) hold the id only in their `pending_clearance` field, which is meant to hold ids and is not shown as text. Only one s7 chart (s7-agreements) cites an id in its note. Across all sections, 34 chart files show internal ids to readers: 33 in notes and 3 section 5 charts in the takeaway line (gravity 6, section 1: 4, 2: 2, 3: 3, 4: 8, 5: 8, 7: 1, 9: 2). Checked with `scripts/find_internal_ids.py`, which skips `pending_clearance`.
- *How we caught it:* Before writing the count into the Gate 2 decision (D11), the orchestrator re-counted with a script that reads only the text fields readers see, across every section.
- *Fix:* Gate 2 decision D11 now gives the right scope and points to the script. The writers' instruction (use plain words in page text, leave chart notes for Gate 2) did not depend on the count, so the running agents were not interrupted.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**G2-REVIEW-2. The orchestrator sent two instructions to running agents that the prompt log did not record** (2026-11-09)

- *Section:* process (`prompt-log/PROMPTS.md`, which is submitted with the site)
- *What the AI said or produced:* During the 12:24 restart of round 4, the orchestrator found a wrong citation on the section 1 page and an uncited list on the section 7 page while T3.1 and T3.2 were still running. It sent each agent a correction with the SendMessage tool (about 12:34 and 12:36), assuming the hook logs every prompt sent to a subagent, as CLAUDE.md says.
- *What was actually true:* The hook in `.claude/settings.json` fires only on the Task and Agent tools, and `.claude/hooks/log_prompt.py` reads only a `prompt` field, so neither message reached the log. Both changed what the agents wrote (T3.1 fixed the citation from the message). The prompt log would have been missing two instructions that shaped the site.
- *How we caught it:* Before writing the run log, the orchestrator checked that every prompt of the round was in `prompt-log/PROMPTS.md`. The three Agent prompts were there, the two messages were not.
- *Fix:* Both messages were appended to `prompt-log/PROMPTS.md` word for word with `scripts/log_sent_message.py`, which uses the hook's own format and lock and marks each entry "sent with SendMessage, added by hand". Extending the hook to SendMessage is Cayden's call, listed in `queue/NEEDS-YOU.md`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.1.md`

**T2.1-1. A draft takeaway said Senegal "started richer than the Sub-Saharan average and lost that lead"** (2026-11-08)

- *Section:* 1
- *What the AI said or produced:* round 2's first draft of the `s1-income-peers` takeaway in `analysis/s1/income.py` (section-analyst, Opus, T2.1) said "Senegal started richer than the Sub-Saharan average and lost that lead".
- *What was actually true:* WDI real GDP per person (NY.GDP.PCAP.KD, `data/clean/macro_longrun.csv`) puts Senegal at 99.4% of the Sub-Saharan aggregate (SSF) in 1960 and 98.0% in 2025. Its highest point relative to the region was 100.9% in 1961, and it fell as low as 62.9% in 1974. So it did not start richer. It started level with the region and is level again. The real story is that the whole region stagnated: Sub-Saharan Africa gained 39% from 1960 to 2025 and Senegal 37% (`analysis/s1/facts/income.json`, keys `peers.sen_to_ssf_*` and `peers.stats`).
- *How we caught it:* self-review of the draft sentence against the computed Senegal-to-SSF ratio before the chart was written.
- *Fix:* `income.py` now picks the takeaway from the data (the `tracks_region` test) and raises an error if "Peers did better" stops holding for any default peer. The chart now says "Senegal's stagnation is the region's story too: its real income per person was 99% of the Sub-Saharan level in 1960 and 98% in 2025".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.1-2. Round 2's scorecard footnote described its own ranks wrongly** (2026-11-09)

- *Section:* 1
- *What the AI said or produced:* the round 2 note on `charts/s1-human-development-table.json` said "UNDP rows rank the 193 economies in the HDR 2025 file. WDI rows compare each economy's latest value in the 5 years up to the year shown, so their N is smaller", and "UNDP and WDI estimate life expectancy separately, so both are shown."
- *What was actually true:* the table's own rows contradict all three statements. Expected years of schooling ranks 195 economies (177 of 195), not 193. WDI life expectancy ranks 217 economies (161 of 217), the largest N in the table, not a smaller one. The table shows only WDI's life expectancy. UNDP's figure (68.7 years for 2023, 138 of 195 worldwide) was not in it (`analysis/s1/facts/human.json`, keys `undp` and `wdi`).
- *How we caught it:* attempt 2 read each footnote statement against the rows of the table it describes.
- *Fix:* `analysis/s1/human.py` now builds the N statement from the rows ("193 to 195 economies, depending on the indicator", "217 for life expectancy at birth but only 108 for adult literacy rate"). It reports UNDP's life expectancy and its ranks in the note. A guard was also added so the `s1-hdi-trend` takeaway raises if Senegal stops being below the regional HDI. Only `s1-human-development-table` changed.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.1-3. A typed footnote copied an incomplete Wave 1 coverage summary for Senegal's enrollment** (2026-11-09)

- *Section:* 1
- *What the AI said or produced:* the Wave 1 T1.1 report's coverage table (`reviews/wave1/T1.1.md`, line 62) says Senegal's school enrollment has "primary and secondary missing 2016-2018". Round 2 of T2.1 typed that into the `s1-enrollment` note as "Senegal has no primary or secondary data for 2016 to 2018". This was a typed number, against CLAUDE.md rule 1.
- *What was actually true:* `data/clean/macro_social.csv` has no Senegal SE.SEC.ENRR rows for 2003, 2007 and 2009 either. Only primary is missing just 2016 to 2018. The series also jump across the 2016 to 2018 gap: secondary goes from 50.5% in 2015 to 44.5% in 2019, and primary from 84.9% to 83.3% (`analysis/s1/facts/human.json`, keys `enrollment_gaps` and `enrollment_gap_edges`).
- *How we caught it:* `analysis/s1/write_text.py` reads every number from the facts files, so the sentence had to be computed. The computed list differed from the typed one. We confirmed it by listing Senegal's SE.SEC.ENRR rows in `macro_social.csv`.
- *Fix:* `human.py` computes the missing years (`missing_years`, `gaps_sentence`) and the values on both sides of the latest gap (`last_gap_edges`). The `s1-enrollment` note now reads "Senegal has no primary data for 2016 to 2018 and no secondary data for 2003, 2007, 2009 and 2016 to 2018". `analysis/s1/takeaways.md` warns that levels on either side of the gap may not be comparable. The Wave 1 report itself is unchanged, because it belongs to T1.1.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.1-4. The first draft of the facts-table script typed document years and a census year** (2026-11-09)

- *Section:* 1
- *What the AI said or produced:* my first version of `analysis/s1/profile.py` hard-coded years in the source labels ("World Bank Country Partnership Framework (2020)", "WTO Trade Policy Review (2017)" and "(2003)"). It also hard-coded them in sentences: "The World Bank noted in 2020", "The WTO's 2017 review" and "The 2023 census (ANSD) is not in our clean data".
- *What was actually true:* the three document years were correct, but typed numbers break CLAUDE.md rule 1 even when they are right. The census year was worse. No clean file holds it, and the brief lists the 2023 census count only under "Needs an approved source" (item N8, news citing ANSD).
- *How we caught it:* self-review of the script against rule 1 before its first run.
- *Fix:* document years are now read from each source's name in `data/clean/t16_brief_evidence.csv` (function `doc_year`). The census sentence no longer gives a year. Every number in the facts table is computed from WDI or read out of a checked quote by a pattern.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.2.md`

**T2.2-1. Re-ranking the Doing Business score puts Senegal at 124, not the official 123** (2026-11-08)

- *Section:* 2
- *What the AI said or produced:* The obvious way to get Doing Business ranks is to rank the "ease of doing business" score. Done on the whole score file, that gives Senegal 124 (and moves every economy below Liechtenstein down one place, for example Côte d'Ivoire 111 and Ghana 119). An agent that ranks scores by habit, as we do for WGI, CPI and the LPI, would have published 124.
- *What was actually true:* The official Doing Business 2020 rank is 123 of 190 (`IC.BUS.EASE.XQ` in `data/clean/gov_doing_business.csv`, World Bank Doing Business API source 1). The score file has 191 economies because Liechtenstein has a score but no rank. Ranking the scores of only the 190 ranked economies reproduces every official rank (0 differences, also 0 for trading across borders).
- *How we caught it:* Cross-check of our score-based ranks against the official rank field (`analysis/s2/explore_db_bready.py`, then built into `analysis/s2/business.py`, which records the wrong "naive" rank next to the right one in `facts/business.json`).
- *Fix:* `charts/s2-doing-business.json` uses the official rank field for global ranks and orders those official ranks for the Sub-Saharan rank (16 of 48). The chart note says Liechtenstein is scored but not ranked and reports the 0-difference check.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.2-2. "Our LPI ranks match the official ranks for every 2018 row" was true only for the overall score** (2026-11-09)

- *Section:* 2
- *What the AI said or produced:* Round 2 of T2.2 logged that ranking LPI scores "matches the official rank for every 2018 row". The first draft of `charts/s2-lpi-ranks.json` then generated a note that contradicted itself: "Our ranks equal the official LPI ranks for every measure in 2018 (4 differences)".
- *What was actually true:* The overall LPI rank matches in every edition Senegal is in (2007 to 2018, 0 differences). For the six components in 2018, 4 economies differ (Comoros, Peru, Chad and Zimbabwe on customs). Each one has a score exactly tied with another economy: the official LPI gives the tied pair two different ranks, while our method gives both the better rank. Earlier editions have more component differences (for example 42 on customs in 2007), which we did not trace because the site shows component ranks for 2018 only. Senegal is not among the differences, so its ranks (141 of 160 overall, 150 of 160 on tracking and tracing) are the official ones. Source: `data/clean/gov_lpi.csv` (World Bank LPI, API source 66), score series `LP.LPI.*.XQ` against rank series `LP.LPI.*.RK`.
- *How we caught it:* Reading the generated note, then listing every differing economy with its score and its tied neighbour (`analysis/s2/check_lpi_ranks.py`).
- *Fix:* `analysis/s2/lpi.py` now classifies each difference, stops with an error if a difference is not an exact tie or if it touches Senegal, and the note in `charts/s2-lpi-ranks.json` explains the ties instead of claiming a perfect match.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.2-3. A rank badge on the B-READY pillars chart would have shown only Senegal's best pillar** (2026-11-09)

- *Section:* 2
- *What the AI said or produced:* The first draft of `charts/s2-bready-pillars.json` filled the optional `rank` field with the pillar where Senegal ranks best in the region (Regulatory Framework, 5 of 27 in Sub-Saharan Africa, 48 of 100 worldwide). The app prints that field as one line under the chart, so a chart of all three pillars would have carried only the most flattering rank.
- *What was actually true:* B-READY 2025 has no overall score or rank. Senegal's other pillars rank lower: Public Services 10 of 27 (70 of 100 worldwide) and Operational Efficiency 7 of 27 (61 of 100). Source: `data/clean/gov_bready.csv` (World Bank B-READY 2025 via WDI), ranks computed in `analysis/s2/business.py`.
- *How we caught it:* Checked how the app renders `rank` (`app/src/components/Chart.tsx`, `RankLine`) before finishing the chart.
- *Fix:* The pillars chart has no rank badge. Its takeaway gives the best and the worst pillar rank, and `charts/s2-bready-topics.json` lists every pillar and topic rank. The topics table keeps a badge for the International Trade topic, chosen because it is the topic closest to the course, not because of its result.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.3.md`

**T2.3-1. First partner chart said India "rose fastest" when India's export share fell** (2026-11-08)

- *Section:* 3 (openness and trade)
- *What the AI said or produced:* the first version of `charts/s3-partner-shares.json` had the takeaway "China, India rose fastest: China from 1.5% in 2003 to 15.0%, India from 12.9% in 2003 to 9.9%". The code picked the second and third largest destinations in 2024 and labelled them as the fastest risers.
- *What was actually true:* India's share of Senegal's exports fell from 12.9% (2003) to 9.9% (2024) in BACI (`data/clean/trade_sen_partner_year.csv`). The two biggest increases were China (1.5% to 15.0%) and Mali (10.3% to 19.2%).
- *How we caught it:* reading the generated takeaway next to the numbers it quoted. The sentence contradicted itself.
- *Fix:* `analysis/s3/partners.py` now computes the change in share for each tracked partner and names the two largest increases and the largest decrease. The takeaway now reads "Shares rose most for China ... and Mali ... The biggest fall was India ...".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-2. Chart notes carried "facts" from the model's general knowledge, not from the data** (2026-11-08)

- *Section:* 3
- *What the AI said or produced:* the first chart notes said Senegal's pre-2024 fuel exports came "from the Dakar refinery, re-exported to the region", that "Switzerland's share is gold refining", and that "Mali's share is the overland market for cement, fuel and food". None of that was computed. It was written from background knowledge.
- *What was actually true:* the data can support product-by-destination statements, but only after computing them. From `data/clean/trade_sen_hs6.parquet` for 2024: exports to Switzerland are 93% precious stones and metals (gold), exports to Mali are 61% mineral fuels and oils and 12% salt, stone, lime and cement, exports to China are 57% fuels and 30% vegetable products, exports to India are 67% inorganic chemicals. In 2023 refined products (HS 2710) were 96.9% of Senegal's fuel exports (`data/clean/trade_sen_fuels_hs27.csv`). The refinery claim had no source in the repo and was dropped.
- *How we caught it:* the rule that every number and claim traces to a clean file. The phrases had no script behind them.
- *Fix:* `analysis/s3/partners.py` now computes the top two product sub-groups for each main partner and writes them into the notes of `s3-export-partners`, `s3-import-partners` and `s3-partner-shares`. `analysis/s3/structure.py` computes the refined share of fuel exports for the fuels note.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-3. Nicaragua shown as Senegal's 10th import source, with 98% of the flow being crude oil** (2026-11-08)

- *Section:* 3 (also data quality)
- *What the AI said or produced:* the first version of `charts/s3-import-partners.json` listed Nicaragua as the 10th largest import source in 2024 (2.7% of imports in BACI, 3.3% in Senegal's own Comtrade report) with no comment.
- *What was actually true:* `data/clean/trade_sen_hs6.parquet` shows 357 million USD of HS 2709 crude oil imported from Nicaragua in 2024, 98% of the flow. Nicaragua produces no crude oil. The same value appears in Senegal's own report (`data/clean/trade_sen_comtrade_preview.csv`, 378 million USD), so BACI is echoing Senegal's customs data rather than a Nicaraguan export report. Nicaragua's BACI country code is 558 and Nigeria's is 566, and Nigeria supplies crude to Senegal (94% of imports from Nigeria are fuels), so a one-digit partner-coding slip is a plausible but unconfirmed explanation.
- *How we caught it:* `analysis/s3/checks.py`, written to look at the products behind each top-10 partner after the Nicaragua entry looked odd.
- *Fix:* the flow stays in the charts as reported (we do not edit source data), the import-partners note now lists the main products per source, and `analysis/s3/takeaways.md` flags the Nicaragua flow as suspect with the code numbers. The case study (T2.9) should not treat Nicaragua as a crude supplier.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-4. Mali's 2024 partner concentration looked like a finding but rests on 14% of Mali's trade** (2026-11-08)

- *Section:* 3 (peer comparison), relevant to 4 and gravity too
- *What the AI said or produced:* the first `s3-concentration-table` reported Mali's 2024 export HHI as 0.155 with Uganda as its top destination at 28.6%, next to Senegal's figures, with no warning.
- *What was actually true:* in `data/clean/trade_peers_totals.csv`, Mali's 2024 BACI exports are only 14% of its 2023 value, because Mali does not report to Comtrade and its main partners (the UAE at 4.4 billion USD in 2023, South Africa, Switzerland) have no 2024 reports in this BACI release yet. The 2024 "diversification" of Mali is an artefact of missing data. Senegal's own 2024 total is 6.8 billion USD in BACI against 6.3 billion in its customs report, so Senegal's 2024 figures stand.
- *How we caught it:* `analysis/s3/checks.py` listed Mali's top destinations in 2023 and 2024 side by side.
- *Fix:* `analysis/s3/partners.py` now computes each peer's latest-year exports as a share of the previous year and prints a warning in the notes of the HHI charts and the concentration table when the ratio is below 50%. Senegal's 2023 ranks are shown next to the 2024 ranks. Any section using BACI 2024 for Mali (RCA in section 4, gravity) should expect the same gap.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-5. Openness average compared 2003-2025 for Senegal with an aggregate that only starts in 2011** (2026-11-08)

- *Section:* 3
- *What the AI said or produced:* the first `s3-openness` takeaway said Senegal "averaged 63.1% over 2003 to 2025, above the Sub-Saharan aggregate's 57.8%".
- *What was actually true:* WDI's Sub-Saharan Africa aggregate for trade (% of GDP) has values only for 2011 to 2024 in `data/clean/macro_trade.csv`. The code already averaged over the common years, so the two numbers were right, but the sentence described the wrong period.
- *How we caught it:* `analysis/s3/checks.py` printed the aggregate's years.
- *Fix:* `analysis/s3/openness.py` now records the aggregate's first year and the compared range, and the takeaway and note say "2011 to 2024 (14 years)".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-6. Round-1 text said Senegal's own Comtrade report "gives the same ranking" of import sources as BACI. It does not** (2026-11-08)

- *Section:* 3 (partners, data quality)
- *What the AI said or produced:* `content/s3.md` (round 1) and the 3.4 takeaway said "Senegal's own report to UN Comtrade for 2024 gives the same ranking but a smaller China share". The phrase was typed in the template, not computed.
- *What was actually true:* computed in `analysis/s3/partners.py` (round 2) from `data/clean/trade_sen_comtrade_preview.csv` and `trade_sen_partner_year.csv`: Comtrade's top five import sources for 2024 are China, France, Russian Federation, United Arab Emirates, Belgium. BACI's are China, France, Russian Federation, India, Belgium. The top three match, the fourth does not.
- *How we caught it:* round 2 listed every direction word and verdict in `write_text.py` that was typed rather than read off the facts, and computed each one.
- *Fix:* `partners.py` now records the two top-five lists and three booleans (same top 1, same set, same order) in `facts/partners.json`. `write_text.py` picks the phrase from them: "also puts China first but orders the next sources differently".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-7. "China is the single largest piece of the BACI vs official gap" was asserted, not computed** (2026-11-08)

- *Section:* 3 (data quality)
- *What the AI said or produced:* the round-1 `s3-import-partners` takeaway, the `s3-baci-vs-wdi` note ("with China the largest piece in 2024 (T1.2)") and the page text all called China the single largest piece of the gap between BACI's import figure and Senegal's own report. The code added that phrase whenever China was in the top 10 with a Comtrade value. Nothing compared partners.
- *What was actually true:* computed in round 2 over the 162 partners present in both sources for 2024: BACI minus Comtrade is 1.16 billion USD for China out of a 2.78 billion total gap (42%), with India second at 0.17 billion. So the claim held, but by assumption rather than by calculation.
- *How we caught it:* reading `partners.py` for the code behind each claim in the takeaways. The phrase had no computation behind it.
- *Fix:* `partners.py` computes the gap by partner and writes `import_gap_vs_comtrade` to the facts. The takeaway now says "The largest single piece of the gap ... is China: 1.16 of the 2.78 billion USD total, or 42%". `data_quality.py` no longer asserts China and points to `s3-import-partners` instead.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-8. "The leading heading in 2003" was taken from the wrong set of products** (2026-11-08)

- *Section:* 3 (product structure)
- *What the AI said or produced:* round-1 `content/s3.md` said "In 2003 the leading heading had been HS 2809 (Inorganic and organic chemicals) at 11.0%". The template took the largest 2003 share among the ten headings that were largest in 2024, not among all headings in 2003.
- *What was actually true:* computed over every HS4 heading in 2003 (`analysis/s3/structure.py`, `leading_heading`), the leader is indeed HS 2809 at 11.0%, so the sentence happened to be right. It would have been wrong in any year where the 2003 leader had dropped out of the 2024 top ten. The 2013 leader, HS 7108 (gold) at 15.2%, is now also computed and shown.
- *How we caught it:* reading the `max(..., key=lambda row: row[4])` expression in `write_text.py` next to the list it ran over.
- *Fix:* `structure.py` writes `leading_export_heading` and `leading_import_heading` for each snapshot year to the facts and the `s3-top-exports` note. The text uses them.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-9. Mali's "95.3% manufactures" in 2003 is an artefact, and the chart presented it as a finding** (2026-11-08)

- *Section:* 3 (also relevant to 4, RCA, and 5, value chains)
- *What the AI said or produced:* round-1 `s3-commodity-shift` listed "Mali: 95.3% to 19.3%" for the manufactures share of goods exports, next to Senegal's 40.6% to 20.4%, with no comment. A reader would take Mali for a collapsed manufacturing exporter.
- *What was actually true:* `analysis/s3/checks.py` (round 2) on `data/clean/trade_world_hs2.parquet`: Mali's 2003 BACI exports total only 0.20 billion USD and 84.1% of them are HS 52 (cotton), which the whole-chapter rule in `config/product_groups.csv` counts as a manufacture (raw cotton is an agricultural raw material in SITC, as the config's own note says). HS 71 (gold) is 0.7% of Mali's recorded 2003 exports against 81.0% in 2013 and 55.8% in 2024, so BACI carries little of Mali's gold in the early years. The 95.3% is cotton plus missing gold, not manufacturing.
- *How we caught it:* the number looked implausible for Mali, so round 2 added a top-chapters-by-year check for Mali and Senegal to `checks.py`.
- *Fix:* `structure.py` now computes each peer's dominant "manufactures" chapter in the first year, its share of that year's exports and the gold share by snapshot year, flags any economy where one chapter is 50% or more, and writes the caveat into the `s3-commodity-shift` note and takeaway. The page text repeats it. Section 4 (Mali's early RCA in textiles) and the gravity section (Mali's partner set before 2013) should expect the same issue.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-10. Round 1 committed page text that no longer matched the code** (2026-11-08)

- *Section:* 3 (process)
- *What the AI said or produced:* round 1 rendered `analysis/s3/takeaways.md` and `content/s3.md` at 14:14, then edited `structure.py` (14:15) and `write_text.py` (14:17) and re-ran `structure.py`, but never re-rendered the text before the session limit hit. The committed text (fbb0707) still had hand-phrased sentences the later code had replaced, for example "the new oil and gold flows have made exports more concentrated" and "Fuels were 8.2% of goods exports in 2003, mostly refined products", and lacked the class-link citation and the BCEAO sentence the code had by then added. `analysis/s3/facts.json` did not exist because `run_all.py` had never completed.
- *What was actually true:* the code's version names the computed risers ("exports to China (mineral fuels and oils) and Mali (mineral fuels and oils)") and the computed refined share (96.9% of fuel exports in 2023).
- *How we caught it:* the queue orchestrator compared file timestamps when it relaunched the task.
- *Fix:* round 2 ran `run_all.py` end to end, so every chart, `facts.json`, `takeaways.md` and `content/s3.md` come from the current code. Lesson for the queue: a task is not done until `run_all.py` has completed after the last script edit.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.3-11. Page text cited the ECOWAS press statement without a pending-clearance note** (2026-11-08)

- *Section:* 3 (sources, G1.9)
- *What the AI said or produced:* round-1 `content/s3.md` wrote "(config/peers.json, verified from the BCEAO chronology and the ECOWAS statement of 29 January 2025)" as the source for the three ECOWAS exits.
- *What was actually true:* `DECISIONS.md` G1.9 puts ECOWAS official texts under "pending Ramondo", with BCEAO as the approved fallback for the exit dates, and says every fact from those texts carries a pending-clearance note until she clears them. The BCEAO chronology alone supports the date, so the fact itself needs no flag, but citing the ECOWAS statement without the note broke the rule.
- *How we caught it:* round 2 checked every source named in the page text against the Approved and Needs-clearance lists.
- *Fix:* the text now attributes the date to `config/peers.json`, verified by T1.5 against the BCEAO chronology, and adds "The ECOWAS press statement of 29 January 2025 says the same but is an official text pending clearance (G1.9)". The chart `s3-export-destinations-blocs` already cited only `config/peers.json` and BCEAO, so it carries no `pending_clearance` field.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.4.md`

**T2.4-1. Gravity panel double-counted Belgium, Germany and Sudan** (2026-11-08)

- *Section:* gravity
- *What the AI said or produced:* The first run of `analysis/gravity/gravity.py` joined partner coordinates by ISO3 from `data/clean/trade_partner_capitals.csv`. That file has 238 BACI codes, and three ISO3 codes appear twice because BACI keeps historical entities (Belgium-Luxembourg to 1998, Fed. Rep. of Germany to 1990, Sudan to 2011) next to the current country. The join duplicated every Belgium, Germany and Sudan row, so the panel had 4,428 partner-years instead of 4,362 and those three partners counted twice in every regression.
- *What was actually true:* Each partner has exactly one row per year in BACI (checked: no year has two BACI codes for one ISO3). The duplicate came only from the coordinate join.
- *How we caught it:* The partner-residual table showed Belgium and Germany with "10 years" inside a five-year window. Common sense on a printed intermediate table, before any chart was trusted.
- *Fix:* `COORDS` is now one row per ISO3 (`drop_duplicates`), and `build_panel` asserts that (year, partner) is unique. Coefficients moved only in the second decimal (full OLS distance elasticity -1.20 to -1.17, GDP 0.83 to 0.82), so no takeaway changed direction.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-2. Auto-generated takeaways said things the numbers did not** (2026-11-08)

- *Section:* gravity
- *What the AI said or produced:* The first version of the script built chart takeaways from templates. Three came out wrong against their own data. The residual chart said "the West African gaps shrink to Australia 123.8 times" (Australia is not West African, it was simply the top residual). The predicted-vs-observed chart said "the biggest markets sit near the line" and then listed China at 61 times and India at 114 times its prediction. The peer chart said all four exporters were "in the same range" as the class estimate of -1.46 when all four were steeper (-1.56 to -2.65).
- *What was actually true:* The large positive gaps belong to single-commodity buyers far away (gold to Australia, Switzerland and the UAE, phosphoric acid and other inorganic chemicals to India). The West African gaps are the ones the border and bloc dummies close (Mali from 86 to 1.5 times). All four West African exporters have distance elasticities steeper than the class world-sample number.
- *How we caught it:* Reading every takeaway back against `results.md` before validation.
- *Fix:* Takeaways now name the top residual partners with the main product they buy (computed from `trade_sen_hs6.parquet` and `config/product_groups.csv`), report the border and bloc partners separately, and choose the benchmark sentence by comparing the four estimates to -1.46 in code.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-3. The plan listed "common currency" and "same WAEMU" as two separate gravity dummies** (2026-11-08)

- *Section:* gravity
- *What the AI said or produced:* BUILD-MAP and WORKFLOW T2.4 (AI-drafted) asked for "same RTA (WAEMU, ECOWAS) and common currency (WAEMU)" as separate regressors, the way the class deck lists them for a world sample.
- *What was actually true:* For Senegal the two columns are identical. Every WAEMU partner uses the CFA franc issued by the BCEAO and no non-WAEMU partner does (BCEAO UMOA page, `config/peers.json`). Two identical columns cannot both be estimated. The Central African CFA franc is a different currency (BEAC) and was never a candidate.
- *How we caught it:* Building the dummy matrix. The WAEMU and currency columns matched row for row.
- *Fix:* One dummy, labelled "WAEMU member, also CFA franc common currency", with the explanation in the table note and in `takeaways.md`. The coefficient is read as the joint effect of the customs union and the shared currency.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-4. Clean DESTA dyads file lists Mauritania as an ECOWAS partner with no withdrawal flag** (2026-11-08)

- *Section:* gravity (data from T1.5)
- *What the AI said or produced:* `data/clean/policy_agreements_dyads_sen.csv` (built by the T1.5 data-puller) lists Mauritania under the 1993 ECOWAS treaty (DESTA 367) with no note, while its `note` column flags the 29 Jan 2025 exits of Burkina Faso, Mali and Niger. The T1.5 report told T2.4 to "fix the AES exit and add Guinea" but did not mention Mauritania.
- *What was actually true:* DESTA's own withdrawal file (`data/raw/desta/desta_dyadic_withdrawal_02_03.csv`, rows 924 to 937) records "ECOWAS withdrawal Mauritania", year 2000. So Mauritania was outside ECOWAS for the whole 2003-2024 sample. The T1.7 manifest note for the same raw file does say "Only ECOWAS withdrawal recorded is Mauritania (2000)".
- *How we caught it:* Cross-checking the DESTA dyads against the verified membership in `config/peers.json` (WTO RTA database plus BCEAO). The difference list came out as "in DESTA, not used: MRT" and "used, not in DESTA: GIN".
- *Fix:* The gravity ECOWAS dummy is built from `config/peers.json` (12 current members plus the three 2025 leavers, minus Senegal, so 14 partners), not from the dyads file. The script writes the cross-check to `analysis/gravity/results.json` under `bloc_check`. The dyads file itself was not edited (not this task's file). Suggest T1.5 or a fix task adds a note for Mauritania.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-5. Class link promised a French-language test the approved data cannot run** (2026-11-08)

- *Section:* gravity (config/class_links.json from T1.9)
- *What the AI said or produced:* The gravity class link one-liner reads "We test French-speaking partners, former colonizer France, ECOWAS and WAEMU".
- *What was actually true:* No approved file in `data/clean/` carries official languages. World Bank country metadata has region, income group, lending type and capital coordinates only. The common-language dummy exists in the CEPII Gravity dataset, which is still pending Ramondo's clearance (G1.8). The regression therefore has no French-language dummy yet. T1.9's report did warn that one-liners "describe intended uses".
- *How we caught it:* Trying to source the dummy before coding it.
- *Fix:* `takeaways.md` and every chart note say the language coefficient waits on CEPII. The class link text should be revised at T4.1 (or the T1.9 refresh) to "former colonizer France, ECOWAS and WAEMU, with French-speaking partners to follow once CEPII is cleared".
- *Status on Nov 9 (orchestrator):* Still open. The gravity entry in `config/class_links.json` still says "We test French-speaking partners", and the From-class box on the section 3 page would show it. Added to T4.1's queue notes.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-6. Hand-written gravity takeaways drifted from the script outputs in three small places** (2026-11-08)

- *Section:* gravity
- *What the AI said or produced:* Round 1 of T2.4 wrote `analysis/gravity/takeaways.md` by hand about ten seconds before the last run of `gravity.py` rewrote `results.md` and the charts. Round 2 checked every number against the final outputs. All regression numbers matched, but three items did not trace: (1) "93 times to the United Arab Emirates and 68 times to Switzerland (both 95% or more gold)", while `results.md` gives Switzerland's gold share as 94.7%; (2) "largest: Other Asia nes 0.11%, Gibraltar 0.05%" for the dropped partners, two numbers that came from a one-off inspection in round 1 and that no output file reproduced; (3) an aside that India's HS 28 purchases make it "phosphoric acid country", which no output supports (the computed label is only "HS 28, Inorganic and organic chemicals").
- *What was actually true:* Switzerland's gold share is 94.7%, which rounds to 95% the way the charts round, so "95% or more" overstated it. The two dropped-partner shares were right but not traceable. The phosphoric acid claim may well be true, but no script computed it, so it does not meet rule 1.
- *How we caught it:* Reading the takeaways number by number against `results.md`, `results.json` and the six chart takeaways in round 2.
- *Fix:* The UAE and Switzerland now each carry their own rounded share (96% and 95%). `gravity.py` now writes the five largest dropped partners and their export shares to `results.json` (`sample.dropped_partners_largest`) and to the sample line of `results.md`, so the 0.11% and 0.05% trace to the script. The phosphoric acid aside was removed. The re-run left all six chart files byte-identical (checked with `git diff --stat`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.4-7. T1.2 counted Hong Kong, Israel and Macao among the partners "without World Bank coordinates", but the World Bank list has coordinates for all three** (2026-11-08)

- *Section:* gravity (data from T1.2, decision G1.8)
- *What the AI said or produced:* The T1.2 report (section 8) says "17 Senegal partners have no World Bank coordinates. Together they are 0.88% of Senegal's 2002 to 2024 trade. The largest are Hong Kong 0.55%, Israel 0.17%". The `notes` column of `data/clean/trade_partner_capitals.csv` says for the Hong Kong, Israel and Macao rows "World Bank entry has no capital or coordinates. Needs a cleared source." DECISIONS.md G1.8 repeats the count: "dropping the 17 partners without coordinates (under 1% of trade)".
- *What was actually true:* The raw World Bank country list (`data/raw/worldbank/T1.2_wb_country_metadata.json`) gives Hong Kong SAR `capitalCity ""` with longitude 114.109 and latitude 22.3964, Israel `capitalCity ""` with longitude 35.2035 and latitude 31.7717, and Macao SAR `capitalCity ""` with longitude 113.55 and latitude 22.1667. Only the capital name is blank. The clean file's own `latitude` and `longitude` columns carry these World Bank values (its `coord_source` says "World Bank API country list", and its Natural Earth cross-check puts the Hong Kong point 12.5 km and the Israel point 0.8 km from the matching city), so the `notes` text contradicts the row it sits on. `analysis/gravity/check_capitals.py` shows the arithmetic: 14 Senegal partners have no coordinates at all (0.15% of Senegal's 2002-2024 trade, led by Other Asia nes 0.11% and Gibraltar 0.03%), and the three wrongly flagged partners add 0.73%. 14 + 3 = 17 and 0.15% + 0.73% = 0.88%, which reproduces T1.2's count and share exactly, so the three were counted as missing. In the gravity panel the importer codes with no coordinates carry 0.16% of Senegal's 2003-2024 exports (`results.json`, `dropped_no_coords_export_share_pct`), and Hong Kong, Israel and Macao are in the sample, as they should be.
- *How we caught it:* Round 2 of T2.4 compared T1.2's list of dropped partners with the script's `dropped_partners_no_coords` in `results.json`, noticed HKG and ISR were missing from ours, and read the clean rows and the raw JSON. The check script then found Macao in the same position.
- *Fix:* No change to the regression, which already used the coordinates. `takeaways.md` now says the three stay in the sample and why, and gives the true gap (14 partners, 0.15% of trade). `analysis/gravity/check_capitals.py` reproduces the check from the clean and raw files. Suggest a fix task corrects the three `notes` cells in the clean file and the T1.2 report line (not this task's files), and that G1.8's "17 partners" be read as "the 14 partners without coordinates, 0.15% of trade" (the substance of the decision is unchanged).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.5.md`

**T2.5-1. First-draft section 4 takeaways carried typed claims, and one of them was wrong** (2026-11-08)

- *Section:* 4
- *What the AI said or produced:* the first version of `analysis/s4/rca.py` (section-analyst, Fable) wrote chart takeaways with hand-typed phrases: "Senegal's strongest revealed advantages sit in resource-based chapters such as HS 67 ... and HS 25", "Cote d'Ivoire and Ghana lead in cocoa and Mali in cotton and gold", and "No peer shows an advantage in machinery or vehicles". None of these came from the computed tables.
- *What was actually true:* the computed top-5 tables (`charts/s4-top5-peers.json`, `charts/s4-chapter-detail.json`, built from `data/clean/trade_world_hs2.parquet` and `trade_world_hs4.parquet`) confirm cocoa for Cote d'Ivoire and Ghana and gold then cotton for Mali, and the HS 84, 85 and 87 check confirms no peer has RCA above 1 in machinery or vehicles. But HS 67 is not "resource-based": 99% of Senegal's chapter 67 exports are HS 6704, wigs and other articles of human hair, a manufactured niche at 1.2% of exports. The typed framing was wrong on that point.
- *How we caught it:* self-review against CLAUDE.md rule 1 ("a number you know is not allowed") before the files were finished, then the HS4 detail computation.
- *Fix:* every takeaway sentence in `charts/s4-*.json`, `analysis/s4/takeaways.md` and `content/s4.md` is now generated from computed results (`analysis/s4/results/*.json`) by `rca.py`, `endowments.py` and `write_text.py`. The HS 67 niche is labelled as such in `s4-top5-rca` and `s4-chapter-detail`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.5-2. "Colour centred at 1" for the RCA heatmap needed a display cap the plan did not mention** (2026-11-08)

- *Section:* 4
- *What the AI said or produced:* `WORKFLOW.md` T2.5 (AI-drafted plan) specified "Heatmap with year frames ... color centered at 1 (`zmid`)". The app (`app/src/lib/figure.ts`) builds one symmetric colour range around `zmid` across every frame, so the range is set by the largest absolute deviation from 1.
- *What was actually true:* raw Balassa RCA values in the peer set reach 109 (Cote d'Ivoire, cocoa, 2023) and 31 (Senegal, HS 67), so a range of roughly minus 108 to plus 110 would make every value between 0 and 5, where almost all the information is, the same colour. The spec was incomplete rather than wrong.
- *How we caught it:* reading `figure.ts` before writing the chart file and checking the maximum RCA in the data.
- *Fix:* `charts/s4-rca-heatmap.json` caps cell values at 5 for colour (constant `HEATMAP_CAP` in `analysis/s4/rca.py`), states this in the note and y-axis label, and the exact values are in `s4-top5-rca`, `s4-top5-peers` and `s4-rca-shift-table`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.5-3. A first takeaway read Senegal's education-weighted labour ratio as a shortfall when it is above 1** (2026-11-08)

- *Section:* 4
- *What the AI said or produced:* the first takeaway for `charts/s4-abundance-ratios.json` said Senegal's world-share ratio was "only 0.84 for capital and 2.9 times for education-weighted labour", wording that treated 2.9 as a second shortfall.
- *What was actually true:* by her second abundance measure (share of world factor supply over share of world GDP, PWT 11.0, 2023) a ratio above 1 means abundant. Senegal's 2.9 for hc times persons engaged is above 1 because it has many workers (labour ratio 4.5), even though its human capital per worker is low (PWT hc 1.72, rank 135 of 145 economies). Shown alone, the 2.9 would suggest Senegal is human-capital abundant, which the per-worker measure contradicts.
- *How we caught it:* reading the generated takeaway against the printed numbers.
- *Fix:* the takeaway now separates the two measures, and `content/s4.md` says the education-weighted ratio is above 1 only because workers are many, not well schooled. Both measures appear side by side in `s4-endowments-table`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.5-4. Round 2 checker flagged seven series without `iso3` as failures, which would have led to a change that miscolours two charts** (2026-11-08)

- *Section:* 4
- *What the AI said or produced:* the first version of `analysis/s4/verify_outputs.py` (section-analyst, Fable, round 2) applied the rule "every country series carries its iso3" to every series and reported seven PROBLEMS: the five product-group lines in `s4-rca-senegal-trend` and the two with-and-without-fuels bars in `s4-rca-fuels-effect`. The obvious "fix" was to stamp `iso3: "SEN"` on all seven in `rca.py`.
- *What was actually true:* those are one country's product-group and method series, not country series. The app keys a series by its iso3 when present and by its name otherwise (`app/src/lib/peers.ts`, `seriesKey`), and `assignStyles` hands a key's fixed colour slot out only once, so five series keyed "SEN" would have got one focus colour plus four peer-pool colours. The app's own comment names "Exports" and "Imports" as the intended no-iso3 case, and `python3 scripts/validate_charts.py` had passed these files (46/46) all along.
- *How we caught it:* reading `peers.ts`, `peerSelection.ts` and `Chart.tsx` before touching `rca.py`.
- *Fix:* no change to the charts. The checker now flags a missing iso3 only when the series name is a World Bank economy (`data/clean/regions.csv`, read with `keep_default_na=False`) or the aggregate in `config/peers.json`, and lists the rest as information. It exits clean on the committed files.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.5-5. Row 4.1 of the section 4 takeaways gave a 2024 rank inside a sentence whose only year was 2023** (2026-11-08)

- *Section:* 4
- *What the AI said or produced:* round 1's `analysis/s4/write_text.py` rendered row 4.1 as "In 2023 Senegal has a revealed comparative advantage in ... Its largest top-five chapter, HS 28 Inorganic chemicals (phosphoric acid), ranks 8 of 212 economies worldwide and 3 of 48 in Sub-Saharan Africa on RCA."
- *What was actually true:* the 8 of 212 and 3 of 48 ranks come from the 2024 top-five table (`s4-top5-rca`), as the "Ranks used" list under the table and the chart note both say. Read on its own, the row implied 2023 ranks. The numbers were right, the year was missing.
- *How we caught it:* the round 2 read-through of each rubric row against the chart it cites.
- *Fix:* the template now reads "Its largest top-five chapter in 2024, ..., ranks 8 of 212 economies worldwide and 3 of 48 in Sub-Saharan Africa on 2024 RCA." Only `analysis/s4/takeaways.md` changed (`content/s4.md` already set the 2024 context), and `check_determinism.py` confirmed all 16 outputs rebuild byte-identically afterwards.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.6.md`

**T2.6-1. "Total participation is similar across sources" compared two different years** (2026-11-09)

- *Section:* 5
- *What the AI said or produced:* The Wave 1 report `reviews/wave1/T1.3.md` (bottom line 3) said "Total participation is similar (about 40 percent of gross exports), but the split flips." The attempt-1 chart `charts/s5-sources-disagree.json` repeated it in its takeaway: "Total participation is similar across sources (about 36.5% in TiVA and 43.8% in Eora for 2015)".
- *What was actually true:* The "about 40 percent" put TiVA's 2022 value (45.5%) next to Eora's 2018 value (42.3%, which Eora's own page calls a nowcast). In 2015, the last year both sources cover with real table estimates, TiVA gives 36.5% and Eora 43.8% for Senegal, a 7.3-point gap (`data/clean/gvc_country_year.csv`, iso3 SEN, year 2015, both sources). Calling a 7-point gap "similar" overstates the agreement. The part about the split flipping was right (TiVA backward 20.0% vs forward 16.5%, Eora 11.8% vs 32.0%).
- *How we caught it:* `analysis/s5/check_numbers.py` recomputed the overlap-year gap straight from the clean file while reviewing attempt 1's takeaway.
- *Fix:* `analysis/s5/sources.py` now computes the gap in points and the takeaway reads "Total participation differs by 7.3 points across sources (36.5% in TiVA, 43.8% in Eora, 2015), but the split flips". The same change in the caveats of `analysis/s5/takeaways.md` (via `write_text.py`). The number is saved in `analysis/s5/results/sources.json` as `disagree.participation_gap_points`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.6-2. "Both export mostly raw gold" overstated Ghana's gold share** (2026-11-09)

- *Section:* 5
- *What the AI said or produced:* Attempt 1's takeaway on `charts/s5-eora-peers-split.json`: "Both export mostly raw gold that other countries refine and re-export", about Ghana and Mali.
- *What was actually true:* In BACI 2015, HS 71 (gold, precious stones and metals) was 85.7% of Mali's goods exports but 46.6% of Ghana's (`data/clean/trade_world_hs2.parquet`, computed in `sources.py` and shown in `charts/s5-eora-gap-check.json`). Under half is not "mostly". Gold is Ghana's largest HS2 chapter, which is the most the data support. The word "mostly" was typed into the sentence, not computed from the shares the same chart cites.
- *How we caught it:* Read the takeaway against the numbers in its own parenthesis.
- *Fix:* `sources.py` now builds the phrase per country from the computed share and the top HS2 chapter ("Raw gold is Ghana's largest export chapter and most of Mali's goods exports"), uses "most" only above 50%, and backs "little foreign content" with the computed Eora backward ranks (155 and 137 of 174).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.6-3. Two small slips in T1.3's "what the data shows at a glance"** (2026-11-09)

- *Section:* 5
- *What the AI said or produced:* `reviews/wave1/T1.3.md`, "What the data shows at a glance": World Bank OECD tables 2022 "pure forward 14.0", and "the largest Senegalese export industries" listed as food products 19.1%, chemicals 13.6%, wholesale and retail trade 9.4%, refined petroleum 9.3% and metal ore mining 6.0%.
- *What was actually true:* Senegal's 2022 pure forward share on the OECD tables is 13.948% in `data/clean/gvc_wb_country_year.csv`, which rounds to 13.9, not 14.0. In `data/clean/gvc_sector.csv` professional, scientific and technical services (TiVA industry M) is 7.6% of Senegal's 2022 exports, larger than metal ore mining at 6.0%, so the list skipped the fifth-largest industry. T1.3 did label these "preliminary pointers" and told T2.6 to recompute everything, which is what happened.
- *How we caught it:* `analysis/s5/check_numbers.py` recomputed the top-5 industries and printed the raw pure-forward value.
- *Fix:* No chart or takeaway used T1.3's numbers. `charts/s5-sectors-table.json` shows professional services as the fifth industry (7.6%) and `charts/s5-sources-disagree.json` shows pure forward 13.9. Nothing to change in T1.3's clean files.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.7.md`

**T2.7-1. "Australia is confidential in partner data" was wrong for the latest year** (2026-11-09)

- *Section:* 6
- *What the AI said or produced:* The Wave 1 report `reviews/wave1/T1.4.md` said the derived (partner-reported) view of Senegal's inward FDI misses big investors because "Australia, the UK and others are confidential in partner data, which is why the derived total is less than half the official one", and listed "Derived data miss confidential investors (Australia, UK)" under gaps. My own first draft of the `s6-stock-by-source` takeaway repeated it ("because several large investors' home countries keep their figures confidential").
- *What was actually true:* In the IMF DIP derived data for end-2024 (`data/clean/fdi_by_source.csv`, iso3 SEN, measure inward_position, data_type derived, counterpart AUS), Australia is not confidential: it reports 0.6 million US dollars of investment in Senegal, against 2,075.4 million in Senegal's own 2022 report. Australia was confidential in 2009 and 2012-2023 only. The UK is confidential in 2009-2014, 2016 and 2018-2024 and published a figure only for 2017. So the gap between the two views has two causes, confidentiality (the UK and seven others in 2024) and plain disagreement between the two sides (Australia, and the Netherlands, which reports 18.1 million against Senegal's 1,171.0 million for 2022).
- *How we caught it:* `analysis/s6/explore_mirror.py` listed the confidential reporters year by year before any text was written. `analysis/s6/check_numbers.py` now tests "Australia NOT confidential in derived 2024".
- *Fix:* `analysis/s6/sources.py` builds the sentence per investor from its computed status (confidential, a value, or not reported). The takeaway now reads "...but the United Kingdom keeps its figure confidential and Australia reports only 0.6 million US dollars", and `analysis/s6/takeaways.md` lists the confidential years per investor.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.7-2. "BCEAO says the debt went mostly to oil and gas" was only true of one report** (2026-11-09)

- *Section:* 6
- *What the AI said or produced:* `reviews/wave1/T1.4.md`: "BCEAO's 2020, 2021 and 2022 reports say the debt inflows went mostly to oil and gas projects."
- *What was actually true:* Only the 2021 report says "mostly" ("destinés majoritairement au financement des projets pétroliers et gaziers", `data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf`, PDF p.17). The 2020 report says the debt was "destinés au financement des projets pétroliers et gaziers" (PDF p.16, no "mostly"). The 2022 report says "notamment dans le cadre du financement des projets d'hydrocarbures", that is "notably", and adds direct investment in banks, hotels and mining (PDF p.16 and p.41). The gist holds, but the word "mostly" is BCEAO's for one year only.
- *How we caught it:* Read the French passages before citing them. `analysis/s6/citations.py` now stores the exact phrase for each citation and `analysis/s6/verify_citations.py` checks it is on the cited page (15 of 15 pass).
- *Fix:* The note on `charts/s6-inflows-by-instrument.json` quotes each report's own wording year by year, and "mostly" is cited to the 2021 report only.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.7-3. A draft footnote typed a year range that the data did not support** (2026-11-09)

- *Section:* 6
- *What the AI said or produced:* My first draft of the note on `charts/s6-inflows-by-instrument.json` had "Totals for 2003-2010 differ from UNCTAD's" with the end year typed in, and the first `s6-inflows-gdp` note said UNCTAD and WDI dollar inflows "differ in 2003-2010 and from 2011 they are identical", using an absolute tolerance of 0.5 million US dollars. A second try with a 0.01 million tolerance printed "2003-2012".
- *What was actually true:* Year by year (`analysis/s6/explore_gaps.py`), WDI equals the IMF exactly, and UNCTAD differs from both by 6.0 to 123.4 million in 2003-2010, by 0.44 million (0.13%) in 2011, and by rounding only (0.015 million or less) from 2012. So 2011 differs and 2012 agrees, which matches T1.4's cross-check ("identical in 2012-2023"). The 0.5 million tolerance hid 2011, the 0.01 million tolerance flagged a rounding difference in 2012, and the typed "2010" was a guess.
- *How we caught it:* The two notes on two charts gave different year ranges for the same comparison.
- *Fix:* `analysis/s6/common.py` defines one relative tolerance (`SAME_REL`, 0.1%, printed in the note as "within 0.1%") and a `years_text()` helper that builds ranges from the computed list and never prints a gap as one range. Both notes now say 2003-2011 differ and 2012-2025 agree.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.7-4. "Not listed" was read as zero in a draft takeaway** (2026-11-09)

- *Section:* 6
- *What the AI said or produced:* A draft takeaway on `charts/s6-stock-source-trend.json` and a draft row of `charts/s6-fdi-motives.json` said the holdings of the UK, Australia, the Netherlands and Mauritius "rose" or "grew fastest" from 2019 to 2022.
- *What was actually true:* In Senegal's 2019 report (`data/clean/fdi_by_source.csv`, official, inward_position, 2019) the Netherlands and Mauritius have no line at all. They may sit inside "not specified" (1,132.7 million that year). The data show the UK rising from 769 to 2,405 million and Australia from 60 to 2,075 million, but for the Netherlands and Mauritius they only show stakes of 1,171 and 541 million by 2022, not a rise from a known level. The draft code had treated a missing value as 0.
- *How we caught it:* Read the generated sentence against the table of values behind it.
- *Fix:* `analysis/s6/sources.py` splits investors into those with a value in both years (`grew`) and those not listed in the first year (`new_listed`), and the text says "the Netherlands and Mauritius, not listed separately in 2019, reached 1,171 and 541 million". Same change in `analysis/s6/sectors.py`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.7-5. "Boto gold mine": a fact from memory slipped into a citation** (2026-11-09)

- *Section:* 6
- *What the AI said or produced:* My first draft of the citation list described BCEAO's 2024 text as linking extractive flows to "the Boto gold mine and the Grand Tortue Ahmeyim gas field".
- *What was actually true:* BCEAO's sentence says only "exploitation de la mine de BOTO et développement du champ Grand Tortue Ahmeyim" (`data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf`, PDF p.44). It names neither the metal nor the type of field. "Gold" and "gas" came from the model's own background knowledge, which rule 1 does not allow on the site. The same check confirmed that no approved file on disk gives Woodside's home country, so the site does not link Woodside to Australia's FDI position.
- *How we caught it:* Writing the exact French phrase next to each citation for `verify_citations.py` showed the English description said more than the source.
- *Fix:* `analysis/s6/citations.py` and the chart notes now say "the Boto mine and the Grand Tortue Ahmeyim field".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.8.md`

**T2.8-1. First draft of the section 7 scripts typed dates and counts into site text** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The analyst agent's first versions of `analysis/s7/agreements.py`, `zones_restrictions.py`, `tariffs.py` and `ntm.py` typed values straight into chart text: "Senegal ratified on 12 March 2019", "Initialled on 30 June 2014", "USTR designated Senegal for 2026", a source named "Federal Register notice of 29 April 2026", "the July 2026 summit", "(October 2025 edition)", "Applied rates above 15%", "Depth adds 7 such flags", "two one-way preference schemes", "the three exits", "Three neighbours leave ECOWAS" and "more than a decade ago". The values happened to be right, but none was computed from a file, which breaks rule 1 in `CLAUDE.md`.
- *What was actually true:* Every one of these values exists in a clean file or in the brief and can be read from there: the AU status row in `data/clean/policy_blocs.csv` ("ratified 12/03/2019"), the EPA status note in `policy_agreements.csv` ("initialled 30 Jun 2014"), `date_or_period` in `policy_case_facts.csv`, the measure name `mfn_applied_share_above_15pct` plus the brief's peak definition, and so on.
- *How we caught it:* A grep of every string literal in `analysis/s7/*.py` for digits and number words, run before writing the takeaways.
- *Fix:* Each value is now read from its file (regex on the clean-file text where needed). Dates are formatted by `common.iso_date()`, counts by `common.word()`. The scan now finds only DESTA treaty numbers, fact keys and regex patterns.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.8-2. First-draft takeaways overstated what the numbers show** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The first rendered takeaways said "most of Senegal's recorded non-tariff measures were food-safety (SPS) rules", "Senegal signed most of its BITs in the 2000s (9 of 29)", "Most of Senegal's restrictions push raw materials into local processing", "half [of the BITs in force] were signed in 1997 or earlier", "for much of its investment Senegal relies on its investment code and contracts, not treaties" and "the zones are not yet where most foreign money goes".
- *What was actually true:* SPS rules are 49.9% of 2,575 records (`policy_ntm.csv`), so they are the largest group but not most. 9 of 29 BITs is the busiest decade, not most (`policy_bits.csv`). 4 of the 14 rows in `s7-restrictions` are about processing raw materials. 11 of 21 BITs in force were signed in 1997 or earlier. No approved source says Senegal relies on its investment code instead of treaties. For the zones, the defensible statement is narrower: hydrocarbons, mining, construction and energy, none of them on the 2017 zone law's target list, took 50% of 2024 net FDI inflows (BCEAO via `fdi_by_sector.csv`), so the zones cannot have been the main destination.
- *How we caught it:* Read each rendered takeaway against the number it rests on before finishing.
- *Fix:* The wording is now computed ("the largest group ... 50%", "more than in any other decade (9 of 29)", "A common thread is ...", "11 were signed in 1997 or earlier"), and the two unsupported inferences were removed or narrowed (`ntm.py`, `investment.py`, `zones_restrictions.py`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.8-3. A "1 = highest" tariff rank would have read as good news** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* Wave 1 (`reviews/wave1/T1.5.md`, `research/policy-sources.md`) reported Senegal's 12.0% average tariff as "24th of 132 economies and 14th of 36 in Sub-Saharan Africa (1 = highest)".
- *What was actually true:* The project rule is "1 = best". For tariffs, best means lowest (most open), so the same position is 95 of 132 worldwide and 10 of 36 in Sub-Saharan Africa, with 15 economies tied at 12.0% worldwide and 14 in the region (positions 95 to 109). Copied as is, "24th of 132" would tell a reader that Senegal's tariffs are among the lowest, which is the opposite of the truth (the global median is 7.7%).
- *How we caught it:* Recomputed the rank in `analysis/s7/tariffs.py` with a stated direction and tie rule. `analysis/s7/check_numbers.py` confirms that counting from the top gives Wave 1's 24 of 132, so both are the same position.
- *Fix:* `s7-tariff-ranks` and `s7-tariff-peers` state "1 = lowest", the tie group and N (132 economies, the EU counted once, 14 with no WTO bound schedule). The takeaways' data-quality notes explain the link to Wave 1's figure.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.8-4. "Scope" of WAEMU and ECOWAS depends on which DESTA measure you read** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The T1.7 brief's agreements table (`research/policy-brief.md`, section 7.2) lists services and investment provisions for WAEMU and services provisions for ECOWAS, reading DESTA's detailed content coding.
- *What was actually true:* DESTA's own depth index, which counts a topic only when the treaty has a substantive provision on it, codes both WAEMU and ECOWAS with services = 0 and investment = 0 (`data/clean/policy_agreements.csv`, depth 3 and 2 of 7). Neither reading is false, but the brief did not say which measure it used, and a reader would take "covers services and investment" as the same claim DESTA's index rejects.
- *How we caught it:* Building the rubric 7.2 scope column from the clean file and comparing it with the brief.
- *Fix:* `s7-agreements` uses the depth-index flags and its note says so, including that DESTA's detailed coding finds some services and investment language. The takeaways' data-quality notes record both readings.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.8-5. The agent's own PDF check raised two false alarms** (2026-11-09)

- *Section:* 7
- *What the AI said or produced:* The first run of `analysis/s7/check_numbers.py` reported two failures when checking the T1.7 brief against the 2017 WTO review PDFs: the Diass zone entry conditions (CFAF 100 million, 150 jobs, 60% of turnover exported) and the five common-tariff bands (0, 5, 10, 20, 35%).
- *What was actually true:* Both facts are in the PDFs exactly as the brief says. The Annex 7 text (PDF p.18) reads "a minimum investment of CFAF 100 million ... at least 150 direct jobs ... at least 60% of their turnover from exports", and the WAEMU report reads "five bands (zero, 5 %, 10%, 20% and 35%)". The probes failed because one regex stopped at a full stop and the other looked for the digit 0 where the text says "zero".
- *How we caught it:* Printed the PDF text around each term (`analysis/s7/explore_pdf_context.py`) before logging anything against the brief.
- *Fix:* Corrected the two probe patterns. All 10 brief-versus-PDF checks now pass, so no error is logged against T1.7.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.9.md`

**T2.9-1. First draft said "fish stays close" while BACI shows Europe buys more of Senegal's fish than Africa does** (2026-11-09)

- *Section:* 9 (case study), chart s9-oil-destinations
- *What the AI said or produced:* My first version of the destinations chart (analysis/s9/oil_arrival.py, first run) had the subtitle "Crude travels far, fish stays close" and the takeaway "Fish, the largest non-oil export, went mostly next door: 38.5% to Sub-Saharan Africa". The gravity contrast in the brief (section 3.4: "fish goes to Cote d'Ivoire, Guinea and Mali, next door") was written into the text before the shares were checked.
- *What was actually true:* In BACI 2024, 40.2% of Senegal's HS 03 fish exports by value went to Europe and 38.5% to Sub-Saharan Africa. The single largest buyer is Cote d'Ivoire (23.9%), but "mostly next door" is wrong. The crude side was right: 63.5% to China, 27.6% to Europe, 0.7% to Sub-Saharan Africa. File: `data/clean/trade_sen_hs6.parquet`, numbers in `analysis/s9/facts/oil_arrival.json`.
- *How we caught it:* Reading the generated note, which printed both shares side by side, before accepting the chart.
- *Fix:* Takeaway now says fish "splits between Europe (40.2%) and Sub-Saharan Africa (38.5%), and its single largest buyer is next door". Subtitle changed to "Crude goes to Asia and Europe, fish splits between Europe and the neighbours".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.9-2. First draft said Senegal's prices were "not running ahead of its neighbours" while it ranked 7 of 8 in WAEMU in 2025** (2026-11-09)

- *Section:* 9 (case study), chart s9-waemu-inflation
- *What the AI said or produced:* The first version of the WAEMU inflation takeaway (analysis/s9/peg.py, first run) read "Inside the CFA franc zone Senegal's prices are not running ahead of its neighbours'... A spending effect from oil money would show up here first, and it has not." The sentence was written as a fixed string around the rank numbers.
- *What was actually true:* BCEAO's September 2026 bulletin (Tableau 2.3.2.1) gives Senegal 1.4% average inflation in 2025 against a WAEMU average of 0.0%, which ranks Senegal 7 of 8 (1 = lowest). Only in September 2026 (1.0% against 1.9%) does Senegal rank 2 of 8. The 2025 reading points the other way from the sentence. File: `data/clean/policy_national_bceao.csv`.
- *How we caught it:* The rank printed in the same takeaway ("ranked 7 of 8") contradicted the words around it.
- *Fix:* The takeaway is now generated from the data: it tests whether Senegal is above or below the WAEMU average in each period and writes "the picture is mixed" when any period is above, with the numbers. The takeaways.md X2 answer calls 2025 "a point to watch, not a trend".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.9-3. Wave 1 clean file labels crude tonnes as "thousand tonnes"** (2026-11-09)

- *Section:* 9 (case study), also 3
- *What the AI said or produced:* `data/clean/t18_case_study_quick_metrics.csv` (T1.8) has rows `crude_2709_tonnes` with unit "thousand tonnes" and values 67,582 (2019), 1,427,873 (2024) and 5,119,888 (2025).
- *What was actually true:* The values are tonnes, not thousand tonnes. 5,119,888 thousand tonnes would be 5.1 billion tonnes of crude in 2025, more than the world produces in a year. ANSD's bulletins give 5,119,887 tonnes for 2025 and Comtrade's net weight is 5,119,888 kg x 1000 = tonnes (D-ANSD cross-check, `data/clean/ansd_bmsce_annual_crosscheck.csv`). The s3-fuel-exports-comtrade note correctly says 5.12 million tonnes.
- *How we caught it:* The orchestrator flagged it from D-ANSD's cross-check. T2.9 confirmed it against ANSD's tonnes (5.12 million in 2025) and did not use the column.
- *Fix:* Section 9 takes tonnes from `ansd_bmsce_monthly.csv` (unit_std tonnes) and never from the quick-metrics column. The Wave 1 file is left unchanged per the house rule (do not rewrite Wave 1 clean files). Cayden may fix the unit label in the T1.8 file or leave this note.
- *Status on Nov 9 (orchestrator):* Same issue as D-ANSD-1, still open. See decision D16.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.9-4. "Refined products are re-exports of imported crude" (brief 3.5 and 3.6, s4-fuel-share note) is imprecise** (2026-11-09)

- *Section:* 9 (case study) and 4
- *What the AI said or produced:* `research/case-study-options.md` section 3.6 says for s9-export-mix "Refined products are re-exports of imported crude, say so", section 3.5 says "all fuels incl. refined re-exports", and the s4-fuel-share chart note says Senegal's pre-2024 fuel exports were "refined products from the Dakar refinery (HS 2710), largely re-exports of imported crude".
- *What was actually true:* Refining imported crude and exporting the products is processing, not re-exporting. No approved source in the project says the refined exports are re-exports. What the data do show is that Senegal still imports crude for the refinery (ANSD: 1.32, 1.18 and 1.42 million tonnes in 2023, 2024 and 2025), so refined exports are not re-exports of Sangomar crude either. D-ANSD's final report asked T2.9 to treat the claim as unproven.
- *How we caught it:* D-ANSD's cross-check of ANSD import lines, carried into T2.9.
- *Fix:* Section 9 says "refined petroleum products come from the Dakar refinery, which still imports crude" and never "re-exports". The s4-fuel-share note (another section's file) is not edited by T2.9. Suggest T3.x or Cayden change "largely re-exports of imported crude" to "made from imported crude" in `charts/s4-fuel-share.json`.
- *Status on Nov 9 (orchestrator):* Done at the Wave 2 merge: the s4-fuel-share note now says "made from imported crude" (item 3 in `reviews/wave2-report.md`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.9-5. Section 9 swapped one unproven refinery claim for another: "not re-exports of Sangomar crude"** (2026-11-09)

- *Section:* 9 (case study), chart s9-export-mix note, and the entry above
- *What the AI said or produced:* The s9-export-mix note (written by `analysis/s9/oil_arrival.py`) says "Refined petroleum products come from the Dakar refinery, which still imports crude (see s9-monthly-tonnes), so they are not re-exports of Sangomar crude." The entry above says the same: "refined exports are not re-exports of Sangomar crude either".
- *What was actually true:* ANSD shows Senegal still imports 1.2 to 1.4 million tonnes of crude a year. That proves the refinery still runs on imported crude. It does not prove the refinery never runs any Sangomar crude, and no approved source in the project says either way. The first half of the sentence is supported. The "so they are not..." clause is an inference the data can't carry, the same kind of overreach the agent was correcting in the brief.
- *How we caught it:* Queue orchestrator, reading the s9-export-mix note while checking T2.9 against the inputs.
- *Fix:* Not yet made. Suggested for the T2.10 merge: end the sentence at "which still imports crude (see s9-monthly-tonnes)" and drop the "so they are not re-exports of Sangomar crude" clause (one string in `analysis/s9/oil_arrival.py`, then re-run `analysis/s9/run_all.py`).
- *Status on Nov 9 (orchestrator):* Done at the Wave 2 merge, in both places the claim appeared (item 4 in `reviews/wave2-report.md`, and candidate T2.10-3).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.9-6. Progress file gave a finish time that hadn't happened yet** (2026-11-09)

- *Section:* none (internal record, `reviews/wave2/T2.9.md`)
- *What the AI said or produced:* The agent wrote that attempt 2 ran "05:25 to about 07:10".
- *What was actually true:* The run took 31 minutes by the harness timer and ended about 05:56. The orchestrator checked the clock at 05:58. The agent wrote a time without checking it.
- *How we caught it:* Queue orchestrator, comparing the progress file with the harness timer and the system clock.
- *Fix:* Corrected in the progress file, with a note. Small, but it shows why timestamps in our records should come from `date`, not from the model.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T2.10.md`

**T2.10-1. Last round's check said the IMF report "never names GTA". Page 8 of the same report does** (2026-11-09)

- *Section:* 9 (case study), chart s9-timeline
- *What the AI said or produced:* The orchestrator's check of T2.9 (round 3) flagged the section 9 sentence "gas in GTA in 2016 (IMF Country Report 19/28)" as unsupported, because "the IMF quote (p.5) ... never names GTA". It queued a fix that would reword the event to the page 5 wording ("gas discoveries in 2016 and 2017 in the waters near the Senegal-Mauritania border"). The T3.3 note repeated that the report "does not name GTA".
- *What was actually true:* The page 5 summary does not name the field, but paragraph 8 on PDF page 8 (printed p.7) of the same report does: "large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016. The GTA area is shared between Senegal and Mauritania." File: `data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf`. The research brief (`research/case-study-options.md`, line 52) already cited printed p.7, para 8.
- *How we caught it:* Before rewording, the T2.10 merge searched the whole PDF for "GTA", "Tortue" and "2016" instead of only the page the event cited.
- *Fix:* The fact was right but tied to the wrong quote. Event `disc_2016` in `analysis/s9/timeline_facts.py` now quotes page 8 (the script checks the quote against the PDF before writing) and uses the source's field name, "Grand Tortue Ahmeyim (GTA)", instead of "Greater Tortue Ahmeyim". The sentence in `analysis/s9/write_text.py` stays. Following the queued fix to the letter would have deleted a sourced fact.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.10-2. Section 9 labeled HS 2711 "Natural gas" while Senegal's 2019-2024 HS 2711 exports were almost all butane** (2026-11-09)

- *Section:* 9 (case study), chart s9-export-mix
- *What the AI said or produced:* The s9-export-mix series for HS 2711 was named "Natural gas (HS 2711)". Next to it, the takeaway "Crude oil and gas were 0.4% of Senegal's exports in 2023 and 13.6% in 2024" reads as if Senegal exported natural gas before GTA started.
- *What was actually true:* HS 2711 is "petroleum gases and other gaseous hydrocarbons". In BACI, HS 271113 ("liquefied, butanes" in BACI's product list) was at least 98.7% of Senegal's HS 2711 exports in every year from 2019 to 2024, and LNG (271111) was close to zero. ANSD first records LNG exports in May 2025. Files: `data/clean/trade_sen_hs6.parquet`, `data/raw/baci/product_codes_HS02_V202601.csv`.
- *How we caught it:* While reconciling section 3's 13.5% (crude only) with section 9's 13.6% (crude and gas) for 2024, a 0.16-point gas share in the year before any LNG did not fit.
- *Fix:* The series is now "Petroleum gas (HS 2711)", the label section 3 already uses. The note says "crude oil and gas" means HS 2709 plus 2711, gives crude alone (13.5% in 2024 on BACI, 26.4% in 2025 on Senegal's report, the section 3 figures) and states the butane share. Both are computed in `analysis/s9/oil_arrival.py`, with the product name read from BACI's product list. A guard stops the build if the main HS 2711 line is ever natural gas.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.10-3. The T2.9 check fixed one copy of the "not re-exports of Sangomar" claim and missed the second** (2026-11-09)

- *Section:* 9 (case study), charts s9-export-mix and s9-monthly-tonnes
- *What the AI said or produced:* The round 3 check queued the removal of "so they are not re-exports of Sangomar crude" from the s9-export-mix note. It did not notice that the s9-monthly-tonnes takeaway ended with the same claim: "so refined exports are not re-exports of Sangomar oil".
- *What was actually true:* Both sentences go past the data in the same way. ANSD shows the refinery kept importing crude (about 1.4 million tonnes in 2025), not that it never runs Sangomar crude. The second copy sat in a takeaway, which is site text, so it was the more visible one.
- *How we caught it:* The T2.10 merge searched every script, chart and takeaway for "re-export" before editing, instead of only the file the queue note named.
- *Fix:* Clause dropped in both places (`analysis/s9/oil_arrival.py` and `analysis/s9/monthly.py`) and the section re-run.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T2.10-4. Section 9 credited 6.1% growth in 2024 to "the World Bank" while section 2's World Bank data show 6.5%** (2026-11-09)

- *Section:* 9 (case study), chart s9-growth-split. Also section 2.
- *What the AI said or produced:* The s9-growth-split note said "Sources differ on 2024: the IMF gives 6.5%, BCEAO 6.1% and the World Bank 6.1%."
- *What was actually true:* The 6.1% is from the World Bank's April 2026 Macro Poverty Outlook. World Bank WDI, which s2-real-growth charts, gives 6.46% for 2024. A reader comparing the two pages would see two different "World Bank" numbers for the same year.
- *How we caught it:* T2.10 merge cross-section check of quantities that appear in two sections (real growth in s2 and s9).
- *Fix:* The note now says "the World Bank's Macro Poverty Outlook 6.1%". No numbers changed.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/D-ANSD.md`

**D-ANSD-1. Crude export weight labelled "thousand tonnes" but stored in tonnes** (2026-11-09)

- *Section:* 9
- *What the AI said or produced:* Wave 1 (T1.8) wrote rows `crude_2709_tonnes` in `data/clean/t18_case_study_quick_metrics.csv` with unit "thousand tonnes", for example 63690.165 for 2023 and 5119887.914 for 2025.
- *What was actually true:* The values are Comtrade `netWgt` divided by 1,000, so they are tonnes. The raw file `data/raw/comtrade/t18_sen_reporter_X_world_2023.json` gives `netWgt` 63690165.0 kg for HS 2709, which is 63,690 tonnes, not 63.7 million tonnes. ANSD's bulletins confirm the scale: crude exports sum to 1,427,942 tonnes in 2024 and 5,119,887 tonnes in 2025 (`data/clean/ansd_bmsce_monthly.csv`, Tableau 12), against 1,427,873 and 5,119,888 tonnes from Comtrade. Read with the wrong label, 2025 would be 5.1 billion tonnes of crude.
- *How we caught it:* `scripts/D-ANSD/check_bmsce.py` compared ANSD's annual crude tonnage with the same Comtrade raw file and printed the T1.8 rows next to it.
- *Fix:* Not changed (T1.8's file, outside D-ANSD's write scope). Proposed: relabel the unit of `crude_2709_tonnes` to "tonnes". No chart, takeaway or research text uses this metric yet (searched `research/`, `analysis/`, `charts/`, `content/`, `scripts/`).
- *Status on Nov 9 (orchestrator):* Still open. `data/clean/t18_case_study_quick_metrics.csv` still says "thousand tonnes". No chart uses that row, and section 9 reads the values as tonnes in its own code. See decision D16.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**D-ANSD-2. First parse missed the LNG line because ANSD renamed it** (2026-11-09)

- *Section:* 9
- *What the AI said or produced:* The first run of `scripts/D-ANSD/clean_bmsce.py` matched LNG only on the label "GAZ NATUREL LIQUEFIE" and reported LNG as first printed in the March 2026 bulletin. It also kept "PRODUITS PETROLIERS" and "AUTRES PRODUITS PETROLIERS" as two different series.
- *What was actually true:* The January and February 2026 bulletins print the same line as "GAZ LIQUEFIES NATURELS" (`data/raw/ansd/bmsce_2026_01.pdf`, Tableau 11, p.13: 13,701 million FCFA for October 2025). With both labels, LNG is available every month from January 2025 (zero until April 2025, 9,004 million FCFA in May 2025). Before January 2026 the LNG value sat inside the products line: the January 2026 bulletin cut October 2025 "AUTRES PRODUITS PETROLIERS" from 150,105 to 136,405, a drop of 13,700, the LNG value.
- *How we caught it:* A separate layout survey (`scripts/D-ANSD/survey_layout.py`) listed every label containing PETROL or GAZ in all 45 bulletins, and its list did not match the parsed series.
- *Fix:* LNG regex now matches both labels. The two products labels are one series, `exports_other_petroleum_products`, with the printed label kept in `row_label_fr`, a `table_prints_separately` column and a `revision_note` where the first and latest vintages differ in definition.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**D-ANSD-3. A misprinted bulletin made 2024 exports weigh 300 million tonnes** (2026-11-09)

- *Section:* 9
- *What the AI said or produced:* The first parse read Tableaux 1 and 2 of the February 2025 bulletin label by label. It stored 291,787,852,202 as the February 2024 export weight in kg, and the 2024 annual export weight came out at 300.6 million tonnes.
- *What was actually true:* In `data/raw/ansd/bmsce_2025_02.pdf` p.7 every number is printed one line below its label: the "Valeur FAB (FCFA)" line is empty, the FCFA values sit beside "Poids Net (Kg)", the weights beside "VU", the unit values beside "Variation". The real February 2024 weight is 746,683,420 kg. Value / weight = 391 FCFA/kg, the unit value printed on the next line.
- *How we caught it:* The annual sums in `check_bmsce.py` (300.6 million tonnes for 2024, against 7.4 million for 2023) and a revision of 38,978% on one month's weight in the revision table.
- *Fix:* `clean_bmsce.py` detects an empty "Valeur" line, takes values and weights from the next two lines and keeps them only if value / weight matches the printed unit value within 1%. Those rows carry a flag saying so. 2024 export weight is now 9.6 million tonnes.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**D-ANSD-4. "Latest bulletin" mixed two published versions of late 2025** (2026-11-09)

- *Section:* 9
- *What the AI said or produced:* The first rule took each month's value from the bulletin with the latest reference month. That gave October 2025 imports of 654.2 billion FCFA (January 2026 bulletin) next to November 2025 imports of 713.3 billion (February 2026 bulletin), and December 2025 exports of 825.3 billion (March 2026 bulletin).
- *What was actually true:* ANSD has posted two versions of October to December 2025. The bulletins for October 2025 to January 2026, re-posted in June 2026, print October imports 654.2, November imports 550.3 and December exports 695.7 billion FCFA, and their summaries match those numbers. The February and March 2026 bulletins (posted April and May 2026), the partner workbook posted April 2026, and the home-page headlines ("+58.5%" imports in October 2025, "+155.0%" exports in December 2025) carry 796.5, 713.3 and 825.3. The December 2025 bulletin itself disagrees with itself: Tableau 2 says 654.2 and 550.3, Tableau 15 says 796.5 and 713.3. The first rule took one month from each version.
- *How we caught it:* The Tableau 2 vs Tableau 15 identity check and the comparison with `data/raw/ansd/ansd_partners_imports_exports_2010-01_2026-02.xlsx`.
- *Fix:* The main file now takes the most recently posted bulletin (upload month in the file URL), so October to December 2025 come from one version (the June 2026 re-posts). That version also matches ANSD's December 2025 year-to-date and Senegal's own Comtrade 2025 totals (exports 5,805.6 vs 5,804.2 billion FCFA, imports 6,973.9 vs 6,974.4). A `version_note` column names the other version on the 7 affected rows. Oil and gas lines are identical in both versions.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/S4.md`

**S4-1. The prompt-log hook logged subagent results as "human prompts"** (2026-11-08)

- *Section:* app (prompt log)
- *What the AI said or produced:* The first version of `.claude/hooks/log_prompt.py`, written by Claude Code during setup, logged every UserPromptSubmit event as a "human prompt" by the session's author.
- *What was actually true:* Claude Code also fires UserPromptSubmit when a finished subagent's result is handed back to Claude as a `<task-notification>` message. Nobody typed those. In a queue round, every agent's full final report would have been logged under Cayden's name as if he had typed it. Two such entries are in `prompt-log/PROMPTS.md` from the setup tests at 13:34 (sessions `666aeeff...` and `66f44653...`). They were left in place because past entries are never edited.
- *How we caught it:* A headless test run on Nov 8 spawned a subagent on purpose and then the log was read back. Each test showed an extra "human prompt" entry right after the subagent entry.
- *Fix:* The hook now skips prompts that start with `<task-notification>`. Checked with a sample event (nothing appended) and a normal prompt (still logged).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**S4-2. Wave 1 left the value-chain clean files out of the manifest** (2026-11-08)

- *Section:* 5
- *What the AI said or produced:* The T1.3 report says its manifest lists "every raw file with URL, date, row count, notes and sha256", and the merged `data/MANIFEST.csv` was described as complete.
- *What was actually true:* The raw GVC files are listed, but none of the six clean files built from them are (`gvc_country_year.csv`, `gvc_sector.csv`, `gvc_wb_country_year.csv`, `gvc_wb_sector.csv`, `gvc_export_crosscheck.csv`, `gvc_tiva_forward_by_foreign_industry.csv`). Every other Wave 1 task listed its clean files. CLAUDE.md rule 1 needs the chain from each clean file back to a listed raw file to be visible.
- *How we caught it:* The S5 read-in check compared every file in `data/clean/` with the `file` column of `data/MANIFEST.csv` (`reviews/setup-check.md`, note 1).
- *Fix:* Pending. T2.6 adds a manifest row for each GVC clean file it uses.
- *Status on Nov 9 (orchestrator):* Still open. None of the six `gvc_*` clean files has its own row in `data/MANIFEST.csv`. See decision D16.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.1.md`

**T1.1-1. The plan asked for WGI "percentile rank", which no longer exists** (2026-11-07)

- *Section:* 2
- *What the AI said or produced:* The AI-written task plan for T1.1 asked for the six WGI dimensions as "estimate and percentile rank". An AI writer would also be likely to describe the new 0-100 WGI "governance score" as a percentile rank, because older WGI releases used percentile ranks.
- *What was actually true:* The WGI 2025 methodology revision dropped percentile ranks and recalculated every year back to 1996. The 2026 update (data to 2025) reports an estimate (about -2.5 to +2.5) and a 0-100 governance score, which is a linear rescaling between fixed best-case and worst-case benchmarks, not a percentile. Sources: "The Worldwide Governance Indicators 2025 Methodology Revision" (worldbank.org, section 3.3 and Annex 1), the WGI 2026 bulk file `data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx` (no percentile column), and the API source 3 indicator list (only EST, SC, SC_LB, SC_UB, SE, SR).
- *How we caught it:* Listing the WGI series in the World Bank API, then reading the methodology document and the bulk file headers.
- *Fix:* `data/clean/gov_wgi.csv` carries the estimate and the 0-100 score, and the unit text says "linear rescaling, not a percentile". Global and Sub-Saharan Africa ranks must be computed from the estimate in `analysis/`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.1-2. The "$2.15 a day" poverty line in the plan is out of date** (2026-11-07)

- *Section:* 2
- *What the AI said or produced:* The AI-written plan (`WORKFLOW.md`, T1.1) lists "poverty $2.15" as the WDI series to pull, treating `SI.POV.DDAY` as the $2.15 line. (Her guideline row 2.2 also says $2.15.)
- *What was actually true:* Since the World Bank's June 5, 2025 update, `SI.POV.DDAY` is the $3.00 a day line in 2021 PPP, which "replaces the previous $2.15 poverty line based on 2017 PPPs" (World Bank factsheet "June 2025 Update to Global Poverty Lines"). The two lines give very different numbers: Senegal 2021 is 17.9% at $3.00 and 9.9% at $2.15. On top of that, the WDI archive labels its poverty series "$1.90 a day (2011 PPP)" in every version, which is wrong for the 2022 to 2025 versions.
- *How we caught it:* Checking the live series name in the World Bank API, then comparing values across WDI archive versions (202207, 202504, 202506, 202607) to see which line each one carries.
- *Fix:* `data/clean/macro_poverty.csv` holds both: `SI.POV.DDAY` ($3.00, current) and `SI.POV.DDAY_ARCHIVE_202504` ($2.15, from the April 2025 archive). The site should show the $3.00 line and say why it differs from the guideline, or show both, clearly labelled.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.1-3. The agent's first download of Doing Business ranks gave impossible numbers** (2026-11-07)

- *Section:* 2
- *What the AI said or produced:* On its first attempt the agent downloaded the Doing Business rank through the World Bank's CSV route (`.../indicator/IC.BUS.EASE.XQ?downloadformat=csv&source=1`). That file gave Senegal a 2019 "rank" of 4797 (Cote d'Ivoire 4290, Ghana 4602, Mali 5772).
- *What was actually true:* The CSV route silently served the WDI Database Archives (source 57) instead of Doing Business (source 1), and that file adds the value up across 39 archive versions (123 x 39 = 4797). The JSON API for source 1 gives Senegal rank 123 of 190 in Doing Business 2020.
- *How we caught it:* The CSV header said "Data Source: WDI Database Archives" and the values were far outside 1 to 190. The JSON API was used to confirm.
- *Fix:* Doing Business is pulled as JSON (`data/raw/doing_business/`). The pull script now refuses any CSV whose data source line is not the one requested, and checks every CSV download against the JSON API (all 61 WDI and 36 WGI series matched exactly).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.1-4. The agent's cleaning code dropped Cote d'Ivoire from the Doing Business ranking** (2026-11-07)

- *Section:* 2
- *What the AI said or produced:* Doing Business also scored 22 cities (for example Lagos and Kano) under their country's code. The agent's first cleaning code removed them by keeping only rows whose name matched the current World Bank country name. That also removed 8 real countries whose names changed after 2021, including Cote d'Ivoire (one of our three default peers), Czechia, Turkiye and Viet Nam. Only 182 economies were left instead of 190.
- *What was actually true:* Doing Business 2020 ranks 190 economies. Cote d'Ivoire is ranked 110.
- *How we caught it:* A check written into the cleaning code that exactly 190 economies must be ranked. It failed and stopped the script.
- *Fix:* The 22 cities are now removed by an explicit list (`DB_CITIES` in `scripts/t11_macro_gov/clean_worldbank.py`). 190 economies confirmed, Cote d'Ivoire restored.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.1-5. The WDI copy of the LPI calls the 2023 edition "2022"** (2026-11-07)

- *Section:* 2
- *What the AI said or produced:* The agent's first LPI download took the overall and component scores from the CSV route, which served the WDI copy of the series instead of the LPI database. Using it would have put "LPI 2022" on the site with scores rounded to 2 decimals.
- *What was actually true:* The LPI database itself (API source 66) labels the latest edition 2023 and keeps full precision. Values agree apart from rounding (916 values compared, none differ by more than 0.005). Senegal is not in the 2023 edition at all, so its latest LPI is 2018 (score 2.25, rank 141 of 160).
- *How we caught it:* The script's data source check, then a full comparison of every value against source 66.
- *Fix:* `data/clean/gov_lpi.csv` uses the source 66 JSON files. The WDI copies are kept in `data/raw/lpi/` as a record and marked not used.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.2.md`

**T1.2-1. The plan expected BACI to match WDI "within a few percent". For Senegal's imports it is off by 31% to 56%** (2026-11-07)

- *Section:* 3 (openness and trade), also 4 and gravity
- *What the AI said or produced:* `WORKFLOW.md` T1.2 set the done test as "Senegal exports and imports by product and partner reconcile with WDI totals within a few percent". The T1.2 task prompt added that "BACI is CIF/FOB harmonized, so some gap is expected", which suggests a small gap that valuation explains.
- *What was actually true:* for 2003 to 2023, BACI's Senegal imports are 30.8% to 56.1% above WDI goods imports on a balance-of-payments basis (BM.GSR.MRCH.CD), median 39.8%, and never within 10%. BACI imports are also 17% to 24% above the imports Senegal itself reported to UN Comtrade for 2022 to 2024. CIF/FOB cannot explain that: BACI is FOB and Senegal's figures are CIF, so valuation alone would make BACI smaller, not bigger. Exports are closer: minus 16.9% to plus 26.8%, median plus 6.2%, within 10% in 11 of 21 years. In 2024, China alone accounts for 1.16 bn of the 2.78 bn USD import gap. Senegal reported 357 M USD of 2024 exports as "Bunkers" (fuel sold to ships and planes), which BACI cannot include. Sources: `data/clean/trade_sen_baci_vs_wdi.csv` and `data/clean/trade_sen_gap_2024_by_hs2_partner.csv`, built from `data/raw/baci/BACI_HS02_V202601.zip`, `data/raw/worldbank/T1.2_wdi_*.json` and `data/raw/comtrade/T1.2_comtrade_preview_SEN_*.json`.
- *How we caught it:* the T1.2 sanity check, BACI totals vs WDI and vs Senegal's own Comtrade totals, year by year, then by HS chapter and partner for 2024.
- *Fix:* the T1.2 report tells the analysts to use WDI for trade levels (openness, trade balance) and BACI for shares (product and partner structure), RCA and gravity. The import gap and its main sources go on the Methods page. The done test for T1.2 is reported as not met for imports.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.2-2. An AI-written download script threw away 1.7 GB of a 2 GB download after a dropped connection** (2026-11-07)

- *Section:* data (feeds 3, 4, gravity)
- *What the AI said or produced:* the first version of the BACI download script (written by the T1.2 agent) used curl's built-in `--retry` together with `-C -` (resume). It looked safe.
- *What was actually true:* when the connection dropped, curl's retry truncated the file back to the point where that curl call had started (zero bytes) and began again. The file went from 1.69 GB back to 0.35 GB. Nothing was corrupted, but progress was lost silently.
- *How we caught it:* watching the file size during the download (it shrank, which a resume can never do).
- *Fix:* retries moved to an outer loop, so each new curl call resumes from the bytes already on disk (`scripts/t12_trade/download_baci.sh`). The finished file has the exact size the server reports (2,052,524,848 bytes). Its SHA-256 is in `data/manifest/T1.2.csv`, and every yearly CSV passed its CRC check when read. No number was affected.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.3.md`

**T1.3-1. Year of the UNCTAD-Eora sector file** (2026-11-07)

- *Section:* 5
- *What the AI said or produced:* The T1.3 task instructions described `share_of_FVA_by_sector.csv` as a 2017 file ("share_of_FVA_by_sector.csv (2017)").
- *What was actually true:* The file's own first line reads "Percentage of Foreign VA in exports (year 2015)" (`data/raw/unctad_eora_gvc/share_of_FVA_by_sector.csv`, row 1). The worldmrio.com/unctadgvc page labels the same file "Foreign value added by industry, 2017", so the page and the file disagree. The header also says "Percentage" but the values are fractions (Senegal agriculture is 0.056, which means 5.6 percent).
- *How we caught it:* Opened the raw file and read its header before cleaning it.
- *Fix:* `data/clean/gvc_sector.csv` labels these rows year 2015, notes that the web page says 2017, and converts the fractions to percent. Any chart using them should say "2015 (the source labels conflict)".
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.3-2. "UNCTAD-Eora data through 2018" overstates what is real data** (2026-11-07)

- *Section:* 5
- *What the AI said or produced:* `WORKFLOW.md` (the T0.5 note and task T1.3) describes the UNCTAD-Eora CSV as "data through 2018", plans to "State the 2018 end year as a limit on the site", and treats Eora as the "main or fallback" source.
- *What was actually true:* The worldmrio.com/unctadgvc page (saved as `data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html`) says results for 2016 and 2017 are "provisional beta" results and 2018 is "nowcasted based on the IMF World Economic Outlook". The World Bank's own Eora-based GVC series stops at 2015. OECD TiVA 2025 does cover Senegal, through 2022, so 2018 is not the real end year for Senegal. Eora's gross exports for Senegal are also only 44 to 68 percent of WDI exports of goods and services across 1990-2018 (Mali 13 to 28 percent, Ghana 27 to 48 percent), while TiVA's are 78 to 90 percent across 1995-2022 (`data/clean/gvc_export_crosscheck.csv`).
- *How we caught it:* Read the source page text, then cross-checked each source's export totals against WDI.
- *Fix:* The `data_status` column in `data/clean/gvc_country_year.csv` marks Eora 2016 and 2017 as provisional and 2018 as a nowcast. The T1.3 report recommends TiVA 2025 as the main source for Senegal and Côte d'Ivoire, with Eora kept for Ghana and Mali (with a warning) and for the 1990s.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.4.md`

**T1.4-1. Clean script read eight WIR tables as empty and a cross-check falsely passed** (2026-11-07)

- *Section:* 6
- *What the AI said or produced:* The first version of `scripts/t14_fdi/clean_fdi.py` looked for the header row of each World Investment Report annex table by searching for the word "economy". In tables 01 to 08 the title row also contains that word ("by region and economy", "by region/economy of seller"), so the script took the title as the header, found no years, and read those tables as empty. Its cross-check of WIR tables 01-04 against the UNCTADstat bulk file then printed "largest absolute difference 0.0000 USD millions", which looked like a perfect match but had compared zero rows. The M&A columns (tables 05-08) were silently missing from `data/clean/fdi_greenfield_ma.csv`.
- *What was actually true:* The tables hold data for about 230 economies. Once read correctly, 24,239 of 24,287 economy-years match UNCTADstat to 0.001 million USD, Senegal and every peer match, and Belgium differs by up to 203,537 million USD.
- *How we caught it:* Common sense during QA. A pivot of Senegal's greenfield and M&A rows showed only greenfield columns, which led back to the header bug and the empty cross-check.
- *Fix:* The header row must now also contain at least ten year values, and the cross-check stops with an error if fewer than 1,000 rows are compared and reports how many rows it compared. File: `scripts/t14_fdi/clean_fdi.py` (`read_wir`, `cross_checks`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.4-2. Clean script rounded every number to six significant digits** (2026-11-07)

- *Section:* 6
- *What the AI said or produced:* The first version of the clean script wrote numbers with the format `%.6g`. That rounds Senegal's 2021 inward FDI stock from 10,845.975 to 10,846 million USD, and it turns the 2025 world inward FDI stock of 57,614,258.138 million USD into "5.76143e+07", which loses the last digits and is hard to read.
- *What was actually true:* UNCTADstat gives these values to three decimals (thousands of dollars). Clean files should keep every digit of the source.
- *How we caught it:* The repaired WIR cross-check (entry above) showed tiny differences for Senegal (0.03 to 0.05 million USD) in years where WIR and UNCTADstat should be identical. They traced back to the rounding.
- *Fix:* Values are now written at full precision. IMF values, which arrive in dollars, are divided by one million and rounded to six decimals (one dollar). No value in any `data/clean/fdi_*.csv` file uses scientific notation.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.4-3. An IMF "access denied" error looked like a sign-in wall but was a typo** (2026-11-07)

- *Section:* 6
- *What the AI said or produced:* A request to the IMF International Investment Position dataset returned HTTP 403 with the message "insufficient_scope, the request requires higher privileges". The agent's first reading was that the IIP data needs a login, which under our rules would have meant reporting it as blocked and skipping it.
- *What was actually true:* The query had one dimension too many (six parts for a dataset with five). With the correct key the same dataset downloads with no key or sign-in. The IMF API answers 403 to malformed queries.
- *How we caught it:* Before reporting a sign-in wall, the agent checked the dataset's structure (5 dimensions) and retried with a correct key.
- *Fix:* IIP data downloaded (`data/raw/imf/imf_iip_di_positions.csv`). The quirk is written in `data/raw/imf/README_T1.4.md` so other agents do not give up on it.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.5.md`

**T1.5-1. Draft peers.json missed Guinea-Bissau's ECOWAS suspension** (2026-11-07)

- *Section:* 7 (and the peer switcher in the app)
- *What the AI said or produced:* The AI-drafted `config/peers.json` listed Guinea-Bissau as a plain ECOWAS member with no flag to check, while it flagged Guinea for a "suspension status" check.
- *What was actually true:* ECOWAS suspended Guinea-Bissau "from all ECOWAS decision-making bodies" on 27 Nov 2025 after the coup of 26 Nov 2025 (ECOWAS MSC communique, `data/raw/ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf`, para. 11). Guinea, the country that was flagged, had its suspension lifted and was fully reintegrated on 28 Jan 2026 (`data/raw/ecowas/Communique-on-Guinea_Lifting-of-Sanctions_ENG_Page_2.jpg`).
- *How we caught it:* Checked every country's ECOWAS status in ECOWAS communiques from 2024 to Oct 2026, not only the ones the draft flagged.
- *Fix:* `config/peers.json` now records the Guinea-Bissau suspension and the Guinea reintegration with sources. Details in `data/clean/policy_blocs.csv`.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.5-2. AGOA end date was stale in the first draft of the bloc table** (2026-11-07)

- *Section:* 7
- *What the AI said or produced:* T1.5's first build of `data/clean/policy_blocs.csv` said AGOA runs "through 31 Dec 2026" with 2027 eligibility "if reauthorized". It used the newest official document found at that point (USTR notice, 30 Jun 2026). Separately, T1.7's brief gives "32 countries eligible".
- *What was actually true:* Public Law 119-103 extended AGOA preferences "through December 31, 2028" (Federal Register notice 2026-19191, 18 Sep 2026, `data/raw/us_gov_agoa/federal_register_2026-19191.pdf`). USTR's 30 Jun 2026 notice lists 33 countries designated for 2026, not 32 (32 was the 2024 count, before Gabon was re-designated from 1 Jan 2026).
- *How we caught it:* T1.7's news-based note said AGOA went to 2028, which disagreed with the T1.5 draft. A dated Federal Register search for AGOA documents after 1 Jul 2026 found the September notice.
- *Fix:* AGOA rows and facts now cite the 2028 extension. `research/policy-sources.md` section 3 corrects the count to 33.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.5-3. OCR plus automated parsing shifted Gambia's export values** (2026-11-07)

- *Section:* 9 (case study data)
- *What the AI said or produced:* The first run of `scripts/t15_policy/clean_bceao.py` read BCEAO's export-destination table (an image in the PDF) and produced Gambia = 172.8 billion FCFA in 2023 and 4.1 in 2024. An earlier run had also merged a stray "44" into "44,156.1" for the Americas in 2024.
- *What was actually true:* The page image reads 112.8 (2023) and 106.8 (2024) for Gambia, and 156.1 for the Americas in 2024 (BCEAO, BOP 2024 Senegal, Tableau 3, PDF page 27).
- *How we caught it:* The script checks each value against its printed percentage share and every subtotal against its parts. The Americas error broke the continents-equal-total check. The Gambia error broke the value-to-share check, then the page image was read by eye.
- *Fix:* Look-ahead pairing in the parser, a one-digit thousands rule for that table, and a documented manual correction for Gambia 2023 (flagged `manual_correction` in `data/clean/policy_national_bceao.csv`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.6.md`

**T1.6-1. AI called 2020 "the weakest year since 2002", but 2011 was weaker** (2026-11-07)

- *Section:* 1 (profile timeline, event E11)
- *What the AI said or produced:* The first draft of the COVID-19 timeline note said real GDP growth fell to 1.3% in 2020, "the weakest year since 2002".
- *What was actually true:* WDI (NY.GDP.MKTP.KD.ZG, raw file `data/raw/wdi/T1.6/SEN_NY.GDP.MKTP.KD.ZG.json`, retrieved 2026-11-07) shows growth of 1.34% in 2020 and 1.33% in 2011. So 2011 was slightly weaker. The claim was wrong by a hair, but still wrong.
- *How we caught it:* Cross-check against the raw WDI file before writing the final event text. Both values are now in `data/clean/t16_profile_stats.csv` (stat ids `growth_2020`, `growth_2011`).
- *Fix:* Event E11 now says only "Real GDP growth falls to 1.3% in 2020 as the COVID-19 pandemic hits" (`scripts/t16_profile_data.py`, `data/clean/t16_timeline_events.csv`).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.6-2. AI draft added details that the sources did not say** (2026-11-07)

- *Section:* 1 (profile brief, `research/profile-brief.md`)
- *What the AI said or produced:* The first draft of the brief added small details that sounded right but were not in the cited sources: 1. Senegal's pre-2024 gas field was "onshore". 2. Senegal sits "on the edge of the Sahel". 3. The 2014 oil find was "the first" discovery. 4. The October 2024 World Bank outlook skipped Senegal "while the audit was under way". 5. The 2019 CFA franc reform would close "the account held at the French Treasury". 6. In the 1980s "Senegal's export prices fell".
- *What was actually true:* The sources say less. WTO Trade Policy Review 2017, para 4.38, names a gas producer but does not say onshore. The World Bank CPF FY20-24, para 5, says "the westernmost point of Africa and the Sahel". WTO 2017, para 4.39, gives a 2014 find of 473 million barrels without calling it the first. The October 2024 MPO simply has no Senegal page and gives no reason. The BCEAO chronology (2019 entry) says only "suppression du compte d'opérations". The World Bank Country Assistance Evaluation 2006, para 1.6, says the CFA zone's terms of trade deteriorated, which is not the same as export prices falling.
- *How we caught it:* Every claim in the brief was given a quote, and `scripts/t16_profile_data.py` checks each quote against the raw file. Writing the quotes forced a line-by-line comparison of the draft against the source text.
- *Fix:* All six phrases were reworded to match the sources. The quotes are in `data/clean/t16_brief_evidence.csv` (claims C55, C01, C53, C67, C71 and C39, in the order of the list above).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.7.md`

**T1.7-1. SOURCES.md files BIT data under the wrong UNCTAD site** (2026-11-07)

- *Section:* 7
- *What the AI said or produced:* `SOURCES.md` (an AI-drafted planning file) lists "BITs" as a use of "UNCTADstat | unctadstat.unctad.org".
- *What was actually true:* The BIT list for Senegal sits on UNCTAD's Investment Policy Hub (the IIA Navigator), https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal. The 2017 WTO Trade Policy Review takes its BIT count from that hub (WT/TPR/S/362, Annex 7 Senegal, footnote 16, saved as `data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf`). `WORKFLOW.md` task T1.5 already names the "IIA Navigator" correctly. T1.7 did not check whether UNCTADstat also carries BIT tables, so this is an imprecise pointer rather than a proven error.
- *How we caught it:* Cross-check against the WTO review's footnote while researching rubric row 7.5.
- *Fix:* Suggested, not made (shared file): add a row "UNCTAD IIA Navigator and ISDS Navigator | investmentpolicy.unctad.org | BITs, investment disputes" to the Approved table and drop "BITs" from the UNCTADstat row.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.7-2. Near miss: the agent's own background knowledge was out of date on the AfCFTA** (2026-11-07)

- *Section:* 7
- *What the AI said or produced:* While planning T1.7, the research agent expected from its training knowledge that the AfCFTA had not been notified to the WTO. It planned to cite only DESTA for the agreement. This was caught before anything was written.
- *What was actually true:* The WTO Regional Trade Agreements database shows the AfCFTA notified on 18 June 2025, under the Enabling Clause, type "FTA", coverage "Goods" (RTA ID 1086 in `data/raw/wto/t17_wto_rtais_AllRTAList_export_2026-11-07.xlsx`, downloaded 2026-11-07).
- *How we caught it:* Downloaded and read the WTO database before writing, instead of relying on memory.
- *Fix:* `research/policy-brief.md` cites the WTO record [W4] for the AfCFTA's type, dates and Senegal's party status.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.8.md`

**T1.8-1. BACI lag was overstated and the 2025 trade data gap does not exist** (2026-11-07)

- *Section:* 9 (case study), also 3 and 4
- *What the AI said or produced:* `BUILD-MAP.md`, Extra 2, says "BACI usually runs about two years behind, so the newest oil years may only exist in Comtrade or national data (ANSD, BCEAO). If the data is too new, the case study is framed as early evidence". The task prompt for T1.8 asked whether 2024 trade data captures oil exports at all.
- *What was actually true:* BACI HS02 V202601 covers 2002 to 2024 (CEPII download page, already noted in `WORKFLOW.md` T0.5). Senegal's own 2024 report to UN Comtrade shows 764 million dollars of crude oil exports (HS 2709), so the 2024 vintage already contains the first half-year of oil. UN Comtrade also already holds Senegal's full annual report for 2025 (89,025 records, data availability endpoint), with crude exports of 2.63 billion dollars and LNG of 209 million. Files: `data/raw/comtrade/t18_sen_data_availability.json`, `t18_sen_reporter_X_world_2024.json`, `t18_sen_reporter_X_world_2025.json`.
- *How we caught it:* T1.8 queried the Comtrade data-availability endpoint and the public preview API for 2024 and 2025 before writing the options brief.
- *Fix:* The case study plan uses BACI through 2024 and Comtrade (Senegal as reporter) for 2025. National data are still wanted for monthly detail, not for the annual export series. `research/case-study-options.md` section 3.3 records this.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

**T1.8-2. The first pull assumed WDI would carry Senegal's real effective exchange rate** (2026-11-07)

- *Section:* 9 (case study)
- *What the AI said or produced:* The T1.8 agent's first data-check script treated WDI indicator `PX.REX.REER` as the source for Senegal's real effective exchange rate.
- *What was actually true:* WDI has no Senegal values for `PX.REX.REER` at all (only Cote d'Ivoire, France, Ghana and Nigeria among the ten economies pulled). The series exists at the IMF: AFR Regional Economic Outlook code `EREER` (2010 = 100), 2004 to 2025, through the IMF DataMapper API. BCEAO also publishes WAEMU-wide REER tables in its monetary policy reports. Files: `data/raw/worldbank/wdi_PX.REX.REER_2000-2025.json`, `data/raw/imf/datamapper/imf_datamapper_EREER.json`.
- *How we caught it:* The pull printed "latest SEN year: None" for the WDI series. The agent then searched the IMF DataMapper indicator list.
- *Fix:* The REER chart for the case study is specified on the IMF series, with our own bilateral real rate against the euro area computed from WDI CPIs as a second line. Recorded in `research/case-study-options.md` section 3.3.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.9.md`

**T1.9-1. AI study notes for the unrecorded gravity class said no slides were posted** (2026-11-07)

- *Section:* gravity
- *What the AI said or produced:* The AI-built study PDF for the Oct 27 class (`study-pdfs/2026-10-27 - Geography, Size and the Gravity Equation (from slides).pdf` in the EC391 folder, built Oct 30) says "No lecture slides posted for this unit" and fills the gap with "standard magnitudes from the gravity literature" (for example a distance coefficient of about -1), labeled "not from lecture".
- *What was actually true:* Her gravity deck (`materials/Class Material- Lecture notes and readings/7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf`, 27 slides) has a Blackboard timestamp of Oct 27, 20:14 UTC (`course.json`), three days before the study PDF was built. The sync only downloaded it on Nov 2. Her own numbers differ from the generic ones: distance coefficients of -1.12 (2000) and -1.46 (2024) on slide 8, and Feyrer's Suez estimate of -0.46 on slide 27. The Quiz 2 Roadmap's warning that the PDF "was built before her gravity deck was posted" is also slightly off. It was built after the deck was posted but before the sync fetched it.
- *How we caught it:* Cross-check while building the "From class" links. We compared the study PDF with her actual deck and with the Blackboard timestamps in `course.json`.
- *Fix:* `config/class_links.json` cites her gravity deck and the Feyrer reading, never the AI study PDF. Any gravity benchmark quoted on the site should come from slides 8 and 27.
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**

### `reviews/ai-checks/T1.10.md`

**T1.10-1. The chart validator lets through dates the schema forbids** (2026-11-07)

- *Section:* app
- *What the AI said or produced:* `scripts/validate_charts.py` (written by AI during setup) tells chart authors "retrieved must be YYYY-MM-DD" and checks it with Python's `datetime.date.fromisoformat`.
- *What was actually true:* On Python 3.11 and newer, `fromisoformat` accepts other ISO 8601 forms too. Tested on Python 3.13.18: `"20261110"` and `"2026-W45-2"` both pass the validator, although `charts/SCHEMA.md` requires YYYY-MM-DD. A number instead of text (`20261110` without quotes) makes the script crash with a `TypeError` traceback instead of printing a clean FAIL line.
- *How we caught it:* The app-builder agent wrote a strict YYYY-MM-DD check for the website and tested the same dates against both checks.
- *Fix:* Proposed, not applied, because the validator is a shared project file. Add `re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(s["retrieved"]))` before `fromisoformat`, and catch `TypeError` as well as `ValueError`. Until then, a chart with such a date passes the build but the website shows a red error box in place of the chart, so the problem is visible, not silent.
- *Status on Nov 9 (orchestrator):* Fixed. `scripts/validate_charts.py` line 82 now requires a YYYY-MM-DD string (`isinstance(r, str) and re.fullmatch(...)`), and has since the first commit on the Mac (Nov 8).
- **Keep for AI-CHECKS.md (yes or no):**
- **Our take:**
