## s4-abundance-ratios  [bar]
TITLE: Factor abundance, 2023: share of world factor supply over share of world GDP
SOURCES (2): Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP || World Bank API country metadata (regions used for Sub-Saharan Africa ranks)
TAKEAWAY: Senegal's share of the world's workers is 4.5 times its share of world GDP (2.9 times for education-weighted labour), but its share of the world's capital stock is only 0.84 times. By her measure it is labour-abundant and capital-scarce, like its peers, so Heckscher-Ohlin predicts exports of labour-intensive goods.
NOTE: Her second abundance measure (lecture of Sep 29 2026): a country is abundant in a factor when its share of the world supply of that factor is larger than its share of world GDP. World = the 173 World Bank economies with PWT 2023 employment, capital and output data (143 for human capital). Capital = PWT capital stock at current PPPs (cn), GDP = output-side real GDP at current PPPs (cgdpo), human capital = PWT index hc (years of schooling and returns) times persons engaged.

## s4-capital-per-worker-trend  [line]
TITLE: Capital deepening: capital per worker, index 2003 = 100
SOURCES (1): Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP
TAKEAWAY: Senegal's capital per worker rose +69% between 2003 and 2023 (Côte d'Ivoire +101%, Ghana +42%, Mali +166%). The economy is deepening its capital, but from a low base, so its revealed advantages have stayed in resource-based goods.
NOTE: Built from PWT capital stock at constant 2021 national prices per person engaged (PWT.rnna_per_emp), the variable PWT recommends for change over time within a country. Each line is indexed to its own 2003 value, so the chart compares growth rates, not levels (levels are in the bar chart). Heckscher-Ohlin links a rising capital-labour ratio to a shift toward capital-intensive exports.

## s4-capital-per-worker  [bar]
TITLE: Capital per worker, 2023: Senegal, peers, region and world
RANK: {"global": 145, "global_n": 173, "regional": 21, "regional_n": 45, "year": 2023, "index": "capital per worker (PWT 11.0, 1 = most capital per worker)"}
SOURCES (2): Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP || World Bank API country metadata (regions used for Sub-Saharan Africa ranks)
TAKEAWAY: Senegal's 39,760 US$ of capital per worker is 0.20 times the world median and 1.13 times the Sub-Saharan median. It ranks 145 of 173 economies worldwide and 21 of 45 in Sub-Saharan Africa, close to Côte d'Ivoire and below Ghana, well above Mali.
NOTE: Her first abundance measure: a factor per worker. Capital per worker = PWT capital stock at current PPPs (cn) divided by persons engaged (emp), the ratio saved in our clean data as PWT.cn_per_emp, which is the PWT variable meant for comparing levels across countries in one year. Medians are over the 173 World Bank economies with 2023 data (45 in Sub-Saharan Africa). PWT also covers Montserrat and Taiwan, China, which are not World Bank economies and are left out of the medians and ranks. Rank 1 = highest capital per worker.

## s4-chapter-detail  [table]
TITLE: What is inside Senegal's main RCA chapters, 2023
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page || UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names)
TAKEAWAY: Each chapter-level advantage is really one or two products. HS 2523 (Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements) is 47% of chapter 25. HS 0303 (Fish, frozen) is 56% of chapter 03. HS 1604 (Prepared or preserved fish) is 64% of chapter 16. HS 2809 (Phosphoric acid) is 99% of chapter 28. HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude) is 97% of chapter 27. The manufacturing entry, chapter 67, is 99% HS 6704 (Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials), a niche at 1.2% of exports.
NOTE: For each chapter in Senegal's top five by RCA or by export weight, the four-digit HS 2002 heading with the largest export value and its weight inside the chapter, from the BACI HS4 file. Headings are named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically, the same way as the product tables in section 3: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2023 exports is kept. This is what the chapter-level RCA actually stands for: for example chapter 28 is almost entirely phosphoric acid, not a broad chemicals industry. Within HS 6704, the manufacturing niche, Senegal's largest six-digit line in 2023 is HS 670419 (False beards, eyebrows and eyelashes, switches and the like: of synthetic textile materials).
COLUMNS: ['HS chapter', 'RCA 2023', "Chapter share of Senegal's exports (%)", 'Leading 4-digit heading (official HS 2002 name, shortened as the note explains)', "Heading's share of the chapter (%)"]
  ROW: HS 67 Feathers, artificial flowers, hair articles | 31.53 | 1.2 | HS 6704 Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials | 99.2
  ROW: HS 25 Salt, stone, cement, phosphates | 17.02 | 6.0 | HS 2523 Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements | 46.6
  ROW: HS 03 Fish and seafood | 14.92 | 8.6 | HS 0303 Fish, frozen | 55.9
  ROW: HS 16 Prepared meat and fish | 9.88 | 2.7 | HS 1604 Prepared or preserved fish | 63.6
  ROW: HS 28 Inorganic chemicals (phosphoric acid) | 9.81 | 8.4 | HS 2809 Phosphoric acid | 98.7
  ROW: HS 27 Mineral fuels and oils | 1.3 | 18.7 | HS 2710 Petroleum oils and oils obtained from bituminous minerals, other than crude | 96.9
  ROW: HS 71 Gold, precious stones | 4.31 | 17.9 | HS 7108 Gold unwrought or in semi-manufactured forms, or in powder form | 99.7
  ROW: HS 12 Oil seeds (groundnuts) | 4.48 | 3.0 | HS 1202 Ground-nuts, not roasted or otherwise cooked | 92.9
  ROW: HS 26 Ores, slag and ash | 3.08 | 4.8 | HS 2614 Titanium ores and concentrates | 60.8

## s4-endowments-table  [table]
TITLE: Endowment scorecard: is Senegal labour-abundant, capital-abundant or resource-rich?
SOURCES (5): Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP || World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) || World Bank WDI, SE.ADT.LITR.ZS (adult literacy rate) || CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || World Bank API country metadata (regions used for Sub-Saharan Africa ranks)
TAKEAWAY: Senegal is labour-abundant (labour ratio 4.5) and capital-scarce (capital ratio 0.84), with capital per worker ranked 145 of 173 worldwide. Its resource rents were modest before oil (4.4% of GDP, rank 33 of 46 in the region), but fuels reached 31% of exports in 2024, rank 10 of 48 in Sub-Saharan Africa.
NOTE: Abundance ratios = country share of the world supply of the factor divided by its share of world GDP (her second measure), computed over the World Bank economies with PWT data, so the World cell is 1 by construction and the Sub-Saharan Africa cell treats the region as one economy. Every other region and world cell says what it is: (median) is the median across World Bank economies with data, (WDI aggregate) is the World Bank's own regional or world figure. So the fuel-share World cell here is a median across economies, not the world's own fuel share, which the fuels chart draws as an aggregate line. Fuel share ranks are among the 208 World Bank economies exporting in 2024. Literacy ranks use each economy's latest value from 2016 on (119 economies). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
COLUMNS: ['Endowment measure', 'Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa (what the cell is)', 'World (what the cell is)', 'Senegal rank, world', 'Senegal rank, Sub-Saharan Africa']
  ROW: Capital per worker, 2023 (2021 US$, PPP) | 39760.0 | 40246.0 | 46135.0 | 13542.0 | 35,283 (median) | 199,425 (median) | 145 of 173 | 21 of 45
  ROW: Human capital index, 2023 (PWT hc) | 1.72 | 1.74 | 2.66 | 1.48 | 1.91 (median) | 2.86 (median) | 134 of 144 | 27 of 37
  ROW: Labour abundance ratio, 2023 | 4.52 | 2.84 | 2.73 | 5.38 | 4.01 (region as one economy) | 1 (by construction) | None | None
  ROW: Capital abundance ratio, 2023 | 0.84 | 0.54 | 0.59 | 0.34 | 0.95 (region as one economy) | 1 (by construction) | None | None
  ROW: Human capital abundance ratio, 2023 | 2.89 | 1.84 | 2.7 | 2.97 | 2.95 (region as one economy) | 1 (by construction) | None | None
  ROW: Natural resource rents, 2021 (% of GDP) | 4.4 | 4.7 | 13.3 | 18.4 | 10.0 (WDI aggregate) | 3.1 (WDI aggregate) | 73 of 197 | 33 of 46
  ROW: Fuel (HS 27) share of goods exports, 2024 (%) | 31.0 | 12.3 | 26.5 | 10.1 | 4.2 (median) | 5.1 (median) | 40 of 208 | 10 of 48
  ROW: Adult literacy, % (latest year) | 50 (2023) | 50 (2021) | 76 (2021) | 36 (2024) | 69 (2024, WDI aggregate) | 88 (2024, WDI aggregate) | 110 of 119 | 31 of 39

## s4-fuel-share  [line]
TITLE: Fuels (HS 27) as a share of goods exports, 2003 to 2024
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page
TAKEAWAY: Fuels went from 19% of Senegal's exports in 2023 to 31% in 2024, far above the world's 13%, with crude oil now almost as large as the refinery's products.
NOTE: Before 2024 Senegal's fuel exports were refined products from the Dakar refinery (HS 2710), made from imported crude, plus small amounts of crude. In 2024 crude oil (HS 2709) reached 919 million US$ from 18 million in 2023. WDI resource rents stop in 2021, so this share is the trade-based resource indicator for later years. Shares are rounded to one decimal, so 0 means fuels were absent or under 0.05% of the economy's exports that year (9 points among the countries in the switcher had no fuel exports at all). A gap means the economy has no exports in BACI that year. The World line is an aggregate, HS 27 over the combined exports of every BACI exporter, not a median across economies (the endowment scorecard's World cell for the fuel share is the median, so the two differ). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.

## s4-labour-rca-lpi  [bar]
TITLE: Testing the labour prediction: RCA in apparel and footwear beside each country's LPI rank, 2023
SUBTITLE: Senegal and its peers against two labour-abundant exporters that built these industries. Log scale, 1 = same share as the world.
RANK: {"global": 121, "global_n": 208, "regional": 16, "regional_n": 48, "year": 2023, "index": "RCA in apparel and footwear, HS 61, 62 and 64 combined (1 = highest)"}
SOURCES (6): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page || World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (overall score) || World Bank Logistics Performance Index, LP.LPI.OVRL.RK (overall rank, used to check our ranks) || Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP || World Bank API country metadata (regions used for Sub-Saharan Africa ranks)
TAKEAWAY: All six are labour-abundant by her measure (labour ratio 1.9 to 5.4), yet combined RCA in apparel and footwear in 2023 runs from 0.00793 (Mali) to 32.51 (Bangladesh), with Senegal at 0.0924. Senegal also has the worst LPI rank of the six (141 of 160, 1 = best), which is consistent with trade costs holding back labour-intensive exports, but Côte d'Ivoire ranks 50 of 160 with an RCA of 0.11, so logistics cannot be the whole story and this chart does not prove the link.
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. HS 61 and 62 are knitted and woven apparel and HS 64 is footwear, the labour-intensive goods a labour-abundant country is expected to export under Heckscher-Ohlin. The last group treats the three chapters as one product: Senegal 0.0924, Côte d'Ivoire 0.11, Ghana 0.0642, Mali 0.00793, Bangladesh 32.51 and Viet Nam 5.58. 2023 is the latest complete BACI year. The bars sit on a log scale so values from 0.00328 to 44.02 fit one chart, and 1 is the line between an advantage and none. Bangladesh and Viet Nam are the benchmark for what the prediction looks like when it holds. Labour abundance by her second measure, share of the world's workers over share of world GDP (PWT 2023, 173 World Bank economies): Senegal 4.5, Côte d'Ivoire 2.8, Ghana 2.7, Mali 5.4, Bangladesh 2.5 and Viet Nam 1.9. LPI = World Bank Logistics Performance Index, overall score, rank 1 = best logistics. Ranks are computed from the 2018 score, ties share the better rank, and equal the official LPI ranks for all six. 2018 is Senegal's latest edition, because Senegal is not in LPI 2023. Sub-Saharan Africa LPI ranks in 2018: Senegal 28 of 39, Côte d'Ivoire 2 of 39, Ghana 13 of 39 and Mali 10 of 39. LPI 2023 ranks for the countries it covers: Ghana 97 of 139, Mali 88 of 139, Bangladesh 88 of 139 and Viet Nam 43 of 139. Rank on the combined RCA among the 208 World Bank economies exporting in 2023 (1 = highest): Senegal 121 (16 of 48 in Sub-Saharan Africa), Côte d'Ivoire 114, Ghana 131, Mali 182, Bangladesh 1 and Viet Nam 15. A comparison across six countries is not a formal test of Heckscher-Ohlin (her lecture of Oct 15 2026).

## s4-rca-broad-groups  [bar]
TITLE: RCA by broad product group, 2023
SUBTITLE: Senegal, its peers and Sub-Saharan Africa as a whole. Pick other West African countries with the switcher.
SOURCES (4): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page || WITS product metadata (HS sector groups), used for config/product_groups.csv || UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split
TAKEAWAY: In 2023 Senegal has a revealed comparative advantage in Agriculture and food, Fish, Fuels and mining, Chemicals (RCA 2.2, 14.9, 2.3, 1.1) and none in Manufacturing (RCA 0.23).
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Groups from config/product_groups.csv: Agriculture and food (HS 01-02, 04-24), Fish (HS 03), Fuels and mining (HS 25-27, 71), Chemicals (HS 28-38), Manufacturing (HS 39-70, 72-76, 78-96), Other (HS 97). Gold (HS 71) is counted as a primary commodity after UNCTAD. 2023 is the latest complete BACI year. The Sub-Saharan Africa bar treats all 48 Sub-Saharan exporters in BACI as one economy. Inside manufacturing, Senegal's RCA in the labour-intensive apparel and footwear chapters (HS 61, 62 and 64) was 0.06, 0.06 and 0.19 in 2023, together 0.3% of its exports.

## s4-rca-fuels-effect  [bar]
TITLE: Oil in the denominator: Senegal's non-fuel RCA with and without HS 27, 2024
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page
TAKEAWAY: First oil cut every non-fuel RCA by about 21% in 2024 purely through the denominator, against 5% in 2023. That is a 16% mechanical drop with no change in what Senegal's farms, boats or plants actually sell abroad.
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Removing fuels drops HS 27 from Senegal's total and from the world total. For every non-fuel chapter the two bars differ by the same factor, (1 - Senegal's fuel share) / (1 - world fuel share) = 0.79 in 2024 and 0.95 in 2023. Fuels were 31.0% of Senegal's 2024 exports (crude oil HS 2709 13.5%, refined products HS 2710 17.2%) against 13.1% for the world. Senegal's non-fuel exports (every chapter except HS 27) were 4,866 million US$ in 2023 and 4,709 million in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.

## s4-rca-heatmap  [heatmap]
TITLE: Revealed comparative advantage by HS chapter, Senegal and peers
SUBTITLE: Balassa RCA, 2003 to 2024 (use the slider). Colour centred on 1.
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page
TAKEAWAY: Senegal's biggest export chapters with RCA above 1 in 2023 are HS 27 Mineral fuels and oils (RCA 1.3, 19% of exports), HS 71 Gold, precious stones (RCA 4.3, 18% of exports), HS 03 Fish and seafood (RCA 14.9, 9% of exports), HS 28 Inorganic chemicals (phosphoric acid) (RCA 9.8, 8% of exports). Its peers are far more concentrated: Côte d'Ivoire in HS 18 Cocoa (RCA 109, 29% of exports), Ghana in HS 18 Cocoa (RCA 28, 8% of exports), Mali in HS 71 Gold, precious stones (RCA 21, 87% of exports). None of the four has an advantage in machinery, electrical equipment or vehicles (HS 84, 85, 87).
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Chapters shown: every chapter where Senegal, Côte d'Ivoire, Ghana, Mali has RCA of 1 or more and at least 1% of its exports in 2023, plus Senegal's ten largest export chapters in 2023 and 2024. The chart opens on 2023, the latest complete BACI year. Rows are sorted by Senegal's 2023 RCA. Cells showing 5 mean 5 or more, exact values are in the top-5 table. Exports are CEPII BACI mirror-reconciled values. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.

## s4-rca-senegal-trend  [line]
TITLE: Senegal's RCA by broad product group, 2003 to 2024
SOURCES (4): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page || WITS product metadata (HS sector groups), used for config/product_groups.csv || UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split
TAKEAWAY: Between 2013 and 2023 Senegal's advantage rose in Fuels and mining, Chemicals and fell in Agriculture and food, Fish, Manufacturing. Manufacturing stayed far below 1 throughout (RCA 0.23 in 2023).
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same groups as the bar chart. The Fuels and mining line mixes refined petroleum from the Dakar refinery, phosphates, cement and gold until 2023, and adds crude oil (HS 2709) in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.

## s4-rca-shift-table  [table]
TITLE: Where Senegal's comparative advantage moved, 2013 to 2023 (and 2024)
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page
TAKEAWAY: Senegal had 30 chapters above 1 in 2013 and 27 in 2023, covering 91% of its exports. New advantages: HS 26 Ores, slag and ash, HS 69 Ceramics, HS 27 Mineral fuels and oils. Lost: HS 15 Animal and vegetable oils, HS 41 Raw hides and leather, HS 10 Cereals, HS 89 Ships and boats.
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Lists every chapter with RCA above 1 in 2013, 2023 or 2024 that reached at least 0.5% of Senegal's exports in one of those years (7 niche chapters left out). Direction: Rising if RCA grew by a quarter or more, Falling if it lost a fifth or more, otherwise Stable. New advantage and Advantage lost mark crossings of the 1 line. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
COLUMNS: ['HS chapter', 'RCA 2013', 'RCA 2023', 'RCA 2024', 'Export share 2023 (%)', 'Direction 2013 to 2023']
  ROW: HS 67 Feathers, artificial flowers, hair articles | 35.66 | 31.53 | 31.35 | 1.2 | Stable
  ROW: HS 25 Salt, stone, cement, phosphates | 28.39 | 17.02 | 21.53 | 6.0 | Falling
  ROW: HS 03 Fish and seafood | 26.65 | 14.92 | 10.98 | 8.6 | Falling
  ROW: HS 16 Prepared meat and fish | 2.72 | 9.88 | 6.91 | 2.7 | Rising
  ROW: HS 28 Inorganic chemicals (phosphoric acid) | 5.06 | 9.81 | 8.46 | 8.4 | Rising
  ROW: HS 21 Misc. edible preparations | 11.92 | 5.95 | 5.33 | 2.8 | Falling
  ROW: HS 08 Fruit and nuts | 4.18 | 5.51 | 3.34 | 3.7 | Rising
  ROW: HS 12 Oil seeds (groundnuts) | 2.79 | 4.48 | 8.07 | 3.0 | Rising
  ROW: HS 07 Vegetables | 6.86 | 4.46 | 3.72 | 1.8 | Falling
  ROW: HS 71 Gold, precious stones | 3.75 | 4.31 | 3.08 | 17.9 | Stable
  ROW: HS 55 Man-made staple fibres | 5.06 | 4.26 | 3.39 | 0.7 | Stable
  ROW: HS 24 Tobacco | 18.61 | 3.89 | 3.6 | 0.9 | Falling
  ROW: HS 26 Ores, slag and ash | 0.0528 | 3.08 | 2.63 | 4.8 | New advantage
  ROW: HS 69 Ceramics | 0.0391 | 2.34 | 2.82 | 0.6 | New advantage
  ROW: HS 31 Fertilisers | 1.05 | 2.09 | 2.1 | 1.0 | Rising
  ROW: HS 19 Cereal and flour preparations | 4.69 | 1.64 | 1.37 | 0.8 | Falling
  ROW: HS 72 Iron and steel | 2.21 | 1.58 | 1.22 | 3.4 | Falling
  ROW: HS 33 Perfumery, cosmetics | 2.46 | 1.33 | 1.05 | 1.0 | Falling
  ROW: HS 27 Mineral fuels and oils | 0.38 | 1.3 | 2.36 | 18.7 | New advantage
  ROW: HS 23 Food residues, animal feed | 1.09 | 1.19 | 1.02 | 0.6 | Stable
  ROW: HS 74 Copper | 1.28 | 1.19 | 0.87 | 1.1 | Stable
  ROW: HS 52 Cotton | 2.78 | 1.16 | 0.7 | 0.3 | Falling
  ROW: HS 04 Dairy, eggs, honey | 2.72 | 1.03 | 0.46 | 0.5 | Falling
  ROW: HS 15 Animal and vegetable oils | 3.4 | 0.88 | 0.81 | 0.6 | Advantage lost
  ROW: HS 41 Raw hides and leather | 6.65 | 0.82 | 0.22 | 0.1 | Advantage lost
  ROW: HS 10 Cereals | 1.91 | 0.64 | 1.04 | 0.5 | Advantage lost
  ROW: HS 89 Ships and boats | 2.12 | 0.52 | 0.13 | 0.3 | Advantage lost

## s4-resource-rents  [line]
TITLE: Natural resource rents, % of GDP, 2003 to 2021
RANK: {"global": 73, "global_n": 197, "regional": 33, "regional_n": 46, "year": 2021, "index": "natural resource rents % of GDP (WDI, 1 = highest share)"}
SOURCES (3): World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) || World Bank API country metadata (regions used for Sub-Saharan Africa ranks) || BCEAO, Balance des paiements et position extérieure globale du Sénégal 2024 (date of first oil at Sangomar)
TAKEAWAY: At 4.4% of GDP in 2021, Senegal's resource rents were above the world's 3.1% but well below Sub-Saharan Africa's 10.0% and below Ghana (13.3%) and Mali (18.4%). It ranks 73 of 197 worldwide and 33 of 46 in the region, so before oil Senegal was only mildly resource-rich.
NOTE: Rents = the value of extracted oil, gas, coal, minerals and forest products minus their production cost, as a share of GDP (World Bank method). The WDI series stops in 2021, before Senegal's first oil in 2024 (BCEAO) and gas, so later years use the fuel share of exports from BACI instead (see the fuels chart). Senegal's 2021 rents are mineral 2.9% (phosphates, gold), forest 1.5%, gas 0.0026% and oil 0.0% of GDP. Rank 1 = highest rents share.

## s4-top5-peers  [table]
TITLE: Top five industries by RCA, Senegal and peers, 2023
SOURCES (2): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page
TAKEAWAY: Senegal's top five in 2023 span 5 broad groups (Agriculture and food, Chemicals, Fish, Fuels and mining, Manufacturing), a wider base than its peers: Côte d'Ivoire tops out in HS 18 Cocoa (RCA 109), Ghana tops out in HS 18 Cocoa (RCA 28), Mali tops out in HS 71 Gold, precious stones (RCA 21).
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same Problem Set 1 method applied to each country in 2023, the latest complete BACI year. A very high RCA on a small share means a niche product, so read the two columns together.
COLUMNS: ['Country', 'Rank', 'HS chapter', 'RCA 2023', 'Share of exports 2023 (%)']
  ROW: Senegal | 1 | HS 67 Feathers, artificial flowers, hair articles | 31.53 | 1.2
  ROW: Senegal | 2 | HS 25 Salt, stone, cement, phosphates | 17.02 | 6.0
  ROW: Senegal | 3 | HS 03 Fish and seafood | 14.92 | 8.6
  ROW: Senegal | 4 | HS 16 Prepared meat and fish | 9.88 | 2.7
  ROW: Senegal | 5 | HS 28 Inorganic chemicals (phosphoric acid) | 9.81 | 8.4
  ROW: Côte d'Ivoire | 1 | HS 18 Cocoa | 109.27 | 29.4
  ROW: Côte d'Ivoire | 2 | HS 08 Fruit and nuts | 12.45 | 8.3
  ROW: Côte d'Ivoire | 3 | HS 40 Rubber | 11.03 | 10.6
  ROW: Côte d'Ivoire | 4 | HS 89 Ships and boats | 7.2 | 4.3
  ROW: Côte d'Ivoire | 5 | HS 71 Gold, precious stones | 4.53 | 18.9
  ROW: Ghana | 1 | HS 18 Cocoa | 28.31 | 7.6
  ROW: Ghana | 2 | HS 71 Gold, precious stones | 13.71 | 57.0
  ROW: Ghana | 3 | HS 78 Lead | 5.32 | 0.2
  ROW: Ghana | 4 | HS 08 Fruit and nuts | 4.2 | 2.8
  ROW: Ghana | 5 | HS 69 Ceramics | 2.47 | 0.6
  ROW: Mali | 1 | HS 71 Gold, precious stones | 20.88 | 86.9
  ROW: Mali | 2 | HS 52 Cotton | 19.44 | 4.3
  ROW: Mali | 3 | HS 01 Live animals | 14.01 | 1.8
  ROW: Mali | 4 | HS 13 Gums and resins | 7.07 | 0.3
  ROW: Mali | 5 | HS 78 Lead | 1.57 | 0.1

## s4-top5-rca  [table]
TITLE: Senegal's top five industries by RCA, 2024 (Problem Set 1 method)
SOURCES (3): CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year || CEPII BACI documentation page || World Bank API country metadata (regions used for Sub-Saharan Africa ranks)
TAKEAWAY: Four of Senegal's five strongest RCAs in 2024 rest on natural resources or farmland (HS 25 Salt, stone, cement, phosphates, HS 03 Fish and seafood, HS 28 Inorganic chemicals (phosphoric acid), HS 12 Oil seeds (groundnuts)). The other one is a niche: HS 67 Feathers, artificial flowers, hair articles at 1.2% of exports. The largest of the five, HS 28 Inorganic chemicals (phosphoric acid), ranks 8 of 208 economies worldwide and 3 of 48 in Sub-Saharan Africa.
NOTE: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Ranked as in Problem Set 1, Q1: compute RCA for every HS2 chapter and keep the five highest. Ranks compare Senegal's RCA in that chapter with every World Bank economy that exported anything in 2024, 208 economies (RCA counted as 0 if the economy does not export the chapter). The 18 other BACI exporter codes, territories and unspecified areas that are not World Bank economies, are left out. Sub-Saharan Africa follows the World Bank region list. Together the five chapters are 25% of Senegal's 2024 exports. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
COLUMNS: ['Rank', 'HS chapter', 'RCA 2024', 'RCA 2023', 'RCA 2014', 'Share of exports 2024 (%)', 'World rank 2024', 'Sub-Saharan Africa rank 2024']
  ROW: 1 | HS 67 Feathers, artificial flowers, hair articles | 31.35 | 31.53 | 40.4 | 1.2 | 2 of 208 | 1 of 48
  ROW: 2 | HS 25 Salt, stone, cement, phosphates | 21.53 | 17.02 | 29.29 | 6.2 | 8 of 208 | 3 of 48
  ROW: 3 | HS 03 Fish and seafood | 10.98 | 14.92 | 24.37 | 6.2 | 25 of 208 | 5 of 48
  ROW: 4 | HS 28 Inorganic chemicals (phosphoric acid) | 8.46 | 9.81 | 8.55 | 6.7 | 8 of 208 | 3 of 48
  ROW: 5 | HS 12 Oil seeds (groundnuts) | 8.07 | 4.48 | 1.17 | 4.8 | 15 of 208 | 9 of 48
