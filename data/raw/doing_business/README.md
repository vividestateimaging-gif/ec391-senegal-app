# data/raw/doing_business (task T1.1)

World Bank Doing Business, API source 1, last updated 2021-08-18. The World Bank discontinued Doing Business on 2021-09-16, "after data irregularities on Doing Business 2018 and 2020 were reported internally in June 2020" (statement: https://www.worldbank.org/en/news/statement/2021/09/16/world-bank-group-to-discontinue-doing-business-report). The 2020 edition is the one used here, so say this on the site whenever the DB rank appears. It is used here only as the legacy rank and score, because Senegal was not covered by B-READY 2024. (Senegal is covered by B-READY 2025, which is in `data/raw/wdi/IC.BRE.*`.)
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_worldbank.py --group db`. No sign-in, key or terms.

## What is here
JSON API responses, all economies, all years:
- `IC.BUS.EASE.XQ.json` ease of doing business rank, 1 to 190 (data year 2019 only)
- `IC.BUS.EASE.DFRN.XQ.DB1719.json` ease of doing business score, 0 to 100, DB17-20 methodology (data years 2015 to 2019)
- `TRD.ACRS.BRDR.RK.DB19.json` trading across borders rank (2019)
- `TRD.ACRS.BRDR.DB1619.DFRN.json` trading across borders score, DB16-20 methodology (2014 to 2019)
URL pattern: `https://api.worldbank.org/v2/country/all/indicator/<CODE>?source=1&format=json&per_page=20000`

## Things to know
- **Year means data year.** Data year 2019 is the Doing Business **2020** report.
- **Do not use the CSV bulk route for this source.** `https://api.worldbank.org/v2/en/indicator/IC.BUS.EASE.XQ?downloadformat=csv&source=1` silently returns the WDI Database Archives (DS57) instead, where each value is summed across archive versions. Senegal 2019 shows 4797, which is its real rank 123 times 39 versions. The JSON route above returns the correct rank (123).
- The score series also contain separate records for 22 cities in 11 large economies (for example Lagos and Kano for Nigeria) under the national ISO3 code. The clean step drops those cities and checks that exactly 190 economies are ranked.
