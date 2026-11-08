# data/raw/undp_hdr (task T1.1)

UNDP Human Development Report 2025, composite indices complete time series, 1990 to 2023. This is the latest edition (an HDR 2026 file did not exist on 2026-11-07).
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_files.py`. No sign-in, key or terms (the separate HDRO API needs a key and was not used).

## What is here
- `HDR25_Composite_indices_complete_time_series.csv` from `https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv` (linked from https://hdr.undp.org/data-center/documentation-and-downloads). 206 rows: 195 countries plus 11 UNDP aggregates (codes starting ZZ, for example `ZZJ.SSA` Sub-Saharan Africa and `ZZK.WORLD`). File encoding is Latin-1.
- `HDR25_Composite_indices_metadata.xlsx` variable names and year coverage.
- `download_log.csv` URL, date, sha256.

## Things to know
- HDI rank exists only for 2023 (`hdi_rank_2023`, 193 countries ranked). Senegal: HDI 0.530, rank 169.
- UNDP's Sub-Saharan Africa aggregate (`ZZJ.SSA`) is UNDP's own grouping and is not the same as the World Bank SSF aggregate.
- The HDR has no literacy rate. Literacy comes from WDI `SE.ADT.LITR.ZS` (UNESCO), which is sparse (Senegal: 2002, 2006, 2009, 2011, 2013, 2015 to 2019, 2023).
