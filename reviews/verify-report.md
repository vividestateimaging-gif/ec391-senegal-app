# Number verification report (T5.1, run 2)

Independent number check of the Senegal site. Checker: T5.1 number verifier. Work done 2026-11-25 to 2026-11-26 in three sessions (progress file `reviews/wave5/T5.1-r2.md`). Site judged: the local build in `app/` (`app/dist` built 2026-11-25 23:53; its `data/charts` and `data/content` are identical to `charts/` and `content/`). The live URL in README.md is stale and was not judged. Nothing was fixed: this report only describes.

## 1. Summary

**472 claims checked: 457 match, 2 mismatch, 1 untraceable, 12 not re-derived.** A claim is one number, or a small group of numbers, from one chart, table or sentence. Where a chart has series, every plotted point was compared one by one (2,328 plotted values are named in the rows below, and more sit inside table rows). The two mismatch rows are one finding (S5-ROUND). Separately, all 596 `sources` entries in the 143 chart files were checked against `data/MANIFEST.csv`: 592 match the manifest URL and retrieved date, 4 do not (findings SRC-1 and SRC-2).

Every rank on the site that I re-derived matches its N, its Sub-Saharan Africa region and its direction (1 = best as stated). No headline number on the home page is wrong.

## 2. Mismatches and untraceable numbers, most important first

1. **S5-ROUND (mismatch, minor, visible in text).** `content/s5.md` and `analysis/s5/takeaways.md` give Senegal's Eora export coverage range as 43.5 to **68.3**. The raw value (data/raw/unctad_eora_gvc, 2001) is 68.354, which rounds to **68.4**. The cause is double rounding: the clean file stores 68.35, which was then rounded again to 68.3. The same double rounding moves 5 of the 160 points in `s5-export-coverage` by 0.1 (for example Côte d'Ivoire TiVA 2002 is 79.9497, shown 80.0; Côte d'Ivoire Eora 1992 is 42.748, shown 42.8; Mali Eora 1994 is 21.848, shown 21.9). Every other s5 number matches.
2. **SRC-1 (untraceable source link).** `s2-doing-business` and `s2-index-ranks` cite the World Bank statement "World Bank Group to Discontinue Doing Business Report" (worldbank.org/en/news/statement/2021/09/16/...), retrieved 2026-11-07. No raw file and no `data/MANIFEST.csv` row exists for that URL, so the chain chart, raw file, manifest is broken (rule 1). The fact itself (the report was discontinued in 2021) is not in doubt. `s2-index-ranks` feeds the home page governance table.
3. **S6-EYE (untraceable by code).** In `s6-flows-by-sector` (and the 7.6% "not assigned" row of `s6-fdi-motives`), fishing 94.4 billion CFA francs (5.6%) and services 33.7 billion (2.0%) are read by eye from BCEAO chart 22, a picture on PDF p.45 of the 2024 report. The chart note says so. Only the sum is reproducible: the six text values (406.3, 354.8, 298.1, 222.1, 159.5, 125.7, PDF p.44) plus these two equal the 1,694.6 billion debt line of BCEAO's annex (PDF p.57). The split between fishing and services cannot be re-derived.
4. **SRC-2 (source URL not in the manifest).** `s7-agreements` and `s7-integration-stages` cite DESTA at `https://www.designoftradeagreements.org/downloads/` (the landing page). The manifest rows hold the file URLs under `/media/filer_public/...`, same host and date. The data trace, but the cited URL is not a manifest URL.

## 3. Other observations (not mismatches)

- **Rounding-edge cases** (the code rounds half-even or by float representation; a person would round up): FDI outflows 2024 are 81.05 million US$, shown 81.0 (s6 text, s6-outflows-gdp). Côte d'Ivoire's greenfield projects per net deal are 270/24 = 11.25, shown 11.2 (s6-greenfield-ma-peers). Gravity PPML ECOWAS p-value is shown as 0.14; I get 0.134 to 0.137 depending on the small-sample correction.
- **Wording (gravity and home finding 2):** "a partner with 10% more GDP buys about 8.2% more" uses the linear approximation 0.82 x 10%. The exact effect is 1.1^0.82 = +8.1%. The distance sentence beside it uses the exact formula (1.1^-1.17 = -10.5%). Either is defensible, but the two sentences mix methods.
- **Definition stated only in a table (s9):** "non-oil exports" of 4.2, 4.3 and 5.7 billion US$ are total exports minus HS 2709, 2710 and 2711 (re-derived exactly from Senegal's Comtrade reports). The page text does not say so; only `s9-what-to-watch` does. With all of HS 27 removed, 2024 would be 4.2, not 4.3.
- **Data quality, unflagged (s3):** Ghana's 2024 BACI imports look incomplete (import partners fall from 206 to 113), which drives Ghana's 2024 import HHI of 0.247 in `s3-partner-hhi-imports`. Mali's incomplete year is flagged, Ghana's is not. Also `s3-baci-vs-wdi` peer gap medians use a 2003-2024 window that the chart does not state.
- **G1.3 scope:** see section 5.
- **Market names in `s7-market-access`:** all 10 rows of numbers match the WTO profile's part B, but that part of the PDF uses a font without a Unicode map. Its digits decode by a letter substitution, its country names do not, so the names (China, India, European Union, Viet Nam, Mali, Switzerland) are not confirmed by code.
- **Pending clearance (G1.9, G1.8, G1.6):** the facts marked "(pending clearance)" in s7 (AfCFTA stages, AGOA to 2028, ECOWAS chair, Law 2017-07, the SEZ rule, the USTR quote), the CEPII distance fallback on the gravity page and the two poverty lines are flagged as the decisions require. I did not check the pending-source facts against an approved source.
- **Not re-derived ({{NOTRE}} rows):** product mixes by partner in `s3-import-partners` and `s3-partner-shares`; peer columns of `s3-concentration-table`, `s3-composition-shift-table` and `s3-commodity-shift`; fuel-share ranks and peers in `s4-endowments-table` and `s4-fuel-share`; `s4-rca-heatmap`, `s4-rca-senegal-trend` (2003 to 2023), `s4-rca-shift-table` (2013 and 2023), `s4-top5-peers`, `s4-chapter-detail`; BACI gold HS 71 in `s5-eora-gap-check` and HS 72-73 in the s5 note; the s7 pending items. Python was denied in sessions 2 and 3, and the parquet reader (`r2_parquet.mjs`) was only written late in session 3. A next run can re-derive all of these with it.

## 4. Headline numbers against the original public sites (checked 2026-11-26)

| Headline | Site shows | Original public source today | Revision since our pull? |
|---|---|---|---|
| General government debt, Senegal (s9, home) | 127.7% (2025), 120.6% (2023), 80% (2019) | IMF DataMapper API GGXWDG_NGDP/SEN: 127.7, 136.1, 120.6, 79.5 | No |
| GDP 2025 (home, s2) | 37.0 billion US$ | World Bank API NY.GDP.MKTP.CD/SEN: 37,006,536,238 (2025), 32,169,996,052 (2024) | Database updated 2026-11-11, after our 2026-11-07 pull. Senegal's values are unchanged |
| FDI inflows (s6, home) | 4,790.0 (2023), 3,318.7 (2024), 36.6 (2025) million US$ | UNCTAD World Investment Report 2026, annex table printed in the report (PDF p.216): 4,790, 3,319, 37 | No |
| Average MFN tariff and ranks (s7, home) | 12.0%, 95 of 132, 10 of 36 | WTO/ITC/UNCTAD World Tariff Profiles 2026 (the publisher's own files and Senegal's profile PDF) | No |
| CPI and LPI ranks (s2, home) | CPI 65 of 182; LPI 141 of 160 | Checked in session 1 against TI's published ranks and the official LPI 2018 rank | No |

OEC was not used. Every other headline was re-derived from the publisher's own raw file in `data/raw/` (IMF DataMapper, WDI, UNCTADstat, WTO, BCEAO, ANSD, OECD TiVA, UNDP).

## 5. Ranks, region, G1.3 and G1.4

- **Ranks.** Every rank I re-derived has the stated N and direction, uses the World Bank Sub-Saharan Africa list from `data/clean/regions.csv` (read with keep_default_na off, so Namibia's NA code survives), and excludes aggregates. N definitions that matter: s6 averages count only economies with every year of the window; s7 tariff ranks count the European Union once and leave out the 12 Sub-Saharan economies with no applied average; s9 ranks count World Bank economies in the IMF file, with the IMF's Kosovo and West Bank and Gaza codes mapped; BACI ranks "of 208" count World Bank economies with a region (the 14 BACI territories and 4 non-World Bank codes drop out); TiVA ranks "of 80" drop the WLD and ROW areas.
- **G1.3 (every "% of GDP" on WDI GDP).** Holds outside section 9: the four s6 "% of GDP" charts (1,424 points) re-derive exactly as UNCTAD US$ over WDI GDP, and greenfield value over WDI GDP gives the s6 greenfield rank. Section 9 keeps the IMF, World Bank and BCEAO ratios under decision D2, with footnotes. Scope note for Cayden: D2 names "debt and current account ratios", but section 9 also shows revenue and fiscal balance (`s9-fiscal-balance`), exports of goods and services (22.8% to 32.4%) and net FDI (15.4% to 3.3%) on the IMF's GDP, and section 6 quotes the IMF Regional Economic Outlook's 3.3% of GDP for 2025 net FDI. All are labelled as the IMF's own figures. Whether D2 should name them is a decision, not a data error.
- **G1.4 (2025 FDI preliminary).** Holds: 2025 is a separate lighter "preliminary" series in `s6-inflows-gdp` and `s6-inflows-usd`, a labelled row in `s6-rank-table`, and the s6 and home text say preliminary.

## 6. Method

- Each number was traced chart or sentence, then script, then `data/clean/` file, then `data/raw/` file and its `data/MANIFEST.csv` row, and re-derived with my own code, never the project's scripts. Equal after rounding to the shown precision counts as a match.
- Session 1 used Python (`reviews/wave5/scratch/r2_*.py`). In sessions 2 and 3 the permission system denied Python, so I used awk and jq (session 2) and Node built-ins (session 3): `r2_lib.mjs` (CSV, WDI, xlsx), `r2_pdftext.mjs` (PDF text, cached in `scratch/r2_pdftext/`), `r2_find.mjs` (text search with page numbers), `r2_parquet.mjs` (reads the BACI parquet files), and one script per section (`r2_s6_*.mjs`, `r2_s7_*.mjs`, `r2_s9*.mjs`, `r2_gravity*.mjs`, `r2_s34_*.mjs`, `r2_s3_*.mjs`). Results per section are in `scratch/r2_results_*.csv`; this report is generated from them by `r2_build_report.mjs`.
- Raw files missing from the Mac: the BACI zip and the World Bank GVC zip (their clean files exist, as CLAUDE.md says). BACI-based numbers are therefore compared with `data/clean/*.parquet` and marked "match (vs clean)".
- Earlier session-1 rows marked MISMATCH for the LPI were my own script's error (the raw LPI JSON leaves the ISO3 code blank for five economies). Redone in session 2, every LPI number matches; the rows below carry the corrected status.

## 7. Full table

Columns: where (page and chart id), what, value shown, value re-derived, raw file, match, note.


### Home page (18 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| home (s1-facts-table) | population 2025; SSA rank; world rank; area | 18.9 m; 22 of 48; 68 of 217; 196710 km2 | same (session 1) | data/raw/wdi/SP.POP.TOTL + AG.SRF.TOTL.K2 | match | 1 = largest |
| home (s1-income-timeline) | real income per person 2025 vs 1960; 1994 low; above 1960 since 2014 | 37%; 1994; 2014 | same (session 1) | data/raw/wdi (constant-price GDP per capita) | match |  |
| home (s2-gdp-levels / s2-gdp-peers) | GDP 2025; ranks (2024) | 37.0 bn; 109 of 200; 14 of 46 | 37.0065 bn; same (session 1); live World Bank API 2026-11-26 = 37006536238 (database updated 2026-11-11 and unchanged) | data/raw/wdi/NY.GDP.MKTP.CD | match | headline checked against the live source |
| home (s2-gdp-per-capita-usd / ppp) | GDP per person 2025 USD and PPP; PPP ranks (2024) | 1955; 5463; 160 of 195; 20 of 46 | same (session 1) | data/raw/wdi/NY.GDP.PCAP.CD + NY.GDP.PCAP.PP.CD | match |  |
| home (s2-real-growth) | growth 2005-2025 SEN vs SSA; ranks; per person | 4.4 vs 3.5; 45 of 183; 17 of 46; 1.7 | same (session 1) | data/raw/wdi/NY.GDP.MKTP.KD(.ZG) | match |  |
| home (s1-hdi-trend / table) | HDI 2023; SSA; ranks | 0.530; 0.568; 169 of 193; 27 of 48 | same (session 1) | UNDP HDR raw file | match |  |
| home (s2-poverty-300 / 215) | poverty rates and ranks | 17.9 vs 46.2 (114 of 151; 11 of 44); 9.9 vs 36.7 (102 of 140; 7 of 40) | same (session 1) | WDI poverty raw files | match | two lines kept apart as stated (pending clearance G1.6) |
| home (s2-gini) | Gini 2021; SSA median; ranks | 36.2; 38.4; 90 of 151; 14 of 44 | same (session 1) | data/raw/wdi/SI.POV.GINI | match |  |
| home (s3-openness) | openness 2025; ranks (2024) | 71.1; 107 of 172; 18 of 42 | same (session 2) | data/raw/wdi/NE.TRD.GNFS.ZS | match |  |
| home (s3-goods-balance / services) | 2023 goods and services deficits | 17.3; 8.5 | same (session 2) | WDI BoP raw files | match |  |
| home (s3-top-exports / s3-export-partners) | 2024 export shares by product and buyer | refined 17.2 crude 13.5 gold 12.0; Mali 19.2 China 15.0 India 9.9 | 17.22 13.45 12.05 (session 3); partners same (session 2) | data/clean/trade_sen_hs6.parquet | match (vs clean) | BACI raw zip not on Mac |
| home (s7-tariff-ranks) | MFN average 2025 and ranks | 12.0; 95 of 132; 10 of 36 | same (session 3) | TariffProfilesSummary_E.zip | match |  |
| home (s2-index-ranks) | 12 governance rows (WGI x6; CPI; B-READY x4; LPI) | as shown | same (sessions 1-2; LPI redone with iso2 ids) | WGI / TI / B-READY / LPI raw files | match |  |
| home finding 1 | commodity and manufacture shares; fuels 2025; broad RCAs; HS28 rank; endowments; apparel | 13.0 to 53.6; 40.6 to 20.4; 43.2; 14.9 2.3 2.2 1.11 0.23; 8 of 208 3 of 48; 4.5 0.84 145 of 173 21 of 45; 0.06 0.06 0.19 | 12.95 to 53.59; 40.635 to 20.421; 43.23 (raw Comtrade); 14.92 2.32 2.17 1.11 0.23; 8 of 208 3 of 48; endowments same (session 2); 0.058 0.059 0.193 | parquet + Comtrade raw + PWT raw | match |  |
| home finding 2 | gravity headline numbers | 8.2%; 10.5%; -1.17; -1.12 / -1.46 (class); 9.5; 4.9; 0.5% / 33%; -0.61 | same (session 3 re-estimation) | bilateral totals parquet + WDI + regions.csv | match | class benchmarks are slide values (not re-derived) |
| home finding 3 | TiVA / WB GVC / coverage | 27.0 (42 of 80; 1 of 8); 18.5; 45.5 (54 of 80; 4 of 8); -0.15 (47 of 80; 8 of 8); 68.2; 80.2 vs 50.4 | same (session 2) | OECD TiVA raw + WB GVC clean + Eora raw | match |  |
| home finding 4 | FDI headline numbers | 1.6; 6.9; 1.9; 15.6; 10.3; 8 of 144; 4 of 40; 3 of 145; 2 of 41; 20 of 192; 4 of 45; 88.2; 41.6; 37.8; 73.7; 0.10; 3.3 | same (session 3) | UNCTADstat + WDI + IMF BOP + BCEAO + IMF REO raw | match | 2025 marked preliminary (G1.4) |
| home finding 5 | oil case headline numbers | 0.4; 13.6; 28.5; -1.0; 46 of 194; 11 of 47; 8.2; 25 of 42; 4.2 to 5.7 bn; 128; 182 of 191; 45 of 46; 74.4 to 111.0; 2.2 vs 6.2; 19 / 28 months | same (session 3); live IMF DataMapper 2026-11-26 debt 79.5 120.6 136.1 127.7 unchanged | IMF / WDI / Comtrade / BACI / ANSD raw | match | IMF-basis ratios under decision D2 |

### Section 1 (96 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s1-facts-table/home | population 2025 (million) | 18.9 | 18.93 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match | 18,931,966 |
| s1-facts-table | population 1960 (million) | 3.3 | 3.341 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match |  |
| s1-facts-table | population multiple 2025/1960 | 5.7 | 5.667 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match |  |
| s1-facts-table/home | population rank world 2025 | 68 of 217 | 68 of 217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match |  |
| s1-facts-table/home | population rank SSA 2025 | 22 of 48 | 22 of 48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match |  |
| s1 note | WDI population 2025 exact | 18,931,966 | 18,931,966 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv | match |  |
| s1-facts-table/home | surface area km2 (2024) | 196710 | 196710 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match |  |
| s1-facts-table | land area km2 (2024) | 192530 | 192530 | data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json | match |  |
| s1-facts-table | density per km2 land 2024 | 96 | 96.1 | SP.POP.TOTL + AG.LND.TOTL.K2 | match |  |
| s1-facts-table | urban share 2025 % | 55.8 | 55.7672494455246 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1-facts-table | urban share 1960 % | 22.6 | 22.6143820537868 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |  |
| s1 cross | T1.6 json pop 2025 = bulk csv | 18931966.0 | 18931966 | data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json | match |  |
| s1-income-timeline | series NY.GDP.PCAP.KD SEN 1960-2025 (66 values) | 66 values | 0 differ | data/raw/wdi/NY.GDP.PCAP.KD | match | [] |
| s1-income-timeline/home | 2025 vs 1960 % | 37 | 37.47 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | 1960 level | 1151 | 1151.0 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | 2025 level | 1582 | 1582.26 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline/home | low year | 1994 | 1994 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | low value | 935 | 934.69 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | low vs 1960 % below | 19 | 18.79 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline/home | first back above 1960 after 1994 | 2010 | 2010 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | years back below after first return | 2011, 2013 | [2011, 2013] | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline/home | above since | 2014 | 2014 | NY.GDP.PCAP.KD | match |  |
| s1-income-timeline | years above 1960 level before 1994 (context) | n/a | [1961] | NY.GDP.PCAP.KD | match | context only: years before 1994 also above 1960 level |
| s1-income-timeline | event marker y values (11) | 11 values | 0 differ | NY.GDP.PCAP.KD | match | [] |
| s1-timeline-events | GDP per person + vs 1960 % for 11 events (22 values) | 22 values | 0 differ | NY.GDP.PCAP.KD | match | [] |
| s1-timeline-events | 2020 real GDP growth % | 1.3 | 1.342 | data/raw/wdi/T1.6/SEN_NY.GDP.MKTP.KD.ZG.json | match |  |
| s1-timeline-events | external debt % GNI 2005 | 35 | 35.36 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s1-timeline-events | external debt % GNI 2006 | 17 | 16.64 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s1 cross | bulk NY.GDP.MKTP.KD.ZG 2020 = T1.6 | 1.3421 | 1.3421 | data/raw/wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s1-growth-decomposition | index series Real GDP (66) | 66 values | 0 differ | NY.GDP.PCAP.KD x SP.POP.TOTL | match | [] |
| s1-growth-decomposition | index series Population (66) | 66 values | 0 differ | NY.GDP.PCAP.KD x SP.POP.TOTL | match | [] |
| s1-growth-decomposition | index series Real GDP per person (66) | 66 values | 0 differ | NY.GDP.PCAP.KD x SP.POP.TOTL | match | [] |
| s1-growth-decomposition | real GDP multiple 1960-2025 | 7.8 | 7.79 | derived | match |  |
| s1-growth-decomposition | avg real GDP growth %/yr | 3.2 | 3.209 | derived | match |  |
| s1-growth-decomposition | avg population growth %/yr | 2.7 | 2.705 | derived | match |  |
| s1-growth-decomposition/s1.md | avg per person growth %/yr | 0.5 | 0.491 | derived | match |  |
| s1-growth-decomposition | compounded NY.GDP.MKTP.KD.ZG multiple | 7.79 | 7.7899 | data/raw/wdi/NY.GDP.MKTP.KD.ZG | match |  |
| s1-phases-table | phase growth rates, end level, change (25 values) | 25 values | 0 rows differ | NY.GDP.PCAP.KD, SP.POP.TOTL | match | [] |
| s1-income-peers | 16 series NY.GDP.PCAP.KD (1003 values) | 1003 values | 0 series differ | data/raw/wdi/NY.GDP.PCAP.KD | match | [] |
| s1-income-peers | SEN/SSA 1960 % | 99 | 99.41 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | SEN/SSA 2025 % | 98 | 97.97 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | SSA gain 1960-2025 % | 39 | 39.48 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | CIV gain since 1960 % | 67 | 66.59 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | GHA gain since 1960 % | 105 | 105.36 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | MLI gain since 1967 % | 82 | 81.69 | NY.GDP.PCAP.KD | match |  |
| s1-income-peers | other West African with 1960 data | 9 | 9 | NY.GDP.PCAP.KD | match | BEN,BFA,CIV,NER,TGO,GHA,LBR,NGA,SLE |
| s1-income-peers | of them gained more than SEN | 6 | 6 | NY.GDP.PCAP.KD | match | BEN,BFA,CIV,TGO,GHA,NGA |
| s1-hdi-trend/home | HDI 2023 | 0.53 | 0.53 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend/home | SSA HDI 2023 (UNDP aggregate) | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend/home | HDI rank world 2023 | 169 of 193 | 169 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | UNDP published hdi_rank_2023 = 169.0 |
| s1-hdi-trend/home | HDI rank SSA 2023 | 27 of 48 | 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | our HDI ranks = UNDP published ranks for all 193 | 0 mismatches | 0 mismatches of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | HDI SSA rank 1990 | 20 of 31 | 20 of 31 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | HDI SSA rank 2000 | 27 of 40 | 27 of 40 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | HDI SSA rank 2010 | 29 of 47 | 29 of 47 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | HDI SSA rank 2023 | 27 of 48 | 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | SEN HDI change 1990-2023 | 0.153 | 0.153 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | SSA HDI change 1990-2023 | 0.163 | 0.163 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | HDI 1990 SEN | 0.377 | 0.377 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | gap 1990 / 2023 | 0.028 / 0.038 | 0.0280 / 0.0380 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-hdi-trend | 16 HDI series (495 values) | 495 values | 0 series differ | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | [] |
| s1-human-development-table | UNDP life exp 2023 | 68.7; 138 of 195; 6 of 48; SSA None | 68.683; 138 of 195; 6 of 48; SSA 62.506 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | expected yrs schooling | 9.1; 177 of 195; 34 of 48; SSA 10.3 | 9.143; 177 of 195; 34 of 48; SSA 10.346 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | mean yrs schooling | 2.9; 185 of 193; 41 of 48; SSA 6.2 | 2.935; 185 of 193; 41 of 48; SSA 6.163 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI pc 2021 PPP | 4202; 157 of 193; 19 of 48; SSA 4352 | 4202.031; 157 of 193; 19 of 48; SSA 4351.555 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | gap hdi_2023 | -0.038 | -0.038 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | gap eys_2023 | -1.2 | -1.2029 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | gap mys_2023 | -3.2 | -3.2289 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | gap gnipc_2023 | -150 | -149.5242 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GNI rank minus HDI rank | -12 | -12 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | UNDP's own published column? see note |
| s1-human-development-table | CIV GNI rank minus HDI rank | -21 | -21 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | GHA GNI rank minus HDI rank | -8 | -8 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | MLI GNI rank minus HDI rank | -10 | -10 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | mean years as % of region | 48 | 47.61 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1.md | expected years as % of region | 88 | 88.37 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table/s1 charts | life expectancy 2024 | 68.9 vs 62.8; 161 of 217; 6 of 48 | 68.92 vs 62.80; 161 of 217; 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN | match |  |
| s1-life-expectancy | life expectancy series (400 values) | 400 values | 0 series differ | data/raw/wdi/SP.DYN.LE00.IN | match | [] |
| s1-life-expectancy | lead over region 2000 / 2024 | 6.0 / 6.1 | 5.971 / 6.120 | data/raw/wdi/SP.DYN.LE00.IN | match |  |
| s1-human-development-table/s1 charts | adult literacy 2023 | 50.4 vs 68.4; 101 of 108; 29 of 35 | 50.36 vs 68.44; 101 of 108; 29 of 35 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | high income among the 108 | 16 | 16 | data/raw/wdi/SE.ADT.LITR.ZS + regions.csv | match |  |
| s1-literacy | SEN literacy 2011 / 2013 | 51.8 / 43.5 | 51.81 / 43.53 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | SEN literacy values 2002-2023 count | 11 | 11 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | CIV literacy 2021 | 50 | 50.0 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | GHA literacy 2021 | 76 | 76.49 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | Mali no value 2019-2023 | none | 0 | data/raw/wdi/SE.ADT.LITR.ZS | match |  |
| s1-literacy | literacy series (53 values) | 53 values | 0 series differ | data/raw/wdi/SE.ADT.LITR.ZS | match | [] |
| s1-human-development-table/s1 charts | primary gross enrollment 2024 | 85.3 vs 97.1; 173 of 191; 34 of 41 | 85.33 vs 97.10; 173 of 191; 34 of 41 | data/raw/wdi/SE.PRM.ENRR | match |  |
| s1-human-development-table/s1 charts | secondary gross enrollment 2023 | 44.1 vs 45.7; 160 of 175; 21 of 34 | 44.07 vs 45.71; 160 of 175; 21 of 34 | data/raw/wdi/SE.SEC.ENRR | match |  |
| s1-human-development-table/s1 charts | tertiary gross enrollment 2021 | 14.7 vs 9.3; 129 of 153; 11 of 27 | 14.68 vs 9.27; 129 of 153; 11 of 27 | data/raw/wdi/SE.TER.ENRR | match |  |
| s1-enrollment | enrollment bars (14 values) | 14 values | 0 differ | data/raw/wdi/SE.*.ENRR | match | [] |
| s1-enrollment | secondary 2015 / 2019 | 50.5 / 44.5 | 50.54 / 44.46 | data/raw/wdi/SE.SEC.ENRR | match |  |
| s1 takeaways | primary 2015 / 2019 | 84.9 / 83.3 | 84.90 / 83.26 | data/raw/wdi/SE.PRM.ENRR | match |  |
| s1-enrollment | missing primary years 2000-2024 | 2016-2018 | [2016, 2017, 2018] | data/raw/wdi/SE.PRM.ENRR | match |  |
| s1-enrollment | missing secondary years 2000-last (2023) | 2003, 2007, 2009, 2016-2018 | [2003, 2007, 2009, 2016, 2017, 2018] | data/raw/wdi/SE.SEC.ENRR | match |  |
| s1 takeaways | tertiary SEN 2024 | 15.3 | 15.33 | data/raw/wdi/SE.TER.ENRR | match |  |
| s1 takeaways | SSF tertiary ends | 2021 | 2021 | data/raw/wdi/SE.TER.ENRR | match |  |

### Section 2 (macro) (41 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s2-gdp-levels | all plotted values (42) | 42 values | 0 series differ | data/raw/wdi | match | [] |
| s2-gdp-peers | all plotted values (315) | 315 values | 0 series differ | data/raw/wdi | match | [] |
| s2-gdp-per-capita-usd | all plotted values (336) | 336 values | 0 series differ | data/raw/wdi | match | [] |
| s2-gdp-per-capita-ppp | all plotted values (336) | 336 values | 0 series differ | data/raw/wdi | match | [] |
| s2-real-growth | all plotted values (336) | 336 values | 0 series differ | data/raw/wdi | match | [] |
| s2-gdp-levels/home | GDP 2025 bn US$ | 37.0 | 37.007 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-levels | GDP 2025/2005 | 3.4 | 3.361 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-levels | GDP PPP 2025 bn | 103.4 | 103.429 | NY.GDP.MKTP.PP.CD | match |  |
| s2-gdp-levels | PPP / US$ 2025 | 2.8 | 2.795 | derived | match |  |
| s2-gdp-levels | years $ GDP fell while real grew | 2009, 2010, 2012, 2015 | [2009, 2010, 2012, 2015] | NY.GDP.MKTP.CD, NY.GDP.MKTP.KD.ZG | match |  |
| s2-gdp-levels | in each, CFA lost value vs US$ | all 4 | [2009, 2010, 2012, 2015] | PA.NUS.FCRF | match |  |
| s2-gdp-peers/home | GDP rank 2024 | 109 of 200; 14 of 46 | 109 of 200; 14 of 46 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers | economies with GDP 2025 | 186 | 186 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers | SEN GDP vs CIV 2025 | 37 | 0.3709 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers | SEN GDP vs GHA 2025 | 32 | 0.324 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-peers | SEN GDP vs MLI 2025 | 1.2 | 1.2307 | NY.GDP.MKTP.CD | match |  |
| s2-gdp-per-capita-usd/home | GDP pc 2025 | 1955 | 1954.71 | NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd | SSA GDP pc 2025 | 1673 | 1673.07 | NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-usd | above SSA every year since | 2023 | 2023 | NY.GDP.PCAP.CD | match | years above: [2023, 2024, 2025] |
| s2-gdp-per-capita-usd | GDP pc rank 2024 | 168 of 200; 20 of 46 | 168 of 200; 20 of 46 | NY.GDP.PCAP.CD | match |  |
| s2-gdp-per-capita-ppp/home | GDP pc PPP 2025 | 5463 | 5463.22 | NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp | PPP pc as % SSA 2025 | 94 | 94.42 | NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp | above MLI, below CIV and GHA 2025 | yes | {'SEN': 5463, 'CIV': 8209, 'GHA': 8610, 'MLI': 3503} | NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp/home | GDP pc PPP rank 2024 | 160 of 195; 20 of 46 | 160 of 195; 20 of 46 | NY.GDP.PCAP.PP.CD | match |  |
| s2-gdp-per-capita-ppp | economies with PPP pc 2025 / missing 2025 / of which richer | 185; 10; 9 | 185; 10; 9 | NY.GDP.PCAP.PP.CD | match |  |
| s2-real-growth/home | avg real growth 2005-2025 SEN | 4.4 | 4.436 | NY.GDP.MKTP.KD | match |  |
| s2-real-growth/home | avg real growth 2005-2025 SSA | 3.5 | 3.536 | NY.GDP.MKTP.KD | match |  |
| s2-real-growth | avg 2005-2015 SEN | 3.5 | 3.523 | NY.GDP.MKTP.KD | match |  |
| s2-real-growth | avg 2015-2025 SEN | 5.4 | 5.358 | NY.GDP.MKTP.KD | match |  |
| s2-real-growth/home | avg per person growth 2005-2025 | 1.7 | 1.747 | NY.GDP.PCAP.KD | match |  |
| s2-macro-ranks | SSA per person growth 2005-2025 | 0.8 | 0.837 | NY.GDP.PCAP.KD | match |  |
| s2-real-growth | population growth about | 2.6 | 2.643 | SP.POP.TOTL | match |  |
| s2-real-growth/home | avg growth rank | 45 of 183; 17 of 46 | 45 of 183; 17 of 46 | NY.GDP.MKTP.KD | match |  |
| s2-macro-ranks | avg per person growth rank | 89 of 183; 21 of 46 | 89 of 183; 21 of 46 | NY.GDP.PCAP.KD | match |  |
| s2-macro-ranks | growth 2025 and rank | 6.7 (SSA 4.1); 20 of 186; 7 of 46 | 6.68 (SSA 4.14); 20 of 186; 7 of 46 | NY.GDP.MKTP.KD.ZG | match |  |
| s2-macro-ranks | GDP, billions of current US$ 2024 | 32.2; 1,989.9; 109 of 200; 14 of 46 | 32.2; 1,989.9; 109 of 200; 14 of 46 | WDI | match |  |
| s2-macro-ranks | GDP, PPP, billions of current international $ 2024 | 94.3; 7,127.9; 102 of 195; 14 of 46 | 94.3; 7,127.9; 102 of 195; 14 of 46 | WDI | match |  |
| s2-macro-ranks | GDP per capita, current US$ 2024 | 1,739; 1,543; 168 of 200; 20 of 46 | 1,739; 1,543; 168 of 200; 20 of 46 | WDI | match |  |
| s2-macro-ranks | GDP per capita, PPP, current international $ 2024 | 5,097; 5,526; 160 of 195; 20 of 46 | 5,097; 5,526; 160 of 195; 20 of 46 | WDI | match |  |
| s2-macro-ranks | avg growth row | 4.4; 3.5 | 4.44; 3.54 | NY.GDP.MKTP.KD | match |  |
| s2-macro-ranks | avg pc growth row | 1.7; 0.8 | 1.75; 0.84 | NY.GDP.PCAP.KD | match |  |

### Section 2 (governance, indices) (80 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s2-wgi-ranks/home/s2-index-ranks | WGI Voice and Accountability 2025 row (10 cells) | 0.16 / 60.7 / 44.4 / 95 of 208 / 9 of 48 / 12 of 47 / 18 of 48 / 7 of 48 / 35 of 48 | 0.16 / 60.7 / 44.4 / 95 of 208 / 9 of 48 / 12 of 47 / 18 of 48 / 7 of 48 / 35 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 95 of 208; SSA n with score 48 |
| s2-wgi-ranks/home/s2-index-ranks | WGI Political Stability 2025 row (10 cells) | -0.17 / 62.7 / 54.2 / 137 of 215 / 16 of 48 / 19 of 47 / 29 of 48 / 9 of 48 / 48 of 48 | -0.17 / 62.7 / 54.2 / 137 of 215 / 16 of 48 / 19 of 47 / 29 of 48 / 9 of 48 / 48 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 137 of 215; SSA n with score 48 |
| s2-wgi-ranks/home/s2-index-ranks | WGI Government Effectiveness 2025 row (10 cells) | 0.25 / 57.5 / 38.1 / 89 of 213 / 6 of 48 / 10 of 47 / 12 of 48 / 7 of 48 / 41 of 48 | 0.25 / 57.5 / 38.1 / 89 of 213 / 6 of 48 / 10 of 47 / 12 of 48 / 7 of 48 / 41 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 89 of 213; SSA n with score 48 |
| s2-wgi-ranks/home/s2-index-ranks | WGI Regulatory Quality 2025 row (10 cells) | -0.26 / 51.0 / 43.2 / 124 of 213 / 10 of 48 / 8 of 47 / 8 of 48 / 9 of 48 / 30 of 48 | -0.26 / 51.0 / 43.2 / 124 of 213 / 10 of 48 / 8 of 47 / 8 of 48 / 9 of 48 / 30 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 124 of 213; SSA n with score 48 |
| s2-wgi-ranks/home/s2-index-ranks | WGI Rule of Law 2025 row (10 cells) | -0.19 / 55.5 / 45.5 / 119 of 215 / 10 of 48 / 7 of 47 / 17 of 48 / 8 of 48 / 34 of 48 | -0.19 / 55.5 / 45.5 / 119 of 215 / 10 of 48 / 7 of 47 / 17 of 48 / 8 of 48 / 34 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 119 of 215; SSA n with score 48 |
| s2-wgi-ranks/home/s2-index-ranks | WGI Control of Corruption 2025 row (10 cells) | 0.15 / 51.1 / 34.1 / 88 of 215 / 6 of 48 / 8 of 47 / 13 of 48 / 9 of 48 / 28 of 48 | 0.15 / 51.1 / 34.1 / 88 of 215 / 6 of 48 / 8 of 47 / 13 of 48 / 9 of 48 / 28 of 48 | data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx | match | score-rank 88 of 215; SSA n with score 48 |
| s2-wgi-radar | radar values (96) checked | 96 values | see any MISMATCH rows | wgi xlsx | match |  |
| s2-wgi-radar | dimensions above SSA average | 6 of 6 | 6 | wgi xlsx | match |  |
| s2-wgi-radar | ge SEN above CIV, GHA, MLI | yes | {'SEN': np.float64(57.5), 'CIV': np.float64(47.1), 'GHA': np.float64(55.1), 'MLI': np.float64(24.3)} | wgi xlsx | match |  |
| s2-wgi-radar | cc SEN above CIV, GHA, MLI | yes | {'SEN': np.float64(51.1), 'CIV': np.float64(42.5), 'GHA': np.float64(45.8), 'MLI': np.float64(29.1)} | wgi xlsx | match |  |
| s2.md | Ghana ranks above SEN on VA, PV, RQ, RL | yes | True | wgi xlsx | match |  |
| s2-wgi-rule-of-law | RL score lines (336 values) | 336 values | 0 differ | wgi xlsx | match | [] |
| s2-wgi-rule-of-law | RL SSA rank 2005 / 2025 / best year | 7 of 47 / 10 of 48 / 2005 | 7 of 47 / 10 of 48 / 2005 (7 of 47) | wgi xlsx | match | {2005: '7 of 47', 2006: '12 of 47', 2007: '11 of 47', 2008: '11 of 47', 2009: '12 of 47', 2010: '12 of 47', 2011: '11 of 48', 2012: '9 of 48', 2013: '9 of 48', 2014: '9 of 48', 2015: '9 of 48', 2016: '8 of 48', 2017: '8 of 48', 2018: '9 of 48', 2019: '8 of 48', 2020: '9 of 48', 2021: '9 of 48', 2022: '9 of 48', 2023: '10 of 48', 2024: '10 of 48', 2025: '10 of 48'} |
| s2-wgi-ranks | regional rank improved since 2005 | 4 of 6: VA, PV, GE, CC | ['Voice and Accountability', 'Political Stability', 'Government Effectiveness', 'Control of Corruption'] | wgi xlsx | match |  |
| s2-cpi-ranks | CPI table 2012-2025 (98 cells) | 14 rows | 0 rows differ | data/raw/ti_cpi/CPI2025_Results.xlsx (CPI Historical) | match | [] |
| s2-cpi-ranks | our ranks = TI published ranks, all years | 0 differences | 0 years differ [] | CPI Historical | match |  |
| s2-cpi-trend | number of countries 2012-2025 range | 168 to 182 | 168 to 182 | CPI Historical | match | {2012: 176, 2013: 177, 2014: 175, 2015: 168, 2016: 176, 2017: 180, 2018: 180, 2019: 180, 2020: 180, 2021: 180, 2022: 180, 2023: 180, 2024: 180, 2025: 182} |
| s2-cpi-trend | SEN 2025 CI | 44.1 to 47.9 | 44.07494 to 47.92506 | CPI Historical | match |  |
| s2.md | reached 44 by 2015, 43 to 46 since | 44; 43-46 | 44; 43-46 | CPI Historical | match |  |
| s2-cpi-trend/takeaways | CIV CPI 2025 | 43; 10 of 48 | 43; 10 of 48 | CPI Historical | match |  |
| s2-cpi-trend/takeaways | GHA CPI 2025 | 43; 10 of 48 | 43; 10 of 48 | CPI Historical | match |  |
| s2-cpi-trend/takeaways | MLI CPI 2025 | 28; 27 of 48 | 28; 27 of 48 | CPI Historical | match |  |
| s2-cpi-trend | CPI lines (224 values) | 224 values | 0 differ | CPI Historical | match | [] |
| s2-lpi-ranks/home | LPI 2018 Overall LPI row | 2.25 / 2.45 / 141 of 160 / 28 of 39 / 2 of 39 / 13 of 39 / 10 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 Customs row | 2.17 / 2.27 / 130 of 160 / 23 of 39 / 2 of 39 / 11 of 39 / 24 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 Infrastructure row | 2.22 / 2.20 / 118 of 160 / 18 of 39 / 2 of 39 / 9 of 39 / 14 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 International shipments row | 2.36 / 2.52 / 128 of 160 / 25 of 39 / 3 of 39 / 18 of 39 / 12 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 Logistics competence row | 2.11 / 2.39 / 149 of 160 / 32 of 39 / 1 of 39 / 10 of 39 / 17 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 Tracking and tracing row | 2.11 / 2.50 / 150 of 160 / 33 of 39 / 2 of 39 / 16 of 39 / 3 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks/home | LPI 2018 Timeliness row | 2.52 / 2.77 / 145 of 160 / 31 of 39 / 5 of 39 / 16 of 39 / 18 of 39 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks | official SEN 2018 overall rank (CSV) | 141 | session 2 redo with iso2 ids equals the shown values | data/raw/lpi/LP.LPI.OVRL.RK | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-components | rank range 2018 | 115 to 159 | session 2 redo with iso2 ids equals the shown values | LP.LPI.OVRL.RK.LB/UB | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-ranks | components below SSA avg | 5 of 6 | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-components | bars (105 values) | 105 values | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-trend | SEN global and SSA rank by edition (12 ranks) | {2007: '101 of 150', 2010: '58 of 155', 2012: '110 of 155', 2014: '101 of 160', 2016: '132 of 160', 2018: '141 of 160'}{2007: '16 of 39', 2010: '2 of 36', 2012: '17 of 38', 2014: '11 of 42', 2016: '26 of 40', 2018: '28 of 39'} | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-trend | peak 2.86 in 2010, low 2.25 in 2018, 6 editions | 2.86 / 2.25 / 6 | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-trend | LPI 2023 coverage (all / SSA) | 139 / 26 | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-lpi-trend | trend lines (105 values) | 105 values | session 2 redo with iso2 ids equals the shown values | LPI json | match | Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018) |
| s2-bready-topics/home | B-READY Pillar 1: Regulatory Framework (2025) row | 67.4 / 60.4 / 66.3 / 48 of 100 / 5 of 27 / 68.5 / 68.9 / 66.0 | 67.4 / 60.4 / 66.3 / 48 of 100 / 5 of 27 / 68.5 / 68.9 / 66.0 | data/raw/wdi/IC.BRE.P1.RF | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Pillar 2: Public Services (2025) row | 44.0 / 38.9 / 53.8 / 70 of 100 / 10 of 27 / 46.9 / 50.0 / 35.4 | 44.0 / 38.9 / 53.8 / 70 of 100 / 10 of 27 / 46.9 / 50.0 / 35.4 | data/raw/wdi/IC.BRE.P2.PS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Pillar 3: Operational Efficiency (2025) row | 56.7 / 51.7 / 59.9 / 61 of 100 / 7 of 27 / 47.9 / 51.7 / 47.5 | 56.7 / 51.7 / 59.9 / 61 of 100 / 7 of 27 / 47.9 / 51.7 / 47.5 | data/raw/wdi/IC.BRE.P3.OE | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Business Entry (2025) row | 58.6 / 60.9 / 71.8 / 77 of 100 / 14 of 27 / 69.7 / 69.2 / 41.5 | 58.6 / 60.9 / 71.8 / 77 of 100 / 14 of 27 / 69.7 / 69.2 / 41.5 | data/raw/wdi/IC.BRE.BE.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Business Location (2025) row | 49.1 / 48.7 / 59.6 / 74 of 100 / 11 of 27 / 45.2 / 58.7 / 48.6 | 49.1 / 48.7 / 59.6 / 74 of 100 / 11 of 27 / 45.2 / 58.7 / 48.6 | data/raw/wdi/IC.BRE.BL.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Utility Services (2025) row | 64.3 / 56.6 / 70.5 / 67 of 100 / 8 of 27 / 65.7 / 65.2 / 62.4 | 64.3 / 56.6 / 70.5 / 67 of 100 / 8 of 27 / 65.7 / 65.2 / 62.4 | data/raw/wdi/IC.BRE.US.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Labor (2025) row | 70.9 / 61.5 / 65.2 / 22 of 100 / 4 of 27 / 70.8 / 71.5 / 57.0 | 70.9 / 61.5 / 65.2 / 22 of 100 / 4 of 27 / 70.8 / 71.5 / 57.0 | data/raw/wdi/IC.BRE.LB.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Financial Services (2025) row | 65.8 / 58.5 / 69.0 / 69 of 100 / 9 of 27 / 56.2 / 72.0 / 60.1 | 65.8 / 58.5 / 69.0 / 69 of 100 / 9 of 27 / 56.2 / 72.0 / 60.1 | data/raw/wdi/IC.BRE.FS.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: International Trade (2025) row | 55.3 / 47.2 / 59.0 / 59 of 100 / 7 of 27 / 41.0 / 53.5 / 54.0 | 55.3 / 47.2 / 59.0 / 59 of 100 / 7 of 27 / 41.0 / 53.5 / 54.0 | data/raw/wdi/IC.BRE.IT.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Taxation (2025) row | 54.2 / 48.3 / 54.0 / 54 of 100 / 9 of 27 / 52.0 / 50.4 / 54.1 | 54.2 / 48.3 / 54.0 / 54 of 100 / 9 of 27 / 52.0 / 50.4 / 54.1 | data/raw/wdi/IC.BRE.TX.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Dispute Resolution (2025) row | 45.6 / 43.3 / 52.6 / 66 of 100 / 8 of 27 / 50.4 / 47.9 / 37.3 | 45.6 / 43.3 / 52.6 / 66 of 100 / 8 of 27 / 50.4 / 47.9 / 37.3 | data/raw/wdi/IC.BRE.DR.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Market Competition (2025) row | 43.9 / 38.7 / 50.0 / 64 of 100 / 7 of 27 / 43.2 / 34.3 / 39.1 | 43.9 / 38.7 / 50.0 / 64 of 100 / 7 of 27 / 43.2 / 34.3 / 39.1 | data/raw/wdi/IC.BRE.MC.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY Topic: Business Insolvency (2025) row | 52.9 / 39.8 / 48.2 / 42 of 100 / 6 of 27 / 50.2 / 45.9 / 42.3 | 52.9 / 39.8 / 48.2 / 42 of 100 / 6 of 27 / 50.2 / 45.9 / 42.3 | data/raw/wdi/IC.BRE.BI.OS | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY International Trade, pillar 1: regulations (2025) row | 50.2 / 50.3 / 63.4 / 79 of 100 / 14 of 27 / 48.7 / 56.2 / 67.8 | 50.2 / 50.3 / 63.4 / 79 of 100 / 14 of 27 / 48.7 / 56.2 / 67.8 | data/raw/wdi/IC.BRE.IT.P1 | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY International Trade, pillar 2: public services (2025) row | 56.7 / 42.7 / 54.0 / 45 of 100 / 5 of 27 / 50.4 / 64.7 / 38.0 | 56.7 / 42.7 / 54.0 / 45 of 100 / 5 of 27 / 50.4 / 64.7 / 38.0 | data/raw/wdi/IC.BRE.IT.P2 | match | N=100, SSA N=27 |
| s2-bready-topics/home | B-READY International Trade, pillar 3: efficiency of importing and exporting (2025) row | 59.0 / 48.5 / 59.6 / 55 of 100 / 9 of 27 / 23.8 / 39.5 / 56.4 | 59.0 / 48.5 / 59.6 / 55 of 100 / 9 of 27 / 23.8 / 39.5 / 56.4 | data/raw/wdi/IC.BRE.IT.P3 | match | N=100, SSA N=27 |
| s2-bready-pillars | pillar bars (33 values) | 33 values | 0 differ | data/raw/wdi/IC.BRE.P* | match | [] |
| s2-bready-pillars/home | B-READY SSA coverage | 27 of 48 | 27 of 48 | IC.BRE.P1.RF | match |  |
| s2-bready-pillars | pillar furthest below 100-economy average | Public Services | IC.BRE.P2.PS | IC.BRE | match | {'IC.BRE.P1.RF': np.float64(1.13), 'IC.BRE.P2.PS': np.float64(-9.82), 'IC.BRE.P3.OE': np.float64(-3.14)} |
| s2.md | beats peers on OE, trails CIV and GHA on RF and PS | yes | True | IC.BRE | match |  |
| s2-doing-business | DB 2020 row Senegal | 59.3 / 123 of 190 / 16 of 48 / 60.9 / 142 of 190 / 22 of 48 | 59.3 / 123 of 190 / 16 of 48 / 60.9 / 142 of 190 / 22 of 48 | data/raw/doing_business/*.json | match |  |
| s2-doing-business | DB 2020 row Côte d'Ivoire | 60.7 / 110 of 190 / 11 of 48 / 52.4 / 163 of 190 / 30 of 48 | 60.7 / 110 of 190 / 11 of 48 / 52.4 / 163 of 190 / 30 of 48 | data/raw/doing_business/*.json | match |  |
| s2-doing-business | DB 2020 row Ghana | 60.0 / 118 of 190 / 13 of 48 / 54.8 / 158 of 190 / 28 of 48 | 60.0 / 118 of 190 / 13 of 48 / 54.8 / 158 of 190 / 28 of 48 | data/raw/doing_business/*.json | match |  |
| s2-doing-business | DB 2020 row Mali | 52.9 / 148 of 190 / 23 of 48 / 73.3 / 95 of 190 / 7 of 48 | 52.9 / 148 of 190 / 23 of 48 / 73.3 / 95 of 190 / 7 of 48 | data/raw/doing_business/*.json | match |  |
| s2-doing-business | DB 2020 row Mauritius (best in Sub-Saharan Africa) | 81.5 / 13 of 190 / 1 of 48 / 81.0 / 73 of 190 / 4 of 48 | 81.5 / 13 of 190 / 1 of 48 / 81.0 / 73 of 190 / 4 of 48 | data/raw/doing_business/*.json | match |  |
| s2-doing-business | SSA average ease / TAB score | 51.8 / 53.6 | 51.8 / 53.6 | doing_business json | match | n=48 |
| s2-doing-business | best in SSA | Mauritius | MUS | doing_business json | match |  |
| s2-doing-business | re-rank scores of ranked = official | 0 differences | 0 | doing_business json | match |  |
| s2 takeaways | re-rank all 191 scores puts SEN at | 124 | 124 | doing_business json | match |  |
| s2-poverty-300/home | SEN 2021 rate; ranks | 17.9; 114 of 151; 11 of 44 | 17.90; 114 of 151; 11 of 44 | SI.POV.DDAY | match |  |
| s2-poverty-300/home | SSA rate 2021 | 46.2 | 46.2 | raw | match | last SSF year 2024 |
| s2-poverty-300 | plotted values | 43 values | 0 differ | raw | match | [] |
| s2-poverty-215/home | SEN 2021 rate; ranks | 9.9; 102 of 140; 7 of 40 | 9.90; 102 of 140; 7 of 40 | wdi_archive v202504 | match |  |
| s2-poverty-215/home | SSA rate 2019 | 36.7 | 36.7 | raw | match | last SSF year 2019 |
| s2-poverty-215 | plotted values | 38 values | 0 differ | raw | match | [] |
| s2-poverty-300 | SEN 2011 | 53.3 | 53.3 | SI.POV.DDAY | match |  |
| s2-poverty-300 | SEN 2018 | 19.1 | 19.1 | SI.POV.DDAY | match |  |
| s2-poverty-215 | SEN 2011 | 41.0 | 41.0 | wdi_archive | match |  |
| s2-poverty-215 | SEN 2018 | 9.2 | 9.2 | wdi_archive | match |  |
| s2-gini/home | Gini 2021; ranks; SSA median (n) | 36.2; 90 of 151; 14 of 44; 38.4 (44) | 36.20; 90 of 151; 14 of 44; 38.35 (44) | SI.POV.GINI | match |  |
| s2-gini | Gini 2018 | 38.3 | 38.3 | SI.POV.GINI | match |  |
| s2-gini | plotted values | all | 0 differ | SI.POV.GINI | match | [] |

### Section 3 (75 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s3-openness/home | all plotted values (128) | 128 values | 0 differ (4 dp) | data/raw/wdi/NE.TRD.GNFS.ZS | match | session 2 awk |
| s3-openness/home | SEN openness 2025 | 71.1 | 71.0687 | NE.TRD.GNFS.ZS | match |  |
| s3-openness | SEN 2003 / peak year | 50.8 / 79.4 in 2022 | 50.8212 / 79.3974 in 2022 | NE.TRD.GNFS.ZS | match |  |
| s3-openness | avg 2011-2024 SEN vs SSF | 63.1 vs 57.8 | 63.0953 vs 57.8405 | NE.TRD.GNFS.ZS | match | SSF series starts 2011 |
| s3-openness | latest year with at least 160 economies | 2024 | 2024 (172; 2025 has 1) | NE.TRD.GNFS.ZS + regions.csv | match |  |
| s3-openness-rank/home | SEN rank 2024 | 107 of 172; 18 of 42 | 107 of 172; 18 of 42 | NE.TRD.GNFS.ZS + regions.csv | match | aggregates excluded; 1 = most open |
| s3-openness-rank | peers 2024 | CIV 51.3 130/172 23/42; GHA 69.0 106/172 17/42; MLI 49.8 133/172 25/42 | same | NE.TRD.GNFS.ZS | match |  |
| s3-openness-rank | world / SSA median 2024 | 79.9 / 59.0 | 79.9473 / 59.015 | NE.TRD.GNFS.ZS | match |  |
| s3-exports-imports-gdp | all plotted values (92) | 92 values | 0 differ | NE.EXP.GNFS.ZS + NE.IMP.GNFS.ZS | match |  |
| s3-exports-imports-gdp | 2025 imports / exports / gap | 38.6 / 32.5 / 6.1 | 38.5808 / 32.4879 / 6.093 | NE.IMP/EXP.GNFS.ZS | match |  |
| s3-goods-balance | all plotted values (63) | 63 values | 0 differ | BX/BM/BN.GSR.MRCH.CD | match |  |
| s3-goods-balance/home | goods deficit years 2003-2023 | 21 of 21 | 21 of 21 | BN.GSR.MRCH.CD | match |  |
| s3-goods-balance/home | 2023 X / M / gap / % GDP | 5.5 / 10.8 / 5.3 / 17.3 | 5.5204 / 10.841 / 5.3206 / 17.3329 | BX/BM/BN.GSR.MRCH.CD + NY.GDP.MKTP.CD | match | WDI GDP (G1.3) |
| s3-goods-balance | widest share year | 20.2 in 2008 | 20.1774 in 2008 | BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match | widest in dollars 2023 also matches |
| s3-goods-balance | exports / imports growth 2003-2023 | 4.4x / 5.3x | 4.3932 / 5.252 | BX/BM.GSR.MRCH.CD | match |  |
| s3-services-balance | all plotted values (63) | 63 values | 0 differ | BX/BM.GSR.NFSV.CD | match |  |
| s3-services-balance/home | 2023 X / M / deficit / % GDP | 1.5 / 4.1 / 2.6 / 8.5 | 1.4804 / 4.0752 / 2.5948 / 8.4531 | BX/BM.GSR.NFSV.CD + NY.GDP.MKTP.CD | match |  |
| s3-services-balance | average balance 2003-2023; surplus years | -2.2; 0 | -2.1654; 0 | BX/BM.GSR.NFSV.CD | match |  |
| s3-goods-balance-peers | all plotted values (86) | 86 values | 0 differ | BN.GSR.MRCH.CD / NY.GDP.MKTP.CD | match | WDI GDP (G1.3) |
| s3-goods-balance-peers | peers latest | CIV 6.3 (2024); GHA 12.1 (2025); MLI 0.0 (2024) | 6.2623; 12.0794; -0.0448 | same | match |  |
| s3-services-balance-peers | all plotted values (86) | 86 values | 0 differ | (BX-BM).GSR.NFSV.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-balance-peers | peers latest | CIV -6.2; GHA -4.0; MLI -4.8 | -6.2202; -4.0095; -4.7888 | same | match |  |
| s3-current-account | all plotted values (86) | 86 values | 0 differ | BN.CAB.XOKA.GD.ZS | match |  |
| s3-current-account | deficit years; average; widest; 2023 | 21 of 21; -8.6; -19.9 (2022); -19.8 | 21; -8.5892; -19.9486 (2022); -19.7803 | BN.CAB.XOKA.GD.ZS | match |  |
| s3-current-account | goods and services gap 2023 | 25.8 | 25.786 | BN.GSR.GNFS.CD / NY.GDP.MKTP.CD | match |  |
| s3-services-share | all plotted values (86) | 86 values | 0 differ | BX.GSR.NFSV.CD / (BX.GSR.MRCH.CD + BX.GSR.NFSV.CD) | match |  |
| s3-services-share | 2003 / peak / 2023 | 31.1 / 41.5 (2007) / 21.1 | 31.1294 / 41.4902 (2007) / 21.1464 | same | match |  |
| s3-baci-vs-wdi | WDI series (merch customs + BoP) | as plotted | equal to raw | TX/TM.VAL.MRCH.CD.WT + BX/BM.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi | BACI series | as plotted | equal to data/clean/trade_peers_totals.csv | clean only (raw BACI zip not on Mac) | match |  |
| s3-baci-vs-wdi | SEN import gap 2003-2023 min/max/median | 30.8 / 56.1 / 39.8 | 30.78 / 56.08 / 39.78 | trade_peers_totals + BM.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi | SEN export gap min/max/median; within 10% | -16.9 / 26.8 / 6.2; 11 | -16.86 / 26.77 / 6.16; 11 | trade_peers_totals + BX.GSR.MRCH.CD | match |  |
| s3-baci-vs-wdi | peer median import gaps | CIV 22.2; GHA 11.2; MLI 34.2 | 22.23; 11.17; 34.23 on 2003-2024 (22.65; 10.61; 35.06 on 2003-2023) | same | match | window differs from Senegal's 2003-2023 and is not stated; includes the incomplete 2024 BACI year |
| s3-baci-vs-wdi | 2024 BACI vs customs imports; exports | 14.2 vs 11.4 (+24.4%); 6.8 vs 6.3 | 14.1657 vs 11.3890 (+24.38%); 6.8276 vs 6.3105 | trade_peers_totals + comtrade 2024 TOTAL json | match |  |
| s3-export-partners | BACI 2024 + 2013 bars (20) | 20 values | 0 differ | data/clean/trade_sen_partner_year.csv | match | clean only |
| s3-export-partners | Comtrade 2024 bars (10) | 10 values | 0 differ | data/raw/comtrade/..._2024_TOTAL_by_partner_X.json | match |  |
| s3-export-partners | bunkers share of 2024 own-report exports | 5.7 | 5.6553 | comtrade by_partner_X 2024 | match |  |
| s3-import-partners | BACI 2024 + 2013 bars (20) | 20 values | 0 differ | trade_sen_partner_year.csv | match | clean only |
| s3-import-partners | Comtrade 2024 bars (10) | 10 values | 0 differ | comtrade by_partner_M 2024 | match |  |
| s3-import-partners | China own report vs BACI 2024 | 11.8% = 1.35 vs 2.51 bn | 11.8127% = 1.3453 vs 2.5100 bn | comtrade + partner_year | match |  |
| s3-import-partners | China piece of import gap | 1.16 of 2.78 bn (42%) | 1.1647 of 2.7766 (41.9%) | same | match |  |
| s3-import-partners | partner product mixes (China 23% / 14%; RUS 86; BEL 69; NGA 94) | as text | NOT RE-DERIVED | needs trade_sen_hs6.parquet | not re-derived | parquet unreadable in session 2 |
| s3-partner-shares/home | all plotted values (132) | 132 values | 0 differ | trade_sen_partner_year.csv | match |  |
| s3-partner-shares/home | 2024 top 5 + top 10 | Mali 19.2 China 15.0 India 9.9 CHE 8.8 ESP 4.3; 73.3 | 19.19 15.05 9.86 8.81 4.31; 73.26 | partner_year | match |  |
| s3-partner-shares | Mali top destination | 20 of 22 years | 20 of 22 (FRA 2003; IND 2005) | partner_year | match |  |
| s3-partner-shares | 2003 shares China / Mali / India | 1.5 / 10.3 / 12.9 | 1.5086 / 10.2652 / 12.8648 | partner_year | match |  |
| s3-partner-shares | product mix by market (61 / 57 / 67 / 93%) | as text | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s3-import-partners | 2024 import top 5 + top 10 | China 17.7 FRA 9.1 RUS 6.7 IND 4.9 BEL 4.6; 59.9 | 17.72 9.13 6.72 4.87 4.56; 59.91 | partner_year | match |  |
| s3-export-destinations-blocs/home | all plotted values (88) | 88 values | 0 differ | partner_year + own ECOWAS/WAEMU lists + regions.csv | match |  |
| s3-export-destinations-blocs | WAEMU / ECOWAS 2024; ECOWAS 2003; ECOWAS imports | 25.9 / 33.3; 33.7; 5.5 | 25.93 / 33.33; 33.7; 5.5 | partner_year | match |  |
| s3-partner-hhi-exports | SEN series (22) | 22 values | 0.0870; 62 of 208; 8 of 48; 2013 21 of 208; 2023 78 of 208 13 of 48; median 0.1256, session 3 (node, parquet reader) | partner_year | match (vs clean) | N = World Bank economies with a region; 1 = most diversified |
| s3-partner-hhi-exports | SEN HHI 2024 / 2013 / peak / low / 2023 | 0.087 (11.5) / 0.056 / 0.105 (2022) / 0.055 (2015) / 0.093 | 0.0870; 62 of 208; 8 of 48; 2013 21 of 208; 2023 78 of 208 13 of 48; median 0.1256, session 3 (node, parquet reader) | partner_year | match (vs clean) | N = World Bank economies with a region; 1 = most diversified |
| s3-partner-hhi-exports | ranks 62/208 8/48; 2013 21/208; 2023 78/208 13/48; median 0.126; peer series | as shown | 0.0870; 62 of 208; 8 of 48; 2013 21 of 208; 2023 78 of 208 13 of 48; median 0.1256, session 3 (node, parquet reader) | needs trade_bilateral_totals.parquet | match (vs clean) | N = World Bank economies with a region; 1 = most diversified |
| s3-partner-hhi-imports | SEN series (22); 2024 0.060 (16.7) | 22 values | 0.0600; 19 of 208; 1 of 48; 2023 18 of 208 2 of 48; median 0.1252; Ghana 2024 0.247, session 3 (node, parquet reader) | partner_year | match (vs clean) | Ghana 2024 0.247 reflects BACI import partners falling from 206 to 113 (incomplete year), not flagged on the chart |
| s3-partner-hhi-imports | ranks 19/208 1/48; 2023 18/208 2/48; median 0.125; peer series | as shown | 0.0600; 19 of 208; 1 of 48; 2023 18 of 208 2 of 48; median 0.1252; Ghana 2024 0.247, session 3 (node, parquet reader) | needs parquet | match (vs clean) | Ghana 2024 0.247 reflects BACI import partners falling from 206 to 113 (incomplete year), not flagged on the chart |
| s3-concentration-table | SEN row | 0.087 Mali 19.2 34.2 165; 0.06 China 17.7 166 | same | partner_year + trade_peers_totals | match |  |
| s3-concentration-table | partner counts peers | CIV 152/195; GHA 125/113; MLI 107/88 | same | trade_peers_totals.csv | match |  |
| s3-concentration-table | peer HHIs / top partners / ranks | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s3-concentration-table | Mali 2024 vs 2023 BACI exports | 1.26 vs 8.84 bn (14%) | 1.2642 vs 8.8444 (14.3%) | trade_peers_totals.csv | match |  |
| s3-fuel-export-share | BACI series (44) | 44 values | 0 differ | data/clean/trade_sen_fuels_hs27.csv | match | clean only |
| s3-fuel-export-share | fuels 2003 / 2023; refined share of fuels 2023 | 8.2 / 18.7; 96.9 | 8.150 / 18.709; 96.93 | trade_sen_fuels_hs27.csv | match |  |
| s3-fuel-export-share/home | crude 2024 bn and share; fuels 2024 | 0.92 bn 13.5%; 31.0% | 0.9186 bn 13.454%; 31.036% | trade_sen_fuels_hs27.csv | match |  |
| s3-top-exports/home | HS 2710 share 2024 | 17.2 | 40 table cells and the top-10 list re-derived, session 3 (node, parquet reader); 7108 = 12.05; top 10 = 67.04 | trade_sen_fuels_hs27.csv + trade_peers_totals | match (vs clean) | BACI raw zip not on Mac |
| s3-top-exports/home | HS 7108 12.0; top 10 = 67.0; 2003 HS2809 11.0; 2013 HS7108 15.2 | as shown | 40 table cells and the top-10 list re-derived, session 3 (node, parquet reader); 7108 = 12.05; top 10 = 67.04 | needs parquet | match (vs clean) | BACI raw zip not on Mac |
| s3-fuel-export-share | Comtrade series (5) | 32.711 43.23; 0.495 12.105 26.374 | same | comtrade HS2709-2711 + TOTAL + AG2 json | match |  |
| s3-fuel-exports-comtrade | 9 bars | as plotted | 0 differ | comtrade HS2709-2711 json 2023-2025 | match |  |
| s3-fuel-exports-comtrade | 2025 crude bn / share / tonnes; refined; HS2711 | 2.63 / 26.4% / 5.12 Mt; 1.46; 0.01 to 0.21 bn; 6.9 m (2023) 11.0 m (2024) | 2.6306 / 26.374% / 5.1199 Mt; 1.4604; 0.0110 to 0.2086; 6.946 m; 10.960 m | comtrade json | match |  |
| s3-fuel-export-share/home | all fuels 2025 own report | 43.2 | 43.23 (HS 27 chapter 4.3117 / 9.9740) | comtrade AG2 + TOTAL 2025 | match | HS 2709+2710+2711 alone = 43.11 |
| s3-structure-2025-comtrade | Comtrade 2024 + 2025 bars (12) | 12 values | 0 differ | comtrade AG2 json + config/product_groups.csv | match |  |
| s3-structure-2025-comtrade | fuels and mining 2025 / 2024; total exports 2025 | 66.1 / 57.4; 10.0 bn | 66.13 / 57.37; 9.974 bn | comtrade AG2 + TOTAL | match |  |
| s3-structure-2025-comtrade | largest BACI vs Comtrade gap 2024 | 3.8 (fuels and mining) | 3.78 (57.37 vs chart's BACI 53.589) | comtrade + chart BACI bar | match | BACI side not re-derived |
| s3-export-structure/home | broad-group shares 2003-2024 (53.6 / 17.9 / 12.9 / 9.4 / 6.2; 13.0 in 2003) | as shown | 132 points re-derived, session 3 (node, parquet reader); 2003 fuels and mining 12.95 | needs parquet | match (vs clean) |  |
| s3-import-structure | import broad groups 2024 (46.2 / 26.8 / 19.1 / 6.3) | as shown | 132 points re-derived, session 3 (node, parquet reader) | needs parquet | match (vs clean) |  |
| s3-composition-shift-table | fuels HS27 2024 31.0; other rows | 31.0; as shown | 31.036; NOT RE-DERIVED | fuels file; parquet | partial |  |
| s3-commodity-shift/home | manufactures 40.6 to 20.4; peers 18.7 / 6.1 / 19.3; Mali 2003 95.3 / HS52 84.1 | as shown | SEN 40.635 (2003) to 20.421 (2024) match, session 3 (node, parquet reader); peer series and Mali HS52 not re-derived | needs parquet | partial |  |
| s3-top-imports | HS 2710 18.4; 2709 5.4; 1006 3.9; top 10 40.3 | as shown | 40 table cells and the top-10 list re-derived, session 3 (node, parquet reader); top 10 = 40.31 | needs parquet | match (vs clean) |  |

### Section 4 (30 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s4-capital-per-worker/home | SEN capital per worker 2023; ranks | 39,760; 145 of 173; 21 of 45 | 39,760.3; 145 of 173; 21 of 45 | data/clean/macro_pwt.csv (SEN checked against data/raw/pwt/pwt110.xlsx sheet3) | match | WB economies only (region not blank); MSR and TWN out |
| s4-capital-per-worker | world / SSA median; ratios | 199,425 / 35,283; 0.20 / 1.13 | 199,424.7 / 35,282.9; 0.199 / 1.127 | macro_pwt.csv | match |  |
| s4-capital-per-worker | 15 country bars | 15 values | 0 differ | macro_pwt.csv | match |  |
| s4-capital-per-worker-trend | 315 index points; growth 2003-2023 SEN/CIV/GHA/MLI | 69 / 101 / 42 / 166% | 69.1 / 101.3 / 42.4 / 165.6% | macro_pwt.csv rnna_per_emp (SEN raw rnna/emp 23556.2 to 39825.6) | match |  |
| s4-abundance-ratios/home | labour / capital / human ratios SEN CIV GHA MLI SSA | 4.52 0.84 2.89; 2.84 0.54 1.84; 2.73 0.59 2.70; 5.38 0.34 2.97; 4.01 0.95 2.95 | 4.517 0.842 2.889; 2.839 0.536 1.843; 2.727 0.590 2.701; 5.380 0.342 2.968; 4.013 0.953 2.945 | macro_pwt.csv (emp cn cgdpo hc) | match | world = 173 economies (143 with hc) as the note says; other 11 bar groups not compared |
| s4-endowments-table | human capital 2023 SEN CIV GHA MLI; medians; ranks | 1.72 1.74 2.66 1.48; 1.91 / 2.86; 134 of 144; 27 of 37 | 1.717 1.743 2.659 1.481; 1.910 / 2.860; 134 of 144; 27 of 37 | macro_pwt.csv (SEN hc 1.71726 = raw xlsx) | match |  |
| s4-resource-rents | 323 plotted points | 323 values | 0 differ | NY.GDP.TOTL.RT.ZS (raw) | match |  |
| s4-resource-rents/home | rents 2021 SEN; ranks | 4.4; 73 of 197; 33 of 46 | 4.4016; 73 of 197; 33 of 46 | NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents | world / SSA / CIV / GHA / MLI 2021 | 3.1 / 10.0 / 4.7 / 13.3 / 18.4 | 3.061 / 10.042 / 4.735 / 13.347 / 18.418 | NY.GDP.TOTL.RT.ZS | match |  |
| s4-resource-rents | SEN minerals / forests / gas / oil 2021; series ends 2021 | 2.9 / 1.5 / 0.0026 / 0.0; 2021 | 2.8957 / 1.5033 / 0.00260 / 0.00000; 2021 | NY.GDP.MINR/FRST/NGAS/PETR.RT.ZS | match |  |
| s4-endowments-table | adult literacy SEN (year); ranks; CIV GHA MLI SSA World | 50 (2023); 110 of 119; 31 of 39; 50 76 36 69 88 | 50.36 (2023); 110 of 119; 31 of 39; 50.00 76.49 35.63 68.69 87.74 | SE.ADT.LITR.ZS (raw) | match | latest value from 2016 on |
| s4-endowments-table/home | fuel share 2024 SEN | 31.0 | 31.036 | trade_sen_fuels_hs27.csv | match |  |
| s4-endowments-table | fuel share CIV GHA MLI; SSA median 4.2; world median 5.1; ranks 40 of 208 and 10 of 48 | as shown | NOT RE-DERIVED | needs trade_world_hs2.parquet | not re-derived |  |
| s4-fuel-share | SEN and World series (44) | 44 values | 0 differ | trade_sen_fuels_hs27.csv; trade_world_hs2_world_totals.csv | match | peer series need parquet |
| s4-fuel-share | crude exports 2024 vs 2023 | 919 vs 18 million | 918.6 vs 17.5 million | trade_sen_fuels_hs27.csv | match |  |
| s4-rca-fuels-effect | 20 bars (with and without fuels) | 20 values | 0 differ | gap_2024 file (SEN HS2 BACI 2024) + world HS2 totals | match | clean only |
| s4-rca-fuels-effect | world fuel share 2024; factor 2023 / 2024; cut 21% vs 5% | 13.1; 0.95 / 0.79; 21 / 5 | 13.125; 0.9492 / 0.7938; 20.6 / 5.1 | same | match |  |
| s4-rca-fuels-effect | non-fuel exports 2023 / 2024 | 4,866 / 4,709 million | 4,865.5 / 4,708.6 | trade_peers_totals + fuels file | match |  |
| s4-rca-fuels-effect | BACI world exports 2024 vs WDI WTO-based total | 7.0% below | 7.05% below | trade_world_hs2_world_totals.csv + TX.VAL.MRCH.CD.WT (WLD) | match |  |
| s4-top5-rca/home | 2024 RCA HS67 / 25 / 03 / 28 / 12 | 31.35 / 21.53 / 10.98 / 8.46 / 8.07 | all 5 rows x 7 columns re-derived (RCA 2024/2023/2014, share, ranks of 208 and 48), session 3 (node, parquet reader) | gap_2024 + world HS2 totals | match (vs clean) | N = World Bank economies with a region |
| s4-top5-rca | top five share; HS67 share; HS28 share 2024 | 25%; 1.2%; 6.7% | all 5 rows x 7 columns re-derived (RCA 2024/2023/2014, share, ranks of 208 and 48), session 3 (node, parquet reader) | same | match (vs clean) | N = World Bank economies with a region |
| s4-top5-rca/home | ranks among 208 / 48 (2/1 8/3 25/5 8/3 15/9) | as shown | all 5 rows x 7 columns re-derived (RCA 2024/2023/2014, share, ranks of 208 and 48), session 3 (node, parquet reader) | needs trade_world_hs2.parquet | match (vs clean) | N = World Bank economies with a region |
| s4-rca-senegal-trend | 2024 broad groups (5) | 2.04 10.98 2.83 0.91 0.21 | 2.039 10.976 2.827 0.909 0.211 | gap_2024 + world totals + config/product_groups.csv | match |  |
| s4-rca-senegal-trend/home | 2013 and 2023 values (fish 26.6 to 14.9; fuels and mining 1.3 to 2.3; etc.) | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s4-rca-shift-table | RCA 2024 column (27 rows) | 27 values | 0 differ | gap_2024 + world HS2 totals | match |  |
| s4-rca-shift-table | chapters above 1 in 2024 and coverage | 23; 89% | 23; 89.4% | same | match | 2013 and 2023 counts (30; 27) and coverage (83; 91) not re-derived |
| s4-rca-heatmap/home | 2023 chapter RCAs SEN and peers | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s4-rca-broad-groups/home | 2023 broad groups (14.9 / 2.3 / 2.2 / 1.11 / 0.23; apparel 0.06 0.06 0.19; peers) | as shown | 96 points (Senegal, 14 West African economies, SSA as one exporter) re-derived, session 3 (node, parquet reader) | needs parquet | match (vs clean) |  |
| s4-top5-peers | 2023 top fives and shares (gold 57.0% of Ghana and 86.9% of Mali) | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s4-chapter-detail | HS27 97% refined (2023) | 97 | 96.93 | trade_sen_fuels_hs27.csv | match | other within-chapter shares need trade_sen_hs6.parquet |

### Section 5 (29 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s5-foreign-content-share/home | SEN backward 2022; ranks; medians | 27.0; 42 of 80; 1 of 8; 27.4 / 13.4 | 27.000; 42 of 80; 1 of 8; 27.41 / 13.36 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv (EXGR_FVA) | match | 80 economies = 98 areas minus 18 aggregates |
| s5-rank-table/home | SEN forward 2022; ranks; medians | 18.5; 51 of 80; 7 of 8; 21.6 / 30.7 | 18.530; 51 of 80; 7 of 8; 21.59 / 30.68 | TiVA FEXGR_DVA | match |  |
| s5-rank-table/home | SEN participation 2022; ranks; medians | 45.5; 54 of 80; 4 of 8; 50.1 / 44.9 | 45.530; 54 of 80; 4 of 8; 50.14 / 44.93 | TiVA | match |  |
| s5-rank-table | CIV backward / forward / participation and ranks | 16.2 (60/80 4/8); 22.3 (39/80 6/8); 38.5 (67/80 7/8) | 16.215 (60 4); 22.306 (39 6); 38.521 (67 7) | TiVA | match |  |
| s5-participation-sen-civ | 1995 values; rank 1995; low year; years backward above forward | 23.4 / 36.0; 35 of 80; 33.5 in 2016; 28 of 28 | 23.407 / 35.992; 35 of 80; 33.542 in 2016; 28 | TiVA | match |  |
| s5-participation-sen-civ | all points (112) | 112 values | 0 differ | TiVA | match |  |
| s5-foreign-content-share | all points incl. both medians (112) | 112 values | 0 differ | TiVA | match |  |
| s5-value-added-vs-gross | 2022 EXGR / FVA / DVA; 1995 DVA; growth | 6,593 / 1,780 / 4,813; 787; 6.4x | 6,593.4 / 1,780.2 / 4,813.1; 786.8; 6.42 | TiVA mainlv_total | match |  |
| s5-value-added-vs-gross | all points (56) | 56 values | 0 differ | TiVA mainlv_total | match |  |
| s5-sources-disagree | 2015 TiVA 20.0 / 16.5 / 36.5; Eora 11.8 / 32.0 / 43.8; gap 7.3 | as shown | 19.987 / 16.478 / 36.465; 11.85 / 31.96 / 43.81; 7.34 | TiVA + data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-sources-disagree | coverage 2015 TiVA 80.2 / Eora 50.4; 2022 TiVA 88.9 / WB 84.1 | as shown | 80.2 / 50.4; 88.9 / 84.1 | TiVA + Eora + NE.EXP.GNFS.CD (raw) | match |  |
| s5-ssa-participation | 8 economies (27 bars incl. median) | as shown | 0 differ (COD 61.26; NGA 57.04 fwd 47.77; ZAF 50.30 ...) | TiVA | match |  |
| s5-sectors-table | 10 industries x 5 columns | as shown | 0 differ (e.g. C19 9.35% / 68.19%; top 10 = 78.2497%) | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv + mainsh | match | base-industry list from clean gvc_sector.csv labels |
| s5-sectors-foreign-content | 20 bars | as shown | 0 differ | TiVA industry files | match |  |
| s5-forward-foreign-industries | 8 industries + total; 50.1% of 18.53 | 2.12 1.65 1.58 ...; 50.1 | 2.121 1.653 1.584 ...; 50.11 | TiVA mainsh_industry FEXGR_DVA by foreign activity | match |  |
| s5-eora-peers/home | 2015 GHA 51.6 (8.6 + 43.0); SEN 43.8; CIV 42.1; MLI 35.2 (11.5 + 23.6) | as shown | 51.59 (8.59 + 43.01); 43.81; 42.07; 35.18 (11.5477 + 23.63) | Eora raw | match |  |
| s5-eora-peers | ranks 2015 SEN 109/174 25/37; GHA 76 14; MLI 155 36; CIV 122 30 | as shown | same (SSA 37 incl. Somalia whose regions.csv name differs) | Eora raw + regions.csv | match |  |
| s5-eora-peers | all points (104); 2018 nowcast 11.1 / 31.3 / 42.3 | as shown | 0 differ; 11.06 / 31.27 / 42.33 | Eora raw | match |  |
| s5-eora-peers-split | 12 bars | as shown | 0 differ | Eora raw | match |  |
| s5-export-coverage | ranges and averages (Eora SEN 43.5-68.3; GHA 26.8-48.1 avg 38.5; MLI 15.6-27.6 avg 19.9; TiVA 78.2-90.1 avg 81.7) | as shown | SEN max 68.354 (2001) rounds to 68.4; all others equal | Eora raw + TiVA + NE.EXP.GNFS.CD | MISMATCH | double rounding: clean file holds 68.35 then rounded to 68.3; 0.1 point; text in content/s5.md and takeaways |
| s5-export-coverage | all points (160) | 160 values | 5 differ by 0.1 (double rounding) | same | MISMATCH | e.g. CIV TiVA 2002 79.9497 shown 80.0; SEN Eora 2001 68.354 shown 68.3; CIV Eora 1992 42.748 shown 42.8; MLI Eora 1994 21.848 shown 21.9 |
| s5-eora-gap-check | Eora totals; WDI exports; coverage; BACI totals | as shown | 2031 / 6247 / 4484 / 552; 4031 / 12533 / 16725 / 3152; 50.4 49.8 26.8 17.5; 3099 / 14389 / 15261 / 3600 | Eora raw + NE.EXP.GNFS.CD + trade_peers_totals.csv | match |  |
| s5-eora-gap-check | BACI HS71 gold 2015 (356 / 785 / 7113 / 3087) | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |
| s5-forwardness-country | all points (108) | 108 values | 0 differ | data/clean/gvc_wb_country_year.csv (raw WITS GVC zip not on Mac) | match | clean only |
| s5-forwardness-country/home | SEN -0.15 rank 47 of 80 and 8 of 8; CIV 0.22 18 of 80 5 of 8 | as shown | -0.1521 49 of 82 with WLD and ROW; 47 of 80 without them; CIV 0.2190 18 of 80 | gvc_wb_country_year.csv | match |  |
| s5-forwardness-country | range 1995-2022; negative years; 2015; Eora range and 2015 | -0.33 to -0.1; 28; -0.12; 0.19 to 0.5; 0.46 | -0.3320 to -0.0990; 28; -0.1184; 0.1895 to 0.5002; 0.4636 | gvc_wb_country_year.csv | match |  |
| s5-wb-sectors-table | whole economy 37.2 (19.6 / 13.9 / 3.6); 2321 of 6240 (94.6% of TiVA); rank 54 of 80 4 of 8 | as shown | 37.19 (19.61 / 13.95 / 3.64); 2320.8 of 6240.0 (94.64%); 54 of 80 4 of 8 | gvc_wb_country_year.csv | match |  |
| s5-wb-sectors-table/s5-forwardness-sectors | 19 sector rows; top three 430 / 366 / 266 = 45.8%; metal ores 68.4 / 56.4 / 0.76; refinery 50.8 / -0.73; 10 up 8 down 1 middle | as shown | 430.3 / 365.8 / 265.9 = 45.76%; 68.35 / 56.41 / 0.7625; 50.78 / -0.7301; same split | data/clean/gvc_wb_sector.csv | match | clean only |
| s5 note | BACI HS 72-73 2022 = 2.91% / USD 204 million | as shown | NOT RE-DERIVED | needs parquet | not re-derived |  |

### Section 6 (41 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s6-rank-table/s6/home | FDI inflows % GDP 2024; ranks rule/SSA rule/all/SSA all | 10.3; 8 of 144; 4 of 40; 20 of 192; 4 of 45 | 10.316; 8 of 144; 4 of 40; 20 of 192; 4 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/NY.GDP.MKTP.CD + SP.POP.TOTL | match | UNCTAD USD / WDI GDP; rule = pop >= 1m in rank year and not one of 24 named centres |
| s6-rank-table/s6 | FDI inflows % GDP 2023 (peak); ranks | 15.6; 3 of 145; 2 of 41; 9 of 193; 2 of 46 | 15.6045; 3 of 145; 2 of 41; 9 of 193; 2 of 46 | same | match |  |
| s6-rank-table/s6 | FDI inflows % GDP 2025 preliminary; ranks | 0.10; 127 of 142; 36 of 40; 163 of 182; 41 of 45 | 0.0988; 127 of 142; 36 of 40; 163 of 182; 41 of 45 | same | match | marked preliminary (G1.4) |
| s6-rank-table/s6 | avg 2015-2024; ranks | 6.9; 8 of 143; 3 of 40; 24 of 189; 5 of 45 | 6.9199; 8 of 143; 3 of 40; 24 of 189; 5 of 45 | same | match | mean of yearly ratios; only economies with all 10 years |
| s6-rank-table/s6 | avg 2016-2025; ranks | 6.7; 11 of 141; 5 of 40; 25 of 180; 7 of 45 | 6.6996; 11 of 141; 5 of 40; 25 of 180; 7 of 45 | same | match |  |
| s6-rank-table/s6 | inward stock % GDP 2024; ranks | 64.1; 35 of 144; 10 of 41; 66 of 191; 13 of 46 | 64.130; 35 of 144; 10 of 41; 66 of 191; 13 of 46 | same | match |  |
| s6-rank-table/s6 | outward stock % GDP 2024; ranks | 3.5; 86 of 129; 12 of 32; 116 of 168; 14 of 35 | 3.4532; 86 of 129; 12 of 32; 116 of 168; 14 of 35 | same | match |  |
| s6-rank-table/s6 | outflows avg 2015-2024; ranks | 0.36; 71 of 124; 11 of 31; 91 of 161; 12 of 35 | 0.3604; 71 of 124; 11 of 31; 91 of 161; 12 of 35 | same | match |  |
| s6-outflows-gdp/s6 | outflows 2024 alone rank (rule) | 81 of 131; 17 of 35 | 81 of 131; 17 of 35 | same | match |  |
| s6-rank-table/s6 | greenfield value % GDP 2016-2025; ranks | 3.6; 37 of 142; 16 of 41; 47 of 178; 18 of 46 | 3.575; 37 of 142; 16 of 41; 47 of 178; 18 of 46 | data/raw/unctad_wir/wir26_tab14.xlsx + WDI GDP | match | sum of value / sum of GDP; all 10 years required |
| s6-rank-exclusions | rule effect 2024: 12 above SEN removed; 48 = 41 pop + 7 centres | 12; 48; 41; 7 | 12 (VCT CYM MLT GRD SGP SUR PLW ATG GUY LUX HKG MDV); 192-144=48 | same | match |  |
| s6-inflows-gdp | 382 plotted points incl. SSA sum/sum | 382 points | 0 differ | UNCTADstat + WDI GDP | match | SSA 45 economies in 2024 and 2025 as noted |
| s6-inward-stock-gdp | 384 plotted points | 384 points | 0 differ | same | match |  |
| s6-outflows-gdp | 335 plotted points | 335 points | 0 differ | same | match |  |
| s6-outward-stock-gdp | 323 plotted points | 323 points | 0 differ | same | match |  |
| s6 text | avg 2003-2014; SSA 2015-2024; peers 2015-2024 | 1.6; 1.9; CIV 1.7 GHA 4.0 MLI 2.8 | 1.576; 1.888; 1.667 3.973 2.762 | same | match |  |
| s6-inflows-usd | USD 2003; 2023; 2024; fall; 2025 | 52.5; 4790.0; 3318.7; 31%; 36.6 | 52.495; 4789.997; 3318.671; 30.7%; 36.577 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inflows-usd | IMF REO net FDI 2025 | 3.3 | 3.311 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |  |
| s6 notes | UNCTAD vs WDI BoP: max gap 2005; agree within 0.1% from 2012 | 123.4; 2012-2025 | 123.356 (2005); 2011 gap 0.131% and 2012+ under 0.01% | UNCTADstat + data/raw/wdi/BX.KLT.DINV.CD.WD | match |  |
| s6 notes | UNCTAD own % GDP differs >= 0.05 only 2019-2024; 2023 13.7 | 2019-2024; 13.7 | 2019-2024; 13.666 | UNCTADstat | match |  |
| s6-inflows-by-instrument | 63 IMF points 2003-2023 | 63 points | 0 differ | data/raw/imf/imf_bop_di_flows.csv (L_NIL_T) | match |  |
| s6-inflows-by-instrument | debt share 2003-2014; 2023; 2024; 2019-2023 debt vs equity | 3.8; 88.2; 84.2; 11.1 bn vs 1.6 bn | 3.76; 88.18; 84.21; 11.081 vs 1.593 | IMF BOP + BCEAO 2024 annex p.56-57 | match |  |
| s6-inflows-by-instrument | 2024 bars from BCEAO (XOF / WDI rate 606.3453) | 428.7222; 95.1829; 2794.7663 | 259953.7/606.3453=428.72; 57713.7/..=95.18; 1694593.4/..=2794.77 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.56-57 | match |  |
| s6-inflows-by-instrument | 2023 cross-check BCEAO vs IMF | 4790.0 vs 4790.0 | (343399.7+2562067.4)/606.5698=4789.99 | BCEAO p.56-57 + WDI PA.NUS.FCRF | match |  |
| s6-flows-by-sector | 6 text sectors bn XOF and shares | 406.3 354.8 298.1 222.1 159.5 125.7; 24.0 20.9 17.6 13.1 9.4 7.4 | same values in BCEAO text p.44; shares of 1694.6 re-derive | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.44 | match |  |
| s6-flows-by-sector | fishing; services | 94.4 (5.6); 33.7 (2.0) | sum of eight = 1694.6 | BCEAO chart 22 p.45 (image) | untraceable by code | read by eye from a chart picture; only the sum check is reproducible |
| s6-flows-by-sector | debt total; share of gross; net FDI | 1694.6; 84.2; 1963.1 | 1694593.4; 84.21 of 2012260.8; -1963116.8 | BCEAO p.56-57 | match |  |
| s6-fdi-motives | resource; market; unclear; unassigned | 41.6; 37.8; 13.1; 7.6 | 41.57; 37.77; 13.11; 7.56 | BCEAO p.44 + chart 22 | match |  |
| s6-waemu-stock-by-sector | 2021 / 2022 / 2023 shares (8 series) and debt 38.1 to 49.9 | 35.7/36.8/52.6 ...; 38.1; 49.9 | same words in BCEAO regional reports; other = 100 - named | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021-2024.pdf | match | 2024 edition repeats end-2023 shares verbatim |
| s6-waemu-stock-by-sector | SEN share of bloc gross FDI inflows 2021; 2022 | 50.2; 48.1 | 50.2; 48.1 | regional reports 2021 p.28 and 2022 | match |  |
| s6-debt-share-stock | 68 IIP points SEN to 2021 and peers | 68 points | 0 differ | data/raw/imf/imf_iip_di_positions.csv | match | GHA 2025 = 2024 in raw |
| s6-debt-share-stock | SEN 2022; 2023; 2024; 207.3bn gap | 65.8161; 71.6474; 73.731; 207.3 | 65.8161 (DIP O); 71.647; 73.731; 207307.9 m | DIP + BCEAO 2024 p.64 | match |  |
| s6-stock-by-source | 2022 own report shares; unattributed; hubs | UK 19.9 AUS 17.2 FRA 15.1 NLD 9.7; 17.4; 15.6 | 19.92 17.19 15.06 9.70; 17.36 (TX983); 15.57 | data/raw/imf/imf_dip_SEN_all_indicators.csv (O) | match |  |
| s6-stock-by-source | 2024 partners: FRA; MUS; AUS; UK | 55.2; 19.5; 0.6 m; confidential | 55.22; 19.52; 0.6217; status C | DIP SCC | match |  |
| s6-stock-source-mirror | 14 rows incl. totals 12074.4 vs 4540.2 and NLD 18.1 | all rows | all rows and ratios | DIP O and SCC 2022 | match |  |
| s6-stock-source-trend | UK 769->2405; AUS 60->2075; FRA 546->1818 (44.5->15.1); NLD 1171; MUS 541 | as shown | 769.1->2405.0; 60.0->2075.4; 546.5->1818.2; 1171.0; 540.6 | DIP O | match |  |
| s6-outward-destinations | own 2022 total; SSA share; WAEMU/ECOWAS share; partners 2024 total | 925.5; 80; 61; 1157.9 | 925.5; 79.85; 61.25; 1157.9 | DIP OTWD O/SCC | match | 28 bars match |
| s6-outward-destinations | outward greenfield 2016-2025; net M&A purchases | 12 projects 75.0 m; 4 deals 43.3 m | 12; 75.0; 4; 43.32 | wir26_tab13/16/06/08.xlsx | match |  |
| s6-greenfield-ma | 2016-2025 projects; value; net deals; value; peak year; positive years | 134; 9.5 bn; 17; 0.6 bn; 2019 2112; 5 of 23 | 134; 9519.0; 17; 596.2; 2112.02; 5 | wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers | CIV / GHA / MLI / SSA rows | 270 11640 1.7 24 -44 11.2; 333 30719 4.1 13 -95 25.6; 21 2199 1.0 9 -12 2.3; 5328 537328 806 27466 6.6 | 270 11640.5 1.677 24 -44.4 11.25; 333 30719.4 4.076 13 -94.8 25.62; 21 2199.4 0.983 9 -11.9 2.33; 5328 537328.4 806 27466.4 6.61 | WIR xlsx + WDI GDP | match | 11.25 shown 11.2 (half-even) |
| s6-outflows-gdp/s6 | outflows 2024 USD; share of inflows | 81.0; 2.4 | 81.05; 2.44 | UNCTADstat | match | 81.05 shown 81.0 (half-way case) |

### Section 7 (25 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s7-tariff-ranks/s7/home | MFN simple avg all 2025; ranks; tie; medians | 12.0; 95 of 132; 10 of 36; 15/14; 7.7 / 12.0 | 12.0; 95 of 132; 10 of 36; 15/14; 7.70 / 12.00 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip (Summ_all) | match | 1 = lowest; EU one row; 12 SSA without value as listed |
| s7-tariff-ranks | ag 15.7; non-ag 11.5; ranks; ties; medians | 84 of 132 12 of 36 (14/13) 12.3/15.7; 97 of 132 11 of 36 (13/13) 7.0/11.5 | same | Summ_ag / Summ_nonag | match |  |
| s7-tariff-ranks | weighted 9.2 (2024); ranks; median | 77 of 111; 11 of 30; 6.6 / 10.2 | 77 of 111; 11 of 30; 6.60 / 10.20 | TradeSummary_E.zip | match |  |
| s7-tariff-ranks | peaks 38.6; ranks; medians | 106 of 132; 13 of 36; 10.8 / 38.6 | same | Summ_all col 11 | match |  |
| s7-tariff-ranks | binding 100; ranks; ties; medians | 1 of 138; 1 of 41; 68/11; 99.9 / 38.9 | same | Summ_all col 3 | match |  |
| s7-bound-applied/s7-tariff-peers | peers binding and weighted | CIV 33.6 8.3; GHA 14.9 10.0; MLI 40.0 10.4 | same | summary xlsx | match |  |
| s7-cet-bands | 20 band shares and 43.8 / 10.8 / 0.5 | as shown | identical | data/raw/wto_tariff_profiles/SN_e.pdf part A.1 | match |  |
| s7-bound-applied | 115 tariff lines above binding | 115 | 115 | data/raw/wto/t17_wto_tpr_..._s362-07_e.pdf p.22 | match |  |
| s7-market-access | 10 market rows and weighted summary 4612 / 6.6 / 0.1 / 97 | as shown | identical after decoding the substituted digits; weighted 6.583 / 0.127 / 97.35 | SN_e.pdf part B | match | market names not decodable (font without Unicode map) |
| s7-ntm-chapters | SEN chapters total 2575; SPS 50%; TBT 4%; E 21 (0.8%); C 729; P 427; CIV and GHA rows | as shown | identical | data/raw/wits_ntm/wits_ntm_dataavailability.html | match |  |
| s7-ntm-coverage | 48.3 / 28.77 / 32.94 / 10.49; CIV 21.87; GHA 51.34 | as shown | identical | wits_ntm_summary_SEN/CIV/GHA.html | match |  |
| s7-ntm-sectors | 15 sectors x 2 | as shown | identical | wits_ntm_summary_SEN.html | match |  |
| s7-bits-table/timeline | 21 of 29; 28 partners; 10 ECA; 11 signed <= 1997; 9 in 2000s; none since 2015; Canada 2016; median 2.8 y | as shown | 21/29; 28; 10; 11; 9; 2015; 2016; 2.845 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-investment-provisions | 15 TIPs; 10 in force; 8 via ECOWAS/WAEMU/AU; AfCFTA protocol 19 Feb 2023; 3 BITs with AfCFTA parties | as shown | identical | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |  |
| s7-bits-fdi-sources | 6 of top 10 with BIT; 51%; AUS 17.2 | 6; 51; 17.2 | 6; 51.48; 17.19 | IMF DIP 2022 official + IIA | match |  |
| s7-agreements | dates WAEMU / ECOWAS / AfCFTA; EPA initialled 30 Jun 2014 | as shown | WTO RTA serials 34344 36526 34174 34934 43180 43615 | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match |  |
| s7-agreements | partner counts for 18 DESTA treaties | as shown | largest DESTA member list minus Senegal | data/raw/desta/desta_list_of_treaties_02_03.csv | match |  |
| s7-agreements | DESTA depth WAEMU 3; ECOWAS 2; AfCFTA 5 (derived); others | as shown | official index; AfCFTA 5 by DESTA rule (no comp_chap no proc_prov) | desta_indices_version_02_03.csv + desta_version_02_03.csv | match |  |
| s7-restrictions/s7-sez-regime | TPR 2017 facts (onion potato poultry groundnut scrap mining 10%/25% exemptions 122.1/64.0/41.0/4.8% free zone Diass 100m/150/60%) | as shown | found on cited pages | t17_wto_tpr_..._s362-07_e.pdf | match |  |
| s7-restrictions | WIR 2026 seven LDCs ISDS 2025; phosphate 5% / 1.5%; 2024 reference price; 2025 code | as shown | found p.111 p.138 p.191 | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match |  |
| s7-restrictions | WIR 2019 petroleum code Jan 2019; zones 1970s | as shown | found p.101 p.164 | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match |  |
| s7-restrictions | BCEAO Q4 2024 groundnut seed restriction | as shown | found p.28 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |  |
| s7-bloc-members/s7-agreements | ECOWAS exit 29 Jan 2025 | 29 January 2025 | p.125 | data/raw/bceao/t17_bceao_chronologie...pdf | match |  |
| s7 text | GATT member since 27 September 1963 | 27 September 1963 | in raw WTO member page | data/raw/wto/t17_wto_senegal_country_page_2026-11-07.html | match |  |
| s7 pending | AfCFTA stages; AGOA 2028; ECOWAS chair; Law 2017-07 3% tax; SEZ rule; USTR quote | as shown | not checked (G1.9 pending clearance) | au-afcfta.org / govinfo / ecowas.int / faolex | not checked | flagged pending clearance as required |

### Section 9 (25 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| s9-inflation-gap/s9 | IMF inflation 2025 and 2024; ranks | 1.4 (46 of 194; 11 of 47); 0.8 (16 of 194; 2 of 47) | same | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match | N = WB economies with a value; UVK/WBG mapped |
| s9-growth-split/s9 | IMF growth 2025; ranks; 2024 | 6.7 (21 of 194; 8 of 47); 6.5 | same | imf_datamapper_NGDP_RPCH.json | match |  |
| s9-growth-split/s9 | non-oil growth 2024; 2025; 2015-2019 avg; SSA rank | 3.0; 2.2; 6.2; 34 of 43 | 3.01; 2.23; 6.19; 34 of 43 | imf_datamapper_NGDPXO_RPCH.json | match |  |
| s9-debt/s9 | IMF debt 2025 / 2023 / 2024 / 2019; ranks; peers | 127.7 (182 of 191; 45 of 46); 120.6 (180 of 191; 43 of 46); 136.1; 80; CIV 57.1 GHA 48.8 MLI 40.3 | same | imf_datamapper_GGXWDG_NGDP.json | match | rise 48.2 points |
| s9-current-account/s9 | IMF CA 2023 / 2024 / 2025; ranks | -19.8 (184 of 193; 46 of 47); -11.5; -1.2 (95 of 193; 15 of 47) | same | imf_datamapper_BCA_NGDPD.json | match |  |
| s9-current-account | exports % GDP; terms of trade; net FDI | 22.8 to 32.4; 93 to 121; 15.4 to 3.3 | 22.81 to 32.45; 93.06 to 120.60; 15.37 to 3.31 | BX_GDP / TTT / BFD_GDP json | match | 32.448 -> 32.4 |
| s9-current-account | BCEAO CA % GDP 2019-2024; primary income % GDP 2023 2024 | -8.1 -10.9 -12.1 -19.9 -19.8 -11.3; -3.7 -5.5 | same; -690.1/18619.5 and -1096.8/19893.0 | data/raw/bceao/ocr_bop2024/page_21.txt (Tableau 1) | match |  |
| s9-current-account/s9-debt/s9-growth-split | World Bank MPO April 2026 values and quote | CA -12.5 -5.5 -6.2; debt 111.0 122.7 118.9; growth 6.1 (2024) 2.2 (2026) | same | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf p.2 | match |  |
| s9-fiscal-balance | revenue ex grants 2023 2025; balance 2024 2025 | 19.7; 20.3; -13.7; -6.4 | 19.72; 20.31; -13.70; -6.40 | GGRXG_GDP / GGXCNL_NGDP json | match |  |
| s9-fiscal-balance | IMF 2019 hydrocarbon revenue plan | 0.5 (2022); 0.9 (2023); 1.6; about 1.5 over 25 y; around 3 at 2030 peak | same | data/raw/imf/country-reports/CR19-28 p.12 Table 3 and p.22 | match |  |
| s9-rer-under-peg | REER change; rank; NEER change; REER 2025 | +8.2; 25 of 42; 13.3; 101.1 | 8.217; 25 of 42; 13.301; 101.09 | EREER / ENEER json | match |  |
| s9-rer-under-peg | bilateral RER vs EA 2023 2025 change; vs France 2025 change | 100.1; 97.7; -2.4; 106.5; +0.3 | 100.10; 97.71; -2.39; 106.548; +0.34 | data/raw/worldbank/wdi_FP.CPI.TOTL(.ZG)_2000-2025.json | match |  |
| s9-inflation-gap | 48 gap points; SEN 1.5 vs EA 2.5 2025; gap -1.5 / -1.0 | as shown | 1.46 vs 2.47; -1.45 / -1.01 | wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9-sector-shares | 48 points; manuf 17.0 14.5 13.2; services 49.6 to 46.3; agri 14.3 17.4 17.1 | as shown | 17.04 14.54 13.20; 49.59 to 46.33; 14.28 17.41 17.08 | wdi_NV.*_2000-2025.json | match |  |
| s9-waemu-inflation | 32 values; SEN 1.4 vs 0.0 rank 7 of 8; Sep 2026 1.0 vs 1.9 rank 2 of 8 | as shown | identical | data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf p.60 | match |  |
| s9-monthly-ramp/tonnes | 212 monthly points vs clean; text numbers | 117.5 bn 333 kt Sep 2024; LNG May 2025 9.0 bn 36 kt; 36 to 303; 28.3; 34.5; 5.1 m t; 4.29 m t +13.1; 1.4 m t; 10.7; 8.4 | 117.459 333.141 kt; 9.004 35.721 kt; 36.253 to 303.079; 28.32; 34.54; 5.120; 4.288 +13.13; 1.421; 10.70; 8.38 | data/clean/ansd_bmsce_monthly.csv; raw spot checks bmsce_2025_09.pdf p.13-16 and bmsce_2026_05.pdf p.13-14 | match |  |
| s9-export-mix | BACI bars 2019-2024 (42 points); 0.4 / 13.6 / 13.5; HS2711 butane >= 98.7 | as shown | identical; 0.41 / 13.62 / 13.45; min 98.72 (2020) | data/clean/trade_sen_hs6.parquet (BACI raw zip not on Mac) | match (vs clean) |  |
| s9-export-mix | 2025 Comtrade bars; total; shares; non-oil 2023-2025; 2024 BACI vs Comtrade | 10.0 bn; 28.5; 26.4; 4.2 4.3 5.7; 6.83 vs 6.31 | 9.974; 28.47; 26.37; 4.18 4.26 5.67; 6.828 vs 6.310 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2023-2025_*.json | match | non-oil = total minus HS 2709-2711 |
| s9-oil-destinations | crude 2024 shares and bars; fish shares and bars | 63.5 27.6 0.7 9.4 8.3; 40.2 38.5 23.9 | 63.49 27.62 0.71 9.42 8.32; 40.17 38.52 23.90 | trade_sen_hs6.parquet | match (vs clean) |  |
| s9-oil-destinations | BCEAO China share of crude volume | 65.0 | 65.0 | BCEAO 2024 report p.30 | match |  |
| s9-timeline | first oil 11 Jun 2024; GTA 31 Dec 2024; 864 bn and 775 bn; partners | as shown | found p.25 | BCEAO 2024 report | match |  |
| s9-timeline | 2014 SNE; 2016 gas; owners Cairn 40 Woodside 35 FAR 15 Petrosen 10 / Kosmos 30 BP 60 Petrosen 10 | as shown | found p.5 and p.8 | CR19-28 | match |  |
| s9-timeline | 2022 law: at least 10% to intergenerational fund | 10 | 10 | CR23-250 p.54 | match |  |
| s9-timeline | peg 655.957 since 1 Jan 1999 | 655.957 | 655.957 | data/raw/bceao/t17_bceao_histoire-du-franc-cfa_2026-11-07.html | match |  |
| s9-debt/s9-timeline | IMF PR 25/282 74.4 -> 111.0; 118.8 end-2024 | as shown | same | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match |  |

### Gravity page (12 rows)

| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |
|---|---|---|---|---|---|---|
| gravity-coefficients/gravity | sample: partner-years; partners; zeros; positive flows; dropped share | 4362; 201; 907 (20.8%); 3455 / 193; 0.19% | 4362; 201; 907 (20.79%); 3455 / 193; 0.188% | data/clean/trade_bilateral_totals.parquet (BACI raw zip not on Mac) + data/raw/wdi/NY.GDP.MKTP.CD + regions.csv coords | match (vs clean) |  |
| gravity-coefficients/gravity | OLS core: GDP; distance; R2 | 0.77 (0.07); -2.37 (0.21); 0.39 | 0.7716 (0.073); -2.3743 (0.209); 0.3902 | same | match | clustered by partner |
| gravity-coefficients/gravity | OLS full: GDP; dist; border; France (HC1); ECOWAS; WAEMU; R2 | 0.82 (0.07); -1.17 (0.34); 2.25 (0.73); 2.30 (0.14); 2.62 (0.70); 1.60 (0.39); 0.45 | 0.8222 (0.070); -1.1659 (0.345); 2.2479 (0.727); 2.3028 (0.136); 2.6183 (0.702); 1.5967 (0.393); 0.4494 | same | match |  |
| gravity-coefficients/gravity | PPML full: GDP; dist; border; France; ECOWAS; WAEMU; fit | 0.72 (0.08); -0.61 (0.32); 2.48 (0.43); 0.41 (0.14); 0.72 (0.48); 1.61 (0.32); 0.61 | 0.7161 (0.075); -0.6114 (0.323); 2.4781 (0.432); 0.4119 (0.143 HC1); 0.7167 (0.478); 1.6084 (0.316); 0.6084 | same | match | ECOWAS p shown 0.14; mine 0.134 to 0.137 (rounding edge) |
| gravity text | exp() conversions and Feyrer ratios | 9.5; 11.9; 10; 1.5; 13.7; 2.0; 4.9; 5.0; 68; 10; -10.5%; -55%; -35%; 5.2; 2.5 | arithmetic checks out | coefficients above | match | 8.2% for +10% GDP is the linear approximation (exact 8.1%) |
| gravity-distance-elasticity-by-year | yearly core min / max / mean; full mean | -2.85 (2015); -1.86 (2008); -2.41; -1.23 | -2.851 (2015); -1.862 (2008); -2.405; -1.225 | same | match |  |
| gravity-predicted-vs-observed | 2024 partners; corr2; above / below 10x; CHN; IND; MLI | 157; 0.45; 34 / 30; 64.0; 119.0; 1.6 | 157; 0.4549; 34 / 30; 63.99; 118.97; 1.64 | same | match |  |
| gravity-distance-scatter | 2024 slope; R2; nearest 5; ECOWAS GDP / export shares | -1.81; 0.11; GMB GNB MRT CPV GIN; 0.5% / 33% | -1.812; 0.1090; same; 0.53% / 33.42% | same | match |  |
| gravity-partner-residuals | 2020-2024 ratios core -> full | AUS 403; IND 185; ARE 93; CHE 68; MLI 86.0->1.5; CIV 17.6->1.5; BFA 14.3->1.3 | 402.9; 184.8; 93.3; 67.5; 86.0->1.5; 17.6->1.5; 14.3->1.3 | same | match |  |
| gravity-partner-residuals/predicted | product shares | AUS 98% HS71; IND 76% HS28; ARE 96%; CHE 95%; CHN 57% HS27; IND 67%; MLI 61% | 98.20; 76.41; 96.11; 94.70; 56.77; 67.20; 60.52 | data/clean/trade_sen_hs6.parquet | match (vs clean) |  |
| gravity-peer-distance-elasticity | CIV / GHA / MLI core distance (SE) GDP R2 N | -2.65 (0.24) 1.07 0.50 3466; -2.32 (0.19) 1.32 0.56 3347; -1.56 (0.32) 0.93 0.33 2861 | -2.647 (0.239) 1.073 0.505 3466; -2.321 (0.190) 1.321 0.559 3347; -1.562 (0.315) 0.930 0.329 2861 | same | match |  |
| gravity notes | crude 2024 vs 2003-2023 max; 14 partners without coordinates 0.15% of trade; largest drops | 919 vs 34; 14 / 0.15%; S19 0.11% GIB 0.05% | 918.6 vs 33.6; 14 / 0.149% (exports + imports); 0.113% / 0.046% | trade_sen_hs6 + bilateral totals | match |  |
