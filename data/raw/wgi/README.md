# data/raw/wgi (task T1.1)

Worldwide Governance Indicators (WGI), 2026 update, covering 1996 to 2025 (annual from 2002, every two years before that). WGI database last updated 2026-09-25.
Downloaded 2026-11-07. No sign-in, key or terms.

## What is here
- `GOV_WGI_<DIM>.<MEASURE>/` 36 series from the World Bank API, source 3, extracted byte for byte from the bulk CSV download.
  Dimensions: VA voice and accountability, PV political stability and absence of violence, GE government effectiveness, RQ regulatory quality, RL rule of law, CC control of corruption.
  Measures: EST estimate (about -2.5 to +2.5), SC governance score (0 to 100), SC_LB and SC_UB the 90% confidence bounds of the score, SE standard error of the estimate, SR number of sources.
- `wgidataset_with_sourcedata-2026.xlsx` the official full bulk file, one sheet per dimension, used as a cross-check.
- `_zips/` original downloads (git-ignored), `download_log.csv` URL, date, sha256, cross-check result.

## How to repeat
- Series: `https://api.worldbank.org/v2/en/indicator/GOV_WGI_<DIM>.<MEASURE>?downloadformat=csv&source=3` via `python3 -I scripts/t11_macro_gov/pull_worldbank.py --group wgi`
- Bulk file: `https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx` via `scripts/t11_macro_gov/pull_files.py`

## Checks done
- Each API CSV matched the JSON API for SEN, CIV, GHA, MLI (all years, 0 mismatches).
- All 67,364 estimate and score values in the bulk workbook match the API values (0 mismatches). Run by `clean_files.py`.

## Things to know before using these series
- **There is no percentile rank any more.** The 2025 methodology revision recalculated everything back to 1996 and now reports the estimate plus a 0 to 100 governance score. The score is a linear rescaling between fixed best-case and worst-case benchmarks. It is NOT a percentile rank, so never label it as one. Global and regional ranks must be computed from the estimate (or score) in `analysis/`.
- The CSVs list 216 economies and territories over 1996 to 2025: 207 World Bank economies plus 9 places that are not World Bank economies (TWN, REU, MTQ, GUF, AIA, ANT, COK, NIU, JEY). In 2025 between 208 (VA) and 215 (PV, RL, CC) have a value. The 9 are kept because they are part of WGI's own coverage. `data/clean/regions.csv` flags them. 10 small World Bank economies are not covered by WGI at all (CHI, CUW, FRO, GIB, IMN, MAF, MNP, SXM, TCA, VGB).
- Methodology document: https://www.worldbank.org/content/dam/sites/govindicators/doc/The%20Worldwide%20Governance%20Indicators%202025%20Methodology%20Revision.pdf
