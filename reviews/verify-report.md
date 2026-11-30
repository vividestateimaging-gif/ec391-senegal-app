# Number verification report (T5.1, round 4)

Status: done. Checked: 2026-11-29 by the T5.1 number verifier (independent; own code, not the project scripts).
Site judged: https://ec391-senegal-app.vercel.app (deployed 2026-11-29 15:30) and the identical local build `app/dist/` (dist charts and content equal the repo files: 0 JSON differences, content hashes equal).
Code and row-level results: `reviews/wave5/scratch/r4_v_*.py`, `reviews/wave5/scratch/r4_v_results_<section>.csv`, combined in `reviews/wave5/scratch/r4_v_full_table.csv`.

## 1. Summary

**3,591 numbers checked, 3,591 match, 0 mismatch, 0 untraceable.** Plus 621 of 621 chart source entries match `data/MANIFEST.csv` (URL and retrieved date), and all 144 chart `script` paths exist. 15 headline numbers agree with the original public sites on 2026-11-29.

No number on the site is wrong against its raw file. What this round found is in the wording, attribution, citation and labelling around correct numbers, plus one rule question only Cayden can settle. The list is in section 2, most important first. Every value was re-derived from `data/raw` with my own loaders and rank code, except three sources whose raw zips are not on this Mac (BACI, UNCTADstat FDI 7z, WITS GVC). Those were re-derived from `data/clean`, and each has its manifest row with URL and date.

| Section | Numbers checked | Match |
|---|---|---|
| home | 10 | 10 |
| s1 | 162 | 162 |
| s2 | 769 | 769 |
| s3 | 482 | 482 |
| s4 | 518 | 518 |
| s5 | 411 | 411 |
| s6 | 396 | 396 |
| s7 | 490 | 490 |
| gravity | 155 | 155 |
| s9 | 183 | 183 |
| web | 15 | 15 |
| **Total** | **3,591** | **3,591** |

Counting rule: one row is one number or one sourced fact (a value, a rank 'k of N', a date, or a quoted passage) compared with my own re-derivation. A whole chart series compared point by point counts as one row with its maximum difference. 'Match' means equal after rounding to the digits shown. The home row counts only the 10 home items that no section check covered. All 354 number tokens on the home page map to verified section rows (`r4_v_home_cover.py`).

## 2. Mismatches, untraceable numbers and other findings (most important first)

No number mismatches and no untraceable numbers. These findings concern text, citations and rules around correct numbers.

**F1. Ratios on non-WDI GDP beyond the approved exception (rule question for Cayden).** DECISIONS.md D2 lets section 9 keep the IMF, World Bank or BCEAO GDP for **debt and current account** ratios only. The site also shows other ratios on those GDPs: revenue excluding grants (19.7%, 19.9%, 20.3%) and the overall fiscal balance (-13.7%, -6.4%) on `s9-fiscal-balance`, exports of goods and services (22.8%, 32.4%), the trade balance and net FDI (15.4%, 3.3%) on `s9-current-account`, and BCEAO's primary income (-3.7%, -5.5%) on `s9-what-to-watch`. `content/s6.md`, `analysis/s6/takeaways.md` and the home page also quote 'the IMF puts 2025 net FDI at 3.3% of GDP'. G1.3 asks for WDI GDP for every % of GDP, FDI included. Every value matches its source and is footnoted, and `content/s9.md` (limit 4) says 'We reviewed this exception and kept it', but no entry in DECISIONS.md extends D2. Only Cayden can extend D2 or ask for a change.

**F2. A note says two different numbers 'match' (`s9-fiscal-balance`).** The chart note says: 'The overall deficit was 13.7% of GDP in 2024 and 6.4% in 2025 on the WEO, matching the IMF staff figures of 13.4% and 6.4%'. The WEO value is -13.7 for 2024 (`data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json`). IMF Press Release 26/216 says 'from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025' (`data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt`). Only 2025 matches. 2024 differs by 0.3 points. Both numbers are right. The word 'matching' is wrong.

**F3. A date credited to the wrong source (`s7-integration-stages`).** The note says 'WAEMU's customs union date and member list are from the BCEAO'. The date shown, 1 January 2000, is not in the BCEAO files on disk. The BCEAO chronology (`data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf`, PDF p.81, 1996 entry) says the customs union was to start 'à partir du 1er janvier 1998'. 1 January 2000 is the WTO RTA database's entry-into-force date for WAEMU (`data/raw/wto/t17_wto_rtais_AllRTAList_export_2026-11-07.xlsx`), which the chart also cites. The member list (8) is on the BCEAO page. The value comes through `config/peers.json` (`bloc_facts`, entered by hand), not `data/clean`, as do the other bloc dates on `s7-agreements`. Each matches a raw file, but it bypasses rule 1's data/clean step.

**F4. Missing source entries (`s2-bready-topics`).** The chart shows scores and ranks for 9 B-READY topics (Business Entry, Business Location, Utility Services, Labor, Financial Services, Taxation, Dispute Resolution, Market Competition, Business Insolvency) whose IC.BRE.* series are not in its `sources` list. Only International Trade and the three pillars are listed. The files are in the manifest and all values match (`r4_v_results_s2b.csv`).

**F5. Sub-Saharan FDI line leaves out Sudan in 2003-2011 (`s6-inflows-gdp`).** UNCTAD files Sudan's 2003-2011 FDI under economy code 736, 'Sudan (...2011)', and from 2012 under 729. The pipeline maps only 729 to SDN, so the Sub-Saharan Africa line drops Sudan before 2012. With Sudan the ratio is 0.1 to 0.24 points higher (2003: 2.54% against 2.39% shown; 2006: 1.49% against 1.36%). I reproduced the shown line exactly only by leaving 736 unmapped. The headline comparison (1.9% for 2015-2024) is not affected (`r4_v_s6_sudan.py`).

**F6. Title window and a carried-forward peer point (`s6-debt-share-stock`).** The title says 2003-2024, but the chart plots Ghana in 2025, and the text cites 'Ghana 20.6% in 2025'. In the IMF IIP file both of Ghana's 2025 positions, equity and debt, are exactly 1.4067 times their 2024 values, so the 2025 share equals 2024's (20.5664%). That looks like a rescaled carry-forward, not a new observation (`data/raw/imf/imf_iip_di_positions.csv`). Citing Ghana's 2024 value, or noting this, would be safer.

**F7. Numbers whose year is not stated where they appear.** Home finding 2: 'ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports' is a 2024 figure. No year is given, and the paragraph before says 2003 to 2024. Home finding 1 and `content/s4.md`: the factor abundance ratios 4.5 (labour) and 0.84 (capital) are for 2023. `content/s5.md`: 'Where Senegal's forward value goes' (2.12%, 1.65%, 1.58%) and Côte d'Ivoire's forwardness 0.22 (18 of 80, 5 of 8) are 2022 values, and 'Senegal's human capital ranks 134 of 144' gives no year (it is 2023, Penn World Table, on `s4-endowments-table`). The charts carry these years. Only the page text omits them. My scan (`r4_v_units.py`) found no empty units fields and no rank without a year.

**F8. Which IMF Sub-Saharan aggregate (`s9-debt`).** The line labelled 'Sub-Saharan Africa (IMF aggregate)' is the IMF analytical group 'SSA' ('Sub-Saharan Africa' in the DataMapper groups list, checked on imf.org 2026-11-29). The WEO region 'SSQ' ('Sub-Saharan Africa (Region)') runs 1.7 to 4.2 points higher (2025: 59.1% against 56.8% shown). The label is accurate. Naming the series would remove the ambiguity.

**F9. Chain notes (no action needed unless Cayden wants them).** BACI, UNCTADstat FDI and WITS GVC raw zips are not on this Mac, so their charts were re-derived from `data/clean` (manifest rows with URL and date exist). ANSD monthly values were checked against the raw bulletins on a 150-value sample (150 of 150 found on the cited PDF page), and the aggregates were computed from the clean file. Rounding edge cases, all within the shown digits: Côte d'Ivoire 270/24 = 11.25 shown 11.2; the Sub-Saharan Gini median 38.35 shown 38.4; the gravity CI band uses z = 1.96; gravity predicted values are printed to 4 decimals.

Online checks I could not run (Cayden can open these in a browser): the ANSD bulletin site failed a TLS certificate check; UNCTADstat and the UNDP data centre are JavaScript apps that returned no data; OECD TiVA was not attempted. Each of these numbers was checked against its saved raw file.

## 3. Headline numbers against the original public sites (checked 2026-11-29)

| Where | Number | Site shows | Original site now | Source | Result |
|---|---|---|---|---|---|
| home/s1 | population 2025 (SP.POP.TOTL) | 18.9 m | 18,931,966 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s2 | GDP 2025 / 2024, current US$ (NY.GDP.MKTP.CD) | 37.0 / 32.2 bn | 37.0065 / 32.1700 bn | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s2 | GDP per person 2025 (NY.GDP.PCAP.CD) | 1,955 | 1,954.71 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s2 | GDP per person PPP 2025 / 2024 (NY.GDP.PCAP.PP.CD) | 5,463 / 5,097 | 5,463.22 / 5,097.24 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s3 | trade openness 2025 (NE.TRD.GNFS.ZS) | 71.1 | 71.07 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s6 | FDI net inflows 2023 / 2024 / 2025, US$ m (BX.KLT.DINV.CD.WD) | 4,790.0 / 3,318.7 / 36.6 | 4,790.0 / 3,318.7 / 36.6 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s2 | LPI overall 2018, latest for Senegal (LP.LPI.OVRL.XQ) | 2.25, no later value | 2.25, no value 2019-2024 | api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download) | match |
| home/s9 | IMF WEO general government debt 2019 / 2023 / 2024 / 2025 | 79.5 / 120.6 / 136.1 / 127.7 | 79.5 / 120.6 / 136.1 / 127.7 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| home/s9 | IMF WEO current account 2023 / 2024 / 2025 | -19.8 / -11.5 / -1.2 | -19.8 / -11.5 / -1.2 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| home/s9 | IMF WEO inflation 2024 / 2025 | 0.8 / 1.4 | 0.8 / 1.4 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| s9 | IMF WEO real GDP growth 2024 / 2025, nothing after 2025 | 6.5 / 6.7 | 6.5 / 6.7, series ends 2025 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| s9-debt | IMF code SSA = 'Sub-Saharan Africa' (groups); SSQ = 'Sub-Saharan Africa (Region)' (regions) | IMF aggregate | SSA is an IMF analytical group | imf.org datamapper api v1/groups and v1/regions | match |
| home/s2 | TI CPI 2025 score and rank | 46, 65 of 182 | 46, 65 of 182 | transparency.org/en/countries/senegal | match |
| home/s7 | WTO tariff profile of Senegal (SN_e.pdf) unchanged since download | same file | SHA-256 0a35c066... identical | wto.org tariff_profiles/SN_e.pdf | match |
| s9-waemu-inflation | BCEAO bulletin September 2026 unchanged since download | same file | SHA-256 fa936919... identical | bceao.int bulletin Sept 2026 | match |
| s9-monthly-ramp/tonnes | ANSD BMSCE September 2026 | same file | not checked: TLS certificate error on ansd.sn | ansd.sn | online check not possible |

The World Bank API reports a database update on 2026-11-11, after our 2026-11-07 download. Every value I re-fetched is unchanged. The WTO tariff profile and the BCEAO September 2026 bulletin are byte-identical to the saved files (same SHA-256), so they have not been revised.

## 4. Rules checked

- Sources: 621 of 621 `sources[]` entries in the 144 charts match a `data/MANIFEST.csv` row on URL and retrieved date (`r4_cite.py`, `r4_cite_out.csv`). The one gap is in coverage, not accuracy (F4).
- Ranks: N counts World Bank economies with a value, aggregates excluded. Sub-Saharan Africa is the World Bank's 48 economies. I built the set from the raw World Bank country metadata, and it is identical to `data/clean/regions.csv` read with `keep_default_na=False` (48 of 48, Namibia included; `r4_v_regions.py`). 1 is the best in the stated direction, and ties share the best rank. Every rank I re-derived matches, including the special universes (WTO tariff profiles with the EU counted once, TiVA's 80, Eora's 174, B-READY's 100, the IMF Africa files, and the FDI rank rule with and without its exclusions).
- % of GDP: WDI GDP everywhere except section 9 and the IMF 3.3% net FDI quote (F1).
- 2025 FDI: marked preliminary on every UNCTAD flow and stock chart (`preliminary_x: [2025]`) and in the rank-table labels and text (G1.4 met).

## 5. Full table, one row per chart

Checks = rows in my result files that name the chart. Cite = source entries matching the manifest. The row-level table (every number, with shown value, re-derived value, raw file, result and note) is in section 7 and in `reviews/wave5/scratch/r4_v_full_table.csv`.

| Chart | Checks | Match | Cite | Headline rank | Main raw file | Result | Note |
|---|---|---|---|---|---|---|---|
| gravity-coefficients | 50 | 50 | 11/11 |  | data/clean/trade_bilateral_totals.parquet | match |  |
| gravity-distance-elasticity-by-year | 8 | 8 | 11/11 |  | data/clean/trade_bilateral_totals.parquet | match | CI band uses z = 1.96 (display rounding only). |
| gravity-distance-scatter | 7 | 7 | 3/3 |  | data/clean/trade_bilateral_totals.parquet | match |  |
| gravity-partner-residuals | 19 | 19 | 11/11 |  | data/clean/trade_bilateral_totals.parquet | match |  |
| gravity-peer-distance-elasticity | 28 | 28 | 3/3 |  | data/clean/trade_bilateral_totals.parquet | match |  |
| gravity-predicted-vs-observed | 12 | 12 | 11/11 |  | data/clean/trade_bilateral_totals.parquet | match | Predicted values printed to 4 decimals (rounding only). |
| s1-enrollment | 18 | 18 | 3/3 |  | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match |  |
| s1-facts-table | 12 | 12 | 13/13 |  | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match |  |
| s1-growth-decomposition | 9 | 9 | 3/3 |  | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-hdi-trend | 16 | 16 | 2/2 | rank 169 of 193, 27 of 48 SSA (2023) | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-human-development-table | 27 | 27 | 7/7 | rank 169 of 193, 27 of 48 SSA (2023) | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match |  |
| s1-income-peers | 10 | 10 | 2/2 |  | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-income-timeline | 12 | 12 | 24/24 |  | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-life-expectancy | 8 | 8 | 2/2 | rank 161 of 217, 6 of 48 SSA (2024) | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match |  |
| s1-literacy | 11 | 11 | 2/2 | rank 101 of 108, 29 of 35 SSA (2023) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match |  |
| s1-phases-table | 25 | 25 | 2/2 |  | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match |  |
| s1-timeline-events | 2 | 2 | 24/24 |  | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |  |
| s2-bready-pillars | 33 | 33 | 4/4 |  | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match |  |
| s2-bready-topics | 130 | 130 | 8/8 | rank 59 of 100, 7 of 27 SSA (2025) | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | Citation gap: 9 topic rows (BE, BL, US, LB, FS, TX, DR, MC, BI) have no IC.BRE.* source entry (files are in the manifest). |
| s2-cpi-ranks | 98 | 98 | 2/2 | rank 65 of 182, 6 of 48 SSA (2025) | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-cpi-trend | 10 | 10 | 3/3 | rank 65 of 182, 6 of 48 SSA (2025) | data/raw/ti_cpi/CPI2025_Results.xlsx | match |  |
| s2-doing-business | 33 | 33 | 6/6 | rank 123 of 190, 16 of 48 SSA (2019) | data/raw/doing_business/*.json | match |  |
| s2-gdp-levels | 7 | 7 | 3/3 |  | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-peers | 7 | 7 | 2/2 | rank 109 of 200, 14 of 46 SSA (2024) | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match |  |
| s2-gdp-per-capita-ppp | 8 | 8 | 2/2 | rank 160 of 195, 20 of 46 SSA (2024) | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_124 | match |  |
| s2-gdp-per-capita-usd | 6 | 6 | 2/2 | rank 168 of 200, 20 of 46 SSA (2024) | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match |  |
| s2-gini | 7 | 7 | 4/4 | rank 90 of 151, 14 of 44 SSA (2021) | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match |  |
| s2-index-ranks | 20 | 20 | 13/13 |  | derived | match |  |
| s2-lpi-components | 106 | 106 | 10/10 | rank 141 of 160, 28 of 39 SSA (2018) | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-ranks | 57 | 57 | 9/9 | rank 141 of 160, 28 of 39 SSA (2018) | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-lpi-trend | 18 | 18 | 2/2 | rank 141 of 160, 28 of 39 SSA (2018) | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |  |
| s2-macro-ranks | 17 | 17 | 8/8 |  | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207 | match |  |
| s2-poverty-215 | 7 | 7 | 4/4 | rank 102 of 140, 7 of 40 SSA (2021) | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |  |
| s2-poverty-300 | 7 | 7 | 5/5 | rank 114 of 151, 11 of 44 SSA (2021) | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match |  |
| s2-real-growth | 9 | 9 | 4/4 | rank 45 of 183, 17 of 46 SSA (2005-2025) | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match |  |
| s2-wgi-radar | 104 | 104 | 5/5 | rank 119 of 215, 10 of 48 SSA (2025) | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv_v2_23017.csv | match |  |
| s2-wgi-ranks | 61 | 61 | 2/2 | rank 119 of 215, 10 of 48 SSA (2025) | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match |  |
| s2-wgi-rule-of-law | 2 | 2 | 3/3 | rank 119 of 215, 10 of 48 SSA (2025) | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv_v2_63711.csv | match |  |
| s3-baci-vs-wdi | 15 | 15 | 6/6 |  | BACI | match |  |
| s3-commodity-shift | 13 | 13 | 3/3 |  | data/clean/trade_world_hs2.parquet | match |  |
| s3-composition-shift-table | 46 | 46 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-concentration-table | 54 | 54 | 2/2 |  | data/clean/trade_bilateral_totals.parquet | match |  |
| s3-current-account | 7 | 7 | 3/3 |  | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_488 | match |  |
| s3-export-destinations-blocs | 5 | 5 | 2/2 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-export-partners | 39 | 39 | 2/2 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-export-structure | 2 | 2 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-exports-imports-gdp | 4 | 4 | 2/2 |  | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match |  |
| s3-fuel-export-share | 8 | 8 | 3/3 |  | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |  |
| s3-fuel-exports-comtrade | 18 | 18 | 5/5 |  | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |  |
| s3-goods-balance | 12 | 12 | 3/3 |  | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-goods-balance-peers | 8 | 8 | 2/2 |  | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_csv_v2_23525.csv | match |  |
| s3-import-partners | 46 | 46 | 2/2 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-import-structure | 5 | 5 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-openness | 11 | 11 | 2/2 | rank 107 of 172, 18 of 42 SSA (2024) | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-openness-rank | 15 | 15 | 2/2 |  | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match |  |
| s3-partner-hhi-exports | 12 | 12 | 2/2 | rank 62 of 208, 8 of 48 SSA (2024) | data/clean/trade_bilateral_totals.parquet | match |  |
| s3-partner-hhi-imports | 10 | 10 | 2/2 | rank 19 of 208, 1 of 48 SSA (2024) | data/clean/trade_bilateral_totals.parquet | match |  |
| s3-partner-shares | 8 | 8 | 1/1 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-services-balance | 6 | 6 | 2/2 |  | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-balance-peers | 5 | 5 | 3/3 |  | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-services-share | 5 | 5 | 2/2 |  | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match |  |
| s3-structure-2025-comtrade | 14 | 14 | 4/4 |  | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.json | match |  |
| s3-top-exports | 45 | 45 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s3-top-imports | 43 | 43 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s4-abundance-ratios | 53 | 53 | 2/2 |  | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker | 26 | 26 | 2/2 | rank 145 of 173, 21 of 45 SSA (2023) | data/raw/pwt/pwt110.xlsx | match |  |
| s4-capital-per-worker-trend | 5 | 5 | 1/1 |  | data/raw/pwt/pwt110.xlsx | match |  |
| s4-chapter-detail | 37 | 37 | 3/3 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-endowments-table | 23 | 23 | 5/5 |  | data/raw/pwt/pwt110.xlsx | match |  |
| s4-fuel-share | 3 | 3 | 2/2 |  | data/clean/trade_world_hs4.parquet | match |  |
| s4-labour-rca-lpi | 43 | 43 | 6/6 | rank 121 of 208, 16 of 48 SSA (2023) | data/clean/trade_world_hs2.parquet | match |  |
| s4-rca-broad-groups | 15 | 15 | 4/4 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-rca-fuels-effect | 29 | 29 | 2/2 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-rca-heatmap | 15 | 15 | 2/2 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-rca-senegal-trend | 13 | 13 | 4/4 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-rca-shift-table | 144 | 144 | 2/2 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-resource-rents | 14 | 14 | 3/3 | rank 73 of 197, 33 of 46 SSA (2021) | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_243 | match |  |
| s4-top5-peers | 62 | 62 | 2/2 |  | data/clean/trade_world_hs2.parquet | match |  |
| s4-top5-rca | 34 | 34 | 3/3 |  | data/clean/trade_world_hs2.parquet | match |  |
| s5-eora-gap-check | 28 | 28 | 3/3 |  | trade_world_hs2 | match |  |
| s5-eora-peers | 11 | 11 | 3/3 |  | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-eora-peers-split | 18 | 18 | 2/2 |  | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-export-coverage | 14 | 14 | 3/3 |  | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |  |
| s5-foreign-content-share | 1 | 1 | 3/3 |  | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-forward-foreign-industries | 20 | 20 | 2/2 |  | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |  |
| s5-forwardness-country | 9 | 9 | 2/2 | rank 47 of 80, 8 of 8 SSA (2022) | data/clean/gvc_wb_country_year.csv | match |  |
| s5-forwardness-sectors | 2 | 2 | 2/2 |  | data/clean/gvc_wb_sector.csv | match |  |
| s5-participation-sen-civ | 7 | 7 | 3/3 |  | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-rank-table | 22 | 22 | 3/3 | rank 54 of 80, 4 of 8 SSA (2022) | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-sectors-foreign-content | 2 | 2 | 2/2 |  | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sectors-table | 59 | 59 | 3/3 |  | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |  |
| s5-sources-disagree | 18 | 18 | 4/4 |  | data/clean/gvc_wb_country_year.csv | match |  |
| s5-ssa-participation | 27 | 27 | 3/3 |  | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |  |
| s5-value-added-vs-gross | 9 | 9 | 2/2 |  | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |  |
| s5-wb-sectors-table | 161 | 161 | 2/2 |  | data/clean/gvc_wb_sector.csv | match |  |
| s6-debt-share-stock | 15 | 15 | 3/3 |  | data/raw/imf/imf_iip_di_positions.csv | match | Title says 2003-2024 but plots Ghana 2025. Ghana 2025 = 2024 x 1.4067 in IMF IIP (share identical). |
| s6-fdi-motives | 3 | 3 | 9/9 |  | BCEAO | match |  |
| s6-flows-by-sector | 14 | 14 | 2/2 |  | BCEAO | match |  |
| s6-greenfield-ma | 11 | 11 | 4/4 |  | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |  |
| s6-greenfield-ma-peers | 30 | 30 | 7/7 | rank 37 of 142, 16 of 41 SSA (2016-2025) | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match | CIV 270/24 = 11.25 shown 11.2 (half-even rounding). |
| s6-inflows-by-instrument | 15 | 15 | 8/8 |  | data/raw/imf/imf_bop_di_flows.csv | match |  |
| s6-inflows-gdp | 13 | 13 | 6/6 | rank 8 of 144, 4 of 40 SSA (2024) | UNCTAD | match | SSA line 2003-2011 leaves out Sudan (UNCTAD code 736), 0.1-0.24 pts low. 2025 flagged preliminary. |
| s6-inflows-usd | 7 | 7 | 2/2 |  | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-inward-stock-gdp | 5 | 5 | 5/5 | rank 35 of 144, 10 of 41 SSA (2024) | UNCTAD | match |  |
| s6-outflows-gdp | 7 | 7 | 4/4 | rank 71 of 124, 11 of 31 SSA (2015-2024) | UNCTAD | match |  |
| s6-outward-destinations | 41 | 41 | 5/5 |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-outward-stock-gdp | 4 | 4 | 5/5 | rank 86 of 129, 12 of 32 SSA (2024) | data/raw/unctadstat/US_FdiFlowsStock.csv | match |  |
| s6-rank-exclusions | 7 | 7 | 4/4 |  | UNCTAD | match |  |
| s6-rank-table | 46 | 46 | 5/5 | rank 8 of 144, 4 of 40 SSA (2024) | UNCTAD | match |  |
| s6-stock-by-source | 38 | 38 | 3/3 |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-mirror | 31 | 31 | 3/3 |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-stock-source-trend | 68 | 68 | 1/1 |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s6-waemu-stock-by-sector | 29 | 29 | 4/4 |  | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf | match |  |
| s7-agreements | 49 | 49 | 15/15 |  | desta_list_of_treaties_02_03.csv | match |  |
| s7-bits-fdi-sources | 26 | 26 | 2/2 |  | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |  |
| s7-bits-table | 50 | 50 | 2/2 |  | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bits-timeline | 6 | 6 | 1/1 |  | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |  |
| s7-bloc-members | 34 | 34 | 6/6 |  | etat_des_lieux_offres_tarifaires_septembre_2026.txt | match |  |
| s7-bound-applied | 29 | 29 | 7/7 |  | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match |  |
| s7-cet-bands | 22 | 22 | 3/3 |  | data/raw/wto_tariff_profiles/SN_e.pdf | match |  |
| s7-integration-stages | 10 | 10 | 10/10 |  | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | Note credits the 1 Jan 2000 customs-union date to BCEAO; it is in the WTO RTA export, not in the BCEAO files. |
| s7-investment-provisions | 5 | 5 | 2/2 |  | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |  |
| s7-market-access | 66 | 66 | 2/2 |  | SN_e.pdf | match |  |
| s7-ntm-chapters | 29 | 29 | 1/1 |  | wits_ntm_dataavailability.html | match |  |
| s7-ntm-coverage | 12 | 12 | 3/3 |  | wits_ntm_summary_SEN.html | match |  |
| s7-ntm-sectors | 30 | 30 | 1/1 |  | wits_ntm_summary_SEN.html | match |  |
| s7-restrictions | 19 | 19 | 9/9 |  | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match |  |
| s7-sez-regime | 21 | 21 | 7/7 |  | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf | match |  |
| s7-tariff-peers | 24 | 24 | 3/3 | rank 95 of 132, 10 of 36 SSA (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match |  |
| s7-tariff-ranks | 39 | 39 | 3/3 | rank 95 of 132, 10 of 36 SSA (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match |  |
| s9-current-account | 7 | 7 | 8/8 | rank 95 of 193, 15 of 47 SSA (2025) | IMF | match | Exports, trade balance and net FDI ratios on IMF GDP: outside D2 scope (D2 = debt and current account). |
| s9-debt | 11 | 11 | 4/4 | rank 182 of 191, 45 of 46 SSA (2025) | IMF | match | SSA line = IMF analytical group 'SSA'; WEO region 'SSQ' is 1.7-4.2 pts higher. |
| s9-export-mix | 13 | 13 | 5/5 |  | Comtrade | match |  |
| s9-fiscal-balance | 8 | 8 | 6/6 |  | CR19-28_2019-01_senegal_selected-issues.pdf | match | Note says WEO 13.7% (2024) is 'matching' IMF staff 13.4%. Ratios on IMF GDP, outside D2 scope. |
| s9-growth-split | 8 | 8 | 6/6 | rank 21 of 194, 8 of 47 SSA (2025) | IMF | match |  |
| s9-inflation-gap | 1 | 1 | 3/3 | rank 46 of 194, 11 of 47 SSA (2025) | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |  |
| s9-monthly-ramp | 15 | 14 | 3/3 |  | data/clean/ansd_bmsce_monthly.csv | see findings |  |
| s9-monthly-tonnes | 12 | 12 | 3/3 |  | data/clean/ansd_bmsce_monthly.csv | match |  |
| s9-oil-destinations | 17 | 17 | 3/3 |  | data/clean/trade_sen_hs6.parquet | match |  |
| s9-rer-under-peg | 8 | 8 | 5/5 | rank no global rank, 25 of 42 SSA (2025) | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |  |
| s9-sector-shares | 6 | 6 | 3/3 |  | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |  |
| s9-timeline | 17 | 17 | 11/11 |  | CR19-28_2019-01_senegal_selected-issues.pdf | match |  |
| s9-waemu-inflation | 5 | 5 | 1/1 |  | BCEAO | match |  |
| s9-what-to-watch | 3 | 3 | 13/13 |  | BCEAO | match | Primary income ratio on BCEAO GDP: outside D2 scope. |

## 6. Page text and takeaways

Rows without a chart id cover page text, takeaways and section-level facts: gravity 31, home 7, s1 15, s2 22, s3 26, s4 2, s5 3, s6 12, s7 19, s9 55, web 13. Every number in `content/*.md` and `analysis/*/takeaways.md` that is not a chart value was checked against its raw file or quoted passage, with the page or paragraph recorded in the row's note.

## 7. Row-level table (all numbers)

<details><summary>Show all rows (where, item, shown, re-derived, raw file, result)</summary>

| Where | Item | Shown | Re-derived | Raw file | Result |
|---|---|---|---|---|---|
| s1.md/home.md/s1-facts-table | population 2025 (million) | 18.9 | 18.932 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1.md/s1-facts-table | population 1960 (million) | 3.3 | 3.34091 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1.md/s1-facts-table | pop multiple 1960-2025 | 5.7 | 5.66671 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| home.md/s1.md/s1-facts-table | pop rank world (1=largest) | 68/217 | 68/217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| home.md/s1.md/s1-facts-table | pop rank SSA | 22/48 | 22/48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-facts-table note | WDI pop 2025 exact | 18931966 | 1.8932e+07 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-facts-table | pop 2025 (T1.6 json) | 18.9 | 18.932 | data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json | match |
| home.md/s1.md/s1-facts-table | surface area km2 (latest) | 196710 | 196710 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match |
| s1.md/s1-facts-table | land area km2 2024 | 192530 | 192530 | data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json | match |
| s1.md/s1-facts-table | density per km2 land 2024 | 96 | 96.0992 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1.md/s1-facts-table | urban % 2025 | 55.8 | 55.7672 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |
| s1.md/s1-facts-table | urban % 1960 | 22.6 | 22.6144 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match |
| s1.md/s1-income-timeline | GDPpc 1960 | 1151 | 1151 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-timeline | GDPpc 1994 | 935 | 934.692 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-timeline | GDPpc 2025 | 1582 | 1582.26 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home/s1/s1-income-timeline | GDPpc 2025 vs 1960 % above | 37 | 37.4679 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-timeline | 1994 % below 1960 | 19 | 18.7932 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1/s1-income-timeline | low year | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-timeline | first back above 1960 level | 2010 | 2010 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-income-timeline note | years back below after 2010 | 2011,2013 | 2011,2013 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home/s1.md | above 1960 level since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-income-timeline data | SEN series 1960-2025 max abs diff | 0 | 0.05 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-growth-decomposition | real GDP multiple 1960-2025 | 7.8 | 7.78991 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-growth-decomposition note | compounded growth multiple | 7.79 | 7.78991 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| s1-growth-decomposition note | multiple from levels | 7.79 | 7.78991 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-growth-decomposition note | GDP % a year | 3.2 | 3.2086 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-growth-decomposition note | pop % a year | 2.7 | 2.70456 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1.md/s1-growth-decomposition | GDPpc % a year | 0.5 | 0.49077 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-growth-decomposition data | Real GDP index max abs diff | 0 | 0.05 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-growth-decomposition data | Population index max abs diff | 0 | 0.05 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-growth-decomposition data | GDPpc index max abs diff | 0 | 0.05 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 1. Independe GDP g | 2.1 | 2.08357 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 1. Independe pop g | 2.9 | 2.85435 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-phases-table/s1.md/takeaways | 1. Independe GDPpc g | -0.7 | -0.749394 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 1. Independe GDPpc end | 998 | 997.715 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 1. Independe GDPpc change % | -13.3 | -13.3177 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 2. Crisis an GDP g | 2.5 | 2.52279 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 2. Crisis an pop g | 2.8 | 2.80149 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-phases-table/s1.md/takeaways | 2. Crisis an GDPpc g | -0.3 | -0.271106 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 2. Crisis an GDPpc end | 961 | 960.507 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 2. Crisis an GDPpc change % | -3.7 | -3.72932 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 3. Devaluati GDP g | 3.4 | 3.39733 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 3. Devaluati pop g | 2.5 | 2.4823 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-phases-table/s1.md/takeaways | 3. Devaluati GDPpc g | 0.9 | 0.892866 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 3. Devaluati GDPpc end | 1147 | 1147.39 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 3. Devaluati GDPpc change % | 19.5 | 19.4563 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 4. Plan Sene GDP g | 5.3 | 5.3031 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 4. Plan Sene pop g | 2.8 | 2.80342 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-phases-table/s1.md/takeaways | 4. Plan Sene GDPpc g | 2.4 | 2.43151 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 4. Plan Sene GDPpc end | 1459 | 1458.97 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 4. Plan Sene GDPpc change % | 27.2 | 27.1557 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 5. Oil, gas  GDP g | 6.6 | 6.57218 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table/s1.md | 5. Oil, gas  pop g | 2.3 | 2.33585 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| s1-phases-table/s1.md/takeaways | 5. Oil, gas  GDPpc g | 4.1 | 4.13964 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 5. Oil, gas  GDPpc end | 1582 | 1582.26 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-phases-table | 5. Oil, gas  GDPpc change % | 8.5 | 8.45065 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | SEN/SSF 1960 % | 99 | 99.4054 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | SEN/SSF 2025 % | 98 | 97.9727 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | SSF gain 1960-2025 % | 39 | 39.4782 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | CIV gain % | 67 | 66.5866 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | GHA gain % | 105 | 105.364 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | MLI gain % | 82 | 81.6936 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-income-peers | MLI first year | 1967 | 1967 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | other WA with 1960 data | 9 | 9 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1.md/s1-income-peers | of those, gained more | 6 | 6 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s1-income-peers data | all series max abs diff | 0 | 0.05 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home/s1/s1-hdi-trend | HDI 2023 | 0.53 | 0.53 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home/s1/s1-hdi-trend | SSA HDI 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home/s1/s1-hdi-trend | HDI rank world | 169/193 | 169/193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home/s1/s1-hdi-trend | HDI rank SSA (WB 48) | 27/48 | 27/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-hdi-trend note | UNDP published rank | 169 | 169 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-hdi-trend note | own HDI ranks vs UNDP published, mismatches | 0 | 0 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | HDI 1990 | 0.377 | 0.377 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | HDI change 1990-2023 | 0.153 | 0.153 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | SSA change 1990-2023 | 0.163 | 0.163 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | gap 1990 | 0.028 | 0.028 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | gap 2023 | 0.038 | 0.038 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | SSA HDI rank 1990 | 20/31 | 20/31 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | SSA HDI rank 2000 | 27/40 | 27/40 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | SSA HDI rank 2010 | 29/47 | 29/47 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md/s1-hdi-trend | SSA HDI rank 2023 | 27/48 | 27/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-hdi-trend data | all series max abs diff | 0 | 0 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | EYS 2023 | 9.1 | 9.14271 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | SSA EYS | 10.3 | 10.3456 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | EYS rank world | 177/195 | 177/195 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | EYS rank SSA | 34/48 | 34/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home/s1/s1-human-development-table | MYS 2023 | 2.9 | 2.93455 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home/s1/s1-human-development-table | SSA MYS | 6.2 | 6.16341 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | MYS gap | -3.2 | -3.22886 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | EYS gap | -1.2 | -1.2029 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | MYS rank world | 185/193 | 185/193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | MYS rank SSA | 41/48 | 41/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | UNDP LE 2023 | 68.7 | 68.683 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | UNDP LE rank world | 138/195 | 138/195 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | UNDP LE rank SSA | 6/48 | 6/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-human-development-table | GNIpc 2023 | 4202 | 4202.03 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-human-development-table | SSA GNIpc | 4352 | 4351.55 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1-human-development-table | GNIpc gap | -150 | -149.524 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | GNIpc rank world | 157/193 | 157/193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| takeaways s1 | GNIpc rank SSA | 19/48 | 19/48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1/s1-human-development-table | GNI rank minus HDI rank | -12 | -12 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md | CIV GNI rank minus HDI rank | -21 | -21 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md | GHA GNI rank minus HDI rank | -8 | -8 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md | MLI GNI rank minus HDI rank | -10 | -10 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md | MYS % of regional | 48 | 47.6125 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| s1.md | EYS % of regional | 88 | 88.3728 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time | match |
| home?/s1/s1-life-expectancy | LE 2024 | 68.9 | 68.924 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-life-expectancy | SSF LE 2024 | 62.8 | 62.8037 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-life-expectancy | LE gap 2024 | 6.1 | 6.12032 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-life-expectancy | LE gap 2000 | 6 | 5.97122 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-life-expectancy | LE rank world (window 2020-24) | 161/217 | 161/217 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-life-expectancy | LE rank SSA | 6/48 | 6/48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1-life-expectancy note | LE rank world (2024 only) | 161/217 | 161/217 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1-life-expectancy data | all series max abs diff | 0 | 0.005 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_c | match |
| s1/s1-human-development-table | literacy 2023 | 50.4 | 50.36 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-human-development-table | SSF literacy 2023 | 68.4 | 68.44 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1-human-development-table | literacy gap (table -18.1) | -18.1 | -18.08 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1.md/s1-literacy | literacy gap 18 points | 18 | 18.08 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-literacy | literacy rank world | 101/108 | 101/108 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-literacy | literacy rank SSA | 29/35 | 29/35 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1.md/s1-literacy note | high income among 108 | 16 | 16 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1.md/s1-literacy | CIV literacy 2021 | 50 | 50 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1.md/s1-literacy | GHA literacy 2021 | 76 | 76.49 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1.md/s1-literacy | MLI values in 2019-2023 | 0 | 0 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-literacy | SEN 2011 | 51.8 | 51.81 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-literacy | SEN 2013 | 43.5 | 43.53 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1-literacy note | SEN values 2002-2023 | 11 | 11 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1-literacy data | all series max abs diff | 0 | 0.05 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s1/s1-enrollment | primary SEN 2024 | 85.3 | 85.328 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-enrollment | primary SSF 2024 | 97.1 | 97.1016 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | primary rank world | 173/191 | 173/191 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | primary rank SSA | 34/41 | 34/41 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment note | primary latest common year | 2024 | 2024 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | primary CIV | 93.3 | 93.2964 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | primary GHA | 101 | 100.967 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | primary MLI | 72.8 | 72.7972 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| takeaways s1 | primary 2015 | 84.9 | 84.8971 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| takeaways s1 | primary 2019 | 83.3 | 83.2569 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1.md | primary missing years (2000-2024) | 2016,2017,2018 | 2016,2017,2018 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-enrollment | secondary SEN 2023 | 44.1 | 44.0674 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-enrollment | secondary SSF 2023 | 45.7 | 45.7079 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | secondary rank world | 160/175 | 160/175 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | secondary rank SSA | 21/34 | 21/34 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment note | secondary latest common year | 2023 | 2023 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | secondary CIV | 64 | 63.9608 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | secondary GHA | 77.8 | 77.8169 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | secondary MLI | 38.9 | 38.9389 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1.md | secondary 2015 | 50.5 | 50.5381 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1.md | secondary 2019 | 44.5 | 44.4625 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1.md | secondary missing years | 2003,2007,2009,2016,2017,2018 | 2003,2007,2009,2016,2017,2018 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-enrollment | tertiary SEN 2021 | 14.7 | 14.6824 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-enrollment | tertiary SSF 2021 | 9.3 | 9.27116 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | tertiary rank world | 129/153 | 129/153 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1/s1-human-development-table | tertiary rank SSA | 11/27 | 11/27 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment note | tertiary latest common year | 2021 | 2021 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | tertiary CIV | 10.8 | 10.7726 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | tertiary GHA | 19.2 | 19.2005 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1-enrollment data | tertiary MLI | nan | nan | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| takeaways s1 | SEN tertiary 2024 | 15.3 | 15.3302 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_ | match |
| s1.md/s1-timeline-events E04 | external debt % GNI 2005 | 35 | 35.3572 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |
| s1.md/s1-timeline-events E04 | external debt % GNI 2006 | 17 | 16.6357 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match |
| s1.md E11 | growth 2020 % | 1.3 | 1.34207 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| home/s2/s2-gdp-levels | GDP 2025 $bn | 37 | 37.0065 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2/s2-gdp-levels | GDP 2025/2005 | 3.4 | 3.36147 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2/s2-gdp-levels | GDP PPP 2025 bn | 103.4 | 103.429 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2/s2-gdp-levels | PPP/USD 2025 | 2.8 | 2.7949 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2/s2-gdp-peers | SEN/CIV GDP 2025 | 37 | 37.0905 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2/s2-gdp-peers | SEN/GHA GDP 2025 | 32 | 32.4022 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2/s2-gdp-peers | SEN/MLI GDP 2025 | 1.2 | 1.23071 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| home/s2/s2-gdp-peers | GDP rank 2024 world | 109/200 | 109/200 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| home/s2/s2-gdp-peers | GDP rank 2024 SSA | 14/46 | 14/46 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2-gdp-peers note | economies with 2025 GDP | 186 | 186 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2-gdp-levels data | all series max rel diff | 0 | 3.03732e-06 | WDI | match |
| s2-gdp-peers data | all series max rel diff | 0 | 4.91288e-05 | WDI | match |
| s2-gdp-per-capita-usd data | all series max rel diff | 0 | 1.16323e-07 | WDI | match |
| s2-gdp-per-capita-ppp data | all series max rel diff | 0 | 5.26089e-08 | WDI | match |
| s2-real-growth data | all series max abs diff | 0 | 4.99994e-05 | WDI | match |
| home/s2/s2-gdp-per-capita-usd | GDPpc 2025 $ | 1955 | 1954.71 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2/s2-gdp-per-capita-usd | SSF GDPpc 2025 | 1673 | 1673.07 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2/s2-gdp-per-capita-usd | years SEN above SSF (since 2023) | 2023,2024,2025 | 2023,2024,2025 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2-gdp-per-capita-usd | GDPpc rank world 2024 | 168/200 | 168/200 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2-gdp-per-capita-usd | GDPpc rank SSA 2024 | 20/46 | 20/46 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| home/s2/s2-gdp-per-capita-ppp | GDPpc PPP 2025 | 5463 | 5463.22 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2/s2-gdp-per-capita-ppp | PPP pc % of SSF | 94 | 94.4214 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2/s2-gdp-per-capita-ppp | above MLI, below CIV and GHA (2025) | True | True | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| home/s2/s2-gdp-per-capita-ppp | PPP pc rank world 2024 | 160/195 | 160/195 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| home/s2/s2-gdp-per-capita-ppp | PPP pc rank SSA 2024 | 20/46 | 20/46 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2-gdp-per-capita-ppp note | economies with 2025 PPP pc | 185 | 185 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2-gdp-per-capita-ppp note/takeaways | of 10 missing 2025, richer | 10/9 | 10/9 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| home/s2/s2-real-growth | real growth 2005-25 | 4.4 | 4.43633 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| home/s2/s2-real-growth | SSF real growth 2005-25 | 3.5 | 3.53642 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| s2/s2-real-growth | 2005-15 | 3.5 | 3.52287 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| s2/s2-real-growth | 2015-25 | 5.4 | 5.35786 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| home/s2/s2-real-growth | per person 2005-25 | 1.7 | 1.74695 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s2-macro-ranks | SSF per person 2005-25 | 0.8 | 0.837163 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s2/s2-real-growth | pop growth 2005-25 'about 2.6' | 2.6 | 2.64321 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| home/s2/s2-real-growth | avg growth rank world | 45/183 | 45/183 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| home/s2/s2-real-growth | avg growth rank SSA | 17/46 | 17/46 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_c | match |
| s2/s2-macro-ranks | per-person growth rank world | 89/183 | 89/183 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s2/s2-macro-ranks | per-person growth rank SSA | 21/46 | 21/46 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| s2/s2-macro-ranks | growth 2025 | 6.7 | 6.68228 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| s2-macro-ranks | SSF growth 2025 | 4.1 | 4.13928 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| s2/s2-macro-ranks | growth 2025 rank world | 20/186 | 20/186 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| s2/s2-macro-ranks | growth 2025 rank SSA | 7/46 | 7/46 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS | match |
| s2-macro-ranks | GDP 2024 bn | 32.2 | 32.17 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2-macro-ranks | SSF GDP 2024 bn | 1989.9 | 1989.93 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2-macro-ranks | PPP GDP 2024 bn | 94.3 | 94.3091 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2-macro-ranks | SSF PPP GDP 2024 bn | 7127.9 | 7127.87 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2-macro-ranks | PPP GDP rank world | 102/195 | 102/195 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2-macro-ranks | PPP GDP rank SSA | 14/46 | 14/46 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS | match |
| s2-macro-ranks | GDPpc 2024 | 1739 | 1738.73 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2-macro-ranks | SSF GDPpc 2024 | 1543 | 1542.66 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_c | match |
| s2-macro-ranks | PPP pc 2024 | 5097 | 5097.24 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2-macro-ranks | SSF PPP pc 2024 | 5526 | 5525.75 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS | match |
| s2/s2-gdp-levels note | years USD GDP fell while real grew | 2009,2010,2012,2015 | 2009,2010,2012,2015 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_c | match |
| s2/s2-gdp-levels note | of those, CFA lost value vs USD | 2009,2010,2012,2015 | 2009,2010,2012,2015 | data/raw/wdi/PA.NUS.FCRF/API_PA.NUS.FCRF_DS2_en_csv_v2_ | match |
| home/s2/s2-poverty-300 | SEN 2021 | 17.9 | 17.9 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| home/s2/s2-poverty-300 | SSF 2021 | 46.2 | 46.2 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| s2/s2-poverty-300 | SEN 2011 | 53.3 | 53.3 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| s2/s2-poverty-300 | SEN 2018 | 19.1 | 19.1 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| home/s2/s2-poverty-300 | rank world (1=least poor) | 114/151 | 114/151 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| home/s2/s2-poverty-300 | rank SSA | 11/44 | 11/44 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| s2-poverty-300 data | all series max abs diff | 0 | 0 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_ | match |
| home/s2/s2-poverty-215 | SEN 2021 | 9.9 | 9.9 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| home/s2/s2-poverty-215 | SSF 2019 (latest) | 36.7 | 36.7 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| s2/s2-poverty-215 | SEN 2011 | 41 | 41 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| s2/s2-poverty-215 | SEN 2018 | 9.2 | 9.2 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| home/s2/s2-poverty-215 | rank world | 102/140 | 102/140 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| home/s2/s2-poverty-215 | rank SSA | 7/40 | 7/40 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| s2-poverty-215 data | all series max abs diff | 0 | 0 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| home/s2/s2-gini | Gini 2021 | 36.2 | 36.2 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| s2/s2-gini | Gini 2018 | 38.3 | 38.3 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| home/s2/s2-gini | SSA median latest from 2015 | 38.4 | 38.35 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| s2/s2-gini | SSA economies with survey from 2015 | 44 | 44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| home/s2/s2-gini | rank world (1=most equal) | 90/151 | 90/151 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| home/s2/s2-gini | rank SSA | 14/44 | 14/44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| s2-gini data | all series max abs diff | 0 | 0 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_ | match |
| home/s2/s2-wgi-ranks | VA score 2025 | 60.7 | 60.6714 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-ranks | VA estimate 2025 | 0.16 | 0.160694 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | VA SSA avg score | 44.4 | 44.4063 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | VA global rank | 95/208 | 95/208 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | VA SSA rank | 9/48 | 9/48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2-wgi-ranks note | VA rank on score = rank on estimate | 95/208 | 95/208 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-ranks | VA SSA rank 2005 | 12/47 | 12/47 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2-wgi-ranks | VA CIV SSA rank | 18 of 48 | 18 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2-wgi-ranks | VA GHA SSA rank | 7 of 48 | 7 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2-wgi-ranks | VA MLI SSA rank | 35 of 48 | 35 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_c | match |
| s2/s2-wgi-radar | VA SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA SEN | 60.6714 | 60.6714 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA CIV | 47.7631 | 47.7631 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA GHA | 64.3342 | 64.3342 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA MLI | 34.7411 | 34.7411 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA BEN | 51.4714 | 51.4714 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA BFA | 35.6327 | 35.6327 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA GNB | 37.9891 | 37.9891 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA NER | 36.7535 | 36.7535 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA TGO | 38.7206 | 38.7206 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA CPV | 73.8835 | 73.8835 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA GMB | 53.8982 | 53.8982 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA GIN | 36.1347 | 36.1347 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA LBR | 58.0366 | 58.0366 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA NGA | 45.5953 | 45.5953 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA SLE | 49.1622 | 49.1622 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| s2-wgi-radar data | VA SSF | 44.4063 | 44.4063 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | PV score 2025 | 62.7 | 62.6917 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-ranks | PV estimate 2025 | -0.17 | -0.166425 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | PV SSA avg score | 54.2 | 54.207 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | PV global rank | 137/215 | 137/215 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | PV SSA rank | 16/48 | 16/48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2-wgi-ranks note | PV rank on score = rank on estimate | 137/215 | 137/215 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-ranks | PV SSA rank 2005 | 19/47 | 19/47 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2-wgi-ranks | PV CIV SSA rank | 29 of 48 | 29 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2-wgi-ranks | PV GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2-wgi-ranks | PV MLI SSA rank | 48 of 48 | 48 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_c | match |
| s2/s2-wgi-radar | PV SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV SEN | 62.6917 | 62.6917 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV CIV | 53.0716 | 53.0716 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV GHA | 67.1453 | 67.1453 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV MLI | 21.8204 | 21.8204 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV BEN | 58.6236 | 58.6236 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV BFA | 34.0915 | 34.0915 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV GNB | 56.3073 | 56.3073 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV NER | 34.6344 | 34.6344 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV TGO | 50.7076 | 50.7076 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV CPV | 80.6565 | 80.6565 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV GMB | 66.2269 | 66.2269 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV GIN | 52.7835 | 52.7835 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV LBR | 63.2106 | 63.2106 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV NGA | 35.1427 | 35.1427 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV SLE | 58.7858 | 58.7858 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| s2-wgi-radar data | PV SSF | 54.207 | 54.207 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | GE score 2025 | 57.5 | 57.4731 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-ranks | GE estimate 2025 | 0.25 | 0.250601 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | GE SSA avg score | 38.1 | 38.1158 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | GE global rank | 89/213 | 89/213 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | GE SSA rank | 6/48 | 6/48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2-wgi-ranks note | GE rank on score = rank on estimate | 89/213 | 89/213 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-ranks | GE SSA rank 2005 | 10/47 | 10/47 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2-wgi-ranks | GE CIV SSA rank | 12 of 48 | 12 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2-wgi-ranks | GE GHA SSA rank | 7 of 48 | 7 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2-wgi-ranks | GE MLI SSA rank | 41 of 48 | 41 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_c | match |
| s2/s2-wgi-radar | GE SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE SEN | 57.4731 | 57.4731 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE CIV | 47.1405 | 47.1405 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE GHA | 55.0962 | 55.0962 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE MLI | 24.3325 | 24.3325 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE BEN | 48.9197 | 48.9197 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE BFA | 36.1518 | 36.1518 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE GNB | 22.2487 | 22.2487 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE NER | 34.6491 | 34.6491 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE TGO | 35.2197 | 35.2197 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE CPV | 62.8309 | 62.8309 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE GMB | 43.4965 | 43.4965 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE GIN | 33.9471 | 33.9471 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE LBR | 28.3631 | 28.3631 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE NGA | 33.6477 | 33.6477 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE SLE | 33.2977 | 33.2977 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2-wgi-radar data | GE SSF | 38.1158 | 38.1158 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| s2/s2-wgi-radar | GE SEN above all 3 peers | True | True | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | RQ score 2025 | 51 | 50.9674 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-ranks | RQ estimate 2025 | -0.26 | -0.26308 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | RQ SSA avg score | 43.2 | 43.2336 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | RQ global rank | 124/213 | 124/213 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | RQ SSA rank | 10/48 | 10/48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2-wgi-ranks note | RQ rank on score = rank on estimate | 124/213 | 124/213 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-ranks | RQ SSA rank 2005 | 8/47 | 8/47 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2-wgi-ranks | RQ CIV SSA rank | 8 of 48 | 8 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2-wgi-ranks | RQ GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2-wgi-ranks | RQ MLI SSA rank | 30 of 48 | 30 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_c | match |
| s2/s2-wgi-radar | RQ SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ SEN | 50.9674 | 50.9674 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ CIV | 52.621 | 52.621 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ GHA | 52.3244 | 52.3244 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ MLI | 41.5822 | 41.5822 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ BEN | 50.3956 | 50.3956 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ BFA | 44.628 | 44.628 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ GNB | 34.2733 | 34.2733 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ NER | 42.3124 | 42.3124 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ TGO | 47.3086 | 47.3086 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ CPV | 55.6353 | 55.6353 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ GMB | 44.4021 | 44.4021 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ GIN | 39.1202 | 39.1202 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ LBR | 40.6 | 40.6 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ NGA | 44.3834 | 44.3834 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ SLE | 36.499 | 36.499 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| s2-wgi-radar data | RQ SSF | 43.2336 | 43.2336 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | RL score 2025 | 55.5 | 55.4562 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-ranks | RL estimate 2025 | -0.19 | -0.192705 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | RL SSA avg score | 45.5 | 45.4909 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | RL global rank | 119/215 | 119/215 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | RL SSA rank | 10/48 | 10/48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2-wgi-ranks note | RL rank on score = rank on estimate | 119/215 | 119/215 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-ranks | RL SSA rank 2005 | 7/47 | 7/47 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2-wgi-ranks | RL CIV SSA rank | 17 of 48 | 17 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2-wgi-ranks | RL GHA SSA rank | 8 of 48 | 8 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2-wgi-ranks | RL MLI SSA rank | 34 of 48 | 34 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| s2/s2-wgi-radar | RL SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL SEN | 55.4562 | 55.4562 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL CIV | 50.0373 | 50.0373 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL GHA | 58.6117 | 58.6117 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL MLI | 39.0834 | 39.0834 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL BEN | 51.1166 | 51.1166 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL BFA | 43.4762 | 43.4762 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL GNB | 37.7308 | 37.7308 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL NER | 40.0595 | 40.0595 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL TGO | 48.292 | 48.292 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL CPV | 66.1251 | 66.1251 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL GMB | 52.1175 | 52.1175 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL GIN | 38.7267 | 38.7267 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL LBR | 44.636 | 44.636 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL NGA | 42.9537 | 42.9537 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL SLE | 44.7449 | 44.7449 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-radar data | RL SSF | 45.4909 | 45.4909 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2-wgi-rule-of-law data | all series max abs diff | 0 | 4.98e-05 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv | match |
| s2/s2-wgi-rule-of-law | RL best regional year | 2005 | 2005 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | CC score 2025 | 51.1 | 51.0706 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-ranks | CC estimate 2025 | 0.15 | 0.150111 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2/s2-wgi-ranks | CC SSA avg score | 34.1 | 34.0524 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| home/s2/s2-wgi-ranks | CC global rank | 88/215 | 88/215 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| home/s2/s2-wgi-ranks | CC SSA rank | 6/48 | 6/48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2-wgi-ranks note | CC rank on score = rank on estimate | 88/215 | 88/215 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-ranks | CC SSA rank 2005 | 8/47 | 8/47 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2-wgi-ranks | CC CIV SSA rank | 13 of 48 | 13 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2-wgi-ranks | CC GHA SSA rank | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2-wgi-ranks | CC MLI SSA rank | 28 of 48 | 28 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_c | match |
| s2/s2-wgi-radar | CC SEN above SSA avg | True | True | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC SEN | 51.0706 | 51.0706 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC CIV | 42.5204 | 42.5204 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC GHA | 45.795 | 45.795 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC MLI | 29.0958 | 29.0958 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC BEN | 43.7809 | 43.7809 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC BFA | 43.5076 | 43.5076 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC GNB | 19.8056 | 19.8056 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC NER | 33.175 | 33.175 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC TGO | 33.8187 | 33.8187 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC CPV | 66.3359 | 66.3359 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC GMB | 37.7401 | 37.7401 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC GIN | 26.5568 | 26.5568 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC LBR | 28.5906 | 28.5906 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC NGA | 26.5008 | 26.5008 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC SLE | 32.2286 | 32.2286 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2-wgi-radar data | CC SSF | 34.0524 | 34.0524 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2/s2-wgi-radar | CC SEN above all 3 peers | True | True | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv | match |
| s2/s2-wgi-ranks | dimensions with improved SSA rank since 2005 | 4 | 4 | data/raw/wgi/*EST* | match |
| s2-cpi-ranks | 2012 SEN score | 36 | 36 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2012 global rank | 94 of 176 | 94 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2012 SSA rank | 16 of 47 | 16 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2012 own rank = TI rank | 94 | 94 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2012 SSA avg | 33 | 33.2979 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2012 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2012 90% CI (TI Lower/Upper CI) | 33 to 39 | 33 to 39 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2012 SEN score timeseries vs historical | 36 | 36 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2013 SEN score | 41 | 41 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2013 global rank | 77 of 177 | 77 of 177 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2013 SSA rank | 11 of 48 | 11 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2013 own rank = TI rank | 77 | 77 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2013 SSA avg | 32 | 32.0417 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2013 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2013 90% CI (TI Lower/Upper CI) | 39 to 43 | 39 to 43 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2013 SEN score timeseries vs historical | 41 | 41 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2014 SEN score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2014 global rank | 69 of 175 | 69 of 175 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2014 SSA rank | 10 of 47 | 10 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2014 own rank = TI rank | 69 | 69 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2014 SSA avg | 33 | 32.7021 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2014 sources | 8 | 8 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2014 90% CI (TI Lower/Upper CI) | 39 to 47 | 39 to 47 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2014 SEN score timeseries vs historical | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2015 SEN score | 44 | 44 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2015 global rank | 61 of 168 | 61 of 168 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2015 SSA rank | 8 of 46 | 8 of 46 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2015 own rank = TI rank | 61 | 61 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2015 SSA avg | 32 | 32.2609 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2015 sources | 8 | 8 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2015 90% CI (TI Lower/Upper CI) | 40 to 48 | 40 to 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2015 SEN score timeseries vs historical | 44 | 44 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2016 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2016 global rank | 64 of 176 | 64 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2016 SSA rank | 7 of 45 | 7 of 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2016 own rank = TI rank | 64 | 64 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2016 SSA avg | 31 | 31.4889 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2016 sources | 8 | 8 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2016 90% CI (TI Lower/Upper CI) | 40 to 49 | 40 to 49 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2016 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2017 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2017 global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2017 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2017 own rank = TI rank | 66 | 66 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2017 SSA avg | 32 | 32.0417 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2017 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2017 90% CI (TI Lower/Upper CI) | 41 to 49 | 41 to 49 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2017 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2018 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2018 global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2018 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2018 own rank = TI rank | 67 | 67 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2018 SSA avg | 32 | 32.2708 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2018 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2018 90% CI (TI Lower/Upper CI) | 41 to 49 | 41 to 49 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2018 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2019 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2019 global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2019 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2019 own rank = TI rank | 66 | 66 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2019 SSA avg | 32 | 32.2917 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2019 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2019 90% CI (TI Lower/Upper CI) | 42 to 48 | 42 to 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2019 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2020 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2020 global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2020 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2020 own rank = TI rank | 67 | 67 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2020 SSA avg | 32 | 32.4167 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2020 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2020 90% CI (TI Lower/Upper CI) | 43 to 47 | 43 to 47 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2020 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2021 SEN score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2021 global rank | 73 of 180 | 73 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2021 SSA rank | 9 of 48 | 9 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2021 own rank = TI rank | 73 | 73 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2021 SSA avg | 33 | 32.5625 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2021 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2021 90% CI (TI Lower/Upper CI) | 41 to 45 | 41 to 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2021 SEN score timeseries vs historical | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2022 SEN score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2022 global rank | 72 of 180 | 72 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2022 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2022 own rank = TI rank | 72 | 72 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2022 SSA avg | 32 | 32.4375 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2022 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2022 90% CI (TI Lower/Upper CI) | 41 to 45 | 41 to 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2022 SEN score timeseries vs historical | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2023 SEN score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2023 global rank | 70 of 180 | 70 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2023 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2023 own rank = TI rank | 70 | 70 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2023 SSA avg | 33 | 32.875 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2023 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2023 90% CI (TI Lower/Upper CI) | 41 to 45 | 41 to 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2023 SEN score timeseries vs historical | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2024 SEN score | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2024 global rank | 69 of 180 | 69 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2024 SSA rank | 7 of 48 | 7 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2024 own rank = TI rank | 69 | 69 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2024 SSA avg | 33 | 32.5417 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2024 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2024 90% CI (TI Lower/Upper CI) | 43 to 47 | 43 to 47 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2024 SEN score timeseries vs historical | 45 | 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-ranks | 2025 SEN score | 46 | 46 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2025 global rank | 65 of 182 | 65 of 182 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2025 SSA rank | 6 of 48 | 6 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks note | 2025 own rank = TI rank | 65 | 65 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2025 SSA avg | 32 | 32.1042 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2025 sources | 9 | 9 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-ranks | 2025 90% CI (TI Lower/Upper CI) | 44 to 48 | 44 to 48 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi (raw consistency) | 2025 SEN score timeseries vs historical | 46 | 46 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-trend note | own ranks vs TI ranks, all countries 2012-2025, diffs | 0 | 0 | data/raw/ti_cpi/CPI2025_Results.xlsx [CPI Historical] | match |
| s2-cpi-trend note | 2025 CI (TI Lower/Upper CI) | 44.1 to 47.9 | 44.1 to 47.9 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-trend note | N range 2012-2025 | 168 to 182 | 168 to 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | CIV 2025 score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | CIV 2025 SSA rank | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | GHA 2025 score | 43 | 43 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | GHA 2025 SSA rank | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | MLI 2025 score | 28 | 28 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2/s2-cpi-trend | MLI 2025 SSA rank | 27 of 48 | 27 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-cpi-trend data | all series max abs diff | 0 | 3.33333e-05 | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-bready-topics | P1.RF SEN score | 67.4 | 67.4228 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P1.RF SSA avg | 60.4 | 60.353 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P1.RF all-100 avg | 66.3 | 66.292 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P1.RF global rank | 48 of 100 | 48 of 100 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P1.RF SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P1.RF CIV score | 68.5 | 68.46 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P1.RF GHA score | 68.9 | 68.8771 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P1.RF MLI score | 66.0 | 65.9917 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS SEN score | 44.0 | 44.0008 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS SSA avg | 38.9 | 38.9235 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS all-100 avg | 53.8 | 53.8248 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P2.PS global rank | 70 of 100 | 70 of 100 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P2.PS SSA rank | 10 of 27 | 10 of 27 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS CIV score | 46.9 | 46.9429 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS GHA score | 50.0 | 49.9935 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P2.PS MLI score | 35.4 | 35.4009 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE SEN score | 56.7 | 56.7358 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE SSA avg | 51.7 | 51.7282 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE all-100 avg | 59.9 | 59.8769 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P3.OE global rank | 61 of 100 | 61 of 100 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | P3.OE SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE CIV score | 47.9 | 47.8974 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE GHA score | 51.7 | 51.7255 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | P3.OE MLI score | 47.5 | 47.5135 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS SEN score | 58.6 | 58.5578 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS SSA avg | 60.9 | 60.8567 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS all-100 avg | 71.8 | 71.8296 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BE.OS global rank | 77 of 100 | 77 of 100 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BE.OS SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS CIV score | 69.7 | 69.6946 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS GHA score | 69.2 | 69.2068 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BE.OS MLI score | 41.5 | 41.4872 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS SEN score | 49.1 | 49.1302 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS SSA avg | 48.7 | 48.6629 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS all-100 avg | 59.6 | 59.5555 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BL.OS global rank | 74 of 100 | 74 of 100 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BL.OS SSA rank | 11 of 27 | 11 of 27 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS CIV score | 45.2 | 45.2244 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS GHA score | 58.7 | 58.7347 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | BL.OS MLI score | 48.6 | 48.557 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS SEN score | 64.3 | 64.2538 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS SSA avg | 56.6 | 56.558 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS all-100 avg | 70.5 | 70.5231 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | US.OS global rank | 67 of 100 | 67 of 100 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | US.OS SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS CIV score | 65.7 | 65.7415 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS GHA score | 65.2 | 65.2172 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | US.OS MLI score | 62.4 | 62.3839 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS SEN score | 70.9 | 70.8898 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS SSA avg | 61.5 | 61.5231 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS all-100 avg | 65.2 | 65.2446 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | LB.OS global rank | 22 of 100 | 22 of 100 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | LB.OS SSA rank | 4 of 27 | 4 of 27 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS CIV score | 70.8 | 70.7741 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS GHA score | 71.5 | 71.4664 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | LB.OS MLI score | 57.0 | 57.0173 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS SEN score | 65.8 | 65.8178 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS SSA avg | 58.5 | 58.5124 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS all-100 avg | 69.0 | 68.9619 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | FS.OS global rank | 69 of 100 | 69 of 100 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | FS.OS SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS CIV score | 56.2 | 56.2092 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS GHA score | 72.0 | 72.0197 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | FS.OS MLI score | 60.1 | 60.0815 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS SEN score | 55.3 | 55.3066 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS SSA avg | 47.2 | 47.17 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS all-100 avg | 59.0 | 59.0014 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.OS global rank | 59 of 100 | 59 of 100 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.OS SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS CIV score | 41.0 | 40.9639 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS GHA score | 53.5 | 53.4759 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.OS MLI score | 54.0 | 54.0491 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS SEN score | 54.2 | 54.1667 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS SSA avg | 48.3 | 48.2572 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS all-100 avg | 54.0 | 53.9653 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | TX.OS global rank | 54 of 100 | 54 of 100 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | TX.OS SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS CIV score | 52.0 | 51.9921 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS GHA score | 50.4 | 50.3991 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | TX.OS MLI score | 54.1 | 54.0837 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS SEN score | 45.6 | 45.6328 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS SSA avg | 43.3 | 43.278 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS all-100 avg | 52.6 | 52.6355 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | DR.OS global rank | 66 of 100 | 66 of 100 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | DR.OS SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS CIV score | 50.4 | 50.3522 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS GHA score | 47.9 | 47.8916 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | DR.OS MLI score | 37.3 | 37.2892 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS SEN score | 43.9 | 43.8982 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS SSA avg | 38.7 | 38.7049 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS all-100 avg | 50.0 | 50.0302 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | MC.OS global rank | 64 of 100 | 64 of 100 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | MC.OS SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS CIV score | 43.2 | 43.1906 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS GHA score | 34.3 | 34.3394 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | MC.OS MLI score | 39.1 | 39.102 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS SEN score | 52.9 | 52.8776 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS SSA avg | 39.8 | 39.8262 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS all-100 avg | 48.2 | 48.2319 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BI.OS global rank | 42 of 100 | 42 of 100 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | BI.OS SSA rank | 6 of 27 | 6 of 27 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS CIV score | 50.2 | 50.1918 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS GHA score | 45.9 | 45.9028 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | BI.OS MLI score | 42.3 | 42.3027 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 SEN score | 50.2 | 50.2478 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 SSA avg | 50.3 | 50.3415 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 all-100 avg | 63.4 | 63.4299 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P1 global rank | 79 of 100 | 79 of 100 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P1 SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 CIV score | 48.7 | 48.7446 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 GHA score | 56.2 | 56.2013 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P1 MLI score | 67.8 | 67.7839 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 SEN score | 56.7 | 56.6627 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 SSA avg | 42.7 | 42.6613 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 all-100 avg | 54.0 | 53.9611 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P2 global rank | 45 of 100 | 45 of 100 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P2 SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 CIV score | 50.4 | 50.3968 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 GHA score | 64.7 | 64.6825 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P2 MLI score | 38.0 | 37.9881 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 SEN score | 59.0 | 59.0093 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 SSA avg | 48.5 | 48.5072 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 all-100 avg | 59.6 | 59.6131 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P3 global rank | 55 of 100 | 55 of 100 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| home/s2/s2-bready-topics | IT.P3 SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 CIV score | 23.8 | 23.7503 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 GHA score | 39.5 | 39.5438 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-topics | IT.P3 MLI score | 56.4 | 56.3752 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF SEN | 67.4228 | 67.4228 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF CIV | 68.46 | 68.46 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF GHA | 68.8771 | 68.8771 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF MLI | 65.9917 | 65.9917 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF BEN | 68.5539 | 68.5539 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF BFA | 63.2324 | 63.2324 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF TGO | 66.2578 | 66.2578 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF CPV | 63.7102 | 63.7102 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF GMB | 53.974 | 53.974 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF SLE | 56.9639 | 56.9639 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P1.RF SSF | 60.353 | 60.353 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS SEN | 44.0008 | 44.0008 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS CIV | 46.9429 | 46.9429 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS GHA | 49.9935 | 49.9935 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS MLI | 35.4009 | 35.4009 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS BEN | 57.8739 | 57.8739 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS BFA | 40.8619 | 40.8619 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS TGO | 60.9151 | 60.9151 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS CPV | 34.5439 | 34.5439 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS GMB | 27.2193 | 27.2193 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS SLE | 30.0029 | 30.0029 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P2.PS SSF | 38.9235 | 38.9235 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE SEN | 56.7358 | 56.7358 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE CIV | 47.8974 | 47.8974 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE GHA | 51.7255 | 51.7255 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE MLI | 47.5135 | 47.5135 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE BEN | 54.2162 | 54.2162 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE BFA | 49.9751 | 49.9751 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE TGO | 57.3841 | 57.3841 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE CPV | 56.5516 | 56.5516 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE GMB | 45.7906 | 45.7906 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE SLE | 45.6132 | 45.6132 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2-bready-pillars data | P3.OE SSF | 51.7282 | 51.7282 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v | match |
| s2/s2-bready-topics | best topic in region | Topic: Labor (4) | Topic: Labor (4) | IC.BRE.* | match |
| s2/s2-bready-topics | worst topic in region | Topic: Business Entry (14) | Topic: Business Entry (14) | IC.BRE.* | match |
| s2-lpi (raw consistency) | OVRL JSON vs CSV max diff 2007-2018 | 0 | 0.004986 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | OVRL SEN 2018 | 2.25 | 2.25238 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-ranks | OVRL SSA avg 2018 | 2.45 | 2.44898 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | OVRL global rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | OVRL SSA rank | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-ranks note | OVRL official rank 2018 | 141 | 141 | data/raw/lpi/LP.LPI.OVRL.RK/API_LP.LPI.OVRL.RK_DS66_en_ | match |
| s2-lpi-ranks | OVRL CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-ranks | OVRL GHA SSA rank | 13 of 39 | 13 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-ranks | OVRL MLI SSA rank | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL SEN | 2.2524 | 2.25238 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL CIV | 3.0823 | 3.08225 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL GHA | 2.5653 | 2.56535 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL MLI | 2.5903 | 2.59027 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL BEN | 2.7499 | 2.74989 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL BFA | 2.6215 | 2.62146 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL GNB | 2.3871 | 2.38711 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL NER | 2.0699 | 2.06995 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL TGO | 2.4475 | 2.44746 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL GMB | 2.4012 | 2.40119 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL GIN | 2.2009 | 2.20086 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL LBR | 2.2292 | 2.2292 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL NGA | 2.5321 | 2.53208 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL SLE | 2.078 | 2.07803 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-components data | OVRL SSF | 2.449 | 2.44898 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi (raw consistency) | CUST JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | CUST SEN 2018 | 2.17 | 2.16924 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2/s2-lpi-ranks | CUST SSA avg 2018 | 2.27 | 2.26549 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | CUST global rank | 130 of 160 | 130 of 160 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | CUST SSA rank | 23 of 39 | 23 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-ranks note | CUST official rank 2018 | 130 | 130 | data/raw/lpi/LP.LPI.CUST.RK/API_LP.LPI.CUST.RK_DS66_en_ | match |
| s2-lpi-ranks | CUST CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-ranks | CUST GHA SSA rank | 11 of 39 | 11 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-ranks | CUST MLI SSA rank | 24 of 39 | 24 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST SEN | 2.1692 | 2.16924 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST CIV | 2.7792 | 2.77917 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST GHA | 2.4522 | 2.45221 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST MLI | 2.1538 | 2.15385 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST BEN | 2.5625 | 2.5625 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST BFA | 2.4129 | 2.41288 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST GNB | 2.008 | 2.00795 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST NER | 1.7655 | 1.7655 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST TGO | 2.3144 | 2.31439 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST GMB | 2.0769 | 2.07692 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST GIN | 2.447 | 2.44702 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST LBR | 1.9056 | 1.90563 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST NGA | 1.9667 | 1.96667 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST SLE | 1.8182 | 1.81818 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi-components data | CUST SSF | 2.2655 | 2.26549 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match |
| s2-lpi (raw consistency) | INFR JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | INFR SEN 2018 | 2.22 | 2.22429 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2/s2-lpi-ranks | INFR SSA avg 2018 | 2.20 | 2.20301 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | INFR global rank | 118 of 160 | 118 of 160 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | INFR SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-ranks note | INFR official rank 2018 | 118 | 118 | data/raw/lpi/LP.LPI.INFR.RK/API_LP.LPI.INFR.RK_DS66_en_ | match |
| s2-lpi-ranks | INFR CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-ranks | INFR GHA SSA rank | 9 of 39 | 9 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-ranks | INFR MLI SSA rank | 14 of 39 | 14 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR SEN | 2.2243 | 2.22429 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR CIV | 2.8868 | 2.88681 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR GHA | 2.4429 | 2.44289 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR MLI | 2.3025 | 2.30254 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR BEN | 2.497 | 2.497 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR BFA | 2.4307 | 2.43074 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR GNB | 1.7797 | 1.77974 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR NER | 2.0011 | 2.00111 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR TGO | 2.2325 | 2.23245 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR GMB | 1.8189 | 1.81893 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR GIN | 1.5556 | 1.55556 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR LBR | 1.9144 | 1.91442 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR NGA | 2.5597 | 2.55972 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR SLE | 1.8182 | 1.81818 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi-components data | INFR SSF | 2.203 | 2.20301 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match |
| s2-lpi (raw consistency) | ITRN JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | ITRN SEN 2018 | 2.36 | 2.36339 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2/s2-lpi-ranks | ITRN SSA avg 2018 | 2.52 | 2.52152 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | ITRN global rank | 128 of 160 | 128 of 160 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | ITRN SSA rank | 25 of 39 | 25 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-ranks note | ITRN official rank 2018 | 128 | 128 | data/raw/lpi/LP.LPI.ITRN.RK/API_LP.LPI.ITRN.RK_DS66_en_ | match |
| s2-lpi-ranks | ITRN CIV SSA rank | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-ranks | ITRN GHA SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-ranks | ITRN MLI SSA rank | 12 of 39 | 12 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN SEN | 2.3634 | 2.36339 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN CIV | 3.2073 | 3.20732 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN GHA | 2.5338 | 2.5338 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN MLI | 2.7025 | 2.70254 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN BEN | 2.7339 | 2.73389 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN BFA | 2.9177 | 2.91775 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN GNB | 2.5341 | 2.53409 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN NER | 2.0011 | 2.00111 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN TGO | 2.5189 | 2.51894 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN GMB | 2.7053 | 2.70533 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN GIN | 2.322 | 2.32202 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN LBR | 2.082 | 2.082 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN NGA | 2.5222 | 2.52222 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN SLE | 2.1843 | 2.1843 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi-components data | ITRN SSF | 2.5215 | 2.52152 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match |
| s2-lpi (raw consistency) | LOGS JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | LOGS SEN 2018 | 2.11 | 2.10664 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2/s2-lpi-ranks | LOGS SSA avg 2018 | 2.39 | 2.38974 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | LOGS global rank | 149 of 160 | 149 of 160 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | LOGS SSA rank | 32 of 39 | 32 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-ranks note | LOGS official rank 2018 | 149 | 149 | data/raw/lpi/LP.LPI.LOGS.RK/API_LP.LPI.LOGS.RK_DS66_en_ | match |
| s2-lpi-ranks | LOGS CIV SSA rank | 1 of 39 | 1 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-ranks | LOGS GHA SSA rank | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-ranks | LOGS MLI SSA rank | 17 of 39 | 17 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS SEN | 2.1066 | 2.10664 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS CIV | 3.2271 | 3.22711 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS GHA | 2.5066 | 2.5066 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS MLI | 2.4505 | 2.45049 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS BEN | 2.5023 | 2.50233 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS BFA | 2.46 | 2.45996 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS GNB | 2.2841 | 2.28409 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS NER | 2.1 | 2.1 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS TGO | 2.2497 | 2.24972 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS GMB | 2.2053 | 2.20533 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS GIN | 2.072 | 2.07202 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS LBR | 2.1391 | 2.13907 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS NGA | 2.3986 | 2.39861 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS SLE | 2 | 2 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi-components data | LOGS SSF | 2.3897 | 2.38974 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match |
| s2-lpi (raw consistency) | TRAC JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | TRAC SEN 2018 | 2.11 | 2.10664 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2/s2-lpi-ranks | TRAC SSA avg 2018 | 2.50 | 2.5041 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | TRAC global rank | 150 of 160 | 150 of 160 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | TRAC SSA rank | 33 of 39 | 33 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-ranks note | TRAC official rank 2018 | 150 | 150 | data/raw/lpi/LP.LPI.TRAC.RK/API_LP.LPI.TRAC.RK_DS66_en_ | match |
| s2-lpi-ranks | TRAC CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-ranks | TRAC GHA SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-ranks | TRAC MLI SSA rank | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC SEN | 2.1066 | 2.10664 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC CIV | 3.1362 | 3.1362 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC GHA | 2.5709 | 2.57094 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC MLI | 3.077 | 3.07702 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC BEN | 2.7484 | 2.74842 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC BFA | 2.4015 | 2.40151 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC GNB | 2.7841 | 2.78409 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC NER | 2.2233 | 2.22333 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC TGO | 2.4496 | 2.44963 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC GMB | 2.8053 | 2.80533 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC GIN | 2.697 | 2.69702 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC LBR | 2.0482 | 2.04817 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC NGA | 2.6847 | 2.68472 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC SLE | 2.2727 | 2.27273 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi-components data | TRAC SSF | 2.5041 | 2.5041 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match |
| s2-lpi (raw consistency) | TIME JSON vs CSV max diff 2007-2018 | 0 | 0.005 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json vs data/raw/l | match |
| home/s2/s2-lpi-ranks | TIME SEN 2018 | 2.52 | 2.5184 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2/s2-lpi-ranks | TIME SSA avg 2018 | 2.77 | 2.77208 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | TIME global rank | 145 of 160 | 145 of 160 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| home/s2/s2-lpi-ranks | TIME SSA rank | 31 of 39 | 31 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-ranks note | TIME official rank 2018 | 145 | 145 | data/raw/lpi/LP.LPI.TIME.RK/API_LP.LPI.TIME.RK_DS66_en_ | match |
| s2-lpi-ranks | TIME CIV SSA rank | 5 of 39 | 5 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-ranks | TIME GHA SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-ranks | TIME MLI SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME SEN | 2.5184 | 2.5184 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME CIV | 3.2271 | 3.22711 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME GHA | 2.8709 | 2.87094 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME MLI | 2.827 | 2.82702 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME BEN | 3.4157 | 3.41574 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME BFA | 3.0379 | 3.03788 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME GNB | 2.8563 | 2.85633 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME NER | 2.3344 | 2.33445 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME TGO | 2.8789 | 2.87889 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME GMB | 2.7053 | 2.70533 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME GIN | 2.0369 | 2.03689 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME LBR | 3.2463 | 3.24635 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME NGA | 3.0683 | 3.06833 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME SLE | 2.3383 | 2.33833 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2-lpi-components data | TIME SSF | 2.7721 | 2.77208 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match |
| s2/s2-lpi-ranks | components below SSA avg | 5 | 5 | data/raw/lpi | match |
| s2/s2-lpi-components | rank range 2018 | 115 to 159 | 115 to 159 | data/raw/lpi/LP.LPI.OVRL.RK.LB/API_LP.LPI.OVRL.RK.LB_DS | match |
| s2/s2-lpi-trend | 2007 global rank | 101 of 150 | 101 of 150 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2007 SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2010 global rank | 58 of 155 | 58 of 155 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2010 SSA rank | 2 of 36 | 2 of 36 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2012 global rank | 110 of 155 | 110 of 155 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2012 SSA rank | 17 of 38 | 17 of 38 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2014 global rank | 101 of 160 | 101 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2014 SSA rank | 11 of 42 | 11 of 42 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2016 global rank | 132 of 160 | 132 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2016 SSA rank | 26 of 40 | 26 of 40 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2018 global rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | 2018 SSA rank | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | 2010 score | 2.86 | 2.86315 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | peak year | 2010 | 2010 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | editions with SEN | 6 | 6 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend note | LPI 2023 economies / SSA | 139/26 | 139/26 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2/s2-lpi-trend | SEN in 2023 | False | False | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-lpi-trend data | all series max abs diff | 0 | 5e-05 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s2-doing-business | SEN score | 59.3 | 59.275 | data/raw/doing_business/*.json | match |
| s2-doing-business | SEN global rank | 123 of 190 | 123 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | SEN SSA rank | 16 of 48 | 16 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | SEN TAB score | 60.9 | 60.8517 | data/raw/doing_business/*.json | match |
| s2-doing-business | SEN TAB global rank | 142 of 190 | 142 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | SEN TAB SSA rank | 22 of 48 | 22 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV score | 60.7 | 60.688 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV global rank | 110 of 190 | 110 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV SSA rank | 11 of 48 | 11 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV TAB score | 52.4 | 52.4434 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV TAB global rank | 163 of 190 | 163 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | CIV TAB SSA rank | 30 of 48 | 30 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA score | 60.0 | 59.9602 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA global rank | 118 of 190 | 118 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA SSA rank | 13 of 48 | 13 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA TAB score | 54.8 | 54.8393 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA TAB global rank | 158 of 190 | 158 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | GHA TAB SSA rank | 28 of 48 | 28 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI score | 52.9 | 52.9447 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI global rank | 148 of 190 | 148 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI SSA rank | 23 of 48 | 23 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI TAB score | 73.3 | 73.2998 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI TAB global rank | 95 of 190 | 95 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | MLI TAB SSA rank | 7 of 48 | 7 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS score | 81.5 | 81.4681 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS global rank | 13 of 190 | 13 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS SSA rank | 1 of 48 | 1 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS TAB score | 81.0 | 81.0027 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS TAB global rank | 73 of 190 | 73 of 190 | data/raw/doing_business/*.json | match |
| s2-doing-business | MUS TAB SSA rank | 4 of 48 | 4 of 48 | data/raw/doing_business/*.json | match |
| s2-doing-business | SSA avg score | 51.8 | 51.8461 | data/raw/doing_business/*.json | match |
| s2-doing-business | SSA avg TAB | 53.6 | 53.5522 | data/raw/doing_business/*.json | match |
| s2-doing-business | best SSA economy | MUS | MUS | data/raw/doing_business/*.json | match |
| takeaways s2 | re-rank all scores -> SEN | 124 | 124 | data/raw/doing_business/*.json | match |
| home/s2/s2-index-ranks | current measures | 12 | 12 | s2-index-ranks (re-derived ranks above) | match |
| s2/s2-index-ranks | top quarter of SSA (rank/N<=0.25) | 7 | 7 | derived | match |
| s2/s2-index-ranks | governance measures in top quarter | 6 of 7 | 6 of 7 | derived | match |
| s2/s2-index-ranks | world middle two quarters | 11 | 11 | derived | match |
| s2/s2-index-ranks | LPI world bottom quarter | True | True | derived | match |
| s2/s2-index-ranks | LPI SSA lower half | True | True | derived | match |
| s2-index-ranks | place label WGI Voice and Accountability | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label WGI Political Stability | in the upper half | in the upper half | derived | match |
| s2-index-ranks | place label WGI Government Effectiveness | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label WGI Regulatory Quality | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label WGI Rule of Law | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label WGI Control of Corruption | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label Corruption Perceptions Index | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label Logistics Performance Index (n | in the lower half | in the lower half | derived | match |
| s2-index-ranks | place label B-READY Regulatory Framework ( | in the top quarter | in the top quarter | derived | match |
| s2-index-ranks | place label B-READY Public Services (pilla | in the upper half | in the upper half | derived | match |
| s2-index-ranks | place label B-READY Operational Efficiency | in the upper half | in the upper half | derived | match |
| s2-index-ranks | place label B-READY International Trade (t | in the upper half | in the upper half | derived | match |
| s2-index-ranks | place label Doing Business 2020, ease of d | in the upper half | in the upper half | derived | match |
| s2-index-ranks | place label Doing Business 2020, trading a | in the upper half | in the upper half | derived | match |
| home/s3/s3-openness | openness 2025 | 71.1 | 71.0687 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness | openness 2003 | 50.8 | 50.8212 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness | peak value | 79.4 | 79.3974 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness | peak year | 2022 | 2022 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness | avg 2011-2024 SEN | 63.1 | 63.0953 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness | avg 2011-2024 SSF | 57.8 | 57.8405 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness note | SSF years in window | 2011-2024 | 2011-2024 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| home/s3/s3-openness | rank 2024 world | 107/172 | 107/172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| home/s3/s3-openness | rank 2024 SSA | 18/42 | 18/42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness note | 2024 latest year with >=160 reporting | True | True | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | world median 2024 | 79.9 | 79.9473 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | SSA median 2024 | 59 | 59.015 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | SEN 2024 value | 68.2 | 68.2364 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | SEN world rank | 107 of 172 | 107 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | SEN SSA rank | 18 of 42 | 18 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | CIV 2024 value | 51.3 | 51.265 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | CIV world rank | 130 of 172 | 130 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | CIV SSA rank | 23 of 42 | 23 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | GHA 2024 value | 69 | 68.9669 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | GHA world rank | 106 of 172 | 106 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | GHA SSA rank | 17 of 42 | 17 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | MLI 2024 value | 49.8 | 49.7665 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-openness-rank | MLI world rank | 133 of 172 | 133 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | MLI SSA rank | 25 of 42 | 25 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness-rank | SSF 2024 value | 55.7 | 55.6768 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3-openness data | all series max abs diff | 0 | 4.93939e-05 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_c | match |
| s3/s3-exports-imports-gdp | imports % GDP 2025 | 38.6 | 38.5808 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_c | match |
| s3/s3-exports-imports-gdp | exports % GDP 2025 | 32.5 | 32.4879 | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_c | match |
| s3/s3-exports-imports-gdp | gap 2025 | 6.1 | 6.09297 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_c | match |
| s3-exports-imports-gdp data | all series max abs diff | 0 | 4.9494e-05 | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_c | match |
| home/s3/s3-goods-balance | goods deficit years 2003-2023 | 21 | 21 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | SEN BoP last year | 2023 | 2023 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | goods X 2023 bn | 5.5 | 5.52041 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | goods M 2023 bn | 10.8 | 10.841 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | goods gap 2023 bn | 5.3 | 5.32057 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| home/s3/s3-goods-balance | goods balance % GDP 2023 | -17.3 | -17.3329 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | widest $ deficit year | 2023 | 2023 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | widest % GDP deficit year | 2008 | 2008 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | widest % GDP deficit | -20.2 | -20.1774 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | X growth multiple 2003-23 | 4.4 | 4.3932 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance | M growth multiple 2003-23 | 5.3 | 5.252 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-services-balance | services X 2023 bn | 1.5 | 1.48043 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-balance | services M 2023 bn | 4.1 | 4.07523 | data/raw/wdi/BM.GSR.NFSV.CD/API_BM.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-balance | services deficit 2023 bn | 2.6 | 2.5948 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| home/s3/s3-services-balance | services balance % GDP 2023 | -8.5 | -8.45314 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-balance | services surplus years since 2003 | 0 | 0 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-balance-peers | services avg % GDP 2003-2023 | -2.2 | -2.1654 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | CIV latest goods year | 2024 | 2024 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | CIV goods % GDP 2024 | 6.3 | 6.26227 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-services-balance-peers | CIV services % GDP 2024 | -6.2 | -6.22017 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | GHA latest goods year | 2025 | 2025 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | GHA goods % GDP 2025 | 12.1 | 12.0794 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-services-balance-peers | GHA services % GDP 2025 | -4 | -4.00952 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | MLI latest goods year | 2024 | 2024 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-goods-balance-peers | MLI goods % GDP 2024 | 0 | -0.0447846 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3/s3-services-balance-peers | MLI services % GDP 2024 | -4.8 | -4.78877 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3-goods-balance-peers note | CIV BoP starts | 2005 | 2005 | data/raw/wdi/BN.GSR.MRCH.CD/API_BN.GSR.MRCH.CD_DS2_en_c | match |
| s3-goods-balance-peers data | all series max abs diff | 0 | 4.99131e-05 | WDI BoP | match |
| s3-services-balance-peers data | all series max abs diff | 0 | 4.90053e-05 | WDI BoP | match |
| s3-services-share data | all series max abs diff | 0 | 4.92789e-05 | WDI BoP | match |
| s3-current-account data | all series max abs diff | 0 | 4.98282e-05 | WDI BoP | match |
| s3-goods-balance data | all series max abs diff (bn) | 0 | 4.7388e-05 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_c | match |
| s3-services-balance data | all series max abs diff (bn) | 0 | 4.90155e-05 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-current-account | CA deficit years | 21 of 21 | 21 of 21 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS | match |
| s3/s3-current-account | CA avg | -8.6 | -8.5892 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS | match |
| s3/s3-current-account | CA widest | -19.9 | -19.9486 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS | match |
| s3/s3-current-account | CA widest year | 2022 | 2022 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS | match |
| s3/s3-current-account | CA 2023 | -19.8 | -19.7803 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS | match |
| s3/s3-current-account | G&S balance % GDP 2023 | -25.8 | -25.786 | data/raw/wdi/BN.GSR.GNFS.CD/API_BN.GSR.GNFS.CD_DS2_en_c | match |
| s3/s3-services-share | services share 2003 | 31.1 | 31.1294 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-share | services share 2023 | 21.1 | 21.1464 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-share | services share peak | 41.5 | 41.4902 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3/s3-services-share | peak year | 2007 | 2007 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_c | match |
| s3-baci-vs-wdi data | all series max abs diff (bn) | 0 | 4.7388e-05 | BACI clean + WDI raw | match |
| s3/s3-baci-vs-wdi | import gap min | 30.8 | 30.7832 | BACI clean / data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRC | match |
| s3/s3-baci-vs-wdi | import gap max | 56.1 | 56.0837 | BACI clean / data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRC | match |
| s3/s3-baci-vs-wdi | import gap median | 39.8 | 39.7832 | BACI clean / data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRC | match |
| s3/s3-baci-vs-wdi | export gap min | -16.9 | -16.8561 | BACI clean / data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRC | match |
| s3/s3-baci-vs-wdi | export gap max | 26.8 | 26.7673 | BACI clean / data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRC | match |
| s3/s3-baci-vs-wdi | export gap median | 6.2 | 6.15909 | BACI clean / data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRC | match |
| takeaways s3 | export years within 10% | 11 | 11 | derived | match |
| s3/s3-baci-vs-wdi | BACI imports 2024 bn | 14.2 | 14.1657 | data/clean/trade_sen_hs6.parquet | match |
| s3/s3-baci-vs-wdi | customs imports 2024 bn | 11.4 | 11.389 | data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS | match |
| s3/s3-baci-vs-wdi | BACI vs customs imports 2024 % | 24.4 | 24.3803 | data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS | match |
| s3/s3-baci-vs-wdi | BACI exports 2024 bn | 6.8 | 6.82764 | data/clean/trade_sen_hs6.parquet | match |
| s3/s3-baci-vs-wdi | customs exports 2024 bn | 6.3 | 6.31 | data/raw/wdi/TX.VAL.MRCH.CD.WT/API_TX.VAL.MRCH.CD.WT_DS | match |
| s3/s3-baci-vs-wdi | CIV median import gap | 22.7 | 22.6549 | BACI clean bilateral / data/raw/wdi/BM.GSR.MRCH.CD/API_ | match |
| s3/s3-baci-vs-wdi | GHA median import gap | 10.6 | 10.6059 | BACI clean bilateral / data/raw/wdi/BM.GSR.MRCH.CD/API_ | match |
| s3/s3-baci-vs-wdi | MLI median import gap | 35.1 | 35.0584 | BACI clean bilateral / data/raw/wdi/BM.GSR.MRCH.CD/API_ | match |
| s3/s3-structure-2025-comtrade | 2025 total exports bn | 10 | 9.97399 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_TOTAL | match |
| s3-fuel-exports-comtrade data | HS2709 2023 bn | 0.0263 | 0.0263203 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2023_HS270 | match |
| s3-fuel-exports-comtrade data | HS2709 2024 bn | 0.7639 | 0.763878 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_HS270 | match |
| s3-fuel-exports-comtrade data | HS2709 2025 bn | 2.6306 | 2.63057 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_HS270 | match |
| s3-fuel-exports-comtrade data | HS2710 2023 bn | 1.1019 | 1.10188 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2023_HS270 | match |
| s3-fuel-exports-comtrade data | HS2710 2024 bn | 1.2788 | 1.27883 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_HS270 | match |
| s3-fuel-exports-comtrade data | HS2710 2025 bn | 1.4604 | 1.4604 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_HS270 | match |
| s3-fuel-exports-comtrade data | HS2711 2023 bn | 0.0069 | 0.0069463 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2023_HS270 | match |
| s3-fuel-exports-comtrade data | HS2711 2024 bn | 0.011 | 0.0109596 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_HS270 | match |
| s3-fuel-exports-comtrade data | HS2711 2025 bn | 0.2086 | 0.208577 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_HS270 | match |
| s3/s3-fuel-exports-comtrade | crude 2024 bn | 0.76 | 0.763878 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | crude 2025 bn | 2.63 | 2.63057 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | HS2711 2024 bn | 0.01 | 0.0109596 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | HS2711 2025 bn | 0.21 | 0.208577 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | HS2711 2023 $m | 6.9 | 6.9463 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | HS2711 2024 $m | 11 | 10.9596 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | HS2710 2025 'near 1.46' | 1.46 | 1.4604 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-exports-comtrade | crude tonnes 2025 (million) | 5.12 | 5.11989 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-fuel-export-share | crude share 2025 % | 26.4 | 26.3743 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3-fuel-export-share data | crude share 2024 % | 12.105 | 12.1049 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3-fuel-export-share data | crude share 2023 % | 0.495 | 0.495032 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| home/s3/s3-fuel-export-share | all fuels share 2025 % | 43.2 | 43.2298 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-fuel-export-share data | all fuels share 2024 % | 32.711 | 32.7115 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Agriculture and food (denominator: TOTAL) | 14.83 | 14.83 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Fish (denominator: TOTAL) | 6.9055 | 6.90546 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Fuels and mining (denominator: TOTAL) | 57.3666 | 57.3666 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Chemicals (denominator: TOTAL) | 9.6709 | 9.67089 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Manufacturing (denominator: TOTAL) | 11.2155 | 11.2155 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2024 Other (denominator: TOTAL) | 0.0115 | 0.0115144 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Agriculture and food (denominator: TOTAL) | 9.8408 | 9.84083 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Fish (denominator: TOTAL) | 5.3633 | 5.36329 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Fuels and mining (denominator: TOTAL) | 66.1258 | 66.1258 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Chemicals (denominator: TOTAL) | 7.2564 | 7.25645 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Manufacturing (denominator: TOTAL) | 11.3818 | 11.3818 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3-structure-2025-comtrade data | 2025 Other (denominator: TOTAL) | 0.0318 | 0.0318465 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2025_AG2.j | match |
| s3/s3-structure-2025-comtrade | 2025 fuels and mining % | 66.1 | 66.1258 | chart | match |
| s3/s3-export-partners | bunkers share of 2024 exports % | 5.7 | 5.65535 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | MLI 2024 share | 20.7703 | 20.7703 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | CHN 2024 share | 11.3599 | 11.3599 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | IND 2024 share | 9.2127 | 9.21271 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | CHE 2024 share | 12.0463 | 12.0463 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | ESP 2024 share | 3.958 | 3.95805 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | USA 2024 share | 3.4738 | 3.4738 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | GMB 2024 share | 2.7076 | 2.70759 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | AUS 2024 share | 2.304 | 2.30402 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | GIN 2024 share | 2.9872 | 2.98725 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-export-partners data (Comtrade) | CIV 2024 share | 2.7209 | 2.7209 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | CHN 2024 share | 11.8127 | 11.8127 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | FRA 2024 share | 9.8909 | 9.89093 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | RUS 2024 share | 8.3585 | 8.3585 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | IND 2024 share | 4.5846 | 4.58457 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | BEL 2024 share | 5.5911 | 5.59113 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | ARE 2024 share | 5.6676 | 5.66765 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | NGA 2024 share | 4.5394 | 4.53942 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | ESP 2024 share | 2.6754 | 2.67539 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | TUR 2024 share | 3.286 | 3.28601 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3-import-partners data (Comtrade) | NIC 2024 share | 3.3165 | 3.31648 | data/raw/comtrade/T1.2_comtrade_preview_SEN_*2024_TOTAL | match |
| s3/s3-import-partners | China imports own report $bn | 1.35 | 1.34535 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-import-partners | China share own report % | 11.8 | 11.8127 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3/s3-import-partners | China imports BACI $bn | 2.51 | 2.50999 | data/clean/trade_sen_hs6.parquet | match |
| s3/s3-import-partners | BACI - own report total gap $bn | 2.78 | 2.77662 | BACI clean vs Comtrade TOTAL | match |
| s3/s3-import-partners | China piece of gap $bn | 1.16 | 1.16464 | BACI clean vs Comtrade | match |
| s3/s3-import-partners | China piece of gap % | 42 | 41.9445 | derived | match |
| takeaways s3 | Nicaragua share own report % | 3.3 | 3.31648 | data/raw/comtrade/T1.2_comtrade_preview_SEN_* | match |
| s3-export-structure data | all group shares max abs diff | 0 | 4.96576e-05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-structure data | all group shares max abs diff | 0 | 4.97164e-05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3 | fuels+mining exp 2003 | 13 | 12.9514 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3 | fuels+mining exp 2024 | 53.6 | 53.589 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | agri exp 2024 | 17.9 | 17.9167 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | manuf exp 2024 | 12.9 | 12.9102 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | chem exp 2024 | 9.4 | 9.37415 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | chem exp 2003 | 21.4 | 21.3565 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | fish exp 2024 | 6.2 | 6.18071 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | fish exp 2003 | 25.8 | 25.7747 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | manuf imp 2024 | 46.2 | 46.1553 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | manuf imp 2003 | 44.1 | 44.1467 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | agri imp 2024 | 19.1 | 19.1087 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | chem imp 2024 | 6.3 | 6.26963 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-structure | manuf+chem imp 2024 | 52.4 | 52.4249 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-structure | manuf+chem imp 2003 | 53.1 | 53.0933 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-structure | fuels+mining imp 2024 | 27.7 | 27.7332 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-composition-shift-table | chem+manuf exp 2003 | 41.1 | 41.1419 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-composition-shift-table | chem+manuf exp 2024 | 22.3 | 22.2843 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-export-structure | BACI exports 2024 $bn | 6.8 | 6.82764 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-structure | BACI imports 2024 $bn | 14.2 | 14.1657 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Agriculture and food 2003 | 20.1 | 20.0834 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Agriculture and food 2013 | 24.2 | 24.1562 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Agriculture and food 2024 | 17.9 | 17.9167 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fish 2003 | 25.8 | 25.7747 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fish 2013 | 15.2 | 15.2406 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fish 2024 | 6.2 | 6.18071 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fuels (HS 27) 2003 | 8.2 | 8.15005 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fuels (HS 27) 2013 | 6.7 | 6.72329 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Fuels (HS 27) 2024 | 31 | 31.036 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Mining excluding fuels 2003 | 4.8 | 4.80138 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Mining excluding fuels 2013 | 25.3 | 25.2587 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Mining excluding fuels 2024 | 22.6 | 22.553 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Chemicals 2003 | 21.4 | 21.3565 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Chemicals 2013 | 7.7 | 7.73861 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Chemicals 2024 | 9.4 | 9.37415 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Manufacturing 2003 | 19.8 | 19.7854 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Manufacturing 2013 | 20.8 | 20.8457 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Manufacturing 2024 | 12.9 | 12.9102 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Other 2003 | 0 | 0.0485098 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Other 2013 | 0 | 0.0368654 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Exports Other 2024 | 0 | 0.0291908 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Agriculture and food 2003 | 26.8 | 26.7519 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Agriculture and food 2013 | 22.3 | 22.2884 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Agriculture and food 2024 | 19.1 | 19.1087 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fish 2003 | 0.2 | 0.1921 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fish 2013 | 0.3 | 0.299984 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fish 2024 | 0.7 | 0.730854 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fuels (HS 27) 2003 | 17.3 | 17.3194 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fuels (HS 27) 2013 | 25.9 | 25.8647 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Fuels (HS 27) 2024 | 26.8 | 26.8408 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Mining excluding fuels 2003 | 2.6 | 2.62764 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Mining excluding fuels 2013 | 0.7 | 0.674728 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Mining excluding fuels 2024 | 0.9 | 0.892344 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Chemicals 2003 | 8.9 | 8.94654 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Chemicals 2013 | 8 | 7.97946 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Chemicals 2024 | 6.3 | 6.26963 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Manufacturing 2003 | 44.1 | 44.1467 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Manufacturing 2013 | 42.9 | 42.8755 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Manufacturing 2024 | 46.2 | 46.1553 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Other 2003 | 0 | 0.0157044 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Other 2013 | 0 | 0.0171639 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-composition-shift-table | Imports Other 2024 | 0 | 0.00232241 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | fuels HS27 exp 2003 | 8.2 | 8.15005 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | fuels HS27 exp 2023 | 18.7 | 18.709 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3 | fuels HS27 exp 2024 | 31 | 31.036 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3 | mining excl fuels 2024 | 22.6 | 22.553 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-composition-shift-table | primary commodities 2003 | 59.4 | 59.3646 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-composition-shift-table | primary commodities 2024 | 79.6 | 79.579 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-commodity-shift | manufactures 2003 | 40.6 | 40.6354 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-commodity-shift | manufactures 2024 | 20.4 | 20.421 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-fuel-export-share | crude exports 2024 $bn | 0.92 | 0.918611 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-top-exports | crude share 2024 | 13.5 | 13.4543 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-fuel-export-share | refined share of fuel exports 2023 | 96.9 | 96.9302 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-fuel-exports-comtrade note | HS271113 share of HS2711 BACI 2024 | 99.98 | 99.9755 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-fuel-export-share data | BACI series max abs diff | 0 | 0.000480813 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports | top10 codes and order | 2710,2709,7108,2809,1202,0303, | 2710,2709,7108,2809,1202,0303, | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2710 2024 $m | 1175.7 | 1175.68 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2710 share 2003 | 5.98 | 5.98473 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2710 share 2013 | 6.41 | 6.41382 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2710 share 2024 | 17.22 | 17.2194 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2709 2024 $m | 918.6 | 918.611 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2709 share 2003 | 1.83 | 1.83312 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2709 share 2013 | 0 | 0.00386063 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2709 share 2024 | 13.45 | 13.4543 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 7108 2024 $m | 822.7 | 822.716 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 7108 share 2003 | 0.06 | 0.0579638 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 7108 share 2013 | 15.2 | 15.201 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 7108 share 2024 | 12.05 | 12.0498 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2809 2024 $m | 452.6 | 452.588 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2809 share 2003 | 11.01 | 11.0115 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2809 share 2013 | 3.53 | 3.53157 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2809 share 2024 | 6.63 | 6.62876 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 1202 2024 $m | 310.9 | 310.915 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 1202 share 2003 | 0.01 | 0.00867568 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 1202 share 2013 | 0.95 | 0.953497 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 1202 share 2024 | 4.55 | 4.55377 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 0303 2024 $m | 235.6 | 235.561 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 0303 share 2003 | 4.14 | 4.14478 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 0303 share 2013 | 8.78 | 8.77656 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 0303 share 2024 | 3.45 | 3.45011 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2523 2024 $m | 176 | 176.05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2523 share 2003 | 1.12 | 1.12422 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2523 share 2013 | 5.81 | 5.81413 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2523 share 2024 | 2.58 | 2.57849 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2510 2024 $m | 168.5 | 168.515 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2510 share 2003 | 1.28 | 1.27764 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2510 share 2013 | 1.49 | 1.4901 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2510 share 2024 | 2.47 | 2.46813 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2614 2024 $m | 167.7 | 167.683 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2614 share 2003 | 0 | 0 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2614 share 2013 | 0 | 0 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2614 share 2024 | 2.46 | 2.45594 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2104 2024 $m | 148.7 | 148.664 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2104 share 2003 | 1.32 | 1.3221 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2104 share 2013 | 3.94 | 3.93885 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-exports data | 2104 share 2024 | 2.18 | 2.17738 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-top-exports | top10 share 2024 | 67 | 67.0361 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-top-exports | largest heading 2003 | 2809 11.0 | 2809 11.0 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-top-exports | largest heading 2013 | 7108 15.2 | 7108 15.2 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports | top10 codes and order | 2710,2709,1006,8703,1001,3004, | 2710,2709,1006,8703,1001,3004, | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2710 2024 $m | 2607.6 | 2607.6 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2710 share 2003 | 5.09 | 5.09255 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2710 share 2013 | 14.79 | 14.7879 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2710 share 2024 | 18.41 | 18.4079 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2709 2024 $m | 760 | 759.952 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2709 share 2003 | 10.26 | 10.2588 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2709 share 2013 | 8.88 | 8.88165 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 2709 share 2024 | 5.36 | 5.36475 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1006 2024 $m | 545.9 | 545.854 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1006 share 2003 | 7.79 | 7.7901 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1006 share 2013 | 5.83 | 5.82712 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1006 share 2024 | 3.85 | 3.85335 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8703 2024 $m | 315.9 | 315.949 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8703 share 2003 | 2.9 | 2.89682 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8703 share 2013 | 2.07 | 2.07452 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8703 share 2024 | 2.23 | 2.23038 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1001 2024 $m | 282 | 282.031 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1001 share 2003 | 1.96 | 1.95872 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1001 share 2013 | 2.41 | 2.41062 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1001 share 2024 | 1.99 | 1.99095 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 3004 2024 $m | 268.5 | 268.539 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 3004 share 2003 | 2.64 | 2.64071 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 3004 share 2013 | 2.13 | 2.13473 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 3004 share 2024 | 1.9 | 1.8957 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8905 2024 $m | 261.2 | 261.219 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8905 share 2003 | 0 | 6.47074e-05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8905 share 2013 | 2.13 | 2.131 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8905 share 2024 | 1.84 | 1.84403 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1901 2024 $m | 242.4 | 242.405 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1901 share 2003 | 1.08 | 1.07719 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1901 share 2013 | 1.52 | 1.51576 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1901 share 2024 | 1.71 | 1.71121 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1701 2024 $m | 228.7 | 228.713 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1701 share 2003 | 0.57 | 0.565812 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1701 share 2013 | 1.2 | 1.19653 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 1701 share 2024 | 1.61 | 1.61456 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8704 2024 $m | 199.4 | 199.4 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8704 share 2003 | 1.52 | 1.51749 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8704 share 2013 | 1.24 | 1.24334 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports data | 8704 share 2024 | 1.41 | 1.40763 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-top-imports | top10 share 2024 | 40.3 | 40.3205 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-top-imports note | largest heading 2003 | 2709 10.3 | 2709 10.3 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners | top10 partners and order | MLI,CHN,IND,CHE,ESP,USA,GMB,AU | MLI,CHN,IND,CHE,ESP,USA,GMB,AU | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | MLI 2024 | 19.195 | 19.195 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | MLI 2013 | 15.0443 | 15.0443 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CHN 2024 | 15.046 | 15.046 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CHN 2013 | 1.3995 | 1.39946 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | IND 2024 | 9.8647 | 9.86471 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | IND 2013 | 4.8433 | 4.84326 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CHE 2024 | 8.8081 | 8.80808 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CHE 2013 | 11.504 | 11.504 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | ESP 2024 | 4.3086 | 4.30862 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | ESP 2013 | 3.0083 | 3.00834 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | USA 2024 | 4.1447 | 4.14465 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | USA 2013 | 1.1402 | 1.14016 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | GMB 2024 | 3.884 | 3.88402 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | GMB 2013 | 3.6303 | 3.63034 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | AUS 2024 | 2.9497 | 2.94966 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | AUS 2013 | 0.0139 | 0.0139191 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | GIN 2024 | 2.761 | 2.76098 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | GIN 2013 | 4.0986 | 4.09862 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CIV 2024 | 2.2999 | 2.29989 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-partners data | CIV 2013 | 3.5616 | 3.56156 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners | top10 sum 2024 | 73.3 | 73.2616 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners | top10 partners and order | CHN,FRA,RUS,IND,BEL,ARE,NGA,ES | CHN,FRA,RUS,IND,BEL,ARE,NGA,ES | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | CHN 2024 | 17.7188 | 17.7188 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | CHN 2013 | 9.2333 | 9.23325 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | FRA 2024 | 9.1272 | 9.12719 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | FRA 2013 | 13.1711 | 13.1711 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | RUS 2024 | 6.7201 | 6.72014 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | RUS 2013 | 0.8694 | 0.869441 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | IND 2024 | 4.8684 | 4.8684 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | IND 2013 | 6.1285 | 6.12854 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | BEL 2024 | 4.5601 | 4.5601 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | BEL 2013 | 3.2652 | 3.26515 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | ARE 2024 | 4.5548 | 4.55481 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | ARE 2013 | 1.312 | 1.312 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | NGA 2024 | 3.3036 | 3.30361 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | NGA 2013 | 8.9776 | 8.97765 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | ESP 2024 | 3.1806 | 3.18063 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | ESP 2013 | 4.3421 | 4.34205 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | TUR 2024 | 3.1726 | 3.17258 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | TUR 2013 | 2.5759 | 2.5759 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | NIC 2024 | 2.7061 | 2.7061 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners data | NIC 2013 | 0.0007 | 0.00070799 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners | top10 sum 2024 | 59.9 | 59.9124 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-concentration-table | top2 exports 2024 | 34.2 | 34.241 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | Mali top destination years | 20 of 22 | 20 of 22 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | CHN 2003 | 1.5 | 1.50856 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | CHN 2024 | 15 | 15.046 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | MLI 2003 | 10.3 | 10.2652 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | MLI 2024 | 19.2 | 19.195 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | IND 2003 | 12.9 | 12.8648 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-partner-shares | IND 2024 | 9.9 | 9.86471 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-import-partners | China 2013 import share | 9.2 | 9.23325 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-partner-shares data | all series max abs diff | 0 | 4.94367e-05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to MLI in HS27 % | 61 | 60.5201 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to CHN in HS27 % | 57 | 56.7743 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to IND in HS28+29 % | 67 | 67.2197 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to CHE in HS71 % | 93 | 92.5208 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to AUS in HS71 % | 98 | 98.273 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-partners note | exports to CIV in HS03 % | 64 | 64.2274 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from CHN in HS84..85 % | 23 | 22.5965 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from CHN in HS50..63 % | 14 | 14.4981 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from RUS in HS27..27 % | 86 | 85.764 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from BEL in HS27..27 % | 69 | 68.7477 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from ARE in HS27..27 % | 65 | 64.7781 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from NGA in HS27..27 % | 94 | 94.0749 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-import-partners note | imports from NIC in HS27..27 % | 98 | 98.0091 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| takeaways s3 | Nicaragua BACI import share 2024 | 2.7 | 2.7061 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-export-destinations-blocs | WAEMU share 2024 | 25.9 | 25.9333 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| home/s3/s3-export-destinations-blocs | ECOWAS share 2024 | 33.3 | 33.331 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-destinations-blocs | ECOWAS share 2003 | 33.7 | 33.7034 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3/s3-export-destinations-blocs | ECOWAS import share 2024 | 5.5 | 5.49576 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-export-destinations-blocs data | all series max abs diff | 0 | 4.95155e-05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on d | match |
| s3-partner-hhi-exports note | N ranked 2024 | 208 | 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-exports note | BACI codes dropped (not WB) | 18 | 18 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| home/s3/s3-partner-hhi-exports | SEN HHI 2024 | 0.087 | 0.0870358 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | 1/HHI | 11.5 | 11.4895 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | SEN rank world | 62/208 | 62/208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | SEN rank SSA | 8/48 | 8/48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | median HHI | 0.126 | 0.125605 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-exports note | 2023 rank world | 78/208 | 78/208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-exports note | 2023 rank SSA | 13/48 | 13/48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-exports data | all series max abs diff | 0 | 4.89651e-05 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | 2013 HHI | 0.056 | 0.0557297 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-exports | 2013 rank | 21/208 | 21/208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | peak HHI | 0.105 | 0.105383 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | peak year | 2022 | 2022 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | lowest HHI | 0.055 | 0.0546756 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | lowest year | 2015 | 2015 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | 2023 HHI | 0.093 | 0.0925222 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-imports note | N ranked 2024 | 208 | 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-imports note | BACI codes dropped (not WB) | 18 | 18 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| home/s3/s3-partner-hhi-imports | SEN HHI 2024 | 0.06 | 0.0600352 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-imports | 1/HHI | 16.7 | 16.6569 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-imports | SEN rank world | 19/208 | 19/208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-imports | SEN rank SSA | 1/48 | 1/48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-partner-hhi-imports | median HHI | 0.125 | 0.125163 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-imports note | 2023 rank world | 18/208 | 18/208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-imports note | 2023 rank SSA | 2/48 | 2/48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi-imports data | all series max abs diff | 0 | 4.94984e-05 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN export HHI | 0.087 | 0.0870358 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN top export partner | Mali | Mali | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN top1 share | 19.2 | 19.195 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN top2 share | 34.2 | 34.241 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN export partners | 165 | 165 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN export HHI ranks | 62 of 208 / 8 of 48 | 62 of 208 / 8 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN import HHI | 0.06 | 0.0600352 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN top import source | China | China | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN top1 import share | 17.7 | 17.7188 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN import partners | 166 | 166 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | SEN import HHI ranks | 19 of 208 / 1 of 48 | 19 of 208 / 1 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV export HHI | 0.076 | 0.0762721 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV top export partner | Switzerland | Switzerland | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV top1 share | 21.2 | 21.224 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV top2 share | 32 | 32.0168 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV export partners | 152 | 152 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV export HHI ranks | 48 of 208 / 7 of 48 | 48 of 208 / 7 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV import HHI | 0.062 | 0.0623023 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV top import source | China | China | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV top1 import share | 16.7 | 16.6577 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV import partners | 195 | 195 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | CIV import HHI ranks | 24 of 208 / 3 of 48 | 24 of 208 / 3 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA export HHI | 0.113 | 0.113444 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA top export partner | Switzerland | Switzerland | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA top1 share | 26.7 | 26.6788 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA top2 share | 39.1 | 39.1302 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA export partners | 125 | 125 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA export HHI ranks | 95 of 208 / 17 of 48 | 95 of 208 / 17 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA import HHI | 0.247 | 0.246972 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA top import source | China | China | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA top1 import share | 48.3 | 48.2605 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA import partners | 113 | 113 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | GHA import HHI ranks | 180 of 208 / 41 of 48 | 180 of 208 / 41 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI export HHI | 0.155 | 0.154883 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI top export partner | Uganda | Uganda | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI top1 share | 28.6 | 28.5571 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI top2 share | 45.7 | 45.7332 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI export partners | 107 | 107 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI export HHI ranks | 131 of 208 / 27 of 48 | 131 of 208 / 27 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI import HHI | 0.154 | 0.153578 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI top import source | Cote d'Ivoire | Cote d'Ivoire | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI top1 import share | 27.2 | 27.1897 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI import partners | 88 | 88 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-concentration-table | MLI import HHI ranks | 130 of 208 / 29 of 48 | 130 of 208 / 29 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | GHA exports 2024 as % of 2023 | 58 | 58.3117 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | GHA import partners 2023->2024 | 206->113 | 206->113 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| takeaways s3 | GHA exports 2024 $bn | 16.03 | 16.0301 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| takeaways s3 | GHA exports 2023 $bn | 27.49 | 27.4903 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | MLI exports 2024 as % of 2023 | 14 | 14.2936 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-concentration-table | MLI import partners 2023->2024 | 154->88 | 154->88 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| takeaways s3 | MLI exports 2024 $bn | 1.26 | 1.26418 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| takeaways s3 | MLI exports 2023 $bn | 8.84 | 8.84437 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi notes | flagged exporters | 24 of 208 | 24 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3-partner-hhi notes | flagged importers | 30 of 208 | 30 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip | match |
| s3/s3-commodity-shift | CIV manuf share 2024 | 18.7 | 18.6985 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift | CIV manuf share 2003 | 26.1 | 26.0563 | data/clean/trade_world_hs2.parquet | match |
| s3/s3-commodity-shift | GHA manuf share 2024 | 6.1 | 6.0658 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift | GHA manuf share 2003 | 14.9 | 14.8643 | data/clean/trade_world_hs2.parquet | match |
| s3/s3-commodity-shift | MLI manuf share 2024 | 19.3 | 19.3182 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift | MLI manuf share 2003 | 95.3 | 95.3349 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift data | all series max abs diff | 0 | 4.96857e-05 | data/clean/trade_world_hs2.parquet | match |
| s3/s3-commodity-shift | MLI 2003 HS52 share | 84.1 | 84.0824 | data/clean/trade_world_hs2.parquet | match |
| s3/s3-commodity-shift | MLI 2003 exports $bn | 0.2 | 0.199062 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift note | MLI HS71 2003 % | 0.7 | 0.711655 | data/clean/trade_world_hs2.parquet | match |
| s3-commodity-shift note | MLI HS71 2024 % | 55.8 | 55.798 | data/clean/trade_world_hs2.parquet | match |
| s3 consistency (clean files) | SEN manuf share hs6 vs world hs2 max gap | 0 | 1.42109e-14 | clean | match |
| s4 consistency (clean) | world HS2 totals: sum of exporters vs world-total rows (max rel diff) | 0 | 2.21482e-16 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-broad-groups data | bars outside display rounding | 0 | 0 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN Fish RCA 2023 | 14.9 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN Fuels and mining RCA 2023 | 2.3 | 2.32105 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN Agriculture and food RCA 2023 | 2.2 | 2.16635 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN Chemicals RCA 2023 | 1.11 | 1.10853 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN Manufacturing RCA 2023 | 0.23 | 0.228798 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-broad-groups | CIV Manufacturing RCA 2023 | 0.33 | 0.334341 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-broad-groups | GHA Manufacturing RCA 2023 | 0.1 | 0.0973333 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-broad-groups | MLI Manufacturing RCA 2023 | 0.12 | 0.121184 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-broad-groups note | SSA exporters in BACI 2023 | 48 | 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-broad-groups | SSA Manufacturing RCA 2023 | 0.37 | 0.367453 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN HS61 RCA 2023 | 0.06 | 0.0580861 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN HS62 RCA 2023 | 0.06 | 0.0593694 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-rca-broad-groups | SEN HS64 RCA 2023 | 0.19 | 0.193033 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-broad-groups | HS61+62+64 share of SEN exports 2023 % | 0.3 | 0.251858 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-senegal-trend data | all series max rel diff (2 decimals) | 0 | 0.024289 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fuels and mining 2013 | 1.3 | 1.34251 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fuels and mining 2023 | 2.3 | 2.32105 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Chemicals 2013 | 0.88 | 0.87571 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Chemicals 2023 | 1.11 | 1.10853 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fish 2013 | 26.6 | 26.6487 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fish 2023 | 14.9 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Agriculture and food 2013 | 3.1 | 3.09069 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Agriculture and food 2023 | 2.2 | 2.16635 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Manufacturing 2013 | 0.35 | 0.354326 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Manufacturing 2023 | 0.23 | 0.228798 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fuels and mining 2024 | 2.83 | 2.82724 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-senegal-trend | Fish 2024 | 10.98 | 10.9755 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS27 RCA 2023 | 1.3 | 1.30262 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS27 share 2023 | 19 | 18.709 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS71 RCA 2023 | 4.3 | 4.30734 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS71 share 2023 | 18 | 17.9208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS03 share 2023 | 9 | 8.58797 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS28 RCA 2023 | 9.8 | 9.81195 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | HS28 share 2023 | 8 | 8.4217 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | CIV HS18 RCA 2023 | 109 | 109.27 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | CIV HS18 share 2023 | 29 | 29.4398 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | GHA HS18 RCA 2023 | 28 | 28.3063 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | GHA HS18 share 2023 | 8 | 7.62633 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | MLI HS71 RCA 2023 | 21 | 20.8795 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | MLI HS71 share 2023 | 87 | 86.8693 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-heatmap | none of 4 has RCA>=1 in HS84/85/87 | True | True | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-heatmap data | cells outside display rounding (of 504) | 0 | 0 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | top5 chapters 2024 | 67,25,03,28,12 | 67,25,03,28,12 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca note | WB economies exporting in 2024 | 208 | 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS67 RCA 2024 | 31.35 | 31.3532 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS67 RCA 2023 | 31.53 | 31.5317 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS67 RCA 2014 | 40.4 | 40.3996 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS67 share 2024 | 1.2 | 1.21751 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS67 world rank | 2 of 208 | 2 of 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS67 SSA rank | 1 of 48 | 1 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS25 RCA 2024 | 21.53 | 21.5348 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS25 RCA 2023 | 17.02 | 17.0182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS25 RCA 2014 | 29.29 | 29.2905 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS25 share 2024 | 6.2 | 6.20979 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS25 world rank | 8 of 208 | 8 of 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS25 SSA rank | 3 of 48 | 3 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS03 RCA 2024 | 10.98 | 10.9755 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS03 RCA 2023 | 14.92 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS03 RCA 2014 | 24.37 | 24.3662 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS03 share 2024 | 6.2 | 6.18071 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS03 world rank | 25 of 208 | 25 of 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS03 SSA rank | 5 of 48 | 5 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS28 RCA 2024 | 8.46 | 8.46319 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS28 RCA 2023 | 9.81 | 9.81195 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS28 RCA 2014 | 8.55 | 8.54894 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS28 share 2024 | 6.7 | 6.70367 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS28 world rank | 8 of 208 | 8 of 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS28 SSA rank | 3 of 48 | 3 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS12 RCA 2024 | 8.07 | 8.06815 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS12 RCA 2023 | 4.48 | 4.48431 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS12 RCA 2014 | 1.17 | 1.16761 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-rca | HS12 share 2024 | 4.8 | 4.79246 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS12 world rank | 15 of 208 | 15 of 208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-top5-rca | HS12 SSA rank | 9 of 48 | 9 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-top5-rca | top5 share of 2024 exports % | 25 | 25.1042 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-top5-rca | HS28 share 2024 % | 6.7 | 6.70367 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN rank 1 chapter | 67 | 67 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS67 RCA | 31.53 | 31.5317 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS67 share | 1.2 | 1.16641 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN rank 2 chapter | 25 | 25 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS25 RCA | 17.02 | 17.0182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS25 share | 6 | 5.98605 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN rank 3 chapter | 03 | 03 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS03 RCA | 14.92 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS03 share | 8.6 | 8.58797 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN rank 4 chapter | 16 | 16 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS16 RCA | 9.88 | 9.87932 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS16 share | 2.7 | 2.74923 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN rank 5 chapter | 28 | 28 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS28 RCA | 9.81 | 9.81195 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | SEN HS28 share | 8.4 | 8.4217 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV rank 1 chapter | 18 | 18 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS18 RCA | 109.27 | 109.27 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS18 share | 29.4 | 29.4398 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV rank 2 chapter | 08 | 08 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS08 RCA | 12.45 | 12.4486 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS08 share | 8.3 | 8.30275 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV rank 3 chapter | 40 | 40 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS40 RCA | 11.03 | 11.0252 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS40 share | 10.6 | 10.6153 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV rank 4 chapter | 89 | 89 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS89 RCA | 7.2 | 7.19883 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS89 share | 4.3 | 4.30265 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV rank 5 chapter | 71 | 71 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS71 RCA | 4.53 | 4.53257 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | CIV HS71 share | 18.9 | 18.8578 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA rank 1 chapter | 18 | 18 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS18 RCA | 28.31 | 28.3063 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS18 share | 7.6 | 7.62633 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA rank 2 chapter | 71 | 71 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS71 RCA | 13.71 | 13.7102 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS71 share | 57 | 57.0416 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA rank 3 chapter | 78 | 78 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS78 RCA | 5.32 | 5.3191 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS78 share | 0.2 | 0.227971 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA rank 4 chapter | 08 | 08 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS08 RCA | 4.2 | 4.1978 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS08 share | 2.8 | 2.79977 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA rank 5 chapter | 69 | 69 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS69 RCA | 2.47 | 2.4702 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | GHA HS69 share | 0.6 | 0.589025 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI rank 1 chapter | 71 | 71 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS71 RCA | 20.88 | 20.8795 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS71 share | 86.9 | 86.8693 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI rank 2 chapter | 52 | 52 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS52 RCA | 19.44 | 19.4369 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS52 share | 4.3 | 4.28871 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI rank 3 chapter | 01 | 01 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS01 RCA | 14.01 | 14.0071 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS01 share | 1.8 | 1.77254 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI rank 4 chapter | 13 | 13 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS13 RCA | 7.07 | 7.06671 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS13 share | 0.3 | 0.286666 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI rank 5 chapter | 78 | 78 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS78 RCA | 1.57 | 1.57496 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-top5-peers | MLI HS78 share | 0.1 | 0.0675012 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-top5-peers | GHA gold share 2023 % | 57 | 57.0416 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-top5-peers | MLI gold share 2023 % | 86.9 | 86.8693 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS67 RCA 2013 | 35.66 | 35.6598 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS67 RCA 2023 | 31.53 | 31.5317 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS67 RCA 2024 | 31.35 | 31.3532 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS67 share 2023 | 1.2 | 1.16641 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS67 direction | Stable | Stable | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS25 RCA 2013 | 28.39 | 28.394 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS25 RCA 2023 | 17.02 | 17.0182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS25 RCA 2024 | 21.53 | 21.5348 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS25 share 2023 | 6 | 5.98605 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS25 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS03 RCA 2013 | 26.65 | 26.6487 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS03 RCA 2023 | 14.92 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS03 RCA 2024 | 10.98 | 10.9755 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS03 share 2023 | 8.6 | 8.58797 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS03 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS16 RCA 2013 | 2.72 | 2.72014 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS16 RCA 2023 | 9.88 | 9.87932 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS16 RCA 2024 | 6.91 | 6.90985 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS16 share 2023 | 2.7 | 2.74923 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS16 direction | Rising | Rising | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS28 RCA 2013 | 5.06 | 5.06184 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS28 RCA 2023 | 9.81 | 9.81195 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS28 RCA 2024 | 8.46 | 8.46319 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS28 share 2023 | 8.4 | 8.4217 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS28 direction | Rising | Rising | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS21 RCA 2013 | 11.92 | 11.9188 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS21 RCA 2023 | 5.95 | 5.94932 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS21 RCA 2024 | 5.33 | 5.32504 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS21 share 2023 | 2.8 | 2.76552 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS21 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS08 RCA 2013 | 4.18 | 4.18073 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS08 RCA 2023 | 5.51 | 5.51153 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS08 RCA 2024 | 3.34 | 3.33929 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS08 share 2023 | 3.7 | 3.67597 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS08 direction | Rising | Rising | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS12 RCA 2013 | 2.79 | 2.7926 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS12 RCA 2023 | 4.48 | 4.48431 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS12 RCA 2024 | 8.07 | 8.06815 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS12 share 2023 | 3 | 2.98392 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS12 direction | Rising | Rising | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS07 RCA 2013 | 6.86 | 6.85537 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS07 RCA 2023 | 4.46 | 4.45523 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS07 RCA 2024 | 3.72 | 3.71525 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS07 share 2023 | 1.8 | 1.84597 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS07 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS71 RCA 2013 | 3.75 | 3.7516 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS71 RCA 2023 | 4.31 | 4.30734 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS71 RCA 2024 | 3.08 | 3.07919 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS71 share 2023 | 17.9 | 17.9208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS71 direction | Stable | Stable | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS55 RCA 2013 | 5.06 | 5.05691 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS55 RCA 2023 | 4.26 | 4.25851 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS55 RCA 2024 | 3.39 | 3.39209 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS55 share 2023 | 0.7 | 0.688456 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS55 direction | Stable | Stable | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS24 RCA 2013 | 18.61 | 18.6099 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS24 RCA 2023 | 3.89 | 3.88862 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS24 RCA 2024 | 3.6 | 3.59967 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS24 share 2023 | 0.9 | 0.919558 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS24 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS26 RCA 2013 | 0.0528 | 0.0528285 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS26 RCA 2023 | 3.08 | 3.08292 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS26 RCA 2024 | 2.63 | 2.63387 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS26 share 2023 | 4.8 | 4.82962 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS26 direction | New advantage | New advantage | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS69 RCA 2013 | 0.0391 | 0.0391182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS69 RCA 2023 | 2.34 | 2.3435 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS69 RCA 2024 | 2.82 | 2.81924 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS69 share 2023 | 0.6 | 0.558811 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS69 direction | New advantage | New advantage | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS31 RCA 2013 | 1.05 | 1.0457 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS31 RCA 2023 | 2.09 | 2.09216 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS31 RCA 2024 | 2.1 | 2.09706 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS31 share 2023 | 1 | 0.953655 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS31 direction | Rising | Rising | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS19 RCA 2013 | 4.69 | 4.69101 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS19 RCA 2023 | 1.64 | 1.63639 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS19 RCA 2024 | 1.37 | 1.36713 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS19 share 2023 | 0.8 | 0.758074 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS19 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS72 RCA 2013 | 2.21 | 2.21422 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS72 RCA 2023 | 1.58 | 1.58393 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS72 RCA 2024 | 1.22 | 1.22451 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS72 share 2023 | 3.4 | 3.35271 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS72 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS33 RCA 2013 | 2.46 | 2.46149 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS33 RCA 2023 | 1.33 | 1.3345 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS33 RCA 2024 | 1.05 | 1.05113 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS33 share 2023 | 1 | 1.00104 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS33 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS27 RCA 2013 | 0.38 | 0.378486 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS27 RCA 2023 | 1.3 | 1.30262 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS27 RCA 2024 | 2.36 | 2.36457 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS27 share 2023 | 18.7 | 18.709 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS27 direction | New advantage | New advantage | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS23 RCA 2013 | 1.09 | 1.08672 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS23 RCA 2023 | 1.19 | 1.19058 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS23 RCA 2024 | 1.02 | 1.01898 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS23 share 2023 | 0.6 | 0.600631 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS23 direction | Stable | Stable | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS74 RCA 2013 | 1.28 | 1.27792 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS74 RCA 2023 | 1.19 | 1.18724 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS74 RCA 2024 | 0.87 | 0.87008 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS74 share 2023 | 1.1 | 1.14091 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS74 direction | Stable | Stable | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS52 RCA 2013 | 2.78 | 2.7832 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS52 RCA 2023 | 1.16 | 1.16157 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS52 RCA 2024 | 0.7 | 0.703049 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS52 share 2023 | 0.3 | 0.256298 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS52 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS04 RCA 2013 | 2.72 | 2.71951 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS04 RCA 2023 | 1.03 | 1.03357 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS04 RCA 2024 | 0.46 | 0.458742 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS04 share 2023 | 0.5 | 0.509139 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS04 direction | Falling | Falling | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS15 RCA 2013 | 3.4 | 3.39914 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS15 RCA 2023 | 0.88 | 0.883986 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS15 RCA 2024 | 0.81 | 0.813102 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS15 share 2023 | 0.6 | 0.603408 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS15 direction | Advantage lost | Advantage lost | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS41 RCA 2013 | 6.65 | 6.64957 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS41 RCA 2023 | 0.82 | 0.817651 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS41 RCA 2024 | 0.22 | 0.220024 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS41 share 2023 | 0.1 | 0.0626759 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS41 direction | Advantage lost | Advantage lost | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS10 RCA 2013 | 1.91 | 1.90537 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS10 RCA 2023 | 0.64 | 0.641986 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS10 RCA 2024 | 1.04 | 1.04036 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS10 share 2023 | 0.5 | 0.497892 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS10 direction | Advantage lost | Advantage lost | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS89 RCA 2013 | 2.12 | 2.12085 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS89 RCA 2023 | 0.52 | 0.522532 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS89 RCA 2024 | 0.13 | 0.133912 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS89 share 2023 | 0.3 | 0.312311 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-shift-table | HS89 direction | Advantage lost | Advantage lost | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | chapters RCA>1 2013 | 30 | 30 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | coverage 2013 % | 83 | 83.0453 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | chapters RCA>1 2023 | 27 | 27 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | coverage 2023 % | 91 | 91.2912 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | chapters RCA>1 2024 | 23 | 23 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | coverage 2024 % | 89 | 89.416 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | new advantages since 2013 | 26,27,69 | 26,27,69 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | lost advantages | 10,15,41,89 | 10,15,41,89 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-shift-table | HS69 share 2023 % | 0.6 | 0.558811 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS67 RCA 2023 | 31.53 | 31.5317 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS67 share 2023 | 1.2 | 1.16641 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS67 leading heading | 6704 | 6704 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS67 heading share of chapter | 99.2 | 99.2058 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS25 RCA 2023 | 17.02 | 17.0182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS25 share 2023 | 6 | 5.98605 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS25 leading heading | 2523 | 2523 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS25 heading share of chapter | 46.6 | 46.5511 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS03 RCA 2023 | 14.92 | 14.9177 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS03 share 2023 | 8.6 | 8.58797 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS03 leading heading | 0303 | 0303 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS03 heading share of chapter | 55.9 | 55.8982 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS16 RCA 2023 | 9.88 | 9.87932 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS16 share 2023 | 2.7 | 2.74923 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS16 leading heading | 1604 | 1604 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS16 heading share of chapter | 63.6 | 63.6196 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS28 RCA 2023 | 9.81 | 9.81195 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS28 share 2023 | 8.4 | 8.4217 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS28 leading heading | 2809 | 2809 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS28 heading share of chapter | 98.7 | 98.6622 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS27 RCA 2023 | 1.3 | 1.30262 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS27 share 2023 | 18.7 | 18.709 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS27 leading heading | 2710 | 2710 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS27 heading share of chapter | 96.9 | 96.9302 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS71 RCA 2023 | 4.31 | 4.30734 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS71 share 2023 | 17.9 | 17.9208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS71 leading heading | 7108 | 7108 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS71 heading share of chapter | 99.7 | 99.6512 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS12 RCA 2023 | 4.48 | 4.48431 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS12 share 2023 | 3 | 2.98392 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS12 leading heading | 1202 | 1202 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS12 heading share of chapter | 92.9 | 92.8554 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS26 RCA 2023 | 3.08 | 3.08292 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS26 share 2023 | 4.8 | 4.82962 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-chapter-detail | HS26 leading heading | 2614 | 2614 | data/clean/trade_world_hs4.parquet | match |
| s4-chapter-detail | HS26 heading share of chapter | 60.8 | 60.8444 | data/clean/trade_world_hs4.parquet | match |
| s4/s4-chapter-detail | largest HS6 in 6704 (2023) | 670419 | 670419 | data/clean/trade_sen_hs6.parquet | match |
| takeaways s4 (4.1) | phosphoric acid % of chemical exports 2023 | 73 | 73.0362 | data/clean/trade_world_hs4.parquet | match |
| s4/s4-rca-fuels-effect | SEN fuel share 2024 % | 31 | 31.036 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | world fuel share 2024 % | 13.1 | 13.1254 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | factor 2024 | 0.79 | 0.793834 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | factor 2023 | 0.95 | 0.949246 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | cut 2024 % | 21 | 20.6166 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | cut 2023 % | 5 | 5.07541 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | non-fuel exports 2023 $m | 4866 | 4865.51 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-rca-fuels-effect | non-fuel exports 2024 $m | 4709 | 4708.61 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-fuel-share | crude exports 2024 $m | 919 | 918.611 | data/clean/trade_world_hs4.parquet | match |
| s4/s4-fuel-share | crude exports 2023 $m | 18 | 17.5426 | data/clean/trade_world_hs4.parquet | match |
| s4/s4-rca-fuels-effect | refined share 2024 % | 17.2 | 17.2194 | trade_world_hs4 | match |
| s4-rca-fuels-effect data | HS71 all | 3.08 | 3.07919 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS28 all | 8.46 | 8.46319 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS25 all | 21.53 | 21.5348 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS03 all | 10.98 | 10.9755 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS12 all | 8.07 | 8.06815 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS26 all | 2.63 | 2.63387 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS21 all | 5.33 | 5.32504 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS72 all | 1.22 | 1.22451 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS08 all | 3.34 | 3.33929 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS16 all | 6.91 | 6.90985 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS71 ex-fuel | 3.88 | 3.87889 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS28 ex-fuel | 10.66 | 10.6612 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS25 ex-fuel | 27.13 | 27.1275 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS03 ex-fuel | 13.83 | 13.826 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS12 ex-fuel | 10.16 | 10.1635 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS26 ex-fuel | 3.32 | 3.31791 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS21 ex-fuel | 6.71 | 6.708 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS72 ex-fuel | 1.54 | 1.54253 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS08 ex-fuel | 4.21 | 4.20653 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-rca-fuels-effect data | HS16 ex-fuel | 8.7 | 8.70441 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-fuel-share data | all series max abs diff (1 decimal) | 0 | 0.0499506 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-endowments-table | fuel share rank world 2024 | 40/208 | 40/208 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| home/s4/s4-endowments-table | fuel share rank SSA 2024 | 10/48 | 10/48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-endowments-table | CIV fuel share 2024 | 12.3 | 12.2726 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-endowments-table | GHA fuel share 2024 | 26.5 | 26.5466 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-endowments-table | MLI fuel share 2024 | 10.1 | 10.0976 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-endowments-table | SSA median fuel share 2024 | 4.2 | 4.18466 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-endowments-table | world median fuel share 2024 | 5.1 | 5.12616 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | SEN HS 61 Knitte | 0.0581 | 0.0580861 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | SEN HS 62 Woven  | 0.0594 | 0.0593694 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | SEN HS 64 Footwe | 0.19 | 0.193033 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | SEN HS 61, 62 an | 0.0924 | 0.0924364 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | CIV HS 61 Knitte | 0.00742 | 0.00741858 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | CIV HS 62 Woven  | 0.00987 | 0.00987129 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | CIV HS 64 Footwe | 0.41 | 0.405574 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | CIV HS 61, 62 an | 0.11 | 0.108287 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | GHA HS 61 Knitte | 0.14 | 0.143005 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | GHA HS 62 Woven  | 0.0107 | 0.010696 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | GHA HS 64 Footwe | 0.0189 | 0.018892 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | GHA HS 61, 62 an | 0.0642 | 0.0641914 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | MLI HS 61 Knitte | 0.0124 | 0.012417 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | MLI HS 62 Woven  | 0.00328 | 0.00327815 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | MLI HS 64 Footwe | 0.00766 | 0.00765777 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | MLI HS 61, 62 an | 0.00793 | 0.00793083 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | BGD HS 61 Knitte | 44.02 | 44.0186 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | BGD HS 62 Woven  | 40.2 | 40.1965 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | BGD HS 64 Footwe | 3.66 | 3.65882 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | BGD HS 61, 62 an | 32.51 | 32.507 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | VNM HS 61 Knitte | 3.87 | 3.86599 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | VNM HS 62 Woven  | 4.34 | 4.34237 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | VNM HS 64 Footwe | 10.02 | 10.0234 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4-labour-rca-lpi data | VNM HS 61, 62 an | 5.58 | 5.58379 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | SEN combined RCA world rank | 121 | 121 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | CIV combined RCA world rank | 114 | 114 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | GHA combined RCA world rank | 131 | 131 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | MLI combined RCA world rank | 182 | 182 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | BGD combined RCA world rank | 1 | 1 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | VNM combined RCA world rank | 15 | 15 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | SEN combined RCA SSA rank | 16/48 | 16/48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on | match |
| s4/s4-labour-rca-lpi | SEN LPI 2018 rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | CIV LPI 2018 rank | 50 of 160 | 50 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | GHA LPI 2018 rank | 106 of 160 | 106 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | MLI LPI 2018 rank | 96 of 160 | 96 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | BGD LPI 2018 rank | 100 of 160 | 100 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | VNM LPI 2018 rank | 39 of 160 | 39 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | GHA LPI 2023 rank | 97 of 139 | 97 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | MLI LPI 2023 rank | 88 of 139 | 88 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | BGD LPI 2023 rank | 88 of 139 | 88 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4/s4-labour-rca-lpi | VNM LPI 2023 rank | 43 of 139 | 43 of 139 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match |
| s4-capital-per-worker note | WB economies with 2023 cn/emp | 173 | 173 | data/raw/pwt/pwt110.xlsx | match |
| home/s4/s4-capital-per-worker | SEN capital per worker 2023 | 39760 | 39760.3 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | CIV capital per worker | 40246 | 40246.4 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | GHA capital per worker | 46135 | 46135.2 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | MLI capital per worker | 13542 | 13542.1 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | world median | 199425 | 199425 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | SSA median | 35283 | 35282.9 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | x world median | 0.2 | 0.199375 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker | x SSA median | 1.13 | 1.1269 | data/raw/pwt/pwt110.xlsx | match |
| home/s4/s4-capital-per-worker | rank world | 145/173 | 145/173 | data/raw/pwt/pwt110.xlsx | match |
| home/s4/s4-capital-per-worker | rank SSA | 21/45 | 21/45 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | SEN | 39760 | 39760.3 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | CIV | 40246 | 40246.4 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | GHA | 46135 | 46135.2 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | MLI | 13542 | 13542.1 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | BEN | 35283 | 35282.9 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | BFA | 14647 | 14646.7 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | GNB | 12239 | 12239 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | NER | 16530 | 16530.3 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | TGO | 23596 | 23596.5 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | CPV | 108256 | 108256 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | GMB | 21269 | 21269 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | GIN | 22150 | 22149.6 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | LBR | 18430 | 18430.1 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | NGA | 124033 | 124033 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker data | SLE | 11451 | 11451.4 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker-trend | SEN growth 2003-2023 % | 69 | 69.0667 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker-trend | CIV growth 2003-2023 % | 101 | 101.341 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker-trend | GHA growth 2003-2023 % | 42 | 42.4422 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-capital-per-worker-trend | MLI growth 2003-2023 % | 166 | 165.565 | data/raw/pwt/pwt110.xlsx | match |
| s4-capital-per-worker-trend data | all series max abs diff | 0 | 0.0498399 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios note | world economies (emp, cn, cgdpo) | 173 | 173 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios note | world economies with hc | 143 | 143 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SEN Labour (pers | 4.52 | 4.51714 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SEN Physical cap | 0.84 | 0.842362 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SEN Human capita | 2.89 | 2.88927 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CIV Labour (pers | 2.84 | 2.83872 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CIV Physical cap | 0.54 | 0.535839 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CIV Human capita | 1.84 | 1.84318 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GHA Labour (pers | 2.73 | 2.72714 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GHA Physical cap | 0.59 | 0.5901 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GHA Human capita | 2.7 | 2.70061 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | MLI Labour (pers | 5.38 | 5.37985 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | MLI Physical cap | 0.34 | 0.341697 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | MLI Human capita | 2.97 | 2.96799 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BEN Labour (pers | 4.04 | 4.04388 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BEN Physical cap | 0.67 | 0.669188 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BEN Human capita | 3.08 | 3.07748 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BFA Labour (pers | 6.24 | 6.23705 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BFA Physical cap | 0.43 | 0.428453 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | BFA Human capita | 3.2 | 3.20478 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GNB Labour (pers | 5.27 | 5.27356 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GNB Physical cap | 0.3 | 0.302717 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GNB Human capita | nan | nan | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NER Labour (pers | 9.32 | 9.31565 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NER Physical cap | 0.72 | 0.722238 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NER Human capita | 4.37 | 4.36618 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | TGO Labour (pers | 6.09 | 6.09178 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | TGO Physical cap | 0.67 | 0.674181 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | TGO Human capita | 4.84 | 4.83568 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CPV Labour (pers | 1.96 | 1.9573 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CPV Physical cap | 0.99 | 0.993794 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | CPV Human capita | nan | nan | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GMB Labour (pers | 5.01 | 5.00746 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GMB Physical cap | 0.5 | 0.499515 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GMB Human capita | 2.78 | 2.7847 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GIN Labour (pers | 3.15 | 3.15022 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GIN Physical cap | 0.33 | 0.32726 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | GIN Human capita | nan | nan | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | LBR Labour (pers | 6.01 | 6.00569 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | LBR Physical cap | 0.52 | 0.519131 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | LBR Human capita | 4.54 | 4.54179 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NGA Labour (pers | 3.58 | 3.58346 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NGA Physical cap | 2.08 | 2.08462 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | NGA Human capita | 2.85 | 2.84878 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SLE Labour (pers | 5.82 | 5.82377 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SLE Physical cap | 0.31 | 0.312787 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SLE Human capita | 3.75 | 3.74515 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SSF Labour (pers | 4.01 | 4.01292 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SSF Physical cap | 0.95 | 0.953466 | data/raw/pwt/pwt110.xlsx | match |
| s4-abundance-ratios data | SSF Human capita | 2.95 | 2.94518 | data/raw/pwt/pwt110.xlsx | match |
| home/s4/s4-abundance-ratios | SEN labour ratio | 4.5 | 4.51714 | data/raw/pwt/pwt110.xlsx | match |
| home/s4/s4-abundance-ratios | SEN capital ratio | 0.84 | 0.842362 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-abundance-ratios | SEN hc ratio | 2.9 | 2.88927 | data/raw/pwt/pwt110.xlsx | match |
| s4-labour-rca-lpi note | BGD labour ratio | 2.5 | 2.4595 | data/raw/pwt/pwt110.xlsx | match |
| s4-labour-rca-lpi note | VNM labour ratio | 1.9 | 1.89501 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-endowments-table | SEN hc | 1.72 | 1.71726 | data/raw/pwt/pwt110.xlsx | match |
| s4-endowments-table | CIV hc | 1.74 | 1.74323 | data/raw/pwt/pwt110.xlsx | match |
| s4-endowments-table | GHA hc | 2.66 | 2.65868 | data/raw/pwt/pwt110.xlsx | match |
| s4-endowments-table | MLI hc | 1.48 | 1.48117 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-endowments-table | hc world median | 2.86 | 2.85955 | data/raw/pwt/pwt110.xlsx | match |
| s4-endowments-table | hc SSA median | 1.91 | 1.90974 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-endowments-table | hc rank world | 134/144 | 134/144 | data/raw/pwt/pwt110.xlsx | match |
| s4/s4-endowments-table | hc rank SSA | 27/37 | 27/37 | data/raw/pwt/pwt110.xlsx | match |
| home?/s4/s4-resource-rents | SEN rents 2021 | 4.4 | 4.4016 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | CIV rents 2021 | 4.7 | 4.73502 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | GHA rents 2021 | 13.3 | 13.3475 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | MLI rents 2021 | 18.4 | 18.4179 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | SSF rents 2021 | 10 | 10.0419 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | WLD rents 2021 | 3.1 | 3.06145 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| home/s4/s4-resource-rents | rents rank world | 73/197 | 73/197 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| home/s4/s4-resource-rents | rents rank SSA | 33/46 | 33/46 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | SEN rents last year | 2021 | 2021 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-resource-rents | NY.GDP.MINR.RT.ZS SEN 2021 | 2.9 | 2.89566 | data/raw/wdi/NY.GDP.MINR.RT.ZS/API_NY.GDP.MINR.RT.ZS_DS | match |
| s4/s4-resource-rents | NY.GDP.FRST.RT.ZS SEN 2021 | 1.5 | 1.50333 | data/raw/wdi/NY.GDP.FRST.RT.ZS/API_NY.GDP.FRST.RT.ZS_DS | match |
| s4/s4-resource-rents | NY.GDP.NGAS.RT.ZS SEN 2021 | 0.0026 | 0.00259885 | data/raw/wdi/NY.GDP.NGAS.RT.ZS/API_NY.GDP.NGAS.RT.ZS_DS | match |
| s4/s4-resource-rents | NY.GDP.PETR.RT.ZS SEN 2021 | 0 | 0 | data/raw/wdi/NY.GDP.PETR.RT.ZS/API_NY.GDP.PETR.RT.ZS_DS | match |
| s4-resource-rents data | all series max abs diff (1 decimal) | 0 | 0.0498423 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS | match |
| s4/s4-endowments-table | literacy rank world (latest from 2016) | 110/119 | 110/119 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4/s4-endowments-table | literacy rank SSA | 31/39 | 31/39 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | SEN literacy latest (2023) | 50 (2023) | 50 (2023) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | CIV literacy latest (2021) | 50 (2021) | 50 (2021) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | GHA literacy latest (2021) | 76 (2021) | 76 (2021) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | MLI literacy latest (2024) | 36 (2024) | 36 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | SSF literacy latest (2024) | 69 (2024) | 69 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s4-endowments-table | WLD literacy latest (2024) | 88 (2024) | 88 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_c | match |
| s5 TiVA universe | economies | 80 | 80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5 TiVA universe | SSA economies | 8 | 8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-value-added-vs-gross | FVA share 2022 | 27 | 27 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | DVA 2022 USD m | 4813 | 4813.11 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | FVA 2022 USD m | 1780 | 1780.24 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | gross 2022 USD m | 6593 | 6593.35 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | domestic share 2022 | 73 | 73 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | FVA share 1995 | 23.4 | 23.407 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | gross growth multiple 1995-2022 | 6.4 | 6.41849 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-value-added-vs-gross | DVA 1995 USD m | 787 | 786.8 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5-value-added-vs-gross data | max abs diff USD m | 0 | 0.479 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FVA 2022 | 27 | 27 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FVA rank of 80 | 42/80 | 42/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FVA rank of 8 SSA | 1/8 | 1/8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV FVA 2022 | 16.2 | 16.215 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV FVA rank of 80 | 60/80 | 60/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV FVA rank of 8 SSA | 4/8 | 4/8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FWD 2022 | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FWD rank of 80 | 51/80 | 51/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN FWD rank of 8 SSA | 7/8 | 7/8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV FWD 2022 | 22.3 | 22.306 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV FWD rank of 80 | 39/80 | 39/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN PART 2022 | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN PART rank of 80 | 54/80 | 54/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | SEN PART rank of 8 SSA | 4/8 | 4/8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV PART 2022 | 38.5 | 38.521 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV PART rank of 80 | 67/80 | 67/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-rank-table | CIV PART rank of 8 SSA | 7/8 | 7/8 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-rank-table | median 80 FVA 2022 | 27.4 | 27.4095 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-rank-table | median 8 SSA FVA 2022 | 13.4 | 13.3585 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-rank-table | median 80 FWD 2022 | 21.6 | 21.59 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-rank-table | median 80 PART 2022 | 50.1 | 50.137 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-rank-table | median 8 SSA PART 2022 | 44.9 | 44.9285 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-participation-sen-civ | SEN part 1995 | 36 | 35.992 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-participation-sen-civ | SEN part rank 1995 | 35/80 | 35/80 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-participation-sen-civ | SEN part low | 33.5 | 33.542 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-participation-sen-civ | SEN part low year | 2016 | 2016 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| home/s5/s5-participation-sen-civ | SEN backward>forward years | 28 of 28 | 28 of 28 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-participation-sen-civ | CIV backward>forward years | 14 of 28 | 14 of 28 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-participation-sen-civ data | all series max abs diff | 0 | 0.05 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-foreign-content-share data | all series max abs diff | 0 | 0.049 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | COD Backward ( | 19.2 | 19.157 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | COD Forward (o | 42.1 | 42.101 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | COD Total GVC  | 61.3 | 61.258 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | NGA Backward ( | 9.3 | 9.269 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | NGA Forward (o | 47.8 | 47.771 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | NGA Total GVC  | 57 | 57.04 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | ZAF Backward ( | 25.5 | 25.507 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | ZAF Forward (o | 24.8 | 24.797 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | ZAF Total GVC  | 50.3 | 50.304 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | SEN Backward ( | 27 | 27 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | SEN Forward (o | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | SEN Total GVC  | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CMR Backward ( | 7.8 | 7.758 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CMR Forward (o | 36.6 | 36.569 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CMR Total GVC  | 44.3 | 44.327 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | AGO Backward ( | 4.5 | 4.491 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | AGO Forward (o | 39.2 | 39.208 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | AGO Total GVC  | 43.7 | 43.699 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CIV Backward ( | 16.2 | 16.215 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CIV Forward (o | 22.3 | 22.306 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | CIV Total GVC  | 38.5 | 38.521 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | STP Backward ( | 10.5 | 10.502 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | STP Forward (o | 13.4 | 13.401 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | STP Total GVC  | 23.9 | 23.903 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | None Backward ( | 27.4 | 27.4095 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | None Forward (o | 21.6 | 21.59 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-ssa-participation data | None Total GVC  | 50.1 | 50.137 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-export-coverage | TiVA cov 2022 | 88.9 | 88.8841 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv / | match |
| s5/s5-export-coverage | TiVA cov avg 1995-2022 | 81.7 | 81.7452 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-export-coverage | TiVA cov min | 78.2 | 78.2201 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-export-coverage | TiVA cov max | 90.1 | 90.1287 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-sources-disagree | TiVA cov 2015 | 80.2 | 80.1769 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv | match |
| s5/s5-sources-disagree | TiVA 2015 backward | 20 | 19.987 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-sources-disagree | TiVA 2015 forward | 16.5 | 16.478 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5/s5-sources-disagree | TiVA 2015 participation | 36.5 | 36.465 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match |
| s5-sectors-table | C10T12 share 2022 | 19.1 | 19.1056 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C10T12 share 1995 | 12.8 | 12.7796 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C10T12 FVA % of industry | 25.3 | 25.2974 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C10T12 exports USD m | 1260 | 1259.7 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C10T12 DVA USD m | 941 | 941.026 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C20 share 2022 | 13.6 | 13.5791 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C20 share 1995 | 8.2 | 8.21918 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C20 FVA % of industry | 25.9 | 25.8983 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C20 exports USD m | 895 | 895.32 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C20 DVA USD m | 663 | 663.448 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | G share 2022 | 9.4 | 9.35098 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | G share 1995 | 10.2 | 10.2463 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | G FVA % of industry | 16.6 | 16.5758 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | G exports USD m | 617 | 616.543 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | G DVA USD m | 514 | 514.347 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C19 share 2022 | 9.3 | 9.34752 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C19 share 1995 | 9.2 | 9.17581 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C19 FVA % of industry | 68.2 | 68.1924 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C19 exports USD m | 616 | 616.315 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C19 DVA USD m | 196 | 196.035 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | M share 2022 | 7.6 | 7.56636 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | M share 1995 | 7.9 | 7.91818 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | M FVA % of industry | 23.7 | 23.6682 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | M exports USD m | 499 | 498.877 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | M DVA USD m | 381 | 380.802 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | B07 share 2022 | 6 | 5.95442 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | B07 share 1995 | 3.8 | 3.75149 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | B07 FVA % of industry | 14.2 | 14.2256 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | B07 exports USD m | 393 | 392.596 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | B07 DVA USD m | 337 | 336.747 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | A01 share 2022 | 4.9 | 4.88616 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | A01 share 1995 | 5.1 | 5.07046 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | A01 FVA % of industry | 8.2 | 8.17477 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | A01 exports USD m | 322 | 322.162 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | A01 DVA USD m | 296 | 295.826 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C13T15 share 2022 | 2.9 | 2.91166 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C13T15 share 1995 | 3.2 | 3.15904 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C13T15 FVA % of industry | 16.1 | 16.0853 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C13T15 exports USD m | 192 | 191.976 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C13T15 DVA USD m | 161 | 161.096 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C241_2431 share 2022 | 2.8 | 2.79785 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C241_2431 share 1995 | 1 | 1.00774 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C241_2431 FVA % of industry | 17.3 | 17.3051 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C241_2431 exports USD m | 184 | 184.472 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | C241_2431 DVA USD m | 153 | 152.549 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | J61 share 2022 | 2.8 | 2.75003 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | J61 share 1995 | 8.8 | 8.80015 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | J61 FVA % of industry | 25.6 | 25.577 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | J61 exports USD m | 181 | 181.319 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | J61 DVA USD m | 135 | 134.944 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | _T share 2022 | 100 | 100 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | _T share 1995 | 100 | 100 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | _T FVA % of industry | 27 | 27.0005 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | _T exports USD m | 6593 | 6593.35 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-sectors-table | _T DVA USD m | 4813 | 4813.11 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-table | top10 industries share | 78.2 | 78.2497 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-table | C19 share 2022 | 9.3 | 9.34752 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-foreign-content | C19 FVA % | 68.2 | 68.1924 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-foreign-content | A01 FVA % | 8.2 | 8.17477 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-table | C241_2431 share 2022 | 2.8 | 2.79785 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5/s5-sectors-table | basic iron and steel USD m | 184 | 184.472 | data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv | match |
| s5-forward-foreign-industries | C242_2432 % of gross exports | 2.12 | 2.121 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C242_2432 USD m | 139.8 | 139.845 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C10T12 % of gross exports | 1.65 | 1.653 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C10T12 USD m | 109 | 108.988 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C20 % of gross exports | 1.58 | 1.584 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C20 USD m | 104.4 | 104.439 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C19 % of gross exports | 0.87 | 0.872 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C19 USD m | 57.5 | 57.494 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C13T15 % of gross exports | 0.82 | 0.822 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C13T15 USD m | 54.2 | 54.1974 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C26 % of gross exports | 0.77 | 0.767 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C26 USD m | 50.6 | 50.571 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | G % of gross exports | 0.75 | 0.748 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | G USD m | 49.3 | 49.3183 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | C241_2431 % of gross exports | 0.72 | 0.719 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | C241_2431 USD m | 47.4 | 47.4062 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | _T % of gross exports | 18.53 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5-forward-foreign-industries | _T USD m | 1221.7 | 1221.75 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv x d | match |
| s5-forward-foreign-industries | FEXGR_DVA _T 2022 equals 18.5 | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5/s5-forward-foreign-industries | 8 industries share of forward % | 50.1 | 50.1133 | data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv | match |
| s5/s5-eora-peers-split | SEN Eora backward 2015 | 11.8 | 11.8493 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | SEN Eora forward 2015 | 32 | 31.965 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | SEN Eora participation 2015 | 43.8 | 43.8142 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | CIV Eora backward 2015 | 7.4 | 7.44223 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | CIV Eora forward 2015 | 34.6 | 34.6304 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | CIV Eora participation 2015 | 42.1 | 42.0726 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | GHA Eora backward 2015 | 8.6 | 8.58658 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | GHA Eora forward 2015 | 43 | 43.0061 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | GHA Eora participation 2015 | 51.6 | 51.5927 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | MLI Eora backward 2015 | 11.5 | 11.5477 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | MLI Eora forward 2015 | 23.6 | 23.6286 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers-split | MLI Eora participation 2015 | 35.2 | 35.1763 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers note | Eora economies with 2015 data (mapped) | 174 | 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | SEN participation rank of 174 | 109 | 109 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | CIV participation rank of 174 | 122 | 122 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | GHA participation rank of 174 | 76 | 76 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | MLI participation rank of 174 | 155 | 155 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers note | SSA economies in Eora 2015 | 37 | 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | SEN participation rank SSA | 25 | 25 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | CIV participation rank SSA | 30 | 30 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | GHA participation rank SSA | 14 | 14 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-eora-peers | MLI participation rank SSA | 36 | 36 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | SEN backward rank | 133 | 133 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | SEN forward rank | 46 | 46 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | GHA backward rank | 155 | 155 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | GHA forward rank | 10 | 10 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | MLI backward rank | 137 | 137 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers-split note | MLI forward rank | 111 | 111 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-peers data | all series max abs diff | 0 | 0.0495405 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | SEN Eora cov avg 1990-2015 | 57.3 | 57.2982 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | SEN Eora cov min | 43.5 | 43.5257 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | SEN Eora cov max | 68.4 | 68.3539 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-sources-disagree | SEN Eora cov 2015 | 50.4 | 50.3913 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | GHA Eora cov avg 1990-2015 | 38.5 | 38.478 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | GHA Eora cov min | 26.8 | 26.8109 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | GHA Eora cov max | 48.1 | 48.104 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | MLI Eora cov avg 1990-2015 | 19.9 | 19.8538 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | MLI Eora cov min | 15.6 | 15.611 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5/s5-export-coverage | MLI Eora cov max | 27.6 | 27.6143 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-export-coverage data | all series max abs diff | 0 | 0.0497789 | data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv + | match |
| s5-eora-gap-check | SEN Eora exports 2015 USD m | 2031 | 2031.18 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | SEN WDI exports 2015 USD m | 4031 | 4030.82 | data/raw/wdi/NE.EXP.GNFS.CD/API_NE.EXP.GNFS.CD_DS2_en_c | match |
| s5-eora-gap-check | SEN Eora % of WDI | 50.4 | 50.3913 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | SEN BACI goods exports 2015 | 3099 | 3099.28 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | SEN BACI HS71 2015 | 356 | 356.067 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | SEN HS71 % of goods | 11.5 | 11.4887 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | SEN Eora below gold? | no | no | derived | match |
| s5-eora-gap-check | CIV Eora exports 2015 USD m | 6247 | 6246.63 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | CIV WDI exports 2015 USD m | 12533 | 12532.9 | data/raw/wdi/NE.EXP.GNFS.CD/API_NE.EXP.GNFS.CD_DS2_en_c | match |
| s5-eora-gap-check | CIV Eora % of WDI | 49.8 | 49.842 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | CIV BACI goods exports 2015 | 14389 | 14388.6 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | CIV BACI HS71 2015 | 785 | 785.239 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | CIV HS71 % of goods | 5.5 | 5.45738 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | CIV Eora below gold? | no | no | derived | match |
| s5-eora-gap-check | GHA Eora exports 2015 USD m | 4484 | 4484.21 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | GHA WDI exports 2015 USD m | 16725 | 16725.3 | data/raw/wdi/NE.EXP.GNFS.CD/API_NE.EXP.GNFS.CD_DS2_en_c | match |
| s5-eora-gap-check | GHA Eora % of WDI | 26.8 | 26.8109 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | GHA BACI goods exports 2015 | 15261 | 15261.4 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | GHA BACI HS71 2015 | 7113 | 7113.18 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | GHA HS71 % of goods | 46.6 | 46.6091 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | GHA Eora below gold? | yes | yes | derived | match |
| s5-eora-gap-check | MLI Eora exports 2015 USD m | 552 | 551.722 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | MLI WDI exports 2015 USD m | 3152 | 3151.53 | data/raw/wdi/NE.EXP.GNFS.CD/API_NE.EXP.GNFS.CD_DS2_en_c | match |
| s5-eora-gap-check | MLI Eora % of WDI | 17.5 | 17.5064 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev032 | match |
| s5-eora-gap-check | MLI BACI goods exports 2015 | 3600 | 3600.12 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | MLI BACI HS71 2015 | 3087 | 3086.63 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | MLI HS71 % of goods | 85.7 | 85.7366 | trade_world_hs2 (clean) | match |
| s5-eora-gap-check | MLI Eora below gold? | yes | yes | derived | match |
| s5 WB consistency | forwardness column = (gvcfp-gvcbp)/gvc (max diff) | 0 | 5.56663e-05 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| home/s5/s5-forwardness-country | SEN forwardness 2022 | -0.15 | -0.152095 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| home/s5/s5-forwardness-country | SEN forwardness rank of 80 (TiVA economies) | 47/80 | 47/80 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| home/s5/s5-forwardness-country | SEN forwardness rank SSA | 8/8 | 8/8 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-forwardness-country | CIV forwardness 2022 | 0.22 | 0.218971 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-forwardness-country | CIV rank | 18/80 | 18/80 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-forwardness-country | CIV SSA rank | 5/8 | 5/8 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-forwardness-country | SEN negative years OECD | 28 of 28 | 28 of 28 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-sources-disagree | SEN forwardness 2015 OECD | -0.12 | -0.118426 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-forwardness-country | SEN Eora-table positive years | 26 of 26 | 26 of 26 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-sources-disagree | SEN forwardness 2015 Eora | 0.46 | 0.463601 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2015 pure backward % | 15.4 | 15.4256 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2015 pure forward % | 11.9 | 11.8961 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2015 GVC-related % | 29.8 | 29.803 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB Eora26 2015 pure backward % | 7.6 | 7.59471 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB Eora26 2015 pure forward % | 22.8 | 22.8093 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB Eora26 2015 GVC-related % | 32.8 | 32.8184 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2022 pure backward % | 19.6 | 19.605 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2022 pure forward % | 13.9 | 13.9482 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-sources-disagree | WB OECD ICIO 2022 GVC-related % | 37.2 | 37.1923 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-wb-sectors-table | GVC-related share 2022 (37.2) | 37.2 | 37.1923 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-sources-disagree | WB OECD-table exports / TiVA gross 2022 | 94.6 | 94.6409 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5/s5-sources-disagree | WB OECD-table exports / TiVA gross 2015 | 94.8 | 94.7559 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-forwardness-country data | all series max abs diff | 0 | 0.00491325 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Manufacture of coke and r share % | 11 | 11.0066 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r GVC USD m | 430 | 430.323 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r GVC % | 62.7 | 62.6548 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r pure backward % | 50.8 | 50.777 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r pure forward % | 5 | 5.0337 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r two-sided % | 6.8 | 6.84414 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r forwardness | -0.73 | -0.730084 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of coke and r leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  share % | 14.9 | 14.8853 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  GVC USD m | 366 | 365.84 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  GVC % | 39.4 | 39.3866 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  pure backward % | 17.3 | 17.3375 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  pure forward % | 17.1 | 17.145 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  two-sided % | 4.9 | 4.90406 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  forwardness | 0 | -0.00488629 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of chemicals  leans | in the middle | in the middle | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ share % | 17.1 | 17.0807 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ GVC USD m | 266 | 265.874 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ GVC % | 24.9 | 24.9451 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ pure backward % | 18.8 | 18.8053 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ pure forward % | 4.9 | 4.90968 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ two-sided % | 1.2 | 1.23013 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ forwardness | -0.56 | -0.557047 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of food produ leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores share % | 5.9 | 5.94036 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores GVC USD m | 253 | 253.363 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores GVC % | 68.4 | 68.3511 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores pure backward % | 4.3 | 4.29148 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores pure forward % | 56.4 | 56.4105 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores two-sided % | 7.6 | 7.64908 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores forwardness | 0.76 | 0.76252 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Mining of metal ores leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  share % | 8.4 | 8.42561 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  GVC USD m | 203 | 202.894 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  GVC % | 38.6 | 38.5906 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  pure backward % | 16.6 | 16.5662 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  pure forward % | 17.3 | 17.3453 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  two-sided % | 4.7 | 4.67918 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  forwardness | 0.02 | 0.0201894 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Professional, scientific  leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad share % | 9.8 | 9.81012 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad GVC USD m | 140 | 139.68 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad GVC % | 22.8 | 22.8179 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad pure backward % | 10.4 | 10.3729 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad pure forward % | 11 | 10.9706 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad two-sided % | 1.5 | 1.47439 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad forwardness | 0.03 | 0.0261948 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Wholesale and retail trad leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting share % | 4.1 | 4.11273 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting GVC USD m | 62 | 62.3558 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting GVC % | 24.3 | 24.2975 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting pure backward % | 5.5 | 5.4866 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting pure forward % | 17.5 | 17.5397 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting two-sided % | 1.3 | 1.27119 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting forwardness | 0.5 | 0.496065 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Agriculture and hunting leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp share % | 2.1 | 2.12428 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp GVC USD m | 58 | 58.235 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp GVC % | 43.9 | 43.9326 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp pure backward % | 22.6 | 22.5528 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp pure forward % | 15.2 | 15.2468 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp two-sided % | 6.1 | 6.13291 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp forwardness | -0.17 | -0.166299 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Land transport and transp leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- share % | 2.2 | 2.17242 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- GVC USD m | 55 | 55.1526 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- GVC % | 40.7 | 40.6852 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- pure backward % | 36.7 | 36.6517 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- pure forward % | 2.5 | 2.49308 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- two-sided % | 1.5 | 1.54051 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- forwardness | -0.84 | -0.839583 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of other non- leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications share % | 1.8 | 1.84145 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications GVC USD m | 54 | 54.0262 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications GVC % | 47 | 47.0175 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications pure backward % | 32 | 32.028 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications pure forward % | 9.3 | 9.3422 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications two-sided % | 5.6 | 5.64737 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications forwardness | -0.48 | -0.482496 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Telecommunications leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron share % | 2.8 | 2.77285 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron GVC USD m | 52 | 51.7017 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron GVC % | 29.9 | 29.8808 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron pure backward % | 10.9 | 10.872 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron pure forward % | 16.5 | 16.4572 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron two-sided % | 2.6 | 2.55169 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron forwardness | 0.19 | 0.186915 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic iron leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a share % | 1.6 | 1.60284 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a GVC USD m | 48 | 48.4286 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a GVC % | 48.4 | 48.4202 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a pure backward % | 18.3 | 18.2684 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a pure forward % | 22.3 | 22.2657 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a two-sided % | 7.9 | 7.88603 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a forwardness | 0.08 | 0.0825545 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Warehousing and support a leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec share % | 1.3 | 1.34505 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec GVC USD m | 46 | 45.6123 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec GVC % | 54.3 | 54.3449 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec pure backward % | 11.3 | 11.3099 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec pure forward % | 34.5 | 34.4909 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec two-sided % | 8.5 | 8.54415 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec forwardness | 0.43 | 0.426554 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of basic prec leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin share % | 1.8 | 1.82756 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin GVC USD m | 36 | 36.2503 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin GVC % | 31.8 | 31.7874 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin pure backward % | 7.6 | 7.5755 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin pure forward % | 21.8 | 21.7917 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin two-sided % | 2.4 | 2.42012 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin forwardness | 0.45 | 0.447229 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Other mining and quarryin leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  share % | 2.8 | 2.772 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  GVC USD m | 31 | 30.9013 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  GVC % | 17.9 | 17.8648 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  pure backward % | 13.3 | 13.2795 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  pure forward % | 3.9 | 3.94721 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  two-sided % | 0.6 | 0.638193 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  forwardness | -0.52 | -0.522383 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of textiles,  leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se share % | 2.1 | 2.06635 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se GVC USD m | 25 | 24.5437 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se GVC % | 19 | 19.0349 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se pure backward % | 18.8 | 18.7646 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se pure forward % | 0.2 | 0.219404 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se two-sided % | 0.1 | 0.0508762 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se forwardness | -0.97 | -0.974274 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Accommodation and food se leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture share % | 1.3 | 1.30763 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture GVC USD m | 24 | 24.2714 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture GVC % | 29.7 | 29.7457 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture pure backward % | 12.8 | 12.7855 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture pure forward % | 14.3 | 14.3488 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture two-sided % | 2.6 | 2.61127 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture forwardness | 0.05 | 0.0525557 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Manufacture of furniture leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor share % | 1.2 | 1.24136 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor GVC USD m | 21 | 21.438 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor GVC % | 27.7 | 27.6759 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor pure backward % | 11.1 | 11.0622 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor pure forward % | 14.4 | 14.4096 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor two-sided % | 2.2 | 2.20395 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor forwardness | 0.12 | 0.120949 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Administrative and suppor leans | upstream | upstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a share % | 1.1 | 1.0992 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a GVC USD m | 21 | 20.5552 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a GVC % | 30 | 29.9682 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a pure backward % | 14.1 | 14.0946 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a pure forward % | 13.2 | 13.2142 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a two-sided % | 2.7 | 2.65942 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a forwardness | -0.03 | -0.0293794 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Financial and insurance a leans | downstream | downstream | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5-wb-sectors-table | Whole economy GVC USD m | 2321 | 2320.8 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Whole economy GVC % | 37.2 | 37.1923 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Whole economy pure backward % | 19.6 | 19.605 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Whole economy pure forward % | 13.9 | 13.9482 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Whole economy two-sided % | 3.6 | 3.63905 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | Whole economy forwardness | -0.15 | -0.152095 | data/clean/gvc_wb_country_year.csv (WITS gvc zips not o | match |
| s5-wb-sectors-table | sector exports sum = country total (rel diff) | 0 | 1.11022e-16 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5/s5-wb-sectors-table | top3 share of GVC-related trade % | 45.8 | 45.7616 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5/s5-forwardness-sectors | sectors >=1% of exports | 19 | 19 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s5/s5-forwardness-sectors | upstream/downstream/middle | 10/8/1 | 10/8/1 | data/clean/gvc_wb_sector.csv (WITS gvc zips not on disk | match |
| s6-rank-exclusions | named centres count | 24 | 24 | chart list | match |
| home/s6/s6-inflows-gdp | SEN avg 2003-2014 % | 1.6 | 1.5761 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SEN avg 2015-2024 % | 6.9 | 6.91991 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SEN peak 2023 % | 15.6 | 15.6045 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SEN peak year | 2023 | 2023 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SEN 2024 % | 10.3 | 10.316 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SEN 2025 % (preliminary) | 0.1 | 0.0988393 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inflows-usd | 2025 USD m (preliminary) | 36.6 | 36.577 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-inflows-usd | 2003 USD m | 52.5 | 52.495 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-inflows-usd | 2023 USD m | 4790 | 4790 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-inflows-usd | 2024 USD m | 3318.7 | 3318.67 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-inflows-usd | 2023->2024 fall % | 31 | 30.7166 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-inflows-gdp | SEN avg 2016-2025 % (incl. prelim.) | 6.7 | 6.6996 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-inflows-gdp | SSA 2015-2024 (mean of yearly sum/sum) | 1.9 | 1.88771 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-inflows-gdp note | SSA economies with both figures 2024 | 45 | 45 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inflows-gdp | CIV avg 2015-2024 % | 1.7 | 1.66657 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inflows-gdp | GHA avg 2015-2024 % | 4 | 3.97316 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inflows-gdp | MLI avg 2015-2024 % | 2.8 | 2.76151 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-inflows-gdp data | all series max abs diff | 0 | 4.99877e-05 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-inflows-usd data | max abs diff USD m | 0 | 0 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6 note | UNCTAD published % 2023 | 13.7 | 13.6657 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6 note | years 2019-2024 with /gap/ >= 0.05 | all | all | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6 note | largest gap year 2019-2024 | 2023 | 2023 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6 note | max /UNCTAD - WDI BoP/ 2003-2011 USD m | 123.4 | 123.356 | data/raw/unctadstat/US_FdiFlowsStock.csv vs data/raw/wd | match |
| s6 note | year of max diff | 2005 | 2005 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6 note | 2012-2025 agree within 0.1% | True | True | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6-rank-table inflows 2024 | value | 10.3 | 10.316 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2024 | rank world, our rule | 8 of 144 | 8 of 144 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2024 | rank SSA, our rule | 4 of 40 | 4 of 40 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2024 | rank world, all | 20 of 192 | 20 of 192 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2024 | rank SSA, all | 4 of 45 | 4 of 45 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-table note | 2024 removed by rule (of 192) | 48 (41 pop, 7 centres) | 48 (41 pop, 7 centres) | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table inflows 2023 | value | 15.6 | 15.6045 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2023 | rank world, our rule | 3 of 145 | 3 of 145 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2023 | rank SSA, our rule | 2 of 41 | 2 of 41 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2023 | rank world, all | 9 of 193 | 9 of 193 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2023 | rank SSA, all | 2 of 46 | 2 of 46 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table inflows 2025 prelim | value | 0.10 | 0.0988393 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2025 prelim | rank world, our rule | 127 of 142 | 127 of 142 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2025 prelim | rank SSA, our rule | 36 of 40 | 36 of 40 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2025 prelim | rank world, all | 163 of 182 | 163 of 182 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows 2025 prelim | rank SSA, all | 41 of 45 | 41 of 45 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table inflows avg 2015-2024 | value | 6.9 | 6.91991 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2015-2024 | rank world, our rule | 8 of 143 | 8 of 143 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2015-2024 | rank SSA, our rule | 3 of 40 | 3 of 40 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2015-2024 | rank world, all | 24 of 189 | 24 of 189 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2015-2024 | rank SSA, all | 5 of 45 | 5 of 45 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table inflows avg 2016-2025 | value | 6.7 | 6.6996 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2016-2025 | rank world, our rule | 11 of 141 | 11 of 141 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2016-2025 | rank SSA, our rule | 5 of 40 | 5 of 40 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2016-2025 | rank world, all | 25 of 180 | 25 of 180 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inflows avg 2016-2025 | rank SSA, all | 7 of 45 | 7 of 45 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table inward stock 2024 | value | 64.1 | 64.13 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inward stock 2024 | rank world, our rule | 35 of 144 | 35 of 144 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inward stock 2024 | rank SSA, our rule | 10 of 41 | 10 of 41 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inward stock 2024 | rank world, all | 66 of 191 | 66 of 191 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table inward stock 2024 | rank SSA, all | 13 of 46 | 13 of 46 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table outward stock 2024 | value | 3.5 | 3.45325 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outward stock 2024 | rank world, our rule | 86 of 129 | 86 of 129 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outward stock 2024 | rank SSA, our rule | 12 of 32 | 12 of 32 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outward stock 2024 | rank world, all | 116 of 168 | 116 of 168 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outward stock 2024 | rank SSA, all | 14 of 35 | 14 of 35 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-table outflows avg 2015-2024 | value | 0.36 | 0.360419 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outflows avg 2015-2024 | rank world, our rule | 71 of 124 | 71 of 124 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outflows avg 2015-2024 | rank SSA, our rule | 11 of 31 | 11 of 31 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outflows avg 2015-2024 | rank world, all | 91 of 161 | 91 of 161 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| home/s6/s6-rank-table outflows avg 2015-2024 | rank SSA, all | 12 of 35 | 12 of 35 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-exclusions | economies above SEN removed by rule | 12 | 12 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-exclusions | CYM above SEN and removed | True | True | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-exclusions | GUY above SEN and removed | True | True | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-exclusions | HKG above SEN and removed | True | True | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-rank-exclusions | LUX above SEN and removed | True | True | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-rank-exclusions note | centres also under pop cut | 15 | 15 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_ | match |
| home?/s6/s6-inward-stock-gdp | inward stock 2024 % GDP | 64.1 | 64.13 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inward-stock-gdp | inward stock 2015 % GDP | 19.3 | 19.3031 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inward-stock-gdp | SSA inward stock 2024 % | 37.9 | 37.9364 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inward-stock-gdp | UNCTAD inward stock 2022 USD m | 13184.3 | 13184.3 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6-inward-stock-gdp data | all series max abs diff | 0 | 4.99309e-05 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-outward-stock-gdp | outward stock 2024 USD m | 1110.9 | 1110.91 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-outward-stock-gdp | outward stock 2024 % GDP | 3.5 | 3.45325 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-outflows-gdp | outflows avg 2015-2024 % | 0.36 | 0.360419 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-outflows-gdp | SSA outflows avg 2015-2024 % | 0.32 | 0.320185 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-outflows-gdp | outflows 2024 USD m | 81 | 81.05 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-outflows-gdp | outflows 2024 as % of inflows | 2.4 | 2.44224 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6/s6-outflows-gdp | outflows 2024 rank world, our rule | 81/131 | 81/131 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-outflows-gdp | outflows 2024 rank SSA, our rule | 17/35 | 17/35 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-outward-stock-gdp data | all series max abs diff | 0 | 4.97142e-05 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6-outflows-gdp data | all series max abs diff | 0 | 4.98597e-05 | UNCTAD data/raw/unctadstat/US_FdiFlowsStock.csv / WDI G | match |
| s6/s6-inflows-by-instrument | debt share of inflows 2003-2014 (sum/sum) % | 3.8 | 3.76315 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6/s6-inflows-by-instrument | debt > half of inflows every year 2019-2023 | True | True | data/raw/imf/imf_bop_di_flows.csv | match |
| home/s6/s6-inflows-by-instrument | debt share 2023 % | 88.2 | 88.1809 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6/s6-inflows-by-instrument | loans 2019-2023 $bn | 11.1 | 11.0809 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6/s6-inflows-by-instrument | new equity 2019-2023 $bn | 1.6 | 1.59275 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6-inflows-by-instrument note | IMF total 2023 USD m | 4790 | 4790 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6-inflows-by-instrument data | 2003-2023 max abs diff USD m | 0 | 4.91033e-05 | data/raw/imf/imf_bop_di_flows.csv | match |
| s6-inflows-by-instrument note | WDI rate 2024 CFA per $ | 606.35 | 606.345 | data/raw/wdi/PA.NUS.FCRF/API_PA.NUS.FCRF_DS2_en_csv_v2_ | match |
| home/s6/s6-inflows-by-instrument | debt share 2024 % (BCEAO 1694.6/2012.3) | 84.2 | 84.2118 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.57 (1 6 | match |
| s6-inflows-by-instrument data | 2024 debt USD m = 1694.5934 bn FCFA / WDI rate | 2794.77 | 2794.77 | BCEAO 2024 annex p.57 + data/raw/wdi/PA.NUS.FCRF/API_PA | match |
| s6-flows-by-sector note | debt inflows 2024 in USD m | 2794.8 | 2794.77 | BCEAO + WDI rate | match |
| s6/s6-flows-by-sector | 8 sectors sum bn FCFA | 1694.6 | 1694.6 | BCEAO 2024 p.44 text (6) + chart 22 (2) | match |
| s6-flows-by-sector data | Hydrocarbons share % | 23.9762 | 23.9762 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Telecommunications services share % | 20.9371 | 20.9371 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Mining share % | 17.5912 | 17.5912 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Industry share % | 13.1063 | 13.1063 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Construction share % | 9.4123 | 9.41225 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Energy share % | 7.4177 | 7.41768 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Fishing share % | 5.5706 | 5.57064 | BCEAO 2024 report p.44-45 | match |
| s6-flows-by-sector data | Services share % | 1.9887 | 1.98867 | BCEAO 2024 report p.44-45 | match |
| home/s6/s6-fdi-motives | extractives share % | 41.6 | 41.5673 | BCEAO 2024 | match |
| home/s6/s6-fdi-motives | market-seeking share % | 37.8 | 37.767 | BCEAO 2024 | match |
| s6/s6-fdi-motives | unassigned fishing+services % | 7.6 | 7.55931 | BCEAO 2024 | match |
| home/s6/s6-stock-source-mirror | SEN official total 2022 USD m | 12074.4 | 12074.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | GBR official 2022 USD m | 2405 | 2405.01 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | GBR share 2022 % | 19.9 | 19.9182 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | AUS official 2022 USD m | 2075.4 | 2075.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | AUS share 2022 % | 17.2 | 17.1884 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | FRA official 2022 USD m | 1818.2 | 1818.23 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | FRA share 2022 % | 15.1 | 15.0586 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | NLD official 2022 USD m | 1171 | 1171.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | NLD share 2022 % | 9.7 | 9.69854 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | MUS official 2022 USD m | 540.6 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | not attributed 2022 % (total minus economies) | 17.4 | 17.3589 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | UNCTAD-named hubs share 2022 % | 15.6 | 15.5708 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-source-mirror | partners' derived total 2022 USD m | 4540.2 | 4540.22 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-mirror | NLD derived 2022 USD m | 18.1 | 18.1322 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-mirror | GBR derived 2022 status | confidential | confidential | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-mirror | AUS derived 2022 status | confidential | confidential | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | GBR Senegal report | 2,405.0 | 2,405.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | GBR partner report | confidential | confidential | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | AUS Senegal report | 2,075.4 | 2,075.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | AUS partner report | confidential | confidential | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | FRA Senegal report | 1,818.2 | 1,818.2 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | FRA partner report | 2,141.5 | 2,141.5 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | NLD Senegal report | 1,171.0 | 1,171.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | NLD partner report | 18.1 | 18.1 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | MUS Senegal report | 540.6 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | MUS partner report | 1,011.0 | 1,011.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CHN Senegal report | 183.0 | 183.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CHN partner report | 176.8 | 176.8 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | IDN Senegal report | 144.2 | 144.2 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | IDN partner report | 0.0 | 0.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | USA Senegal report | 142.1 | 142.1 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | USA partner report | 37.0 | 37.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CIV Senegal report | 108.0 | 108.0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CIV partner report | 184.5 | 184.5 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | NGA Senegal report | 75.7 | 75.7 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | NGA partner report | 175.1 | 175.1 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | ESP Senegal report | 33.6 | 33.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | ESP partner report | 171.7 | 171.7 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CAN Senegal report | not listed | not listed | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | CAN partner report | 162.5 | 162.5 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | MAR Senegal report | 117.2 | 117.2 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-mirror data | MAR partner report | 154.4 | 154.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | FRA derived 2024 share % | 55.2 | 55.2176 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-stock-by-source | MUS derived 2024 share % | 19.5 | 19.5247 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | AUS derived 2024 USD m | 0.6 | 0.6217 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-by-source | GBR derived 2024 status | confidential | confidential | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow GBR | 2405.01 | 2405.01 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow AUS | 2075.4 | 2075.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow FRA | 1818.23 | 1818.23 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow NLD | 1171.04 | 1171.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow MUS | 540.6 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow CHN | 182.989 | 182.989 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow IDN | 144.154 | 144.154 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow USA | 142.072 | 142.072 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow MAR | 117.169 | 117.169 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow ESP | 33.5527 | 33.5527 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Senegal's ow NGA | 75.7108 | 75.7108 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re AUS | 0.6217 | 0.6217 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re FRA | 3119.33 | 3119.33 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re NLD | 23.8947 | 23.8947 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re MUS | 1102.98 | 1102.98 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re CHN | 239.324 | 239.324 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re IDN | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re USA | 52 | 52 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re MAR | 285.658 | 285.658 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re ESP | 147.524 | 147.524 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re PRT | 137.353 | 137.353 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re NGA | 134.168 | 134.168 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-by-source data | Partners' re DZA | 133.349 | 133.349 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2011 | 16.8739 | 16.8739 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2012 | 0.6626 | 0.662559 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2014 | 15.8332 | 15.8332 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2016 | 19.9105 | 19.9105 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2017 | 270.146 | 270.146 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2018 | 363.486 | 363.486 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2019 | 769.107 | 769.107 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2020 | 1588.25 | 1588.25 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2021 | 1870.63 | 1870.63 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | GBR 2022 | 2405.01 | 2405.01 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2011 | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2012 | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2014 | 22.5808 | 22.5808 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2016 | 35.6746 | 35.6746 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2017 | 44.8213 | 44.8213 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2018 | 58.3587 | 58.3587 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2019 | 60.0493 | 60.0493 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2020 | 95.6707 | 95.6707 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2021 | 1264.1 | 1264.1 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | AUS 2022 | 2075.4 | 2075.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2011 | 546.479 | 546.479 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2012 | 526.747 | 526.747 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2014 | 822.768 | 822.768 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2016 | 721.54 | 721.54 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2017 | 1032.72 | 1032.72 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2018 | 1186.31 | 1186.31 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2019 | 1609.2 | 1609.2 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2020 | 1886.82 | 1886.82 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2021 | 1818.49 | 1818.49 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | FRA 2022 | 1818.23 | 1818.23 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2011 | 84.5173 | 84.5173 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2012 | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2014 | 25.6292 | 25.6292 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2020 | 1040.04 | 1040.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2021 | 978.419 | 978.419 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | NLD 2022 | 1171.04 | 1171.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2011 | 13.3419 | 13.3419 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2012 | 16.9984 | 16.9984 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2014 | 58.9854 | 58.9854 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2020 | 208.434 | 208.434 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2021 | 324.249 | 324.249 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | MUS 2022 | 540.6 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2011 | 192.528 | 192.528 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2012 | 190.548 | 190.548 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2014 | 601.937 | 601.937 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2016 | 960.096 | 960.096 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2017 | 1231.04 | 1231.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2018 | 1174.24 | 1174.24 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2019 | 1132.72 | 1132.72 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2020 | 1211.68 | 1211.68 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2021 | 1460.47 | 1460.47 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend data | None 2022 | 2095.98 | 2095.98 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | FRA 2011 USD m | 546 | 546.479 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | FRA share 2011 % | 44.5 | 44.5221 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend note | total 2011 USD m | 1227.4 | 1227.43 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | years Senegal reported | 2011,2012,2014,2016,2017,2018, | 2011,2012,2014,2016,2017,2018, | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | official outward total 2022 USD m | 925.5 | 925.521 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | derived outward total 2024 USD m | 1157.9 | 1157.88 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | official 2022 share in SSA % | 80 | 79.8549 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | official 2022 share in WAEMU/ECOWAS % | 61 | 61.2489 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | top 3 destinations official 2022 | BFA,SYC,CPV | BFA,SYC,CPV | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | top 3 destinations derived 2024 | FRA,MLI,GIN | FRA,MLI,GIN | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-outward-destinations | FRA in official 2022 list | False | False | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-stock-gdp note | UNCTAD outward stock 2022 USD m | 990.9 | 990.851 | data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| home/s6/s6-debt-share-stock | SEN 2015 % | 11.6 | 11.565 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6-debt-share-stock note | SEN 2021 IIP % | 55.7 | 55.6741 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6-debt-share-stock data | SEN 2022 DIP % | 65.8161 | 65.8161 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-debt-share-stock note | SEN 2021 DIP % | 55.7 | 55.6741 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home/s6/s6-debt-share-stock | CIV 2024 % | 43.8 | 43.7768 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6/s6-debt-share-stock | CIV latest year | 2024 | 2024 | data/raw/imf/imf_iip_di_positions.csv | match |
| home/s6/s6-debt-share-stock | GHA 2025 % | 20.6 | 20.5664 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6/s6-debt-share-stock | GHA latest year | 2025 | 2025 | data/raw/imf/imf_iip_di_positions.csv | match |
| home/s6/s6-debt-share-stock | MLI 2023 % | 42.3 | 42.2638 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6/s6-debt-share-stock | MLI latest year | 2023 | 2023 | data/raw/imf/imf_iip_di_positions.csv | match |
| s6-debt-share-stock data | IIP points max abs diff | 0 | 4.7101e-05 | data/raw/imf/imf_iip_di_positions.csv | match |
| home/s6/s6-greenfield-ma | greenfield projects 2016-2025 | 134 | 134 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-greenfield-ma | greenfield value 2016-2025 $bn | 9.5 | 9.51902 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-greenfield-ma | net M&A deals 2016-2025 | 17 | 17 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-greenfield-ma | net M&A value 2016-2025 $bn | 0.6 | 0.596199 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-greenfield-ma | largest greenfield year | 2019 | 2019 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-greenfield-ma | largest greenfield value $m | 2112 | 2112.02 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-greenfield-ma | net M&A positive years of 23 | 5 (2007,2013,2020,2021,2024) | 5 (2007,2013,2020,2021,2024) | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | SEN projects | 134 | 134 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | SEN value $m | 9,519 | 9,519 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | SEN % of GDP | 3.6 | 3.57544 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx / data/ra | match |
| s6-greenfield-ma-peers | SEN net M&A deals | 17 | 17 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | SEN net M&A value $m | 596 | 596 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | CIV projects | 270 | 270 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | CIV value $m | 11,640 | 11,640 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | CIV % of GDP | 1.7 | 1.67673 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx / data/ra | match |
| s6-greenfield-ma-peers | CIV net M&A deals | 24 | 24 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | CIV net M&A value $m | -44 | -44 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | GHA projects | 333 | 333 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | GHA value $m | 30,719 | 30,719 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | GHA % of GDP | 4.1 | 4.0762 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx / data/ra | match |
| s6-greenfield-ma-peers | GHA net M&A deals | 13 | 13 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | GHA net M&A value $m | -95 | -95 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | MLI projects | 21 | 21 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | MLI value $m | 2,199 | 2,199 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | MLI % of GDP | 1.0 | 0.983008 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx / data/ra | match |
| s6-greenfield-ma-peers | MLI net M&A deals | 9 | 9 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6-greenfield-ma-peers | MLI net M&A value $m | -12 | -12 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-rank-table greenfield | value % GDP | 3.6 | 3.57544 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-rank-table greenfield | rank world, our rule | 37 of 142 | 37 of 142 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-rank-table greenfield | rank SSA, our rule | 16 of 41 | 16 of 41 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-rank-table greenfield | rank world, all | 47 of 178 | 47 of 178 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| home/s6/s6-rank-table greenfield | rank SSA, all | 18 of 46 | 18 of 46 | data/raw/unctad_wir/wir26_tab14/17/05/07.xlsx | match |
| s6/s6-outward-destinations | outward greenfield projects 2016-2025 | 12 | 12 | wir26_tab16 | match |
| s6/s6-outward-destinations | outward greenfield value $m | 75 | 75 | wir26_tab13 | match |
| s6/s6-outward-destinations | outward net M&A deals | 4 | 4 | wir26_tab08 | match |
| s6/s6-outward-destinations | outward net M&A value $m | 43.3 | 43.3158 | wir26_tab06 | match |
| s6-debt-share-stock data | SEN 2023 debt share % (BCEAO p.64, liab start) | 71.6474 | 71.6474 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6-debt-share-stock data | SEN 2024 debt share % (BCEAO p.64, liab end) | 73.731 | 73.731 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| home/s6/s6-debt-share-stock | SEN 2024 debt share % (shown 73.7) | 73.7 | 73.731 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6/s6-debt-share-stock note | position total minus (equity+debt), bn FCFA, max | 207.3 | 207.308 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6-flows-by-sector note | gross FDI inflows 2024 bn FCFA | 2012.3 | 2012.26 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6/s6-flows-by-sector | debt inflows 2024 bn FCFA | 1694.6 | 1694.59 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6/s6-flows-by-sector | debt share of gross inflows 2024 % | 84.2 | 84.2134 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 | match |
| s6/s6-flows-by-sector | net FDI 2024 bn FCFA (balance, sign flipped) | 1963.1 | 1963.12 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.56-57 | match |
| s6-inflows-by-instrument note | BCEAO 2023 DI liabilities at WDI 2023 rate, USD m | 4790 | 4790 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.56-57 + | match |
| s6-inflows-by-instrument data | 2024 new equity USD m | 428.722 | 428.722 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 + da | match |
| s6-inflows-by-instrument data | 2024 reinvested earnings USD m | 95.1829 | 95.1829 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 + da | match |
| s6-inflows-by-instrument data | 2024 intercompany debt USD m | 2794.77 | 2794.77 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf p.64 + da | match |
| s6-inflows-by-instrument | debt share 2024 % from annex | 84.2 | 84.2134 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |
| s6-waemu-stock-by-sector data | Extractive industries 2021 | 35.7 | 35.7 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Extractive industries 2022 | 36.8 | 36.8 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Extractive industries 2023 | 52.6 | 52.6 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Financial intermediation 2021 | 22 | 22 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Financial intermediation 2022 | 22.8 | 22.8 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Financial intermediation 2023 | 16.9 | 16.9 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Manufacturing 2021 | 11.9 | 11.9 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Manufacturing 2022 | 12.6 | 12.6 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Manufacturing 2023 | 8.6 | 8.6 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Trade (commerce) 2021 | 7.7 | 7.7 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Trade (commerce) 2022 | 7.4 | 7.4 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Trade (commerce) 2023 | 5.4 | 5.4 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Transport 2021 | not named | not named | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Transport 2022 | not named | not named | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Transport 2023 | 4.7 | 4.7 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Communication 2021 | 5.9 | 5.9 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Communication 2022 | 4.8 | 4.8 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Communication 2023 | 3.6 | 3.6 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Construction 2021 | not named | not named | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Construction 2022 | not named | not named | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Construction 2023 | 3.4 | 3.4 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Other sectors (not named 2021 | 16.8 | 16.8 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Other sectors (not named 2022 | 15.6 | 15.6 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector data | Other sectors (not named 2023 | 4.8 | 4.8 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6-waemu-stock-by-sector note | 2024 edition repeats every end-2023 share | True | True | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| home?/s6/s6-waemu-stock-by-sector | WAEMU debt share of stock end-2021 % | 38.1 | 38.1 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6/s6-waemu-stock-by-sector | WAEMU debt share of stock end-2023 % | 49.9 | 49.9 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6/s6-waemu-stock-by-sector | SEN share of WAEMU gross FDI inflows 2021 % | 50.2 | 50.2 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6/s6-waemu-stock-by-sector | SEN share of WAEMU gross FDI inflows 2022 % | 48.1 | 48.1 | data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemo | match |
| s6/s6-inflows-usd | IMF REO net FDI 2025 % GDP | 3.3 | 3.31087 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |
| s6/s6-stock-source-trend | GBR 2019 USD m | 769 | 769.107 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | AUS 2019 USD m | 60 | 60.0493 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | GBR 2022 USD m | 2405 | 2405.01 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | AUS 2022 USD m | 2075 | 2075.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | FRA 2022 USD m | 1818 | 1818.23 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | NLD 2022 USD m | 1171 | 1171.04 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | MUS 2022 USD m | 541 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | NLD not listed separately in 2019 | True | True | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend | MUS not listed separately in 2019 | True | True | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend note | AUS 2011 reported as zero | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend note | AUS 2012 reported as zero | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6/s6-stock-source-trend note | NLD 2012 reported as zero | 0 | 0 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | GBR partner figure confidential years | 2009-2014,2016,2018-2024 | 2009-2014,2016,2018-2024 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | GBR partner figure zero years | 2015 | 2015 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | GBR partner figure published years | 2017 | 2017 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | AUS partner figure confidential years | 2009,2012-2023 | 2009,2012-2023 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | AUS partner figure zero years | 2010-2011 | 2010-2011 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6 takeaways data-quality | AUS partner figure published years | 2024 | 2024 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow BFA | 231.38 | 231.38 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow SYC | 153.338 | 153.338 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow CPV | 109.834 | 109.834 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow CIV | 85.6617 | 85.6617 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow MLI | 70.7238 | 70.7238 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow GIN | 38.1414 | 38.1414 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow GHA | 31.1307 | 31.1307 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow MRT | 18.194 | 18.194 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow FRA | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow NER | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow PRT | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow ZMB | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow MUS | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Senegal's ow not specified | 186.447 | 186.447 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re BFA | 74.8133 | 74.8133 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re SYC | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re CPV | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re CIV | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re MLI | 313.999 | 313.999 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re GIN | 207.38 | 207.38 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re GHA | 0.2978 | 0.297754 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re MRT | nan | nan | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re FRA | 350.184 | 350.184 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re NER | 113.391 | 113.391 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re PRT | 46.283 | 46.283 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re ZMB | 45.5248 | 45.5248 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re MUS | 17 | 17 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations data | Partners' re not specified | nan | 0.0000 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations note | top-8 partner-reported destinations missing from Senegal's 2022 report | FRA,NER,PRT,ZMB,MUS | FRA,NER,PRT,ZMB,MUS | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-outward-destinations note | destinations confidential in 2024 (13 named) | ARG,AUS,BEL,CHE,CZE,HKG,HUN,LT | ARG,AUS,BEL,CHE,CZE,HKG,HUN,LT | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-greenfield-ma data | Announced greenfield projects  2003-2025 max abs diff | 0 | 3e-05 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma data | Net cross-border M&A sales (va 2003-2025 max abs diff | 0 | 1e-05 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma note | net M&A negative years | 2010,2016 | 2010,2016 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma note | years with net deals but no value | 2003,2005,2008,2014,2018,2019, | 2003,2005,2008,2014,2018,2019, | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | economies in SSA sum | 48 | 48 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | projects | 5,328 | 5,328 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | value $m | 537,328 | 537,328 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | net M&A deals | 806 | 806 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | net M&A value $m | 27,466 | 27,466 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers SSA row | projects per deal | 6.6 | 6.61042 | data/raw/unctad_wir/wir26_tab14/05/07/17.xlsx | match |
| s6-greenfield-ma-peers | Senegal projects per net deal | 7.9 | 7.88235 | row arithmetic | match |
| s6-greenfield-ma-peers | Côte d'Ivoire projects per net deal | 11.2 | 11.25 | row arithmetic | match |
| s6-greenfield-ma-peers | Ghana projects per net deal | 25.6 | 25.6154 | row arithmetic | match |
| s6-greenfield-ma-peers | Mali projects per net deal | 2.3 | 2.33333 | row arithmetic | match |
| s7 setup | WTP rows with no ISO3 mapping | none | none | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, all  value | 12.0 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, all  global rank | 95 of 132 | 95 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, all  SSA rank | 10 of 36 | 10 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, all  ties | 15 worldwide, 14 in the region | 15 worldwide, 14 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, all  global median | 7.7 | 7.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, all  SSA median | 12.0 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, agri value | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, agri global rank | 84 of 132 | 84 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, agri SSA rank | 12 of 36 | 12 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, agri ties | 14 worldwide, 13 in the region | 14 worldwide, 13 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, agri global median | 12.3 | 12.3 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, agri SSA median | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, non- value | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, non- global rank | 97 of 132 | 97 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, simple average, non- SSA rank | 11 of 36 | 11 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, non- ties | 13 worldwide, 13 in the region | 13 worldwide, 13 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, non- global median | 7.0 | 7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, simple average, non- SSA median | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, trade-weighted avera value | 9.2 | 9.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, trade-weighted avera global rank | 77 of 111 | 77 of 111 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | MFN applied tariff, trade-weighted avera SSA rank | 11 of 30 | 11 of 30 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, trade-weighted avera ties | 1 worldwide, 1 in the region | 1 worldwide, 1 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, trade-weighted avera global median | 6.6 | 6.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | MFN applied tariff, trade-weighted avera SSA median | 10.2 | 10.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with an applied dut value | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | Share of subheadings with an applied dut global rank | 106 of 132 | 106 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | Share of subheadings with an applied dut SSA rank | 13 of 36 | 13 of 36 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with an applied dut ties | 14 worldwide, 14 in the region | 14 worldwide, 14 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with an applied dut global median | 10.8 | 10.8 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with an applied dut SSA median | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with a WTO binding value | 100.0 | 100 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | Share of subheadings with a WTO binding global rank | 1 of 138 | 1 of 138 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| home?/s7/s7-tariff-ranks | Share of subheadings with a WTO binding SSA rank | 1 of 41 | 1 of 41 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with a WTO binding ties | 68 worldwide, 11 in the region | 68 worldwide, 11 in the region | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with a WTO binding global median | 99.9 | 99.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks | Share of subheadings with a WTO binding SSA median | 38.9 | 38.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7 takeaways data-quality | 12.0% counted from the other end (1 = highest) | 24 of 132 | 24 of 132 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7 takeaways data-quality | economies at 12.0% | BEN,BFA,BRA,CIV,GHA,GIN,GMB,GN | BEN,BFA,BRA,CIV,GHA,GIN,GMB,GN | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks note | latest year 2025 / 2024 counts | 120/12 | 120/12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-ranks note | of the 132, no WTO bound schedule (no binding coverage) | 14 | 14 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7 takeaways data-quality | SSA economies without applied average | CMR,COD,COG,COM,ERI,ETH,GNQ,MR | CMR,COD,COG,COM,ERI,ETH,GNQ,MR | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7 SSA universe | WB SSA economies | 48 | 48 | data/raw/wdi/country_metadata.json | match |
| s7-tariff-peers data | SEN Simple average, all products | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SEN Simple average, agricultural | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SEN Simple average, non-agricult | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SEN Trade-weighted average, all  | 9.2 | 9.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | CIV Simple average, all products | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | CIV Simple average, agricultural | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | CIV Simple average, non-agricult | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | CIV Trade-weighted average, all  | 8.3 | 8.3 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | GHA Simple average, all products | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | GHA Simple average, agricultural | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | GHA Simple average, non-agricult | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | GHA Trade-weighted average, all  | 10 | 10 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | MLI Simple average, all products | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | MLI Simple average, agricultural | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | MLI Simple average, non-agricult | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | MLI Trade-weighted average, all  | 10.4 | 10.4 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SSF Simple average, all products | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SSF Simple average, agricultural | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SSF Simple average, non-agricult | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers data | SSF Trade-weighted average, all  | 10.2 | 10.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-tariff-peers note | SEN trade-weighted import year | 2024 | 2024 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-tariff-peers note | CIV trade-weighted import year | 2024 | 2024 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-tariff-peers note | GHA trade-weighted import year | 2023 | 2023 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-tariff-peers note | MLI trade-weighted import year | 2023 | 2023 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-tariff-ranks | trade-weighted N in SSA | 30 | 30 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-bound-applied data | SEN col2 | 100 | 100 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | SEN col3 | 30 | 30 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | SEN col4 | 30 | 30 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | SEN col5 | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | SEN col6 | 35 | 35 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | SEN col7 | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col2 | 33.6 | 33.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col3 | 11.2 | 11.2 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col4 | 64 | 64 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col5 | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col6 | 35 | 35 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV col7 | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | CIV no ceiling % | 66.4 | 66.4 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col2 | 14.9 | 14.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col3 | 91.9 | 91.9 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col4 | 99 | 99 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col5 | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col6 | 35 | 35 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA col7 | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | GHA no ceiling % | 85.1 | 85.1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col2 | 40 | 40 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col3 | 29.1 | 29.1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col4 | 75 | 75 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col5 | 12 | 12 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col6 | 35 | 35 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI col7 | 38.6 | 38.6 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bound-applied data | MLI no ceiling % | 60.0 | 60 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | SEN tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | BEN tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | BFA tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | CPV tariff (year) | 11.9 (2024) | 11.9 (2024) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | CIV tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | GHA tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | GIN tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | GNB tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | LBR tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | MLI tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | NER tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | NGA tariff (year) | 12.0 (2024) | 12.0 (2024) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | SLE tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | GMB tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-bloc-members data | TGO tariff (year) | 12.0 (2025) | 12.0 (2025) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zi | match |
| s7-cet-bands note | 10-15 range empty (all four rows) | 0/0/0/0 | 0/0/0/0 | SN_e.pdf | match |
| s7-cet-bands data | Agricultural subheadin 0% ( | 0 | 0 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural subheadin 5% ( | 26.6 | 26.6 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural subheadin 10%  | 18.9 | 18.9 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural subheadin 20%  | 43.8 | 43.8 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural subheadin 35%  | 10.8 | 10.8 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural subhe 0% ( | 2 | 2 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural subhe 5% ( | 40.5 | 40.5 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural subhe 10%  | 21.4 | 21.4 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural subhe 20%  | 35.5 | 35.5 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural subhe 35%  | 0.5 | 0.5 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural imports,  0% ( | 0 | 0 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural imports,  5% ( | 37.9 | 37.9 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural imports,  10%  | 36 | 36 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural imports,  20%  | 15.8 | 15.8 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Agricultural imports,  35%  | 10.3 | 10.3 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural impor 0% ( | 15.7 | 15.7 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural impor 5% ( | 36.7 | 36.7 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural impor 10%  | 29.8 | 29.8 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural impor 20%  | 17.5 | 17.5 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7-cet-bands data | Non-agricultural impor 35%  | 0.3 | 0.3 | data/raw/wto_tariff_profiles/SN_e.pdf | match |
| s7 text | simple avg all/ag/non-ag; tw all (profile) | 12.0/15.7/11.5/9.2 | 12.0/15.7/11.5/9.2 | SN_e.pdf | match |
| s7-market-access data | China Agr year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | China Agr exports | 302 | 302 | SN_e.pdf part B | match |
| s7-market-access data | China Agr MFN | 14.9 | 14.9 | SN_e.pdf part B | match |
| s7-market-access data | China Agr margin | 14.8 | 14.8 | SN_e.pdf part B | match |
| s7-market-access data | China Agr after prefs | 0.1 | 0.1 | SN_e.pdf part B | match |
| s7-market-access data | China Agr duty-free value % | 99.6 | 99.6 | SN_e.pdf part B | match |
| s7-market-access data | India Agr year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | India Agr exports | 129 | 129 | SN_e.pdf part B | match |
| s7-market-access data | India Agr MFN | 5.8 | 5.8 | SN_e.pdf part B | match |
| s7-market-access data | India Agr margin | 5.1 | 5.1 | SN_e.pdf part B | match |
| s7-market-access data | India Agr after prefs | 0.7 | 0.7 | SN_e.pdf part B | match |
| s7-market-access data | India Agr duty-free value % | 80.5 | 80.5 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr exports | 108 | 108 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr MFN | 8.9 | 8.9 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr margin | 8.9 | 8.9 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | European Union Agr duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr year | 2023 | 2023 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr exports | 81 | 81 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr MFN | 5.0 | 5 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr margin | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr after prefs | 5.0 | 5 | SN_e.pdf part B | match |
| s7-market-access data | Viet Nam Agr duty-free value % | 0.6 | 0.6 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr year | 2023 | 2023 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr exports | 77 | 77 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr MFN | 26.8 | 26.8 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr margin | 26.8 | 26.8 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Mali Agr duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non year | 2023 | 2023 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non exports | 1,315 | 1,315 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non MFN | 12.4 | 12.4 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non margin | 12.4 | 12.4 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Mali Non duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| s7-market-access data | China Non year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | China Non exports | 786 | 786 | SN_e.pdf part B | match |
| s7-market-access data | China Non MFN | 0.3 | 0.3 | SN_e.pdf part B | match |
| s7-market-access data | China Non margin | 0.3 | 0.3 | SN_e.pdf part B | match |
| s7-market-access data | China Non after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | China Non duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non exports | 648 | 648 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non MFN | 3.7 | 3.7 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non margin | 3.7 | 3.7 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | European Union Non duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| s7-market-access data | India Non year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | India Non exports | 610 | 610 | SN_e.pdf part B | match |
| s7-market-access data | India Non MFN | 4.5 | 4.5 | SN_e.pdf part B | match |
| s7-market-access data | India Non margin | 4.4 | 4.4 | SN_e.pdf part B | match |
| s7-market-access data | India Non after prefs | 0.1 | 0.1 | SN_e.pdf part B | match |
| s7-market-access data | India Non duty-free value % | 97.5 | 97.5 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non year | 2024 | 2024 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non exports | 556 | 556 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non MFN | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non margin | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non after prefs | 0.0 | 0 | SN_e.pdf part B | match |
| s7-market-access data | Switzerland Non duty-free value % | 100.0 | 100 | SN_e.pdf part B | match |
| home?/s7/s7-market-access | 10 pairs total exports | 4,612 | 4,612 | SN_e.pdf part B | match |
| home?/s7/s7-market-access | weighted MFN % | 6.6 | 6.5833 | SN_e.pdf part B | match |
| s7-market-access | weighted margin | 6.5 | 6.45614 | SN_e.pdf part B | match |
| home?/s7/s7-market-access | weighted after prefs % | 0.1 | 0.127168 | SN_e.pdf part B | match |
| home?/s7/s7-market-access | weighted duty-free value % (shown 97.4, text 97) | 97.4 | 97.352 | SN_e.pdf part B | match |
| s7-market-access note | WTO duty faced in top-5 markets, all products | 0.1 | 0.1 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-ntm-chapters data | SEN inventory year | 2012 | 2012 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter A | 1286 | 1286 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter B | 103 | 103 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter C | 729 | 729 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter D | 0 | 0 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter E | 21 | 21 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter F | 9 | 9 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | SEN chapter P | 427 | 427 | wits_ntm_dataavailability.html | match |
| home?/s7/s7-ntm-chapters | SEN total records | 2575 | 2575 | wits_ntm_dataavailability.html | match |
| home?/s7/s7-ntm-chapters | SEN SPS share % | 50 | 49.9417 | wits | match |
| s7/s7-ntm-chapters | SEN TBT share % | 4 | 4 | wits | match |
| s7/s7-ntm-chapters | SEN chapter E share % | 0.8 | 0.815534 | wits | match |
| s7/s7-ntm-chapters | SEN chapters other than A-F,P present? | none | none | wits | match |
| s7-ntm-chapters data | CIV inventory year | 2012 | 2012 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter A | 192 | 192 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter B | 175 | 175 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter C | 547 | 547 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter D | 22 | 22 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter E | 5 | 5 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter F | 2 | 2 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | CIV chapter P | 105 | 105 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA inventory year | 2014 | 2014 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter A | 4348 | 4348 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter B | 8467 | 8467 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter C | 162 | 162 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter D | 0 | 0 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter E | 41 | 41 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter F | 12 | 12 | wits_ntm_dataavailability.html | match |
| s7-ntm-chapters data | GHA chapter P | 1490 | 1490 | wits_ntm_dataavailability.html | match |
| s7-ntm-coverage data | SEN ratio | 48.3 | 48.3 | wits_ntm_summary_SEN.html | match |
| s7-ntm-coverage data | SEN ratio | 28.77 | 28.77 | wits_ntm_summary_SEN.html | match |
| s7-ntm-coverage data | SEN ratio | 32.94 | 32.94 | wits_ntm_summary_SEN.html | match |
| s7-ntm-coverage data | SEN ratio | 10.49 | 10.49 | wits_ntm_summary_SEN.html | match |
| s7-ntm-coverage data | CIV ratio | 21.87 | 21.87 | wits_ntm_summary_CIV.html | match |
| s7-ntm-coverage data | CIV ratio | 18.71 | 18.71 | wits_ntm_summary_CIV.html | match |
| s7-ntm-coverage data | CIV ratio | 38.39 | 38.39 | wits_ntm_summary_CIV.html | match |
| s7-ntm-coverage data | CIV ratio | 3.38 | 3.38 | wits_ntm_summary_CIV.html | match |
| s7-ntm-coverage data | GHA ratio | 51.34 | 51.34 | wits_ntm_summary_GHA.html | match |
| s7-ntm-coverage data | GHA ratio | 41.27 | 41.27 | wits_ntm_summary_GHA.html | match |
| s7-ntm-coverage data | GHA ratio | 93.3 | 93.3 | wits_ntm_summary_GHA.html | match |
| s7-ntm-coverage data | GHA ratio | 24.14 | 24.14 | wits_ntm_summary_GHA.html | match |
| s7-ntm-sectors data | Animal cov | 100 | 100 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Fuels cov | 100 | 100 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Vegetable cov | 99.94 | 99.94 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Textiles and Cloth cov | 90.84 | 90.84 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Transportation cov | 64.17 | 64.17 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Food Products cov | 23.45 | 23.45 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Hides and Skins cov | 7.82 | 7.82 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Footwear cov | 6.52 | 6.52 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Chemicals cov | 3.28 | 3.28 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Minerals cov | 2.86 | 2.86 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Machinery and elec cov | 2.28 | 2.28 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Wood cov | 1.7 | 1.7 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Stone and Glass cov | 1.19 | 1.19 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Miscellaneous cov | 0.64 | 0.64 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Metals cov | 0.01 | 0.01 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Animal freq | 100 | 100 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Fuels freq | 100 | 100 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Vegetable freq | 96.98 | 96.98 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Textiles and Cloth freq | 98.8 | 98.8 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Transportation freq | 16.38 | 16.38 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Food Products freq | 36.67 | 36.67 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Hides and Skins freq | 40.82 | 40.82 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Footwear freq | 24.49 | 24.49 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Chemicals freq | 2.17 | 2.17 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Minerals freq | 1.52 | 1.52 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Machinery and elec freq | 2.93 | 2.93 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Wood freq | 3.79 | 3.79 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Stone and Glass freq | 1.19 | 1.19 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Miscellaneous freq | 0.87 | 0.87 | wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors data | Metals freq | 0.21 | 0.21 | wits_ntm_summary_SEN.html | match |
| s7 text | MLI page is an error page (no NTM data) | True | True | wits_ntm_summary_MLI.html | match |
| s7-agreements note | DESTA base treaties incl. Senegal | 18 | 18 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 3 other parties (largest list) | 51 | 51 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 253 other parties (largest list) | 90 | 90 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 366 other parties (largest list) | 14 | 14 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 584 other parties (largest list) | 54 | 54 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 585 other parties (largest list) | 66 | 66 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 586 other parties (largest list) | 74 | 74 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 587 other parties (largest list) | 79 | 79 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 689 other parties (largest list) | 23 | 23 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 690 other parties (largest list) | 23 | 23 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 726 other parties (largest list) | 6 | 6 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 779 other parties (largest list) | 6 | 6 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 780 other parties (largest list) | 6 | 6 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 980 other parties (largest list) | 42 | 42 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 988 other parties (largest list) | 53 | 53 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | DESTA 688 depth | 3 | 3 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 367 depth | 2 | 2 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 3 depth | 2 | 2 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 253 depth | 2 | 2 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 587 depth | 3 | 3 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 586 depth | 3 | 3 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 585 depth | 0 | 0 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 584 depth | 0 | 0 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 690 depth | 1 | 1 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 689 depth | 1 | 1 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 366 depth | 1 | 1 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 780 depth | 1 | 1 | desta_indices_version_02_03.csv | match |
| s7-agreements data | DESTA 769 depth | 0 | 0 | desta_indices_version_02_03.csv | match |
| s7-agreements data | AfCFTA derived depth (rule reproduces 13/13 coded treaties, r4_v_s7_de | 5 | 5 | desta_version_02_03.csv | match |
| s7 text | AfCFTA signatories (DESTA largest list) | 54 | 54 | desta_list_of_treaties_02_03.csv | match |
| s7-agreements data | WTO RTA African Continental Free T dates | 21 March 2018/30 May 2019/none | 21 March 2018/30 May 2019/none | wto_rtais export | match |
| s7-agreements data | WTO RTA Economic Community of West dates | 24 July 1993/23 August 1995/no | 24 July 1993/23 August 1995/no | wto_rtais export | match |
| s7-agreements data | WTO RTA West African Economic and  dates | 10 January 1994/1 January 2000 | 10 January 1994/1 January 2000 | wto_rtais export | match |
| s7-agreements data | WTO RTA First Convention of Lomé dates | 28 February 1975/1 April 1976/ | 28 February 1975/1 April 1976/ | wto_rtais export | match |
| s7-agreements data | WTO RTA Second Convention of Lomé dates | 31 October 1979/1 January 1981 | 31 October 1979/1 January 1981 | wto_rtais export | match |
| s7-agreements data | WTO RTA Third Convention of Lomé dates | 8 December 1984/1 March 1986/1 | 8 December 1984/1 March 1986/1 | wto_rtais export | match |
| s7-agreements data | WTO RTA Yaoundé I dates | 20 July 1963/1 January 1964/1  | 20 July 1963/1 January 1964/1  | wto_rtais export | match |
| s7-agreements data | WTO RTA Yaoundé II dates | 29 July 1969/1 January 1971/1  | 29 July 1969/1 January 1971/1  | wto_rtais export | match |
| s7-agreements data | WTO RTA AfCFTA coverage | Goods | Goods | wto_rtais export | match |
| s7-agreements data | WTO RTA EU-West Africa EPA status | under negotiation | under negotiation | wto_rtais export | match |
| home?/s7/s7-bits-table | BITs signed | 29 | 29 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| home?/s7/s7-bits-table | BITs in force | 21 | 21 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-table | partners | 28 | 28 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-table | terminated | 0 | 0 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-timeline note | signed not ratified | 8 | 8 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-timeline | median years signature to entry into force | 2.8 | 2.84463 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7 text | in-force order | Switzerland,Germany,Sweden,Net | Switzerland,Germany,Sweden,Net | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-table | in force with WB Europe & Central Asia | 10 | 10 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv + WB | match |
| s7/s7-bits-table | in force signed 1997 or earlier | 11 | 11 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-timeline | busiest decade / count | 2000/9 | 2000/9 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-timeline | last signature year | 2015 | 2015 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-timeline | last entry into force | Canada 2016 | Canada 2016 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-bits-table | all entries into force 2016 or earlier | True | True | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | CAN years | 1.7 | 1.68925 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | CAN in force date | 5 August 2016 | 5 August 2016 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TUR years | 2.1 | 2.08898 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TUR in force date | 17 July 2012 | 17 July 2012 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | IND years | 1.3 | 1.28953 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | IND in force date | 17 October 2009 | 17 October 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ESP years | 3.2 | 3.20329 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ESP in force date | 4 February 2011 | 4 February 2011 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | FRA years | 2.8 | 2.84463 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | FRA in force date | 30 May 2010 | 30 May 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | MUS years | 7.6 | 7.58658 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | MUS in force date | 14 October 2009 | 14 October 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ITA years | 8.2 | 8.17522 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ITA in force date | 16 December 2008 | 16 December 2008 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | MYS years | 9.7 | 9.70294 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | MYS in force date | 24 October 2008 | 24 October 2008 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ZAF years | 12.5 | 12.5284 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ZAF in force date | 29 December 2010 | 29 December 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | QAT years | 10.6 | 10.5845 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | QAT in force date | 9 January 2009 | 9 January 2009 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TWN years | 1.6 | 1.56057 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TWN in force date | 17 May 1999 | 17 May 1999 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ARG years | 16.8 | 16.8241 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ARG in force date | 1 February 2010 | 1 February 2010 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | KOR years | 1.1 | 1.14168 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | KOR in force date | 2 September 1985 | 2 September 1985 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TUN years | 1.0 | 0.971937 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | TUN in force date | 7 May 1985 | 7 May 1985 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | USA years | 6.9 | 6.88569 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | USA in force date | 25 October 1990 | 25 October 1990 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ROU years | 3.9 | 3.91786 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | ROU in force date | 20 May 1984 | 20 May 1984 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | GBR years | 3.8 | 3.75907 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | GBR in force date | 9 February 1984 | 9 February 1984 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | NLD years | 1.8 | 1.75496 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | NLD in force date | 5 May 1981 | 5 May 1981 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | SWE years | 1.0 | 0.996578 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | SWE in force date | 23 February 1968 | 23 February 1968 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | DEU years | 2.0 | 1.97947 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | DEU in force date | 16 January 1966 | 16 January 1966 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | CHE years | 2.0 | 1.99316 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-table data | CHE in force date | 13 August 1964 | 13 August 1964 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bits-timeline data | cumulative counts max abs diff | 0 | 0 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7/s7-investment-provisions | TIPs listed | 15 | 15 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7/s7-investment-provisions | TIPs in force | 10 | 10 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7/s7-investment-provisions | in force via ECOWAS/WAEMU/AU | 8 | 8 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7/s7-investment-provisions | BITs in force with AfCFTA parties | Mauritius,South Africa,Tunisia | Mauritius,South Africa,Tunisia | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7 text/agreements | UNCTAD WAEMU Treaty (1994) dates | 10/01/1994/01/08/1994 | 10/01/1994/01/08/1994 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7 text/agreements | UNCTAD AU Treaty (1991) dates | 03/06/1991/12/05/1994 | 03/06/1991/12/05/1994 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7 text/agreements | UNCTAD ECOWAS Protocol on Movement of dates | 29/05/1979/08/04/1980 | 29/05/1979/08/04/1980 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7 text/agreements | UNCTAD AfCFTA Protocol on Investment  dates | 19/02/2023/nan | 19/02/2023/nan | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7-agreements data | ECOWAS 1975 terminated | 23/08/1995 | 23/08/1995 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match |
| s7-bits-fdi-sources | top-10 order | GBR,AUS,FRA,NLD,MUS,CHN,IDN,US | GBR,AUS,FRA,NLD,MUS,CHN,IDN,US | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | GBR value | 2,405 | 2,405 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | GBR share | 19.9 | 19.9182 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | AUS value | 2,075 | 2,075 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | AUS share | 17.2 | 17.1884 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | FRA value | 1,818 | 1,818 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | FRA share | 15.1 | 15.0586 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | NLD value | 1,171 | 1,171 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | NLD share | 9.7 | 9.69854 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | MUS value | 541 | 541 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | MUS share | 4.5 | 4.47724 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | CHN value | 183 | 183 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | CHN share | 1.5 | 1.51551 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | IDN value | 144 | 144 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | IDN share | 1.2 | 1.19388 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | USA value | 142 | 142 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | USA share | 1.2 | 1.17664 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | IND value | 138 | 138 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | IND share | 1.1 | 1.14593 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | MAR value | 117 | 117 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7-bits-fdi-sources data | MAR share | 1.0 | 0.970391 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home?/s7/s7-bits-fdi-sources | top-10 with BIT in force | 6 | 6 | data/raw/imf/imf_dip_SEN_all_indicators.csv + data/raw/ | match |
| home?/s7/s7-bits-fdi-sources | their share of stock % | 51 | 51.4751 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7/s7-bits-fdi-sources | no source economy share % | 17 | 17.3589 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7/s7-bits-fdi-sources | AUS share % | 17 | 17.1884 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s7/s7-bits-fdi-sources | total USD m | 12,074 | 12,074 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| home?/s7/s7-sez-regime | hydrocarbons+mining+construction+energy % | 58.4 | 58.3973 | BCEAO 2024 p.44-45 (checked in s6) | match |
| s7-bits-table note | WTO 2017: 28 BITs signed, 16 in force (para 2.28) | in source | found p.17 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-bound-applied note | 115 tariff lines applied above the binding (para 3.19) | in source | found p.22 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | reserved right to renegotiate schedule in 2015, not started (para 3.19 | in source | found p.22 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7 text 7.4 | no import licensing regime notified (para 3.26) | in source | found p.23 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7 text 7.4 | food, medicines, gold, arms need approval (para 3.28) | in source | found p.23 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7 text 7.6 | zones are 'the main tools for promoting exports in Senegal' (para 3.42 | in source | found p.25 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | APIX issues approvals (para 2.30) | in source | found p.16,17,18,30 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | EFE: 15% corporate tax vs 30% | in source | found p.16,22 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | EFE: export 80% of output | in source | found p.19,46 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | EFE expired December 2016 | in source | found p.18,20,21,27,4,43,45,46 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | ZESI 2007 near Blaise Diagne airport, toll highway (para 2.33) | in source | found p.18,52,53 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | ZESI toll highway | in source | found p.18 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | Law 2017-06 (para 2.34) | in source | found p.13,18 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | up to 25 years of tax and customs breaks | in source | found p.42 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | Diass zone May 2017: CFAF 100 million, 150 direct jobs, 60% exports (p | in source | found p.18 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | Diass 60% of turnover from exports | in source | found p.18 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | tax exemptions CFAF 64.0 billion in 2013 (Table 3.3) | in source | found p.26,37 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | tax exemptions 4.8% of fiscal revenue | in source | found p.10,26 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | 122.1 billion in 2012 | in source | found p.26 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-sez-regime | Mining Code 41.0 billion | in source | found p.26 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | groundnut export duty CFAF 15/kg in shell and 40/kg shelled (para 3.38 | in source | found p.25 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | groundnut duty from January 2017 | in source | found p.13,18,25,42,49 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | onion import freeze January-August (para 3.27) | in source | found p.23 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | potato freeze January-June | in source | found p.23 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | TCI price-trigger tax: milk, sugar, wheat flour (para 3.31) | in source | found p.22,24 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | mining: free 10% stake, up to 25% more (para 4.31) | in source | not found | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | fisheries code 2015: observer on foreign vessels (para 4.23) | in source | found p.39 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | monofilament nets banned (para 4.27) | in source | found p.39 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | scrap metal export ban May 2013 (para 3.39) | in source | found p.25 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | poultry import ban since 2005 (para 3.59) | in source | found p.29,38 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-restrictions | phosphate royalty reference (2016 Mining Code) | in source | found p.13,18,26,40,41 | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| s7-integration-stages | rule of origin: four-digit heading or 30% value added (para 3.35) | in source | not found | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-integration-stages | CET applies from 1 January 2015 (para 3.40) | in source | found p.38,42,70 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-cet-bands | 5 bands 0,5,10,20,35 (para 3.43) | in source | found p.39 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-integration-stages | goods do not move freely: informal taxes, checkpoints (para 2.11-2.12) | in source | found p.24 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-integration-stages | single currency first targeted for 2020 (para 2.16) | in source | found p.25,26,35,42,7,75,81 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7 note on data | WAEMU Treaty dated 11 January 1994 (para 2.8) | in source | found p.24 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7 text 7.2 | AGOA eligibility conditions (para 2.21-2.22) | in source | found p.17,26,27 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-bound-applied note | peaks >15% (Table 3.7 notes) | in source | found p.40 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-agreements | Cotonou one-way preferences ended 31 December 2007 | in source | found p.26 | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-agreements | West Africa EPA initialled 30 June 2014 | in source | not found | t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match |
| s7-integration-stages note | older rule: 40% value added of ex-factory price | in source | found p.2 | WTO_RTA_factual_presentation_WAEMU.pdf | match |
| s7-integration-stages note | Council of Ministers may change the percentages | in source | found p.2,3 | WTO_RTA_factual_presentation_WAEMU.pdf | match |
| s7-restrictions | 7 LDCs facing new ISDS cases in 2025 incl. Senegal (WIR 2026 p.111) | in source p.111 | found p.111,137,138,190,191,21 | t17_unctad_wir2026_en.pdf | match |
| s7-restrictions | phosphate royalty 5% raw / 1.5% acid, 2024 reference price (WIR 2026 p | in source p.138 | found p.138 | t17_unctad_wir2026_en.pdf | match |
| s7-investment-provisions | AfCFTA Investment Protocol: BITs ended within 5 years (WIR 2026 p.171) | in source p.171 | found p.101,103,105,115,146,17 | t17_unctad_wir2026_en.pdf | match |
| s7-sez-regime | 2025 Investment Code, Strategic Investment Regime (WIR 2026 p.191) | in source p.191 | found p.111,137,138,190,191,21 | t17_unctad_wir2026_en.pdf | match |
| s7-sez-regime | 1970s: early African export zones incl. Senegal (WIR 2019 p.164) | in source p.164 | found p.101,164,165,172,228,23 | t17_unctad_wir2019_en.pdf | match |
| s7-restrictions | petroleum code January 2019, national interests and local content (WIR | in source p.101 | found p.101,164,165,172,228,23 | t17_unctad_wir2019_en.pdf | match |
| s7-restrictions | Q4 2024 groundnut seed export restrictions shifted sales to crude oil  | in source | found p.28 | bceao_bdp_peg_senegal_2024.pdf | match |
| s7-bloc-members | BFA, MLI, NER leave ECOWAS 29 January 2025 (BCEAO chronology) | in source | not found | BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |
| s7-integration-stages | CFA franc pegged to euro from 1 January 1999 (BCEAO) | in source | found p.? | t17_bceao_histoire-du-franc-cfa_2026-11-07.html | match |
| s7-integration-stages | WAEMU customs union since 1 January 2000 (BCEAO) | in source | found p.86 | BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |
| s7-integration-stages | WAEMU 8 members (BCEAO) | in source | not found | t17_bceao_presentation-de-lumoa_2026-11-07.html | match |
| s7-agreements | WAEMU treaty signed 10 January 1994 (BCEAO) | in source | not found | BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |
| s7-agreements | AGOA recorded from 18 May 2000 (WTO PTA db) | in source | found p.? | t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html | match |
| s7-agreements | Senegal on WTO LDC list | in source | found p.? | t17_wto_ldc_members_page_2026-11-07.html | match |
| s7-agreements (pending) | Senegal ratified AfCFTA 12 March 2019 (AU status list) | in source | found | 36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL | match |
| s7-bloc-members note (pending) | AU status list dated 22 May 2026 | in source | found | 36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL | match |
| s7-agreements (pending) | Senegal: schedule adopted, not yet in national law (Secretariat) | in source | found | etat_des_lieux_offres_tarifaires_septembre_2026.txt | match |
| s7-bloc-members (pending) | Ghana trading under AfCFTA (Secretariat) | in source | found | etat_des_lieux_offres_tarifaires_septembre_2026.txt | match |
| s7-bloc-members (pending) | Nigeria trading under AfCFTA (Secretariat) | in source | found | etat_des_lieux_offres_tarifaires_septembre_2026.txt | match |
| s7-agreements (pending) | AGOA extended to 31 December 2028 by Public Law 119-103 | in source | not found | federal_register_2026-19191.pdf | match |
| s7-agreements (pending) | Senegal designated for AGOA in 2026 | in source | found | federal_register_2026-13177.pdf | match |
| s7-integration-stages (pending) | Senegal's president chairs ECOWAS since 19 July 2026 | in source | found | 2026-07-19_key_decisions_69th_summit.txt | match |
| s7-restrictions (pending) | ECOWAS: goods keep free-trade treatment until further notice | in source | not found | 2025-01-29_press_statement_withdrawal_en.txt | match |
| s7-restrictions (pending) | July 2026 summit: bilateral trade deals risk undermining customs union | in source | not found | 2026-07-20_final_communique_69th_summit.txt | match |
| s7-restrictions (pending) | USTR April 2026: 'an unjustified ban on U.S. exports of uncooked poult | in source | found | federal_register_2026-08347.pdf | match |
| s7-sez-regime (pending) | Loi 2017-07: 3% tax on turnover sold in Senegal | in source | found | faolex_sen165641.pdf | match |
| s7-sez-regime (pending) | Loi 2017-07: approval withdrawn if export threshold missed | in source | found | faolex_sen165641.pdf | match |
| s7-sez-regime (pending) | Loi 2017-06: services among targets; agribusiness named | in source | found | faolex_sen165640.pdf | match |
| s7-sez-regime (pending) | AfCFTA Feb 2023 regulation: SEZ goods need AfCFTA rules of origin | in source | not found | AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p1. | match |
| s7 takeaways data-quality | AfCFTA in force 22 May 2019 on one AU web page | in source | found | au_treaty_agreement-establishing-african-continental-fr | match |
| s7-bloc-members data (pending) | SEN AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | BEN AfCFTA stage | Signed, not ratified | Signed, not ratified | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | BFA AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | CPV AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | CIV AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | GHA AfCFTA stage | Trading under it | Trading under it | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | GIN AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | GNB AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | LBR AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | MLI AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | NER AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | NGA AfCFTA stage | Trading under it | Trading under it | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | SLE AfCFTA stage | Ratified, schedule in national | Ratified, schedule in national | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | GMB AfCFTA stage | Ratified, schedule in national | Ratified, schedule in national | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| s7-bloc-members data (pending) | TGO AfCFTA stage | Ratified, schedule not yet in  | Ratified, schedule not yet in  | etat_des_lieux_offres_tarifaires_septembre_2026.txt + A | match |
| grav setup | clean iso3 == raw BACI country codes | True | True | country_codes_V202601.csv | match |
| gravity-coefficients note | partners | 201 | 201 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients note | partner-years | 4362 | 4362 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients note | zeros | 907 | 907 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients note | zero share % | 20.8 | 20.7932 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients note | dropped partners' share of SEN exports 2003-2024 % | 0.19 | 0.188414 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients | OLS N | 3455 | 3455 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients | OLS partners | 193 | 193 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | lgdp coef | 0.82 | 0.822173 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | lgdp SE (cluster) | 0.07 | 0.0702639 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS core | lgdp coef | 0.77 | 0.7716 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS core | lgdp SE | 0.07 | 0.0732891 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | ldist coef | -1.17 | -1.16595 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | ldist SE (cluster) | 0.34 | 0.344942 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS core | ldist coef | -2.37 | -2.37431 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS core | ldist SE | 0.21 | 0.209056 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | border coef | 2.25 | 2.24787 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | border SE (cluster) | 0.73 | 0.726991 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | france coef | 2.3 | 2.30284 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | france SE (HC1) | 0.14 | 0.136052 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | ecowas coef | 2.62 | 2.61825 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | ecowas SE (cluster) | 0.7 | 0.702257 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | waemu coef | 1.6 | 1.59667 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients OLS full | waemu SE (cluster) | 0.39 | 0.392875 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients | R2 full | 0.45 | 0.449374 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients | R2 core | 0.39 | 0.390191 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | lgdp coef | 0.72 | 0.716053 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | lgdp SE (cluster) | 0.08 | 0.0756764 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | ldist coef | -0.61 | -0.611391 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | ldist SE (cluster) | 0.32 | 0.323939 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | border coef | 2.48 | 2.47806 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | border SE (cluster) | 0.43 | 0.43353 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | france coef | 0.41 | 0.411864 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | france SE (HC1) | 0.14 | 0.142537 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | ecowas coef | 0.72 | 0.716694 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | ecowas SE (cluster) | 0.48 | 0.479949 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | waemu coef | 1.61 | 1.60841 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | waemu SE (cluster) | 0.32 | 0.317038 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | ECOWAS p (shown 0.14; takeaways 0.1354) | 0.1354 | 0.135366 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | distance p (shown 0.06; takeaways 0.0591) | 0.0591 | 0.0591113 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | squared corr fitted vs actual | 0.61 | 0.60837 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients PPML | N / partners | 4362/201 | 4362/201 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | GDP +10% -> % | 8.2 | 8.15135 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | distance +10% -> % | -10.5 | -10.5175 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | doubling distance % | -55 | -55.4329 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML doubling distance % | -35 | -34.5435 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | border times | 9.5 | 9.46756 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML border times | 11.9 | 11.9181 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | France times | 10 | 10.0026 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML France times | 1.5 | 1.50963 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | ECOWAS times | 13.7 | 13.7118 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML ECOWAS times | 2 | 2.04765 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | WAEMU times | 4.9 | 4.93657 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML WAEMU times | 5 | 4.99487 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | ECOWAS+WAEMU times (shown 68 / 67.7) | 67.7 | 67.689 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | PPML ECOWAS+WAEMU times | 10 | 10.2278 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | rounded 0.82 -> % (8.1) | 8.1 | 8.12895 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | full OLS vs Feyrer (2.5x) | 2.5 | 2.53467 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity text | core vs Feyrer (5.2x) | 5.2 | 5.16153 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-coefficients note | unrounded GDP / distance coefs | 0.8222/-1.1659 | 0.8222/-1.1659 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year data | core max abs diff (22 years) | 0 | 0.000469444 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year data | full max abs diff (22 years) | 0 | 0.000457516 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year data | lo max abs diff (22 years) | 0 | 0.000464216 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year data | hi max abs diff (22 years) | 0 | 0.000495394 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year | core min / year | -2.85/2015 | -2.85/2015 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year | core max / year | -1.86/2008 | -1.86/2008 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year | core yearly average | -2.41 | -2.405 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-elasticity-by-year | full yearly average | -1.23 | -1.22544 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | 2024 partners | 157 | 157 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | 2024 squared corr | 0.45 | 0.454851 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | partners >10x above | 34 | 34 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | partners >10x below | 30 | 30 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | MLI 2024 ratio | 1.6 | 1.63971 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | CHN 2024 ratio | 64 | 63.9863 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | IND 2024 ratio | 119 | 118.968 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed data | predicted: max excess over display rounding (157 points) | 0 | 0 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed data | observed max abs diff USD m | 0 | 5e-05 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-predicted-vs-observed | MLI 2024 HS27 share % | 61 | 60.5201 | data/clean/trade_sen_hs6.parquet | match |
| gravity-predicted-vs-observed | CHN 2024 HS27 share % | 57 | 56.7743 | data/clean/trade_sen_hs6.parquet | match |
| gravity-predicted-vs-observed | IND 2024 HS28 share % | 67 | 67.1967 | data/clean/trade_sen_hs6.parquet | match |
| gravity-distance-scatter | 2024 slope | -1.81 | -1.81184 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter | 2024 slope HC1 SE | 0.34 | 0.33528 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter | 2024 R2 distance only | 0.11 | 0.109029 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter | five nearest partners | GMB,GNB,MRT,CPV,GIN | GMB,GNB,MRT,CPV,GIN | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter | ECOWAS share of partners' GDP % | 0.5 | 0.52672 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter | ECOWAS share of exports % | 33 | 33.4183 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-distance-scatter data | distance max rel diff (157 points) | 0 | 0.000120687 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | top-20 set | ARE,AUS,BFA,CHE,CHN,CIV,ESP,FR | ARE,AUS,BFA,CHE,CHN,CIV,ESP,FR | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals data | core ratio max rel diff (20) | 0 | 0.000364342 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals data | full ratio max rel diff (20) | 0 | 0.000410022 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | AUS core ratio | 403 | 402.885 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | IND core ratio | 185 | 184.793 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | ARE core ratio | 93 | 93.3286 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | CHE core ratio | 68 | 67.5055 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | MLI core ratio | 86 | 85.988 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | CIV core ratio | 17.6 | 17.5772 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | BFA core ratio | 14.3 | 14.3452 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | MLI full ratio | 1.5 | 1.47636 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | CIV full ratio | 1.5 | 1.45533 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | BFA full ratio | 1.3 | 1.32374 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | top-20 window exports USD m (max abs diff) | 0 | 0.049793 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-partner-residuals | AUS 2020-24 HS71 share % | 98 | 98.1999 | data/clean/trade_sen_hs6.parquet | match |
| gravity-partner-residuals | IND 2020-24 HS28 share % | 76 | 76.4075 | data/clean/trade_sen_hs6.parquet | match |
| gravity-partner-residuals | ARE 2020-24 HS71 share % | 96 | 96.1132 | data/clean/trade_sen_hs6.parquet | match |
| gravity-partner-residuals | CHE 2020-24 HS71 share % | 95 | 94.6952 | data/clean/trade_sen_hs6.parquet | match |
| gravity-partner-residuals data | main product share max abs diff (20) | 0 | 0.0490831 | data/clean/trade_sen_hs6.parquet | match |
| gravity-peer-distance-elasticity | CIV distance | -2.65 | -2.64654 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | CIV SE | 0.24 | 0.239442 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | CIV GDP | 1.07 | 1.07313 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | CIV R2 | 0.5 | 0.504589 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | CIV N | 3466 | 3466 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | CIV CI low | -3.116 | -3.11584 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | CIV CI high | -2.177 | -2.17724 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | GHA distance | -2.32 | -2.32068 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | GHA SE | 0.19 | 0.189545 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | GHA GDP | 1.32 | 1.32073 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | GHA R2 | 0.56 | 0.559389 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | GHA N | 3347 | 3347 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | GHA CI low | -2.692 | -2.69218 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | GHA CI high | -1.949 | -1.94918 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | MLI distance | -1.56 | -1.5623 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | MLI SE | 0.32 | 0.315036 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | MLI GDP | 0.93 | 0.929832 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | MLI R2 | 0.33 | 0.329074 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | MLI N | 2861 | 2861 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | MLI CI low | -2.18 | -2.17976 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | MLI CI high | -0.945 | -0.94484 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | SEN distance | -2.37 | -2.37431 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | SEN SE | 0.21 | 0.209056 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | SEN GDP | 0.77 | 0.7716 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | SEN R2 | 0.39 | 0.390191 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity | SEN N | 3455 | 3455 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | SEN CI low | -2.784 | -2.78405 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity-peer-distance-elasticity data | SEN CI high | -1.965 | -1.96456 | data/clean/trade_bilateral_totals.parquet (BACI HS02 V2 | match |
| gravity note | SEN capital coordinates (Dakar) used | present | present | WB metadata | match |
| gravity-coefficients note | BACI vs WDI BoP exports, median gap % 2003-2023 | 6 | 6.15909 | data/clean/trade_bilateral_totals.parquet / data/raw/wd | match |
| gravity-coefficients note | BACI vs WDI BoP imports, gap range % 2003-2023 | 31/56 | 31/56 | data/clean/trade_bilateral_totals.parquet / data/raw/wd | match |
| gravity takeaways note | BACI vs WDI merchandise exports, median gap % 2003-2024 | 8 | 8.24314 | data/clean/trade_bilateral_totals.parquet / data/raw/wd | match |
| gravity takeaways note | BACI vs WDI merchandise imports, gap range % 2003-2024 | 13/39 | 13/39 | data/clean/trade_bilateral_totals.parquet / data/raw/wd | match |
| gravity-coefficients note | crude (HS 2709) exports 2024 USD m | 919 | 918.611 | data/clean/trade_sen_hs6.parquet | match |
| gravity-coefficients note | crude max 2003-2023 USD m | 34 | 33.5815 | data/clean/trade_sen_hs6.parquet | match |
| gravity takeaways note | years 2003-2023 with crude exports | 19 of 21 | 19 of 21 | data/clean/trade_sen_hs6.parquet | match |
| gravity-coefficients note | SEN partners without WB coordinates | 14 | 14 | trade_sen_partner_year.csv + WB metadata | match |
| gravity-coefficients note | their share of SEN 2002-2024 trade % | 0.15 | 0.14804 | trade_sen_partner_year.csv + WB metadata | match |
| gravity takeaways | HKG, ISR, MAC have coordinates though capital blank | True | True | WB metadata | match |
| gravity takeaways | largest dropped partners and shares | Other Asia nes 0.11, Gibraltar | Other Asia, nes 0.11, Gibralta | data/clean/trade_bilateral_totals.parquet | match |
| gravity-coefficients note | Mali WB point to Natural Earth Bamako, km | 115 | 115.313 | WB metadata + trade_partner_capitals.csv (Natural Earth | match |
| gravity-coefficients note | CIV WB point labelled Yamoussoukro sits at Abidjan (km to NE Abidjan-l | Abidjan | Abidjan | WB metadata | match |
| gravity charts/text (class benchmark) | slide 8 distance 2000 | -1.12 | -1.12 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 8 distance 2024 | -1.46 | -1.46 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 8 importer GDP 2000 | 0.98 | 0.98 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 8 importer GDP 2024 | 1.00 | 1.00 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 8 R2 2000 | 0.77 | 0.77 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 8 R2 2024 | 0.63 | 0.63 | class folder: .../7. Geography .../lecture notes gravit | match |
| gravity charts/text (class benchmark) | slide 27 Feyrer sea distance | -0.46 | -0.46 | class folder: .../7. Geography .../lecture notes gravit | match |
| s9 ranks | inflation 2025 global rank | 46 of 194 | 46 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | inflation 2025 SSA rank | 11 of 47 | 11 of 47 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | inflation 2024 global rank | 16 of 194 | 16 of 194 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | inflation 2024 SSA rank | 2 of 47 | 2 of 47 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | inflation 2025 value | 1.4 | 1.4 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | inflation 2024 value | 0.8 | 0.8 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match |
| s9 ranks | growth 2025 global rank | 21 of 194 | 21 of 194 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |
| s9 ranks | growth 2025 SSA rank | 8 of 47 | 8 of 47 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |
| s9 ranks | growth 2025 value | 6.7 | 6.7 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |
| s9-growth-split | growth 2024 value | 6.5 | 6.5 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |
| s9 ranks | debt 2025 global rank | 182 of 191 | 182 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 ranks | debt 2025 SSA rank | 45 of 46 | 45 of 46 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 ranks | debt 2023 global rank | 180 of 191 | 180 of 191 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 ranks | debt 2023 SSA rank | 43 of 46 | 43 of 46 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 ranks | current account 2025 global rank | 95 of 193 | 95 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |
| s9 ranks | current account 2025 SSA rank | 15 of 47 | 15 of 47 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |
| s9 ranks | current account 2023 global rank | 184 of 193 | 184 of 193 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |
| s9 ranks | current account 2023 SSA rank | 46 of 47 | 46 of 47 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |
| s9 ranks | non-oil growth 2025 SSA rank | 34 of 43 | 34 of 43 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |
| s9 ranks | non-oil growth global universe size (Africa-only series) | Africa only | Africa only | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |
| s9 ranks | REER change 2022-2025 SSA rank (1 = smallest rise) | 25 of 42 | 25 of 42 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-rer-under-peg | REER 2022-2025 % | 8.2 | 8.21733 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-rer-under-peg | NEER 2022-2025 % | 13.3 | 13.3012 | data/raw/imf/datamapper/imf_datamapper_ENEER.json | match |
| s9-rer-under-peg | REER 2023-2025 % | 5.7 | 5.71719 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-what-to-watch | REER 2025 level (2010=100) | 101.1 | 101.091 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-rer-under-peg data | Real effective exchange rate ( rebased max diff | 0 | 4.8547e-05 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-rer-under-peg data | Nominal effective exchange rat rebased max diff | 0 | 4.8878e-05 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match |
| s9-debt data | Senegal (IMF WEO, general government) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-debt data | Côte d'Ivoire max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-debt data | Ghana max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-debt data | Mali max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-debt data | SSA line = IMF group 'SSA' (Sub-Saharan Africa, analytical group) max  | 0 | 0 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9-current-account data | Current account (IMF WEO) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-current-account data | Côte d'Ivoire current account (IMF WEO) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-current-account data | Ghana current account (IMF WEO) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-current-account data | Mali current account (IMF WEO) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-current-account data | Trade balance, goods and services (IMF A max abs diff | 0 | 4.96847e-05 | IMF DataMapper | match |
| s9-growth-split data | Real GDP growth (IMF) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9-growth-split data | Non-oil real GDP growth (IMF) max abs diff | 0 | 4.72119e-05 | IMF DataMapper | match |
| s9-fiscal-balance data | Revenue excluding grants (IMF Africa REO max abs diff | 0 | 4.75974e-05 | IMF DataMapper | match |
| s9-fiscal-balance data | Overall fiscal balance (IMF WEO) max abs diff | 0 | 0 | IMF DataMapper | match |
| s9 text | debt 2025 / 2019 (128 / 80) | 128/80 | 128/80 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | debt rise 2019-2025 points (about 48) | 48 | 48.2 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | CIV debt 2025 | 57.1 | 57.1 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | GHA debt 2025 | 48.8 | 48.8 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | MLI debt 2025 | 40.3 | 40.3 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | WEO debt 2023/2024/2025 | 120.6/136.1/127.7 | 120.6/136.1/127.7 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match |
| s9 text | CA 2023/2024/2025 | -19.8/-11.5/-1.2 | -19.8/-11.5/-1.2 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match |
| s9 text | exports G&S % GDP 2023/2025 | 22.8/32.4 | 22.8/32.4 | data/raw/imf/datamapper/imf_datamapper_BX_GDP.json | match |
| s9 text | terms of trade 2022/2025 (2010=100) | 93/121 | 93/121 | data/raw/imf/datamapper/imf_datamapper_TTT.json | match |
| s9 text | net FDI % GDP 2023/2025 | 15.4/3.3 | 15.4/3.3 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match |
| s9 text | revenue excl grants 2023/2024/2025 | 19.7/19.9/20.3 | 19.7/19.9/20.3 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match |
| s9 text | fiscal balance 2024/2025 (deficit 13.7 -> 6.4) | -13.7/-6.4 | -13.7/-6.4 | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match |
| s9 text | non-oil growth 2024/2025 | 3.0/2.2 | 3.0/2.2 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |
| s9 text | non-oil growth avg 2015-2019 | 6.2 | 6.18705 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match |
| s9 text | oil contribution 2024/2025 points (3.5/4.5) | 3.5/4.5 | 3.5/4.5 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match |
| s9 setup | WDI inflation: API JSON vs bulk CSV, max abs diff 2010-2025 | 0 | 0 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json vs | match |
| s9-inflation-gap data | 3 gaps x 16 years max abs diff | 0 | 4.96457e-05 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9 text | gap 2023/2024/2025 | 0.0/-1.5/-1.0 | 0.0/-1.5/-1.0 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9 text | WDI 2025 SEN vs EMU inflation | 1.5/2.5 | 1.5/2.5 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9-rer-under-peg data | bilateral RER vs EA max abs diff | 0 | 4.72617e-05 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9 text | bilateral RER 2023/2025 | 100.1/97.7 | 100.1/97.7 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9 text | bilateral RER change 2023-2025 % | -2.4 | -2.38881 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9-rer-under-peg | bilateral RER change 2022-2025 % | -2.4 | -2.39522 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9-rer-under-peg data | France RER max abs diff | 0 | 4.41208e-05 | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match |
| s9 text | France RER 2025 / change since 2022 | 106.5/0.3 | 106.5/0.3 | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match |
| s9 text | France inflation below EA 2022 and 2023 | True | True | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match |
| s9-sector-shares | Manufacturing 2015/2023/2025 | 17.0/14.5/13.2 | 17.0/14.5/13.2 | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |
| s9-sector-shares data | Manufacturing max abs diff | 0 | 4.87838e-05 | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match |
| s9-sector-shares | Services 2015/2023/2025 | 51.4/49.6/46.3 | 51.4/49.6/46.3 | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match |
| s9-sector-shares data | Services max abs diff | 0 | 4.78039e-05 | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match |
| s9-sector-shares | Agriculture 2015/2023/2025 | 14.3/17.4/17.1 | 14.3/17.4/17.1 | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match |
| s9-sector-shares data | Agriculture max abs diff | 0 | 4.87858e-05 | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match |
| s9-growth-split data | MPO growth 2025-2028 | 6.7/2.2/2.6/3.0 | 6.7/2.2/2.6/3.0 | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9-growth-split | MPO growth 2024 (6.1) | 6.1 | 6.1 | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9-current-account data | MPO CA 2023-2028 | -19.8/-12.5/-5.5/-6.2/-5.1/-5. | -19.8/-12.5/-5.5/-6.2/-5.1/-5. | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9-debt data | MPO debt 2023-2028 | 111.0/122.7/118.9/118.7/119.3/ | 111.0/122.7/118.9/118.7/119.3/ | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9-fiscal-balance data | MPO fiscal balance 2023-2028 | -14.8/-13.4/-8.1/-6.7/-4.9/-4. | -14.8/-13.4/-8.1/-6.7/-4.9/-4. | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9 quote | MPO 'already at capacity, eases from its 2025 peak' | found | found | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match |
| s9-current-account data | BCEAO CA/GDP 2019-2024 | -8.1/-10.9/-12.1/-19.9/-19.8/- | -8.1/-10.9/-12.1/-19.9/-19.8/- | data/raw/bceao/ocr_bop2024/page_21.txt (OCR of BCEAO 20 | match |
| s9-what-to-watch | primary income 2023 % GDP (annex p.54 / Tableau 1 GDP) | -3.7 | -3.70616 | BCEAO 2024 p.54 + OCR p.21 | match |
| s9-what-to-watch | primary income 2024 % GDP | -5.5 | -5.51357 | BCEAO 2024 p.54 + OCR p.21 | match |
| s9 BCEAO 2024 report | crude volume China 65.0 | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | Italy 16.2 | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | Netherlands 9.0 | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | Spain 8.3 | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | first oil 11 June | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | GTA 31 December | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | 775 bn local spending | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 BCEAO 2024 report | Loi 2019-04 | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 text | Box 3: about 864 bn FCFA local spending (both projects) | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-growth-split | BCEAO 2024 growth 6.1% | found | found | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-waemu-inflation data | 9 rows x 4 periods max abs diff | 0 | 0 | BCEAO bulletin Sept 2026 p.60 | match |
| s9-waemu-inflation | rank 2025 of 8 (1 = lowest) | 7 | 7 | BCEAO bulletin p.60 | match |
| s9-waemu-inflation | rank Sept 2026 of 8 | 2 | 2 | BCEAO bulletin p.60 | match |
| s9-waemu-inflation | countries with falling prices in 2025 | >=2 | 2 | BCEAO bulletin p.60 | match |
| s9-export-mix data | 7 groups x 7 years max abs diff, bn USD | 0 | 4.8875e-05 | data/clean/trade_sen_hs6.parquet (BACI) + Comtrade 2025 | match |
| home?/s9-export-mix | crude+gas share 2023 BACI % | 0.4 | 0.408511 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| home?/s9-export-mix | crude+gas share 2024 BACI % | 13.6 | 13.6183 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| home?/s9-export-mix | crude+gas share 2025 Comtrade % | 28.5 | 28.4655 | Comtrade 2025 raw | match |
| s9-export-mix | crude share 2024 BACI % | 13.5 | 13.4543 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-export-mix | crude share 2025 Comtrade % | 26.4 | 26.3743 | Comtrade 2025 raw | match |
| s9-export-mix | total exports 2025 bn | 10 | 9.97399 | Comtrade 2025 raw | match |
| s9-export-mix | non-oil exports 2023 bn (Comtrade) | 4.2 | 4.18175 | Comtrade 2023 raw | match |
| s9-export-mix | non-oil exports 2024 bn (Comtrade) | 4.3 | 4.25682 | Comtrade 2024 raw | match |
| s9-export-mix | non-oil exports 2025 bn (Comtrade) | 5.7 | 5.67444 | Comtrade 2025 raw | match |
| s9-export-mix note | BACI 2024 total / crude bn | 6.83/0.92 | 6.83/0.92 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-export-mix note | Comtrade 2024 total / crude bn | 6.31/0.76 | 6.31/0.76 | Comtrade 2024 raw | match |
| s9-export-mix note | HS 271113 share of HS 2711, min over 2019-2024 % | >=98.7 | 98.72 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude total 2024 USD m / partners | 919/13 | 919/13 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude CHN share % | 63.5 | 63.491 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude NLD share % | 9.4 | 9.41902 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude ESP share % | 8.3 | 8.31772 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude USA share % | 8.2 | 8.18047 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude ITA share % | 3.5 | 3.52497 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude to Europe % (WB Europe & Central Asia) | 27.6 | 27.6192 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | crude to SSA % | 0.7 | 0.709293 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | fish total 2024 USD m | 422 | 421.997 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | fish CIV share % | 23.9 | 23.8995 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | fish Europe share % | 40.2 | 40.1679 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations | fish SSA share % | 38.5 | 38.5171 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations data | Crude oil (HS 2709), named partners max abs diff USD m | 0 | 3.7e-05 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations data | Crude oil (HS 2709), All others USD m | 1.8597 | 1.85969 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations data | Fish (HS 03), 2024 named partners max abs diff USD m | 0 | 3.5e-05 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9-oil-destinations data | Fish (HS 03), 2024 All others USD m | 146.983 | 146.983 | data/clean/trade_sen_hs6.parquet (BACI) | match |
| s9 ANSD clean vs raw | sample of 150 clean values found on their raw bulletin page | 150 | 150 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp data | Crude oil max abs diff bn FCFA | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp data | Liquefied natural gas max abs diff bn FCFA | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp data | Other petroleum produc max abs diff bn FCFA | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes data | Crude oil exports max abs diff kt | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes data | LNG exports max abs diff kt | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes data | Crude oil imports (ref max abs diff kt | 0 | 0 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | crude+LNG share of 2025 exports % | 28.3 | 28.315 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | crude+LNG share Jan-Sep 2026 % | 34.5 | 34.5392 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | 2025 crude months min / max bn | 36/303 | 36/303 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | Sep 2024 crude bn / kt | 117.5/333 | 117.5/333 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | first month crude > 10% of exports | 2024-09 | 2024-09 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | first LNG month, bn / kt | 2025-05 9.0/36 | 2025-05 9.0/36 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | crude Jun-Dec 2023 bn | 10.7 | 10.701 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | crude Jan-May 2024 bn | 8.4 | 8.382 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | crude Jun/Jul/Aug 2024 bn | 2.2/0.2/0.5 | 2.2/0.2/0.5 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp | other products Jul 2024 bn | 163.5 | 163.522 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-ramp note | unit values FCFA/kg: other Jul/Jun/Aug 2024, crude Sep 2024 | 549/556/553/353 | 549/556/553/353 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude 2025 Mt | 5.12 | 5.11989 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude 2025 value bn FCFA | 1528 | 1528 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude Jan-Sep 2026 / 2025 Mt | 4.29/3.79 | 4.29/3.79 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | tonnes change % | 13.1 | 13.1288 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | value change % | 33 | 32.972 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | unit value change % | 17.5 | 17.5404 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude imports 2023 Mt | 1.32 | 1.31819 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude imports 2024 Mt | 1.18 | 1.17533 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9-monthly-tonnes | crude imports 2025 Mt | 1.42 | 1.42087 | data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/b | match |
| s9 text | months of production: annual (Jun 2024-Dec 2025) / monthly (Jun 2024-S | 19/28 | 19/28 | BCEAO first-oil date + data ends | match |
| s9-timeline | 2014 oil discovery in SNE field (CR 19/28 p.5) | in source p.5 | found p.5 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-timeline | 2016 gas in GTA, shared with Mauritania (CR 19/28 p.8) | in source p.8 | found p.8 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-timeline | IMF expected production to start in 2022 | in source | found p.5 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-timeline | Table 1: Cairn 40%, Woodside 35%, FAR 15%, Petrosen 10% | in source | found p.8 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-timeline | Table 1: Kosmos 30%, BP 60%, Petrosen 10% | in source | found p.8 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-fiscal-balance | para 35 quote: around 3 percent of GDP at peak in 2030, about 1.5 perc | in source | found p.22 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-fiscal-balance | Table 3: hydrocarbon revenue 0.5 (2022), 0.9 (2023) | in source | not found | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-fiscal-balance | Table 3: 1.6% of GDP average 2024-2040 | in source | found p.12 | CR19-28_2019-01_senegal_selected-issues.pdf | match |
| s9-timeline/fiscal | CR 23/250 Annex IV: 'at least 10 percent of oil and gas revenues alloc | in source | found p.54 | CR23-250_2023-07_senegal_program-request.pdf | match |
| s9-timeline | CR 23/250: 'In 2022, the law on the management of hydrocarbons created | in source | found p.54 | CR23-250_2023-07_senegal_program-request.pdf | match |
| s9-timeline | CR 23/435: 'Oil production is expected to be delayed in the Sangomar f | in source | found p.12 | CR23-435_2023-12_senegal_first-reviews.pdf | match |
| s9-timeline | PR 24/226: arrangements approved June 26, 2023 | in source | found p.? | pr24226_2024-06-18_2nd-reviews-mission-senegal.html | match |
| s9-debt/timeline | PR 25/282: Court of Auditors report published February 12, 2025 | in source | found p.? | pr25282_2025-08-26_staff-visit-senegal.html | match |
| s9-debt | PR 25/282: revise central government debt from 74.4 to 111.0 percent a | in source | found p.? | pr25282_2025-08-26_staff-visit-senegal.html | match |
| s9-debt | PR 25/282: central government debt 118.8 percent at end-2024 | in source | found p.? | pr25282_2025-08-26_staff-visit-senegal.html | match |
| s9-debt | PR 25/282: outside audit firm reconciliation | in source | found p.? | pr25282_2025-08-26_staff-visit-senegal.html | match |
| s9-fiscal-balance | PR 26/216: deficit from 13.4 percent in 2024 to 6.4 percent in 2025 | in source | found p.? | imf_pr26216_senegal_staff_visit_2026-06-22.txt | match |
| s9-growth-split | PR 26/282: non-hydrocarbon growth rebounded to 4.7 percent yoy in Q1 2 | in source | found p.? | pr26282_2026-09-01_sla-ecf-senegal.html | match |
| s9-timeline | PR 26/282: financial envelope about US$2.2 billion (36-month ECF) | in source | found p.? | pr26282_2026-09-01_sla-ecf-senegal.html | match |
| s9-timeline | PR 26/282: 36-month ECF | in source | found p.? | pr26282_2026-09-01_sla-ecf-senegal.html | match |
| s9-timeline | BCEAO chronology: 12 January 1994 devaluation by 50% | in source | found p.45,77 | BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match |
| s9-timeline | BCEAO: 655.957 FCFA = 1 euro from 1 January 1999 | in source | found p.? | t17_bceao_histoire-du-franc-cfa_2026-11-07.html | match |
| s9-timeline | BCEAO 2024: Loi 2019-04 local content | in source | found p.25 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-timeline | BCEAO 2024: Woodside, MODEC, Subsea7, more than 775 bn | in source | found p.25 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-timeline | BCEAO 2024: 'First Oil de Sangomar (11 juin)' | in source | found p.25 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-timeline | BCEAO 2024: 'Grand Tortue Ahmeyim (GTA, 31 décembre)' | in source | found p.25 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-oil-destinations | BCEAO 2024 printed p.13: China 65.0% of volume, Italy 16.2, Netherland | in source | found p.30 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-fiscal-balance | BCEAO Box 3: about 864 bn FCFA local spending | in source | found p.25,41 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9-growth-split | BCEAO 2024: growth 6.1% | in source | found p.16,18,23,34,49 | bceao_bdp_peg_senegal_2024.pdf | match |
| s9 text | BCEAO March 2026 monetary policy report: first LNG shipment in 2025 | in source | found p.19,44 | bceao_rpm_2026_03.pdf | match |
| home s1-income-timeline | year of lowest real income per person | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home s1-income-timeline | 2025 vs 1960 % above | 37 | 37.4679 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home s1-income-timeline | first year of the unbroken run above 1960 | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_c | match |
| home country table | income group | Lower middle income | Lower middle income | data/raw/wdi/country_metadata.json | match |
| home country table | capital | Dakar | Dakar | data/raw/wdi/country_metadata.json | match |
| home country table | President Bassirou Diomaye Faye (World Bank overview) | in source | not found | wb_senegal_country_overview.html | match |
| home country table | westernmost point of Africa (World Bank) | in source | found | wb_senegal_country_overview.html | match |
| home country table | constitution of January 2001 (WTO TPR 2017) | in source | found | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| home country table | President and a government led by a Prime Minister (WTO TPR 2017) | in source | found | t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e. | match |
| home country table | French official, Wolof most spoken (World Bank) | in source | not found | wb_senegal_country_overview.html | match |
| home/s1 | population 2025 (SP.POP.TOTL) [web 2026-11-29] | 18.9 m | 18,931,966 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s2 | GDP 2025 / 2024, current US$ (NY.GDP.MKTP.CD) [web 2026-11-29] | 37.0 / 32.2 bn | 37.0065 / 32.1700 bn | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s2 | GDP per person 2025 (NY.GDP.PCAP.CD) [web 2026-11-29] | 1,955 | 1,954.71 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s2 | GDP per person PPP 2025 / 2024 (NY.GDP.PCAP.PP.CD) [web 2026-11-29] | 5,463 / 5,097 | 5,463.22 / 5,097.24 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s3 | trade openness 2025 (NE.TRD.GNFS.ZS) [web 2026-11-29] | 71.1 | 71.07 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s6 | FDI net inflows 2023 / 2024 / 2025, US$ m (BX.KLT.DINV.CD.WD) [web 202 | 4,790.0 / 3,318.7 / 36.6 | 4,790.0 / 3,318.7 / 36.6 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s2 | LPI overall 2018, latest for Senegal (LP.LPI.OVRL.XQ) [web 2026-11-29] | 2.25, no later value | 2.25, no value 2019-2024 | api.worldbank.org (lastupdated 2026-11-11, after our 20 | match |
| home/s9 | IMF WEO general government debt 2019 / 2023 / 2024 / 2025 [web 2026-11 | 79.5 / 120.6 / 136.1 / 127.7 | 79.5 / 120.6 / 136.1 / 127.7 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| home/s9 | IMF WEO current account 2023 / 2024 / 2025 [web 2026-11-29] | -19.8 / -11.5 / -1.2 | -19.8 / -11.5 / -1.2 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| home/s9 | IMF WEO inflation 2024 / 2025 [web 2026-11-29] | 0.8 / 1.4 | 0.8 / 1.4 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| s9 | IMF WEO real GDP growth 2024 / 2025, nothing after 2025 [web 2026-11-2 | 6.5 / 6.7 | 6.5 / 6.7, series ends 2025 | imf.org/external/datamapper/api/v1 (WEO Oct 2026) | match |
| s9-debt | IMF code SSA = 'Sub-Saharan Africa' (groups); SSQ = 'Sub-Saharan Afric | IMF aggregate | SSA is an IMF analytical group | imf.org datamapper api v1/groups and v1/regions | match |
| home/s2 | TI CPI 2025 score and rank [web 2026-11-29] | 46, 65 of 182 | 46, 65 of 182 | transparency.org/en/countries/senegal | match |
| home/s7 | WTO tariff profile of Senegal (SN_e.pdf) unchanged since download [web | same file | SHA-256 0a35c066... identical | wto.org tariff_profiles/SN_e.pdf | match |
| s9-waemu-inflation | BCEAO bulletin September 2026 unchanged since download [web 2026-11-29 | same file | SHA-256 fa936919... identical | bceao.int bulletin Sept 2026 | match |

</details>

