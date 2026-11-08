# data/raw/ti_cpi (task T1.1)

Transparency International, Corruption Perceptions Index (CPI) 2025, released 2026-02-10. Licence CC BY-ND 4.0 (attribution, no derivatives).
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_files.py`. No sign-in, registration or terms.

## What is here
- `CPI2025_Results.xlsx` from `https://images.transparencycdn.org/images/CPI2025_Results.xlsx` (redirects to files.transparencycdn.org), linked as "CPI 2025 Results and trends" on https://www.transparency.org/en/cpi/2025. Sheets: CPI2025, CPI Timeseries 2012 - 2025, CPI 2025 Regional Averages, Significant Changes since 2012, CPI 2025 Trends, CPI Historical.
- `download_log.csv` URL, date, sha256.

## Things to know
- The workbook is saved in "Strict Open XML" format, which openpyxl and calamine cannot open. `scripts/t11_macro_gov/xlsx_strict.py` reads the cached cell values directly.
- The clean file uses the "CPI Historical" sheet (one row per country and year, score, rank, standard error, sources, confidence interval, 2012 to 2025). It was checked against the "CPI Timeseries 2012 - 2025" sheet: 4,113 scores and ranks, 0 mismatches.
- TI says "only CPI results from 2012 onwards can be compared" (https://www.transparency.org/en/news/how-cpi-scores-are-calculated). Older editions (1995 to 2011) use a different scale, so they were not pulled.
- TI also says ranks "can change merely if the number of countries included in the index changes" (176 to 182 countries over 2012 to 2025). Report the score first and give the rank as "of N".
- Senegal 2025: score 46, rank 65 of 182.
- The CC BY-ND licence allows sharing the numbers with attribution. We build our own charts from the scores and do not republish an edited version of TI's file. Flag to Cayden in case Ramondo has a view.
