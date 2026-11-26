# Number verification report (T5.1, run 2)

Independent number check of the Senegal site. Checker: T5.1 number verifier. Work done 2026-11-25 to 2026-11-26 in three sessions (progress file `reviews/wave5/T5.1-r2.md`). Site judged: the local build in `app/` (`app/dist` built 2026-11-25 23:53; its `data/charts` and `data/content` are identical to `charts/` and `content/`). The live URL in README.md is stale and was not judged. Nothing was fixed: this report only describes.

## 1. Summary

**{{N}} claims checked: {{MATCH}} match, {{MISMATCH}} mismatch, {{UNTRACE}} untraceable, {{NOTRE}} not re-derived.** A claim is one number, or a small group of numbers, from one chart, table or sentence. Where a chart has series, every plotted point was compared one by one ({{PTS}} plotted values are named in the rows below, and more sit inside table rows). The two mismatch rows are one finding (S5-ROUND). Separately, all 596 `sources` entries in the 143 chart files were checked against `data/MANIFEST.csv`: 592 match the manifest URL and retrieved date, 4 do not (findings SRC-1 and SRC-2).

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
