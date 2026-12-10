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
