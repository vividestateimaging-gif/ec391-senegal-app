# 3. Openness and trade patterns

Reference draft rendered by `analysis/s3/write_text.py` from the computed facts. Not shown on the site: the page is `content/s3.md`, hand-edited. Every number is computed by `analysis/s3/` from `data/clean/`. Chart ids in parentheses point to the figure that shows each claim.

This section asks how open Senegal is, whether it runs trade deficits in goods and in services, what it sells and buys, with whom, how concentrated that trade is, and which way the mix has moved over twenty years. Levels (openness, balances) come from the World Bank's WDI. Product and partner shares come from CEPII's BACI database, which reconciles both partners' customs reports and runs from 2003 for Senegal through 2024. Senegal's own 2025 customs report to UN Comtrade adds the newest year (s3-baci-vs-wdi).

## 3.1 How open is Senegal?

Openness is exports plus imports of goods and services over GDP. Senegal's ratio rose from 50.8% in 2003 to 71.1% in 2025, with a peak of 79.4% in 2022 (s3-openness). Over 2011 to 2024 it averaged 63.1%, above the Sub-Saharan Africa aggregate's 57.8% (s3-openness).

In 2024, the latest year with broad coverage, Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa, where 1 is the most open (s3-openness-rank). That makes it more open than the typical Sub-Saharan economy (median 59.0%) but less open than the typical economy worldwide (median 79.9%). Among the peers, Cote d'Ivoire is 51.3% (rank 130 of 172), Ghana is 69.0% (rank 106 of 172), Mali is 49.8% (rank 133 of 172) (s3-openness-rank). Small economies tend to look more open than large ones, so the ratio says more about size and structure than about policy (class, Sep 8, config/class_links.json).

Senegal's openness is import-heavy. In 2025 imports were 38.6% of GDP and exports 32.5% (s3-exports-imports-gdp).

[[chart:s3-openness]]

[[chart:s3-openness-rank]]

[[chart:s3-exports-imports-gdp]]

## 3.2 Trade balance: goods and services, charted separately

Senegal has run a goods deficit in every one of the 21 years from 2003 to 2023 (s3-goods-balance). In 2023 goods exports were 5.5 billion dollars and goods imports 10.8 billion, a gap of 5.3 billion or 17.3% of GDP (s3-goods-balance). In dollars that is the widest gap of the period, but as a share of GDP the deficit was wider in 2008, at 20.2% (s3-goods-balance, s3-goods-balance-peers). Exports grew 4.4 times since 2003 while imports grew 5.3 times (s3-goods-balance).

Services are a much smaller flow. Exports were 1.5 billion and imports 4.1 billion in 2023, a deficit of 2.6 billion or 8.5% of GDP (s3-services-balance). The services balance has not shown a surplus in any year since 2003, and it averaged 2.2% of GDP in deficit (s3-services-balance-peers). Services are measured less well than goods, which are recorded at customs, so the small services numbers carry more uncertainty (class, Sep 8, config/class_links.json).

Against the peers, Senegal has the widest goods deficit. Cote d'Ivoire had a goods balance of 6.3% of GDP in 2024. Ghana had a goods balance of 12.1% of GDP in 2025. Mali had a goods balance of 0.0% of GDP in 2024. Senegal's was -17.3% in 2023 (s3-goods-balance-peers). Services deficits are common to all four, Cote d'Ivoire -6.2%, Ghana -4.0%, Mali -4.8% against Senegal's -8.5% (s3-services-balance-peers).

The current account adds net income and transfers, including remittances, to the trade balance. Senegal's current account was in deficit in 21 of 21 years, averaging 8.6% of GDP, and reached 19.8% in 2023 (s3-current-account). That is smaller than the goods and services gap of 25.8% in the same year, so transfers offset part of the trade deficit (s3-current-account). Senegal's balance-of-payments series end in 2023.

[[chart:s3-goods-balance]]

[[chart:s3-services-balance]]

[[chart:s3-goods-balance-peers]]

[[chart:s3-services-balance-peers]]

[[chart:s3-current-account]]

## 3.3 What Senegal exports and imports

Senegal's goods exports were 6.8 billion dollars in 2024 in BACI (s3-export-structure). Fuels (HS 27) were 31.0% of them, other mining products led by gold 22.6%, agriculture and food 17.9%, manufacturing 12.9%, chemicals 9.4% and fish 6.2% (s3-export-structure, s3-composition-shift-table).

The top ten HS4 headings make up 67.0% of exports (s3-top-exports). The largest are HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude) at 17.2%, HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 13.5% and HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) at 12.0% (s3-top-exports). In 2003 the single largest heading was HS 2809 (Phosphoric acid) at 11.0% of exports, and in 2013 HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) at 15.2% (s3-top-exports).

Imports are a different picture. BACI puts them at 14.2 billion dollars in 2024, above Senegal's own customs figure, so shares matter more than the level (s3-import-structure, s3-baci-vs-wdi). Manufacturing was 46.2% of imports, fuels 26.8%, agriculture and food 19.1% and chemicals 6.3% (s3-import-structure). The top ten import headings are only 40.3% of imports, led by HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude) at 18.4% and HS 1006 (Rice) at 3.9% (s3-top-imports). Imports are spread across many products, exports across few.

[[chart:s3-export-structure]]

[[chart:s3-top-exports]]

[[chart:s3-import-structure]]

[[chart:s3-top-imports]]

## 3.4 Who Senegal trades with

The top ten destinations took 73.3% of goods exports in 2024 (s3-export-partners). Mali 19.2%, China 15.0%, India 9.9%, Switzerland 8.8%, Spain 4.3% lead the list (s3-export-partners). China and Mali rose most since 2003 (s3-partner-shares). The main products differ by destination: Mali buys mainly mineral fuels and oils (61% of exports to it), China buys mainly mineral fuels and oils (57% of exports to it), India buys mainly inorganic and organic chemicals (67% of exports to it), Switzerland buys mainly precious stones and metals (mostly gold) (93% of exports to it) (s3-partner-shares).

Regional markets matter more for exports than for imports. 25.9% of exports went to the other WAEMU members and 33.3% to ECOWAS as it stood in the data years, against 5.5% of imports (s3-export-destinations-blocs). Burkina Faso, Mali and Niger left ECOWAS in January 2025, after the last BACI year, so they still count as members here. The exit date comes from config/peers.json, verified by T1.5 against the BCEAO chronology, an approved source. The ECOWAS press statement of 29 January 2025 says the same but is an official text pending clearance (G1.9).

On the import side the top ten sources supplied 59.9% of imports in 2024: China 17.7%, France 9.1%, Russian Federation 6.7%, India 4.9%, Belgium 4.6% (s3-import-partners). Senegal's own report to UN Comtrade for 2024 also puts China first but orders the next sources differently, with a smaller China share, 11.8% against 17.7% in BACI, or 1.35 versus 2.51 billion dollars (s3-import-partners). China is the largest single piece of the gap between partner reports and Senegal's own 2024 import report, 1.16 of 2.78 billion dollars (42%) (s3-import-partners).

[[chart:s3-export-partners]]

[[chart:s3-import-partners]]

[[chart:s3-partner-shares]]

[[chart:s3-export-destinations-blocs]]

## 3.5 Does Senegal depend on one or two partners?

No, but concentration is rising. The top destination, Mali, took 19.2% of exports in 2024 and the top two 34.2% (s3-concentration-table). The Herfindahl index of export destinations was 0.087, the equivalent of about 11.5 equal-sized partners (s3-partner-hhi-exports). That ranks 62 of 208 economies worldwide and 8 of 48 in Sub-Saharan Africa, where 1 is the most diversified, against a median of 0.126 (s3-partner-hhi-exports). In 2013 the index was 0.056 and the rank 21 of 208, so the growth of exports to China (mineral fuels and oils) and Mali (mineral fuels and oils) has made exports more concentrated (s3-partner-hhi-exports, s3-partner-shares).

Imports are more spread out than exports. The import HHI was 0.060, about 16.7 equal-sized suppliers, ranking 19 of 208 worldwide and 1 of 48 in Sub-Saharan Africa (s3-partner-hhi-imports). Among the peers, Cote d'Ivoire's export HHI was 0.076 with Switzerland at 21.2%, Ghana's export HHI was 0.113 with Switzerland at 26.7%, Mali's export HHI was 0.155 with Uganda at 28.6% (s3-concentration-table). Ghana's 2024 BACI data is incomplete, so its 2024 figures are not reliable (s3-concentration-table). Mali's 2024 BACI data is incomplete, so its 2024 figures are not reliable (s3-concentration-table).

[[chart:s3-partner-hhi-exports]]

[[chart:s3-partner-hhi-imports]]

[[chart:s3-concentration-table]]

## 3.6 Twenty years: toward commodities, manufacturing or services?

Toward commodities. Primary commodities were 59.4% of goods exports in 2003, 73.2% in 2013 and 79.6% in 2024 (s3-composition-shift-table). Fuels plus other mining went from 13.0% to 53.6% of exports, while chemicals plus manufacturing went from 41.1% to 22.3% and fish from 25.8% to 6.2% (s3-composition-shift-table). The import mix barely moved: manufacturing was 44.1% of imports in 2003 and 46.2% in 2024 (s3-composition-shift-table).

The manufactures share of exports fell from 40.6% to 20.4% (s3-commodity-shift). Senegal still exports more manufactures than its peers, Cote d'Ivoire 18.7%, Ghana 6.1%, Mali 19.3% in 2024, and the direction is the same (s3-commodity-shift). Mali's 2003 figure is not a manufacturing base: 84.1% of its 0.20 billion dollars of recorded exports that year was HS 52 (cotton), which the chapter rule counts as a manufacture (s3-commodity-shift). In class, East Asia's RCA charts showed the opposite move, from apparel into machinery and electronics (class, Sep 24, config/class_links.json).

Not toward services either. Services were 31.1% of total exports in 2003, peaked at 41.5% in 2007 and were 21.1% in 2023 (s3-services-share).

Oil is the newest force. Fuels were 8.2% of goods exports in 2003 and 18.7% in 2023, when refined products were 96.9% of fuel exports (s3-fuel-export-share). In 2024 crude oil exports of 0.92 billion dollars appeared in BACI and fuels reached 31.0% of exports (s3-fuel-export-share). Senegal's own 2025 report, the only source for that year, puts crude at 2.63 billion dollars and all fuels at 43.2% of exports, with refined products staying near 1.46 billion (s3-fuel-exports-comtrade). Petroleum gas exports (HS 2711) rose from 0.01 billion in 2024 to 0.21 billion in 2025 (s3-fuel-exports-comtrade). The heading itself is not new: Senegal's report already had 6.9 million dollars of it in 2023 and 11.0 million in 2024 (s3-fuel-exports-comtrade). What is new in 2025 is LNG: ANSD's monthly trade bulletin first records LNG exports in May 2025 (s3-fuel-exports-comtrade, s9-timeline). On the same report, fuels and mining together were 66.1% of goods exports in 2025 (s3-structure-2025-comtrade). This is the backdrop for the case study in section 9.

[[chart:s3-composition-shift-table]]

[[chart:s3-commodity-shift]]

[[chart:s3-services-share]]

[[chart:s3-fuel-export-share]]

[[chart:s3-fuel-exports-comtrade]]

[[chart:s3-structure-2025-comtrade]]

## A note on the data

Senegal's trade has three official-looking sizes. Over 2003 to 2023, BACI's import figure for Senegal was 30.8% to 56.1% above the World Bank's balance-of-payments figure, with a median gap of 39.8% (s3-baci-vs-wdi). Exports differ less, with a median gap of 6.2% (s3-baci-vs-wdi). BACI reports imports FOB, with shipping and insurance stripped out, so valuation alone would make its figure smaller than Senegal's CIF customs figure, not larger (CEPII BACI documentation, see the s3-baci-vs-wdi note). The gap comes from partners reporting more shipped to Senegal than Senegal records receiving, with China the largest piece (s3-import-partners). Goods landing in Dakar for inland neighbours, under-recorded imports and timing differences are possible reasons, not findings. That is why this section uses WDI for levels and BACI for shares.

Two more cautions. 2024 is the least complete BACI year, so its shares can move when CEPII revises. And in 2024, the one year both BACI and Senegal's Comtrade report cover, the largest difference in broad-group export shares is 3.8 points, in Fuels and mining (s3-structure-2025-comtrade).

[[chart:s3-baci-vs-wdi]]

Row 3.7, whether Senegal's trade follows gravity, is answered on the gravity page.
