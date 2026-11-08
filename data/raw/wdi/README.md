# data/raw/wdi (task T1.1)

World Bank World Development Indicators (WDI), API source 2, WDI update of 2026-10-08.
Downloaded 2026-11-07 by `scripts/t11_macro_gov/pull_worldbank.py` (groups `meta`, `wdi`, `footnotes`). No sign-in, key or terms.

## What is here
- `<CODE>/` one folder per series (61 series). Each folder holds the three CSVs from the World Bank bulk CSV download, extracted byte for byte:
  - `API_<CODE>_DS2_en_csv_v2_<n>.csv` the data, all 266 economies and aggregates, 1960 to 2025
  - `Metadata_Indicator_...csv` the official definition and source note
  - `Metadata_Country_...csv` region and income group for each code
- `_zips/<CODE>.zip` the original downloads (git-ignored, sha256 in `download_log.csv`)
- `country_metadata.json` the API country list (region, income level, capital city with coordinates). Used for `data/clean/regions.csv`
- `footnotes_SI.POV.DDAY_focus4.json` WDI footnotes naming the household survey behind every poverty estimate for SEN, CIV, GHA, MLI
- `download_log.csv` URL, date, sha256, size, "Last Updated Date" and the cross-check result for every file

## How to repeat
- Data: `https://api.worldbank.org/v2/en/indicator/<CODE>?downloadformat=csv&source=2`
- Country list: `https://api.worldbank.org/v2/country?format=json&per_page=400`
- Footnotes: `https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json`

## Checks done
- Every CSV was compared with the JSON API (`/v2/country/SEN;CIV;GHA;MLI;SSF;WLD/indicator/<CODE>?source=2`) for all years. 61 of 61 series matched exactly.
- The script refuses any CSV whose "Data Source" line is not the expected source. This matters: the same CSV route returns the wrong source for some codes (see `data/raw/doing_business/README.md` and `data/raw/lpi/README.md`).

## Things to know before using these series
- **Poverty line changed.** `SI.POV.DDAY` is now the $3.00 a day line in 2021 PPP (World Bank update of June 5, 2025). It is no longer the $2.15 (2017 PPP) line named in the rubric. The $2.15 numbers are kept from the WDI archive in `data/raw/wdi_archive/`. `SI.POV.LMIC` is the $4.20 (2021 PPP) line.
- **Survey break in poverty and Gini.** For SEN, CIV and MLI the 2018 and 2021 estimates come from the harmonized WAEMU survey (EHCVM). Earlier years come from different national surveys (SEN: ESPS-I 2005, ESPS-II 2011). Treat the 2011 to 2018 drop as a change across surveys, not a clean trend.
- **Resource rents end in 2021** for every country (World Bank Changing Wealth of Nations). Senegal's oil and gas start-up (2024 onward) is not in these series.
- **BoP trade series** (`BX/BM/BN.GSR.*`, current account) end in 2023 for Senegal, 2024 for CIV and MLI. The national-accounts trade series (`NE.*`) reach 2025.
- **PX.REX.REER** (real effective exchange rate) has no values for Senegal or Mali. Use the IMF for the case study.
- **B-READY** (`IC.BRE.*`) has one year, 2025, for 100 economies. B-READY gives 3 pillar scores and 10 topic scores and "does not present an aggregate score by economy", so there is no official overall rank.
- `NY.GDP.MKTP.KD` and `NY.GDP.PCAP.KD` are in constant 2015 US$.
