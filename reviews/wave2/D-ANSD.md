# D-ANSD progress

Task id: D-ANSD (queue, Wave 2, attempt 1 of 2). Started 2026-11-09 01:22 by the orchestrator.
Status: done (2026-11-09). All 10 plan steps finished. Final report at the bottom of this file.

## Goal
Download the ANSD monthly foreign trade bulletins (BMSCE, Bulletin mensuel des statistiques du commerce exterieur) from Jan 2023 to the latest month (Sep 2026) from ansd.sn. Save each PDF in `data/raw/ansd/`. Extract monthly total exports, total imports and every hydrocarbon export line (crude oil, natural gas or LNG, refined petroleum products), in FCFA as published, plus volumes where given, into `data/clean/ansd_bmsce_monthly.csv` (long, tidy, iso3 = SEN, source column, bulletin/page/table provenance). Feeds the T2.9 case study month-by-month oil ramp-up chart.

## Plan
1. Read the brief, SOURCES.md, DECISIONS.md, MANIFEST.csv, Wave 1 reports (T1.8, T1.4, T1.5), research/case-study-options.md 3.3, 3.5, 3.6. [done for the rule files]
2. Find the BMSCE listing on ansd.sn (WebFetch or curl into `data/raw/ansd/pages/`). Record each bulletin page URL and PDF URL.
3. Write `scripts/D-ANSD/download_bmsce.py` (plain requests, no browser headers) and download each PDF to `data/raw/ansd/bmsce_YYYY_MM.pdf`.
4. Inspect PDF layout with pdfplumber (`scripts/D-ANSD/inspect_pdf.py`), find the tables with totals and hydrocarbon lines.
5. Write `scripts/D-ANSD/clean_bmsce.py` that builds `data/clean/ansd_bmsce_monthly.csv` (all vintages kept in `data/clean/ansd_bmsce_all_vintages.csv` if needed, latest vintage flagged as main series).
6. Write `scripts/D-ANSD/check_bmsce.py`: annual sums vs BCEAO (`policy_national_bceao.csv`), Comtrade preview (`trade_sen_comtrade_preview.csv`, USD at WDI PA.NUS.FCRF), `t18_case_study_quick_metrics.csv`. Revision size.
7. Hand checks against PDFs: one 2023 month, one mid/late 2024 month, one 2026 month.
8. Manifest rows: end of `data/MANIFEST.csv` and `data/manifest/D-ANSD.csv`. SHA-256 for files over 5 MB plus `data/raw/ansd/.gitignore`.
9. Candidate AI-CHECKS in `reviews/ai-checks/D-ANSD.md` if any Wave 1 output proves wrong.
10. Final report, Status: done (or needs_human with exact links).

## Files I will write
- `data/raw/ansd/bmsce_YYYY_MM.pdf` (one per bulletin), `data/raw/ansd/pages/*.html` (listing pages if saved)
- `data/clean/ansd_bmsce_monthly.csv` (plus `data/clean/ansd_*` helpers if needed)
- `scripts/D-ANSD/*.py`
- rows at the end of `data/MANIFEST.csv`, `data/manifest/D-ANSD.csv`
- `reviews/wave2/D-ANSD.md` (this file), `reviews/ai-checks/D-ANSD.md` (only if needed)

## Bulletin pages found (step 2 done, 2026-11-09)
Listing page: https://www.ansd.sn/Indicateur/bulletin-mensuel-des-statistiques-du-commerce-exterieur (= /node/13514, linked from the home page ticker). Pager `?page=0%2C%2C%2CN` (N = 1, 2, 3...). Pages 1 to 4 hold every bulletin from Jan 2023 to Sep 2026 (45 bulletins, no month missing). Page 4 continues with Dec 2022, Nov 2022, Oct 2022, then the 2010 archive. Page 5 is the 2010-2011 archive, so I stopped there.
PDF base: https://www.ansd.sn/sites/default/files/
| month | path | listing page |
|---|---|---|
| 2023-01 | 2023-03/BMSCE%20JANVIER%202023%20BEE_1.pdf | p4 |
| 2023-02 | 2023-04/BMSCE%20FEVRIER%202023%20BEE.pdf | p4 |
| 2023-03 | 2023-05/BMSCE%20MARS%202023%20BEE%20VF.pdf | p4 |
| 2023-04 | 2023-06/BMSCE%20AVRIL%202023%20BEE%20vf_0.pdf | p3 |
| 2023-05 | 2023-07/BMSCE%20MAI%202023.pdf | p3 |
| 2023-06 | 2023-08/BMSCE_06_2023.pdf | p3 |
| 2023-07 | 2023-09/BMSCE_07_23_VF.pdf | p3 |
| 2023-08 | 2023-10/BMSCE_08_23_VF.pdf | p3 |
| 2023-09 | 2023-11/BMSCE_09_23.pdf | p3 |
| 2023-10 | 2023-12/BMSCE_OCT_2023.pdf | p3 |
| 2023-11 | 2024-01/BMSCE_NOV_2023.pdf | p3 |
| 2023-12 | 2024-02/BMSCE_DEC_2023.pdf | p3 |
| 2024-01 | 2024-03/BMSCE_JANV_2024.pdf | p3 |
| 2024-02 | 2024-04/BMSCE_FEV_2024.pdf | p3 |
| 2024-03 | 2024-05/BMSCE_MARS_2024%20%284%29.pdf | p3 |
| 2024-04 | 2024-07/BMSCE_AVRIL_2024.pdf | p2 |
| 2024-05 | 2024-07/BMSCE_MAI_2024.pdf | p3 |
| 2024-06 | 2025-01/BMSCE_JUIN_2024maj.pdf | p2 |
| 2024-07 | 2025-01/BMSCE_JUILLET_2024maj.pdf | p2 |
| 2024-08 | 2025-01/BMSCE_AOUT_2024maj.pdf | p2 |
| 2024-09 | 2025-01/BMSCE_SEPT_2024maj.pdf | p2 |
| 2024-10 | 2025-01/BMSCE_OCT_2024maj.pdf | p2 |
| 2024-11 | 2025-01/BMSCE_NOV_2024.pdf | p2 |
| 2024-12 | 2025-01/BMSCE_DEC_2024.pdf | p2 |
| 2025-01 | 2025-03/BMSCE_25_01.pdf | p2 |
| 2025-02 | 2025-03/BMSCE_FEV_25.pdf | p2 |
| 2025-03 | 2025-05/BMSCE_MARS_2025.pdf | p2 |
| 2025-04 | 2025-06/BMSCE_25_AVRIL_BEE_DSC_DSECN.pdf | p2 |
| 2025-05 | 2025-07/BMSCE_25_MAI_BEE_DSC.pdf | p2 |
| 2025-06 | 2025-08/BMSCE_25_06_BEE.pdf | p2 |
| 2025-07 | 2025-09/BMSCE_JUILLET_2025.pdf | p2 |
| 2025-08 | 2025-10/BMSCE_AOUT_2025Correction.pdf | p1 |
| 2025-09 | 2025-11/BMSCE_SEPT_2025.pdf | p1 |
| 2025-10 | 2026-06/BMSCE_Oct_2025.pdf | p1 |
| 2025-11 | 2026-06/BMSCE_Nov_2025.pdf | p1 |
| 2025-12 | 2026-06/BMSCE_Dec_2025.pdf | p1 |
| 2026-01 | 2026-06/BMSCE_JANV_2026.pdf | p1 |
| 2026-02 | 2026-04/BMSCE_FEV_2026_V01.pdf | p1 |
| 2026-03 | 2026-05/BMSCE_MARS_2026.pdf | p1 |
| 2026-04 | 2026-06/BMSCE_AVRIL_2026.pdf | p1 |
| 2026-05 | 2026-07/BMSCE_MAI_2026.pdf | p1 |
| 2026-06 | 2026-08/BMSCE_JUIN_2026.pdf | p1 |
| 2026-07 | 2026-09/BMSCE_JUILLET_2026.pdf | p1 |
| 2026-08 | 2026-10/BMSCE_AOUT_2026.pdf | p1 |
| 2026-09 | 2026-11/BMSCE_SEPT_2026.pdf | p1 |

Also on the listing (data files, same approved site): p1 `2026-04/imports_exports_janv2010-fevr2026_MAJ.xlsx` (partners, Jan 2010 to Feb 2026), p3 `2024-04/Exportations des produits (valeur et volume), janv2010 - fevr2024.xlsx` and the matching Importations file, p4 `2022-12/methodo_BMSCE.docx` (method note).
Leads for T2.9 (not downloaded): https://www.ansd.sn/Indicateur/note-danalyse-du-commerce-exterieur-nace (annual NACE), https://www.ansd.sn/Indicateur/autres-rapports-sur-le-commerce-exterieur, https://www.ansd.sn/Indicateur/indice-mensuel-des-prix-du-commerce-exterieur-ipce-base-100-en-2014.

## Log (tick each file with URL and row count)
- [x] data/raw/ansd/pages/ansd_home_2026-11-09.html (https://www.ansd.sn/, 568,362 bytes)
- [x] data/raw/ansd/pages/ansd_node_13514_2026-11-09.html (https://www.ansd.sn/node/13514, redirects to the listing, page 1)
- [x] data/raw/ansd/pages/ansd_bmsce_listing_p2..p5_2026-11-09.html (listing pages 2 to 5)
- [x] data/raw/ansd/bmsce_2026_09.pdf (https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf, 3,971,120 bytes, curl test)
- [x] Step 4 done: layout surveyed (`scripts/D-ANSD/survey_layout.py`, `inspect_pdf.py`, `inspect_tables.py`). Tables have a text layer and drawn cells, pdfplumber `extract_tables` with the "lines" strategy reads them cleanly. Tableau 1 and 2 (p7, totals in FCFA and kg), 11 and 12 (p13-14, grouped products, million FCFA and thousand kg), 15 and 16 (imports grouped), 19 and 20 (HS chapters, chapter 27). Pages shift by +1 in the Aug 2024 bulletin. Each table prints M-12, M-3, M-2, M-1, M plus year-to-date. Export labels: "PRODUITS PETROLIERS" only until the May 2024 bulletin, "HUILES BRUTES DE PETROLE" added from the Jun 2024 bulletin, later "AUTRES PRODUITS PETROLIERS" and "GAZ NATUREL LIQUEFIE". The May 2023 bulletin prints "45 021" (an Excel date serial = Apr 2023) in one header cell.
- [x] Step 5 done: `scripts/D-ANSD/clean_bmsce.py` writes `data/clean/ansd_bmsce_vintages.csv` (5,386 rows) and `data/clean/ansd_bmsce_monthly.csv` (806 rows) (tested on 2023_05, 2024_08, 2026_01, 2025_02, 2026_09 in print mode first). Three full runs: run 1 missed the LNG label "GAZ LIQUEFIES NATURELS" (Jan and Feb 2026 bulletins); run 2 fixed it, merged "PRODUITS PETROLIERS" and "AUTRES PRODUITS PETROLIERS" into `exports_other_petroleum_products` (printed label kept), added `table_prints_separately` and `revision_note`; run 3 corrected the Feb 2025 bulletin (numbers printed one line below labels in Tableaux 1-2, corrected only when value/weight = printed unit value) and read continuation pages (import TOTAL on p18). Then the main file was rebuilt with `--from-vintages` to pick the most recently posted bulletin (upload month in the URL) and add `version_note`.
- [x] Step 6 done: `scripts/D-ANSD/check_bmsce.py` writes `data/clean/ansd_bmsce_annual_crosscheck.csv` (36 rows). Results in the final report.
- [x] Step 7 done: hand checks 2023-08, 2024-09, 2026-07 (final report).
- [x] Step 8 done: `scripts/D-ANSD/write_manifest.py` wrote 57 rows to `data/manifest/D-ANSD.csv` and appended the same 57 to `data/MANIFEST.csv` (git diff: 57 insertions, nothing else changed; CRLF endings kept). SHA-256 in every raw row.
- [x] Step 9 done: `reviews/ai-checks/D-ANSD.md` (4 candidates).
  - Findings so far: LNG first printed in the Jan 2026 bulletin; the 2026 bulletins' M-12 columns give LNG for every month from Jan 2025 (zero to Apr 2025, 9.0 bn FCFA in May 2025). Before Jan 2026, LNG sat inside the products line (Oct 2025: 150,105 - 136,405 = 13,700 = LNG 13,701). Crude was never in "PRODUITS PETROLIERS" (Jan 2024 products value unchanged when crude was split out in the Jan 2025 bulletin). Feb 2025 bulletin: TOTAL row merged with AUTRES PRODUITS (layout glitch, Table 1 totals unaffected). Dec 2025 total exports revised from 695.7 to 825.3 bn FCFA in the Feb 2026 bulletin. July 2024: products line 163.5 bn FCFA (298 kt) while crude is 0.2 bn, never reclassified in later bulletins.
  - Candidate AI-CHECK: `data/clean/t18_case_study_quick_metrics.csv` `crude_2709_tonnes` is labelled "thousand tonnes" but holds tonnes (raw Comtrade netWgt 63,690,165 kg in 2023). Not used downstream yet.
- [x] Step 3 done: all 45 bulletins `data/raw/ansd/bmsce_2023_01.pdf` to `bmsce_2026_09.pdf` plus `ansd_partners_imports_exports_2010-01_2026-02.xlsx`, `ansd_exports_products_value_volume_2010-01_2024-02.xlsx`, `ansd_methodo_bmsce.docx`. All HTTP 200, all start with %PDF- or PK. URL, bytes, SHA-256 per file in `scripts/D-ANSD/download_log.csv`. Six files over 5 MB (2026_02 to 2026_07) listed in `data/raw/ansd/.gitignore`.

## Re-run order
1. `.venv/bin/python -I scripts/D-ANSD/download_bmsce.py data/raw/ansd scripts/D-ANSD/download_log.csv` (skips files on disk)
2. `.venv/bin/python -I scripts/D-ANSD/clean_bmsce.py data/raw/ansd scripts/D-ANSD/download_log.csv data/clean 4` (about 10 minutes)
3. `.venv/bin/python -I scripts/D-ANSD/check_bmsce.py data/clean data/raw`
4. `.venv/bin/python -I scripts/D-ANSD/write_manifest.py data/raw/ansd scripts/D-ANSD/download_log.csv data/clean data/MANIFEST.csv data/manifest/D-ANSD.csv` (replaces only its own D-ANSD rows)
Helpers used to look inside files: `inspect_pdf.py`, `inspect_tables.py`, `survey_layout.py`, `inspect_xlsx.py`, `read_docx.py`, `inspect_lines.py`, `show_vintages.py`, `show_series.py`, `query_csv.py`.

## Final report

### Files produced
- Raw (`data/raw/ansd/`): 45 bulletins `bmsce_2023_01.pdf` to `bmsce_2026_09.pdf`, one per month with none missing. Three companion files from the same page: `ansd_partners_imports_exports_2010-01_2026-02.xlsx`, `ansd_exports_products_value_volume_2010-01_2024-02.xlsx`, `ansd_methodo_bmsce.docx`. Six saved pages in `pages/` and a `.gitignore` for the six PDFs over 5 MB (Feb to Jul 2026).
- Clean: `data/clean/ansd_bmsce_monthly.csv` (806 rows, main series), `data/clean/ansd_bmsce_vintages.csv` (5,386 rows, every printed value of every bulletin), `data/clean/ansd_bmsce_annual_crosscheck.csv` (36 rows).
- Manifest: `data/manifest/D-ANSD.csv` (57 rows). The same 57 rows are appended to `data/MANIFEST.csv`: git diff shows 57 insertions and nothing else, and CRLF line endings are kept. Every raw row has its SHA-256.
- Scripts in `scripts/D-ANSD/` (re-run order above). Candidate AI-CHECKS in `reviews/ai-checks/D-ANSD.md`.

### Coverage (main file, long and tidy, iso3 SEN, source and source_url on every row)
- Months: Jan 2022 to Sep 2026. Jan 2023 onward is the task window. The 2022 values come from the year-earlier columns of the 2023 bulletins.
- Each series has a value and a net weight: `exports_total` and `imports_total` (Tableaux 1-2, FCFA and kg, FOB/CIF), `exports_crude_oil` ("HUILES BRUTES DE PETROLE"), `exports_lng` ("GAZ NATUREL LIQUEFIE", also printed as "GAZ LIQUEFIES NATURELS"), `exports_other_petroleum_products` ("PRODUITS PETROLIERS", later "AUTRES PRODUITS PETROLIERS"), `exports_hs27_mineral_fuels` (Tableaux 19-20, chapter 27), plus `imports_crude_oil` and `imports_other_petroleum_products` (Tableaux 15-16).
- Units: `value` and `unit` are as published (FCFA, kg; million FCFA, thousand kg). `value_std` and `unit_std` give billion FCFA and tonnes. Each row also carries `row_label_fr`, `series_name_en`, `bulletin`, `posted_month`, `bulletin_file`, `pdf_page`, `table`, `column_role`, first printed value, revision, `revision_note` and `version_note`.
- Main value = the most recently posted bulletin that prints the month. Posting month comes from the upload folder in the URL, and ties go to the later reference month.

### Gaps
- No bulletin is missing on the site.
- Crude is not printed separately for Jan to May 2023: neither those bulletins nor their year-later bulletins have a crude line. Chapter 27 minus products gives 5.3 bn FCFA for those months, which closes the 2023 gap (10.7 + 5.3 = 16.0 vs Comtrade 16.0, BCEAO 15.6). That number is derived, so it is not in the file.
- LNG has no line before 2025. It runs from Jan 2025 (zero until Apr 2025) to Sep 2026.
- ANSD gives tonnes only, no barrels.
- Oct to Dec 2025 totals exist in two posted versions (see Revisions).

### Hand checks (read from the PDF text, compared with the CSV)
- 2023-08 (`bmsce_2024_08.pdf`): p.8 exports 246,507,155,846 FCFA and imports 679,181,278,356. p.14 crude 2,525 and "PRODUITS PETROLIERS" 55,782 million FCFA. p.26 chapter 27 58,306. All match. The Aug 2023 bulletin prints the same 55,782.
- 2024-09 (`bmsce_2025_09.pdf`): p.7 exports 422,707,830,612 and imports 544,351,692,332. p.13 crude 117,459 and other products 68,541. p.14 crude 333,141 t and products 128,748 t. p.25 chapter 27 186,000 (= 117,459 + 68,541). All match.
- 2026-07 (`bmsce_2026_09.pdf`): p.7 exports 668,337,107,580 and imports 606,442,753,733. p.13 crude 273,423, other products 73,031, LNG 29,334. p.14 692,081 t, 120,672 t, 112,741 t. p.25 chapter 27 375,791. p.17 crude imports 112,297. All match.

### Revisions
- Oil and gas lines are the same in every bulletin: crude max 0.00%, chapter 27 max 0.08%, LNG max 0.36%, other products 0.00% (definition changes aside).
- Totals: median revision 0.0%. The largest are Jun 2026 exports +0.70% (524.7 to 528.4 bn) and Jun 2026 imports +1.66% (653.6 to 664.5 bn).
- Two posted versions:
  - Dec 2025 exports: 695.7 bn (Dec 2025 and Jan 2026 bulletins, re-posted Jun 2026) vs 825.3 bn (Feb and Mar 2026 bulletins, posted Apr and May 2026).
  - Nov 2025 imports: 550.3 vs 713.3 bn.
  - Oct 2025 imports: 654.2 in every Tableau 2, but 796.5 in the Dec 2025 bulletin's own Tableau 15 and in the Apr 2026 partner xlsx.
  - The main file uses the June 2026 re-posts. They match ANSD's Dec 2025 year-to-date and Senegal's Comtrade 2025 totals. `version_note` names the other version on the 7 affected rows. The home-page headlines (+58.5% imports in Oct 2025, +155.0% exports in Dec 2025) match the other version.
- Definition changes, not revisions: first releases of other products for May to Dec 2025 include LNG, and 2023-24 first releases had no crude line.
- Year-to-date check: 1,030 of 1,098 printed year-to-date values equal the sum of the main monthly values within 0.1%. The 23 that differ by more than 1% are all explained: 16 by the LNG definition change, 4 by one Jan-Mar 2022 year-to-date figure in the Mar 2023 bulletin, 1 by the Mar 2025 weight glitch and 2 by about 1% import revisions.

### Cross-checks (annual sums, billion FCFA; USD converted at WDI PA.NUS.FCRF 606.57, 606.345, 581.928)
- 2023:
  - Exports 3,223.9 = BCEAO BdP general trade unadjusted 3,223.9 (0.00%), Comtrade 3,225.1 (-0.04%), BCEAO A.43 3,348.5 (-3.7%).
  - Chapter 27 692.4 = BdP petroleum 692.4 (0.00%).
  - Imports 7,207.8 = BdP 7,207.8 (0.00%).
- 2024:
  - Exports 3,909.1 vs BdP 3,938.3 (-0.74%). The whole BdP gap is petroleum: chapter 27 is 1,256.5 vs BdP 1,285.8.
  - Exports vs Comtrade 3,826.3 (+2.2%) and A.43 3,981.5 (-1.8%).
  - Crude 464.6 vs Comtrade 463.2 (+0.3%), A.43 471.6 (-1.5%), BCEAO BdP text 472.0 (-1.6%).
  - Crude tonnes 1,427,942 vs Comtrade 1,427,873.
  - Imports 7,161.4 = BdP 7,161.4, but Comtrade 6,905.7 (+3.7%).
- 2025:
  - Exports 5,805.6 vs Comtrade 5,804.2 (+0.03%). Imports 6,973.9 vs 6,974.4.
  - Crude 1,528.0 vs 1,530.8 (-0.2%), and 5,119,887 t vs 5,119,888 t.
  - LNG 115.9 vs HS 2711 121.4 (-4.5%, since 2711 also holds other gases).
  - Other products 860.6 vs HS 2710 849.8 (+1.3%).
- T1.8 shares (Comtrade) vs ANSD:
  - Crude plus gas: 0.63 vs 0.33 (2023), 12.28 vs 11.88 (2024), 28.47 vs 28.32 (2025).
  - All fuels: 21.35 vs 21.48, 32.54 vs 32.14, 43.11 vs 43.14.
- ANSD partner xlsx: 47 of 50 months equal. The other 3 are the second-version months.
- ANSD HS2 xlsx: chapter 27 equal in all 26 months.
- BCEAO BdP p.13 gives 16.4 million barrels for 2024. Volumes are not compared because no approved source in the project gives a barrels-per-tonne factor.

### What the series shows (for T2.9)
- Crude before first oil:
  - Small amounts already appear: 10.7 bn FCFA in Jun-Dec 2023 and 8.4 bn in Jan-May 2024, which ANSD does not explain.
  - Jun 2024: 2.2 bn (4.7 kt). Jul: 0.2 bn. Aug: 0.5 bn.
  - BCEAO dates first oil to 11 Jun 2024.
- First large crude month: Sep 2024 (117.5 bn, 333 kt).
- Crude by year:
  - 2025: 1,528 bn and 5.12 Mt, lumpy by cargo (36 to 303 bn a month).
  - Jan-Sep 2026: 1,543 bn, already above all of 2025.
- LNG:
  - First value May 2025 (9.0 bn, 36 kt). 2025 total: 115.9 bn.
  - Jan-Sep 2026: 219.4 bn.
- Shares of exports, 2023 / 2024 / 2025 / Jan-Sep 2026:
  - Chapter 27: 21.5%, 32.1%, 43.1%, 45.5%.
  - Crude plus LNG: 0.3%, 11.9%, 28.3%, 34.5%.
- Jul 2024 spike: other products jump to 163.5 bn (298 kt), about three times normal.
  - Its unit value is 549 FCFA/kg, like refined products in Jun and Aug 2024 (556, 553), not crude in Sep 2024 (353).
  - So it is not crude filed under the wrong line, and it was never reclassified.
- Senegal still imports crude for its refinery: 1.32, 1.18, 1.42 Mt in 2023-25.
  - Treat T1.8's "refined products are re-exports of imported crude" as unproven.
- The method note says "commerce special", but the xlsx files say GENERAL and the 2023 totals equal BCEAO's general-trade totals.

### Not approved
Nothing used. Only ansd.sn plus files already in the project (BCEAO, Comtrade, WDI). The home-page headlines are ANSD's own site, used only to diagnose the two versions.

### For Cayden by hand
- Confirm which Oct-Dec 2025 version to show. The main file uses the June 2026 re-posts, and the oil and gas lines are unaffected.
- Review the 4 candidate AI-CHECKS.
- No sign-in, CAPTCHA or block was met.
- One command was denied by the unattended permission check: a grep with an escape code, used to look for CR characters in MANIFEST.csv. A Python helper (`inspect_lines.py`) did the same job.

### Leads for T2.9 (not downloaded)
- Quarterly GDP: https://www.ansd.sn/node/13548 (home-page headlines up to T3 2025) and https://www.ansd.sn/node/13518.
- Monthly BMSEF: https://www.ansd.sn/node/13591.
- Annual NACE: https://www.ansd.sn/Indicateur/note-danalyse-du-commerce-exterieur-nace.
- Trade price index IPCE: https://www.ansd.sn/Indicateur/indice-mensuel-des-prix-du-commerce-exterieur-ipce-base-100-en-2014.
