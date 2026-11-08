# data/raw/naturalearth (task T1.2), cross-check only

**Source:** Natural Earth, 1:10m Cultural Vectors, Populated Places (simple), version 5.1.2. Public domain.
https://naciscdn.org/naturalearth/10m/cultural/ne_10m_populated_places_simple.zip, downloaded 2026-11-07 with curl.

- `T1.2_ne_10m_populated_places_simple_v5.1.2.zip`: shapefile of world cities, with each national capital marked.

**Use:** only to check the World Bank capital coordinates in `data/clean/trade_partner_capitals.csv` (column `wb_vs_ne_capital_km`).
Natural Earth is **not** on the SOURCES.md approved list. Its coordinates are not used as data. If the gravity analysis needs them (to fill partners the World Bank list lacks or to fix points that are off), Ramondo must clear the source first.
