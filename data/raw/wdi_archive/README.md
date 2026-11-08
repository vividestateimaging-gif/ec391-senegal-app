# data/raw/wdi_archive (task T1.1)

World Bank WDI Database Archives, API source 57. Used only to keep the **$2.15 a day (2017 PPP)** poverty line that the rubric asks for, because current WDI moved to $3.00 a day (2021 PPP) on 2025-06-05.
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_worldbank.py --group archive`. No sign-in, key or terms.

## What is here
- `SI.POV.DDAY_v202504_all.json` poverty headcount from WDI version 2025 April, all economies and years. URL: `https://api.worldbank.org/v2/sources/57/country/all/series/SI.POV.DDAY/version/202504/time/all?format=json&per_page=30000`
- `SI.POV.DDAY_v<version>_focus4.json` the same series for SEN, CIV, GHA, MLI in versions 202207, 202504, 202506 and 202607. These prove which poverty line each version carries.
- `download_log.csv` URL, date, sha256.

## Why version 202504 is the $2.15 line
The archive's series label is stale. It reads "$1.90 a day (2011 PPP)" in every version, so the label cannot be trusted. The values settle it (Senegal 2018):
- version 202207: 7.6 (the old $1.90, 2011 PPP line, used until September 2022)
- versions 202209 to 202504: 9.2 to 9.3 (the $2.15, 2017 PPP line, set in 2022)
- versions 202506 and later: 19.1 (the $3.00, 2021 PPP line, from June 2025)
The World Bank factsheet "June 2025 Update to Global Poverty Lines" (https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines) confirms that $3.00 (2021 PPP) "replaces the previous $2.15 poverty line based on 2017 PPPs" and that the $2.15 line was "established in 2022".

## Things to know
- The archived values are a frozen snapshot from April 2025. They will not be revised.
- In the clean data this series is `SI.POV.DDAY_ARCHIVE_202504` in `data/clean/macro_poverty.csv`, next to the current `SI.POV.DDAY` ($3.00).
