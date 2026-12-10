# Verify report: full recheck before freeze (T6.3, part T5.1)

Checker: independent number verifier (fresh session, own code under `reviews/wave6/scratch/r5_*.py`). Dates: 2026-12-09 to 2026-12-10 (three runs, resumed after usage limits).
Scope: every number on the site in `content/*.md`, `analysis/*/takeaways.md`, `charts/*.json` (data, ranks, takeaway, note) and page text in `app/src`.
Method: each check re-derives the value from `data/raw` (or, where noted, from a `data/clean` file whose raw source is in `data/MANIFEST.csv`) with code written for this check, not the project's scripts. 'Equal after rounding' is a match. One row below can cover a whole chart series (all its points).

**Summary: 1088 checks, 1079 match, 1 mismatch, 0 untraceable, 1 not re-derived, 7 flagged (wording, year or unit not stated).**

How to read the counts: one row is one check. A row can cover a whole chart series (every point), a whole table, a takeaway sentence with several numbers, or one page line. Every chart file (149), every page (`content/*.md`), every takeaways file and the app page code were covered.

## Result

- **1 mismatch.** Chart s4-rca-shift-hs4 (takeaway) and `content/s4.md` say "Of the 29 industries in the table, 8 rose by a quarter or more and 13 fell by a fifth or more". By the thresholds the sentence states, the counts are 10 and 16: 8 and 13 are the counts of the Rising and Falling labels, which leave out titanium and zirconium ores (rose from near 0) and the three lost advantages (fell). The live site shows the same sentence (checked 2026-12-10). Candidate entry in `reviews/ai-checks/T6.3-T5.1.md`.
- **0 untraceable.** Every number traces to `data/raw` (or, for BACI and the World Bank GVC tables, to the `data/clean` file built from a raw zip that is git-ignored or not on this Mac, with its URL and SHA-256 in `data/MANIFEST.csv`, as CLAUDE.md says).
- **Flags (wording, citation or footnote, not wrong numbers):** three charts cite a template URL with placeholders (s2-gini, s2-poverty-215, s2-poverty-300); s9-what-to-watch repeats IMF and World Bank ratios without the source-GDP footnote that decision G3.4 asks for on every section 9 chart; s7-agreements dates the CEAO treaty to 1973 (DESTA, as its date rule says) while the BCEAO chronology cited in the same row says 3 June 1972; four takeaway lines give a value without its year or unit (s4 rents and human capital, s4 apparel RCAs, s7 Cabo Verde tariff, s9 debt "near 128%").
- **Not re-derived:** the UNDP web cross-check of HDI 0.530 (the UNDP data page needs a browser). The value matches the saved UNDP file.

## Headline numbers against the original sites (checked 2026-12-10)

World Bank API (last updated 2026-11-11): population 18,931,966 (2025), GDP 37.0 billion US$ (2025), GDP per person at PPP 5,463 (2025), trade 71.1% of GDP (2025) and 68.2% (2024), poverty at $3.00 17.9% (2021), FDI net inflows 4,790.0 million (2023), 3,318.7 million (2024) and 36.6 million (2025). Each is identical to the raw file pulled on 2026-11-07, so there has been no revision since. IMF DataMapper: debt 79.5, 120.6, 136.1 and 127.7% of GDP (2019, 2023-2025) and current account -19.8, -11.5 and -1.2% (2023-2025), identical. Transparency International: CPI 46 out of 100, 65 of 182. World Bank WGI API: Voice and Accountability 60.67 and Government Effectiveness 57.47 (2025). All match the site.

## Rules checked across the site

- **Sources vs manifest:** 661 of 664 chart source entries match a manifest row on URL and retrieved date exactly. The other 3 are the template URLs above.
- **Ranks:** every rank was recomputed with my own universe and region list (World Bank economies, Sub-Saharan Africa from `data/clean/regions.csv` read with `keep_default_na=False`, 48 economies, aggregates never ranked, 1 = best in the direction each chart states). The stated N was reproduced every time, including the UNCTAD rank rule in section 6 (24 named centres plus population under 1 million, 48 of 192 economies removed in 2024) and the IMF files in section 9 (IMF codes UVK and WBG matched to XKX and PSE).
- **G1.3:** 17 charts are in % of GDP. 14 divide by WDI GDP (section 6 FDI shares recomputed here on WDI GDP). The 3 section 9 charts that use the IMF's, World Bank's or BCEAO's own GDP footnote it, as D2 and G3.4 allow (s9-what-to-watch is the one gap, flagged).
- **G1.4:** the 5 section 6 FDI flow and stock charts with a 2025 point call it preliminary and draw it lighter.
- **Build:** `app/dist/data/charts` and `app/dist/data/content` are byte-identical to `charts/` and `content/`.

## The checker's own errors, caught before reporting

My first passes produced false mismatches that turned out to be my own code: a too-narrow country crosswalk (DR Congo, Sao Tome, North Korea and Bahamas names in the WIR tables), string vs integer year keys, a double unit conversion (BACI values are thousand US$), search patterns that were too narrow (French wording, sentence breaks) or too broad ("EBA" matched "Lebanese"), and four problems in my parser of the 45 ANSD monthly bulletins: the oil lines change labels over time ("PRODUITS PETROLIERS", "GAZ LIQUEFIES NATURELS"), my line grouping split one printed row into two, and I first ordered postings by bulletin month. ANSD uploaded the January 2026 bulletin in June 2026, after the February and March ones, so "most recently posted" must follow the upload month (the `files/YYYY-MM/` folder in each bulletin's manifest URL). With that rule the site's December 2025 total (the June 2026 posting) and its 28.3% crude and LNG share reproduce. Each was fixed in the checker and the value re-derived, never by trusting the site. They are listed in `reviews/wave6/T6.3-T5.1.md`.

## Only Cayden can do

1. Decide the fix for the s4 sentence (say "8 are labelled Rising and 13 Falling", or change the counts to 10 and 16) and add "Our take" to the candidate entries.
2. Open https://hdr.undp.org/data-center/specific-country-data#/countries/SEN in a browser to confirm HDI 0.530 (2023), the one headline the checker could not read on the live site.
3. Decide whether the flags are worth a fix before the freeze.


## Mismatches, untraceable and flagged numbers

| # | Status | Where | Shown | Re-derived | Raw file | Note |
|---|---|---|---|---|---|---|
| 1 | mismatch | s4-rca-shift-hs4 takeaway / 'Of the 29 industries in the table, 8 rose by a quarter or more and 13 fell by a fifth or more' | 8 and 13 | labels: Rising 8, New advantage 2, Falling 13, Advantage lost 3, Stable 3. By the stated thresholds 10 rose by a quarter or more (['2809', '2614', '2615', '1202', '2510', '0801', '1604', '7214', '2710', '2709']) and 16 fell by a fifth or more (['2104', '1508', '0303', '2523', '7215', '0302', '2402', '0306', '1901', '1006', '7204', '0304', '0402', '8901', '2401', '2403']) | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | The 8 and 13 count only the rows labelled Rising and Falling. The 2 new advantages also rose by far more than a quarter and the 3 lost advantages fell by more than a fifth. |
| 2 | flag | s7-agreements / CEAO signed 1973 (DESTA year, per the note's date rule) | 1973 | DESTA year 1973; BCEAO chronology (cited in the same row) dates the CEAO treaty signature to 3 June 1972, in force January 1974 (PDF p.50) | desta_list_of_treaties_02_03.csv + BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | Traces to DESTA as the note's rule says, but the row's own BCEAO source gives a different signing year. Low stakes (historical row); a footnote or 'DESTA' label would remove the ambiguity |
| 3 | flag | G3.4 (D2 widened) / s9-what-to-watch shows IMF and World Bank % of GDP readings; G3.4 asks for the source-GDP footnote on every section 9 chart | 4 rows with % of GDP | note states the GDP basis: False (only the BCEAO primary-income ratio says its GDP: 'divided by BCEAO's nominal GDP') | charts/s9-what-to-watch.json | Wording/rule gap, not a wrong number: the debt (127.7%), current account (-1.2%, -5.5%) and revenue (20.3%) readings are IMF/World Bank ratios on their own GDP, as their source charts footnote |
| 4 | flag | s2-gini, s2-poverty-215, s2-poverty-300 / footnote source URL | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json (2026-11-07) | template URL with placeholders, matches the manifest row text but is not a working link | data/MANIFEST.csv | A reader who clicks it gets an error. Cite the WDI footnote API root or one real example URL. |
| 5 | flag | analysis/s4/takeaways.md L16 (4.3 supporting numbers) / 'World rents 3.1%, Sub-Saharan Africa 10.0%, Ghana 13.3%, Mali 18.4%' and 'human capital (PWT hc 1.72) ranks 134 of 144' | no year, no 'of GDP' | values equal to s4-resource-rents (2021, % of GDP) and s4-endowments-table (hc 2023), both re-derived in block s4 | WDI NY.GDP.TOTL.RT.ZS, PWT 11.0 | year (2021, 2023) and unit (% of GDP) missing in that line; the charts state them |
| 6 | flag | analysis/s4/takeaways.md L17 (4.4) / 'apparel and footwear are 0.3% of Senegal's exports, with chapter RCAs of 0.06, 0.06 and 0.19 ... manufacturing as a whole at 0.23'; 'Peers' manufacturing RCA: Côte d'Ivoire 0.33, Ghana 0.10, Mali 0.12' | no year in those sentences | 2023 values (s4-rca-broad-groups, re-derived in block s4); the next sentence says '2023 RCA' | BACI clean | minor: add 'in 2023' |
| 7 | flag | analysis/s7/takeaways.md L28 / 'Cabo Verde is the only West African profile off the common tariff (11.9%)' | no year | 11.9% is Cabo Verde's 2024 tariff year (s7-bloc-members shows '11.9 (2024)') | WTO tariff profiles | minor: add '(2024)' |
| 8 | flag | analysis/s9/takeaways.md L51 + s9-what-to-watch takeaway / 'debt near 128% of GDP' | no year | IMF WEO 2025 value 127.7 (block s9) | IMF DataMapper GGXWDG_NGDP | minor: the year (2025) and source (IMF) are in the table row, not the sentence |
| 9 | not re-derived | home, s1-hdi-trend / HDI 0.530 (2023) | 0.530 | UNDP data center page renders by script, so not readable by the checker; matched against the saved UNDP file in block s1 | https://hdr.undp.org/data-center/specific-country-data#/countries/SEN | web cross-check not possible from this session; Cayden can open the link |

## Full table


### home

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| home.md L5 | 18.9, 31 | all found in cited charts s1-facts-table, s9-timeline | charts cited on the line (each re-derived in its section block) | match | Senegal is a lower middle income republic of 18.9 million people (2025) on the Atlantic, at the westernmost point of Africa. It shares the CFA franc, fixed to t |
| home.md L13 | 196,710, 2 | all found in cited charts s1-facts-table | charts cited on the line (each re-derived in its section block) | match | / Area / 196,710 km2 (2024) / World Bank WDI (s1-facts-table) / |
| home.md L14 | 18.9, 22, 48, 68, 217 | all found in cited charts s1-facts-table | charts cited on the line (each re-derived in its section block) | match | / Population / 18.9 million in 2025. It ranks 22 of 48 in Sub-Saharan Africa and 68 of 217 worldwide (1 = largest) / World Bank WDI (s1-facts-table) / |
| home.md L18 | 655.957 | all found in cited charts s1-facts-table | charts cited on the line (each re-derived in its section block) | match | / Currency / The CFA franc, fixed at 655.957 francs per euro since 1 January 1999. The regional central bank, the BCEAO, sets monetary and exchange rate policy  |
| home.md L19 | 8 | all found in cited charts s1-facts-table | charts cited on the line (each re-derived in its section block) | match | / Trade blocs / WAEMU, a customs union and monetary union of 8 countries, and ECOWAS / WTO, BCEAO (s1-facts-table) / |
| home.md L27 | 37 | all found in cited charts s1-income-timeline | charts cited on the line (each re-derived in its section block) | match | / Income since independence / Real income per person in 2025 was only 37% above its 1960 level. It fell to a low in 1994, the year the CFA franc was devalued, a |
| home.md L28 | 37.0, 109, 200, 14, 46 | all found in cited charts s2-gdp-levels, s2-gdp-peers | charts cited on the line (each re-derived in its section block) | match | / GDP / 37.0 billion US dollars in 2025. By size it ranks 109 of 200 worldwide and 14 of 46 in Sub-Saharan Africa (2024, 1 = largest) / World Bank WDI (s2-gdp-l |
| home.md L29 | 1,955, 5,463, 160, 195, 20, 46 | all found in cited charts s2-gdp-per-capita-usd, s2-gdp-per-capita-ppp | charts cited on the line (each re-derived in its section block) | match | / GDP per person / 1,955 US dollars in 2025, or 5,463 international dollars at purchasing power parity (PPP). At PPP it ranks 160 of 195 worldwide and 20 of 46  |
| home.md L30 | 4.4, 3.5, 45, 183, 17, 46, 1.7 | all found in cited charts s2-real-growth | charts cited on the line (each re-derived in its section block) | match | / Real GDP growth / 4.4% a year from 2005 to 2025, against 3.5% for Sub-Saharan Africa. It ranks 45 of 183 worldwide and 17 of 46 in the region (1 = fastest). P |
| home.md L31 | 0.530, 0.568, 169, 193, 27, 48 | all found in cited charts s1-hdi-trend, s1-human-development-table | charts cited on the line (each re-derived in its section block) | match | / Human development / A Human Development Index of 0.530 in 2023, below the Sub-Saharan average of 0.568. It ranks 169 of 193 worldwide and 27 of 48 in the regi |
| home.md L32 | 3.00, 17.9, 46.2, 114, 151, 11, 44 | all found in cited charts s2-poverty-300 | charts cited on the line (each re-derived in its section block) | match | / Poverty at $3.00 a day (2021 PPP), the World Bank's current line / 17.9% of people in 2021, against 46.2% for Sub-Saharan Africa that year. It ranks 114 of 15 |
| home.md L33 | 2.15, 9.9, 36.7, 102, 140, 7, 40 | all found in cited charts s2-poverty-215 | charts cited on the line (each re-derived in its section block) | match | / Poverty at $2.15 a day (2017 PPP), the line in the course guidelines / 9.9% of people in 2021, against 36.7% for Sub-Saharan Africa in 2019. It ranks 102 of 1 |
| home.md L34 | 36.2, 38.4, 90, 151, 14, 44 | all found in cited charts s2-gini | charts cited on the line (each re-derived in its section block) | match | / Inequality / A Gini index of 36.2 in 2021, below the Sub-Saharan median of 38.4. It ranks 90 of 151 worldwide and 14 of 44 in the region (1 = most equal). The |
| home.md L35 | 71.1, 107, 172, 18, 42 | all found in cited charts s3-openness | charts cited on the line (each re-derived in its section block) | match | / Trade openness / Exports plus imports were 71.1% of GDP in 2025. It ranks 107 of 172 worldwide and 18 of 42 in Sub-Saharan Africa (2024, 1 = most open) / Worl |
| home.md L36 | 17.3, 8.5 | all found in cited charts s3-goods-balance, s3-services-balance | charts cited on the line (each re-derived in its section block) | match | / Trade balance / A deficit in goods and in services in every year from 2003 to 2023. In 2023 the goods deficit was 17.3% of GDP and the services deficit 8.5% / |
| home.md L37 | 17.2, 13.5, 12.0, 19.2, 15.0, 9.9 | all found in cited charts s3-top-exports, s3-export-partners | charts cited on the line (each re-derived in its section block) | match | / Main exports and buyers / In 2024 refined petroleum was 17.2% of goods exports, crude oil 13.5% and gold 12.0%. Mali bought 19.2%, China 15.0% and India 9.9%  |
| home.md L38 | 12.0, 95, 132, 10, 36 | all found in cited charts s7-tariff-ranks | charts cited on the line (each re-derived in its section block) | match | / Average import tariff / 12.0% in 2025. This is the ECOWAS common external tariff, so Senegal does not set it on its own. It ranks 95 of 132 worldwide and 10 o |
| home.md L39 | 11, 31 | all found in cited charts s9-timeline | charts cited on the line (each re-derived in its section block) | match | / Oil and gas / First oil from the offshore Sangomar field on 11 June 2024. The first gas well at Grand Tortue Ahmeyim opened on 31 December 2024. Senegal's sta |
| home.md L41 | 3.00, 2.15 | all found in cited charts s2-poverty-300, s2-poverty-215 | charts cited on the line (each re-derived in its section block) | match | The two poverty rows use different lines and price years, so each rate is compared only with the Sub-Saharan rate on the same line. The $3.00 line comes first b |
| home.md L45 | 27, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars | charts cited on the line (each re-derived in its section block) | match | Ranks count the economies each index covers, with 1 = best. WGI is the World Bank's Worldwide Governance Indicators. B-READY is the World Bank's current busines |
| home.md L49 | 60.7, 100, 95, 208, 9, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Voice and Accountability (2025) / 60.7 out of 100 / 95 of 208 / 9 of 48 / Accountability makes policy predictable for investors / |
| home.md L50 | 62.7, 100, 137, 215, 16, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Political Stability (2025) / 62.7 out of 100 / 137 of 215 / 16 of 48 / Political risk raises the return oil and gas projects need / |
| home.md L51 | 57.5, 100, 89, 213, 6, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Government Effectiveness (2025) / 57.5 out of 100 / 89 of 213 / 6 of 48 / Good customs and permits cut fixed costs to export or invest / |
| home.md L52 | 51.0, 100, 124, 213, 10, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Regulatory Quality (2025) / 51.0 out of 100 / 124 of 213 / 10 of 48 / Open entry and competition help investors and exporters / |
| home.md L53 | 55.5, 100, 119, 215, 10, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Rule of Law (2025) / 55.5 out of 100 / 119 of 215 / 10 of 48 / Contract enforcement shapes which industries can export / |
| home.md L54 | 51.1, 100, 88, 215, 6, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / WGI Control of Corruption (2025) / 51.1 out of 100 / 88 of 215 / 6 of 48 / Corruption works like a hidden tax on traders and investors / |
| home.md L55 | 46, 100, 65, 182, 6, 48 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / Corruption Perceptions Index (2025) / 46 out of 100 / 65 of 182 / 6 of 48 / Less corruption cuts the hidden cost of customs and permits / |
| home.md L56 | 67.4, 100, 48, 100, 5, 27 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / B-READY Regulatory Framework (2025) / 67.4 out of 100 / 48 of 100 / 5 of 27 / Clear rules lower the legal risk for new and foreign firms / |
| home.md L57 | 56.7, 100, 61, 100, 7, 27 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / B-READY Operational Efficiency (2025) / 56.7 out of 100 / 61 of 100 / 7 of 27 / Investors compare locations on the time and cost firms face / |
| home.md L58 | 44.0, 100, 70, 100, 10, 27 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / B-READY Public Services (2025) / 44.0 out of 100 / 70 of 100 / 10 of 27 / Weakest pillar: firms face more friction than rules suggest / |
| home.md L59 | 55.3, 100, 59, 100, 7, 27 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / B-READY International Trade topic (2025) / 55.3 out of 100 / 59 of 100 / 7 of 27 / Measures trade directly: rules, border services, time and cost / |
| home.md L60 | 2.25, 5, 141, 160, 28, 39 | all found in cited charts s2-index-ranks, s2-bready-pillars, s2-bready-topics, s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks | charts cited on the line (each re-derived in its section block) | match | / Logistics Performance Index (2018, the latest for Senegal) / 2.25 out of 5 / 141 of 160 / 28 of 39 / Slow, unpredictable shipping raises the cost of all trade |
| home.md L62 | 6, 48 | all found in cited charts s2-wgi-radar, s2-cpi-ranks, s2-lpi-ranks, s2-index-ranks | charts cited on the line (each re-derived in its section block) | match | Institutions are a regional strength. In 2025 Senegal scored above the Sub-Saharan average on all six WGI dimensions, and it ranked 6 of 48 in the region on Gov |
| home.md L70 | 13.0, 53.6, 40.6, 20.4, 43.2 | all found in cited charts s3-export-structure, s3-commodity-shift, s3-fuel-export-share | charts cited on the line (each re-derived in its section block) | match | Senegal's exports have moved toward commodities and away from manufacturing. Fuels, gold and other mining rose from 13.0% of goods exports in 2003 to 53.6% in 2 |
| home.md L72 | 14.9, 2.3, 2.2, 1.11, 0.23, 8, 208, 3, 48, 242, 6.6, 242 | all found in cited charts s4-rca-broad-groups, s4-chapter-detail, s4-top5-rca, s4-top5-rca-hs4 | charts cited on the line (each re-derived in its section block) | match | Revealed comparative advantage (RCA) tells the same story. It divides a product's share of Senegal's exports by its share of world exports, so a value above 1 m |
| home.md L74 | 4.5, 0.84, 145, 173, 21, 45, 0.06, 0.06, 0.19 | all found in cited charts s4-chapter-detail, s4-top5-rca, s4-abundance-ratios, s4-capital-per-worker, s4-rca-broad-groups, s4-rca-broad-groups | charts cited on the line (each re-derived in its section block) | match | Does this fit the Heckscher-Ohlin model? Partly. Counting natural resources as factors, Senegal exports what its coast, phosphate rock, farmland and now oil fie |
| home.md L80 | 10, 8.2, 10, 10.5, -1.17, -1.12, -1.46 | all found in cited charts gravity-coefficients, gravity-coefficients | charts cited on the line (each re-derived in its section block) | match | Senegal's exports follow the gravity equation. We tested it with Professor Ramondo's Problem Set 1 regression, an ordinary least squares (OLS) fit of Senegal's  |
| home.md L82 | 9.5, 4.9, 0.5, 33 | all found in cited charts gravity-coefficients, gravity-distance-scatter, gravity-partner-residuals | charts cited on the line (each re-derived in its section block) | match | Neighbours and blocs add a lot on top. A land neighbour buys about 9.5 times what its size, distance and bloc membership predict. A WAEMU partner, which also us |
| home.md L84 | -0.61 | all found in cited charts gravity-coefficients, gravity-coefficients | charts cited on the line (each re-derived in its section block) | match | Our headline is the OLS estimate, as in the problem set. A Poisson estimate (PPML) that keeps the partner-years with zero exports gives the same signs and simil |
| home.md L90 | 27.0, 42, 80, 8 | all found in cited charts s5-foreign-content-share, s5-rank-table | charts cited on the line (each re-derived in its section block) | match | On our main source, the OECD's Trade in Value Added data (TiVA), Senegal leans downstream. In 2022, 27.0% of the value of its gross exports was foreign: importe |
| home.md L92 | 28, 27.0, 18.5, 45.5, 54, 80, 4, 8, -0.15, 47, 80, 8, 8, 68.2 | all found in cited charts s5-participation-sen-civ, s5-rank-table, s5-forwardness-country, s5-sectors-foreign-content, s5-forwardness-sectors | charts cited on the line (each re-derived in its section block) | match | This backward participation has been larger than forward participation, Senegal's value used in other countries' exports, in all 28 years from 1995 to 2022. In  |
| home.md L94 | 80.2, 50.4 | all found in cited charts s5-sources-disagree, s5-value-added-vs-gross | charts cited on the line (each re-derived in its section block) | match | The sources disagree, so we do not call Senegal upstream. Data built on the Eora tables put forward participation above backward. We follow the OECD reading bec |
| home.md L100 | 1.6, 6.9, 1.9, 15.6, 10.3, 8, 144, 4, 40, 3, 145, 2, 41, 20, 192, 4, 45 | all found in cited charts s6-inflows-gdp, s6-rank-table, s6-rank-table | charts cited on the line (each re-derived in its section block) | match | Foreign direct investment (FDI) into Senegal averaged 1.6% of GDP a year in 2003 to 2014 and 6.9% in 2015 to 2024, against 1.9% for Sub-Saharan Africa over the  |
| home.md L102 | 88.2, 41.6, 37.8 | all found in cited charts s6-inflows-by-instrument, s6-fdi-motives | charts cited on the line (each re-derived in its section block) | match | Most of the money was loans from foreign parent companies to their Senegalese affiliates. These loans were more than half of inflows in every year since 2019 an |
| home.md L104 | 73.7, 0.10, 3.3 | all found in cited charts s6-debt-share-stock, s6-inflows-gdp, s6-inflows-usd | charts cited on the line (each re-derived in its section block) | match | Loans must be repaid, so inflows fall once projects start producing, as the BCEAO reports for 2024. Loans were 73.7% of the foreign stake at the end of 2024 (s6 |
| home.md L110 | 11, 0.4, 13.6, 28.5 | all found in cited charts s9-timeline, s9-export-mix | charts cited on the line (each re-derived in its section block) | match | No Dutch disease is visible yet, and the live risk is fiscal. Senegal's first oil came from the offshore Sangomar field on 11 June 2024 (s9-timeline). Crude oil |
| home.md L112 | 655.957, 1.0, 46, 194, 11, 47, 8.2, 25, 42, 4.2, 5.7 | all found in cited charts s9-timeline, s9-inflation-gap, s9-rer-under-peg, s9-export-mix | charts cited on the line (each re-derived in its section block) | match | Dutch disease is when a resource boom makes a country more expensive, usually through a stronger currency, and squeezes its other exports. Senegal's currency ca |
| home.md L114 | 128, 182, 191, 45, 46, 74.4, 111.0, 2.2, 6.2 | all found in cited charts s9-debt, s9-debt, s9-growth-split | charts cited on the line (each re-derived in its section block) | match | The risk that has already arrived is fiscal. Government debt was 128% of GDP in 2025 on the IMF's series, which ranks 182 of 191 worldwide and 45 of 46 in Sub-S |
| home.md L116 | 19, 28 | all found in cited charts s9-what-to-watch, s9-debt | charts cited on the line (each re-derived in its section block) | match | These are early results. The annual data hold 19 months of production and the monthly data 28 months, while Dutch disease takes years, so nothing here confirms  |

### s1

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s1-facts-table / area total and land 2024 | 196,710 and 192,530 km2 | 196,710 and 192,530 | wdi/T1.6/SEN_AG.SRF.TOTL.K2.json, SEN_AG.LND.TOTL.K2.json | match |  |
| s1-facts-table / population 2025, 1960, multiple | 18.9 m, 3.3 m, 5.7x | 18.932, 3.341, 5.667 | wdi/T1.6/SEN_SP.POP.TOTL.json | match |  |
| s1-facts-table note / WDI 2025 population | 18,931,966 | 18,931,966 (bulk 18,931,966) | wdi/T1.6 + wdi/SP.POP.TOTL bulk | match |  |
| s1-facts-table + home / population rank 2025 | 68 of 217, 22 of 48 | {"global": 68, "global_n": 217, "regional": 22, "regional_n": 48} | wdi/SP.POP.TOTL bulk | match |  |
| s1-facts-table / density 2024 | 96 per km2 of land | 96.1 | wdi/T1.6 SP.POP.TOTL, AG.LND.TOTL.K2 | match |  |
| s1-facts-table / urban share 2025 and 1960 | 55.8%, 22.6% | 55.77, 22.61 | wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-income-peers note / SEN values equal the T1.6 download | match exactly | 66 of 66 years equal | wdi bulk vs wdi/T1.6 json | match |  |
| s1-income-peers / Senegal | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Benin | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Burkina Faso | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Côte d'Ivoire | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Guinea-Bissau | all 56 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Mali | all 59 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Niger | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Togo | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Cabo Verde | all 46 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / The Gambia | all 60 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Ghana | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Guinea | all 56 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Liberia | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Nigeria | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Sierra Leone | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers / Sub-Saharan Africa | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-timeline / Senegal | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers takeaway / SEN % of SSA 1960 and 2025; SSA gain; SEN gain | 99%, 98%, 39%, 37% | 99.41, 97.97, 39.48, 37.47 | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers takeaway / CIV +67%, GHA +105%, MLI +82% since 1967 | 67, 105, 82 | 66.59, 105.36, 81.69 (MLI first year 1967) | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers note / late starts | {'GNB': 1970, 'MLI': 1967, 'CPV': 1980, 'GMB': 1966, 'GIN': 1970} | {'GNB': 1970, 'MLI': 1967, 'CPV': 1980, 'GMB': 1966, 'GIN': 1970} | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-peers note / of 9 West African economies with 1960 data, 6 gained more | 9, 6 | 9, 6 ['BEN', 'BFA', 'CIV', 'TGO', 'GHA', 'NGA'] | wdi/NY.GDP.PCAP.KD | match |  |
| s1-income-timeline / 1960 1,151; 2025 1,582; low 935 in 1994, 19% below; first above 2010; below in 2011, 2013; above since 2014 | 1151, 1582, 935 (1994), -19%, 2010, [2011, 2013], 2014 | 1151.0, 1582.3, 934.7 (1994), -18.79%, 2010, [2011, 2013], 2014 | wdi/NY.GDP.PCAP.KD | match |  |
| home + s1-income-timeline / income 2025 37% above 1960 | 37% | 37.47 | wdi/NY.GDP.PCAP.KD | match |  |
| s1-growth-decomposition / Real GDP | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD x SP.POP.TOTL | match |  |
| s1-growth-decomposition / Population | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD x SP.POP.TOTL | match |  |
| s1-growth-decomposition / Real GDP per person | all 66 points | equal after rounding | wdi/NY.GDP.PCAP.KD x SP.POP.TOTL | match |  |
| s1-growth-decomposition / 7.8x GDP, 5.7x pop, 3.2%, 2.7%, 0.5% a year, compounding check 7.79 vs 7.79 | 7.8, 5.7, 3.2, 2.7, 0.5, 7.79/7.79 | 7.790, 5.667, 3.209, 2.705, 0.491, 7.790 | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL, NY.GDP.MKTP.KD.ZG | match |  |
| s1-phases-table / 1. Independence and the groundnut economy (1960 to 1979) | [2.1, 2.9, -0.7, 998.0, -13.3] | [2.1, 2.9, -0.7, 998, -13.3] | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s1-phases-table / 2. Crisis and structural adjustment (1980 to 1993) | [2.5, 2.8, -0.3, 961.0, -3.7] | [2.5, 2.8, -0.3, 961, -3.7] | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s1-phases-table / 3. Devaluation, recovery and debt relief (1994 to 2013) | [3.4, 2.5, 0.9, 1147.0, 19.5] | [3.4, 2.5, 0.9, 1147, 19.5] | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s1-phases-table / 4. Plan Senegal Emergent (2014 to 2023) | [5.3, 2.8, 2.4, 1459.0, 27.2] | [5.3, 2.8, 2.4, 1459, 27.2] | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s1-phases-table / 5. Oil, gas and a debt reckoning (2024 to 2025) | [6.6, 2.3, 4.1, 1582.0, 8.5] | [6.6, 2.3, 4.1, 1582, 8.5] | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s1-timeline-events / income and vs-1960 for 11 events | 11 rows | all equal | wdi/NY.GDP.PCAP.KD | match |  |
| s1-timeline-events / external debt 35% of GNI (2005) to 17% (2006) | 35, 17 | 35.36, 16.64 | wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s1-timeline-events / growth 1.3% in 2020 | 1.3 | 1.342 | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s1-hdi-trend / Senegal | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Benin | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Burkina Faso | all 19 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Côte d'Ivoire | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Guinea-Bissau | all 19 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Mali | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Niger | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Togo | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Cabo Verde | all 24 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / The Gambia | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Ghana | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Guinea | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Liberia | all 25 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Nigeria | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Sierra Leone | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / Sub-Saharan Africa (UNDP) | all 34 points | equal after rounding | undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / HDI 0.530 vs SSA 0.568, 169 of 193, 27 of 48, ranks equal UNDP's for all 193 | 0.530, 0.568, 169/193, 27/48, 0 diffs | 0.530, 0.568, (169, 193), (27, 48), 0 diffs | undp_hdr | match |  |
| s1-hdi-trend note / change 1990-2023 SEN +0.153, SSA +0.163 | 0.153, 0.163 | 0.1530, 0.1630 | undp_hdr | match |  |
| s1-human-development-table / Expected years of schooling (2023) | [9.1, 10.3, -1.2, "177 of 195", "34 of 48"] | [9.1, 10.3, -1.2, "177 of 195", "34 of 48"] | undp_hdr | match |  |
| s1-human-development-table / Mean years of schooling (2023) | [2.9, 6.2, -3.2, "185 of 193", "41 of 48"] | [2.9, 6.2, -3.2, "185 of 193", "41 of 48"] | undp_hdr | match |  |
| s1-human-development-table / GNI per person, 2021 PPP dollars (2023) | [4202, 4352, -150, "157 of 193", "19 of 48"] | [4202.0, 4352.0, -150.0, "157 of 193", "19 of 48"] | undp_hdr | match |  |
| s1-human-development-table / GNI rank minus HDI rank | -12 | -12 | undp_hdr | match |  |
| s1-human-development-table note / UNDP LE 2023 68.7, 138 of 195, 6 of 48 | 68.7, 138/195, 6/48 | 68.68, (138, 195), (6, 48) | undp_hdr | match |  |
| s1-human-development-table / Life expectancy at birth, years (2024) | [68.9, 62.8, 6.1, "161 of 217", "6 of 48"] | [68.9, 62.8, 6.1, "161 of 217", "6 of 48"] | wdi/SP.DYN.LE00.IN | match | rank universe: latest value in the 5 years up to the year shown |
| s1-human-development-table / Adult literacy rate, % of people 15 and older (2023) | [50.4, 68.4, -18.1, "101 of 108", "29 of 35"] | [50.4, 68.4, -18.1, "101 of 108", "29 of 35"] | wdi/SE.ADT.LITR.ZS | match | rank universe: latest value in the 5 years up to the year shown |
| s1-human-development-table / Gross enrollment, primary school, % (2024) | [85.3, 97.1, -11.8, "173 of 191", "34 of 41"] | [85.3, 97.1, -11.8, "173 of 191", "34 of 41"] | wdi/SE.PRM.ENRR | match | rank universe: latest value in the 5 years up to the year shown |
| s1-human-development-table / Gross enrollment, secondary school, % (2023) | [44.1, 45.7, -1.6, "160 of 175", "21 of 34"] | [44.1, 45.7, -1.6, "160 of 175", "21 of 34"] | wdi/SE.SEC.ENRR | match | rank universe: latest value in the 5 years up to the year shown |
| s1-human-development-table / Gross enrollment, tertiary education, % (2021) | [14.7, 9.3, 5.4, "129 of 153", "11 of 27"] | [14.7, 9.3, 5.4, "129 of 153", "11 of 27"] | wdi/SE.TER.ENRR | match | rank universe: latest value in the 5 years up to the year shown |
| s1-human-development-table / HDI row | [0.53, 0.568, -0.038, "169 of 193", "27 of 48"] | [0.53, 0.568, -0.038, [169, 193], [27, 48]] | undp_hdr | match |  |
| s1-life-expectancy / Senegal | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Benin | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Burkina Faso | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Côte d'Ivoire | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Guinea-Bissau | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Mali | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Niger | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Togo | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Cabo Verde | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / The Gambia | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Ghana | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Guinea | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Liberia | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Nigeria | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Sierra Leone | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / Sub-Saharan Africa | all 25 points | equal after rounding | wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy / gaps 6.0 (2000), 6.1 (2024); rank 161 of 217, 6 of 48 among 2024 values | 6.0, 6.1, 161/217, 6/48 | 5.97, 6.12, {'global': 161, 'global_n': 217, 'regional': 6, 'regional_n': 48} | wdi/SP.DYN.LE00.IN | match |  |
| s1-literacy / Senegal | all 11 points | equal after rounding | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy / Côte d'Ivoire | all 5 points | equal after rounding | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy / Ghana | all 5 points | equal after rounding | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy / Mali | all 7 points | equal after rounding | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy / Sub-Saharan Africa | all 25 points | equal after rounding | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy note / 11 values 2002-2023, 51.8 (2011) to 43.5 (2013), 108 and 35 economies, 16 high-income, 101 of 108, 29 of 35 | 11, 2002-2023, 51.8, 43.5, 108, 35, 16, 101/108, 29/35 | 11, 2002-2023, 51.81, 43.53, 108, 35, 16, 101/108, 29/35 | wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy takeaway / 50% vs 68%, gap 18 points (2023) | 50, 68, 18 | 50.36, 68.44 | wdi/SE.ADT.LITR.ZS | match |  |
| s1-enrollment / all bars (latest year in 5 up to the level's year) | 15 bars | all equal | wdi/SE.PRM.ENRR, SE.SEC.ENRR, SE.TER.ENRR | match |  |
| s1-enrollment note / exceptions GHA secondary 2022, MLI primary 2023, MLI tertiary none | GHA sec 2022, MLI prim 2023, MLI tert none | {"GHA Secondary": 2022, "MLI Primary": 2023, "MLI Tertiary": null} | wdi | match |  |
| s1-enrollment / year compared = latest year with both SEN and SSF | 2024, 2023, 2021 | {"Primary": 2024, "Secondary": 2023, "Tertiary": 2021} | wdi | match |  |
| s1-enrollment note / SEN gaps: primary 2016-2018; secondary 2003, 2007, 2009, 2016-2018 | as stated | {"Primary": [2016, 2017, 2018], "Secondary": [2003, 2007, 2009, 2016, 2017, 2018]} | wdi | match | checked from 2000 on |
| s1-facts-table, s1.md, home / nearly a quarter in Dakar region, 0.3% of territory; WB page 18,032,473 people; president Faye | as shown | 'population of 18,032,473 people, nearly a quarter of whom live in the Dakar region (which accounts for only 0.3% of the country's territory)'; 'President Bassirou Diomaye Diakhar Faye' | data/raw/worldbank/T1.6/wb_senegal_country_overview.html | match | quote found in saved source |
| s1-facts-table, s1.md / 700 km coastline, EEZ 180,000 km2 | 700 km, 180,000 km2 | 'Senegal has 700 kilometres of coastline and its exclusive economic zone (EEZ) covers 180,000 km2' | data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc | match | quote found in saved source |
| s1-facts-table, s1.md, home / 655.957 francs per euro since 1 January 1999 | 655.957, 1 Jan 1999 | 'Arrimage du FCFA a l'euro 1er janvier 1999 655,957 FCFA = 1 euro' | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | quote found in saved source |
| s1-facts-table, s1.md, home / WTO member since 1 Jan 1995, GATT since 27 Sep 1963 | 1 Jan 1995, 27 Sep 1963 | 'WTO member since 1 January 1995 and a member of GATT since 27 September 1963' | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | quote found in saved source |
| s1-facts-table, s1.md, home / constitution of January 2001, PM-led government; WTO area 196,712 km2 | Jan 2001, 196,712 | 'Constitution ... adopted in January 2001' (p.12); 'area of 196,712 km 2' (p.5) | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | quote found in saved source |
| s1-facts-table, s1.md / never a military coup, multi-party democracy since 1976 | 1976 | 'never experienced a military coup ... multi-party democracy in 1 976' (p.9, PDF spacing) | data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf | match | quote found in saved source |
| s1-timeline-events, s1.md / 2014 oil find about 473 million barrels | 473 million barrels | 'In 2014, prospecting work revealed exploitable deposits with reserves estimated at 473 million barrels' (p.42) | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | quote found in saved source |
| s1-timeline-events, s1.md / audit: end-2023 debt 99.7% of GDP, 2023 deficit 12.3% of GDP | 99.7, 12.3 | 'end-2023 fiscal deficit at 12.3 percent and debt to GDP at 99.7 percent' (p.4) | data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf | match | quote found in saved source |
| s1-timeline-events, s1.md / WAEMU treaty 10 Jan 1994 in Dakar, CFA devalued 50% on 12 Jan 1994 | 10 and 12 Jan 1994, 50% | '10 janvier - Signature a Dakar du Traite instituant l'UEMOA. 12 janvier - ... Le franc CFA est devalue de 50%' (p.77) | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match | quote found in saved source |

### s1_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s1.md L62 / HDI 0.377 (1990), gap 0.028 (1990) to 0.038 (2023) | 0.377, 0.028, 0.038 | 0.377, 0.0280, 0.0380 | undp_hdr | match |  |
| s1.md L62 / SSA HDI rank 20 of 31 (1990), 27 of 40 (2000), 29 of 47 (2010), 27 of 48 (2023) | 20/31, 27/40, 29/47, 27/48 | {"1990": [20, 31], "2000": [27, 40], "2010": [29, 47], "2023": [27, 48]} | undp_hdr | match |  |
| s1.md L66 / income rank minus HDI rank: CIV -21, GHA -8, MLI -10 | -21, -8, -10 | {"CIV": -21, "GHA": -8, "MLI": -10} | undp_hdr | match |  |
| s1.md L68 / mean schooling 48% of region, expected 9.1 = 88% of 10.3 | 48%, 88% | 47.61, 88.37 (9.14 / 10.35) | undp_hdr | match |  |
| s1.md L76 / literacy CIV 50% (2021), GHA 76% (2021), Mali none in 2019-2023 | 50, 76, none | 50.0, 76.4899978637695, MLI years [1976, 1998, 2003, 2006, 2010, 2011, 2015, 2018, 2024] | wdi/SE.ADT.LITR.ZS | match |  |
| s1.md L84 + takeaways / secondary 50.5% (2015) to 44.5% (2019); primary 84.9% (2015) to 83.3% (2019) | 50.5, 44.5, 84.9, 83.3 | [50.54, 44.46, 84.9, 83.26] | wdi/SE.SEC.ENRR, SE.PRM.ENRR | match |  |
| s1 takeaways L32 / SSA tertiary ends 2021, Senegal to 2024 (15.3%) | 2021, 2024, 15.3 | 2021, 2024, 15.33 | wdi/SE.TER.ENRR | match |  |

### s2_macro

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s2-gdp-levels / GDP, current US$ | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-levels / GDP, PPP (current international $) | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.PP.CD | match |  |
| s2-gdp-levels takeaway / 2025 GDP bn | 37.0 | 37.0 | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-levels takeaway / 2025 PPP bn | 103.4 | 103.4 | wdi/NY.GDP.MKTP.PP.CD | match |  |
| s2-gdp-levels takeaway / 2025 vs 2005 multiple | 3.4 | 3.36 | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-levels takeaway / PPP over USD | 2.8 | 2.795 | wdi | match |  |
| s2-gdp-levels note / years USD GDP fell while real grew | 2009, 2010, 2012, 2015 | [2009, 2010, 2012, 2015]; CFA weaker in [2009, 2010, 2012, 2015] | wdi/NY.GDP.MKTP.CD, KD.ZG, PA.NUS.FCRF | match |  |
| s2-gdp-peers / Senegal | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Côte d'Ivoire | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Ghana | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Mali | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Benin | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Burkina Faso | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Guinea-Bissau | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Niger | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Togo | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Cabo Verde | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / The Gambia | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Guinea | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Liberia | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Nigeria | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers / Sierra Leone | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers takeaway / % of CIV | 37% | 37.09 | wdi | match |  |
| s2-gdp-peers takeaway / % of GHA | 32% | 32.4 | wdi | match |  |
| s2-gdp-peers takeaway / x Mali | 1.2 | 1.231 | wdi | match |  |
| s2-gdp-peers rank 2024 | 109/200, 14/46 | {"global": 109, "global_n": 200, "regional": 14, "regional_n": 46} | wdi/NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers note / N economies 2025 | 186 | 186 | wdi | match |  |
| s2-gdp-per-capita-ppp / Senegal | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Côte d'Ivoire | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Ghana | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Mali | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Benin | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Burkina Faso | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Guinea-Bissau | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Niger | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Togo | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Cabo Verde | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / The Gambia | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Guinea | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Liberia | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Nigeria | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Sierra Leone | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / Sub-Saharan Africa | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp / 2025 value | 5,463 | 5463 | wdi | match |  |
| s2-gdp-per-capita-ppp / % of SSA | 94% | 94.42 | wdi | match |  |
| s2-gdp-per-capita-ppp rank 2024 | 160/195, 20/46 | {"global": 160, "global_n": 195, "regional": 20, "regional_n": 46} | wdi/NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp note / N 2025 and missing richer | 185 in 2025; 9 of 10 missing richer | N25=185, missing=10, richer=9 | wdi | match |  |
| s2-macro-ranks / GDP PPP rank 2024 | 102/195, 14/46 | {"global": 102, "global_n": 195, "regional": 14, "regional_n": 46} | wdi/NY.GDP.MKTP.PP.CD | match |  |
| s2-gdp-per-capita-usd / Senegal | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Côte d'Ivoire | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Ghana | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Mali | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Benin | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Burkina Faso | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Guinea-Bissau | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Niger | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Togo | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Cabo Verde | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / The Gambia | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Guinea | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Liberia | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Nigeria | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Sierra Leone | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / Sub-Saharan Africa | all 21 points | equal after rounding | wdi/NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd / 2025 SEN and SSA | 1,955 vs 1,673 | 1954.7 vs 1673.1 | wdi | match |  |
| s2-gdp-per-capita-usd / above SSA every year since 2023 | 2023-2025 | [2023, 2024, 2025] | wdi | match |  |
| s2-gdp-per-capita-usd rank 2024 | 168/200, 20/46 | {"global": 168, "global_n": 200, "regional": 20, "regional_n": 46} | wdi/NY.GDP.PCAP.CD | match |  |
| s2-real-growth / Senegal | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Côte d'Ivoire | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Ghana | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Mali | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Benin | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Burkina Faso | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Guinea-Bissau | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Niger | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Togo | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Cabo Verde | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / The Gambia | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Guinea | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Liberia | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Nigeria | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Sierra Leone | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / Sub-Saharan Africa | all 21 points | equal after rounding | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-real-growth / CAGR 2005-2025 SEN, SSA | 4.4, 3.5 | 4.436, 3.536 | wdi/NY.GDP.MKTP.KD | match |  |
| s2-real-growth / CAGR 2005-15, 2015-25 | 3.5, 5.4 | 3.523, 5.358 | wdi/NY.GDP.MKTP.KD | match |  |
| s2-real-growth / per person CAGR, SSA per person, pop | 1.7, 0.8, about 2.6 | 1.747, 0.837, 2.643 | wdi/NY.GDP.PCAP.KD, SP.POP.TOTL | match |  |
| s2-real-growth rank CAGR 2005-2025 | 45/183, 17/46 | {"global": 45, "global_n": 183, "regional": 17, "regional_n": 46} | wdi/NY.GDP.MKTP.KD | match |  |
| s2-macro-ranks / per-capita growth rank | 89/183, 21/46 | {"global": 89, "global_n": 183, "regional": 21, "regional_n": 46} | wdi/NY.GDP.PCAP.KD | match |  |
| s2-macro-ranks / 2025 growth and rank | 6.7 (SSA 4.1), 20/186, 7/46 | 6.682 (4.139), {'global': 20, 'global_n': 186, 'regional': 7, 'regional_n': 46} | wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s2-macro-ranks / 2024 levels SEN and SSA (4 rows) | 32.2/1989.9, 94.3/7127.9, 1739/1543, 5097/5526 | {"GDP": [32.2, 1989.9], "PPP": [94.3, 7127.9], "PCUSD": [1738.7, 1542.7], "PCPPP": [5097.2, 5525.8]} | wdi | match |  |

### s2_poverty

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s2-poverty-300 / Senegal | all 5 points | equal after rounding | wdi/SI.POV.DDAY | match |  |
| s2-poverty-300 / Côte d'Ivoire | all 5 points | equal after rounding | wdi/SI.POV.DDAY | match |  |
| s2-poverty-300 / Ghana | all 3 points | equal after rounding | wdi/SI.POV.DDAY | match |  |
| s2-poverty-300 / Mali | all 5 points | equal after rounding | wdi/SI.POV.DDAY | match |  |
| s2-poverty-300 / Sub-Saharan Africa (World Bank regional estimate) | all 25 points | equal after rounding | wdi/SI.POV.DDAY | match |  |
| s2-poverty-300 rank (latest from 2015) | 114/151, 11/44 | {"global": 114, "global_n": 151, "regional": 11, "regional_n": 44} | wdi/SI.POV.DDAY | match | SEN year used 2021 |
| s2-poverty-300 / SEN 2011, 2018, 2021; SSA 2021 | 53.3, 19.1, 17.9; 46.2 | [53.3, 19.1, 17.9, 46.2] | wdi/SI.POV.DDAY | match |  |
| s2-poverty-215 / Senegal | all 5 points | equal after rounding | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / Côte d'Ivoire | all 5 points | equal after rounding | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / Ghana | all 3 points | equal after rounding | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / Mali | all 5 points | equal after rounding | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / Sub-Saharan Africa (World Bank regional estimate) | all 20 points | equal after rounding | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 rank (latest from 2015) | 102/140, 7/40 | {"global": 102, "global_n": 140, "regional": 7, "regional_n": 40} | wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / SSA latest year and value | 36.7 in 2019 | 36.7 in 2019 | wdi_archive | match |  |
| s2-poverty-215 / SEN 2011, 2018, 2021 | 41.0, 9.2, 9.9 | [41.0, 9.2, 9.9] | wdi_archive | match |  |
| s2-gini / Senegal | all 5 points | equal after rounding | wdi/SI.POV.GINI | match |  |
| s2-gini / Côte d'Ivoire | all 5 points | equal after rounding | wdi/SI.POV.GINI | match |  |
| s2-gini / Ghana | all 3 points | equal after rounding | wdi/SI.POV.GINI | match |  |
| s2-gini / Mali | all 5 points | equal after rounding | wdi/SI.POV.GINI | match |  |
| s2-gini rank (latest from 2015) | 90/151, 14/44 | {"global": 90, "global_n": 151, "regional": 14, "regional_n": 44} | wdi/SI.POV.GINI | match |  |
| s2-gini / SSA median of latest from 2015 | 38.4 (44 economies) | 38.35 (44) | wdi/SI.POV.GINI | match |  |
| s2-gini / SEN 2018, 2021 | 38.3, 36.2 | [38.3, 36.2] | wdi/SI.POV.GINI | match |  |

### s2_gov

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s2-bready-topics / Pillar 1: Regulatory Framework (2025) | [67.4, 60.4, 66.3, "48 of 100", "5 of 27", 68.5, 68.9, 66.0] | [67.4, 60.4, 66.3, "48 of 100", "5 of 27", 68.5, 68.9, 66.0] | wdi/IC.BRE.P1.RF | match |  |
| s2-bready-topics / Pillar 2: Public Services (2025) | [44.0, 38.9, 53.8, "70 of 100", "10 of 27", 46.9, 50.0, 35.4] | [44.0, 38.9, 53.8, "70 of 100", "10 of 27", 46.9, 50.0, 35.4] | wdi/IC.BRE.P2.PS | match |  |
| s2-bready-topics / Pillar 3: Operational Efficiency (2025) | [56.7, 51.7, 59.9, "61 of 100", "7 of 27", 47.9, 51.7, 47.5] | [56.7, 51.7, 59.9, "61 of 100", "7 of 27", 47.9, 51.7, 47.5] | wdi/IC.BRE.P3.OE | match |  |
| s2-bready-topics / Topic: Business Entry (2025) | [58.6, 60.9, 71.8, "77 of 100", "14 of 27", 69.7, 69.2, 41.5] | [58.6, 60.9, 71.8, "77 of 100", "14 of 27", 69.7, 69.2, 41.5] | wdi/IC.BRE.BE.OS | match |  |
| s2-bready-topics / Topic: Business Location (2025) | [49.1, 48.7, 59.6, "74 of 100", "11 of 27", 45.2, 58.7, 48.6] | [49.1, 48.7, 59.6, "74 of 100", "11 of 27", 45.2, 58.7, 48.6] | wdi/IC.BRE.BL.OS | match |  |
| s2-bready-topics / Topic: Utility Services (2025) | [64.3, 56.6, 70.5, "67 of 100", "8 of 27", 65.7, 65.2, 62.4] | [64.3, 56.6, 70.5, "67 of 100", "8 of 27", 65.7, 65.2, 62.4] | wdi/IC.BRE.US.OS | match |  |
| s2-bready-topics / Topic: Labor (2025) | [70.9, 61.5, 65.2, "22 of 100", "4 of 27", 70.8, 71.5, 57.0] | [70.9, 61.5, 65.2, "22 of 100", "4 of 27", 70.8, 71.5, 57.0] | wdi/IC.BRE.LB.OS | match |  |
| s2-bready-topics / Topic: Financial Services (2025) | [65.8, 58.5, 69.0, "69 of 100", "9 of 27", 56.2, 72.0, 60.1] | [65.8, 58.5, 69.0, "69 of 100", "9 of 27", 56.2, 72.0, 60.1] | wdi/IC.BRE.FS.OS | match |  |
| s2-bready-topics / Topic: International Trade (2025) | [55.3, 47.2, 59.0, "59 of 100", "7 of 27", 41.0, 53.5, 54.0] | [55.3, 47.2, 59.0, "59 of 100", "7 of 27", 41.0, 53.5, 54.0] | wdi/IC.BRE.IT.OS | match |  |
| s2-bready-topics / Topic: Taxation (2025) | [54.2, 48.3, 54.0, "54 of 100", "9 of 27", 52.0, 50.4, 54.1] | [54.2, 48.3, 54.0, "54 of 100", "9 of 27", 52.0, 50.4, 54.1] | wdi/IC.BRE.TX.OS | match |  |
| s2-bready-topics / Topic: Dispute Resolution (2025) | [45.6, 43.3, 52.6, "66 of 100", "8 of 27", 50.4, 47.9, 37.3] | [45.6, 43.3, 52.6, "66 of 100", "8 of 27", 50.4, 47.9, 37.3] | wdi/IC.BRE.DR.OS | match |  |
| s2-bready-topics / Topic: Market Competition (2025) | [43.9, 38.7, 50.0, "64 of 100", "7 of 27", 43.2, 34.3, 39.1] | [43.9, 38.7, 50.0, "64 of 100", "7 of 27", 43.2, 34.3, 39.1] | wdi/IC.BRE.MC.OS | match |  |
| s2-bready-topics / Topic: Business Insolvency (2025) | [52.9, 39.8, 48.2, "42 of 100", "6 of 27", 50.2, 45.9, 42.3] | [52.9, 39.8, 48.2, "42 of 100", "6 of 27", 50.2, 45.9, 42.3] | wdi/IC.BRE.BI.OS | match |  |
| s2-bready-topics / International Trade, pillar 1: regulations (2025) | [50.2, 50.3, 63.4, "79 of 100", "14 of 27", 48.7, 56.2, 67.8] | [50.2, 50.3, 63.4, "79 of 100", "14 of 27", 48.7, 56.2, 67.8] | wdi/IC.BRE.IT.P1 | match |  |
| s2-bready-topics / International Trade, pillar 2: public services (2025) | [56.7, 42.7, 54.0, "45 of 100", "5 of 27", 50.4, 64.7, 38.0] | [56.7, 42.7, 54.0, "45 of 100", "5 of 27", 50.4, 64.7, 38.0] | wdi/IC.BRE.IT.P2 | match |  |
| s2-bready-topics / International Trade, pillar 3: efficiency of importing and exporting (2025) | [59.0, 48.5, 59.6, "55 of 100", "9 of 27", 23.8, 39.5, 56.4] | [59.0, 48.5, 59.6, "55 of 100", "9 of 27", 23.8, 39.5, 56.4] | wdi/IC.BRE.IT.P3 | match |  |
| s2-bready-pillars / all bars | all points | checked against raw (mismatches listed separately if any) | wdi/IC.BRE.P* | match |  |
| s2-doing-business / Senegal | [59.3, "123 of 190", "16 of 48", 60.9, "142 of 190", "22 of 48"] | [59.3, "123 of 190", "16 of 48", 60.9, "142 of 190", "22 of 48"] | doing_business/*.json | match |  |
| s2-doing-business / Côte d'Ivoire | [60.7, "110 of 190", "11 of 48", 52.4, "163 of 190", "30 of 48"] | [60.7, "110 of 190", "11 of 48", 52.4, "163 of 190", "30 of 48"] | doing_business/*.json | match |  |
| s2-doing-business / Ghana | [60.0, "118 of 190", "13 of 48", 54.8, "158 of 190", "28 of 48"] | [60.0, "118 of 190", "13 of 48", 54.8, "158 of 190", "28 of 48"] | doing_business/*.json | match |  |
| s2-doing-business / Mali | [52.9, "148 of 190", "23 of 48", 73.3, "95 of 190", "7 of 48"] | [52.9, "148 of 190", "23 of 48", 73.3, "95 of 190", "7 of 48"] | doing_business/*.json | match |  |
| s2-doing-business / Mauritius (best in Sub-Saharan Africa) | [81.5, "13 of 190", "1 of 48", 81.0, "73 of 190", "4 of 48"] | [81.5, "13 of 190", "1 of 48", 81.0, "73 of 190", "4 of 48"] | doing_business/*.json | match |  |
| s2-doing-business / SSA average | ["51.8", "53.6"] | [51.8, 53.6, 48] | doing_business/*.json | match |  |
| s2-doing-business note / re-ranked scores equal official ranks | 0 differences | 0 | doing_business | match | ranks of the 190 ranked economies with scores |
| s2-wgi-ranks / Voice and Accountability | [0.16, 60.7, 44.4, "95 of 208", "9 of 48", "12 of 47", "18 of 48", "7 of 48", "35 of 48"] | [0.16, 60.7, 44.4, "95 of 208", "9 of 48", "12 of 47", "18 of 48", "7 of 48", "35 of 48"] | wgi/GOV_WGI_VA.EST,.SC | match |  |
| s2-wgi-ranks / Political Stability | [-0.17, 62.7, 54.2, "137 of 215", "16 of 48", "19 of 47", "29 of 48", "9 of 48", "48 of 48"] | [-0.17, 62.7, 54.2, "137 of 215", "16 of 48", "19 of 47", "29 of 48", "9 of 48", "48 of 48"] | wgi/GOV_WGI_PV.EST,.SC | match |  |
| s2-wgi-ranks / Government Effectiveness | [0.25, 57.5, 38.1, "89 of 213", "6 of 48", "10 of 47", "12 of 48", "7 of 48", "41 of 48"] | [0.25, 57.5, 38.1, "89 of 213", "6 of 48", "10 of 47", "12 of 48", "7 of 48", "41 of 48"] | wgi/GOV_WGI_GE.EST,.SC | match |  |
| s2-wgi-ranks / Regulatory Quality | [-0.26, 51.0, 43.2, "124 of 213", "10 of 48", "8 of 47", "8 of 48", "9 of 48", "30 of 48"] | [-0.26, 51.0, 43.2, "124 of 213", "10 of 48", "8 of 47", "8 of 48", "9 of 48", "30 of 48"] | wgi/GOV_WGI_RQ.EST,.SC | match |  |
| s2-wgi-ranks / Rule of Law | [-0.19, 55.5, 45.5, "119 of 215", "10 of 48", "7 of 47", "17 of 48", "8 of 48", "34 of 48"] | [-0.19, 55.5, 45.5, "119 of 215", "10 of 48", "7 of 47", "17 of 48", "8 of 48", "34 of 48"] | wgi/GOV_WGI_RL.EST,.SC | match |  |
| s2-wgi-ranks / Control of Corruption | [0.15, 51.1, 34.1, "88 of 215", "6 of 48", "8 of 47", "13 of 48", "9 of 48", "28 of 48"] | [0.15, 51.1, 34.1, "88 of 215", "6 of 48", "8 of 47", "13 of 48", "9 of 48", "28 of 48"] | wgi/GOV_WGI_CC.EST,.SC | match |  |
| s2-wgi-radar / all 96 values | 16 series x 6 axes | 0 differ | wgi/GOV_WGI_*.SC | match |  |
| s2-wgi-rule-of-law / Senegal | all 21 points | equal after rounding | wgi/GOV_WGI_RL.SC | match |  |
| s2-wgi-rule-of-law / Sub-Saharan Africa, unweighted average | all 21 points | equal after rounding | wgi/GOV_WGI_RL.SC | match |  |
| s2-wgi-rule-of-law / best regional rank year | 2005 (7 of 47) | [2005, [7, 47]] | wgi/GOV_WGI_RL.EST | match |  |
| s2-cpi-trend note / our ranks equal TI's published ranks | 0 differences | 0 differences over 2494 country-years | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2012 | [36, "33 to 39", 33, "94 of 176", "16 of 47", 9] | [36, "33 to 39", 33, "94 of 176", "16 of 47", 9, "TI rank 94", "TI CI 33.0-39.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2013 | [41, "39 to 43", 32, "77 of 177", "11 of 48", 9] | [41, "39 to 43", 32, "77 of 177", "11 of 48", 9, "TI rank 77", "TI CI 39.0-43.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2014 | [43, "39 to 47", 33, "69 of 175", "10 of 47", 8] | [43, "39 to 47", 33, "69 of 175", "10 of 47", 8, "TI rank 69", "TI CI 39.0-47.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2015 | [44, "40 to 48", 32, "61 of 168", "8 of 46", 8] | [44, "40 to 48", 32, "61 of 168", "8 of 46", 8, "TI rank 61", "TI CI 40.0-48.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2016 | [45, "40 to 49", 31, "64 of 176", "7 of 45", 8] | [45, "40 to 49", 31, "64 of 176", "7 of 45", 8, "TI rank 64", "TI CI 40.0-49.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2017 | [45, "41 to 49", 32, "66 of 180", "8 of 48", 9] | [45, "41 to 49", 32, "66 of 180", "8 of 48", 9, "TI rank 66", "TI CI 41.0-49.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2018 | [45, "41 to 49", 32, "67 of 180", "8 of 48", 9] | [45, "41 to 49", 32, "67 of 180", "8 of 48", 9, "TI rank 67", "TI CI 41.0-49.0"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2019 | [45, "42 to 48", 32, "66 of 180", "8 of 48", 9] | [45, "42 to 48", 32, "66 of 180", "8 of 48", 9, "TI rank 66", "TI CI 41.61644-48.38356"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2020 | [45, "43 to 47", 32, "67 of 180", "8 of 48", 9] | [45, "43 to 47", 32, "67 of 180", "8 of 48", 9, "TI rank 67", "TI CI 42.82047-47.17953"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2021 | [43, "41 to 45", 33, "73 of 180", "9 of 48", 9] | [43, "41 to 45", 33, "73 of 180", "9 of 48", 9, "TI rank 73", "TI CI 40.77586-45.22414"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2022 | [43, "41 to 45", 32, "72 of 180", "8 of 48", 9] | [43, "41 to 45", 32, "72 of 180", "8 of 48", 9, "TI rank 72", "TI CI 40.71161-45.28839"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2023 | [43, "41 to 45", 33, "70 of 180", "8 of 48", 9] | [43, "41 to 45", 33, "70 of 180", "8 of 48", 9, "TI rank 70", "TI CI 40.79152-45.20848"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2024 | [45, "43 to 47", 33, "69 of 180", "7 of 48", 9] | [45, "43 to 47", 33, "69 of 180", "7 of 48", 9, "TI rank 69", "TI CI 42.68452-47.31548"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-ranks / 2025 | [46, "44 to 48", 32, "65 of 182", "6 of 48", 9] | [46, "44 to 48", 32, "65 of 182", "6 of 48", 9, "TI rank 65", "TI CI 44.07494-47.92506"] | ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match |  |
| s2-cpi-trend / Sub-Saharan Africa, unweighted average | all 14 points | equal after rounding | ti_cpi | match |  |
| s2-cpi-trend / Senegal | all 14 points | equal after rounding | ti_cpi | match |  |
| s2-cpi-trend note / N range | 168 to 182 | 168 to 182 | ti_cpi | match |  |
| s2-cpi-trend note / 2025 90% CI | 44.1 to 47.9 | 44.07 to 47.93 | ti_cpi | match |  |
| s2-cpi-trend takeaway / 36 (2012) to 46 (2025), SSA 32, 65 of 182, 6 of 48 | 36, 46, 32, 65/182, 6/48 | 36.0, 46.0, 32.10, (65, 182), (6, 48) | ti_cpi | match |  |
| s2.md CPI peers 2025 / CIV | 43 (10 of 48) | 43 (10 of 48) | ti_cpi | match |  |
| s2.md CPI peers 2025 / GHA | 43 (10 of 48) | 43 (10 of 48) | ti_cpi | match |  |
| s2.md CPI peers 2025 / MLI | 28 (27 of 48) | 28 (27 of 48) | ti_cpi | match |  |
| s2.md CPI / 44 by 2015, between 43 and 46 since | 44; 43-46 | 44.0; 43.0-46.0 | ti_cpi | match |  |
| s2-lpi-ranks / Overall LPI | [2.25, 2.45, "141 of 160", "28 of 39", "2 of 39", "13 of 39", "10 of 39"] | [2.25, 2.45, "141 of 160", "28 of 39", "2 of 39", "13 of 39", "10 of 39", "official 141.0"] | lpi/LP.LPI.OVRL.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / Customs | [2.17, 2.27, "130 of 160", "23 of 39", "2 of 39", "11 of 39", "24 of 39"] | [2.17, 2.27, "130 of 160", "23 of 39", "2 of 39", "11 of 39", "24 of 39", "official 130.0"] | lpi/LP.LPI.CUST.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / Infrastructure | [2.22, 2.2, "118 of 160", "18 of 39", "2 of 39", "9 of 39", "14 of 39"] | [2.22, 2.2, "118 of 160", "18 of 39", "2 of 39", "9 of 39", "14 of 39", "official 118.0"] | lpi/LP.LPI.INFR.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / International shipments | [2.36, 2.52, "128 of 160", "25 of 39", "3 of 39", "18 of 39", "12 of 39"] | [2.36, 2.52, "128 of 160", "25 of 39", "3 of 39", "18 of 39", "12 of 39", "official 128.0"] | lpi/LP.LPI.ITRN.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / Logistics competence | [2.11, 2.39, "149 of 160", "32 of 39", "1 of 39", "10 of 39", "17 of 39"] | [2.11, 2.39, "149 of 160", "32 of 39", "1 of 39", "10 of 39", "17 of 39", "official 149.0"] | lpi/LP.LPI.LOGS.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / Tracking and tracing | [2.11, 2.5, "150 of 160", "33 of 39", "2 of 39", "16 of 39", "3 of 39"] | [2.11, 2.5, "150 of 160", "33 of 39", "2 of 39", "16 of 39", "3 of 39", "official 150.0"] | lpi/LP.LPI.TRAC.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / Timeliness | [2.52, 2.77, "145 of 160", "31 of 39", "5 of 39", "16 of 39", "18 of 39"] | [2.52, 2.77, "145 of 160", "31 of 39", "5 of 39", "16 of 39", "18 of 39", "official 145.0"] | lpi/LP.LPI.TIME.XQ_source66.json, .RK csv | match |  |
| s2-lpi-ranks / components below SSA average | 5 of 6 | 5 | lpi | match |  |
| s2-lpi-components note / rank range | 115 to 159 | 115.0 to 159.0 | lpi/LP.LPI.OVRL.RK.LB,UB | match |  |
| s2-lpi-components / all bars | 105 bars | 0 differ | lpi/*_source66.json | match |  |
| s2-lpi-components takeaway / tracking 150 of 160, competence 149 of 160 | 150/160, 149/160 | (150, 160) , (149, 160) | lpi | match |  |
| s2-lpi-trend / Senegal | all 6 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Côte d'Ivoire | all 6 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Ghana | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Mali | all 6 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Benin | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Burkina Faso | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Guinea-Bissau | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Niger | all 6 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Togo | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / The Gambia | all 6 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Guinea | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Liberia | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Nigeria | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Sierra Leone | all 5 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend / Sub-Saharan Africa, unweighted average | all 7 points | equal after rounding | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend note / ranks by edition | [[2007, 101, 150, 16, 39], [2010, 58, 155, 2, 36], [2012, 110, 155, 17, 38], [2014, 101, 160, 11, 42], [2016, 132, 160, 26, 40], [2018, 141, 160, 28, 39]] | [[2007, 101, 150, 16, 39], [2010, 58, 155, 2, 36], [2012, 110, 155, 17, 38], [2014, 101, 160, 11, 42], [2016, 132, 160, 26, 40], [2018, 141, 160, 28, 39]] | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend note / LPI 2023 coverage | 139 economies, 26 SSA | 139, 26 | lpi | match |  |
| s2-lpi-trend takeaway / peak 2.86 in 2010, 2.25 in 2018 lowest of 6 | 2.86 (2010), 2.25 (2018) | {"2007": 2.366, "2010": 2.863, "2012": 2.492, "2014": 2.622, "2016": 2.328, "2018": 2.252} | lpi | match |  |
| s2-index-ranks / place labels | as shown | all consistent | computed from the table | match |  |
| s2-index-ranks / WGI Voice and Accountability (2025) | ["60.7 of 100", "95 of 208", "9 of 48"] | ["60.7 of 100", "95 of 208", "9 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / WGI Political Stability (2025) | ["62.7 of 100", "137 of 215", "16 of 48"] | ["62.7 of 100", "137 of 215", "16 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / WGI Government Effectiveness (2025) | ["57.5 of 100", "89 of 213", "6 of 48"] | ["57.5 of 100", "89 of 213", "6 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / WGI Regulatory Quality (2025) | ["51.0 of 100", "124 of 213", "10 of 48"] | ["51.0 of 100", "124 of 213", "10 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / WGI Rule of Law (2025) | ["55.5 of 100", "119 of 215", "10 of 48"] | ["55.5 of 100", "119 of 215", "10 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / WGI Control of Corruption (2025) | ["51.1 of 100", "88 of 215", "6 of 48"] | ["51.1 of 100", "88 of 215", "6 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / Corruption Perceptions Index (2025) | ["46 of 100", "65 of 182", "6 of 48"] | ["46 of 100", "65 of 182", "6 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / Logistics Performance Index (not in the 2023 edition) (2018) | ["2.25 of 5", "141 of 160", "28 of 39"] | ["2.25 of 5", "141 of 160", "28 of 39"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / B-READY Regulatory Framework (pillar) (2025) | ["67.4 of 100", "48 of 100", "5 of 27"] | ["67.4 of 100", "48 of 100", "5 of 27"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / B-READY Public Services (pillar) (2025) | ["44.0 of 100", "70 of 100", "10 of 27"] | ["44.0 of 100", "70 of 100", "10 of 27"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / B-READY Operational Efficiency (pillar) (2025) | ["56.7 of 100", "61 of 100", "7 of 27"] | ["56.7 of 100", "61 of 100", "7 of 27"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / B-READY International Trade (topic) (2025) | ["55.3 of 100", "59 of 100", "7 of 27"] | ["55.3 of 100", "59 of 100", "7 of 27"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / Doing Business 2020, ease of doing business (discontinued) (2019) | ["59.3 of 100", "123 of 190", "16 of 48"] | ["59.3 of 100", "123 of 190", "16 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / Doing Business 2020, trading across borders (discontinued) (2019) | ["60.9 of 100", "142 of 190", "22 of 48"] | ["60.9 of 100", "142 of 190", "22 of 48"] | re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business) | match |  |
| s2-index-ranks / top quarter regional count | 7 of 12 | 7 | table | match |  |
| s2.md / worldwide middle two quarters count; LPI bottom quarter | 11 of 12; bottom | 11; in the bottom quarter | table | match |  |

### s2_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s2.md L3 / all 48 Sub-Saharan economies | 48 | 48 | data/clean/regions.csv (World Bank region list) | match |  |
| s2.md L92 / above all three peers on GE and CC | GE, CC | ["GE", "CC"] | wgi/GOV_WGI_*.EST | match |  |
| s2.md L92 / Ghana above on the other four, CIV above on RQ (8 of 48), Mali 48 of 48 on PV | VA, PV, RQ, RL; RQ 8; Mali PV 48 | Ghana above on ['VA', 'PV', 'RQ', 'RL']; CIV above on ['RQ'] (RQ 8); Mali PV 48 | wgi | match |  |
| s2.md L94 + s2-wgi-ranks takeaway / regional rank improved since 2005 on 4 (VA, PV, GE, CC), slipped on 2 (RQ, RL) | 4 and 2 | improved ['VA', 'PV', 'GE', 'CC'], slipped ['RQ', 'RL'] | wgi | match |  |
| s2.md L80 / above the Sub-Saharan average on all six (2025 score) | 6 of 6 | 6 | wgi/GOV_WGI_*.SC | match |  |
| s2.md L80 / best regional ranks GE and CC (6 of 48), weakest PV (16 of 48) | GE, CC 6; PV 16 | best 6 on ['GE', 'CC'], worst 16 on ['PV'] | wgi | match |  |
| s2.md L61 / Public Services is the pillar furthest below the 100-economy average (53.8) | PS, 53.8 | PS; gaps {'RF': 1.1, 'PS': -9.8, 'OE': -3.1}; PS mean 53.82 | wdi/IC.BRE.P* | match |  |
| s2.md L64 / best topic Labor (4 of 27), worst Business Entry (14 of 27) | Labor 4, Business Entry 14 | best ['Labor'] 4, worst ['Business Entry'] 14 | wdi/IC.BRE.*.OS | match |  |
| s2.md L70 / B-READY covers 27 of the 48 Sub-Saharan economies, 100 economies | 27 of 48, 100 | 27 of 48, 100 | wdi/IC.BRE.P1.RF | match |  |
| s2 takeaways L40 / DB score file 191 economies, 190 ranked, Liechtenstein scored not ranked, all-score rank 124 | 191, 190, Liechtenstein, 124 | 191, 190, ['Liechtenstein'], 124 | doing_business/IC.BUS.EASE*.json | match |  |
| s2.md L74 / DB 2020 ranks CIV 110, GHA 118, MLI 148 of 190 | 110, 118, 148 | [110, 118, 148] | doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2 takeaways L43 / LPI overall ranks equal official in every edition Senegal is in | 0 differences | 0 differences [] | lpi source66 scores vs LP.LPI.OVRL.RK csv | match | official ranks only for economies with an iso3 in the bulk CSV |
| s2 takeaways L43 / LPI 2018: 4 component ranks differ (exact ties), Senegal not among them | 4, not SEN | 4: [('CUST', 'TCD', 133, 134), ('CUST', 'COM', 71, 72), ('CUST', 'PER', 85, 86), ('CUST', 'ZWE', 145, 146)] | lpi | match |  |

### s3

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s3-openness / Senegal | all 23 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness / Cote d'Ivoire | all 23 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness / Ghana | all 22 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness / Mali | all 23 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness / Sub-Saharan Africa | all 14 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness / World | all 23 points | equal after rounding | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness takeaway / 71.1 (2025), 50.8 (2003), mean 2011-2024 SEN 63.1, SSF 57.8 | 71.1, 50.8, 63.1, 57.8 | 71.07, 50.82, 63.10, 57.84 | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness note / SSF has values only 2011-2024 within 2003-2025 | 2011-2024 | 2011-2024 | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness note / 2024 = latest year with at least 160 economies | >=160 in 2024, <160 in 2025 | {"2023": 176, "2024": 172, "2025": 138} | wdi/NE.TRD.GNFS.ZS | match |  |
| s3-openness-rank / Senegal | [68.2, "107 of 172", "18 of 42"] | [68.2, "107 of 172", "18 of 42"] | wdi/NE.TRD.GNFS.ZS 2024 | match |  |
| s3-openness-rank / Cote d'Ivoire | [51.3, "130 of 172", "23 of 42"] | [51.3, "130 of 172", "23 of 42"] | wdi/NE.TRD.GNFS.ZS 2024 | match |  |
| s3-openness-rank / Ghana | [69.0, "106 of 172", "17 of 42"] | [69.0, "106 of 172", "17 of 42"] | wdi/NE.TRD.GNFS.ZS 2024 | match |  |
| s3-openness-rank / Mali | [49.8, "133 of 172", "25 of 42"] | [49.8, "133 of 172", "25 of 42"] | wdi/NE.TRD.GNFS.ZS 2024 | match |  |
| s3-openness-rank / SSF aggregate | 55.7 | 55.68 | wdi | match |  |
| s3-openness-rank / median of all ranked | 79.9 | 79.95 | wdi | match |  |
| s3-openness-rank / median of SSA | 59.0 | 59.01 | wdi | match |  |
| s3-exports-imports-gdp / Senegal: exports | all 23 points | equal after rounding | wdi/NE.EXP.GNFS.ZS | match |  |
| s3-exports-imports-gdp / Senegal: imports | all 23 points | equal after rounding | wdi/NE.IMP.GNFS.ZS | match |  |
| s3-exports-imports-gdp / Sub-Saharan Africa: exports | all 23 points | equal after rounding | wdi/NE.EXP.GNFS.ZS | match |  |
| s3-exports-imports-gdp / Sub-Saharan Africa: imports | all 23 points | equal after rounding | wdi/NE.IMP.GNFS.ZS | match |  |
| s3-exports-imports-gdp takeaway / 2025 imports 38.6, exports 32.5, gap 6.1 | 38.6, 32.5, 6.1 | 38.58, 32.49, 6.09 | wdi/NE.EXP.GNFS.ZS, NE.IMP.GNFS.ZS | match |  |
| s3-current-account / Senegal | all 21 points | equal after rounding | wdi/BN.CAB.XOKA.GD.ZS | match |  |
| s3-current-account takeaway / deficit 21 of 21 years, mean -8.6, widest -19.9 (2022), 2023 CA 19.8, G&S deficit 25.8% of WDI GDP | 21/21, -8.6, -19.9 (2022), 19.8, 25.8 | 21/21, -8.59, -19.95 (2022), 19.78, 25.79; last year 2023; SSF series: 0 values | wdi/BN.CAB.XOKA.GD.ZS, BN.GSR.GNFS.CD, NY.GDP.MKTP.CD | match |  |
| s3-goods-balance / Goods exports | all 21 points | equal after rounding | wdi/BX.GSR.MRCH.CD | match |  |
| s3-goods-balance / Goods imports | all 21 points | equal after rounding | wdi/BM.GSR.MRCH.CD | match |  |
| s3-goods-balance / Goods balance (exports minus imports) | all 21 points | equal after rounding | wdi/BN.GSR.MRCH.CD | match |  |
| s3-goods-balance takeaway+note / deficit 21 of 21; 2023 X 5.5, M 10.8, gap 5.3 = 17.3% GDP; X 4.4x, M 5.3x; widest $ 2023, widest % 2008 (20.2) | 21, 5.5, 10.8, 5.3, 17.3, 4.4, 5.3, 2023, 2008 20.2 | 21, 5.520, 10.841, 5.321, 17.33, 4.39, 5.25, 2023, 2008 20.18; last BoP year 2023 | wdi/BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD, NY.GDP.MKTP.CD | match |  |
| s3-goods-balance-peers / Senegal | all 21 points | equal after rounding | wdi/BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match |  |
| s3-goods-balance-peers / Cote d'Ivoire | all 20 points | equal after rounding | wdi/BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match |  |
| s3-goods-balance-peers / Ghana | all 23 points | equal after rounding | wdi/BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match |  |
| s3-goods-balance-peers / Mali | all 22 points | equal after rounding | wdi/BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match |  |
| s3-goods-balance-peers takeaway / CIV 6.3 (2024), GHA 12.1 (2025), MLI 0.0 (2024); CIV BoP starts 2005 | CIV 6.3 2024, GHA 12.1 2025, MLI 0.0 2024 | {"SEN": [2023, -17.33, 2003], "CIV": [2024, 6.26, 2005], "GHA": [2025, 12.08, 2003], "MLI": [2024, -0.04, 2003]} | wdi | match |  |
| s3-services-balance / Services exports | all 21 points | equal after rounding | wdi/BX.GSR.NFSV.CD, BM.GSR.NFSV.CD | match |  |
| s3-services-balance / Services imports | all 21 points | equal after rounding | wdi/BX.GSR.NFSV.CD, BM.GSR.NFSV.CD | match |  |
| s3-services-balance / Services balance (exports minus imports) | all 21 points | equal after rounding | wdi/BX.GSR.NFSV.CD, BM.GSR.NFSV.CD | match |  |
| s3-services-balance takeaway / 2023 X 1.5, M 4.1, deficit 2.6 (-8.5% GDP), no surplus in 21 years | 1.5, 4.1, 2.6, -8.5, 0 surplus years | 1.480, 4.075, 2.595, -8.45, 0 | wdi | match |  |
| s3-services-balance-peers / Senegal | all 21 points | equal after rounding | wdi/BX.GSR.NFSV.CD - BM.GSR.NFSV.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-balance-peers / Cote d'Ivoire | all 20 points | equal after rounding | wdi/BX.GSR.NFSV.CD - BM.GSR.NFSV.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-balance-peers / Ghana | all 23 points | equal after rounding | wdi/BX.GSR.NFSV.CD - BM.GSR.NFSV.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-balance-peers / Mali | all 22 points | equal after rounding | wdi/BX.GSR.NFSV.CD - BM.GSR.NFSV.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-balance-peers takeaway / SEN mean -2.2 since 2003; CIV -6.2 (2024), GHA -4.0 (2025), MLI -4.8 (2024) | -2.2; -6.2, -4.0, -4.8 | {"SEN": [2023, -8.45, -2.165], "CIV": [2024, -6.22, -4.902], "GHA": [2025, -4.01, -3.422], "MLI": [2024, -4.79, -6.68]} | wdi | match |  |
| s3-services-share / Senegal | all 21 points | equal after rounding | wdi/BX.GSR.NFSV.CD, BX.GSR.MRCH.CD | match |  |
| s3-services-share takeaway / 21.1 (2023), 31.1 (2003), peak 41.5 (2007) | 21.1, 31.1, 41.5 (2007) | 21.15, 31.13, 41.49 (2007) | wdi | match |  |
| s3-baci-vs-wdi / Imports: BACI (partner-reconciled, FOB) | all 22 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi / Imports: WDI merchandise, customs basis (CIF) | all 23 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi / Imports: WDI balance of payments (FOB) | all 21 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi / Exports: BACI (partner-reconciled, FOB) | all 22 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi / Exports: WDI merchandise, customs basis (FOB) | all 23 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi / Exports: WDI balance of payments (FOB) | all 21 points | equal after rounding | BACI clean trade_sen_hs6.parquet / wdi TM.VAL.MRCH.CD.WT, TX.VAL.MRCH.CD.WT, BM/BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi note / 2003-2023 import gap vs BoP 30.8 to 56.1 (median 39.8); export gap -16.9 to 26.8 (median 6.2) | 30.8-56.1 (39.8); -16.9-26.8 (6.2) | 30.78-56.08 (39.78); -16.86-26.77 (6.16) | BACI clean + wdi BoP | match |  |
| s3-baci-vs-wdi takeaway / 2024 imports 14.2 vs 11.4 (24.4% higher), exports 6.8 vs 6.3 | 14.2, 11.4, 24.4, 6.8, 6.3 | 14.166, 11.389, 24.38, 6.828, 6.310 | BACI clean + wdi customs basis | match |  |
| s3-baci-vs-wdi note / peer median import gaps CIV 22.7 (from 2005), GHA 10.6, MLI 35.1 | 22.7 (2005), 10.6, 35.1 | {"CIV": [22.65, 2005], "GHA": [10.61, 2003], "MLI": [35.06, 2003]} | BACI clean trade_peers_totals.csv + wdi BM.GSR.MRCH.CD | match |  |

### s3_baci

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s3-export-structure / Agriculture and food | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure / Fish | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure / Fuels and mining | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure / Chemicals | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure / Manufacturing | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure / Other | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Agriculture and food | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Fish | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Fuels and mining | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Chemicals | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Manufacturing | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure / Other | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-structure takeaway / F&M 13.0 to 53.6; fuels 8.2 to 31.0; chemicals 21.4 to 9.4; fish 25.8 to 6.2; total 2024 6.8 bn | 13.0, 53.6, 8.2, 31.0, 21.4, 9.4, 25.8, 6.2, 6.8 | 12.95, 53.59, 8.15, 31.04, 21.36, 9.37, 25.77, 6.18, 6.828 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-structure takeaway / M+C 52.4 (2024), 53.1 (2003); agri 19.1; F&M 27.7; total 14.2 bn | 52.4, 53.1, 19.1, 27.7, 14.2 | 52.42, 53.09, 19.11, 27.73, 14.166 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-composition-shift-table / 14 rows x 4 values | 56 values | all equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-composition-shift-table takeaway / C+M 41.1 to 22.3 | 41.1, 22.3 | 41.14, 22.28 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-commodity-shift / Senegal | all 22 points | equal after rounding | BACI clean trade_world_hs2.parquet | match |  |
| s3-commodity-shift / Cote d'Ivoire | all 22 points | equal after rounding | BACI clean trade_world_hs2.parquet | match |  |
| s3-commodity-shift / Ghana | all 22 points | equal after rounding | BACI clean trade_world_hs2.parquet | match |  |
| s3-commodity-shift / Mali | all 22 points | equal after rounding | BACI clean trade_world_hs2.parquet | match |  |
| s3-commodity-shift takeaway+note / SEN 40.6-20.4, CIV 26.1-18.7, GHA 14.9-6.1, MLI 95.3-19.3; MLI 2003 HS52 84.1% of 0.20 bn, HS71 0.7% (2003) vs 55.8% (2024) | 40.6, 20.4, 26.1, 18.7, 14.9, 6.1, 95.3, 19.3, 84.1, 0.20, 0.7, 55.8 | 40.64, 20.42, 26.06, 18.70, 14.86, 6.07, 95.33, 19.32, 84.08, 0.199, 0.71, 55.80 | BACI clean trade_world_hs2.parquet | match |  |
| s3-top-exports / top 10 HS4 2024 (codes, order, values, shares 2003/2013/2024, groups) | ['2710', '2709', '7108', '2809', '1202', '0303', '2523', '2510', '2614', '2104'] | same top 10 in same order | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-top-exports takeaway+note / top-10 sum 2024; largest heading in 2003 and 2013 | exports 67.0; 2809 11.0 (2003), 7108 15.2 (2013) | 67.04; 2809 11.01 (2003); 7108 15.20 (2013) | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-top-imports / top 10 HS4 2024 (codes, order, values, shares 2003/2013/2024, groups) | ['2710', '2709', '1006', '8703', '1001', '3004', '8905', '1901', '1701', '8704'] | same top 10 in same order | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-top-imports takeaway+note / top-10 sum 2024; largest heading in 2003 and 2013 | imports 40.3; 2709 10.3 (2003) | 40.32; 2709 10.26 (2003); 2710 14.79 (2013) | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-partners / top 10 partners 2024 (BACI 2024, BACI 2013, Comtrade 2024 shares) | ["Mali", "China", "India", "Switzerland", "Spain", "USA", "Gambia", "Australia", "Guinea", "Côte d'Ivoire"] | same order ['MLI', 'CHN', 'IND', 'CHE', 'ESP', 'USA', 'GMB', 'AUS', 'GIN', 'CIV'], all equal after rounding | BACI clean (trade_sen_hs6.parquet) + comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json | match |  |
| s3-export-partners takeaway / top-10 sum | 73.3 | 73.26 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-partners note / bunkers 5.7% of Senegal's own 2024 exports | 5.7 | 5.655 | comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json | match |  |
| s3-export-partners + s3-partner-shares notes / one-group partners (2024) | {"MLI 27": 61, "CHN 27": 57, "IND 28+29": 67, "CHE 71": 93, "AUS 71": 98, "CIV 03": 64} | {"MLI 27": 60.52, "CHN 27": 56.77, "IND 28+29": 67.22, "CHE 71": 92.52, "AUS 71": 98.27, "CIV 03": 64.23} | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-partners / top 10 partners 2024 (BACI 2024, BACI 2013, Comtrade 2024 shares) | ["China", "France", "Russian Federation", "India", "Belgium", "United Arab Emirates", "Nigeria", "Spain", "Türkiye", "Nicaragua"] | same order ['CHN', 'FRA', 'RUS', 'IND', 'BEL', 'ARE', 'NGA', 'ESP', 'TUR', 'NIC'], all equal after rounding | BACI clean (trade_sen_hs6.parquet) + comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match |  |
| s3-import-partners takeaway / top-10 sum | 59.9 | 59.91 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-partners note / one-group sources and China's mix (2024) | {"RUS 27": 86, "BEL 27": 69, "ARE 27": 65, "NGA 27": 94, "NIC 27": 98, "CHN 84+85": 23, "CHN 50-63": 14} | {"RUS 27": 85.76, "BEL 27": 68.75, "ARE 27": 64.78, "NGA 27": 94.07, "NIC 27": 98.01, "CHN 84+85": 22.6, "CHN 50-63": 14.5} | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-import-partners takeaway / China 17.7 vs 11.8 (2.51 vs 1.35 bn), 1.16 of 2.78 bn gap = 42% | 2.51, 1.35, 1.16, 2.78, 42 | 2.510, 1.345, 1.165, 2.777, 41.94 | BACI clean (trade_sen_hs6.parquet) + comtrade 2024 M | match |  |
| s3-partner-shares / Mali | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares / China | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares / India | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares / Switzerland | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares / Spain | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares / USA | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares takeaway / Mali top in 20 of 22 years; CHN 1.5->15.0; MLI 10.3->19.2; IND 12.9->9.9 | 20, 1.5, 15.0, 10.3, 19.2, 12.9, 9.9 | 20, 1.51, 15.05, 10.27, 19.19, 12.86, 9.86 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-shares takeaway / biggest rises CHN and MLI, biggest fall IND (among the six) | CHN, MLI up most; IND falls most | {"MLI": 8.93, "CHN": 13.54, "IND": -3.0, "CHE": 7.98, "ESP": -0.84, "USA": 3.19} | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-export-destinations-blocs / WAEMU (customs and monetary union) | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) + regions.csv | match |  |
| s3-export-destinations-blocs / Other ECOWAS members (membership as of the data years) | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) + regions.csv | match |  |
| s3-export-destinations-blocs / Other Sub-Saharan Africa | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) + regions.csv | match |  |
| s3-export-destinations-blocs / Rest of the world | all 22 points | equal after rounding | BACI clean (trade_sen_hs6.parquet) + regions.csv | match |  |
| s3-export-destinations-blocs takeaway / 2024 WAEMU 25.9, ECOWAS 33.3, 2003 ECOWAS 33.7, imports from ECOWAS 5.5 | 25.9, 33.3, 33.7, 5.5 | 25.93, 33.33, 33.70, 5.50 | BACI clean (trade_sen_hs6.parquet) | match |  |
| s3-partner-hhi-exports / Senegal | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / Cote d'Ivoire | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / Ghana | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / Mali | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / 2023 rank and N (1 = lowest HHI) | 2024: 62/208, 8/48; 2023: 78/208, 13/48 | {"global": 78, "global_n": 208, "regional": 13, "regional_n": 48} | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / 2024 rank and N (1 = lowest HHI) | 2024: 62/208, 8/48; 2023: 78/208, 13/48 | {"global": 62, "global_n": 208, "regional": 8, "regional_n": 48} | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports / median HHI 2024 and effective partners | 0.126 / 11.5 | 0.1256 / 11.49 | BACI clean | match |  |
| s3-partner-hhi-imports / Senegal | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / Cote d'Ivoire | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / Ghana | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / Mali | all 22 points | equal after rounding | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / 2023 rank and N (1 = lowest HHI) | 2024: 19/208, 1/48; 2023: 18/208, 2/48 | {"global": 18, "global_n": 208, "regional": 2, "regional_n": 48} | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / 2024 rank and N (1 = lowest HHI) | 2024: 19/208, 1/48; 2023: 18/208, 2/48 | {"global": 19, "global_n": 208, "regional": 1, "regional_n": 48} | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports / median HHI 2024 and effective partners | 0.125 / 16.7 | 0.1252 / 16.66 | BACI clean | match |  |
| s3-concentration-table note / SEN export HHI peak 0.105 (2022), low 0.055 (2015), 2023 0.093 | 0.105 2022, 0.055 2015, 0.093 | 0.1054 2022, 0.0547 2015, 0.0925 | BACI clean | match |  |
| s3-concentration-table / 4 economies x 13 columns + medians (2024) | as shown | all equal (partner names checked by eye: Mali, Switzerland, Uganda, China, Cote d'Ivoire) | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-concentration-table note / GHA exports 58% of 2023, import partners 206->113; MLI 14%, 154->88; flagged 24 exporters, 30 importers | 58, 206, 113, 14, 154, 88, 24, 30 | 58.3, 206, 113, 14.3, 154, 88, 24, 30 | BACI clean trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-exports note / 18 BACI exporter codes dropped as not World Bank economies (2024) | 18 | 18 | BACI clean | match |  |
| s3-fuel-export-share / All fuels (HS 27), BACI | all 22 points | equal after rounding | BACI clean / comtrade TOTAL, AG2, HS2709-2711 json | match |  |
| s3-fuel-export-share / Crude oil (HS 2709), BACI | all 22 points | equal after rounding | BACI clean / comtrade TOTAL, AG2, HS2709-2711 json | match |  |
| s3-fuel-export-share / All fuels (HS 27), Comtrade, Senegal's own report | all 2 points | equal after rounding | BACI clean / comtrade TOTAL, AG2, HS2709-2711 json | match |  |
| s3-fuel-export-share / Crude oil (HS 2709), Comtrade, Senegal's own report | all 3 points | equal after rounding | BACI clean / comtrade TOTAL, AG2, HS2709-2711 json | match |  |
| s3-fuel-export-share takeaway+note / 8.2 (2003), 18.7 (2023), 31.0 (2024), crude 0.92 bn 13.5% (2024); 2025 Comtrade 43.2, crude 26.4; 2023 refined 96.9% of fuels | 8.2, 18.7, 31.0, 0.92, 13.5, 43.2, 26.4, 96.9 | 8.15, 18.71, 31.04, 0.919, 13.45, 43.23, 26.37, 96.93 | BACI clean + comtrade | match |  |
| s3-fuel-exports-comtrade / Crude oil (HS 2709) | all 3 points | equal after rounding | comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json | match |  |
| s3-fuel-exports-comtrade / Refined petroleum products (HS 2710) | all 3 points | equal after rounding | comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json | match |  |
| s3-fuel-exports-comtrade / Petroleum gas (HS 2711) | all 3 points | equal after rounding | comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json | match |  |
| s3-fuel-exports-comtrade note / crude 5.12 million t (2025); HS2711 6.9 m (2023), 11.0 m (2024) USD; BACI 2024 HS271113 = 99.98% of 2711 | 5.12, 6.9, 11.0, 99.98 | 5.120, 6.95, 10.96, 99.976 | comtrade HS2709-2711 json (netWgt kg) + BACI clean | match |  |
| s3-fuel-exports-comtrade takeaway / crude 0.76 (2024) to 2.63 (2025) bn; gas 0.01 to 0.21; refined near 1.46 | 0.76, 2.63, 0.01, 0.21, 1.46 | 0.764, 2.631, 0.011, 0.209, 1.460 | comtrade | match |  |
| s3-structure-2025-comtrade / 18 bars | 18 bars | all equal after rounding | BACI clean + comtrade AG2 2024, 2025 / TOTAL | match |  |
| s3-structure-2025-comtrade takeaway / F&M 66.1 (2025) from 57.4 (2024); chem 7.3, fish 5.4; largest 2024 gap 3.8 in F&M; total 2025 10.0 bn | 66.1, 57.4, 7.3, 5.4, 3.8 F&M, 10.0 | 66.13, 57.37, 7.26, 5.36, 3.78 Fuels and mining, 9.974 | comtrade | match |  |

### s3_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s3.md L9 / openness peak 79.4% in 2022 (2003-2025) | 79.4 (2022) | 79.40 (2022) | wdi/NE.TRD.GNFS.ZS | match |  |
| s3.md L81 + takeaways / 2013 export HHI 0.056, rank 21 of 208 | 0.056, 21 of 208 | 0.0557, 21 of 208 | BACI clean trade_bilateral_totals.parquet | match |  |
| s3.md L93 + takeaways / primary commodities 59.4 (2003) to 79.6 (2024) | 59.4, 79.6 | 59.36, 79.58 | BACI clean trade_world_hs2.parquet | match |  |
| s3 takeaways L21-22 / GHA exports 16.03 bn = 58% of 27.49; MLI 1.26 = 14% of 8.84 | 16.03, 27.49, 58; 1.26, 8.84, 14 | 16.03, 27.49, 58.3; 1.26, 8.84, 14.3 | BACI clean trade_peers_totals.csv | match |  |
| s3 takeaways L20 / Nicaragua code 558, Nigeria 566 | 558, 566 | [558], [566] | data/raw/baci/country_codes_V202601.csv | match |  |
| s3 takeaways L17 / within 10%: imports 0 of 21 years, exports 11 years | 0, 11 | 0, 11 | BACI clean + wdi BoP | match |  |
| s3 takeaways L24 / WDI net G&S = goods net + services net, max relative gap 0.006% | 0.006% | 0.0058% | wdi BN.GSR.GNFS.CD, BN.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD | match |  |
| s3.md L67 / Senegal's own 2024 import report also puts China first, orders the next differently | China first | Comtrade 2024 M: China 11.81, France 9.89, Russia 8.36, UAE 5.67, Belgium 5.59, India 4.58 (BACI: China, France, Russia, India, Belgium, UAE) | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match |  |
| s3.md L23, L97 / no surplus year since 2003 in goods or services; goods deficit widest of the four; manufactures share fell for all four | as stated | goods 21/21 deficits, services 0 surplus years; SEN -17.3 vs CIV +6.3, GHA +12.1, MLI 0.0; SEN 40.6->20.4, CIV 26.1->18.7, GHA 14.9->6.1, MLI 95.3->19.3 | wdi BoP + BACI clean (see s3 blocks) | match |  |

### s4

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s4 PWT / 173 World Bank economies with 2023 emp, cn, cgdpo; 45 SSA | 173, 45 | 173, 45 | pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker / SEN 39,760; SSA median 35,283; world median 199,425; 0.20x and 1.13x; 145 of 173, 21 of 45 | 39760, 35283, 199425, 0.20, 1.13, 145/173, 21/45 | 39760, 35283, 199425, 0.199, 1.127, {'global': 145, 'global_n': 173, 'regional': 21, 'regional_n': 45} | pwt/pwt110.xlsx (cn/emp) | match |  |
| s4-capital-per-worker / all bars | 17 bars | all equal | pwt | match |  |
| s4-capital-per-worker-trend / Senegal | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Côte d'Ivoire | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Ghana | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Mali | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Benin | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Burkina Faso | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Guinea-Bissau | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Niger | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Togo | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Cabo Verde | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / The Gambia | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Guinea | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Liberia | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Nigeria | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend / Sierra Leone | all 21 points | equal after rounding | pwt (rnna/emp) | match |  |
| s4-capital-per-worker-trend takeaway / SEN +69, CIV +101, GHA +42, MLI +166 | 69, 101, 42, 166 | {"SEN": 69.07, "CIV": 101.34, "GHA": 42.44, "MLI": 165.56} | pwt | match |  |
| s4-abundance-ratios / all bars (16 series x 3 factors) | 48 bars | all equal | pwt (emp, cn, hc, cgdpo; world = 173, 143 for hc) | match | N for hc = 143 |
| s4-abundance-ratios takeaway / labour 4.5, capital 0.84, human 2.9 | 4.5, 0.84, 2.9 | 4.517, 0.842, 2.889 | pwt | match |  |
| s4-endowments-table / hc 2023 SEN 1.72, CIV 1.74, GHA 2.66, MLI 1.48; medians SSA 1.91, world 2.86; 134 of 144, 27 of 37 | as shown | 1.72, 1.74, 2.66, 1.48, 1.91, 2.86, {'global': 134, 'global_n': 144, 'regional': 27, 'regional_n': 37} | pwt | match |  |
| s4-labour-rca-lpi note / labour ratios SEN 4.5, CIV 2.8, GHA 2.7, MLI 5.4, BGD 2.5, VNM 1.9 | 4.5, 2.8, 2.7, 5.4, 2.5, 1.9 | {"SEN": 4.52, "CIV": 2.84, "GHA": 2.73, "MLI": 5.38, "BGD": 2.46, "VNM": 1.9} | pwt | match |  |
| s4-endowments-table / capital per worker row | [39760.0, 40246.0, 46135.0, 13542.0, "35,283 (median)", "199,425 (median)", "145 of 173", "21 of 45"] | [39760, 40246, 46135, 13542, 35283, 199425, "145 of 173", "21 of 45"] | pwt | match |  |
| s4-endowments-table / three abundance rows (4 countries + SSA as one economy) | 12 values + 3 SSA | SSA 4.01, 0.95, 2.95 | pwt | match |  |
| s4-resource-rents / Senegal | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Côte d'Ivoire | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Ghana | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Mali | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Benin | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Burkina Faso | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Guinea-Bissau | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Niger | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Togo | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Cabo Verde | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / The Gambia | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Guinea | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Liberia | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Nigeria | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Sierra Leone | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / Sub-Saharan Africa | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / World | all 19 points | equal after rounding | wdi/NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents / 2021: SEN 4.4, WLD 3.1, SSF 10.0, GHA 13.3, MLI 18.4, CIV 4.7; 73 of 197, 33 of 46; mineral 2.9, forest 1.5, gas 0.0026, oil 0.0; series stops 2021 | 4.4, 3.1, 10.0, 13.3, 18.4, 4.7, 73/197, 33/46, 2.9, 1.5, 0.0026, 0.0 | 4.40, 3.06, 10.04, 13.35, 18.42, 4.74, {'global': 73, 'global_n': 197, 'regional': 33, 'regional_n': 46}, {'NY.GDP.MINR.RT.ZS': 2.89566328207721, 'NY.GDP.FRST.RT.ZS': 1.50333498944711, 'NY.GDP.NGAS.RT.ZS': 0.002598848530208, 'NY.GDP.PETR.RT.ZS': 0.0}, last year 2021 | wdi/NY.GDP.TOTL.RT.ZS + components | match |  |
| s4-rca-broad-groups / all bars 2023 (SSA = 48 BACI SSA exporters combined) | 16 series | all equal (SSA exporters in BACI: 48) | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-broad-groups note / apparel and footwear HS 61, 62, 64 RCA 0.06, 0.06, 0.19 (2023), together 0.3% of exports | 0.06, 0.06, 0.19, 0.3% | 0.058, 0.059, 0.193, 0.25% | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend / Agriculture and food | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend / Fish | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend / Fuels and mining | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend / Chemicals | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend / Manufacturing | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-senegal-trend takeaway / 2013->2023 rose: F&M, Chemicals; fell: Agri, Fish, Manufacturing | rose F&M, Chem; fell Agri, Fish, Manuf | rose ['Chemicals', 'Fuels and mining']; fell ['Agriculture and food', 'Fish', 'Manufacturing'] | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-heatmap / cell values (2023 z and frames) | 504 cells | all equal to 3 significant figures | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-heatmap note / 16 cells of 5 or more in 2023; CIV cocoa 109.27 | 16, 109.27 | 16, 109.27 | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-heatmap note / chapters shown = RCA>=1 and >=1% for any of the four in 2023, plus SEN's top 10 in 2023 and 2024 | ["01", "03", "07", "08", "12", "15", "16", "18", "21", "25", "26", "27", "28", "33", "40", "52", "67", "71", "72", "74", "89"] | same set | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-heatmap takeaway / RCA and shares (2023), none with RCA>1 in HS 84, 85, 87 | {"SEN 27": [1.3, 19], "SEN 71": [4.3, 18], "SEN 03": [14.9, 9], "SEN 28": [9.8, 8], "CIV 18": [109, 29], "GHA 18": [28, 8], "MLI 71": [21, 87]} | {"SEN 27": [1.3, 18.71], "SEN 71": [4.31, 17.92], "SEN 03": [14.92, 8.59], "SEN 28": [9.81, 8.42], "CIV 18": [109.27, 29.44], "GHA 18": [28.31, 7.63], "MLI 71": [20.88, 86.87], "84/85/87": {"SEN": [0.091, 0.054, 0.042], "CIV": [0.05, 0.012, 0.028], "GHA": [0.024, 0.007, 0.021], "MLI": [0.06, 0.03, 0.056]}} | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-shift-table / 27 rows (RCA 2013, 2023, 2024, share, direction) | 27 rows | all equal | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-shift-table takeaway+note / 30 chapters >1 (2013), 27 (2023) covering 91%; listing rule leaves 7 niche chapters out | 30, 27, 91%, 7 left out | 30, 27, 91.3%, 7 left out; listed set equal: True | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-top5-rca / 5 rows (chapter, RCA 2024/2023/2014, share, world and SSA ranks among 208 WB exporters) | 5 rows | all equal (N exporters 208) | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-top5-rca note / together 25% of 2024 exports | 25% | 25.10 | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-top5-peers / 20 rows (top 5 chapters by RCA 2023, RCA, share) | 20 rows | all equal | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Senegal | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Côte d'Ivoire | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Ghana | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Mali | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Benin | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Burkina Faso | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Guinea-Bissau | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Niger | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Togo | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Cabo Verde | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / The Gambia | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Guinea | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Liberia | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Nigeria | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Sierra Leone | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / Sub-Saharan Africa (48 BACI exporters combined) | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share / World (all BACI exporters combined) | all 22 points | equal after rounding | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-fuel-share takeaway+note / SEN 19 (2023) to 31 (2024), world 13 (2024); crude 919 m (2024) from 18 m (2023) | 19, 31, 13, 919, 18 | 18.71, 31.04, 13.13, 918.6, 17.5 | BACI clean (trade_world_hs2.parquet) + trade_sen_hs6 | match |  |
| s4-endowments-table / fuel share 2024 SEN 31.0, CIV 12.3, GHA 26.5, MLI 10.1; medians SSA 4.2, world 5.1; 40 of 208, 10 of 48 | [31.0, 12.3, 26.5, 10.1, "4.2 (median)", "5.1 (median)", "40 of 208", "10 of 48"] | [31.0, 12.3, 26.5, 10.1, 4.18, 5.13, "40 of 208", "10 of 48"] | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-fuels-effect / 10 chapters x 2 bars (top 10 non-fuel chapters 2024) | 20 bars | all equal, same top-10 order | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-rca-fuels-effect / factors 0.79 (2024), 0.95 (2023); about 21% vs 5%; 16% drop; world fuel 13.1%; non-fuel 4,866 m (2023), 4,709 m (2024) | 0.79, 0.95, 21, 5, 16, 13.1, 4866, 4709 | 0.7938, 0.9492, 20.62, 5.08, 15.54 pts or 16.37% relative, 13.13, 4866, 4709 | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-labour-rca-lpi / 24 bars (6 countries x 3 chapters + combined) | 24 bars | all equal to 3 significant figures | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-labour-rca-lpi note / combined RCA ranks 2023 among 208: SEN 121 (16 of 48), CIV 114, GHA 131, MLI 182, BGD 1, VNM 15 | 121/208 (16/48), 114, 131, 182, 1, 15 | {"SEN": [121, 208, 16], "CIV": [114, 208, 13], "GHA": [131, 208, 19], "MLI": [182, 208, 35], "BGD": [1, 208, null], "VNM": [15, 208, null]} | BACI clean (trade_world_hs2.parquet) | match |  |
| s4-labour-rca-lpi / LPI 2018 ranks of 160: SEN 141, CIV 50, GHA 106, MLI 96, BGD 100, VNM 39; 2023 of 139: GHA 97, MLI 88, BGD 88, VNM 43 | 141, 50, 106, 96, 100, 39; 97, 88, 88, 43 | {'SEN': 141, 'CIV': 50, 'GHA': 106, 'MLI': 96, 'BGD': 100, 'VNM': 39}; {'GHA': (97, 139), 'MLI': (88, 139), 'BGD': (88, 139), 'VNM': (43, 139)} | lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-endowments-table / literacy row (latest from 2016 on, 119 economies) | ["50 (2023)", "50 (2021)", "76 (2021)", "36 (2024)", "69 (2024, WDI aggregate)", "88 (2024, WDI aggregate)", "110 of 119", "31 of 39"] | ["50 (2023)", "50 (2021)", "76 (2021)", "36 (2024)", "69 (2024, WDI aggregate)", "88 (2024, WDI aggregate)", "110 of 119", "31 of 39"] | wdi/SE.ADT.LITR.ZS | match |  |

### s4_hs4

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s4 HS4 / world HS4 totals sum to the world HS2 total (2023) | consistent | relative gap 2.22e-16 | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match |  |
| s4-rca-shift-hs4 / 29 rows (RCA 2013, 2023, 2024, share 2023, direction) | 29 rows | all equal | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match |  |
| s4-rca-shift-hs4 note / 145, 127, 119 headings >1 covering 92, 93, 93%; 175 smaller left out; listed set | 145, 127, 119; 92, 93, 93; 175 | {2013: 145, 2023: 127, 2024: 119}; {2013: np.float64(91.6), 2023: np.float64(93.2), 2024: np.float64(92.9)}; 175 left out; listed set equal: True | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match |  |
| s4-rca-shift-hs4 takeaway / 'Of the 29 industries in the table, 8 rose by a quarter or more and 13 fell by a fifth or more' | 8 and 13 | labels: Rising 8, New advantage 2, Falling 13, Advantage lost 3, Stable 3. By the stated thresholds 10 rose by a quarter or more (['2809', '2614', '2615', '1202', '2510', '0801', '1604', '7214', '2710', '2709']) and 16 fell by a fifth or more (['2104', '1508', '0303', '2523', '7215', '0302', '2402', '0306', '1901', '1006', '7204', '0304', '0402', '8901', '2401', '2403']) | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | mismatch | The 8 and 13 count only the rows labelled Rising and Falling. The 2 new advantages also rose by far more than a quarter and the 3 lost advantages fell by more than a fifth. |
| s4-top5-rca-hs4 / 5 rows (heading, RCA 2024/2023/2014, share, rank among 15 West African exporters) | 5 rows | all equal; exporters in HS4 file: 15 | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match |  |
| s4-top5-rca-hs4 note / HS 5506 RCA 392.1 at 0.6% above the floor; five together 17.8%; HS 6704 8th (RCA 70.26, 1.2%) | 392.1, 0.6, 17.8, 8th, 70.26, 1.2 | 392.1, 0.56, 17.83, 7th among headings >=1% (overall position 8), 70.26, 1.21 | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match | '8th on RCA alone' = position among all headings with no share floor (8th). Among headings of at least 1% of exports it is 7th (behind HS 2104 Soups at 105.86). |
| s4-chapter-detail / 9 rows (leading heading, its share of the chapter, chapter share) | 9 rows | all equal | BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet) | match |  |
| s4 notes / HS 67: 99% is heading 6704; 98% (2023) and 97% (2024) of it is line 670419; 0.1% (2023) and 0.4% (2024) is 670420 | 99, 98, 0.1; 97, 0.4 | {"2023": [99.2, 98.0, 0.1], "2024": [99.2, 97.5, 0.43]} | BACI clean trade_sen_hs6.parquet | match |  |

### s4_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s4.md L41 + takeaways / chapters above 1: 30, 27, 23 covering 83%, 91%, 89% (2013, 2023, 2024) | 30/83, 27/91, 23/89 | {"2013": [30, 83.0], "2023": [27, 91.3], "2024": [23, 89.4]} | BACI clean trade_world_hs2.parquet | match |  |
| s4.md L102 + s3/s4 notes / 2024 BACI world exports 7.0% below WDI's WTO-based total | 7.0% below | 7.05% below (BACI 22.89 tn vs WDI 24.62 tn) | BACI clean world totals + wdi/TX.VAL.MRCH.CD.WT (WLD) | match |  |
| s4.md L7, L11, L13, L21, L37, L39, L41, L45, L61, L89 / page sentences restating s4 chart values (largest top-5 chapter by value = HS 28 at 6.7%; HS 16 in 2023 top five; gold 57.0% of Ghana, 86.9% of Mali; 2013->2023 group RCAs; rising and falling chapter lists; 2023->2024 moves of the top five; peer labour ratios) | as stated | each equal to the re-derived chart values in blocks s4 and s4_hs4 | BACI clean + pwt (see s4 blocks) | match |  |

### s5

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s5 TiVA / 80 economies, 8 Sub-Saharan (AGO, CIV, CMR, COD, NGA, SEN, STP, ZAF) | 80, 8 | 80, 8 ['AGO', 'CIV', 'CMR', 'COD', 'NGA', 'SEN', 'STP', 'ZAF'] | oecd_tiva/tiva2025_*_total_allareas.csv | match |  |
| s5-foreign-content-share / Senegal: foreign content | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA share) | match |  |
| s5-foreign-content-share / Côte d'Ivoire: foreign content | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA share) | match |  |
| s5-foreign-content-share / Median of 80 TiVA economies | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA share) | match |  |
| s5-foreign-content-share / Median of 8 Sub-Saharan economies in TiVA | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA share) | match |  |
| s5-participation-sen-civ / Senegal: backward | all 28 points | equal after rounding | oecd_tiva mainsh (EXGR_FVA, FEXGR_DVA) | match |  |
| s5-participation-sen-civ / Senegal: forward | all 28 points | equal after rounding | oecd_tiva mainsh (EXGR_FVA, FEXGR_DVA) | match |  |
| s5-participation-sen-civ / Côte d'Ivoire: backward | all 28 points | equal after rounding | oecd_tiva mainsh (EXGR_FVA, FEXGR_DVA) | match |  |
| s5-participation-sen-civ / Côte d'Ivoire: forward | all 28 points | equal after rounding | oecd_tiva mainsh (EXGR_FVA, FEXGR_DVA) | match |  |
| s5-participation-sen-civ takeaway / 2022: 27.0, 18.5, 45.5 (36.0 in 1995); SEN backward > forward 28 of 28; CIV 14 of 28 | 27.0, 18.5, 45.5, 36.0, 28, 14 | 27.00, 18.53, 45.53, 35.99, 28, 14 | oecd_tiva | match |  |
| s5-rank-table / 3 rows x 8 values (2022) | 24 values | all equal | oecd_tiva | match |  |
| s5-ssa-participation / 9 series x 3 bars, ordered by participation | 27 bars | all equal; order equal: True | oecd_tiva | match |  |
| s5-ssa-participation takeaway+note / COD leads 61.3; median of 80 50.1; highest forward NGA 47.8, COD 42.1 | 61.3, 50.1, 47.8, 42.1 | COD 61.26, 50.14, [(np.float64(47.77), 'NGA'), (np.float64(42.1), 'COD')] | oecd_tiva | match |  |
| s5-foreign-content-share takeaway / SEN 27.0 vs median 27.4 (80) and 13.4 (8), 42 of 80, 1 of 8; CIV 16.2 | 27.0, 27.4, 13.4, 42/80, 1/8, 16.2 | 27.00, 27.41, 13.36, (42, 80), (1, 8), 16.21 | oecd_tiva | match |  |
| s5-value-added-vs-gross / Domestic value added in exports | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-value-added-vs-gross / Foreign value added in exports | all 28 points | equal after rounding | oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-value-added-vs-gross takeaway / 2022 gross 6,593, DVA 4,813 (73.0%), FVA 1,780 (27.0%); 6.4x since 1995; FVA share 23.4 -> 27.0 | 6593, 4813, 73.0, 1780, 27.0, 6.4, 23.4 | 6593, 4813, 73.00, 1780, 27.00, 6.42, 23.41 | oecd_tiva levels | match |  |
| s5 Eora / raw rows with 2015 data map one-to-one to the clean file's iso3 (value match) | all mapped | 174 rows, unmapped [] | unctad_eora_gvc raw vs data/clean/gvc_country_year.csv | match |  |
| s5-eora-peers / Senegal | all 26 points | equal after rounding | unctad_eora_gvc/Database_GVC_2018update_rev0323.csv (GVC / VA_exp) | match |  |
| s5-eora-peers / Côte d'Ivoire | all 26 points | equal after rounding | unctad_eora_gvc/Database_GVC_2018update_rev0323.csv (GVC / VA_exp) | match |  |
| s5-eora-peers / Ghana | all 26 points | equal after rounding | unctad_eora_gvc/Database_GVC_2018update_rev0323.csv (GVC / VA_exp) | match |  |
| s5-eora-peers / Mali | all 26 points | equal after rounding | unctad_eora_gvc/Database_GVC_2018update_rev0323.csv (GVC / VA_exp) | match |  |
| s5-eora-peers / 2015 participation GHA 51.6, SEN 43.8, CIV 42.1, MLI 35.2; GHA forward 43.0; ranks of 174: 109, 122, 76, 155; SSA of 37: 25, 30, 14, 36 | 51.6, 43.8, 42.1, 35.2, 43.0; 109, 122, 76, 155 /174; 25, 30, 14, 36 /37 | {'GHA': np.float64(51.59), 'SEN': np.float64(43.81), 'CIV': np.float64(42.07), 'MLI': np.float64(35.18)}, GHA fwd 43.01; {'SEN': ((109, 174), (25, 37)), 'CIV': ((122, 174), (30, 37)), 'GHA': ((76, 174), (14, 37)), 'MLI': ((155, 174), (36, 37))} | unctad_eora_gvc raw | match |  |
| s5-eora-peers-split / 12 bars; backward ranks SEN 133, GHA 155, MLI 137; forward SEN 46, GHA 10, MLI 111 (of 174) | bars; 133, 155, 137; 46, 10, 111 | bars equal; {'SEN': 133, 'GHA': 155, 'MLI': 137}; {'SEN': 46, 'GHA': 10, 'MLI': 111} | unctad_eora_gvc raw | match |  |
| s5-eora-peers note / Eora's exclusion list (0 placeholders) includes Benin, Burkina Faso, Guinea | Benin, Burkina Faso, Guinea | ["Benin", "Burkina Faso", "Guinea"] | unctad_eora_gvc raw | match |  |
| s5-export-coverage / Senegal: TiVA | all 28 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage / Côte d'Ivoire: TiVA | all 28 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage / Senegal: Eora | all 26 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage / Côte d'Ivoire: Eora | all 26 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage / Ghana: Eora | all 26 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage / Mali: Eora | all 26 points | equal after rounding | TiVA EXGR or Eora VA_exp / wdi NE.EXP.GNFS.CD | match |  |
| s5-export-coverage takeaway+note / TiVA 88.9 (2022), mean 81.7, range 78.2-90.1; Eora 50.4 (2015), mean 57.3, range 43.5-68.4; GHA mean 38.5 (26.8-48.1); MLI mean 19.9 (15.6-27.6) | 88.9, 81.7, 78.2-90.1; 50.4, 57.3, 43.5-68.4; 38.5, 26.8-48.1; 19.9, 15.6-27.6 | 88.88, 81.75, 78.22-90.13; 50.39, 57.30, 43.53-68.35; 38.48, 26.81-48.10; 19.85, 15.61-27.61 | oecd_tiva + eora + wdi | match |  |
| s5-eora-gap-check / 4 rows (Eora total, WDI, coverage, BACI total, gold, gold share, verdict) | 28 values | all equal | eora raw + wdi NE.EXP.GNFS.CD + BACI clean | match |  |
| s5-sources-disagree / 6 rows (TiVA and Eora from raw, World Bank rows from data/clean/gvc_wb_country_year.csv) | 6 rows | all equal | oecd_tiva + eora raw + WB GVC clean + wdi | match | World Bank GVC raw zip (gvc_trade.zip) is not on disk; its manifest row exists |
| s5-sources-disagree note / WB OECD-table export total = 94.6% of TiVA's (2022), 94.8% (2015); takeaway gap 7.3 points; TiVA covers 80.2% vs Eora 50.4% (2015) | 94.6, 94.8, 7.3, 80.2, 50.4 | 94.64, 94.76, 7.35, 80.18, 50.39 | WB GVC clean + oecd_tiva + eora + wdi | match |  |
| s5-forwardness-country / Senegal: OECD tables (1995-2022) | all 28 points | equal after rounding | data/clean/gvc_wb_country_year.csv (WB GVC, WITS) | match |  |
| s5-forwardness-country / Senegal: Eora tables (1990-2015) | all 26 points | equal after rounding | data/clean/gvc_wb_country_year.csv (WB GVC, WITS) | match |  |
| s5-forwardness-country / Côte d'Ivoire: OECD tables (1995-2022) | all 28 points | equal after rounding | data/clean/gvc_wb_country_year.csv (WB GVC, WITS) | match |  |
| s5-forwardness-country / Côte d'Ivoire: Eora tables (1990-2015) | all 26 points | equal after rounding | data/clean/gvc_wb_country_year.csv (WB GVC, WITS) | match |  |
| s5-forwardness-country / OECD negative 28/28 (-0.15 in 2022), Eora positive 26/26 (0.46 in 2015), OECD 2015 -0.12; 2022 rank 47 of 80, 8 of 8; CIV 0.22 | 28/28, -0.15, 26/26, 0.46, -0.12, 47/80, 8/8, 0.22 | 28/28, -0.152, 26/26, 0.464, -0.118, (47, 80), (8, 8), 0.219 | WB GVC clean | match |  |
| s5-wb-sectors-table / 19 sector rows (>=1% of exports, by GVC-related trade) | 19 rows | all equal (19 sectors in data) | data/clean/gvc_wb_sector.csv | match |  |
| s5-wb-sectors-table takeaway / top 3 = 45.8% of GVC-related trade; economy-wide 37.2% | 45.8, 37.2 | 45.76, 37.19 | WB GVC clean | match |  |
| s5-forwardness-sectors / 19 bars sorted; 10 upstream, 8 downstream, 1 middle; metal ores 0.76, accommodation -0.97, refined -0.73, food -0.56 | 19, 10, 8, 1 | bars equal: True; 10, 8, 1 | WB GVC clean | match |  |
| s5-sectors-table / 11 rows (shares 2022 and 1995, foreign content, exports, DVA) | 11 rows | all equal | oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table / the 10 rows are the top 10 of the 50 base industries by 2022 exports | ["C10T12", "C20", "G", "C19", "M", "B07", "A01", "C13T15", "C241_2431", "J61"] | ["C10T12", "C20", "G", "C19", "M", "B07", "A01", "C13T15", "C241_2431", "J61"] | oecd_tiva industry (base codes from data/clean/gvc_sector.csv) | match |  |
| s5-sectors-table note / top 10 industries cover 78.2%; iron and steel TiVA 2.8% (184 m) vs BACI HS 72-73 2.9% (204 m) 2022 | 78.2, 184, 2.9, 204 | 78.25, 184, 2.91, 204 | oecd_tiva industry + BACI clean | match | 78.2 is the unrounded sum (the 10 rounded shares shown add to 78.4) |
| s5-sectors-foreign-content / 20 bars | 20 bars | all equal | oecd_tiva industry | match |  |
| s5-forward-foreign-industries / 9 rows (FEXGR_DVA share by foreign exporting base industry; USD = share x gross exports); rows = top 8 base industries | 9 rows | all equal; top 8 base industries ['C242_2432', 'C10T12', 'C20', 'C19', 'C13T15', 'C26', 'G', 'C241_2431'] | oecd_tiva/tiva2025_mainsh_industry_ssa.csv (FEXGR_DVA by ACTIVITY) | match | row names mapped to TiVA base-industry codes by the checker |
| s5-forward-foreign-industries takeaway / eight industries carry 50.1% of 18.5% | 50.1 | 50.08 | oecd_tiva | match |  |

### s5_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s5.md L27 + takeaways / participation 1995 rank 35 of 80; low 33.5% in 2016 | 35 of 80; 33.5 (2016) | (35, 80); 33.54 (2016) | oecd_tiva mainsh | match |  |
| s5 takeaways L13 / TiVA identity: max gap between published FVA share and FVA/gross exports 0.0035 points | 0.0035 | 0.0035 | oecd_tiva mainsh vs mainlv | match |  |
| s5 takeaways L16 / WB GVC-related trade 2,321 on WB exports 6,240 (94.6% of TiVA's 2022 total) | 2321, 6240, 94.6 | 2321, 6240, 94.64 | data/clean/gvc_wb_country_year.csv + oecd_tiva | match |  |
| s5.md L61 / CIV forwardness 0.22 (2022), 18 of 80, 5 of 8 (1 = most upstream) | 0.22, 18/80, 5/8 | 0.219, (18, 80), (5, 8) | data/clean/gvc_wb_country_year.csv (WB GVC, OECD tables) | match |  |

### s6

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s6-rank-exclusions / 24 named centres and hubs left out, United Kingdom kept in | 24 named + GBR kept | 24 named; GBR row: ['kept in'] | chart table (names checked against WIR text below) | match |  |
| s6-inflows-usd / Senegal | all 23 points | equal after rounding | unctadstat/US_FdiFlowsStock.csv (Flow, Inward, Senegal 686) | match |  |
| s6-inflows-usd takeaway / 52.5 (2003), 4,790.0 (2023), fell 31% to 3,318.7 (2024), 2025 36.6 | 52.5, 4790.0, 31%, 3318.7, 36.6 | 52.495, 4789.997, 30.72%, 3318.671, 36.577 | unctadstat | match |  |
| s6-inflows-gdp / Senegal | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Côte d'Ivoire | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Ghana | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Mali | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Benin | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Burkina Faso | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Guinea-Bissau | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Niger | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Togo | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Cabo Verde | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / The Gambia | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Guinea | all 21 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Liberia | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Nigeria | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Sierra Leone | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp / Sub-Saharan Africa (sum of economies) | all 23 points | equal after rounding | unctadstat inward flows / wdi NY.GDP.MKTP.CD | match |  |
| s6-inflows-gdp takeaway / avg 1.6 (2003-2014), peak 15.6 (2023), 10.3 (2024), avg 6.9 (2015-2024) vs SSA 1.9; rank 2024 8 of 144, 4 of 40 | 1.6, 15.6, 10.3, 6.9, 1.9, 8/144, 4/40 | 1.576, 15.604 (max year 2023), 10.316, 6.920, 1.888, (8, 144), (4, 40) | unctadstat + wdi GDP + SP.POP.TOTL | match |  |
| s6-inflows-gdp rank block / global 8 of 144, regional 4 of 40 (2024) | 8/144, 4/40 | (8, 144), (4, 40) | unctadstat + wdi | match |  |
| s6-inflows-gdp note / SSA sum covers 45 of 48 economies in 2024, 45 in 2025; SEN 2025 36.6m, 0.10% of GDP | 45/48, 45, 36.6, 0.10 | 45/48, 45, 36.577, 0.0988 | unctadstat + wdi | match |  |
| s6-inflows-gdp note / UNCTAD's published % of GDP differs by 0.05+ points in 2019-2024; largest 2023 (15.6 vs 13.7) | 2019-2024; 15.6 vs 13.7 | years with gap >= 0.05: [2019, 2020, 2021, 2022, 2023, 2024]; 2023 ours 15.60 vs UNCTAD 13.67; largest gap year 2023 | unctadstat 'Percentage of Gross Domestic Product' column | match |  |
| s6-inflows-gdp note / UNCTAD vs WDI BoP (BX.KLT.DINV.CD.WD): differ in 2003-2011, by up to 123.4m (2005); agree within 0.1% in 2012-2025 | 123.4 (2005), within 0.1% | max /diff/ 2003-2011 123.36 in 2005; max rel diff 2012-2025 0.0056% over 14 years | unctadstat + wdi BX.KLT.DINV.CD.WD | match |  |
| s6-inflows-gdp + s6-inflows-usd notes / IMF Regional Economic Outlook: Senegal 2025 net FDI 3.3% of GDP | 3.3 | 3.310865047724 | imf/datamapper/imf_datamapper_BFD_GDP.json | match | IMF series is net FDI; the note's wording says so |
| s6-inward-stock-gdp / Senegal | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Côte d'Ivoire | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Ghana | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Mali | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Benin | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Burkina Faso | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Guinea-Bissau | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Niger | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Togo | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Cabo Verde | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / The Gambia | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Guinea | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Liberia | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Nigeria | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Sierra Leone | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp / Sub-Saharan Africa (sum of economies) | all 23 points | equal after rounding | unctadstat inward stock / wdi GDP | match |  |
| s6-inward-stock-gdp takeaway+rank / 64.1 (2024), 19.3 (2015), rank 35 of 144, 10 of 41; SSA 37.9 | 64.1, 19.3, 35/144, 10/41, 37.9 | 64.130, 19.303, (35, 144), (10, 41), 37.936 | unctadstat + wdi | match |  |
| s6-inward-stock-gdp note / UNCTAD 2022 stock 13,184.3m; published % differs by 0.05+ in 2019-2025 | 13184.3; 2019-2025 | 13184.347; [2019, 2020, 2021, 2022, 2023, 2024, 2025] | unctadstat | match |  |
| s6-outflows-gdp / Senegal | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Côte d'Ivoire | all 19 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Ghana | all 19 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Mali | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Benin | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Burkina Faso | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Guinea-Bissau | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Niger | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Togo | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Cabo Verde | all 19 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / The Gambia | all 14 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Guinea | all 18 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Liberia | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Nigeria | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Sierra Leone | all 1 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp / Sub-Saharan Africa (sum of economies) | all 23 points | equal after rounding | unctadstat outward flows / wdi GDP | match |  |
| s6-outflows-gdp takeaway+rank+note / avg 0.36 (2015-2024) vs SSA 0.32; 81.0m in 2024 = 2.4% of inflows; rank 71 of 124, 11 of 31; 2024 alone 81 of 131, 17 of 35 | 0.36, 0.32, 81.0, 2.4, 71/124, 11/31, 81/131, 17/35 | 0.3604, 0.3202, 81.050, 2.442, (71, 124), (11, 31), (81, 131), (17, 35) | unctadstat + wdi (avg rank: economies with all 10 years; population rule in 2024) | match |  |
| s6-outflows-gdp note / UNCTAD's published % within 0.05 points of ours in every year | < 0.05 | max gap 0.0327 | unctadstat | match |  |
| s6-outward-stock-gdp / Senegal | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Côte d'Ivoire | all 22 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Ghana | all 19 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Mali | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Benin | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Burkina Faso | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Guinea-Bissau | all 19 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Niger | all 22 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Togo | all 19 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Cabo Verde | all 17 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / The Gambia | all 6 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Guinea | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Liberia | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Nigeria | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp / Sub-Saharan Africa (sum of economies) | all 23 points | equal after rounding | unctadstat outward stock / wdi GDP | match |  |
| s6-outward-stock-gdp takeaway+rank+note / 3.5% (2024), 1,110.9m, rank 86 of 129, 12 of 32; UNCTAD 2022 990.9m; published % differs 0.05+ in 2019-2025 | 3.5, 1110.9, 86/129, 12/32, 990.9, 2019-2025 | 3.453, 1110.910, (86, 129), (12, 32), 990.851, [2019, 2020, 2021, 2022, 2023, 2024, 2025] | unctadstat + wdi | match |  |
| s6-greenfield-ma / Announced greenfield projects (value) | all 23 points | equal after rounding | unctad_wir/wir26_tab14.xlsx (Senegal row) | match |  |
| s6-greenfield-ma / Net cross-border M&A sales (value) | all 23 points | equal after rounding | unctad_wir/wir26_tab05.xlsx (Senegal row) | match |  |
| s6-greenfield-ma takeaway+note / 2016-2025: 134 projects, 9.5bn; 17 net M&A deals, 0.6bn; top year 2019 (2,112m); M&A positive 2007, 2013, 2020-2021, 2024; negative 2010, 2016; deals without value 2003, 2005, 2008, 2014, 2018-2019, 2022, 2025 | 134, 9.5bn, 17, 0.6bn, 2019 2112 | 134, 9519.0, 17, 596.20, 2019 2112.02; pos [2007, 2013, 2020, 2021, 2024]; neg [2010, 2016]; no value [2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025] | wir26 tab14, tab17, tab05, tab07 | match |  |
| s6-greenfield-ma-peers / 5 rows x 6 values (2016-2025 sums) | 30 values | all equal | wir26 tab14, tab17, tab05, tab07 + wdi GDP | match |  |
| s6-greenfield-ma-peers rank / greenfield % of GDP 2016-2025: 37 of 142, 16 of 41 (our rule); all economies 47 of 178, 18 of 46 (rank table) | 37/142, 16/41, 47/178, 18/46 | rule(pop 2025) (37, 142), (16, 41); rule(pop 2024) (37, 142), (16, 41); all (47, 178), (18, 46) | wir26 tab14 + wdi GDP + SP.POP.TOTL | match | unmapped WIR rows (aggregates or non-WB names): 34 |
| s6-rank-table / 9 rows x (value + 4 ranks) | 45 values | all equal | unctadstat + wir26 tab14 + wdi GDP + SP.POP.TOTL | match | our rule: drop population < 1m (WDI, rank year; end year for averages) and the 24 named centres; all economies: every non-aggregate with data |
| s6-rank-exclusions takeaway+note / 2024 inflows: all 20 of 192 -> rule 8 of 144; 12 economies above Senegal left out (incl. CYM, GUY, HKG, LUX); SSA 4 of 45 -> 4 of 40; rule removes 48 of 192 (41 population, 7 named); 15 of 24 named under the population cut | 20/192, 8/144, 12, 4/45, 4/40, 48 = 41 + 7, 15 of 24 | (20, 192), (8, 144), 12 ['ATG', 'CYM', 'GRD', 'GUY', 'HKG', 'LUX', 'MDV', 'MLT', 'PLW', 'SGP', 'SUR', 'VCT'], (4, 45), (4, 40), 48 = 41 + 7, 15 of 24 | unctadstat + wdi | match | Guyana is above Senegal but has 0.83m people, so it falls under the population cut, not the named-centre list |
| s6-outward-destinations note / 2016-2025: 12 greenfield projects abroad worth 75.0m; 4 net acquisitions worth 43.3m | 12, 75.0, 4, 43.3 | 12, 75.00, 4, 43.32 | wir26 tab13, tab16, tab06, tab08 | match |  |

### s6_imf

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| BCEAO 2024 annex parse / DI liabilities 2023 and 2024, net 2024, debt 2024 (million CFA) | 2,905,467.1; 2,012,260.8; -1,963,116.8; 1,694,593.4 | 2905467.1, 2012260.8, -1963116.8, 1694593.4 (position-table flows: equity 317667.4, new equity 259953.7, debt 1694593.4) | bceao/bceao_bdp_peg_senegal_2024.pdf p.56-57, p.64 | match |  |
| s6-inflows-by-instrument / New equity | all 22 points | equal after rounding | imf/imf_bop_di_flows.csv (L_NIL_T D_F5A, D_F5B, D_FL) 2003-2023; BCEAO 2024 annex / WDI PA.NUS.FCRF 2024 | match |  |
| s6-inflows-by-instrument / Reinvested earnings | all 22 points | equal after rounding | imf/imf_bop_di_flows.csv (L_NIL_T D_F5A, D_F5B, D_FL) 2003-2023; BCEAO 2024 annex / WDI PA.NUS.FCRF 2024 | match |  |
| s6-inflows-by-instrument / Intercompany debt | all 22 points | equal after rounding | imf/imf_bop_di_flows.csv (L_NIL_T D_F5A, D_F5B, D_FL) 2003-2023; BCEAO 2024 annex / WDI PA.NUS.FCRF 2024 | match |  |
| s6-inflows-by-instrument takeaway / debt 3.8% of inflows 2003-2014; >50% every year since 2019; peak 88.2% (2023); 84.2% (2024); 2019-2023 debt 11.1bn vs new equity 1.6bn | 3.8, >50 since 2019, 88.2 (2023), 84.2, 11.1, 1.6 | 3.76, min 2019-2024 61.1, max 88.18 in 2023, 84.21, 11.081, 1.593 | imf BOP + BCEAO | match |  |
| s6-inflows-by-instrument note / WDI rate 606.35 (2024); BCEAO 2023 total converts to 4,790.0m vs IMF 4,790.0m | 606.35, 4790.0, 4790.0 | 606.3453, 4790.00 (rate 606.570), 4790.00 | wdi PA.NUS.FCRF + BCEAO + imf BOP | match |  |
| s6-flows-by-sector / 8 bars = BCEAO sector debt inflows / total; values in note (406.3, 354.8, 298.1, 222.1, 159.5, 125.7 from p.44 text; 94.4, 33.7 from chart 22 labels) | 8 bars | text values {'Hydrocarbons': 406.3, 'Telecommunications services': 354.8, 'Mining': 298.1, 'Industry': 222.1, 'Construction': 159.5, 'Energy': 125.7}; bars equal: True | BCEAO 2024 report p.44 text + p.45 chart 22 (labels read from the rendered page) | match |  |
| s6-flows-by-sector note+subtitle / sum 1,694.6bn = debt line; 2,794.8m US$ at WDI 2024 rate; 84.2% of gross FDI inflows (2,012.3bn); net FDI 1,963.1bn | 1694.6, 2794.8, 84.2, 2012.3, 1963.1 | 1694.6 (debt line 1694.6), 2794.78, 84.21, 2012.3, 1963.1 | BCEAO 2024 annex + WDI PA.NUS.FCRF | match |  |
| s6-flows-by-sector takeaway + s6-fdi-motives rows / hydrocarbons 24.0, telecoms 20.9; extractives 41.6; market-seeking 37.8; industry 13.1; fishing+services 7.6 | 24.0, 20.9, ['41.6', '37.8', '13.1', 'not identified', '7.6'] | 23.98, 20.94, 41.57, 37.77, 13.11, 7.56 | BCEAO 2024 | match |  |
| s6-debt-share-stock / Senegal | all 22 points | equal after rounding | imf IIP L_P D_FL/(D_F5+D_FL) 2003-2021; DIP official 2022; BCEAO 2024 annex positions 2023-2024 | match |  |
| s6-debt-share-stock / Côte d'Ivoire | all 8 points | equal after rounding | imf/imf_iip_di_positions.csv (L_P) | match |  |
| s6-debt-share-stock / Ghana | all 19 points | equal after rounding | imf/imf_iip_di_positions.csv (L_P) | match |  |
| s6-debt-share-stock / Mali | all 21 points | equal after rounding | imf/imf_iip_di_positions.csv (L_P) | match |  |
| s6-debt-share-stock takeaway+note / 11.6 (2015) -> 73.7 (2024); CIV 43.8 (2024), GHA 20.6 (2024), MLI 42.3 (2023); 2021 DIP 55.7 vs IIP 55.7; BCEAO total exceeds equity+debt by up to 207.3bn; Ghana 2025 = 2024 x 1.41 | 11.6, 73.7, 43.8, 20.6, 42.3, 55.7/55.7, 207.3, 1.41 | 11.56, 73.73, 43.78, 20.57, 42.26 (MLI 2024: None), 55.67/55.67, gaps 207.3 and 207.3bn, GHA ratios 1.4067, 1.4067 | imf IIP + DIP + BCEAO | match |  |
| s6-stock-by-source / Senegal's own report, end-2022 | 14 bars | all equal (missing bars = not listed or confidential) | imf/imf_dip_SEN_all_indicators.csv (O, INWD_D_NETLA_FALL_ALL, 2022) | match |  |
| s6-stock-by-source / Partners' reports (derived), end-2024 | 14 bars | all equal (missing bars = not listed or confidential) | imf/imf_dip_SEN_all_indicators.csv (SCC, INWD_D_NETLA_FALL_ALL, 2024) | match |  |
| s6-stock-by-source takeaway+note / 2022 shares UK 19.9, AUS 17.2, FRA 15.1, NLD 9.7, not attributed 17.4; 2024 derived FRA 55.2, MUS 19.5; AUS 0.6m; IDN 0 (2024); confidential 2024: AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE; top 8 of each view shown | 19.9, 17.2, 15.1, 9.7, 17.4, 55.2, 19.5, 0.6 | {'GBR': 19.92, 'AUS': 17.19, 'FRA': 15.06, 'NLD': 9.7, 'TX983': 17.36}, FRA 55.22, MUS 19.52, AUS 0.6217, IDN 0.0; conf ['AUT', 'BEL', 'CHE', 'EST', 'GBR', 'HKG', 'JPN', 'SWE']; top8 O ['GBR', 'AUS', 'FRA', 'NLD', 'MUS', 'CHN', 'IDN', 'USA']; top8 SCC ['FRA', 'MUS', 'MAR', 'CHN', 'ESP', 'PRT', 'NGA', 'DZA'] | imf DIP | match |  |
| s6-stock-source-mirror / 14 rows (official vs derived, end-2022) incl. totals 12,074.4 vs 4,540.2 (2.7 times) | 14 rows | all equal; totals 12074.4 vs 4540.2 | imf DIP (O and SCC, 2022) | match |  |
| s6-stock-source-mirror takeaway / NLD reports 18.1m vs Senegal's 1,171.0m | 18.1, 1171.0 | 18.13, 1171.04 | imf DIP | match |  |
| s6-stock-source-trend / United Kingdom | all 10 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend / Australia | all 10 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend / France | all 10 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend / Netherlands | all 6 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend / Mauritius | all 6 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend / Not specified, incl. confidential | all 10 points | equal after rounding | imf DIP official (O, INWD_D_NETLA_FALL_ALL) | match |  |
| s6-stock-source-trend takeaway+note / FRA 546 -> 1,818m, share 44.5% -> 15.1%; UK 769 -> 2,405, AUS 60 -> 2,075 (2019-2022); NLD 1,171, MUS 541; totals 1,227.4 (2011), 12,074.4 (2022); no report 2013, 2015 | 546, 1818, 44.5, 15.1, 769, 2405, 60, 2075, 1171, 541, 1227.4, 12074.4 | 546.5, 1818.2, 44.52, 15.06, 769.1, 60.0, 1227.4, 12074.4; years reported [2011, 2012, 2014, 2016, 2017, 2018, 2019, 2020, 2021, 2022] | imf DIP | match |  |
| s6-outward-destinations / Senegal's own report, end-2022 | 14 bars | all equal | imf DIP (O, OTWD_D_NETAL_FALL_ALL, 2022) | match |  |
| s6-outward-destinations / Partners' reports (derived), end-2024 | 14 bars | all equal | imf DIP (SCC, OTWD_D_NETAL_FALL_ALL, 2024) | match |  |
| s6-outward-destinations takeaway+note / totals 925.5 (2022 official), 1,157.9 (2024 derived); 80% SSA, 61% WAEMU or ECOWAS; 2024 top: France, Mali, Guinea; confidential: ARG, AUS, BEL, CHE, CZE, HKG, HUN, LTU, ROU, SGP, SWE, UGA, USA; top-8 derived not in official: FRA, NER, PRT, ZMB, MUS | 925.5, 1157.9, 80, 61 | 925.52, 1157.88, SSA 79.85 (IMF U202 group 79.8548823906106), ECOWAS-2022 61.25; top3 ['FRA', 'MLI', 'GIN']; conf ['ARG', 'AUS', 'BEL', 'CHE', 'CZE', 'HKG', 'HUN', 'LTU', 'ROU', 'SGP', 'SWE', 'UGA', 'USA']; top8 ['FRA', 'MLI', 'GIN', 'NER', 'BFA', 'PRT', 'ZMB', 'MUS']; not in official ['FRA', 'NER', 'PRT', 'ZMB', 'MUS'] | imf DIP outward | match |  |
| s6-inward-stock-gdp note + s6-outward-stock-gdp note / Senegal's IMF report end-2022: inward 12,074.4m, outward 925.5m | 12074.4, 925.5 | 12074.41, 925.52 | imf DIP official | match |  |
| s6-waemu-stock-by-sector / 8 series x 3 years (end-2021..2023 shares; other = 100 minus named) | 24 cells | all equal | bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_{2021,2022,2023}.pdf (FDI stock paragraph) | match |  |
| s6-waemu-stock-by-sector note / 2024 edition repeats every end-2023 share (sectors and equity/debt split); debt 38.1% (2021) -> 49.9% (2023) | repeats; 38.1, 49.9 | 2024 == 2023 for all: True; debt 38.1, 49.9 | BCEAO regional 2021, 2023, 2024 | match |  |
| s6-waemu-stock-by-sector takeaway+note, s6-fdi-motives / Senegal received 50.2% (2021) and 48.1% (2022) of the bloc's gross FDI inflows; extractives 35.7 -> 52.6 | 50.2, 48.1, 35.7, 52.6 | 50,2, 48,1, 35.7, 52.6 | BCEAO regional 2021, 2022, 2023 | match |  |

### s6_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s6.md L15, takeaways 6.1 / peers' 2015-2024 average inflows: CIV 1.7%, GHA 4.0%, MLI 2.8% of GDP | 1.7, 4.0, 2.8 | {"CIV": 1.667, "GHA": 3.973, "MLI": 2.762} | unctadstat + wdi GDP | match |  |
| s6.md L33, takeaways 6.2 / UNCTAD-named hubs (NLD, LUX, HKG, SGP, MUS) hold 15.6% of the stock in Senegal's 2022 report | 15.6 | 15.57 ({'NLD': np.float64(1171.0), 'LUX': np.float64(69.7), 'HKG': np.float64(7.6), 'SGP': np.float64(91.1), 'MUS': np.float64(540.6)}) | imf DIP official 2022 | match |  |
| s6.md L79, takeaways 6.5 / UK and Australia were the investors that grew fastest 2019-2022 (Senegal's own reports) | GBR, AUS | largest increases: [('AUS', np.float64(2015.4)), ('GBR', np.float64(1635.9)), ('NLD', np.float64(1171.0)), ('MUS', np.float64(540.6))] | imf DIP official | match | fastest = largest increase in million US$; also the largest growth ratios among big holders |
| takeaways L34 / UK's own figure confidential 2009-2014, 2016, 2018-2024; zero 2015; published 2017. Australia confidential 2009, 2012-2023; zero 2010-2011; published 2024 | as stated | GBR {2009: 'C', 2010: 'C', 2011: 'C', 2012: 'C', 2013: 'C', 2014: 'C', 2015: 0.0, 2016: 'C', 2017: 112.1454, 2018: 'C', 2019: 'C', 2020: 'C', 2021: 'C', 2022: 'C', 2023: 'C', 2024: 'C'}; AUS {2009: 'C', 2010: 0.0, 2011: 0.0, 2012: 'C', 2013: 'C', 2014: 'C', 2015: 'C', 2016: 'C', 2017: 'C', 2018: 'C', 2019: 'C', 2020: 'C', 2021: 'C', 2022: 'C', 2023: 'C', 2024: 0.6217} | imf DIP derived (SCC) | match |  |
| takeaways L36 / IMF IIP for Senegal ends in 2021, IMF BOP in 2023 | 2021, 2023 | 2021, 2023 | imf IIP + BOP raw | match |  |
| s6.md L122, takeaways L30 / UNCTAD vs IMF BOP: differ 2003-2011 by up to 123.4m (2005); agree within 0.1% from 2012 | 123.4 (2005), 0.1% | vs IMF D_F: max /diff/ 123.36 in 2005; max rel 2012-2023 0.0056% | unctadstat + imf BOP | match | vs WDI the 2005 gap is 123.4 (block s6); vs IMF it is 123.3, inside rounding of the 'up to' wording |
| takeaways L40 / South Sudan has UNCTAD inflows only from 2012 | 2012 | first year 2012 | unctadstat | match |  |
| s6 text + chart notes / BCEAO 2019 report PDF p.38: subsidiaries in gold and oil exploration and production | p.38 | pattern found on PDF pages [38] | bceao/bceao_bdp_peg_senegal_2019.pdf | match |  |
| s6 text + chart notes / BCEAO 2020 report PDF p.16: oil and gas projects | p.16 | pattern found on PDF pages [16, 22, 23, 24, 25, 38, 39, 44, 49] | bceao/bceao_bdp_peg_senegal_2020.pdf | match |  |
| s6 text + chart notes / BCEAO 2021 report PDF p.17: mostly oil and gas projects | p.17 | pattern found on PDF pages [16, 17, 21, 23, 36, 37, 42] | bceao/bceao_bdp_peg_senegal_2021.pdf | match |  |
| s6 text + chart notes / BCEAO 2022 report PDF p.16: hydrocarbon projects | p.16 | pattern found on PDF pages [16, 36, 41, 45] | bceao/bceao_bdp_peg_senegal_2022.pdf | match |  |
| s6 text + chart notes / BCEAO 2022 report PDF p.41: banks, hotels and mining | p.41 | pattern found on PDF pages [41] | bceao/bceao_bdp_peg_senegal_2022.pdf | match |  |
| s6 text + chart notes / BCEAO 2024 report PDF p.44: Sangomar debt repayment, Boto, GTA, digital strategy | p.44 | pattern found on PDF pages [11, 17, 21, 23, 24, 25, 26, 30, 33, 39, 44, 49] | bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s6 text + chart notes / BCEAO 2024 report PDF p.25: Woodside, MODEC and Subsea7 | p.25 | pattern found on PDF pages [25] | bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s6 text / BCEAO links telecoms flows to the national digital strategy (2024 report, PDF p.44) | p.44 | found on p.44: True | bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |

### s7

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s7-tariff-ranks / 6 rows x (value, global rank, SSA rank, ties, 2 medians) | 36 values | all equal | wto_tariff_profiles/TariffProfilesSummary_E.zip + TradeSummary_E.zip (M49 codes; SSA via pycountry + regions.csv) | match | ranks: 1 + number strictly better (ties share the best rank) |
| s7-tariff-ranks note / 132 economies (120 with 2025, 12 with 2024); 14 have no bound schedule; SSA 36 of 48 | 132 (120+12), 14, 36/48 | 132 ({2025.0: 120, 2024.0: 12}), 14, 36/48 | TariffProfilesSummary_E.zip | match |  |
| s7-tariff-ranks + s7-tariff-peers rank block / 95 of 132, 10 of 36 (2025, 1 = lowest) | 95/132, 10/36 | (95, 132), (10, 36) | TariffProfilesSummary_E.zip | match |  |
| s7-tariff-peers / 5 series x 4 bars; note: 2025 tariffs, import year 2024 for SEN/CIV, 2023 for GHA/MLI; SSA medians of 36 and 30 | 20 bars | all equal; tariff/trade years {'SEN': (2025.0, 2024.0), 'CIV': (2025.0, 2024.0), 'GHA': (2025.0, 2023.0), 'MLI': (2025.0, 2023.0)}; SSA n 36, 30 | TariffProfilesSummary + TradeSummary | match |  |
| s7-bloc-members / 15 applied simple averages with year | 15 cells | all equal | TariffProfilesSummary_E.zip | match |  |
| s7-bound-applied / 4 rows x 6 values + 'no ceiling' shares (100 - binding coverage) | 27 values | all equal | TariffProfilesSummary_E.zip (all products) | match |  |
| s7-cet-bands / 4 series x 5 bands from the duty-range table (10-15% and 50%+ ranges empty); 5 distinct rates, max 35 | 20 bars | all equal; empty ranges [0.0, 0.0, 0.0, 0.0]; distinct rates 5.0, max 35.0 | wto_tariff_profiles/SN_e.pdf part A.1 + Summ_all | match |  |
| s7-cet-bands takeaway, s7-bound-applied, s7-restrictions / 20% band 43.8% of ag; 35% band 10.8% of ag subheadings, 10.3% of ag imports, 0.5% of non-ag | 43.8, 10.8, 10.3, 0.5 | 43.8, 10.8, 10.3, 0.5 | SN_e.pdf | match |  |
| s7-market-access / 10 market rows + export-weighted total row; WTO's own duty faced in top-5 markets 0.1% | 11 rows | rows equal; total row shown ['4,612', '6.6', '6.5', '0.1', '97.4'], derived ['4,612', '6.6', '6.5', '0.1', '97.4']; WTO figure 0.1 | SN_e.pdf part B + Summ_Trade col 18 | match |  |
| s7-market-access takeaway / MFN about 6.6%, after preferences about 0.1%, 97% duty-free; Mali non-ag 100% duty-free | 6.6, 0.1, 97 | 6.58, 0.13, 97.35; Mali non-ag 100.0 | SN_e.pdf | match |  |
| s7-restrictions / Mali was Senegal's top non-agricultural export market: 1,315 million US$ in 2023, all could enter duty-free | 1315, 2023, 100% | Mali 2023 1315.0 100.0 | SN_e.pdf part B | match |  |
| s7-ntm-chapters / 3 series x 7 chapters (counts); years SEN 2012, CIV 2012, GHA 2014; Mali absent | 21 bars | all equal; MLI listed: False | wits_ntm/wits_ntm_dataavailability.html | match |  |
| s7-ntm-chapters takeaway / SPS 50% of 2,575 records, TBT 4%, licences etc. 21 records (0.8%) | 50, 2575, 4, 21, 0.8 | 49.94, 2575, 4.00, 21, 0.82 | wits_ntm_dataavailability.html | match |  |
| s7-ntm-coverage / 3 series x 4 ratios (WITS summary sentences) | 12 bars | all equal | wits_ntm/wits_ntm_summary_{SEN,CIV,GHA}.html | match |  |
| s7-ntm-sectors / 15 sectors x 2 ratios (WITS SEN sector table) | 30 bars | all equal | wits_ntm/wits_ntm_summary_SEN.html | match |  |
| s7-bits-table / 29 rows: signature, entry into force, status, years to entry, WB region | 29 rows | all equal (29 of 29 navigator rows used) | unctad_iia/senegal_iia_navigator_bits.csv + data/clean/regions.csv | match | years = days/365.25 |
| s7-bits-table takeaway+note / 21 in force of 29; 10 of 21 in Europe & Central Asia; 11 signed 1997 or earlier; no new BIT since 2015 (UAE, not in force); 28 partners; none terminated; all entries into force 2016 or earlier | 21/29, 10, 11, 2015 UAE, 28, 0, <=2016 | 21/29, 10, 11, last signed 2015-10-22 United Arab Emirates (Signed (not in force)), 28, terminated 0, latest eif 2016-08-05 | unctad_iia BITs | match |  |
| s7-bits-timeline / Signed (cumulative) | all 65 points | equal after rounding | unctad_iia BITs (cumulative by signature year) | match |  |
| s7-bits-timeline / In force (cumulative, by year of entry into force) | all 65 points | equal after rounding | unctad_iia BITs (cumulative by entry-into-force year) | match |  |
| s7-bits-timeline takeaway+note / 2000s most signed (9 of 29); none since 2015; last into force Canada 2016; gap 8; median 2.8 years | 9/29, 2015, Canada 2016, 8, 2.8 | 2000s 9, last sig 2015, last eif Canada 2016, gap 8, median 2.84 | unctad_iia BITs | match |  |
| s7-bits-fdi-sources / top 10 investors (DIP official 2022): value, share, BIT status; takeaway 6 of 10 hold 51% | 10 rows; 6, 51% | all equal; 6 in force, 51.48%; total 12074.4 | imf DIP official 2022 + unctad_iia BITs | match |  |
| s7-investment-provisions / 15 TIPs (dates, status); 10 in force, 8 via ECOWAS/WAEMU/AU; BITs in force with AfCFTA parties: MUS, ZAF, TUN | 15 rows; 10, 8, 3 | rows equal; in force 10, regional 8; African BITs in force ['MUS', 'ZAF', 'TUN'] | unctad_iia/tips/senegal_iia_navigator_tips.csv + BITs | match |  |
| s7-agreements / 18 DESTA base treaties: depth (0-7) and partner counts (largest DESTA list; WAEMU 7 and ECOWAS 11 current) | 18 rows | all equal; 18 base treaties with Senegal | desta/desta_list_of_treaties_02_03.csv + desta_indices_version_02_03.csv | match |  |
| s7-agreements + s7-integration-stages / WTO RTA dates (signed, in force, inactive), EPA status, AfCFTA coverage | 13 facts | all equal | wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match |  |
| s7-agreements / Senegal is a party to AfCFTA (WTO); MUS, ZAF, TUN also parties (s7-investment-provisions) | party | Senegal listed: True; MUS/ZAF/TUN: [True, True, True] | wto_rta export | match |  |
| s7-bloc-members, s7-integration-stages / WTO lists 15 ECOWAS and 8 WAEMU members (12 ECOWAS after the 3 exits) | 15 - 3 = 12; 8 | 15 - 3 = 12; 8 | wto_rta export | match |  |
| s7-agreements / AfCFTA depth 5 (derived, not an official DESTA value) | 5 | r5_s7_desta.py: DESTA's flag rule calibrated on the 692 treaties DESTA coded (full_fta from mar_typedepth 2/3, standards from sps/tbt, investments, services, competition, iprs: 692/692 agreement; procurement needs proc_prov=2) applied to AfCFTA row 988: full FTA, standards, investment, services, IPR = 5 | desta/desta_version_02_03.csv + desta_indices_version_02_03.csv | match |  |

### s7_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s7-restrictions / groundnut export duty CFAF 15/kg in shell, 40/kg shelled, from January 2017 | para 3.38 | 1 hits at paras ['3.38']: ...4 3.2.2 Export taxes, duties and levies 3.38. Since January 2017, exit duty amoun ting to CFAF 15/kg has been imposed on exports of groundnuts in the shell and CFAF 40/kg on shelled groundnuts. 25 This measure is intended to boost local processing, to guara... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / onion imports frozen January-August, potato January-June | para 3.27 | 1 hits at paras ['3.27']: ...sfactorily. The import freeze generally occurs from January to June for potatoes and from January to August for onions. 3.28. Approval or authorization h as to be obtained to import some products (Table 3.2).... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / price-trigger import tax (TCI) on milk, juices, sugar, tomatoes, wheat flour | para 3.31 | 3 hits at paras ['3.17', '3.31']: ...nity duties and taxes (commo n report, sections 3.1.4 and 3.1.5). The special import tax (TCI) is levied on some food products when their import price falls below the trigger price (s... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / state gets free 10% stake in mining companies, up to 25% more | para 4.31 | 1 hits at paras ['4.31']: ... resources of the soil and subsoil in Senegal belong to the State, which has a right to a free 10% share in the equity capital of any exploitation company for the entire lifetime of the mi... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-bound-applied note + s7-restrictions / 115 tariff lines applied above the binding; right to renegotiate in 2015 | para 3.19 | 1 hits at paras ['3.19']: ...% to 30%. With a maximum CET at 35%, the rates applied by Senegal exceed bound levels for 115 tariff lines (common report, section 3.1.4.1). Senegal bound "other duties and taxes" on imports at 15... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / 2015 Maritime Fisheries Code: licence, observer, monofilament ban | para ['4.23', '4.27'] | 1 hits at paras ['4.27']: ...ides, among other things, for the consideration of port State measures 9, bans the use of monofilament nets, and obliges foreign vessels engaged in industrial fishing to take on board an obser... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / scrap metal export ban since May 2013 | para 3.39 | 1 hits at paras ['3.39']: ...ommon report, section 3.2.3), and to multilateral agreements it has signed. The export of scrap metal and ferrous by -products has been banned since May 2013.26 This measure is intended to guarantee supplies of scrap metal for domest ic industry. ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-restrictions / poultry import ban since 2005 | para 3.59 | 3 hits at paras ['3.59', '3.63', '4.23']: ...der. 3.59. Most of the SPS measures have not been notified to the WTO. The import of live poultry, edible poultry meat and offal, poultry products, used poultry -breeding equipment and appliances has been banned since 2005. 34 The import of one -day-old chicks for breed ing may be authorized upon submission of ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-bits-table note / WTO 2017 review: 28 BITs signed, 16 in force | para 2.28 | 1 hits at paras ['2.28']: ...n), to 14 % on gross income between CFAF 2.4 and CFAF 3 million. 2.28. Senegal has signed 28 bilateral investment treaties (BITs) of which 16 are currently in force.16 During the review period, BITs were concluded with Canada (signed in 2014, in effect s... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / free export enterprise: firms had to export 80% of output | para ['2.30', '2.25', '3.4'] | 2 hits at paras ['3.4', '4.65']: ...mpensating products. The free export enterprises regime, with the obligation to re-export 80% of output, has expired (section 2.4.3). 3.5. Customs clearance is handled through the c o... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / EFE corporate tax 15% against 30% normally | para ['2.30', '2.25', '3.4'] | 2 hits at paras ['2.25', '3.19']: ...r community provisions (common report sectio n 2). In 2013, it was readjusted from 25% to 30%, with a reduced 15% rate for free export enterprises. The minimum flat rate tax (IMF), which is payable in th... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / ZESI 2007 near Blaise Diagne airport, toll highway, weak governance | para 2.33 | 3 hits at paras ['2.33', '4.106', '4.110']: ...ncessions. The ZESI is therefore located close to a new international airport (the future Blaise Diagne International Airport), and will be linked with Dakar by a toll highway. Eligible activit... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / tax exemptions CFAF 64.0 billion in 2013 (4.8% of fiscal revenue) | para 3.44 | 2 hits at paras ['3.44', '4.17']: ...less otherwise indicated) 2009 2010 2011 2012 2013 Total exemptions 64.7 87.8 107.6 122.1 64.0 - Mining Code 18.2 60.1 82.9 102.0 41.0 - Petroleum Code 0.1 0.1 3.4 1.7 9.0 - Exempt tra... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / exemptions peaked at 122.1 billion (2012); Mining Code 41.0 billion (Table 3.3) | stated | 1 hits at pages [26]: ...on, unless otherwise indicated) 2009 2010 2011 2012 2013 Total exemptions 64.7 87.8 107.6 122.1 64.0 - Mining Code 18.2 60.1 82.9 102.0 41.0 - Petroleum Code 0.1 0.1 3.4 1.7 9.0 - Exempt transactions 3.6 7.6 8.2 3.2 n.a. - Suspension of VAT 42.8 20.0 13.3 15.2 14.0 Total, in % of fiscal revenue 6.0% 7.3% 8.4% 9.0% 4.8% n.a. Not available. Source: Information provided by... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / Law 2017-06 (January 2017): several zones, target sectors; up to 25 years, 15% tax | para 2.34 | 1 hits at paras ['2.34']: ... Enterprises approved under the ZES regime may be granted tax and customs concessions for up to 25 ye ars.23 These include: imports of goods, raw materials and equipment free of all duties and ta... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / Diass zone May 2017: CFAF 100 million, 150 direct jobs, 60% of turnover exported | para 2.35 | 1 hits at paras ['2.35']: ...nder the ZES regime. 24 The zone is dedicated to enterprises with a minimum investment of CFAF 100 million and which are able to create at least 150 direct jobs during their first year of operation. These enterprises undertake to generate at least 60... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-sez-regime / Diass 60% of turnover from exports | para 2.35 | 5 hits at paras ['1.3', '2.35', '4.11', '4.24', '4.33']: ...vered. 1.3. The Senegalese economy is largely built on services, which account for around 60 % of GDP, including public administration. The mai n commercial services are commerce, with... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7.md L145 / free zone and SEZ regimes 'the main tools for promoting exports in Senegal' | para 3.42 | 1 hits at paras ['3.42']: ...42. The free zone regime and, since 2017, the Special Economic Zone (ZES) regime, are the main tools for promoting exports in Senegal (section 2.4.3). 24 These are (tariff reference in brackets): sugar (1701); do... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7.md L145 / APIX issues approvals under the Investment Code and the EFE regime | para 2.30 | 5 hits at paras ['2.23', '2.30', '2.33', '3.67']: ...k for the supervision of businesses comprises the Ag ency for Investment and Major Works (APIX), the Senegalese Export Promotion Agency (section 3.2.2), and the SME Development and Man... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7.md L99 / Senegal notified it has no import licensing regime | para 3.26 | 3 hits at paras ['2.2', '3.26']: ...2009 Gaseous fuels - specifications for butane G/TBT/N/SEN/7, 27 August 2009 Agreement on Import Licensing Procedures (3) Notification under Article 7.3 of the Agreement on Import Licensing Proced... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7.md L99 / approval needed to import food, medicines, gold, arms | para 3.28 | 1 hits at paras ['3.28']: ...ages Import declaration for food products (DIPA) Directorate of Internal Trade Veterinary medicines Endorsement Validity: 5 years Directorate of Veterinary Services Pharmaceuticals Endorsement Validity: 5 years Directorate of Pharmacies and Medicines Gold Approval: 1 year Ministry of the Economy and Finance Arms and ammunition Authorization Ministry of the Interior ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-market-access note / end-2016: 348 Senegalese firms approved, 1,478 products | para 3.15 | 1 hits at paras ['3.15']: ...egalese Export Promotion Agency for exports going outside this area. A t the end of 2016, 348 Senegalese companies had been approved for the community preferential regime with a total of 1,478 products. 9 Online information from Cotecna, viewed at: http://www.cotecna.com/~/media/Do... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-market-access note / zone firms import inputs duty-free | para 2.34 | 1 hits at paras ['2.34']: ...sions for up to 25 ye ars.23 These include: imports of goods, raw materials and equipment free of all duties and taxes levied at the customs cordon (except for community levies); the application of a reduced 15 % corporation tax rate; an... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match |  |
| s7-market-access note / goods inside WAEMU pay the normal duty unless they originate | para ['3.24', '3.34'] | 74 hits at paras ['1.5', '2.1', '2.12', '2.19', '2.21', '3.101', '3.124', '3.17']: ...........................................................................36 3.1.3 Rules of origin ............................................................................................ | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-market-access + s7-integration-stages / rule of origin: change of 4-digit heading or 30% value added | para 3.35 | 16 hits at paras ['2.19', '3.137', '3.35', '3.66', '4.19', '4.95', None]: ...s and exemptions made necessary by relatively high corporation tax, amounting to 25 % and 30 % of the profits, as provided in the community provisions. In addition, problems of electri... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-market-access note / goods with duty-free inputs qualify only once duties paid | para 3.36 | 1 hits at paras ['3.36']: ...on or partial or total exemption from entry duty on the inputs (for example, free zones), unless the MFN duties and taxes due have been pai d. At 31 December 2015, 4,491 industrial or manufactured products from 952 WAEMU firms bene... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-market-access note / 'considerably limit its scope' | para 3.48 | 1 hits at paras ['3.48']: ... as originating, but the implementation of this provision has encountered pro blems which considerably limit its scope (section 3.1.3). Tariff preferences are also given under the "interim" Economic... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-cet-bands note / ECOWAS CET has 5 bands (0, 5, 10, 20, 35%) | para 3.43 | 11 hits at paras ['1.13', '1.8', '3.41', '3.43', '4.2', '4.29', '4.95', None]: ...here it came into force in October 2016. It comprises five bands (zero, 5 %, 10%, 20% and 35%) and replaced the WAEMU tariff, which had been in force since 2004. For 90 % of tariff li... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-cet-bands note + s7-integration-stages / CET in effect from 1 January 2015 | para 3.40 | 3 hits at paras ['3.40', '3.52', '4.43']: ...2000. 27 The ECOWAS CET has been applied by all member States since it came into force on 1 January 2015, with the exception of Guinea-Bissau, which has applied it since 30 September 2016. 20 On... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-integration-stages / goods still do not move freely: informal taxes, checkpoints | para ['2.11', '2.12'] | 2 hits at paras ['2.12', '4.15']: ...OPA) has enabled the Commission to monitor member States' efforts to reduce the number of roadblocks on the main inter -State road corridors, thereby reducing illegal trade levies. The 26 t... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-integration-stages / single currency first targeted for 2020 | para 2.16 | 9 hits at paras ['2.16', '2.19', '3.31', '3.54', '4.62', '4.92', None]: ...ber States, if needed, to adjust over a transitional period of five years until 1 January 2020. 11. This supplementary provision comprises an import adjustment tax, which allows tariff... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7.md L55 / EBA for LDCs; US can declare a country ineligible for AGOA | para ['2.21', '2.22'] | 9 hits at paras ['1.20', '2.22', '2.23', '2.26']: ...country 's share in WAEMU exports has not increased despite implementation of the African Growth and Opportunity Act ( AGOA). The Commission explains this by the low supply capacity of local companies, ... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7.md L173 / WTO 2017 review dates the WAEMU Treaty 11 January 1994 | para 2.8 | 1 hits at paras ['2.8']: ...ents the West African Monetary Union (WAMU) (section 1.2). The WAEMU Treaty was signed on 11 January 1994 by all member States except the Republic of Guinea -Bissau, which acceded to it on 5 Marc... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-bound-applied note / applied rates above 15% are international peaks (Table 3.7 notes) | page 40 | 1 hits at pages [40]: ... tariff peaks are duties exceeding three times the overall simple average applied rate. b International tariff peaks are duties that exceed 15%. c Nuisance rates are those greater than zero, but less than or equal to 2%. Note: The 2... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-agreements / Cotonou one-way EU trade preferences ended on 31 December 2007 (WTO review) | stated | 2 hits at pages [26]: ...untries (excluding South Africa) to enter on a duty -free and non -reciprocal basis up to 31 December 2007.19 Development aid is provided by the European Development Fund (EDF), to supplement the ... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |  |
| s7-agreements / West Africa EPA initialled on 30 June 2014; WTO lists it as under negotiation | 30 June 2014 | The EU would like to inform the WTO Members that on 30 June 2014 it has initialled an Economic Partnership Agreement with 16 West African States (Benin, Burkina Faso, Cape Verde, Ivory Coast, Gambia,  | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx (Remarks) | match | the WTO TPR 2017 (WAEMU report, para 2.20) says 'In June 2014, one such EPA was signed'; the site's 'initialled' follows the WTO RTA record |
| s7-agreements / CEAO signed 1973 (DESTA year, per the note's date rule) | 1973 | DESTA year 1973; BCEAO chronology (cited in the same row) dates the CEAO treaty signature to 3 June 1972, in force January 1974 (PDF p.50) | desta_list_of_treaties_02_03.csv + BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | flag | Traces to DESTA as the note's rule says, but the row's own BCEAO source gives a different signing year. Low stakes (historical row); a footnote or 'DESTA' label would remove the ambiguity |
| s7-integration-stages note / WTO factual presentation: 40% value added rule; Council of Ministers may change percentages | stated | 1 hits at pages [2]: ...he total raw material used in the production process and when the value added is at least 40% of the ex -factory price of the industrial product . T hese percentages may be modified b... | data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf | match |  |
| s7-integration-stages note / Council of Ministers may change these percentages | stated | 2 hits at pages [2, 3]: ...e ex -factory price of the industrial product . T hese percentages may be modified by the Council of Ministers. The originating status is proved by a "certificate of or igin" issued by the competent a... | data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf | match |  |
| s7-restrictions / Senegal among 7 LDCs with new investor-state cases in 2025 | page 111 | 12 hits at pages [111, 137, 138, 190, 191, 216, 218, 220]: ...ech projects (Viet Nam). Several countries also enhanced digital investment facilitation: Senegal established a digital investment platform, Mauritania expanded its digital one-stop shop,... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s7-restrictions / 2016 Mining Code: 5% royalty on raw phosphate, 1.5% on phosphoric acid; reference price since 2024 | page 138 | 10 hits at pages [138]: ...lty structure that varies by mineral and by the degree and location of processing. In the phosphate value chain, the Code applies a 5 per cent royalty to phosphate rock and a 1.5 per cen... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s7-sez-regime / 2025 New Investment Code: Strategic Investment Regime, Socially Responsible Investment regime | page 191 | 2 hits at pages [191]: ...fferentiated by location, while two special regimes introduce more selective support. The Strategic Investment Regime targets projects based on criteria such as location outside Dakar, alignment with strateg... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s7-investment-provisions note / AfCFTA Investment Protocol: BITs between parties ended within 5 years | page 171 | 15 hits at pages [101, 103, 105, 115, 146, 171, 18, 23]: ... flows to developed economies remained 13 per cent below their average over the previous 15 years. By contrast, flows to developing economies increased by 2 per cent to just above $901 bi... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s6-rank-exclusions / WIR 2026 ch. I: conduit flows through major European financial centres (Switzerland, Ireland) | page 17 | 8 hits at pages [15, 17, 179, 28, 30]: ...y 11 per cent in developed economies and by 2 per cent in developing economies. Excluding conduit flows through major European financial centres, global FDI increased 4 per cent after two... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s6-rank-exclusions / WIR 2026 ch. I: United Kingdom a large market and an investment hub | page 30 | 32 hits at pages [104, 111, 134, 137, 153, 176, 209, 21]: ... shifts in GVCs. The composition of top recipient economies shifted modestly in 2025. The United Kingdom replaced Egypt, reducing the number of developing economies in the list from 11 to 10. At... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s7-sez-regime / Senegal among early African countries with export zones (1970s) | page 164 | 10 hits at pages [101, 164, 165, 172, 228, 230, 232, 234]: ...nds 65   FDI /f_lows, top 5 host economies, 2018 (Value and change) Togo Cambodia Liberia Senegal .. -28.4% +7.9% +55.2% -11.3% Flows, by range Above $2.0 bn $1.0 to $1.9 bn $0.5 to $0.9 ... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s7-restrictions / January 2019 petroleum code: national interests and local content | page 101 | 1 hits at pages [101]: ...ndatory joint-venture arrangement, for the supply of goods and services. In January 2019, Senegal changed its petroleum code to reinforce the preservation of national interests and local content. (iii) New regulations on access to land and on other industries Several countries adopte... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions / WIR 2019 annex table 1 note a: Caribbean financial centres | page 230 | 4 hits at pages [229, 230, 233, 234]: ...9 584 214 -62 158 Caribbean a 1 567 3 551 3 412 3 416 4 377 2 979 -23 -20 133 296 137 167 Anguilla 42b 73b 79b 60b 54b 56b - -15b 11b -2b -1b -1b Antigua and Barbuda 95 b 46b 107b 81b 113b... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions / WIR 2019 ch. I: Netherlands, Luxembourg, Hong Kong, Singapore as investment hubs | page 44 | 36 hits at pages [12, 15, 152, 155, 156, 160, 165, 166]: ... and indirect bilateral FDI relationships shows the important role of regional investment hubs in intraregional FDI and in South–South FDI. Indirect investment also has implications f... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions / WIR 2019 ch. I: Mauritius plays the hub role in Africa | page 45 | 25 hits at pages [102, 154, 164, 165, 172, 173, 202, 222]: ...China) and Singapore in Asia, are often gateways for investment in the region. In Africa, Mauritius Table I.11. Top 10 FDI links by ultimate investor, estimated bilateral inward stock, 2017... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions / WIR 2019 ch. II: Cyprus a conduit for FDI from third countries | page 73 | 13 hits at pages [169, 227, 23, 231, 235, 69, 70, 71]: ...ch trebled in value to $20 billion in 2018, the highest level since 2011. Karo Resources (Cyprus) announced a Source: UNCTAD, cross-border M&A database (www.unctad.org/fdistatistics) and... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s7-bloc-members etc. / Burkina Faso, Mali and Niger leave ECOWAS on 29 January 2025 (BCEAO chronology) | page 125 | 1 hits at pages [125]: ...thème « l'Intelligence Artificielle : Opportunités et défis pour les banques centrales ». 29 janvier – Le Burkina Faso, le Mali et le Niger quittent officiellement la Communauté Économique des États de l'Afrique de l'Ouest (CEDEAO). 17 ju... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |  |
| s7-integration-stages note / WAEMU customs union from 1 January 2000 (chronology, PDF p.86) | page 86 | 1 hits at pages [86]: ...vrage en trois tomes sur l’«Histoire de l’Union Monétaire Ouest Africaine». 1er janvier – Entrée en vigueur de l'Union Douanière de l'UEMOA. Février – Mise en service du site intranet au siège de la BCEAO. Son accès a été étendu ... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |  |
| s7-agreements / CEAO succeeded UDEAO (BCEAO chronology) | stated | 1 hits at pages [50]: ...ue de l'Ouest (CEAO) qui succédera à l'Union Douanière des Etats de l'Afrique de l'Ouest (UDEAO). Ce traité entrera en vigueur en janvier 1974. 24 avril – Entrée en vigueur de l'accord ... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |  |
| s7-restrictions / Q4 2024 groundnut seed export restrictions shifted sales to crude groundnut oil (BCEAO 2024) | page 28 | 1 hits at pages [28]: ...s). Il convient de relever que la mise en œuvre, au dernier trimestre 2024, de mesures de restriction à l’exportation des graines d’arachide par les Autorités sénégalaises a conduit à une baisse modérée des ventes de graines, au p... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s7-agreements / WTO records AGOA from 18 May 2000; Senegal still a beneficiary | stated | 1 hits at pages [0]: ...-2000 52 285 410 United States of America African Growth and Opportunity Act Other PTAs 1 18-May-2000 37 340 840 See also Regional Trade Agreements (RTAs)  ... | data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html | match |  |
| s7-agreements / EU GSP (which includes EBA) listed for Senegal with no end date | stated | 1 hits at pages [0]: ...69 223 036 Canada Generalized System of Preferences - Canada GSP 1 01-Jul-1974 62 338 124 European Union Generalized System of Preferences - European Union GSP 2 01-Jul-1971 36 224 899 Japan Generalized System of Preferences - Japan GSP 1 01-Aug-1971 63 347 392 Kaz... | data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html | match | the row has a start date and no end date (the Russian GSP row, by contrast, shows one); EBA itself is a sub-scheme, not named on the page |
| s7-agreements / Senegal on the WTO least-developed-country list | stated | 1 hits at pages [0]: ...c Lesotho Liberia Madagascar Malawi Mali Mauritania Mozambique Myanmar Nepal Niger Rwanda Senegal Sierra Leone Solomon Islands Tanzania Timor-Leste Togo Uganda Yemen Zambia Four more leas... | data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html | match |  |
| s7-agreements (official text) / Senegal ratified AfCFTA on 12 March 2019 (African Union list) | stated | 1 hits at pages [1]: ...1/2019 10/02/2019 41 Sahrawi Arab Democratic Republic 21/03/2018 27/04/2019 30/04/2019 42 Senegal 21/03/2018 12/03/2019 02/04/2019 43 Seychelles 21/03/2018 08/07/2021 15/09/2021 44 Sierra Leone 02/07/2018 19/0... | data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf | match | official text, outside the approved list, labelled on the site |
| s7-agreements, s7-integration-stages (official text) / Senegal adopted its tariff schedule but has not put it into national law (AfCFTA Secretariat, Sept 2026) | not yet in national law | Sénégal in step 05 ('adopté des LPCT mais ... pas encore domestiquées'): True; in step 04 (trading): False | data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt | match | official text, outside the approved list, labelled on the site |
| s7-bloc-members, s7.md L73 (official text) / of the 15 West African countries in the bloc table, only Ghana and Nigeria trade under the AfCFTA | Ghana, Nigeria | bloc countries in step 04: ['Ghana', 'Nigeria'] | data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt | match | official text, labelled |
| s7-agreements (official text) / AGOA extended to 31 December 2028 by Public Law 119-103 | stated | 10 hits at pages [15, 6, 8]: ...xpenses’’ may be apportioned up to the rate for operations nec- essary to prepare for the 2028 Olympic Games, and for risk reduc- tion and modification of National Security Systems. SE... | data/raw/us_public_law_119_103/PLAW-119publ103.pdf | match | official text, labelled |
| s7-agreements (official text) / Public Law 119-103 approved 2 September 2026 | stated | 1 hits at pages [24]: ... Code, is amended by striking ‘‘September 30, 2026’’ and inserting ‘‘December 11, 2026’’. Approved September 2, 2026. VerDate Sep 11 2014 00:23 Sep 18, 2026 Jkt 069139 PO 00103 Frm 00024 Fmt 6580 Sfmt 6580 ... | data/raw/us_public_law_119_103/PLAW-119publ103.pdf | match | official text, labelled |
| s7-sez-regime (official text) / Law 2017-07: 3% tax on turnover inside Senegal | stated | 1 hits at pages [3]: ...aires sur le territoire douanier national, il lui est appliqué une taxe supplémentaire de 3% sur cette partie du chiffre d’affaires réalisé à l’intérieur des frontières. Toute entrep... | data/raw/sez_official/faolex_sen165641.pdf | match | official text, labelled |
| s7.md L45 / IMF SIP: AfCFTA 'remains work in progress' in WAEMU members (para 15) | stated | 1 hits at pages [0]: ...ain protocols (see Trade Law Centre, 2025 ) . 15. AfCFTA implementation, however, remains work in progress both in WAEMU members and other African countries . Some countries have already implement... | data/raw/imf_waemu_afcfta/imf_sip_2025_071_elibrary_fulltext.html | match |  |
| s7.md L59 / In 2024, 25.9% of Senegal's goods exports went to the other WAEMU members and 33.3% to ECOWAS as a whole (s3-export-destinations-blocs) | 25.9, 33.3 | chart 2024: WAEMU 25.93; WAEMU + other ECOWAS 25.93 + 7.40 = 33.33 (chart series re-derived from BACI in block s3) | BACI clean (s3 block) | match |  |
| s7 page and takeaways / sentences restating s7 chart values (tariff ranks and medians, bound shares, CET bands, market access, NTM counts and ratios, BIT and TIP counts, DESTA depth, s6 sector shares 41.6/37.8/24.0/58.4/13.1) | as stated | each equal to the re-derived values in blocks s7, s7_text and s6_imf (58.4 = (406.3+298.1+159.5+125.7)/1694.6) | WTO tariff profiles, WITS, UNCTAD IIA, DESTA, BCEAO | match |  |

### s9

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| WB MPO Senegal April 2026 / table rows parsed (CA, fiscal balance, debt, real GDP growth at market prices) | 4 rows x 6 years | {"CA": {"2023": -19.8, "2024": -12.5, "2025": -5.5, "2026": -6.2, "2027": -5.1, "2028": -5.1}, "FB": {"2023": -14.8, "2024": -13.4, "2025": -8.1, "2026": -6.7, "2027": -4.9, "2028": -4.0}, "DEBT": {"2023": 111.0, "2024": 122.7, "2025": 118.9, "2026": 118.7, "2027": 119.3, "2028": 118.2}, "G": {"2023": 4.3, "2024": 6.1, "2025": 6.7, "2026": 2.2, "2027": 2.6, "2028": 3.0}} | worldbank/docs/WB_MPO_Senegal_April2026.pdf p.2 | match |  |
| s9-current-account / Current account (IMF WEO) | all 16 points | equal after rounding | imf_datamapper_BCA_NGDPD.json | match |  |
| s9-current-account / Trade balance, goods and services (IMF Africa REO) | all 16 points | equal after rounding | imf_datamapper_BT_GDP.json | match |  |
| s9-current-account / Current account (BCEAO balance of payments) | all 6 points | equal after rounding | BCEAO 2024 report Tableau 1 (PDF p.21, read from the page image) | match |  |
| s9-current-account / Current account (World Bank MPO April 2026, with forecast) | all 6 points | equal after rounding | WB MPO Senegal April 2026 | match |  |
| s9-current-account / Côte d'Ivoire current account (IMF WEO) | all 16 points | equal after rounding | imf_datamapper_BCA_NGDPD.json | match |  |
| s9-current-account / Ghana current account (IMF WEO) | all 16 points | equal after rounding | imf_datamapper_BCA_NGDPD.json | match |  |
| s9-current-account / Mali current account (IMF WEO) | all 16 points | equal after rounding | imf_datamapper_BCA_NGDPD.json | match |  |
| s9-current-account takeaway+note+rank / 19.8 (2023), 11.5 (2024), 1.2 (2025) deficits; WB 2025 5.5; ranks 2025 95/193, 15/47 and 2023 184/193, 46/47 (1 = largest surplus); BCEAO 2024 -11.3; WB 2024 -12.5 | 19.8, 11.5, 1.2, 5.5, 95/193, 15/47, 184/193, 46/47 | -19.8, -11.5, -1.2, -5.5; 2025 ((95, 193), (15, 47)); 2023 ((184, 193), (46, 47)) | imf BCA_NGDPD + WB MPO + BCEAO | match |  |
| s9-current-account note / exports 22.8% (2023), 32.4% (2025) of GDP; terms of trade 93 (2022) -> 121 (2025); net FDI 15.4% (2023) -> 3.3% (2025) (IMF REO) | 22.8, 32.4, 93, 121, 15.4, 3.3 | 22.81, 32.45, 93.1, 120.6, 15.37, 3.31 | imf BX_GDP, TTT, BFD_GDP | match | the TTT file's base: check stated '2010 = 100' |
| s9-current-account note / TTT index is 2010 = 100 | 2010 = 100 | TTT SEN 2010 = 100 | imf_datamapper_TTT.json | match |  |
| s9-debt / Senegal (IMF WEO, general government) | all 16 points | equal after rounding | imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9-debt / Senegal (World Bank MPO April 2026, with forecast) | all 6 points | equal after rounding | WB MPO Senegal April 2026 | match |  |
| s9-debt / Côte d'Ivoire | all 16 points | equal after rounding | imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9-debt / Ghana | all 16 points | equal after rounding | imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9-debt / Mali | all 16 points | equal after rounding | imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9-debt / Sub-Saharan Africa (IMF analytical group) | all 16 points | equal after rounding | imf_datamapper_GGXWDG_NGDP.json (group SSA) | match |  |
| s9-debt takeaway+note+rank / 128% (2025) vs 80% (2019); 120.6, 136.1, 127.7 (2023-25); WB 111.0, 122.7, 118.9; rise about 48 points; ranks 2025 182/191, 45/46; 2023 180/191, 43/46 (1 = lowest) | 128, 80, 120.6/136.1/127.7, 111.0/122.7/118.9, 48, 182/191, 45/46, 180/191, 43/46 | 127.7, 79.5, 120.6/136.1/127.7, 111.0/122.7/118.9, 48.2; 2025 ((182, 191), (45, 46)); 2023 ((180, 191), (43, 46)) | imf GGXWDG_NGDP + WB MPO | match |  |
| s9-fiscal-balance / Revenue excluding grants (IMF Africa REO) | all 16 points | equal after rounding | imf_datamapper_GGRXG_GDP.json | match |  |
| s9-fiscal-balance / Overall fiscal balance (IMF WEO) | all 16 points | equal after rounding | imf_datamapper_GGXCNL_NGDP.json | match |  |
| s9-fiscal-balance / Overall fiscal balance (World Bank MPO April 2026, with forecast) | all 6 points | equal after rounding | WB MPO Senegal April 2026 | match |  |
| s9-fiscal-balance takeaway+note / revenue 19.7 (2023), 19.9 (2024), 20.3 (2025); deficit 13.7 (2024) -> 6.4 (2025) WEO | 19.7, 19.9, 20.3, 13.7, 6.4 | 19.72, 19.88, 20.31, -13.7, -6.4 | imf GGRXG_GDP + GGXCNL_NGDP | match |  |
| s9-growth-split / Real GDP growth (IMF) | all 16 points | equal after rounding | imf_datamapper_NGDP_RPCH.json | match |  |
| s9-growth-split / Non-oil real GDP growth (IMF) | all 16 points | equal after rounding | imf_datamapper_NGDPXO_RPCH.json | match |  |
| s9-growth-split / World Bank growth forecast (April 2026) | all 4 points | equal after rounding | WB MPO Senegal April 2026 (constant market prices) | match |  |
| s9-growth-split takeaway+note+rank / 6.7 (2025), 6.5 (2024); non-oil 3.0 (2024), 2.2 (2025), avg 6.2 (2015-19); oil added 3.5 and 4.5 points; ranks 21/194, 8/47; non-oil 34 of 43 SSA in REO; WB 2024 6.1 | 6.7, 6.5, 3.0, 2.2, 6.2, 3.5, 4.5, 21/194, 8/47, 34/43, 6.1 | 6.7, 6.5, 3.01, 2.23, 6.19, 3.49, 4.47, ((21, 194), (8, 47)), (34, 43), 6.1 | imf NGDP_RPCH + NGDPXO_RPCH + WB MPO | match |  |
| s9-inflation-gap / Senegal minus euro area | all 16 points | equal after rounding | worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json (country minus EMU) | match |  |
| s9-inflation-gap / Côte d'Ivoire minus euro area | all 16 points | equal after rounding | worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json (country minus EMU) | match |  |
| s9-inflation-gap / Mali minus euro area | all 16 points | equal after rounding | worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json (country minus EMU) | match |  |
| s9-inflation-gap takeaway+note+rank / gap 0.0 (2023), -1.5 (2024), -1.0 (2025); SEN 1.5% vs euro area 2.5% (2025, WDI); IMF 2025 inflation 1.4%, ranks 46/194, 11/47; 2024 16/194, 2/47 (1 = lowest) | 0.0, -1.5, -1.0, 1.5, 2.5, 1.4, 46/194, 11/47, 16/194, 2/47 | -0.007, -1.452, -1.007, 1.46, 2.47, 1.4, ((46, 194), (11, 47)), ((16, 194), (2, 47)) | wdi JSON + imf PCPIPCH | match |  |
| s9-rer-under-peg / Real effective exchange rate (IMF) | all 16 points | equal after rounding | imf EREER/ENEER rebased 2010; WDI inflation cumulated; WDI CPI index SEN/FRA | match |  |
| s9-rer-under-peg / Nominal effective exchange rate (IMF) | all 16 points | equal after rounding | imf EREER/ENEER rebased 2010; WDI inflation cumulated; WDI CPI index SEN/FRA | match |  |
| s9-rer-under-peg / Bilateral real rate vs euro area (ours, from WDI CPIs) | all 16 points | equal after rounding | imf EREER/ENEER rebased 2010; WDI inflation cumulated; WDI CPI index SEN/FRA | match |  |
| s9-rer-under-peg / Bilateral real rate vs France (check, WDI CPI indexes) | all 16 points | equal after rounding | imf EREER/ENEER rebased 2010; WDI inflation cumulated; WDI CPI index SEN/FRA | match |  |
| s9-rer-under-peg takeaway+note+rank / REER +8.2%, NEER +13.3%, bilateral -2.4% (2022-25); since 2023 REER +5.7%, bilateral -2.4%; France check 106.5, +0.3% since 2022; rank 25 of 42 SSA (1 = smallest rise) | 8.2, 13.3, -2.4, 5.7, -2.4, 106.5, 0.3, 25/42 | 8.22, 13.30, -2.40, 5.72, -2.39, 106.55, 0.34, (25, 42) | imf EREER/ENEER + WDI | match |  |
| s9-ghana-real-rate / Ghana, real effective exchange rate (IMF) | all 21 points | equal after rounding | imf EREER/ENEER rebased to first full oil year | match |  |
| s9-ghana-real-rate / Ghana, nominal effective exchange rate (IMF) | all 21 points | equal after rounding | imf EREER/ENEER rebased to first full oil year | match |  |
| s9-ghana-real-rate / Senegal, real effective exchange rate (IMF) | all 7 points | equal after rounding | imf EREER/ENEER rebased to first full oil year | match |  |
| s9-ghana-real-rate / Senegal, nominal effective exchange rate (IMF) | all 7 points | equal after rounding | imf EREER/ENEER rebased to first full oil year | match |  |
| s9-ghana-real-rate takeaway+note / GHA REER 100 -> 65.0 (-35.0%), NEER 100 -> 43.2 (-56.8%) 2010-15; inflation 11.8% (2011-15) after 13.4% (2005-09); GHA REER +27.1% in 2025 | 65.0, -35.0, 43.2, -56.8, 11.8, 13.4, 27.1 | 65.04, -34.96, 43.22, -56.78, 11.84, 13.42, 27.08 | imf EREER/ENEER/PCPIPCH | match |  |
| s9-sector-shares / Manufacturing | all 16 points | equal after rounding | worldbank/wdi_NV.*.json (SEN) | match |  |
| s9-sector-shares / Agriculture, forestry and fishing | all 16 points | equal after rounding | worldbank/wdi_NV.*.json (SEN) | match |  |
| s9-sector-shares / Services | all 16 points | equal after rounding | worldbank/wdi_NV.*.json (SEN) | match |  |
| s9-sector-shares takeaway+note / manufacturing 17.0 (2015), 14.5 (2023), 13.2 (2025); services 51.4, 49.6, 46.3; agriculture 14.3, 17.4, 17.1 | as stated | 17.04 14.54 13.20; 51.44 49.59 46.33; 14.28 17.41 17.08 | wdi JSON | match |  |
| s9-what-to-watch / BCEAO primary income balance -5.5% of GDP (2024), -3.7% (2023) | -5.5, -3.7 | -5.51, -3.71 | BCEAO 2024 Tableau 1 (page image) | match |  |
| s9-ghana-before-after / 11 IMF and WDI rows x 5 cells (averages over the stated windows; effective rates rebased 2010 = 100) | 55 cells | all equal | imf WEO/REO + wdi JSON | match | SEN oil rents window has data for [2019, 2020, 2021] |
| s9-ghana-before-after takeaway+note / GHA revenue +2.4 points in 2011; debt 33% (2010) -> 54% (2015); non-oil growth 4.8 (2012-15) vs 6.2 before; GHA debt peak 92.7% (2022), 48.8% (2025); manufacturing 5.7% (2012) -> 11.6% (2013) | 2.4, 33, 54, 4.8, 6.2, 92.7, 48.8, 5.7, 11.6 | 2.37, 32.9, 53.9, 4.78, 6.16, max (2022, 92.7), 48.8, 5.66, 11.59 | imf + wdi | match |  |
| s9-ghana-oil-exports note / WDI oil rents GHA 0.4% (2010) -> 5.1% (2011) | 0.4, 5.1 | 0.39, 5.08 | worldbank/wdi_NY.GDP.PETR.RT.ZS_2000-2025.json | match |  |
| s9-ghana-oil-exports note / WDI fuel share puts Ghana's 2011 share at 40.4% | 40.4 | 40.42 | worldbank/wdi_TX.VAL.FUEL.ZS.UN_2000-2025.json | match |  |
| s9-what-to-watch / readings repeat values re-derived above (inflation gap, REER 101.1 and +8.2%, rank 25/42, bilateral 97.7, non-oil growth, manufacturing, revenue, debt 127.7 and ranks, WB 118.9 and 118.2, CA, primary income) | 13 rows | REER 2025 101.09; bilateral 2025 97.71; WB debt 2028 118.2 | as above | match |  |

### s9_trade

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s9-export-mix / Crude oil (HS 2709) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Petroleum gas (HS 2711) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Refined petroleum products (HS 2710) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Other fuels (rest of HS 27) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Fish (HS 03) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Gold and precious metals (HS 71) | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix / Everything else | all 7 points | equal after rounding | BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711) | match |  |
| s9-export-mix takeaway / crude+gas 0.4% (2023), 13.6% (2024) BACI, 28.5% (2025, Senegal's report); total 10.0bn (2025); non-oil 4.2, 4.3, 5.7bn (2023-25, Senegal's report) | 0.4, 13.6, 28.5, 10.0, 4.2, 4.3, 5.7 | 0.41, 13.62, 28.47, 9.974, 4.182, 4.257, 5.674 | BACI clean + comtrade previews | match |  |
| s9-export-mix note / BACI 2024 total 6.83bn, crude 0.92bn; Senegal's report 6.31, 0.76bn; crude alone 13.5% (2024 BACI), 26.4% (2025 report); HS 271113 >= 98.7% of HS 2711 every year 2019-2024 | 6.83, 0.92, 6.31, 0.76, 13.5, 26.4, 98.7 | 6.828, 0.919, 6.310, 0.764, 13.45, 26.37, min 98.72 | BACI clean HS6 + comtrade | match |  |
| s9-ghana-oil-exports / Ghana (BACI) | all 20 points | equal after rounding | BACI clean trade_world_hs2 (GHA) | match |  |
| s9-ghana-oil-exports / Senegal (BACI to 2024, Senegal's own report for 2025) | all 7 points | equal after rounding | BACI clean trade_world_hs2 (SEN 2019-2024) + comtrade 2025 (AG2 27 / TOTAL) | match |  |
| s9-ghana-oil-exports takeaway+note / GHA 2.0 (2010) -> 21.9 (2011); 9.3-26.5 over 2011-2024; gold top chapter 14 of 14 years, fuels none; non-fuel 5.1bn (2005-09) -> 14.0bn (2012-15); HS 7108 >= 98.2% of ch.71; gold+cocoa 66.9-83.3%; SEN 18.7 (2023), 31.0 (2024), 43.2 (2025) | 2.0, 21.9, 9.3-26.5, 14/14, 5.1, 14.0, 98.2, 66.9-83.3, 18.7, 31.0, 43.2 | 2.00, 21.89, 9.28-26.55, gold top 14/14 (fuel top 0), 5.077, 13.987, min 7108 share 98.21, 66.90-83.33, 18.71, 31.04, 43.23 | BACI clean hs2/hs4 + comtrade | match | non-fuel values in billion US$ |
| s9-ghana-before-after / rows 1-2 (HS27 share of goods exports; exports other than fuels, bn US$), 10 cells | ['3.9', '21.9', '19.6', '17.0', '43.2'] / ['5.1', '11.8', '14.0', '4.6', '5.7'] | [np.float64(3.91), np.float64(21.89), np.float64(19.64), np.float64(17.04), 43.23] / [np.float64(5.08), np.float64(11.83), np.float64(13.99), np.float64(4.63), 5.66] | BACI clean + comtrade 2025 | match | window averages of yearly values |
| s9-oil-destinations / crude (9 bars) and fish (7 bars) by partner, million US$ (BACI 2024) | 16 bars | all equal | BACI clean trade_sen_hs6 (2024, exports) | match | crude 'All others' = partners below 0.5% of crude; fish 'All others' = rest of fish total |
| s9-oil-destinations takeaway+note / crude: total 919m, 13 partners; China 63.5, Europe 27.6, US 8.2, SSA 0.7, NLD 9.4, ESP 8.3, ITA 3.5; fish: total 422m, Europe 40.2, SSA 38.5, CIV 23.9 | 919, 13, 63.5, 27.6, 8.2, 0.7, 9.4, 8.3, 3.5; 422, 40.2, 38.5, 23.9 | 918.6, 13, 63.49, 27.62, 8.18, 0.71, 9.42, 8.32, 3.52; 422.0, 40.17, 38.52, 23.90 | BACI clean (Europe = World Bank Europe & Central Asia region; SSA = World Bank region) | match | 'Europe' for fish is the World Bank Europe & Central Asia region (includes Turkey 3.2m and Georgia 0.2m, excludes Malta); a geographic Europe gives 39.4% instead of 40.2% |

### s9_monthly

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s9-monthly-ramp / crude oil, billion FCFA | 45 months | all 40 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-ramp / LNG, billion FCFA | 45 months | all 21 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-ramp / other petroleum products, billion FCFA | 45 months | all 45 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-tonnes / crude exports, thousand tonnes | 45 months | all 40 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-tonnes / LNG exports, thousand tonnes | 45 months | all 21 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-tonnes / crude imports, thousand tonnes | 45 months | all 45 values equal (blanks match) | data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month) | match |  |
| s9-monthly-ramp takeaway / crude near zero until Sep 2024; 2025 cargo months 36 to 303 bn; crude+LNG 28.3% of 2025 exports, 34.5% Jan-Sep 2026 | Sep 2024; 36-303; 28.3; 34.5 | first month crude > 10% of exports 2024-09; 2025 min 36.3 max 303.1; 28.32; 34.54 | ANSD bulletins (values) | match |  |
| s9-monthly-ramp note / pre-first-oil crude 10.7 bn (Jun-Dec 2023), 8.4 bn (Jan-May 2024); Jun-Aug 2024 2.2, 0.2, 0.5; Sep 2024 117.5 bn and 333 kt; Jul 2024 other products 163.5 bn at 549 FCFA/kg vs 556 (Jun), 553 (Aug), crude Sep 2024 353; LNG first positive May 2025 | 10.7, 8.4; 2.2/0.2/0.5; 117.5, 333; 163.5, 549, 556, 553, 353; May 2025 | 10.70, 8.38; 2.23/0.20/0.53; 117.46, 333.1; 163.52, 549, 556, 553, 353; LNG first 2025-05 (9.0 bn, 36 kt) | ANSD bulletins | match | unit values computed as value / net weight from the same postings |
| s9-monthly-tonnes takeaway+note / 2025 crude 5.12 Mt (1,528 bn FCFA); Jan-Sep 2026 4.29 Mt vs 3.79 Mt (+13.1%), value +33.0%, value per kg +17.5%; refinery crude imports 1.32, 1.18, 1.42 Mt (2023-2025) | 5.12, 1528, 4.29, 3.79, 13.1, 33.0, 17.5, 1.32, 1.18, 1.42 | 5.120, 1528.0, 4.288, 3.790, 13.13%, 32.97%, 17.54%, [1.318, 1.175, 1.421] | ANSD bulletins (weights and values) | match |  |
| s9-monthly-ramp note / December 2025 total exports exist in two posted versions; chart uses the one posted in June 2026 (the most recent); oil lines agree in both | two versions; June 2026 posting used | total by bulletin (posting month) [('bmsce_2025_12.pdf', '2026-06', 695686.0), ('bmsce_2026_01.pdf', '2026-06', 695686.0), ('bmsce_2026_02.pdf', '2026-04', 825274.0), ('bmsce_2026_03.pdf', '2026-05', 825274.0)]; oil lines (crude, other, LNG) [('bmsce_2025_12.pdf', 106259.0, 90425.0, None), ('bmsce_2026_01.pdf', 106259.0, 69529.0, 20896.0), ('bmsce_2026_02.pdf', 106259.0, 69529.0, 20896.0), ('bm... | ANSD bulletins 2025_12 .. 2026_03 + upload months from data/MANIFEST.csv URLs | match | the first posting (bulletin 2025_12) counts LNG inside 'other petroleum products'; later postings split it out, so crude and other+LNG are what must agree |

### s9_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s9-timeline / 12 January 1994: CFA franc devalued 50% | stated | 1 hits at pages [77]: ...(UEMOA). 12 janvier – Changement de parité du franc CFA par rapport au franc français. Le franc CFA est dévalué de 50% par rapport au franc français. La décision a été annoncée dans la nuit du 11 janvier 1994... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |  |
| s9-timeline / 1 January 1999: euro peg 655.957 | stated | 1 hits at pages [0]: ...ation du FCFA 12 janvier 1994 1 FCFA = 0,01 FF Arrimage du FCFA à l’euro 1er janvier 1999 655,957 FCFA = 1 euro Convertibilité garantie en franc français par le Trésor Français ; possible... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match |  |
| s9-timeline / 2014 oil discovery in the SNE field | stated | 1 hits at pages [5]: ... 40 Trillion cubic feet (Tcf) of gas (most of it shared with Mauritania) were discovered. In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field. This was followed by gas discoveries in 2016 and 2017 in the waters near the Senegal-Mau... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-timeline / 2016 GTA gas, shared with Mauritania | stated | 1 hits at pages [8]: ...ity). Second, large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016. The GTA area is shared between Senegal and Mauritania. Petrosen, the Senegalese national... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-timeline / 2019 local content law (Loi n.2019-04), BCEAO Box 3 printed p.8 | stated | 1 hits at pages [25]: ...role, un vecteur de souveraineté et de transformation économique” Depuis l’adoption de la Loi n°2019-04 sur le contenu local dans le secteur des hydrocarbures, le Sénégal a méthodiquement installé un dispositif pou... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-timeline / January 2019: production expected to start in 2022 | stated | 1 hits at pages [5]: ...troduction 1. Substantial oil and gas discoveries have recently been made in Senegal, and production is expected to start in 2022. Between 2014 and 2017, oil and gas reserves worth about 1 billion barrels of oil and 40 ... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-timeline / IMF Table 1: Cairn 40%, Woodside 35%, FAR 15%, Petrosen 10% | stated | 1 hits at pages [8]: ...es Block Operator Partners Well / field Estimated reserves1 Expected FID 2 Sangomar Block Cairn Energy PLC (40%) ● Woodside (35%)● FAR (15%)● Petrosen (10%) SNE-1 well Oil : 530 mio barrels Gas: 1.3 Tcf 2019H1 FAN-1 well Oil: 330 mio barrels N/A ... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-timeline / IMF Table 1: Kosmos 30%, BP 60%, Petrosen 10% | stated | 2 hits at pages [8]: ...ell Oil: 330 mio barrels N/A Saint Louis off-shore profond Block (Greater Tortue deposit) Kosmos (30%) ● BP (60%)● Petrosen (10%) Grand Tortue / Ahmeyim (GTA) Gas: 15 Tcf Dec-18 Marsouin Gas: 5 Tcf N/A Teranga Gas: 5 Tc... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-timeline / 2022 hydrocarbon revenue law (CR 23/250 Annex IV) | stated | 1 hits at pages [54]: ...e gradually bringing down public debt below the regional ceiling of 70 percent of GDP. 1. In 2022, the law on the management of hydrocarbons created a new fiscal framework to ensure debt sustainability, intergenerational wealth sharing, and macroeconomic stabil... | data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf | match |  |
| s9-timeline / 26 June 2023 board approval (PR 24/226) | stated | 1 hits at pages [0]: ...(RSF) of SDR 242.70 million (about US$320 million). The EFF/ECF and RSF arrangements were approved by the IMF Executive Board on June 26, 2023. End-of-mission statement summarizes preliminary findings; staff will prepare a report fo... | data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html | match |  |
| s9-timeline / Dec 2023: oil production delayed in Sangomar (CR 23/435) | stated | 1 hits at pages [12]: ...gure 4. Implications of the Revised Hydrocarbon Production Profile on the Macro Framework Oil production is expected to be delayed in the Sangomar field…. …as well as in the GTA field…. …reducing oil revenue in 2024-25… …and lowering oil and ... | data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf | match |  |
| s9-timeline / Woodside, MODEC, Subsea7: more than 775 bn FCFA local spending (BCEAO 2024) | stated | 1 hits at pages [25]: ... croissante des revenus réinjectés dans l’économie nationale. A Sangomar, les partenaires Woodside, MODEC et Subsea7 totalisent plus de 775 milliards de francs CFA (≈ 1,28 milliard de dollars US, 1,18 milliards d’euros) de dépenses locales... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-timeline / first oil 11 June 2024 (BCEAO 2024) | stated | 1 hits at pages [25]: ...pétrolière et gazière. 1. Un impact macroéconomique tangible L’année 2024, marquée par le First Oil de Sangomar (11 juin) et l’ouverture du premier puits de Grand Tortue Ahmeyim (GTA, 31 décembre), en fournit la... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-timeline / first GTA well 31 December 2024 (BCEAO 2024) | stated | 1 hits at pages [25]: ...e 2024, marquée par le First Oil de Sangomar (11 juin) et l’ouverture du premier puits de Grand Tortue Ahmeyim (GTA, 31 décembre), en fournit la première mesure pleinement observable. En effet, les projets Sangomar et G... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-timeline / Court of Auditors report published 12 February 2025 (PR 25/282) | stated | 1 hits at pages [0]: ...ugust 19-26, 2025, to discuss corrective measures following the Court of Auditors' report published on February 12, 2025. The mission engaged with the authorities on actions needed to address the misreporting c... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match |  |
| s9-timeline + s9-debt / central government debt revised 74.4 -> 111.0% of GDP at end-2023 (PR 25/282) | stated | 1 hits at pages [0]: ...iliation exercise that led the authorities to revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023. At end-2024, the revised debt statistics show central government debt reached 118.8 perc... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match |  |
| s9-debt note / 118.8% at end-2024 (PR 25/282) | stated | 1 hits at pages [0]: ...t end-2023. At end-2024, the revised debt statistics show central government debt reached 118.8 percent of GDP. The Court of Auditors’ report confirmed significant data misreporting for... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match |  |
| s9-timeline + s9-growth-split + s9-monthly-tonnes / WB: 'as hydrocarbon production, already at capacity, eases from its 2025 peak' | stated | 1 hits at pages [2]: ...owth is forecasted to slow to 2.2 percent in 2026 and average 2.8 percent over 2027–2028, as hydrocarbon production, already at capacity, eases from its 2025 peak and fiscal consolida- tion weighs on domestic activity. Inflation is expected to average ... | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |  |
| s9-timeline / 1 Sep 2026 SLA: financial envelope about US$2.2 billion (PR 26/282) | stated | 1 hits at pages [0]: ...ials Proposed arrangement: 36-month arrangement under The Extended Credit Facility (ECF). Financial envelope: about US$2.2 billion (SDR 1,537.1 million, or 475 percent of quota). Program period: 2026–29. The IMF-supporte... | data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt | match |  |
| s9-growth-split note / 'In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year' (PR 26/282) | stated | 1 hits at pages [0]: ...ion entered its first full year. Non-hydrocarbon GDP growth eased to 2.2 percent in 2025. In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year, supported by strong private consumption. Inflation: Inflation remained within the target... | data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt | match |  |
| s9-growth-split note / BCEAO 2024 growth 6.1% | stated | 6 hits at pages [16, 18, 23, 34, 49]: ...onomie. 7. Au Sénégal , la croissance du Produit Intérieur Brut (PIB) réel a progressé de 6,1% contre 4,3% en 2023, tirée par le dynamisme du secteur secondaire (+18,7%), en liaison av... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-fiscal-balance note / IMF staff deficit 13.4% (2024) and 6.4% (2025) (PR 26/216) | stated | 1 hits at pages [0]: ...n by oil exports and import compression. The overall fiscal deficit narrowed sharply from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025. Fiscal and debt vulnerabilities remain elevated. Risks and extern... | data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt | match |  |
| s9-fiscal-balance note / CR 19/28: hydrocarbon revenue 0.5% of GDP (2022), 0.9% (2023) | stated | 2 hits at pages [12, 45]: ... Total revenues including grants 19.1% 19.5% 19.6% 20.1% 20.3% of which hydrocarbon - - - 0.5% 0.9% 1.6% Source: IMF Staff calculations. Table 3. Integrating oil and gas in the Macro-frame... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-fiscal-balance note / CR 19/28 para 35: about 1.5% over 25 years, around 3% at the 2030 peak | stated | 2 hits at pages [22, 5]: ...s expected to make up not more than 5 percent of GDP. Fiscal revenues would average about 1.5 percent of GDP over a 25-year period and about 3 percent of GDP when production peaks. Given the relatively small gains in rev... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-fiscal-balance note / CR 19/28: around 3% at the 2030 peak | stated | 2 hits at pages [15, 22]: ...t of Table 3). With production expected to start in 2022 and build-up to full capacity by 2030, fiscal revenues are projected to grow from ½ percent of GDP to about 3 percent, and to steadily decline until the end of the production horizon (Figure 5, left panel). ... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-fiscal-balance note / CR 19/28 Table 3: 1.6% a year on average over 2024-2040 | stated | 1 hits at pages [12]: ...carbon projects (typically presented in a format as in Table 4). 2019 2020 2021 2022 2023 2024-40 (avg) National Accounts Nominal GDP (FCFA billion) 14,524 15,924 17,268 19,653 21,921 of ... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-fiscal-balance note / CR 23/250 Annex IV: at least 10% of oil and gas revenue to the intergenerational fund | stated | 1 hits at pages [54]: ...a stabilization fund to shield fiscal policy from volatility in resource revenues, and an intergenerational fund to ensure a fair distribution of resource wealth across generations; (iii) a revenue sharing rule, with at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year, and (iv) a cei... | data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf | match |  |
| s9-ghana-real-rate note / WB 2018: 'two large depreciations against the U.S. dollar (34 percent in 2014 and 16 percent in 2015)' (PDF p.26) | page 26 | 1 hits at pages [26]: ...r the past few years, as is evidenced by two large depreciations against the U.S. dollar (34 percent in 2014 and 16 percent in 2015). Pressure on Ghana’s flexible exchange rate regime has persisted over the years with con... | data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf | match |  |
| s9-ghana-real-rate note / BCEAO: CFA franc up 27.9% against the cedi over 2024 | stated | 1 hits at pages [20]: ...ur une année, le FCFA s'est apprécié face au naira nigérian (+140,7 %), au cedi ghanéen (+27,9 %), au dalasi gambien (+11,5 %) et au dollar libérien (+9,9 %). En revanche, il s’est dépré... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-ghana-oil-exports note / WB 2018: 'the same year in which Ghana started oil production in commercial quantities' | stated | 1 hits at pages [13]: ...ture sector experienced its lowest growth (0.8 percent) in more than two decades in 2011, the same year in which Ghana started oil production in commercial quantities. In contrast, the industrial sector grew by over 41 percent in the same year. Since then,... | data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf | match |  |
| s9-ghana-before-after note / WB PID: first oil expected in late 2010 | stated | 1 hits at pages [2]: .... The first phase of development will produce 120,000 barrels per day of oil, starting in late 2010. A second phase of development is being planned that could potentially bring total produc... | data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf | match |  |
| s9-ghana-before-after note / WB 2018: 'This could be an early sign of Dutch Disease in the economy' | stated | 1 hits at pages [18]: ...in its T erms of T rade started in 2011 when Ghana started oil production (Figure 1.1.4). This could be an early sign of Dutch Disease in the economy. However, this could have also been exacerbated by the sharp decline in public spending o... | data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf | match |  |
| s9-ghana-before-after note / WB June 2024 SEU: 'countries like Ghana have experienced fiscal challenges' | stated | 1 hits at pages [21]: ...nvestment. This exuberance must be tempered by the reality of the ‘resource curse,’ where countries like Ghana have experienced fiscal challenges, including budget mismanagement and increased debt due to premature spending and borrowin... | data/raw/worldbank/T1.6/wb_seu_2024_06.pdf | match |  |
| s9-oil-destinations note / BCEAO: crude volume China 65.0%, Italy 16.2%, Netherlands 9.0%, Spain 8.3% | stated | 1 hits at pages [30]: ..., les exportations de pétrole brut sont majoritairement destinées à la Chine, qui absorbe 65,0% du volume exporté, suivie de l’Italie (16,2%), des Pays-Bas (9,0%) et de l’Espagne (8,3%). Graphique 14 : Exportations de la production de Sangomar par zone géographique (%) Sour... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-current-account note / BCEAO CA 11.3% (2024) vs 19.8% (2023) of GDP | stated | 1 hits at pages [19]: ...érieurs , le Sénégal a enregistré une amélioration sensible du déficit du compte courant (11,3% du PIB contre 19,8% en 2023), sous l’effet d’une atténuation du déficit de la balance des biens et services e... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9-ghana-oil-exports note / IMF: 2025 is oil production's first full year | stated | 1 hits at pages [0]: ...owth: Senegal’s overall economy grew by 6.7 percent in 2025 as oil production entered its first full year. Non-hydrocarbon GDP growth eased to 2.2 percent in 2025. In the first quarter of 2026, n... | data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt | match |  |
| s9-waemu-inflation / 9 series x 4 periods (2023-2025 averages, Sep 2026 y/y) | 36 bars | all equal | bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf Tableau 2.3.2.1 (PDF p.60) | match |  |
| s9-waemu-inflation takeaway / 2025: 1.4% vs WAEMU 0.0%, rank 7 of 8; Sep 2026: 1.0% vs 1.9%, rank 2 of 8 (1 = lowest) | 7/8, 2/8 | (7, 8), (2, 8) | BCEAO bulletin | match |  |

### s9_text2

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| s9.md L3, L119, what-to-watch note / 19 months of production in the annual data (Jun 2024 - Dec 2025), 28 months in ANSD's monthly data (to Sep 2026); ten years from the 2014 discovery to first oil; Ghana and Senegal 14 years apart | 19, 28, 10, 14 | 19, 28, 10, 14 | arithmetic on BCEAO's first-oil date (11 June 2024) and the data ends | match |  |
| s9.md L15 / CR 19/28 PDF page 5: 2014 SNE discovery | page 5 | 1 hits at pages [5]: ... 40 Trillion cubic feet (Tcf) of gas (most of it shared with Mauritania) were discovered. In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field. This was followed... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9.md L15 / CR 19/28 PDF page 8: GTA gas 2016 | page 8 | 1 hits at pages [8]: ...ity). Second, large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016. The GTA area is shared between Senegal and Mauritania. Petrosen, the Senegalese national... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9.md L21 / BCEAO crude volume destinations on printed p.13 (PDF p.30; printed = PDF - 17 as on Tableau 1, PDF p.21 = printed 4) | page 30 | 1 hits at pages [30]: ..., les exportations de pétrole brut sont majoritairement destinées à la Chine, qui absorbe 65,0% du volume exporté, suivie de l’Italie (16,2%), des Pays-Bas (9,0%) et de l’Espagne (8,3%). Graphique 14 : ... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s9.md L23, L155 / BCEAO March 2026 monetary policy report, PDF p.44: 'le démarrage des expéditions de gaz naturel liquéfié au Sénégal' | page 44 | 1 hits at pages [44]: ...duite par l’entrée en pleine production des unités pétrolières au Niger et au Sénégal, le démarrage des expéditions de gaz naturel liquéfié au Sénégal ainsi que l’accroissement des capacités des unités déjà existantes en Côte d’Ivoire. La b... | data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf | match |  |
| s9.md L155 / that sentence is in paragraph 112 | page 44 | 1 hits at pages [44]: ...ds au quatrième trimestre 2025, après un niveau de 3.636,6 milliards noté un an plus tôt. 112. Sur l'année 2025, le déficit du compte courant en pourcentage du PIB est ressorti à 2,0%, en baisse de 3,7 pdp par rapport à 2024. Cette atténuation découle essentiellement de l’amélioration des termes de l’échange et de la hausse des volumes d’hydrocarbures induite par l’entr... | data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf | match | paragraph 112 opens 'Sur l'annee 2025' and contains the LNG phrase |
| s9.md rank table L138 / IMF WEO 2024 inflation 0.8% | 0.8 | 0.8 | imf_datamapper_PCPIPCH.json | match |  |
| s9.md L93 / project document dated November 2010 | stated | 1 hits at pages [1]: ...nvironment Category [ ] A [ ] B [X] C [ ] FI [ ] TBD (to be determined) Date PID Prepared November 22, 2010 Date of Appraisal Authorization September 20, 2010 Provisional date of Board Approval Dec... | data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf | match |  |
| s9.md L93 / the Jubilee field expected to produce from late 2010 | stated | 6 hits at pages [1, 2]: ...g a major transformation following the discovery of a large oil and associated gas field, Jubilee, in deepwater about 60 km offshore. The Jubilee field Public Disclosure Authorized Public... | data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf | match |  |
| s9.md L17 / Court of Auditors: end-2023 debt 99.7% of GDP (same fact as s1-timeline-events) | 99.7 | found in data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf p.4 (block s1 manual rows) | worldbank PID P510613 | match |  |
| s9.md L51 / bilateral real rate 100.1 in 2023 (chart value 100.1007, re-derived in block s9) | 100.1 | 100.10 (WDI inflation cumulated) | wdi JSON | match |  |
| s9.md L77, takeaways L48 / BCEAO Box 3: about 864 billion FCFA of local spending by Sangomar and GTA (printed p.8 = PDF p.25) | page 25 | 1 hits at pages [25]: ...a première mesure pleinement observable. En effet, les projets Sangomar et GTA ont généré près de 864 milliards de francs CFA (≈ 1,43 milliard de dollars US, 1,32 milliard d’euros) de dépenses locales, dont plus de ... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |

### gravity

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| gravity-coefficients note / sample: 201 partners, 4362 partner-years, 907 (21%) zeros, 0.19% of exports dropped | 201, 4362, 907 (21%), 0.19% | 201, 4362, 907 (20.8%), 0.19% | BACI clean bilateral totals + wdi GDP + WB API coordinates | match |  |
| gravity-coefficients / log partner GDP (current US$) | ["0.77 (0.07)***", "0.82 (0.07)***", "0.72 (0.08)***"] | ["0.77 (0.07)***", "0.82 (0.07)***", "0.72 (0.08)***"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / log distance, Dakar to partner capital (km) | ["-2.37 (0.21)***", "-1.17 (0.34)***", "-0.61 (0.32)*"] | ["-2.37 (0.21)***", "-1.17 (0.34)***", "-0.61 (0.32)*"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / Shares a land border with Senegal (5 partners) | ["", "2.25 (0.73)***", "2.48 (0.43)***"] | ["", "2.25 (0.73)***", "2.48 (0.43)***"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / France, former colonial power (1 partner) | ["", "2.30 (0.14)***", "0.41 (0.14)***"] | ["", "2.30 (0.14)***", "0.41 (0.14)***"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / ECOWAS member (14 partners in 2003-2024, the 15 members minu | ["", "2.62 (0.70)***", "0.72 (0.48), p = 0.14"] | ["", "2.62 (0.70)***", "0.72 (0.48), p = 0.14"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / WAEMU member, also CFA franc common currency (7 partners) | ["", "1.60 (0.39)***", "1.61 (0.32)***"] | ["", "1.60 (0.39)***", "1.61 (0.32)***"] | re-estimated (statsmodels OLS clustered by partner, PPML GLM Poisson clustered; France row HC1) | match |  |
| gravity-coefficients / observations, partners, R squared | 3455/3455/4362; 193/193/201; 0.39/0.45/0.61 | 3455/3455/4362; 193/193/201; 0.39/0.45/0.61 | re-estimated | match |  |
| gravity-coefficients takeaway / 8.2%, -10.5%, doubling -55%, exp: 9.47, 10.00, 13.71, 4.94, 67.7; PPML border ~12x, WAEMU ~5x; 2.5 x Feyrer's -0.46 | 8.2, -10.5, -55, 9.47, 10.00, 13.71, 4.94, 67.7, 12, 5, 2.5 | 8.15, -10.52, -55.4, 9.47, 10.00, 13.71, 4.94, 67.7, 11.9, 5.0, 2.53 | re-estimated | match | -1.12, -1.46 (class slide 8) and Feyrer -0.46 (slide 27) are class figures, not data, not re-derived |

### gravity2

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| gravity-distance-elasticity-by-year / Senegal, size and distance only (comparable to class slide 8) | all 22 points | equal after rounding | re-estimated yearly OLS, HC1 | match |  |
| gravity-distance-elasticity-by-year / 95% band, lower | all 22 points | equal after rounding | re-estimated yearly OLS, HC1 | match |  |
| gravity-distance-elasticity-by-year / 95% band, upper | all 22 points | equal after rounding | re-estimated yearly OLS, HC1 | match |  |
| gravity-distance-elasticity-by-year / Senegal, full model (border, France, ECOWAS, WAEMU added) | all 22 points | equal after rounding | re-estimated yearly OLS, HC1 | match |  |
| gravity-distance-elasticity-by-year takeaway / range -2.85 to -1.86; yearly mean core -2.41, full -1.23; 5.2 x Feyrer | -2.85, -1.86, -2.41, -1.23, 5.2 | -2.851, -1.862, -2.405, -1.225, 5.15 | re-estimated | match |  |
| gravity-peer-distance-elasticity / bars SEN, CIV, GHA, MLI | -2.374, -2.647, -2.321, -1.562 | {"SEN": -2.374, "CIV": -2.647, "GHA": -2.321, "MLI": -1.562} | re-estimated (each country as exporter, clustered SE) | match |  |
| gravity-peer-distance-elasticity note / SE, 95% CI, GDP elasticity, R2, N per exporter | {"SEN": [-2.37, 0.21, -2.78, -1.96, 0.77, 0.39, 3455], "CIV": [-2.65, 0.24, -3.12, -2.18, 1.07, 0.5, 3466], "GHA": [-2.32, 0.19, -2.69, -1.95, 1.32, 0.56, 3347], "MLI": [-1.56, 0.32, -2.18, -0.94, 0.93, 0.33, 2861]} | {"SEN": [-2.374, 0.21, -2.78, -1.96, 0.77, 0.39, 3455], "CIV": [-2.647, 0.24, -3.12, -2.18, 1.07, 0.5, 3466], "GHA": [-2.321, 0.19, -2.69, -1.95, 1.32, 0.56, 3347], "MLI": [-1.562, 0.32, -2.18, -0.94, 0.93, 0.33, 2861]} | re-estimated | match |  |
| gravity-peer-distance-elasticity note / CIV point labelled Yamoussoukro sits at Abidjan; Mali point 115 km from Bamako | Yamoussoukro label at Abidjan coordinates; 115 km | CIV capitalCity Yamoussoukro at (5.332, -4.0305), 1 km from Abidjan (5.336, -4.027); MLI (13.5667, -7.50034) is 117 km from Bamako (12.639, -8.003) | data/raw/wdi/country_metadata.json (reference city coordinates typed by the checker) | match | Abidjan and Bamako reference coordinates are the checker's own, used only for this sanity check |
| gravity-distance-scatter / 157 points (distance km, exports US$ m, 2024) | 157 points | all equal (largest distance gap 0.07 km, an Earth-radius convention) | re-derived panel | match |  |
| gravity-distance-scatter takeaway+note / R2 11%, slope -1.81 (HC1 0.34), five nearest GMB, GNB, MRT, CPV, GIN; ECOWAS 0.5% of partner GDP, 33% of exports | 0.11, -1.81, 0.34, [GMB, GNB, MRT, CPV, GIN], 0.5, 33 | 0.109, -1.812, 0.335, ['GMB', 'GNB', 'MRT', 'CPV', 'GIN'], 0.53, 33.42 | re-derived panel | match |  |
| gravity-partner-residuals / 20 partners x 2 models (ratio = exp(mean log residual) 2020-2024, top 20 by exports, >=3 positive years) | 40 bars | all equal; same 20 partners: True | re-estimated pooled OLS | match |  |
| gravity-partner-residuals / main product shares 2020-2024: AUS 98.2 (HS 71), IND 76.4 ('HS 28, Inorganic and organic chemicals'), ARE 96.1 (HS 71) | 98.2, 76.4, 96.1 | {"AUS 71": 98.2, "IND 28": 76.4, "IND 28+29": 76.4, "ARE 71": 96.1} | BACI clean trade_sen_hs6.parquet | match | India's 76.4% is HS 28 plus 29 if the HS 28 figure differs; the label reads 'HS 28, Inorganic and organic chemicals' |
| gravity-partner-residuals title / AUS 403x, IND 185x, ARE 93x; MLI 86.0->1.5, CIV 17.6->1.5, BFA 14.3->1.3 | 403, 185, 93, 86.0/1.5, 17.6/1.5, 14.3/1.3 | {"AUS": [402.9, 125.2], "IND": [184.8, 112.4], "ARE": [93.3, 84.8], "MLI": [86.0, 1.5], "CIV": [17.6, 1.5], "BFA": [14.3, 1.3]} | re-estimated | match |  |
| gravity-predicted-vs-observed / 157 points (predicted, observed US$ m) | 157 points | all equal | re-estimated pooled full OLS incl. 2024 year effect | match |  |
| gravity-predicted-vs-observed takeaway / R2 0.45; 34 above 10x, 30 below 10x; MLI 1.6x, CHN 64.0x, IND 119.0x | 0.45, 34, 30, 1.6, 64.0, 119.0 | 0.455, 34, 30, {'MLI': np.float64(1.6), 'CHN': np.float64(64.0), 'IND': np.float64(119.0)} | re-estimated | match |  |

### gravity_text

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| gravity.md L22-26 / PPML: doubling distance -35%, border 11.9x, WAEMU 5.0x | 35, 11.9, 5.0 | 34.5, 11.92, 4.99 | re-estimated PPML (r5_gravity.py) | match |  |
| gravity takeaways L57 / PPML ECOWAS p 0.1354 (z 1.493); distance p 0.0591 (z -1.887) | 0.1354, 1.493, 0.0591, -1.887 | 0.1354, 1.493, 0.0591, -1.887 | re-estimated PPML, cluster by partner (statsmodels default correction) | match | p depends on the small-sample correction (the takeaway says so); z and p compared at that precision |
| gravity.md L54 + takeaways / crude 919 m (2024) vs at most 34 m a year 2003-2023, small crude in 19 of 21 years | 919, 34, 19 of 21 | 918.6, 33.6, 19 of 21 | BACI clean trade_sen_hs6.parquet | match |  |
| gravity takeaways L49 / vs WDI merchandise 2003-2024: exports +8% (median), imports 13% to 39% | +8; 13 to 39 | exports median 8.2 (range -16.2 to 39.4); imports 12.9 to 38.9 | BACI clean + wdi TX/TM.VAL.MRCH.CD.WT | match |  |
| gravity takeaways L50 / dropped 0.19% of exports; largest Other Asia nes 0.11%, Gibraltar 0.05% | 0.19, 0.11, 0.05 | 0.188; {'Other Asia, nes': 0.113, 'Gibraltar': 0.046, "Dem. People's Rep. of Korea": 0.024} | BACI clean + WB coordinates + WDI GDP | match |  |
| gravity.md L55 + takeaways / 14 partners without coordinates, 0.15% of 2002-2024 trade (17 and 0.88% if HKG, ISR, MAC are counted) | 14, 0.15; 17, 0.88 | 14, 0.148; 17, 0.879 | BACI clean trade_sen_partner_year.csv + WB API coordinates | match |  |
| gravity takeaways L53 / DESTA entry 367_1 (ECOWAS withdrawal Mauritania, 2000) at line 603 | line 603 | [[603, "\"367_1\",367,\"Economic Community Of West African States (ECOWAS) withdrawal Mauritania\",\"withdrawal\",0,2000,,\"English\",7,\"Africa\",0,,204,854,132,384,270,288,624,"]] | data/raw/desta/desta_list_of_treaties_02_03.csv | match |  |
| gravity-coefficients, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity.md, home / class benchmarks: slide 8 distance -1.12 (2000), -1.46 (2024), importer GDP 0.98, 1.00, R2 0.77, 0.63; slide 27 Feyrer -0.46 | as stated | slide 8: 'year 2000: R2 = 0.77 ... -1.12 log dist ... 0.98 log GDPi'; 'year 2024: R2 = 0.63 ... -1.46 log dist ... 1.00 log GDPi'; slide 27: 'alpha = -0.46**' | class deck 51 CAS_EC_391_gravity.pdf (EC391 materials, read-only; not a data file, so not in MANIFEST) | match | class material, quoted for comparison only |

### app

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| app/src / hard-coded numbers in page code | comments and method text | numbers in app/src are code comments or examples (rank.ts, figure.ts, tableColumns.ts, Chart.tsx, noteLead.ts, PageParts.tsx) or method statements equal to checked values (24 named centres, 1 million people, 8 TiVA Sub-Saharan economies, LPI 2018, $3.00 and $2.15 lines, Public Law 119-103, Law 2017-07, BACI from 2003) | app/src (r5_app_nums.py) | match |  |

### rules

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| G1.3 / every chart whose axis or units are '% of GDP' cites WDI (GDP basis) or states the D2 exception in its note | 17 charts | WDI-based: ['s3-current-account', 's3-exports-imports-gdp', 's3-goods-balance-peers', 's3-openness', 's3-openness-rank', 's3-services-balance-peers', 's4-resource-rents', 's6-greenfield-ma-peers', 's6-inflows-gdp', 's6-inward-stock-gdp', 's6-outflows-gdp', 's6-outward-stock-gdp', 's6-rank-table', 's9-sector-shares']; D2 exception stated: ['s9-current-account', 's9-debt', 's9-fiscal-balance']; n... | charts/*.json | match | s6 shares recomputed on WDI GDP in block s6; s9 exceptions are D2 (IMF/WB/BCEAO own ratios, footnoted) |
| D2 / s9-current-account footnotes its non-WDI GDP basis | footnote |  This chart is an exception, with each source's own ratio on its own GDP: WDI's current account series for Senegal stops in 2023 (chart s3-current-account), the IMF and World Bank series here come onl | charts/s9-current-account.json | match | D2 allows the exception for section 9 debt and current account ratios |
| D2 / s9-debt footnotes its non-WDI GDP basis | footnote |  This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved files give these debt series only as shares of GDP, not as amounts in a currency. | charts/s9-debt.json | match | D2 allows the exception for section 9 debt and current account ratios |
| D2 / s9-fiscal-balance footnotes its non-WDI GDP basis | footnote |  This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved IMF and World Bank files give these revenue and balance series only as shares of GDP, | charts/s9-fiscal-balance.json | match | D2 allows the exception for section 9 debt and current account ratios |
| G3.4 (D2 widened) / s9-what-to-watch shows IMF and World Bank % of GDP readings; G3.4 asks for the source-GDP footnote on every section 9 chart | 4 rows with % of GDP | note states the GDP basis: False (only the BCEAO primary-income ratio says its GDP: 'divided by BCEAO's nominal GDP') | charts/s9-what-to-watch.json | flag | Wording/rule gap, not a wrong number: the debt (127.7%), current account (-1.2%, -5.5%) and revenue (20.3%) readings are IMF/World Bank ratios on their own GDP, as their source charts footnote |
| G1.4 / s6 FDI flow and stock charts with 2025 points say 'preliminary' and set preliminary_x (lighter 2025 style) | 5 charts | {"s6-inflows-gdp": [true, [2025], true], "s6-inflows-usd": [true, [2025], true], "s6-inward-stock-gdp": [true, [2025], true], "s6-outflows-gdp": [true, [2025], true], "s6-outward-stock-gdp": [true, [2025], true]} | charts/s6-*.json | match | s6-greenfield-ma (announced projects and net M&A deals, not balance of payments FDI) is outside G1.4; s6-rank-table shows the 2025 row only next to final-data rows |
| Ranks / every chart rank block has N for each rank it gives, and the chart says what 1 means (rank label, takeaway, note or subtitle) | 42 rank blocks | all have N and state the direction | charts/*.json | match | rank values, N and region re-derived in each section block (SSA from regions.csv with keep_default_na=False, aggregates excluded) |
| All charts / sources[].url + retrieved vs data/MANIFEST.csv | 664 source entries | 661 match a manifest row on URL and retrieved date exactly, 0 date differences, 0 URLs missing from the manifest | data/MANIFEST.csv | match | r5_citations.py, URL compared after removing scheme, www and trailing slash |
| s2-gini, s2-poverty-215, s2-poverty-300 / footnote source URL | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json (2026-11-07) | template URL with placeholders, matches the manifest row text but is not a working link | data/MANIFEST.csv | flag | A reader who clicks it gets an error. Cite the WDI footnote API root or one real example URL. |
| analysis/s4/takeaways.md L16 (4.3 supporting numbers) / 'World rents 3.1%, Sub-Saharan Africa 10.0%, Ghana 13.3%, Mali 18.4%' and 'human capital (PWT hc 1.72) ranks 134 of 144' | no year, no 'of GDP' | values equal to s4-resource-rents (2021, % of GDP) and s4-endowments-table (hc 2023), both re-derived in block s4 | WDI NY.GDP.TOTL.RT.ZS, PWT 11.0 | flag | year (2021, 2023) and unit (% of GDP) missing in that line; the charts state them |
| analysis/s4/takeaways.md L17 (4.4) / 'apparel and footwear are 0.3% of Senegal's exports, with chapter RCAs of 0.06, 0.06 and 0.19 ... manufacturing as a whole at 0.23'; 'Peers' manufacturing RCA: Côte d'Ivoire 0.33, Ghana 0.10, Mali 0.12' | no year in those sentences | 2023 values (s4-rca-broad-groups, re-derived in block s4); the next sentence says '2023 RCA' | BACI clean | flag | minor: add 'in 2023' |
| analysis/s7/takeaways.md L28 / 'Cabo Verde is the only West African profile off the common tariff (11.9%)' | no year | 11.9% is Cabo Verde's 2024 tariff year (s7-bloc-members shows '11.9 (2024)') | WTO tariff profiles | flag | minor: add '(2024)' |
| analysis/s9/takeaways.md L51 + s9-what-to-watch takeaway / 'debt near 128% of GDP' | no year | IMF WEO 2025 value 127.7 (block s9) | IMF DataMapper GGXWDG_NGDP | flag | minor: the year (2025) and source (IMF) are in the table row, not the sentence |

### headline

| Where | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|
| home, s1-facts-table / population 18.9 million (2025) | 18.9m | World Bank API SP.POP.TOTL SEN 2025 = 18,931,966 (lastupdated 2026-11-11); raw file identical | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL | match | checked live 2026-12-10; no revision since retrieval |
| home, s2-gdp-levels / GDP 37.0 billion US$ (2025) | 37.0bn | World Bank API NY.GDP.MKTP.CD SEN 2025 = 37,006,536,238 (lastupdated 2026-11-11); raw file identical | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.CD | match | checked live 2026-12-10 |
| home, s2-gdp-per-capita-ppp / 5,463 international $ (2025) | 5,463 | World Bank API NY.GDP.PCAP.PP.CD SEN 2025 = 5,463.2; raw file identical | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.PP.CD | match | checked live 2026-12-10 |
| home, s3-openness / trade 71.1% of GDP (2025), 68.2% (2024) | 71.1, 68.2 | World Bank API NE.TRD.GNFS.ZS SEN 2025 = 71.07, 2024 = 68.24; raw file identical | https://api.worldbank.org/v2/country/SEN/indicator/NE.TRD.GNFS.ZS | match | checked live 2026-12-10 |
| home, s2-poverty-300 / 17.9% at $3.00 (2021) | 17.9 | World Bank API SI.POV.DDAY SEN 2021 = 17.9 (2018 = 19.1) | https://api.worldbank.org/v2/country/SEN/indicator/SI.POV.DDAY | match | checked live 2026-12-10 |
| home, s6-inflows-usd / FDI inflows 4,790.0m (2023), 3,318.7m (2024), 36.6m (2025, preliminary) | 4790.0, 3318.7, 36.6 | World Bank API BX.KLT.DINV.CD.WD SEN: 4,789,996,739 / 3,318,671,430 / 36,576,601 (lastupdated 2026-11-11), equal to UNCTAD's (block s6: agree within 0.1% from 2012) | https://api.worldbank.org/v2/country/SEN/indicator/BX.KLT.DINV.CD.WD | match | checked live 2026-12-10; the 2025 value is still 36.6m, so the 'unexplained' label still stands |
| home, s9-debt / IMF general government debt 79.5 (2019), 120.6 (2023), 136.1 (2024), 127.7 (2025) | as stated | IMF DataMapper GGXWDG_NGDP SEN: 79.5, 120.6, 136.1, 127.7 | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN | match | checked live 2026-12-10 |
| home, s9-current-account / IMF current account -19.8 (2023), -11.5 (2024), -1.2 (2025) | as stated | IMF DataMapper BCA_NGDPD SEN: -19.8, -11.5, -1.2 | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN | match | checked live 2026-12-10 |
| home, s2-cpi-ranks / CPI 46 out of 100, 65 of 182 (2025) | 46, 65/182 | Transparency International country page: 46/100, rank 65/182 | https://www.transparency.org/en/countries/senegal | match | checked live 2026-12-10 |
| home, s2-wgi-ranks / WGI Voice and Accountability 60.7, Government Effectiveness 57.5 (2025) | 60.7, 57.5 | World Bank API (source 3) GOV_WGI_VA.SC 2025 = 60.67, GOV_WGI_GE.SC 2025 = 57.47 (lastupdated 2026-09-25) | https://api.worldbank.org/v2/country/SEN/indicator/GOV_WGI_VA.SC?source=3 | match | checked live 2026-12-10 |
| home, s1-hdi-trend / HDI 0.530 (2023) | 0.530 | UNDP data center page renders by script, so not readable by the checker; matched against the saved UNDP file in block s1 | https://hdr.undp.org/data-center/specific-country-data#/countries/SEN | not re-derived | web cross-check not possible from this session; Cayden can open the link |
