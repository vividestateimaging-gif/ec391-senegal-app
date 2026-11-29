# T5.1 Number verification report (round 3)

Checked by: independent number checker (T5.1, round 3). Last built: 2026-11-29. Site judged: local build `app/dist/` (its `data/charts` and `data/content` are identical to `charts/` and `content/`, checked file by file). The live URL was not judged (it is older than the build).

**Summary: 3693 numbers checked (15,102 data points, a whole chart series counts as one number), 3686 match, 0 mismatch, 0 untraceable, 7 not re-derived.** Citations: 621 of 621 chart source entries match a `data/MANIFEST.csv` row by exact URL and retrieved date. Separately, the BACI raw-to-clean check compared 3,476,265 values in 13 tables (13 tables equal). Headline numbers re-checked against the live original sites on 2026-11-29: 19 of 20 match (1 could not be read live).

## How the numbers were checked

- Every chart series, table cell, rank field, note number and takeaway number on the site (`content/*.md`, `analysis/*/takeaways.md`, `charts/*.json`, identical to the build in `app/dist/`) was re-derived from `data/raw/` with my own code (`reviews/wave5/scratch/r3_*.py`), not the project's scripts. `data/clean/` was used only to check the BACI raw-to-clean step and for the World Bank region list.
- Two git-ignored raw zips were downloaded again from their manifest URLs and checked against the manifest: BACI HS02 V202601 (SHA-256 equal, 229,376,229 rows) and the WITS GVC trade zip (SHA-256 87ae8a6f... equal, 2,840,293,987 bytes, 39,158,344 rows). Both were aggregated by my own scripts (`r3_baci_agg.py`, `r3_wits_agg.py`). All BACI clean files equal my raw aggregates (3.48 million values, 0 differences).
- Ranks: world = World Bank economies (aggregates excluded, from the WB country metadata) or every economy the index covers where the chart says so (WGI, CPI, LPI, B-READY, TiVA, Eora, WTO tariff profiles). Region = World Bank Sub-Saharan Africa (48 economies, the same list as `data/clean/regions.csv` read with `keep_default_na=False`). 1 = best as each chart states. Ties share the better rank. Section 6 ranks also apply the site's stated rule (population of at least 1 million, 24 named hubs out).
- A number matches when it is equal after rounding to the decimals shown. Document facts (dates, quotes, named figures) were found in the saved raw files by text search. Three numbers printed only inside images were read from page renders: BCEAO 2024 chart 22, and IMF CR 19/28 Tables 1 and 3.
- Home page: every home number is the same number as on a section page, and each was verified in its section's block (rows tagged "home" in the full table). The 2025 FDI value is shown as preliminary everywhere (DECISIONS G1.4). Every "% of GDP" outside section 9 divides by WDI GDP (G1.3); section 9 uses IMF, World Bank and BCEAO ratios on their own GDP and says so on the page.

## Findings (most important first)

1. **No number mismatches.** Every re-derived number equals what the site shows, including the s3 and s4 peer columns, product mixes and heatmaps (all 588 RCA heatmap cells), the World Bank GVC charts in section 5 (from the re-downloaded raw zip) and the gravity regressions (all coefficients and standard errors re-estimated).
2. **Headline numbers vs the original sites (checked 2026-11-29):** 19 of 19 checkable headline values equal the live World Bank API, IMF DataMapper, World Bank PIP and Transparency International. No revision since the 2026-11-07 downloads. WDI was updated on 2026-11-11 with these values unchanged. The UNDP HDI page could not be read by the tool, so the HDI rests on UNDP's own CSV in `data/raw/undp_hdr`.
3. **Citations:** all 621 chart source entries in 144 charts match a `data/MANIFEST.csv` row by exact URL and retrieved date. Four entries (s5 World Bank GVC charts) cite the git-ignored WITS zip, which is not on the Mac. It was re-downloaded for this check and its SHA-256 equals the manifest. The manifest lists `data/clean/policy_bits.csv` twice (2026-11-07 and 2026-11-08). The `US_FdiFlowsStock.csv.7z` archive is missing, but the extracted CSV it lists is present.
4. **Presentation, not a number error (section 3):** the peer median BACI-vs-BoP import gaps (Côte d'Ivoire 22.2%, Ghana 11.2%, Mali 34.2%) re-derive over 2003-2024, while Senegal's 39.8% is over 2003-2023, and the page does not state the peer window. The 2024 BACI year is the one the page calls incomplete for Ghana and Mali. Over 2003-2023 the peer medians would be 22.7%, 10.6% and 35.1%. Candidate entry in `reviews/ai-checks/T5.1-r3.md`.
5. **Presentation, not a number error (section 9):** "services did not boom (49.6% to 46.3%)" gives no years right after a 2015-2023 comparison. The values are 2023 and 2025; 2015 was 51.4%. The chart note has all three. Candidate entry in `reviews/ai-checks/T5.1-r3.md`.
6. **Not re-derived (7 numbers):** five class-slide benchmarks on the gravity page (Ramondo's -1.12, -1.46, GDP 0.98 and 1.00, R squared 0.77 and 0.63, and Feyrer's -0.46) have no raw file. The ANSD monthly series in `s9-monthly-ramp` and `s9-monthly-tonnes` (270 points) were spot-checked, not re-derived month by month: September 2024 at 117.5 bn FCFA, the first LNG month (May 2025: 9,004 m FCFA, 35,721 t), and January to September 2026 at 4,287,538 t (+13.1%). ANSD prints thousands with spaces, so splitting its rows needs a layout-aware parser. Also not recomputed: the AfCFTA DESTA depth score of 5, which the page says is its own calculation (DESTA indices confirm it has no official value).
7. **Stale label in a raw file (handled correctly by the site):** the WDI archive JSON calls SI.POV.DDAY "$1.90 a day (2011 PPP)" in every version. The archive focus files confirm the values are the $2.15 (2017 PPP) line (Senegal 2018: 7.6 in v202207, 9.2 in v202504, 19.1 in v202506). The live PIP API gives 9.93% at $2.15 (2017 PPP) for 2021, equal to the site's 9.9%.
8. **Checker-side reader errors, for the record (not site errors):** the World Bank API leaves `countryiso3code` blank for DR Congo, Serbia, Taiwan and Yemen in the LPI JSON. TI's CPI timeseries sheet drops Puerto Rico (use the Historical sheet for 2012-2014 N). Eora codes South Sudan "SDS". UNCTAD's "Sudan (...2011)" is not the WB's SDN. WIR names need a crosswalk. BCEAO and BCEAO-regional PDFs are two-column, so dates and figures are interleaved with the next column. The WB outlook PDF extracts without spaces. Each first produced a false mismatch that was traced and fixed in the checker.

## Mismatches, untraceable and not re-derived numbers (from the results tables)

| Block | Where | Item | Shown | Re-derived | Raw file | Status | Note |
|---|---|---|---|---|---|---|---|
| Section 7 (trade policy) | s7-agreements / s7.md 7.2 | AfCFTA DESTA depth score 5 (site's own calculation) | 5 |  | data/raw/desta/desta_version_02_03.csv (content coding) + explanato... | not re-derived | The site labels it derived, not official. DESTA's indices file has no AfCFTA row (checked). The 0-7 count from DESTA's content coding was not recomputed. |
| Gravity | gravity.md / gravity charts (class benchmark) | Ramondo world-sample distance elasticity 2000 (slide 8) | -1.12 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| Gravity | gravity.md / gravity charts (class benchmark) | Ramondo world-sample distance elasticity 2024 (slide 8) | -1.46 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| Gravity | gravity.md / gravity charts (class benchmark) | Ramondo GDP elasticities (slide 8) | 0.98 / 1.00 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| Gravity | gravity.md / gravity charts (class benchmark) | Ramondo world-sample R2 2000 / 2024 (slide 8) | 0.77 / 0.63 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| Gravity | gravity.md / gravity charts (class benchmark) | Feyrer Suez sea-distance estimate (slide 27) | -0.46 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| Section 9 (case study) | s9-monthly-ramp / s9-monthly-tonnes | Monthly ANSD series (45 months x 3 series x 2 charts) | 270 points | spot-checked only (see ANSD rows) | data/raw/ansd/bmsce_*.pdf | not re-derived | ANSD prints thousands with spaces, so a row of numbers cannot be split into values without a layout-aware parser. Key months and totals are checked separately. |
| Headline numbers vs original public s... | headline (home page) | HDI 2023 value and rank (UNDP) | 0.530; 169 of 193 |  | hdr.undp.org data center (JavaScript page, no values returned) | not re-derived | live page not readable by the tool; the site's values equal UNDP's own published CSV saved in data/raw/undp_hdr (see s1 results). Cayden can confirm on hdr.undp.org |

## Counts by block

| Block | Numbers | Data points | Match | Mismatch | Untraceable | Not re-derived | Info rows |
|---|---|---|---|---|---|---|---|
| Section 1 (country, history, human development) | 260 | 2,427 | 260 | 0 | 0 | 0 | 0 |
| Section 1 document facts | 29 | 29 | 29 | 0 | 0 | 0 | 0 |
| Section 2 (macro, business climate, governance) | 764 | 2,952 | 764 | 0 | 0 | 0 | 2 |
| Section 3 (openness and trade patterns) | 561 | 2,199 | 561 | 0 | 0 | 0 | 0 |
| Section 4 (comparative advantage) | 579 | 2,379 | 579 | 0 | 0 | 0 | 0 |
| Section 5 (value chains) | 443 | 1,133 | 443 | 0 | 0 | 0 | 3 |
| Section 6 (FDI) | 424 | 2,031 | 424 | 0 | 0 | 0 | 8 |
| Section 7 (trade policy) | 376 | 590 | 375 | 0 | 0 | 1 | 6 |
| Gravity | 120 | 554 | 115 | 0 | 0 | 5 | 0 |
| Section 9 (case study) | 137 | 808 | 136 | 0 | 0 | 1 | 2 |
| Home page (cross-reference to section results) | 167 | 167 | 167 | 0 | 0 | 0 | 0 |
| Headline numbers vs original public sites | 20 | 20 | 19 | 0 | 0 | 1 | 0 |
| BACI raw -> data/clean check | 13 | 3,476,265 | 13 | 0 | 0 | 0 | 1 |

## Citation check (chart sources vs data/MANIFEST.csv)

621 source entries in 144 chart files. 621 match a manifest row by exact URL with the same retrieved date. None fail.
4 of the matching entries cite a manifest file that is git-ignored and not on the Mac (re-downloaded for this check, SHA-256 equal to the manifest):
- s5-forwardness-country: https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
- s5-forwardness-sectors: https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
- s5-sources-disagree: https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
- s5-wb-sectors-table: https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07

## Full table

One row per number. A row that says `series n=K` checks every point of one chart series (K points). Ranks are written `rank of N`. Raw paths are relative to the repo. The same rows are in `reviews/wave5/scratch/r3_out/results_<block>.csv`, and the scripts that produced them are `reviews/wave5/scratch/r3_<block>.py` (BACI: `r3_baci_agg.py`, `r3_baci_vs_clean.py`).

### Section 1 (country, history, human development)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| lib | SSA list: raw metadata vs data/clean/regions.csv (keep_default_na=False) | 48 | 48 | data/raw/wdi/country_metadata.json | match | economies=217; NAM in SSA: True |
| s1-facts-table / s1.md 1.1 / home.md | Area km2 2024 | 196710 | 196710.0 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Land km2 2024 | 192530 | 192530.0 | data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025 (millions) | 18.9 | 18.931966 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025 exact (note) | 18931966 | 18931966.0 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025, per-country JSON equals bulk CSV | 18931966.0 | 18931966.0 | data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 1960 (millions) | 3.3 | 3.340907 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population multiple 2025/1960 | 5.7 | 5.666714 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population rank world 2025 (1=largest) | 68 of 217 | 68 of 217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population rank SSA 2025 (1=largest) | 22 of 48 | 22 of 48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Density people/km2 land 2024 | 96 | 96.099226 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv + AG.LND json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Urban % 2025 | 55.8 | 55.767249 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Urban % 1960 | 22.6 | 22.614382 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-income-timeline | WDI bulk CSV vs per-country JSON, SEN real GDP pc (max abs gap) | 0 | 0.0 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline | SEN real GDP per person 1960-2025 | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-timeline note / s1.md | 1960 level | 1151 | 1151.002139 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline note / s1.md | 2025 level | 1582 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline note / s1.md | Low point year | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline note / s1.md | Low point level | 935 | 934.692068 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline note / s1.md | Low point % below 1960 | 19 | 18.793194 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline / home.md / s1.md | 2025 % above 1960 | 37 | 37.467905 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline | First year back above 1960 level (after 1994) | 2010 | 2010 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline | Years back below 1960 after 2010 | 2011, 2013 | 2011, 2013 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline / home.md | Stayed above 1960 since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E01 y (1960) | 1151.0 | 1151.002139 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E02 y (1980) | 1012.2 | 1012.166615 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E03 y (1994) | 934.7 | 934.692068 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E09 y (1995) | 960.8 | 960.847093 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E10 y (1999) | 1033.8 | 1033.763965 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E04 y (2004) | 1098.2 | 1098.200645 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E05 y (2014) | 1180.8 | 1180.798711 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E11 y (2020) | 1361.8 | 1361.791437 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E07 y (2024) | 1517.6 | 1517.618388 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E08 y (2025) | 1582.3 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline events | event E12 y (2025) | 1582.3 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline subtitle / takeaways | 11 dated events (7 core, 4 optional) | 11 (7, 4) | 11 (7, 4) | charts/s1-income-timeline.json events | match |  |
| s1-timeline-events | Events in t16_timeline_events.csv minus E06 (2024 election, cut per DECISIONS D9) | 11 | 11 | data/clean/t16_timeline_events.csv | match | 12 rows in the clean file, E06 dropped by design |
| s1-growth-decomposition | Real GDP index 1960=100 | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv x data/... | match | 66/66 points match |
| s1-growth-decomposition | Population index 1960=100 | series n=66 | 66/66 equal | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 66/66 points match |
| s1-growth-decomposition | Real GDP per person index | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-growth-decomposition note | GDP avg growth %/yr | 3.2 | 3.2086 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-growth-decomposition note | Population avg growth %/yr | 2.7 | 2.704557 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-growth-decomposition note / s1.md | Per person avg growth %/yr | 0.5 | 0.49077 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-growth-decomposition / s1.md | Real GDP multiple | 7.8 | 7.789914 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-growth-decomposition note | Compounded NY.GDP.MKTP.KD.ZG multiple 1960-2025 | 7.79 | 7.789914 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/...csv | match |  |
| s1-growth-decomposition note | Level multiple (pcap x pop) | 7.79 | 7.789914 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1960 to 1979 | Real GDP growth %/yr | 2.1 | 2.08357 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1960 to 1979 | Population growth %/yr | 2.9 | 2.854355 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-phases-table 1960 to 1979 | Per person growth %/yr | -0.7 | -0.749394 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1960 to 1979 | Per person level at end | 998.0 | 997.714581 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1960 to 1979 | Change over phase % | -13.3 | -13.317747 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1980 to 1993 | Real GDP growth %/yr | 2.5 | 2.522792 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1980 to 1993 | Population growth %/yr | 2.8 | 2.801494 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-phases-table 1980 to 1993 | Per person growth %/yr | -0.3 | -0.271106 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1980 to 1993 | Per person level at end | 961.0 | 960.506562 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1980 to 1993 | Change over phase % | -3.7 | -3.729325 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1994 to 2013 | Real GDP growth %/yr | 3.4 | 3.397327 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1994 to 2013 | Population growth %/yr | 2.5 | 2.482297 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-phases-table 1994 to 2013 | Per person growth %/yr | 0.9 | 0.892866 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1994 to 2013 | Per person level at end | 1147.0 | 1147.385922 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 1994 to 2013 | Change over phase % | 19.5 | 19.456334 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2014 to 2023 | Real GDP growth %/yr | 5.3 | 5.3031 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2014 to 2023 | Population growth %/yr | 2.8 | 2.803424 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-phases-table 2014 to 2023 | Per person growth %/yr | 2.4 | 2.431511 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2014 to 2023 | Per person level at end | 1459.0 | 1458.966423 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2014 to 2023 | Change over phase % | 27.2 | 27.155685 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2024 to 2025 | Real GDP growth %/yr | 6.6 | 6.572185 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2024 to 2025 | Population growth %/yr | 2.3 | 2.335849 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-phases-table 2024 to 2025 | Per person growth %/yr | 4.1 | 4.13964 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2024 to 2025 | Per person level at end | 1582.0 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-phases-table 2024 to 2025 | Change over phase % | 8.5 | 8.450647 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1960 pcap | 1151.0 | 1151.002139 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1960 vs 1960 % | 0.0 | 0.0 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 18 Dec 1980 pcap | 1012.0 | 1012.166615 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 18 Dec 1980 vs 1960 % | -12.1 | -12.062143 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 12 Jan 1994 pcap | 935.0 | 934.692068 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 12 Jan 1994 vs 1960 % | -18.8 | -18.793194 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1 Jan 1995 pcap | 961.0 | 960.847093 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1 Jan 1995 vs 1960 % | -16.5 | -16.520825 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1 Jan 1999 pcap | 1034.0 | 1033.763965 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 1 Jan 1999 vs 1960 % | -10.2 | -10.185748 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | Apr 2004 pcap | 1098.0 | 1098.200645 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | Apr 2004 vs 1960 % | -4.6 | -4.587437 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2014 pcap | 1181.0 | 1180.798711 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2014 vs 1960 % | 2.6 | 2.58875 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2020 pcap | 1362.0 | 1361.791437 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2020 vs 1960 % | 18.3 | 18.313545 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 11 Jun 2024 pcap | 1518.0 | 1517.618388 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 11 Jun 2024 vs 1960 % | 31.9 | 31.851917 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 12 Feb 2025 pcap | 1582.0 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 12 Feb 2025 vs 1960 % | 37.5 | 37.467905 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2025 pcap | 1582.0 | 1582.258523 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2025 vs 1960 % | 37.5 | 37.467905 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events E11 / s1.md | 2020 real GDP growth % | 1.3 | 1.342074 | WDI NY.GDP.MKTP.KD.ZG | match |  |
| s1-timeline-events E04 / s1.md | External debt % GNI 2005 | 35 | 35.357155 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s1-timeline-events E04 / s1.md | External debt % GNI 2006 | 17 | 16.635701 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s1-timeline-events / s1.md | Years between stay-above (2014) and first oil (2024) | 10 | 10 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers | Senegal real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Benin real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Burkina Faso real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Côte d'Ivoire real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Guinea-Bissau real GDP pc | series n=56 | 56/56 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 56/56 points match |
| s1-income-peers | Mali real GDP pc | series n=59 | 59/59 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 59/59 points match |
| s1-income-peers | Niger real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Togo real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Cabo Verde real GDP pc | series n=46 | 46/46 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 46/46 points match |
| s1-income-peers | The Gambia real GDP pc | series n=60 | 60/60 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 60/60 points match |
| s1-income-peers | Ghana real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Guinea real GDP pc | series n=56 | 56/56 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 56/56 points match |
| s1-income-peers | Liberia real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Nigeria real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Sierra Leone real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers | Sub-Saharan Africa real GDP pc | series n=66 | 66/66 equal | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66/66 points match |
| s1-income-peers / s1.md | SEN/SSA 1960 % | 99 | 99.405401 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | SEN/SSA 2025 % | 98 | 97.972696 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | SSA gain 1960-2025 % | 39 | 39.478168 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | CIV gain % | 67 | 66.586639 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | GHA gain % | 105 | 105.364411 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | MLI gain since 1967 % | 82 | 81.693567 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers | Mali first year | 1967 | 1967 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-peers / s1.md | Other West African economies with 1960 data | 9 | 9 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | BEN,BFA,CIV,NER,TGO,GHA,LBR,NGA,SLE |
| s1-income-peers / s1.md | of which gained more than SEN | 6 | 6 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | BEN,BFA,CIV,TGO,GHA,NGA |
| s1-hdi-trend | Senegal HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Benin HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Burkina Faso HDI | series n=19 | 19/19 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 19/19 points match |
| s1-hdi-trend | Côte d'Ivoire HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Guinea-Bissau HDI | series n=19 | 19/19 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 19/19 points match |
| s1-hdi-trend | Mali HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Niger HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Togo HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Cabo Verde HDI | series n=24 | 24/24 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 24/24 points match |
| s1-hdi-trend | The Gambia HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Ghana HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Guinea HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Liberia HDI | series n=25 | 25/25 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 25/25 points match |
| s1-hdi-trend | Nigeria HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Sierra Leone HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend | Sub-Saharan Africa (UNDP) HDI | series n=34 | 34/34 equal | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 34/34 points match |
| s1-hdi-trend rank / home / s1 | HDI rank world 2023 | 169 of 193 | 169 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | UNDP published hdi_rank_2023 for SEN | 169 | 169.0 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend note | Rank mismatches vs UNDP published (min-method ties) | 0 | 0 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend rank / home / s1 | HDI rank SSA 2023 | 27 of 48 | 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md 1.3 / takeaways | HDI SSA rank 1990 | 20 of 31 | 20 of 31 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md 1.3 / takeaways | HDI SSA rank 2000 | 27 of 40 | 27 of 40 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md 1.3 / takeaways | HDI SSA rank 2010 | 29 of 47 | 29 of 47 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / s1.md | SEN HDI 2023 | 0.53 | 0.53 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend / s1.md | SSA HDI 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | SEN HDI 1990 | 0.377 | 0.377 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md / note | SEN change 1990-2023 | 0.153 | 0.153 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md / note | SSA change 1990-2023 | 0.163 | 0.163 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | Gap 1990 | 0.028 | 0.028 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | Gap 2023 | 0.038 | 0.038 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Human Development Index (0 to 1) SEN | 0.53 | 0.53 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Human Development Index (0 to 1) SSA (UNDP agg) | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Human Development Index (0 to 1) gap | -0.038 | -0.038 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Human Development Index (0 to 1) world rank | 169 of 193 | 169 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Human Development Index (0 to 1) SSA rank | 27 of 48 | 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Expected years of schooling SEN | 9.1 | 9.14271 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Expected years of schooling SSA (UNDP agg) | 10.3 | 10.34561 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Expected years of schooling gap | -1.2 | -1.2029 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Expected years of schooling world rank | 177 of 195 | 177 of 195 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Expected years of schooling SSA rank | 34 of 48 | 34 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Mean years of schooling SEN | 2.9 | 2.934554 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Mean years of schooling SSA (UNDP agg) | 6.2 | 6.163414 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Mean years of schooling gap | -3.2 | -3.22886 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Mean years of schooling world rank | 185 of 193 | 185 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Mean years of schooling SSA rank | 41 of 48 | 41 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI per person, 2021 PPP dollars SEN | 4202 | 4202.030729 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI per person, 2021 PPP dollars SSA (UNDP agg) | 4352 | 4351.55492 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI per person, 2021 PPP dollars gap | -150 | -149.524191 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI per person, 2021 PPP dollars world rank | 157 of 193 | 157 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI per person, 2021 PPP dollars SSA rank | 19 of 48 | 19 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / s1.md | UNDP LE 2023 SEN | 68.7 | 68.683 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / takeaways | UNDP LE world rank | 138 of 195 | 138 of 195 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / takeaways | UNDP LE SSA rank | 6 of 48 | 6 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / s1.md | SEN income rank minus HDI rank | -12 | -12 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / s1.md | CIV income rank minus HDI rank | -21 | -21 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / s1.md | GHA income rank minus HDI rank | -8 | -8 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table note / s1.md | MLI income rank minus HDI rank | -10 | -10 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | MYS SEN/SSA % | 48 | 47.612475 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | EYS SEN/SSA % | 88 | 88.372846 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | EYS SEN years | 9.1 | 9.14271 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | EYS SSA years | 10.3 | 10.34561 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | Life expectancy at birth, years SEN 2024 | 68.9 | 68.924 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-human-development-table | Life expectancy at birth, years SSA 2024 | 62.8 | 62.803682 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-human-development-table | Life expectancy at birth, years gap | 6.1 | 6.120318 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-human-development-table | Life expectancy at birth, years world rank | 161 of 217 | 161 of 217 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | latest value 2020-2024 |
| s1-human-development-table | Life expectancy at birth, years SSA rank | 6 of 48 | 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-human-development-table | Adult literacy rate, % of people 15 and older SEN 2023 | 50.4 | 50.360001 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-human-development-table | Adult literacy rate, % of people 15 and older SSA 2023 | 68.4 | 68.440002 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-human-development-table | Adult literacy rate, % of people 15 and older gap | -18.1 | -18.080002 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-human-development-table | Adult literacy rate, % of people 15 and older world rank | 101 of 108 | 101 of 108 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | latest value 2019-2023 |
| s1-human-development-table | Adult literacy rate, % of people 15 and older SSA rank | 29 of 35 | 29 of 35 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-human-development-table | Gross enrollment, primary school, % SEN 2024 | 85.3 | 85.327967 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match |  |
| s1-human-development-table | Gross enrollment, primary school, % SSA 2024 | 97.1 | 97.101631 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match |  |
| s1-human-development-table | Gross enrollment, primary school, % gap | -11.8 | -11.773664 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match |  |
| s1-human-development-table | Gross enrollment, primary school, % world rank | 173 of 191 | 173 of 191 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | latest value 2020-2024 |
| s1-human-development-table | Gross enrollment, primary school, % SSA rank | 34 of 41 | 34 of 41 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match |  |
| s1-human-development-table | Gross enrollment, secondary school, % SEN 2023 | 44.1 | 44.067368 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match |  |
| s1-human-development-table | Gross enrollment, secondary school, % SSA 2023 | 45.7 | 45.707932 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match |  |
| s1-human-development-table | Gross enrollment, secondary school, % gap | -1.6 | -1.640563 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match |  |
| s1-human-development-table | Gross enrollment, secondary school, % world rank | 160 of 175 | 160 of 175 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match | latest value 2019-2023 |
| s1-human-development-table | Gross enrollment, secondary school, % SSA rank | 21 of 34 | 21 of 34 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match |  |
| s1-human-development-table | Gross enrollment, tertiary education, % SEN 2021 | 14.7 | 14.682356 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match |  |
| s1-human-development-table | Gross enrollment, tertiary education, % SSA 2021 | 9.3 | 9.27116 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match |  |
| s1-human-development-table | Gross enrollment, tertiary education, % gap | 5.4 | 5.411196 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match |  |
| s1-human-development-table | Gross enrollment, tertiary education, % world rank | 129 of 153 | 129 of 153 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match | latest value 2017-2021 |
| s1-human-development-table | Gross enrollment, tertiary education, % SSA rank | 11 of 27 | 11 of 27 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match |  |
| s1-life-expectancy | Senegal LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Benin LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Burkina Faso LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Côte d'Ivoire LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Guinea-Bissau LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Mali LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Niger LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Togo LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Cabo Verde LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | The Gambia LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Ghana LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Guinea LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Liberia LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Nigeria LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Sierra Leone LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy | Sub-Saharan Africa LE | series n=25 | 25/25 equal | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 25/25 points match |
| s1-life-expectancy note / s1.md | Gap 2000 | 6.0 | 5.97122 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-life-expectancy note / s1.md | Gap 2024 | 6.1 | 6.120318 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-life-expectancy rank | LE world rank | 161 of 217 | 161 of 217 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-life-expectancy rank | LE SSA rank | 6 of 48 | 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-literacy | Senegal literacy | series n=11 | 11/11 equal | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 11/11 points match |
| s1-literacy | Senegal number of points 2000-2024 | 11 | 11 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy | Côte d'Ivoire literacy | series n=5 | 5/5 equal | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 5/5 points match |
| s1-literacy | Côte d'Ivoire number of points 2000-2024 | 5 | 5 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy | Ghana literacy | series n=5 | 5/5 equal | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 5/5 points match |
| s1-literacy | Ghana number of points 2000-2024 | 5 | 5 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy | Mali literacy | series n=7 | 7/7 equal | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 7/7 points match |
| s1-literacy | Mali number of points 2000-2024 | 7 | 7 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy | Sub-Saharan Africa literacy | series n=25 | 25/25 equal | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 25/25 points match |
| s1-literacy | Sub-Saharan Africa number of points 2000-2024 | 25 | 25 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy / s1.md | SEN 2011 | 51.8 | 51.810001 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy / s1.md | SEN 2013 | 43.5 | 43.529999 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1.md | CIV 2021 (~50%) | 50 | 50.0 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1.md | GHA 2021 (76%) | 76 | 76.489998 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-literacy note / s1.md | High income among the 108 | 16 | 16 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv + count... | match |  |
| s1-literacy / s1.md | Mali has no value 2019-2023 | none | None | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1.md | Literacy gap points (68-50) | 18 | 18.0 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-enrollment | Senegal enrollment | series n=3 | 3/3 equal | WDI SE.PRM/SEC/TER.ENRR | match | 3/3 points match |
| s1-enrollment | Côte d'Ivoire enrollment | series n=3 | 3/3 equal | WDI SE.PRM/SEC/TER.ENRR | match | 3/3 points match |
| s1-enrollment note | GHA Secondary (2023) year used | note lists exception | 2022 |  | match |  |
| s1-enrollment | Ghana enrollment | series n=3 | 3/3 equal | WDI SE.PRM/SEC/TER.ENRR | match | 3/3 points match |
| s1-enrollment note | MLI Primary (2024) year used | note lists exception | 2023 |  | match |  |
| s1-enrollment | Mali enrollment | series n=2 | 2/2 equal | WDI SE.PRM/SEC/TER.ENRR | match | 2/2 points match |
| s1-enrollment | Sub-Saharan Africa enrollment | series n=3 | 3/3 equal | WDI SE.PRM/SEC/TER.ENRR | match | 3/3 points match |
| s1-enrollment note / s1.md | SEN primary missing years 2003-2024 | 2016 to 2018 | 2016,2017,2018 | SE.PRM.ENRR | match |  |
| s1-enrollment note / s1.md | SEN secondary missing years 2003-2023 (series ends 2023) | 2003, 2007, 2009, 2016 to 2018 | 2003,2007,2009,2016,2017,2018 | SE.SEC.ENRR | match |  |
| takeaways | Primary 2015 | 84.9 | 84.897079 | SE.PRM.ENRR | match |  |
| takeaways | Primary 2019 | 83.3 | 83.256873 | SE.PRM.ENRR | match |  |
| s1.md / takeaways | Secondary 2015 | 50.5 | 50.538052 | SE.SEC.ENRR | match |  |
| s1.md / takeaways | Secondary 2019 | 44.5 | 44.462455 | SE.SEC.ENRR | match |  |
| takeaways | Tertiary SEN 2024 | 15.3 | 15.33024 | SE.TER.ENRR | match |  |
| takeaways | SSF tertiary last year | 2021 | 2021 | SE.TER.ENRR | match |  |

### Section 1 document facts

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s1-facts-table / s1.md | Coast 700 km | doc fact | 0 kilometres of coastline and its exc... | data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc | match | text search in saved raw file |
| s1-facts-table / s1.md | EEZ 180,000 km2 | doc fact | , covering some 470 km on each side o... | data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc | match | text search in saved raw file |
| s1-facts-table / s1.md | Dakar region: nearly a quarter of people on 0.3% of territory | doc fact |  With a tropical and dry climate, the... | data/raw/worldbank/T1.6/wb_senegal_country_overview.html | match | text search in saved raw file |
| s1-facts-table note / s1.md | WB country page population 18,032,473 | doc fact | can continent, Senegal is bordered by... | data/raw/worldbank/T1.6/wb_senegal_country_overview.html | match | text search in saved raw file |
| s1-facts-table note | WTO 2017 area 196,712 km2 | doc fact | .................................. 46... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | Constitution of January 2001 | doc fact | d by the authorities. WT/TPR/S/362 • ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | text search in saved raw file |
| s1-facts-table / s1.md | Multi-party democracy since 1976 | doc fact | acky Sall (2012-present). It never ex... | data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | 655.957 per euro | doc fact | ion du nouveau Franc Français 1er jan... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | Peg since 1 January 1999 | doc fact | 2,00 FF Instauration du nouveau Franc... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / home.md | WAEMU of 8 countries (BCEAO lists 8 member states) | doc fact | hat des billets de leur émission expo... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | WTO member since 1 January 1995 | doc fact | hip senegal MEMBER INFORMATION Senega... | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | text search in saved raw file |
| s1-facts-table / s1.md | GATT since 27 September 1963 | doc fact |  the WTO This page gathers key inform... | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | text search in saved raw file |
| s1-timeline-events E02 / s1.md | First SAL approved 18 Dec 1980 | doc fact | ":"P002311","lendinginstr":"Structura... | data/raw/worldbank/T1.6/wb_projects_api_SN.json | match | text search in saved raw file |
| s1-timeline-events E03 / s1.md | Devaluation 12 January 1994 | doc fact | évaluation du franc Francais (FF) 17 ... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-timeline-events E03 / s1.md | 50 to 100 CFA per French franc (1 FCFA = 0,02 FF -> 0,01 FF on 12 Jan 1994) | doc fact | évaluation du franc Francais (FF) 17 ... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-timeline-events E03 / s1.md | WAEMU treaty 10 January 1994 (two days before devaluation) | doc fact | lets émis par la BCEAO et les billets... | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | text search in saved raw file |
| s1-timeline-events E04 / s1.md | HIPC completion point April 2004 | doc fact | gal Other formats Markdown version St... | data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html | match | text search in saved raw file |
| s1-timeline-events E04 | HIPC decision point June 2000 | doc fact | Senegal 156th out of 175 countries in... | data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html | match | text search in saved raw file |
| s1-timeline-events E10 / s1.md | PSE aims at upper-middle-income by 2035 | doc fact | 4-2023, which aims to implement a gro... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | text search in saved raw file |
| s1-timeline-events E10 / s1.md | About 473 million barrels found in 2014 | doc fact | ricity Company.12 4.39. Senegal is no... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | text search in saved raw file |
| s1-timeline-events / s1.md / home.md | First oil 11 June 2024 | doc fact | iciellement intégré du solde commerci... | data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf | match | text search in saved raw file |
| s1-timeline-events / s1.md | Audit published 12 Feb 2025 (text: 'made public on February [page break] 12, 2025') | doc fact | and Digitalization (PFDD) Program is ... | data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf | match | text search in saved raw file |
| s1-timeline-events / s1.md | Audit: end-2023 debt 99.7% of GDP | doc fact | ment, revealed severe fiscal misrepor... | data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf | match | text search in saved raw file |
| s1-timeline-events / s1.md | Audit: 2023 deficit 12.3% of GDP | doc fact | ort, requested by the new Government,... | data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf | match | text search in saved raw file |
| s1-timeline-events E12 / home.md | First GTA well 31 December 2024 (2024 report) | doc fact | on pétrolière et gazière. 1. Un impac... | data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf | match | text search in saved raw file |
| s1-timeline-events E01 | Mali Federation independence 20 June (1960 block) | doc fact | BCEAO. « Communauté rénovée » ne comp... | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | text search in saved raw file |
| s1-timeline-events E01 | Federation breaks up 20 August (1960 block) | doc fact | AO ETATS MEMBRES DE L'UMOA AFRIQUE ET... | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | text search in saved raw file |
| s1-timeline-events E01 | 4 April kept as independence day | doc fact | re la France et guinéen. la Fédératio... | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | text search in saved raw file |
| s1-timeline-events E04 / s1.md | HIPC 2004 and MDRI 2005 | doc fact |  la dépense publique 3. L'allègement ... | data/raw/worldbank/T1.6/wb_per_2012_fr.pdf | match | text search in saved raw file |

### Section 2 (macro, business climate, governance)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s2-gdp-levels | GDP current US$ bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-levels | GDP PPP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 21/21 points match |
| s2-gdp-levels / s2.md / home.md | GDP 2025 bn US$ | 37.0 | 37.006536 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-levels / s2.md | GDP PPP 2025 bn | 103.4 | 103.429463 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-gdp-levels / s2.md | GDP 2025 / 2005 | 3.4 | 3.36147 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-levels / s2.md | PPP / US$ 2025 | 2.8 | 2.794897 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-gdp-levels note / s2.md | Years dollar GDP fell while real GDP grew (2006-2025) | 2009, 2010, 2012, 2015 | 2009, 2010, 2012, 2015 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-levels note / s2.md | ...and in each the CFA franc lost value vs US$ (PA.NUS.FCRF up) | all 4 | 2009, 2010, 2012, 2015 | data/raw/wdi/PA.NUS.FCRF/API_PA.NUS.FCRF_DS2_en_csv_v2_3350.csv | match |  |
| s2-gdp-peers | Senegal GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Côte d'Ivoire GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Ghana GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Mali GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Benin GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Burkina Faso GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Guinea-Bissau GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Niger GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Togo GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Cabo Verde GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | The Gambia GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Guinea GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Liberia GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Nigeria GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers | Sierra Leone GDP bn | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21/21 points match |
| s2-gdp-peers / s2.md | SEN GDP 2025 vs CIV | 37 | 37.090526 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers / s2.md | SEN GDP 2025 vs GHA | 32 | 32.402213 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers / s2.md | SEN GDP 2025 vs MLI | 1.2 | 1.230714 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers rank / home / s2.md | GDP size world 2024 | 109 of 200 | 109 of 200 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers rank / home / s2.md | GDP size SSA 2024 | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers note | Economies with 2025 GDP | 186 | 186 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-per-capita-usd | Senegal GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Côte d'Ivoire GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Ghana GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Mali GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Benin GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Burkina Faso GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Guinea-Bissau GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Niger GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Togo GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Cabo Verde GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | The Gambia GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Guinea GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Liberia GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Nigeria GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Sierra Leone GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd | Sub-Saharan Africa GDP pc | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 21/21 points match |
| s2-gdp-per-capita-usd rank | GDP pc world 2024 | 168 of 200 | 168 of 200 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gdp-per-capita-usd rank | GDP pc SSA 2024 | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gdp-per-capita-usd / s2.md / home.md | GDP pc 2025 | 1955 | 1954.711742 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gdp-per-capita-usd / s2.md | SSA GDP pc 2025 | 1673 | 1673.070776 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gdp-per-capita-usd / s2.md | Above SSA every year since | 2023 | 2023 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | years above: 2023,2024,2025 |
| s2-gdp-per-capita-ppp | Senegal GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Côte d'Ivoire GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Ghana GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Mali GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Benin GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Burkina Faso GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Guinea-Bissau GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Niger GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Togo GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Cabo Verde GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | The Gambia GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Guinea GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Liberia GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Nigeria GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Sierra Leone GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp | Sub-Saharan Africa GDP pc PPP | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 21/21 points match |
| s2-gdp-per-capita-ppp rank / home / s2.md | GDP pc PPP world 2024 | 160 of 195 | 160 of 195 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp rank / home / s2.md | GDP pc PPP SSA 2024 | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp / s2.md / home.md | GDP pc PPP 2025 | 5463 | 5463.218286 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp / s2.md | SEN/SSA PPP pc 2025 % | 94 | 94.421416 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp / s2.md | Above Mali, below CIV and GHA (2025) | yes | True | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp note | Economies with 2025 PPP pc | 185 | 185 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp note / takeaways | Economies with 2024 but no 2025 value | 10 | 10 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | ABW,AFG,ARE,BHS,BMU,CUW,CYM,FRO,LBN,TCA |
| s2-gdp-per-capita-ppp note / takeaways | ...of which richer than SEN (2024) | 9 | 9 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-real-growth | Senegal growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Côte d'Ivoire growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Ghana growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Mali growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Benin growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Burkina Faso growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Guinea-Bissau growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Niger growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Togo growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Cabo Verde growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | The Gambia growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Guinea growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Liberia growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Nigeria growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Sierra Leone growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth | Sub-Saharan Africa growth | series n=21 | 21/21 equal | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 21/21 points match |
| s2-real-growth / home / s2.md | SEN avg growth 2005-2025 | 4.4 | 4.436331 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / home / s2.md | SSA avg growth 2005-2025 | 3.5 | 3.536416 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / s2.md | SEN 2005-2015 | 3.5 | 3.522867 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / s2.md | SEN 2015-2025 | 5.4 | 5.357856 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / home / s2.md | SEN per person 2005-2025 | 1.7 | 1.746947 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-real-growth / s2.md | SEN population growth 2005-2025 (~2.6) | 2.6 | 2.643209 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s2-real-growth rank / home | Avg growth world | 45 of 183 | 45 of 183 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth rank / home | Avg growth SSA | 17 of 46 | 17 of 46 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-macro-ranks / s2.md | Avg pc growth world | 89 of 183 | 89 of 183 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-macro-ranks / s2.md | Avg pc growth SSA | 21 of 46 | 21 of 46 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-macro-ranks | GDP, billions of current US$ SEN 2024 | 32.2 | 32.169996 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-macro-ranks | GDP, billions of current US$ SSA 2024 | 1989.9 | 1989.931102 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-macro-ranks | GDP, billions of current US$ world rank | 109 of 200 | 109 of 200 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-macro-ranks | GDP, billions of current US$ SSA rank | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-macro-ranks | GDP, PPP, billions of current international $ SEN 2024 | 94.3 | 94.309112 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-macro-ranks | GDP, PPP, billions of current international $ SSA 2024 | 7127.9 | 7127.86845 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-macro-ranks | GDP, PPP, billions of current international $ world rank | 102 of 195 | 102 of 195 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-macro-ranks | GDP, PPP, billions of current international $ SSA rank | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match |  |
| s2-macro-ranks | GDP per capita, current US$ SEN 2024 | 1739.0 | 1738.732238 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-macro-ranks | GDP per capita, current US$ SSA 2024 | 1543.0 | 1542.658443 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-macro-ranks | GDP per capita, current US$ world rank | 168 of 200 | 168 of 200 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-macro-ranks | GDP per capita, current US$ SSA rank | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-macro-ranks | GDP per capita, PPP, current international $ SEN 2024 | 5097.0 | 5097.243188 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-macro-ranks | GDP per capita, PPP, current international $ SSA 2024 | 5526.0 | 5525.75234 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-macro-ranks | GDP per capita, PPP, current international $ world rank | 160 of 195 | 160 of 195 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-macro-ranks | GDP per capita, PPP, current international $ SSA rank | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-macro-ranks | avg growth SEN | 4.4 | 4.436331 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-macro-ranks | avg growth SSA | 3.5 | 3.536416 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-macro-ranks | avg pc growth SEN | 1.7 | 1.746947 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-macro-ranks | avg pc growth SSA | 0.8 | 0.837163 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-macro-ranks / s2.md | growth 2025 SEN | 6.7 | 6.682277 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match |  |
| s2-macro-ranks | growth 2025 SSA | 4.1 | 4.139281 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match |  |
| s2-macro-ranks / s2.md | growth 2025 world rank | 20 of 186 | 20 of 186 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match |  |
| s2-macro-ranks / s2.md | growth 2025 SSA rank | 7 of 46 | 7 of 46 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match |  |
| s2-poverty-300 | Senegal $3.00 | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 5/5 points match |
| s2-poverty-300 | Côte d'Ivoire $3.00 | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 5/5 points match |
| s2-poverty-300 | Ghana $3.00 | series n=3 | 3/3 equal | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 3/3 points match |
| s2-poverty-300 | Mali $3.00 | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 5/5 points match |
| s2-poverty-300 | Sub-Saharan Africa (World Bank regional estimate) $3.00 | series n=25 | 25/25 equal | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 25/25 points match |
| s2-poverty-300 rank / home | $3.00 world | 114 of 151 | 114 of 151 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-300 rank / home | $3.00 SSA | 11 of 44 | 11 of 44 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-300 / home / s2.md | SSA $3.00 2021 | 46.2 | 46.2 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-215 | Archive v202504 series label (as returned by the API) | $2.15 (2017 PPP) | Poverty headcount ratio at $1.90 a da... | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | info | The archive JSON labels the series '$1.90 a day (2011 PPP)'. Values are checked against PIP below. |
| s2-poverty-215 | Senegal $2.15 (archive 202504) | series n=5 | 5/5 equal | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 5/5 points match |
| s2-poverty-215 | Côte d'Ivoire $2.15 (archive 202504) | series n=5 | 5/5 equal | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 5/5 points match |
| s2-poverty-215 | Ghana $2.15 (archive 202504) | series n=3 | 3/3 equal | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 3/3 points match |
| s2-poverty-215 | Mali $2.15 (archive 202504) | series n=5 | 5/5 equal | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 5/5 points match |
| s2-poverty-215 | Sub-Saharan Africa (World Bank regional estimate) $2.15 (archive 202504) | series n=20 | 20/20 equal | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 20/20 points match |
| s2-poverty-215 rank / home | $2.15 world | 102 of 140 | 102 of 140 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 rank / home | $2.15 SSA | 7 of 40 | 7 of 40 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / home | SSA $2.15 2019 | 36.7 | 36.7 | archive | match |  |
| s2-poverty-215 | SSA archive last year | 2019 | 2019 | archive | match |  |
| s2.md / s2-poverty-215 | SEN $2.15 2011 | 41.0 | 41.0 | archive | match |  |
| s2.md / s2-poverty-215 | SEN $2.15 2018 | 9.2 | 9.2 | archive | match |  |
| s2.md / s2-poverty-215 | SEN $2.15 2021 | 9.9 | 9.9 | archive | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2011 | 53.3 | 53.3 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2018 | 19.1 | 19.1 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2021 | 17.9 | 17.9 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-300 (cross-check) | PIP raw file columns |  | region_name,region_code,country_name,... | data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv | info |  |
| s2-gini | Senegal Gini | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 5/5 points match |
| s2-gini | Côte d'Ivoire Gini | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 5/5 points match |
| s2-gini | Ghana Gini | series n=3 | 3/3 equal | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 3/3 points match |
| s2-gini | Mali Gini | series n=5 | 5/5 equal | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 5/5 points match |
| s2-gini rank / home | Gini world | 90 of 151 | 90 of 151 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-gini rank / home | Gini SSA | 14 of 44 | 14 of 44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-gini / home / s2.md | SSA median Gini (44 economies, survey 2015+) | 38.4 | 38.35 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2.md | Gini 2018 | 38.3 | 38.3 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | SEN score | 67.4 | 67.422805 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | SSA avg (27) | 60.4 | 60.353024 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | n SSA covered=27 |
| s2-bready-topics Pillar 1: Regulatory Framework | All-economy avg | 66.3 | 66.291984 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | n=100 |
| s2-bready-topics Pillar 1: Regulatory Framework | global rank | 48 of 100 | 48 of 100 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | CIV score | 68.5 | 68.459987 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | GHA score | 68.9 | 68.87706 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 1: Regulatory Framework | MLI score | 66.0 | 65.991712 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | SEN score | 44.0 | 44.000776 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | SSA avg (27) | 38.9 | 38.923534 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | n SSA covered=27 |
| s2-bready-topics Pillar 2: Public Services | All-economy avg | 53.8 | 53.824806 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | n=100 |
| s2-bready-topics Pillar 2: Public Services | global rank | 70 of 100 | 70 of 100 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | SSA rank | 10 of 27 | 10 of 27 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | CIV score | 46.9 | 46.942939 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | GHA score | 50.0 | 49.993501 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 2: Public Services | MLI score | 35.4 | 35.400911 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | SEN score | 56.7 | 56.735819 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | SSA avg (27) | 51.7 | 51.72824 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | n SSA covered=27 |
| s2-bready-topics Pillar 3: Operational Efficiency | All-economy avg | 59.9 | 59.876877 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | n=100 |
| s2-bready-topics Pillar 3: Operational Efficiency | global rank | 61 of 100 | 61 of 100 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | CIV score | 47.9 | 47.897426 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | GHA score | 51.7 | 51.725476 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Pillar 3: Operational Efficiency | MLI score | 47.5 | 47.513488 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-bready-topics Topic: Business Entry | SEN score | 58.6 | 58.557787 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Entry | SSA avg (27) | 60.9 | 60.856727 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Business Entry | All-economy avg | 71.8 | 71.829557 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | n=100 |
| s2-bready-topics Topic: Business Entry | global rank | 77 of 100 | 77 of 100 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Entry | SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Entry | CIV score | 69.7 | 69.694635 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Entry | GHA score | 69.2 | 69.206754 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Entry | MLI score | 41.5 | 41.487198 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match |  |
| s2-bready-topics Topic: Business Location | SEN score | 49.1 | 49.1302 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Business Location | SSA avg (27) | 48.7 | 48.662871 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Business Location | All-economy avg | 59.6 | 59.555494 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | n=100 |
| s2-bready-topics Topic: Business Location | global rank | 74 of 100 | 74 of 100 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Business Location | SSA rank | 11 of 27 | 11 of 27 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Business Location | CIV score | 45.2 | 45.224447 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Business Location | GHA score | 58.7 | 58.734655 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Business Location | MLI score | 48.6 | 48.55701 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match |  |
| s2-bready-topics Topic: Utility Services | SEN score | 64.3 | 64.253756 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Utility Services | SSA avg (27) | 56.6 | 56.557967 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Utility Services | All-economy avg | 70.5 | 70.523108 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | n=100 |
| s2-bready-topics Topic: Utility Services | global rank | 67 of 100 | 67 of 100 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Utility Services | SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Utility Services | CIV score | 65.7 | 65.741534 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Utility Services | GHA score | 65.2 | 65.217195 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Utility Services | MLI score | 62.4 | 62.38394 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match |  |
| s2-bready-topics Topic: Labor | SEN score | 70.9 | 70.889838 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Labor | SSA avg (27) | 61.5 | 61.523112 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Labor | All-economy avg | 65.2 | 65.244574 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | n=100 |
| s2-bready-topics Topic: Labor | global rank | 22 of 100 | 22 of 100 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Labor | SSA rank | 4 of 27 | 4 of 27 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Labor | CIV score | 70.8 | 70.7741 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Labor | GHA score | 71.5 | 71.466446 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Labor | MLI score | 57.0 | 57.017345 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match |  |
| s2-bready-topics Topic: Financial Services | SEN score | 65.8 | 65.817818 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: Financial Services | SSA avg (27) | 58.5 | 58.512387 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Financial Services | All-economy avg | 69.0 | 68.961897 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | n=100 |
| s2-bready-topics Topic: Financial Services | global rank | 69 of 100 | 69 of 100 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: Financial Services | SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: Financial Services | CIV score | 56.2 | 56.20916 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: Financial Services | GHA score | 72.0 | 72.019667 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: Financial Services | MLI score | 60.1 | 60.081492 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match |  |
| s2-bready-topics Topic: International Trade | SEN score | 55.3 | 55.306615 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: International Trade | SSA avg (27) | 47.2 | 47.169985 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: International Trade | All-economy avg | 59.0 | 59.001381 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | n=100 |
| s2-bready-topics Topic: International Trade | global rank | 59 of 100 | 59 of 100 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: International Trade | SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: International Trade | CIV score | 41.0 | 40.963904 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: International Trade | GHA score | 53.5 | 53.475891 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: International Trade | MLI score | 54.0 | 54.049069 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-bready-topics Topic: Taxation | SEN score | 54.2 | 54.166692 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Taxation | SSA avg (27) | 48.3 | 48.257211 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Taxation | All-economy avg | 54.0 | 53.965256 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | n=100 |
| s2-bready-topics Topic: Taxation | global rank | 54 of 100 | 54 of 100 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Taxation | SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Taxation | CIV score | 52.0 | 51.992134 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Taxation | GHA score | 50.4 | 50.399138 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Taxation | MLI score | 54.1 | 54.08373 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | SEN score | 45.6 | 45.632776 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | SSA avg (27) | 43.3 | 43.277962 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Dispute Resolution | All-economy avg | 52.6 | 52.635489 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | n=100 |
| s2-bready-topics Topic: Dispute Resolution | global rank | 66 of 100 | 66 of 100 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | CIV score | 50.4 | 50.352162 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | GHA score | 47.9 | 47.891576 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Dispute Resolution | MLI score | 37.3 | 37.289196 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match |  |
| s2-bready-topics Topic: Market Competition | SEN score | 43.9 | 43.898234 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Market Competition | SSA avg (27) | 38.7 | 38.704898 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Market Competition | All-economy avg | 50.0 | 50.030236 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | n=100 |
| s2-bready-topics Topic: Market Competition | global rank | 64 of 100 | 64 of 100 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Market Competition | SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Market Competition | CIV score | 43.2 | 43.190634 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Market Competition | GHA score | 34.3 | 34.339357 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Market Competition | MLI score | 39.1 | 39.101988 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | SEN score | 52.9 | 52.877617 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | SSA avg (27) | 39.8 | 39.826206 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | n SSA covered=27 |
| s2-bready-topics Topic: Business Insolvency | All-economy avg | 48.2 | 48.231902 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | n=100 |
| s2-bready-topics Topic: Business Insolvency | global rank | 42 of 100 | 42 of 100 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | SSA rank | 6 of 27 | 6 of 27 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | CIV score | 50.2 | 50.191799 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | GHA score | 45.9 | 45.902778 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics Topic: Business Insolvency | MLI score | 42.3 | 42.302738 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | SEN score | 50.2 | 50.247835 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | SSA avg (27) | 50.3 | 50.341474 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | n SSA covered=27 |
| s2-bready-topics International Trade, pillar 1: regulations | All-economy avg | 63.4 | 63.429887 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | n=100 |
| s2-bready-topics International Trade, pillar 1: regulations | global rank | 79 of 100 | 79 of 100 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | CIV score | 48.7 | 48.744589 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | GHA score | 56.2 | 56.201299 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 1: regulations | MLI score | 67.8 | 67.783923 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | SEN score | 56.7 | 56.662698 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | SSA avg (27) | 42.7 | 42.661302 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | n SSA covered=27 |
| s2-bready-topics International Trade, pillar 2: public services | All-economy avg | 54.0 | 53.961111 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | n=100 |
| s2-bready-topics International Trade, pillar 2: public services | global rank | 45 of 100 | 45 of 100 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | CIV score | 50.4 | 50.396825 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | GHA score | 64.7 | 64.68254 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 2: public services | MLI score | 38.0 | 37.988095 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | SEN score | 59.0 | 59.009311 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | SSA avg (27) | 48.5 | 48.50718 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | n SSA covered=27 |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | All-economy avg | 59.6 | 59.613144 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | n=100 |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | global rank | 55 of 100 | 55 of 100 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | CIV score | 23.8 | 23.750299 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | GHA score | 39.5 | 39.543834 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-topics International Trade, pillar 3: efficiency of impor... | MLI score | 56.4 | 56.37519 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match |  |
| s2-bready-pillars | Senegal pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Côte d'Ivoire pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Ghana pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Mali pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Benin pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Burkina Faso pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Togo pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Cabo Verde pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | The Gambia pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Sierra Leone pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2-bready-pillars | Sub-Saharan Africa, average of the 27 economies covered pillars | series n=3 | 3/3 equal | WDI IC.BRE.P1.RF / P2.PS / P3.OE | match | 3/3 points match |
| s2.md / home | B-READY covers N of 48 SSA economies | 27 | 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-pillars takeaway | Pillar furthest below all-100 average = Public Services | Public Services | Public Services | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-bready-topics takeaway / s2.md | Best topic in region = Labor (4), worst = Business Entry (14) | Labor 4 / Business Entry 14 | Topic: Labor 4 / Topic: Business Entr... | WDI IC.BRE.* | match |  |
| s2.md | Beats CIV/GHA/MLI on OE, trails CIV and GHA on the other two | yes | True | WDI IC.BRE.P* | match |  |
| s2-doing-business SEN | score | 59.3 | 59.275 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match |  |
| s2-doing-business SEN | global rank | 123 of 190 | 123 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business SEN | SSA rank | 16 of 48 | 16 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business SEN | TAB score | 60.9 | 60.85167 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match |  |
| s2-doing-business SEN | TAB global rank | 142 of 190 | 142 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business SEN | TAB SSA rank | 22 of 48 | 22 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business CIV | score | 60.7 | 60.68796 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match |  |
| s2-doing-business CIV | global rank | 110 of 190 | 110 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business CIV | SSA rank | 11 of 48 | 11 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business CIV | TAB score | 52.4 | 52.44345 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match |  |
| s2-doing-business CIV | TAB global rank | 163 of 190 | 163 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business CIV | TAB SSA rank | 30 of 48 | 30 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business GHA | score | 60.0 | 59.96017 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match |  |
| s2-doing-business GHA | global rank | 118 of 190 | 118 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business GHA | SSA rank | 13 of 48 | 13 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business GHA | TAB score | 54.8 | 54.83928 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match |  |
| s2-doing-business GHA | TAB global rank | 158 of 190 | 158 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business GHA | TAB SSA rank | 28 of 48 | 28 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business MLI | score | 52.9 | 52.94472 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match |  |
| s2-doing-business MLI | global rank | 148 of 190 | 148 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business MLI | SSA rank | 23 of 48 | 23 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business MLI | TAB score | 73.3 | 73.29979 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match |  |
| s2-doing-business MLI | TAB global rank | 95 of 190 | 95 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business MLI | TAB SSA rank | 7 of 48 | 7 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business MUS | score | 81.5 | 81.46811 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match |  |
| s2-doing-business MUS | global rank | 13 of 190 | 13 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business MUS | SSA rank | 1 of 48 | 1 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match |  |
| s2-doing-business MUS | TAB score | 81.0 | 81.00271 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match |  |
| s2-doing-business MUS | TAB global rank | 73 of 190 | 73 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business MUS | TAB SSA rank | 4 of 48 | 4 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match |  |
| s2-doing-business SSA avg | score avg (48) | 51.8 | 51.846074 | DB score json | match | n=48 |
| s2-doing-business SSA avg | TAB score avg (48) | 53.6 | 53.552201 | DB TAB json | match |  |
| s2-doing-business note / takeaways | Scored but not ranked (Liechtenstein) | LIE | LIE | DB jsons | match |  |
| takeaways (data-quality) | Re-ranking all 191 scores puts SEN at | 124 | 124 | DB score json | match | N=191 |
| s2-doing-business note | Re-rank of ranked economies vs official: differences | 0 | 0 | DB jsons | match |  |
| lib | WGI 2025: SSA economies with an estimate (rl) | 48 | 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | missing:  |
| s2-wgi-ranks Voice and Accountability | SEN estimate | 0.16 | 0.160694 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | SEN score | 60.7 | 60.671425 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | SSA avg score | 44.4 | 44.406337 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Voice and Accountability | global rank (all WGI economies) | 95 of 208 | 95 of 208 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | rank on score equals rank on estimate | 95 | 95 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | SSA rank 2025 | 9 of 48 | 9 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | SSA rank 2005 | 12 of 47 | 12 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | CIV SSA rank | 18 of 48 | 18 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | GHA SSA rank | 7 of 48 | 7 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Voice and Accountability | MLI SSA rank | 35 of 48 | 35 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | SEN estimate | -0.17 | -0.166425 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | SEN score | 62.7 | 62.691713 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | SSA avg score | 54.2 | 54.207032 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Political Stability | global rank (all WGI economies) | 137 of 215 | 137 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | rank on score equals rank on estimate | 137 | 137 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | SSA rank 2025 | 16 of 48 | 16 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | SSA rank 2005 | 19 of 47 | 19 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | CIV SSA rank | 29 of 48 | 29 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Political Stability | MLI SSA rank | 48 of 48 | 48 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | SEN estimate | 0.25 | 0.250601 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | SEN score | 57.5 | 57.473121 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | SSA avg score | 38.1 | 38.115771 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Government Effectiveness | global rank (all WGI economies) | 89 of 213 | 89 of 213 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | rank on score equals rank on estimate | 89 | 89 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | SSA rank 2025 | 6 of 48 | 6 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | SSA rank 2005 | 10 of 47 | 10 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | CIV SSA rank | 12 of 48 | 12 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | GHA SSA rank | 7 of 48 | 7 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Government Effectiveness | MLI SSA rank | 41 of 48 | 41 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | SEN estimate | -0.26 | -0.26308 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | SEN score | 51.0 | 50.967389 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | SSA avg score | 43.2 | 43.233559 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Regulatory Quality | global rank (all WGI economies) | 124 of 213 | 124 of 213 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | rank on score equals rank on estimate | 124 | 124 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | SSA rank 2005 | 8 of 47 | 8 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | CIV SSA rank | 8 of 48 | 8 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Regulatory Quality | MLI SSA rank | 30 of 48 | 30 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | SEN estimate | -0.19 | -0.192705 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | SEN score | 55.5 | 55.456196 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | SSA avg score | 45.5 | 45.490902 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Rule of Law | global rank (all WGI economies) | 119 of 215 | 119 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | rank on score equals rank on estimate | 119 | 119 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | SSA rank 2005 | 7 of 47 | 7 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | CIV SSA rank | 17 of 48 | 17 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | GHA SSA rank | 8 of 48 | 8 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Rule of Law | MLI SSA rank | 34 of 48 | 34 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | SEN estimate | 0.15 | 0.150111 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | SEN score | 51.1 | 51.070625 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | SSA avg score | 34.1 | 34.052383 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | n=48 |
| s2-wgi-ranks Control of Corruption | global rank (all WGI economies) | 88 of 215 | 88 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | rank on score equals rank on estimate | 88 | 88 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | SSA rank 2025 | 6 of 48 | 6 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | SSA rank 2005 | 8 of 47 | 8 of 47 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | CIV SSA rank | 13 of 48 | 13 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks Control of Corruption | MLI SSA rank | 28 of 48 | 28 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-radar | Senegal scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Côte d'Ivoire scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Ghana scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Mali scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Benin scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Burkina Faso scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Guinea-Bissau scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Niger scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Togo scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Cabo Verde scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | The Gambia scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Guinea scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Liberia scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Nigeria scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Sierra Leone scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-radar | Sub-Saharan Africa, average of 48 economies scores | series n=6 | 6/6 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 6/6 points match |
| s2-wgi-rule-of-law | Senegal RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Côte d'Ivoire RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Ghana RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Mali RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Benin RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Burkina Faso RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Guinea-Bissau RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Niger RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Togo RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Cabo Verde RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | The Gambia RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Guinea RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Liberia RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Nigeria RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Sierra Leone RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law | Sub-Saharan Africa, unweighted average RL score | series n=21 | 21/21 equal | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 21/21 points match |
| s2-wgi-rule-of-law takeaway / s2.md | Best RL regional rank year = 2005 (7 of 47) | 2005, 7 of 47 | [2005] (7, 47) | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks takeaway / s2.md | Regional rank improved since 2005 on 4 dims (VA, PV, GE, CC) | VA, PV, GE, CC | Voice and Accountability, Political S... | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-radar takeaway / home / s2.md | Dimensions above SSA average | 6 | 6 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-radar takeaway / s2.md | Above all three peers on GE and CC | yes | True | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-cpi-ranks 2012 | SEN score | 36.0 | 36.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | CI low | 33.0 | 33.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | CI high | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | SSA avg | 33.0 | 33.297872 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | global rank | 94 of 176 | 94 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2012 | SSA rank | 16 of 47 | 16 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | TI published rank (Historical sheet) | 94 | 94.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2012 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | SEN score | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | CI low | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | CI high | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | SSA avg | 32.0 | 32.041667 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | global rank | 77 of 177 | 77 of 177 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2013 | SSA rank | 11 of 48 | 11 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | TI published rank (Historical sheet) | 77 | 77.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2013 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | CI low | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | CI high | 47.0 | 47.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | SSA avg | 33.0 | 32.702128 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | global rank | 69 of 175 | 69 of 175 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2014 | SSA rank | 10 of 47 | 10 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | TI published rank (Historical sheet) | 69 | 69.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2014 | sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | SEN score | 44.0 | 44.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | CI low | 40.0 | 40.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | CI high | 48.0 | 48.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | SSA avg | 32.0 | 32.26087 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | global rank | 61 of 168 | 61 of 168 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2015 | SSA rank | 8 of 46 | 8 of 46 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | TI published rank (Historical sheet) | 61 | 61.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2015 | sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | CI low | 40.0 | 40.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | SSA avg | 31.0 | 31.488889 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | global rank | 64 of 176 | 64 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2016 | SSA rank | 7 of 45 | 7 of 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | TI published rank (Historical sheet) | 64 | 64.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2016 | sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | CI low | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | SSA avg | 32.0 | 32.041667 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2017 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | TI published rank (Historical sheet) | 66 | 66.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2017 | TI published rank | 66 | 66.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | CI low | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | SSA avg | 32.0 | 32.270833 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2018 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | TI published rank (Historical sheet) | 67 | 67.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2018 | TI published rank | 67 | 67.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | CI low | 42.0 | 41.61644 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | CI high | 48.0 | 48.38356 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | SSA avg | 32.0 | 32.291667 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2019 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | TI published rank (Historical sheet) | 66 | 66.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2019 | TI published rank | 66 | 66.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | CI low | 43.0 | 42.82047 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | CI high | 47.0 | 47.17953 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | SSA avg | 32.0 | 32.416667 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2020 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | TI published rank (Historical sheet) | 67 | 67.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2020 | TI published rank | 67 | 67.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | CI low | 41.0 | 40.77586 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | CI high | 45.0 | 45.22414 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | SSA avg | 33.0 | 32.5625 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | global rank | 73 of 180 | 73 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2021 | SSA rank | 9 of 48 | 9 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | TI published rank (Historical sheet) | 73 | 73.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2021 | TI published rank | 73 | 73.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | CI low | 41.0 | 40.71161 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | CI high | 45.0 | 45.28839 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | SSA avg | 32.0 | 32.4375 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | global rank | 72 of 180 | 72 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2022 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | TI published rank (Historical sheet) | 72 | 72.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2022 | TI published rank | 72 | 72.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | CI low | 41.0 | 40.79152 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | CI high | 45.0 | 45.20848 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | SSA avg | 33.0 | 32.875 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | global rank | 70 of 180 | 70 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2023 | SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | TI published rank (Historical sheet) | 70 | 70.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2023 | TI published rank | 70 | 70.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | CI low | 43.0 | 42.68452 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | CI high | 47.0 | 47.31548 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | SSA avg | 33.0 | 32.541667 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | global rank | 69 of 180 | 69 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2024 | SSA rank | 7 of 48 | 7 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | TI published rank (Historical sheet) | 69 | 69.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2024 | TI published rank | 69 | 69.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | SEN score | 46.0 | 46.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | CI low | 44.0 | 44.07494 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | CI high | 48.0 | 47.92506 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | SSA avg | 32.0 | 32.104167 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | global rank | 65 of 182 | 65 of 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | Historical/CPI2025 sheet, all countries scored that year |
| s2-cpi-ranks 2025 | SSA rank | 6 of 48 | 6 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-ranks 2025 | TI published rank | 65 | 65.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-trend | Senegal CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Côte d'Ivoire CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Ghana CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Mali CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Benin CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Burkina Faso CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Guinea-Bissau CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Niger CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Togo CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Cabo Verde CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | The Gambia CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Guinea CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Liberia CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Nigeria CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Sierra Leone CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend | Sub-Saharan Africa, unweighted average CPI | series n=14 | 14/14 equal | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 14/14 points match |
| s2-cpi-trend note / s2.md | Countries scored range 2012-2025 | 168 to 182 | 168 to 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-trend note | SEN 2025 CI low (1 dp) | 44.1 | 44.07494 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-trend note | SEN 2025 CI high (1 dp) | 47.9 | 47.92506 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | CIV CPI 2025 | 43 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | CIV CPI SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | GHA CPI 2025 | 43 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | GHA CPI SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | MLI CPI 2025 | 28 | 28.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md / takeaways | MLI CPI SSA rank 2025 | 27 of 48 | 27 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2.md | Score reached 44 by 2015 and stayed 43 to 46 since | 44; 43-46 | 44.0; 43.0-46.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-lpi-components | Senegal LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Côte d'Ivoire LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Ghana LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Mali LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Benin LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Burkina Faso LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Guinea-Bissau LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Niger LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Togo LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | The Gambia LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Guinea LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Liberia LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Nigeria LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Sierra Leone LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-components | Sub-Saharan Africa, average of 39 economies LPI 2018 | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-ranks Overall LPI | SEN score | 2.25 | 2.252378 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Overall LPI | SSA avg | 2.45 | 2.448976 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Overall LPI | global | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Overall LPI | SSA | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Overall LPI | CIV SSA | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Overall LPI | GHA SSA | 13 of 39 | 13 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Overall LPI | MLI SSA | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | SEN score | 2.17 | 2.169242 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | SSA avg | 2.27 | 2.265486 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Customs | global | 130 of 160 | 130 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | SSA | 23 of 39 | 23 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | CIV SSA | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | GHA SSA | 11 of 39 | 11 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Customs | MLI SSA | 24 of 39 | 24 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | SEN score | 2.22 | 2.224286 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | SSA avg | 2.2 | 2.203006 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Infrastructure | global | 118 of 160 | 118 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | SSA | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | CIV SSA | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | GHA SSA | 9 of 39 | 9 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Infrastructure | MLI SSA | 14 of 39 | 14 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | SEN score | 2.36 | 2.363394 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | SSA avg | 2.52 | 2.521521 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks International shipments | global | 128 of 160 | 128 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | SSA | 25 of 39 | 25 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | CIV SSA | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | GHA SSA | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks International shipments | MLI SSA | 12 of 39 | 12 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | SEN score | 2.11 | 2.106639 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | SSA avg | 2.39 | 2.389739 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Logistics competence | global | 149 of 160 | 149 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | SSA | 32 of 39 | 32 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | CIV SSA | 1 of 39 | 1 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | GHA SSA | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Logistics competence | MLI SSA | 17 of 39 | 17 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | SEN score | 2.11 | 2.106639 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | SSA avg | 2.5 | 2.504103 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Tracking and tracing | global | 150 of 160 | 150 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | SSA | 33 of 39 | 33 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | CIV SSA | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | GHA SSA | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Tracking and tracing | MLI SSA | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | SEN score | 2.52 | 2.518404 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | SSA avg | 2.77 | 2.772084 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | n=39 |
| s2-lpi-ranks Timeliness | global | 145 of 160 | 145 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | SSA | 31 of 39 | 31 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | CIV SSA | 5 of 39 | 5 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | GHA SSA | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-ranks Timeliness | MLI SSA | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend | Senegal LPI overall | series n=6 | 6/6 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 6/6 points match |
| s2-lpi-trend | Côte d'Ivoire LPI overall | series n=6 | 6/6 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 6/6 points match |
| s2-lpi-trend | Ghana LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Mali LPI overall | series n=6 | 6/6 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 6/6 points match |
| s2-lpi-trend | Benin LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Burkina Faso LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Guinea-Bissau LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Niger LPI overall | series n=6 | 6/6 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 6/6 points match |
| s2-lpi-trend | Togo LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | The Gambia LPI overall | series n=6 | 6/6 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 6/6 points match |
| s2-lpi-trend | Guinea LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Liberia LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Nigeria LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend | Sierra Leone LPI overall | series n=5 | 5/5 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 5/5 points match |
| s2-lpi-trend | Sub-Saharan Africa, unweighted average LPI overall | series n=7 | 7/7 equal | data/raw/lpi/LP.LPI.*.XQ_source66.json | match | 7/7 points match |
| s2-lpi-trend note / s2.md | LPI global rank 2007 | 101 of 150 | 101 of 150 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2007 | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note / s2.md | LPI global rank 2010 | 58 of 155 | 58 of 155 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2010 | 2 of 36 | 2 of 36 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note / s2.md | LPI global rank 2012 | 110 of 155 | 110 of 155 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2012 | 17 of 38 | 17 of 38 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note / s2.md | LPI global rank 2014 | 101 of 160 | 101 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2014 | 11 of 42 | 11 of 42 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note / s2.md | LPI global rank 2016 | 132 of 160 | 132 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2016 | 26 of 40 | 26 of 40 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note / s2.md | LPI global rank 2018 | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI SSA rank 2018 | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI 2023 economies | 139 | 139 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend note | LPI 2023 SSA economies | 26 | 26 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-trend / s2.md | Peak score 2010 | 2.86 | 2.863148 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-lpi-components note / s2.md | Rank lower bound 2018 | 115 | 115.0 | data/raw/lpi/LP.LPI.OVRL.RK.LB csv | match |  |
| s2-lpi-components note / s2.md | Rank upper bound 2018 | 159 | 159.0 | data/raw/lpi/LP.LPI.OVRL.RK.UB csv | match |  |
| s2-lpi-ranks note | Official overall rank 2018 (LP.LPI.OVRL.RK) | 141 | 141.0 | data/raw/lpi/LP.LPI.OVRL.RK csv | match |  |
| s2-lpi-ranks takeaway / s2.md | Components below SSA avg | 5 | 5 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-index-ranks | WGI Voice and Accountability place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | WGI Political Stability place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks | WGI Government Effectiveness place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | WGI Regulatory Quality place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | WGI Rule of Law place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | WGI Control of Corruption place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | Corruption Perceptions Index place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | Logistics Performance Index (not in the 2023 edition) place | in the lower half | in the lower half | derived from the ranks above | match |  |
| s2-index-ranks | B-READY Regulatory Framework (pillar) place | in the top quarter | in the top quarter | derived from the ranks above | match |  |
| s2-index-ranks | B-READY Public Services (pillar) place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks | B-READY Operational Efficiency (pillar) place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks | B-READY International Trade (topic) place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks | Doing Business 2020, ease of doing business (discontinued) place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks | Doing Business 2020, trading across borders (discontinued) place | in the upper half | in the upper half | derived from the ranks above | match |  |
| s2-index-ranks takeaway / home / s2.md | Top quarter of SSA (of 12 current measures) | 7 | 7 | derived | match |  |
| s2-index-ranks takeaway / s2.md | Top quarter among 7 governance measures | 6 | 6 | derived | match |  |
| s2.md / takeaways | World: measures in middle two quarters (of 12) | 11 | 11 | derived | match |  |
| s2.md / takeaways | World bottom quarter = LPI | LPI | Logistics Performance Index (not in t... | derived | match |  |
| s2-index-ranks WGI Voice and Accountability | score | 60.7 | 60.671425 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Voice and Accountability | global | 95 of 208 | 95 of 208 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Voice and Accountability | SSA | 9 of 48 | 9 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Political Stability | score | 62.7 | 62.691713 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Political Stability | global | 137 of 215 | 137 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Political Stability | SSA | 16 of 48 | 16 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Government Effectiveness | score | 57.5 | 57.473121 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Government Effectiveness | global | 89 of 213 | 89 of 213 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Government Effectiveness | SSA | 6 of 48 | 6 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Regulatory Quality | score | 51.0 | 50.967389 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Regulatory Quality | global | 124 of 213 | 124 of 213 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Regulatory Quality | SSA | 10 of 48 | 10 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Rule of Law | score | 55.5 | 55.456196 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Rule of Law | global | 119 of 215 | 119 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Rule of Law | SSA | 10 of 48 | 10 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Control of Corruption | score | 51.1 | 51.070625 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Control of Corruption | global | 88 of 215 | 88 of 215 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks WGI Control of Corruption | SSA | 6 of 48 | 6 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks Corruption Perceptions Index | score | 46.0 | 46.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-index-ranks Corruption Perceptions Index | global | 65 of 182 | 65 of 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-index-ranks Corruption Perceptions Index | SSA | 6 of 48 | 6 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-index-ranks Logistics Performance Index (not in the 2023 edition) | score | 2.25 | 2.252378 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-index-ranks Logistics Performance Index (not in the 2023 edition) | global | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-index-ranks Logistics Performance Index (not in the 2023 edition) | SSA | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2-index-ranks B-READY Regulatory Framework (pillar) | score | 67.4 | 67.422805 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-index-ranks B-READY Regulatory Framework (pillar) | global | 48 of 100 | 48 of 100 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-index-ranks B-READY Regulatory Framework (pillar) | SSA | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-index-ranks B-READY Public Services (pillar) | score | 44.0 | 44.000776 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-index-ranks B-READY Public Services (pillar) | global | 70 of 100 | 70 of 100 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-index-ranks B-READY Public Services (pillar) | SSA | 10 of 27 | 10 of 27 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match |  |
| s2-index-ranks B-READY Operational Efficiency (pillar) | score | 56.7 | 56.735819 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-index-ranks B-READY Operational Efficiency (pillar) | global | 61 of 100 | 61 of 100 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-index-ranks B-READY Operational Efficiency (pillar) | SSA | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match |  |
| s2-index-ranks B-READY International Trade (topic) | score | 55.3 | 55.306615 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-index-ranks B-READY International Trade (topic) | global | 59 of 100 | 59 of 100 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-index-ranks B-READY International Trade (topic) | SSA | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match |  |
| s2-index-ranks Doing Business 2020, ease of doing business (discont... | score | 59.3 | 59.275 | DB score json | match |  |
| s2-index-ranks Doing Business 2020, ease of doing business (discont... | global (official) | 123 of 190 | 123 of 190 | DB rank json | match |  |
| s2-index-ranks Doing Business 2020, ease of doing business (discont... | SSA | 16 of 48 | 16 of 48 | DB rank json | match |  |
| s2-index-ranks Doing Business 2020, trading across borders (discont... | score | 60.9 | 60.85167 | DB TAB score json | match |  |
| s2-index-ranks Doing Business 2020, trading across borders (discont... | global (official) | 142 of 190 | 142 of 190 | DB TAB rank json | match |  |
| s2-index-ranks Doing Business 2020, trading across borders (discont... | SSA | 22 of 48 | 22 of 48 | DB TAB rank json | match |  |
| s2.md 2.4 peers | Ghana ranks above SEN on VA, PV, RQ, RL (not GE, CC) | yes | True | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2.md 2.4 peers | CIV above SEN only on Regulatory Quality (8 of 48) | Regulatory Quality, 8 | Regulatory Quality, 8 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2.md 2.4 peers | Mali Political Stability SSA rank (48 of 48) | 48 | 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2.md 2.4 over time | Slipped since 2005 on RQ and RL | Regulatory Quality, Rule of Law | Regulatory Quality, Rule of Law | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-wgi-ranks note / takeaways | Rank on score vs rank on estimate, all economies x 6 dims (differences) | 0 | 0 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | 1279 economy-dimension pairs |
| s2-cpi-trend note / takeaways | Our CPI rank vs TI published rank, all countries 2012-2025 (differences) | 0 | 0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 2494 country-years |
| s2-doing-business note | TAB re-rank vs official (differences) | 0 | 0 | DB TAB jsons | match |  |
| takeaways (data-quality) LPI | Overall rank vs official, editions 2007-2018 (differences) | 0 | 0 | data/raw/lpi/LP.LPI.OVRL.RK + XQ json | match | 940 economy-editions compared |
| s2-lpi-ranks note / takeaways | Economies whose 2018 component rank differs from official | 4 | 4 | data/raw/lpi/LP.LPI.*.RK | match | COM,PER,TCD,ZWE |
| s2-lpi-ranks note | Senegal not among them | not among | True | data/raw/lpi/LP.LPI.*.RK | match |  |
| s2-lpi-trend takeaway | 2.25 in 2018 is the lowest of 6 editions | lowest of 6 | 6 editions, min year 2018 | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2.md 2.6 | Infrastructure the only component above the SSA average | Infrastructure | Infrastructure | data/raw/lpi/LP.LPI.*.XQ_source66.json | match |  |
| s2 poverty notes / s2.md | SEN 2001 survey | ESAM-II | ESAM-II | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | SEN 2005 survey | ESPS-I | ESPS-I | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | SEN 2011 survey | ESPS-II | ESPS-II | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | SEN 2018 survey | EHCVM | EHCVM | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | SEN 2021 survey | EHCVM | EHCVM | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | CIV 2015 survey | ENV | ENV | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | CIV 2018 survey | EHCVM | EHCVM | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes / s2.md | MLI 2018 survey | EHCVM | EHCVM | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2 poverty notes | Mali survey before 2018 is ELIM | ELIM | 2009: ELIM | data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json | match |  |
| s2.md / s2-gini | Gini 2021 | 36.2 | 36.2 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-poverty-215 (label evidence) | SEN 2018 in SI.POV.DDAY_v202207_focus4.json ($1.90 2011 PPP) | 7.55-7.65 | 7.6 | data/raw/wdi_archive/SI.POV.DDAY_v202207_focus4.json | match |  |
| s2-poverty-215 (label evidence) | SEN 2018 in SI.POV.DDAY_v202504_focus4.json ($2.15 2017 PPP) | 9.15-9.35 | 9.2 | data/raw/wdi_archive/SI.POV.DDAY_v202504_focus4.json | match |  |
| s2-poverty-215 (label evidence) | SEN 2018 in SI.POV.DDAY_v202506_focus4.json ($3.00 2021 PPP) | 19.05-19.15 | 19.1 | data/raw/wdi_archive/SI.POV.DDAY_v202506_focus4.json | match |  |
| s2-poverty-300 (PIP raw cross-check) | SEN $3.00 2011 headcount x100 | 53.3 | 53.287521 | data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv | match |  |
| s2-poverty-300 (PIP raw cross-check) | SEN $3.00 2018 headcount x100 | 19.1 | 19.149699 | data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv | match |  |
| s2-poverty-300 (PIP raw cross-check) | SEN $3.00 2021 headcount x100 | 17.9 | 17.887472 | data/raw/pip/pip_SEN_all_years_povline3_ppp2021.csv | match |  |
| s2.md / s2-doing-business note | Quote in saved statement (case-insensitive: source opens the sentence with 'After') | found | True | data/raw/doing_business/wb_statement_2021-09-16/...html | match |  |
| s2.md / s2-doing-business note | Statement date 16 September 2021 | found | True | same | match |  |

### Section 3 (openness and trade patterns)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s3-openness | Senegal | series n=23 | 23/23 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 23/23 points match |
| s3-openness | Cote d'Ivoire | series n=23 | 23/23 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 23/23 points match |
| s3-openness | Ghana | series n=22 | 22/22 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 22/22 points match |
| s3-openness | Mali | series n=23 | 23/23 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 23/23 points match |
| s3-openness | Sub-Saharan Africa | series n=14 | 14/14 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 14/14 points match |
| s3-openness | World | series n=23 | 23/23 equal | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 23/23 points match |
| s3-openness / s3.md / home | SEN 2025 | 71.1 | 71.068706 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness / s3.md | SEN 2003 | 50.8 | 50.82122 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3.md | Peak 79.4% in 2022 | 79.4 in 2022 | 79.4 in 2022 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness / s3.md | SEN avg 2011-2024 | 63.1 | 63.095254 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness / s3.md | SSF avg 2011-2024 | 57.8 | 57.840467 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness note | SSF has values only 2011-2024 within 2003-2025 (14 years) | 2011-2024, 14 | 2011-2024, 14 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness note | 2024 is the latest year with >= 160 economies | 2024 | 2024: 172, 2025: 138 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank SEN | value 2024 | 68.2 | 68.236351 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank SEN | global | 107 of 172 | 107 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank SEN | SSA | 18 of 42 | 18 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank CIV | value 2024 | 51.3 | 51.264985 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank CIV | global | 130 of 172 | 130 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank CIV | SSA | 23 of 42 | 23 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank GHA | value 2024 | 69.0 | 68.966872 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank GHA | global | 106 of 172 | 106 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank GHA | SSA | 17 of 42 | 17 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank MLI | value 2024 | 49.8 | 49.766485 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank MLI | global | 133 of 172 | 133 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank MLI | SSA | 25 of 42 | 25 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank SSF | aggregate 2024 | 55.7 | 55.676766 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank / s3.md | median all ranked 2024 | 79.9 | 79.947278 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank / s3.md | median SSA 2024 | 59.0 | 59.01496 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness rank field / home | global | 107 of 172 | 107 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness rank field / home | SSA | 18 of 42 | 18 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-exports-imports-gdp | Senegal: exports | series n=23 | 23/23 equal | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2_4727.csv | match | 23/23 points match |
| s3-exports-imports-gdp | Senegal: imports | series n=23 | 23/23 equal | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match | 23/23 points match |
| s3-exports-imports-gdp | Sub-Saharan Africa: exports | series n=23 | 23/23 equal | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2_4727.csv | match | 23/23 points match |
| s3-exports-imports-gdp | Sub-Saharan Africa: imports | series n=23 | 23/23 equal | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match | 23/23 points match |
| s3-exports-imports-gdp / s3.md | imports 2025 | 38.6 | 38.580838 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match |  |
| s3-exports-imports-gdp / s3.md | exports 2025 | 32.5 | 32.487868 | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2_4727.csv | match |  |
| s3-exports-imports-gdp / s3.md | gap 2025 | 6.1 | 6.09297 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match |  |
| s3-goods-balance | Goods exports bn | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 21/21 points match |
| s3-goods-balance | Goods imports bn | series n=21 | 21/21 equal | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match | 21/21 points match |
| s3-goods-balance | Goods balance bn (BX - BM) | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 21/21 points match |
| s3-goods-balance | Goods balance bn vs BN.GSR.MRCH.CD | series n=21 | 21/21 equal | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match | 21/21 points match |
| s3-goods-balance / s3.md / home | Goods deficit in every year 2003-2023 (21 years) | 21 of 21 | 21 of 21 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance / s3.md | goods exports 2023 bn | 5.5 | 5.520415 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance / s3.md | goods imports 2023 bn | 10.8 | 10.840983 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match |  |
| s3-goods-balance / s3.md | goods gap 2023 bn | 5.3 | 5.320569 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance / s3.md / home | goods deficit 2023 % GDP (BN.GSR.MRCH.CD / WDI GDP) | -17.3 | -17.332913 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance note | Widest dollar gap in 2023 | 2023 | 2023 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance note / s3.md | Widest % GDP in 2008 at 20.2% | 2008, -20.2 | 2008, -20.2 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance / s3.md | exports 2023/2003 | 4.4 | 4.393196 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance / s3.md | imports 2023/2003 | 5.3 | 5.251999 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match |  |
| s3-goods-balance-peers | Senegal | series n=21 | 21/21 equal | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match | 21/21 points match |
| s3-goods-balance-peers | Cote d'Ivoire | series n=20 | 20/20 equal | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match | 20/20 points match |
| s3-goods-balance-peers | Ghana | series n=23 | 23/23 equal | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match | 23/23 points match |
| s3-goods-balance-peers | Mali | series n=22 | 22/22 equal | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match | 22/22 points match |
| s3-goods-balance-peers / s3.md | CIV 2024 | 6.3 | 6.262269 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers / s3.md | CIV latest year | 2024 | 2024 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers / s3.md | GHA 2025 | 12.1 | 12.079409 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers / s3.md | GHA latest year | 2025 | 2025 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers / s3.md | MLI 2024 | 0.0 | -0.044785 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers / s3.md | MLI latest year | 2024 | 2024 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-services-balance | Services exports bn | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 21/21 points match |
| s3-services-balance | Services imports bn | series n=21 | 21/21 equal | data/raw/wdi/BM.GSR.NFSV.CD/API_BM.GSR.NFSV.CD_DS2_en_csv_v2_7712.csv | match | 21/21 points match |
| s3-services-balance | Services balance bn | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 21/21 points match |
| s3-services-balance / s3.md | services exports 2023 bn | 1.5 | 1.480427 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance / s3.md | services imports 2023 bn | 4.1 | 4.07523 | data/raw/wdi/BM.GSR.NFSV.CD/API_BM.GSR.NFSV.CD_DS2_en_csv_v2_7712.csv | match |  |
| s3-services-balance / s3.md | services deficit 2023 bn | 2.6 | 2.594802 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance / s3.md / home | services deficit 2023 % GDP | -8.5 | -8.453135 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance / s3.md / home | No services surplus in 21 years 2003-2023 | 0 surplus of 21 | 0 surplus of 21 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance-peers / s3.md | services balance avg 2003-2023 % GDP | -2.2 | -2.1654 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance-peers | Senegal | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 21/21 points match |
| s3-services-balance-peers | Cote d'Ivoire | series n=20 | 20/20 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 20/20 points match |
| s3-services-balance-peers | Ghana | series n=23 | 23/23 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 23/23 points match |
| s3-services-balance-peers | Mali | series n=22 | 22/22 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 22/22 points match |
| s3-services-balance-peers / s3.md | CIV 2024 | -6.2 | -6.22017 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance-peers / s3.md | GHA 2025 | -4.0 | -4.009524 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance-peers / s3.md | MLI 2024 | -4.8 | -4.788773 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-current-account | Senegal | series n=21 | 21/21 equal | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 21/21 points match |
| s3-current-account | Cote d'Ivoire | series n=20 | 20/20 equal | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 20/20 points match |
| s3-current-account | Ghana | series n=23 | 23/23 equal | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 23/23 points match |
| s3-current-account | Mali | series n=22 | 22/22 equal | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 22/22 points match |
| s3-current-account / s3.md | CA deficit 21 of 21 years | 21 of 21 | 21 of 21 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match |  |
| s3-current-account / s3.md | CA average 2003-2023 | -8.6 | -8.589199 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match |  |
| s3-current-account / s3.md | Widest CA gap -19.9 in 2022 | -19.9 in 2022 | -19.9 in 2022 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match |  |
| s3-current-account / s3.md | CA 2023 | -19.8 | -19.78034 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match |  |
| s3-current-account / s3.md | G&S deficit 2023 % GDP (BN.GSR.GNFS.CD / GDP) | -25.8 | -25.786049 | data/raw/wdi/BN.GSR.GNFS.CD/API_BN.GSR.GNFS.CD_DS2_en_csv_v2_6284.csv | match |  |
| takeaways (data-quality) | Max relative gap net G&S vs goods net + services net (%, 4 economies) | 0.006 | 0.005787 | WDI BN.GSR.GNFS.CD, BN.GSR.MRCH.CD, BX/BM.GSR.NFSV.CD | match |  |
| s3-services-share | Senegal | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 21/21 points match |
| s3-services-share | Cote d'Ivoire | series n=20 | 20/20 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 20/20 points match |
| s3-services-share | Ghana | series n=23 | 23/23 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 23/23 points match |
| s3-services-share | Mali | series n=22 | 22/22 equal | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 22/22 points match |
| s3-services-share / s3.md | services share 2003 | 31.1 | 31.12938 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-share / s3.md | services share 2023 | 21.1 | 21.146417 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-share / s3.md | Peak 41.5% in 2007 | 41.5 in 2007 | 41.5 in 2007 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-export-structure | Agriculture and food | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-structure | Fish | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-structure | Fuels and mining | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-structure | Chemicals | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-structure | Manufacturing | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-structure | Other | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Agriculture and food | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Fish | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Fuels and mining | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Chemicals | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Manufacturing | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-import-structure | Other | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-composition-shift-table Exports Agriculture and food | 2003 | 20.1 | 20.083449 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Agriculture and food | 2013 | 24.2 | 24.156172 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Agriculture and food | 2024 | 17.9 | 17.916712 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Agriculture and food | change | -2.2 | -2.166737 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Fish | 2003 | 25.8 | 25.77467 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fish | 2013 | 15.2 | 15.240639 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fish | 2024 | 6.2 | 6.180708 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fish | change | -19.6 | -19.593962 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Fuels (HS 27) | 2003 | 8.2 | 8.150049 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fuels (HS 27) | 2013 | 6.7 | 6.723289 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fuels (HS 27) | 2024 | 31.0 | 31.036017 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Fuels (HS 27) | change | 22.9 | 22.885967 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Mining excluding fuels (gold, ph... | 2003 | 4.8 | 4.801383 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Mining excluding fuels (gold, ph... | 2013 | 25.3 | 25.258728 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Mining excluding fuels (gold, ph... | 2024 | 22.6 | 22.553028 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Mining excluding fuels (gold, ph... | change | 17.8 | 17.751644 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Chemicals | 2003 | 21.4 | 21.356505 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Chemicals | 2013 | 7.7 | 7.738605 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Chemicals | 2024 | 9.4 | 9.374154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Chemicals | change | -12.0 | -11.982351 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Manufacturing | 2003 | 19.8 | 19.785434 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Manufacturing | 2013 | 20.8 | 20.845701 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Manufacturing | 2024 | 12.9 | 12.910191 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Manufacturing | change | -6.9 | -6.875243 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Exports Other | 2003 | 0.0 | 0.04851 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Other | 2013 | 0.0 | 0.036865 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Other | 2024 | 0.0 | 0.029191 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Exports Other | change | -0.0 | -0.019319 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Agriculture and food | 2003 | 26.8 | 26.751927 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Agriculture and food | 2013 | 22.3 | 22.288445 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Agriculture and food | 2024 | 19.1 | 19.108698 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Agriculture and food | change | -7.6 | -7.643229 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Fish | 2003 | 0.2 | 0.1921 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fish | 2013 | 0.3 | 0.299984 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fish | 2024 | 0.7 | 0.730854 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fish | change | 0.5 | 0.538754 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Fuels (HS 27) | 2003 | 17.3 | 17.319357 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fuels (HS 27) | 2013 | 25.9 | 25.864734 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fuels (HS 27) | 2024 | 26.8 | 26.840849 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Fuels (HS 27) | change | 9.5 | 9.521492 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Mining excluding fuels (gold, ph... | 2003 | 2.6 | 2.627637 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Mining excluding fuels (gold, ph... | 2013 | 0.7 | 0.674728 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Mining excluding fuels (gold, ph... | 2024 | 0.9 | 0.892344 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Mining excluding fuels (gold, ph... | change | -1.7 | -1.735293 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Chemicals | 2003 | 8.9 | 8.94654 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Chemicals | 2013 | 8.0 | 7.979458 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Chemicals | 2024 | 6.3 | 6.269632 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Chemicals | change | -2.7 | -2.676908 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Manufacturing | 2003 | 44.1 | 44.146735 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Manufacturing | 2013 | 42.9 | 42.875487 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Manufacturing | 2024 | 46.2 | 46.1553 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Manufacturing | change | 2.0 | 2.008566 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3-composition-shift-table Imports Other | 2003 | 0.0 | 0.015704 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Other | 2013 | 0.0 | 0.017164 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Other | 2024 | 0.0 | 0.002322 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table Imports Other | change | -0.0 | -0.013382 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | change shown to 1 dp; tolerance 0.05 + rounding of the two shares |
| s3.md / home / takeaways (exports) | Fuels and mining 2003 | 13.0 | 12.951433 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fuels and mining 2024 | 53.6 | 53.589044 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Agriculture and food 2024 | 17.9 | 17.916712 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Manufacturing 2024 | 12.9 | 12.910191 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Chemicals 2024 | 9.4 | 9.374154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fish 2024 | 6.2 | 6.180708 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Chemicals 2003 | 21.4 | 21.356505 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fish 2003 | 25.8 | 25.77467 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways (imports) | Manufacturing 2024 | 46.2 | 46.1553 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways (imports) | Agriculture and food 2024 | 19.1 | 19.108698 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways (imports) | Chemicals 2024 | 6.3 | 6.269632 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways (imports) | Manufacturing 2003 | 44.1 | 44.146735 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways (imports) | Fuels and mining 2024 | 27.7 | 27.733193 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md (imports) | Fuels (HS 27) 2024 | 26.8 | 26.840849 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | Fuels (HS 27) exports 2024 | 31.0 | 31.036017 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | Other mining exports 2024 | 22.6 | 22.553028 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table takeaway / s3.md | Chem + Manuf exports 2003 | 41.1 | 41.141939 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-composition-shift-table takeaway / s3.md | Chem + Manuf exports 2024 | 22.3 | 22.284345 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-structure takeaway | Manuf + Chem imports 2024 | 52.4 | 52.424932 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-structure takeaway | Manuf + Chem imports 2003 | 53.1 | 53.093274 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-structure note / s3.md | BACI exports 2024 bn | 6.8 | 6.827641 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-structure note / s3.md | BACI imports 2024 bn | 14.2 | 14.165669 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift | Senegal | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-commodity-shift | Cote d'Ivoire | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-commodity-shift | Ghana | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-commodity-shift | Mali | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| takeaways (data-quality) | Manufactures share HS6 file vs HS2 file, max gap (points) | 0.0 | 0.0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | SEN manufactures 2003 | 40.6 | 40.635381 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | SEN manufactures 2024 | 20.4 | 20.42104 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways | Primary commodities 2003 (100 - manuf) | 59.4 | 59.364619 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / takeaways | Primary commodities 2024 | 79.6 | 79.57896 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | CIV 2024 | 18.7 | 18.698484 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | GHA 2024 | 6.1 | 6.065796 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | MLI 2024 | 19.3 | 19.318187 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | MLI 2003 | 95.3 | 95.334902 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | CIV 2003 | 26.1 | 26.056258 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift / s3.md | GHA 2003 | 14.9 | 14.86432 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift note / s3.md | Mali HS52 share 2003 | 84.1 | 84.082399 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift note / s3.md | Mali exports 2003 bn | 0.2 | 0.199062 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift note | Mali HS71 share 2003 | 0.7 | 0.711655 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-commodity-shift note | Mali HS71 share 2024 | 55.8 | 55.797954 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports | Top-10 HS4 headings and order (2024) | 2710,2709,7108,2809,1202,303,2523,251... | 2710,2709,7108,2809,1202,303,2523,251... | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2710 | 2024 value million USD | 1175.7 | 1175.680372 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2710 | share 2003 | 5.98 | 5.984726 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2710 | share 2013 | 6.41 | 6.413823 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2710 | share 2024 | 17.22 | 17.219423 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2710 | Name derived from official HS 2002 heading | Petroleum oils and oils obtained from... | Petroleum oils and oils obtained from... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2710 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 2709 | 2024 value million USD | 918.6 | 918.61137 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2709 | share 2003 | 1.83 | 1.833122 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2709 | share 2013 | 0.0 | 0.003861 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2709 | share 2024 | 13.45 | 13.454301 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2709 | Name derived from official HS 2002 heading | Petroleum oils and oils obtained from... | Petroleum oils and oils obtained from... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2709 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 7108 | 2024 value million USD | 822.7 | 822.715783 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 7108 | share 2003 | 0.06 | 0.057964 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 7108 | share 2013 | 15.2 | 15.201027 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 7108 | share 2024 | 12.05 | 12.049781 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 7108 | Name derived from official HS 2002 heading | Gold unwrought or in semi-manufacture... | Gold (including gold plated with plat... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 7108 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 2809 | 2024 value million USD | 452.6 | 452.587838 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2809 | share 2003 | 11.01 | 11.011516 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2809 | share 2013 | 3.53 | 3.531575 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2809 | share 2024 | 6.63 | 6.628759 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2809 | Name derived from official HS 2002 heading | Phosphoric acid | Diphosphorus pentaoxide; phosphoric a... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2809 | Broad group | Chemicals | Chemicals | rule in chart note | match |  |
| s3-top-exports 1202 | 2024 value million USD | 310.9 | 310.915262 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 1202 | share 2003 | 0.01 | 0.008676 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 1202 | share 2013 | 0.95 | 0.953497 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 1202 | share 2024 | 4.55 | 4.553773 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 1202 | Name derived from official HS 2002 heading | Ground-nuts, not roasted or otherwise... | Ground-nuts, not roasted or otherwise... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 1202 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-exports 303 | 2024 value million USD | 235.6 | 235.560845 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 303 | share 2003 | 4.14 | 4.144777 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 303 | share 2013 | 8.78 | 8.776563 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 303 | share 2024 | 3.45 | 3.450106 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 303 | Name derived from official HS 2002 heading | Fish, frozen | Fish, frozen, excluding fish fillets ... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 303 | Broad group | Fish | Fish | rule in chart note | match |  |
| s3-top-exports 2523 | 2024 value million USD | 176.0 | 176.049774 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2523 | share 2003 | 1.12 | 1.124221 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2523 | share 2013 | 5.81 | 5.814131 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2523 | share 2024 | 2.58 | 2.578486 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2523 | Name derived from official HS 2002 heading | Portland cement, aluminous cement, sl... | Portland cement, aluminous cement, sl... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2523 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 2510 | 2024 value million USD | 168.5 | 168.514946 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2510 | share 2003 | 1.28 | 1.277643 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2510 | share 2013 | 1.49 | 1.490101 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2510 | share 2024 | 2.47 | 2.468128 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2510 | Name derived from official HS 2002 heading | Natural calcium phosphates, natural a... | Natural calcium phosphates, natural a... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2510 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 2614 | 2024 value million USD | 167.7 | 167.683096 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2614 | share 2003 | 0.0 | 0.0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2614 | share 2013 | 0.0 | 0.0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2614 | share 2024 | 2.46 | 2.455945 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2614 | Name derived from official HS 2002 heading | Titanium ores and concentrates | Titanium ores and concentrates. | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2614 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-exports 2104 | 2024 value million USD | 148.7 | 148.663998 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2104 | share 2003 | 1.32 | 1.322104 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2104 | share 2013 | 3.94 | 3.938854 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2104 | share 2024 | 2.18 | 2.177385 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports 2104 | Name derived from official HS 2002 heading | Soups and broths and preparations the... | Soups and broths and preparations the... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-exports 2104 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-imports | Top-10 HS4 headings and order (2024) | 2710,2709,1006,8703,1001,3004,8905,19... | 2710,2709,1006,8703,1001,3004,8905,19... | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2710 | 2024 value million USD | 2607.6 | 2607.600708 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2710 | share 2003 | 5.09 | 5.092546 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2710 | share 2013 | 14.79 | 14.787859 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2710 | share 2024 | 18.41 | 18.407889 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2710 | Name derived from official HS 2002 heading | Petroleum oils and oils obtained from... | Petroleum oils and oils obtained from... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 2710 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-imports 2709 | 2024 value million USD | 760.0 | 759.9522 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2709 | share 2003 | 10.26 | 10.258844 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2709 | share 2013 | 8.88 | 8.881647 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2709 | share 2024 | 5.36 | 5.364746 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 2709 | Name derived from official HS 2002 heading | Petroleum oils and oils obtained from... | Petroleum oils and oils obtained from... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 2709 | Broad group | Fuels and mining | Fuels and mining | rule in chart note | match |  |
| s3-top-imports 1006 | 2024 value million USD | 545.9 | 545.853525 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1006 | share 2003 | 7.79 | 7.790102 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1006 | share 2013 | 5.83 | 5.827122 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1006 | share 2024 | 3.85 | 3.853355 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1006 | Name derived from official HS 2002 heading | Rice | Rice. | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 1006 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-imports 8703 | 2024 value million USD | 315.9 | 315.94858 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8703 | share 2003 | 2.9 | 2.896819 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8703 | share 2013 | 2.07 | 2.074521 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8703 | share 2024 | 2.23 | 2.230382 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8703 | Name derived from official HS 2002 heading | Motor cars and other motor vehicles p... | Motor cars and other motor vehicles p... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 8703 | Broad group | Manufacturing | Manufacturing | rule in chart note | match |  |
| s3-top-imports 1001 | 2024 value million USD | 282.0 | 282.031117 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1001 | share 2003 | 1.96 | 1.958716 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1001 | share 2013 | 2.41 | 2.410624 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1001 | share 2024 | 1.99 | 1.990948 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1001 | Name derived from official HS 2002 heading | Wheat and meslin | Wheat and meslin. | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 1001 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-imports 3004 | 2024 value million USD | 268.5 | 268.539076 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 3004 | share 2003 | 2.64 | 2.64071 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 3004 | share 2013 | 2.13 | 2.134732 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 3004 | share 2024 | 1.9 | 1.895703 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 3004 | Name derived from official HS 2002 heading | Medicaments consisting of mixed or un... | Medicaments (excluding goods of headi... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 3004 | Broad group | Chemicals | Chemicals | rule in chart note | match |  |
| s3-top-imports 8905 | 2024 value million USD | 261.2 | 261.2186 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8905 | share 2003 | 0.0 | 6.5e-05 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8905 | share 2013 | 2.13 | 2.130999 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8905 | share 2024 | 1.84 | 1.844026 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8905 | Name derived from official HS 2002 heading | Light-vessels, fire-floats, dredgers,... | Light-vessels, fire-floats, dredgers,... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 8905 | Broad group | Manufacturing | Manufacturing | rule in chart note | match |  |
| s3-top-imports 1901 | 2024 value million USD | 242.4 | 242.40501 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1901 | share 2003 | 1.08 | 1.077187 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1901 | share 2013 | 1.52 | 1.515758 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1901 | share 2024 | 1.71 | 1.711215 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1901 | Name derived from official HS 2002 heading | Food preparations of flour, groats, m... | Malt extract; food preparations of fl... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 1901 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-imports 1701 | 2024 value million USD | 228.7 | 228.712881 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1701 | share 2003 | 0.57 | 0.565812 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1701 | share 2013 | 1.2 | 1.196528 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1701 | share 2024 | 1.61 | 1.614558 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 1701 | Name derived from official HS 2002 heading | Cane or beet sugar and chemically pur... | Cane or beet sugar and chemically pur... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 1701 | Broad group | Agriculture and food | Agriculture and food | rule in chart note | match |  |
| s3-top-imports 8704 | 2024 value million USD | 199.4 | 199.400277 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8704 | share 2003 | 1.52 | 1.517492 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8704 | share 2013 | 1.24 | 1.243339 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8704 | share 2024 | 1.41 | 1.40763 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports 8704 | Name derived from official HS 2002 heading | Motor vehicles for the transport of g... | Motor vehicles for the transport of g... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s3-top-imports 8704 | Broad group | Manufacturing | Manufacturing | rule in chart note | match |  |
| s3-top-exports takeaway / s3.md | Top 10 share 2024 | 67.0 | 67.036086 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports / s3.md | Top 10 share 2024 | 40.3 | 40.320452 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports note / s3.md | Largest heading 2003 | 2809 at 11.0 | 2809 at 11.0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports note / s3.md | Largest heading 2013 | 7108 at 15.2 | 7108 at 15.2 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-imports note / s3.md | Largest heading 2003 | 2709 at 10.3 | 2709 at 10.3 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-top-exports takeaway | HS2710 share 2003 (6.0) | 6.0 | 5.984726 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS2710 share 2024 | 17.2 | 17.219423 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS2709 share 2024 | 13.5 | 13.454301 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS7108 share 2024 | 12.0 | 12.049781 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md imports | HS2710 share 2024 | 18.4 | 18.407889 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md imports | HS2709 share 2024 | 5.4 | 5.364746 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md imports | HS1006 share 2024 | 3.9 | 3.853355 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share | All fuels (HS 27), BACI | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-fuel-export-share | Crude oil (HS 2709), BACI | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-fuel-export-share / s3.md | fuels 2003 | 8.2 | 8.150049 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share / s3.md | fuels 2023 | 18.7 | 18.709003 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share / s3.md | fuels 2024 | 31.0 | 31.036017 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share / s3.md | crude 2024 share | 13.5 | 13.454301 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share / s3.md | crude 2024 bn | 0.92 | 0.918611 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share note / s3.md | HS2710 share of fuel exports 2023 (BACI) | 96.9 | 96.930194 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-exports-comtrade note | HS271113 share of HS2711 exports, BACI 2024 | 99.98 | 99.975532 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners | BACI 2024 | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s3-export-partners | BACI 2013 | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s3-export-partners | Top 10 destinations and order 2024 | MLI,CHN,IND,CHE,ESP,USA,GMB,AUS,GIN,CIV | MLI,CHN,IND,CHE,ESP,USA,GMB,AUS,GIN,CIV | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners takeaway / s3.md | Top 10 share 2024 | 73.3 | 73.261616 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | MLI export share 2024 | 19.2 | 19.194978 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | CHN export share 2024 | 15.0 | 15.046018 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | IND export share 2024 | 9.9 | 9.864709 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | CHE export share 2024 | 8.8 | 8.808082 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | ESP export share 2024 | 4.3 | 4.308622 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners takeaway | Mali 2013 | 15.0 | 15.044346 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners takeaway | China 2013 | 1.4 | 1.399462 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners | BACI 2024 | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s3-import-partners | BACI 2013 | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s3-import-partners | Top 10 sources and order 2024 | CHN,FRA,RUS,IND,BEL,ARE,NGA,ESP,TUR,NIC | CHN,FRA,RUS,IND,BEL,ARE,NGA,ESP,TUR,NIC | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners takeaway / s3.md | Top 10 share 2024 | 59.9 | 59.912389 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | CHN import share 2024 | 17.7 | 17.718807 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | FRA import share 2024 | 9.1 | 9.127194 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | RUS import share 2024 | 6.7 | 6.720145 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | IND import share 2024 | 4.9 | 4.868399 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | BEL import share 2024 | 4.6 | 4.5601 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners takeaway | China 2013 | 9.2 | 9.233252 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| takeaways (data-quality) | Nicaragua import share BACI 2024 | 2.7 | 2.706102 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to MLI: fuels share | 61 | 60.520134 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to CHN: fuels share | 57 | 56.77426 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to IND: chemicals 28-29 share | 67 | 67.219738 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to CHE: HS71 share | 93 | 92.520783 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to AUS: HS71 share | 98 | 98.27304 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-partners note / s3-partner-shares note / s3.md | exports to CIV: fish share | 64 | 64.227391 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from RUS: fuels share | 86 | 85.763955 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from BEL: fuels share | 69 | 68.747738 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from ARE: fuels share | 65 | 64.778087 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from NGA: fuels share | 94 | 94.074917 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from NIC: fuels share | 98 | 98.009119 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from CHN: machinery+electrical 84-85 share | 23 | 22.596528 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-import-partners note / s3.md | imports from CHN: textiles+clothing 50-63 share | 14 | 14.498053 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares | Mali | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares | China | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares | India | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares | Switzerland | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares | Spain | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares | USA | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-shares takeaway / s3.md | Mali top destination in 20 of 22 years | 20 of 22 | 20 of 22 (others: [(2003, 'FRA'), (20... | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares / s3.md | CHN 2003 | 1.5 | 1.508565 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares / s3.md | MLI 2003 | 10.3 | 10.265203 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares / s3.md | IND 2003 | 12.9 | 12.864835 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares / s3.md | IND 2024 | 9.9 | 9.864709 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-shares takeaway | Rose most: China then Mali; biggest fall: India (among the 6 shown) | CHN, MLI / IND | ['CHN', 'MLI'] / IND | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-export-destinations-blocs | WAEMU (customs and monetary union) | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-destinations-blocs | Other ECOWAS members (membership as of the data years) | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-destinations-blocs | Other Sub-Saharan Africa | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-export-destinations-blocs | Rest of the world | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3.md | WAEMU share 2024 | 25.9 | 25.933336 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | ECOWAS share 2024 | 33.3 | 33.330971 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md | ECOWAS share 2003 | 33.7 | 33.70338 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / s3-export-destinations-blocs takeaway | Imports from ECOWAS 2024 | 5.5 | 5.495758 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-exports note | BACI exporter codes 2024 dropped as non-WB economies | 18 | 18 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-exports note | Ranked exporters 2024 | 208 | 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-imports note | BACI importer codes 2024 dropped | 18 | 18 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-imports note | Ranked importers 2024 | 208 | 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-exports | Senegal | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-exports | Cote d'Ivoire | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-exports | Ghana | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-exports | Mali | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-imports | Senegal | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-imports | Cote d'Ivoire | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-imports | Ghana | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-partner-hhi-imports | Mali | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-concentration-table note / s3.md | Export HHI peak 0.105 in 2022, low 0.055 in 2015 | 2022 0.105 / 2015 0.055 | 2022 0.105 / 2015 0.055 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2024 | SEN HHI | 0.087 | 0.087036 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2024 | global | 62 of 208 | 62 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2024 | SSA | 8 of 48 | 8 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2023 | SEN HHI | 0.093 | 0.092522 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2023 | global | 78 of 208 | 78 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2023 | SSA | 13 of 48 | 13 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2013 | SEN HHI | 0.056 | 0.05573 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI export 2013 | global | 21 of 208 | 21 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI import 2024 | SEN HHI | 0.06 | 0.060035 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI import 2024 | global | 19 of 208 | 19 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI import 2024 | SSA | 1 of 48 | 1 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI import 2023 | global | 18 of 208 | 18 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI import 2023 | SSA | 2 of 48 | 2 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-exports takeaway / s3.md | 1/HHI exports 2024 | 11.5 | 11.48952 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-partner-hhi-imports takeaway / s3.md | 1/HHI imports 2024 | 16.7 | 16.656881 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI | median export HHI ranked 2024 | 0.126 | 0.125605 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI | median import HHI ranked 2024 | 0.125 | 0.125163 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field / home | Export partner HHI, 1 = most diversified global | 62 of 208 | 62 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field | Export partner HHI, 1 = most diversified SSA | 8 of 48 | 8 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field / home | Import partner HHI, 1 = most diversified global | 19 of 208 | 19 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field | Import partner HHI, 1 = most diversified SSA | 1 of 48 | 1 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | export HHI | 0.087 | 0.087036 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | top export partner | Mali | MLI | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | top-1 export share | 19.2 | 19.194978 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | top-2 export share | 34.2 | 34.240996 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | export partners | 165 | 165 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | export HHI global | 62 of 208 | 62 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | export HHI SSA | 8 of 48 | 8 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | import HHI | 0.06 | 0.060035 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | top import source | China | CHN | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | top-1 import share | 17.7 | 17.718807 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | import partners | 166 | 166 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | import HHI global | 19 of 208 | 19 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table SEN | import HHI SSA | 1 of 48 | 1 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | export HHI | 0.076 | 0.076272 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | top export partner | Switzerland | CHE | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | top-1 export share | 21.2 | 21.22399 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | top-2 export share | 32.0 | 32.01683 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | export partners | 152 | 152 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | export HHI global | 48 of 208 | 48 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | export HHI SSA | 7 of 48 | 7 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | import HHI | 0.062 | 0.062302 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | top import source | China | CHN | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | top-1 import share | 16.7 | 16.657683 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | import partners | 195 | 195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | import HHI global | 24 of 208 | 24 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table CIV | import HHI SSA | 3 of 48 | 3 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | export HHI | 0.113 | 0.113444 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | top export partner | Switzerland | CHE | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | top-1 export share | 26.7 | 26.678787 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | top-2 export share | 39.1 | 39.130166 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | export partners | 125 | 125 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | export HHI global | 95 of 208 | 95 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | export HHI SSA | 17 of 48 | 17 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | import HHI | 0.247 | 0.246972 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | top import source | China | CHN | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | top-1 import share | 48.3 | 48.260532 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | import partners | 113 | 113 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | import HHI global | 180 of 208 | 180 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table GHA | import HHI SSA | 41 of 48 | 41 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | export HHI | 0.155 | 0.154883 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | top export partner | Uganda | UGA | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | top-1 export share | 28.6 | 28.557105 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | top-2 export share | 45.7 | 45.733222 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | export partners | 107 | 107 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | export HHI global | 131 of 208 | 131 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | export HHI SSA | 27 of 48 | 27 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | import HHI | 0.154 | 0.153578 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | top import source | Cote d'Ivoire | CIV | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | top-1 import share | 27.2 | 27.189683 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | import partners | 88 | 88 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | import HHI global | 130 of 208 | 130 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table MLI | import HHI SSA | 29 of 48 | 29 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table median row | export HHI median | 0.126 | 0.125605 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-concentration-table median row | import HHI median | 0.125 | 0.125163 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Ghana exports 2024 bn | 16.03 | 16.03007 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Ghana exports 2023 bn | 27.49 | 27.490327 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Ghana exports 2024/2023 % | 58 | 58.311674 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Ghana import partners 2023 | 206 | 206 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Ghana import partners 2024 | 113 | 113 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Mali exports 2024 bn | 1.26 | 1.264183 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Mali exports 2023 bn | 8.84 | 8.844367 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Mali exports 2024/2023 % | 14 | 14.293646 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Mali import partners 2023 | 154 | 154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / s3.md | Mali import partners 2024 | 88 | 88 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Flagged ranked exporters | 24 | 24 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 notes / takeaways | Flagged ranked importers | 30 | 30 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| takeaways (data-quality) | Export HHI partner file vs bilateral file (gap) | 0.0 | 0.0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-baci-vs-wdi | Imports BACI | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-baci-vs-wdi | Exports BACI | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s3-baci-vs-wdi | Imports WDI customs | series n=23 | 23/23 equal | data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS2_en_csv_v2_518.csv | match | 23/23 points match |
| s3-baci-vs-wdi | Exports WDI customs | series n=23 | 23/23 equal | data/raw/wdi/TX.VAL.MRCH.CD.WT/API_TX.VAL.MRCH.CD.WT_DS2_en_csv_v2_338.csv | match | 23/23 points match |
| s3-baci-vs-wdi | Imports WDI BoP | series n=21 | 21/21 equal | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match | 21/21 points match |
| s3-baci-vs-wdi | Exports WDI BoP | series n=21 | 21/21 equal | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 21/21 points match |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 imports min | 30.8 | 30.783154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 imports max | 56.1 | 56.083714 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 imports median | 39.8 | 39.783167 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 exports min | -16.9 | -16.856064 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 exports max | 26.8 | 26.767278 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| s3-baci-vs-wdi note / s3.md | BACI vs BoP gap 2003-2023 exports median | 6.2 | 6.159094 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match |  |
| takeaways (data-quality) | Imports within 10% (years) | 0 | 0 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| takeaways (data-quality) | Exports within 10% (years) | 11 | 11 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-baci-vs-wdi / s3.md | WDI customs imports 2024 bn | 11.4 | 11.389 | data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS2_en_csv_v2_518.csv | match |  |
| s3-baci-vs-wdi / s3.md | BACI vs customs imports 2024 % | 24.4 | 24.380275 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-baci-vs-wdi / s3.md | WDI customs exports 2024 bn | 6.3 | 6.31 | data/raw/wdi/TX.VAL.MRCH.CD.WT/API_TX.VAL.MRCH.CD.WT_DS2_en_csv_v2_338.csv | match |  |
| s3-baci-vs-wdi note / s3.md | CIV median BACI vs BoP import gap (all years with BoP, 2003-2024) | 22.2 | 22.229146 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match | n years=20. Window not stated on the site: Senegal's median is over 2003-2023, the peers' include 2024 (BACI year flagged incomplete for GHA and MLI). Over 2003-2023 the median is 22.7. |
| s3-baci-vs-wdi note / s3.md | GHA median BACI vs BoP import gap (all years with BoP, 2003-2024) | 11.2 | 11.172203 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match | n years=22. Window not stated on the site: Senegal's median is over 2003-2023, the peers' include 2024 (BACI year flagged incomplete for GHA and MLI). Over 2003-2023 the median is 10.6. |
| s3-baci-vs-wdi note / s3.md | MLI median BACI vs BoP import gap (all years with BoP, 2003-2024) | 34.2 | 34.233032 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + WDI BoP | match | n years=22. Window not stated on the site: Senegal's median is over 2003-2023, the peers' include 2024 (BACI year flagged incomplete for GHA and MLI). Over 2003-2023 the median is 35.1. |
| s3-fuel-exports-comtrade | Crude oil (HS 2709) | series n=3 | 3/3 equal | data/raw/comtrade/T1.2_..._HS2709-2711_X.json | match | 3/3 points match |
| s3-fuel-exports-comtrade | Refined petroleum products (HS 2710) | series n=3 | 3/3 equal | data/raw/comtrade/T1.2_..._HS2709-2711_X.json | match | 3/3 points match |
| s3-fuel-exports-comtrade | Petroleum gas (HS 2711) | series n=3 | 3/3 equal | data/raw/comtrade/T1.2_..._HS2709-2711_X.json | match | 3/3 points match |
| s3-fuel-exports-comtrade / s3.md | crude 2024 bn | 0.76 | 0.763878 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade / s3.md | crude 2025 bn | 2.63 | 2.630573 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade / s3.md | refined 2025 bn | 1.46 | 1.460398 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade / s3.md | gas 2024 bn | 0.01 | 0.01096 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade / s3.md | gas 2025 bn | 0.21 | 0.208577 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade note / s3.md | gas 2023 million | 6.9 | 6.946298 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade note / s3.md | gas 2024 million | 11.0 | 10.959574 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade note / s3.md | crude 2025 million tonnes | 5.12 | 5.119888 | data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade | BACI 2024 (partner-reconciled) | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s3-structure-2025-comtrade | Comtrade 2024 (Senegal's own report) | series n=6 | 6/6 equal | data/raw/comtrade/T1.2_..._2024_AG2.json | match | chapter sum / TOTAL = 1.000000 6/6 points match |
| s3-structure-2025-comtrade | Comtrade 2025 (Senegal's own report) | series n=6 | 6/6 equal | data/raw/comtrade/T1.2_..._2025_AG2.json | match | chapter sum / TOTAL = 1.000000 6/6 points match |
| s3-structure-2025-comtrade / s3.md | Comtrade Fuels and mining 2025 | 66.1 | 66.125826 | data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade / s3.md | Comtrade Fuels and mining 2024 | 57.4 | 57.36662 | data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade takeaway | Comtrade Chemicals 2025 | 7.3 | 7.256449 | data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade takeaway | Comtrade Fish 2025 | 5.4 | 5.363292 | data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade / s3.md | Largest 2024 gap BACI vs Comtrade = 3.8 points in Fuels and mining | 3.8, Fuels and mining | 3.8, Fuels and mining | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + data/raw/comtrade/ | match |  |
| s3-structure-2025-comtrade note / s3.md | Comtrade total exports 2025 bn | 10.0 | 9.973993 | data/raw/comtrade/ | match |  |
| s3-fuel-export-share | All fuels Comtrade | series n=2 | 2/2 equal | data/raw/comtrade/ | match | 2/2 points match |
| s3-fuel-export-share | Crude Comtrade | series n=3 | 3/3 equal | data/raw/comtrade/ | match | 3/3 points match |
| s3-fuel-export-share / s3.md / home | Comtrade fuels 2025 | 43.2 | 43.229766 | data/raw/comtrade/ | match |  |
| s3-fuel-export-share / s3.md | Comtrade crude 2025 share | 26.4 | 26.374327 | data/raw/comtrade/ | match |  |
| s3-export-partners note / s3.md / takeaways | Bunkers share of 2024 exports | 5.7 | 5.655346 | data/raw/comtrade/ | match |  |
| s3-export-partners | Senegal's own report 2024 (Comtrade) | series n=10 | 10/10 equal | data/raw/comtrade/..._by_partner_X.json | match | 10/10 points match |
| s3-import-partners | Senegal's own report 2024 (Comtrade) | series n=10 | 10/10 equal | data/raw/comtrade/..._by_partner_M.json | match | 10/10 points match |
| s3.md / s3-import-partners | China Comtrade 2024 share | 11.8 | 11.812652 | data/raw/comtrade/ | match |  |
| s3.md / s3-import-partners | China Comtrade 2024 bn | 1.35 | 1.345349 | data/raw/comtrade/ | match |  |
| s3.md / s3-import-partners | China BACI 2024 bn | 2.51 | 2.509988 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / s3-import-partners | China gap bn | 1.16 | 1.164639 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / s3-import-partners | Total gap BACI - Comtrade imports 2024 bn | 2.78 | 2.77662 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | Comtrade World imports 11.389 bn |
| s3.md / s3-import-partners | China share of gap % | 42 | 41.944479 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| takeaways (data-quality) | Nicaragua share in Senegal's own 2024 report | 3.3 | 3.31648 | data/raw/comtrade/ | match |  |
| takeaways (data-quality) | Nicaragua imports: fuels share (98%) | 98 | 98.009119 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| takeaways (data-quality) | Nicaragua code 558, Nigeria 566 | 558 / 566 | 558 / 566 | data/raw/comtrade/t18_ref_partnerAreas.json | match |  |
| s3-baci-vs-wdi takeaway | Comtrade 2024 exports bn (vs 6.3 customs) | 6.3 | 6.310483 | data/raw/comtrade/ | match |  |
| s3-fuel-exports-comtrade note / s3.md | LNG May 2025 = 9,004 million FCFA, Jan-May 2025 cumulative also 9,004 (so first month) | 9.0 bn FCFA, first May 2025 | found | data/raw/ansd/bmsce_2026_05.pdf | match |  |
| s3-fuel-exports-comtrade note | LNG May 2025 = 35,721 tonnes (36 thousand) | 36 thousand tonnes | found | data/raw/ansd/bmsce_2026_05.pdf | match |  |
| s3.md / s3-export-destinations-blocs note | Burkina Faso, Mali, Niger left ECOWAS 29 January 2025 (BCEAO chronology, 2025 block; tw... | 29 Jan 2025 | found | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |  |

### Section 4 (comparative advantage)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s4-rca-broad-groups | Senegal | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Côte d'Ivoire | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Ghana | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Mali | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Benin | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Burkina Faso | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Guinea-Bissau | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Niger | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Togo | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Cabo Verde | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | The Gambia | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Guinea | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Liberia | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Nigeria | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Sierra Leone | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups | Sub-Saharan Africa (48 BACI exporters combined) | series n=6 | 6/6 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 6/6 points match |
| s4-rca-broad-groups note | SSA BACI exporters combined (48) | 48 | 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Fish RCA 2023 | 14.9 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Fuels and mining RCA 2023 | 2.3 | 2.321047 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Agriculture and food RCA 2023 | 2.2 | 2.166351 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Chemicals RCA 2023 | 1.11 | 1.108527 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Manufacturing RCA 2023 | 0.23 | 0.228798 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / 4.4 | CIV manufacturing RCA 2023 | 0.33 | 0.334341 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / 4.4 | GHA manufacturing RCA 2023 | 0.1 | 0.097333 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / 4.4 | MLI manufacturing RCA 2023 | 0.12 | 0.121184 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / 4.4 | SSA manufacturing RCA 2023 | 0.37 | 0.367453 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS61 RCA 2023 | 0.06 | 0.058086 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS62 RCA 2023 | 0.06 | 0.059369 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS64 RCA 2023 | 0.19 | 0.193033 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / note | HS 61+62+64 share of 2023 exports | 0.3 | 0.251858 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-senegal-trend | Agriculture and food | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-rca-senegal-trend | Fish | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-rca-senegal-trend | Fuels and mining | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-rca-senegal-trend | Chemicals | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-rca-senegal-trend | Manufacturing | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4.md 4.2 | SEN Fuels and mining RCA 2013 | 1.3 | 1.342506 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Fuels and mining RCA 2023 | 2.3 | 2.321047 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Chemicals RCA 2013 | 0.88 | 0.87571 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Chemicals RCA 2023 | 1.11 | 1.108527 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Fish RCA 2013 | 26.6 | 26.648709 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Fish RCA 2023 | 14.9 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Agriculture and food RCA 2013 | 3.1 | 3.090695 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Agriculture and food RCA 2023 | 2.2 | 2.166351 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Manufacturing RCA 2013 | 0.35 | 0.354326 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Manufacturing RCA 2023 | 0.23 | 0.228798 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Fuels and mining RCA 2024 | 2.83 | 2.82724 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | SEN Fish RCA 2024 | 10.98 | 10.975542 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-senegal-trend takeaway | Rose: Fuels and mining, Chemicals; fell: Agri, Fish, Manufacturing | rose FM, Chem | Fuels and mining,Chemicals | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-heatmap | All cells (z and 6 year frames), RCA capped at 5 | 588 cells | 588/588 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-heatmap note | Chapter list = rule in note, sorted by SEN 2023 RCA | 67,25,3,16,28,21,8,12,7,71,26,72,33,2... | 67,25,3,16,28,21,8,12,7,71,26,72,33,2... | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS27 RCA 2023 | 1.3 | 1.302624 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS27 share 2023 | 19 | 18.709003 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS71 RCA 2023 | 4.3 | 4.307343 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS71 share 2023 | 18 | 17.920754 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS3 RCA 2023 | 14.9 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS3 share 2023 | 9 | 8.587972 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS28 RCA 2023 | 9.8 | 9.81195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | SEN HS28 share 2023 | 8 | 8.4217 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | CIV HS18 RCA 2023 | 109 | 109.270342 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | CIV HS18 share 2023 | 29 | 29.439759 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | GHA HS18 RCA 2023 | 28 | 28.306338 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | GHA HS18 share 2023 | 8 | 7.626331 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | MLI HS71 RCA 2023 | 21 | 20.879479 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / s4-rca-heatmap takeaway | MLI HS71 share 2023 | 87 | 86.869319 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | None of the four has RCA >= 1 in HS 84, 85, 87 (2023) | none | True | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Largest SEN 2023 chapters with RCA > 1: 27, 71, 03, 28 | 27,71,3,28 | 27,71,3,28 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4 takeaways (peer top chapter by RCA, >= 1% of exports) | CIV top chapter | HS 18 | HS 18 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4 takeaways (peer top chapter by RCA, >= 1% of exports) | GHA top chapter | HS 18 | HS 18 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4 takeaways (peer top chapter by RCA, >= 1% of exports) | MLI top chapter | HS 71 | HS 71 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca | Top five chapters by RCA 2024 (order) | 67,25,3,28,12 | 67,25,3,28,12 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | RCA 2024 | 31.35 | 31.353169 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | RCA 2023 | 31.53 | 31.531718 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | RCA 2014 | 40.4 | 40.399582 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | share 2024 | 1.2 | 1.217514 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | world rank 2024 | 2 of 208 | 2 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS67 | SSA rank 2024 | 1 of 48 | 1 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | RCA 2024 | 21.53 | 21.534751 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | RCA 2023 | 17.02 | 17.018204 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | RCA 2014 | 29.29 | 29.290463 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | share 2024 | 6.2 | 6.209794 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | world rank 2024 | 8 of 208 | 8 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS25 | SSA rank 2024 | 3 of 48 | 3 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | RCA 2024 | 10.98 | 10.975542 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | RCA 2023 | 14.92 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | RCA 2014 | 24.37 | 24.366177 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | share 2024 | 6.2 | 6.180708 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | world rank 2024 | 25 of 208 | 25 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS3 | SSA rank 2024 | 5 of 48 | 5 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | RCA 2024 | 8.46 | 8.463193 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | RCA 2023 | 9.81 | 9.81195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | RCA 2014 | 8.55 | 8.548941 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | share 2024 | 6.7 | 6.703674 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | world rank 2024 | 8 of 208 | 8 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS28 | SSA rank 2024 | 3 of 48 | 3 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | RCA 2024 | 8.07 | 8.068148 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | RCA 2023 | 4.48 | 4.484313 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | RCA 2014 | 1.17 | 1.167608 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | share 2024 | 4.8 | 4.792465 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | world rank 2024 | 15 of 208 | 15 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca HS12 | SSA rank 2024 | 9 of 48 | 9 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca note / s4.md | Top five share of 2024 exports | 25 | 25.104154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca note | WB economies exporting in 2024 | 208 | 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-rca note | Other BACI exporter codes 2024 (not WB economies) | 18 | 18 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | HS 28 share of 2024 exports | 6.7 | 6.703674 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Chemicals share of 2024 exports | 9.4 | 9.374154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers | SEN top five 2023 (order) | 67,25,3,16,28 | 67,25,3,16,28 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS67 | RCA 2023 | 31.53 | 31.531718 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS67 | share 2023 | 1.2 | 1.166406 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS25 | RCA 2023 | 17.02 | 17.018204 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS25 | share 2023 | 6.0 | 5.986045 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS3 | RCA 2023 | 14.92 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS3 | share 2023 | 8.6 | 8.587972 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS16 | RCA 2023 | 9.88 | 9.879317 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS16 | share 2023 | 2.7 | 2.749234 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS28 | RCA 2023 | 9.81 | 9.81195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers SEN HS28 | share 2023 | 8.4 | 8.4217 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers | CIV top five 2023 (order) | 18,8,40,89,71 | 18,8,40,89,71 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS18 | RCA 2023 | 109.27 | 109.270342 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS18 | share 2023 | 29.4 | 29.439759 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS8 | RCA 2023 | 12.45 | 12.448633 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS8 | share 2023 | 8.3 | 8.302754 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS40 | RCA 2023 | 11.03 | 11.0252 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS40 | share 2023 | 10.6 | 10.615314 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS89 | RCA 2023 | 7.2 | 7.198828 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS89 | share 2023 | 4.3 | 4.302646 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS71 | RCA 2023 | 4.53 | 4.532569 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers CIV HS71 | share 2023 | 18.9 | 18.857807 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers | GHA top five 2023 (order) | 18,71,78,8,69 | 18,71,78,8,69 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS18 | RCA 2023 | 28.31 | 28.306338 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS18 | share 2023 | 7.6 | 7.626331 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS71 | RCA 2023 | 13.71 | 13.710246 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS71 | share 2023 | 57.0 | 57.04164 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS78 | RCA 2023 | 5.32 | 5.319096 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS78 | share 2023 | 0.2 | 0.227971 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS8 | RCA 2023 | 4.2 | 4.1978 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS8 | share 2023 | 2.8 | 2.799769 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS69 | RCA 2023 | 2.47 | 2.470204 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers GHA HS69 | share 2023 | 0.6 | 0.589025 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers | MLI top five 2023 (order) | 71,52,1,13,78 | 71,52,1,13,78 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS71 | RCA 2023 | 20.88 | 20.879479 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS71 | share 2023 | 86.9 | 86.869319 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS52 | RCA 2023 | 19.44 | 19.436896 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS52 | share 2023 | 4.3 | 4.288705 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS1 | RCA 2023 | 14.01 | 14.007131 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS1 | share 2023 | 1.8 | 1.77254 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS13 | RCA 2023 | 7.07 | 7.066707 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS13 | share 2023 | 0.3 | 0.286666 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS78 | RCA 2023 | 1.57 | 1.574958 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers MLI HS78 | share 2023 | 0.1 | 0.067501 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-top5-peers takeaway / s4.md | SEN 2023 top five span 5 broad groups | 5 | 5 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | 2023 top five has HS 16 instead of HS 12 | HS16 in, HS12 out | True, False | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Gold share Ghana 2023 | 57.0 | 57.04164 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Gold share Mali 2023 | 86.9 | 86.869319 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.2 | Of 2024 top five, 67, 03, 28 fell 2023->2024; 25, 12 rose | fell 67,3,28 | 67,3,28 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS67 | RCA 2023 | 31.53 | 31.531718 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS67 | share 2023 | 1.2 | 1.166406 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS67 | Leading HS4 heading 2023 | 6704 | 6704 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS67 | heading share of chapter | 99.2 | 99.205817 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS67 | Heading name derived from official HS 2002 name | HS 6704 Wigs, false beards, eyebrows ... | Wigs, false beards, eyebrows and eyel... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS25 | RCA 2023 | 17.02 | 17.018204 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS25 | share 2023 | 6.0 | 5.986045 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS25 | Leading HS4 heading 2023 | 2523 | 2523 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS25 | heading share of chapter | 46.6 | 46.551062 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS25 | Heading name derived from official HS 2002 name | HS 2523 Portland cement, aluminous ce... | Portland cement, aluminous cement, sl... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS3 | RCA 2023 | 14.92 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS3 | share 2023 | 8.6 | 8.587972 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS3 | Leading HS4 heading 2023 | 303 | 303 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS3 | heading share of chapter | 55.9 | 55.898213 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS3 | Heading name derived from official HS 2002 name | HS 0303 Fish, frozen | Fish, frozen, excluding fish fillets ... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS16 | RCA 2023 | 9.88 | 9.879317 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS16 | share 2023 | 2.7 | 2.749234 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS16 | Leading HS4 heading 2023 | 1604 | 1604 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS16 | heading share of chapter | 63.6 | 63.619598 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS16 | Heading name derived from official HS 2002 name | HS 1604 Prepared or preserved fish | Prepared or preserved fish; caviar an... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS28 | RCA 2023 | 9.81 | 9.81195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS28 | share 2023 | 8.4 | 8.4217 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS28 | Leading HS4 heading 2023 | 2809 | 2809 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS28 | heading share of chapter | 98.7 | 98.662247 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS28 | Heading name derived from official HS 2002 name | HS 2809 Phosphoric acid | Diphosphorus pentaoxide; phosphoric a... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS27 | RCA 2023 | 1.3 | 1.302624 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS27 | share 2023 | 18.7 | 18.709003 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS27 | Leading HS4 heading 2023 | 2710 | 2710 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS27 | heading share of chapter | 96.9 | 96.930194 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS27 | Heading name derived from official HS 2002 name | HS 2710 Petroleum oils and oils obtai... | Petroleum oils and oils obtained from... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS71 | RCA 2023 | 4.31 | 4.307343 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS71 | share 2023 | 17.9 | 17.920754 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS71 | Leading HS4 heading 2023 | 7108 | 7108 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS71 | heading share of chapter | 99.7 | 99.6512 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS71 | Heading name derived from official HS 2002 name | HS 7108 Gold unwrought or in semi-man... | Gold (including gold plated with plat... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS12 | RCA 2023 | 4.48 | 4.484313 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS12 | share 2023 | 3.0 | 2.983919 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS12 | Leading HS4 heading 2023 | 1202 | 1202 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS12 | heading share of chapter | 92.9 | 92.855395 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS12 | Heading name derived from official HS 2002 name | HS 1202 Ground-nuts, not roasted or o... | Ground-nuts, not roasted or otherwise... | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail HS26 | RCA 2023 | 3.08 | 3.082916 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS26 | share 2023 | 4.8 | 4.82962 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS26 | Leading HS4 heading 2023 | 2614 | 2614 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS26 | heading share of chapter | 60.8 | 60.844387 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-chapter-detail HS26 | Heading name derived from official HS 2002 name | HS 2614 Titanium ores and concentrates | Titanium ores and concentrates. | data/raw/comtrade/T1.2_comtrade_reference_H2.json | match |  |
| s4-chapter-detail note / s4.md | Largest HS6 line in HS 6704 (2023) = 670419 | 670419 | 670419 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md (no year given) | Largest HS6 line in HS 6704 (2024) also 670419 | 670419 | 670419 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md | HS 67 share of 2024 exports (1.2%) | 1.2 | 1.217514 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4 takeaways 4.1 | Phosphoric acid share of chemical exports 2023 (73%) | 73 | 73.036186 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Leading heading share of HS12 2023 | 92.9 | 92.855395 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 | Leading heading share of HS27 2023 | 97 | 96.930194 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS67 | RCA 2013 | 35.66 | 35.659815 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS67 | RCA 2023 | 31.53 | 31.531718 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS67 | RCA 2024 | 31.35 | 31.353169 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS67 | share 2023 | 1.2 | 1.166406 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS67 | direction | Stable | Stable | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS25 | RCA 2013 | 28.39 | 28.394033 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS25 | RCA 2023 | 17.02 | 17.018204 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS25 | RCA 2024 | 21.53 | 21.534751 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS25 | share 2023 | 6.0 | 5.986045 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS25 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS3 | RCA 2013 | 26.65 | 26.648709 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS3 | RCA 2023 | 14.92 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS3 | RCA 2024 | 10.98 | 10.975542 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS3 | share 2023 | 8.6 | 8.587972 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS3 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS16 | RCA 2013 | 2.72 | 2.720145 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS16 | RCA 2023 | 9.88 | 9.879317 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS16 | RCA 2024 | 6.91 | 6.909853 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS16 | share 2023 | 2.7 | 2.749234 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS16 | direction | Rising | Rising | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS28 | RCA 2013 | 5.06 | 5.061843 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS28 | RCA 2023 | 9.81 | 9.81195 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS28 | RCA 2024 | 8.46 | 8.463193 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS28 | share 2023 | 8.4 | 8.4217 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS28 | direction | Rising | Rising | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS21 | RCA 2013 | 11.92 | 11.91883 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS21 | RCA 2023 | 5.95 | 5.949317 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS21 | RCA 2024 | 5.33 | 5.325036 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS21 | share 2023 | 2.8 | 2.765518 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS21 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS8 | RCA 2013 | 4.18 | 4.180729 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS8 | RCA 2023 | 5.51 | 5.511526 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS8 | RCA 2024 | 3.34 | 3.339288 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS8 | share 2023 | 3.7 | 3.675973 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS8 | direction | Rising | Rising | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS12 | RCA 2013 | 2.79 | 2.792605 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS12 | RCA 2023 | 4.48 | 4.484313 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS12 | RCA 2024 | 8.07 | 8.068148 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS12 | share 2023 | 3.0 | 2.983919 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS12 | direction | Rising | Rising | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS7 | RCA 2013 | 6.86 | 6.855371 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS7 | RCA 2023 | 4.46 | 4.45523 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS7 | RCA 2024 | 3.72 | 3.71525 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS7 | share 2023 | 1.8 | 1.845966 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS7 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS71 | RCA 2013 | 3.75 | 3.751599 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS71 | RCA 2023 | 4.31 | 4.307343 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS71 | RCA 2024 | 3.08 | 3.079193 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS71 | share 2023 | 17.9 | 17.920754 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS71 | direction | Stable | Stable | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS55 | RCA 2013 | 5.06 | 5.056905 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS55 | RCA 2023 | 4.26 | 4.258508 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS55 | RCA 2024 | 3.39 | 3.392095 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS55 | share 2023 | 0.7 | 0.688456 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS55 | direction | Stable | Stable | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS24 | RCA 2013 | 18.61 | 18.609898 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS24 | RCA 2023 | 3.89 | 3.888616 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS24 | RCA 2024 | 3.6 | 3.599674 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS24 | share 2023 | 0.9 | 0.919558 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS24 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS26 | RCA 2013 | 0.0528 | 0.052829 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS26 | RCA 2023 | 3.08 | 3.082916 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS26 | RCA 2024 | 2.63 | 2.633869 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS26 | share 2023 | 4.8 | 4.82962 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS26 | direction | New advantage | New advantage | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS69 | RCA 2013 | 0.0391 | 0.039118 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS69 | RCA 2023 | 2.34 | 2.343498 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS69 | RCA 2024 | 2.82 | 2.819243 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS69 | share 2023 | 0.6 | 0.558811 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS69 | direction | New advantage | New advantage | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS31 | RCA 2013 | 1.05 | 1.045696 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS31 | RCA 2023 | 2.09 | 2.092163 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS31 | RCA 2024 | 2.1 | 2.097058 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS31 | share 2023 | 1.0 | 0.953655 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS31 | direction | Rising | Rising | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS19 | RCA 2013 | 4.69 | 4.69101 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS19 | RCA 2023 | 1.64 | 1.636391 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS19 | RCA 2024 | 1.37 | 1.36713 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS19 | share 2023 | 0.8 | 0.758074 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS19 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS72 | RCA 2013 | 2.21 | 2.214216 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS72 | RCA 2023 | 1.58 | 1.583928 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS72 | RCA 2024 | 1.22 | 1.224509 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS72 | share 2023 | 3.4 | 3.35271 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS72 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS33 | RCA 2013 | 2.46 | 2.461492 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS33 | RCA 2023 | 1.33 | 1.334495 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS33 | RCA 2024 | 1.05 | 1.05113 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS33 | share 2023 | 1.0 | 1.001044 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS33 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS27 | RCA 2013 | 0.38 | 0.378486 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS27 | RCA 2023 | 1.3 | 1.302624 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS27 | RCA 2024 | 2.36 | 2.364573 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS27 | share 2023 | 18.7 | 18.709003 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS27 | direction | New advantage | New advantage | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS23 | RCA 2013 | 1.09 | 1.086723 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS23 | RCA 2023 | 1.19 | 1.190579 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS23 | RCA 2024 | 1.02 | 1.018982 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS23 | share 2023 | 0.6 | 0.600631 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS23 | direction | Stable | Stable | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS74 | RCA 2013 | 1.28 | 1.277921 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS74 | RCA 2023 | 1.19 | 1.187241 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS74 | RCA 2024 | 0.87 | 0.87008 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS74 | share 2023 | 1.1 | 1.140913 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS74 | direction | Stable | Stable | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS52 | RCA 2013 | 2.78 | 2.783202 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS52 | RCA 2023 | 1.16 | 1.161573 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS52 | RCA 2024 | 0.7 | 0.703049 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS52 | share 2023 | 0.3 | 0.256298 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS52 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS4 | RCA 2013 | 2.72 | 2.719512 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS4 | RCA 2023 | 1.03 | 1.033567 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS4 | RCA 2024 | 0.46 | 0.458742 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS4 | share 2023 | 0.5 | 0.509139 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS4 | direction | Falling | Falling | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS15 | RCA 2013 | 3.4 | 3.399143 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS15 | RCA 2023 | 0.88 | 0.883986 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS15 | RCA 2024 | 0.81 | 0.813102 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS15 | share 2023 | 0.6 | 0.603408 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS15 | direction | Advantage lost | Advantage lost | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS41 | RCA 2013 | 6.65 | 6.649572 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS41 | RCA 2023 | 0.82 | 0.817651 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS41 | RCA 2024 | 0.22 | 0.220024 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS41 | share 2023 | 0.1 | 0.062676 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS41 | direction | Advantage lost | Advantage lost | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS10 | RCA 2013 | 1.91 | 1.905367 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS10 | RCA 2023 | 0.64 | 0.641986 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS10 | RCA 2024 | 1.04 | 1.040362 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS10 | share 2023 | 0.5 | 0.497892 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS10 | direction | Advantage lost | Advantage lost | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS89 | RCA 2013 | 2.12 | 2.120852 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS89 | RCA 2023 | 0.52 | 0.522532 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS89 | RCA 2024 | 0.13 | 0.133912 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS89 | share 2023 | 0.3 | 0.312311 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table HS89 | direction | Advantage lost | Advantage lost | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Chapters with RCA > 1 in 2013 | 30 | 30 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Their share of exports 2013 | 83 | 83.045278 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Chapters with RCA > 1 in 2023 | 27 | 27 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Their share of exports 2023 | 91 | 91.291231 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Chapters with RCA > 1 in 2024 | 23 | 23 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table / s4.md / takeaways | Their share of exports 2024 | 89 | 89.416001 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table note | Niche chapters left out (RCA > 1 but < 0.5% in all three years) | 7 | 7 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-shift-table | Rows = chapters with RCA > 1 in 2013/2023/2024 and >= 0.5% share | 3,4,7,8,10,12,15,16,19,21,23,24,25,26... | 3,4,7,8,10,12,15,16,19,21,23,24,25,26... | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect | Ten largest non-fuel chapters 2024 | 71,28,25,3,12,26,21,72,8,16 | 71,28,25,3,12,26,21,72,8,16 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect | All products | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s4-rca-fuels-effect | Fuels removed | series n=10 | 10/10 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 10/10 points match |
| s4-rca-fuels-effect note / s4.md | Factor 2024 | 0.79 | 0.793834 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | Factor 2023 | 0.95 | 0.949246 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect takeaway / s4.md | Cut 2024 % | 21 | 20.616614 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect takeaway / s4.md | Cut 2023 % | 5 | 5.075408 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect takeaway / s4.md | Extra drop (points) | 16 | 15.541206 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 21% - 5% rounded |
| s4-rca-fuels-effect note / s4.md / s4-endowments | Fuel share 2024 | 31.0 | 31.036017 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | Crude share 2024 | 13.5 | 13.454301 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | Refined share 2024 | 17.2 | 17.219423 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | World fuel share 2024 | 13.1 | 13.12542 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | Non-fuel exports 2023 (million) | 4866 | 4865.512858 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-rca-fuels-effect note / s4.md | Non-fuel exports 2024 (million) | 4709 | 4708.613169 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-fuel-share note / s4.md | Crude exports 2024 (million) | 919 | 918.61137 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-fuel-share note / s4.md | Crude exports 2023 (million) | 18 | 17.542649 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-fuel-share | Senegal | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Côte d'Ivoire | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Ghana | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Mali | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Benin | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Burkina Faso | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Guinea-Bissau | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Niger | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Togo | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Cabo Verde | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | The Gambia | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Guinea | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Liberia | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Nigeria | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Sierra Leone | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | Sub-Saharan Africa (48 BACI exporters combined) | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share | World (all BACI exporters combined) | series n=22 | 22/22 equal | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match | 22/22 points match |
| s4-fuel-share note | Country-years in the switcher with no fuel exports | 9 | 9 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | SEN | 31.0 | 31.036017 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | CIV | 12.3 | 12.272631 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | GHA | 26.5 | 26.546642 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | MLI | 10.1 | 10.097637 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | SSA median | 4.2 | 4.184663 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row | World median | 5.1 | 5.126159 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row / s4.md | world | 40 of 208 | 40 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-endowments-table fuel row / s4.md | SSA | 10 of 48 | 10 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-capital-per-worker note | WB economies with 2023 emp, cn, cgdpo | 173 | 173 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker note | of which SSA | 45 | 45 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Senegal | 39760.0 | 39760.347509 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Côte d'Ivoire | 40246.0 | 40246.361005 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Ghana | 46135.0 | 46135.20652 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Mali | 13542.0 | 13542.080429 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Benin | 35283.0 | 35282.903204 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Burkina Faso | 14647.0 | 14646.65707 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Guinea-Bissau | 12239.0 | 12239.027361 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Niger | 16530.0 | 16530.348581 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Togo | 23596.0 | 23596.460142 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Cabo Verde | 108256.0 | 108256.281426 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | The Gambia | 21269.0 | 21268.954998 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Guinea | 22150.0 | 22149.603231 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Liberia | 18430.0 | 18430.138042 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Nigeria | 124033.0 | 124033.31157 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Sierra Leone | 11451.0 | 11451.413078 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | Sub-Saharan Africa median (45 economies) | 35283.0 | 35282.903204 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | World median (173 economies) | 199425.0 | 199424.698927 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker rank / home / s4.md | world | 145 of 173 | 145 of 173 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker rank / home / s4.md | SSA | 21 of 45 | 21 of 45 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker takeaway / s4.md | x world median | 0.2 | 0.199375 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker takeaway / s4.md | x SSA median | 1.13 | 1.126901 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | SEN | 39760.0 | 39760.347509 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | CIV | 40246.0 | 40246.361005 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | GHA | 46135.0 | 46135.20652 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | MLI | 13542.0 | 13542.080429 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | SSA median | 35283.0 | 35282.903204 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | World median | 199425.0 | 199424.698927 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | world | 145 of 173 | 145 of 173 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table capital row | SSA | 21 of 45 | 21 of 45 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker-trend | Senegal | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Côte d'Ivoire | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Ghana | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Mali | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Benin | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Burkina Faso | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Guinea-Bissau | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Niger | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Togo | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Cabo Verde | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | The Gambia | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Guinea | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Liberia | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Nigeria | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend | Sierra Leone | series n=21 | 21/21 equal | data/raw/pwt/pwt110.xlsx | match | 21/21 points match |
| s4-capital-per-worker-trend takeaway / s4.md | SEN growth 2003-2023 % | 69 | 69.066727 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker-trend takeaway / s4.md | CIV growth 2003-2023 % | 101 | 101.341004 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker-trend takeaway / s4.md | GHA growth 2003-2023 % | 42 | 42.44215 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker-trend takeaway / s4.md | MLI growth 2003-2023 % | 166 | 165.564903 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-abundance-ratios note | Economies with hc (abundance) | 143 | 143 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-abundance-ratios | Senegal | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Côte d'Ivoire | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Ghana | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Mali | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Benin | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Burkina Faso | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Guinea-Bissau | series n=2 | 2/2 equal | data/raw/pwt/pwt110.xlsx | match | 2/2 points match |
| s4-abundance-ratios | Niger | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Togo | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Cabo Verde | series n=2 | 2/2 equal | data/raw/pwt/pwt110.xlsx | match | 2/2 points match |
| s4-abundance-ratios | The Gambia | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Guinea | series n=2 | 2/2 equal | data/raw/pwt/pwt110.xlsx | match | 2/2 points match |
| s4-abundance-ratios | Liberia | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Nigeria | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Sierra Leone | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4-abundance-ratios | Sub-Saharan Africa (45 economies combined) | series n=3 | 3/3 equal | data/raw/pwt/pwt110.xlsx | match | 3/3 points match |
| s4.md / home | SEN labour ratio (4.5) | 4.5 | 4.517139 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md / home | SEN capital ratio | 0.84 | 0.842362 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md | SEN education-weighted labour ratio (2.9) | 2.9 | 2.889271 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md 4.3 | CIV labour ratio | 2.84 | 2.838721 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md 4.3 | GHA labour ratio | 2.73 | 2.727143 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md 4.3 | MLI labour ratio | 5.38 | 5.379854 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md 4.3 | SSA labour ratio | 4.01 | 4.012917 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md 4.3 | SSA capital ratio | 0.95 | 0.953466 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | BGD labour ratio (1 dp) | 2.5 | 2.459502 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | VNM labour ratio (1 dp) | 1.9 | 1.895014 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | SEN labour ratio (1 dp) | 4.5 | 4.517139 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | CIV labour ratio (1 dp) | 2.8 | 2.838721 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | GHA labour ratio (1 dp) | 2.7 | 2.727143 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-labour-rca-lpi note / s4.md | MLI labour ratio (1 dp) | 5.4 | 5.379854 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Labour abundance ratio, 2023 | SEN | 4.52 | 4.517139 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Labour abundance ratio, 2023 | CIV | 2.84 | 2.838721 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Labour abundance ratio, 2023 | GHA | 2.73 | 2.727143 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Labour abundance ratio, 2023 | MLI | 5.38 | 5.379854 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Labour abundance ratio, 2023 | SSA | 4.01 | 4.012917 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Capital abundance ratio, 2023 | SEN | 0.84 | 0.842362 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Capital abundance ratio, 2023 | CIV | 0.54 | 0.535839 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Capital abundance ratio, 2023 | GHA | 0.59 | 0.5901 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Capital abundance ratio, 2023 | MLI | 0.34 | 0.341697 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table Capital abundance ratio, 2023 | SSA | 0.95 | 0.953466 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC ratio | SEN | 2.89 | 2.889271 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC ratio | CIV | 1.84 | 1.843178 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC ratio | GHA | 2.7 | 2.70061 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC ratio | MLI | 2.97 | 2.967992 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC ratio | SSA | 2.95 | 2.94518 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | SEN | 1.72 | 1.71726 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | CIV | 1.74 | 1.743235 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | GHA | 2.66 | 2.658676 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | MLI | 1.48 | 1.481166 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | SSA median | 1.91 | 1.909742 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index | World median | 2.86 | 2.859546 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index / s4.md | world | 134 of 144 | 134 of 144 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-endowments-table HC index / s4.md | SSA | 27 of 37 | 27 of 37 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-resource-rents | Senegal | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Côte d'Ivoire | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Ghana | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Mali | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Benin | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Burkina Faso | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Guinea-Bissau | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Niger | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Togo | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Cabo Verde | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | The Gambia | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Guinea | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Liberia | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Nigeria | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Sierra Leone | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | Sub-Saharan Africa | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents | World | series n=19 | 19/19 equal | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 19/19 points match |
| s4-resource-rents rank / s4.md | world 2021 | 73 of 197 | 73 of 197 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents rank / s4.md | SSA 2021 | 33 of 46 | 33 of 46 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | SEN rents 2021 | 4.4 | 4.401597 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | WLD rents 2021 | 3.1 | 3.061449 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | SSF rents 2021 | 10.0 | 10.041933 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | GHA rents 2021 | 13.3 | 13.347485 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | MLI rents 2021 | 18.4 | 18.417882 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents / s4.md / s4-endowments-table | CIV rents 2021 | 4.7 | 4.735022 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-endowments-table rents | world | 73 of 197 | 73 of 197 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-endowments-table rents | SSA | 33 of 46 | 33 of 46 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-resource-rents note / s4.md | SEN 2021 NY.GDP.MINR.RT.ZS | 2.9 | 2.895663 | data/raw/wdi/NY.GDP.MINR.RT.ZS/API_NY.GDP.MINR.RT.ZS_DS2_en_csv_v2_10202.csv | match |  |
| s4-resource-rents note / s4.md | SEN 2021 NY.GDP.FRST.RT.ZS | 1.5 | 1.503335 | data/raw/wdi/NY.GDP.FRST.RT.ZS/API_NY.GDP.FRST.RT.ZS_DS2_en_csv_v2_10196.csv | match |  |
| s4-resource-rents note / s4.md | SEN 2021 NY.GDP.NGAS.RT.ZS | 0.0026 | 0.002599 | data/raw/wdi/NY.GDP.NGAS.RT.ZS/API_NY.GDP.NGAS.RT.ZS_DS2_en_csv_v2_20335.csv | match |  |
| s4-resource-rents note / s4.md | SEN 2021 NY.GDP.PETR.RT.ZS | 0.0 | 0.0 | data/raw/wdi/NY.GDP.PETR.RT.ZS/API_NY.GDP.PETR.RT.ZS_DS2_en_csv_v2_3132.csv | match |  |
| s4-resource-rents note | WDI rents series stops in 2021 | 2021 | 2021 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match |  |
| s4-endowments-table literacy | SEN value | 50.0 | 50.360001 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | SEN year | 2023 | 2023 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | CIV value | 50.0 | 50.0 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | CIV year | 2021 | 2021 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | GHA value | 76.0 | 76.489998 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | GHA year | 2021 | 2021 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | MLI value | 36.0 | 35.630001 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | MLI year | 2024 | 2024 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | SSF value | 69.0 | 68.690002 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | SSF year | 2024 | 2024 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | WLD value | 88.0 | 87.739998 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy | WLD year | 2024 | 2024 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy / s4.md | world | 110 of 119 | 110 of 119 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-endowments-table literacy / s4.md | SSA | 31 of 39 | 31 of 39 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s4-labour-rca-lpi | Senegal (LPI 2018 rank 141 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi | Côte d'Ivoire (LPI 2018 rank 50 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi | Ghana (LPI 2018 rank 106 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi | Mali (LPI 2018 rank 96 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi | Bangladesh (LPI 2018 rank 100 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi | Viet Nam (LPI 2018 rank 39 of 160) | series n=4 | all equal (3 s.f.) | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note | WB economies exporting in 2023 | 208 | 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | SEN combined RCA world rank | 121 of 208 | 121 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | CIV combined RCA world rank | 114 of 208 | 114 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | GHA combined RCA world rank | 131 of 208 | 131 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | MLI combined RCA world rank | 182 of 208 | 182 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | BGD combined RCA world rank | 1 of 208 | 1 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi note / s4.md | VNM combined RCA world rank | 15 of 208 | 15 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi rank / s4.md / takeaways | SEN combined RCA SSA rank | 16 of 48 | 16 of 48 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi rank field | global | 121 of 208 | 121 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-labour-rca-lpi legend | SEN LPI 2018 rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | SEN LPI 2018 rank equals official | 141 | 141.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi legend | CIV LPI 2018 rank | 50 of 160 | 50 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | CIV LPI 2018 rank equals official | 50 | 50.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi legend | GHA LPI 2018 rank | 106 of 160 | 106 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | GHA LPI 2018 rank equals official | 106 | 106.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi legend | MLI LPI 2018 rank | 96 of 160 | 96 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | MLI LPI 2018 rank equals official | 96 | 96.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi legend | BGD LPI 2018 rank | 100 of 160 | 100 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | BGD LPI 2018 rank equals official | 100 | 100.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi legend | VNM LPI 2018 rank | 39 of 160 | 39 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note | VNM LPI 2018 rank equals official | 39 | 39.0 | data/raw/lpi/LP.LPI.OVRL.RK | match |  |
| s4-labour-rca-lpi note / s4.md | SEN LPI 2018 SSA rank | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | CIV LPI 2018 SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | GHA LPI 2018 SSA rank | 13 of 39 | 13 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | MLI LPI 2018 SSA rank | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | GHA LPI 2023 rank | 97 of 139 | 97 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | MLI LPI 2023 rank | 88 of 139 | 88 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | BGD LPI 2023 rank | 88 of 139 | 88 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | VNM LPI 2023 rank | 43 of 139 | 43 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s4-labour-rca-lpi note / s4.md | Senegal not in LPI 2023 | absent | True | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s3/s4 notes ('world exports 7.0% below WDI's WTO-based total') | BACI world exports 2024 vs WDI TX.VAL.MRCH.CD.WT (WLD), % below | 7.0 | 7.045975 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) + data/raw/wdi/TX.VAL.MR... | match |  |
| s4 data note / s4-capital-per-worker note | PWT covers MSR and TWN, which are not WB economies | MSR, TWN | MSR True, TWN True | data/raw/pwt/pwt110.xlsx | match |  |
| s4 data note | PWT 2023 economies with data that are not WB economies (left out of N) | MSR, TWN | MSR,TWN | data/raw/pwt/pwt110.xlsx | match |  |

### Section 5 (value chains)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s5 intro / notes | TiVA economies (3-letter areas, aggregates excluded) | 80 | 80 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match | AGO,ARE,ARG,AUS,AUT,BEL,BGD,BGR,BLR,BRA,BRN,CAN,CHE,CHL,CHN,CIV,CMR,COD,COL,CRI,CYP,CZE,DEU,DNK,EGY,ESP,EST,FIN,FRA,GBR,GRC,HKG,HRV,HUN,IDN,IND,IRL,ISL,ISR,ITA,JOR,JPN,KAZ,KHM,KOR,LAO,LTU,LUX,LVA,MAR,MEX,MLT,MMR,MYS,N... |
| s5 intro / notes | TiVA Sub-Saharan economies (WB region list) | AGO, CIV, CMR, COD, NGA, SEN, STP, ZAF | AGO, CIV, CMR, COD, NGA, SEN, STP, ZAF | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-value-added-vs-gross | DVA SEN | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match | 28/28 points match |
| s5-value-added-vs-gross | FVA SEN | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match | 28/28 points match |
| s5.md 5.1 | Gross exports 2022 USD m | 6593 | 6593.352 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | FVA 2022 USD m | 1780 | 1780.237 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | DVA 2022 USD m | 4813 | 4813.114 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | DVA 1995 USD m | 787 | 786.8 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 / home | Foreign share 2022 (levels) | 27.0 | 27.000485 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | Domestic share 2022 | 73.0 | 72.9995 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | Foreign share 1995 | 23.4 | 23.406805 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.1 | Gross exports 2022/1995 | 6.4 | 6.418487 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5 notes | DVA + FVA = EXGR (SEN 2022, max abs gap USD m) | 0 | 0.001 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-foreign-content-share | SEN | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-foreign-content-share | CIV | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-foreign-content-share | median 80 | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-foreign-content-share | median 8 SSA | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5 check | Backward share (shares file) equals FVA/EXGR (levels) SEN 2022 | 27.0 | 27.0 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-participation-sen-civ | Senegal: backward | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-participation-sen-civ | Senegal: forward | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-participation-sen-civ | Côte d'Ivoire: backward | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-participation-sen-civ | Côte d'Ivoire: forward | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 28/28 points match |
| s5-participation-sen-civ takeaway / s5.md / home | SEN years backward > forward (of 28) | 28 | 28 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-participation-sen-civ takeaway | CIV years backward > forward (of 28) | 14 | 14 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 / home | SEN participation 2022 | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 / home | SEN forward 2022 | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 | SEN participation 1995 | 36.0 | 35.992 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 | Participation low 33.5% in 2016 | 33.5 in 2016 | 33.5 in 2016 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 | Participation rank 1995 | 35 of 80 | 35 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | SEN % | 27.0 | 27.0 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | SEN global | 42 of 80 | 42 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | SEN SSA | 1 of 8 | 1 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | CIV % | 16.2 | 16.215 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | CIV global | 60 of 80 | 60 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | CIV SSA | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | median 80 | 27.4 | 27.4095 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Backward (foreign va | median 8 | 13.4 | 13.3585 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | SEN % | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | SEN global | 51 of 80 | 51 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | SEN SSA | 7 of 8 | 7 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | CIV % | 22.3 | 22.306 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | CIV global | 39 of 80 | 39 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | CIV SSA | 6 of 8 | 6 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | median 80 | 21.6 | 21.59 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Forward (own value a | median 8 | 30.7 | 30.683 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | SEN % | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | SEN global | 54 of 80 | 54 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | SEN SSA | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | CIV % | 38.5 | 38.521 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | CIV global | 67 of 80 | 67 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | CIV SSA | 7 of 8 | 7 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | median 80 | 50.1 | 50.137 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table Total GVC participat | median 8 | 44.9 | 44.9285 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table rank field / home | participation global | 54 of 80 | 54 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table rank field / home | participation SSA | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| home / s5.md 5.1 | foreign content global | 42 of 80 | 42 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| home / s5.md 5.1 | foreign content SSA | 1 of 8 | 1 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-ssa-participation | Democratic Republic of the Congo | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Nigeria | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | South Africa | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Senegal | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Cameroon | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Angola | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Côte d'Ivoire | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Sao Tome and Principe | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Median of 80 TiVA economies | series n=3 | 3/3 equal | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 3/3 points match |
| s5-ssa-participation | Order by participation: COD, NGA, ZAF, SEN, ... | COD,NGA,ZAF,SEN,CMR,AGO,CIV,STP | COD,NGA,ZAF,SEN,CMR,AGO,CIV,STP | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 / note | Highest forward shares: NGA 47.8, COD 42.1 | NGA, COD | NGA,COD | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.3 / sources-disagree | TiVA 2015 backward | 20.0 | 19.987 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.3 / sources-disagree | TiVA 2015 forward | 16.5 | 16.478 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.3 / sources-disagree | TiVA 2015 participation | 36.5 | 36.465 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5 notes | TiVA base industries read from the coverage workbook | 50 | 50 | data/raw/oecd_tiva/TiVA_2025_structure_coverage.xlsx | match |  |
| s5-sectors-table | Top 10 base industries by 2022 exports (order) | C10T12,C20,G,C19,M,B07,A01,C13T15,C24... | C10T12,C20,G,C19,M,B07,A01,C13T15,C24... | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C10T12 | share 2022 | 19.1 | 19.105563 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C10T12 | share 1995 | 12.8 | 12.779632 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C10T12 | foreign content | 25.3 | 25.297433 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C10T12 | exports 2022 | 1260.0 | 1259.697 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C10T12 | DVA 2022 | 941.0 | 941.026 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C20 | share 2022 | 13.6 | 13.579132 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C20 | share 1995 | 8.2 | 8.219177 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C20 | foreign content | 25.9 | 25.898338 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C20 | exports 2022 | 895.0 | 895.32 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C20 | DVA 2022 | 663.0 | 663.448 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table G | share 2022 | 9.4 | 9.35098 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table G | share 1995 | 10.2 | 10.246348 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table G | foreign content | 16.6 | 16.575811 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table G | exports 2022 | 617.0 | 616.543 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table G | DVA 2022 | 514.0 | 514.347 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C19 | share 2022 | 9.3 | 9.347522 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C19 | share 1995 | 9.2 | 9.175814 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C19 | foreign content | 68.2 | 68.192402 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C19 | exports 2022 | 616.0 | 616.315 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C19 | DVA 2022 | 196.0 | 196.035 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table M | share 2022 | 7.6 | 7.566364 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table M | share 1995 | 7.9 | 7.918177 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table M | foreign content | 23.7 | 23.668159 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table M | exports 2022 | 499.0 | 498.877 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table M | DVA 2022 | 381.0 | 380.802 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table B07 | share 2022 | 6.0 | 5.954422 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table B07 | share 1995 | 3.8 | 3.751494 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table B07 | foreign content | 14.2 | 14.225565 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table B07 | exports 2022 | 393.0 | 392.596 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table B07 | DVA 2022 | 337.0 | 336.747 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table A01 | share 2022 | 4.9 | 4.886164 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table A01 | share 1995 | 5.1 | 5.07046 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table A01 | foreign content | 8.2 | 8.174769 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table A01 | exports 2022 | 322.0 | 322.162 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table A01 | DVA 2022 | 296.0 | 295.826 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C13T15 | share 2022 | 2.9 | 2.91166 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C13T15 | share 1995 | 3.2 | 3.159035 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C13T15 | foreign content | 16.1 | 16.085344 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C13T15 | exports 2022 | 192.0 | 191.976 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C13T15 | DVA 2022 | 161.0 | 161.096 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C241_2431 | share 2022 | 2.8 | 2.797848 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C241_2431 | share 1995 | 1.0 | 1.007745 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C241_2431 | foreign content | 17.3 | 17.305065 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C241_2431 | exports 2022 | 184.0 | 184.472 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table C241_2431 | DVA 2022 | 153.0 | 152.549 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table J61 | share 2022 | 2.8 | 2.750028 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table J61 | share 1995 | 8.8 | 8.800149 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table J61 | foreign content | 25.6 | 25.577022 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table J61 | exports 2022 | 181.0 | 181.319 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table J61 | DVA 2022 | 135.0 | 134.944 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table _T | exports 2022 | 6593.0 | 6593.352 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table _T | DVA 2022 | 4813.0 | 4813.114 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table _T | foreign content | 27.0 | 27.000485 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table note / s5.md | Top 10 share of exports | 78.2 | 78.249682 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-foreign-content | share | series n=10 | 10/10 equal | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match | 10/10 points match |
| s5-sectors-foreign-content | foreign content | series n=10 | 10/10 equal | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match | 10/10 points match |
| s5-sectors-table takeaway / s5.md | Among >=1% industries: highest FC = C19 (68.2), lowest = A01 (8.2) | C19 / A01 | C19 68.2 / A01 8.2 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5 check | Industry FC: shares file vs levels ratio, max gap (points) | 0.0 | 0.000435 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-sectors-table note / s5.md | BACI HS72-73 2022 USD m | 204 | 204.00618 | data/raw/baci (our aggregate) | match |  |
| s5-sectors-table note / s5.md | BACI HS72-73 share of goods exports 2022 | 2.91 | 2.91395 | data/raw/baci (our aggregate) | match |  |
| s5-sectors-table note / s5.md | TiVA C241_2431 2022 USD m | 184 | 184.472 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Precious and non-ferrous metal | share (rank 1) | 2.12 | 2.121 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C242_2432 |
| s5-forward-foreign-industries Precious and non-ferrous metal | USD m (= share x gross exports) | 139.8 | 139.844996 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Food, beverages and tobacco | share (rank 2) | 1.65 | 1.653 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C10T12 |
| s5-forward-foreign-industries Food, beverages and tobacco | USD m (= share x gross exports) | 109.0 | 108.988109 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Chemicals | share (rank 3) | 1.58 | 1.584 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C20 |
| s5-forward-foreign-industries Chemicals | USD m (= share x gross exports) | 104.4 | 104.438696 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Coke and refined petroleum | share (rank 4) | 0.87 | 0.872 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C19 |
| s5-forward-foreign-industries Coke and refined petroleum | USD m (= share x gross exports) | 57.5 | 57.494029 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Textiles, apparel and leather | share (rank 5) | 0.82 | 0.822 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C13T15 |
| s5-forward-foreign-industries Textiles, apparel and leather | USD m (= share x gross exports) | 54.2 | 54.197353 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Manufacture of computer, elect | share (rank 6) | 0.77 | 0.767 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C26 |
| s5-forward-foreign-industries Manufacture of computer, elect | USD m (= share x gross exports) | 50.6 | 50.57101 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Wholesale and retail trade | share (rank 7) | 0.75 | 0.748 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry G |
| s5-forward-foreign-industries Wholesale and retail trade | USD m (= share x gross exports) | 49.3 | 49.318273 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries Basic iron and steel | share (rank 8) | 0.72 | 0.719 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match | industry C241_2431 |
| s5-forward-foreign-industries Basic iron and steel | USD m (= share x gross exports) | 47.4 | 47.406201 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries total | all foreign industries share (_T) | 18.53 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries total | USD m | 1221.7 | 1221.748126 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries total | Sum of base industries equals _T | 18.53 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forward-foreign-industries takeaway / s5.md | Top 8 carry % of forward participation | 50.1 | 50.11333 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5 Eora exclusion list | 15 names on the saved page | Belarus, Benin, Burkina Faso, Congo, ... | all found | data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html | match |  |
| s5 Eora | Eora rows without an ISO3 code from the sector file |  | Rest of World | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | info |  |
| s5-eora-peers note | Eora economies with data 2015 (after exclusions) | 174 | 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note | of which Sub-Saharan | 37 | 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers | Senegal | series n=26 | 26/26 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 26/26 points match |
| s5-eora-peers | Côte d'Ivoire | series n=26 | 26/26 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 26/26 points match |
| s5-eora-peers | Ghana | series n=26 | 26/26 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 26/26 points match |
| s5-eora-peers | Mali | series n=26 | 26/26 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 26/26 points match |
| s5-eora-peers note / s5.md | SEN participation rank 2015 | 109 of 174 | 109 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | SEN SSA rank 2015 | 25 of 37 | 25 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | CIV participation rank 2015 | 122 of 174 | 122 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | CIV SSA rank 2015 | 30 of 37 | 30 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | GHA participation rank 2015 | 76 of 174 | 76 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | GHA SSA rank 2015 | 14 of 37 | 14 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | MLI participation rank 2015 | 155 of 174 | 155 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers note / s5.md | MLI SSA rank 2015 | 36 of 37 | 36 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | SEN backward rank 2015 | 133 of 174 | 133 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | SEN forward rank 2015 | 46 of 174 | 46 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | GHA backward rank 2015 | 155 of 174 | 155 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | GHA forward rank 2015 | 10 of 174 | 10 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | MLI backward rank 2015 | 137 of 174 | 137 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split note | MLI forward rank 2015 | 111 of 174 | 111 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split | Senegal | series n=3 | 3/3 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 3/3 points match |
| s5-eora-peers-split | Côte d'Ivoire | series n=3 | 3/3 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 3/3 points match |
| s5-eora-peers-split | Ghana | series n=3 | 3/3 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 3/3 points match |
| s5-eora-peers-split | Mali | series n=3 | 3/3 equal | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 3/3 points match |
| s5.md / sources-disagree | Eora SEN 2015 backward | 11.8 | 11.849274 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5.md / sources-disagree | Eora SEN 2015 forward | 32.0 | 31.964965 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5.md / sources-disagree | Eora SEN 2015 participation | 43.8 | 43.814239 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5.md / sources-disagree | Participation gap Eora - TiVA 2015 (points) | 7.3 | 7.349239 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5 takeaways 5.2 | Eora SEN 2018 nowcast backward | 11.1 | 11.060235 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5 takeaways 5.2 | Eora SEN 2018 nowcast forward | 31.3 | 31.272878 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5 takeaways 5.2 | Eora SEN 2018 nowcast participation | 42.3 | 42.333112 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5 takeaways 5.1 | TiVA identity: max gap published FVA share vs FVA/EXGR, 80 economies x 28 years (points) | 0.0035 | 0.003513 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv + data/raw/oecd_tiva/ti... | match | 2240 pairs |
| s5-eora-peers note / s5.md | Benin, Burkina Faso, Guinea on the exclusion list | BEN, BFA, GIN | listed | data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html | match |  |
| s5-export-coverage | Senegal: TiVA | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 28/28 points match |
| s5-export-coverage | Côte d'Ivoire: TiVA | series n=28 | 28/28 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 28/28 points match |
| s5-export-coverage | Senegal: Eora | series n=26 | 26/26 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 26/26 points match |
| s5-export-coverage | Côte d'Ivoire: Eora | series n=26 | 26/26 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 26/26 points match |
| s5-export-coverage | Ghana: Eora | series n=26 | 26/26 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 26/26 points match |
| s5-export-coverage | Mali: Eora | series n=26 | 26/26 equal | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / data/raw/unctad_eora_... | match | 26/26 points match |
| s5-export-coverage note / s5.md | TiVA SEN range 1995-2022 | 78.2-90.1 | 78.2-90.1 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-export-coverage takeaway / s5.md | TiVA SEN 2022 | 88.9 | 88.884138 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-export-coverage takeaway / s5.md | TiVA SEN average | 81.7 | 81.745223 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5.md 5.3 | TiVA SEN 2015 | 80.2 | 80.176943 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-export-coverage note / s5.md | Eora SEN range 1990-2015 | 43.5-68.4 | 43.5-68.4 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage takeaway / s5.md | Eora SEN average | 57.3 | 57.298167 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage note / s5.md | Eora GHA range 1990-2015 | 26.8-48.1 | 26.8-48.1 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage takeaway / s5.md | Eora GHA average | 38.5 | 38.478014 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage note / s5.md | Eora MLI range 1990-2015 | 15.6-27.6 | 15.6-27.6 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage takeaway / s5.md | Eora MLI average | 19.9 | 19.853774 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5.md 5.3 | Eora SEN 2015 | 50.4 | 50.391258 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check SEN | Eora gross exports | 2031.0 | 2031.1801 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check SEN | WDI exports | 4031.0 | 4030.818416 | data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json | match |  |
| s5-eora-gap-check SEN | Eora % of WDI | 50.4 | 50.391258 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check SEN | BACI goods exports | 3099.0 | 3099.284797 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check SEN | BACI HS71 | 356.0 | 356.066642 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check SEN | HS71 % | 11.5 | 11.488671 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check SEN | Eora total below gold alone? | no | no | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv + BACI | match |  |
| s5-eora-gap-check CIV | Eora gross exports | 6247.0 | 6246.6292 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check CIV | WDI exports | 12533.0 | 12532.872785 | data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json | match |  |
| s5-eora-gap-check CIV | Eora % of WDI | 49.8 | 49.841958 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check CIV | BACI goods exports | 14389.0 | 14388.566728 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check CIV | BACI HS71 | 785.0 | 785.238627 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check CIV | HS71 % | 5.5 | 5.457379 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check CIV | Eora total below gold alone? | no | no | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv + BACI | match |  |
| s5-eora-gap-check GHA | Eora gross exports | 4484.0 | 4484.2147 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check GHA | WDI exports | 16725.0 | 16725.314358 | data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json | match |  |
| s5-eora-gap-check GHA | Eora % of WDI | 26.8 | 26.810944 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check GHA | BACI goods exports | 15261.0 | 15261.371014 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check GHA | BACI HS71 | 7113.0 | 7113.180251 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check GHA | HS71 % | 46.6 | 46.609051 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check GHA | Eora total below gold alone? | yes | yes | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv + BACI | match |  |
| s5-eora-gap-check MLI | Eora gross exports | 552.0 | 551.72158 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check MLI | WDI exports | 3152.0 | 3151.534393 | data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json | match |  |
| s5-eora-gap-check MLI | Eora % of WDI | 17.5 | 17.506443 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-gap-check MLI | BACI goods exports | 3600.0 | 3600.124517 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check MLI | BACI HS71 | 3087.0 | 3086.625219 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check MLI | HS71 % | 85.7 | 85.736624 | data/raw/baci (our aggregate) | match |  |
| s5-eora-gap-check MLI | Eora total below gold alone? | yes | yes | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv + BACI | match |  |
| s5 WB check | Self-trade rows (exp = imp) total gtrade in tiva/eora (should be 0) | 0 | 0.0 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-country | Senegal: OECD tables (1995-2022) | series n=28 | 28/28 equal | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | 28/28 points match |
| s5-forwardness-country | Senegal: Eora tables (1990-2015) | series n=26 | 26/26 equal | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | 26/26 points match |
| s5-forwardness-country | Côte d'Ivoire: OECD tables (1995-2022) | series n=28 | 28/28 equal | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | 28/28 points match |
| s5-forwardness-country | Côte d'Ivoire: Eora tables (1990-2015) | series n=26 | 26/26 equal | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | 26/26 points match |
| s5 WB | Exporter codes in the tiva table 2022 |  | ROW | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | info | 81 codes; not in the 80 TiVA economies: listed |
| s5-forwardness-country rank / s5.md / home | SEN forwardness 2022 global | 47 of 80 | 47 of 80 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-country rank / s5.md / home | SEN forwardness 2022 SSA | 8 of 8 | 8 of 8 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.3 | CIV forwardness 2022 global | 18 of 80 | 18 of 80 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.3 | CIV forwardness 2022 SSA | 5 of 8 | 5 of 8 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md / home | SEN forwardness 2022 | -0.15 | -0.152095 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.3 | CIV forwardness 2022 | 0.22 | 0.218971 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-country takeaway | SEN OECD years negative (of 28) | 28 | 28 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-country takeaway | SEN Eora years positive (of 26) | 26 | 26 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.3 / sources-disagree | SEN forwardness 2015 OECD | -0.12 | -0.118426 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.3 / sources-disagree | SEN forwardness 2015 Eora | 0.46 | 0.463601 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2015 | backward | 20.0 | 19.987 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2015 | forward | 16.5 | 16.478 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2015 | total | 36.5 | 36.465 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2015 | exports % WDI | 80.2 | 80.176943 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-sources-disagree UNCTAD-Eora (FVA and Eora26 2015 | backward | 11.8 | 11.849274 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-sources-disagree UNCTAD-Eora (FVA and Eora26 2015 | forward | 32.0 | 31.964965 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-sources-disagree UNCTAD-Eora (FVA and Eora26 2015 | total | 43.8 | 43.814239 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-sources-disagree UNCTAD-Eora (FVA and Eora26 2015 | exports % WDI | 50.4 | 50.391258 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2015 | pure backward % | 15.4 | 15.425589 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2015 | pure forward % | 11.9 | 11.896129 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2015 | GVC trade % | 29.8 | 29.802988 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2015 | forwardness | -0.12 | -0.118426 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2015 | exports % WDI | 76.0 | 75.972418 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori Eora26 2015 | pure backward % | 7.6 | 7.594708 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori Eora26 2015 | pure forward % | 22.8 | 22.809331 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori Eora26 2015 | GVC trade % | 32.8 | 32.818374 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori Eora26 2015 | forwardness | 0.46 | 0.463601 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori Eora26 2015 | exports % WDI | 65.1 | 65.097282 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2022 | backward | 27.0 | 27.0 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2022 | forward | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2022 | total | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sources-disagree OECD TiVA 2025 (FVA  OECD ICIO 2022 | exports % WDI | 88.9 | 88.884138 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2022 | pure backward % | 19.6 | 19.604997 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2022 | pure forward % | 13.9 | 13.948234 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2022 | GVC trade % | 37.2 | 37.192281 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2022 | forwardness | -0.15 | -0.152095 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree World Bank GVC (Bori OECD ICIO 2022 | exports % WDI | 84.1 | 84.120732 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree note / s5.md | WB OECD-table exports / TiVA EXGR 2022 (%) | 94.6 | 94.640882 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-sources-disagree note / s5.md | WB OECD-table exports / TiVA EXGR 2015 (%) | 94.8 | 94.755942 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5 WB | gvc-sectors.csv columns |  | sect,source,sect_name,sect_group | data/raw/wits_gvc/gvc-sectors.csv | info |  |
| s5-wb-sectors-table | Sectors with >= 1.0% of exports, ordered by GVC trade | Manufacture of coke and r / Manufactu... | Manufacture of coke and r / Manufactu... | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | share | 11.0 | 11.006639 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | GVC USD m | 430.0 | 430.322666 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | GVC % | 62.7 | 62.654815 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | pure backward | 50.8 | 50.77698 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | pure forward | 5.0 | 5.033693 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | two-sided | 6.8 | 6.844142 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | forwardness | -0.73 | -0.730084 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of coke and refine | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | share | 14.9 | 14.885319 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | GVC USD m | 366.0 | 365.840206 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | GVC % | 39.4 | 39.386576 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | pure backward | 17.3 | 17.337487 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | pure forward | 17.1 | 17.145032 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | two-sided | 4.9 | 4.904058 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | forwardness | 0.0 | -0.004886 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of chemicals and c | leans | in the middle | in the middle | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | share | 17.1 | 17.080671 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | GVC USD m | 266.0 | 265.873595 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | GVC % | 24.9 | 24.945099 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | pure backward | 18.8 | 18.805281 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | pure forward | 4.9 | 4.90968 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | two-sided | 1.2 | 1.230138 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | forwardness | -0.56 | -0.557047 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of food products,  | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | share | 5.9 | 5.940358 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | GVC USD m | 253.0 | 253.362923 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | GVC % | 68.4 | 68.351088 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | pure backward | 4.3 | 4.291485 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | pure forward | 56.4 | 56.410527 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | two-sided | 7.6 | 7.649076 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | forwardness | 0.76 | 0.76252 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Mining of metal ores | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | share | 8.4 | 8.425611 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | GVC USD m | 203.0 | 202.893643 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | GVC % | 38.6 | 38.590639 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | pure backward | 16.6 | 16.566179 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | pure forward | 17.3 | 17.345286 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | two-sided | 4.7 | 4.679174 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | forwardness | 0.02 | 0.020189 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Professional, scientific and t | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | share | 9.8 | 9.810121 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | GVC USD m | 140.0 | 139.680169 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | GVC % | 22.8 | 22.817882 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | pure backward | 10.4 | 10.37289 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | pure forward | 11.0 | 10.970598 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | two-sided | 1.5 | 1.474394 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | forwardness | 0.03 | 0.026195 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Wholesale and retail trade | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | share | 4.1 | 4.112726 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | GVC USD m | 62.0 | 62.355766 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | GVC % | 24.3 | 24.297509 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | pure backward | 5.5 | 5.486584 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | pure forward | 17.5 | 17.539723 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | two-sided | 1.3 | 1.271202 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | forwardness | 0.5 | 0.496065 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Agriculture and hunting | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | share | 2.1 | 2.124283 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | GVC USD m | 58.0 | 58.234969 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | GVC % | 43.9 | 43.932551 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | pure backward | 22.6 | 22.552766 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | pure forward | 15.2 | 15.246842 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | two-sided | 6.1 | 6.132943 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | forwardness | -0.17 | -0.166299 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Land transport and transport v | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | share | 2.2 | 2.172422 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | GVC USD m | 55.0 | 55.152635 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | GVC % | 40.7 | 40.685246 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | pure backward | 36.7 | 36.651675 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | pure forward | 2.5 | 2.493062 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | two-sided | 1.5 | 1.540509 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | forwardness | -0.84 | -0.839582 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of other non-metal | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | share | 1.8 | 1.841448 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | GVC USD m | 54.0 | 54.026169 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | GVC % | 47.0 | 47.017505 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | pure backward | 32.0 | 32.027991 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | pure forward | 9.3 | 9.342164 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | two-sided | 5.6 | 5.647351 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | forwardness | -0.48 | -0.482497 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Telecommunications | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | share | 2.8 | 2.772854 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | GVC USD m | 52.0 | 51.701719 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | GVC % | 29.9 | 29.880844 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | pure backward | 10.9 | 10.872005 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | pure forward | 16.5 | 16.45715 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | two-sided | 2.6 | 2.551688 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | forwardness | 0.19 | 0.186914 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic iron and  | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | share | 1.6 | 1.602841 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | GVC USD m | 48.0 | 48.428627 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | GVC % | 48.4 | 48.420202 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | pure backward | 18.3 | 18.268414 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | pure forward | 22.3 | 22.265755 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | two-sided | 7.9 | 7.886034 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | forwardness | 0.08 | 0.082555 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Warehousing and support activi | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | share | 1.3 | 1.345048 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | GVC USD m | 46.0 | 45.612264 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | GVC % | 54.3 | 54.34489 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | pure backward | 11.3 | 11.30983 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | pure forward | 34.5 | 34.490871 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | two-sided | 8.5 | 8.544189 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | forwardness | 0.43 | 0.426554 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of basic precious  | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | share | 1.8 | 1.827562 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | GVC USD m | 36.0 | 36.250334 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | GVC % | 31.8 | 31.787385 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | pure backward | 7.6 | 7.575526 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | pure forward | 21.8 | 21.791723 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | two-sided | 2.4 | 2.420136 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | forwardness | 0.45 | 0.447228 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Other mining and quarrying | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | share | 2.8 | 2.771997 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | GVC USD m | 31.0 | 30.901347 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | GVC % | 17.9 | 17.864859 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | pure backward | 13.3 | 13.279473 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | pure forward | 3.9 | 3.947207 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | two-sided | 0.6 | 0.638178 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | forwardness | -0.52 | -0.522381 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of textiles, weari | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | share | 2.1 | 2.06635 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | GVC USD m | 25.0 | 24.543681 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | GVC % | 19.0 | 19.034904 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | pure backward | 18.8 | 18.764654 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | pure forward | 0.2 | 0.219401 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | two-sided | 0.1 | 0.050849 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | forwardness | -0.97 | -0.974276 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Accommodation and food service | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | share | 1.3 | 1.307633 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | GVC USD m | 24.0 | 24.271357 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | GVC % | 29.7 | 29.745622 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | pure backward | 12.8 | 12.785451 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | pure forward | 14.3 | 14.348853 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | two-sided | 2.6 | 2.611318 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | forwardness | 0.05 | 0.052559 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Manufacture of furniture | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | share | 1.2 | 1.241358 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | GVC USD m | 21.0 | 21.437955 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | GVC % | 27.7 | 27.675876 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | pure backward | 11.1 | 11.062293 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | pure forward | 14.4 | 14.409575 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | two-sided | 2.2 | 2.204008 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | forwardness | 0.12 | 0.120946 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Administrative and support ser | leans | upstream | upstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | share | 1.1 | 1.099199 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | GVC USD m | 21.0 | 20.555201 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | GVC % | 30.0 | 29.968174 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | pure backward | 14.1 | 14.094528 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | pure forward | 13.2 | 13.214176 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | two-sided | 2.7 | 2.65947 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | forwardness | -0.03 | -0.029376 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table Financial and insurance activi | leans | downstream | downstream | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | GVC USD m | 2321.0 | 2320.800761 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | GVC % | 37.2 | 37.192281 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | pure backward | 19.6 | 19.604997 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | pure forward | 13.9 | 13.948234 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | two-sided | 3.6 | 3.63905 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table whole economy | forwardness | -0.15 | -0.152095 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-wb-sectors-table takeaway / s5.md | Top 3 share of GVC trade | 45.8 | 45.761639 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.2 / home | Share of exports crossing 2+ borders 2022 | 37.2 | 37.192281 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-sectors | 19 sectors ordered most upstream to most downstream | 19 sectors | 19 sectors | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-sectors | forwardness | series n=19 | 19/19 equal | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | 19/19 points match |
| s5 takeaways 5.4 | WB gross exports SEN 2022 (USD m) | 6240 | 6240.0065 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match | shown rounded to the nearest 10 |
| s5 takeaways 5.3 | SEN forwardness range OECD 1995-2022 / Eora 1990-2015 | -0.33 to -0.1 / 0.19 to 0.5 | -0.33 to -0.10 / 0.19 to 0.50 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-sectors takeaway / s5.md | 10 upstream, 8 downstream, 1 middle (chemicals) | 10 / 8 / 1 | 10 / 8 / 1 (Manufacture of chemicals ... | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |

### Section 6 (FDI)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s6-inflows-gdp | Senegal | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Senegal, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Côte d'Ivoire | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Côte d'Ivoire, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Ghana | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Ghana, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Mali | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Mali, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Benin | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Benin, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Burkina Faso | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Burkina Faso, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Guinea-Bissau | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Guinea-Bissau, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Niger | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Niger, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Togo | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Togo, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Cabo Verde | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Cabo Verde, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | The Gambia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | The Gambia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Guinea | series n=20 | 20/20 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 20/20 points match |
| s6-inflows-gdp | Guinea, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Liberia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Liberia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Nigeria | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Nigeria, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Sierra Leone | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Sierra Leone, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | Sub-Saharan Africa (sum of economies) | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inflows-gdp | Sub-Saharan Africa (sum of economies), 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp | 2025 drawn as separate preliminary series (DECISIONS G1.4) | yes | True | chart JSON | match |  |
| s6-inward-stock-gdp | Senegal | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Senegal, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Côte d'Ivoire | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Côte d'Ivoire, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Ghana | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Ghana, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Mali | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Mali, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Benin | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Benin, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Burkina Faso | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Burkina Faso, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Guinea-Bissau | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Guinea-Bissau, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Niger | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Niger, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Togo | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Togo, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Cabo Verde | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Cabo Verde, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | The Gambia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | The Gambia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Guinea | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Guinea, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Liberia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Liberia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Nigeria | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Nigeria, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Sierra Leone | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Sierra Leone, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inward-stock-gdp | Sub-Saharan Africa (sum of economies) | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-inward-stock-gdp | Sub-Saharan Africa (sum of economies), 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Senegal | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Senegal, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Côte d'Ivoire | series n=21 | 21/21 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 21/21 points match |
| s6-outward-stock-gdp | Côte d'Ivoire, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Ghana | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outward-stock-gdp | Ghana, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Mali | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Mali, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Benin | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Benin, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Burkina Faso | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Burkina Faso, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Guinea-Bissau | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outward-stock-gdp | Guinea-Bissau, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Niger | series n=21 | 21/21 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 21/21 points match |
| s6-outward-stock-gdp | Niger, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Togo | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outward-stock-gdp | Togo, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Cabo Verde | series n=16 | 16/16 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 16/16 points match |
| s6-outward-stock-gdp | Cabo Verde, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | The Gambia | series n=5 | 5/5 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 5/5 points match |
| s6-outward-stock-gdp | The Gambia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Guinea | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Guinea, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Liberia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Liberia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Nigeria | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Nigeria, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outward-stock-gdp | Sub-Saharan Africa (sum of economies) | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outward-stock-gdp | Sub-Saharan Africa (sum of economies), 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Senegal | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Senegal, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Côte d'Ivoire | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outflows-gdp | Côte d'Ivoire, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Ghana | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outflows-gdp | Ghana, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Mali | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Mali, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Benin | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Benin, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Burkina Faso | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Burkina Faso, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Guinea-Bissau | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Guinea-Bissau, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Niger | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Niger, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Togo | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Togo, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Cabo Verde | series n=18 | 18/18 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 18/18 points match |
| s6-outflows-gdp | Cabo Verde, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | The Gambia | series n=13 | 13/13 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 13/13 points match |
| s6-outflows-gdp | The Gambia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Guinea | series n=17 | 17/17 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 17/17 points match |
| s6-outflows-gdp | Guinea, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Liberia | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Liberia, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Nigeria | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Nigeria, 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-outflows-gdp | Sierra Leone | series n=1 | 1/1 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 1/1 points match |
| s6-outflows-gdp | Sub-Saharan Africa (sum of economies) | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 22/22 points match |
| s6-outflows-gdp | Sub-Saharan Africa (sum of economies), 2025 preliminary | series n=2 | 2/2 equal | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD/API_NY... | match | 2/2 points match |
| s6-inflows-gdp note | SSA economies with inflow and GDP 2024 | 45 | 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-gdp note | SSA economies with inflow and GDP 2025 | 45 | 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN inflows avg 2003-2014 % GDP | 1.6 | 1.576102 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN inflows avg 2015-2024 % GDP | 6.9 | 6.91991 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SSA inflows avg 2015-2024 % GDP | 1.9 | 1.887714 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN peak 2023 | 15.6 | 15.604461 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | Peak year | 2023 | 2023 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN 2024 | 10.3 | 10.316044 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | CIV avg 2015-2024 | 1.7 | 1.666567 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | GHA avg 2015-2024 | 4.0 | 3.973159 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | MLI avg 2015-2024 | 2.8 | 2.761511 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN 2025 preliminary % GDP | 0.1 | 0.098839 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | SEN avg 2016-2025 % GDP | 6.7 | 6.699599 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-usd | final | series n=22 | 22/22 equal | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 22/22 points match |
| s6-inflows-usd | 2025 prelim | series n=1 | 1/1 equal | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1/1 points match |
| s6.md 6.1 / s6-inflows-usd | SEN inflows 2003 USD m | 52.5 | 52.495 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / s6-inflows-usd | SEN inflows 2023 USD m | 4790.0 | 4789.997 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / s6-inflows-usd | SEN inflows 2024 USD m | 3318.7 | 3318.671 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / s6-inflows-usd | SEN inflows 2025 USD m | 36.6 | 36.577 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 | Fall 2023->2024 % | 31 | 30.716637 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-usd note | WDI BoP 2025 USD m (= UNCTAD 36.6) | 36.6 | 36.576601 | data/raw/wdi/BX.KLT.DINV.CD.WD/API_BX.KLT.DINV.CD.WD_DS2_en_csv_v2_7715.csv | match |  |
| s6-inflows-gdp note / s6.md | UNCTAD vs WDI BoP differ 2003-2011, max in 2005 = 123.4 m | 2005, 123.4 | 2005, 123.4 | data/raw/unctadstat/US_FdiFlowsStock.csv + WDI | match |  |
| s6-inflows-gdp note | UNCTAD and WDI agree within 0.1% in 2012-2025 | < 0.1% | max 0.0056% | data/raw/unctadstat/US_FdiFlowsStock.csv + WDI | match |  |
| s6-inflows-gdp note / s6.md | UNCTAD published % GDP differs >= 0.05 in 2019-2024 | 2019-2024 | 2019,2020,2021,2022,2023,2024 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-gdp note / s6.md | UNCTAD published % GDP 2023 | 13.7 | 13.66572 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inward-stock-gdp note | UNCTAD published stock % GDP differs >= 0.05 in 2019-2025 | 2019-2025 | 2019,2020,2021,2022,2023,2024,2025 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outward-stock-gdp note | UNCTAD published outward stock % GDP differs >= 0.05 in 2019-2025 | 2019-2025 | 2019,2020,2021,2022,2023,2024,2025 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outflows-gdp note | UNCTAD published outflows % GDP within 0.05 every year | none >= 0.05 | none | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.2 | Inward stock 2024 % GDP | 64.1 | 64.129961 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.2 | Inward stock 2015 % GDP | 19.3 | 19.303145 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.2 | SSA inward stock 2024 % GDP | 37.9 | 37.936373 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md data note | UNCTAD inward stock 2022 USD m | 13184.3 | 13184.347 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.6 | Outward stock 2024 USD m | 1110.9 | 1110.91 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.7 | Outward stock 2024 % GDP | 3.5 | 3.453249 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outward-stock-gdp note | UNCTAD outward stock 2022 USD m | 990.9 | 990.851 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.7 | Outflows avg 2015-2024 % GDP | 0.36 | 0.360419 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.7 | SSA outflows avg 2015-2024 % GDP | 0.32 | 0.320185 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.7 | Outflows 2024 USD m | 81.0 | 81.05 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.7 | Outflows 2024 / inflows 2024 % | 2.4 | 2.442243 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP | SEN value | 10.3 | 10.316044 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP | world, our rule | 8 of 144 | 8 of 144 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP | SSA, our rule | 4 of 40 | 4 of 40 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP | world, all | 20 of 192 | 20 of 192 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP | SSA, all | 4 of 45 | 4 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (peak year) | SEN value | 15.6 | 15.604461 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (peak year) | world, our rule | 3 of 145 | 3 of 145 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (peak year) | SSA, our rule | 2 of 41 | 2 of 41 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (peak year) | world, all | 9 of 193 | 9 of 193 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (peak year) | SSA, all | 2 of 46 | 2 of 46 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (2025 preliminary) | SEN value | 0.1 | 0.098839 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (2025 preliminary) | world, our rule | 127 of 142 | 127 of 142 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (2025 preliminary) | SSA, our rule | 36 of 40 | 36 of 40 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (2025 preliminary) | world, all | 163 of 182 | 163 of 182 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP (2025 preliminary) | SSA, all | 41 of 45 | 41 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average without the preliminar... | SEN value | 6.9 | 6.91991 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average without the preliminar... | world, our rule | 8 of 143 | 8 of 143 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average without the preliminar... | SSA, our rule | 3 of 40 | 3 of 40 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average without the preliminar... | world, all | 24 of 189 | 24 of 189 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average without the preliminar... | SSA, all | 5 of 45 | 5 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average including preliminary ... | SEN value | 6.7 | 6.699599 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average including preliminary ... | world, our rule | 11 of 141 | 11 of 141 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average including preliminary ... | SSA, our rule | 5 of 40 | 5 of 40 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average including preliminary ... | world, all | 25 of 180 | 25 of 180 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI inflows, % of GDP, average including preliminary ... | SSA, all | 7 of 45 | 7 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Inward FDI stock, % of GDP | SEN value | 64.1 | 64.129961 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Inward FDI stock, % of GDP | world, our rule | 35 of 144 | 35 of 144 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Inward FDI stock, % of GDP | SSA, our rule | 10 of 41 | 10 of 41 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Inward FDI stock, % of GDP | world, all | 66 of 191 | 66 of 191 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Inward FDI stock, % of GDP | SSA, all | 13 of 46 | 13 of 46 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Outward FDI stock, % of GDP | SEN value | 3.5 | 3.453249 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Outward FDI stock, % of GDP | world, our rule | 86 of 129 | 86 of 129 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Outward FDI stock, % of GDP | SSA, our rule | 12 of 32 | 12 of 32 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Outward FDI stock, % of GDP | world, all | 116 of 168 | 116 of 168 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table Outward FDI stock, % of GDP | SSA, all | 14 of 35 | 14 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI outflows, % of GDP, average | SEN value | 0.36 | 0.360419 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI outflows, % of GDP, average | world, our rule | 71 of 124 | 71 of 124 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI outflows, % of GDP, average | SSA, our rule | 11 of 31 | 11 of 31 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI outflows, % of GDP, average | world, all | 91 of 161 | 91 of 161 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table FDI outflows, % of GDP, average | SSA, all | 12 of 35 | 12 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outflows-gdp note / s6.md | Outflows 2024 world, our rule | 81 of 131 | 81 of 131 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outflows-gdp note / s6.md | Outflows 2024 SSA, our rule | 17 of 35 | 17 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-gdp rank field | world | 8 of 144 | 8 of 144 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-gdp rank field | SSA | 4 of 40 | 4 of 40 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inward-stock-gdp rank field | world | 35 of 144 | 35 of 144 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inward-stock-gdp rank field | SSA | 10 of 41 | 10 of 41 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outward-stock-gdp rank field | world | 86 of 129 | 86 of 129 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outward-stock-gdp rank field | SSA | 12 of 32 | 12 of 32 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outflows-gdp rank field | world | 71 of 124 | 71 of 124 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-outflows-gdp rank field | SSA | 11 of 31 | 11 of 31 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table note / s6.md | 2024 economies with data | 192 | 192 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table note / s6.md | removed for population | 41 | 41 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-table note / s6.md | removed as named hubs (not under the population cut) | 7 | 7 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | CHE,CYP,HKG,IRL,MUS,NLD,SGP |
| s6-rank-exclusions takeaway / s6.md | Economies above SEN removed by the rule (2024) | 12 | 12 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | ATG,CYM,GRD,GUY,HKG,LUX,MDV,MLT,PLW,SGP,SUR,VCT |
| s6-rank-exclusions takeaway | Removed above SEN include CYM, GUY, HKG, LUX | CYM, GUY, HKG, LUX | CYM,GUY,HKG,LUX | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-exclusions note | Named centres also under the population cut (any data) | 15 | 15 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | WB economies among the 24 with 2024 population < 1m; AIA and MSR are not WB economies and have no WDI population |
| s6-rank-exclusions | Table lists 24 named centres + GBR kept | 24 left out, GBR kept | 24 left out, GBR kept | chart | match |  |
| s6 BCEAO 2024 annex | Rows used: debt 1,694,593.4; equity 259,953.7; reinvested 57,713.7 (million CFA, 2024) | found | True, True, True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57) | match |  |
| s6 BCEAO 2024 annex | equity + reinvested + debt = total 2,012,260.8 | 2012260.8 | 2012260.8 | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57) | match |  |
| s6-inflows-by-instrument note | WDI rate 2024 CFA per USD | 606.35 | 606.345298 | data/raw/wdi/PA.NUS.FCRF/API_PA.NUS.FCRF_DS2_en_csv_v2_3350.csv | match |  |
| s6-inflows-by-instrument | New equity | series n=22 | 22/22 equal | data/raw/imf/imf_bop_di_flows.csv + data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal... | match | 22/22 points match |
| s6-inflows-by-instrument | Reinvested earnings | series n=22 | 22/22 equal | data/raw/imf/imf_bop_di_flows.csv + data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal... | match | 22/22 points match |
| s6-inflows-by-instrument | Intercompany debt | series n=22 | 22/22 equal | data/raw/imf/imf_bop_di_flows.csv + data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal... | match | 22/22 points match |
| s6-inflows-by-instrument note | BCEAO 2023 total converted | 4790.0 | 4789.996697 | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57) | match |  |
| s6-inflows-by-instrument note | IMF 2023 total | 4790.0 | 4789.996739 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 / takeaway | Debt share of inflows 2003-2014 (sum/sum) | 3.8 | 3.763152 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 / home | Debt more than half of inflows every year 2019-2024 | all > 50 | 2019:61.1, 2020:82.7, 2021:84.2, 2022... | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 / home | Debt share 2023 | 88.2 | 88.180911 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 | Debt share 2024 | 84.2 | 84.213408 | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57) | match |  |
| s6.md 6.1 | Debt 2019-2023 bn USD | 11.1 | 11.080876 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 | New equity 2019-2023 bn USD | 1.6 | 1.59275 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6-flows-by-sector note | Debt inflows 2024 USD m at WDI rate | 2794.8 | 2794.766294 | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf (annex PDF p.56-57) | match |  |
| s6 BCEAO 2024 annex (positions, PDF p.64) | Rows used: debt 7,253,516.4 / 8,948,109.8; equity 2,870,384.1 / 3,188,051.5 | found | True, True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6-debt-share-stock | Senegal | series n=22 | 22/22 equal | data/raw/imf/imf_iip_di_positions.csv + DIP + BCEAO annex | match | 22/22 points match |
| s6-debt-share-stock | Côte d'Ivoire | series n=8 | 8/8 equal | data/raw/imf/imf_iip_di_positions.csv + DIP + BCEAO annex | match | 8/8 points match |
| s6-debt-share-stock | Ghana | series n=20 | 20/20 equal | data/raw/imf/imf_iip_di_positions.csv + DIP + BCEAO annex | match | 20/20 points match |
| s6-debt-share-stock | Mali | series n=21 | 21/21 equal | data/raw/imf/imf_iip_di_positions.csv + DIP + BCEAO annex | match | 21/21 points match |
| s6.md 6.5 | SEN 2015 debt share | 11.6 | 11.564991 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 / home | SEN 2024 debt share | 73.7 | 73.730973 | BCEAO annex | match |  |
| s6.md 6.5 | CIV 2024 debt share | 43.8 | 43.77678 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 | CIV latest year | 2024 | 2024 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 | GHA 2025 debt share | 20.6 | 20.56636 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 | GHA latest year | 2025 | 2025 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 | MLI 2023 debt share | 42.3 | 42.263783 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6.md 6.5 | MLI latest year | 2023 | 2023 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6-debt-share-stock note | 2021 DIP share | 55.7 | 55.674056 | DIP | match |  |
| s6-debt-share-stock note | 2021 IIP share | 55.7 | 55.674057 | data/raw/imf/imf_iip_di_positions.csv | match |  |
| s6-debt-share-stock note / s6.md | BCEAO position total minus equity+debt (bn CFA, max of 2023/2024) | 207.3 | 207.3079 | BCEAO annex | match |  |
| s6.md 6.2 | Official 2022 total USD m | 12074.4 | 12074.412912 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 / s6-stock-by-source takeaway | GBR share of 2022 official | 19.9 | 19.918238 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 / s6-stock-by-source takeaway | AUS share of 2022 official | 17.2 | 17.188445 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 / s6-stock-by-source takeaway | FRA share of 2022 official | 15.1 | 15.058567 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 / s6-stock-by-source takeaway | NLD share of 2022 official | 9.7 | 9.69854 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 / s6-stock-by-source takeaway | TX983 share of 2022 official | 17.4 | 17.358873 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | FRA share of 2024 derived | 55.2 | 55.217605 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | MUS share of 2024 derived | 19.5 | 19.524676 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | AUS 2024 derived USD m | 0.6 | 0.6217 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | GBR 2024 derived confidential | confidential | C | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-by-source note | Confidential investors 2024: AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE | 8 listed | AUT,BEL,CHE,EST,GBR,HKG,JPN,SWE | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | UNCTAD-named hubs share of 2022 official | 15.6 | 15.570805 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-by-source | Senegal's own report, end-2022 | series n=12 | 12/12 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | labels: United Kingdom; Australia; France; Netherlands; Mauritius; China; Indonesia; United States; Morocco; Spain; Portugal; Nigeria; Algeria; Not specified, incl. confidential 12/12 points match |
| s6-stock-by-source | Partners' reports (derived), end-2024 | series n=12 | 12/12 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | labels: United Kingdom; Australia; France; Netherlands; Mauritius; China; Indonesia; United States; Morocco; Spain; Portugal; Nigeria; Algeria; Not specified, incl. confidential 12/12 points match |
| s6-stock-source-mirror GBR | Senegal's report | 2405.0 | 2405.010291 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror GBR | partner's report | confidential | C | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror AUS | Senegal's report | 2075.4 | 2075.403801 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror AUS | partner's report | confidential | C | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror FRA | Senegal's report | 1818.2 | 1818.233617 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror FRA | partner's report | 2141.5 | 2141.485483 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror FRA | ratio | 0.8 | 0.849053 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NLD | Senegal's report | 1171.0 | 1171.04176 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NLD | partner's report | 18.1 | 18.1322 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NLD | ratio | 64.6 | 64.583545 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MUS | Senegal's report | 540.6 | 540.600022 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MUS | partner's report | 1011.0 | 1011.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MUS | ratio | 0.5 | 0.534718 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CHN | Senegal's report | 183.0 | 182.989284 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CHN | partner's report | 176.8 | 176.8089 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CHN | ratio | 1.0 | 1.034955 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror IDN | Senegal's report | 144.2 | 144.15361 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror IDN | partner's report | 0.0 | 0.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror USA | Senegal's report | 142.1 | 142.071978 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror USA | partner's report | 37.0 | 37.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror USA | ratio | 3.8 | 3.839783 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CIV | Senegal's report | 108.0 | 107.995776 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CIV | partner's report | 184.5 | 184.532555 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CIV | ratio | 0.6 | 0.58524 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NGA | Senegal's report | 75.7 | 75.7108 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NGA | partner's report | 175.1 | 175.063582 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror NGA | ratio | 0.4 | 0.432476 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror ESP | Senegal's report | 33.6 | 33.552739 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror ESP | partner's report | 171.7 | 171.7226 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror ESP | ratio | 0.2 | 0.195389 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CAN | Senegal's report | not listed | None | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror CAN | partner's report | 162.5 | 162.464162 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MAR | Senegal's report | 117.2 | 117.169072 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MAR | partner's report | 154.4 | 154.3549 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror MAR | ratio | 0.8 | 0.759089 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror G001 | Senegal's report | 12074.4 | 12074.412912 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror G001 | partner's report | 4540.2 | 4540.216677 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror G001 | ratio | 2.7 | 2.659435 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-trend | United Kingdom | series n=10 | 10/10 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 10/10 points match |
| s6-stock-source-trend | Australia | series n=10 | 10/10 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 10/10 points match |
| s6-stock-source-trend | France | series n=10 | 10/10 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 10/10 points match |
| s6-stock-source-trend | Netherlands | series n=6 | 6/6 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 6/6 points match |
| s6-stock-source-trend | Mauritius | series n=6 | 6/6 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 6/6 points match |
| s6-stock-source-trend | Not specified, incl. confidential | series n=10 | 10/10 equal | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 10/10 points match |
| s6.md 6.2 | France 2011 | 546 | 546.478785 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | France 2022 | 1818 | 1818.233617 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | France share 2011 | 44.5 | 44.522093 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-trend note | Total 2011 | 1227.4 | 1227.432833 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | GBR 2019 | 769 | 769.106764 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | GBR 2022 | 2405 | 2405.010291 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | AUS 2019 | 60 | 60.049324 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | AUS 2022 | 2075 | 2075.403801 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | NLD 2022 | 1171 | 1171.04176 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | MUS 2022 | 541 | 540.600022 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | NLD and MUS not listed separately in 2019 | not listed | NLD nan, MUS nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md data note | Official reports cover 2011-2012, 2014, 2016-2022 | 2011,2012,2014,2016-2022 | 2011,2012,2014,2016,2017,2018,2019,20... | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md data note | Zeros: AUS 2011-2012, NLD 2012 | 0 | AUS 0.0, 0.0; NLD 0.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.2 | Partners' total 2022 USD m | 4540.2 | 4540.216677 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Senegal outward 2022 total USD m | 925.5 | 925.520708 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Partners' outward 2024 total USD m | 1157.9 | 1157.879815 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Outward 2022 share in SSA | 80 | 79.854882 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Outward 2022 share in WAEMU/ECOWAS | 61 | 61.248872 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Senegal's own 2022 report led by BFA, SYC, CPV | BFA, SYC, CPV | BFA,SYC,CPV | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6.md 6.6 | Partners' 2024 led by FRA, MLI, GIN | FRA, MLI, GIN | FRA,MLI,GIN | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-outward-destinations note | Of top 8 partner-reported, not in Senegal's report: FRA, NER, PRT, ZMB, MUS | FRA,NER,PRT,ZMB,MUS | FRA,NER,PRT,ZMB,MUS | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-outward-destinations note | Confidential destinations 2024 (13) | ARG,AUS,BEL,CHE,CZE,HKG,HUN,LTU,ROU,S... | ARG,AUS,BEL,CHE,CZE,HKG,HUN,LTU,ROU,S... | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-outward-destinations | Senegal's own report, end-2022 labels | Burkina Faso; Seychelles; Cabo Verde;... |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | info |  |
| s6-outward-destinations | Senegal's own report, end-2022 values | series n=14 | each value found in the DIP view | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-outward-destinations | Partners' reports (derived), end-2024 labels | Burkina Faso; Seychelles; Cabo Verde;... |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | info |  |
| s6-outward-destinations | Partners' reports (derived), end-2024 values | series n=14 | each value found in the DIP view | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-greenfield-ma-peers Senegal | greenfield projects | 134.0 | 134.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Senegal | greenfield value | 9519.0 | 9519.0239 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Senegal | greenfield % GDP | 3.6 | 3.575441 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx + WDI GDP | match |  |
| s6-greenfield-ma-peers Senegal | net M&A deals | 17.0 | 17.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Senegal | net M&A value | 596.0 | 596.19901 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Senegal | projects per deal | 7.9 | 7.882353 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | greenfield projects | 270.0 | 270.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | greenfield value | 11640.0 | 11640.47775 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | greenfield % GDP | 1.7 | 1.676728 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx + WDI GDP | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | net M&A deals | 24.0 | 24.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | net M&A value | -44.0 | -44.3598 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Côte d'Ivoire | projects per deal | 11.2 | 11.25 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Ghana | greenfield projects | 333.0 | 333.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Ghana | greenfield value | 30719.0 | 30719.39006 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Ghana | greenfield % GDP | 4.1 | 4.076197 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx + WDI GDP | match |  |
| s6-greenfield-ma-peers Ghana | net M&A deals | 13.0 | 13.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Ghana | net M&A value | -95.0 | -94.79512 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Ghana | projects per deal | 25.6 | 25.615385 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Mali | greenfield projects | 21.0 | 21.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Mali | greenfield value | 2199.0 | 2199.42003 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Mali | greenfield % GDP | 1.0 | 0.983008 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx + WDI GDP | match |  |
| s6-greenfield-ma-peers Mali | net M&A deals | 9.0 | 9.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Mali | net M&A value | -12.0 | -11.92271 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Mali | projects per deal | 2.3 | 2.333333 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | SSA economies found in tab14 | 48 | 48 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | greenfield projects | 5328.0 | 5328.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | greenfield value | 537328.0 | 537328.37455 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | net M&A deals | 806.0 | 806.0 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | net M&A value | 27466.0 | 27466.38273 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers Sub-Saharan Africa ( | projects per deal | 6.6 | 6.610422 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6 WIR | WIR tab14 rows without an UNCTADstat-name match (aggregates and others) |  | 33 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | info | Developed economies; Europe; European Union; Other Europe; North America; Other developed economies; Developing economies; Africa; North Africa; Other Africa; Central Africa; East Africa; Southern Africa; West Africa;... |
| s6-rank-table greenfield | SEN value | 3.6 | 3.575441 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-rank-table greenfield | world, our rule | 37 of 142 | 37 of 142 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-rank-table greenfield | SSA, our rule | 16 of 41 | 16 of 41 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-rank-table greenfield | world, all | 47 of 178 | 47 of 178 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-rank-table greenfield | SSA, all | 18 of 46 | 18 of 46 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma | greenfield value | series n=23 | 23/23 equal | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match | 23/23 points match |
| s6-greenfield-ma | net M&A value | series n=23 | 23/23 equal | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match | 23/23 points match |
| s6.md 6.4 | Largest greenfield year 2019 (2,112 m) | 2019, 2112 | 2019, 2112 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma note / s6.md | Net M&A positive in 5 of 23 years (2007, 2013, 2020, 2021, 2024); negative 2010, 2016 | 5: 2007,2013,2020,2021,2024; neg 2010... | 5: [2007, 2013, 2020, 2021, 2024]; ne... | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma note | Deals counted but no value: 2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025 | 8 years | 2003,2005,2008,2014,2018,2019,2022,2025 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6.md 6.4 / home | Greenfield value 2016-2025 bn | 9.5 | 9.519024 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6.md 6.4 | Net M&A value 2016-2025 bn | 0.6 | 0.596199 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6.md 6.6 | Outward greenfield projects 2016-2025 | 12 | 12.0 | data/raw/unctad_wir/wir26_tab16.xlsx | match |  |
| s6.md 6.6 | Outward greenfield value 2016-2025 USD m | 75.0 | 75.0 | data/raw/unctad_wir/wir26_tab13.xlsx | match |  |
| s6.md 6.6 | Outward net M&A deals 2016-2025 | 4 | 4.0 | data/raw/unctad_wir/wir26_tab08.xlsx | match |  |
| s6.md 6.6 | Outward net M&A value 2016-2025 USD m | 43.3 | 43.31577 | data/raw/unctad_wir/wir26_tab06.xlsx | match |  |
| s6-flows-by-sector (BCEAO text, PDF p.44) | Six sector values and the 1,694.6 total in the saved text | found | True, True, True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6-flows-by-sector (BCEAO chart 22, PDF p.45) | Fishing 94.4 and services 33.7 (chart picture, read by the checker from a render: Pêche... | 94.4 / 33.7 | 94.4 / 33.7 (visual read of scratch/r... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | Also: the eight values sum to 1,694.6 |
| s6-flows-by-sector note | Eight sectors sum (bn CFA) | 1694.6 | 1694.6 | BCEAO 2024 | match |  |
| s6.md 6.3 / s6-flows-by-sector note | Gross FDI inflows 2,012.3 bn and net FDI 1,963.1 bn (financial account table) | found | found | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6-flows-by-sector | Senegal, 2024 FDI debt inflows | series n=8 | 8/8 equal | BCEAO 2024 report | match | labels: Hydrocarbons; Telecommunications services; Mining; Industry; Construction; Energy; Fishing; Services 8/8 points match |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Hydrocarbons | 24.0 | 23.97616 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Telecoms | 20.9 | 20.937094 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Mining | 17.6 | 17.591172 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Industry | 13.1 | 13.106338 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Construction | 9.4 | 9.412251 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Energy | 7.4 | 7.41768 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Fishing | 5.6 | 5.570636 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Services | 2.0 | 1.98867 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Extractives (resource-seeking) | 41.6 | 41.567332 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Telecoms + construction + energy (market-seeking) | 37.8 | 37.767025 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Fishing + services (unassigned) | 7.6 | 7.559306 | BCEAO 2024 | match |  |
| s6.md 6.3 | Debt inflows share of gross FDI inflows | 84.2 | 84.212096 | BCEAO 2024 | match |  |
| s6.md 6.3 / notes (BCEAO 2024 text) | Boto mine link | found | True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6.md 6.3 / notes (BCEAO 2024 text) | GTA link | found | True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6.md 6.3 / notes (BCEAO 2024 text) | digital strategy link (two-column text interleaved) | found | True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6.md 6.3 / notes (BCEAO 2024 text) | Sangomar debt repayment began 2024 | found | True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6.md 6.3 / notes (BCEAO 2024 text) | BCEAO calls them net FDI flows | found | True | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match |  |
| s6-fdi-motives row | Resource-seeking (oil, gas and minerals) | 41.6 | checked above | BCEAO 2024 | info |  |
| s6-fdi-motives row | Market-seeking (horizontal FDI, selling  | 37.8 | checked above | BCEAO 2024 | info |  |
| s6-fdi-motives row | Unclear | 13.1 | checked above | BCEAO 2024 | info |  |
| s6-fdi-motives row | Not assigned to a motive | 7.6 | checked above | BCEAO 2024 | info |  |
| s6-waemu-stock-by-sector (BCEAO regional report, section 2.3.1) | Stock paragraph end-2021 | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf | match |  |
| s6-waemu-stock-by-sector (BCEAO regional report, section 2.3.1) | Stock paragraph end-2022 | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2022.pdf | match |  |
| s6-waemu-stock-by-sector (BCEAO regional report, section 2.3.1) | Stock paragraph end-2023 | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2023.pdf | match |  |
| s6-waemu-stock-by-sector (BCEAO regional report, section 2.3.1) | Stock paragraph end-2024 (repeats end-2023 word for word) | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2024.pdf | match |  |
| s6.md 6.3 / s6-waemu-stock-by-sector note | Senegal 50.2% of the bloc's gross FDI inflows 2021 | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf | match |  |
| s6.md 6.3 / s6-waemu-stock-by-sector note | Senegal 48.1% of the bloc's gross FDI inflows 2022 | found | found | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2022.pdf | match |  |
| s6-waemu-stock-by-sector | Extractive industries | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6-waemu-stock-by-sector | Financial intermediation, insurance and pensions | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6-waemu-stock-by-sector | Manufacturing | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6-waemu-stock-by-sector | Trade (commerce) | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6-waemu-stock-by-sector | Transport | series n=1 | 1/1 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 1/1 points match |
| s6-waemu-stock-by-sector | Communication | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6-waemu-stock-by-sector | Construction | series n=1 | 1/1 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 1/1 points match |
| s6-waemu-stock-by-sector | Other sectors (not named by BCEAO) | series n=3 | 3/3 equal | BCEAO regional reports 2021-2023 (section 2.3.1) | match | 3/3 points match |
| s6.md 6.5 | Intercompany debt 38.1% (end-2021) -> 49.9% (end-2023) of the WAEMU stock | 38.1 -> 49.9 | 38.1 -> 49.9 | BCEAO regional reports | match |  |
| s6 IMF REO | DataMapper files with BFD_GDP |  | imf_datamapper_BFD_GDP.json | data/raw/imf/datamapper | info |  |
| s6.md 6.1 / home / s6-inflows-usd | IMF REO 2025 net FDI % GDP (SEN) | 3.3 | 3.310865 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |  |
| s6-rank-exclusions sources | WIR 2019 annex table 1 note a lists the Caribbean financial centres | found | 58 3 663 492 2 752 573 703 348 433 (S... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions sources | WIR 2019 names Mauritius as an African hub | found | ngapore in Asia, are often gateways S... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions sources | WIR 2019 names Cyprus as a conduit | found |  $41 billion (table I.2), mostly due ... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s6-rank-exclusions sources | WIR 2026 ch. I names Ireland among conduit centres | found |  $40 billion from I.1). Year-to-year ... | data/raw/unctad_wir/wir2026_ch01_en.pdf | match |  |
| s6-rank-exclusions sources | WIR 2026 ch. I names Switzerland | found | subtracted about $40 billion from I.1... | data/raw/unctad_wir/wir2026_ch01_en.pdf | match |  |

### Section 7 (trade policy)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s7 tariff universe | Applied-average economies that are not WB economies (EU counted once as EUN) |  | COK,M892,M893,TWN | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | info | 132 rows with an applied average |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | SEN value | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | global | 95 of 132 | 95 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | SSA | 10 of 36 | 10 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | economies with SEN's exact value (world) | 15 | 15 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | economies with SEN's exact value (SSA) | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | median all | 7.7 | 7.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, all produ | median SSA | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | SEN value | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | global | 84 of 132 | 84 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | SSA | 12 of 36 | 12 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | economies with SEN's exact value (world) | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | economies with SEN's exact value (SSA) | 13 | 13 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | median all | 12.3 | 12.3 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, agricultu | median SSA | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | SEN value | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | global | 97 of 132 | 97 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | SSA | 11 of 36 | 11 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | economies with SEN's exact value (world) | 13 | 13 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | economies with SEN's exact value (SSA) | 13 | 13 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | median all | 7.0 | 7.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, simple average, non-agric | median SSA | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | SEN value | 9.2 | 9.2 | data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | global | 77 of 111 | 77 of 111 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | SSA | 11 of 30 | 11 of 30 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | economies with SEN's exact value (world) | 1 | 1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | economies with SEN's exact value (SSA) | 1 | 1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | median all | 6.6 | 6.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks MFN applied tariff, trade-weighted average, a | median SSA | 10.2 | 10.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | SEN value | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | global | 106 of 132 | 106 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | SSA | 13 of 36 | 13 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | economies with SEN's exact value (world) | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | economies with SEN's exact value (SSA) | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | median all | 10.8 | 10.8 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with an applied duty abo | median SSA | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | SEN value | 100.0 | 100.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | global | 1 of 138 | 1 of 138 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | SSA | 1 of 41 | 1 of 41 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | economies with SEN's exact value (world) | 68 | 68 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | economies with SEN's exact value (SSA) | 11 | 11 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | median all | 99.9 | 99.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks Share of subheadings with a WTO binding | median SSA | 38.9 | 38.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks | SEN applied year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks | SEN trade-weight year (imports) | 2024 | 2024.0 | data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks rank field / home | global | 95 of 132 | 95 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks rank field / home | SSA | 10 of 36 | 10 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7.md 7.1 / s7-bound-applied | SEN max applied duty | 35 | 35.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7.md 7.1 | SEN max bound | 30 | 30.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | binding coverage | 100.0 | 100.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | bound avg | 30.0 | 30.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | max bound | 30.0 | 30.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | applied avg | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | max applied | 35.0 | 35.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied SEN | applied >15% | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | binding coverage | 33.6 | 33.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | bound avg | 11.2 | 11.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | max bound | 64.0 | 64.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | applied avg | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | max applied | 35.0 | 35.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied CIV | applied >15% | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | binding coverage | 14.9 | 14.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | bound avg | 91.9 | 91.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | max bound | 99.0 | 99.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | applied avg | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | max applied | 35.0 | 35.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied GHA | applied >15% | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | binding coverage | 40.0 | 40.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | bound avg | 29.1 | 29.1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | max bound | 75.0 | 75.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | applied avg | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | max applied | 35.0 | 35.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bound-applied MLI | applied >15% | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-peers | Senegal | series n=4 | 4/4 equal | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xls... | match | 4/4 points match |
| s7-tariff-peers | Côte d'Ivoire | series n=4 | 4/4 equal | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xls... | match | 4/4 points match |
| s7-tariff-peers | Ghana | series n=4 | 4/4 equal | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xls... | match | 4/4 points match |
| s7-tariff-peers | Mali | series n=4 | 4/4 equal | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xls... | match | 4/4 points match |
| s7-tariff-peers | Sub-Saharan Africa, median (our calculation) | series n=4 | 4/4 equal | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xls... | match | 4/4 points match |
| s7.md 7.1 | CIV trade-weight import year | 2024 | 2024.0 | data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx) | match |  |
| s7.md 7.1 | GHA trade-weight import year | 2023 | 2023.0 | data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx) | match |  |
| s7.md 7.1 | MLI trade-weight import year | 2023 | 2023.0 | data/raw/wto_tariff_profiles/TradeSummary_E.zip (Summ_Trade_EN_WTP26.xlsx) | match |  |
| s7-bloc-members SEN | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members SEN | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members BEN | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members BEN | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members BFA | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members BFA | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members CPV | MFN applied average | 11.9 | 11.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members CPV | year | 2024 | 2024.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members CIV | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members CIV | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GHA | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GHA | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GIN | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GIN | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GNB | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GNB | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members LBR | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members LBR | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members MLI | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members MLI | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members NER | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members NER | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members NGA | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members NGA | year | 2024 | 2024.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members SLE | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members SLE | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GMB | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members GMB | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members TGO | MFN applied average | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-bloc-members TGO | year | 2025 | 2025.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7.md 7.1 / 7.3 | Bloc-table countries at 12.0% | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-cet-bands | Agricultural subheadings, 2025 (% of subheadings) | series n=5 | 5/5 equal | data/raw/wto_tariff_profiles/SN_e.pdf (A.1 frequency distribution: duty-free,... | match | 10-15 band = 0.0; >50 bands = [0.0, 0.0, 0.0] 5/5 points match |
| s7-cet-bands | Non-agricultural subheadings, 2025 (% of subheadings) | series n=5 | 5/5 equal | data/raw/wto_tariff_profiles/SN_e.pdf (A.1 frequency distribution: duty-free,... | match | 10-15 band = 0.0; >50 bands = [0.0, 0.0, 0.0] 5/5 points match |
| s7-cet-bands | Agricultural imports, 2024 (% of import value) | series n=5 | 5/5 equal | data/raw/wto_tariff_profiles/SN_e.pdf (A.1 frequency distribution: duty-free,... | match | 10-15 band = 0.0; >50 bands = [0.0, 0.0, 0.0] 5/5 points match |
| s7-cet-bands | Non-agricultural imports, 2024 (% of import value) | series n=5 | 5/5 equal | data/raw/wto_tariff_profiles/SN_e.pdf (A.1 frequency distribution: duty-free,... | match | 10-15 band = 0.0; >50 bands = [0.0, 0.0, 0.0] 5/5 points match |
| s7.md 7.1 | Agricultural share of subheadings in 20% band | 43.8 | 43.8 | SN_e.pdf | match |  |
| s7.md 7.1 / s7-bound-applied | Ag subheadings in 35% band (above 30% binding) | 10.8 | 10.8 | SN_e.pdf | match |  |
| s7.md 7.1 / s7-bound-applied | Non-ag subheadings in 35% band | 0.5 | 0.5 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | exports US$ m | 302.0 | 302.0 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | MFN weighted | 14.9 | 14.9 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | pref margin | 14.8 | 14.8 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | duty after | 0.1 | 0.1 | SN_e.pdf | match |  |
| s7-market-access China Agricultural | duty-free value % | 99.6 | 99.6 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | exports US$ m | 129.0 | 129.0 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | MFN weighted | 5.8 | 5.8 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | pref margin | 5.1 | 5.1 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | duty after | 0.7 | 0.7 | SN_e.pdf | match |  |
| s7-market-access India Agricultural | duty-free value % | 80.5 | 80.5 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | exports US$ m | 108.0 | 108.0 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | MFN weighted | 8.9 | 8.9 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | pref margin | 8.9 | 8.9 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access European Union Agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | year | 2023 | 2023 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | exports US$ m | 81.0 | 81.0 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | MFN weighted | 5.0 | 5.0 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | pref margin | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | duty after | 5.0 | 5.0 | SN_e.pdf | match |  |
| s7-market-access Viet Nam Agricultural | duty-free value % | 0.6 | 0.6 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | year | 2023 | 2023 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | exports US$ m | 77.0 | 77.0 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | MFN weighted | 26.8 | 26.8 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | pref margin | 26.8 | 26.8 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Mali Agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | year | 2023 | 2023 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | exports US$ m | 1315.0 | 1315.0 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | MFN weighted | 12.4 | 12.4 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | pref margin | 12.4 | 12.4 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Mali Non-agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | exports US$ m | 786.0 | 786.0 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | MFN weighted | 0.3 | 0.3 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | pref margin | 0.3 | 0.3 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access China Non-agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | exports US$ m | 648.0 | 648.0 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | MFN weighted | 3.7 | 3.7 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | pref margin | 3.7 | 3.7 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access European Union Non-agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | exports US$ m | 610.0 | 610.0 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | MFN weighted | 4.5 | 4.5 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | pref margin | 4.4 | 4.4 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | duty after | 0.1 | 0.1 | SN_e.pdf | match |  |
| s7-market-access India Non-agricultural | duty-free value % | 97.5 | 97.5 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | year | 2024 | 2024 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | exports US$ m | 556.0 | 556.0 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | MFN weighted | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | pref margin | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | duty after | 0.0 | 0.0 | SN_e.pdf | match |  |
| s7-market-access Switzerland Non-agricultural | duty-free value % | 100.0 | 100.0 | SN_e.pdf | match |  |
| s7-market-access total | exports | 4612.0 | 4612.0 | SN_e.pdf | match |  |
| s7-market-access total / s7.md | MFN weighted (export-weighted) | 6.6 | 6.583304 | SN_e.pdf | match |  |
| s7-market-access total | pref margin | 6.5 | 6.456136 | SN_e.pdf | match |  |
| s7-market-access total / s7.md | duty after | 0.1 | 0.127168 | SN_e.pdf | match |  |
| s7-market-access total / s7.md | duty-free value % | 97.4 | 97.351973 | SN_e.pdf | match |  |
| s7-ntm-chapters | Rows found in WITS data availability page (SEN 2012, CIV 2012, GHA 2014) | 3 | 3 | data/raw/wits_ntm/wits_ntm_dataavailability.html | match |  |
| s7-ntm-chapters | Senegal (2012) | series n=7 | 7/7 equal | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7/7 points match |
| s7-ntm-chapters | Côte d'Ivoire (2012) | series n=7 | 7/7 equal | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7/7 points match |
| s7-ntm-chapters | Ghana (2014) | series n=7 | 7/7 equal | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7/7 points match |
| s7.md 7.4 | SEN records total | 2575 | 2575 | WITS | match |  |
| s7.md 7.4 | SPS share % | 50 | 49.941748 | WITS | match |  |
| s7.md 7.4 | TBT share % | 4 | 4.0 | WITS | match |  |
| s7.md 7.4 | E records | 21 | 21 | WITS | match |  |
| s7.md 7.4 | E share % | 0.8 | 0.815534 | WITS | match |  |
| s7.md 7.4 | C records | 729 | 729 | WITS | match |  |
| s7.md 7.4 | P records | 427 | 427 | WITS | match |  |
| s7.md 7.4 | No Mali row in the WITS inventory | none | absent | WITS | match |  |
| s7-ntm-coverage | Senegal (2012) | series n=4 | 4/4 equal | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 4/4 points match |
| s7-ntm-coverage | Côte d'Ivoire (2012) | series n=4 | 4/4 equal | data/raw/wits_ntm/wits_ntm_summary_CIV.html | match | 4/4 points match |
| s7-ntm-coverage | Ghana (2014) | series n=4 | 4/4 equal | data/raw/wits_ntm/wits_ntm_summary_GHA.html | match | 4/4 points match |
| s7-ntm-sectors | Share of import value covered (2012) | series n=15 | 15/15 equal | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 15/15 points match |
| s7-ntm-sectors | Share of products covered (2012) | series n=15 | 15/15 equal | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 15/15 points match |
| s7.md 7.4 | WITS has no NTM data for Mali (summary page) | no data | no coverage sentence | data/raw/wits_ntm/wits_ntm_summary_MLI.html | match |  |
| s7.md 7.5 / s7-bits-table | BITs signed | 29 | 29 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | BITs in force | 21 | 21 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Distinct partners | 28 | 28 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Morocco treaties | 2 | 2 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table CAN 27 November 2014 | in force since | 5 August 2016 | 5 August 2016 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table CAN 27 November 2014 | years signature to force | 1.7 | 1.689254 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table CAN 27 November 2014 | WB region | North America | North America | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table TUR 15 June 2010 | in force since | 17 July 2012 | 17 July 2012 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TUR 15 June 2010 | years signature to force | 2.1 | 2.08898 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TUR 15 June 2010 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table IND 3 July 2008 | in force since | 17 October 2009 | 17 October 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table IND 3 July 2008 | years signature to force | 1.3 | 1.289528 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table IND 3 July 2008 | WB region | South Asia | South Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ESP 22 November 2007 | in force since | 4 February 2011 | 4 February 2011 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ESP 22 November 2007 | years signature to force | 3.2 | 3.203285 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ESP 22 November 2007 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table FRA 26 July 2007 | in force since | 30 May 2010 | 30 May 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table FRA 26 July 2007 | years signature to force | 2.8 | 2.844627 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table FRA 26 July 2007 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table MUS 14 March 2002 | in force since | 14 October 2009 | 14 October 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MUS 14 March 2002 | years signature to force | 7.6 | 7.586585 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MUS 14 March 2002 | WB region | Sub-Saharan Africa | Sub-Saharan Africa | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ITA 13 October 2000 | in force since | 16 December 2008 | 16 December 2008 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ITA 13 October 2000 | years signature to force | 8.2 | 8.175222 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ITA 13 October 2000 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table MYS 10 February 1999 | in force since | 24 October 2008 | 24 October 2008 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MYS 10 February 1999 | years signature to force | 9.7 | 9.702943 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MYS 10 February 1999 | WB region | East Asia & Pacific | East Asia & Pacific | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ZAF 19 June 1998 | in force since | 29 December 2010 | 29 December 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ZAF 19 June 1998 | years signature to force | 12.5 | 12.528405 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ZAF 19 June 1998 | WB region | Sub-Saharan Africa | Sub-Saharan Africa | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table QAT 10 June 1998 | in force since | 9 January 2009 | 9 January 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table QAT 10 June 1998 | years signature to force | 10.6 | 10.584531 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table QAT 10 June 1998 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table TWN 24 October 1997 | in force since | 17 May 1999 | 17 May 1999 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TWN 24 October 1997 | years signature to force | 1.6 | 1.560575 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TWN 24 October 1997 | WB region | No World Bank region | No World Bank region | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ARG 6 April 1993 | in force since | 1 February 2010 | 1 February 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ARG 6 April 1993 | years signature to force | 16.8 | 16.824093 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ARG 6 April 1993 | WB region | Latin America & Caribbean | Latin America & Caribbean | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table KOR 12 July 1984 | in force since | 2 September 1985 | 2 September 1985 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table KOR 12 July 1984 | years signature to force | 1.1 | 1.141684 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table KOR 12 July 1984 | WB region | East Asia & Pacific | East Asia & Pacific | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table TUN 17 May 1984 | in force since | 7 May 1985 | 7 May 1985 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TUN 17 May 1984 | years signature to force | 1.0 | 0.971937 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table TUN 17 May 1984 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table USA 6 December 1983 | in force since | 25 October 1990 | 25 October 1990 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table USA 6 December 1983 | years signature to force | 6.9 | 6.885695 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table USA 6 December 1983 | WB region | North America | North America | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ROU 19 June 1980 | in force since | 20 May 1984 | 20 May 1984 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ROU 19 June 1980 | years signature to force | 3.9 | 3.917864 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ROU 19 June 1980 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table GBR 7 May 1980 | in force since | 9 February 1984 | 9 February 1984 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table GBR 7 May 1980 | years signature to force | 3.8 | 3.759069 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table GBR 7 May 1980 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table NLD 3 August 1979 | in force since | 5 May 1981 | 5 May 1981 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table NLD 3 August 1979 | years signature to force | 1.8 | 1.754962 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table NLD 3 August 1979 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table SWE 24 February 1967 | in force since | 23 February 1968 | 23 February 1968 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table SWE 24 February 1967 | years signature to force | 1.0 | 0.996578 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table SWE 24 February 1967 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table DEU 24 January 1964 | in force since | 16 January 1966 | 16 January 1966 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table DEU 24 January 1964 | years signature to force | 2.0 | 1.979466 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table DEU 24 January 1964 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table CHE 16 August 1962 | in force since | 13 August 1964 | 13 August 1964 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table CHE 16 August 1962 | years signature to force | 2.0 | 1.993155 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table CHE 16 August 1962 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table ARE 22 October 2015 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table ARE 22 October 2015 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table PRT 25 January 2011 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table PRT 25 January 2011 | WB region | Europe & Central Asia | Europe & Central Asia | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table KWT 25 July 2009 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table KWT 25 July 2009 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table MAR 15 November 2006 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MAR 15 November 2006 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table MLI 12 April 2005 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MLI 12 April 2005 | WB region | Sub-Saharan Africa | Sub-Saharan Africa | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table MAR 18 February 2001 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table MAR 18 February 2001 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table EGY 5 March 1998 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table EGY 5 March 1998 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table SYR 14 November 1975 | in force since | Not in force | Not in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-table SYR 14 November 1975 | WB region | Middle East, North Africa, Afghanista... | Middle East, North Africa, Afghanista... | data/raw/wdi/country_metadata.json | match |  |
| s7-bits-table | Rows matched to the IIA CSV | 29 | 29 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | In force with Europe & Central Asia | 10 | 10 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | In force signed 1997 or earlier | 11 | 11 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Busiest signing decade 2000s with 9 of 29 | 2000s, 9 | 2000s, 9 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Last signature year (none since 2015) | 2015 | 2015 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Last into force: Canada 2016 | Canada 2016 | Canada 2016 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Median years signature to force (in force) | 2.8 | 2.844627 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | All in-force dates 2016 or earlier (latest year) | 2016 | 2016 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-timeline | signed cumulative | series n=65 | 65/65 equal | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 65/65 points match |
| s7-bits-timeline | in force cumulative | series n=65 | 65/65 equal | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 65/65 points match |
| s7 IIA | TIPs CSV columns |  | Short title,Type,Status,Parties,Date ... | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | info |  |
| s7.md 7.5 / s7-investment-provisions | Other treaties with investment provisions | 15 | 15 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |  |
| s7.md 7.5 | of which in force | 10 | 10 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |  |
| s7-investment-provisions | Treaty rows equal the TIPs list | 15 | 15 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |  |
| s7.md 7.5 | BITs in force with AfCFTA parties: Mauritius, South Africa, Tunisia | MUS, ZAF, TUN | MUS,TUN,ZAF | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | African BIT partners in force = MUS, ZAF, TUN (EGY, MAR, MLI are signed only) |
| s7-bits-fdi-sources | Top 10 investors (official 2022) | GBR,AUS,FRA,NLD,MUS,CHN,IDN,USA,IND,MAR | GBR,AUS,FRA,NLD,MUS,CHN,IDN,USA,IND,MAR | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s7-bits-fdi-sources GBR | stock US$ m | 2405.0 | 2405.010291 | DIP | match |  |
| s7-bits-fdi-sources GBR | share % | 19.9 | 19.918238 | DIP | match |  |
| s7-bits-fdi-sources GBR | BIT status | In force since 1984 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources AUS | stock US$ m | 2075.0 | 2075.403801 | DIP | match |  |
| s7-bits-fdi-sources AUS | share % | 17.2 | 17.188445 | DIP | match |  |
| s7-bits-fdi-sources AUS | BIT status | No BIT | no BIT in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources FRA | stock US$ m | 1818.0 | 1818.233617 | DIP | match |  |
| s7-bits-fdi-sources FRA | share % | 15.1 | 15.058567 | DIP | match |  |
| s7-bits-fdi-sources FRA | BIT status | In force since 2010 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources NLD | stock US$ m | 1171.0 | 1171.04176 | DIP | match |  |
| s7-bits-fdi-sources NLD | share % | 9.7 | 9.69854 | DIP | match |  |
| s7-bits-fdi-sources NLD | BIT status | In force since 1981 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources MUS | stock US$ m | 541.0 | 540.600022 | DIP | match |  |
| s7-bits-fdi-sources MUS | share % | 4.5 | 4.477237 | DIP | match |  |
| s7-bits-fdi-sources MUS | BIT status | In force since 2009 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources CHN | stock US$ m | 183.0 | 182.989284 | DIP | match |  |
| s7-bits-fdi-sources CHN | share % | 1.5 | 1.515513 | DIP | match |  |
| s7-bits-fdi-sources CHN | BIT status | No BIT | no BIT in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources IDN | stock US$ m | 144.0 | 144.15361 | DIP | match |  |
| s7-bits-fdi-sources IDN | share % | 1.2 | 1.193877 | DIP | match |  |
| s7-bits-fdi-sources IDN | BIT status | No BIT | no BIT in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources USA | stock US$ m | 142.0 | 142.071978 | DIP | match |  |
| s7-bits-fdi-sources USA | share % | 1.2 | 1.176637 | DIP | match |  |
| s7-bits-fdi-sources USA | BIT status | In force since 1990 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources IND | stock US$ m | 138.0 | 138.363852 | DIP | match |  |
| s7-bits-fdi-sources IND | share % | 1.1 | 1.145926 | DIP | match |  |
| s7-bits-fdi-sources IND | BIT status | In force since 2009 | in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-fdi-sources MAR | stock US$ m | 117.0 | 117.169072 | DIP | match |  |
| s7-bits-fdi-sources MAR | share % | 1.0 | 0.970391 | DIP | match |  |
| s7-bits-fdi-sources MAR | BIT status | Signed in 2001 and 2006, not in force | no BIT in force | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Top-10 investors with a BIT in force | 6 | 6 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7.md 7.5 | Their share of the stock % | 51 | 51.475145 | DIP | match |  |
| s7.md 7.5 | Australia share % | 17 | 17.188445 | DIP | match |  |
| s7.md 7.5 | No named source % | 17 | 17.358873 | DIP | match |  |
| s7 DESTA | list columns |  | number,base_treaty,name,entry_type,co... | data/raw/desta/desta_list_of_treaties_02_03.csv | info |  |
| s7 DESTA | indices columns |  | number,base_treaty,name,year,entry_ty... | data/raw/desta/desta_indices_version_02_03.csv | info |  |
| s7-agreements DESTA | treaty matching /West African Economic and Monetary Union/WAEMU/UEMOA/ |  | West African Economic and Monetary Un... | data/raw/desta/desta_list_of_treaties_02_03.csv | info |  |
| s7-agreements DESTA | treaty matching /ECOWAS.*(revised/1993)/Revised.*ECOWAS/ |  |  | data/raw/desta/desta_list_of_treaties_02_03.csv | info |  |
| s7-agreements / s7.md 7.2 | DESTA depth index WAEMU | 3 | 3.0 | data/raw/desta/desta_indices_version_02_03.csv | match | West African Economic and Monetary Union; flags fta 1 std 1 inv 0 serv 0 proc 0 comp 1 ipr 0 |
| s7-agreements / s7.md 7.2 | DESTA depth index ECOWAS revised | 2 | 2.0 | data/raw/desta/desta_indices_version_02_03.csv | match | Economic Community Of West African States (ECOWAS); flags fta 1 std 1 inv 0 serv 0 proc 0 comp 0 ipr 0 |
| s7-agreements / s7.md 7.2 | AfCFTA has no official DESTA depth index (site's 5 is derived) | not in indices | 0 rows | data/raw/desta/desta_indices_version_02_03.csv | match | derived score not re-computed |
| s7-agreements / s7.md 7.2 | WAEMU signed 10 Jan 1994, CU in force 1 Jan 2000 | found | found | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match |  |
| s7-agreements / s7.md 7.2 | ECOWAS signed 24 Jul 1993, in force 23 Aug 1995 | found | found | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match |  |
| s7-agreements / s7.md 7.2 | AfCFTA signed 21 Mar 2018, in force 30 May 2019 | found | found | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match |  |
| s7.md 7.1 | WTO member since 1 January 1995, GATT since 27 September 1963 | doc fact | e wto membership senegal MEMBER INFOR... | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | text search in saved raw file |
| s7.md 7.1 / s7-agreements | Senegal on the WTO LDC list | doc fact | a Guinea Guinea Bissau Haiti Lao Peop... | data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html | match | text search in saved raw file |
| s7.md 7.1 / s7-bound-applied | 2017 review: 115 tariff lines applied above the binding | doc fact | ://www.ansd.sn. WT/TPR/S/362 • Senega... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.4 / s7-restrictions | Onion freeze January-August, potato January-June | doc fact | f. value, plus the duties and taxes p... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.4 | Poultry ban since 2005 | doc fact | st a higher rate (25.7% in 2013). The... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.4 | No import licensing regime notified (para 3.26) | doc fact | xes .................................... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.7 | Groundnut export duty CFAF 15 / 40 per kg (January 2017, para 3.38) | doc fact |  lack of network coverage in some are... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.7 | Scrap metal export ban May 2013 | doc fact | on the export of some products pursua... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.7 | Mining Code: free 10% state stake, up to 25% more (para 4.31) | doc fact |  also required for the opening and ex... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | Diass: CFAF 100 million, 150 jobs, 60% exports | doc fact | operty taxes. 2.35. In May 2017, a ne... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | Tax exemptions CFAF 122.1 bn (2012), 64.0 bn (2013), 4.8%, Mining Code 41.0 | doc fact | ons. Table 3.3 Exemptions from duties... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | ... 64.0 bn and 4.8% of fiscal revenue | doc fact | able 3.3 Exemptions from duties and t... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | ... Mining Code 41.0 bn | doc fact | s, 2009-2013 (CFAF billion, unless ot... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | EFE: 15% vs 30% corporate tax, 80% export requirement | doc fact | e duties and taxes provided that they... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.6 | 'the main tools for promoting exports in Senegal' (para 3.42) | doc fact | loans on favourable terms (for compan... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.5 | 2017 review: 28 BITs signed, 16 in force | doc fact | ng below the monetary poverty line re... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.7 | Fisheries Code 2015: monofilament nets banned | doc fact | the obligation of local landing. 4.27... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match | text search in saved raw file |
| s7.md 7.3 | WAEMU rule of origin 30% value added or 4-digit heading change (2017 review) | doc fact |  of harmonization at the community le... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | text search in saved raw file |
| s7.md data note | WTO 2017 review dates the WAEMU Treaty 11 January 1994 | doc fact | omponent, the West African Economic a... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | text search in saved raw file |
| s7.md 7.2 | Cotonou one-way preferences ended 31 December 2007 | doc fact | oducts and most processed agricultura... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | text search in saved raw file |
| s7.md 7.2 | West Africa EPA initialled 30 June 2014 (WTO TPR government report G/362, para 6.16) | doc fact | . Negotiations are still under way wi... | data/raw/wto/t17_wto_tpr_WT-TPR-G-362_govt_report_waemu_2017_g362_e.pdf | match | text search in saved raw file |
| s7.md 7.3 | ECOWAS single currency first targeted for 2020 | doc fact | supplementary measure of national app... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | text search in saved raw file |
| s7.md 7.3 | ECOWAS CET applied since 1 January 2015 | doc fact | al tariff (CET) replaced that of WAEM... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | text search in saved raw file |
| s7.md 7.2 | AGOA beneficiary in WTO preference database | doc fact | -2015 31-Dec-2020 85 326 764 Korea, R... | data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html | match | text search in saved raw file |
| s7.md 7.2 | WTO record of AGOA from 18 May 2000 | doc fact | s - United Kingdom (31.12.2020 to 18.... | data/raw/wto/t17_wto_ptadb_all_pta_list_2026-11-07.html | match | text search in saved raw file |
| s7.md 7.7 | WIR 2026: 7 LDCs facing new ISDS cases in 2025 | doc fact |  China accounted 26 Chapter I Interna... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | text search in saved raw file |
| s7.md 7.7 | WIR 2026: phosphate royalty 5% raw, 1.5% acid | doc fact | hat varies by mineral and by the degr... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | text search in saved raw file |
| s7.md 7.6 | WIR 2026: Strategic Investment Regime, Socially Responsible Investment | doc fact |  import substitution, and links appro... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | text search in saved raw file |
| s7.md 7.7 | WIR 2019: petroleum code January 2019, national interests and local content | doc fact | established a framework for FDI scree... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | text search in saved raw file |
| s7.md 7.6 | WIR 2019: Senegal among early African export zone countries (1970s) | doc fact | gal 6 Togo $0.3 .. 6 Congo, D R e e m... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | text search in saved raw file |
| s7.md 7.7 | BCEAO 2024: Q4 2024 groundnut seed export restrictions shifted sales toward crude oil (... | doc fact | e la filière horticole, constituée ma... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s7.md 7.3 (pending clearance) | ECOWAS 19 July 2026: Senegal's president chairs ECOWAS | doc fact | ISIONS OF THE 69TH ECOWAS SUMMIT OF H... | data/raw/ecowas/2026-07-19_key_decisions_69th_summit.txt | match | text search in saved raw file |
| s7.md 7.7 (pending clearance) | ECOWAS statement: goods from the 3 keep ECOWAS free-trade treatment | doc fact | tity cards bearing ECOWAS logo held b... | data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGE... | match | text search in saved raw file |
| s7.md 7.6 (pending clearance) | Law 2017-07: 3% tax on domestic turnover | doc fact | cas où une entreprise exonérée réalis... | data/raw/sez_official/faolex_sen165641.pdf | match | text search in saved raw file |
| s7.md 7.2 (pending clearance) | AfCFTA Secretariat status of tariff offers (Senegal) | doc fact | ho Libéria Madagascar Malawi Mali Mau... | data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt | match | text search in saved raw file |
| s7.md 7.6 / s7-sez-regime | Hydrocarbons + mining + construction + energy share of 2024 debt inflows | 58.4 | 58.397262 | BCEAO 2024 (see s6) | match |  |
| s7-agreements / s7.md 7.2 | AfCFTA DESTA depth score 5 (site's own calculation) | 5 |  | data/raw/desta/desta_version_02_03.csv (content coding) + explanatory_notes_i... | not re-derived | The site labels it derived, not official. DESTA's indices file has no AfCFTA row (checked). The 0-7 count from DESTA's content coding was not recomputed. |

### Gravity

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| gravity-coefficients / gravity.md | Partner-years (PPML sample) | 4362 | 4362 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Partners (PPML) | 201 | 201 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Zero partner-years | 907 | 907 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Zero share % | 20.8 | 20.793214 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients | Positive partner-years (OLS) | 3455 | 3455 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients | Partners (OLS) | 193 | 193 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data | Dropped partners' share of exports % | 0.19 | 0.188414 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data | Partners with any trade (exports or imports) lacking capital coordinates | 14 | 14 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | ANT,COK,CUW,FLK,GIB,IOT,MYT,NIU,PSE,S19,SCG,SHN,SPM,TKL; 25 BACI importer codes lack coordinates in all |
| gravity.md data | Their share of Senegal's trade (exports + imports) % | 0.15 | 0.149187 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | share of exports only: 0.163% |
| gravity.md data | HKG, ISR, MAC have coordinates but blank capital names in WB metadata | yes | {'HKG': ('', True), 'ISR': ('', True)... | data/raw/wdi/country_metadata.json | match |  |
| gravity-coefficients lgdp | OLS size-distance coef | 0.77 | 0.7716 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients lgdp | OLS size-distance SE (clustered) | 0.07 | 0.073289 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients lgdp | OLS full coef | 0.82 | 0.822173 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients lgdp | OLS full SE (clustered) | 0.07 | 0.070264 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients lgdp | PPML full coef | 0.72 | 0.716053 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients lgdp | PPML full SE (clustered) | 0.08 | 0.075676 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | OLS size-distance coef | -2.37 | -2.374306 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | OLS size-distance SE (clustered) | 0.21 | 0.209056 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | OLS full coef | -1.17 | -1.16595 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | OLS full SE (clustered) | 0.34 | 0.344942 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | PPML full coef | -0.61 | -0.611391 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients ldist | PPML full SE (clustered) | 0.32 | 0.323939 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients border | OLS full coef | 2.25 | 2.247871 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients border | OLS full SE (clustered) | 0.73 | 0.726991 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients border | PPML full coef | 2.48 | 2.47806 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients border | PPML full SE (clustered) | 0.43 | 0.43353 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients fra | OLS full coef | 2.3 | 2.302842 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients fra | OLS full SE (HC1) | 0.14 | 0.136052 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients fra | PPML full coef | 0.41 | 0.411864 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients fra | PPML full SE (HC1) | 0.14 | 0.142537 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients eco | OLS full coef | 2.62 | 2.618254 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients eco | OLS full SE (clustered) | 0.7 | 0.702257 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients eco | PPML full coef | 0.72 | 0.716694 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients eco | PPML full SE (clustered) | 0.48 | 0.479949 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients wae | OLS full coef | 1.6 | 1.596671 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients wae | OLS full SE (clustered) | 0.39 | 0.392875 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients wae | PPML full coef | 1.61 | 1.608412 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients wae | PPML full SE (clustered) | 0.32 | 0.317038 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients | R2 OLS size-distance | 0.39 | 0.390191 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients | R2 OLS full | 0.45 | 0.449374 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients | PPML corr(fitted, actual)^2 | 0.61 | 0.60837 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | PPML distance p-value (0.06) | 0.06 | 0.059111 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | PPML ECOWAS p-value (0.14) | 0.14 | 0.135366 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | GDP 10% effect % | 8.2 | 8.151346 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | distance 10% effect % | -10.5 | -10.517478 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | doubling distance cut % (OLS) | -55 | -55.432917 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | doubling distance cut % (PPML) | -35 | -34.543468 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | border times (OLS) | 9.5 | 9.46756 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | border times (PPML) | 11.9 | 11.918118 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | France times (OLS) | 10.0 | 10.002574 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | France times (PPML) | 1.5 | 1.509629 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS times (OLS) | 13.7 | 13.711756 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS times (PPML) | 2.0 | 2.047653 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | WAEMU times (OLS) | 4.9 | 4.936569 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | WAEMU times (PPML) | 5.0 | 4.994872 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS+WAEMU times (OLS) | 68 | 67.689033 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS+WAEMU times (PPML) | 10 | 10.227764 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data note | unrounded GDP coefficient 0.8222 | 0.8222 | 0.822173 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data note | unrounded distance coefficient -1.1659 | -1.1659 | -1.16595 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-coefficients note | ECOWAS + WAEMU together 67.7 | 67.7 | 67.689033 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-distance-elasticity-by-year | size and distance only | series n=22 | 22/22 equal | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | 22/22 points match |
| gravity-distance-elasticity-by-year | full model | series n=22 | 22/22 equal | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | 22/22 points match |
| gravity-distance-elasticity-by-year | 95% band, lower | series n=22 | HC1 band equal; classical band differs | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-distance-elasticity-by-year | 95% band, upper | series n=22 | HC1 band equal; classical band differs | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Yearly range -2.85 (2015) to -1.86 (2008) | -2.85 (2015) / -1.86 (2008) | -2.85 (2015) / -1.86 (2008) | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Yearly average size-distance | -2.41 | -2.405001 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Yearly average full | -1.23 | -1.225443 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Pooled size-distance vs Feyrer -0.46 (ratio) | 5.2 | 5.161534 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | Feyrer -0.46 is a class-slide number |
| gravity.md | Full OLS vs Feyrer (ratio) | 2.5 | 2.534673 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-predicted-vs-observed | Partners 2024 | 157 | 157 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 R2 (corr^2 log obs vs log pred) | 0.45 | 0.454851 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | 1-SSR/SST = 0.442 |
| gravity.md | Partners >10x above prediction 2024 | 34 | 34 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Partners >10x below prediction 2024 | 30 | 30 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-predicted-vs-observed | Points (predicted x, observed y, US$ m) found among our 2024 fits | series n=157 | 157/157 found | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 CHN observed / predicted | 64.0 | 63.986334 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 IND observed / predicted | 119.0 | 118.968118 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 MLI observed / predicted | 1.6 | 1.639708 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / gravity-distance-scatter | Distance-only R2 2024 | 0.11 | 0.109029 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-distance-scatter | Fitted slope | -1.81 | -1.811837 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | Five nearest partners: GMB, GNB, MRT, CPV, GIN | GMB,GNB,MRT,CPV,GIN | GMB,GNB,MRT,CPV,GIN | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-distance-scatter | Points (distance km, exports US$ m) equal our 2024 sample | 157 points | 157/157 of ours found | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS share of export-market GDP 2024 % | 0.5 | 0.52672 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS share of exports 2024 % | 33 | 33.418336 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-partner-residuals | size-distance ratio (sum obs / sum pred, 2020-2024) | series n=20 | 20/20 equal | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | 20/20 points match |
| gravity-partner-residuals | full model ratio | series n=20 | 20/20 equal | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match | 20/20 points match |
| gravity.md | AUS size-distance ratio 2020-2024 | 403 | 402.8853 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | IND size-distance ratio 2020-2024 | 185 | 184.792671 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | ARE size-distance ratio 2020-2024 | 93 | 93.328595 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | CHE size-distance ratio 2020-2024 | 68 | 67.505517 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | MLI size-distance ratio 2020-2024 | 86 | 85.987981 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | CIV size-distance ratio 2020-2024 | 17.6 | 17.577243 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | BFA size-distance ratio 2020-2024 | 14.3 | 14.34522 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | MLI full-model ratio 2020-2024 | 1.5 | 1.476357 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | CIV full-model ratio 2020-2024 | 1.5 | 1.455332 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | BFA full-model ratio 2020-2024 | 1.3 | 1.323739 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | AUS main product share 2020-2024 % | 98 | 98.199901 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | IND main product share 2020-2024 % | 76 | 76.407534 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | ARE main product share 2020-2024 % | 96 | 96.113197 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | CHE main product share 2020-2024 % | 95 | 94.695224 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 CHN main product share % | 57 | 56.77426 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md | 2024 IND main product share % | 67 | 67.1967 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data | Crude exports 2024 US$ m | 919 | 918.61137 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md data | Max crude 2003-2023 US$ m | 34 | 33.581484 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / gravity charts (class benchmark) | Ramondo world-sample distance elasticity 2000 (slide 8) | -1.12 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| gravity.md / gravity charts (class benchmark) | Ramondo world-sample distance elasticity 2024 (slide 8) | -1.46 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| gravity.md / gravity charts (class benchmark) | Ramondo GDP elasticities (slide 8) | 0.98 / 1.00 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| gravity.md / gravity charts (class benchmark) | Ramondo world-sample R2 2000 / 2024 (slide 8) | 0.77 / 0.63 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| gravity.md / gravity charts (class benchmark) | Feyrer Suez sea-distance estimate (slide 27) | -0.46 |  | class slides (not a data/raw file) | not re-derived | Lecture number, not data. Cayden can confirm against the slide. |
| gravity-peer-distance-elasticity SEN | distance elasticity | -2.374 | -2.374306 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity SEN | CI low (clustered) | -2.784 | -2.784049 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity SEN | CI high (clustered) | -1.965 | -1.964563 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity CIV | distance elasticity | -2.647 | -2.646539 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity CIV | CI low (clustered) | -3.116 | -3.115837 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity CIV | CI high (clustered) | -2.177 | -2.177241 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity GHA | distance elasticity | -2.321 | -2.320679 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity GHA | CI low (clustered) | -2.692 | -2.69218 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity GHA | CI high (clustered) | -1.949 | -1.949178 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity MLI | distance elasticity | -1.562 | -1.562299 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity MLI | CI low (clustered) | -2.18 | -2.179758 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity-peer-distance-elasticity MLI | CI high (clustered) | -0.945 | -0.94484 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |

### Section 9 (case study)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s9 ranks PCPIPCH 2025 / s9.md / home | SEN value | 1.4 | 1.4 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2025 / home | world | 46 of 194 | 46 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2025 | SSA | 11 of 47 | 11 of 47 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2024 / s9.md / home | SEN value | 0.8 | 0.8 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2024 / home | world | 16 of 194 | 16 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2024 | SSA | 2 of 47 | 2 of 47 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks NGDP_RPCH 2025 / s9.md / home | SEN value | 6.7 | 6.7 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9 ranks NGDP_RPCH 2025 / home | world | 21 of 194 | 21 of 194 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9 ranks NGDP_RPCH 2025 | SSA | 8 of 47 | 8 of 47 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9 ranks GGXWDG_NGDP 2025 / s9.md / home | SEN value | 127.7 | 127.7 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2025 / home | world | 182 of 191 | 182 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2025 | SSA | 45 of 46 | 45 of 46 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2023 / s9.md / home | SEN value | 120.6 | 120.6 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2023 / home | world | 180 of 191 | 180 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2023 | SSA | 43 of 46 | 43 of 46 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks BCA_NGDPD 2025 / s9.md / home | SEN value | -1.2 | -1.2 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2025 / home | world | 95 of 193 | 95 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2025 | SSA | 15 of 47 | 15 of 47 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2023 / s9.md / home | SEN value | -19.8 | -19.8 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2023 / home | world | 184 of 193 | 184 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2023 | SSA | 46 of 47 | 46 of 47 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks non-oil growth 2025 | SSA (Africa file) | 34 of 43 | 34 of 43 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |  |
| s9 ranks REER change 2022-2025 | SSA (1 = smallest rise) | 25 of 42 | 25 of 42 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |  |
| s9.md / home | REER change 2022-2025 % | 8.2 | 8.217333 | data/raw/imf/datamapper/ | match |  |
| s9.md | REER 2025 | 101.1 | 101.090511 | data/raw/imf/datamapper/ | match |  |
| s9.md | NEER change 2022-2025 % | 13.3 | 13.301234 | data/raw/imf/datamapper/ | match |  |
| s9-current-account | Current account (IMF WEO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16/16 points match |
| s9-current-account | Trade balance, goods and services (IMF Africa REO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_BT_GDP.json | match | 16/16 points match |
| s9-current-account | Côte d'Ivoire current account (IMF WEO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16/16 points match |
| s9-current-account | Ghana current account (IMF WEO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16/16 points match |
| s9-current-account | Mali current account (IMF WEO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16/16 points match |
| s9-debt | Senegal (IMF WEO, general government) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16/16 points match |
| s9-debt | Côte d'Ivoire | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16/16 points match |
| s9-debt | Ghana | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16/16 points match |
| s9-debt | Mali | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16/16 points match |
| s9-fiscal-balance | Revenue excluding grants (IMF Africa REO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match | 16/16 points match |
| s9-fiscal-balance | Overall fiscal balance (IMF WEO) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match | 16/16 points match |
| s9-growth-split | Real GDP growth (IMF) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 16/16 points match |
| s9-growth-split | Non-oil real GDP growth (IMF) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 16/16 points match |
| s9-rer-under-peg | Real effective exchange rate (IMF) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 16/16 points match |
| s9-rer-under-peg | Nominal effective exchange rate (IMF) | series n=16 | 16/16 equal | data/raw/imf/datamapper/imf_datamapper_ENEER.json | match | 16/16 points match |
| s9-debt | Sub-Saharan Africa (IMF aggregate) series equals an IMF aggregate key | series | SSA | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | growth 2024 (IMF) | 6.5 | 6.5 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9.md / charts | non-oil growth 2024 | 3.0 | 3.0145 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |  |
| s9.md / charts | non-oil growth 2025 | 2.2 | 2.227439 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |  |
| s9.md / charts | debt 2019 | 80 | 79.5 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | debt 2024 | 136.1 | 136.1 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | CIV debt 2025 | 57.1 | 57.1 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | GHA debt 2025 | 48.8 | 48.8 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | MLI debt 2025 | 40.3 | 40.3 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9.md / charts | revenue 2023 | 19.7 | 19.716796 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match |  |
| s9.md / charts | revenue 2025 | 20.3 | 20.314639 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match |  |
| s9.md / charts | fiscal balance 2024 | -13.7 | -13.7 | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match |  |
| s9.md / charts | fiscal balance 2025 | -6.4 | -6.4 | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match |  |
| s9.md / charts | CA 2024 | -11.5 | -11.5 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9.md / charts | exports 2023 % GDP | 22.8 | 22.806777 | data/raw/imf/datamapper/imf_datamapper_BX_GDP.json | match |  |
| s9.md / charts | exports 2025 % GDP | 32.4 | 32.447871 | data/raw/imf/datamapper/imf_datamapper_BX_GDP.json | match |  |
| s9.md / charts | terms of trade 2022 | 93 | 93.064714 | data/raw/imf/datamapper/imf_datamapper_TTT.json | match |  |
| s9.md / charts | terms of trade 2025 | 121 | 120.595884 | data/raw/imf/datamapper/imf_datamapper_TTT.json | match |  |
| s9.md / charts | net FDI 2023 | 15.4 | 15.374233 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |  |
| s9.md / charts | net FDI 2025 | 3.3 | 3.310865 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |  |
| s9.md | Non-oil growth average 2015-2019 | 6.2 | 6.187052 | data/raw/imf/datamapper/ | match |  |
| s9.md | Debt rise 2019-2025 (points) | 48 | 48.2 | data/raw/imf/datamapper/ | match |  |
| s9-inflation-gap | Senegal minus euro area | series n=16 | 16/16 equal | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16/16 points match |
| s9-inflation-gap | Côte d'Ivoire minus euro area | series n=16 | 16/16 equal | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16/16 points match |
| s9-inflation-gap | Mali minus euro area | series n=16 | 16/16 equal | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16/16 points match |
| s9.md | gap 2024 | -1.5 | -1.451995 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md / home | gap 2025 | -1.0 | -1.00705 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md | SEN WDI inflation 2025 | 1.5 | 1.459007 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md | Euro area inflation 2025 | 2.5 | 2.466058 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9-rer-under-peg | bilateral vs euro area (chained WDI inflation, 2010 = 100) | series n=16 | 16/16 equal | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16/16 points match |
| s9-rer-under-peg | bilateral vs France (WDI CPI indexes) | series n=16 | 16/16 equal | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match | 16/16 points match |
| s9.md | RER vs euro area 2023 | 100.1 | 100.100669 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md | RER vs euro area 2025 | 97.7 | 97.709453 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md / home | change since 2023 % | -2.4 | -2.388812 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md | RER vs France 2025 | 106.5 | 106.548327 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md | RER vs France change since 2022 % | 0.3 | 0.338295 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9-sector-shares | Manufacturing | series n=16 | 16/16 equal | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match | 16/16 points match |
| s9.md | Manufacturing 2015 | 17.0 | 17.043055 | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |  |
| s9.md | Manufacturing 2023 | 14.5 | 14.543505 | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |  |
| s9.md | Manufacturing 2025 | 13.2 | 13.20249 | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |  |
| s9-sector-shares | Agriculture, forestry and fishing | series n=16 | 16/16 equal | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match | 16/16 points match |
| s9.md | Agriculture, forestry and fishing 2015 | 14.3 | 14.282577 | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match |  |
| s9.md | Agriculture, forestry and fishing 2023 | 17.4 | 17.411251 | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match |  |
| s9.md | Agriculture, forestry and fishing 2025 | 17.1 | 17.083891 | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match |  |
| s9-sector-shares | Services | series n=16 | 16/16 equal | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match | 16/16 points match |
| s9.md | Services 2023 | 49.6 | 49.586734 | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match | Services: the page quotes '49.6% to 46.3%' with no years right after a 2015-2023 comparison. These are 2023 and 2025; 2015 was 51.4% (chart note gives all three). |
| s9.md | Services 2025 | 46.3 | 46.330955 | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match | Services: the page quotes '49.6% to 46.3%' with no years right after a 2015-2023 comparison. These are 2023 and 2025; 2015 was 51.4% (chart note gives all three). |
| s9-export-mix | Crude oil (HS 2709) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Petroleum gas (HS 2711) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Refined petroleum products (HS 2710) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Other fuels (rest of HS 27) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Fish (HS 03) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Gold and precious metals (HS 71) | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9-export-mix | Everything else | series n=7 | 7/7 equal | data/raw/baci (our aggregate) (2019-2024) + Comtrade 2025 | match | x labels: 2019, 2020, 2021, 2022, 2023, 2024, 2025 (Senegal's report) 7/7 points match |
| s9.md / home | Crude+gas share 2023 BACI % | 0.4 | 0.408511 | data/raw/baci (our aggregate) | match |  |
| s9.md / home | Crude+gas share 2024 BACI % | 13.6 | 13.618255 | data/raw/baci (our aggregate) | match |  |
| s9.md / home | Crude+gas share 2025 Comtrade % | 28.5 | 28.465533 | Comtrade 2025 | match |  |
| s9.md | Comtrade 2025 total exports bn | 10.0 | 9.973993 | Comtrade 2025 | match |  |
| s9.md | BACI 2024 exports bn | 6.83 | 6.827641 | data/raw/baci (our aggregate) | match |  |
| s9.md | Comtrade 2024 exports bn | 6.31 | 6.310483 | Comtrade 2024 | match |  |
| s9.md / home | Non-oil exports 2023 bn (Comtrade, total - 2709-2711) | 4.2 | 4.181748 | Comtrade | match |  |
| s9.md / home | Non-oil exports 2024 bn (Comtrade, total - 2709-2711) | 4.3 | 4.256817 | Comtrade | match |  |
| s9.md / home | Non-oil exports 2025 bn (Comtrade, total - 2709-2711) | 5.7 | 5.674444 | Comtrade | match |  |
| s9.md | Min share of HS 271113 (butane) in HS 2711, 2019-2024 % | 98.7 | 98.71656 | data/raw/baci (our aggregate) | match | {2019: np.float64(99.96), 2020: np.float64(98.72), 2021: np.float64(99.69), 2022: np.float64(99.73), 2023: np.float64(99.86), 2024: np.float64(99.98)} |
| s9-oil-destinations | Crude oil (HS 2709), 2024 | China=583.2352; Netherlands=86.5242; ... | CHN=583.2; NLD=86.5; ESP=76.4; USA=75... | data/raw/baci (our aggregate) | info |  |
| s9-oil-destinations | Fish (HS 03), 2024 | Côte d'Ivoire=100.855; Spain=68.1592;... | CIV=100.9; ESP=68.2; FRA=30.4; ITA=28... | data/raw/baci (our aggregate) | info |  |
| s9.md | Crude 2024 to China % | 63.5 | 63.490965 | data/raw/baci (our aggregate) | match |  |
| s9.md | Crude 2024 to Europe % | 27.6 | 27.619206 | data/raw/baci (our aggregate) | match |  |
| s9.md | Crude 2024 to SSA % | 0.7 | 0.709293 | data/raw/baci (our aggregate) | match |  |
| s9.md | Crude 2024 to NLD % | 9.4 | 9.419019 | data/raw/baci (our aggregate) | match |  |
| s9.md | Crude 2024 to ESP % | 8.3 | 8.317715 | data/raw/baci (our aggregate) | match |  |
| s9.md | Crude 2024 to ITA % | 3.5 | 3.524969 | data/raw/baci (our aggregate) | match |  |
| s9.md | Fish 2024 to Europe % | 40.2 | 40.167923 | data/raw/baci (our aggregate) | match |  |
| s9.md | Fish 2024 to SSA % | 38.5 | 38.517103 | data/raw/baci (our aggregate) | match |  |
| s9.md | Fish 2024 to CIV % | 23.9 | 23.899482 | data/raw/baci (our aggregate) | match |  |
| s9.md 9.1 | BCEAO volume shares: China 65.0, Italy 16.2, Netherlands 9.0, Spain 8.3 | doc fact | illiards exportations de pétrole brut... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s9.md 9.1 | Box 3: Woodside, MODEC, Subsea7, more than 775 bn FCFA local spending | doc fact | IB et traduisent la part croissante d... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s9.md 9.2 | Box 3: about 864 bn FCFA local spending by Sangomar and GTA | doc fact | puits de Grand Tortue Ahmeyim (GTA, 3... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s9.md 9.1 | Local content law 2019 / stabilization and intergenerational fund | doc fact | ternational en 2024 ……………...………………………... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s9.md 9.1 | CR 19/28: oil found 2014 (SNE) and gas 2016 (GTA) | doc fact | 2017, oil and gas reserves worth abou... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match | text search in saved raw file |
| s9.md 9.1 | CR 19/28: production expected to start in 2022 | doc fact | nt (2019-2021) will lead to an increa... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match | text search in saved raw file |
| s9.md 9.1 | CR 19/28 Table 1: Woodside 35, FAR 15, Cairn 40, Petrosen 10 (Sangomar); BP 60, Kosmos ... | doc fact | erview of Recent Major Hydrocarbon Di... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match | text search in saved raw file |
| s9.md 9.2 | CR 19/28: about 1.5% of GDP over 25 years, around 3% at the 2030 peak | doc fact | ll not lead to a major transformation... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match | text search in saved raw file |
| s9.md 9.1 | CR 23/250 Annex IV: intergenerational fund at least 10% of revenue | doc fact | ciation of the euro against third cur... | data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf | match | text search in saved raw file |
| s9.md 9.1 / home | PR 25/282: end-2023 debt revised from 74.4% to 111.0% of GDP | doc fact | rs, an international audit firm, cond... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match | text search in saved raw file |
| s9.md 9.2 | PR 25/282: central government debt 118.8% end-2024 | doc fact | of central government debt from 74.4 ... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match | text search in saved raw file |
| s9.md 9.2 | PR 26/282: non-hydrocarbon growth rebounded to 4.7% y/y in Q1 2026 | doc fact | ion entered its first full year. Non-... | data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt | match | text search in saved raw file |
| s9.md 9.2 | WB MPO: quote 'already at capacity, eases from its 2025 peak' (extracted text has no sp... | doc fact | rce: World Bank. Notes: See footnotes... | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match | text search in saved raw file |
| s9.md 9.2 | WB MPO: growth forecast to slow to 2.2 percent in 2026 | doc fact | e pres-sures. Key domestic risks enco... | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match | text search in saved raw file |
| s9.md 9.2 / limits | WB MPO table: current account -19.8 (2023), -12.5 (2024), -5.5 (2025), -6.2 (2026) | doc fact | riculture 5.9 -3.0 7.0 5.5 5.6 5.8 In... | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match | text search in saved raw file |
| s9.md 9.2 | WB MPO: 6.1% growth 2024 | doc fact | e. Significant Real GDP growth is est... | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match | text search in saved raw file |
| s9.md 9.2 | BCEAO 2024: primary income balance (% of GDP) | doc fact |  1-2-3 - Autres services ………………......... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | text search in saved raw file |
| s9.md 9.2 (ANSD) | Sep 2024 crude exports 117.5 bn FCFA | doc fact | ur la même période de 2023, soit une ... | data/raw/ansd/bmsce_2024_09.pdf | match | text search in saved raw file |
| s9.md 9.2 (ANSD) | May 2025 LNG first recorded: 9,004 m FCFA, 35,721 t (also in s3) | doc fact | 271 227 521 138 480 208 840 712 500 8... | data/raw/ansd/bmsce_2026_05.pdf | match | text search in saved raw file |
| s9 WAEMU inflation | BCEAO bulletin Sep 2026 table 2.3.2.1 present | doc fact | .......................4.. I. ENVIRON... | data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf | match | text search in saved raw file |
| s9.md 9.2 / limits | CR 19/28 Table 3: hydrocarbon revenue 0.5% (2022), 0.9% (2023), 1.6% (2024-40 avg) of GDP | 0.5 / 0.9 / 1.6 | 0.5 / 0.9 / 1.6 (visual read of scrat... | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9.md / s9-what-to-watch (ANSD Sep 2026 bulletin) | Crude exports Jan-Sep 2026 = 4,287,538 t vs 3,789,963 t Jan-Sep 2025 | 4.29 Mt, +13.1% | found: 4.29 Mt, +13.1% | data/raw/ansd/bmsce_2026_09.pdf | match |  |
| s9-monthly-ramp / s9-monthly-tonnes | Monthly ANSD series (45 months x 3 series x 2 charts) | 270 points | spot-checked only (see ANSD rows) | data/raw/ansd/bmsce_*.pdf | not re-derived | ANSD prints thousands with spaces, so a row of numbers cannot be split into values without a layout-aware parser. Key months and totals are checked separately. |

### Home page (cross-reference to section results)

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s1-facts-table / s1.md 1.1 / home.md | Area km2 2024 | 196710 | 196710.0 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Land km2 2024 | 192530 | 192530.0 | data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025 (millions) | 18.9 | 18.931966 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025 exact (note) | 18931966 | 18931966.0 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 2025, per-country JSON equals bulk CSV | 18931966.0 | 18931966.0 | data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population 1960 (millions) | 3.3 | 3.340907 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population multiple 2025/1960 | 5.7 | 5.666714 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population rank world 2025 (1=largest) | 68 of 217 | 68 of 217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Population rank SSA 2025 (1=largest) | 22 of 48 | 22 of 48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Density people/km2 land 2024 | 96 | 96.099226 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv + AG.LND json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Urban % 2025 | 55.8 | 55.767249 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-facts-table / s1.md 1.1 / home.md | Urban % 1960 | 22.6 | 22.614382 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-income-timeline / home.md / s1.md | 2025 % above 1960 | 37 | 37.467905 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline / home.md | Stayed above 1960 since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-hdi-trend rank / home / s1 | HDI rank world 2023 | 169 of 193 | 169 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend rank / home / s1 | HDI rank SSA 2023 | 27 of 48 | 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-facts-table / s1.md / home.md | Constitution of January 2001 | doc fact | d by the authorities. WT/TPR/S/362 • ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | 655.957 per euro | doc fact | ion du nouveau Franc Français 1er jan... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | Peg since 1 January 1999 | doc fact | 2,00 FF Instauration du nouveau Franc... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / home.md | WAEMU of 8 countries (BCEAO lists 8 member states) | doc fact | hat des billets de leur émission expo... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | text search in saved raw file |
| s1-facts-table / s1.md / home.md | WTO member since 1 January 1995 | doc fact | hip senegal MEMBER INFORMATION Senega... | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | text search in saved raw file |
| s1-timeline-events / s1.md / home.md | First oil 11 June 2024 | doc fact | iciellement intégré du solde commerci... | data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf | match | text search in saved raw file |
| s1-timeline-events E12 / home.md | First GTA well 31 December 2024 (2024 report) | doc fact | on pétrolière et gazière. 1. Un impac... | data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf | match | text search in saved raw file |
| s2-gdp-levels / s2.md / home.md | GDP 2025 bn US$ | 37.0 | 37.006536 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers rank / home / s2.md | GDP size world 2024 | 109 of 200 | 109 of 200 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers rank / home / s2.md | GDP size SSA 2024 | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-per-capita-usd / s2.md / home.md | GDP pc 2025 | 1955 | 1954.711742 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gdp-per-capita-ppp rank / home / s2.md | GDP pc PPP world 2024 | 160 of 195 | 160 of 195 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp rank / home / s2.md | GDP pc PPP SSA 2024 | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-gdp-per-capita-ppp / s2.md / home.md | GDP pc PPP 2025 | 5463 | 5463.218286 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match |  |
| s2-real-growth / home / s2.md | SEN avg growth 2005-2025 | 4.4 | 4.436331 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / home / s2.md | SSA avg growth 2005-2025 | 3.5 | 3.536416 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth / home / s2.md | SEN per person 2005-2025 | 1.7 | 1.746947 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s2-real-growth rank / home | Avg growth world | 45 of 183 | 45 of 183 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-real-growth rank / home | Avg growth SSA | 17 of 46 | 17 of 46 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-poverty-300 rank / home | $3.00 world | 114 of 151 | 114 of 151 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-300 rank / home | $3.00 SSA | 11 of 44 | 11 of 44 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-300 / home / s2.md | SSA $3.00 2021 | 46.2 | 46.2 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-poverty-215 rank / home | $2.15 world | 102 of 140 | 102 of 140 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 rank / home | $2.15 SSA | 7 of 40 | 7 of 40 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-215 / home | SSA $2.15 2019 | 36.7 | 36.7 | archive | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2011 | 53.3 | 53.3 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2018 | 19.1 | 19.1 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2.md / s2-poverty-300 / home | SEN $3.00 2021 | 17.9 | 17.9 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-gini rank / home | Gini world | 90 of 151 | 90 of 151 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-gini rank / home | Gini SSA | 14 of 44 | 14 of 44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-gini / home / s2.md | SSA median Gini (44 economies, survey 2015+) | 38.4 | 38.35 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2.md / home | B-READY covers N of 48 SSA economies | 27 | 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-wgi-radar takeaway / home / s2.md | Dimensions above SSA average | 6 | 6 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match |  |
| s2-index-ranks takeaway / home / s2.md | Top quarter of SSA (of 12 current measures) | 7 | 7 | derived | match |  |
| s3-openness / s3.md / home | SEN 2025 | 71.1 | 71.068706 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness rank field / home | global | 107 of 172 | 107 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness rank field / home | SSA | 18 of 42 | 18 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-goods-balance / s3.md / home | Goods deficit in every year 2003-2023 (21 years) | 21 of 21 | 21 of 21 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match |  |
| s3-goods-balance / s3.md / home | goods deficit 2023 % GDP (BN.GSR.MRCH.CD / WDI GDP) | -17.3 | -17.332913 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-services-balance / s3.md / home | services deficit 2023 % GDP | -8.5 | -8.453135 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance / s3.md / home | No services surplus in 21 years 2003-2023 | 0 surplus of 21 | 0 surplus of 21 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3.md / home / takeaways (exports) | Fuels and mining 2003 | 13.0 | 12.951433 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fuels and mining 2024 | 53.6 | 53.589044 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Agriculture and food 2024 | 17.9 | 17.916712 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Manufacturing 2024 | 12.9 | 12.910191 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Chemicals 2024 | 9.4 | 9.374154 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fish 2024 | 6.2 | 6.180708 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Chemicals 2003 | 21.4 | 21.356505 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home / takeaways (exports) | Fish 2003 | 25.8 | 25.77467 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | SEN manufactures 2003 | 40.6 | 40.635381 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | SEN manufactures 2024 | 20.4 | 20.42104 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS2710 share 2024 | 17.2 | 17.219423 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS2709 share 2024 | 13.5 | 13.454301 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| home / s3.md | HS7108 share 2024 | 12.0 | 12.049781 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | MLI export share 2024 | 19.2 | 19.194978 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | CHN export share 2024 | 15.0 | 15.046018 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | IND export share 2024 | 9.9 | 9.864709 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | CHE export share 2024 | 8.8 | 8.808082 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | ESP export share 2024 | 4.3 | 4.308622 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3.md / home | ECOWAS share 2024 | 33.3 | 33.330971 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field / home | Export partner HHI, 1 = most diversified global | 62 of 208 | 62 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3 HHI rank field / home | Import partner HHI, 1 = most diversified global | 19 of 208 | 19 of 208 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s3-fuel-export-share / s3.md / home | Comtrade fuels 2025 | 43.2 | 43.229766 | data/raw/comtrade/ | match |  |
| s4.md 4.1 / home | SEN Fish RCA 2023 | 14.9 | 14.917657 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Fuels and mining RCA 2023 | 2.3 | 2.321047 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Agriculture and food RCA 2023 | 2.2 | 2.166351 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Chemicals RCA 2023 | 1.11 | 1.108527 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.1 / home | SEN Manufacturing RCA 2023 | 0.23 | 0.228798 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS61 RCA 2023 | 0.06 | 0.058086 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS62 RCA 2023 | 0.06 | 0.059369 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4.md 4.4 / home / s4-rca-broad-groups note | SEN HS64 RCA 2023 | 0.19 | 0.193033 | data/raw/baci (BACI_HS02_V202601.zip, our aggregate) | match |  |
| s4-capital-per-worker rank / home / s4.md | world | 145 of 173 | 145 of 173 | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker rank / home / s4.md | SSA | 21 of 45 | 21 of 45 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md / home | SEN labour ratio (4.5) | 4.5 | 4.517139 | data/raw/pwt/pwt110.xlsx | match |  |
| s4.md / home | SEN capital ratio | 0.84 | 0.842362 | data/raw/pwt/pwt110.xlsx | match |  |
| s5.md 5.1 / home | Foreign share 2022 (levels) | 27.0 | 27.000485 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-participation-sen-civ takeaway / s5.md / home | SEN years backward > forward (of 28) | 28 | 28 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 / home | SEN participation 2022 | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5.md 5.2 / home | SEN forward 2022 | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table rank field / home | participation global | 54 of 80 | 54 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table rank field / home | participation SSA | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| home / s5.md 5.1 | foreign content global | 42 of 80 | 42 of 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| home / s5.md 5.1 | foreign content SSA | 1 of 8 | 1 of 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-forwardness-country rank / s5.md / home | SEN forwardness 2022 global | 47 of 80 | 47 of 80 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5-forwardness-country rank / s5.md / home | SEN forwardness 2022 SSA | 8 of 8 | 8 of 8 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md / home | SEN forwardness 2022 | -0.15 | -0.152095 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s5.md 5.2 / home | Share of exports crossing 2+ borders 2022 | 37.2 | 37.192281 | data/raw/wits_gvc/gvc_trade.zip (re-downloaded, sha256 = manifest; our aggreg... | match |  |
| s6.md 6.1 / home | SEN inflows avg 2003-2014 % GDP | 1.6 | 1.576102 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN inflows avg 2015-2024 % GDP | 6.9 | 6.91991 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SSA inflows avg 2015-2024 % GDP | 1.9 | 1.887714 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN peak 2023 | 15.6 | 15.604461 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN 2024 | 10.3 | 10.316044 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | SEN 2025 preliminary % GDP | 0.1 | 0.098839 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6.md 6.1 / home | Debt more than half of inflows every year 2019-2024 | all > 50 | 2019:61.1, 2020:82.7, 2021:84.2, 2022... | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.1 / home | Debt share 2023 | 88.2 | 88.180911 | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6.md 6.5 / home | SEN 2024 debt share | 73.7 | 73.730973 | BCEAO annex | match |  |
| s6.md 6.4 / home | Greenfield value 2016-2025 bn | 9.5 | 9.519024 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Hydrocarbons | 24.0 | 23.97616 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Telecoms | 20.9 | 20.937094 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Mining | 17.6 | 17.591172 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Industry | 13.1 | 13.106338 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Construction | 9.4 | 9.412251 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Energy | 7.4 | 7.41768 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Fishing | 5.6 | 5.570636 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Services | 2.0 | 1.98867 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Extractives (resource-seeking) | 41.6 | 41.567332 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Telecoms + construction + energy (market-seeking) | 37.8 | 37.767025 | BCEAO 2024 | match |  |
| s6.md 6.3/6.5 / s6-fdi-motives / home | Fishing + services (unassigned) | 7.6 | 7.559306 | BCEAO 2024 | match |  |
| s6.md 6.1 / home / s6-inflows-usd | IMF REO 2025 net FDI % GDP (SEN) | 3.3 | 3.310865 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |  |
| s7-tariff-ranks rank field / home | global | 95 of 132 | 95 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| s7-tariff-ranks rank field / home | SSA | 10 of 36 | 10 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_*_EN_WTP26.xlsx) | match |  |
| gravity.md / home | GDP 10% effect % | 8.2 | 8.151346 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | distance 10% effect % | -10.5 | -10.517478 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | doubling distance cut % (OLS) | -55 | -55.432917 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | doubling distance cut % (PPML) | -35 | -34.543468 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | border times (OLS) | 9.5 | 9.46756 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | border times (PPML) | 11.9 | 11.918118 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | France times (OLS) | 10.0 | 10.002574 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | France times (PPML) | 1.5 | 1.509629 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS times (OLS) | 13.7 | 13.711756 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS times (PPML) | 2.0 | 2.047653 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | WAEMU times (OLS) | 4.9 | 4.936569 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | WAEMU times (PPML) | 5.0 | 4.994872 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS+WAEMU times (OLS) | 68 | 67.689033 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS+WAEMU times (PPML) | 10 | 10.227764 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS share of export-market GDP 2024 % | 0.5 | 0.52672 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| gravity.md / home | ECOWAS share of exports 2024 % | 33 | 33.418336 | data/raw/baci (our aggregate) + WDI NY.GDP.MKTP.CD + data/raw/wdi/country_met... | match |  |
| s9 ranks PCPIPCH 2025 / s9.md / home | SEN value | 1.4 | 1.4 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2025 / home | world | 46 of 194 | 46 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2024 / s9.md / home | SEN value | 0.8 | 0.8 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks PCPIPCH 2024 / home | world | 16 of 194 | 16 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |  |
| s9 ranks NGDP_RPCH 2025 / s9.md / home | SEN value | 6.7 | 6.7 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9 ranks NGDP_RPCH 2025 / home | world | 21 of 194 | 21 of 194 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |  |
| s9 ranks GGXWDG_NGDP 2025 / s9.md / home | SEN value | 127.7 | 127.7 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2025 / home | world | 182 of 191 | 182 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2023 / s9.md / home | SEN value | 120.6 | 120.6 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks GGXWDG_NGDP 2023 / home | world | 180 of 191 | 180 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |  |
| s9 ranks BCA_NGDPD 2025 / s9.md / home | SEN value | -1.2 | -1.2 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2025 / home | world | 95 of 193 | 95 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2023 / s9.md / home | SEN value | -19.8 | -19.8 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9 ranks BCA_NGDPD 2023 / home | world | 184 of 193 | 184 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |  |
| s9.md / home | REER change 2022-2025 % | 8.2 | 8.217333 | data/raw/imf/datamapper/ | match |  |
| s9.md / home | gap 2025 | -1.0 | -1.00705 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md / home | change since 2023 % | -2.4 | -2.388812 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9.md / home | Crude+gas share 2023 BACI % | 0.4 | 0.408511 | data/raw/baci (our aggregate) | match |  |
| s9.md / home | Crude+gas share 2024 BACI % | 13.6 | 13.618255 | data/raw/baci (our aggregate) | match |  |
| s9.md / home | Crude+gas share 2025 Comtrade % | 28.5 | 28.465533 | Comtrade 2025 | match |  |
| s9.md / home | Non-oil exports 2023 bn (Comtrade, total - 2709-2711) | 4.2 | 4.181748 | Comtrade | match |  |
| s9.md / home | Non-oil exports 2024 bn (Comtrade, total - 2709-2711) | 4.3 | 4.256817 | Comtrade | match |  |
| s9.md / home | Non-oil exports 2025 bn (Comtrade, total - 2709-2711) | 5.7 | 5.674444 | Comtrade | match |  |
| s9.md 9.1 / home | PR 25/282: end-2023 debt revised from 74.4% to 111.0% of GDP | doc fact | rs, an international audit firm, cond... | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match | text search in saved raw file |

### Headline numbers vs original public sites

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| headline (home page) | GDP 2025, US$ bn | 37.0 | 37.0065 | World Bank API v2 NY.GDP.MKTP.CD (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | GDP per capita 2025, US$ | 1955.0 | 1954.7117 | World Bank API v2 NY.GDP.PCAP.CD (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | GDP per capita PPP 2025, intl $ | 5463.0 | 5463.2183 | World Bank API v2 NY.GDP.PCAP.PP.CD (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Population 2025, million | 18.9 | 18.932 | World Bank API v2 SP.POP.TOTL (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Poverty $3.00 (2021 PPP) 2021, % | 17.9 | 17.9 | World Bank API v2 SI.POV.DDAY (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Trade openness 2025, % of GDP | 71.1 | 71.0687 | World Bank API v2 NE.TRD.GNFS.ZS (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Real GDP growth 2025, % | 6.7 | 6.6823 | World Bank API v2 NY.GDP.MKTP.KD.ZG (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Inflation 2025 (WDI), % | 1.5 | 1.459 | World Bank API v2 FP.CPI.TOTL.ZG (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | FDI net inflows 2025 (prelim), US$ m | 36.6 | 36.5766 | World Bank API v2 BX.KLT.DINV.CD.WD (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Natural resource rents 2021, % of GDP | 4.4 | 4.4016 | World Bank API v2 NY.GDP.TOTL.RT.ZS (live, lastupdated 2026-11-11) | match | checked 2026-11-29; no revision since retrieval |
| headline (home page) | Poverty $2.15 (2017 PPP) 2021, % (PIP, original source of the archived WDI line) | 9.9 | 9.93 | World Bank PIP API v1, ppp_version=2017 (live) | match | checked 2026-11-29;  the site uses the April 2025 WDI archive; PIP is the original |
| headline (home page) | Gini 2021 (and 2018) | 36.2 (38.3) | 36.2 (38.3) | World Bank API v2 SI.POV.GINI (live via WebFetch, lastupdated 2026-11-11) | match | checked 2026-11-29; WDI updated 2026-11-11 after our 2026-11-07 download, values unchanged |
| headline (home page) | Government debt 2025, % of GDP (IMF WEO); also 2019, 2023, 2024 | 127.7; 80 (2019); 120.6; 136.1 | 127.7; 79.5; 120.6; 136.1 | IMF DataMapper API GGXWDG_NGDP/SEN (live via WebFetch) | match | checked 2026-11-29; equal to the saved raw file |
| headline (home page) | Inflation 2024 and 2025 (IMF WEO), % | 0.8; 1.4 | 0.8; 1.4 | IMF DataMapper API PCPIPCH/SEN (live via WebFetch) | match | checked 2026-11-29; equal to the saved raw file |
| headline (home page) | Current account 2023, 2024, 2025 (IMF WEO), % of GDP | -19.8; -11.5; -1.2 | -19.8; -11.5; -1.2 | IMF DataMapper API BCA_NGDPD/SEN (live via WebFetch) | match | checked 2026-11-29 |
| headline (home page) | Non-oil growth 2024, 2025 and 2015-2019 average (IMF Africa REO), % | 3.0; 2.2; 6.2 | 3.01; 2.23; 6.19 | IMF DataMapper API NGDPXO_RPCH/SEN (live via WebFetch) | match | checked 2026-11-29 |
| headline (home page) | Net FDI 2023 and 2025 (IMF Africa REO), % of GDP | 15.4; 3.3 | 15.37; 3.31 | IMF DataMapper API BFD_GDP/SEN (live via WebFetch) | match | checked 2026-11-29 |
| headline (home page) | REER 2025 and change 2022-2025 (IMF Africa REO) | 101.1; +8.2% | 101.09; +8.22% | IMF DataMapper API EREER/SEN (live via WebFetch) | match | checked 2026-11-29 |
| headline (home page) | CPI 2025 score and global rank (Transparency International) | 46; 65 of 182 | 46; 65 of 182 | transparency.org/en/countries/senegal (live via WebFetch) | match | checked 2026-11-29 |
| headline (home page) | HDI 2023 value and rank (UNDP) | 0.530; 169 of 193 |  | hdr.undp.org data center (JavaScript page, no values returned) | not re-derived | live page not readable by the tool; the site's values equal UNDP's own published CSV saved in data/raw/undp_hdr (see s1 results). Cayden can confirm on hdr.undp.org |

### BACI raw -> data/clean check

| Where | Item | Shown | Re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| data/clean BACI | Total raw data rows 2002-2024 (manifest 'rows') | 229376229 | 229376229 | BACI zip | match |  |
| trade_world_hs2.parquet (exporter x HS2 x year) | rows clean=441301 ours=441301 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_world_hs2_world_totals.csv | rows clean=2208 ours=2208 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_world_hs2.parquet world-total rows | rows clean=2208 ours=2208 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_world_hs4_world_totals.csv | rows clean=28481 ours=28481 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_world_hs4.parquet | exporters covered |  | BEN,BFA,CIV,CPV,GHA,GIN,GMB,GNB,LBR,M... |  | info |  |
| trade_world_hs4.parquet (SEN, CIV, GHA, MLI x HS4) | rows clean=79087 ours=79087 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_bilateral_totals.parquet | rows clean=691915 ours=691915 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_sen_hs6.parquet value | rows clean=1106406 ours=1106406 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_sen_hs6.parquet quantity (NA as -1) | rows clean=1106406 ours=1106406 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_peers_totals.csv exports | rows clean=5167 ours=5167 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_peers_totals.csv imports | rows clean=5167 ours=5167 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_sen_partner_year.csv exports | rows clean=3959 ours=3959 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |
| trade_sen_partner_year.csv imports | rows clean=3959 ours=3959 | only in clean 0 | only in ours 0; value diffs 0; max ab... | BACI zip | match |  |

