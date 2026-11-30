## s3-baci-vs-wdi  [line]
TITLE: Three measures of Senegal's goods trade: BACI vs WDI, 2003 to 2024
SOURCES (6): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) || World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) || World Bank WDI, TM.VAL.MRCH.CD.WT (Merchandise imports, WTO basis) || World Bank WDI, TX.VAL.MRCH.CD.WT (Merchandise exports, WTO basis) || UN Comtrade public preview, Senegal as reporter (totals 2024)
TAKEAWAY: Senegal's trade has three official-looking sizes. In 2024 BACI puts imports at 14.2 billion USD against 11.4 billion in Senegal's customs data (24.4% higher), while exports differ less (6.8 vs 6.3 billion). So this section uses WDI for levels (openness, balances) and BACI only for shares (products, partners).
NOTE: Gap = BACI / WDI minus 1. Over 2003 to 2023, BACI's Senegal imports were 30.8% to 56.1% above the WDI balance-of-payments figure (median 39.8%), and exports ranged from -16.9% to 26.8% (median 6.2%). BACI removes shipping and insurance from import values, so valuation alone would make BACI smaller than Senegal's CIF customs figure, not larger. The gap comes from partners reporting more shipped to Senegal than Senegal's customs record (the partner-by-partner breakdown, computed in partners.py, is in chart s3-import-partners). Goods landing in Dakar for inland neighbours, under-recorded imports and timing differences are possible reasons, not findings. Peers show the same pattern on imports over the same 2003 to 2023 window: median BACI vs BoP gaps Cote d'Ivoire 22.7% (from 2005), Ghana 10.6%, Mali 35.1%.

## s3-commodity-shift  [line]
TITLE: Manufactures as a share of goods exports, Senegal vs peers, 2003 to 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) || WITS product metadata, HS sector groups (basis of config/product_groups.csv)
TAKEAWAY: Senegal's manufactures share of goods exports went from 40.6% in 2003 to 20.4% in 2024. Cote d'Ivoire: 26.1% to 18.7%. Ghana: 14.9% to 6.1%. Mali: 95.3% to 19.3%. Mali's 2003 figure is HS 52 (cotton) counted as a manufacture, see the note. Senegal remains more manufacturing-heavy than its peers but is drifting toward commodities.
NOTE: Manufactures = HS chapters 28 to 46, 48 to 70, 72 to 73 and 82 to 97, the chapters that config/product_groups.csv (column commodity_or_manufacture) maps to UNCTAD's 'Manufactured goods (SITC 5 to 8 less 667 and 68)' at the HS2 chapter level. Primary commodities = the other chapters, HS 01 to 27, 47, 71, 74 to 76 and 78 to 81: food, fish, agricultural raw materials, fuels, ores and gold. The primary chapters numbered above HS 28 follow UNCTAD's groups: HS 47 as Agricultural raw materials (SITC 2 less 22, 27 and 28), HS 71 as Pearls, precious stones and non-monetary gold (SITC 667 + 971), and HS 74 to 76 and 78 to 81 as Ores and metals (SITC 27 + 28 + 68). Whole chapters are assigned, so cement (chapter 25, a manufacture in SITC) counts as a commodity and raw cotton (chapter 52, an agricultural raw material in SITC) as a manufacture. Exports only, BACI. Mali's 2003 value is an artefact of this rule: HS 52 (cotton, sub-group 'Textiles and clothing') was 84.1% of its 0.20 billion USD of recorded BACI exports that year and is counted as a manufacture, while HS 71 (gold) was 0.7% of its recorded exports in 2003 against 55.8% in 2024, so its early BACI exports are small and cotton-heavy.

## s3-composition-shift-table  [table]
TITLE: Twenty-year shift in Senegal's goods trade mix, 2003, 2013 and 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || WITS product metadata, HS sector groups (basis of config/product_groups.csv) || UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation)
TAKEAWAY: Exports moved toward commodities: fuels plus other mining went from 13.0% of goods exports in 2003 to 53.6% in 2024, while Chemicals plus Manufacturing went from 41.1% to 22.3%. The import mix barely changed.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Fuels (HS 27) are split from the rest of Fuels and mining so the oil effect is visible. Services are in a separate chart (s3-services-share) because they come from the balance of payments.
COLUMNS: ['Flow', 'Product group', '2003, %', '2013, %', '2024, %', 'Change 2003 to 2024, points']
  ROW: Exports | Agriculture and food | 20.1 | 24.2 | 17.9 | -2.2
  ROW: Exports | Fish | 25.8 | 15.2 | 6.2 | -19.6
  ROW: Exports | Fuels (HS 27) | 8.2 | 6.7 | 31.0 | 22.9
  ROW: Exports | Mining excluding fuels (gold, phosphates, cement, ores) | 4.8 | 25.3 | 22.6 | 17.8
  ROW: Exports | Chemicals | 21.4 | 7.7 | 9.4 | -12.0
  ROW: Exports | Manufacturing | 19.8 | 20.8 | 12.9 | -6.9
  ROW: Exports | Other | 0.0 | 0.0 | 0.0 | -0.0
  ROW: Imports | Agriculture and food | 26.8 | 22.3 | 19.1 | -7.6
  ROW: Imports | Fish | 0.2 | 0.3 | 0.7 | 0.5
  ROW: Imports | Fuels (HS 27) | 17.3 | 25.9 | 26.8 | 9.5
  ROW: Imports | Mining excluding fuels (gold, phosphates, cement, ores) | 2.6 | 0.7 | 0.9 | -1.7
  ROW: Imports | Chemicals | 8.9 | 8.0 | 6.3 | -2.7
  ROW: Imports | Manufacturing | 44.1 | 42.9 | 46.2 | 2.0
  ROW: Imports | Other | 0.0 | 0.0 | 0.0 | -0.0

## s3-concentration-table  [table]
TITLE: Does Senegal depend on one or two partners? Concentration measures, 2024
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || World Bank API country metadata (regions, aggregates)
TAKEAWAY: Senegal does not depend on one or two partners: its top destination (Mali) took 19.2% of exports and the top two 34.2% in 2024, and its export HHI of 0.087 ranks 62 of 208 worldwide and 8 of 48 in Sub-Saharan Africa. Cote d'Ivoire: HHI 0.076, top partner Switzerland 21.2%. Ghana (2024 data incomplete): HHI 0.113, top partner Switzerland 26.7%. Mali (2024 data incomplete): HHI 0.155, top partner Uganda 28.6%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum of squared partner shares. Ranks: 1 = lowest HHI among World Bank economies with BACI flows that year (208 exporters and 208 importers in 2024, after dropping BACI codes that are not World Bank economies). Senegal's export HHI peaked at 0.105 in 2022 and was lowest at 0.055 in 2015. In 2023 Senegal's export HHI was 0.093, rank 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
COLUMNS: ['Economy', 'ISO3', 'Year', 'Export HHI', 'Top export partner', 'Top-1 share of exports, %', 'Top-2 share of exports, %', 'Export partners (count)', 'Export HHI global rank (of N, 1 = most diversified)', 'Export HHI Sub-Saharan Africa rank (of N)', 'Import HHI', 'Top import source', 'Top-1 share of imports, %', 'Import partners (count)', 'Import HHI global rank (of N)', 'Import HHI Sub-Saharan Africa rank (of N)']
  ROW: Senegal | SEN | 2024 | 0.087 | Mali | 19.2 | 34.2 | 165 | 62 of 208 | 8 of 48 | 0.06 | China | 17.7 | 166 | 19 of 208 | 1 of 48
  ROW: Cote d'Ivoire | CIV | 2024 | 0.076 | Switzerland | 21.2 | 32.0 | 152 | 48 of 208 | 7 of 48 | 0.062 | China | 16.7 | 195 | 24 of 208 | 3 of 48
  ROW: Ghana (2024 data incomplete, see note) | GHA | 2024 | 0.113 | Switzerland | 26.7 | 39.1 | 125 | 95 of 208 | 17 of 48 | 0.247 | China | 48.3 | 113 | 180 of 208 | 41 of 48
  ROW: Mali (2024 data incomplete, see note) | MLI | 2024 | 0.155 | Uganda | 28.6 | 45.7 | 107 | 131 of 208 | 27 of 48 | 0.154 | Cote d'Ivoire | 27.2 | 88 | 130 of 208 | 29 of 48
  ROW: Median of ranked economies | - | 2024 | 0.126 | - | None | None | None | - | - | 0.125 | - | None | None | - | -

## s3-current-account  [line]
TITLE: Current account balance, % of GDP, 2003 to 2023
SOURCES (3): World Bank WDI, BN.CAB.XOKA.GD.ZS (Current account balance, % of GDP) || World Bank WDI, BN.GSR.GNFS.CD (Net trade in goods and services, BoP) || World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$)
TAKEAWAY: Senegal ran a current account deficit in 21 of 21 years since 2003, averaging -8.6% of GDP, with the widest gap of -19.9% in 2022. In 2023 the current account deficit (19.8% of GDP) was smaller than the goods and services deficit (25.8%), so net income and transfers such as remittances offset part of the trade gap.
NOTE: Current account = net exports of goods and services + net primary income + net secondary income (transfers, including migrant remittances) (class, Sep 8). WDI BN.CAB.XOKA.GD.ZS. The goods and services balance quoted in the takeaway is WDI BN.GSR.GNFS.CD over WDI GDP, the World Bank GDP used for every share of GDP on this site. Senegal's series ends in 2023. No Sub-Saharan Africa aggregate exists for this series.

## s3-export-destinations-blocs  [stacked_bar]
TITLE: Senegal's goods exports by destination bloc, 2003 to 2024
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || World Bank API country metadata (regions, aggregates)
TAKEAWAY: In 2024, 25.9% of Senegal's goods exports went to WAEMU partners and 33.3% to ECOWAS as a whole, against 33.7% in 2003. Imports are the mirror image: only 5.5% of imports came from ECOWAS in 2024.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. WAEMU = the seven other members of the West African Economic and Monetary Union (config/peers.json, BCEAO). ECOWAS uses membership as of the data years, so Burkina Faso, Mali and Niger count as ECOWAS members through 2024 (they left on 29 January 2025, after the last BACI year). Sub-Saharan Africa follows the World Bank region list.

## s3-export-partners  [bar]
TITLE: Where Senegal's exports go: top 10 destinations in 2024, share of goods exports
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade public preview, Senegal as reporter (exports by partner 2024)
TAKEAWAY: The top 10 destinations took 73.3% of Senegal's goods exports in 2024. Mali led with 19.2% (vs 15.0% in 2013), then China with 15.0% (vs 1.4%).
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. The third series is Senegal's own customs report to UN Comtrade for 2024, which also books 5.7% of exports as 'bunkers' (fuel sold to foreign ships and planes), a category no partner records as an import. Six of the ten markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), precious stones and metals (mostly gold) for Switzerland (93%) and Australia (98%), and fish, crustaceans and molluscs for Côte d'Ivoire (64%).

## s3-export-structure  [stacked_bar]
TITLE: What Senegal exports: goods export shares by broad product group, 2003 to 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || WITS product metadata, HS sector groups (basis of config/product_groups.csv) || UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation)
TAKEAWAY: Fuels and mining rose from 13.0% of goods exports in 2003 to 53.6% in 2024, with fuels alone (HS 27) going from 8.2% to 31.0%. Chemicals (led by inorganic and organic chemicals) fell from 21.4% to 9.4%, and fish from 25.8% to 6.2%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Total goods exports in 2024: 6.8 billion USD (BACI).

## s3-exports-imports-gdp  [line]
TITLE: Exports and imports of goods and services, % of GDP, 2003 to 2025
SOURCES (2): World Bank WDI, NE.EXP.GNFS.ZS (Exports of goods and services, % of GDP) || World Bank WDI, NE.IMP.GNFS.ZS (Imports of goods and services, % of GDP)
TAKEAWAY: In 2025 Senegal imported 38.6% of GDP and exported 32.5%, a gap of 6.1 points of GDP. Senegal's openness is import-heavy.
NOTE: National-accounts exports and imports of goods and services over GDP, current prices (WDI NE.EXP.GNFS.ZS and NE.IMP.GNFS.ZS). The gap between the two lines is the trade deficit in goods and services as a share of GDP.

## s3-fuel-export-share  [line]
TITLE: Fuels in Senegal's exports: BACI 2003 to 2024 and Senegal's own report to 2025
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) || UN Comtrade public preview, Senegal as reporter (totals 2025)
TAKEAWAY: Fuels were 8.2% of Senegal's goods exports in 2003 and 18.7% in 2023, then 31.0% in 2024 as crude exports began (0.92 billion USD, 13.5% of exports). In Senegal's own 2025 report fuels reached 43.2% of exports and crude alone 26.4%.
NOTE: BACI (solid) is CEPII's reconciliation of partner reports, FOB, HS 2002. The Comtrade lines (dashed) are Senegal's own customs report in HS 2022, exports FOB, from the keyless public preview, and are not in BACI yet. The two sources overlap in 2023 and 2024 and differ by a few points. In 2023, refined products (HS 2710) were 96.9% of Senegal's fuel exports. Crude (HS 2709) jumps in 2024.

## s3-fuel-exports-comtrade  [stacked_bar]
TITLE: Senegal's reported fuel exports by product, 2023 to 2025 (Senegal's own Comtrade report)
SOURCES (5): UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) || UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2024) || UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2023) || CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), May 2026
TAKEAWAY: Crude oil exports went from 0.76 billion USD in 2024 to 2.63 billion in 2025. Petroleum gas (HS 2711) rose from 0.01 billion in 2024 to 0.21 billion in 2025, the year ANSD's monthly bulletin first records LNG exports (May 2025). Refined products stayed near 1.46 billion.
NOTE: Senegal as reporter, UN Comtrade keyless public preview, HS 2022, exports FOB. This is the only source with 2025 so far and it is Senegal's own customs report, not the partner-reconciled BACI figure. 2025 crude shipments: 5.12 million tonnes. Petroleum gas (HS 2711) is not a new heading in 2025: Senegal's report shows 6.9 million dollars in 2023 and 11.0 million in 2024, and in BACI 2024 one six-digit line, HS 271113, was 99.98% of the heading. What is new in 2025 is LNG: ANSD's monthly trade bulletin first records LNG exports in May 2025 (9.0 billion FCFA, 36 thousand tonnes).

## s3-goods-balance-peers  [line]
TITLE: Goods trade balance, % of GDP, Senegal vs peers, 2003 onward
SOURCES (2): World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP) || World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$)
TAKEAWAY: Senegal's goods balance was -17.3% of GDP in 2023, the largest deficit of the four economies. Cote d'Ivoire: 6.3% in 2024 (surplus). Ghana: 12.1% in 2025 (surplus). Mali: 0.0% in 2024 (roughly balanced). As a share of GDP Senegal's deficit was widest in 2008, at -20.2%.
NOTE: Net trade in goods (BoP, WDI BN.GSR.MRCH.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Cote d'Ivoire's BoP series starts in 2005.

## s3-goods-balance  [line]
TITLE: Senegal's goods trade: exports, imports and balance, 2003 to 2023
SOURCES (3): World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) || World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) || World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP)
TAKEAWAY: Senegal has run a goods deficit in every one of the 21 years shown. In 2023 goods exports were 5.5 billion dollars against imports of 10.8 billion, a gap of 5.3 billion or 17.3% of GDP. Exports grew 4.4 times since 2003 and imports 5.3 times.
NOTE: Balance-of-payments basis, both flows FOB (WDI BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD). Senegal's BoP series end in 2023. Goods trade is recorded at customs and measured well (class, Sep 8). These official levels are lower than CEPII BACI's partner-reported import values, see the data-quality chart. The deficit was widest in dollars in 2023 (5.3 billion) and widest as a share of GDP in 2008 (20.2% of GDP, shown in s3-goods-balance-peers).

## s3-import-partners  [bar]
TITLE: Where Senegal's imports come from: top 10 sources in 2024, share of goods imports
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade public preview, Senegal as reporter (imports by partner 2024)
TAKEAWAY: The top 10 sources supplied 59.9% of imports in 2024. China led with 17.7% (vs 9.2% in 2013), then France with 9.1%. China is 17.7% of imports in BACI but 11.8% in Senegal's own report (2.51 vs 1.35 billion USD). The largest single piece of the gap between BACI and Senegal's own 2024 import report is China: 1.16 of the 2.78 billion USD total, or 42%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. BACI import values come mostly from partners' export reports and exceed Senegal's customs figures (see the data-quality chart). The third series is Senegal's own 2024 report to UN Comtrade (imports CIF), so shares, not levels, are the fair comparison. Five of the ten sources shown sell mostly one product group (2024, share of imports from that partner): mineral fuels and oils for Russian Federation (86%), Belgium (69%), United Arab Emirates (65%), Nigeria (94%) and Nicaragua (98%). China, the largest, is spread across products: machinery and electrical equipment 23% and textiles and clothing 14% of imports from it.

## s3-import-structure  [stacked_bar]
TITLE: What Senegal imports: goods import shares by broad product group, 2003 to 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || WITS product metadata, HS sector groups (basis of config/product_groups.csv) || UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation)
TAKEAWAY: Imports are dominated by manufactures: Manufacturing plus Chemicals were 52.4% of goods imports in 2024, with Agriculture and food at 19.1% and Fuels and mining at 27.7%. The mix has been stable since 2003, when manufactures plus chemicals were 53.1%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import values are built mainly from partners' export reports and sit well above Senegal's official customs figures (see the data-quality chart). Shares are more reliable than levels. Total goods imports in 2024: 14.2 billion USD (BACI).

## s3-openness-rank  [table]
TITLE: Openness rank, 2024 (1 = most open)
SOURCES (2): World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) || World Bank API country metadata (regions, aggregates)
TAKEAWAY: Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open). Of the three peers, Cote d'Ivoire is 130 of 172, Ghana is 106 of 172, Mali is 133 of 172.
NOTE: Rank 1 = highest (exports + imports) / GDP. N = economies with a value that year, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Openness is a size-sensitive ratio, so a high rank is not 'better', it means more of GDP crosses the border.
COLUMNS: ['Economy', 'ISO3', 'Year', 'Trade, % of GDP', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)']
  ROW: Senegal | SEN | 2024 | 68.2 | 107 of 172 | 18 of 42
  ROW: Cote d'Ivoire | CIV | 2024 | 51.3 | 130 of 172 | 23 of 42
  ROW: Ghana | GHA | 2024 | 69.0 | 106 of 172 | 17 of 42
  ROW: Mali | MLI | 2024 | 49.8 | 133 of 172 | 25 of 42
  ROW: Sub-Saharan Africa | SSF | 2024 | 55.7 | aggregate, not ranked | aggregate, not ranked
  ROW: Median of all ranked economies | - | 2024 | 79.9 | - | -
  ROW: Median of Sub-Saharan economies | - | 2024 | 59.0 | - | -

## s3-openness  [line]
TITLE: Trade openness, (exports + imports) / GDP, 2003 to 2025
SUBTITLE: Senegal vs Cote d'Ivoire, Ghana, Mali and the Sub-Saharan Africa aggregate
RANK: {"global": 107, "global_n": 172, "regional": 18, "regional_n": 42, "year": 2024, "index": "Trade openness (X+M)/GDP, 1 = most open"}
SOURCES (2): World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) || World Bank API country metadata (regions, aggregates)
TAKEAWAY: Senegal's openness was 71.1% of GDP in 2025, up from 50.8% in 2003, and averaged 63.1% over 2011 to 2024, above the Sub-Saharan aggregate's 57.8%. Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open).
NOTE: Openness = (exports + imports of goods and services) / GDP, national-accounts basis, current prices (WDI NE.TRD.GNFS.ZS). Sub-Saharan Africa and World are World Bank aggregates. Ranks are computed across all World Bank economies with data in 2024 (aggregates dropped, 1 = most open), the latest year in which at least 160 economies report. Later years have thinner coverage. Within this window (2003 to 2025) the Sub-Saharan Africa aggregate has values only from 2011 to 2024, so the averages in the takeaway cover 2011 to 2024 (14 years). Small economies tend to look more open than large ones (class, Sep 8).

## s3-partner-hhi-exports  [line]
TITLE: Export partner concentration (HHI), Senegal vs peers, 2003 to 2024
RANK: {"global": 62, "global_n": 208, "regional": 8, "regional_n": 48, "year": 2024, "index": "Export partner HHI, 1 = most diversified"}
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || World Bank API country metadata (regions, aggregates)
TAKEAWAY: Senegal's export HHI was 0.087 in 2024, equal to about 11.5 equal-sized partners, with the top destination at 19.2% and the top two at 34.2%. Senegal's export concentration ranks 62 of 208 economies worldwide and 8 of 48 in Sub-Saharan Africa (1 = most diversified).
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of exports) squared. 1 / HHI is the 'effective number' of equally sized partners. Ranks cover every World Bank economy that exported in BACI that year: 208 economies in 2024, after dropping 18 BACI exporter codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Sub-Saharan Africa membership follows the World Bank region list. Median HHI of ranked economies in 2024: 0.126. In 2023 Senegal ranked 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).

## s3-partner-hhi-imports  [line]
TITLE: Import partner concentration (HHI), Senegal vs peers, 2003 to 2024
RANK: {"global": 19, "global_n": 208, "regional": 1, "regional_n": 48, "year": 2024, "index": "Import partner HHI, 1 = most diversified"}
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || World Bank API country metadata (regions, aggregates)
TAKEAWAY: Senegal's import HHI was 0.060 in 2024, about 16.7 equal-sized suppliers. The top source (China) was 17.7% of imports. Senegal's import concentration ranks 19 of 208 economies worldwide and 1 of 48 in Sub-Saharan Africa (1 = most diversified).
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of imports) squared, BACI import values (partner-based). Ranks cover every World Bank economy that imported in BACI that year: 208 economies in 2024, after dropping 18 BACI importer codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Median HHI of ranked economies in 2024: 0.125. In 2023 Senegal ranked 18 of 208 worldwide and 2 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).

## s3-partner-shares  [line]
TITLE: Share of Senegal's goods exports going to its top 6 destinations of 2024, 2003 to 2024
SOURCES (1): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB
TAKEAWAY: Mali was the top destination in 20 of the 22 years and took 19.2% of exports in 2024. Shares rose most for China from 1.5% in 2003 to 15.0% in 2024 and Mali from 10.3% in 2003 to 19.2% in 2024. The biggest fall was India from 12.9% in 2003 to 9.9% in 2024.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. Series are partner countries of Senegal (iso3 = the partner). Four of the six markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), and precious stones and metals (mostly gold) for Switzerland (93%).

## s3-services-balance-peers  [line]
TITLE: Services trade balance, % of GDP, Senegal vs peers, 2003 onward
SOURCES (3): World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) || World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP) || World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$)
TAKEAWAY: Senegal's services balance was -8.5% of GDP in 2023, averaging -2.2% since 2003. Cote d'Ivoire: -6.2% in 2024. Ghana: -4.0% in 2025. Mali: -4.8% in 2024.
NOTE: Services exports minus services imports (BoP, WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Services are measured less well than goods (class, Sep 8).

## s3-services-balance  [line]
TITLE: Senegal's services trade: exports, imports and balance, 2003 to 2023
SOURCES (2): World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) || World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP)
TAKEAWAY: Services are a much smaller flow than goods: 1.5 billion dollars of exports and 4.1 billion of imports in 2023, a deficit of 2.6 billion (-8.5% of GDP). Senegal's services balance has not been in surplus in any of the 21 years since 2003.
NOTE: Balance-of-payments basis (WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD). The balance is computed as exports minus imports. Senegal's series end in 2023. Services (transport, travel, business services) are measured less well than goods (class, Sep 8), so treat small balances with care. Charted separately from goods as the rubric asks.

## s3-services-share  [line]
TITLE: Services as a share of total exports of goods and services, 2003 onward
SOURCES (2): World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) || World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP)
TAKEAWAY: Services were 21.1% of Senegal's exports in 2023, against 31.1% in 2003 (peak 41.5% in 2007). The services share fell over the period, so the export mix did not move toward services.
NOTE: Share = BoP services exports / (BoP goods exports + BoP services exports), WDI BX.GSR.NFSV.CD and BX.GSR.MRCH.CD. Senegal's series ends in 2023. Answers the 'toward services?' part of rubric 3.6.

## s3-structure-2025-comtrade  [bar]
TITLE: Export shares by broad group: BACI 2024 vs Senegal's own Comtrade report, 2024 and 2025
SOURCES (4): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade public preview, Senegal as reporter (HS2 chapters 2024) || UN Comtrade public preview, Senegal as reporter (HS2 chapters 2025) || WITS product metadata, HS sector groups (basis of config/product_groups.csv)
TAKEAWAY: In Senegal's own 2025 report, Fuels and mining reached 66.1% of goods exports, up from 57.4% in 2024 on the same source. Chemicals were 7.3% and Fish 5.4%. For 2024, the year both sources cover, the largest gap between them is 3.8 points of share, in Fuels and mining.
NOTE: The Comtrade series is Senegal's own customs report (HS 2022 chapters, exports FOB, keyless public preview). The BACI series is CEPII's reconciliation of both partners' reports (HS 2002). HS2 chapter totals compare across the two classifications, some HS6 codes do not. Senegal's report includes bunker fuel sold to foreign ships and planes, which BACI cannot include. Total exports reported for 2025: 10.0 billion USD.

## s3-top-exports  [table]
TITLE: Senegal's top 10 export products (HS4), 2024, with their shares in 2003, 2013, 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) || WITS product metadata, HS sector groups (basis of config/product_groups.csv)
TAKEAWAY: The top 10 HS4 headings made up 67.0% of goods exports in 2024. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 17.2% of exports in 2024 against 6.0% in 2003. HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) was second at 13.5% and HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) third at 12.0%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 exports is kept. The earlier-year columns show these same headings' shares then. The single largest heading of all in 2003 was HS 2809 (Phosphoric acid) at 11.0% of exports, and in 2013 HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) at 15.2%.
COLUMNS: ['HS4 code', 'Product (official HS 2002 heading name, shortened as the note explains)', 'Broad group', '2024 exports, million USD', 'Share of exports 2003, %', 'Share of exports 2013, %', 'Share of exports 2024, %']
  ROW: 2710 | Petroleum oils and oils obtained from bituminous minerals, other than crude | Fuels and mining | 1175.7 | 5.98 | 6.41 | 17.22
  ROW: 2709 | Petroleum oils and oils obtained from bituminous minerals, crude | Fuels and mining | 918.6 | 1.83 | 0.0 | 13.45
  ROW: 7108 | Gold unwrought or in semi-manufactured forms, or in powder form | Fuels and mining | 822.7 | 0.06 | 15.2 | 12.05
  ROW: 2809 | Phosphoric acid | Chemicals | 452.6 | 11.01 | 3.53 | 6.63
  ROW: 1202 | Ground-nuts, not roasted or otherwise cooked | Agriculture and food | 310.9 | 0.01 | 0.95 | 4.55
  ROW: 0303 | Fish, frozen | Fish | 235.6 | 4.14 | 8.78 | 3.45
  ROW: 2523 | Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements | Fuels and mining | 176.0 | 1.12 | 5.81 | 2.58
  ROW: 2510 | Natural calcium phosphates, natural aluminium calcium phosphates and phosphatic chalk | Fuels and mining | 168.5 | 1.28 | 1.49 | 2.47
  ROW: 2614 | Titanium ores and concentrates | Fuels and mining | 167.7 | 0.0 | 0.0 | 2.46
  ROW: 2104 | Soups and broths and preparations therefor | Agriculture and food | 148.7 | 1.32 | 3.94 | 2.18

## s3-top-imports  [table]
TITLE: Senegal's top 10 import products (HS4), 2024, with their shares in 2003, 2013, 2024
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB || UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) || WITS product metadata, HS sector groups (basis of config/product_groups.csv)
TAKEAWAY: The top 10 HS4 import headings were 40.3% of goods imports in 2024, so imports are far less concentrated by product than exports. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 18.4% of imports, then HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 5.4% and HS 1006 (Rice) at 3.9%.
NOTE: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import levels are partner-based and above Senegal's customs figures. Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 imports is kept. The single largest heading of all in 2003 was HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 10.3% of imports.
COLUMNS: ['HS4 code', 'Product (official HS 2002 heading name, shortened as the note explains)', 'Broad group', '2024 imports, million USD', 'Share of imports 2003, %', 'Share of imports 2013, %', 'Share of imports 2024, %']
  ROW: 2710 | Petroleum oils and oils obtained from bituminous minerals, other than crude | Fuels and mining | 2607.6 | 5.09 | 14.79 | 18.41
  ROW: 2709 | Petroleum oils and oils obtained from bituminous minerals, crude | Fuels and mining | 760.0 | 10.26 | 8.88 | 5.36
  ROW: 1006 | Rice | Agriculture and food | 545.9 | 7.79 | 5.83 | 3.85
  ROW: 8703 | Motor cars and other motor vehicles principally designed for the transport of persons | Manufacturing | 315.9 | 2.9 | 2.07 | 2.23
  ROW: 1001 | Wheat and meslin | Agriculture and food | 282.0 | 1.96 | 2.41 | 1.99
  ROW: 3004 | Medicaments consisting of mixed or unmixed products for therapeutic or prophylactic uses, put up in measured doses or in forms or packings for retail sale | Chemicals | 268.5 | 2.64 | 2.13 | 1.9
  ROW: 8905 | Light-vessels, fire-floats, dredgers, floating cranes and other vessels the navigability of which is subsidiary to their main function | Manufacturing | 261.2 | 0.0 | 2.13 | 1.84
  ROW: 1901 | Food preparations of flour, groats, meal, starch or malt extract | Agriculture and food | 242.4 | 1.08 | 1.52 | 1.71
  ROW: 1701 | Cane or beet sugar and chemically pure sucrose, in solid form | Agriculture and food | 228.7 | 0.57 | 1.2 | 1.61
  ROW: 8704 | Motor vehicles for the transport of goods | Manufacturing | 199.4 | 1.52 | 1.24 | 1.41
