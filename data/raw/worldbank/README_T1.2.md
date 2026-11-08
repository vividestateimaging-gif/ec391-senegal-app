# data/raw/worldbank: files from task T1.2 (prefix `T1.2_`)

Other tasks also save World Bank files in this folder. This note covers only the files whose names start with `T1.2_`.
All downloaded 2026-11-07 from the World Bank API (WDI, approved source) with curl, no key.

- `T1.2_wdi_BX.GSR.MRCH.CD_2002-2025.json`: Goods exports (BoP, current US$), all economies and aggregates.
- `T1.2_wdi_BM.GSR.MRCH.CD_2002-2025.json`: Goods imports (BoP, current US$).
- `T1.2_wdi_TX.VAL.MRCH.CD.WT_2002-2025.json`: Merchandise exports (current US$), WTO-based.
- `T1.2_wdi_TM.VAL.MRCH.CD.WT_2002-2025.json`: Merchandise imports (current US$), WTO-based.
  URL pattern: `https://api.worldbank.org/v2/country/all/indicator/<code>?format=json&per_page=20000&date=2002:2025`
- `T1.2_wb_country_metadata.json`: country list with capital city, latitude and longitude,
  `https://api.worldbank.org/v2/country?format=json&per_page=400`. Used for partner capitals.
