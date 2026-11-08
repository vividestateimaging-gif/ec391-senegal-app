# data/raw/wdi/T1.6

World Bank World Development Indicators (WDI) API pulls for Senegal, downloaded on 2026-11-07 by task T1.6.
The WDI database was last updated on 2026-10-08 (field `lastupdated` in each file). Data run to 2025.
No key or sign-in was needed.

How each file was obtained:
- `SEN_<code>.json`: GET `https://api.worldbank.org/v2/country/SEN/indicator/<code>?format=json&per_page=200&date=1960:2026`
- `country_SEN.json`: GET `https://api.worldbank.org/v2/country/SEN?format=json` (capital city, region, income group)
- `indicator_meta_DT.DOD.DECT.GN.ZS.json`: GET `https://api.worldbank.org/v2/indicator/DT.DOD.DECT.GN.ZS?format=json` (definition of the external debt series)

Series pulled (Senegal only, 1960 to 2025):

| Code | Name |
|---|---|
| SP.POP.TOTL | Population, total |
| SP.URB.TOTL.IN.ZS | Urban population, % of total |
| AG.SRF.TOTL.K2 | Surface area, km2 |
| AG.LND.TOTL.K2 | Land area, km2 |
| NY.GDP.MKTP.KD.ZG | GDP growth, annual % |
| NY.GDP.PCAP.KD | GDP per capita, constant 2015 US$ |
| NY.GNP.PCAP.CD | GNI per capita, Atlas method, current US$ |
| PA.NUS.FCRF | Official exchange rate, CFA francs per US$, period average |
| DT.DOD.DECT.GN.ZS | External debt stocks, % of GNI (public and private) |
| NV.AGR.TOTL.ZS | Agriculture, forestry and fishing value added, % of GDP |
| GC.DOD.TOTL.GD.ZS | Central government debt, % of GDP (WDI has no values for Senegal, kept to document the gap) |

These are Senegal-only, long-run pulls for the development timeline. T1.1 pulls the full country panel from 2003.
Cleaned output: `data/clean/t16_sen_longrun_wdi.csv` (built by `scripts/t16_profile_data.py`).
