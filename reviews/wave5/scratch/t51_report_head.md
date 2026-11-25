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
