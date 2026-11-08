# IMF files for FDI (T1.4)

All from the IMF data portal SDMX API (https://api.imf.org/external/sdmx/3.0/), keyless, as CSV (header `Accept: application/vnd.sdmx.data+csv;version=2.0.0`) with the attributes STATUS, DERIVATION_TYPE, SCALE, PUBLICATION_DATE, UPDATE_DATE. Downloaded 2026-11-07 by `scripts/t14_fdi/pull_fdi.py`. Exact URLs and checksums are in `data/manifest/T1.4.csv`.

- `imf_dip_SEN_all_indicators.csv`: Direct Investment Positions by Counterpart Economy (DIP, formerly CDIS), dataflow DIP 12.0.1, Senegal, all 20 indicators, both data types, every counterpart, 2009-2024. IMF dataset update 2025-12-10.
- `imf_dip_peers_totals.csv`: same dataset, the 14 WAEMU/ECOWAS peers in `config/peers.json`, total inward and outward positions only.
- `imf_dip_codelist_country.json`: the DIP counterpart codelist (ISO3 codes plus IMF group codes such as G001 World and TX983 Not specified).
- `imf_bop_di_flows.csv`: Balance of Payments (BOP 21.0.0), direct investment financial flows (assets, liabilities, net) by instrument, USD, Senegal and peers. Senegal's series ends in 2023.
- `imf_iip_di_positions.csv`: International Investment Position (IIP 13.0.0), direct investment assets and liabilities by instrument, USD. Senegal's series ends in 2021.

Quirks: OBS_VALUE is in US dollars (not millions). SCALE=6 only says "display in millions". DV_TYPE O = reported by the economy itself, SCC = derived from what partner economies report. STATUS C = confidential, value suppressed. A malformed series key returns HTTP 403 "insufficient_scope", which looks like a sign-in wall but is not.
