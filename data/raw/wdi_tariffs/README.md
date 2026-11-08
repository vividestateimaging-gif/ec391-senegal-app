# World Bank WDI tariff and trade-tax indicators (T1.5)
Downloaded 2026-11-07 from the keyless WDI API (source 2), all economies and aggregates, 1988-2025.
URL pattern: https://api.worldbank.org/v2/country/all/indicator/<INDICATOR>?format=json&per_page=20000&date=1988:2025
WDI last updated 2026-10-08. Senegal tariff series run 2001-2022. The share-of-peak-lines indicators (TM.TAX.*.IP.ZS, *.SR.ZS) are archived and not served by the API.
`wdi_country_metadata.json` (https://api.worldbank.org/v2/country?format=json&per_page=400) tags aggregates, regions and income groups.
Cleaned by `scripts/t15_policy/clean_wdi_tariffs.py`.
