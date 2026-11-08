# data/raw/lpi (task T1.1)

World Bank Logistics Performance Index (LPI), API source 66, database last updated 2024-03-26. Editions: 2007, 2010, 2012, 2014, 2016, 2018, 2023.
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_worldbank.py --group lpi`. No sign-in, key or terms.

## What is here
- `<CODE>_source66.json` the LPI source itself for the overall score and the six component scores (`LP.LPI.*.XQ`), all economies, from `https://api.worldbank.org/v2/country/all/indicator/<CODE>?source=66&format=json&per_page=20000`. **These are the files the clean data uses.**
- `<CODE>/` CSV bulk downloads. For ranks and bounds (`.RK`, `.LB`, `.UB`, `.RK.ZS`) these are the LPI source (DS66) and matched the JSON API exactly.
- For the seven `.XQ` score series the CSV route served the **WDI copy (DS2)** instead of the LPI source. They are kept as a record but not used, because the WDI copy differs from the LPI source in two ways:
  1. values are rounded to 2 decimals (no value differs by more than the rounding)
  2. the 2023 LPI edition is labelled **2022** in WDI, while the LPI source labels it 2023. The WDI copy also adds 48 World Bank aggregates it computes itself (138 economies plus 48 aggregates = 186 values)
- `download_log.csv` URL, date, sha256 and the cross-check result for each file.

## Things to know
- **Senegal and Cote d'Ivoire are not in LPI 2023** (139 economies). Senegal's latest LPI is the 2018 edition: score 2.25, rank 141 of 160. Ghana and Mali are in LPI 2023. Mali is missing from the 2012 edition.
- The number of economies changes by edition (150, 155, 155, 160, 160, 160, 139), so ranks are not comparable across editions without saying "of N".
- Some LPI records carry an empty ISO3 code in the API (Serbia, Taiwan China, DR Congo, Yemen, Timor-Leste). The clean step maps them from their ISO2 codes.
