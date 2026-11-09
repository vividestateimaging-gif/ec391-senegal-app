# Candidate AI-CHECKS entries from D-ANSD (ANSD monthly trade bulletins)

For Cayden to review before they go into `AI-CHECKS.md`. "Our take" is left blank for Cayden's own words.
Found on 2026-11-09 while building `data/clean/ansd_bmsce_monthly.csv`. None of these reached the site.

---

### [2026-11-09] Crude export weight labelled "thousand tonnes" but stored in tonnes
- **Section:** 9
- **What the AI said or produced:** Wave 1 (T1.8) wrote rows `crude_2709_tonnes` in `data/clean/t18_case_study_quick_metrics.csv` with unit "thousand tonnes", for example 63690.165 for 2023 and 5119887.914 for 2025.
- **What was actually true:** The values are Comtrade `netWgt` divided by 1,000, so they are tonnes. The raw file `data/raw/comtrade/t18_sen_reporter_X_world_2023.json` gives `netWgt` 63690165.0 kg for HS 2709, which is 63,690 tonnes, not 63.7 million tonnes. ANSD's bulletins confirm the scale: crude exports sum to 1,427,942 tonnes in 2024 and 5,119,887 tonnes in 2025 (`data/clean/ansd_bmsce_monthly.csv`, Tableau 12), against 1,427,873 and 5,119,888 tonnes from Comtrade. Read with the wrong label, 2025 would be 5.1 billion tonnes of crude.
- **How we caught it:** `scripts/D-ANSD/check_bmsce.py` compared ANSD's annual crude tonnage with the same Comtrade raw file and printed the T1.8 rows next to it.
- **Fix:** Not changed (T1.8's file, outside D-ANSD's write scope). Proposed: relabel the unit of `crude_2709_tonnes` to "tonnes". No chart, takeaway or research text uses this metric yet (searched `research/`, `analysis/`, `charts/`, `content/`, `scripts/`).
- **Caught by:** D-ANSD data-puller
- **Our take:**

### [2026-11-09] First parse missed the LNG line because ANSD renamed it
- **Section:** 9
- **What the AI said or produced:** The first run of `scripts/D-ANSD/clean_bmsce.py` matched LNG only on the label "GAZ NATUREL LIQUEFIE" and reported LNG as first printed in the March 2026 bulletin. It also kept "PRODUITS PETROLIERS" and "AUTRES PRODUITS PETROLIERS" as two different series.
- **What was actually true:** The January and February 2026 bulletins print the same line as "GAZ LIQUEFIES NATURELS" (`data/raw/ansd/bmsce_2026_01.pdf`, Tableau 11, p.13: 13,701 million FCFA for October 2025). With both labels, LNG is available every month from January 2025 (zero until April 2025, 9,004 million FCFA in May 2025). Before January 2026 the LNG value sat inside the products line: the January 2026 bulletin cut October 2025 "AUTRES PRODUITS PETROLIERS" from 150,105 to 136,405, a drop of 13,700, the LNG value.
- **How we caught it:** A separate layout survey (`scripts/D-ANSD/survey_layout.py`) listed every label containing PETROL or GAZ in all 45 bulletins, and its list did not match the parsed series.
- **Fix:** LNG regex now matches both labels. The two products labels are one series, `exports_other_petroleum_products`, with the printed label kept in `row_label_fr`, a `table_prints_separately` column and a `revision_note` where the first and latest vintages differ in definition.
- **Caught by:** D-ANSD data-puller (own output)
- **Our take:**

### [2026-11-09] A misprinted bulletin made 2024 exports weigh 300 million tonnes
- **Section:** 9
- **What the AI said or produced:** The first parse read Tableaux 1 and 2 of the February 2025 bulletin label by label. It stored 291,787,852,202 as the February 2024 export weight in kg, and the 2024 annual export weight came out at 300.6 million tonnes.
- **What was actually true:** In `data/raw/ansd/bmsce_2025_02.pdf` p.7 every number is printed one line below its label: the "Valeur FAB (FCFA)" line is empty, the FCFA values sit beside "Poids Net (Kg)", the weights beside "VU", the unit values beside "Variation". The real February 2024 weight is 746,683,420 kg. Value / weight = 391 FCFA/kg, the unit value printed on the next line.
- **How we caught it:** The annual sums in `check_bmsce.py` (300.6 million tonnes for 2024, against 7.4 million for 2023) and a revision of 38,978% on one month's weight in the revision table.
- **Fix:** `clean_bmsce.py` detects an empty "Valeur" line, takes values and weights from the next two lines and keeps them only if value / weight matches the printed unit value within 1%. Those rows carry a flag saying so. 2024 export weight is now 9.6 million tonnes.
- **Caught by:** D-ANSD data-puller (own output)
- **Our take:**

### [2026-11-09] "Latest bulletin" mixed two published versions of late 2025
- **Section:** 9
- **What the AI said or produced:** The first rule took each month's value from the bulletin with the latest reference month. That gave October 2025 imports of 654.2 billion FCFA (January 2026 bulletin) next to November 2025 imports of 713.3 billion (February 2026 bulletin), and December 2025 exports of 825.3 billion (March 2026 bulletin).
- **What was actually true:** ANSD has posted two versions of October to December 2025. The bulletins for October 2025 to January 2026, re-posted in June 2026, print October imports 654.2, November imports 550.3 and December exports 695.7 billion FCFA, and their summaries match those numbers. The February and March 2026 bulletins (posted April and May 2026), the partner workbook posted April 2026, and the home-page headlines ("+58.5%" imports in October 2025, "+155.0%" exports in December 2025) carry 796.5, 713.3 and 825.3. The December 2025 bulletin itself disagrees with itself: Tableau 2 says 654.2 and 550.3, Tableau 15 says 796.5 and 713.3. The first rule took one month from each version.
- **How we caught it:** The Tableau 2 vs Tableau 15 identity check and the comparison with `data/raw/ansd/ansd_partners_imports_exports_2010-01_2026-02.xlsx`.
- **Fix:** The main file now takes the most recently posted bulletin (upload month in the file URL), so October to December 2025 come from one version (the June 2026 re-posts). That version also matches ANSD's December 2025 year-to-date and Senegal's own Comtrade 2025 totals (exports 5,805.6 vs 5,804.2 billion FCFA, imports 6,973.9 vs 6,974.4). A `version_note` column names the other version on the 7 affected rows. Oil and gas lines are identical in both versions.
- **Caught by:** D-ANSD data-puller (own output)
- **Our take:**
