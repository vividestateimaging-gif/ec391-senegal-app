# Number verification report (T5.1)

Independent number check of the EC391 Senegal Country App. Checked by the T5.1 number-verifier agent, finished 2026-11-25, on the repo's main branch. Every number was re-derived with my own code from the raw file in `data/raw/` (or, where the raw zip is not on the Mac by design, from its `data/clean/` file), not with the project's scripts. Equal after rounding counts as a match. My scripts and the row-level results are in `reviews/wave5/scratch/` (`results.csv`, scripts `c_s*.py` and `t51_*.py`). Candidate AI-CHECKS entries are in `reviews/ai-checks/T5.1.md`.

## 1. Summary

**21,858 numbers checked: 21,673 match, 185 mismatch, 0 untraceable.**

| Layer | Checked | Match | Mismatch | Untraceable |
|---|---|---|---|---|
| Charts, tables, notes, takeaways in chart files and document facts (all 142 charts) | 15,665 | 15,588 | 77 | 0 |
| Pages and takeaways (10 pages in `content/`, 9 `takeaways.md` files) | 6,102 | 5,994 | 108 | 0 |
| Headline numbers against the original public sites (2026-11-25) | 61 | 61 | 0 | 0 |
| Rule checks (G1.3 WDI GDP, G1.4 preliminary 2025 FDI) | 30 | 30 | 0 | 0 |

How the counts work:
- A rank "X of N" counts as two numbers. A table that was checked cell by cell counts its cells.
- A number shown in a chart and repeated on a page counts in both layers, because the reader sees it in both places.
- All 185 mismatches come from three root causes (M1, M2, M3 below). Each is a ranking group that does not follow the rule the site itself states. By cause: M3 69 numbers (12 in charts, 57 repeats on pages and in takeaways), M2 90 (51 and 39), M1 26 (14 and 12).
- 3,929 of the matches (BACI trade shares, RCA, partner concentration, gravity, World Bank GVC) were re-derived from `data/clean/` because the BACI zip and the two WITS GVC zips are not on the Mac. That is by design (CLAUDE.md, manifest has URL and checksum), so I count them as traced, one link short of raw.
- Live-site differences are listed separately in section 7 and are not counted.

## 2. Mismatches, most important first

### M3. Section 9 world ranks use the wrong set of economies (home page and section 9)

The s9 page says "N counts World Bank economies with a value in the IMF file, aggregates excluded" (`content/s9.md` line 114). The ranks were computed by matching IMF codes to `regions.csv` as they are. Two World Bank economies drop out because the IMF codes differ (Kosovo is UVK in the IMF file and XKX in the World Bank list, West Bank and Gaza is WBG and PSE). Taiwan (TWN), which is in `regions.csv` but is not a World Bank economy, is ranked. My code reproduces every number on the site only with that mix (`t51_s9_macro.py`). Every Sub-Saharan Africa rank is right.

| Measure (IMF WEO, Oct 2026) | Shown | Under the stated rule | Values that move it |
|---|---|---|---|
| Current account 2025 (1 = largest surplus) | 96 of 192 | **95 of 193** | Taiwan +20.0% is above Senegal's -1.2% |
| Current account 2023 | 183 of 192 | **184 of 193** | Kosovo -7.2% and West Bank and Gaza -12.5% are above -19.8% |
| Government debt 2025 (1 = lowest) | 181 of 190 | **182 of 191** | Kosovo 17.5% and West Bank and Gaza 55.9% are below 127.7% |
| Government debt 2023 | 179 of 190 | **180 of 191** | same |
| Real GDP growth 2025 (1 = fastest) | 22 of 193 | **21 of 194** | Taiwan 8.8% is above 6.7% |
| Inflation 2025 (1 = lowest) | 46 of 193 | **46 of 194** | N only |
| Inflation 2024 | 16 of 193 | **16 of 194** | N only |

Where it appears: rank fields, notes and takeaways of s9-current-account, s9-debt, s9-growth-split and s9-inflation-gap; s9-what-to-watch (debt row); `content/s9.md` lines 13, 47, 61, 71, 75 and the rank table, lines 118 to 125; `analysis/s9/takeaways.md` lines 11, 20 to 23, 44, 48, 49, 57 to 64; **`content/home.md` lines 112 (inflation 46 of 193) and 114 (debt 181 of 190)**.
Raw files: `data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json`, `_GGXWDG_NGDP.json`, `_NGDP_RPCH.json`, `_PCPIPCH.json`, `data/clean/regions.csv`.

### M2. Section 4 world group counts territories that are not World Bank economies (home page, sections 4 and 5)

The notes say the world group is "every World Bank economy" (s4-top5-rca), "the 212 World Bank economies exporting in 2024" (s4-endowments-table) and "the 175 World Bank economies with 2023 data" (s4-capital-per-worker). The numbers are reproduced only when Anguilla, Cook Islands, Montserrat and Niue (BACI) or Anguilla, Montserrat and Taiwan (Penn World Table) are kept. They are in `regions.csv` with no World Bank region. Sub-Saharan ranks are right (`c_s4.py`, `c_s4_extra.py`).

| Number | Shown | Under the stated rule |
|---|---|---|
| RCA world ranks 2024, HS 67 / 25 / 03 / 28 / 12 | 2, 9, 26, 8, 15 of 212 | **2, 8, 25, 8, 15 of 208** |
| Fuel share of goods exports 2024, world rank | 40 of 212 | **40 of 208** |
| Capital per worker 2023, world rank | 147 of 175 | **145 of 173** |
| World median capital per worker | 213,172 | **199,425** |
| Senegal's capital per worker against the world median | 0.19 | **0.20** |
| Human capital index, world rank | 135 of 145 | **134 of 144** |
| World group for the abundance ratios | 175 / 144 economies | **173 / 143** |
| Abundance ratios (48 values, 2 decimals) | e.g. Sub-Saharan Africa 4.04, Côte d'Ivoire 2.85, Ghana 2.74, Mali 5.41, Senegal 4.54 | **4.01, 2.84, 2.73, 5.38, 4.52** (30 of 48 values change; Senegal's 4.5 and 0.84 on the home page hold) |

Where it appears: s4-top5-rca, s4-endowments-table, s4-capital-per-worker, s4-abundance-ratios; **`content/home.md` lines 72 (8 of 212) and 74 (147 of 175)**; `content/s4.md` lines 7, 15, 49, 51, 53, 55; `content/s5.md` line 77 (135 of 145); `analysis/s4/takeaways.md` lines 7, 9, 10, 16, 20, 21, 23, 24.
Raw files: `data/raw/pwt/` (PWT 11.0), BACI via `data/clean/trade_sen_hs6.parquet` and `trade_world_hs2.parquet` (raw zip not on the Mac), `data/clean/regions.csv`.

### M1. Section 3 partner concentration ranks: N is 212, the stated rule gives 208

The s3-partner-hhi-exports note says ranks cover "every World Bank economy that exported in BACI that year (aggregates and non-WB codes dropped)". N = 212 and the medians are reproduced only with Anguilla, Cook Islands, Montserrat and Niue kept. Senegal's own rank positions do not change (`c_s3_baci.py`).

| Number | Shown | Under the stated rule |
|---|---|---|
| Export HHI world rank 2024 / 2013 / 2023 | 62, 21, 78 of 212 | **62, 21, 78 of 208** |
| Import HHI world rank 2024 | 19 of 212 | **19 of 208** |
| Median HHI of ranked economies 2024, exports / imports | 0.127 / 0.128 | **0.126 / 0.125** |
| s3-concentration-table peer ranks (CIV, GHA, MLI) | of 212; Ghana imports 181 | **of 208; Ghana imports 180** |

Where it appears: s3-concentration-table, s3-partner-hhi-exports, s3-partner-hhi-imports; `content/s3.md` lines 79, 81, 83; `analysis/s3/takeaways.md` lines 11, 28, 29.
Raw: BACI V202601 via `data/clean/trade_bilateral_totals.parquet` (raw zip not on the Mac), `data/clean/regions.csv`.

**Common fix for M1 to M3:** build the world group from `regions.csv` rows that have a World Bank region (`region != ''`), not just `is_aggregate == 0`, and map IMF codes UVK to XKX and WBG to PSE. Then re-run sections 3, 4 and 9 and update the text lines listed. Only the world N and a few world ranks change, so the findings themselves stand.

### Untraceable numbers: none

Every number re-derived. Gaps in the chain that do not stop re-derivation:
- The BACI raw zip and the two WITS GVC zips are not on the Mac (by design). 3,929 numbers were re-derived from `data/clean/`. A full raw re-derivation needs a re-download from the manifest URL.
- Four chart source entries point to a page that is not a manifest row: s2-doing-business and s2-index-ranks cite the World Bank's 2021 statement on discontinuing Doing Business, and s7-agreements and s7-integration-stages cite DESTA's downloads page instead of the file URLs in the manifest.
- The manifest names three builders loosely: `t18_wdi_casestudy_checks.csv` says "scratch script pull_wdi.py" (it is `analysis/s9/t18_pull_wdi.py`), `t18_imf_datamapper_checks.csv` names no script (`analysis/s9/t18_pull_imf_datamapper.py`), and the `policy_bits.csv` row of 2026-11-08 names no script (`scripts/t15_policy/clean_unctad_iia.py`).
- `data/clean/policy_national_bceao.csv` cites page 58 of the BCEAO September 2026 bulletin for Tableau 2.3.2.1. The table is on PDF page 60 (printed page 59). The values match.
- `data/clean/hs_names.csv`, read by `analysis/s3/structure.py`, is optional and absent, so fallback labels are used.
- The archived WDI file for the $2.15 poverty series still carries the World Bank API's old name, "$1.90 (2011 PPP)". The values are the $2.15 (2017 PPP) rates (PIP gives 9.93% for 2021), so this is a stale label, not a wrong number.

## 3. Numbers right, but the claim or rule around them is off

These are not counted as mismatches. Each is a one-line fix.
1. **G1.3, s9-fiscal-balance.** Revenue (IMF Africa REO), the overall balance (IMF WEO) and the World Bank MPO balance are on each source's own GDP, with no GDP-basis footnote. D2 approves the section 9 exception only for debt and current account ratios. Either extend D2 or add the s9-debt footnote. (s9-what-to-watch also divides BCEAO's primary income by BCEAO's GDP and says so in its note. Primary income is part of the current account, so D2 arguably covers it.)
2. **s3 page line 25:** "a gap of 5.3 billion or 17.3% of GDP, the widest of the period". It is the widest in dollars. As a share of GDP, 2008 (-20.2%), 2007 (-17.7%) and 2022 (-17.4%) were wider, and s3-goods-balance-peers shows it.
3. **s3 page line 101:** HS 2711 exports of 0.21 billion "appearing for the first time" in 2025. Senegal's report has 6.9 million (2023) and 11.0 million (2024), and the cited chart shows them. What is new in 2025 is LNG.
4. **s3-commodity-shift note** defines manufactures as HS 28-96 except 71 and 74-81, but the values follow `config/product_groups.csv` (HS 97 counted as manufactures, HS 47 as a commodity). Ghana 2024 would be 5.8% by the note's rule, against 6.1% shown.
5. **s6-outward-destinations takeaway:** "Partners' reports for 2024 add France, Mali and Guinea". They are the partners' top three, but Mali (5th) and Guinea (6th) are already in Senegal's own 2022 list. Only France is new.
6. **s7-investment-provisions takeaway:** "10 treaties in force ..., 7 of them through ECOWAS, WAEMU or the African Union". The count leaves out the in-force United States - WAEMU TIFA (2002), which Senegal is party to through WAEMU. Counting it gives 8.
7. **Gravity notes:** "BACI ... close to WDI (median gap plus 6%) ... imports 31% to 56% above WDI" is reproduced only with WDI's balance-of-payments goods series (BX/BM.GSR.MRCH.CD). WDI's merchandise series (TX/TM.VAL.MRCH.CD.WT) gives +8.2% and 12.9% to 38.9%. Name the series.
8. **Six s2 charts show a rank without saying what 1 means** in the rank label, note or takeaway: s2-cpi-ranks, s2-doing-business, s2-lpi-components, s2-lpi-trend, s2-wgi-radar, s2-wgi-rule-of-law. The page text says 1 = best, but the chart alone does not.
9. **G1.4 styling:** Senegal's 2025 FDI point is a separate dashed preliminary series in all five UNCTAD charts. The peers' and the Sub-Saharan aggregate's 2025 points are drawn like final years, preliminary only in the note.
10. **Small display points:** s4-fuel-share draws 9 peer points as gaps where BACI shows exports with 0.0% fuel (Guinea-Bissau 2007, 2008, 2016, 2017, 2023, 2024; Cabo Verde 2003; The Gambia 2005; Sierra Leone 2003). s6-stock-source-trend and s6-stock-by-source leave gaps or blank bars where the IMF value is 0.0. 20 of 157 distances in gravity-distance-scatter differ from mine by 0.1 km in the last digit (Earth radius or rounding). The s3-openness note says the Sub-Saharan series "starts in 2011", which is true apart from a lone 1960 value. s6-rank-exclusions' "15 of the 24 named centres fall under the population cut" holds because Anguilla and Montserrat have no WDI population and drop out anyway.

## 4. Headline numbers against the original public sites (checked 2026-11-25)

The project downloaded its data on 2026-11-07. WDI was updated on 2026-11-11, so I checked the headline values and four WDI ranks against the live data. **No revision changes a number on the site.**

| Number on the site | Shown | Original site, 2026-11-25 | Result |
|---|---|---|---|
| Population 2025 (WDI API) | 18.9 million | 18,931,966 | match |
| Population rank 2025 (live WDI, World Bank economies) | 68 of 217, 22 of 48 | 68 of 217, 22 of 48 | match |
| GDP 2025 / GDP rank 2024 (live WDI) | 37.0 billion US$; 109 of 200, 14 of 46 | 37,006,536,238; 109 of 200, 14 of 46 | match |
| GDP per person 2025, US$ and PPP; PPP rank 2024 | 1,955; 5,463; 160 of 195, 20 of 46 | 1,954.7; 5,463.2; 160 of 195, 20 of 46 | match |
| Openness 2025 and 2024; rank 2024 | 71.1%, 68.2%; 107 of 172, 18 of 42 | 71.07, 68.24; 107 of 172, 18 of 42 | match |
| Real GDP growth 2005-2025, Senegal / Sub-Saharan Africa | 4.4% / 3.5% a year | 4.44 / 3.53 (compound, from the live annual series) | match |
| Gini 2021 | 36.2 | 36.2 | match |
| Poverty 2021, $3.00 (2021 PPP) / $2.15 (2017 PPP), World Bank PIP | 17.9% / 9.9% | 17.89 / 9.93 | match |
| FDI inflows 2023 / 2024 / 2025 (WDI BoP, same as UNCTAD) | 4,790.0 / 3,318.7 / 36.6 million US$ | 4,790.0 / 3,318.7 / 36.6 | match |
| UNCTAD WIR 2026 annex table 01 | (source of FDI inflows) | live file byte-identical to the saved file | no revision |
| IMF WEO debt 2019 / 2023 / 2024 / 2025 | 80 / 120.6 / 136.1 / 127.7% | 79.5 / 120.6 / 136.1 / 127.7 | match |
| IMF WEO current account 2023 / 2024 / 2025 | -19.8 / -11.5 / -1.2% | same | match |
| IMF WEO growth 2024 / 2025; inflation 2024 / 2025 | 6.5 / 6.7; 0.8 / 1.4 | same | match |
| WTO tariff profile, Senegal (12.0%, 15.7, 11.5, 9.2, 100% bound) | as shown | live PDF byte-identical to the saved file | no revision |
| Corruption Perceptions Index 2025 | 46; 65 of 182 | 46; 65th of 182 | match |
| WGI 2025 scores (VA, PV, GE, RQ, RL, CC) | 60.7, 62.7, 57.5, 51.0, 55.5, 51.1 | 60.67, 62.69, 57.47, 50.97, 55.46, 51.07 | match |
| B-READY 2025 pillars and trade topic | 67.4, 44.0, 56.7, 55.3 | 67.42, 44.00, 56.74, 55.31 | match |
| LPI 2018 (latest for Senegal) | 2.25 | 2.25, no later year | match |
| UNDP HDI 2023 / 1990 / rank | 0.530 / 0.377 / 169 of 193 | 0.530 / 0.377 / 169 | match |
| OECD TiVA 2022, foreign content / forward share | 27.0% / 18.5% | 27 / 18.53 | match |
| BCEAO 2025 balance of payments report for Senegal | "not on its site" (2026-11-07) | still not posted. Latest is the 2024 report, posted 1 Sep 2026 | as stated |

OEC was not needed as an RCA cross-check, because every RCA value re-derived from BACI.

## 5. Ranks

- 41 chart rank fields, plus every rank in tables, notes, takeaways and pages, were re-derived. N, the region and the direction were checked for each.
- Region: World Bank Sub-Saharan Africa from `data/clean/regions.csv` read with `keep_default_na=False` (48 economies, Namibia kept). All Sub-Saharan ranks match.
- Aggregates are excluded everywhere. The faults are in the other direction: non-World Bank territories are included (M1, M2, M3), and two World Bank economies are lost through IMF codes (M3).
- 1 = best: every rank's direction matches its stated meaning (largest, richest, fastest, lowest tariff, least poor, most diversified and so on). Six s2 charts do not state it in the chart (section 3, item 8).
- Rule-based rank universes were checked as written: the FDI rank rule (D7, 24 named centres plus the 1 million population cut), TiVA "of 80 / of 8" (G1.2), the WTO tariff N of 132 with the EU counted once, WGI from the estimate, B-READY over its 100 economies, and LPI 2018 of 160.

## 6. G1.3 and G1.4

- **G1.3 (every share of GDP on WDI GDP):** holds for sections 3, 4 and 6, where I re-derived each ratio over WDI GDP, and for WDI's own ratios. Section 9 debt and current account use the approved D2 exception with footnotes. One gap: s9-fiscal-balance (section 3, item 1).
- **G1.4 (2025 FDI labelled preliminary):** holds. Senegal's 2025 point is a separate dashed series in s6-inflows-gdp, s6-inflows-usd, s6-inward-stock-gdp, s6-outflows-gdp and s6-outward-stock-gdp, each note says 2025 is preliminary, and every sentence on the pages and in the takeaways that gives 36.6 million or 0.10% says "preliminary" or "unexplained". BCEAO has still not posted a 2025 report, so the label is still needed.

## 7. Live site against the repo (not counted)

The live site (https://ec391-senegal-app.vercel.app) serves a build generated on **2026-11-21**. It lags the repo: 38 chart files, 5 pages (gravity, s2, s4, s5, s9) and `config/class_links.json` differ. Most changes are wording, but the live site still shows numbers the repo has corrected:

| Where | Live site | Repo (verified) |
|---|---|---|
| s2 page and s2-index-ranks takeaway: top quarter of Sub-Saharan Africa | 9 of 12 measures | 7 of 12 (rank / N of 0.25 or less, D10) |
| s4 page and 7 s4 chart notes: BACI 2024 world exports below WDI | 7.1% | 7.0% (7.046) |
| s5-forwardness-sectors takeaway | "9 lean downstream" | 8 downstream and 1 in the middle (0.0 rounded) |
| s9-timeline and s9 page | 16 events; "no approved source gives the operators' names or shares" | 19 events, with the IMF's 2019 owner table and BCEAO's Sangomar partners (quotes verified) |
| gravity and s9 page headings | "## X1 ...", "## X2 ..." prefixes | no prefixes |
| 4 s5 charts | peer switcher on | peer switcher off |

M1, M2 and M3 are the same on the live site and in the repo. **A redeploy is needed** once they are fixed.

## 8. Full table

8a gives one line per chart, page and takeaway file. 8b lists every check row from `reviews/wave5/scratch/results.csv`. In 8b, "n" is how many numbers a row covers, and rows that bundle a table use the split described in section 1.

### 8a. One line per chart, page and takeaway file

| Chart | Type | Script | Checks | Raw or clean files used | Result |
|---|---|---|---|---|---|
| gravity-coefficients | table | analysis/gravity/gravity.py | 2 check rows, 59 numbers | data/clean/trade_bilateral_totals.parquet | match; note: BACI vs WDI series not named |
| gravity-distance-elasticity-by-year | line | analysis/gravity/gravity.py | 2 check rows, 93 numbers | data/clean/trade_bilateral_totals.parquet | match |
| gravity-distance-scatter | scatter | analysis/gravity/gravity.py | 4 check rows, 321 numbers | data/clean/trade_bilateral_totals.parquet | match; note: 0.1 km last digit |
| gravity-partner-residuals | bar | analysis/gravity/gravity.py | 5 check rows, 55 numbers | data/clean/trade_bilateral_totals.parquet; data/clean/trade_sen_hs6.parquet | match |
| gravity-peer-distance-elasticity | bar | analysis/gravity/gravity.py | 4 check rows, 24 numbers | data/clean/trade_bilateral_totals.parquet | match |
| gravity-predicted-vs-observed | scatter | analysis/gravity/gravity.py | 8 check rows, 326 numbers | data/clean/trade_bilateral_totals.parquet; data/clean/trade_sen_hs6.parquet | match |
| s1-enrollment | bar | analysis/s1/human.py | 6 check rows, 27 numbers | data/raw/wdi/SE.*.ENRR; data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.c; data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.c; data/raw/wdi | match |
| s1-facts-table | table | analysis/s1/profile.py | 20 check rows, 20 numbers | SP.POP.TOTL + AG.LND.TOTL.K2 raw; data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html; data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.; data/raw/w | match |
| s1-growth-decomposition | line | analysis/s1/income.py | 8 check rows, 203 numbers | data/raw/wdi/NY.GDP.MKTP.KD.ZG bulk CSV; data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2; data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_52 | match |
| s1-hdi-trend | line | analysis/s1/human.py | 6 check rows, 502 numbers | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_seri | match |
| s1-human-development-table | table | analysis/s1/human.py | 12 check rows, 27 numbers | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_seri; data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2 | match |
| s1-income-peers | line | analysis/s1/income.py | 9 check rows, 1016 numbers | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2 | match |
| s1-income-timeline | line | analysis/s1/income.py | 10 check rows, 75 numbers | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2 | match |
| s1-life-expectancy | line | analysis/s1/human.py | 4 check rows, 406 numbers | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2 | match |
| s1-literacy | scatter | analysis/s1/human.py | 5 check rows, 63 numbers | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2 | match |
| s1-phases-table | table | analysis/s1/income.py | 5 check rows, 25 numbers | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2 | match |
| s1-timeline-events | table | analysis/s1/income.py | 12 check rows, 79 numbers | data/clean/t16_timeline_events.csv raw_files; data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf; data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match |
| s2-bready-pillars | bar | analysis/s2/business.py | 1 check rows, 33 numbers | data/raw/wdi/IC.BRE.P* | match |
| s2-bready-topics | table | analysis/s2/business.py | 129 check rows, 130 numbers | data/raw/wdi/IC.BRE.*.OS; data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_783; data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_323; data/raw/w | match |
| s2-cpi-ranks | table | analysis/s2/governance.py | 100 check rows, 100 numbers | data/raw/ti_cpi/CPI2025_Results.xlsx | match; note: rank direction not stated |
| s2-cpi-trend | line | analysis/s2/governance.py | 6 check rows, 231 numbers | data/raw/ti_cpi/CPI2025_Results.xlsx | match |
| s2-doing-business | table | analysis/s2/business.py | 33 check rows, 33 numbers | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json; data/raw/doing_business/IC.BUS.EASE.XQ.json; data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json; da | match; note: rank direction not stated |
| s2-gdp-levels | line | analysis/s2/macro.py | 5 check rows, 48 numbers | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2; data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_ | match |
| s2-gdp-peers | line | analysis/s2/macro.py | 5 check rows, 320 numbers | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2 | match |
| s2-gdp-per-capita-ppp | line | analysis/s2/macro.py | 4 check rows, 342 numbers | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_ | match |
| s2-gdp-per-capita-usd | line | analysis/s2/macro.py | 3 check rows, 338 numbers | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2 | match |
| s2-gini | line | analysis/s2/poverty.py | 7 check rows, 24 numbers | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424. | match |
| s2-index-ranks | table | analysis/s2/summary.py | 2 check rows, 16 numbers | derived from ranks; derived from re-derived ranks | match |
| s2-lpi-components | bar | analysis/s2/lpi.py | 2 check rows, 107 numbers | data/raw/lpi/LP.LPI.*.XQ; data/raw/lpi/LP.LPI.OVRL.RK.LB/UB | match; note: rank direction not stated |
| s2-lpi-ranks | table | analysis/s2/lpi.py | 50 check rows, 50 numbers | data/raw/lpi/LP.LPI.*.XQ; data/raw/lpi/LP.LPI.CUST.XQ_source66.json; data/raw/lpi/LP.LPI.INFR.XQ_source66.json; data/raw/lpi/LP.LPI.ITRN.XQ_source66.json; data/ | match |
| s2-lpi-trend | line | analysis/s2/lpi.py | 16 check rows, 115 numbers | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match; note: rank direction not stated |
| s2-macro-ranks | table | analysis/s2/macro.py | 25 check rows, 25 numbers | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2; data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_; data/raw/wdi/NY.GDP.MKTP.KD/API_NY.G | match |
| s2-poverty-215 | line | analysis/s2/poverty.py | 7 check rows, 44 numbers | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match |
| s2-poverty-300 | line | analysis/s2/poverty.py | 7 check rows, 49 numbers | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487. | match |
| s2-real-growth | line | analysis/s2/macro.py | 9 check rows, 344 numbers | chart JSON + re-derivation; data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_; data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2; data/raw | match |
| s2-wgi-radar | radar | analysis/s2/governance.py | 3 check rows, 98 numbers | data/raw/wgi/GOV_WGI_*.SC | match; note: rank direction not stated |
| s2-wgi-ranks | table | analysis/s2/governance.py | 54 check rows, 54 numbers | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2; data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv_v2_6; data/raw/wgi/GOV_WGI_GE.EST/API_GOV_ | match |
| s2-wgi-rule-of-law | line | analysis/s2/governance.py | 2 check rows, 337 numbers | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2; data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv_v2_6 | match; note: rank direction not stated |
| s3-baci-vs-wdi | line | analysis/s3/data_quality.py | 13 check rows, 143 numbers | WDI raw; data/clean/trade_bilateral_totals.parquet; data/clean/trade_sen_hs6.parquet; data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS2_en_; data/raw/wdi | match |
| s3-commodity-shift | line | analysis/s3/structure.py | 4 check rows, 91 numbers | data/clean/trade_world_hs2.parquet; data/clean/trade_world_hs2.parquet + trade_sen_hs6.parquet | match; note: note definition |
| s3-composition-shift-table | table | analysis/s3/structure.py | 1 check rows, 56 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-concentration-table | table | analysis/s3/partners.py | 3 check rows, 49 numbers | data/clean/trade_bilateral_totals.parquet | mismatch (M1) |
| s3-current-account | line | analysis/s3/openness.py | 2 check rows, 87 numbers | chart JSON + re-derivation; data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_ | match |
| s3-export-destinations-blocs | stacked_bar | analysis/s3/partners.py | 1 check rows, 88 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-export-partners | bar | analysis/s3/partners.py | 20 check rows, 48 numbers | data/clean/trade_sen_hs6.parquet; data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_pa | match |
| s3-export-structure | stacked_bar | analysis/s3/structure.py | 1 check rows, 132 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-exports-imports-gdp | line | analysis/s3/openness.py | 2 check rows, 93 numbers | chart JSON + re-derivation; data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2 | match |
| s3-fuel-export-share | line | analysis/s3/structure.py | 4 check rows, 49 numbers | data/clean/trade_sen_hs6.parquet; data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json  | match |
| s3-fuel-exports-comtrade | stacked_bar | analysis/s3/structure.py | 1 check rows, 9 numbers | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-27 | match; note: page wording (first time) |
| s3-goods-balance | line | analysis/s3/balances.py | 6 check rows, 153 numbers | chart JSON + re-derivation; data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2 | match; note: page wording (widest) |
| s3-goods-balance-peers | line | analysis/s3/balances.py | 5 check rows, 90 numbers | chart JSON + re-derivation; data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2 | match |
| s3-import-partners | bar | analysis/s3/partners.py | 19 check rows, 47 numbers | data/clean/trade_sen_hs6.parquet; data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_pa | match |
| s3-import-structure | stacked_bar | analysis/s3/structure.py | 1 check rows, 132 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-openness | line | analysis/s3/openness.py | 20 check rows, 147 numbers | chart JSON + re-derivation; data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2 | match; note: lone 1960 value |
| s3-openness-rank | table | analysis/s3/openness.py | 16 check rows, 16 numbers | chart JSON + re-derivation; data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2 | match |
| s3-partner-hhi-exports | line | analysis/s3/partners.py | 1 check rows, 88 numbers | data/clean/trade_bilateral_totals.parquet | mismatch (M1) |
| s3-partner-hhi-imports | line | analysis/s3/partners.py | 1 check rows, 88 numbers | data/clean/trade_bilateral_totals.parquet | mismatch (M1) |
| s3-partner-shares | line | analysis/s3/partners.py | 1 check rows, 132 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-services-balance | line | analysis/s3/balances.py | 6 check rows, 153 numbers | chart JSON + re-derivation; data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2 | match |
| s3-services-balance-peers | line | analysis/s3/balances.py | 5 check rows, 90 numbers | chart JSON + re-derivation; data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2 | match |
| s3-services-share | line | analysis/s3/balances.py | 1 check rows, 86 numbers | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2 | match |
| s3-structure-2025-comtrade | bar | analysis/s3/structure.py | 1 check rows, 18 numbers | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json  | match |
| s3-top-exports | table | analysis/s3/structure.py | 7 check rows, 48 numbers | data/clean/trade_sen_hs6.parquet | match |
| s3-top-imports | table | analysis/s3/structure.py | 5 check rows, 44 numbers | data/clean/trade_sen_hs6.parquet | match |
| s4-abundance-ratios | bar | analysis/s4/endowments.py | 2 check rows, 50 numbers | data/raw/pwt/pwt110.xlsx | mismatch (M2) |
| s4-capital-per-worker | bar | analysis/s4/endowments.py | 8 check rows, 337 numbers | data/raw/pwt/pwt110.xlsx | mismatch (M2) |
| s4-capital-per-worker-trend | line | analysis/s4/endowments.py | 1 check rows, 315 numbers | data/raw/pwt/pwt110.xlsx | match |
| s4-chapter-detail | table | analysis/s4/rca.py | 1 check rows, 36 numbers | data/clean/trade_sen_hs6.parquet + trade_world_hs2.parquet | match |
| s4-endowments-table | table | analysis/s4/endowments.py | 14 check rows, 25 numbers | data/clean/trade_world_hs2.parquet; data/raw/pwt/pwt110.xlsx; data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2 | mismatch (M2) |
| s4-fuel-share | line | analysis/s4/rca.py | 3 check rows, 367 numbers | data/clean/trade_sen_hs6.parquet; data/clean/trade_world_hs2.parquet | match; note: 0.0 drawn as gaps |
| s4-rca-broad-groups | bar | analysis/s4/rca.py | 1 check rows, 96 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-rca-fuels-effect | bar | analysis/s4/rca.py | 3 check rows, 22 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-rca-heatmap | heatmap | analysis/s4/rca.py | 1 check rows, 504 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-rca-senegal-trend | line | analysis/s4/rca.py | 1 check rows, 110 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-rca-shift-table | table | analysis/s4/rca.py | 1 check rows, 135 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-resource-rents | line | analysis/s4/endowments.py | 6 check rows, 328 numbers | chart JSON + re-derivation; data/raw/wdi/NY.GDP.FRST.RT.ZS/API_NY.GDP.FRST.RT.ZS_DS2_en_; data/raw/wdi/NY.GDP.MINR.RT.ZS/API_NY.GDP.MINR.RT.ZS_DS2_en_; data/raw | match |
| s4-top5-peers | table | analysis/s4/rca.py | 1 check rows, 60 numbers | data/clean/trade_world_hs2.parquet | match |
| s4-top5-rca | table | analysis/s4/rca.py | 13 check rows, 32 numbers | data/clean/trade_world_hs2.parquet | mismatch (M2) |
| s5-eora-gap-check | table | analysis/s5/sources.py | 1 check rows, 28 numbers | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |
| s5-eora-peers | line | analysis/s5/sources.py | 14 check rows, 128 numbers | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |
| s5-eora-peers-split | bar | analysis/s5/sources.py | 11 check rows, 22 numbers | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match |
| s5-export-coverage | line | analysis/s5/sources.py | 1 check rows, 160 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv + data/ | match |
| s5-foreign-content-share | line | analysis/s5/tiva.py | 1 check rows, 112 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-forward-foreign-industries | table | analysis/s5/sectors.py | 1 check rows, 18 numbers | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match |
| s5-forwardness-country | line | analysis/s5/sources.py | 7 check rows, 114 numbers | data/clean/gvc_wb_*.csv | match |
| s5-forwardness-sectors | bar | analysis/s5/sectors.py | 1 check rows, 4 numbers | data/clean/gvc_wb_*.csv | match |
| s5-participation-sen-civ | line | analysis/s5/tiva.py | 1 check rows, 112 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-rank-table | table | analysis/s5/tiva.py | 24 check rows, 24 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-sectors-foreign-content | bar | analysis/s5/sectors.py | 1 check rows, 20 numbers | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match |
| s5-sectors-table | table | analysis/s5/sectors.py | 1 check rows, 55 numbers | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match |
| s5-sources-disagree | table | analysis/s5/sources.py | 18 check rows, 18 numbers | data/clean/gvc_wb_*.csv; data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-ssa-participation | bar | analysis/s5/tiva.py | 1 check rows, 27 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-value-added-vs-gross | stacked_bar | analysis/s5/tiva.py | 1 check rows, 56 numbers | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match |
| s5-wb-sectors-table | table | analysis/s5/sectors.py | 1 check rows, 140 numbers | data/clean/gvc_wb_*.csv | match |
| s6-debt-share-stock | line | analysis/s6/instruments.py | 13 check rows, 80 numbers | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf; data/raw/imf/imf_dip_SEN_all_indicators.csv; data/raw/imf/imf_iip_di_positions.csv | match |
| s6-fdi-motives | table | analysis/s6/sectors.py | 4 check rows, 4 numbers | data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf; data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf; data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |
| s6-flows-by-sector | bar | analysis/s6/sectors.py | 16 check rows, 22 numbers | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match |
| s6-greenfield-ma | bar | analysis/s6/greenfield.py | 7 check rows, 90 numbers | chart JSON + re-derivation; data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx; data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GD; data/raw/unctad_w | match |
| s6-greenfield-ma-peers | table | analysis/s6/greenfield.py | 3 check rows, 29 numbers | chart JSON + re-derivation; data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GD | match |
| s6-inflows-by-instrument | stacked_bar | analysis/s6/instruments.py | 12 check rows, 74 numbers | data/raw/bceao/bceao_bdp_peg_senegal_2019.pdf; data/raw/bceao/bceao_bdp_peg_senegal_2020.pdf; data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf; data/raw/bceao/bcea | match |
| s6-inflows-gdp | line | analysis/s6/inflows.py | 7 check rows, 375 numbers | chart JSON; chart JSON + re-derivation; data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json; data/raw/unctadstat/US_FdiFlowsStock.csv; data/raw/unctadstat/US_Fd | match |
| s6-inflows-usd | stacked_bar | analysis/s6/inflows.py | 3 check rows, 25 numbers | chart JSON; data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json; data/raw/unctadstat/US_FdiFlowsStock.csv | match |
| s6-inward-stock-gdp | line | analysis/s6/sources.py | 4 check rows, 372 numbers | chart JSON; chart JSON + re-derivation; data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP; data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP | match |
| s6-outflows-gdp | line | analysis/s6/outward.py | 6 check rows, 326 numbers | chart JSON; chart JSON + re-derivation; data/raw/unctadstat/US_FdiFlowsStock.csv; data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP; data/raw/unctadstat/US_Fdi | match |
| s6-outward-destinations | bar | analysis/s6/outward.py | 3 check rows, 34 numbers | data/raw/imf/imf_dip_SEN_all_indicators.csv | match; note: takeaway wording |
| s6-outward-stock-gdp | line | analysis/s6/outward.py | 5 check rows, 313 numbers | chart JSON; chart JSON + re-derivation; data/raw/unctadstat/US_FdiFlowsStock.csv; data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP; data/raw/unctadstat/US_Fdi | match |
| s6-rank-exclusions | table | analysis/s6/ranks.py | 8 check rows, 9 numbers | chart table; data/raw/unctad_wir/t17_unctad_wir2019_en.pdf; data/raw/unctad_wir/wir2026_ch01_en.pdf; data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254 | match |
| s6-rank-table | table | analysis/s6/ranks.py | 11 check rows, 48 numbers | chart JSON + re-derivation; data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GD; data/raw/unctadstat/US_FdiFlowsStock.csv / WDI; data/raw/unctadstat/US | match |
| s6-stock-by-source | bar | analysis/s6/sources.py | 8 check rows, 37 numbers | data/raw/imf/imf_dip_SEN_all_indicators.csv | match; note: 0.0 bar blank |
| s6-stock-source-mirror | table | analysis/s6/sources.py | 4 check rows, 31 numbers | data/raw/imf/imf_dip_SEN_all_indicators.csv | match |
| s6-stock-source-trend | line | analysis/s6/sources.py | 6 check rows, 58 numbers | data/raw/imf/imf_dip_SEN_all_indicators.csv | match; note: 0.0 drawn as gaps |
| s7-agreements | table | analysis/s7/agreements.py | 20 check rows, 101 numbers | data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_A; data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf; data/raw/desta/desta_indices_version_02_03. | match |
| s7-bits-fdi-sources | table | analysis/s7/investment.py | 2 check rows, 45 numbers | data/raw/imf/imf_dip_SEN_all_indicators.csv; data/raw/imf/imf_dip_SEN_all_indicators.csv + data/raw/uncta | match |
| s7-bits-table | table | analysis/s7/investment.py | 5 check rows, 155 numbers | data/raw/unctad_iia/senegal_iia_navigator_bits.csv; data/raw/unctad_iia/senegal_iia_navigator_bits.csv + regions; data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_ | match |
| s7-bits-timeline | line | analysis/s7/investment.py | 2 check rows, 133 numbers | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match |
| s7-bloc-members | table | analysis/s7/agreements.py | 4 check rows, 34 numbers | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf; data/raw/ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127; data/raw/wto_tariff_profiles/TariffProfiles | match |
| s7-bound-applied | table | analysis/s7/tariffs.py | 9 check rows, 32 numbers | data/raw/wto_tariff_profiles/SN_e.pdf; data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match |
| s7-cet-bands | bar | analysis/s7/tariffs.py | 8 check rows, 32 numbers | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-0; data/raw/wto_tariff_profiles/SN_e.pdf; data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match |
| s7-integration-stages | table | analysis/s7/agreements.py | 12 check rows, 21 numbers | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf; data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html; data/raw/desta/desta_list_of_treaties_02_03.csv; da | match |
| s7-investment-provisions | table | analysis/s7/investment.py | 4 check rows, 51 numbers | data/raw/unctad_iia/senegal_iia_navigator_bits.csv; data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv; data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match; note: TIP count 7 vs 8 |
| s7-market-access | table | analysis/s7/tariffs.py | 4 check rows, 70 numbers | data/raw/wto_tariff_profiles/SN_e.pdf; data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-ntm-chapters | bar | analysis/s7/ntm.py | 4 check rows, 26 numbers | data/raw/wits_ntm/wits_ntm_dataavailability.html | match |
| s7-ntm-coverage | bar | analysis/s7/ntm.py | 4 check rows, 16 numbers | WITS summary pages; data/raw/wits_ntm/wits_ntm_summary_CIV.html; data/raw/wits_ntm/wits_ntm_summary_GHA.html; data/raw/wits_ntm/wits_ntm_summary_SEN.html | match |
| s7-ntm-sectors | bar | analysis/s7/ntm.py | 2 check rows, 35 numbers | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match |
| s7-restrictions | table | analysis/s7/zones_restrictions.py | 18 check rows, 53 numbers | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf; data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-; data/raw/ecowas/Final-Communique_-ENG.pdf; data/raw | match |
| s7-sez-regime | table | analysis/s7/zones_restrictions.py | 11 check rows, 32 numbers | data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_F; data/raw/sez_official/faolex_sen165641.pdf; data/raw/unctad_wir/t17_unctad_wir2019_en.pdf; data/ra | match |
| s7-tariff-peers | bar | analysis/s7/tariffs.py | 23 check rows, 31 numbers | data/raw/wto_tariff_profiles/SN_e.pdf; data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip; data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s7-tariff-ranks | table | analysis/s7/tariffs.py | 10 check rows, 59 numbers | data/raw/wto_tariff_profiles/SN_e.pdf; data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip; data/raw/wto_tariff_profiles/TradeSummary_E.zip | match |
| s9-current-account | line | analysis/s9/external_fiscal.py | 17 check rows, 108 numbers | chart JSON + re-derivation; data/raw/bceao/ocr_bop2024/page_21.txt; data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json; data/raw/imf/datamapper/imf_datamappe | mismatch (M3) |
| s9-debt | line | analysis/s9/external_fiscal.py | 15 check rows, 101 numbers | chart JSON + re-derivation; data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json; data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | mismatch (M3) |
| s9-export-mix | stacked_bar | analysis/s9/oil_arrival.py | 15 check rows, 63 numbers | Comtrade 2023; Comtrade 2024; Comtrade 2025; data/clean/trade_sen_hs6.parquet | match |
| s9-fiscal-balance | line | analysis/s9/external_fiscal.py | 9 check rows, 44 numbers | chart JSON + re-derivation; data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json; data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json; data/raw/worldbank/T | match; note: G1.3 footnote |
| s9-growth-split | line | analysis/s9/growth_sectors.py | 13 check rows, 50 numbers | chart JSON + re-derivation; data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json; data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json; data/raw/worldbank/T | mismatch (M3) |
| s9-inflation-gap | bar | analysis/s9/peg.py | 11 check rows, 62 numbers | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json; data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | mismatch (M3) |
| s9-monthly-ramp | stacked_bar | analysis/s9/monthly.py | 2 check rows, 212 numbers | data/clean/ansd_bmsce_monthly.csv; data/raw/ansd/bmsce_*.pdf | match |
| s9-monthly-tonnes | line | analysis/s9/monthly.py | 2 check rows, 212 numbers | data/clean/ansd_bmsce_monthly.csv; data/raw/ansd/bmsce_*.pdf | match |
| s9-oil-destinations | bar | analysis/s9/oil_arrival.py | 14 check rows, 28 numbers | data/clean/trade_sen_hs6.parquet | match |
| s9-rer-under-peg | line | analysis/s9/peg.py | 12 check rows, 73 numbers | data/raw/imf/datamapper/imf_datamapper_ENEER.json; data/raw/imf/datamapper/imf_datamapper_EREER.json; data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json; data | match |
| s9-sector-shares | line | analysis/s9/growth_sectors.py | 13 check rows, 58 numbers | chart JSON + re-derivation; data/raw/worldbank/wdi_NV.*_2000-2025.json; data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json; data/raw/worldbank/wdi_NV.IND.MANF | match |
| s9-timeline | table | analysis/s9/timeline.py | 1 check rows, 19 numbers | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf; data/raw/bcea | match |
| s9-waemu-inflation | bar | analysis/s9/peg.py | 2 check rows, 40 numbers | data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre | match |
| s9-what-to-watch | table | analysis/s9/watch.py | 4 check rows, 5 numbers | chart JSON; data/raw/bceao/ocr_bop2024/page_21.txt; data/raw/imf/datamapper/imf_datamapper_EREER.json; data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | mismatch (M3) |

| Page or takeaway file | Numbers | Match | Mismatch (repeats of M1-M3) | Which |
|---|---|---|---|---|
| content/gravity.md | 145 | 145 | 0 |  |
| content/home.md | 374 | 368 | 6 | M2 line 72: 8 of 212 -> 8 / 208 (x1); M2 line 74: 147 of 175 -> 145 / 173 (x1); M3 line 112: 46 of 193 -> 46 / 194 (x1); M3 line 114: 181 of 190 -> 182 / 191 (x1) |
| content/s1.md | 273 | 273 | 0 |  |
| content/s2.md | 478 | 478 | 0 |  |
| content/s3.md | 327 | 322 | 5 | M1 line 79: 62 of 212 -> 62 / 208 (x1); M1 line 81: 21 of 212 -> 21 / 208 (x1); M1 line 81: 78 of 212 -> 78 / 208 (x1); M1 line 81: 0.127 -> 0.126 (x1); M1 line 83: 19 of 212 -> 19 / 208 (x1) |
| content/s4.md | 310 | 297 | 13 | M2 line 7: 8 of 212 -> 8 / 208 (x1); M2 line 15: second highest of 212 -> 208 (x1); M2 line 49: 40 of 212 -> 40 / 208 (x1); M2 line 49: 147 of 175 -> 145 / 173 (x1); M2 line 49: 0.19 times the world median -> 0.20 (x1);  |
| content/s5.md | 201 | 199 | 2 | M2 line 77: 135 of 145 -> 134 / 144 (x1) |
| content/s6.md | 301 | 301 | 0 |  |
| content/s7.md | 335 | 335 | 0 |  |
| content/s9.md | 493 | 467 | 26 | M3 line 13: 181 of 190 -> 182 / 191 (x1); M3 line 47: 46 of 193 -> 46 / 194 (x1); M3 line 47: 16 of 193 -> 16 / 194 (x1); M3 line 61: 22 of 193 -> 21 / 194 (x1); M3 line 71: 181 of 190 -> 182 / 191 (x1); M3 line 71: 179  |
| analysis/gravity/takeaways.md | 166 | 166 | 0 |  |
| analysis/s1/takeaways.md | 327 | 327 | 0 |  |
| analysis/s2/takeaways.md | 494 | 494 | 0 |  |
| analysis/s3/takeaways.md | 244 | 237 | 7 | M1 line 11: 62 of 212 -> 62 / 208 (x1); M1 line 11: 19 of 212 -> 19 / 208 (x1); M1 line 11: 21 of 212 -> 21 / 208 (x1); M1 line 11: 0.127 -> 0.126 (x1); M1 line 28: 62 of 212 -> 62 / 208 (x1); M1 line 28: 78 of 212 -> 78 |
| analysis/s4/takeaways.md | 214 | 193 | 21 | M2 line 7: 8 of 212 -> 8 / 208 (x1); M2 line 9: 40 of 212 -> 40 / 208 (x1); M2 line 9: 147 of 175 -> 145 / 173 (x1); M2 line 9: 0.19 times the world median -> 0.20 (x1); M2 line 10: 135 of 145 -> 134 / 144 (x1); M2 line  |
| analysis/s5/takeaways.md | 285 | 285 | 0 |  |
| analysis/s6/takeaways.md | 420 | 420 | 0 |  |
| analysis/s7/takeaways.md | 267 | 267 | 0 |  |
| analysis/s9/takeaways.md | 448 | 420 | 28 | M3 line 11: 181 of 190 -> 182 / 191 (x1); M3 line 20: 96 of 192 -> 95 / 193 (x1); M3 line 20: 183 of 192 -> 184 / 193 (x1); M3 line 21: 46 of 193 -> 46 / 194 (x1); M3 line 22: 22 of 193 -> 21 / 194 (x1); M3 line 23: 181  |

### 8b. Every check row (1712 rows)

| # | Where (page / chart id) | What | Value shown | Value re-derived | Raw file | Match | n | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | s1-facts-table | Coast 700 km and EEZ 180,000 km2 (WTO TPR 2003) [C05] | see item | found | data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc | match | 1 |  |
| 2 | s1-facts-table note | World Bank country page population 18,032,473; nearly a quarter in Dakar region, 0.3% of territory [C11] | see item | found | data/raw/worldbank/T1.6/wb_senegal_country_overview.html | match | 1 |  |
| 3 | s1-facts-table note | WTO 2017 review area 196,712 km2 | see item | found | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 4 | s1-facts-table | Constitution of January 2001 [C16] | see item | found | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 5 | s1-facts-table | Multi-party democracy since 1976, never a coup [C21] (text layer prints "1 976") | see item | found | data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf | match | 1 |  |
| 6 | s1-facts-table | WTO member since 1 January 1995; GATT since 27 September 1963 [C48] | see item | found | data/raw/wto/T1.6/wto_senegal_member_page.htm | match | 1 |  |
| 7 | s1-facts-table / s1-timeline-events | CFA franc 655.957 per euro since 1 January 1999 [C49] | see item | found | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | 1 |  |
| 8 | s1-facts-table | WAEMU of 8 countries (BCEAO list) [C23] | see item | found | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | 1 |  |
| 9 | s1-facts-table | President Bassirou Diomaye Faye [C27] | see item | found | data/raw/worldbank/T1.6/wb_senegal_country_overview.html | match | 1 |  |
| 10 | s1-timeline-events | Mali Federation independence 20 June 1960, break-up 20 August 1960, 4 April kept (BCEAO chronology) | see item | found | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | 1 |  |
| 11 | s1-timeline-events | Break-up 20 August 1960 (BCEAO chronology) | see item | found | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | 1 |  |
| 12 | s1-timeline-events | 4 April independence day (BCEAO chronology) | see item | found | data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf | match | 1 |  |
| 13 | s1-timeline-events | Devaluation 12 January 1994: 50 to 100 per French franc (BCEAO CFA history) | see item | found | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | 1 |  |
| 14 | s1-timeline-events | Evidence quotes behind the 11 events found in their raw files | 45 quotes | 45 found | data/clean/t16_timeline_events.csv raw_files | match | 45 | [] |
| 15 | s1-timeline-events | External debt % of GNI 2005 -> 2006 (WDI DT.DOD.DECT.GN.ZS) | 35 -> 17 | 35.4 -> 16.6 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match | 2 |  |
| 16 | s1-timeline-events | Real GDP growth 2020 (WDI) 1.3% | 1.3 | 1.34 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 1 |  |
| 17 | home (at a glance) | Population 2025 (million) | 18.9 | 18.932 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 18 | home (at a glance) | Population rank SSA 2025 (1 = largest) | 22 of 48 | 22 of 48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 19 | home (at a glance) | Population rank world 2025 | 68 of 217 | 68 of 217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 20 | s1-facts-table | Population 2025 (million) | 18.9 | 18.932 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 21 | s1-facts-table | Population rank SSA 2025 (1 = largest) | 22 of 48 | 22 of 48 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 22 | s1-facts-table | Population rank world 2025 | 68 of 217 | 68 of 217 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 23 | s1-facts-table | Population 1960 (million) | 3.3 | 3.341 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 24 | s1-facts-table | Population 2025 / 1960 | 5.7 | 5.667 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 25 | s1-facts-table (note) | WDI population 2025 exact | 18,931,966 | 18,931,966 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 26 | home (at a glance) | Area km2 (2024) | 196,710 | 196,710 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match | 1 |  |
| 27 | s1-facts-table | Area km2 (2024) | 196,710 | 196,710 | data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json | match | 1 |  |
| 28 | s1-facts-table | Land area km2 (2024) | 192,530 | 192,530 | data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json | match | 1 |  |
| 29 | s1-facts-table | Density 2024 (per km2 land) | 96 | 96.10 | SP.POP.TOTL + AG.LND.TOTL.K2 raw | match | 1 |  |
| 30 | s1-facts-table | Urban share 2025 % | 55.8 | 55.767 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match | 1 |  |
| 31 | s1-facts-table | Urban share 1960 % | 22.6 | 22.614 | data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json | match | 1 |  |
| 32 | home (economy table) | HDI 2023 | 0.530 | 0.530 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 33 | home (economy table) | HDI SSA (UNDP aggregate) 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 34 | home (economy table) | HDI rank world / SSA 2023 (1 = highest) | 169 of 193 / 27 of 48 | 169 of 193 / 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv + regions.csv | match | 2 | UNDP published rank 169 |
| 35 | s1 page 1.3 | HDI 2023 | 0.530 | 0.530 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 36 | s1 page 1.3 | HDI SSA (UNDP aggregate) 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 37 | s1 page 1.3 | HDI rank world / SSA 2023 (1 = highest) | 169 of 193 / 27 of 48 | 169 of 193 / 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv + regions.csv | match | 2 | UNDP published rank 169 |
| 38 | s1-hdi-trend | HDI 2023 | 0.530 | 0.530 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 39 | s1-hdi-trend | HDI SSA (UNDP aggregate) 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 40 | s1-hdi-trend | HDI rank world / SSA 2023 (1 = highest) | 169 of 193 / 27 of 48 | 169 of 193 / 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv + regions.csv | match | 2 | UNDP published rank 169 |
| 41 | s1-human-development-table | HDI 2023 | 0.530 | 0.530 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 42 | s1-human-development-table | HDI SSA (UNDP aggregate) 2023 | 0.568 | 0.568 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 43 | s1-human-development-table | HDI rank world / SSA 2023 (1 = highest) | 169 of 193 / 27 of 48 | 169 of 193 / 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv + regions.csv | match | 2 | UNDP published rank 169 |
| 44 | s1 page 1.3 / s1-hdi-trend note | Our HDI ranks match UNDP published ranks for all 193 | 193 of 193 | 193 of 193 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 45 | s1 page 1.3 | HDI 1990 | 0.377 | 0.377 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 1 |  |
| 46 | s1 page 1.3 / s1-hdi-trend note | HDI change 1990-2023 SEN / SSA | +0.153 / +0.163 | 0.153 / 0.163 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 47 | s1 page 1.3 | HDI gap to SSA 1990 -> 2023 | 0.028 -> 0.038 | 0.028 -> 0.038 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 48 | s1 page 1.3 | HDI SSA rank 1990/2000/2010/2023 | 20 of 31, 27 of 40, 29 of 47, 27 of 48 | 20 of 31, 27 of 40, 29 of 47, 27 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 8 |  |
| 49 | s1-hdi-trend | All 16 HDI series | 495 pts | 495 match | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 495 | [] |
| 50 | s1-human-development-table (+ s1 page 1.3) | Expected years of schooling SEN / SSA / gap 2023 | 9.1 / 10.3 / -1.2 | 9.14 / 10.35 / -1.20 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 3 |  |
| 51 | s1-human-development-table (+ s1 page 1.3) | EYS rank world / SSA | 177 of 195 / 34 of 48 | 177 of 195 / 34 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 52 | s1-human-development-table (+ s1 page 1.3, takeaway) | Mean years of schooling SEN / SSA / gap 2023 | 2.9 / 6.2 / -3.2 | 2.93 / 6.16 / -3.23 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 3 |  |
| 53 | s1-human-development-table (+ s1 page 1.3, takeaway) | MYS rank world / SSA | 185 of 193 / 41 of 48 | 185 of 193 / 41 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 54 | s1-human-development-table (+ s1 page 1.3) | GNI per person 2021 PPP SEN / SSA / gap | 4202 / 4352 / -150 | 4202.0 / 4351.6 / -149.5 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 3 |  |
| 55 | s1-human-development-table (+ s1 page 1.3, takeaway) | GNI per person rank world / SSA | 157 of 193 / 19 of 48 | 157 of 193 / 19 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 56 | s1-human-development-table note (+ s1 page 1.3) | UNDP life expectancy 2023 and ranks | 68.7, 138 of 195, 6 of 48 | 68.68, 138 of 195, 6 of 48 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 3 |  |
| 57 | s1 page 1.3 | MYS as % of regional; EYS as % of regional | 48 / 88 | 47.6 / 88.4 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 2 |  |
| 58 | s1 page 1.3 / table note | GNI rank minus HDI rank SEN, CIV, GHA, MLI | -12, -21, -8, -10 | -12, -21, -8, -10 | data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv | match | 4 |  |
| 59 | s1 page 1.3 | Life expectancy 2024 SEN / SSA / gap | 68.9 / 62.8 / 6.1 | 68.92 / 62.80 / 6.12 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 3 |  |
| 60 | s1 page 1.3 | Life expectancy rank world / SSA 2024 (1 = longest) | 161 of 217 / 6 of 48 | 161 of 217 / 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 2 |  |
| 61 | s1-life-expectancy | Life expectancy 2024 SEN / SSA / gap | 68.9 / 62.8 / 6.1 | 68.92 / 62.80 / 6.12 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 3 |  |
| 62 | s1-life-expectancy | Life expectancy rank world / SSA 2024 (1 = longest) | 161 of 217 / 6 of 48 | 161 of 217 / 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 2 |  |
| 63 | s1-human-development-table | Life expectancy 2024 SEN / SSA / gap | 68.9 / 62.8 / 6.1 | 68.92 / 62.80 / 6.12 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 3 |  |
| 64 | s1-human-development-table | Life expectancy rank world / SSA 2024 (1 = longest) | 161 of 217 / 6 of 48 | 161 of 217 / 6 of 48 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 2 |  |
| 65 | s1 page 1.3 / s1-life-expectancy note | Gap over region 2000 | 6.0 | 5.97 | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 1 |  |
| 66 | s1-life-expectancy | All 16 series | 400 pts | 400 match | data/raw/wdi/SP.DYN.LE00.IN/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.csv | match | 400 | [] |
| 67 | s1 page 1.3 / s1-literacy / table | Literacy 2023 SEN / SSA / gap | 50 (50.4) / 68 (68.4) / 18 (-18.1) | 50.36 / 68.44 / -18.08 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 3 |  |
| 68 | s1 page 1.3 / s1-literacy / table | Literacy rank world / SSA (latest 2019-2023) | 101 of 108 / 29 of 35 | 101 of 108 / 29 of 35 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 69 | s1 page 1.3 / s1-literacy note | High-income economies among the 108 | 16 | 16 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv + regions.csv | match | 1 |  |
| 70 | s1 page 1.3 / s1-literacy note | SEN literacy 2011 -> 2013; 11 values 2002-2023 | 51.8 -> 43.5; 11, 2002-2023 | 51.81 -> 43.53; 11, 2002-2023 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 4 | raw also has a 1988 value, outside the 2000+ chart window |
| 71 | s1 page 1.3 | CIV literacy 2021, GHA 2021 | 50, 76 | 50.0, 76.4899978637695 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 72 | s1 page 1.3 | Mali has no literacy value 2019-2023 | none | [] | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 1 |  |
| 73 | s1-literacy | All 5 series | 53 pts | 53 match | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 53 | [] |
| 74 | s1 page 1.3 / s1-enrollment / table | Gross enrollment primary 2024 SEN / SSA / gap | 85.3 / 97.1 / -11.8 | 85.33 / 97.10 / -11.77 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 3 | latest common year 2024 |
| 75 | s1 page 1.3 / table | Enrollment primary rank world / SSA (latest in 5 yrs to 2024) | 173 of 191 / 34 of 41 | 173 of 191 / 34 of 41 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 2 |  |
| 76 | s1-enrollment note | Primary missing years | 2016-2018 | [2016, 2017, 2018] | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 1 |  |
| 77 | s1 page 1.3 / s1-enrollment / table | Gross enrollment secondary 2023 SEN / SSA / gap | 44.1 / 45.7 / -1.6 | 44.07 / 45.71 / -1.64 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match | 3 | latest common year 2023 |
| 78 | s1 page 1.3 / table | Enrollment secondary rank world / SSA (latest in 5 yrs to 2023) | 160 of 175 / 21 of 34 | 160 of 175 / 21 of 34 | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match | 2 |  |
| 79 | s1 page 1.3 / s1-enrollment note | Secondary 2015 -> 2019; gap years | 50.5 -> 44.5; none 2003,2007,2009,2016-18 | 50.54 -> 44.46; missing [2003, 2007, 2009, 2016, 2017, 2018] | data/raw/wdi/SE.SEC.ENRR/API_SE.SEC.ENRR_DS2_en_csv_v2_721.csv | match | 3 |  |
| 80 | s1 page 1.3 / s1-enrollment / table | Gross enrollment tertiary 2021 SEN / SSA / gap | 14.7 / 9.3 / 5.4 | 14.68 / 9.27 / 5.41 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match | 3 | latest common year 2021 |
| 81 | s1 page 1.3 / table | Enrollment tertiary rank world / SSA (latest in 5 yrs to 2021) | 129 of 153 / 11 of 27 | 129 of 153 / 11 of 27 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match | 2 |  |
| 82 | s1-enrollment | All bars (5 series x 3 levels) | 14 pts | 14 match | data/raw/wdi/SE.*.ENRR | match | 14 | [] |
| 83 | s1-income-timeline | SEN real GDP per person series 1960-2025 (66 points) | 66 pts | 66 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66 |  |
| 84 | s1 page 1.2 | Real GDP per person 2025 vs 1960, % | 37 | 37.47 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 85 | s1 page 1.2 | Low year | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 86 | s1 page 1.2 | Stayed above 1960 level since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 87 | s1-income-timeline (note, takeaway) | Real GDP per person 2025 vs 1960, % | 37 | 37.47 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 88 | s1-income-timeline (note, takeaway) | Low year | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 89 | s1-income-timeline (note, takeaway) | Stayed above 1960 level since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 90 | home (economy table) | Real GDP per person 2025 vs 1960, % | 37 | 37.47 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 91 | home (economy table) | Low year | 1994 | 1994 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 92 | home (economy table) | Stayed above 1960 level since | 2014 | 2014 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 93 | s1 page 1.2 / s1-income-timeline | First back above 1960 level | 2010 | 2010 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 94 | s1-income-timeline (note) | Fell back below in | 2011 and 2013 | [2011, 2013] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 95 | s1 page 1.2 / s1-income-timeline note | Real GDP per person 1960 level (2015 US$) | 1151 | 1151.0 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 96 | s1 page 1.2 / s1-income-timeline note | Real GDP per person 1994 level (2015 US$) | 935 | 934.7 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 97 | s1 page 1.2 / s1-income-timeline note | Real GDP per person 2025 level (2015 US$) | 1582 | 1582.3 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 98 | s1 page 1.2 / s1-income-timeline note / s1-timeline-events | 1994 vs 1960, % | -19 (table -18.8) | -18.79 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 99 | s1 page 1.2 / s1-growth-decomposition | Real GDP multiple 1960-2025 | 7.8 | 7.790 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv x SP.POP.TOTL | match | 1 |  |
| 100 | s1-growth-decomposition (note) | Compounded NY.GDP.MKTP.KD.ZG multiple | 7.79 | 7.790 | data/raw/wdi/NY.GDP.MKTP.KD.ZG bulk CSV | match | 1 |  |
| 101 | s1-growth-decomposition (note) | Real GDP CAGR 1960-2025 % | 3.2 | 3.209 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 102 | s1-growth-decomposition (note) | Population CAGR 1960-2025 % | 2.7 | 2.705 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 103 | s1 page 1.2 / s1-growth-decomposition | Real GDP per person CAGR 1960-2025 % | 0.5 | 0.491 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 104 | s1-growth-decomposition | Real GDP index series (1960=100) | 66 pts | 66 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66 |  |
| 105 | s1-growth-decomposition | Population index series (1960=100) | 66 pts | 66 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66 |  |
| 106 | s1-growth-decomposition | Real GDP per person index series (1960=100) | 66 pts | 66 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 66 |  |
| 107 | s1-phases-table (+ s1 page 1.2 phase list) | Phase 1 (1960-1979): GDP g, pop g, pc g, end level, change | [2.1, 2.9, -0.7, 998.0, -13.3] | [np.float64(2.08), np.float64(2.85), np.float64(-0.75), np.float64(997.7), np.float64(-13.32)] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 108 | s1-phases-table (+ s1 page 1.2 phase list) | Phase 2 (1979-1993): GDP g, pop g, pc g, end level, change | [2.5, 2.8, -0.3, 961.0, -3.7] | [np.float64(2.52), np.float64(2.8), np.float64(-0.27), np.float64(960.5), np.float64(-3.73)] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 109 | s1-phases-table (+ s1 page 1.2 phase list) | Phase 3 (1993-2013): GDP g, pop g, pc g, end level, change | [3.4, 2.5, 0.9, 1147.0, 19.5] | [np.float64(3.4), np.float64(2.48), np.float64(0.89), np.float64(1147.4), np.float64(19.46)] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 110 | s1-phases-table (+ s1 page 1.2 phase list) | Phase 4 (2013-2023): GDP g, pop g, pc g, end level, change | [5.3, 2.8, 2.4, 1459.0, 27.2] | [np.float64(5.3), np.float64(2.8), np.float64(2.43), np.float64(1459.0), np.float64(27.16)] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 111 | s1-phases-table (+ s1 page 1.2 phase list) | Phase 5 (2023-2025): GDP g, pop g, pc g, end level, change | [6.6, 2.3, 4.1, 1582.0, 8.5] | [np.float64(6.57), np.float64(2.34), np.float64(4.14), np.float64(1582.3), np.float64(8.45)] | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 112 | s1-timeline-events | Income level and vs-1960 % for 11 events | 22 numbers | 22 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 22 | [] |
| 113 | s1-timeline-events / s1 page 1.2 | Real GDP growth 2020 % | 1.3 | 1.342 | data/raw/wdi/NY.GDP.MKTP.KD.ZG bulk CSV | match | 1 |  |
| 114 | s1-timeline-events / s1 page 1.2 | External debt % GNI 2005 -> 2006 | 35 -> 17 | 35.36 -> 16.64 | data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json | match | 2 |  |
| 115 | s1 page 1.2 / s1-income-peers | SEN as % of SSA level 1960 | 99 | 99.41 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 116 | s1 page 1.2 / s1-income-peers | SEN as % of SSA level 2025 | 98 | 97.97 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 117 | s1 page 1.2 / s1-income-peers | SSA gain 1960-2025 % | 39 | 39.48 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 118 | s1 page 1.2 / s1-income-peers | CIV gain 1960-2025 % | 67 | 66.59 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 119 | s1 page 1.2 / s1-income-peers | GHA gain 1960-2025 % | 105 | 105.36 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 120 | s1 page 1.2 / s1-income-peers | MLI gain 1967-2025 % | 82 | 81.69 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 121 | s1 page 1.2 / s1-income-peers note | Other West African economies with data back to 1960 / gained more than SEN | 9 / 6 | 9 / 6 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 2 | with data: BEN,BFA,CIV,NER,TGO,GHA,LBR,NGA,SLE; more: BEN,BFA,CIV,TGO,GHA,NGA |
| 122 | s1-income-peers (note) | Series start years GNB 1970, MLI 1967, CPV 1980, GMB 1966, GIN 1970 | 1970,1967,1980,1966,1970 | 1970,1967,1980,1966,1970 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 5 |  |
| 123 | s1-income-peers | All 16 series, real GDP per person | 1003 pts | 1003 match | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1003 | [] |
| 124 | s2-wgi-ranks | WGI Voice and Accountability estimate 2025 | 0.16 | 0.1607 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 125 | s2-wgi-ranks / page / home / index-ranks | WGI Voice and Accountability score 2025 | 60.7 | 60.671 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv_v2_63715.csv | match | 1 |  |
| 126 | s2-wgi-ranks / page | WGI Voice and Accountability SSA average score 2025 (n=48) | 44.4 | 44.406 | data/raw/wgi/GOV_WGI_VA.SC/API_GOV_WGI_VA.SC_DS3_en_csv_v2_63715.csv | match | 1 |  |
| 127 | s2-wgi-ranks / page / home / index-ranks | WGI Voice and Accountability global rank 2025 | 95 of 208 | 95 of 208 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 128 | s2-wgi-ranks / page / home / index-ranks | WGI Voice and Accountability SSA rank 2025 | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 129 | s2-wgi-ranks | WGI Voice and Accountability SSA rank 2005 | 12 of 47 | 12 of 47 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 130 | s2-wgi-ranks / page | WGI Voice and Accountability CIV SSA rank 2025 | 18 of 48 | 18 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 131 | s2-wgi-ranks / page | WGI Voice and Accountability GHA SSA rank 2025 | 7 of 48 | 7 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 132 | s2-wgi-ranks / page | WGI Voice and Accountability MLI SSA rank 2025 | 35 of 48 | 35 of 48 | data/raw/wgi/GOV_WGI_VA.EST/API_GOV_WGI_VA.EST_DS3_en_csv_v2_32237.csv | match | 1 |  |
| 133 | s2-wgi-ranks | WGI Political Stability estimate 2025 | -0.17 | -0.1664 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 134 | s2-wgi-ranks / page / home / index-ranks | WGI Political Stability score 2025 | 62.7 | 62.692 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv_v2_31843.csv | match | 1 |  |
| 135 | s2-wgi-ranks / page | WGI Political Stability SSA average score 2025 (n=48) | 54.2 | 54.207 | data/raw/wgi/GOV_WGI_PV.SC/API_GOV_WGI_PV.SC_DS3_en_csv_v2_31843.csv | match | 1 |  |
| 136 | s2-wgi-ranks / page / home / index-ranks | WGI Political Stability global rank 2025 | 137 of 215 | 137 of 215 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 137 | s2-wgi-ranks / page / home / index-ranks | WGI Political Stability SSA rank 2025 | 16 of 48 | 16 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 138 | s2-wgi-ranks | WGI Political Stability SSA rank 2005 | 19 of 47 | 19 of 47 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 139 | s2-wgi-ranks / page | WGI Political Stability CIV SSA rank 2025 | 29 of 48 | 29 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 140 | s2-wgi-ranks / page | WGI Political Stability GHA SSA rank 2025 | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 141 | s2-wgi-ranks / page | WGI Political Stability MLI SSA rank 2025 | 48 of 48 | 48 of 48 | data/raw/wgi/GOV_WGI_PV.EST/API_GOV_WGI_PV.EST_DS3_en_csv_v2_31296.csv | match | 1 |  |
| 142 | s2-wgi-ranks | WGI Government Effectiveness estimate 2025 | 0.25 | 0.2506 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 143 | s2-wgi-ranks / page / home / index-ranks | WGI Government Effectiveness score 2025 | 57.5 | 57.473 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv_v2_23017.csv | match | 1 |  |
| 144 | s2-wgi-ranks / page | WGI Government Effectiveness SSA average score 2025 (n=48) | 38.1 | 38.116 | data/raw/wgi/GOV_WGI_GE.SC/API_GOV_WGI_GE.SC_DS3_en_csv_v2_23017.csv | match | 1 |  |
| 145 | s2-wgi-ranks / page / home / index-ranks | WGI Government Effectiveness global rank 2025 | 89 of 213 | 89 of 213 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 146 | s2-wgi-ranks / page / home / index-ranks | WGI Government Effectiveness SSA rank 2025 | 6 of 48 | 6 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 147 | s2-wgi-ranks | WGI Government Effectiveness SSA rank 2005 | 10 of 47 | 10 of 47 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 148 | s2-wgi-ranks / page | WGI Government Effectiveness CIV SSA rank 2025 | 12 of 48 | 12 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 149 | s2-wgi-ranks / page | WGI Government Effectiveness GHA SSA rank 2025 | 7 of 48 | 7 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 150 | s2-wgi-ranks / page | WGI Government Effectiveness MLI SSA rank 2025 | 41 of 48 | 41 of 48 | data/raw/wgi/GOV_WGI_GE.EST/API_GOV_WGI_GE.EST_DS3_en_csv_v2_10106.csv | match | 1 |  |
| 151 | s2-wgi-ranks | WGI Regulatory Quality estimate 2025 | -0.26 | -0.2631 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 152 | s2-wgi-ranks / page / home / index-ranks | WGI Regulatory Quality score 2025 | 51.0 | 50.967 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv_v2_12681.csv | match | 1 |  |
| 153 | s2-wgi-ranks / page | WGI Regulatory Quality SSA average score 2025 (n=48) | 43.2 | 43.234 | data/raw/wgi/GOV_WGI_RQ.SC/API_GOV_WGI_RQ.SC_DS3_en_csv_v2_12681.csv | match | 1 |  |
| 154 | s2-wgi-ranks / page / home / index-ranks | WGI Regulatory Quality global rank 2025 | 124 of 213 | 124 of 213 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 155 | s2-wgi-ranks / page / home / index-ranks | WGI Regulatory Quality SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 156 | s2-wgi-ranks | WGI Regulatory Quality SSA rank 2005 | 8 of 47 | 8 of 47 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 157 | s2-wgi-ranks / page | WGI Regulatory Quality CIV SSA rank 2025 | 8 of 48 | 8 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 158 | s2-wgi-ranks / page | WGI Regulatory Quality GHA SSA rank 2025 | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 159 | s2-wgi-ranks / page | WGI Regulatory Quality MLI SSA rank 2025 | 30 of 48 | 30 of 48 | data/raw/wgi/GOV_WGI_RQ.EST/API_GOV_WGI_RQ.EST_DS3_en_csv_v2_13462.csv | match | 1 |  |
| 160 | s2-wgi-ranks | WGI Rule of Law estimate 2025 | -0.19 | -0.1927 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 161 | s2-wgi-ranks / page / home / index-ranks | WGI Rule of Law score 2025 | 55.5 | 55.456 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv_v2_63711.csv | match | 1 |  |
| 162 | s2-wgi-ranks / page | WGI Rule of Law SSA average score 2025 (n=48) | 45.5 | 45.491 | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv_v2_63711.csv | match | 1 |  |
| 163 | s2-wgi-ranks / page / home / index-ranks | WGI Rule of Law global rank 2025 | 119 of 215 | 119 of 215 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 164 | s2-wgi-ranks / page / home / index-ranks | WGI Rule of Law SSA rank 2025 | 10 of 48 | 10 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 165 | s2-wgi-ranks | WGI Rule of Law SSA rank 2005 | 7 of 47 | 7 of 47 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 166 | s2-wgi-ranks / page | WGI Rule of Law CIV SSA rank 2025 | 17 of 48 | 17 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 167 | s2-wgi-ranks / page | WGI Rule of Law GHA SSA rank 2025 | 8 of 48 | 8 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 168 | s2-wgi-ranks / page | WGI Rule of Law MLI SSA rank 2025 | 34 of 48 | 34 of 48 | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 |  |
| 169 | s2 page / s2-wgi-rule-of-law takeaway | RL best regional rank year since 2005 | 2005 (7 of 47) | [2005] (7) | data/raw/wgi/GOV_WGI_RL.EST/API_GOV_WGI_RL.EST_DS3_en_csv_v2_25527.csv | match | 1 | {2005: (7, 47), 2006: (12, 47), 2007: (11, 47), 2008: (11, 47), 2009: (12, 47), 2010: (12, 47), 2011: (11, 48), 2012: (9, 48), 2013: (9, 48), 2014: (9, 48), ... |
| 170 | s2-wgi-rule-of-law | All 16 series (score 2005-2025, SSF = our mean) | 336 pts | 336 match | data/raw/wgi/GOV_WGI_RL.SC/API_GOV_WGI_RL.SC_DS3_en_csv_v2_63711.csv | match | 336 | [] |
| 171 | s2-wgi-ranks | WGI Control of Corruption estimate 2025 | 0.15 | 0.1501 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 172 | s2-wgi-ranks / page / home / index-ranks | WGI Control of Corruption score 2025 | 51.1 | 51.071 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv_v2_63683.csv | match | 1 |  |
| 173 | s2-wgi-ranks / page | WGI Control of Corruption SSA average score 2025 (n=48) | 34.1 | 34.052 | data/raw/wgi/GOV_WGI_CC.SC/API_GOV_WGI_CC.SC_DS3_en_csv_v2_63683.csv | match | 1 |  |
| 174 | s2-wgi-ranks / page / home / index-ranks | WGI Control of Corruption global rank 2025 | 88 of 215 | 88 of 215 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 175 | s2-wgi-ranks / page / home / index-ranks | WGI Control of Corruption SSA rank 2025 | 6 of 48 | 6 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 176 | s2-wgi-ranks | WGI Control of Corruption SSA rank 2005 | 8 of 47 | 8 of 47 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 177 | s2-wgi-ranks / page | WGI Control of Corruption CIV SSA rank 2025 | 13 of 48 | 13 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 178 | s2-wgi-ranks / page | WGI Control of Corruption GHA SSA rank 2025 | 9 of 48 | 9 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 179 | s2-wgi-ranks / page | WGI Control of Corruption MLI SSA rank 2025 | 28 of 48 | 28 of 48 | data/raw/wgi/GOV_WGI_CC.EST/API_GOV_WGI_CC.EST_DS3_en_csv_v2_10102.csv | match | 1 |  |
| 180 | s2-wgi-radar | All radar values (16 series x 6 dims) | 96 pts | 96 match | data/raw/wgi/GOV_WGI_*.SC | match | 96 | [] |
| 181 | s2 page / s2-wgi-radar takeaway | WGI dims with SEN above SSA average 2025 | 6 of 6 | 6 of 6 | data/raw/wgi/GOV_WGI_*.SC | match | 1 |  |
| 182 | s2 page / s2-wgi-radar takeaway | Dims where SEN beats all 3 peers | GE, CC | ['GE', 'CC'] | data/raw/wgi/GOV_WGI_*.SC | match | 1 |  |
| 183 | s2-cpi-ranks | CPI 2012 SEN score | 36.0 | 36.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 184 | s2-cpi-ranks | CPI 2012 CI low | 33.0 | 33.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 185 | s2-cpi-ranks | CPI 2012 CI high | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 186 | s2-cpi-ranks | CPI 2012 SSA average | 33.0 | 33.3 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 187 | s2-cpi-ranks | CPI 2012 global rank | 94 of 176 | 94 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 188 | s2-cpi-ranks | CPI 2012 SSA rank | 16 of 47 | 16 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 189 | s2-cpi-ranks | CPI 2012 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 190 | s2-cpi-ranks | CPI 2013 SEN score | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 191 | s2-cpi-ranks | CPI 2013 CI low | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 192 | s2-cpi-ranks | CPI 2013 CI high | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 193 | s2-cpi-ranks | CPI 2013 SSA average | 32.0 | 32.04 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 194 | s2-cpi-ranks | CPI 2013 global rank | 77 of 177 | 77 of 177 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 195 | s2-cpi-ranks | CPI 2013 SSA rank | 11 of 48 | 11 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 196 | s2-cpi-ranks | CPI 2013 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 197 | s2-cpi-ranks | CPI 2014 SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 198 | s2-cpi-ranks | CPI 2014 CI low | 39.0 | 39.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 199 | s2-cpi-ranks | CPI 2014 CI high | 47.0 | 47.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 200 | s2-cpi-ranks | CPI 2014 SSA average | 33.0 | 32.7 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 201 | s2-cpi-ranks | CPI 2014 global rank | 69 of 175 | 69 of 175 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 202 | s2-cpi-ranks | CPI 2014 SSA rank | 10 of 47 | 10 of 47 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 203 | s2-cpi-ranks | CPI 2014 number of sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 204 | s2-cpi-ranks | CPI 2015 SEN score | 44.0 | 44.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 205 | s2-cpi-ranks | CPI 2015 CI low | 40.0 | 40.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 206 | s2-cpi-ranks | CPI 2015 CI high | 48.0 | 48.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 207 | s2-cpi-ranks | CPI 2015 SSA average | 32.0 | 32.26 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 208 | s2-cpi-ranks | CPI 2015 global rank | 61 of 168 | 61 of 168 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 209 | s2-cpi-ranks | CPI 2015 SSA rank | 8 of 46 | 8 of 46 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 210 | s2-cpi-ranks | CPI 2015 number of sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 211 | s2-cpi-ranks | CPI 2016 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 212 | s2-cpi-ranks | CPI 2016 CI low | 40.0 | 40.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 213 | s2-cpi-ranks | CPI 2016 CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 214 | s2-cpi-ranks | CPI 2016 SSA average | 31.0 | 31.49 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 215 | s2-cpi-ranks | CPI 2016 global rank | 64 of 176 | 64 of 176 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 216 | s2-cpi-ranks | CPI 2016 SSA rank | 7 of 45 | 7 of 45 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 217 | s2-cpi-ranks | CPI 2016 number of sources | 8.0 | 8.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 218 | s2-cpi-ranks | CPI 2017 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 219 | s2-cpi-ranks | CPI 2017 CI low | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 220 | s2-cpi-ranks | CPI 2017 CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 221 | s2-cpi-ranks | CPI 2017 SSA average | 32.0 | 32.04 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 222 | s2-cpi-ranks | CPI 2017 global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 223 | s2-cpi-ranks | CPI 2017 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 224 | s2-cpi-ranks | CPI 2017 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 225 | s2-cpi-ranks | CPI 2018 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 226 | s2-cpi-ranks | CPI 2018 CI low | 41.0 | 41.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 227 | s2-cpi-ranks | CPI 2018 CI high | 49.0 | 49.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 228 | s2-cpi-ranks | CPI 2018 SSA average | 32.0 | 32.27 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 229 | s2-cpi-ranks | CPI 2018 global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 230 | s2-cpi-ranks | CPI 2018 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 231 | s2-cpi-ranks | CPI 2018 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 232 | s2-cpi-ranks | CPI 2019 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 233 | s2-cpi-ranks | CPI 2019 CI low | 42.0 | 41.62 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 234 | s2-cpi-ranks | CPI 2019 CI high | 48.0 | 48.38 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 235 | s2-cpi-ranks | CPI 2019 SSA average | 32.0 | 32.29 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 236 | s2-cpi-ranks | CPI 2019 global rank | 66 of 180 | 66 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 237 | s2-cpi-ranks | CPI 2019 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 238 | s2-cpi-ranks | CPI 2019 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 239 | s2-cpi-ranks | CPI 2020 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 240 | s2-cpi-ranks | CPI 2020 CI low | 43.0 | 42.82 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 241 | s2-cpi-ranks | CPI 2020 CI high | 47.0 | 47.18 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 242 | s2-cpi-ranks | CPI 2020 SSA average | 32.0 | 32.42 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 243 | s2-cpi-ranks | CPI 2020 global rank | 67 of 180 | 67 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 244 | s2-cpi-ranks | CPI 2020 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 245 | s2-cpi-ranks | CPI 2020 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 246 | s2-cpi-ranks | CPI 2021 SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 247 | s2-cpi-ranks | CPI 2021 CI low | 41.0 | 40.78 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 248 | s2-cpi-ranks | CPI 2021 CI high | 45.0 | 45.22 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 249 | s2-cpi-ranks | CPI 2021 SSA average | 33.0 | 32.56 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 250 | s2-cpi-ranks | CPI 2021 global rank | 73 of 180 | 73 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 251 | s2-cpi-ranks | CPI 2021 SSA rank | 9 of 48 | 9 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 252 | s2-cpi-ranks | CPI 2021 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 253 | s2-cpi-ranks | CPI 2022 SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 254 | s2-cpi-ranks | CPI 2022 CI low | 41.0 | 40.71 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 255 | s2-cpi-ranks | CPI 2022 CI high | 45.0 | 45.29 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 256 | s2-cpi-ranks | CPI 2022 SSA average | 32.0 | 32.44 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 257 | s2-cpi-ranks | CPI 2022 global rank | 72 of 180 | 72 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 258 | s2-cpi-ranks | CPI 2022 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 259 | s2-cpi-ranks | CPI 2022 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 260 | s2-cpi-ranks | CPI 2023 SEN score | 43.0 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 261 | s2-cpi-ranks | CPI 2023 CI low | 41.0 | 40.79 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 262 | s2-cpi-ranks | CPI 2023 CI high | 45.0 | 45.21 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 263 | s2-cpi-ranks | CPI 2023 SSA average | 33.0 | 32.88 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 264 | s2-cpi-ranks | CPI 2023 global rank | 70 of 180 | 70 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 265 | s2-cpi-ranks | CPI 2023 SSA rank | 8 of 48 | 8 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 266 | s2-cpi-ranks | CPI 2023 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 267 | s2-cpi-ranks | CPI 2024 SEN score | 45.0 | 45.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 268 | s2-cpi-ranks | CPI 2024 CI low | 43.0 | 42.68 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 269 | s2-cpi-ranks | CPI 2024 CI high | 47.0 | 47.32 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 270 | s2-cpi-ranks | CPI 2024 SSA average | 33.0 | 32.54 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 271 | s2-cpi-ranks | CPI 2024 global rank | 69 of 180 | 69 of 180 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 272 | s2-cpi-ranks | CPI 2024 SSA rank | 7 of 48 | 7 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 273 | s2-cpi-ranks | CPI 2024 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 274 | s2-cpi-ranks | CPI 2025 SEN score | 46.0 | 46.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 275 | s2-cpi-ranks | CPI 2025 CI low | 44.0 | 44.07 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 276 | s2-cpi-ranks | CPI 2025 CI high | 48.0 | 47.93 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 277 | s2-cpi-ranks | CPI 2025 SSA average | 32.0 | 32.1 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 278 | s2-cpi-ranks | CPI 2025 global rank | 65 of 182 | 65 of 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 279 | s2-cpi-ranks | CPI 2025 SSA rank | 6 of 48 | 6 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 280 | s2-cpi-ranks | CPI 2025 number of sources | 9.0 | 9.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 281 | s2-cpi-ranks note | Our CPI ranks equal TI published ranks (SEN, all years) | 0 differences | 0 differences | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 282 | s2 page / s2-cpi-trend note | Number of countries scored, min to max 2012-2025 | 168 to 182 | 168 to 182 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 2 |  |
| 283 | s2-cpi-trend note | SEN 2025 90% CI exact | 44.1 to 47.9 | 44.1 to 47.9 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 2 |  |
| 284 | s2 page | CPI reached 44 by 2015 and stayed 43-46 since | 44; 43-46 | 44; 43-46 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 3 |  |
| 285 | s2 page / s2-cpi-trend / takeaways | CPI 2025 CIV score | 43 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 286 | s2 page / takeaways | CPI 2025 CIV SSA rank | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 287 | s2 page / s2-cpi-trend / takeaways | CPI 2025 GHA score | 43 | 43.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 288 | s2 page / takeaways | CPI 2025 GHA SSA rank | 10 of 48 | 10 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 289 | s2 page / s2-cpi-trend / takeaways | CPI 2025 MLI score | 28 | 28.0 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 290 | s2 page / takeaways | CPI 2025 MLI SSA rank | 27 of 48 | 27 of 48 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 291 | s2-cpi-ranks takeaway | Best SSA rank 2012-2025 | 6 of 48 (2025) | 6 | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 1 |  |
| 292 | s2-cpi-trend | All 16 series 2012-2025 | 224 pts | 224 match | data/raw/ti_cpi/CPI2025_Results.xlsx | match | 224 | [] |
| 293 | s2-lpi-ranks | LPI 2018 Overall LPI SEN score | 2.25 | 2.2524 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 294 | s2-lpi-ranks | LPI 2018 Overall LPI SSA average (n=39) | 2.45 | 2.449 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 295 | s2-lpi-ranks / page | LPI 2018 Overall LPI global rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 296 | s2-lpi-ranks / page | LPI 2018 Overall LPI SSA rank | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 297 | s2-lpi-ranks / page | LPI 2018 Overall LPI CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 298 | s2-lpi-ranks / page | LPI 2018 Overall LPI GHA SSA rank | 13 of 39 | 13 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 299 | s2-lpi-ranks / page | LPI 2018 Overall LPI MLI SSA rank | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 300 | s2-lpi-ranks | LPI 2018 Customs SEN score | 2.17 | 2.1692 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 301 | s2-lpi-ranks | LPI 2018 Customs SSA average (n=39) | 2.27 | 2.2655 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 302 | s2-lpi-ranks / page | LPI 2018 Customs global rank | 130 of 160 | 130 of 160 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 303 | s2-lpi-ranks / page | LPI 2018 Customs SSA rank | 23 of 39 | 23 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 304 | s2-lpi-ranks / page | LPI 2018 Customs CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 305 | s2-lpi-ranks / page | LPI 2018 Customs GHA SSA rank | 11 of 39 | 11 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 306 | s2-lpi-ranks / page | LPI 2018 Customs MLI SSA rank | 24 of 39 | 24 of 39 | data/raw/lpi/LP.LPI.CUST.XQ_source66.json | match | 1 |  |
| 307 | s2-lpi-ranks | LPI 2018 Infrastructure SEN score | 2.22 | 2.2243 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 308 | s2-lpi-ranks | LPI 2018 Infrastructure SSA average (n=39) | 2.2 | 2.203 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 309 | s2-lpi-ranks / page | LPI 2018 Infrastructure global rank | 118 of 160 | 118 of 160 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 310 | s2-lpi-ranks / page | LPI 2018 Infrastructure SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 311 | s2-lpi-ranks / page | LPI 2018 Infrastructure CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 312 | s2-lpi-ranks / page | LPI 2018 Infrastructure GHA SSA rank | 9 of 39 | 9 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 313 | s2-lpi-ranks / page | LPI 2018 Infrastructure MLI SSA rank | 14 of 39 | 14 of 39 | data/raw/lpi/LP.LPI.INFR.XQ_source66.json | match | 1 |  |
| 314 | s2-lpi-ranks | LPI 2018 International shipments SEN score | 2.36 | 2.3634 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 315 | s2-lpi-ranks | LPI 2018 International shipments SSA average (n=39) | 2.52 | 2.5215 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 316 | s2-lpi-ranks / page | LPI 2018 International shipments global rank | 128 of 160 | 128 of 160 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 317 | s2-lpi-ranks / page | LPI 2018 International shipments SSA rank | 25 of 39 | 25 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 318 | s2-lpi-ranks / page | LPI 2018 International shipments CIV SSA rank | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 319 | s2-lpi-ranks / page | LPI 2018 International shipments GHA SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 320 | s2-lpi-ranks / page | LPI 2018 International shipments MLI SSA rank | 12 of 39 | 12 of 39 | data/raw/lpi/LP.LPI.ITRN.XQ_source66.json | match | 1 |  |
| 321 | s2-lpi-ranks | LPI 2018 Logistics competence SEN score | 2.11 | 2.1066 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 322 | s2-lpi-ranks | LPI 2018 Logistics competence SSA average (n=39) | 2.39 | 2.3897 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 323 | s2-lpi-ranks / page | LPI 2018 Logistics competence global rank | 149 of 160 | 149 of 160 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 324 | s2-lpi-ranks / page | LPI 2018 Logistics competence SSA rank | 32 of 39 | 32 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 325 | s2-lpi-ranks / page | LPI 2018 Logistics competence CIV SSA rank | 1 of 39 | 1 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 326 | s2-lpi-ranks / page | LPI 2018 Logistics competence GHA SSA rank | 10 of 39 | 10 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 327 | s2-lpi-ranks / page | LPI 2018 Logistics competence MLI SSA rank | 17 of 39 | 17 of 39 | data/raw/lpi/LP.LPI.LOGS.XQ_source66.json | match | 1 |  |
| 328 | s2-lpi-ranks | LPI 2018 Tracking and tracing SEN score | 2.11 | 2.1066 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 329 | s2-lpi-ranks | LPI 2018 Tracking and tracing SSA average (n=39) | 2.5 | 2.5041 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 330 | s2-lpi-ranks / page | LPI 2018 Tracking and tracing global rank | 150 of 160 | 150 of 160 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 331 | s2-lpi-ranks / page | LPI 2018 Tracking and tracing SSA rank | 33 of 39 | 33 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 332 | s2-lpi-ranks / page | LPI 2018 Tracking and tracing CIV SSA rank | 2 of 39 | 2 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 333 | s2-lpi-ranks / page | LPI 2018 Tracking and tracing GHA SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 334 | s2-lpi-ranks / page | LPI 2018 Tracking and tracing MLI SSA rank | 3 of 39 | 3 of 39 | data/raw/lpi/LP.LPI.TRAC.XQ_source66.json | match | 1 |  |
| 335 | s2-lpi-ranks | LPI 2018 Timeliness SEN score | 2.52 | 2.5184 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 336 | s2-lpi-ranks | LPI 2018 Timeliness SSA average (n=39) | 2.77 | 2.7721 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 337 | s2-lpi-ranks / page | LPI 2018 Timeliness global rank | 145 of 160 | 145 of 160 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 338 | s2-lpi-ranks / page | LPI 2018 Timeliness SSA rank | 31 of 39 | 31 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 339 | s2-lpi-ranks / page | LPI 2018 Timeliness CIV SSA rank | 5 of 39 | 5 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 340 | s2-lpi-ranks / page | LPI 2018 Timeliness GHA SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 341 | s2-lpi-ranks / page | LPI 2018 Timeliness MLI SSA rank | 18 of 39 | 18 of 39 | data/raw/lpi/LP.LPI.TIME.XQ_source66.json | match | 1 |  |
| 342 | s2 page / s2-lpi-ranks takeaway | LPI components below SSA average 2018 | 5 of 6 | 5 of 6 | data/raw/lpi/LP.LPI.*.XQ | match | 1 |  |
| 343 | s2-lpi-components | All bars (15 series x 7 measures) | 105 pts | 105 match | data/raw/lpi/LP.LPI.*.XQ | match | 105 | [] |
| 344 | s2 page / s2-lpi-components note | SEN 2018 LPI rank range (LB, UB) | 115 to 159 | 115.0 to 159.0 | data/raw/lpi/LP.LPI.OVRL.RK.LB/UB | match | 2 |  |
| 345 | s2 page / s2-lpi-trend note | LPI 2007 global rank | 101 of 150 | 101 of 150 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 346 | s2-lpi-trend note | LPI 2007 SSA rank | 16 of 39 | 16 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 347 | s2 page / s2-lpi-trend note | LPI 2010 global rank | 58 of 155 | 58 of 155 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 348 | s2-lpi-trend note | LPI 2010 SSA rank | 2 of 36 | 2 of 36 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 349 | s2 page / s2-lpi-trend note | LPI 2012 global rank | 110 of 155 | 110 of 155 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 350 | s2-lpi-trend note | LPI 2012 SSA rank | 17 of 38 | 17 of 38 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 351 | s2 page / s2-lpi-trend note | LPI 2014 global rank | 101 of 160 | 101 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 352 | s2-lpi-trend note | LPI 2014 SSA rank | 11 of 42 | 11 of 42 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 353 | s2 page / s2-lpi-trend note | LPI 2016 global rank | 132 of 160 | 132 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 354 | s2-lpi-trend note | LPI 2016 SSA rank | 26 of 40 | 26 of 40 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 355 | s2 page / s2-lpi-trend note | LPI 2018 global rank | 141 of 160 | 141 of 160 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 356 | s2-lpi-trend note | LPI 2018 SSA rank | 28 of 39 | 28 of 39 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 357 | s2 page / s2-lpi-trend | LPI 2010 SEN score (peak) | 2.86 | 2.8631 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 358 | s2 page / s2-lpi-trend | SEN peak 2010 and lowest 2018 in 6 editions | 2010 peak, 2018 lowest | max 2010, min 2018 | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 1 |  |
| 359 | s2-lpi-trend note | LPI 2023 coverage: economies, SSA; SEN absent | 139, 26, absent | 139, 26, absent | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 3 |  |
| 360 | s2-lpi-trend | All 15 series by edition | 98 pts | 98 match | data/raw/lpi/LP.LPI.OVRL.XQ_source66.json | match | 98 | [] |
| 361 | s2-bready-topics / page / home | B-READY Pillar 1: Regulatory Framework SEN score (2025) | 67.4 | 67.423 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 362 | s2-bready-topics / page | B-READY Pillar 1: Regulatory Framework SSA average (n=27) | 60.4 | 60.353 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 363 | s2-bready-topics / page | B-READY Pillar 1: Regulatory Framework all-economy average (n=100) | 66.3 | 66.292 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 364 | s2-bready-topics / page / home | B-READY Pillar 1: Regulatory Framework global rank | 48 of 100 | 48 of 100 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 365 | s2-bready-topics / page / home | B-READY Pillar 1: Regulatory Framework SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 366 | s2-bready-topics | B-READY Pillar 1: Regulatory Framework CIV score | 68.5 | 68.46 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 367 | s2-bready-topics | B-READY Pillar 1: Regulatory Framework GHA score | 68.9 | 68.877 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 368 | s2-bready-topics | B-READY Pillar 1: Regulatory Framework MLI score | 66.0 | 65.992 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 1 |  |
| 369 | s2-bready-topics / page / home | B-READY Pillar 2: Public Services SEN score (2025) | 44.0 | 44.001 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 370 | s2-bready-topics / page | B-READY Pillar 2: Public Services SSA average (n=27) | 38.9 | 38.924 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 371 | s2-bready-topics / page | B-READY Pillar 2: Public Services all-economy average (n=100) | 53.8 | 53.825 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 372 | s2-bready-topics / page / home | B-READY Pillar 2: Public Services global rank | 70 of 100 | 70 of 100 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 373 | s2-bready-topics / page / home | B-READY Pillar 2: Public Services SSA rank | 10 of 27 | 10 of 27 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 374 | s2-bready-topics | B-READY Pillar 2: Public Services CIV score | 46.9 | 46.943 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 375 | s2-bready-topics | B-READY Pillar 2: Public Services GHA score | 50.0 | 49.994 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 376 | s2-bready-topics | B-READY Pillar 2: Public Services MLI score | 35.4 | 35.401 | data/raw/wdi/IC.BRE.P2.PS/API_IC.BRE.P2.PS_DS2_en_csv_v2_60019.csv | match | 1 |  |
| 377 | s2-bready-topics / page / home | B-READY Pillar 3: Operational Efficiency SEN score (2025) | 56.7 | 56.736 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 378 | s2-bready-topics / page | B-READY Pillar 3: Operational Efficiency SSA average (n=27) | 51.7 | 51.728 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 379 | s2-bready-topics / page | B-READY Pillar 3: Operational Efficiency all-economy average (n=100) | 59.9 | 59.877 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 380 | s2-bready-topics / page / home | B-READY Pillar 3: Operational Efficiency global rank | 61 of 100 | 61 of 100 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 381 | s2-bready-topics / page / home | B-READY Pillar 3: Operational Efficiency SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 382 | s2-bready-topics | B-READY Pillar 3: Operational Efficiency CIV score | 47.9 | 47.897 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 383 | s2-bready-topics | B-READY Pillar 3: Operational Efficiency GHA score | 51.7 | 51.725 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 384 | s2-bready-topics | B-READY Pillar 3: Operational Efficiency MLI score | 47.5 | 47.513 | data/raw/wdi/IC.BRE.P3.OE/API_IC.BRE.P3.OE_DS2_en_csv_v2_57495.csv | match | 1 |  |
| 385 | s2-bready-topics / page / home | B-READY Topic: Business Entry SEN score (2025) | 58.6 | 58.558 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 386 | s2-bready-topics / page | B-READY Topic: Business Entry SSA average (n=27) | 60.9 | 60.857 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 387 | s2-bready-topics / page | B-READY Topic: Business Entry all-economy average (n=100) | 71.8 | 71.83 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 388 | s2-bready-topics / page / home | B-READY Topic: Business Entry global rank | 77 of 100 | 77 of 100 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 389 | s2-bready-topics / page / home | B-READY Topic: Business Entry SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 390 | s2-bready-topics | B-READY Topic: Business Entry CIV score | 69.7 | 69.695 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 391 | s2-bready-topics | B-READY Topic: Business Entry GHA score | 69.2 | 69.207 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 392 | s2-bready-topics | B-READY Topic: Business Entry MLI score | 41.5 | 41.487 | data/raw/wdi/IC.BRE.BE.OS/API_IC.BRE.BE.OS_DS2_en_csv_v2_7838.csv | match | 1 |  |
| 393 | s2-bready-topics / page / home | B-READY Topic: Business Location SEN score (2025) | 49.1 | 49.13 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 394 | s2-bready-topics / page | B-READY Topic: Business Location SSA average (n=27) | 48.7 | 48.663 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 395 | s2-bready-topics / page | B-READY Topic: Business Location all-economy average (n=100) | 59.6 | 59.555 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 396 | s2-bready-topics / page / home | B-READY Topic: Business Location global rank | 74 of 100 | 74 of 100 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 397 | s2-bready-topics / page / home | B-READY Topic: Business Location SSA rank | 11 of 27 | 11 of 27 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 398 | s2-bready-topics | B-READY Topic: Business Location CIV score | 45.2 | 45.224 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 399 | s2-bready-topics | B-READY Topic: Business Location GHA score | 58.7 | 58.735 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 400 | s2-bready-topics | B-READY Topic: Business Location MLI score | 48.6 | 48.557 | data/raw/wdi/IC.BRE.BL.OS/API_IC.BRE.BL.OS_DS2_en_csv_v2_35450.csv | match | 1 |  |
| 401 | s2-bready-topics / page / home | B-READY Topic: Utility Services SEN score (2025) | 64.3 | 64.254 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 402 | s2-bready-topics / page | B-READY Topic: Utility Services SSA average (n=27) | 56.6 | 56.558 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 403 | s2-bready-topics / page | B-READY Topic: Utility Services all-economy average (n=100) | 70.5 | 70.523 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 404 | s2-bready-topics / page / home | B-READY Topic: Utility Services global rank | 67 of 100 | 67 of 100 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 405 | s2-bready-topics / page / home | B-READY Topic: Utility Services SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 406 | s2-bready-topics | B-READY Topic: Utility Services CIV score | 65.7 | 65.742 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 407 | s2-bready-topics | B-READY Topic: Utility Services GHA score | 65.2 | 65.217 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 408 | s2-bready-topics | B-READY Topic: Utility Services MLI score | 62.4 | 62.384 | data/raw/wdi/IC.BRE.US.OS/API_IC.BRE.US.OS_DS2_en_csv_v2_62558.csv | match | 1 |  |
| 409 | s2-bready-topics / page / home | B-READY Topic: Labor SEN score (2025) | 70.9 | 70.89 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 410 | s2-bready-topics / page | B-READY Topic: Labor SSA average (n=27) | 61.5 | 61.523 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 411 | s2-bready-topics / page | B-READY Topic: Labor all-economy average (n=100) | 65.2 | 65.245 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 412 | s2-bready-topics / page / home | B-READY Topic: Labor global rank | 22 of 100 | 22 of 100 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 413 | s2-bready-topics / page / home | B-READY Topic: Labor SSA rank | 4 of 27 | 4 of 27 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 414 | s2-bready-topics | B-READY Topic: Labor CIV score | 70.8 | 70.774 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 415 | s2-bready-topics | B-READY Topic: Labor GHA score | 71.5 | 71.466 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 416 | s2-bready-topics | B-READY Topic: Labor MLI score | 57.0 | 57.017 | data/raw/wdi/IC.BRE.LB.OS/API_IC.BRE.LB.OS_DS2_en_csv_v2_62546.csv | match | 1 |  |
| 417 | s2-bready-topics / page / home | B-READY Topic: Financial Services SEN score (2025) | 65.8 | 65.818 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 418 | s2-bready-topics / page | B-READY Topic: Financial Services SSA average (n=27) | 58.5 | 58.512 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 419 | s2-bready-topics / page | B-READY Topic: Financial Services all-economy average (n=100) | 69.0 | 68.962 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 420 | s2-bready-topics / page / home | B-READY Topic: Financial Services global rank | 69 of 100 | 69 of 100 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 421 | s2-bready-topics / page / home | B-READY Topic: Financial Services SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 422 | s2-bready-topics | B-READY Topic: Financial Services CIV score | 56.2 | 56.209 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 423 | s2-bready-topics | B-READY Topic: Financial Services GHA score | 72.0 | 72.02 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 424 | s2-bready-topics | B-READY Topic: Financial Services MLI score | 60.1 | 60.081 | data/raw/wdi/IC.BRE.FS.OS/API_IC.BRE.FS.OS_DS2_en_csv_v2_13007.csv | match | 1 |  |
| 425 | s2-bready-topics / page / home | B-READY Topic: International Trade SEN score (2025) | 55.3 | 55.307 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 426 | s2-bready-topics / page | B-READY Topic: International Trade SSA average (n=27) | 47.2 | 47.17 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 427 | s2-bready-topics / page | B-READY Topic: International Trade all-economy average (n=100) | 59.0 | 59.001 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 428 | s2-bready-topics / page / home | B-READY Topic: International Trade global rank | 59 of 100 | 59 of 100 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 429 | s2-bready-topics / page / home | B-READY Topic: International Trade SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 430 | s2-bready-topics | B-READY Topic: International Trade CIV score | 41.0 | 40.964 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 431 | s2-bready-topics | B-READY Topic: International Trade GHA score | 53.5 | 53.476 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 432 | s2-bready-topics | B-READY Topic: International Trade MLI score | 54.0 | 54.049 | data/raw/wdi/IC.BRE.IT.OS/API_IC.BRE.IT.OS_DS2_en_csv_v2_3679.csv | match | 1 |  |
| 433 | s2-bready-topics / page / home | B-READY Topic: Taxation SEN score (2025) | 54.2 | 54.167 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 434 | s2-bready-topics / page | B-READY Topic: Taxation SSA average (n=27) | 48.3 | 48.257 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 435 | s2-bready-topics / page | B-READY Topic: Taxation all-economy average (n=100) | 54.0 | 53.965 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 436 | s2-bready-topics / page / home | B-READY Topic: Taxation global rank | 54 of 100 | 54 of 100 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 437 | s2-bready-topics / page / home | B-READY Topic: Taxation SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 438 | s2-bready-topics | B-READY Topic: Taxation CIV score | 52.0 | 51.992 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 439 | s2-bready-topics | B-READY Topic: Taxation GHA score | 50.4 | 50.399 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 440 | s2-bready-topics | B-READY Topic: Taxation MLI score | 54.1 | 54.084 | data/raw/wdi/IC.BRE.TX.OS/API_IC.BRE.TX.OS_DS2_en_csv_v2_10532.csv | match | 1 |  |
| 441 | s2-bready-topics / page / home | B-READY Topic: Dispute Resolution SEN score (2025) | 45.6 | 45.633 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 442 | s2-bready-topics / page | B-READY Topic: Dispute Resolution SSA average (n=27) | 43.3 | 43.278 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 443 | s2-bready-topics / page | B-READY Topic: Dispute Resolution all-economy average (n=100) | 52.6 | 52.635 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 444 | s2-bready-topics / page / home | B-READY Topic: Dispute Resolution global rank | 66 of 100 | 66 of 100 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 445 | s2-bready-topics / page / home | B-READY Topic: Dispute Resolution SSA rank | 8 of 27 | 8 of 27 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 446 | s2-bready-topics | B-READY Topic: Dispute Resolution CIV score | 50.4 | 50.352 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 447 | s2-bready-topics | B-READY Topic: Dispute Resolution GHA score | 47.9 | 47.892 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 448 | s2-bready-topics | B-READY Topic: Dispute Resolution MLI score | 37.3 | 37.289 | data/raw/wdi/IC.BRE.DR.OS/API_IC.BRE.DR.OS_DS2_en_csv_v2_62537.csv | match | 1 |  |
| 449 | s2-bready-topics / page / home | B-READY Topic: Market Competition SEN score (2025) | 43.9 | 43.898 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 450 | s2-bready-topics / page | B-READY Topic: Market Competition SSA average (n=27) | 38.7 | 38.705 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 451 | s2-bready-topics / page | B-READY Topic: Market Competition all-economy average (n=100) | 50.0 | 50.03 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 452 | s2-bready-topics / page / home | B-READY Topic: Market Competition global rank | 64 of 100 | 64 of 100 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 453 | s2-bready-topics / page / home | B-READY Topic: Market Competition SSA rank | 7 of 27 | 7 of 27 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 454 | s2-bready-topics | B-READY Topic: Market Competition CIV score | 43.2 | 43.191 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 455 | s2-bready-topics | B-READY Topic: Market Competition GHA score | 34.3 | 34.339 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 456 | s2-bready-topics | B-READY Topic: Market Competition MLI score | 39.1 | 39.102 | data/raw/wdi/IC.BRE.MC.OS/API_IC.BRE.MC.OS_DS2_en_csv_v2_28189.csv | match | 1 |  |
| 457 | s2-bready-topics / page / home | B-READY Topic: Business Insolvency SEN score (2025) | 52.9 | 52.878 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 458 | s2-bready-topics / page | B-READY Topic: Business Insolvency SSA average (n=27) | 39.8 | 39.826 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 459 | s2-bready-topics / page | B-READY Topic: Business Insolvency all-economy average (n=100) | 48.2 | 48.232 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 460 | s2-bready-topics / page / home | B-READY Topic: Business Insolvency global rank | 42 of 100 | 42 of 100 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 461 | s2-bready-topics / page / home | B-READY Topic: Business Insolvency SSA rank | 6 of 27 | 6 of 27 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 462 | s2-bready-topics | B-READY Topic: Business Insolvency CIV score | 50.2 | 50.192 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 463 | s2-bready-topics | B-READY Topic: Business Insolvency GHA score | 45.9 | 45.903 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 464 | s2-bready-topics | B-READY Topic: Business Insolvency MLI score | 42.3 | 42.303 | data/raw/wdi/IC.BRE.BI.OS/API_IC.BRE.BI.OS_DS2_en_csv_v2_3236.csv | match | 1 |  |
| 465 | s2-bready-topics / page / home | B-READY International Trade, pillar 1: regulations SEN score (2025) | 50.2 | 50.248 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 466 | s2-bready-topics / page | B-READY International Trade, pillar 1: regulations SSA average (n=27) | 50.3 | 50.341 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 467 | s2-bready-topics / page | B-READY International Trade, pillar 1: regulations all-economy average (n=100) | 63.4 | 63.43 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 468 | s2-bready-topics / page / home | B-READY International Trade, pillar 1: regulations global rank | 79 of 100 | 79 of 100 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 469 | s2-bready-topics / page / home | B-READY International Trade, pillar 1: regulations SSA rank | 14 of 27 | 14 of 27 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 470 | s2-bready-topics | B-READY International Trade, pillar 1: regulations CIV score | 48.7 | 48.745 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 471 | s2-bready-topics | B-READY International Trade, pillar 1: regulations GHA score | 56.2 | 56.201 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 472 | s2-bready-topics | B-READY International Trade, pillar 1: regulations MLI score | 67.8 | 67.784 | data/raw/wdi/IC.BRE.IT.P1/API_IC.BRE.IT.P1_DS2_en_csv_v2_62544.csv | match | 1 |  |
| 473 | s2-bready-topics / page / home | B-READY International Trade, pillar 2: public services SEN score (2025) | 56.7 | 56.663 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 474 | s2-bready-topics / page | B-READY International Trade, pillar 2: public services SSA average (n=27) | 42.7 | 42.661 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 475 | s2-bready-topics / page | B-READY International Trade, pillar 2: public services all-economy average (n=100) | 54.0 | 53.961 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 476 | s2-bready-topics / page / home | B-READY International Trade, pillar 2: public services global rank | 45 of 100 | 45 of 100 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 477 | s2-bready-topics / page / home | B-READY International Trade, pillar 2: public services SSA rank | 5 of 27 | 5 of 27 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 478 | s2-bready-topics | B-READY International Trade, pillar 2: public services CIV score | 50.4 | 50.397 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 479 | s2-bready-topics | B-READY International Trade, pillar 2: public services GHA score | 64.7 | 64.683 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 480 | s2-bready-topics | B-READY International Trade, pillar 2: public services MLI score | 38.0 | 37.988 | data/raw/wdi/IC.BRE.IT.P2/API_IC.BRE.IT.P2_DS2_en_csv_v2_62545.csv | match | 1 |  |
| 481 | s2-bready-topics / page / home | B-READY International Trade, pillar 3: efficiency of importing and exporting SEN score (2025) | 59.0 | 59.009 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 482 | s2-bready-topics / page | B-READY International Trade, pillar 3: efficiency of importing and exporting SSA average (n=27) | 48.5 | 48.507 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 483 | s2-bready-topics / page | B-READY International Trade, pillar 3: efficiency of importing and exporting all-economy average (n=100) | 59.6 | 59.613 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 484 | s2-bready-topics / page / home | B-READY International Trade, pillar 3: efficiency of importing and exporting global rank | 55 of 100 | 55 of 100 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 485 | s2-bready-topics / page / home | B-READY International Trade, pillar 3: efficiency of importing and exporting SSA rank | 9 of 27 | 9 of 27 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 486 | s2-bready-topics | B-READY International Trade, pillar 3: efficiency of importing and exporting CIV score | 23.8 | 23.75 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 487 | s2-bready-topics | B-READY International Trade, pillar 3: efficiency of importing and exporting GHA score | 39.5 | 39.544 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 488 | s2-bready-topics | B-READY International Trade, pillar 3: efficiency of importing and exporting MLI score | 56.4 | 56.375 | data/raw/wdi/IC.BRE.IT.P3/API_IC.BRE.IT.P3_DS2_en_csv_v2_62547.csv | match | 1 |  |
| 489 | s2-bready-pillars | All bars (11 series x 3 pillars) | 33 pts | 33 match | data/raw/wdi/IC.BRE.P* | match | 33 | [] |
| 490 | home / s2 page | B-READY covers N economies / SSA economies | 100 / 27 of 48 | 100 / 27 | data/raw/wdi/IC.BRE.P1.RF/API_IC.BRE.P1.RF_DS2_en_csv_v2_22412.csv | match | 2 |  |
| 491 | s2 page / s2-bready-topics takeaway | Best and worst regional topic | Labor 4 of 27; Business Entry 14 of 27 | Topic: Labor 4; Topic: Business Entry 14 | data/raw/wdi/IC.BRE.*.OS | match | 2 | {'Topic: Business Entry': 14, 'Topic: Business Location': 11, 'Topic: Utility Services': 8, 'Topic: Labor': 4, 'Topic: Financial Services': 9, 'Topic: Intern... |
| 492 | s2-doing-business | DB SEN score 2019 | 59.3 | 59.275 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 493 | s2-doing-business / page / home | DB SEN global rank (official) | 123 of 190 | 123 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 494 | s2-doing-business / page | DB SEN SSA rank (order of official ranks) | 16 of 48 | 16 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 495 | s2-doing-business | DB SEN TAB score 2019 | 60.9 | 60.852 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 496 | s2-doing-business / page | DB SEN TAB global rank | 142 of 190 | 142 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 497 | s2-doing-business / page | DB SEN TAB SSA rank | 22 of 48 | 22 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 498 | s2-doing-business | DB CIV score 2019 | 60.7 | 60.688 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 499 | s2-doing-business / page / home | DB CIV global rank (official) | 110 of 190 | 110 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 500 | s2-doing-business / page | DB CIV SSA rank (order of official ranks) | 11 of 48 | 11 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 501 | s2-doing-business | DB CIV TAB score 2019 | 52.4 | 52.443 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 502 | s2-doing-business / page | DB CIV TAB global rank | 163 of 190 | 163 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 503 | s2-doing-business / page | DB CIV TAB SSA rank | 30 of 48 | 30 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 504 | s2-doing-business | DB GHA score 2019 | 60.0 | 59.96 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 505 | s2-doing-business / page / home | DB GHA global rank (official) | 118 of 190 | 118 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 506 | s2-doing-business / page | DB GHA SSA rank (order of official ranks) | 13 of 48 | 13 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 507 | s2-doing-business | DB GHA TAB score 2019 | 54.8 | 54.839 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 508 | s2-doing-business / page | DB GHA TAB global rank | 158 of 190 | 158 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 509 | s2-doing-business / page | DB GHA TAB SSA rank | 28 of 48 | 28 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 510 | s2-doing-business | DB MLI score 2019 | 52.9 | 52.945 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 511 | s2-doing-business / page / home | DB MLI global rank (official) | 148 of 190 | 148 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 512 | s2-doing-business / page | DB MLI SSA rank (order of official ranks) | 23 of 48 | 23 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 513 | s2-doing-business | DB MLI TAB score 2019 | 73.3 | 73.3 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 514 | s2-doing-business / page | DB MLI TAB global rank | 95 of 190 | 95 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 515 | s2-doing-business / page | DB MLI TAB SSA rank | 7 of 48 | 7 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 516 | s2-doing-business | DB MUS score 2019 | 81.5 | 81.468 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 517 | s2-doing-business / page / home | DB MUS global rank (official) | 13 of 190 | 13 of 190 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 518 | s2-doing-business / page | DB MUS SSA rank (order of official ranks) | 1 of 48 | 1 of 48 | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 519 | s2-doing-business | DB MUS TAB score 2019 | 81.0 | 81.003 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 520 | s2-doing-business / page | DB MUS TAB global rank | 73 of 190 | 73 of 190 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 521 | s2-doing-business / page | DB MUS TAB SSA rank | 4 of 48 | 4 of 48 | data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json | match | 1 |  |
| 522 | s2-doing-business | DB SSA average score (n=48) | 51.8 | 51.846 | data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json | match | 1 |  |
| 523 | s2-doing-business | DB TAB SSA average score (n=48) | 53.6 | 53.552 | data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json | match | 1 |  |
| 524 | s2-doing-business | Best in SSA | Mauritius | MUS | data/raw/doing_business/IC.BUS.EASE.XQ.json | match | 1 |  |
| 525 | s2-index-ranks | Place-in-region label for 14 rows (rank / N quarters) | 14 labels | 14 consistent | derived from ranks | match | 14 | [] |
| 526 | s2 page / s2-index-ranks takeaway / takeaways | Top-quarter count of current measures; governance | 7 of 12; 6 of 7 | 7 of 12; 6 of 7 | derived from re-derived ranks | match | 2 |  |
| 527 | s2 page / takeaways | Worldwide: middle two quarters count; bottom quarter | 11 of 12; LPI | 11 of 12; ['Logistics Performance Index (not in the 2023 edition)'] | derived from re-derived ranks | match | 2 |  |
| 528 | s2 page / takeaways / home | GDP 2025, bn US$ | 37.0 | 37.007 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 529 | s2 page / takeaways / home | GDP PPP 2025, bn intl $ | 103.4 | 103.429 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 530 | s2 page / takeaways / home | GDP per person 2025, US$ | 1955 | 1954.71 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 531 | s2 page / takeaways / home | GDP per person PPP 2025, intl $ | 5463 | 5463.22 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 532 | s2-gdp-levels takeaway | GDP 2025 / 2005 (current US$) | 3.4 | 3.361 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 533 | s2-gdp-levels takeaway | PPP GDP / US$ GDP 2025 | 2.8 | 2.795 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 534 | s2 page / s2-gdp-peers takeaway | SEN GDP 2025 as % of CIV | 37 | 37.09 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 535 | s2 page / s2-gdp-peers takeaway | SEN GDP 2025 as % of GHA | 32 | 32.4 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 536 | s2 page / s2-gdp-peers takeaway | SEN GDP 2025 / MLI | 1.2 | 1.231 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 537 | s2 page / s2-gdp-levels note | Years US$ GDP fell while real GDP grew (2006-2025), each with a weaker CFA franc | 2009, 2010, 2012, 2015 | [2009, 2010, 2012, 2015]; CFA weaker in [2009, 2010, 2012, 2015] | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv + NY.GDP.MKTP.KD +... | match | 4 |  |
| 538 | s2-macro-ranks | GDP, bn current US$ 2024 SEN | 32.2 | 32.17 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 539 | s2-macro-ranks | GDP, bn current US$ 2024 SSF aggregate | 1989.9 | 1989.931 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 540 | s2-macro-ranks (+ chart rank fields, page, home) | GDP, bn current US$ 2024 global rank (1 = largest/richest) | 109 of 200 | 109 of 200 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 541 | s2-macro-ranks (+ chart rank fields, page, home) | GDP, bn current US$ 2024 SSA rank | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 1 |  |
| 542 | s2-macro-ranks | GDP PPP, bn intl $ 2024 SEN | 94.3 | 94.309 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 543 | s2-macro-ranks | GDP PPP, bn intl $ 2024 SSF aggregate | 7127.9 | 7127.868 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 544 | s2-macro-ranks (+ chart rank fields, page, home) | GDP PPP, bn intl $ 2024 global rank (1 = largest/richest) | 102 of 195 | 102 of 195 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 545 | s2-macro-ranks (+ chart rank fields, page, home) | GDP PPP, bn intl $ 2024 SSA rank | 14 of 46 | 14 of 46 | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 1 |  |
| 546 | s2-macro-ranks | GDP per capita US$ 2024 SEN | 1739 | 1738.73 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 547 | s2-macro-ranks | GDP per capita US$ 2024 SSF aggregate | 1543 | 1542.66 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 548 | s2-macro-ranks (+ chart rank fields, page, home) | GDP per capita US$ 2024 global rank (1 = largest/richest) | 168 of 200 | 168 of 200 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 549 | s2-macro-ranks (+ chart rank fields, page, home) | GDP per capita US$ 2024 SSA rank | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 550 | s2-macro-ranks | GDP per capita PPP 2024 SEN | 5097 | 5097.24 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 551 | s2-macro-ranks | GDP per capita PPP 2024 SSF aggregate | 5526 | 5525.75 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 552 | s2-macro-ranks (+ chart rank fields, page, home) | GDP per capita PPP 2024 global rank (1 = largest/richest) | 160 of 195 | 160 of 195 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 553 | s2-macro-ranks (+ chart rank fields, page, home) | GDP per capita PPP 2024 SSA rank | 20 of 46 | 20 of 46 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 554 | s2-gdp-peers note | GDP coverage 2024 vs 2025 (economies) | 200 vs 186 | 200 vs 186 | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 2 |  |
| 555 | s2-gdp-per-capita-ppp note / takeaways | PPP pc coverage 2024 vs 2025; economies without 2025; of them richer than SEN | 195 vs 185; 10; 9 | 195 vs 185; 10; 9 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 4 | ['ABW', 'AFG', 'ARE', 'BHS', 'BMU', 'CUW', 'CYM', 'FRO', 'LBN', 'TCA'] |
| 556 | s2 page / s2-gdp-per-capita-ppp takeaway | SEN PPP pc 2025 as % of SSF | 94 | 94.42 | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 557 | s2 page / s2-gdp-per-capita-ppp takeaway | PPP pc 2025 above MLI, below CIV and GHA | yes | True | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 1 |  |
| 558 | s2 page / s2-gdp-per-capita-usd takeaway | SSF GDP per person 2025 US$ | 1673 | 1673.07 | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 559 | s2 page / s2-gdp-per-capita-usd takeaway | Years SEN US$ pc above SSF (claim: every year since 2023) | 2023-2025 | [2023, 2024, 2025] | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 1 |  |
| 560 | s2 page / takeaways / home | Real GDP growth 2005-2025 % a year SEN | 4.4 | 4.436 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 561 | s2 page / takeaways / home | Real GDP growth 2005-2025 % a year SSF | 3.5 | 3.536 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 562 | s2 page / s2-real-growth takeaway | Real GDP growth 2005-2015 SEN | 3.5 | 3.523 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 563 | s2 page / s2-real-growth takeaway | Real GDP growth 2015-2025 SEN | 5.4 | 5.358 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 564 | s2 page / takeaways / home | Real GDP per person growth 2005-2025 SEN | 1.7 | 1.747 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 565 | s2-macro-ranks | Real GDP per person growth 2005-2025 SSF | 0.8 | 0.837 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 566 | s2 page / s2-real-growth takeaway | Population growth 2005-2025 SEN (about) | 2.6 | 2.643 | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 1 |  |
| 567 | s2-macro-ranks / s2-real-growth / page / home | Average real GDP growth 2005-2025 global rank (1 = fastest) | 45 of 183 | 45 of 183 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 568 | s2-macro-ranks / s2-real-growth / page / home | Average real GDP growth 2005-2025 SSA rank | 17 of 46 | 17 of 46 | data/raw/wdi/NY.GDP.MKTP.KD/API_NY.GDP.MKTP.KD_DS2_en_csv_v2_64.csv | match | 1 |  |
| 569 | s2-macro-ranks / s2-real-growth / page / home | Average real GDP per person growth 2005-2025 global rank (1 = fastest) | 89 of 183 | 89 of 183 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 570 | s2-macro-ranks / s2-real-growth / page / home | Average real GDP per person growth 2005-2025 SSA rank | 21 of 46 | 21 of 46 | data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv | match | 1 |  |
| 571 | s2 page / s2-macro-ranks | Real GDP growth 2025 SEN | 6.7 | 6.682 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 1 |  |
| 572 | s2-macro-ranks | Real GDP growth 2025 SSF | 4.1 | 4.139 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 1 |  |
| 573 | s2 page / s2-macro-ranks | Real GDP growth 2025 global rank | 20 of 186 | 20 of 186 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 1 |  |
| 574 | s2 page / s2-macro-ranks | Real GDP growth 2025 SSA rank | 7 of 46 | 7 of 46 | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 1 |  |
| 575 | s2-gdp-levels | GDP, current US$ | 21 pts | 21 match | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 21 | [] |
| 576 | s2-gdp-levels | GDP, PPP (current international $) | 21 pts | 21 match | data/raw/wdi/NY.GDP.MKTP.PP.CD/API_NY.GDP.MKTP.PP.CD_DS2_en_csv_v2_1784.csv | match | 21 | [] |
| 577 | s2-gdp-peers | All series points (15 series) | 315 pts | 315 match | data/raw/wdi/NY.GDP.MKTP.CD/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.csv | match | 315 | [] |
| 578 | s2-gdp-per-capita-usd | All series points (16 series) | 336 pts | 336 match | data/raw/wdi/NY.GDP.PCAP.CD/API_NY.GDP.PCAP.CD_DS2_en_csv_v2_1529.csv | match | 336 | [] |
| 579 | s2-gdp-per-capita-ppp | All series points (16 series) | 336 pts | 336 match | data/raw/wdi/NY.GDP.PCAP.PP.CD/API_NY.GDP.PCAP.PP.CD_DS2_en_csv_v2_1247.csv | match | 336 | [] |
| 580 | s2-real-growth | All series points (16 series) | 336 pts | 336 match | data/raw/wdi/NY.GDP.MKTP.KD.ZG/API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_207871.csv | match | 336 | [] |
| 581 | s2-poverty-300 / s2 page / takeaways / home | Poverty $3.00 (2021 PPP) SEN 2011 | 53.3 | 53.3 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 |  |
| 582 | s2-poverty-300 / s2 page / takeaways / home | Poverty $3.00 (2021 PPP) SEN 2018 | 19.1 | 19.1 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 |  |
| 583 | s2-poverty-300 / s2 page / takeaways / home | Poverty $3.00 (2021 PPP) SEN 2021 | 17.9 | 17.9 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 |  |
| 584 | s2-poverty-300 / s2 page / home | Poverty $3.00 (2021 PPP) SSF 2021 | 46.2 | 46.2 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 | SSF latest year 2024 |
| 585 | s2-poverty-300 / s2 page / home | Poverty $3.00 (2021 PPP) global rank (latest survey 2015+, 1 = least poor) | 114 of 151 | 114 of 151 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 |  |
| 586 | s2-poverty-300 / s2 page / home | Poverty $3.00 (2021 PPP) SSA rank | 11 of 44 | 11 of 44 | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 1 |  |
| 587 | s2-poverty-300 | All series points (5 series) | 43 pts | 43 match | data/raw/wdi/SI.POV.DDAY/API_SI.POV.DDAY_DS2_en_csv_v2_1487.csv | match | 43 | [] |
| 588 | s2-poverty-215 / s2 page / takeaways / home | Poverty $2.15 (2017 PPP) SEN 2011 | 41.0 | 41.0 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 |  |
| 589 | s2-poverty-215 / s2 page / takeaways / home | Poverty $2.15 (2017 PPP) SEN 2018 | 9.2 | 9.2 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 |  |
| 590 | s2-poverty-215 / s2 page / takeaways / home | Poverty $2.15 (2017 PPP) SEN 2021 | 9.9 | 9.9 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 |  |
| 591 | s2-poverty-215 / s2 page / home | Poverty $2.15 (2017 PPP) SSF 2019 | 36.7 | 36.7 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 | SSF latest year 2019 |
| 592 | s2-poverty-215 / s2 page / home | Poverty $2.15 (2017 PPP) global rank (latest survey 2015+, 1 = least poor) | 102 of 140 | 102 of 140 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 |  |
| 593 | s2-poverty-215 / s2 page / home | Poverty $2.15 (2017 PPP) SSA rank | 7 of 40 | 7 of 40 | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 1 |  |
| 594 | s2-poverty-215 | All series points (5 series) | 38 pts | 38 match | data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json | match | 38 | [] |
| 595 | s2-gini / s2 page / home | Gini SEN 2021 | 36.2 | 36.2 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 |  |
| 596 | s2-gini / s2 page | Gini SEN 2018 | 38.3 | 38.3 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 |  |
| 597 | s2-gini / s2 page / home | Gini SSA median (latest survey 2015+) | 38.4 | 38.35 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 | n=44 |
| 598 | s2-gini note | SSA economies with a Gini survey 2015+ | 44 | 44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 |  |
| 599 | s2-gini / s2 page / home | Gini global rank (1 = most equal) | 90 of 151 | 90 of 151 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 |  |
| 600 | s2-gini / s2 page / home | Gini SSA rank | 14 of 44 | 14 of 44 | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 1 |  |
| 601 | s2-gini | All series points (4 series) | 18 pts | 18 match | data/raw/wdi/SI.POV.GINI/API_SI.POV.GINI_DS2_en_csv_v2_1424.csv | match | 18 | [] |
| 602 | s3-composition-shift-table | 14 rows x (2003, 2013, 2024, change) | 56 numbers | 56 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 56 | [] |
| 603 | s3-export-structure | All series points (6 groups x 22 years) | 132 pts | 132 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 132 | [] |
| 604 | s3-import-structure | All series points (6 groups x 22 years) | 132 pts | 132 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 132 | [] |
| 605 | s3 page / takeaways / home | Export share 2024 Fuels and mining | 53.6 | 53.589 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 606 | s3 page / takeaways / home | Export share 2024 Agriculture and food | 17.9 | 17.917 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 607 | s3 page / takeaways / home | Export share 2024 Manufacturing | 12.9 | 12.91 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 608 | s3 page / takeaways / home | Export share 2024 Chemicals | 9.4 | 9.374 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 609 | s3 page / takeaways / home | Export share 2024 Fish | 6.2 | 6.181 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 610 | s3 page / takeaways / home | Fuels and mining export share 2003 | 13.0 | 12.951 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 611 | s3 page | Import share 2024 Manufacturing | 46.2 | 46.155 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 612 | s3 page | Import share 2024 Fuels (HS 27) | 26.8 | 26.841 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 613 | s3 page | Import share 2024 Agriculture and food | 19.1 | 19.109 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 614 | s3 page | Import share 2024 Chemicals | 6.3 | 6.27 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 615 | s3 page | Import manufacturing share 2003 | 44.1 | 44.147 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 616 | s3 page / takeaways / home | Goods exports 2024 BACI bn | 6.8 | 6.828 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 617 | s3 page / takeaways / home | Goods imports 2024 BACI bn | 14.2 | 14.166 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 618 | s3 page | HS 27 share of exports 2024 | 31.0 | 31.036 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 619 | s3 page | Other mining (excl fuels) share 2024 | 22.6 | 22.553 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 620 | s3 page | Chemicals + manufacturing share 2003 | 41.1 | 41.142 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 621 | s3 page | Chemicals + manufacturing share 2024 | 22.3 | 22.284 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 622 | s3 page | Fish share 2003 | 25.8 | 25.775 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 623 | s3 page | Chemicals share 2003 -> 2024 | 21.4 | 21.357 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 624 | s3 page / takeaways / home | Primary commodities share 2003 | 59.4 | 59.365 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 625 | s3 page / takeaways / home | Primary commodities share 2024 | 79.6 | 79.579 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 626 | s3 page / takeaways / home | Manufactures share 2003 | 40.6 | 40.635 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 627 | s3 page / takeaways / home | Manufactures share 2024 | 20.4 | 20.421 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 628 | s3-top-exports | 10 rows x (2024 value, shares 2003, 2013, 2024) and order | 40 numbers | 40 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 40 | [] |
| 629 | s3 page | s3-top-exports: top ten HS4 share 2024 | 67.0 | 67.036 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 630 | s3 page / takeaways / home | s3-top-exports: HS 2710 share 2024 | 17.2 | 17.219 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 631 | s3 page / takeaways / home | s3-top-exports: HS 2709 share 2024 | 13.5 | 13.454 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 632 | s3 page / takeaways / home | s3-top-exports: HS 7108 share 2024 | 12.0 | 12.05 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 633 | s3 page / s3-top-exports note | Largest heading 2003 | HS 2809 11.0% | HS 2809 11.01% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 634 | s3 page / s3-top-exports note | Largest heading 2013 | HS 7108 15.2% | HS 7108 15.20% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 635 | s3-top-imports | 10 rows x (2024 value, shares 2003, 2013, 2024) and order | 40 numbers | 40 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 40 | [] |
| 636 | s3 page | s3-top-imports: top ten HS4 share 2024 | 40.3 | 40.32 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 637 | s3 page / takeaways / home | s3-top-imports: HS 2710 share 2024 | 18.4 | 18.408 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 638 | s3 page / takeaways / home | s3-top-imports: HS 2709 share 2024 | 5.4 | 5.365 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 639 | s3 page / takeaways / home | s3-top-imports: HS 1006 share 2024 | 3.9 | 3.853 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 640 | s3 page | Top ten destinations share 2024 | 73.3 | 73.262 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 641 | s3 page / takeaways / home | Export share 2024 MLI | 19.2 | 19.195 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 642 | s3 page / takeaways / home | Export share 2024 CHN | 15.0 | 15.046 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 643 | s3 page / takeaways / home | Export share 2024 IND | 9.9 | 9.865 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 644 | s3 page / takeaways / home | Export share 2024 CHE | 8.8 | 8.808 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 645 | s3 page / takeaways / home | Export share 2024 ESP | 4.3 | 4.309 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 646 | s3 page | Top five destinations 2024 in order | MLI, CHN, IND, CHE, ESP | MLI, CHN, IND, CHE, ESP | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 647 | s3 page | Years Mali was top destination 2003-2024 | 20 of 22 | 20 of 22 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | [2003, 2005] |
| 648 | s3 page | Export share 2003 CHN | 1.5 | 1.509 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 649 | s3 page | Export share 2003 MLI | 10.3 | 10.265 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 650 | s3 page | Export share 2003 IND | 12.9 | 12.865 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 651 | s3 page | Top ten sources share 2024 | 59.9 | 59.912 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 652 | s3 page | Import share 2024 CHN | 17.7 | 17.719 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 653 | s3 page | Import share 2024 FRA | 9.1 | 9.127 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 654 | s3 page | Import share 2024 RUS | 6.7 | 6.72 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 655 | s3 page | Import share 2024 IND | 4.9 | 4.868 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 656 | s3 page | Import share 2024 BEL | 4.6 | 4.56 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 657 | s3 page | Top five sources 2024 in order | CHN, FRA, RUS, IND, BEL | CHN, FRA, RUS, IND, BEL | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 658 | s3-export-partners | BACI 2024 and 2013 bars (2 x 10) | 20 pts | 20 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 20 | [] |
| 659 | s3-import-partners | BACI 2024 and 2013 bars (2 x 10) | 20 pts | 20 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 20 | [] |
| 660 | s3-partner-shares | 6 partners x 22 years | 132 pts | 132 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 132 | [] |
| 661 | s3 page / s3-export-partners note / s3-import-partners | exports to MLI: fuels share 2024 | 61 | 60.52 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 662 | s3 page / s3-export-partners note / s3-import-partners | exports to MLI: salt share 2024 | 12 | 12.2 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 663 | s3 page / s3-export-partners note / s3-import-partners | exports to CHN: fuels share 2024 | 57 | 56.77 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 664 | s3 page / s3-export-partners note / s3-import-partners | exports to CHN: veg share 2024 | 30 | 29.99 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 665 | s3 page / s3-export-partners note / s3-import-partners | exports to IND: chem share 2024 | 67 | 67.22 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 666 | s3 page / s3-export-partners note / s3-import-partners | exports to IND: veg share 2024 | 12 | 12.19 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 667 | s3 page / s3-export-partners note / s3-import-partners | exports to CHE: gold share 2024 | 93 | 92.52 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 668 | s3 page / s3-export-partners note / s3-import-partners | exports to CHE: veg share 2024 | 3 | 2.66 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 669 | s3 page / s3-export-partners note / s3-import-partners | exports to ESP: fuels share 2024 | 35 | 35.08 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 670 | s3 page / s3-export-partners note / s3-import-partners | exports to ESP: fish share 2024 | 23 | 23.17 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 671 | s3 page / s3-export-partners note / s3-import-partners | exports to USA: fuels share 2024 | 27 | 27.32 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 672 | s3 page / s3-export-partners note / s3-import-partners | exports to USA: proc share 2024 | 21 | 21.3 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 673 | s3 page / s3-export-partners note / s3-import-partners | imports from CHN: mach share 2024 | 23 | 22.6 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 674 | s3 page / s3-export-partners note / s3-import-partners | imports from CHN: tex share 2024 | 14 | 14.5 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 675 | s3 page / s3-export-partners note / s3-import-partners | imports from RUS: fuels share 2024 | 86 | 85.76 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 676 | s3 page / s3-export-partners note / s3-import-partners | imports from BEL: fuels share 2024 | 69 | 68.75 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 677 | s3 page / s3-export-partners note / s3-import-partners | imports from NGA: fuels share 2024 | 94 | 94.07 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 678 | s3-export-destinations-blocs | 4 bloc series x 22 years | 88 pts | 88 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 88 | [] |
| 679 | s3 page / takeaways / home | WAEMU share of exports 2024 | 25.9 | 25.933 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 680 | s3 page / takeaways / home | ECOWAS share of exports 2024 | 33.3 | 33.331 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 681 | s3 page | ECOWAS share of exports 2003 | 33.7 | 33.703 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 682 | s3 page / takeaways / home | ECOWAS share of imports 2024 | 5.5 | 5.496 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 683 | s3 page / takeaways / home | Export HHI 2024 | 0.087 | 0.08704 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 684 | s3 page | Effective partners 1/HHI exports 2024 | 11.5 | 11.49 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 685 | s3 page / takeaways / home | Export HHI 2024 global rank (1 = most diversified) | 62 of 212 | 62 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 686 | s3 page / takeaways / home | Export HHI 2024 SSA rank | 8 of 48 | 8 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 687 | s3 page / note | Median export HHI 2024 of ranked economies | 0.127 | 0.1256 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 688 | s3 page | Export HHI 2013 | 0.056 | 0.05573 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 689 | s3 page | Export HHI 2013 global rank | 21 of 212 | 21 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 690 | s3 page / s3-concentration-table note | Export HHI peak / low | 0.105 in 2022 / 0.055 in 2015 | 0.105 in 2022 / 0.055 in 2015 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 4 |  |
| 691 | s3 page | Export HHI 2023 | 0.093 | 0.09252 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 692 | s3 page / notes | Export HHI 2023 global rank | 78 of 212 | 78 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 693 | s3 page / notes | Export HHI 2023 SSA rank | 13 of 48 | 13 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 694 | s3 page / takeaways / home | Import HHI 2024 | 0.06 | 0.06004 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 695 | s3 page | Effective suppliers 1/HHI imports 2024 | 16.7 | 16.657 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 696 | s3 page / takeaways / home | Import HHI 2024 global rank | 19 of 212 | 19 of 208 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 697 | s3 page / takeaways / home | Import HHI 2024 SSA rank | 1 of 48 | 1 of 48 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 698 | s3-concentration-table | Median import HHI 2024 | 0.128 | 0.12516 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 699 | s3-concentration-table (+ page) | 4 economies x (HHI, top partner, top1, top2, counts, ranks) | 44 numbers | 36 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | mismatch | 44 | N on the site (212) and the medians are reproduced only by also ranking 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue). The chart no... |
| 700 | s3-partner-hhi-exports | 4 series x 22 years | 88 pts | 88 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 88 | [] |
| 701 | s3-partner-hhi-imports | 4 series x 22 years | 88 pts | 88 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 88 | [] |
| 702 | s3 page / notes | Mali 2024 BACI exports as % of 2023 | 14 | 14.29 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 703 | s3-commodity-shift | 4 series x 22 years | 88 pts | 88 match | data/clean/trade_world_hs2.parquet + trade_sen_hs6.parquet | match | 88 | [] |
| 704 | s3 page | Manufactures share 2024 CIV | 18.7 | 18.698 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 705 | s3 page | Manufactures share 2024 GHA | 6.1 | 6.066 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 706 | s3 page | Manufactures share 2024 MLI | 19.3 | 19.318 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 707 | s3 page | Mali manufactures share 2003 | 95.3 | 95.335 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 708 | s3 page / s3-commodity-shift note | Mali HS 52 share 2003 | 84.1 | 84.082 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 709 | s3 page / s3-commodity-shift note | Mali HS 71 share 2003 | 0.7 | 0.712 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 710 | s3 page / s3-commodity-shift note | Mali HS 71 share 2024 | 55.8 | 55.798 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 711 | s3 page | Mali recorded exports 2003 bn | 0.2 | 0.1991 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 712 | s3 page | Fuel share of exports 2003 | 8.2 | 8.15 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 713 | s3 page | Fuel share of exports 2023 | 18.7 | 18.709 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 714 | s3 page | HS 2710 share of fuel exports 2023 | 96.9 | 96.93 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 715 | s3 page | Crude exports 2024 bn | 0.92 | 0.9186 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 716 | s3-fuel-export-share | All fuels (HS 27), BACI | 22 pts | 22 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 22 | [] |
| 717 | s3-fuel-export-share | Crude oil (HS 2709), BACI | 22 pts | 22 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 22 | [] |
| 718 | s3-baci-vs-wdi | Imports: BACI (partner-reconciled, FOB) | 22 pts | 22 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 22 | [] |
| 719 | s3-baci-vs-wdi | Exports: BACI (partner-reconciled, FOB) | 22 pts | 22 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 22 | [] |
| 720 | s3 page / s3-baci-vs-wdi note | BACI vs WDI BoP imports gap 2003-2023 min, max, median % | 30.8, 56.1, 39.8 | 30.78, 56.08, 39.78 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 3 |  |
| 721 | s3 page / s3-baci-vs-wdi note | BACI vs WDI BoP exports gap 2003-2023 min, max, median % | -16.9, 26.8, 6.2 | -16.86, 26.77, 6.16 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 3 |  |
| 722 | s3 page | BACI imports 2024 vs Senegal customs (WDI TM), % higher | 24.4 | 24.38 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + WDI TM.VAL.MRCH.CD.WT | match | 1 |  |
| 723 | s3 page / s3-baci-vs-wdi note | CIV median BACI vs BoP import gap % | 22.2 | 22.23 (2003-2024) / 22.65 (2003-2023) | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 1 |  |
| 724 | s3 page / s3-baci-vs-wdi note | GHA median BACI vs BoP import gap % | 11.2 | 11.17 (2003-2024) / 10.61 (2003-2023) | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 1 |  |
| 725 | s3 page / s3-baci-vs-wdi note | MLI median BACI vs BoP import gap % | 34.2 | 34.23 (2003-2024) / 35.06 (2003-2023) | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 1 |  |
| 726 | s3 page | Comtrade total exports 2025 bn | 10.0 | 9.974 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 727 | s3 page | Comtrade fuels and mining share 2025 | 66.1 | 66.126 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 728 | s3 page | Comtrade fuels and mining share 2024 | 57.4 | 57.367 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 729 | s3 page / takeaways / home | Comtrade fuels (HS 27) share 2025 | 43.2 | 43.23 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 730 | s3-structure-2025-comtrade | 3 series x 6 groups | 18 pts | 18 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json + data/clean/... | match | 18 | [] |
| 731 | s3 page | Largest BACI vs Comtrade 2024 broad-group gap | 3.8 points, fuels and mining | 3.78, Fuels and mining | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json + data/clean/... | match | 2 |  |
| 732 | s3-fuel-exports-comtrade | 3 HS4 x 3 years | 9 pts | 9 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json | match | 9 | [] |
| 733 | s3 page | Comtrade crude 2025 bn | 2.63 | 2.6306 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json | match | 1 |  |
| 734 | s3 page | Comtrade crude share 2025 % | 26.4 | 26.374 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 735 | s3 page | Comtrade HS 2711 exports 2025 bn | 0.21 | 0.2086 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 736 | s3 page | Comtrade HS 2710 exports 2025 bn | 1.46 | 1.4604 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 |  |
| 737 | s3 page | Comtrade crude tonnes 2025 (million) | 5.12 | 5.1199 | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 | netWgt kg / 1e9 |
| 738 | s3 page (wording) | HS 2711 "appearing for the first time" in 2025 | first time 2025 | 2023 6.9m, 2024 11.0m | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 1 | number correct; wording: small HS 2711 exports also in 2023 and 2024 (see report observations) |
| 739 | s3-fuel-export-share | All fuels (HS 27), Comtrade, Senegal's own report | 2 pts | 2 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 2 | [] |
| 740 | s3-fuel-export-share | Crude oil (HS 2709), Comtrade, Senegal's own report | 3 pts | 3 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_<year>_AG2.json / _TOTAL.json | match | 3 | [] |
| 741 | s3-export-partners | Senegal's own report 2024 bars (10) | 10 pts | 10 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json | match | 10 | [] |
| 742 | s3 page / s3-export-partners note | Bunkers share of exports 2024 (Comtrade) | 5.7 | 5.655 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json | match | 1 | ['Bunkers'] |
| 743 | s3-import-partners | Senegal's own report 2024 bars (10) | 10 pts | 10 match | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match | 10 | [] |
| 744 | s3 page | China share of imports, Comtrade 2024 | 11.8 | 11.813 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match | 1 |  |
| 745 | s3 page | China imports Comtrade 2024 bn | 1.35 | 1.3453 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match | 1 |  |
| 746 | s3 page | China imports BACI 2024 bn | 2.51 | 2.51 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 747 | s3 page | Total gap BACI minus Senegal report 2024 bn | 2.78 | 2.7766 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + Comtrade | match | 1 |  |
| 748 | s3 page | China piece of the gap bn | 1.16 | 1.1646 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 749 | s3 page | China piece of the gap % | 42 | 41.94 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 750 | s3 page (note on data) | Senegal customs imports 2024 (Comtrade) bn | 11.4 | 11.389 | data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json | match | 1 |  |
| 751 | s3 takeaways (data-quality notes) | Years BACI within 10% of WDI BoP, imports / exports (2003-2023) | 0 of 21 / 11 | 0 of 21 / 11 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + WDI BoP raw | match | 2 |  |
| 752 | s3 takeaways (data-quality notes) | Nicaragua import flow 2024: fuel share of the flow | 98% | 98.0% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 753 | s3 takeaways (data-quality notes) | Nicaragua import share BACI 2024 / Senegal report | 2.7 / 3.3 | checked in c_s3_baci (bars 2.7061 / 3.3165) | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 754 | s3 takeaways (data-quality notes) | Country codes Nicaragua / Nigeria | 558 / 566 | 558 / 566 | data/clean/trade_bilateral_totals.parquet | match | 2 |  |
| 755 | s3 takeaways (data-quality notes) | Mali BACI exports 2024 / 2023 bn | 1.26 / 8.84 | 1.264 / 8.844 | data/clean/trade_bilateral_totals.parquet | match | 2 |  |
| 756 | s3 page / takeaways / home | Openness 2025 SEN % | 71.1 | 71.069 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 757 | s3 page | Openness 2003 SEN % | 50.8 | 50.821 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 758 | s3 page | Openness peak 2003-2025 | 79.4 in 2022 | 79.40 in 2022 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 2 |  |
| 759 | s3 page | Openness average 2011-2024 SEN | 63.1 | 63.095 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 760 | s3 page | Openness average 2011-2024 SSF | 57.8 | 57.84 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 761 | s3 page / s3-openness note | Latest year with at least 160 economies | 2024 | 2024 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 | {2020: 184, 2021: 183, 2022: 183, 2023: 176, 2024: 172, 2025: 138} |
| 762 | s3-openness-rank / page | Openness 2024 SEN | 68.2 | 68.236 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 763 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 SEN global rank (1 = most open) | 107 of 172 | 107 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 764 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 SEN SSA rank | 18 of 42 | 18 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 765 | s3-openness-rank / page | Openness 2024 CIV | 51.3 | 51.265 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 766 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 CIV global rank (1 = most open) | 130 of 172 | 130 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 767 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 CIV SSA rank | 23 of 42 | 23 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 768 | s3-openness-rank / page | Openness 2024 GHA | 69.0 | 68.967 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 769 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 GHA global rank (1 = most open) | 106 of 172 | 106 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 770 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 GHA SSA rank | 17 of 42 | 17 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 771 | s3-openness-rank / page | Openness 2024 MLI | 49.8 | 49.766 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 772 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 MLI global rank (1 = most open) | 133 of 172 | 133 of 172 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 773 | s3-openness-rank / s3-openness rank / page / home | Openness 2024 MLI SSA rank | 25 of 42 | 25 of 42 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 774 | s3-openness-rank | Openness 2024 SSF aggregate | 55.7 | 55.677 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 775 | s3-openness-rank / page | Median of all ranked economies 2024 | 79.9 | 79.947 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 776 | s3-openness-rank / page | Median of SSA economies 2024 | 59.0 | 59.015 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 |  |
| 777 | s3-openness | All series points (6 series) | 128 pts | 128 match | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 128 | [] |
| 778 | s3 page / takeaways / home | Imports % GDP 2025 | 38.6 | 38.581 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match | 1 |  |
| 779 | s3 page / takeaways / home | Exports % GDP 2025 | 32.5 | 32.488 | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2_4727.csv | match | 1 |  |
| 780 | s3 page | Import minus export gap 2025, points | 6.1 | 6.093 | data/raw/wdi/NE.IMP.GNFS.ZS/API_NE.IMP.GNFS.ZS_DS2_en_csv_v2_7454.csv | match | 1 |  |
| 781 | s3-exports-imports-gdp | All series points (4 series) | 92 pts | 92 match | data/raw/wdi/NE.EXP.GNFS.ZS/API_NE.EXP.GNFS.ZS_DS2_en_csv_v2_4727.csv + data/raw/wdi/NE... | match | 92 | [] |
| 782 | s3 page / takeaways / home | Goods balance 2023 % GDP (WDI GDP) | -17.3 | -17.333 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv / data/raw/wdi/N... | match | 1 |  |
| 783 | s3 page / takeaways / home | Services balance 2023 % GDP (WDI GDP) | -8.5 | -8.453 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv / data/raw/wdi/NY.... | match | 1 |  |
| 784 | s3 page / takeaways / home | Goods deficit every year 2003-2023 (21 years); services never in surplus | 21 of 21; 21 of 21 | 21 of 21; 21 of 21 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 2 |  |
| 785 | s3 page | SEN BoP series last year | 2023 | 2023 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 786 | s3 page | Goods exports 2023 bn | 5.5 | 5.52 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 787 | s3 page | Goods imports 2023 bn | 10.8 | 10.841 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match | 1 |  |
| 788 | s3 page | Goods gap 2023 bn | 5.3 | 5.321 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 789 | s3 page | Goods exports 2023 / 2003 | 4.4 | 4.393 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 790 | s3 page | Goods imports 2023 / 2003 | 5.3 | 5.252 | data/raw/wdi/BM.GSR.MRCH.CD/API_BM.GSR.MRCH.CD_DS2_en_csv_v2_1504.csv | match | 1 |  |
| 791 | s3 page | Services exports 2023 bn | 1.5 | 1.48 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 792 | s3 page | Services imports 2023 bn | 4.1 | 4.075 | data/raw/wdi/BM.GSR.NFSV.CD/API_BM.GSR.NFSV.CD_DS2_en_csv_v2_7712.csv | match | 1 |  |
| 793 | s3 page | Services deficit 2023 bn | 2.6 | 2.595 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 794 | s3 page | Services balance average 2003-2023 % GDP | -2.2 | -2.165 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 795 | s3 page / s3-goods-balance-peers | CIV goods balance 2024 % GDP (latest 2024) | 6.3 | 6.262 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 796 | s3 page / s3-services-balance-peers | CIV services balance 2024 % GDP | -6.2 | -6.22 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 797 | s3 page / s3-goods-balance-peers | GHA goods balance 2025 % GDP (latest 2025) | 12.1 | 12.079 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 798 | s3 page / s3-services-balance-peers | GHA services balance 2025 % GDP | -4.0 | -4.01 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 799 | s3 page / s3-goods-balance-peers | MLI goods balance 2024 % GDP (latest 2024) | 0.0 | -0.045 | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 1 |  |
| 800 | s3 page / s3-services-balance-peers | MLI services balance 2024 % GDP | -4.8 | -4.789 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 801 | s3-goods-balance | All series points (3 series) | 63 pts | 63 match | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv | match | 63 | [] |
| 802 | s3-services-balance | All series points (3 series) | 63 pts | 63 match | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 63 | [] |
| 803 | s3-goods-balance-peers | All series points (4 series) | 86 pts | 86 match | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv / NY.GDP.MKTP.CD... | match | 86 | [] |
| 804 | s3-services-balance-peers | All series points (4 series) | 86 pts | 86 match | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv / NY.GDP.MKTP.CD | match | 86 | [] |
| 805 | s3 page | CA deficit years since 2003 | 21 of 21 | 21 of 21 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 1 |  |
| 806 | s3 page | CA average 2003-2023 % GDP | -8.6 | -8.589 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 1 |  |
| 807 | s3 page | CA widest gap | -19.9 in 2022 | -19.95 in 2022 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 2 |  |
| 808 | s3 page | CA 2023 % GDP | -19.8 | -19.78 | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 1 |  |
| 809 | s3 page | Goods and services balance 2023 % GDP | -25.8 | -25.786 | data/raw/wdi/BN.GSR.GNFS.CD/API_BN.GSR.GNFS.CD_DS2_en_csv_v2_6284.csv | match | 1 |  |
| 810 | s3-current-account | All series points (4 series) | 86 pts | 86 match | data/raw/wdi/BN.CAB.XOKA.GD.ZS/API_BN.CAB.XOKA.GD.ZS_DS2_en_csv_v2_4881.csv | match | 86 | [] |
| 811 | s3 page / takeaways / home | Services share of total exports 2003 | 31.1 | 31.129 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 812 | s3 page / takeaways / home | Services share of total exports 2023 | 21.1 | 21.146 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 1 |  |
| 813 | s3 page | Services share peak | 41.5 in 2007 | 41.49 in 2007 | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 2 |  |
| 814 | s3-services-share | All series points (4 series) | 86 pts | 86 match | data/raw/wdi/BX.GSR.NFSV.CD/API_BX.GSR.NFSV.CD_DS2_en_csv_v2_707.csv | match | 86 | [] |
| 815 | s3-baci-vs-wdi | Imports: WDI merchandise, customs basis (CIF) | 23 pts | 23 match | WDI raw | match | 23 | [] |
| 816 | s3-baci-vs-wdi | Imports: WDI balance of payments (FOB) | 21 pts | 21 match | WDI raw | match | 21 | [] |
| 817 | s3-baci-vs-wdi | Exports: WDI merchandise, customs basis (FOB) | 23 pts | 23 match | WDI raw | match | 23 | [] |
| 818 | s3-baci-vs-wdi | Exports: WDI balance of payments (FOB) | 21 pts | 21 match | WDI raw | match | 21 | [] |
| 819 | s3 page / s3-baci-vs-wdi | Senegal customs imports 2024 (WDI TM.VAL.MRCH.CD.WT) bn | 11.4 | 11.389 | data/raw/wdi/TM.VAL.MRCH.CD.WT/API_TM.VAL.MRCH.CD.WT_DS2_en_csv_v2_518.csv | match | 1 |  |
| 820 | s3 page / s3-baci-vs-wdi | Senegal customs exports 2024 (WDI TX.VAL.MRCH.CD.WT) bn | 6.3 | 6.31 | data/raw/wdi/TX.VAL.MRCH.CD.WT/API_TX.VAL.MRCH.CD.WT_DS2_en_csv_v2_338.csv | match | 1 |  |
| 821 | s3-openness note | SSF aggregate series starts in 2011 (within the chart window 2003-2025) | 2011 | first year in 2003-2025: 2011; raw series also has 1960-1960 with no values 1961-2010 | data/raw/wdi/NE.TRD.GNFS.ZS/API_NE.TRD.GNFS.ZS_DS2_en_csv_v2_1202.csv | match | 1 | OBS wording: the raw SSF series exists before 2003 but is empty 2003-2010, so within the chart window it starts in 2011 |
| 822 | s3 page | Goods gap 2023 '5.3 billion or 17.3% of GDP, the widest of the period' | 2023 widest | widest in US$: 2023 (-5.32 bn); widest in % of GDP: 2008 (-20.18%); 2023: -17.33% | data/raw/wdi/BX.GSR.MRCH.CD/API_BX.GSR.MRCH.CD_DS2_en_csv_v2_11742.csv / data/raw/wdi/N... | match | 1 | OBS wording: 2023 is the widest in dollars; as a share of GDP the widest year is 2008. The sentence puts both measures before "the widest of the period", so ... |
| 823 | s4-rca-broad-groups | 16 series x 6 groups (2023) | 96 pts | 96 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 96 | [] SSA exporters combined: 48 |
| 824 | s4 page / takeaways / home | SEN RCA 2023 Fish | 14.9 | 14.918 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 825 | s4 page / takeaways / home | SEN RCA 2023 Fuels and mining | 2.3 | 2.321 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 826 | s4 page / takeaways / home | SEN RCA 2023 Agriculture and food | 2.2 | 2.166 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 827 | s4 page / takeaways / home | SEN RCA 2023 Chemicals | 1.11 | 1.1085 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 828 | s4 page / takeaways / home | SEN RCA 2023 Manufacturing | 0.23 | 0.2288 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 829 | s4 page | CIV manufacturing RCA 2023 | 0.33 | 0.3343 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 830 | s4 page | GHA manufacturing RCA 2023 | 0.1 | 0.0973 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 831 | s4 page | MLI manufacturing RCA 2023 | 0.12 | 0.1212 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 832 | s4 page | SSA (combined) manufacturing RCA 2023 | 0.37 | 0.3675 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 833 | s4 page | SEN RCA 2013 Fuels and mining | 1.3 | 1.343 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 834 | s4 page | SEN RCA 2013 Chemicals | 0.88 | 0.8757 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 835 | s4 page | SEN RCA 2013 Fish | 26.6 | 26.649 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 836 | s4 page | SEN RCA 2013 Agriculture and food | 3.1 | 3.091 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 837 | s4 page | SEN RCA 2013 Manufacturing | 0.35 | 0.3543 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 838 | s4 page | SEN RCA 2024 fuels and mining | 2.83 | 2.8272 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 839 | s4 page | SEN RCA 2024 fish | 10.98 | 10.9755 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 840 | s4-rca-senegal-trend | 5 groups x 22 years | 110 pts | 110 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 110 | [] |
| 841 | s4 page / takeaways / home | SEN RCA 2023 HS 61 | 0.06 | 0.0581 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 842 | s4 page / takeaways / home | SEN RCA 2023 HS 62 | 0.06 | 0.0594 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 843 | s4 page / takeaways / home | SEN RCA 2023 HS 64 | 0.19 | 0.193 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 844 | s4 page / note | Apparel and footwear share of 2023 exports | 0.3 | 0.252 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 845 | s4-top5-rca (+ page, home for HS 28) | HS 67 RCA 2024 world rank | 2 of 212 | 2 of 208 (WB only); 2 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 846 | s4-top5-rca (+ page, home for HS 28) | HS 67 RCA 2024 SSA rank | 1 of 48 | 1 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 847 | s4-top5-rca (+ page, home for HS 28) | HS 25 RCA 2024 world rank | 9 of 212 | 8 of 208 (WB only); 9 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 848 | s4-top5-rca (+ page, home for HS 28) | HS 25 RCA 2024 SSA rank | 3 of 48 | 3 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 849 | s4-top5-rca (+ page, home for HS 28) | HS 3 RCA 2024 world rank | 26 of 212 | 25 of 208 (WB only); 26 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 850 | s4-top5-rca (+ page, home for HS 28) | HS 3 RCA 2024 SSA rank | 5 of 48 | 5 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 851 | s4-top5-rca (+ page, home for HS 28) | HS 28 RCA 2024 world rank | 8 of 212 | 8 of 208 (WB only); 8 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 852 | s4-top5-rca (+ page, home for HS 28) | HS 28 RCA 2024 SSA rank | 3 of 48 | 3 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 853 | s4-top5-rca (+ page, home for HS 28) | HS 12 RCA 2024 world rank | 15 of 212 | 15 of 208 (WB only); 15 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 854 | s4-top5-rca (+ page, home for HS 28) | HS 12 RCA 2024 SSA rank | 9 of 48 | 9 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 855 | s4-top5-rca | 5 rows x (RCA 2024, 2023, 2014, share 2024) | 20 numbers | 20 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 20 | [] |
| 856 | s4-top5-rca | Top five chapters by RCA 2024 and order | 67, 25, 3, 28, 12 | [67, 25, 3, 28, 12] | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 857 | s4 page / s4-top5-rca note | Top five share of 2024 exports % | 25 | 25.1 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 858 | s4-top5-peers (+ page) | 20 rows x (position, RCA 2023, share 2023) | 60 numbers | 60 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 60 | [] |
| 859 | s4-rca-shift-table | 27 rows x (RCA 2013, 2023, 2024, share 2023, direction) + row set | 135 numbers | 135 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 135 | [] rowset_ok=True niche left out=7 |
| 860 | s4 page | Chapters with RCA above 1 in 2013 / 2023 / 2024 | 30 / 27 / 23 | 30 / 27 / 23 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 3 |  |
| 861 | s4 page | Export coverage of RCA>1 chapters 2023 / 2013 | 91 / 83 | 91.3 / 83.0 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 862 | s4 page | Ceramics (HS 69) share of 2023 exports | 0.6 | 0.559 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 863 | s4-rca-heatmap | 6 frames x 21 chapters x 4 countries (capped at 5) | 504 cells | 504 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 504 | [] |
| 864 | s4 page | SEN HS 27 RCA 2023 | 1.3 | 1.303 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 865 | s4 page | SEN HS 27 share of 2023 exports % | 19 | 18.71 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 866 | s4 page | SEN HS 71 RCA 2023 | 4.3 | 4.307 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 867 | s4 page | SEN HS 71 share of 2023 exports % | 18 | 17.92 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 868 | s4 page | SEN HS 3 RCA 2023 | 14.9 | 14.918 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 869 | s4 page | SEN HS 3 share of 2023 exports % | 9 | 8.59 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 870 | s4 page | SEN HS 28 RCA 2023 | 9.8 | 9.812 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 871 | s4 page | SEN HS 28 share of 2023 exports % | 8 | 8.42 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 872 | s4 page | CIV HS 18 RCA 2023 | 109 | 109.27 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 873 | s4 page | CIV HS 18 share of 2023 exports % | 29 | 29.44 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 874 | s4 page | GHA HS 18 RCA 2023 | 28 | 28.31 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 875 | s4 page | GHA HS 18 share of 2023 exports % | 8 | 7.63 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 876 | s4 page | MLI HS 71 RCA 2023 | 21 | 20.88 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 877 | s4 page | MLI HS 71 share of 2023 exports % | 87 | 86.87 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 878 | s4 page | Gold share of GHA 2023 exports | 57.0 | 57.042 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 879 | s4 page | Gold share of MLI 2023 exports | 86.9 | 86.869 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 880 | s4 page | No advantage in HS 84, 85, 87 for any of the four (2023) | none | {'SEN': [], 'CIV': [], 'GHA': [], 'MLI': []} | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 881 | s4 page | HS 28 share of 2024 exports | 6.7 | 6.704 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 882 | s4 page | HS 67 share of exports 2024 | 1.2 | 1.218 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 883 | s4 page / s4-rca-fuels-effect note | Factor (1 - SEN fuel share)/(1 - world) 2023 | 0.95 | 0.9492 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 884 | s4 page / s4-rca-fuels-effect note | Factor 2024 | 0.79 | 0.7938 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 885 | s4 page | World fuel share 2024 % | 13.1 | 13.125 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 886 | s4 page | SEN fuel share 2024 % | 31.0 | 31.036 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 887 | s4 page | Non-fuel exports 2023 million US$ | 4866 | 4865.51 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 888 | s4 page | Non-fuel exports 2024 million US$ | 4709 | 4708.61 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 889 | s4 page / s4-fuel-share note | Crude exports 2024 million US$ | 919 | 918.61 | data/clean/trade_sen_hs6.parquet | match | 1 |  |
| 890 | s4 page / s4-fuel-share note | Crude exports 2023 million US$ | 18 | 17.54 | data/clean/trade_sen_hs6.parquet | match | 1 |  |
| 891 | s4 page | HS 2709 share 2024 | 13.5 | 13.454 | data/clean/trade_sen_hs6.parquet | match | 1 |  |
| 892 | s4 page | HS 2710 share 2024 | 17.2 | 17.219 | data/clean/trade_sen_hs6.parquet | match | 1 |  |
| 893 | s4-rca-fuels-effect | 2 series x 10 chapters (2024) | 20 pts | 20 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 20 | [] |
| 894 | s4 page | Of 2024 top five: 67, 3, 28 fell; 25, 12 rose (2023 to 2024) | fell 67, 3, 28; rose 25, 12 | fell [67, 3, 28]; rose [25, 12] | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 895 | s4-chapter-detail (+ page) | 9 rows x (RCA 2023, share, leading heading, heading share) | 36 numbers | 36 match | data/clean/trade_sen_hs6.parquet + trade_world_hs2.parquet | match | 36 | [] |
| 896 | s4-fuel-share | 17 series x 22 years (1 dp) | 365 pts | 365 match | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 365 | [] OBS: 9 points drawn as gaps where BACI shows exports with zero fuel (0.0%): [('GNB', 2007), ('GNB', 2008), ('GNB', 2016), ('GNB', 2017), ('GNB', 2023), ('... |
| 897 | s4-endowments-table (+ page) | Fuel share 2024 world rank | 40 of 212 | 40 of 208 (WB only); 40 of 212 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | mismatch | 1 | N on the site (212) is reproduced only when 4 non-World Bank territories (Anguilla, Cook Islands, Montserrat, Niue) are ranked too. The chart note says World... |
| 898 | s4-endowments-table (+ page) | Fuel share 2024 SSA rank | 10 of 48 | 10 of 48 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 899 | s4 page / endowments | Fuel share 2024 CIV | 12.3 | 12.273 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 900 | s4 page / endowments | Fuel share 2024 GHA | 26.5 | 26.547 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 901 | s4 page / endowments | Fuel share 2024 MLI | 10.1 | 10.098 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 902 | s4 page / endowments | Fuel share 2024 SSA median | 4.2 | 4.185 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 903 | s4-endowments-table | Fuel share 2024 world median | 5.1 | 5.13 (WB only); 5.07 (with 4 non-WB) | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 904 | s4 notes / s3 notes | BACI world exports 2024 vs WDI WTO-based total, % below | 7.0 | 7.046 | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) + WDI TX.VAL.MRCH.CD.WT | match | 1 |  |
| 905 | s4 page / takeaways / home | Capital per worker 2023 world rank | 147 of 175 | 145 of 173 (WB only); 147 of 175 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 906 | s4 page / takeaways / home | Capital per worker 2023 SSA rank | 21 of 45 | 21 of 45 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 907 | s4 page / s4-capital-per-worker / endowments | Capital per worker 2023 SEN | 39760 | 39760.35 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 908 | s4 page / s4-capital-per-worker / endowments | Capital per worker 2023 CIV | 40246 | 40246.36 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 909 | s4 page / s4-capital-per-worker / endowments | Capital per worker 2023 GHA | 46135 | 46135.21 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 910 | s4 page / s4-capital-per-worker / endowments | Capital per worker 2023 MLI | 13542 | 13542.08 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 911 | s4 page / s4-capital-per-worker / endowments | World median capital per worker | 213172 | 199425 (WB only, n=173); 213172 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 912 | s4 page | SSA median capital per worker | 35283 | 35282.9 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 913 | s4 page | SEN / world median | 0.19 | 0.199 (WB only); 0.187 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 914 | s4 page | SEN / SSA median | 1.13 | 1.1269 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 915 | s4-capital-per-worker | 16 bars (world median bar logged separately) | 16 pts | 16 match | data/raw/pwt/pwt110.xlsx | match | 16 | [] |
| 916 | s4-capital-per-worker | World median bar (175 economies) | 213172 | 199425 (WB only, n=173) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 917 | s4-capital-per-worker-trend | 15 series x 21 years | 315 pts | 315 match | data/raw/pwt/pwt110.xlsx | match | 315 | [] |
| 918 | s4 page | Capital per worker growth 2003-2023 SEN % | 69 | 69.07 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 919 | s4 page | Capital per worker growth 2003-2023 CIV % | 101 | 101.34 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 920 | s4 page | Capital per worker growth 2003-2023 GHA % | 42 | 42.44 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 921 | s4 page | Capital per worker growth 2003-2023 MLI % | 166 | 165.56 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 922 | s4-abundance-ratios note | World = WB economies with PWT 2023 emp, cn, cgdpo / with hc | 175 / 144 | 173 / 143 (WB only); 175 / 144 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 2 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 923 | s4-abundance-ratios (+ endowments table) | 16 series x 3 ratios (2 dp) | 48 pts | 18 match (WB only); 48 match with AIA, MSR, TWN | data/raw/pwt/pwt110.xlsx | mismatch | 48 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 924 | s4 page / home | Labour abundance ratio SEN (1 dp as shown on pages) | 4.5 | 4.517 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 925 | s4 page / home | Capital abundance ratio SEN | 0.84 | 0.8424 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 926 | s4 page | Human capital abundance ratio SEN (1 dp as on page) | 2.9 | 2.889 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 927 | s4 page | SSA labour / capital ratios | 4.04 / 0.95 | 4.013 / 0.953 (WB only); 4.036 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 2 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 928 | s4 page | CIV labour ratio | 2.85 | 2.839 (WB only); 2.855 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 929 | s4 page | GHA labour ratio | 2.74 | 2.727 (WB only); 2.743 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 930 | s4 page | MLI labour ratio | 5.41 | 5.380 (WB only); 5.411 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 931 | s4 page | Human capital index SEN 2023 | 1.72 | 1.7173 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 932 | s4 page | Human capital world median | 2.86 | 2.8595 | data/raw/pwt/pwt110.xlsx | match | 1 | with AIA, MSR, TWN: 2.862 |
| 933 | s4 page / endowments | Human capital rank world | 135 of 145 | 134 of 144 (WB only); 135 of 145 (with AIA, MSR, TWN) | data/raw/pwt/pwt110.xlsx | mismatch | 1 | Site value reproduced only when Anguilla, Montserrat and Taiwan (non-World Bank economies in regions.csv) are in the world group. The chart notes say World B... |
| 934 | s4 page | Human capital rank SSA | 27 of 37 | 27 of 37 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 935 | s4-endowments-table | hc 2023 CIV | 1.74 | 1.7432 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 936 | s4-endowments-table | hc 2023 GHA | 2.66 | 2.6587 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 937 | s4-endowments-table | hc 2023 MLI | 1.48 | 1.4812 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 938 | s4-endowments-table | hc SSA median | 1.91 | 1.9097 | data/raw/pwt/pwt110.xlsx | match | 1 |  |
| 939 | s4 page / takeaways / home | Resource rents 2021 world rank | 73 of 197 | 73 of 197 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 940 | s4 page / takeaways / home | Resource rents 2021 SSA rank | 33 of 46 | 33 of 46 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 941 | s4 page / endowments | Rents 2021 SEN | 4.4 | 4.402 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 942 | s4 page / endowments | Rents 2021 WLD | 3.1 | 3.061 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 943 | s4 page / endowments | Rents 2021 SSF | 10.0 | 10.042 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 944 | s4 page / endowments | Rents 2021 GHA | 13.3 | 13.347 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 945 | s4 page / endowments | Rents 2021 MLI | 18.4 | 18.418 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 946 | s4 page / endowments | Rents 2021 CIV | 4.7 | 4.735 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 947 | s4 page / s4-resource-rents note | NY.GDP.MINR.RT.ZS SEN 2021 | 2.9 | 2.896 | data/raw/wdi/NY.GDP.MINR.RT.ZS/API_NY.GDP.MINR.RT.ZS_DS2_en_csv_v2_10202.csv | match | 1 |  |
| 948 | s4 page / s4-resource-rents note | NY.GDP.FRST.RT.ZS SEN 2021 | 1.5 | 1.503 | data/raw/wdi/NY.GDP.FRST.RT.ZS/API_NY.GDP.FRST.RT.ZS_DS2_en_csv_v2_10196.csv | match | 1 |  |
| 949 | s4 page / s4-resource-rents note | NY.GDP.NGAS.RT.ZS SEN 2021 | 0.0026 | 0.002599 | data/raw/wdi/NY.GDP.NGAS.RT.ZS/API_NY.GDP.NGAS.RT.ZS_DS2_en_csv_v2_20335.csv | match | 1 |  |
| 950 | s4 page / s4-resource-rents note | NY.GDP.PETR.RT.ZS SEN 2021 | 0.0 | 0.0 | data/raw/wdi/NY.GDP.PETR.RT.ZS/API_NY.GDP.PETR.RT.ZS_DS2_en_csv_v2_3132.csv | match | 1 |  |
| 951 | s4 page | WDI rents series stops in 2021 | 2021 | 2021 | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 1 |  |
| 952 | s4-resource-rents | 17 series x 19 years (1 dp) | 323 pts | 323 match | data/raw/wdi/NY.GDP.TOTL.RT.ZS/API_NY.GDP.TOTL.RT.ZS_DS2_en_csv_v2_2430.csv | match | 323 | [] |
| 953 | s4 page / endowments | Literacy (latest since 2016) world rank | 110 of 119 | 110 of 119 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 1 |  |
| 954 | s4 page / endowments | Literacy SSA rank | 31 of 39 | 31 of 39 | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 1 |  |
| 955 | s4-endowments-table | Literacy latest SEN | 50 (2023) | 50.4 (2023) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 956 | s4-endowments-table | Literacy latest CIV | 50 (2021) | 50.0 (2021) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 957 | s4-endowments-table | Literacy latest GHA | 76 (2021) | 76.5 (2021) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 958 | s4-endowments-table | Literacy latest MLI | 36 (2024) | 35.6 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 959 | s4-endowments-table | Literacy latest SSF | 69 (2024) | 68.7 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 960 | s4-endowments-table | Literacy latest WLD | 88 (2024) | 87.7 (2024) | data/raw/wdi/SE.ADT.LITR.ZS/API_SE.ADT.LITR.ZS_DS2_en_csv_v2_7054.csv | match | 2 |  |
| 961 | s4-endowments-table | Capital per worker row values | [39760.0, 40246.0, 46135.0, 13542.0, 35283.0, 213172.0] | checked above (SEN, CIV, GHA, MLI, medians) | data/raw/pwt/pwt110.xlsx | match | 6 |  |
| 962 | s4 takeaways | Phosphoric acid (HS 2809) share of chemical exports (HS 28-38) 2023 | 73% | 73.0% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 963 | s4 takeaways | Export coverage of RCA>1 chapters 2024 | 89% | 89.4% | data/clean/trade_world_hs2.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 964 | s4 page / takeaways | Cut in non-fuel RCA 2024 vs 2023 (1 - factor), extra drop | 21% vs 5%, extra 16% | factors 0.79 and 0.95 checked in c_s4 -> 21%, 5%, 16 points | derived | match | 3 |  |
| 965 | s5 page | TiVA economies / Sub-Saharan economies | 80 / 8 | 80 / 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 2 |  |
| 966 | s5-rank-table / page | Backward SEN 2022 | 27.0 | 27.0 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 967 | s5-rank-table / page / home | Backward SEN global rank 2022 | 42 of 80 | 42 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 968 | s5-rank-table / page / home | Backward SEN SSA rank 2022 | 1 of 8 | 1 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 969 | s5-rank-table / page | Backward CIV 2022 | 16.2 | 16.215 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 970 | s5-rank-table / page | Backward CIV global rank | 60 of 80 | 60 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 971 | s5-rank-table / page | Backward CIV SSA rank | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 972 | s5-rank-table / page | Backward median of 80 | 27.4 | 27.41 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 973 | s5-rank-table / page | Backward median of 8 SSA | 13.4 | 13.358 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 974 | s5-rank-table / page | Forward SEN 2022 | 18.5 | 18.53 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 975 | s5-rank-table / page / home | Forward SEN global rank 2022 | 51 of 80 | 51 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 976 | s5-rank-table / page / home | Forward SEN SSA rank 2022 | 7 of 8 | 7 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 977 | s5-rank-table / page | Forward CIV 2022 | 22.3 | 22.306 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 978 | s5-rank-table / page | Forward CIV global rank | 39 of 80 | 39 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 979 | s5-rank-table / page | Forward CIV SSA rank | 6 of 8 | 6 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 980 | s5-rank-table / page | Forward median of 80 | 21.6 | 21.59 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 981 | s5-rank-table / page | Forward median of 8 SSA | 30.7 | 30.683 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 982 | s5-rank-table / page | Total GVC participation SEN 2022 | 45.5 | 45.53 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 983 | s5-rank-table / page / home | Total GVC participation SEN global rank 2022 | 54 of 80 | 54 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 984 | s5-rank-table / page / home | Total GVC participation SEN SSA rank 2022 | 4 of 8 | 4 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 985 | s5-rank-table / page | Total GVC participation CIV 2022 | 38.5 | 38.521 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 986 | s5-rank-table / page | Total GVC participation CIV global rank | 67 of 80 | 67 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 987 | s5-rank-table / page | Total GVC participation CIV SSA rank | 7 of 8 | 7 of 8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 988 | s5-rank-table / page | Total GVC participation median of 80 | 50.1 | 50.137 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 989 | s5-rank-table / page | Total GVC participation median of 8 SSA | 44.9 | 44.928 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 990 | s5 page / takeaways / home | FVA level 2022 USD m | 1780 | 1780.24 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 991 | s5 page / takeaways / home | Gross exports 2022 USD m | 6593 | 6593.35 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 992 | s5 page | Domestic share 2022 % | 73.0 | 73.0 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 993 | s5 page | FVA share 1995 % | 23.4 | 23.407 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 994 | s5 page | Gross exports 2022 / 1995 | 6.4 | 6.418 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 995 | s5 page | DVA in exports 1995 USD m | 787 | 786.8 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 996 | s5 page | DVA in exports 2022 USD m | 4813 | 4813.11 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 997 | s5 page | Highest foreign content of the 8 SSA economies (2022) | SEN | SEN | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 998 | s5 page | Participation 1995 SEN | 36.0 | 35.992 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 999 | s5 page | Participation 1995 global rank | 35 of 80 | 35 of 80 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1000 | s5 page | Participation low | 33.5 in 2016 | 33.54 in 2016 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 2 |  |
| 1001 | s5 page / takeaways / home | Years backward > forward 1995-2022 | 28 of 28 | 28 of 28 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1002 | s5 page | COD participation 2022 | 61.3 | 61.258 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1003 | s5 page | COD forward 2022 | 42.1 | 42.101 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1004 | s5 page | NGA participation 2022 | 57.0 | 57.04 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1005 | s5 page | NGA forward 2022 | 47.8 | 47.771 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1006 | s5 page | ZAF participation 2022 | 50.3 | 50.304 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1007 | s5 page | SSA participation order 2022 (top 4) | COD, NGA, ZAF, SEN | COD, NGA, ZAF, SEN | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1008 | s5 page | Highest forward shares (2022) | NGA, COD | NGA, COD | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1009 | s5-value-added-vs-gross | All series (2) | 56 pts | 56 match | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 56 | [] |
| 1010 | s5-foreign-content-share | All series (4) | 112 pts | 112 match | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 112 | [] |
| 1011 | s5-participation-sen-civ | All series (4) | 112 pts | 112 match | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 112 | [] |
| 1012 | s5-ssa-participation | 9 series x 3 | 27 pts | 27 match | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 27 | [] |
| 1013 | s5-sectors-table (+ page) | 11 rows x 5 | 55 numbers | 55 match | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 55 | [] |
| 1014 | s5 page | Top 10 industries share of exports 2022 | 78.2 | 78.25 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1015 | s5 page | Crop and animal production (A01) foreign content 2022 | 8.2 | 8.175 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1016 | s5 page | Coke and refined petroleum foreign content 2022 | 68.2 | 68.192 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1017 | s5-sectors-foreign-content | 2 series x 10 | 20 pts | 20 match | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 20 | [] |
| 1018 | s5 note | TiVA iron and steel (C241_2431) share 2022 / USD m | 2.8 | 2.798 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1019 | s5 note | TiVA iron and steel USD m | 184 | 184.47 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1020 | s5 note | BACI HS 72+73 share of goods exports 2022 | 2.91 | 2.914 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 1021 | s5 note | BACI HS 72+73 USD m 2022 | 204 | 204.01 | data/clean/trade_world_hs2.parquet | match | 1 |  |
| 1022 | s5-forward-foreign-industries (+ page) | 9 rows x (% of gross exports, USD m) | 18 numbers | 18 match | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 18 | [] |
| 1023 | s5 page | Eight foreign industries share of forward participation | 50.1 | 50.081 | data/raw/oecd_tiva/tiva2025_main*_industry_ssa.csv | match | 1 |  |
| 1024 | s5 page / s5-eora-peers-split | Eora 2015 SEN participation | 43.8 | 43.814 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1025 | s5 page / s5-eora-peers-split | Eora 2015 SEN backward | 11.8 | 11.849 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1026 | s5 page / s5-eora-peers-split | Eora 2015 SEN forward | 32.0 | 31.965 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1027 | s5 page / s5-eora-peers-split | Eora 2015 GHA participation | 51.6 | 51.593 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1028 | s5 page / s5-eora-peers-split | Eora 2015 GHA backward | 8.6 | 8.587 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1029 | s5 page / s5-eora-peers-split | Eora 2015 GHA forward | 43.0 | 43.006 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1030 | s5 page / s5-eora-peers-split | Eora 2015 CIV participation | 42.1 | 42.073 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1031 | s5 page / s5-eora-peers-split | Eora 2015 MLI participation | 35.2 | 35.176 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1032 | s5 page / s5-eora-peers-split | Eora 2015 MLI backward | 11.5 | 11.548 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1033 | s5 page / s5-eora-peers-split | Eora 2015 MLI forward | 23.6 | 23.629 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1034 | s5 page / s5-eora-peers | Eora 2015 participation global rank (excluding UNCTAD quality list) | 109 of 174 | 109 of 174 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1035 | s5 page / s5-eora-peers | Eora 2015 participation SSA rank | 25 of 37 | 25 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1036 | s5-eora-peers | 4 series x 26 years | 104 pts | 104 match | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 104 | [] |
| 1037 | s5-eora-peers-split | 4 x 3 | 12 pts | 12 match | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 12 | [] |
| 1038 | s5-export-coverage | 6 series | 160 pts | 160 match | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv + data/raw/unctad_eora_gvc/Databas... | match | 160 | [] |
| 1039 | s5 note | TiVA SEN coverage range 1995-2022 | 78.2 to 90.1 | 78.22 to 90.13 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 2 |  |
| 1040 | s5 page | TiVA SEN average coverage | 81.7 | 81.745 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1041 | s5 note | Eora SEN coverage range 1990-2015 | 43.5 to 68.3 | 43.526 to 68.354 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 | double rounding within 0.06 |
| 1042 | s5 note | Eora GHA coverage range 1990-2015 | 26.8 to 48.1 | 26.811 to 48.104 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 |  |
| 1043 | s5 page | Eora GHA average coverage | 38.5 | 38.478 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1044 | s5 note | Eora MLI coverage range 1990-2015 | 15.6 to 27.6 | 15.611 to 27.614 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 |  |
| 1045 | s5 page | Eora MLI average coverage | 19.9 | 19.854 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1046 | s5 page / sources-disagree | TiVA SEN coverage 2015 | 80.2 | 80.177 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1047 | s5 page / sources-disagree | Eora SEN coverage 2015 | 50.4 | 50.391 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 1 |  |
| 1048 | s5-sources-disagree | TiVA SEN coverage 2022 | 88.9 | 88.884 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1049 | s5-eora-gap-check (+ page) | 4 rows x 7 | 28 numbers | 28 match | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv + WDI raw + data/clean/tra... | match | 28 | [] |
| 1050 | s5-sources-disagree / page | TiVA 2015 backward | 20.0 | 19.987 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1051 | s5-sources-disagree / page | TiVA 2015 forward | 16.5 | 16.478 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1052 | s5-sources-disagree / page | TiVA 2015 total | 36.5 | 36.465 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv | match | 1 |  |
| 1053 | s5 page | Total participation gap Eora minus TiVA 2015, points | 7.3 | 7.349 | data/raw/oecd_tiva/tiva2025_main*_total_allareas.csv + data/raw/unctad_eora_gvc/Databas... | match | 1 |  |
| 1054 | s5 page / s5-forwardness-country | WB forwardness 2022 SEN (OECD tables) | -0.15 | -0.1521 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1055 | s5 page / s5-forwardness-country / home | WB forwardness 2022 SEN global rank (1 = most upstream) | 47 of 80 | 47 of 80 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 | WB OECD-table economies 2022 in TiVA set: 80 |
| 1056 | s5 page / s5-forwardness-country | WB forwardness 2022 SEN SSA rank | 8 of 8 | 8 of 8 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1057 | s5 page / s5-forwardness-country | WB forwardness 2022 CIV (OECD tables) | 0.22 | 0.219 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1058 | s5 page / s5-forwardness-country / home | WB forwardness 2022 CIV global rank (1 = most upstream) | 18 of 80 | 18 of 80 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 | WB OECD-table economies 2022 in TiVA set: 80 |
| 1059 | s5 page / s5-forwardness-country | WB forwardness 2022 CIV SSA rank | 5 of 8 | 5 of 8 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1060 | s5 page | WB forwardness (OECD tables) below 0 in all years 1995-2022 | 28 of 28 negative | 28 of 28 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1061 | s5-sources-disagree / page | WB forwardness 2015 OECD | -0.12 | -0.1184 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1062 | s5-sources-disagree / page | WB forwardness 2015 Eora | 0.46 | 0.4636 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1063 | s5-sources-disagree / page | WB OECD 2015 shares | 15.4 | 15.426 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1064 | s5-sources-disagree / page | WB OECD 2015 shares | 11.9 | 11.896 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1065 | s5-sources-disagree / page | WB OECD 2015 shares | 29.8 | 29.803 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1066 | s5-sources-disagree / page | WB OECD 2022 shares | 19.6 | 19.605 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1067 | s5-sources-disagree / page | WB OECD 2022 shares | 13.9 | 13.948 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1068 | s5-sources-disagree / page | WB OECD 2022 shares | 37.2 | 37.192 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1069 | s5-sources-disagree | WB Eora 2015 shares | 7.6 | 7.595 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1070 | s5-sources-disagree | WB Eora 2015 shares | 22.8 | 22.809 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1071 | s5-sources-disagree | WB Eora 2015 shares | 32.8 | 32.818 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1072 | s5-sources-disagree | WB OECD 2015 exports as % of WDI | 76.0 | 75.972 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) + WDI raw | match | 1 |  |
| 1073 | s5-sources-disagree | WB Eora 2015 exports as % of WDI | 65.1 | 65.097 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) + WDI raw | match | 1 |  |
| 1074 | s5-sources-disagree | WB OECD 2022 exports as % of WDI | 84.1 | 84.121 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) + WDI raw | match | 1 |  |
| 1075 | s5 note | WB export total / TiVA 2022 % | 94.6 | 94.641 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) + data/raw/oecd_tiva/ti... | match | 1 |  |
| 1076 | s5-forwardness-country | 4 series | 108 pts | 108 match | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 108 | [] |
| 1077 | s5-wb-sectors-table (+ page) | 20 rows x 7 | 140 numbers | 140 match | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 140 | [] |
| 1078 | s5 page | Top three sectors share of GVC trade 2022 | 45.8 | 45.76 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1079 | s5 page / s5-forwardness-sectors | Sectors with >= 1.0% of exports; upstream / downstream / middle | 19; 10 / 8 / 1 | 19; 10 / 8 / 1 | data/clean/gvc_wb_*.csv (WITS raw zips git-ignored, not on Mac) | match | 4 |  |
| 1080 | s5 takeaways | Eora 2015 participation rank GHA world / SSA | 76 of 174 / 14 of 37 | 76 of 174 / 14 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 |  |
| 1081 | s5 takeaways | Eora 2015 participation rank MLI world / SSA | 155 of 174 / 36 of 37 | 155 of 174 / 36 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 |  |
| 1082 | s5 takeaways | Eora 2015 participation rank CIV world / SSA | 122 of 174 / 30 of 37 | 122 of 174 / 30 of 37 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 2 |  |
| 1083 | s5 takeaways | Eora 2018 nowcast SEN backward / forward / participation | 11.1 / 31.3 / 42.3 | 11.06 / 31.27 / 42.33 | data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv | match | 3 |  |
| 1084 | s5 takeaways | WB forwardness range SEN, OECD 1995-2022 / Eora 1990-2015 | -0.33 to -0.1 / 0.19 to 0.5 | (np.float64(-0.33), np.float64(-0.1)) / (np.float64(0.19), np.float64(0.5)) | data/clean/gvc_wb_country_year.csv (WITS raw zips git-ignored, not on Mac) | match | 4 |  |
| 1085 | s5 takeaways | WB exports SEN 2022 (OECD tables) USD m | 6,240 | 6,240 | data/clean/gvc_wb_country_year.csv (WITS raw zips git-ignored, not on Mac) | match | 1 |  |
| 1086 | s5 takeaways | WB GVC-related trade share 2022 rank world / SSA | 54 of 80 / 4 of 8 | 54 of 80 / 4 of 8 | data/clean/gvc_wb_country_year.csv (WITS raw zips git-ignored, not on Mac) | match | 2 |  |
| 1087 | s6 page / s6-rank-exclusions | Named financial centres left out (UK kept) | 24 | 24 | chart table | match | 1 |  |
| 1088 | s6-rank-table / page / home | FDI inflows, % of GDP 2024: value and 4 ranks | 10.3 / 8 of 144 / 4 of 40 / 20 of 192 / 4 of 45 | 10.316 / 8 of 144 / 4 of 40 / 20 of 192 / 4 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 |  |
| 1089 | s6-rank-table / page / home | FDI inflows, % of GDP (peak year) 2023: value and 4 ranks | 15.6 / 3 of 145 / 2 of 41 / 9 of 193 / 2 of 46 | 15.604 / 3 of 145 / 2 of 41 / 9 of 193 / 2 of 46 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 |  |
| 1090 | s6-rank-table / page / home | FDI inflows, % of GDP (2025 preliminary) 2025: value and 4 ranks | 0.10 / 127 of 142 / 36 of 40 / 163 of 182 / 41 of 45 | 0.099 / 127 of 142 / 36 of 40 / 163 of 182 / 41 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 |  |
| 1091 | s6-rank-table / page / home | FDI inflows, % of GDP, average without the preliminary year 2015-2024: value and 4 ranks | 6.9 / 8 of 143 / 3 of 40 / 24 of 189 / 5 of 45 | 6.92 / 8 of 143 / 3 of 40 / 24 of 189 / 5 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 | average method: mean of yearly % of GDP |
| 1092 | s6-rank-table / page / home | FDI inflows, % of GDP, average including preliminary 2025 2016-2025: value and 4 ranks | 6.7 / 11 of 141 / 5 of 40 / 25 of 180 / 7 of 45 | 6.7 / 11 of 141 / 5 of 40 / 25 of 180 / 7 of 45 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 | average method: mean of yearly % of GDP |
| 1093 | s6-rank-table / page / home | Inward FDI stock, % of GDP 2024: value and 4 ranks | 64.1 / 35 of 144 / 10 of 41 / 66 of 191 / 13 of 46 | 64.130 / 35 of 144 / 10 of 41 / 66 of 191 / 13 of 46 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 |  |
| 1094 | s6-rank-table / page / home | Outward FDI stock, % of GDP 2024: value and 4 ranks | 3.5 / 86 of 129 / 12 of 32 / 116 of 168 / 14 of 35 | 3.453 / 86 of 129 / 12 of 32 / 116 of 168 / 14 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 |  |
| 1095 | s6-rank-table / page / home | FDI outflows, % of GDP, average 2015-2024: value and 4 ranks | 0.36 / 71 of 124 / 11 of 31 / 91 of 161 / 12 of 35 | 0.36 / 71 of 124 / 11 of 31 / 91 of 161 / 12 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP, POP | match | 5 | average method: mean of yearly % of GDP |
| 1096 | s6 page / s6-rank-table note | 2024: economies with data; removed for population; more as financial centres | 192; 41; 7 | 192; 41; 7 | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI | match | 3 |  |
| 1097 | s6 page | Economies above SEN in 2024 all-economy rank that the rule removes | 12 (incl. CYM, GUY, HKG, LUX) | 12: ['ATG', 'CYM', 'GRD', 'GUY', 'HKG', 'LUX', 'MDV', 'MLT', 'PLW', 'SGP', 'SUR', 'VCT'] | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1098 | s6 page / takeaways / home | Inflows avg % GDP 2003-2014 (mean of yearly) | 1.6 | 1.576 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1099 | s6 page / takeaways / home | Inflows avg % GDP 2015-2024 | 6.9 | 6.92 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1100 | s6 page / takeaways / home | Inflows % GDP 2023 (peak) | 15.6 | 15.604 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1101 | s6 page / takeaways / home | Inflows % GDP 2024 | 10.3 | 10.316 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1102 | s6 page / takeaways / home | Inflows % GDP 2025 (preliminary) | 0.1 | 0.0988 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1103 | s6 page | Peak year of inflows % GDP | 2023 | 2023 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1104 | s6 page / takeaways / home | SSA inflows avg % GDP 2015-2024 (mean of yearly sum/sum) | 1.9 | 1.888 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1105 | s6-inflows-gdp note | SSA economies with both figures 2024 / 2025 | 45 / 45 | 45 / 45 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 2 |  |
| 1106 | s6 page | CIV inflows avg % GDP 2015-2024 | 1.7 | 1.667 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1107 | s6 page | GHA inflows avg % GDP 2015-2024 | 4.0 | 3.973 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1108 | s6 page | MLI inflows avg % GDP 2015-2024 | 2.8 | 2.762 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1109 | s6 page | Inflows USD m 2003 | 52.5 | 52.495 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1110 | s6 page | Inflows USD m 2023 | 4790.0 | 4789.997 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1111 | s6 page | Inflows USD m 2024 | 3318.7 | 3318.671 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1112 | s6 page | Fall 2023 to 2024 % | 31 | 30.72 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1113 | s6 page / takeaways / home | Inflows USD m 2025 (preliminary) | 36.6 | 36.577 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1114 | s6 page / notes | WDI BoP inflow 2025 USD m (World Bank shows the same) | 36.6 | 36.577 | data/raw/wdi/BX.KLT.DINV.CD.WD/API_BX.KLT.DINV.CD.WD_DS2_en_csv_v2_7715.csv | match | 1 |  |
| 1115 | s6 page | Inward stock % GDP 2024 | 64.1 | 64.13 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1116 | s6 page | Inward stock % GDP 2015 | 19.3 | 19.303 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1117 | s6 page | SSA inward stock % GDP 2024 (sum/sum) | 37.9 | 37.936 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1118 | s6 page | Outward stock USD m 2024 | 1110.9 | 1110.91 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1119 | s6 page | Outward stock % GDP 2024 | 3.5 | 3.453 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1120 | s6 page | Outflows avg % GDP 2015-2024 | 0.36 | 0.3604 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1121 | s6 page | SSA outflows avg % GDP 2015-2024 | 0.32 | 0.3202 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1122 | s6 page | Outflows USD m 2024 | 81.0 | 81.05 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1123 | s6 page | Outflows 2024 as % of inflows | 2.4 | 2.442 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1124 | s6 page / s6-outflows-gdp note | Outflows 2024 world rank (rule) | 81 of 131 | 81 of 131 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1125 | s6 page / s6-outflows-gdp note | Outflows 2024 SSA rank (rule) | 17 of 35 | 17 of 35 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1126 | s6 notes | UNCTAD inward stock 2022 USD m | 13184.3 | 13184.347 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1127 | s6-outward-stock-gdp note | UNCTAD outward stock 2022 USD m | 990.9 | 990.851 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 1 |  |
| 1128 | s6 notes / s6-inflows-gdp note | Years 2019-2024 where UNCTAD published % differs >= 0.05 pts; 2023 UNCTAD value | 2019-2024; 13.7 | [2019, 2020, 2021, 2022, 2023, 2024]; 13.67 | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 2 | all years with gap >= 0.05: [2019, 2020, 2021, 2022, 2023, 2024] |
| 1129 | s6 notes | UNCTAD vs WDI BoP inflows: max gap 2003-2011; agree within 0.1% 2012-2025 | 123.4 in 2005; yes | 123.4 in 2005; True | data/raw/unctadstat/US_FdiFlowsStock.csv + data/raw/wdi/BX.KLT.DINV.CD.WD/API_BX.KLT.DI... | match | 3 |  |
| 1130 | s6-inflows-gdp | All series points | 367 pts | 367 match | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP | match | 367 | [] |
| 1131 | s6-inward-stock-gdp | All series points | 369 pts | 369 match | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP | match | 369 | [] |
| 1132 | s6-outward-stock-gdp | All series points | 309 pts | 309 match | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP | match | 309 | [] |
| 1133 | s6-outflows-gdp | All series points | 321 pts | 321 match | data/raw/unctadstat/US_FdiFlowsStock.csv / WDI GDP | match | 321 | [] |
| 1134 | s6-inflows-usd | USD inflows 2003-2024 and 2025 preliminary | 23 pts | 23 match | data/raw/unctadstat/US_FdiFlowsStock.csv | match | 23 | [] |
| 1135 | s6-inflows-gdp (G1.4) | 2025 point drawn as a separate preliminary series (dash) | yes | 1 series, dash=['dot'], x=[[2024, 2025]] | chart JSON | match | 1 |  |
| 1136 | s6-inflows-by-instrument | 3 series 2003-2023 (IMF BOP) | 63 pts | 63 match | data/raw/imf/imf_bop_di_flows.csv | match | 63 | [] |
| 1137 | s6 page | Debt share of inflows 2003-2014 (sum/sum) | 3.8 | 3.763 | data/raw/imf/imf_bop_di_flows.csv | match | 1 |  |
| 1138 | s6 page / home | Debt share of inflows > 50% every year 2019-2023 (2024 from BCEAO) | yes | [2019, 2020, 2021, 2022, 2023] | data/raw/imf/imf_bop_di_flows.csv | match | 1 |  |
| 1139 | s6 page / home | Debt share of inflows 2023 | 88.2 | 88.181 | data/raw/imf/imf_bop_di_flows.csv | match | 1 |  |
| 1140 | s6 page | Debt 2019-2023 bn USD | 11.1 | 11.081 | data/raw/imf/imf_bop_di_flows.csv | match | 1 |  |
| 1141 | s6 page | New equity 2019-2023 bn USD | 1.6 | 1.593 | data/raw/imf/imf_bop_di_flows.csv | match | 1 |  |
| 1142 | s6 page | Debt share of inflows 2024 (BCEAO annex in the chart) | 84.2 | 84.213 | chart 2024 bars (BCEAO PDF p.56-57) | match | 1 |  |
| 1143 | s6-inflows-by-instrument note | WDI official rate 2024 XOF per USD | 606.35 | 606.3453 | data/raw/wdi/PA.NUS.FCRF/API_PA.NUS.FCRF_DS2_en_csv_v2_3350.csv | match | 1 |  |
| 1144 | s6-inflows-by-instrument | 2024 New equity (BCEAO annex p.56-57, million XOF / 606.35) | 428.722 | 428.722 (from 259,953.7 m XOF) | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1145 | s6-inflows-by-instrument | 2024 Reinvested earnings (BCEAO annex p.56-57, million XOF / 606.35) | 95.183 | 95.183 (from 57,713.7 m XOF) | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1146 | s6-inflows-by-instrument | 2024 Intercompany debt (BCEAO annex p.56-57, million XOF / 606.35) | 2794.766 | 2794.766 (from 1,694,593.4 m XOF) | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1147 | s6-inflows-by-instrument note | 2023 BCEAO DI liabilities converted to USD m (rate 2023) | 4790.0 | 4789.997 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | BCEAO 2023 column / WDI 2023 rate |
| 1148 | s6 page | BCEAO total net direct investment 2024 bn XOF | 1963.1 | 1963.117 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1149 | s6 page | BCEAO total net DI 2024 in USD m | 3237.6 | 3237.622 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1150 | s6 page | Debt share of stock end-2015 SEN (IIP) | 11.6 | 11.565 | data/raw/imf/imf_iip_di_positions.csv | match | 1 |  |
| 1151 | s6-debt-share-stock note | Debt share 2021 SEN (IIP) | 55.7 | 55.674 | data/raw/imf/imf_iip_di_positions.csv | match | 1 |  |
| 1152 | s6 page | CIV debt share latest (2024; raw latest 2024) | 43.8 | 43.777 | data/raw/imf/imf_iip_di_positions.csv | match | 1 |  |
| 1153 | s6 page | GHA debt share latest (2025; raw latest 2025) | 20.6 | 20.566 | data/raw/imf/imf_iip_di_positions.csv | match | 1 |  |
| 1154 | s6 page | MLI debt share latest (2023; raw latest 2023) | 42.3 | 42.264 | data/raw/imf/imf_iip_di_positions.csv | match | 1 |  |
| 1155 | s6-debt-share-stock | IMF IIP points (SEN to 2021, peers) | 68 pts | 68 match | data/raw/imf/imf_iip_di_positions.csv | match | 68 | [] |
| 1156 | s6 page / home | Debt share of stock end-2024 SEN (BCEAO annex) | 73.7 | 73.73 (chart); BCEAO PDF value not re-derivable from text layer | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | chart value equals the text; BCEAO annex numbers checked by PDF search below |
| 1157 | s6 page / s6-stock-source-mirror | Senegal's report inward position end-2022 USD m | 12074.4 | 12074.413 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1158 | s6 page / s6-stock-by-source | Share of 2022 inward position GBR | 19.9 | 19.918 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1159 | s6 page / s6-stock-by-source | Share of 2022 inward position AUS | 17.2 | 17.188 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1160 | s6 page / s6-stock-by-source | Share of 2022 inward position FRA | 15.1 | 15.059 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1161 | s6 page / s6-stock-by-source | Share of 2022 inward position NLD | 9.7 | 9.699 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1162 | s6 page / s6-stock-by-source | Share of 2022 inward position TX983 | 17.4 | 17.359 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1163 | s6 page | Hubs (NLD, LUX, HKG, SGP, MUS) share of 2022 stock | 15.6 | 15.571 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1164 | s6 page | Partners' derived 2024: France share | 55.2 | 55.218 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1165 | s6 page | Partners' derived 2024: Mauritius share | 19.5 | 19.525 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1166 | s6 page | Partners' derived 2024: Australia USD m | 0.6 | 0.622 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1167 | s6 page / mirror | Partners' derived 2022 total USD m | 4540.2 | 4540.217 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1168 | s6-stock-source-mirror (+ page) | 14 rows x 2 reports | 28 cells | 28 match | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 28 | [] |
| 1169 | s6-stock-source-trend | 6 series 2011-2022 | 49 pts | 49 match | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 49 | [] OBS: 3 points drawn as gaps where the raw value is 0.0: [('AUS', 2011, None, np.float64(0.0)), ('AUS', 2012, None, np.float64(0.0)), ('NLD', 2012, None, n... |
| 1170 | s6 page / notes | Years of Senegal's own position reports | 2011-2012, 2014, 2016-2022 | [2011, 2012, 2014, 2016, 2017, 2018, 2019, 2020, 2021, 2022] | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1171 | s6 page | France 2011 USD m | 546 | 546.48 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1172 | s6 page | France share 2011 | 44.5 | 44.522 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1173 | s6 page | France 2022 USD m | 1818 | 1818.23 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1174 | s6 page | UK 2019 USD m | 769 | 769.11 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1175 | s6 page | Australia 2019 USD m | 60 | 60.05 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1176 | s6 page | Mauritius 2022 USD m | 541 | 540.6 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1177 | s6 page | NLD and MUS not listed separately in 2019 | not listed | NLD None, MUS None | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 2 |  |
| 1178 | s6-stock-by-source | 2 series x 14 economies | 23 pts | 23 match | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 23 | [] OBS: 1 bar(s) blank where the raw value is 0.0: [('Indonesia', None, np.float64(0.0))] |
| 1179 | s6 page | Senegal's report outward position end-2022 USD m | 925.5 | 925.521 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1180 | s6 page | Partners' derived outward 2024 USD m | 1157.9 | 1157.88 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1181 | s6 page | Outward 2022 share in SSA | 80 | 79.85 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1182 | s6 page | Outward 2022 share in WAEMU or ECOWAS | 61 | 61.25 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1183 | s6 page | Top outward destinations 2022 | BFA, SYC, CPV | BFA, SYC, CPV | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1184 | s6-outward-destinations | 2 series x 14 | 18 pts | 18 match | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 18 | [] |
| 1185 | s6 page | SEN greenfield projects 2016-2025 | 134 | 134.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1186 | s6 page | SEN greenfield value 2016-2025 bn | 9.5 | 9.519 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1187 | s6 page | SEN net M&A deals 2016-2025 | 17 | 17.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1188 | s6 page | SEN net M&A value 2016-2025 bn | 0.6 | 0.596 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1189 | s6 page | Largest greenfield year | 2019, 2,112 m | 2019, 2112.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 2 |  |
| 1190 | s6 page | Years with positive net M&A 2003-2025 | 5 of 23 | 5 of 23 [2007, 2013, 2020, 2021, 2024] | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1191 | s6-greenfield-ma-peers (+ page) | 4 economies x 6 (greenfield % GDP = sum value / sum WDI GDP 2016-2025) | 24 numbers | 24 match | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GDP | match | 24 | [] |
| 1192 | s6 page | SEN outward greenfield projects 2016-2025 | 12 | 12.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1193 | s6 page | SEN outward greenfield value 2016-2025 m | 75.0 | 75.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1194 | s6 page | SEN net acquisitions abroad 2016-2025 (number) | 4 | 4.0 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1195 | s6 page | SEN net acquisitions abroad value 2016-2025 m | 43.3 | 43.316 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 1 |  |
| 1196 | s6-greenfield-ma | 2 series x 23 years | 46 pts | 46 match | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx | match | 46 | [] |
| 1197 | s6 page / rank table | SEN greenfield % GDP 2016-2025 | 3.6 | 3.575 | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GDP | match | 1 |  |
| 1198 | s6-rank-table / s6-greenfield-ma-peers rank / page | Greenfield % GDP 2016-2025 ranks (rule world, rule SSA, all world, all SSA) | ((37, 142), (16, 41), (47, 178), (18, 46)) | ((37, 142), (16, 41), (47, 178), (18, 46)) | data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx + WDI GDP, POP | match | 4 | universe: WB economies with GDP in all 10 years, population rule on 2025 |
| 1199 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Hydrocarbons bn XOF | 406.3 | 1 hit(s) in PDF:  vers les secteurs stratégiques, à l’instar des hydrocarbures (406,3 milliards), des servi... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1200 | s6-flows-by-sector (+ page) | Hydrocarbons share of 1963.1 | 20.7 | 20.697 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1201 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Telecommunications services bn XOF | 354.8 | 2 hit(s) in PDF: rocarbures (406,3 milliards), des services de télécommunications (354,8 milliards), des mi... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1202 | s6-flows-by-sector (+ page) | Telecommunications services share of 1963.1 | 18.1 | 18.073 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1203 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Mining bn XOF | 298.1 | 1 hit(s) in PDF: es services de télécommunications (354,8 milliards), des mines (298,1 milliards), de l’ind... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1204 | s6-flows-by-sector (+ page) | Mining share of 1963.1 | 15.2 | 15.185 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1205 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Industry bn XOF | 222.1 | 1 hit(s) in PDF: (354,8 milliards), des mines (298,1 milliards), de l’industrie (222,1 milliards), de la co... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1206 | s6-flows-by-sector (+ page) | Industry share of 1963.1 | 11.3 | 11.314 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1207 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Construction bn XOF | 159.5 | 1 hit(s) in PDF: lliards), de l’industrie (222,1 milliards), de la construction (159,5 milliards) et de l’é... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1208 | s6-flows-by-sector (+ page) | Construction share of 1963.1 | 8.1 | 8.125 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1209 | s6-flows-by-sector (+ page) | BCEAO 2024 net FDI Energy bn XOF | 125.7 | 2 hit(s) in PDF: xplique principalement par la progression des intérêts versés (+125,7 milliards) et des di... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1210 | s6-flows-by-sector (+ page) | Energy share of 1963.1 | 6.4 | 6.403 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1211 | s6 page | Not broken down share | 20.2 | 20.203 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1212 | s6 page / home | Extractives (hydrocarbons + mining) share | 35.9 | 35.882 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1213 | s6 page / home | Telecoms + construction + energy share | 32.6 | 32.601 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1214 | s6-flows-by-sector | 7 bars | 7 pts | match | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 7 | [20.6969, 18.0735, 15.1852, 11.3137, 8.1249, 6.4031, 20.2027] (chart divides by the rounded total 1,963.1; differences < 0.002 points) |
| 1215 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position debt end-2023 XOF m 7,253,516.4 on PDF p.64 | 7,253,516.4 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1216 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position debt end-2024 XOF m 8,948,109.8 on PDF p.64 | 8,948,109.8 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1217 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position eq end-2023 XOF m 2,870,384.1 on PDF p.64 | 2,870,384.1 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1218 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position eq end-2024 XOF m 3,188,051.5 on PDF p.64 | 3,188,051.5 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1219 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position tot end-2023 XOF m 10,331,208.4 on PDF p.64 | 10,331,208.4 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1220 | s6-debt-share-stock (clean fdi_components) | BCEAO inward DI position tot end-2024 XOF m 12,343,469.2 on PDF p.64 | 12,343,469.2 | found on PDF page(s) ['64'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 | text layer search |
| 1221 | s6-debt-share-stock | SEN debt share end-2023 (BCEAO annex: debt / (equity + debt)) | 71.6474 | 71.6474 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1222 | s6-debt-share-stock | SEN debt share end-2024 (BCEAO annex: debt / (equity + debt)) | 73.7310 | 73.7310 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1223 | s6-debt-share-stock note | BCEAO position total minus (equity + debt), max over 2023-2024, bn XOF | 207.3 | 207.308 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1224 | s6-debt-share-stock note | DIP 2021 debt share (cross-check against IIP 55.7) | 55.7 | 55.674 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1225 | s6-debt-share-stock | SEN debt share end-2022 (IMF DIP official totals: FL / (F51 + FL)) | 65.8161 | 65.8161 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1226 | s6-rank-exclusions note | Named centres that also fall under the 1 million population cut (2024) | 15 of 24 | 15 of 24: ['ATG', 'ABW', 'BHS', 'BRB', 'VGB', 'CYM', 'CUW', 'DMA', 'GRD', 'KNA', 'LCA', 'VCT', 'SXM', 'TCA'... | data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv | match | 2 | ['AIA', 'MSR'] have no WDI population (not World Bank economies) and drop out of every rank anyway |
| 1227 | s6-rank-exclusions: WIR 2019 annex table 1 note a, PDF p.230 | cited page 230 contains /financial cent(er/re)s\s+in\s+the\s+Caribbean/ | p.230 | pages with hits: ['79', '230', '234'] | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 1 |  |
| 1228 | s6-rank-exclusions: WIR 2019 ch. I regional hubs, PDF p.44 | cited page 44 contains /regional investment hub/investment hubs/ | p.44 | pages with hits: ['12', '43', '44', '45'] | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 1 |  |
| 1229 | s6-rank-exclusions: WIR 2019 Mauritius hub role, PDF p.45 | cited page 45 contains /Mauritius/ | p.45 | pages with hits: ['44', '45', '50', '91', '93', '94', '95', '97', '102', '154', '164', '165', '172', '173',... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 1 |  |
| 1230 | s6-rank-exclusions: WIR 2019 Cyprus conduit, PDF p.73 | cited page 73 contains /conduit/ | p.73 | pages with hits: ['46', '73', '167', '222'] | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 1 |  |
| 1231 | s6-rank-exclusions: WIR 2026 ch. I conduit flows, PDF p.5 | cited page 5 contains /conduit/ | p.5 | pages with hits: ['3', '5', '16', '18'] | data/raw/unctad_wir/wir2026_ch01_en.pdf | match | 1 |  |
| 1232 | s6-rank-exclusions: WIR 2026 ch. I UK hub, PDF p.18 | cited page 18 contains /United Kingdom/ | p.18 | pages with hits: ['10', '11', '12', '18', '19', '20', '23', '24', '25', '53', '58'] | data/raw/unctad_wir/wir2026_ch01_en.pdf | match | 1 |  |
| 1233 | s6-fdi-motives: BCEAO 2024 digital strategy, PDF p.44 | cited page 44 contains /num[ée]rique/ | p.44 | pages with hits: ['44'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1234 | s6-fdi-motives: BCEAO 2024 Boto / GTA linked to 2024 sector flows (... | cited page 44 contains /mine\s+de\s+BOTO.{0,40}Grand\s+Tortue/ | p.44 | pages with hits: ['44'] | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1235 | s6-fdi-motives: BCEAO 2021 loans to oil and gas, PDF p.17 | cited page 17 contains /p[ée]trol/gaz/gazier/ | p.17 | pages with hits: ['10', '16', '17', '20', '21', '23', '24', '26', '28', '29', '31', '32', '36', '37', '42',... | data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf | match | 1 |  |
| 1236 | s6-fdi-motives: BCEAO 2022 banks and hotels, PDF p.41 | cited page 41 contains /banque/h[ôo]tel/ | p.41 | pages with hits: ['6', '7', '8', '11', '12', '18', '40', '41', '42', '43', '50', '51', '52', '53', '54'] | data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf | match | 1 |  |
| 1237 | s6-flows-by-sector note | BCEAO gross DI inflows 2024 (annex p.56, 2 012 260,8 m XOF) in PDF text | 2,012.3 bn | found | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1238 | s6-flows-by-sector note | Gross inflows 2024 bn XOF | 2012.3 | 2012.2608 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1239 | s6-flows-by-sector note | Six sectors as % of gross inflows | 77.8 | 77.8478 | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1240 | s6-greenfield-ma note | Net M&A value negative years 2003-2025 | 2010, 2016 | [2010, 2016] | data/raw/unctad_wir/wir26_tab05.xlsx | match | 2 |  |
| 1241 | s6-greenfield-ma note | Years with net deals counted but no value | 2003, 2005, 2008, 2014, 2018-2019, 2022, 2025 | [2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025] (value cells: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]; de... | data/raw/unctad_wir/wir26_tab05.xlsx + tab07 | match | 8 |  |
| 1242 | s6-greenfield-ma note | Positive net M&A years | 2007, 2013, 2020-2021, 2024 | [2007, 2013, 2020, 2021, 2024] | data/raw/unctad_wir/wir26_tab05.xlsx | match | 5 |  |
| 1243 | s6-inflows-gdp / s6-inflows-usd notes / s6 page | IMF AFR REO net FDI % of GDP, SEN 2025 | 3.3 | 3.3109 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match | 1 |  |
| 1244 | s6-inward-stock-gdp note | UNCTAD published % of GDP vs ours (Stock Inward): gap >= 0.05 in 2019-2025 | gap >= 0.05 in 2019-2025 | years with gap >= 0.05: [2019, 2020, 2021, 2022, 2023, 2024, 2025] | data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP | match | 1 | max abs gap 7.938 |
| 1245 | s6-outward-stock-gdp note | UNCTAD published % of GDP vs ours (Stock Outward): gap >= 0.05 in 2019-2025 | gap >= 0.05 in 2019-2025 | years with gap >= 0.05: [2019, 2020, 2021, 2022, 2023, 2024, 2025] | data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP | match | 1 | max abs gap 0.445 |
| 1246 | s6-outflows-gdp note | UNCTAD published % of GDP vs ours (Flow Outward): within 0.05 in every year | within 0.05 in every year | years with gap >= 0.05: [] | data/raw/unctadstat/US_FdiFlowsStock.csv + WDI GDP | match | 1 | max abs gap 0.033 |
| 1247 | s6-outward-destinations note | Destinations keeping 2024 outward figure confidential (13) | ARG, AUS, BEL, CHE, CZE, HKG, HUN, LTU, ROU, SGP, SWE, UGA, USA | ARG, AUS, BEL, CHE, CZE, HKG, HUN, LTU, ROU, SGP, SWE, UGA, USA | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 13 |  |
| 1248 | s6-stock-by-source note | Investor economies keeping 2024 inward figure confidential (8) | AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE | AUT, BEL, CHE, EST, GBR, HKG, JPN, SWE | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 8 |  |
| 1249 | s6-stock-source-trend note | Total all economies 2011 USD m | 1227.4 | 1227.4328 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1250 | s6-stock-source-trend takeaway | UK 2022 USD m | 2405 | 2405.01 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1251 | s6-stock-source-trend takeaway | Australia 2022 USD m | 2075 | 2075.404 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1252 | s6-stock-source-trend takeaway | Netherlands 2022 USD m | 1171 | 1171.042 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1253 | s6-stock-source-mirror takeaway | Netherlands derived 2022 USD m | 18.1 | 18.1322 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1254 | s6-stock-source-mirror takeaway | Netherlands official 2022 USD m | 1171.0 | 1171.0418 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 |  |
| 1255 | s6-stock-source-trend | Series = 5 largest investors end-2022 (+ unattributed) | ['GBR', 'AUS', 'FRA', 'NLD', 'MUS', 'Not specified, incl. confidential'] | ['GBR', 'AUS', 'FRA', 'NLD', 'MUS'] | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 5 |  |
| 1256 | s6-stock-by-source note | x categories = union of top 8 of each view | ['United Kingdom', 'Australia', 'France', 'Netherlands', 'Mauritius', 'China'... | official top8 ['United Kingdom', 'Australia', 'France', 'Netherlands', 'Mauritius', 'China', 'Indonesia', '... | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 1 | names compared with WB names |
| 1257 | s6-outward-destinations takeaway | Partners' 2024 reports led by France, Mali, Guinea | FRA, MLI, GIN | derived 2024 top 3: ['FRA', 'MLI', 'GIN']; official 2022 rank of FRA, MLI, GIN: [None, 5, 6] | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 3 | OBS wording: 'add France, Mali and Guinea' is loose, Mali (5th) and Guinea (6th) are already in Senegal's own 2022 list; only France is new |
| 1258 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2019.pdf cited PDF p.38 has /filiales.{0,200}(or/p[ée]trol)/ | p.38 | 371,5 Mds). La bonne tenue des IDE reflète notamment le niveau des engagements, sous forme d'instruments de... | data/raw/bceao/bceao_bdp_peg_senegal_2019.pdf | match | 1 |  |
| 1259 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2020.pdf cited PDF p.16 has /p[ée]trol/gazi/ | p.16 | IB (200,3 Mds à 41,8 Mds) et d’augmentation des dépenses au titre des services nécessaires au développement... | data/raw/bceao/bceao_bdp_peg_senegal_2020.pdf | match | 1 |  |
| 1260 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2021.pdf cited PDF p.17 has /p[ée]trol/gazi/ | p.17 | instruments de dette (1.199,3 Mds en 2021 contre 852,4 Mds en 2020) destinés majoritairement au financement... | data/raw/bceao/bceao_bdp_peg_senegal_2021.pdf | match | 1 |  |
| 1261 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2022.pdf cited PDF p.16 has /hydrocarbure/ | p.16 | e d’instruments de dette (1.550,4 Mds contre 1.199,3 Mds) observée notamment dans le cadre du financement d... | data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf | match | 1 |  |
| 1262 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2022.pdf cited PDF p.41 has /banque/h[ôo]tel/mini[eè]r/ | p.41 | financement des projets d’hydrocarbures. Des investissements directs sont également notés dans les secteurs... | data/raw/bceao/bceao_bdp_peg_senegal_2022.pdf | match | 1 |  |
| 1263 | s6-inflows-by-instrument note | bceao_bdp_peg_senegal_2024.pdf cited PDF p.44 has /remboursement/ | p.44 |  2024 marque le démarrage de la production des gisements pétroliers ainsi que le début du remboursement de ... | data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf | match | 1 |  |
| 1264 | s7-agreements (+ takeaway) | AfCFTA DESTA depth derived with DESTA rule (shown 5) | 5 (derived, not an official DESTA value) | 5 {'full_fta': 1, 'standards': 1, 'investments': 1, 'services': 1, 'procurement': 0, 'competition': 0, 'ipr... | data/raw/desta/desta_version_02_03.csv + explanatory_notes_indices_final.pdf | match | 1 | full_fta rule mar_typedepth >= 2 inferred from the official index |
| 1265 | s7-agreements note | DESTA v2.3 base treaties that include Senegal | 18 | 18 | data/raw/desta/desta_list_of_treaties_02_03.csv | match | 1 |  |
| 1266 | s7-agreements | DESTA depth (17 coded or n/a), partner counts, DESTA years where WTO has none | 52 cells | 52 match | data/raw/desta/desta_list_of_treaties_02_03.csv + data/raw/desta/desta_indices_version_... | match | 52 | [] |
| 1267 | s7-agreements | WTO RTA signature, entry into force and inactive dates | 21 dates | 21 match | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match | 21 | [] |
| 1268 | s7-agreements | EPA status in WTO list | under negotiation | Early announcement-Under negotiation | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match | 1 |  |
| 1269 | s7-integration-stages / s7-agreements | AfCFTA signatories (DESTA) = 54 incl. Senegal; 53 other | 54; 53 | max list 54, union 54 | data/raw/desta/desta_list_of_treaties_02_03.csv | match | 2 |  |
| 1270 | s7-agreements | African Economic Community framework treaty in force since 12 May 1994 (UNCTAD) | 12 May 1994 | 12/05/1994 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match | 1 |  |
| 1271 | s7-agreements | ECOWAS 1975 terminated 23 August 1995 (UNCTAD) | 23 August 1995 | 23/08/1995 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match | 1 |  |
| 1272 | s7-integration-stages | Free movement protocol signed 29 May 1979, in force 8 April 1980 (UNCTAD) | 29 May 1979; 8 April 1980 | 29/05/1979; 08/04/1980 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match | 2 |  |
| 1273 | s7-agreements takeaway | 3 agreements in force (AEC framework not counted); depth 5 / 3 / 2 | 3; 5; 3; 2 | 3 (WAEMU, ECOWAS revised, AfCFTA: in force in WTO RTA; AEC listed as framework); DESTA 688 -> 3, 367 -> 2 | data/raw/desta/desta_indices_version_02_03.csv + data/raw/wto_rta/WTO_RTA_AllRTAs_expor... | match | 3 | AfCFTA depth 5 is the project's own derivation (stated as such); not re-derived |
| 1274 | s7-integration-stages / s7-agreements | ECOWAS members in WTO list (15) less 3 exits = 12; 11 others | 12; 11 | WTO current signatories: 15 -> 12 | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match | 2 | Cabo Verde; Benin; The Gambia; Ghana; Guinea; Côte d'Ivoire; Liberia; Mali; Niger; Nigeria; Guinea-Bissau; Senegal; Sierra Leone; Togo; Burkina Faso |
| 1275 | s7-integration-stages / s7-agreements | WAEMU members 8; 7 others | 8; 7 | WTO current signatories: 8 | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match | 2 | Benin; Côte d'Ivoire; Mali; Niger; Guinea-Bissau; Senegal; Togo; Burkina Faso |
| 1276 | s7-agreements | EC West African States EPA initialled 30 June 2014 (WTO RTA 896 remarks) | 30 June 2014 | The EU would like to inform the WTO Members that on 30 June 2014 it has initialled an Economic Partnership ... | data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx | match | 1 |  |
| 1277 | s7-restrictions | Groundnut export duty since January 2017: CFAF 15/kg in shell, CFAF 40/kg shelled (TPR annex para 3.38) | see item | all found / 3.38. Since January 2017, exit duty amoun ting to CFAF 15/kg has been imposed on exports of gro... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 5 |  |
| 1278 | s7-restrictions | Scrap metal export ban since May 2013 (para 3.39) | see item | all found / 3.39. Senegal imposes prohibitions and controls on the export of some products pursuant to th e... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1279 | s7-restrictions | Onion imports frozen January-August, potatoes January-June (para 3.27) | see item | all found / 3.27. Some products may be the subj ect of temporary import restrictions for economic reasons, ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 5 |  |
| 1280 | s7-restrictions | TCI on milk, fruit juices, sugar, tomatoes, wheat flour; safeguard concern (para 3.31) | see item | all found / 3.31. Senegal still imposes the TCI on some food products when their import price is equivalent... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 6 |  |
| 1281 | s7-restrictions | State free 10% stake, up to 25% more, 2016 code (para 4.31) | see item | all found / 4.31. The resources of the soil and subsoil in Senegal belong to the State, which has a right t... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1282 | s7-restrictions | 115 tariff lines above binding; right to renegotiate reserved in 2015 (para 3.19) | see item | all found / 3.19. Senegal has bound all its tariff lines at rates ranging from 15 % to 30%. With a maximum ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 3 |  |
| 1283 | s7-restrictions | Maritime Fisheries Code 2015: licence, observer, monofilament ban (para 4.23) | see item | all found / 4.23. Senegal adopted a new Maritime Fish eries Code in 2015 6, and its implementing decree in ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1284 | s7-restrictions | Maritime Fisheries Code: observer and monofilament (para 4.27) | see item | all found / 4.27. The Maritime Fisheries Code provides, among other things, for the consideration of port S... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1285 | s7-restrictions | Poultry import ban since 2005; health rules not notified (para 3.59) | see item | all found / 3.59. Most of the SPS measures have not been notified to the WTO. The import of live poultry, e... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1286 | s7-sez-regime | EFE status named (para 2.30) | see item | all found / 2.30. In addition to the community framework, Senegal's investment regime consists primarily of... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1287 | s7-sez-regime | EFE 15% corporate tax against 30% normally (para 2.25) | see item | all found / 2.25. Reformed in 2012, the General Tax Code (CGI) 15 covers the main taxes and charges levied ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1288 | s7-sez-regime | EFE law of 1995 (footnote 20: Law No. 95-35 of 21 December 1995) | see item | all found /  [[page 1]] WT/TPR/S/362 • Senegal - 410 - ANNEX 7 – SENEGAL [[page 2]] WT/TPR/S/362 • Senegal ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1289 | s7-sez-regime | Free zone (EFE) regime expired December 2016; ZESI 2007, near the new airport, toll highway (para 2.33) | see item | all found / 2.33. The free zone regime 20 expired in December 2016. The Special Integrated Economic Zone (Z... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 4 |  |
| 1290 | s7-sez-regime | ZES replaced ZESI in 2017: agribusiness, ICT, tourism, medical, manufacturing; up to 25 years; 15% tax (para 2.34) | see item | all found / 2.34. According to the authorities, the effective deployment of the ZESI regime has be en espec... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 8 |  |
| 1291 | s7-sez-regime | Law 2017-06 of 6 January 2017 (footnote 22) and Law 2017-07 (footnote 23) | see item | all found /  [[page 1]] WT/TPR/S/362 • Senegal - 410 - ANNEX 7 – SENEGAL [[page 2]] WT/TPR/S/362 • Senegal ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1292 | s7-sez-regime | Diass zone May 2017: CFAF 100 million, 150 jobs, 60% exports (para 2.35) | see item | all found / 2.35. In May 2017, a new zone was created in Diass under the ZES regime. 24 The zone is dedicat... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 4 |  |
| 1293 | s7-cet-bands note | ECOWAS CET took effect 1 January 2015 (WAEMU report para 3.40) | see item | all found / 3.40. Endorsed by the Extraordinary Session of the ECOWAS Authority of Heads of State and Gover... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 1 |  |
| 1294 | s7-cet-bands note | Five bands 0, 5, 10, 20, 35% (WAEMU report para 3.43) | see item | all found / 3.43. The ECOWAS CET is based on the 2012 version of the Harmonized Commodity Description and C... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 5 |  |
| 1295 | s7-integration-stages | Goods do not move freely: informal taxes, checkpoints (WAEMU report para 2.11-2.12) | see item | all found / 2.12. Since 2005 the Commission and member States have continued their efforts, with the help o... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 1 |  |
| 1296 | s7-integration-stages | Single currency first targeted for 2020 (WAEMU report para 2.16) | see item | all found / 2.16. The 1979 ECOWAS Protocol Relating to Free Movement of Persons, Residence and Establishmen... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 1 |  |
| 1297 | s7-restrictions | Senegal among 7 LDCs facing new ISDS cases in 2025 (WIR 2026 PDF p.111) | see item | all found / [[page 111]] Chapter II Investment policy trends 99 Figure II.17 Respondent States in Latin Ame... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | 2 |  |
| 1298 | s7-restrictions | Phosphate royalty 5% raw vs 1.5% acid, 2016 code, 2024 reference price (WIR 2026 PDF p.138) | see item | all found / [[page 138]] 126 World Investment Report 2026 International Investment in a Turbulent Era For m... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | 6 |  |
| 1299 | s7-sez-regime | 2025 Investment Code: Strategic Investment Regime, Socially Responsible Investment (WIR 2026 PDF p.191) | see item | all found / [[page 191]] Chapter III International Investment in a Turbulent Era: Trends and policy respons... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | 4 |  |
| 1300 | s7-restrictions | Petroleum code changed January 2019, local content (WIR 2019 PDF p.101) | see item | all found / [[page 101]] United Kingdom and the United States expanded the conditions or scope of applicati... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 3 |  |
| 1301 | s7-sez-regime | Senegal EPZs since the 1970s (WIR 2019 PDF p.164) | see item | all found / [[page 164]] Argentina, Brazil, Ecuador, El Salvador, Guatemala, Mexico, Paraguay, Peru, and Ur... | data/raw/unctad_wir/t17_unctad_wir2019_en.pdf | match | 2 |  |
| 1302 | s7-restrictions | Groundnut seed export restriction Q4 2024 (BCEAO BoP 2024, PDF p.28) | see item | all found / [[page 28]] Tableau 4 : Exportations de marchandises générales par principaux produits (en mill... | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | 2 |  |
| 1303 | s7-integration-stages / s7-bloc-members / s7-agreements | BF, ML, NE leave ECOWAS 29 January 2025 (BCEAO chronology, 2025 entries, PDF p.125) | see item | all found / [[page 125]] 122 DATES VIE DE LA BCEAO ETATS MEMBRES DE L'UMOA AFRIQUE ET MONDEEMISSION ET AUTR... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match | 1 |  |
| 1304 | s7-agreements / s7-integration-stages | WAEMU treaty signed 10 January 1994, in force 1 August 1994 (BCEAO chronology, 1994 entries, PDF p.77) | see item | all found / [[page 77]] 74 DATES VIE DE LA BCEAO ETATS MEMBRES DE L'UMOA AFRIQUE ET MONDEEMISSION ET AUTRES... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match | 3 |  |
| 1305 | s7-agreements / s7-integration-stages | WAEMU customs union in force 1 January 2000 (BCEAO chronology, 2000 entries, PDF p.86) | see item | all found / [[page 86]] 83 DATES VIE DE LA BCEAO ETATS MEMBRES DE L'UMOA AFRIQUE ET MONDEEMISSION ET AUTRES... | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match | 2 |  |
| 1306 | s7-integration-stages | Euro peg from 1 January 1999 (BCEAO CFA history page) | see item | all found /  Franc CFA / Histoire et informations / BCEAO Skip to main content EN FR Menu Top Le GIM-UEMOA ... | data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html | match | 2 |  |
| 1307 | s7-integration-stages | WAEMU origin rule: value added >= 40% of ex-factory price (WTO factual presentation) | see item | all found /  [[page 1]] Treaty on the West African Economic and Monetary Union (WAEMU) (Goods) Summary Fact... | data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf | match | 1 |  |
| 1308 | s7-agreements | AGOA: WTO record 18 May 2000 | see item | all found /  WTO / Preferential Trade Arrangements WORLD TRADE ORGANIZATION Français Español Preferential T... | data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html | match | 1 |  |
| 1309 | s7-agreements | AGOA extended to 31 December 2028 by Public Law 119-103 (pending clearance) | see item | all found /  [[page 1]] 59114 Federal Register / Vol. 91, No. 180 / Friday, September 18, 2026 / Notices At... | data/raw/us_gov_agoa/federal_register_2026-19191.pdf | match | 2 |  |
| 1310 | s7-agreements | USTR designated Senegal for 2026 (pending clearance) | see item | all found /  [[page 1]] 39653 Federal Register / Vol. 91, No. 124 / Tuesday, June 30, 2026 / Notices TENNES... | data/raw/us_gov_agoa/federal_register_2026-13177.pdf | match | 2 |  |
| 1311 | s7-restrictions | USTR April 2026 calls poultry ban unjustified (pending clearance) | see item | all found /  [[page 1]] 23142 Federal Register / Vol. 91, No. 82 / Wednesday, April 29, 2026 / Notices (Cat... | data/raw/us_gov_agoa/federal_register_2026-08347.pdf | match | 1 |  |
| 1312 | s7-integration-stages | Senegal's president chairs ECOWAS since 19 July 2026 (pending clearance) | see item | all found /  KEY DECISIONS OF THE 69TH ECOWAS SUMMIT OF HEADS OF STATE AND GOVERNMENT, HELD ON 19 JULY 2026... | data/raw/ecowas/2026-07-19_key_decisions_69th_summit.html | match | 2 |  |
| 1313 | s7-restrictions | ECOWAS July 2026 warning on bilateral trade deals (pending clearance) | see item | all found /  [[page 1]] Original: English SIXTY-NINTH (69th) ORDINARY SESSION OF THE ECOWAS AUTHORITY OF HE... | data/raw/ecowas/Final-Communique_-ENG.pdf | match | 3 |  |
| 1314 | s7-restrictions | ECOWAS: AES goods keep ECOWAS free-trade treatment until further notice (pending clearance) | see item | all found /  [[page 1]] 101 Yakubu Gowon Crescent · Asokoro District · P.M.B. 401 · Abuja · Nigeria www.eco... | data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf | match | 2 |  |
| 1315 | s7-sez-regime | Loi 2017-07: 3% tax on domestic-market turnover (pending clearance) | see item | all found /  [[page 1]] 23/4/2017 JOURNAL OFFICIEL DE LA REPUBLIQUE DU SENEGAL http://www.jo.gouv.sn/spip.p... | data/raw/sez_official/faolex_sen165641.pdf | match | 2 |  |
| 1316 | s7-sez-regime | AfCFTA Council of Ministers rule on SEZ goods, February 2023 (pending clearance) | see item | all found / HEREBY DIRECTS AS FOLLOWS: Principles Applying to Goods Produced in Special Economic Arrangemen... | data/raw/sez_official/AfCFTA_Ministerial_Regulation_on_SEZ_Feb2023_EN.ocr-p3.txt | match | 2 |  |
| 1317 | s7-agreements | Senegal signed AfCFTA 21 March 2018, ratified 12 March 2019 (AU status list, pending clearance) | see item | all found /  [[page 1]] LIST OF COUNTRIES WHICH HAVE SIGNED, RATIFIED/ACCEDED TO THE AGREEMENT ESTABLISHING... | data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRA... | match | 1 |  |
| 1318 | s7-bloc-members | Guinea-Bissau suspended from ECOWAS decision-making bodies, 27 November 2025 (pending clearance) | see item | all found /  [[page 1]] 1 / P a g e EXTRAORDINARY SESSION OF THE MEDIATION AND SECURITY COUNCIL AT THE LEVE... | data/raw/ecowas/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf | match | 1 |  |
| 1319 | s7-agreements | One-way EU (Cotonou) preferences ended 31 December 2007 (WTO review, WAEMU report) | see item | all found / [[page 26]] WT/TPR/S/362 • WAEMU member countries - 26 - 2.3 Other preferential relations 2.3.1... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 1 |  |
| 1320 | s7-bits-table | 29 BIT rows x (WB region, signed, in force, status, years to entry into force) | 145 cells | 145 match | data/raw/unctad_iia/senegal_iia_navigator_bits.csv + regions.csv | match | 145 | [] |
| 1321 | s7-bits-table title/takeaway | 29 signed; 21 in force; 28 partners; none terminated; 10 of 21 in force ECA; last signed 2015 UAE not in force | 29; 21; 28; 0; 10; 2015 ARE | 29; 21; 28; 0; 10; 2015 ARE Signed (not in force) | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 6 |  |
| 1322 | s7-bits-table takeaway | 11 were signed in 1997 or earlier (of the 21 in force? or of all 29?) | 11 | all BITs signed <= 1997: 12; in force and signed <= 1997: 11 | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 1 | context: sentence is about the 21 in force |
| 1323 | s7-bits-table note | All 21 entries into force dated 2016 or earlier; last EIF Canada 2016 | 2016; Canada | 2016; Canada | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 2 |  |
| 1324 | s7-bits-timeline | 2 cumulative series 1962-2026 | 130 pts | match | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 130 |  |
| 1325 | s7-bits-timeline note/takeaway | gap 8 never ratified; median years to EIF 2.8; 2000s most signings 9 of 29 | 8; 2.8; 2000s 9 | 8; 2.84; 2000s 9 (all decades {1960: 3, 1970: 2, 1980: 5, 1990: 6, 2000: 9, 2010: 4}) | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 3 |  |
| 1326 | s7-bits-fdi-sources | Top 10 sources: ISO3 order, USD m, share, BIT status | 40 cells | 40 match | data/raw/imf/imf_dip_SEN_all_indicators.csv + data/raw/unctad_iia/senegal_iia_navigator... | match | 40 | [] |
| 1327 | s7-bits-fdi-sources takeaway/note | 6 of top 10 with BIT in force holding 51%; Australia 17%; total 12,074; 17% no source | 6; 51; 17; 12,074; 17 | 6; 51.5; 17.2; 12,074; 17.4 | data/raw/imf/imf_dip_SEN_all_indicators.csv | match | 5 |  |
| 1328 | s7-investment-provisions | 15 TIP rows x (signed, in force, status) | 45 cells | 45 match | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match | 45 | [] |
| 1329 | s7-investment-provisions takeaway | TIPs in force; of them through ECOWAS, WAEMU or the AU | 10; 7 | 10; titles naming the bloc first: 7; any title naming ECOWAS/WAEMU/AU/AfCFTA: 8 | data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv | match | 2 | OBS classification: 7 counts AfCFTA as AU and leaves out the in-force 'United States - WAEMU TIFA (2002)', which Senegal is party to through WAEMU; counting ... |
| 1330 | s7-investment-provisions takeaway | BITs in force with other AfCFTA parties | MUS, ZAF, TUN (3) | MUS, TUN, ZAF | data/raw/unctad_iia/senegal_iia_navigator_bits.csv | match | 3 | African BIT partners: MUS, ZAF, TUN in force; MLI, MAR, EGY signed not in force |
| 1331 | s7-investment-provisions note: WIR 2026 PDF p.171 BITs ended within... | cited p.171 contains /(within/5/five)\s+years/ | p.171 | place existing BITs with new-generation provisions on investment protection. Similarly, the AfCFTA Investme... | data/raw/unctad_wir/t17_unctad_wir2026_en.pdf | match | 1 |  |
| 1332 | s7-bits-table note: WTO TPR 2017 Senegal annex para 2.28 (28 BITs s... | para 2.28 mentions 28 signed and 16 in force | 28; 16 | 2.28. Senegal has signed 28 bilateral investment treaties (BITs) of which 16 are currently in force.16 Duri... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1333 | s7-ntm-chapters | SEN (2012) counts by chapter A-F, P | [1286.0, 103.0, 729.0, 0.0, 21.0, 9.0, 427.0] | [1286.0, 103.0, 729.0, 0.0, 21.0, 9.0, 427.0] | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7 |  |
| 1334 | s7-ntm-chapters | CIV (2012) counts by chapter A-F, P | [192.0, 175.0, 547.0, 22.0, 5.0, 2.0, 105.0] | [192.0, 175.0, 547.0, 22.0, 5.0, 2.0, 105.0] | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7 |  |
| 1335 | s7-ntm-chapters | GHA (2014) counts by chapter A-F, P | [4348.0, 8467.0, 162.0, 0.0, 41.0, 12.0, 1490.0] | [4348.0, 8467.0, 162.0, 0.0, 41.0, 12.0, 1490.0] | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 7 |  |
| 1336 | s7-ntm-chapters takeaway | SEN 2012: SPS share of 2,575 records; TBT share; E count and share | 50%; 2,575; 4%; 21; 0.8% | 49.9%; 2575; 4.0%; 21; 0.82% | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 5 |  |
| 1337 | s7-ntm-coverage | SEN import/export coverage and frequency ratios | [48.3, 28.77, 32.94, 10.49] | [48.3, 28.77, 32.94, 10.49] | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 4 |  |
| 1338 | s7-ntm-coverage | CIV import/export coverage and frequency ratios | [21.87, 18.71, 38.39, 3.38] | [21.87, 18.71, 38.39, 3.38] | data/raw/wits_ntm/wits_ntm_summary_CIV.html | match | 4 |  |
| 1339 | s7-ntm-coverage | GHA import/export coverage and frequency ratios | [51.34, 41.27, 93.3, 24.14] | [51.34, 41.27, 93.3, 24.14] | data/raw/wits_ntm/wits_ntm_summary_GHA.html | match | 4 |  |
| 1340 | s7-ntm-coverage takeaway | SEN 48% value, 29% products; CIV 22%; GHA 51% | 48; 29; 22; 51 | 48.3; 28.77; 21.87; 51.34 | WITS summary pages | match | 4 |  |
| 1341 | s7-ntm-sectors | 15 sectors x coverage and frequency | 30 values | 30 match | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 30 | [] |
| 1342 | s7-ntm-sectors takeaway | animal, fuel, vegetable >= 99.5%; textiles 91%; chemicals 3.3%; machinery 2.3%; metals 0.0% | >=99.5; 91; 3.3; 2.3; 0.0 | [100.0, 100.0, 99.94]; 90.84; 3.28; 2.28; 0.01 | data/raw/wits_ntm/wits_ntm_summary_SEN.html | match | 5 |  |
| 1343 | s7-ntm notes | WITS has no NTM data for Mali | no data | MLI in data availability: False; MLI summary page has ratios: False | data/raw/wits_ntm/wits_ntm_dataavailability.html | match | 1 |  |
| 1344 | s7-tariff-ranks | MFN applied tariff, simple average, all products (2025): value, world rank, SSA rank, ties, 2 medians | 12.0% / 95 of 132 / 10 of 36 / 15 worldwide, 14 in the region / 7.7% / 12.0% | 12.0% / 95 of 132 / 10 of 36 / 15 worldwide, 14 in the region / 7.7% / 12.0% | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 8 |  |
| 1345 | s7-tariff-ranks | MFN applied tariff, simple average, agricultural products (2025): value, world rank, SSA rank, ties, 2 medians | 15.7% / 84 of 132 / 12 of 36 / 14 worldwide, 13 in the region / 12.3% / 15.7% | 15.7% / 84 of 132 / 12 of 36 / 14 worldwide, 13 in the region / 12.3% / 15.7% | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 8 |  |
| 1346 | s7-tariff-ranks | MFN applied tariff, simple average, non-agricultural products (2025): value, world rank, SSA rank, ties, 2 medians | 11.5% / 97 of 132 / 11 of 36 / 13 worldwide, 13 in the region / 7.0% / 11.5% | 11.5% / 97 of 132 / 11 of 36 / 13 worldwide, 13 in the region / 7.0% / 11.5% | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 8 |  |
| 1347 | s7-tariff-ranks | MFN applied tariff, trade-weighted average, all products (2024): value, world rank, SSA rank, ties, 2 medians | 9.2% / 77 of 111 / 11 of 30 / 1 worldwide, 1 in the region / 6.6% / 10.2% | 9.2% / 77 of 111 / 11 of 30 / 1 worldwide, 1 in the region / 6.6% / 10.2% | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 8 |  |
| 1348 | s7-tariff-ranks | Share of subheadings with an applied duty above 15% (international peaks) (2025): value, world rank, SSA rank, ties, ... | 38.6% / 106 of 132 / 13 of 36 / 14 worldwide, 14 in the region / 10.8% / 38.6% | 38.6% / 106 of 132 / 13 of 36 / 14 worldwide, 14 in the region / 10.8% / 38.6% | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 8 |  |
| 1349 | s7-tariff-ranks | Share of subheadings with a WTO binding (WTO schedule (no year)): value, world rank, SSA rank, ties, 2 medians | 100.0% / 1 of 138 / 1 of 41 / 68 worldwide, 11 in the region / 99.9% / 38.9% | 100.0% / 1 of 138 / 1 of 41 / 68 worldwide, 11 in the region / 99.9% / 38.9% | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 8 |  |
| 1350 | s7-tariff-ranks note | N 132 = 120 with 2025 + 12 with 2024; 14 without bound schedule; SSA 36 of 48; EU once | 132; 120; 12; 14; 36 | 132; 120; 12; 14; 36; EU row True | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 5 | years: {2025.0: 120, 2024.0: 12} |
| 1351 | s7-tariff-ranks rank field | MFN simple average all products 2025 | (95, 132, 10, 36) | (95, 132, 10, 36) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 4 |  |
| 1352 | s7-tariff-peers rank field | MFN simple average all products 2025 | (95, 132, 10, 36) | (95, 132, 10, 36) | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 4 |  |
| 1353 | s7-tariff-peers | SEN Simple average, all products | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1354 | s7-tariff-peers | SEN Simple average, agricultural products | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1355 | s7-tariff-peers | SEN Simple average, non-agricultural products | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1356 | s7-tariff-peers | SEN Trade-weighted average, all products | 9.2 | 9.2 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1357 | s7-tariff-peers | CIV Simple average, all products | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1358 | s7-tariff-peers | CIV Simple average, agricultural products | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1359 | s7-tariff-peers | CIV Simple average, non-agricultural products | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1360 | s7-tariff-peers | CIV Trade-weighted average, all products | 8.3 | 8.3 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1361 | s7-tariff-peers | GHA Simple average, all products | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1362 | s7-tariff-peers | GHA Simple average, agricultural products | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1363 | s7-tariff-peers | GHA Simple average, non-agricultural products | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1364 | s7-tariff-peers | GHA Trade-weighted average, all products | 10.0 | 10.0 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1365 | s7-tariff-peers | MLI Simple average, all products | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1366 | s7-tariff-peers | MLI Simple average, agricultural products | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1367 | s7-tariff-peers | MLI Simple average, non-agricultural products | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1368 | s7-tariff-peers | MLI Trade-weighted average, all products | 10.4 | 10.4 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1369 | s7-tariff-peers | SSF Simple average, all products (SSA median of 36) | 12.0 | 12.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1370 | s7-tariff-peers | SSF Simple average, agricultural products (SSA median of 36) | 15.7 | 15.7 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1371 | s7-tariff-peers | SSF Simple average, non-agricultural products (SSA median of 36) | 11.5 | 11.5 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1372 | s7-tariff-peers | SSF Trade-weighted average, all products (SSA median of 30) | 10.2 | 10.2 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1373 | s7-tariff-peers note | Trade-weighted years SEN 2024, CIV 2024, GHA 2023, MLI 2023; SSA N 36 / 30 | SEN 2024, CIV 2024, GHA 2023, MLI 2023; 36; 30 | {'SEN': 2024, 'CIV': 2024, 'GHA': 2023, 'MLI': 2023}; 36; 30 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 6 |  |
| 1374 | s7-bound-applied | SEN: binding coverage, bound avg, max bound, applied avg, max applied, applied >15% | [100.0, 30.0, 30.0, 12.0, 35.0, 38.6] | [100.0, 30.0, 30.0, 12.0, 35.0, 38.6] | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 6 |  |
| 1375 | s7-bound-applied | CIV: binding coverage, bound avg, max bound, applied avg, max applied, applied >15% | [33.6, 11.2, 64.0, 12.0, 35.0, 38.6] | [33.6, 11.2, 64.0, 12.0, 35.0, 38.6] | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 6 |  |
| 1376 | s7-bound-applied | CIV: share with no ceiling = 100 - coverage | 66.4 | 66.4 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1377 | s7-bound-applied | GHA: binding coverage, bound avg, max bound, applied avg, max applied, applied >15% | [14.9, 91.9, 99.0, 12.0, 35.0, 38.6] | [14.9, 91.9, 99.0, 12.0, 35.0, 38.6] | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 6 |  |
| 1378 | s7-bound-applied | GHA: share with no ceiling = 100 - coverage | 85.1 | 85.1 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1379 | s7-bound-applied | MLI: binding coverage, bound avg, max bound, applied avg, max applied, applied >15% | [40.0, 29.1, 75.0, 12.0, 35.0, 38.6] | [40.0, 29.1, 75.0, 12.0, 35.0, 38.6] | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 6 |  |
| 1380 | s7-bound-applied | MLI: share with no ceiling = 100 - coverage | 60.0 | 60.0 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 |  |
| 1381 | s7-bound-applied / s7-tariff-ranks | SEN binding coverage raw cell (100 = full binding per WTO technical note) | 100.0 / every tariff line bound | '100 ' format @ | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 1 | WTO note: full coverage is printed as 100 without decimals; 100.0 would mean rounded |
| 1382 | s7-bloc-members | 15 countries: MFN simple average and its year | 15 cells | 15 match | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 30 | [] |
| 1383 | s7-bloc-members takeaway | 14 of 15 apply 12.0%; exception CPV 11.9 (2024) | 14; CPV 11.9 (2024) | 14; ['11.9 (2024)'] | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 2 |  |
| 1384 | s7-market-access note | WTO duty faced in top 5 markets, all products (trade summary col 18) | 0.1 | 0.1 | data/raw/wto_tariff_profiles/TradeSummary_E.zip | match | 1 |  |
| 1385 | s7-cet-bands | Agricultural subheadings, 2025 (% of subheadings) (5 bands) | [0.0, 26.6, 18.9, 43.8, 10.8] | [0.0, 26.6, 18.9, 43.8, 10.8]; ranges between bands [0.0, 0.0, 0.0, 0.0] | data/raw/wto_tariff_profiles/SN_e.pdf | match | 5 |  |
| 1386 | s7-cet-bands | Non-agricultural subheadings, 2025 (% of subheadings) (5 bands) | [2.0, 40.5, 21.4, 35.5, 0.5] | [2.0, 40.5, 21.4, 35.5, 0.5]; ranges between bands [0.0, 0.0, 0.0, 0.0] | data/raw/wto_tariff_profiles/SN_e.pdf | match | 5 |  |
| 1387 | s7-cet-bands | Agricultural imports, 2024 (% of import value) (5 bands) | [0.0, 37.9, 36.0, 15.8, 10.3] | [0.0, 37.9, 36.0, 15.8, 10.3]; ranges between bands [0.0, 0.0, 0.0, 0.0] | data/raw/wto_tariff_profiles/SN_e.pdf | match | 5 |  |
| 1388 | s7-cet-bands | Non-agricultural imports, 2024 (% of import value) (5 bands) | [15.7, 36.7, 29.8, 17.5, 0.3] | [15.7, 36.7, 29.8, 17.5, 0.3]; ranges between bands [0.0, 0.0, 0.0, 0.0] | data/raw/wto_tariff_profiles/SN_e.pdf | match | 5 |  |
| 1389 | s7-cet-bands note | Senegal distinct MFN applied rates and max applied duty | 5; 35 | 5;      35 | data/raw/wto_tariff_profiles/TariffProfilesSummary_E.zip | match | 2 |  |
| 1390 | s7-market-access | 10 market-product rows x 6 (year, exports, MFN weighted, margin, after-pref = MFN - margin, duty-free value %) | 60 cells | 60 match | data/raw/wto_tariff_profiles/SN_e.pdf | match | 60 | [] |
| 1391 | s7-market-access | Export-weighted total row (exports, MFN, margin, after-pref, duty-free %) | 4,612 / 6.6 / 6.5 / 0.1 / 97.4 | 4,612 / 6.6 / 6.5 / 0.1 / 97.4 | data/raw/wto_tariff_profiles/SN_e.pdf | match | 5 | unrounded: MFN 6.583, margin 6.456, after 0.127, df 97.352 |
| 1392 | s7-market-access takeaway | about 6.6% MFN, about 0.1% after preferences, 97% duty-free; Mali non-ag 100% duty-free | 6.6; 0.1; 97; 100 | 6.58; 0.13; 97.4; 100.0 | data/raw/wto_tariff_profiles/SN_e.pdf | match | 4 |  |
| 1393 | s7-restrictions | Mali top non-ag market: 1,315 million US$ in 2023, all duty-free | 1,315; 2023; 100 | 1,315; 2023; 100.0 | data/raw/wto_tariff_profiles/SN_e.pdf | match | 3 |  |
| 1394 | s7-bound-applied / s7-cet-bands / s7-restrictions | 35% band share: 10.8% ag, 0.5% non-ag subheadings; 10.3% ag imports; 20% band 43.8% ag | 10.8; 0.5; 10.3; 43.8 | 10.8; 0.5; 10.3; 43.8 | data/raw/wto_tariff_profiles/SN_e.pdf | match | 4 |  |
| 1395 | s7-tariff-ranks / s7-tariff-peers | Trade-weighted average all products 9.2 (site labels it 2024 = import-weight year) | 9.2 (2024) | 9.2 (PDF label 2025, imports 2024) | data/raw/wto_tariff_profiles/SN_e.pdf | match | 1 | OBS: WTO prints the tariff year 2025 on this line; the weights are 2024 imports. Site label 2024 is the weight year. |
| 1396 | s9-monthly-ramp | every point vs clean file (value) | 106 pts | 106 match | data/clean/ansd_bmsce_monthly.csv | match | 106 | [] |
| 1397 | s9-monthly-ramp | every point found on the row of the cited raw bulletin page | 106 pts | 106 found | data/raw/ansd/bmsce_*.pdf | match | 106 | [] |
| 1398 | s9-monthly-tonnes | every point vs clean file (net_weight) | 106 pts | 106 match | data/clean/ansd_bmsce_monthly.csv | match | 106 | [] |
| 1399 | s9-monthly-tonnes | every point found on the row of the cited raw bulletin page | 106 pts | 106 found | data/raw/ansd/bmsce_*.pdf | match | 106 | [] |
| 1400 | s9-monthly-* notes / page | Crude exports 2025, million tonnes | 5.12 | 5.11989 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1401 | s9-monthly-* notes / page | Crude exports 2025, billion FCFA | 1528 | 1527.996 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1402 | s9-monthly-* notes / page | Crude Jan-Sep 2026, million tonnes | 4.29 | 4.28754 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1403 | s9-monthly-* notes / page | Crude Jan-Sep 2025, million tonnes | 3.79 | 3.78996 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1404 | s9-monthly-* notes / page | Tonnes Jan-Sep 2026 vs 2025, % | 13.1 | 13.1288 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1405 | s9-monthly-* notes / page | Value Jan-Sep 2026 vs 2025, % | 33.0 | 32.972 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1406 | s9-monthly-* notes / page | Average value per kg Jan-Sep 2026 vs 2025, % | 17.5 | 17.5404 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1407 | s9-monthly-* notes / page | Crude imports 2023, million tonnes | 1.32 | 1.31819 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1408 | s9-monthly-* notes / page | Crude imports 2024, million tonnes | 1.18 | 1.17533 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1409 | s9-monthly-* notes / page | Crude imports 2025, million tonnes | 1.42 | 1.42087 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1410 | s9-monthly-* notes / page | Pre-first-oil crude Jun-Dec 2023, bn FCFA | 10.7 | 10.701 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1411 | s9-monthly-* notes / page | Pre-first-oil crude Jan-May 2024, bn FCFA | 8.4 | 8.382 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1412 | s9-monthly-* notes / page | Crude 2024-06, bn FCFA | 2.2 | 2.23 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1413 | s9-monthly-* notes / page | Crude 2024-07, bn FCFA | 0.2 | 0.199 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1414 | s9-monthly-* notes / page | Crude 2024-08, bn FCFA | 0.5 | 0.528 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1415 | s9-monthly-* notes / page | Crude 2024-09, bn FCFA | 117.5 | 117.459 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1416 | s9-monthly-* notes / page | Crude 2024-09, thousand tonnes | 333 | 333.141 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1417 | s9-monthly-* notes / page | First month crude > 10% of exports | 2024-09 | 2024-09 | data/clean/ansd_bmsce_monthly.csv | match | 1 |  |
| 1418 | s9-monthly-* notes / page | Other petroleum products 2024-07, bn FCFA | 163.5 | 163.522 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1419 | s9-monthly-* notes / page | Other products unit value 2024-07, FCFA per kg | 549 | 548.501 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1420 | s9-monthly-* notes / page | Other products unit value 2024-06, FCFA per kg | 556 | 555.862 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1421 | s9-monthly-* notes / page | Other products unit value 2024-08, FCFA per kg | 553 | 552.865 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1422 | s9-monthly-* notes / page | Crude unit value 2024-09, FCFA per kg | 353 | 352.58 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1423 | s9-monthly-* notes / page | First positive LNG month; value and tonnes | 2025-05; 9.0 bn; 36 kt | 2025-05; 9.00; 35.7 | data/clean/ansd_bmsce_monthly.csv | match | 3 |  |
| 1424 | s9-monthly-* notes / page | Crude months in 2025 ranged 36 to 303 bn FCFA | 36; 303 | 36.3; 303.1 | data/clean/ansd_bmsce_monthly.csv | match | 2 |  |
| 1425 | s9-monthly-* notes / page | Crude + LNG share of 2025 exports, % | 28.3 | 28.315 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1426 | s9-monthly-* notes / page | Crude + LNG share of Jan-Sep 2026 exports, % | 34.5 | 34.5392 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 |  |
| 1427 | s9-monthly-* notes / page | Plateau note: crude months in production (11 Jun 2024 to end-2025 = 19, to Sep 2026 = 28) | 28 | 28 | data/clean/ansd_bmsce_monthly.csv (points traced to raw above) | match | 1 | months Jun 2024 - Sep 2026 inclusive |
| 1428 | s9-monthly-* notes / page | Monthly total exports (Tableau 1, FCFA) 2025-01..2026-09 found on cited raw page | 21 months | 21 found | data/raw/ansd/bmsce_*.pdf | match | 21 | [] |
| 1429 | s9-growth-split | series 'World Bank growth forecast (April 2026)' (MPO April 2026 table, SSA volume PDF p.77) | 4 pts | 4 match | data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | match | 4 | [] |
| 1430 | s9-current-account | series 'Current account (World Bank MPO April 2026, with forecast)' (MPO April 2026 table, SSA volume PDF p.77) | 6 pts | 6 match | data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | match | 6 | [] |
| 1431 | s9-fiscal-balance | series 'Overall fiscal balance (World Bank MPO April 2026, with forecast)' (MPO April 2026 table, SSA volume PDF p.77) | 6 pts | 6 match | data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | match | 6 | [] |
| 1432 | s9-debt | series 'Senegal (World Bank MPO April 2026, with forecast)' (MPO April 2026 table, SSA volume PDF p.77) | 6 pts | 6 match | data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | match | 6 | [] |
| 1433 | s9 notes / page | MPO: CA 2024 -12.5, 2025 -5.5, 2026 -6.2; debt 111.0 / 122.7 / 118.9, 2028 118.2; growth 2024 6.1, 2026 2.2; deficit ... | -12.5; -5.5; -6.2; 111.0; 122.7; 118.9; 118.2; 6.1; 2.2; -4.0 | -12.5; -5.5; -6.2; 111.0; 122.7; 118.9; 118.2; 6.1; 2.2; -4.0 | data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf | match | 10 |  |
| 1434 | s9-current-account | series 'Current account (BCEAO balance of payments)' 2019-2024 (BCEAO 2024 Tableau 1, OCR) | 6 pts | 6 match | data/raw/bceao/ocr_bop2024/page_21.txt | match | 6 | [] |
| 1435 | s9-what-to-watch | BCEAO primary income balance % GDP 2024 / 2023 | -5.5 / -3.7 | -5.51 / -3.71 (from -1096.8 / 19893.0 and -690.1 / 18619.5 bn FCFA) | data/raw/bceao/ocr_bop2024/page_21.txt | match | 2 |  |
| 1436 | s9-current-account note | BCEAO CA 2024 -11.3 | -11.3 | -11.3 | data/raw/bceao/ocr_bop2024/page_21.txt | match | 1 |  |
| 1437 | s9-waemu-inflation | 9 rows x 4 periods (Tableau 2.3.2.1, bulletin PDF p.60; clean file says p.58) | 36 values | 36 match | data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf | match | 36 | [] |
| 1438 | s9-waemu-inflation / page / what-to-watch | SEN rank of 8 (1 = lowest): 2025 and Sept 2026; WAEMU averages 0.0 and 1.9 | 7 of 8; 2 of 8; 0.0; 1.9 | 7 of 8; 2 of 8; 0.0; 1.9 | data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf | match | 4 |  |
| 1439 | s9-timeline | 19 rows: quote found verbatim (whitespace and apostrophes normalised) in the cited raw file | 19 rows | 18 found, 1 data row (ANSD) checked separately | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf; data/raw/bceao/BCEAO_Chronologie_UMOA_ed... | match | 19 | [] |
| 1440 | s9 notes / page / timeline | 12 January 1994 | see item | found | data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf | match | 1 |  |
| 1441 | s9 notes / page / timeline | IMF PR 24/226: approved June 26, 2023 | see item | found | data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html | match | 1 |  |
| 1442 | s9 notes / page / timeline | IMF PR 25/282: 118.8 percent at end-2024 | see item | found | data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html | match | 1 |  |
| 1443 | s9 notes / page / timeline | IMF PR 26/282: US$2.2 billion, 36-month ECF | see item | found | data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html | match | 1 |  |
| 1444 | s9 notes / page / timeline | IMF PR 26/282: 36-month | see item | found | data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html | match | 1 |  |
| 1445 | s9 notes / page / timeline | IMF PR 26/282: non-hydrocarbon growth 4.7% y-o-y Q1 2026 | see item | found | data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html | match | 1 |  |
| 1446 | s9 notes / page / timeline | IMF staff: deficit 13.4% (2024) to 6.4% (2025) | see item | found | data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.html | match | 1 |  |
| 1447 | s9 notes / page / timeline | IMF CR 19/28: hydrocarbon revenue 0.5% 0.9% 1.6% of GDP | see item | found | data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf | match | 1 |  |
| 1448 | s9 notes / page / timeline | IMF CR 23/250: at least 10 percent to the intergenerational fund | see item | found | data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf | match | 1 |  |
| 1449 | s9 notes / page / timeline | BCEAO 2024: China 65.0% of crude volume | see item | found | data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf | match | 1 |  |
| 1450 | s9 notes / page / timeline | BCEAO 2024: real GDP growth 2024 6.1% | see item | found | data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf | match | 1 |  |
| 1451 | s9 notes / page / timeline | WB MPO April 2026 (Senegal doc): growth 2.2% in 2026 | see item | found | data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf | match | 1 |  |
| 1452 | s9 notes / page / timeline | WB MPO April 2025: Court of Auditors end-2023 debt 99.7% | see item | found | data/raw/worldbank/T1.6/wb_mpo_ssa_2025_04.pdf | match | 1 |  |
| 1453 | s9-current-account | series 'Current account (IMF WEO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16 | [] |
| 1454 | s9-current-account | series 'Trade balance, goods and services (IMF Africa REO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_BT_GDP.json | match | 16 | [] |
| 1455 | s9-current-account | series "Côte d'Ivoire current account (IMF WEO)" | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16 | [] |
| 1456 | s9-current-account | series 'Ghana current account (IMF WEO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16 | [] |
| 1457 | s9-current-account | series 'Mali current account (IMF WEO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 16 | [] |
| 1458 | s9-debt | series 'Senegal (IMF WEO, general government)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16 | [] |
| 1459 | s9-debt | series "Côte d'Ivoire" | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16 | [] |
| 1460 | s9-debt | series 'Ghana' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16 | [] |
| 1461 | s9-debt | series 'Mali' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16 | [] |
| 1462 | s9-debt | series 'Sub-Saharan Africa (IMF aggregate)' = IMF aggregate SSA | 16 pts | 16 match (sum abs diff 0.0000) | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 16 |  |
| 1463 | s9-fiscal-balance | series 'Revenue excluding grants (IMF Africa REO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match | 16 | [] |
| 1464 | s9-fiscal-balance | series 'Overall fiscal balance (IMF WEO)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match | 16 | [] |
| 1465 | s9-growth-split | series 'Real GDP growth (IMF)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 16 | [] |
| 1466 | s9-growth-split | series 'Non-oil real GDP growth (IMF)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 16 | [] |
| 1467 | s9-rer-under-peg | series 'Real effective exchange rate (IMF)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 16 | [] |
| 1468 | s9-rer-under-peg | series 'Nominal effective exchange rate (IMF)' | 16 pts | 16 match | data/raw/imf/datamapper/imf_datamapper_ENEER.json | match | 16 | [] |
| 1469 | s9-rer-under-peg | series 'Bilateral real rate vs euro area (ours, from WDI CPIs)' | 16 pts | 16 match | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16 | [] |
| 1470 | s9-rer-under-peg | series 'Bilateral real rate vs France (check, WDI CPI indexes)' | 16 pts | 16 match | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match | 16 | [] |
| 1471 | s9-inflation-gap | series 'Senegal minus euro area' | 16 pts | 16 match | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16 | [] |
| 1472 | s9-inflation-gap | series "Côte d'Ivoire minus euro area" | 16 pts | 16 match | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16 | [] |
| 1473 | s9-inflation-gap | series 'Mali minus euro area' | 16 pts | 16 match | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 16 | [] |
| 1474 | s9-sector-shares | series 'Manufacturing' | 16 pts | 16 match | data/raw/worldbank/wdi_NV.IND.MANF.ZS_2000-2025.json | match | 16 | [] |
| 1475 | s9-sector-shares | series 'Agriculture, forestry and fishing' | 16 pts | 16 match | data/raw/worldbank/wdi_NV.AGR.TOTL.ZS_2000-2025.json | match | 16 | [] |
| 1476 | s9-sector-shares | series 'Services' | 16 pts | 16 match | data/raw/worldbank/wdi_NV.SRV.TOTL.ZS_2000-2025.json | match | 16 | [] |
| 1477 | s9 charts / page | CA 2023 / 2024 / 2025 (WEO) | -19.8 | -19.8 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 1 |  |
| 1478 | s9 charts / page | CA 2024 | -11.5 | -11.5 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 1 |  |
| 1479 | s9 charts / page | CA 2025 | -1.2 | -1.2 | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | match | 1 |  |
| 1480 | s9-current-account note | Exports of G&S % GDP 2023 (REO) | 22.8 | 22.8068 | data/raw/imf/datamapper/imf_datamapper_BX_GDP.json | match | 1 |  |
| 1481 | s9-current-account note | Exports % GDP 2025 | 32.4 | 32.4479 | data/raw/imf/datamapper/imf_datamapper_BX_GDP.json | match | 1 |  |
| 1482 | s9-current-account note | Terms of trade 2022 (2010 = 100) | 93 | 93.065 | data/raw/imf/datamapper/imf_datamapper_TTT.json | match | 1 |  |
| 1483 | s9-current-account note | Terms of trade 2025 | 121 | 120.596 | data/raw/imf/datamapper/imf_datamapper_TTT.json | match | 1 |  |
| 1484 | s9-current-account note | Net FDI % GDP 2023 (REO) | 15.4 | 15.3742 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match | 1 |  |
| 1485 | s9-current-account note | Net FDI % GDP 2025 | 3.3 | 3.3109 | data/raw/imf/datamapper/imf_datamapper_BFD_GDP.json | match | 1 |  |
| 1486 | s9-debt note | WEO debt 2023 | 120.6 | 120.6 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1487 | s9-debt note | WEO debt 2024 | 136.1 | 136.1 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1488 | s9-debt note | WEO debt 2025 | 127.7 | 127.7 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1489 | s9-debt takeaway | Debt 2025 rounded | 128 | 127.7 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1490 | s9-debt takeaway | Debt 2019 | 80 | 79.5 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1491 | s9-debt note | Rise 2019-2025, points (about 48) | 48 | 48.2 | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | match | 1 |  |
| 1492 | s9-fiscal-balance note | Revenue excl. grants 2023 | 19.7 | 19.7168 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match | 1 |  |
| 1493 | s9-fiscal-balance note | Revenue excl. grants 2024 | 19.9 | 19.8763 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match | 1 |  |
| 1494 | s9-fiscal-balance note | Revenue excl. grants 2025 | 20.3 | 20.3146 | data/raw/imf/datamapper/imf_datamapper_GGRXG_GDP.json | match | 1 |  |
| 1495 | s9-fiscal-balance note | Deficit 2024 (WEO) | -13.7 | -13.7 | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match | 1 |  |
| 1496 | s9-fiscal-balance note | Deficit 2025 | -6.4 | -6.4 | data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json | match | 1 |  |
| 1497 | s9-growth-split note | Growth 2024 | 6.5 | 6.5 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 1 |  |
| 1498 | s9-growth-split note | Growth 2025 | 6.7 | 6.7 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 1 |  |
| 1499 | s9-growth-split note | Non-oil growth 2024 | 3.0 | 3.0145 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 1 |  |
| 1500 | s9-growth-split note | Non-oil growth 2025 | 2.2 | 2.2274 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 1 |  |
| 1501 | s9-growth-split note | Oil contribution 2024 (roughly 3.5) | 3.5 | 3.4855 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 1 | headline minus non-oil |
| 1502 | s9-growth-split note | Oil contribution 2025 (roughly 4.5) | 4.5 | 4.4726 | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | match | 1 | headline minus non-oil |
| 1503 | s9-growth-split note | Non-oil growth avg 2015-2019 | 6.2 | 6.1871 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 1 |  |
| 1504 | s9-rer-under-peg | REER change 2022-2025 % | 8.2 | 8.2173 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 1 |  |
| 1505 | s9-rer-under-peg | NEER change 2022-2025 % | 13.3 | 13.3012 | data/raw/imf/datamapper/imf_datamapper_ENEER.json | match | 1 |  |
| 1506 | s9-rer-under-peg | Bilateral real rate change 2022-2025 % | -2.4 | -2.3952 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1507 | s9-rer-under-peg note | REER change since 2023 % | 5.7 | 5.7172 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 1 |  |
| 1508 | s9-rer-under-peg note | Bilateral change since 2023 % | -2.4 | -2.3888 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1509 | s9-what-to-watch | Bilateral index 2025 | 97.7 | 97.7095 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1510 | s9-what-to-watch | REER index 2025 (2010 = 100) | 101.1 | 101.0905 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 1 |  |
| 1511 | s9-rer-under-peg note | France-only bilateral 2025 | 106.5 | 106.5483 | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match | 1 |  |
| 1512 | s9-rer-under-peg note | France-only change since 2022 % | 0.3 | 0.3383 | data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json | match | 1 |  |
| 1513 | s9-inflation-gap note | Gap 2023 | 0.0 | -0.007 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1514 | s9-inflation-gap note | Gap 2024 | -1.5 | -1.452 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1515 | s9-inflation-gap note | Gap 2025 | -1.0 | -1.0071 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1516 | s9-inflation-gap note | SEN WDI inflation 2025 | 1.5 | 1.459 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1517 | s9-inflation-gap note | Euro area 2025 | 2.5 | 2.4661 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1518 | s9-inflation-gap note | SEN WEO inflation 2025 | 1.4 | 1.4 | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | match | 1 |  |
| 1519 | s9-sector-shares note | Manufacturing 2015 | 17.0 | 17.0431 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1520 | s9-sector-shares note | Manufacturing 2023 | 14.5 | 14.5435 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1521 | s9-sector-shares note | Manufacturing 2025 | 13.2 | 13.2025 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1522 | s9-sector-shares note | Services 2015 | 51.4 | 51.4369 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1523 | s9-sector-shares note | Services 2023 | 49.6 | 49.5867 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1524 | s9-sector-shares note | Services 2025 | 46.3 | 46.331 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1525 | s9-sector-shares note | Agriculture 2015 | 14.3 | 14.2826 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1526 | s9-sector-shares note | Agriculture 2023 | 17.4 | 17.4113 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1527 | s9-sector-shares note | Agriculture 2025 | 17.1 | 17.0839 | data/raw/worldbank/wdi_NV.*_2000-2025.json | match | 1 |  |
| 1528 | s9-current-account rank / note / takeaway / page | CA 2025 rank (1 = largest surplus) | 96 of 192 / 15 of 47 | WB economies (UVK->XKX, WBG->PSE mapped): 95 of 193 / 15 of 47; IMF codes matched to regions.csv as-is: 96 ... | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1529 | s9-current-account note / takeaway | CA 2023 rank | 183 of 192 / 46 of 47 | WB economies (UVK->XKX, WBG->PSE mapped): 184 of 193 / 46 of 47; IMF codes matched to regions.csv as-is: 18... | data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1530 | s9-debt rank / takeaway / page | Debt 2025 rank (1 = lowest) | 181 of 190 / 45 of 46 | WB economies (UVK->XKX, WBG->PSE mapped): 182 of 191 / 45 of 46; IMF codes matched to regions.csv as-is: 18... | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1531 | s9-debt note | Debt 2023 rank | 179 of 190 / 43 of 46 | WB economies (UVK->XKX, WBG->PSE mapped): 180 of 191 / 43 of 46; IMF codes matched to regions.csv as-is: 17... | data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1532 | s9-growth-split rank / takeaway / page | Growth 2025 rank (1 = fastest) | 22 of 193 / 8 of 47 | WB economies (UVK->XKX, WBG->PSE mapped): 21 of 194 / 8 of 47; IMF codes matched to regions.csv as-is: 22 o... | data/raw/imf/datamapper/imf_datamapper_NGDP_RPCH.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1533 | s9-inflation-gap rank / takeaway / page | WEO inflation 2025 rank (1 = lowest) | 46 of 193 / 11 of 47 | WB economies (UVK->XKX, WBG->PSE mapped): 46 of 194 / 11 of 47; IMF codes matched to regions.csv as-is: 46 ... | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1534 | s9-inflation-gap note | WEO inflation 2024 rank | 16 of 193 / 2 of 47 | WB economies (UVK->XKX, WBG->PSE mapped): 16 of 194 / 2 of 47; IMF codes matched to regions.csv as-is: 16 o... | data/raw/imf/datamapper/imf_datamapper_PCPIPCH.json | mismatch | 4 | M3: site reproduced only when Kosovo (UVK) and West Bank and Gaza (WBG) drop out through unmatched IMF codes and Taiwan (TWN, not a World Bank economy) is ra... |
| 1535 | s9-growth-split note | Non-oil growth 2025 SSA rank in IMF Africa file (1 = fastest) | 34 of 43 | 34 of 43 | data/raw/imf/datamapper/imf_datamapper_NGDPXO_RPCH.json | match | 2 |  |
| 1536 | s9-rer-under-peg rank / note / what-to-watch | REER change 2022-2025 SSA rank (1 = smallest real appreciation) | 25 of 42 | 25 of 42 | data/raw/imf/datamapper/imf_datamapper_EREER.json | match | 2 |  |
| 1537 | s9-export-mix | 7 groups x 7 years (BACI 2019-2024, Comtrade 2025) | 49 pts | 49 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) + data/raw/comtrade/T1.2_com... | match | 49 | [] |
| 1538 | s9-export-mix takeaway | Crude + gas share 2023 (BACI) | 0.4 | 0.4085 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1539 | s9-export-mix takeaway | Crude + gas share 2024 (BACI) | 13.6 | 13.6183 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1540 | s9-export-mix takeaway | Crude + gas share 2025 (Comtrade) | 28.5 | 28.4655 | Comtrade 2025 | match | 1 |  |
| 1541 | s9-export-mix takeaway | Total exports 2025 bn (Comtrade) | 10.0 | 9.974 | Comtrade 2025 | match | 1 |  |
| 1542 | s9-export-mix note | Crude alone 2024 share (BACI) | 13.5 | 13.4543 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1543 | s9-export-mix note | Crude alone 2025 share (Comtrade) | 26.4 | 26.3743 | Comtrade 2025 | match | 1 |  |
| 1544 | s9-export-mix note | BACI total exports 2024 bn | 6.83 | 6.82764 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1545 | s9-export-mix note | BACI crude 2024 bn | 0.92 | 0.91861 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1546 | s9-export-mix note | Senegal's report total 2024 bn | 6.31 | 6.31048 | Comtrade 2024 | match | 1 |  |
| 1547 | s9-export-mix note | Senegal's report crude 2024 bn | 0.76 | 0.76388 | Comtrade 2024 | match | 1 |  |
| 1548 | s9-export-mix takeaway / what-to-watch / home | Non-oil exports 2023 (total - HS 2709, 2710, 2711; Senegal report) | 4.2 | 4.1817 | Comtrade 2023 | match | 1 |  |
| 1549 | s9-export-mix takeaway / what-to-watch / home | Non-oil exports 2024 (total - HS 2709, 2710, 2711; Senegal report) | 4.3 | 4.2568 | Comtrade 2024 | match | 1 |  |
| 1550 | s9-export-mix takeaway / what-to-watch / home | Non-oil exports 2025 (total - HS 2709, 2710, 2711; Senegal report) | 5.7 | 5.6744 | Comtrade 2025 | match | 1 |  |
| 1551 | s9-export-mix note | HS 271113 minimum share of HS 2711, 2019-2024 (at least 98.7) | 98.7 | 98.7166 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | by year {2019: 99.96, 2020: 98.72, 2021: 99.69, 2022: 99.73, 2023: 99.86, 2024: 99.98} |
| 1552 | s9-oil-destinations | Crude 2024 by partner (9 bars, partners < 0.5% grouped) | 9 pts | 9 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 9 | [] grouped: ['FRA', 'GBR', 'GIN', 'IND', 'KOR'] |
| 1553 | s9-oil-destinations note | BACI crude total 2024 USD m | 919 | 918.611 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | 13 partners |
| 1554 | s9-oil-destinations note | Number of crude partners 2024 | 13 | 13 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1555 | s9-oil-destinations | China share % | 63.5 | 63.491 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1556 | s9-oil-destinations | Europe share % (NLD, ESP, DEU, ITA, GIB, GBR) | 27.6 | 27.6192 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | Europe partners present: ['DEU', 'ESP', 'FRA', 'GBR', 'GIB', 'ITA', 'NLD'] |
| 1557 | s9-oil-destinations note | United States share % | 8.2 | 8.1805 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1558 | s9-oil-destinations takeaway | Sub-Saharan Africa share of crude % | 0.7 | 0.7093 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | SSA partners: ['GIN', 'MLI'] |
| 1559 | s9-oil-destinations takeaway | Netherlands share % | 9.4 | 9.419 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1560 | s9-oil-destinations takeaway | Spain share % | 8.3 | 8.3177 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1561 | s9-oil-destinations | Fish 2024 by partner (6 named + all others) | 7 pts | 7 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 7 | [] top6 ['CIV', 'ESP', 'FRA', 'ITA', 'GIN', 'CHN'] |
| 1562 | s9-oil-destinations note | Fish total 2024 USD m | 422 | 421.997 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1563 | s9-oil-destinations | Fish to SSA % | 38.5 | 38.5171 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1564 | s9-oil-destinations | Fish to Europe % (World Bank Europe & Central Asia region) | 40.2 | 40.1679 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 | Europe = WB ECS region; check definition if mismatch |
| 1565 | s9-oil-destinations takeaway | Fish: Cote d'Ivoire share % | 23.9 | 23.8995 | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 1 |  |
| 1566 | gravity notes | Sample: 201 partners, 4362 partner-years, 907 zeros (21%), 3455 positive, 193 OLS partners; dropped 0.19% of exports | 201; 4362; 907; 21%; 3455; 193; 0.19% | 201; 4362; 907; 20.8%; 3455; 193; 0.19% | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 7 |  |
| 1567 | gravity-coefficients | Table cells: coefficients, SEs, stars, N, R2 (OLS clustered by partner, France HC1, PPML) | 24 cells | 24 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 48 | [] |
| 1568 | gravity-coefficients (+ takeaway) | Plain-English: 8.2%, 10.5%, 55%, x9.47, x10.00, x13.71, x4.94, x67.7, PPML x12 and x5, 2.5 times Feyrer | 8.2, 10.5, 55, 9.47, 10.00, 13.71, 4.94, 67.7, 12, 5, 2.5 | 8.2, 10.5, 55, 9.47, 10.00, 13.71, 4.94, 67.7, 12, 5, 2.5 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 11 | [] |
| 1569 | gravity-distance-elasticity-by-year | 4 series x 22 years (core, 95% band, full) | 88 pts | 88 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 88 | [] series names: ['Senegal, size and distance only (comparable to class slide 8)', '95% band, lower', '95% band, upper', 'Senegal, full model (border, France... |
| 1570 | gravity-distance-elasticity-by-year takeaway | Core range -2.85 to -1.86; yearly averages core -2.41, full -1.23; 5.2 times Feyrer | -2.85; -1.86; -2.41; -1.23; 5.2 | -2.85; -1.86; -2.41; -1.23; 5.2 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 5 |  |
| 1571 | gravity-distance-scatter | 2024 exports on distance only: slope, HC1 SE, R2, partners | -1.81; 0.34; 11%; 157 | -1.81; 0.34; 11%; 157 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 4 |  |
| 1572 | gravity-distance-scatter takeaway | Five nearest partners | GMB, GNB, MRT, CPV, GIN | GMB, GNB, MRT, CPV, GIN | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 1 |  |
| 1573 | gravity-distance-scatter takeaway | ECOWAS partners: share of export-market GDP and of exports, 2024 | 0.5%; 33% | 0.53%; 33.4% | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 2 |  |
| 1574 | gravity-distance-scatter | 157 bubbles (distance km, exports US$ m) | 157 pts | 157 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 314 | [] OBS: 20 distances differ from mine by 0.1 km in the last shown digit (Earth radius or rounding choice), exports identical |
| 1575 | gravity-peer-distance-elasticity | SEN as exporter: distance coef, SE, GDP coef, R2, N; bar and 95% CI | (-2.37, 0.21, 0.77, 0.39, 3455); bar -2.374 | (np.float64(-2.37), np.float64(0.21), np.float64(0.77), np.float64(0.39), 3455); CI -2.784 to -1.965 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 6 | chart ci [-2.784] [-1.965] |
| 1576 | gravity-peer-distance-elasticity | CIV as exporter: distance coef, SE, GDP coef, R2, N; bar and 95% CI | (-2.65, 0.24, 1.07, 0.5, 3466); bar -2.647 | (np.float64(-2.65), np.float64(0.24), np.float64(1.07), np.float64(0.5), 3466); CI -3.116 to -2.177 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 6 | chart ci [-3.116] [-2.177] |
| 1577 | gravity-peer-distance-elasticity | GHA as exporter: distance coef, SE, GDP coef, R2, N; bar and 95% CI | (-2.32, 0.19, 1.32, 0.56, 3347); bar -2.321 | (np.float64(-2.32), np.float64(0.19), np.float64(1.32), np.float64(0.56), 3347); CI -2.692 to -1.949 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 6 | chart ci [-2.692] [-1.949] |
| 1578 | gravity-peer-distance-elasticity | MLI as exporter: distance coef, SE, GDP coef, R2, N; bar and 95% CI | (-1.56, 0.32, 0.93, 0.33, 2861); bar -1.562 | (np.float64(-1.56), np.float64(0.32), np.float64(0.93), np.float64(0.33), 2861); CI -2.180 to -0.945 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 6 | chart ci [-2.18] [-0.945] |
| 1579 | gravity notes | Mali's WB point 115 km from Bamako; CIV point labelled Yamoussoukro sits at Abidjan (Natural Earth cross-check, not a... | 115 km; at Abidjan | 115 km; 1.7 km from Abidjan, 215 km from Yamoussoukro | data/raw/naturalearth/T1.2_ne_10m_populated_places_simple_v5.1.2.zip | match | 2 |  |
| 1580 | gravity notes | BACI vs WDI (BX.GSR.MRCH.CD/BM.GSR.MRCH.CD): exports median gap +6%; imports 31% to 56% above | +6%; 31% to 56% | +6.2%; 30.8% to 56.1% (years 21/21) | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 3 | WDI BoP goods series (BX/BM.GSR.MRCH.CD, 2003-2023) reproduces it; WDI merchandise trade (TX/TM.VAL) gives +8.2% and 12.9% to 38.9%, so the note should name ... |
| 1581 | gravity-predicted-vs-observed | R2 2024 0.45; 34 partners > 10x above; 30 > 10x below | 0.45; 34; 30 | 0.45; 34; 30 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 3 |  |
| 1582 | gravity-predicted-vs-observed | 157 points (predicted, observed US$ m) | 157 pts | 157 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 314 | [] |
| 1583 | gravity-predicted-vs-observed takeaway | MLI observed / predicted 2024 | 1.6 | 1.64 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 1 |  |
| 1584 | gravity-predicted-vs-observed takeaway | CHN observed / predicted 2024 | 64.0 | 63.99 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 1 |  |
| 1585 | gravity-predicted-vs-observed takeaway | IND observed / predicted 2024 | 119.0 | 118.97 | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 1 |  |
| 1586 | gravity-partner-residuals | 20 partners x 2 models (exp of mean log residual 2020-2024) | 40 pts | 40 match | data/clean/trade_bilateral_totals.parquet (raw BACI zip not on Mac) + data/raw/worldban... | match | 40 | [] |
| 1587 | gravity-partner-residuals takeaway | AUS: main HS chapter and its share (2020-2024) | HS 71, 98% | HS 71, 98.2% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1588 | gravity-partner-residuals takeaway | IND: main HS chapter and its share (2020-2024) | HS 28, 76% | HS 28, 76.4% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1589 | gravity-partner-residuals takeaway | ARE: main HS chapter and its share (2020-2024) | HS 71, 96% | HS 71, 96.1% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1590 | gravity-predicted-vs-observed takeaway | MLI: main HS chapter and its share (2024-2024) | HS 27, 61% | HS 27, 60.5% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1591 | gravity-predicted-vs-observed takeaway | CHN: main HS chapter and its share (2024-2024) | HS 27, 57% | HS 27, 56.8% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1592 | gravity-predicted-vs-observed takeaway | IND: main HS chapter and its share (2024-2024) | HS 28, 67% | HS 28, 67.2% | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 2 |  |
| 1593 | gravity-partner-residuals takeaway | Ratios quoted: AUS 403, IND 185, ARE 93; MLI 86.0 -> 1.5, CIV 17.6 -> 1.5, BFA 14.3 -> 1.3 (from the series verified ... | 9 numbers | 9 match | data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac) | match | 9 | [] |
| 1594 | content/gravity.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 145 numbers | 145 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 145 | 0 of these counted as mismatch below |
| 1595 | content/home.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 374 numbers | 368 match verified chart numbers or own re-derivation; 6 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 368 | 6 of these counted as mismatch below |
| 1596 | content/home.md | Numbers repeating M1 / M2 / M3 values | 6 numbers | see M rows | see M1/M2/M3 | mismatch | 6 | M2 line 72: 8 of 212 -> 8 / 208 (x1); M2 line 74: 147 of 175 -> 145 / 173 (x1); M3 line 112: 46 of 193 -> 46 / 194 (x1); M3 line 114: 181 of 190 -> 182 / 191... |
| 1597 | content/s1.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 273 numbers | 273 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 273 | 0 of these counted as mismatch below |
| 1598 | content/s2.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 478 numbers | 478 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 478 | 0 of these counted as mismatch below |
| 1599 | content/s3.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 327 numbers | 322 match verified chart numbers or own re-derivation; 5 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 322 | 5 of these counted as mismatch below |
| 1600 | content/s3.md | Numbers repeating M1 / M2 / M3 values | 5 numbers | see M rows | see M1/M2/M3 | mismatch | 5 | M1 line 79: 62 of 212 -> 62 / 208 (x1); M1 line 81: 21 of 212 -> 21 / 208 (x1); M1 line 81: 78 of 212 -> 78 / 208 (x1); M1 line 81: 0.127 -> 0.126 (x1); M1 l... |
| 1601 | content/s4.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 310 numbers | 297 match verified chart numbers or own re-derivation; 13 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 297 | 13 of these counted as mismatch below |
| 1602 | content/s4.md | Numbers repeating M1 / M2 / M3 values | 13 numbers | see M rows | see M1/M2/M3 | mismatch | 13 | M2 line 7: 8 of 212 -> 8 / 208 (x1); M2 line 15: second highest of 212 -> 208 (x1); M2 line 49: 40 of 212 -> 40 / 208 (x1); M2 line 49: 147 of 175 -> 145 / 1... |
| 1603 | content/s5.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 201 numbers | 199 match verified chart numbers or own re-derivation; 2 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 199 | 2 of these counted as mismatch below |
| 1604 | content/s5.md | Numbers repeating M1 / M2 / M3 values | 2 numbers | see M rows | see M1/M2/M3 | mismatch | 2 | M2 line 77: 135 of 145 -> 134 / 144 (x1) |
| 1605 | content/s6.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 301 numbers | 301 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 301 | 0 of these counted as mismatch below |
| 1606 | content/s7.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 335 numbers | 335 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 335 | 0 of these counted as mismatch below |
| 1607 | content/s9.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 493 numbers | 467 match verified chart numbers or own re-derivation; 26 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 467 | 26 of these counted as mismatch below |
| 1608 | content/s9.md | Numbers repeating M1 / M2 / M3 values | 26 numbers | see M rows | see M1/M2/M3 | mismatch | 26 | M3 line 13: 181 of 190 -> 182 / 191 (x1); M3 line 47: 46 of 193 -> 46 / 194 (x1); M3 line 47: 16 of 193 -> 16 / 194 (x1); M3 line 61: 22 of 193 -> 21 / 194 (... |
| 1609 | analysis/gravity/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 166 numbers | 166 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 166 | 0 of these counted as mismatch below |
| 1610 | analysis/s1/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 327 numbers | 327 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 327 | 0 of these counted as mismatch below |
| 1611 | analysis/s2/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 494 numbers | 494 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 494 | 0 of these counted as mismatch below |
| 1612 | analysis/s3/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 244 numbers | 237 match verified chart numbers or own re-derivation; 7 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 237 | 7 of these counted as mismatch below |
| 1613 | analysis/s3/takeaways.md | Numbers repeating M1 / M2 / M3 values | 7 numbers | see M rows | see M1/M2/M3 | mismatch | 7 | M1 line 11: 62 of 212 -> 62 / 208 (x1); M1 line 11: 19 of 212 -> 19 / 208 (x1); M1 line 11: 21 of 212 -> 21 / 208 (x1); M1 line 11: 0.127 -> 0.126 (x1); M1 l... |
| 1614 | analysis/s4/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 214 numbers | 193 match verified chart numbers or own re-derivation; 21 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 193 | 21 of these counted as mismatch below |
| 1615 | analysis/s4/takeaways.md | Numbers repeating M1 / M2 / M3 values | 21 numbers | see M rows | see M1/M2/M3 | mismatch | 21 | M2 line 7: 8 of 212 -> 8 / 208 (x1); M2 line 9: 40 of 212 -> 40 / 208 (x1); M2 line 9: 147 of 175 -> 145 / 173 (x1); M2 line 9: 0.19 times the world median -... |
| 1616 | analysis/s5/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 285 numbers | 285 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 285 | 0 of these counted as mismatch below |
| 1617 | analysis/s6/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 420 numbers | 420 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 420 | 0 of these counted as mismatch below |
| 1618 | analysis/s7/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 267 numbers | 267 match verified chart numbers or own re-derivation; 0 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 267 | 0 of these counted as mismatch below |
| 1619 | analysis/s9/takeaways.md | Every number on the page (headings, list numbers, URL ids, class-date labels excluded) | 448 numbers | 420 match verified chart numbers or own re-derivation; 28 repeat M1/M2/M3 values | see charts and t51_pages*.py | match | 420 | 28 of these counted as mismatch below |
| 1620 | analysis/s9/takeaways.md | Numbers repeating M1 / M2 / M3 values | 28 numbers | see M rows | see M1/M2/M3 | mismatch | 28 | M3 line 11: 181 of 190 -> 182 / 191 (x1); M3 line 20: 96 of 192 -> 95 / 193 (x1); M3 line 20: 183 of 192 -> 184 / 193 (x1); M3 line 21: 46 of 193 -> 46 / 194... |
| 1621 | analysis/s1/takeaways.md | Primary gross enrollment 2015 | 84.9 | 84.8971 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 1 |  |
| 1622 | analysis/s1/takeaways.md | Primary gross enrollment 2019 | 83.3 | 83.2569 | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 1 |  |
| 1623 | analysis/s1/takeaways.md | No primary data 2016-2018 | none 2016-2018 | [] | data/raw/wdi/SE.PRM.ENRR/API_SE.PRM.ENRR_DS2_en_csv_v2_706.csv | match | 1 |  |
| 1624 | analysis/s1/takeaways.md | Tertiary gross enrollment 2024 | 15.3 | 15.3302 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match | 1 |  |
| 1625 | analysis/s1/takeaways.md | SSA tertiary series ends 2021 | 2021 | 2021 | data/raw/wdi/SE.TER.ENRR/API_SE.TER.ENRR_DS2_en_csv_v2_3015.csv | match | 1 |  |
| 1626 | analysis/s5/takeaways.md | TiVA identity: max /published FVA share - FVA / gross/ over 80 economies and all years | 0.0035 | 0.0035129 | data/raw/oecd_tiva/tiva2025_main{sh,lv}_total_allareas.csv | match | 1 | economies 80, years 28 |
| 1627 | analysis/s5/takeaways.md | SEN 2022 domestic value added USD m | 4813 | 4813.114 | data/raw/oecd_tiva/tiva2025_main{sh,lv}_total_allareas.csv | match | 1 |  |
| 1628 | analysis/s5/takeaways.md | SEN 2022 domestic value added in others' exports (derived = forward share x gross) USD m | 1222 | 1221.748 | data/raw/oecd_tiva/tiva2025_main{sh,lv}_total_allareas.csv | match | 1 |  |
| 1629 | analysis/s5/takeaways.md | WB GVC-related trade SEN 2022 USD m (clean; WITS raw zips git-ignored) | 2321 | 2320.801 | data/clean/gvc_wb_country_year.csv | match | 1 |  |
| 1630 | analysis/s5/takeaways.md | WB GVC-related share 2022 % | 37.2 | 37.1923 | data/clean/gvc_wb_country_year.csv | match | 1 |  |
| 1631 | analysis/s5/takeaways.md | WB pure_backward_share 2022 | 19.6 | 19.605 | data/clean/gvc_wb_country_year.csv | match | 1 |  |
| 1632 | analysis/s5/takeaways.md | WB pure_forward_share 2022 | 13.9 | 13.9482 | data/clean/gvc_wb_country_year.csv | match | 1 |  |
| 1633 | analysis/s5/takeaways.md | WB two_sided_share 2022 | 3.6 | 3.639 | data/clean/gvc_wb_country_year.csv | match | 1 |  |
| 1634 | content/gravity.md | Core yearly distance elasticity: most negative in 2015, least negative in 2008 | 2015; 2008 | 2015; 2008 | gravity-distance-elasticity-by-year (series re-derived in t51_gravity.py) | match | 2 |  |
| 1635 | content/s7.md | WAEMU report para 2.21-2.22: EBA for LDCs; AGOA eligibility conditions | see item | all found / 2.21. All the member States (except for Côte d'Ivoire) are le ast developed countries (LDCs) an... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 3 |  |
| 1636 | content/s7.md | Senegal annex para 3.26: notified no import licensing regime | see item | all found / 3.26. Senegal has notified the WTO that it does not have an import licensing regime. 18 In addi... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1637 | content/s7.md | Senegal annex para 3.28 and its Table 3.2: approval for food, medicines, gold, arms | see item | all found / 3.28. Approval or authorization h as to be obtained to import some products (Table 3.2). For ex... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 2 |  |
| 1638 | content/s7.md | Senegal annex para 3.42: free zone and SEZ regimes "the main tools for promoting exports" | see item | all found / 3.42. The free zone regime and, since 2017, the Special Economic Zone (ZES) regime, are the mai... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 1 |  |
| 1639 | content/s7.md | WAEMU report para 2.8: WAEMU Treaty dated 11 January 1994 | see item | all found / 2.8. By adding an economic component, the West African Economic and Monetary Union (WAEMU) comp... | data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf | match | 1 |  |
| 1640 | content/s7.md | WTO 2017 Senegal annex Table 3.2 (cited via para 3.28): food, medicines, gold, arms need approval | food, medicines, gold, arms | Table 3.2 Products subject to authorization or approval, March 2017 Product Type of authorization/validity ... | data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf | match | 4 |  |
| 1641 | content/home.md / s7 takeaways | Senegal on the WTO's list of least developed countries | listed | listed | data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html | match | 1 |  |
| 1642 | analysis/gravity/takeaways.md | PPML distance p-value | 0.06 | 0.05911 | gravity re-estimate (see t51_gravity.py) | match | 1 |  |
| 1643 | analysis/gravity/takeaways.md | PPML ECOWAS p-value | 0.14 | 0.13537 | gravity re-estimate | match | 1 |  |
| 1644 | analysis/gravity/takeaways.md | PPML France multiple exp(0.41) | 1.5 | 1.5096 | gravity re-estimate | match | 1 |  |
| 1645 | analysis/gravity/takeaways.md | Largest dropped partners: Other Asia nes 0.11%, Gibraltar 0.05% of exports | 0.11; 0.05 | 0.113; 0.046; top [('Other Asia, nes', np.float64(0.113)), ('Gibraltar', np.float64(0.046)), ("Dem. People'... | data/clean/trade_bilateral_totals.parquet + WB coordinates + WDI GDP | match | 2 |  |
| 1646 | analysis/s3/takeaways.md | WDI identity max relative gap, % (BN.GSR.GNFS.CD vs BN.GSR.MRCH.CD + services net) | 0.006 | 0.005787 | data/raw/wdi/BN.GSR.GNFS.CD/API_BN.GSR.GNFS.CD_DS2_en_csv_v2_6284.csv | match | 1 | 21 years; with exports minus imports instead of BN.GSR.MRCH.CD the gap is ~0 |
| 1647 | analysis/s5/takeaways.md | TiVA participation 2022 CMR | 44.3 | 44.327 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1648 | analysis/s5/takeaways.md | TiVA participation 2022 AGO | 43.7 | 43.699 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1649 | analysis/s5/takeaways.md | TiVA participation 2022 COD | 61.3 | 61.258 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1650 | analysis/s5/takeaways.md | TiVA participation 2022 NGA | 57.0 | 57.04 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1651 | analysis/s5/takeaways.md | TiVA participation 2022 ZAF | 50.3 | 50.304 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1652 | analysis/s5/takeaways.md | TiVA participation 2022 CIV | 38.5 | 38.521 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1653 | analysis/s5/takeaways.md | TiVA participation 2022 STP | 23.9 | 23.903 | data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv | match | 1 |  |
| 1654 | analysis/s9/takeaways.md / content/s9.md | Bilateral real rate vs euro area 2023 (2010 = 100) | 100.1 | 100.1007 | data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json | match | 1 |  |
| 1655 | gravity charts / content/gravity.md / analysis/gravity/takeaways.md... | Ramondo gravity deck slide 8: distance -1.12 (2000), -1.46 (2024); GDP 0.98, 1.00; R2 0.77, 0.63 | 6 numbers | all on slide 8 | class material: 51 CAS_EC_391_gravity.pdf (not a data source) | match | 6 |  |
| 1656 | gravity charts / content/gravity.md | Feyrer Suez sea-distance elasticity -0.46 (slide 27) | -0.46 | on slide 27 | class material: 51 CAS_EC_391_gravity.pdf | match | 1 |  |
| 1657 | home / s1 | Population 2025 (WDI API, lastupdated 2026-11-11) | 18.9 m (18,931,966) | 18,931,966 | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL | match | 1 | checked live 2026-11-25 |
| 1658 | home / s2 | GDP 2025 current US$ (WDI API) | 37.0 bn | 37,006,536,238 | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.CD | match | 1 | checked live 2026-11-25 |
| 1659 | home / s2 | GDP per person 2025 US$ / PPP (WDI API) | 1,955 / 5,463 | 1,954.7 / 5,463.2 | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.CD;NY.GDP.PCAP.PP.CD | match | 2 | checked live 2026-11-25 |
| 1660 | home / s3 | Openness 2025 / 2024 (WDI API) | 71.1 / 68.2 | 71.07 / 68.24 | https://api.worldbank.org/v2/country/SEN/indicator/NE.TRD.GNFS.ZS | match | 2 | checked live 2026-11-25 |
| 1661 | home / s2 | Real GDP growth 2005-2025 compound, SEN / SSF (WDI API annual growth 2006-2025) | 4.4 / 3.5 | 4.44 / 3.53 | https://api.worldbank.org/v2/country/SEN;SSF/indicator/NY.GDP.MKTP.KD.ZG | match | 2 | checked live 2026-11-25 |
| 1662 | home / s2 | Gini 2021 (WDI API) | 36.2 | 36.2 | https://api.worldbank.org/v2/country/SEN/indicator/SI.POV.GINI | match | 1 | checked live 2026-11-25 |
| 1663 | home / s6 | FDI net inflows 2023 / 2024 / 2025 US$ m (WDI API BoP; UNCTAD agrees 2012-2025) | 4,790.0 / 3,318.7 / 36.6 | 4,790.0 / 3,318.7 / 36.6 | https://api.worldbank.org/v2/country/SEN/indicator/BX.KLT.DINV.CD.WD | match | 3 | checked live 2026-11-25 |
| 1664 | home / s6 | UNCTAD WIR 2026 annex table 01 (FDI inflows): live file byte-identical to saved raw (sha256 fcdb7d11...) | unchanged | identical | https://unctad.org/system/files/non-official-document/wir26_tab01.xlsx | match | 1 | checked live 2026-11-25 |
| 1665 | home / s9 | IMF WEO debt 2019 / 2023 / 2024 / 2025 | 80 / 120.6 / 136.1 / 127.7 | 79.5 / 120.6 / 136.1 / 127.7 | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN | match | 4 | checked live 2026-11-25 |
| 1666 | s9 | IMF WEO current account 2023 / 2024 / 2025 | -19.8 / -11.5 / -1.2 | -19.8 / -11.5 / -1.2 | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN | match | 3 | checked live 2026-11-25 |
| 1667 | home / s9 | IMF WEO inflation 2024 / 2025 | 0.8 / 1.4 | 0.8 / 1.4 | https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN | match | 2 | checked live 2026-11-25 |
| 1668 | s9 | IMF WEO real GDP growth 2024 / 2025 | 6.5 / 6.7 | 6.5 / 6.7 | https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/SEN | match | 2 | checked live 2026-11-25 |
| 1669 | home / s7 | WTO tariff profile Senegal: live PDF byte-identical to saved raw (12.0 / 15.7 / 11.5 / 9.2, 100% bound) | unchanged | identical (sha256 0a35c066...) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | match | 1 | checked live 2026-11-25 |
| 1670 | home / s2 | Corruption Perceptions Index 2025 score and rank | 46; 65 of 182 | 46; 65th of 182 | https://www.transparency.org/en/countries/senegal | match | 1 | checked live 2026-11-25 |
| 1671 | home / s2 | WGI 2025 scores VA / PV / GE / RQ / RL / CC (API source 3, lastupdated 2026-09-25) | 60.7 / 62.7 / 57.5 / 51.0 / 55.5 / 51.1 | 60.67 / 62.69 / 57.47 / 50.97 / 55.46 / 51.07 | https://api.worldbank.org/v2/country/SEN/indicator/GOV_WGI_*.SC?source=3 | match | 6 | checked live 2026-11-25 |
| 1672 | home / s2 | B-READY 2025 pillars RF / PS / OE and trade topic | 67.4 / 44.0 / 56.7 / 55.3 | 67.42 / 44.00 / 56.74 / 55.31 | https://api.worldbank.org/v2/country/SEN/indicator/IC.BRE.*?source=2 | match | 4 | checked live 2026-11-25 |
| 1673 | home / s2 | LPI 2018 score (latest for Senegal) | 2.25 | 2.25 (no later year) | https://api.worldbank.org/v2/country/SEN/indicator/LP.LPI.OVRL.XQ | match | 1 | checked live 2026-11-25 |
| 1674 | home / s1 | UNDP HDI 2023 / 1990 / rank | 0.530 / 0.377 / 169 | 0.530 / 0.377 / 169 | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time... | match | 3 | checked live 2026-11-25 |
| 1675 | home / s5 | OECD TiVA 2025: FVA share and forward share 2022 | 27.0 / 18.5 | 27 / 18.53 | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/ | match | 2 | checked live 2026-11-25 |
| 1676 | s6 / G1.4 | BCEAO: is a 2025 Senegal balance of payments report posted? (site says not at 2026-11-07) | not posted | not posted; latest is 2024, posted 1 Sep 2026 | https://www.bceao.int/fr/publications/balance-des-paiements | match | 1 | checked live 2026-11-25 |
| 1677 | home / s2 | Poverty $2.15 a day (2017 PPP) 2021, World Bank PIP (the WDI archive file labels the series "$1.90 (2011 PPP)", a sta... | 9.9 | 9.93 (EHCVM 2021) | https://api.worldbank.org/pip/v1/pip?country=SEN&year=2021&povline=2.15&ppp_version=2017 | match | 1 | checked live 2026-11-25 |
| 1678 | home / s2 | Poverty $3.00 a day (2021 PPP) 2021, World Bank PIP | 17.9 | 17.89 (EHCVM 2021) | https://api.worldbank.org/pip/v1/pip?country=SEN&year=2021&povline=3.0&ppp_version=2021 | match | 1 | checked live 2026-11-25 |
| 1679 | home / s1 / s2 / s3 | GDP 2024 (1 = largest): rank on live WDI (NY.GDP.MKTP.CD, lastupdated 2026-11-11) | 109 of 200 / 14 of 46 | 109 of 200 / 14 of 46 | https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD (pulled 2026-11-25) | match | 4 | live check, not the project raw file |
| 1680 | home / s1 / s2 / s3 | Openness 2024 (1 = most open): rank on live WDI (NE.TRD.GNFS.ZS, lastupdated 2026-11-11) | 107 of 172 / 18 of 42 | 107 of 172 / 18 of 42 | https://api.worldbank.org/v2/country/all/indicator/NE.TRD.GNFS.ZS (pulled 2026-11-25) | match | 4 | live check, not the project raw file |
| 1681 | home / s1 / s2 / s3 | GDP per person PPP 2024 (1 = richest): rank on live WDI (NY.GDP.PCAP.PP.CD, lastupdated 2026-11-11) | 160 of 195 / 20 of 46 | 160 of 195 / 20 of 46 | https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD (pulled 2026-11-25) | match | 4 | live check, not the project raw file |
| 1682 | home / s1 / s2 / s3 | Population 2025 (1 = largest): rank on live WDI (SP.POP.TOTL, lastupdated 2026-11-11) | 68 of 217 / 22 of 48 | 68 of 217 / 22 of 48 | https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL (pulled 2026-11-25) | match | 4 | live check, not the project raw file |
| 1683 | G1.3 s2-real-growth | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | growth rate, not a share of GDP | chart JSON + re-derivation | match | 1 |  |
| 1684 | G1.3 s3-current-account | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own ratio (BN.CAB.XOKA.GD.ZS); G&S balance computed over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1685 | G1.3 s3-exports-imports-gdp | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own ratios | chart JSON + re-derivation | match | 1 |  |
| 1686 | G1.3 s3-openness | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own ratio | chart JSON + re-derivation | match | 1 |  |
| 1687 | G1.3 s3-openness-rank | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own ratio | chart JSON + re-derivation | match | 1 |  |
| 1688 | G1.3 s3-goods-balance-peers | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | computed over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1689 | G1.3 s3-services-balance-peers | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | computed over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1690 | G1.3 s4-resource-rents | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own ratio | chart JSON + re-derivation | match | 1 |  |
| 1691 | G1.3 s6-greenfield-ma-peers | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | sum of value over sum of WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1692 | G1.3 s6-inflows-gdp | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | UNCTAD US$ over WDI GDP (re-derived); UNCTAD published % footnoted | chart JSON + re-derivation | match | 1 |  |
| 1693 | G1.3 s6-inward-stock-gdp | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | UNCTAD over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1694 | G1.3 s6-outflows-gdp | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | UNCTAD over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1695 | G1.3 s6-outward-stock-gdp | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | UNCTAD over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1696 | G1.3 s6-rank-table | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | UNCTAD over WDI GDP (re-derived) | chart JSON + re-derivation | match | 1 |  |
| 1697 | G1.3 s9-current-account | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | D2 exception (IMF/WB/BCEAO own GDP), footnoted on the chart | chart JSON + re-derivation | match | 1 |  |
| 1698 | G1.3 s9-debt | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | D2 exception, footnoted on the chart | chart JSON + re-derivation | match | 1 |  |
| 1699 | G1.3 s9-fiscal-balance | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | IMF REO revenue, IMF WEO balance and WB MPO balance on their own GDP; D2 covers only debt and current accou... | chart JSON + re-derivation | match | 1 | G1.3 FINDING (compliance, numbers correct): IMF REO revenue, IMF WEO balance and WB MPO balance on their own GDP; D2 covers only debt and current account and... |
| 1700 | G1.3 s9-growth-split | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | growth rate | chart JSON + re-derivation | match | 1 |  |
| 1701 | G1.3 s9-sector-shares | Share of GDP uses WDI GDP (or the approved D2 exception with footnote) | WDI GDP | WDI's own value-added shares | chart JSON + re-derivation | match | 1 |  |
| 1702 | G1.3 s9-what-to-watch | Primary income % of GDP computed on BCEAO GDP; revenue on IMF GDP | WDI GDP | BCEAO nominal GDP from the same table (stated in the note); IMF REO revenue | chart JSON | match | 1 | G1.3 OBS: primary income is a current-account component, so D2 arguably covers it; the note states the basis |
| 1703 | G1.4 s6-inflows-gdp | Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary | preliminary | SEN 2025 flagged: True; note says preliminary: True; peer/aggregate series whose 2025 point is drawn like f... | chart JSON | match | 1 | OBS: peers and the SSA aggregate show 2025 in the normal style (noted as preliminary in the note only) |
| 1704 | G1.4 s6-inflows-usd | Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary | preliminary | SEN 2025 flagged: True; note says preliminary: True; peer/aggregate series whose 2025 point is drawn like f... | chart JSON | match | 1 |  |
| 1705 | G1.4 s6-inward-stock-gdp | Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary | preliminary | SEN 2025 flagged: True; note says preliminary: True; peer/aggregate series whose 2025 point is drawn like f... | chart JSON | match | 1 | OBS: peers and the SSA aggregate show 2025 in the normal style (noted as preliminary in the note only) |
| 1706 | G1.4 s6-outflows-gdp | Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary | preliminary | SEN 2025 flagged: True; note says preliminary: True; peer/aggregate series whose 2025 point is drawn like f... | chart JSON | match | 1 | OBS: peers and the SSA aggregate show 2025 in the normal style (noted as preliminary in the note only) |
| 1707 | G1.4 s6-outward-stock-gdp | Senegal's 2025 point drawn as a separate preliminary series and the note says 2025 is preliminary | preliminary | SEN 2025 flagged: True; note says preliminary: True; peer/aggregate series whose 2025 point is drawn like f... | chart JSON | match | 1 | OBS: peers and the SSA aggregate show 2025 in the normal style (noted as preliminary in the note only) |
| 1708 | G1.4 content/home.md | 2025 FDI value in text labelled preliminary (sentence or neighbours) | Preliminary 2025 data show inflows of only 0.10% of GDP, a drop no approved s... | preliminary in context | content/home.md | match | 1 |  |
| 1709 | G1.4 content/s6.md | 2025 FDI value in text labelled preliminary (sentence or neighbours) | ** UNCTAD and the World Bank both show only 36.6 million US dollars of inflow... | preliminary in context | content/s6.md | match | 1 |  |
| 1710 | G1.4 analysis/s6/takeaways.md | 2025 FDI value in text labelled preliminary (sentence or neighbours) | The 2025 value is preliminary and unexplained: 36.6 million US dollars, 0. | preliminary in context | analysis/s6/takeaways.md | match | 1 |  |
| 1711 | G1.4 analysis/s6/takeaways.md | 2025 FDI value in text labelled preliminary (sentence or neighbours) | The preliminary 2025 figure is only 36.6 million and should not be read as a ... | preliminary in context | analysis/s6/takeaways.md | match | 1 |  |
| 1712 | G1.4 analysis/s6/takeaways.md | 2025 FDI value in text labelled preliminary (sentence or neighbours) | - 2025: UNCTAD and WDI both show 36.6 million US dollars of inflows, while th... | preliminary in context | analysis/s6/takeaways.md | match | 1 |  |
