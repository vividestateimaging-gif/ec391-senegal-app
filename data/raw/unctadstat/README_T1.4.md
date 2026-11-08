# UNCTADstat FDI bulk file (T1.4)

- `US_FdiFlowsStock.csv.7z`: bulk download of the UNCTADstat dataset "Foreign direct investment: inward and outward flows and stock, annual" (US.FdiFlowsStock), from https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock. No key, no sign-in. Git-ignored (*.7z), checksum in `data/manifest/T1.4.csv`.
- `US_FdiFlowsStock.csv`: the CSV inside the archive, extracted unchanged (internal file date 19 Oct 2026). All economies and UNCTAD aggregates, 1990-2025. Columns: millions of current USD, percent of world, percent of GDP, percent of gross fixed capital formation, each with a footnote and missing-value column.
- Downloaded 2026-11-07 by `scripts/t14_fdi/pull_fdi.py`. Cleaned by `scripts/t14_fdi/clean_fdi.py` into `data/clean/fdi_flows_stocks.csv`.
- Economy codes are UN M49. 2025 values are UNCTAD's first estimate (WIR 2026).
