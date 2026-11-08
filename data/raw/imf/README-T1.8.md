# data/raw/imf: files added by T1.8 (case study scoping)

Downloaded 2026-11-07 with plain HTTP GET from imf.org. No login or key. Files are untouched.

- `datamapper/imf_datamapper_<code>.json`: raw responses of the IMF DataMapper API (`https://www.imf.org/external/datamapper/api/v1/<code>/SEN/CIV/GHA/MLI/MRT/NGA`). Sources inside: World Economic Outlook October 2026, AFR Regional Economic Outlook October 2026, and the IMF export diversification database. The API ignored the country filter for WEO codes, so those files hold all economies. The AFR REO files include `EREER` (real effective exchange rate, 2010=100) and `NGDPXO_RPCH` (non-oil real GDP growth) for Senegal, 2004 to 2025. WEO holds no Senegal projections past 2025.
- `press/`: four IMF press releases on Senegal (June 2024, Sept 2024, Aug 2025, Sept 2026), saved as served HTML.
- `country-reports/`: IMF Country Reports 19/28 (Selected Issues on oil and gas), 22/197, 23/250 (program request, external sector assessment, Annex IV fiscal rule) and 23/435 (first reviews, hydrocarbon production profile).

Not reachable from this session: `dataservices.imf.org` (old SDMX API, proxy returned 502).
