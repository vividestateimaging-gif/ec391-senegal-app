# T5.2-r4 chart text dump

## gravity-coefficients
- section gravity | type table | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: Gravity regression for Senegal's exports, 2003-2024
- subtitle: Dependent variable: Senegal's goods exports to each partner. Her Problem Set 1 Q2 template, pooled with year effects
- units: elasticities for log variables, log points for dummies
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's exports follow gravity: a partner with 10% more GDP buys 8.2% more and a partner 10% farther away buys 10.5% less (distance elasticity -1.17 in the full OLS, -0.61 in PPML, which keeps the zero flows and weights big flows more). The OLS distance effect is between Ramondo's two world-sample estimates (-1.12 for 2000 and -1.46 for 2024, class slide 8) and about 2.5 times Feyrer's Suez sea-distance estimate of -0.46 (slide 27), and sharing a border or WAEMU membership raises exports several times over in both estimators (9 and 5 times in OLS, 12 and 5 times in PPML).
- note: log(exports) = a + b1 log(GDP partner) + b2 log(distance) + c1 border + c2 France + c3 ECOWAS + c4 WAEMU + year effects. No importer fixed effects: with one exporter they would absorb distance and every partner-level variable. Standard errors in parentheses are clustered by partner (each partner appears up to 22 times). France is a single partner, so its row uses heteroskedasticity-robust (HC1) standard errors instead. *** p below 0.01, ** p below 0.05, * p below 0.1. Cells without a star show the p-value. Percent effects for a 10% step use the exact formula, 1.1 to the power of the unrounded coefficient minus 1, for GDP and distance alike: 0.8222 gives 8.2% and -1.1659 gives -10.5%. From the rounded 0.82 the same formula gives 8.1%, so the figure in the text comes from the unrounded coefficient. Sample: Senegal's goods exports to every country that appears as an importer in BACI, 2003 to 2024 (201 partners, 4362 partner-years, of which 907 or 21% record zero exports). OLS uses the 3455 positive flows, PPML uses all 4362. Partners without World Bank coordinates or WDI GDP are dropped (0.19% of Senegal's exports). Distance is the great-circle distance between Dakar and the partner capital from World Bank coordinates, a fallback used pending the professor's approval of the CEPII Gravity dataset. Known coordinate issues: Mali's World Bank point sits 115 km from Bamako, and Cote d'Ivoire's point is labelled Yamoussoukro but sits at Abidjan. BACI values are mirror-reconciled from both partners' customs reports. Against WDI's balance-of-payments goods series (BX.GSR.MRCH.CD and BM.GSR.MRCH.CD, 2003 to 2023), they run close for Senegal's exports (median gap plus 6%), unlike imports, which are 31% to 56% above WDI and are not used here. 2003 is the first complete BACI year for Senegal. 2024 is the least complete BACI year and the year crude oil exports took off (HS 2709, 919 million US$, against at most 34 million a year in 2003-2023). Dummies: land border (Mauritania, Mali, Guinea, Guinea-Bissau, The Gambia, from the World Bank country overview and WTO TPR 2003), France as former colonial power (World Bank CPF FY20-24 and IEG 2006), ECOWAS and WAEMU membership from the WTO RTA database and BCEAO via config/peers.json, cross-checked with DESTA v2.3 and with the WTO's list of the 15 ECOWAS members (WTO Trade Policy Review of the WAEMU members, 2017, footnote 14). ECOWAS membership is as it stood in 2003 to 2024: Burkina Faso, Mali and Niger left only on 29 Jan 2025, Guinea is a member although DESTA omits it, and Mauritania is not an ECOWAS member in the WTO list although DESTA's dyads pair it with the 1993 ECOWAS treaty (no saved source gives its withdrawal, so no date is stated). Every WAEMU partner uses the CFA franc and no other partner does, so WAEMU membership and common currency are one dummy. A French-language dummy is not coded because no approved file carries official languages. It waits for the CEPII Gravity dataset, pending the professor's approval. Senegal's own GDP is absorbed by the year effects. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46.
- columns: ['Variable', 'OLS, size and distance', 'OLS, full (her template)', 'PPML, full (keeps zeros)', 'In plain English (full OLS)']
  - row: ['log partner GDP (current US$)', '0.77 (0.07)***', '0.82 (0.07)***', '0.72 (0.08)***', 'A partner with 10% more GDP buys about 8.2% more from Senegal (elasticity 0.82). Exports scale almost one for one with partner size. Effect is statistically clear (p below 0.01).']
  - row: ['log distance, Dakar to partner capital (km)', '-2.37 (0.21)***', '-1.17 (0.34)***', '-0.61 (0.32)*', 'A partner 10% farther from Dakar buys about 10.5% less (elasticity -1.17). Doubling the distance cuts exports by about 55%. Effect is statistically clear (p below 0.01).']
  - row: ['Shares a land border with Senegal (5 partners)', '', '2.25 (0.73)***', '2.48 (0.43)***', 'A land neighbour buys about 9.5 times what its GDP, distance and bloc membership predict (exp(2.25) = 9.47). Effect is statistically clear (p below 0.01), with only five neighbours behind it.']
  - row: ['France, former colonial power (1 partner)', '', '2.30 (0.14)***', '0.41 (0.14)***', 'France buys about 10.0 times what its size and distance predict (exp(2.30) = 10.00). One partner carries this estimate, so it is really a France effect. Effect is statistically clear (p below 0.01).']
  - row: ['ECOWAS member (14 partners in 2003-2024, the 15 members minus Senegal)', '', '2.62 (0.70)***', '0.72 (0.48), p = 0.14', 'An ECOWAS partner buys about 13.7 times what its size and distance predict (exp(2.62) = 13.71). Effect is statistically clear (p below 0.01).']
  - row: ['WAEMU member, also CFA franc common currency (7 partners)', '', '1.60 (0.39)***', '1.61 (0.32)***', 'A WAEMU partner, which also uses the CFA franc, buys about 4.9 times more on top of the ECOWAS effect (exp(1.60) = 4.94). ECOWAS plus WAEMU together: 67.7 times. The extra WAEMU effect is statistically clear (p below 0.01). Common currency and WAEMU membership are the same partners, so this one number carries both.']
  - row: ['Year effects', 'yes', 'yes', 'yes', "One dummy per year, 2003 to 2024. They absorb Senegal's own GDP and world shocks."]
  - row: ['Observations (partner-years)', '3455', '3455', '4362', 'OLS drops the 907 partner-years with zero exports because log(0) is undefined. PPML keeps them.']
  - row: ['Partners', '193', '193', '201', '']
  - row: ['R squared (PPML: squared correlation of fitted and actual exports)', '0.39', '0.45', '0.61', "Ramondo's world-sample OLS fits were 0.77 (2000) and 0.63 (2024), slide 8."]

## gravity-distance-elasticity-by-year
- section gravity | type line | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: Distance elasticity of Senegal's exports, year by year, against the class benchmarks
- subtitle: Cross-section OLS for each year. More negative means distance bites harder
- x_label: Year
- y_label: Coefficient on log distance (elasticity, unitless)
- units: elasticity
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07 | approved | manifest=yes
- takeaway: With size and distance only, Senegal's distance elasticity ranges from -2.85 to -1.86 across years (pooled -2.37), which is steeper than both of Ramondo's world-sample estimates (-1.12 for 2000 and -1.46 for 2024, class slide 8) and about 5.2 times Feyrer's Suez sea-distance estimate of -0.46 (slide 27). Adding the border and bloc dummies moves the yearly average from -2.41 to -1.23, because part of what looks like distance is really the West African neighbourhood.
- note: Each point is a separate OLS on that year's positive export flows, with HC1 standard errors. The core line uses log GDP and log distance only, the same regressors as the class slide (which also has exporter GDP, absorbed here because Senegal is the only exporter). Pooled 2003-2024 estimates with year effects: core -2.37, full -1.17, PPML full -0.61. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46. The class estimates are not our data and are shown only for comparison. Sample and distance caveats: see the coefficients table.
- series: ['Senegal, size and distance only (comparable to class slide 8)', '95% band, lower', '95% band, upper', 'Senegal, full model (border, France, ECOWAS, WAEMU added)', 'Ramondo, world sample (class slide 8)', 'Feyrer, Suez sea-distance estimate (class slide 27)']

## gravity-distance-scatter
- section gravity | type scatter | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: Senegal's exports fall with distance, 2024
- subtitle: Each bubble is a partner. Bubble area scales with partner GDP
- x_label: Great-circle distance from Dakar to partner capital, km (log scale)
- y_label: Senegal's exports to partner, US$ million (log scale), 2024
- units: US$ million, current prices, and km
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Distance alone explains 11% of the spread in Senegal's 2024 exports across 157 partners, and the five nearest partners (Gambia, Guinea-Bissau, Mauritania, Cabo Verde, Guinea) are all West African. ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports, which is gravity at work.
- note: Bubble size is proportional to the square root of partner GDP (current US$), so bubble area scales with GDP. The fitted line is a simple regression of log exports on log distance for 2024 alone, without GDP or dummies, slope -1.81 (HC1 standard error 0.34). The full model's distance elasticity, which holds GDP and the dummies fixed, is -1.17. Sub-Saharan Africa follows the World Bank region list. Sample and distance caveats: see the coefficients table.
- series: ['Sub-Saharan Africa partners', 'Other partners', 'Fitted line, exports on distance only (slope -1.81)']

## gravity-partner-residuals
- section gravity | type bar | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: Who buys more than gravity predicts? Senegal's 20 largest markets, 2020-2024
- subtitle: Ratio of observed to predicted exports, averaged over five years. 1 = exactly as predicted
- x_label: Partner (ISO3 code), ranked by the size-and-distance ratio
- y_label: Observed / predicted exports (ratio, log scale)
- units: ratio
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07 | approved | manifest=yes
- takeaway: Relative to size and distance alone, the biggest gaps are Australia (403 times, 98% of it HS 71, Precious stones and metals (mostly gold)), India (185 times, 76% of it HS 28, Inorganic and organic chemicals), United Arab Emirates (93 times, 96% of it HS 71, Precious stones and metals (mostly gold)), single commodities sold to a few distant buyers that no gravity variable captures. For the West African markets the border and bloc dummies close most of the gap: Mali from 86.0 to 1.5 times, Côte d'Ivoire from 17.6 to 1.5 times, Burkina Faso from 14.3 to 1.3 times.
- note: Ratio = exp(mean of log observed minus log predicted) over 2020-2024, from the pooled OLS models. Partners ranked by total exports over the window, top 20 shown, each with at least three years of positive exports. The size-and-distance model has no dummies, so neighbours and bloc partners show up as large positive gaps. The full model gives the border, France, ECOWAS and WAEMU dummies credit for part of those gaps. Sample and distance caveats: see the coefficients table.
- series: ['Size and distance only', 'Full model (border, France, ECOWAS, WAEMU added)']

## gravity-peer-distance-elasticity
- section gravity | type bar | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: How hard does distance bite? Senegal vs peers, 2003-2024
- subtitle: Coefficient on log distance from the same size-and-distance OLS run with each country as the exporter
- x_label: Exporter
- y_label: Distance elasticity of exports (coefficient on log distance, unitless)
- units: elasticity
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's distance elasticity of -2.37 compares with Côte d'Ivoire -2.65, Ghana -2.32, Mali -1.56. Distance bites harder for Côte d'Ivoire than for Senegal. All four are steeper than the class world-sample estimate of -1.46 for 2024, so for these West African exporters distance matters more than in the world average.
- note: Same specification for every exporter: log exports on log partner GDP and log distance from the exporter's capital, pooled 2003-2024 with year effects, positive flows, standard errors clustered by partner. Partner universe is every BACI importer with World Bank coordinates and WDI GDP. The 95% confidence intervals are in each bar's label. Coordinate caveats: Cote d'Ivoire's World Bank point is labelled Yamoussoukro but sits at Abidjan, and Mali's point sits 115 km from Bamako. These coordinates are a fallback pending the professor's approval of the CEPII Gravity dataset. Sample and distance caveats: see the coefficients table. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46. Senegal: -2.37 (SE 0.21), GDP elasticity 0.77, R squared 0.39, N 3455. Côte d'Ivoire: -2.65 (SE 0.24), GDP elasticity 1.07, R squared 0.50, N 3466. Ghana: -2.32 (SE 0.19), GDP elasticity 1.32, R squared 0.56, N 3347. Mali: -1.56 (SE 0.32), GDP elasticity 0.93, R squared 0.33, N 2861.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Class benchmark, world sample 2024 (slide 8)']

## gravity-predicted-vs-observed
- section gravity | type scatter | rubric ['3.7', 'X1'] | script analysis/gravity/gravity.py
- title: Predicted vs observed exports by partner, 2024
- subtitle: Prediction from the pooled full OLS. Points on the 45-degree line are exactly as gravity predicts
- x_label: Predicted exports from the gravity model, US$ million (log scale)
- y_label: Observed exports to partner, US$ million (log scale), 2024
- units: US$ million, current prices
- PENDING_CLEARANCE: ['G1.8']
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07 | approved | manifest=yes
- takeaway: The gravity model explains 45% of the variation in Senegal's log exports across 157 partners in 2024, with 34 partners more than ten times above their prediction and 30 more than ten times below. The three largest markets show how single commodities pull a few partners off the line: Mali at 1.6 times its prediction (61% of it HS 27, Mineral fuels and oils), China at 64.0 times its prediction (57% of it HS 27, Mineral fuels and oils), India at 119.0 times its prediction (67% of it HS 28, Inorganic and organic chemicals).
- note: Her Problem Set 1 method plots predicted against observed trade. Our prediction uses partner GDP, distance, the four dummies and the 2024 year effect from the pooled OLS (positive flows, 2003-2024). The problem set swaps GDPs for exporter and importer dummies at this step, which is not possible with one exporter. Squared correlation between predicted and observed log exports in 2024: 0.45. Sample and distance caveats: see the coefficients table.
- series: ['Partners, 2024', '45-degree line (observed = predicted)']

## s1-enrollment
- section 1 | type bar | rubric ['1.3'] | script analysis/s1/human.py
- title: Gross school enrollment by level, latest year
- x_label: Level of education (year compared)
- y_label: Gross enrollment ratio, %
- units: percent of the official age group
- source: World Bank WDI, SE.PRM.ENRR (School enrollment, primary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.PRM.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.SEC.ENRR (School enrollment, secondary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.SEC.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.TER.ENRR (School enrollment, tertiary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.TER.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal enrolls fewer children than the regional average in primary school (85% against 97%) and about the same share in secondary (44% against 46%), but a larger share of the age group in tertiary education (15% against 9%).
- note: Gross enrollment ratio: pupils at a level, of any age, as a % of the official age group (WDI SE.PRM.ENRR, SE.SEC.ENRR, SE.TER.ENRR). It can pass 100 when older or repeating pupils enroll. Each level uses the latest year in which both Senegal and the Sub-Saharan aggregate (SSF) have data. Peers use their latest value in the 5 years up to that year, with these exceptions: Ghana secondary: 2022, Mali primary: 2023, Mali tertiary: no value. Senegal has no primary data for 2016 to 2018 and no secondary data for 2003, 2007, 2009 and 2016 to 2018.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa']

## s1-facts-table
- section 1 | type table | rubric ['1.1'] | script analysis/s1/profile.py
- title: Senegal at a glance
- units: as stated in each row
- source: World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, AG.SRF.TOTL.K2 (Surface area, sq. km), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/AG.SRF.TOTL.K2?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, AG.LND.TOTL.K2 (Land area, sq. km), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/AG.LND.TOTL.K2?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.URB.TOTL.IN.ZS (Urban population, % of total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.URB.TOTL.IN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (Population, total) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI API (country metadata) | https://api.worldbank.org/v2/country/SEN?format=json | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal country overview page | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/119 Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07 | approved | manifest=yes
- source: WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal is a republic of 18.9 million people (2025) on the Atlantic at Africa's westernmost point, with Dakar as its capital and French as its official language. Its population is 5.7 times its 1960 size, and more than half of its people now live in towns and cities.
- note: Text facts come only from approved sources cited in research/profile-brief.md. analysis/s1/profile.py checks each one against its quote in t16_brief_evidence.csv, and the profile data script (scripts/t16_profile_data.py) matched every quote to the saved source file. Numbers are computed from WDI or read out of those quotes. Capital, region and income group come from the World Bank country metadata in regions.csv, and bloc membership matches config/peers.json, where it was checked against BCEAO and the WTO's regional trade agreements database. Population ranks: 1 = largest, among the 217 World Bank economies with a 2025 value (aggregates dropped), and the 48 Sub-Saharan economies. Density = 2024 population divided by 2024 land area. Sources differ. The World Bank country page gives 18,032,473 people without a year, against WDI's 18,931,966 for 2025. The WTO's 2017 review gives an area of 196,712 km2, against WDI's 196,710. Senegal's latest census (ANSD) is not in our clean data, so WDI's estimate is used.
- columns: ['Item', 'Fact', 'Source']
  - row: ['Capital', 'Dakar', 'World Bank country metadata']
  - row: ['Location', 'On the Atlantic Ocean at the westernmost point of Africa and of the Sahel. Its position puts it close to European and North American markets and makes it a gateway for landlocked countries in West Africa. The climate is tropical and dry.', 'World Bank Country Partnership Framework (2020), World Bank country overview']
  - row: ['Borders', 'Land borders with Mauritania, Mali, Guinea, Guinea-Bissau and The Gambia. The Gambia forms an enclave along the Gambia River. Senegal also shares a sea border with Cabo Verde.', 'World Bank country overview, WTO Trade Policy Review (2003), World Bank Country Partnership Framework (2020)']
  - row: ['Coast', '700 km of Atlantic coastline and an exclusive economic zone of 180,000 km2.', 'WTO Trade Policy Review (2003)']
  - row: ['Area', '196,710 km2 in total, of which 192,530 km2 is land (2024).', 'World Bank WDI (AG.SRF.TOTL.K2, AG.LND.TOTL.K2)']
  - row: ['Population', '18.9 million (2025), 5.7 times the 3.3 million of 1960. By population it ranks 22 of 48 in Sub-Saharan Africa and 68 of 217 worldwide (2025, 1 = largest).', 'World Bank WDI (SP.POP.TOTL)']
  - row: ['Population density', '96 people per km2 of land (2024).', 'World Bank WDI (SP.POP.TOTL, AG.LND.TOTL.K2), computed']
  - row: ['Where people live', '55.8% live in towns and cities (2025), up from 22.6% in 1960. Nearly a quarter of the population lives in the Dakar region, which covers only 0.3% of the territory.', 'World Bank WDI (SP.URB.TOTL.IN.ZS), World Bank country overview']
  - row: ['Official language', 'French, used by the state and the school system. Wolof is the language most people speak day to day.', 'World Bank Country Partnership Framework (2020)']
  - row: ['Political system', 'A republic under the constitution of January 2001. Executive power lies with the President and a government led by a Prime Minister. The World Bank noted in 2020 that Senegal has never had a military coup and has had multi-party democracy since 1976.', 'WTO Trade Policy Review (2017), World Bank Country Partnership Framework (2020)']
  - row: ['President', 'Bassirou Diomaye Faye', 'World Bank country overview']
  - row: ['Currency', 'CFA franc, fixed at 655.957 francs per euro since 1 January 1999. Monetary and exchange rate policy is set by the regional central bank, the BCEAO, which is based in Dakar.', 'BCEAO history of the CFA franc, WTO Trade Policy Review (2017)']
  - row: ['Regional blocs', 'WAEMU, a customs union and monetary union of 8 countries, and ECOWAS.', 'WTO Trade Policy Review (2017), BCEAO history of the CFA franc']
  - row: ['Income group', "Lower middle income (current World Bank classification), in the World Bank's Sub-Saharan Africa region.", 'World Bank country metadata']
  - row: ['WTO membership', 'Member since 1 January 1995, and of the GATT since 27 September 1963.', 'WTO member page']

## s1-growth-decomposition
- section 1 | type line | rubric ['1.2'] | script analysis/s1/income.py
- title: Why income per person barely grew: GDP vs population, 1960-2025
- x_label: Year
- y_label: Index, 1960 = 100
- units: index, 1960 = 100
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- takeaway: Between 1960 and 2025 the economy grew 7.8 times in real terms, but the population grew 5.7 times, from 3.3 million to 18.9 million. That is why income per person rose only 37%.
- note: Index, 1960 = 100. Real GDP = WDI real GDP per person (NY.GDP.PCAP.KD, constant 2015 US$) times population (SP.POP.TOTL). Average yearly growth 1960 to 2025: real GDP 3.2%, population 2.7%, real GDP per person 0.5% (compound rates). Check: compounding WDI's yearly real GDP growth rates (NY.GDP.MKTP.KD.ZG) gives the same multiple, 7.79 against 7.79.
- series: ['Real GDP', 'Population', 'Real GDP per person']

## s1-hdi-trend
- section 1 | type line | rubric ['1.3', 'G2'] | script analysis/s1/human.py
- title: Human Development Index, 1990-2023
- x_label: Year
- y_label: HDI, 0 to 1 (higher is better)
- units: index, 0 to 1
- rank: {"global": 169, "global_n": 193, "regional": 27, "regional_n": 48, "year": 2023, "index": "HDI"}
- source: UNDP Human Development Report 2025, composite indices time series 1990-2023 | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's HDI was 0.530 in 2023, below the Sub-Saharan average of 0.568. It ranks 169 of 193 worldwide and 27 of 48 in Sub-Saharan Africa (1 = highest).
- note: Human Development Index (UNDP HDR 2025), a 0 to 1 summary of life expectancy, schooling and income. Ranks are ours, computed from the 2023 HDI values of the 193 economies that have one. They match UNDP's published ranks for all 193 economies (Senegal 169 of 193). The Sub-Saharan rank uses the 48 World Bank Sub-Saharan economies in regions.csv. The regional line is UNDP's own Sub-Saharan Africa aggregate. Change 1990 to 2023: Senegal +0.153, Sub-Saharan Africa +0.163. The switcher adds other WAEMU and ECOWAS members.
- series: ['Senegal', 'Benin', 'Burkina Faso', "Côte d'Ivoire", 'Guinea-Bissau', 'Mali', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Ghana', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa (UNDP)']

## s1-human-development-table
- section 1 | type table | rubric ['1.3', 'G2'] | script analysis/s1/human.py
- title: Human development scorecard: Senegal vs Sub-Saharan Africa
- units: units as named in each row
- rank: {"global": 169, "global_n": 193, "regional": 27, "regional_n": 48, "year": 2023, "index": "HDI"}
- source: UNDP Human Development Report 2025, composite indices time series 1990-2023 | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.DYN.LE00.IN (Life expectancy at birth, years) | https://api.worldbank.org/v2/en/indicator/SP.DYN.LE00.IN?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.ADT.LITR.ZS (Literacy rate, adult total, % of people ages 15 and above) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.PRM.ENRR (School enrollment, primary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.PRM.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.SEC.ENRR (School enrollment, secondary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.SEC.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.TER.ENRR (School enrollment, tertiary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.TER.ENRR?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal ranks 157 of 193 on income per person but 169 of 193 on the HDI, and schooling explains the gap: mean years of schooling is 2.9 against 6.2 in the region (41 of 48 in Sub-Saharan Africa). Health is the strength, with life expectancy 6 of 48 in the region.
- note: Ranks: 1 = highest value, World Bank economies only, Sub-Saharan Africa = the 48 World Bank Sub-Saharan economies in regions.csv. UNDP rows rank every economy in the HDR 2025 file with a value that year (193 to 195 economies, depending on the indicator). WDI rows rank every economy with a value in the 5 years up to the year shown, so N depends on how many economies report: 217 for life expectancy at birth but only 108 for adult literacy rate. The year shown is the latest year in which both Senegal and the regional aggregate have data. Gap = Senegal minus the Sub-Saharan aggregate. Income vs HDI: Senegal's GNI per person rank minus its HDI rank is -12 (a negative number means a worse HDI rank than income rank). UNDP and WDI estimate life expectancy separately. The table shows WDI's figure. UNDP's 2023 figure, used inside the HDI, is 68.7 years (138 of 195 worldwide, 6 of 48 in Sub-Saharan Africa).
- columns: ['Indicator', 'Year', 'Senegal', 'Sub-Saharan Africa', 'Senegal minus Sub-Saharan Africa', "Senegal's global rank (of N)", "Senegal's Sub-Saharan rank (of N)", 'Source']
  - row: ['Human Development Index (0 to 1)', 2023, 0.53, 0.568, -0.038, '169 of 193', '27 of 48', 'UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)']
  - row: ['Life expectancy at birth, years', 2024, 68.9, 62.8, 6.1, '161 of 217', '6 of 48', 'World Bank WDI (World Bank aggregate for Sub-Saharan Africa)']
  - row: ['Expected years of schooling', 2023, 9.1, 10.3, -1.2, '177 of 195', '34 of 48', 'UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)']
  - row: ['Mean years of schooling', 2023, 2.9, 6.2, -3.2, '185 of 193', '41 of 48', 'UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)']
  - row: ['Adult literacy rate, % of people 15 and older', 2023, 50.4, 68.4, -18.1, '101 of 108', '29 of 35', 'World Bank WDI (World Bank aggregate for Sub-Saharan Africa)']
  - row: ['Gross enrollment, primary school, %', 2024, 85.3, 97.1, -11.8, '173 of 191', '34 of 41', 'World Bank WDI (World Bank aggregate for Sub-Saharan Africa)']
  - row: ['Gross enrollment, secondary school, %', 2023, 44.1, 45.7, -1.6, '160 of 175', '21 of 34', 'World Bank WDI (World Bank aggregate for Sub-Saharan Africa)']
  - row: ['Gross enrollment, tertiary education, %', 2021, 14.7, 9.3, 5.4, '129 of 153', '11 of 27', 'World Bank WDI (World Bank aggregate for Sub-Saharan Africa)']
  - row: ['GNI per person, 2021 PPP dollars', 2023, 4202, 4352, -150, '157 of 193', '19 of 48', 'UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)']

## s1-income-peers
- section 1 | type line | rubric ['1.2'] | script analysis/s1/income.py
- title: Real income per person: Senegal vs West African peers, 1960-2025
- x_label: Year
- y_label: Real GDP per person, constant 2015 US$
- units: constant 2015 US dollars per person
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's stagnation is the region's story too: its real income per person was 99% of the Sub-Saharan level in 1960 and 98% in 2025, as the region gained only 39% against Senegal's 37%. Peers did better: Côte d'Ivoire +67%, Ghana +105%, Mali +82% (since 1967).
- note: Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD). Sub-Saharan Africa is the World Bank aggregate (SSF). Default view: Senegal, Côte d'Ivoire, Ghana, Mali and the aggregate. The switcher adds the other WAEMU and ECOWAS members. Series start later where WDI has no earlier data: Guinea-Bissau from 1970, Mali from 1967, Cabo Verde from 1980, The Gambia from 1966, Guinea from 1970. Of the 9 other West African economies with data back to 1960, 6 gained more than Senegal by 2025. Senegal's values match a second, separate WDI download (t16_sen_longrun_wdi.csv) exactly.
- series: ['Senegal', 'Benin', 'Burkina Faso', "Côte d'Ivoire", 'Guinea-Bissau', 'Mali', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Ghana', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa']

## s1-income-timeline
- section 1 | type line | rubric ['1.2'] | script analysis/s1/income.py
- title: Senegal's real income per person, 1960-2025, with key events
- subtitle: Real GDP per person in constant 2015 US dollars, with 11 dated events
- x_label: Year
- y_label: Real GDP per person, constant 2015 US$
- units: constant 2015 US dollars per person
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank News Release No. 81/39 (22 Dec 1980) | https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank OED, The World Bank and Senegal, 1960-87 (1989) | https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Projects API | https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, PA.NUS.FCRF (Official exchange rate, CFA francs per US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/PA.NUS.FCRF?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release No. 04/78 (19 Apr 2004) | https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478 | 2026-11-25 | approved | manifest=yes
- source: IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004) | https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Public Expenditure Review (June 2012, French) | https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, DT.DOD.DECT.GN.ZS (External debt stocks, % of GNI), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/DT.DOD.DECT.GN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2024, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024 | https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Program Information Document P510613 (23 Apr 2025) | https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2025, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm25-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026 | https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Economic Update, June 2024 | https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Real income per person in 2025 was only 37% above its 1960 level. It slid to a low in 1994, the year of the CFA franc devaluation, first got back above the 1960 level in 2010 and has stayed above it only since 2014.
- note: Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD), Senegal, 1960 to 2025. The 1960 level was 1,151 dollars and the 2025 level 1,582. The low point was 935 dollars in 1994, 19% below 1960. Income first passed the 1960 level again in 2010, fell back below it in 2011 and 2013, and has stayed above it since 2014. Event markers: 11 dated events (7 core, 4 optional) from t16_timeline_events.csv, each backed by a quote that the profile data script (scripts/t16_profile_data.py) checked against the saved source file. The table s1-timeline-events lists them with their sources. The 2025 value comes from the WDI release of October 2026 and may be revised.
- series: ['Senegal']
- events: [{"id": "E01", "x": 1960, "date": "1960", "label": "Independence", "description": "Senegal becomes independent from France in 1960, first inside the Mali Federation (20 June) and on its own after the federation breaks up (20 August). It keeps 4 April as its independence day.", "priority": "core", "y": 1151.0, "same_year_index": 0, "phase": "1. Independence and the groundnut economy", "sources": ["BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.)", "World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020)"]}, {"id": "E02", "x": 1980, "date": "18 Dec 1980", "label": "First structural adjustment loan", "description": "After bad harvests and the 1979 oil price rise, the World Bank approves Senegal's first structural adjustment loan and credit. It is the first support of this kind for a West African country.", "priority": "core", "y": 1012.2, "same_year_index": 0, "phase": "2. Crisis and structural adjustment", "sources": ["World Bank News Release No. 81/39 (22 Dec 1980)", "World Bank OED, The World Bank and Senegal, 1960-87 (1989)", "World Bank Projects API"]}, {"id": "E03", "x": 1994, "date": "12 Jan 1994", "label": "CFA franc devalued 50% and WAEMU treaty signed", "description": "On 12 January 1994 the CFA franc is devalued from 50 to 100 per French franc. Two days earlier the WAEMU treaty is signed in Dakar. Reforms to support private business follow.", "priority": "core", "y": 934.7, "same_year_index": 0, "phase": "3. Devaluation, recovery and debt relief", "sources": ["BCEAO, Histoire du franc CFA (web page)", "BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.)", "World Bank IEG, Senegal Country Assistance Evaluation (2006)", "World Bank WDI, PA.NUS.FCRF (Official exchange rate, CFA francs per US$), Senegal"]}, {"id": "E09", "x": 1995, "date": "1 Jan 1995", "label": "Joins the WTO", "description": "Senegal joins the WTO on 1 January 1995. It had been a GATT member since 1963.", "priority": "optional", "y": 960.8, "same_year_index": 0, "phase": "3. Devaluation, recovery and debt relief", "sources": ["WTO, Senegal member information page"]}, {"id": "E10", "x": 1999, "date": "1 Jan 1999", "label": "CFA franc pegged to the euro", "description": "The CFA franc is tied to the euro at a fixed rate of 655.957 per euro.", "priority": "optional", "y": 1033.8, "same_year_index": 0, "phase": "3. Devaluation, recovery and debt relief", "sources": ["BCEAO, Histoire du franc CFA (web page)"]}, {"id": "E04", "x": 2004, "date": "Apr 2004", "label": "HIPC debt relief completed", "description": "Senegal reaches the completion point of the enhanced HIPC debt relief initiative in 2004, after qualifying in June 2000. Multilateral debt relief (MDRI) follows in 2005. External debt falls from 35% of GNI in 2005 to 17% in 2006.", "priority": "core", "y": 1098.2, "same_year_index": 0, "phase": "3. Devaluation, recovery and debt relief", "sources": ["IMF Press Release No. 04/78 (19 Apr 2004)", "World Bank IEG, Senegal Country Assistance Evaluation (2006)", "IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004)", "World Bank, Senegal Public Expenditure Review (June 2012, French)", "World Bank WDI, DT.DOD.DECT.GN.ZS (External debt stocks, % of GNI), Senegal"]}, {"id": "E05", "x": 2014, "date": "2014", "label": "Plan Senegal Emergent and big oil find", "description": "The government adopts the Plan Senegal Emergent (PSE), a development plan aiming at upper-middle-income status by 2035. The same year, exploration finds large oil deposits offshore (about 473 million barrels).", "priority": "core", "y": 1180.8, "same_year_index": 0, "phase": "4. Plan Senegal Emergent", "sources": ["WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017)", "World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020)"]}, {"id": "E11", "x": 2020, "date": "2020", "label": "COVID-19 shock", "description": "Real GDP growth falls to 1.3% in 2020 as the COVID-19 pandemic hits.", "priority": "optional", "y": 1361.8, "same_year_index": 0, "phase": "4. Plan Senegal Emergent", "sources": ["World Bank Macro Poverty Outlook, April 2024, Sub-Saharan Africa volume", "World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal"]}, {"id": "E07", "x": 2024, "date": "11 Jun 2024", "label": "First oil from Sangomar", "description": "Oil production starts on 11 June 2024 at the offshore Sangomar field. Senegal had produced no oil before this.", "priority": "core", "y": 1517.6, "same_year_index": 0, "phase": "5. Oil, gas and a debt reckoning", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026)", "BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024", "WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017)", "World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume"]}, {"id": "E08", "x": 2025, "date": "12 Feb 2025", "label": "Audit reveals hidden debt", "description": "The Court of Auditors publishes its audit of 2019 to 2023 public finances. It puts end-2023 debt at 99.7% of GDP and the 2023 deficit at 12.3% of GDP, far above what had been reported.", "priority": "core", "y": 1582.3, "same_year_index": 0, "phase": "5. Oil, gas and a debt reckoning", "sources": ["World Bank, Program Information Document P510613 (23 Apr 2025)", "World Bank Macro Poverty Outlook, April 2025, Sub-Saharan Africa volume"]}, {"id": "E12", "x": 2025, "date": "2025", "label": "First LNG exports", "description": "The first well of the offshore GTA gas field opens on 31 December 2024 and Senegal ships its first liquefied natural gas in 2025. GTA straddles the sea border with Mauritania.", "priority": "optional", "y": 1582.3, "same_year_index": 1, "phase": "5. Oil, gas and a debt reckoning", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026)", "BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026", "World Bank, Senegal Economic Update, June 2024", "World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020)"]}]
- OTHER reference_lines: [{"axis": "y", "value": 1151.0, "label": "1960 level"}]

## s1-life-expectancy
- section 1 | type line | rubric ['1.3', 'G2'] | script analysis/s1/human.py
- title: Life expectancy at birth, 2000-2024
- x_label: Year
- y_label: Life expectancy at birth, years
- units: years
- rank: {"global": 161, "global_n": 217, "regional": 6, "regional_n": 48, "year": 2024, "index": "Life expectancy at birth"}
- source: World Bank WDI, SP.DYN.LE00.IN (Life expectancy at birth, years) | https://api.worldbank.org/v2/en/indicator/SP.DYN.LE00.IN?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: A Senegalese baby born in 2024 could expect to live 68.9 years, 6.1 years longer than the Sub-Saharan average of 62.8. Senegal ranks 161 of 217 worldwide and 6 of 48 in Sub-Saharan Africa.
- note: Life expectancy at birth in years (WDI SP.DYN.LE00.IN). Sub-Saharan Africa is the World Bank aggregate (SSF). Rank 1 = longest life expectancy, among the 217 economies with a 2024 value, aggregates dropped. Senegal's gap over the region was 6.0 years in 2000 and 6.1 in 2024. UNDP's figure for 2023 is 68.7 years, a different estimate used inside the HDI.
- series: ['Senegal', 'Benin', 'Burkina Faso', "Côte d'Ivoire", 'Guinea-Bissau', 'Mali', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Ghana', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa']

## s1-literacy
- section 1 | type scatter | rubric ['1.3', 'G2'] | script analysis/s1/human.py
- title: Adult literacy rate, 2000-2024
- x_label: Year
- y_label: Adult literacy rate, % of people 15 and older
- units: percent of people aged 15 and older
- rank: {"global": 101, "global_n": 108, "regional": 29, "regional_n": 35, "year": 2023, "index": "Adult literacy rate"}
- source: World Bank WDI, SE.ADT.LITR.ZS (Literacy rate, adult total, % of people ages 15 and above) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Only 50% of Senegalese adults could read and write in 2023, against 68% across Sub-Saharan Africa, a gap of 18 points. Senegal ranks 101 of 108 worldwide and 29 of 35 in Sub-Saharan Africa.
- note: Adult literacy rate, % of people aged 15 and older (WDI SE.ADT.LITR.ZS). Points are survey or census years only. Senegal has 11 values from 2002 to 2023, and they jump between surveys (from 51.8% in 2011 to 43.5% in 2013), so read the trend loosely. Sub-Saharan Africa is the World Bank aggregate (SSF). Ranks compare each economy's latest value from 2019 to 2023 (108 economies worldwide, 35 in Sub-Saharan Africa), 1 = highest literacy. Only 16 of the 108 are high-income economies, because most rich economies report no literacy rate, so the global rank compares mostly developing economies.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa']

## s1-phases-table
- section 1 | type table | rubric ['1.2'] | script analysis/s1/income.py
- title: Five development phases, 1960-2025
- units: percent a year, constant 2015 US dollars and percent
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- takeaway: From 1960 to 1993 population grew faster than the economy, so income per person fell. It has risen in every phase since the 1994 devaluation, fastest in the oil years (4.1% a year, 2024 to 2025) after 2.4% a year under the Plan Senegal Emergent.
- note: Growth rates are compound yearly rates between the last year of the previous phase and the last year of the phase (phase 1 starts from 1960), so the three growth columns fit together: (1 + GDP growth) = (1 + population growth) x (1 + per-person growth). Real GDP is WDI real GDP per person (NY.GDP.PCAP.KD, constant 2015 US$) times population (SP.POP.TOTL). Phase years and names follow research/profile-brief.md, section 6, and each phase opens on the dated events in s1-timeline-events. Phase 5 covers only 2 years of data.
- columns: ['Phase', 'Years', 'The break that opens it', 'Real GDP growth, % a year', 'Population growth, % a year', 'Real GDP per person growth, % a year', 'Real GDP per person at the end (constant 2015 US$)', 'Change in real GDP per person over the phase, %']
  - row: ['1. Independence and the groundnut economy', '1960 to 1979', 'Independence', 2.1, 2.9, -0.7, 998.0, -13.3]
  - row: ['2. Crisis and structural adjustment', '1980 to 1993', 'First structural adjustment loan', 2.5, 2.8, -0.3, 961.0, -3.7]
  - row: ['3. Devaluation, recovery and debt relief', '1994 to 2013', 'CFA franc devalued 50% and WAEMU treaty signed', 3.4, 2.5, 0.9, 1147.0, 19.5]
  - row: ['4. Plan Senegal Emergent', '2014 to 2023', 'Plan Senegal Emergent and big oil find', 5.3, 2.8, 2.4, 1459.0, 27.2]
  - row: ['5. Oil, gas and a debt reckoning', '2024 to 2025', 'First oil from Sangomar, audit reveals hidden debt', 6.6, 2.3, 4.1, 1582.0, 8.5]

## s1-timeline-events
- section 1 | type table | rubric ['1.2'] | script analysis/s1/income.py
- title: 11 dates that shaped Senegal's economy, 1960-2025
- units: constant 2015 US dollars per person and percent
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank News Release No. 81/39 (22 Dec 1980) | https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank OED, The World Bank and Senegal, 1960-87 (1989) | https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Projects API | https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07 | approved | manifest=yes
- source: World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, PA.NUS.FCRF (Official exchange rate, CFA francs per US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/PA.NUS.FCRF?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release No. 04/78 (19 Apr 2004) | https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478 | 2026-11-25 | approved | manifest=yes
- source: IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004) | https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Public Expenditure Review (June 2012, French) | https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, DT.DOD.DECT.GN.ZS (External debt stocks, % of GNI), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/DT.DOD.DECT.GN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2024, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024 | https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Program Information Document P510613 (23 Apr 2025) | https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2025, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm25-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026 | https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank, Senegal Economic Update, June 2024 | https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Income per person bottomed out in 1994, the year of the CFA franc devaluation, at 935 dollars, 19% below 1960. It climbed back above the 1960 level for good in 2014, 10 years before first oil, so the recovery did not come from oil.
- note: 11 dated events from t16_timeline_events.csv, the timeline file of our profile research (research/profile-brief.md). Each one is backed by quotes that the profile data script (scripts/t16_profile_data.py) checked against the saved source file. Real GDP per person is WDI NY.GDP.PCAP.KD in constant 2015 US dollars for the event's year. 'vs 1960' = income that year divided by the 1960 level, minus one. Phases follow research/profile-brief.md, section 6. Full source titles, links and download dates are listed under the chart.
- columns: ['Date', 'Event', 'What happened', 'Phase', 'Real GDP per person that year (constant 2015 US$)', 'Real GDP per person vs 1960, %', 'Sources']
  - row: ['1960', 'Independence', 'Senegal becomes independent from France in 1960, first inside the Mali Federation (20 June) and on its own after the federation breaks up (20 August). It keeps 4 April as its independence day.', '1. Independence and the groundnut economy', 1151.0, 0.0, 'BCEAO chronology, World Bank Country Partnership Framework']
  - row: ['18 Dec 1980', 'First structural adjustment loan', "After bad harvests and the 1979 oil price rise, the World Bank approves Senegal's first structural adjustment loan and credit. It is the first support of this kind for a West African country.", '2. Crisis and structural adjustment', 1012.0, -12.1, 'World Bank news release, World Bank OED evaluation, World Bank projects database']
  - row: ['12 Jan 1994', 'CFA franc devalued 50% and WAEMU treaty signed', 'On 12 January 1994 the CFA franc is devalued from 50 to 100 per French franc. Two days earlier the WAEMU treaty is signed in Dakar. Reforms to support private business follow.', '3. Devaluation, recovery and debt relief', 935.0, -18.8, 'BCEAO history of the CFA franc, BCEAO chronology, World Bank IEG evaluation, World Bank WDI']
  - row: ['1 Jan 1995', 'Joins the WTO', 'Senegal joins the WTO on 1 January 1995. It had been a GATT member since 1963.', '3. Devaluation, recovery and debt relief', 961.0, -16.5, 'WTO member page']
  - row: ['1 Jan 1999', 'CFA franc pegged to the euro', 'The CFA franc is tied to the euro at a fixed rate of 655.957 per euro.', '3. Devaluation, recovery and debt relief', 1034.0, -10.2, 'BCEAO history of the CFA franc']
  - row: ['Apr 2004', 'HIPC debt relief completed', 'Senegal reaches the completion point of the enhanced HIPC debt relief initiative in 2004, after qualifying in June 2000. Multilateral debt relief (MDRI) follows in 2005. External debt falls from 35% of GNI in 2005 to 17% in 2006.', '3. Devaluation, recovery and debt relief', 1098.0, -4.6, 'IMF press release, World Bank IEG evaluation, IMF and IDA HIPC completion point document, World Bank public expenditure review, World Bank WDI']
  - row: ['2014', 'Plan Senegal Emergent and big oil find', 'The government adopts the Plan Senegal Emergent (PSE), a development plan aiming at upper-middle-income status by 2035. The same year, exploration finds large oil deposits offshore (about 473 million barrels).', '4. Plan Senegal Emergent', 1181.0, 2.6, 'WTO Trade Policy Review, World Bank Country Partnership Framework']
  - row: ['2020', 'COVID-19 shock', 'Real GDP growth falls to 1.3% in 2020 as the COVID-19 pandemic hits.', '4. Plan Senegal Emergent', 1362.0, 18.3, 'World Bank Macro Poverty Outlook, World Bank WDI']
  - row: ['11 Jun 2024', 'First oil from Sangomar', 'Oil production starts on 11 June 2024 at the offshore Sangomar field. Senegal had produced no oil before this.', '5. Oil, gas and a debt reckoning', 1518.0, 31.9, 'BCEAO balance of payments report, BCEAO monetary policy report, WTO Trade Policy Review, World Bank Macro Poverty Outlook']
  - row: ['12 Feb 2025', 'Audit reveals hidden debt', 'The Court of Auditors publishes its audit of 2019 to 2023 public finances. It puts end-2023 debt at 99.7% of GDP and the 2023 deficit at 12.3% of GDP, far above what had been reported.', '5. Oil, gas and a debt reckoning', 1582.0, 37.5, 'World Bank program information document, World Bank Macro Poverty Outlook']
  - row: ['2025', 'First LNG exports', 'The first well of the offshore GTA gas field opens on 31 December 2024 and Senegal ships its first liquefied natural gas in 2025. GTA straddles the sea border with Mauritania.', '5. Oil, gas and a debt reckoning', 1582.0, 37.5, 'BCEAO balance of payments report, BCEAO monetary policy report, World Bank Senegal Economic Update, World Bank Country Partnership Framework']

## s2-bready-pillars
- section 2 | type bar | rubric ['2.3', '2.7', 'G2'] | script analysis/s2/business.py
- title: B-READY 2025: the three pillars of the business environment
- x_label: B-READY pillar
- y_label: Pillar score, 0 to 100 (100 = best)
- units: B-READY score, 0 to 100
- source: World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Pillar 1: Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Pillar 2: Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Pillar 3: Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal scores 67.4 on Regulatory Framework, 44.0 on Public Services and 56.7 on Operational Efficiency, above the Sub-Saharan average on all three. In Sub-Saharan Africa it ranks 5 of 27 on Regulatory Framework but 10 of 27 on Public Services, the pillar where it falls furthest below the average of all 100 economies.
- note: B-READY 2025 scores 100 economies on three pillars: the rules firms must follow (Regulatory Framework), the services and institutions the government provides to support them (Public Services), and how easily firms comply and use those services in practice (Operational Efficiency). The World Bank publishes no overall B-READY score or rank, so we rank each pillar on its own and do not average them. B-READY covers 27 of the 48 Sub-Saharan economies, so the Sub-Saharan average is the unweighted mean of those 27, our calculation. Use the country menu to add other WAEMU or ECOWAS members that B-READY covers.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Togo', 'Cabo Verde', 'The Gambia', 'Sierra Leone', 'Sub-Saharan Africa, average of the 27 economies covered']

## s2-bready-topics
- section 2 | type table | rubric ['2.3', '2.7', 'G2'] | script analysis/s2/business.py
- title: B-READY 2025: Senegal's scores and ranks on every pillar and topic
- units: B-READY score 0 to 100 (100 = best), ranks with 1 = best
- rank: {"global": 59, "global_n": 100, "regional": 7, "regional_n": 27, "year": 2025, "index": "B-READY International Trade"}
- source: World Bank B-READY 2025 via WDI, IC.BRE.IT.OS (International Trade: Overall Score) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.OS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.IT.P1 (International Trade Pillar 1: Quality of Regulations for International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P1?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.IT.P2 (International Trade Pillar 2: Quality of Public Services for the Facilitation of International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P2?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.IT.P3 (International Trade Pillar 3: Efficiency of Importing Goods, Exporting Goods, and Engaging in Digital Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P3?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Pillar 1: Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Pillar 2: Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Pillar 3: Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Of the ten topics, Senegal ranks best in Sub-Saharan Africa on Labor (4 of 27) and worst on Business Entry (14 of 27). On International Trade it ranks 59 of 100 worldwide and 7 of 27 in the region.
- note: Ranks are ours, computed from each score among the 100 economies B-READY 2025 covers (global) and the 27 Sub-Saharan economies among them (regional), 1 = best, ties share the better rank. The World Bank gives no overall score or rank. The ten topics follow a firm from entry to insolvency. International Trade is the topic closest to this course, so its three pillars are shown too. Averages are unweighted means, our calculation. B-READY is new, so there is no trend yet.
- columns: ['B-READY measure', 'Senegal score', 'Sub-Saharan average (27 economies)', 'Average of all 100 economies', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', "Côte d'Ivoire score", 'Ghana score', 'Mali score']
  - row: ['Pillar 1: Regulatory Framework', '67.4', '60.4', '66.3', '48 of 100', '5 of 27', '68.5', '68.9', '66.0']
  - row: ['Pillar 2: Public Services', '44.0', '38.9', '53.8', '70 of 100', '10 of 27', '46.9', '50.0', '35.4']
  - row: ['Pillar 3: Operational Efficiency', '56.7', '51.7', '59.9', '61 of 100', '7 of 27', '47.9', '51.7', '47.5']
  - row: ['Topic: Business Entry', '58.6', '60.9', '71.8', '77 of 100', '14 of 27', '69.7', '69.2', '41.5']
  - row: ['Topic: Business Location', '49.1', '48.7', '59.6', '74 of 100', '11 of 27', '45.2', '58.7', '48.6']
  - row: ['Topic: Utility Services', '64.3', '56.6', '70.5', '67 of 100', '8 of 27', '65.7', '65.2', '62.4']
  - row: ['Topic: Labor', '70.9', '61.5', '65.2', '22 of 100', '4 of 27', '70.8', '71.5', '57.0']
  - row: ['Topic: Financial Services', '65.8', '58.5', '69.0', '69 of 100', '9 of 27', '56.2', '72.0', '60.1']
  - row: ['Topic: International Trade', '55.3', '47.2', '59.0', '59 of 100', '7 of 27', '41.0', '53.5', '54.0']
  - row: ['Topic: Taxation', '54.2', '48.3', '54.0', '54 of 100', '9 of 27', '52.0', '50.4', '54.1']
  - row: ['Topic: Dispute Resolution', '45.6', '43.3', '52.6', '66 of 100', '8 of 27', '50.4', '47.9', '37.3']
  - row: ['Topic: Market Competition', '43.9', '38.7', '50.0', '64 of 100', '7 of 27', '43.2', '34.3', '39.1']
  - row: ['Topic: Business Insolvency', '52.9', '39.8', '48.2', '42 of 100', '6 of 27', '50.2', '45.9', '42.3']
  - row: ['International Trade, pillar 1: regulations', '50.2', '50.3', '63.4', '79 of 100', '14 of 27', '48.7', '56.2', '67.8']
  - row: ['International Trade, pillar 2: public services', '56.7', '42.7', '54.0', '45 of 100', '5 of 27', '50.4', '64.7', '38.0']
  - row: ['International Trade, pillar 3: efficiency of importing and exporting', '59.0', '48.5', '59.6', '55 of 100', '9 of 27', '23.8', '39.5', '56.4']

## s2-cpi-ranks
- section 2 | type table | rubric ['2.5', '2.7', 'G2'] | script analysis/s2/governance.py
- title: Senegal's Corruption Perceptions Index score and ranks, 2012-2025
- units: CPI score 0 to 100, ranks with 1 = least corrupt
- rank: {"global": 65, "global_n": 182, "regional": 6, "regional_n": 48, "year": 2025, "index": "CPI"}
- source: Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's global rank went from 94 of 176 in 2012 to 65 of 182 in 2025, and its Sub-Saharan rank from 16 of 47 to 6 of 48. Its best regional rank was 6 of 48 in 2025.
- note: Ranks are computed from the score, 1 = least corrupt, ties share the better rank, and equal TI's published ranks. N = countries scored that year. Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. Overlapping confidence intervals mean two scores are not clearly different. The Sub-Saharan average is an unweighted mean, our calculation.
- columns: ['Year', 'Senegal score', '90% confidence interval', 'Sub-Saharan average score', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', 'Number of sources']
  - row: ['2012', '36', '33 to 39', '33', '94 of 176', '16 of 47', '9']
  - row: ['2013', '41', '39 to 43', '32', '77 of 177', '11 of 48', '9']
  - row: ['2014', '43', '39 to 47', '33', '69 of 175', '10 of 47', '8']
  - row: ['2015', '44', '40 to 48', '32', '61 of 168', '8 of 46', '8']
  - row: ['2016', '45', '40 to 49', '31', '64 of 176', '7 of 45', '8']
  - row: ['2017', '45', '41 to 49', '32', '66 of 180', '8 of 48', '9']
  - row: ['2018', '45', '41 to 49', '32', '67 of 180', '8 of 48', '9']
  - row: ['2019', '45', '42 to 48', '32', '66 of 180', '8 of 48', '9']
  - row: ['2020', '45', '43 to 47', '32', '67 of 180', '8 of 48', '9']
  - row: ['2021', '43', '41 to 45', '33', '73 of 180', '9 of 48', '9']
  - row: ['2022', '43', '41 to 45', '32', '72 of 180', '8 of 48', '9']
  - row: ['2023', '43', '41 to 45', '33', '70 of 180', '8 of 48', '9']
  - row: ['2024', '45', '43 to 47', '33', '69 of 180', '7 of 48', '9']
  - row: ['2025', '46', '44 to 48', '32', '65 of 182', '6 of 48', '9']

## s2-cpi-trend
- section 2 | type line | rubric ['2.5', '2.7', 'G2'] | script analysis/s2/governance.py
- title: Corruption Perceptions Index score, 2012-2025
- x_label: Year
- y_label: CPI score, 0 (highly corrupt) to 100 (very clean)
- units: CPI score, 0 to 100
- rank: {"global": 65, "global_n": 182, "regional": 6, "regional_n": 48, "year": 2025, "index": "CPI"}
- source: Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07 | approved | manifest=yes
- source: Transparency International, The ABCs of the CPI: How the Corruption Perceptions Index is calculated (11 Feb 2025) | https://www.transparency.org/en/news/how-cpi-scores-are-calculated | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's CPI score rose from 36 in 2012 to 46 in 2025, above the Sub-Saharan average of 32. In 2025 it ranks 65 of 182 worldwide and 6 of 48 in Sub-Saharan Africa.
- note: Transparency International scores perceived public-sector corruption from expert and business surveys. Scores are comparable only from 2012 on, so earlier editions are left out. TI warns that ranks move when the number of countries changes (168 to 182 over these years), so the score leads. Senegal's 2025 score has a 90% confidence interval of 44.1 to 47.9. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies scored each year, our calculation. Ranks are ours from the score, 1 = least corrupt, and match TI's published ranks (0 differences). CC BY-ND 4.0.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa, unweighted average']

## s2-doing-business
- section 2 | type table | rubric ['2.3', '2.7'] | script analysis/s2/business.py
- title: Old context: Doing Business 2020 ranks and scores (data year 2019)
- units: score 0 to 100 (100 = best), ranks with 1 = most business-friendly rules
- rank: {"global": 123, "global_n": 190, "regional": 16, "regional_n": 48, "year": 2019, "index": "Doing Business 2020 (discontinued)"}
- source: World Bank Doing Business (legacy), IC.BUS.EASE.XQ (ease of doing business rank) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.XQ?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), IC.BUS.EASE.DFRN.XQ.DB1719 (ease of doing business score) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.DFRN.XQ.DB1719?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), TRD.ACRS.BRDR.RK.DB19 (trading across borders rank) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.RK.DB19?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), TRD.ACRS.BRDR.DB1619.DFRN (trading across borders score) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.DB1619.DFRN?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank statement (16 Sep 2021), World Bank Group to Discontinue Doing Business Report | https://www.worldbank.org/en/news/statement/2021/09/16/world-bank-group-to-discontinue-doing-business-report | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: In Doing Business 2020, the last edition before the World Bank dropped the report, Senegal ranked 123 of 190 worldwide and 16 of 48 in Sub-Saharan Africa. On trading across borders it ranked 142 of 190 worldwide and 22 of 48 in the region.
- note: Doing Business 2020 was the last edition. The World Bank discontinued the report on 16 September 2021, "after data irregularities on Doing Business 2018 and 2020 were reported internally in June 2020" (World Bank statement). It is shown only as old context, and B-READY 2025 is the current measure. Global ranks are the official ranks of the 190 economies ranked, 1 = most business-friendly rules. Liechtenstein has a score but no rank, so it is left out. Sub-Saharan ranks order the official ranks of the 48 Sub-Saharan economies, our calculation. Re-ranking the scores of the ranked economies gives the official ranks (0 differences for the overall rank, 0 for trading across borders). The Sub-Saharan average is an unweighted mean, our calculation.
- columns: ['Economy', 'Ease of doing business score', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', 'Trading across borders score', 'Trading across borders, global rank (of N)', 'Trading across borders, Sub-Saharan rank (of N)']
  - row: ['Senegal', '59.3', '123 of 190', '16 of 48', '60.9', '142 of 190', '22 of 48']
  - row: ["Côte d'Ivoire", '60.7', '110 of 190', '11 of 48', '52.4', '163 of 190', '30 of 48']
  - row: ['Ghana', '60.0', '118 of 190', '13 of 48', '54.8', '158 of 190', '28 of 48']
  - row: ['Mali', '52.9', '148 of 190', '23 of 48', '73.3', '95 of 190', '7 of 48']
  - row: ['Mauritius (best in Sub-Saharan Africa)', '81.5', '13 of 190', '1 of 48', '81.0', '73 of 190', '4 of 48']
  - row: ['Sub-Saharan average (48 economies)', '51.8', 'not ranked', 'not ranked', '53.6', 'not ranked', 'not ranked']

## s2-gdp-levels
- section 2 | type line | rubric ['2.1'] | script analysis/s2/macro.py
- title: Senegal's GDP in current US dollars and at purchasing power parity, 2005-2025
- x_label: Year
- y_label: GDP, billions (current US$ or current international $)
- units: billions of current US dollars (market exchange rates) or current international dollars (PPP)
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.PP.CD (GDP, PPP, current international $) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.PP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US$, used for the note only) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's GDP reached 37.0 billion US dollars in 2025, 3.4 times its 2005 level in current dollars. At purchasing power parity it was 103.4 billion international dollars, 2.8 times the dollar figure, because prices in Senegal are lower than in the United States.
- note: Current US$ converts GDP at market exchange rates. PPP converts it at purchasing power parity, which prices the same goods the same way in every country, in current international dollars. The PPP figure divided by the dollar figure is about 1 over Senegal's price level relative to the United States. The CFA franc is pegged to the euro, so the dollar series also moves with the euro-dollar rate. In 2009, 2010, 2012 and 2015, dollar GDP fell while real GDP grew, and in each of those years the CFA franc lost value against the dollar (WDI official exchange rate). Both are current-price series, so their growth includes inflation. GDP also misses much informal and subsistence activity.
- series: ['GDP, current US$', 'GDP, PPP (current international $)']

## s2-gdp-peers
- section 2 | type line | rubric ['2.1'] | script analysis/s2/macro.py
- title: GDP in current US dollars, Senegal and peers, 2005-2025
- x_label: Year
- y_label: GDP, billions of current US$
- units: billions of current US dollars
- rank: {"global": 109, "global_n": 200, "regional": 14, "regional_n": 46, "year": 2024, "index": "GDP, current US$"}
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2025 Senegal's economy was 37.0 billion dollars, 37% the size of Côte d'Ivoire's, 32% the size of Ghana's and 1.2 times Mali's. By size it ranks 109 of 200 worldwide and 14 of 46 in Sub-Saharan Africa (2024, 1 = largest).
- note: GDP at market exchange rates. The Sub-Saharan Africa total is not drawn because a regional sum is not comparable with one economy. Size ranks (1 = largest) use 2024, the latest year with near-complete coverage (200 economies, against 186 in 2025). World Bank aggregates are excluded from ranks. Use the country menu to add other WAEMU or ECOWAS members.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone']

## s2-gdp-per-capita-ppp
- section 2 | type line | rubric ['2.1', '2.7'] | script analysis/s2/macro.py
- title: GDP per person at purchasing power parity, 2005-2025
- x_label: Year
- y_label: GDP per capita, PPP, current international $
- units: current international dollars per person (PPP)
- rank: {"global": 160, "global_n": 195, "regional": 20, "regional_n": 46, "year": 2024, "index": "GDP per capita, PPP"}
- source: World Bank WDI, NY.GDP.PCAP.PP.CD (GDP per capita, PPP, current international $) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.PP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: At purchasing power parity Senegal's GDP per person was 5,463 international dollars in 2025, 94% of the Sub-Saharan average and above Mali but below Côte d'Ivoire and Ghana. It ranks 160 of 195 worldwide and 20 of 46 in Sub-Saharan Africa (2024, 1 = richest).
- note: PPP values output at the same prices in every country, so it is the better measure for comparing living standards. It is in current international dollars, so the rise over time includes inflation. Sub-Saharan Africa is the World Bank aggregate. Ranks (1 = richest) use 2024, the latest year with near-complete coverage (195 economies, against 185 in 2025, and 9 of the 10 economies without a 2025 figure are richer than Senegal, so ranking on 2025 would flatter it). World Bank aggregates are excluded.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa']

## s2-gdp-per-capita-usd
- section 2 | type line | rubric ['2.1', '2.7'] | script analysis/s2/macro.py
- title: GDP per person in current US dollars, 2005-2025
- x_label: Year
- y_label: GDP per capita, current US$
- units: current US dollars per person
- rank: {"global": 168, "global_n": 200, "regional": 20, "regional_n": 46, "year": 2024, "index": "GDP per capita, current US$"}
- source: World Bank WDI, NY.GDP.PCAP.CD (GDP per capita, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's GDP per person was 1,955 US dollars in 2025, above the Sub-Saharan average of 1,673 dollars, as it has been every year since 2023, though it is below the average at purchasing power parity. It ranks 168 of 200 worldwide and 20 of 46 in Sub-Saharan Africa (2024, 1 = richest).
- note: GDP divided by midyear population, at market exchange rates. Sub-Saharan Africa is the World Bank aggregate. Ranks (1 = richest) use 2024, the latest year with near-complete coverage, and exclude World Bank aggregates. Dollar values move with exchange rates, so a falling line can mean a weaker currency rather than lower output. The World Bank classes Senegal as lower middle income.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa']

## s2-gini
- section 2 | type line | rubric ['2.2', '2.7'] | script analysis/s2/poverty.py
- title: Inequality: Gini index, survey years
- x_label: Survey year
- y_label: Gini index, 0 (equal) to 100 (unequal)
- units: Gini index (0 = perfect equality, 100 = perfect inequality)
- rank: {"global": 90, "global_n": 151, "regional": 14, "regional_n": 44, "year": 2021, "index": "Gini index"}
- source: World Bank WDI, SI.POV.GINI (Gini index) | https://api.worldbank.org/v2/en/indicator/SI.POV.GINI?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07 | approved | manifest=yes
- source: World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's Gini index was 36.2 in 2021, below the Sub-Saharan median of 38.4. It ranks 90 of 151 worldwide and 14 of 44 in Sub-Saharan Africa (1 = most equal, latest survey from 2015 on).
- note: Gini index of household consumption per person from the same surveys as the poverty figures. 0 means everyone has the same, 100 means one person has everything. The World Bank publishes no regional Gini, so the regional comparison is the median of the 44 Sub-Saharan economies with a survey from 2015 on. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Ranks (1 = most equal) use each economy's latest survey from 2015 on. They mix consumption surveys, used here, with the income surveys of many richer economies, which are not directly comparable.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali']

## s2-index-ranks
- section 2 | type table | rubric ['2.7', 'G2', '2.3', '2.4', '2.5', '2.6'] | script analysis/s2/summary.py
- title: Senegal on every governance, business and logistics index: global and Sub-Saharan Africa ranks
- units: each index on its own scale, ranks with 1 = best
- source: World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07 | approved | manifest=yes
- source: Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank B-READY 2025 via WDI, IC.BRE.IT.OS (International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.OS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), IC.BUS.EASE.XQ (ease of doing business rank) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.XQ?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), IC.BUS.EASE.DFRN.XQ.DB1719 (ease of doing business score) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.DFRN.XQ.DB1719?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), TRD.ACRS.BRDR.RK.DB19 (trading across borders rank) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.RK.DB19?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Doing Business (legacy), TRD.ACRS.BRDR.DB1619.DFRN (trading across borders score) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.DB1619.DFRN?source=1&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank statement (16 Sep 2021), World Bank Group to Discontinue Doing Business Report | https://www.worldbank.org/en/news/statement/2021/09/16/world-bank-group-to-discontinue-doing-business-report | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal is in the top quarter of Sub-Saharan Africa (rank / N of 0.25 or less) on 7 of 12 current index measures, including 6 of 7 governance measures, but in the lower half on the Logistics Performance Index (28 of 39, 2018). For trade and investment, institutions are a regional strength and moving goods is the weak link.
- note: Ranks: 1 = best, ties share the better rank, N = economies the index covers that year. Sub-Saharan Africa = World Bank Sub-Saharan economies the index covers. WGI and CPI cover all of them, the LPI and B-READY only some, so their N is smaller. Place in the region splits each regional ranking into quarters by rank / N, the rank divided by the number of economies ranked: top quarter at 0.25 or less, upper half above 0.25 up to 0.5, lower half above 0.5 up to 0.75, and bottom quarter above 0.75. All ranks are our calculation from the scores, except Doing Business, which uses the official global rank. B-READY has no overall rank, so its three pillars and its International Trade topic are shown. Doing Business is old context and is left out of the counts in the takeaway. Detail: s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks, s2-bready-topics, s2-doing-business.
- columns: ['Index', 'Year', 'Senegal', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', 'Place in Sub-Saharan Africa', 'What it means for trade and investment']
  - row: ['WGI Voice and Accountability', '2025', '60.7 of 100', '95 of 208', '9 of 48', 'in the top quarter', 'Accountable government makes policy more predictable, which long-term investors value.']
  - row: ['WGI Political Stability', '2025', '62.7 of 100', '137 of 215', '16 of 48', 'in the upper half', 'Political risk raises the return investors demand on long-lived projects such as oil, gas and ports.']
  - row: ['WGI Government Effectiveness', '2025', '57.5 of 100', '89 of 213', '6 of 48', 'in the top quarter', 'Effective public services, such as customs and permits, cut the fixed cost of exporting and of opening a foreign-owned plant.']
  - row: ['WGI Regulatory Quality', '2025', '51.0 of 100', '124 of 213', '10 of 48', 'in the top quarter', 'Rules that let private firms enter and compete make it easier for foreign investors and exporters to operate.']
  - row: ['WGI Rule of Law', '2025', '55.5 of 100', '119 of 215', '10 of 48', 'in the top quarter', 'Contract enforcement matters most for goods made with relationship-specific inputs, so it shapes which industries can export (Nunn 2007, used in Problem Set 1).']
  - row: ['WGI Control of Corruption', '2025', '51.1 of 100', '88 of 215', '6 of 48', 'in the top quarter', 'Corruption works like a hidden tax on importers, exporters and investors, for example at customs.']
  - row: ['Corruption Perceptions Index', '2025', '46 of 100', '65 of 182', '6 of 48', 'in the top quarter', 'Lower perceived corruption lowers the hidden cost of clearing goods and getting permits, and the risk investors price in.']
  - row: ['Logistics Performance Index (not in the 2023 edition)', '2018', '2.25 of 5', '141 of 160', '28 of 39', 'in the lower half', 'Poor logistics is a trade barrier beyond distance. Slow, unpredictable shipping raises the cost of every export and import, most of all for time-sensitive goods.']
  - row: ['B-READY Regulatory Framework (pillar)', '2025', '67.4 of 100', '48 of 100', '5 of 27', 'in the top quarter', 'Clear rules for entry, trade, tax and disputes lower the legal risk for new and foreign firms.']
  - row: ['B-READY Public Services (pillar)', '2025', '44.0 of 100', '70 of 100', '10 of 27', 'in the upper half', "Public services such as digital customs and one-stop shops are what turn rules into practice. It is Senegal's weakest pillar, so firms face more friction than its rules suggest."]
  - row: ['B-READY Operational Efficiency (pillar)', '2025', '56.7 of 100', '61 of 100', '7 of 27', 'in the upper half', 'The time and cost firms actually face is what investors compare across locations.']
  - row: ['B-READY International Trade (topic)', '2025', '55.3 of 100', '59 of 100', '7 of 27', 'in the upper half', 'Measures trade directly: the rules, the border services and the time and cost of moving goods in and out.']
  - row: ['Doing Business 2020, ease of doing business (discontinued)', '2019', '59.3 of 100', '123 of 190', '16 of 48', 'in the upper half', 'Old context only. The World Bank discontinued the report after data irregularities, so do not compare it with B-READY.']
  - row: ['Doing Business 2020, trading across borders (discontinued)', '2019', '60.9 of 100', '142 of 190', '22 of 48', 'in the upper half', 'Old context only. It measured the time and cost of exporting and importing a standard shipment.']

## s2-lpi-components
- section 2 | type bar | rubric ['2.6', '2.7', 'G2'] | script analysis/s2/lpi.py
- title: Logistics Performance Index 2018: overall score and its six components
- x_label: LPI component
- y_label: LPI score, 1 (low) to 5 (high)
- units: LPI score, 1 to 5
- rank: {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.CUST.XQ (Customs score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.CUST.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.INFR.XQ (Infrastructure score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.INFR.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.ITRN.XQ (International shipments score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.ITRN.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.LOGS.XQ (Logistics competence score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.LOGS.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.TRAC.XQ (Tracking and tracing score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TRAC.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.TIME.XQ (Timeliness score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TIME.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.RK.LB (overall rank, lower bound) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK.LB?downloadformat=csv&source=66 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.RK.UB (overall rank, upper bound) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK.UB?downloadformat=csv&source=66 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2018 Senegal's LPI score was 2.25 out of 5, below the Sub-Saharan average of 2.45, ranking 141 of 160 worldwide and 28 of 39 in Sub-Saharan Africa. Its weakest components were tracking and tracing (150 of 160) and logistics competence (149 of 160).
- note: The LPI rates how well a country moves goods across its borders, from 1 (low) to 5 (high), based on a survey of logistics professionals. Customs: efficiency of the clearance process. Infrastructure: quality of trade- and transport-related infrastructure. International shipments: ease of arranging competitively priced international shipments. Logistics competence: competence and quality of logistics services. Tracking and tracing: ability to track and trace consignments. Timeliness: frequency with which shipments reach consignee within scheduled or expected time. 2018 is Senegal's latest edition, because Senegal is not covered by LPI 2023. The Sub-Saharan average is the unweighted mean of the 39 Sub-Saharan economies scored in 2018, our calculation. Ranks use 1 = best logistics. The LPI publishes a range for each rank: Senegal's 2018 rank lies between 115 and 159 of 160, so even the best case is in the lower half. Use the country menu to add other WAEMU or ECOWAS members.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa, average of 39 economies']

## s2-lpi-ranks
- section 2 | type table | rubric ['2.6', '2.7', 'G2'] | script analysis/s2/lpi.py
- title: Senegal's Logistics Performance Index ranks, 2018
- units: LPI score 1 to 5, ranks with 1 = best logistics
- rank: {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.CUST.XQ (Customs score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.CUST.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.INFR.XQ (Infrastructure score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.INFR.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.ITRN.XQ (International shipments score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.ITRN.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.LOGS.XQ (Logistics competence score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.LOGS.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.TRAC.XQ (Tracking and tracing score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TRAC.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.TIME.XQ (Timeliness score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TIME.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.RK (overall rank, used to check our ranks) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK?downloadformat=csv&source=66 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2018 Senegal was below the Sub-Saharan average on 5 of 6 LPI components and in the bottom quarter of the region on 3: tracking and tracing (33 of 39), logistics competence (32 of 39) and timeliness (31 of 39). Its best component was infrastructure (18 of 39 in the region, 118 of 160 worldwide).
- note: Ranks are computed from the score, 1 = best, ties share the better rank. N = economies scored in 2018, World Bank aggregates excluded. Our ranks equal the official LPI ranks in 2018 except for 4 economies with exactly tied component scores, which the official ranks split and ours do not. Senegal is not among them, so its ranks are the official ones. Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. The average is an unweighted mean, our calculation. Senegal is not covered by LPI 2023, so 2018 is its latest edition.
- columns: ['Measure', 'Senegal score', 'Sub-Saharan average score', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', "Côte d'Ivoire, Sub-Saharan rank (of N)", 'Ghana, Sub-Saharan rank (of N)', 'Mali, Sub-Saharan rank (of N)']
  - row: ['Overall LPI', '2.25', '2.45', '141 of 160', '28 of 39', '2 of 39', '13 of 39', '10 of 39']
  - row: ['Customs', '2.17', '2.27', '130 of 160', '23 of 39', '2 of 39', '11 of 39', '24 of 39']
  - row: ['Infrastructure', '2.22', '2.20', '118 of 160', '18 of 39', '2 of 39', '9 of 39', '14 of 39']
  - row: ['International shipments', '2.36', '2.52', '128 of 160', '25 of 39', '3 of 39', '18 of 39', '12 of 39']
  - row: ['Logistics competence', '2.11', '2.39', '149 of 160', '32 of 39', '1 of 39', '10 of 39', '17 of 39']
  - row: ['Tracking and tracing', '2.11', '2.50', '150 of 160', '33 of 39', '2 of 39', '16 of 39', '3 of 39']
  - row: ['Timeliness', '2.52', '2.77', '145 of 160', '31 of 39', '5 of 39', '16 of 39', '18 of 39']

## s2-lpi-trend
- section 2 | type line | rubric ['2.6', '2.7'] | script analysis/s2/lpi.py
- title: Logistics Performance Index overall score, 2007-2023 editions
- x_label: LPI edition (year)
- y_label: LPI overall score, 1 (low) to 5 (high)
- units: LPI score, 1 to 5
- rank: {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's LPI score peaked at 2.86 in 2010 (58 of 155 worldwide) and fell to 2.25 in 2018 (141 of 160), its lowest score in 6 editions. It is not in LPI 2023, so 2018 is its latest score.
- note: The LPI is published in survey editions, not every year. Senegal's global rank by edition (1 = best): 101 of 150 (2007), 58 of 155 (2010), 110 of 155 (2012), 101 of 160 (2014), 132 of 160 (2016), 141 of 160 (2018). Its Sub-Saharan rank: 16 of 39 (2007), 2 of 36 (2010), 17 of 38 (2012), 11 of 42 (2014), 26 of 40 (2016), 28 of 39 (2018). Senegal, Côte d'Ivoire and other economies are not covered by LPI 2023 (139 economies, 26 of them Sub-Saharan), so their lines stop in 2018. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies scored in each edition, and that group changes from edition to edition, our calculation. LPI 2023 scores are published to one decimal, so many economies tie. Survey respondents change between editions, so read small moves with care.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa, unweighted average']

## s2-macro-ranks
- section 2 | type table | rubric ['2.1', '2.7', 'G2'] | script analysis/s2/macro.py
- title: Senegal's size, income and growth: global and Sub-Saharan Africa ranks
- units: as stated in each row, ranks with 1 = best as stated
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.PP.CD (GDP, PPP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.PP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.PCAP.CD (GDP per capita, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.PCAP.PP.CD (GDP per capita, PPP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.PP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD (GDP, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal ranks 20 of 46 in Sub-Saharan Africa on GDP per person at PPP (in the upper half of the region) and 17 of 46 on average real growth from 2005 to 2025 (in the upper half). Worldwide it ranks 160 of 195 on income per person.
- note: N = economies with a value, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Levels are ranked in the latest year with near-complete coverage, because many economies have no 2025 figure yet. Average growth is compound growth of constant 2015 US$ GDP. Ties share the better rank.
- columns: ['Measure', 'Year', 'Senegal', 'Sub-Saharan Africa (World Bank aggregate)', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', 'Rank 1 means']
  - row: ['GDP, billions of current US$', '2024', '32.2', '1,989.9', '109 of 200', '14 of 46', 'largest']
  - row: ['GDP, PPP, billions of current international $', '2024', '94.3', '7,127.9', '102 of 195', '14 of 46', 'largest']
  - row: ['GDP per capita, current US$', '2024', '1,739', '1,543', '168 of 200', '20 of 46', 'richest']
  - row: ['GDP per capita, PPP, current international $', '2024', '5,097', '5,526', '160 of 195', '20 of 46', 'richest']
  - row: ['Real GDP growth, average % a year', '2005-2025', '4.4', '3.5', '45 of 183', '17 of 46', 'fastest']
  - row: ['Real GDP per capita growth, average % a year', '2005-2025', '1.7', '0.8', '89 of 183', '21 of 46', 'fastest']
  - row: ['Real GDP growth, %', '2025', '6.7', '4.1', '20 of 186', '7 of 46', 'fastest']

## s2-poverty-215
- section 2 | type line | rubric ['2.2', '2.7'] | script analysis/s2/poverty.py
- title: Share of people living on less than $2.15 a day (2017 PPP), survey years
- x_label: Survey year
- y_label: Population below $2.15 a day (2017 PPP), %
- units: percent of population
- rank: {"global": 102, "global_n": 140, "regional": 7, "regional_n": 40, "year": 2021, "index": "Poverty headcount at $2.15 a day (2017 PPP)"}
- PENDING_CLEARANCE: ['G1.6']
- source: World Bank WDI Database Archives, version 202504, SI.POV.DDAY ($2.15 a day, 2017 PPP) | https://api.worldbank.org/v2/sources/57/country/all/series/SI.POV.DDAY/version/202504/time/all?format=json&per_page=30000 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07 | approved | manifest=yes
- source: World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: At $2.15 a day (2017 PPP), 9.9% of Senegal's population was poor in 2021 (rank 102 of 140 worldwide and 7 of 40 in Sub-Saharan Africa, 1 = least poor), against 36.7% for Sub-Saharan Africa in 2019, the latest regional estimate in this series. The fall from 41.0% in 2011 to 9.2% in 2018 spans a change of survey, while on the same survey the rate went from 9.2% in 2018 to 9.9% in 2021.
- note: This is the line in the course guidelines. It is the line WDI used Sep 2022 to May 2025, so these values come from the April 2025 WDI archive and will not be revised. Points are household survey years, so the gaps between them are long. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Sub-Saharan Africa is the World Bank regional estimate, which fills the years between surveys. Ranks (1 = least poor) use each economy's latest survey from 2015 on, World Bank aggregates excluded. The $3.00 a day (2021 PPP) line has its own chart. Which line leads is pending the professor's guidance on which poverty line she prefers.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa (World Bank regional estimate)']

## s2-poverty-300
- section 2 | type line | rubric ['2.2', '2.7'] | script analysis/s2/poverty.py
- title: Share of people living on less than $3.00 a day (2021 PPP), survey years
- x_label: Survey year
- y_label: Population below $3.00 a day (2021 PPP), %
- units: percent of population
- rank: {"global": 114, "global_n": 151, "regional": 11, "regional_n": 44, "year": 2021, "index": "Poverty headcount at $3.00 a day (2021 PPP)"}
- PENDING_CLEARANCE: ['G1.6']
- source: World Bank WDI, SI.POV.DDAY (poverty headcount at $3.00 a day (2021 PPP)) | https://api.worldbank.org/v2/en/indicator/SI.POV.DDAY?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank factsheet (5 Jun 2025), June 2025 Update to Global Poverty Lines | https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines | 2026-11-26 | approved | manifest=yes
- source: World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07 | approved | manifest=yes
- source: World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: At $3.00 a day (2021 PPP), 17.9% of Senegal's population was poor in 2021 (rank 114 of 151 worldwide and 11 of 44 in Sub-Saharan Africa, 1 = least poor), against 46.2% for Sub-Saharan Africa that year. The fall from 53.3% in 2011 to 19.1% in 2018 spans a change of survey, while on the same survey the rate went from 19.1% in 2018 to 17.9% in 2021.
- note: This is the current World Bank line, which replaced $2.15 a day (2017 PPP), shown as the main measure. Points are household survey years, so the gaps between them are long. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Sub-Saharan Africa is the World Bank regional estimate, which fills the years between surveys. Ranks (1 = least poor) use each economy's latest survey from 2015 on, World Bank aggregates excluded. The $2.15 a day (2017 PPP) line has its own chart. Which line leads is pending the professor's guidance on which poverty line she prefers.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa (World Bank regional estimate)']

## s2-real-growth
- section 2 | type line | rubric ['2.1'] | script analysis/s2/macro.py
- title: Real GDP growth, 2005-2025
- x_label: Year
- y_label: Real GDP growth, % per year
- units: percent change in GDP at constant prices
- rank: {"global": 45, "global_n": 183, "regional": 17, "regional_n": 46, "year": "2005-2025", "index": "Average real GDP growth"}
- source: World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.KD (GDP, constant 2015 US$, for average growth) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$, for average growth per person) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's real GDP grew 4.4% a year on average from 2005 to 2025, faster than Sub-Saharan Africa (3.5%), and it picked up from 3.5% a year over 2005-2015 to 5.4% over 2015-2025. Per person it was only 1.7% a year, because the population grew about 2.6% a year.
- note: Annual change in GDP at constant prices. Average growth is compound growth of constant 2015 US$ GDP from 2005 to 2025. Sub-Saharan Africa is the World Bank aggregate. Ranks of average growth (1 = fastest) cover the 183 economies with GDP in both 2005 and 2025, World Bank aggregates excluded.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa']

## s2-wgi-radar
- section 2 | type radar | rubric ['2.4', '2.7', 'G2'] | script analysis/s2/governance.py
- title: Worldwide Governance Indicators, six dimensions, 2025
- units: governance score, 0 (worst) to 100 (best)
- rank: {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
- source: World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI release note, WDI Quarterly Update: July 2026 | https://datatopics.worldbank.org/world-development-indicators/release-note/jul-2026.html | 2026-11-26 | approved | manifest=yes
- source: World Bank Worldwide Governance Indicators, Documentation page | https://www.worldbank.org/en/publication/worldwide-governance-indicators/documentation | 2026-11-26 | approved | manifest=yes
- source: World Bank Worldwide Governance Indicators, 2025 methodology paper (December 2025) | https://www.worldbank.org/content/dam/sites/govindicators/doc/The%20Worldwide%20Governance%20Indicators%202025%20Methodology%20Revision.pdf | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal scores above the Sub-Saharan average on 6 of 6 dimensions in 2025, and above all three peers on Government Effectiveness and Control of Corruption. Its strongest regional ranks are Government Effectiveness and Control of Corruption (both 6 of 48) and its weakest is Political Stability (16 of 48).
- note: The 0 to 100 governance score is a linear rescaling of the WGI estimate between fixed best and worst benchmarks. It is not a percentile. The World Bank no longer publishes percentile ranks, so our ranks come from the estimate, with 1 = best. The Sub-Saharan average is the unweighted mean of the 48 Sub-Saharan economies with a score, our calculation, because WGI has no regional aggregate. WGI publishes margins of error, so economies with close scores are not clearly different. Use the country menu to add other WAEMU or ECOWAS members.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa, average of 48 economies']

## s2-wgi-ranks
- section 2 | type table | rubric ['2.4', '2.7', 'G2'] | script analysis/s2/governance.py
- title: Senegal's WGI ranks worldwide and in Sub-Saharan Africa, 2025
- units: estimate (about -2.5 to 2.5), score (0 to 100), ranks with 1 = best governance
- rank: {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
- source: World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal ranks 10 of 48 in Sub-Saharan Africa on Rule of Law and 119 of 215 worldwide in 2025. Its regional rank improved since 2005 on 4 of 6 dimensions.
- note: Ranks are computed from the WGI estimate, 1 = best, ties share the better rank. N = economies with an estimate that year. The global N counts every economy WGI covers, including a few that are not World Bank economies, such as Taiwan, China. Sub-Saharan Africa = the 48 World Bank Sub-Saharan economies. Ranking on the 0 to 100 score gives the same ranks (0 differences). The Sub-Saharan average score is an unweighted mean, our calculation.
- columns: ['Dimension', 'Senegal estimate', 'Senegal score (0-100)', 'Sub-Saharan average score', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', 'Sub-Saharan rank in 2005 (of N)', "Côte d'Ivoire, Sub-Saharan rank (of N)", 'Ghana, Sub-Saharan rank (of N)', 'Mali, Sub-Saharan rank (of N)']
  - row: ['Voice and Accountability', '0.16', '60.7', '44.4', '95 of 208', '9 of 48', '12 of 47', '18 of 48', '7 of 48', '35 of 48']
  - row: ['Political Stability', '-0.17', '62.7', '54.2', '137 of 215', '16 of 48', '19 of 47', '29 of 48', '9 of 48', '48 of 48']
  - row: ['Government Effectiveness', '0.25', '57.5', '38.1', '89 of 213', '6 of 48', '10 of 47', '12 of 48', '7 of 48', '41 of 48']
  - row: ['Regulatory Quality', '-0.26', '51.0', '43.2', '124 of 213', '10 of 48', '8 of 47', '8 of 48', '9 of 48', '30 of 48']
  - row: ['Rule of Law', '-0.19', '55.5', '45.5', '119 of 215', '10 of 48', '7 of 47', '17 of 48', '8 of 48', '34 of 48']
  - row: ['Control of Corruption', '0.15', '51.1', '34.1', '88 of 215', '6 of 48', '8 of 47', '13 of 48', '9 of 48', '28 of 48']

## s2-wgi-rule-of-law
- section 2 | type line | rubric ['2.4', '2.7'] | script analysis/s2/governance.py
- title: WGI Rule of Law score, 2005-2025
- x_label: Year
- y_label: Rule of Law score, 0 (worst) to 100 (best)
- units: governance score, 0 to 100
- rank: {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
- source: World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank Worldwide Governance Indicators, Documentation page | https://www.worldbank.org/en/publication/worldwide-governance-indicators/documentation | 2026-11-26 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's Rule of Law score was 55.5 in 2025, against a Sub-Saharan average of 45.5. Its regional rank went from 7 of 47 in 2005 to 10 of 48 in 2025, with its best year in 2005 (7 of 47).
- note: Rule of Law measures confidence in the rules of society: contract enforcement, property rights, the police and the courts. Score = linear rescaling of the WGI estimate, not a percentile. Regional ranks come from the estimate, with 1 = best. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies with a score each year, our calculation. WGI publishes margins of error, so small year-to-year moves are usually not significant.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa, unweighted average']

## s3-baci-vs-wdi
- section 3 | type line | rubric ['3.3', '3.4', 'G1'] | script analysis/s3/data_quality.py
- title: Three measures of Senegal's goods trade: BACI vs WDI, 2003 to 2024
- x_label: Year
- y_label: Billion current US dollars
- units: billion current USD
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, TM.VAL.MRCH.CD.WT (Merchandise imports, WTO basis) | https://api.worldbank.org/v2/en/indicator/TM.VAL.MRCH.CD.WT?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, TX.VAL.MRCH.CD.WT (Merchandise exports, WTO basis) | https://api.worldbank.org/v2/en/indicator/TX.VAL.MRCH.CD.WT?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (totals 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's trade has three official-looking sizes. In 2024 BACI puts imports at 14.2 billion USD against 11.4 billion in Senegal's customs data (24.4% higher), while exports differ less (6.8 vs 6.3 billion). So this section uses WDI for levels (openness, balances) and BACI only for shares (products, partners).
- note: Gap = BACI / WDI minus 1. Over 2003 to 2023, BACI's Senegal imports were 30.8% to 56.1% above the WDI balance-of-payments figure (median 39.8%), and exports ranged from -16.9% to 26.8% (median 6.2%). BACI removes shipping and insurance from import values, so valuation alone would make BACI smaller than Senegal's CIF customs figure, not larger. The gap comes from partners reporting more shipped to Senegal than Senegal's customs record (the partner-by-partner breakdown, computed in partners.py, is in chart s3-import-partners). Goods landing in Dakar for inland neighbours, under-recorded imports and timing differences are possible reasons, not findings. Peers show the same pattern on imports over the same 2003 to 2023 window: median BACI vs BoP gaps Cote d'Ivoire 22.7% (from 2005), Ghana 10.6%, Mali 35.1%.
- series: ['Imports: BACI (partner-reconciled, FOB)', 'Imports: WDI merchandise, customs basis (CIF)', 'Imports: WDI balance of payments (FOB)', 'Exports: BACI (partner-reconciled, FOB)', 'Exports: WDI merchandise, customs basis (FOB)', 'Exports: WDI balance of payments (FOB)']

## s3-commodity-shift
- section 3 | type line | rubric ['3.6'] | script analysis/s3/structure.py
- title: Manufactures as a share of goods exports, Senegal vs peers, 2003 to 2024
- x_label: Year
- y_label: Manufactures share of goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's manufactures share of goods exports went from 40.6% in 2003 to 20.4% in 2024. Cote d'Ivoire: 26.1% to 18.7%. Ghana: 14.9% to 6.1%. Mali: 95.3% to 19.3%. Mali's 2003 figure is HS 52 (cotton) counted as a manufacture, see the note. Senegal remains more manufacturing-heavy than its peers but is drifting toward commodities.
- note: Manufactures = HS chapters 28 to 46, 48 to 70, 72 to 73 and 82 to 97, the chapters that config/product_groups.csv (column commodity_or_manufacture) maps to UNCTAD's 'Manufactured goods (SITC 5 to 8 less 667 and 68)' at the HS2 chapter level. Primary commodities = the other chapters, HS 01 to 27, 47, 71, 74 to 76 and 78 to 81: food, fish, agricultural raw materials, fuels, ores and gold. The primary chapters numbered above HS 28 follow UNCTAD's groups: HS 47 as Agricultural raw materials (SITC 2 less 22, 27 and 28), HS 71 as Pearls, precious stones and non-monetary gold (SITC 667 + 971), and HS 74 to 76 and 78 to 81 as Ores and metals (SITC 27 + 28 + 68). Whole chapters are assigned, so cement (chapter 25, a manufacture in SITC) counts as a commodity and raw cotton (chapter 52, an agricultural raw material in SITC) as a manufacture. Exports only, BACI. Mali's 2003 value is an artefact of this rule: HS 52 (cotton, sub-group 'Textiles and clothing') was 84.1% of its 0.20 billion USD of recorded BACI exports that year and is counted as a manufacture, while HS 71 (gold) was 0.7% of its recorded exports in 2003 against 55.8% in 2024, so its early BACI exports are small and cotton-heavy.
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-composition-shift-table
- section 3 | type table | rubric ['3.6', '3.3'] | script analysis/s3/structure.py
- title: Twenty-year shift in Senegal's goods trade mix, 2003, 2013 and 2024
- units: percent of goods exports or imports, and percentage-point change
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Exports moved toward commodities: fuels plus other mining went from 13.0% of goods exports in 2003 to 53.6% in 2024, while Chemicals plus Manufacturing went from 41.1% to 22.3%. The import mix barely changed.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Fuels (HS 27) are split from the rest of Fuels and mining so the oil effect is visible. Services are in a separate chart (s3-services-share) because they come from the balance of payments.
- columns: ['Flow', 'Product group', '2003, %', '2013, %', '2024, %', 'Change 2003 to 2024, points']
  - row: ['Exports', 'Agriculture and food', 20.1, 24.2, 17.9, -2.2]
  - row: ['Exports', 'Fish', 25.8, 15.2, 6.2, -19.6]
  - row: ['Exports', 'Fuels (HS 27)', 8.2, 6.7, 31.0, 22.9]
  - row: ['Exports', 'Mining excluding fuels (gold, phosphates, cement, ores)', 4.8, 25.3, 22.6, 17.8]
  - row: ['Exports', 'Chemicals', 21.4, 7.7, 9.4, -12.0]
  - row: ['Exports', 'Manufacturing', 19.8, 20.8, 12.9, -6.9]
  - row: ['Exports', 'Other', 0.0, 0.0, 0.0, -0.0]
  - row: ['Imports', 'Agriculture and food', 26.8, 22.3, 19.1, -7.6]
  - row: ['Imports', 'Fish', 0.2, 0.3, 0.7, 0.5]
  - row: ['Imports', 'Fuels (HS 27)', 17.3, 25.9, 26.8, 9.5]
  - row: ['Imports', 'Mining excluding fuels (gold, phosphates, cement, ores)', 2.6, 0.7, 0.9, -1.7]
  - row: ['Imports', 'Chemicals', 8.9, 8.0, 6.3, -2.7]
  - row: ['Imports', 'Manufacturing', 44.1, 42.9, 46.2, 2.0]
  - row: ['Imports', 'Other', 0.0, 0.0, 0.0, -0.0]

## s3-concentration-table
- section 3 | type table | rubric ['3.5', 'G2'] | script analysis/s3/partners.py
- title: Does Senegal depend on one or two partners? Concentration measures, 2024
- units: HHI (0 to 1), percent shares, counts and ranks
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal does not depend on one or two partners: its top destination (Mali) took 19.2% of exports and the top two 34.2% in 2024, and its export HHI of 0.087 ranks 62 of 208 worldwide and 8 of 48 in Sub-Saharan Africa. Cote d'Ivoire: HHI 0.076, top partner Switzerland 21.2%. Ghana (2024 data incomplete): HHI 0.113, top partner Switzerland 26.7%. Mali (2024 data incomplete): HHI 0.155, top partner Uganda 28.6%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum of squared partner shares. Ranks: 1 = lowest HHI among World Bank economies with BACI flows that year (208 exporters and 208 importers in 2024, after dropping BACI codes that are not World Bank economies). Senegal's export HHI peaked at 0.105 in 2022 and was lowest at 0.055 in 2015. In 2023 Senegal's export HHI was 0.093, rank 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
- columns: ['Economy', 'ISO3', 'Year', 'Export HHI', 'Top export partner', 'Top-1 share of exports, %', 'Top-2 share of exports, %', 'Export partners (count)', 'Export HHI global rank (of N, 1 = most diversified)', 'Export HHI Sub-Saharan Africa rank (of N)', 'Import HHI', 'Top import source', 'Top-1 share of imports, %', 'Import partners (count)', 'Import HHI global rank (of N)', 'Import HHI Sub-Saharan Africa rank (of N)']
  - row: ['Senegal', 'SEN', 2024, 0.087, 'Mali', 19.2, 34.2, 165, '62 of 208', '8 of 48', 0.06, 'China', 17.7, 166, '19 of 208', '1 of 48']
  - row: ["Cote d'Ivoire", 'CIV', 2024, 0.076, 'Switzerland', 21.2, 32.0, 152, '48 of 208', '7 of 48', 0.062, 'China', 16.7, 195, '24 of 208', '3 of 48']
  - row: ['Ghana (2024 data incomplete, see note)', 'GHA', 2024, 0.113, 'Switzerland', 26.7, 39.1, 125, '95 of 208', '17 of 48', 0.247, 'China', 48.3, 113, '180 of 208', '41 of 48']
  - row: ['Mali (2024 data incomplete, see note)', 'MLI', 2024, 0.155, 'Uganda', 28.6, 45.7, 107, '131 of 208', '27 of 48', 0.154, "Cote d'Ivoire", 27.2, 88, '130 of 208', '29 of 48']
  - row: ['Median of ranked economies', '-', 2024, 0.126, '-', None, None, None, '-', '-', 0.125, '-', None, None, '-', '-']

## s3-current-account
- section 3 | type line | rubric ['3.2'] | script analysis/s3/openness.py
- title: Current account balance, % of GDP, 2003 to 2023
- x_label: Year
- y_label: Current account balance, % of GDP
- units: percent of GDP
- source: World Bank WDI, BN.CAB.XOKA.GD.ZS (Current account balance, % of GDP) | https://api.worldbank.org/v2/en/indicator/BN.CAB.XOKA.GD.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BN.GSR.GNFS.CD (Net trade in goods and services, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.GNFS.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal ran a current account deficit in 21 of 21 years since 2003, averaging -8.6% of GDP, with the widest gap of -19.9% in 2022. In 2023 the current account deficit (19.8% of GDP) was smaller than the goods and services deficit (25.8%), so net income and transfers such as remittances offset part of the trade gap.
- note: Current account = net exports of goods and services + net primary income + net secondary income (transfers, including migrant remittances) (class, Sep 8). WDI BN.CAB.XOKA.GD.ZS. The goods and services balance quoted in the takeaway is WDI BN.GSR.GNFS.CD over WDI GDP, the World Bank GDP used for every share of GDP on this site. Senegal's series ends in 2023. No Sub-Saharan Africa aggregate exists for this series.
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-export-destinations-blocs
- section 3 | type stacked_bar | rubric ['3.4'] | script analysis/s3/partners.py
- title: Senegal's goods exports by destination bloc, 2003 to 2024
- x_label: Year
- y_label: Share of Senegal's goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2024, 25.9% of Senegal's goods exports went to WAEMU partners and 33.3% to ECOWAS as a whole, against 33.7% in 2003. Imports are the mirror image: only 5.5% of imports came from ECOWAS in 2024.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. WAEMU = the seven other members of the West African Economic and Monetary Union (config/peers.json, BCEAO). ECOWAS uses membership as of the data years, so Burkina Faso, Mali and Niger count as ECOWAS members through 2024 (they left on 29 January 2025, after the last BACI year). Sub-Saharan Africa follows the World Bank region list.
- series: ['WAEMU (customs and monetary union)', 'Other ECOWAS members (membership as of the data years)', 'Other Sub-Saharan Africa', 'Rest of the world']

## s3-export-partners
- section 3 | type bar | rubric ['3.4'] | script analysis/s3/partners.py
- title: Where Senegal's exports go: top 10 destinations in 2024, share of goods exports
- x_label: Partner (ranked by BACI exports in the latest year)
- y_label: Share of Senegal's goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (exports by partner 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&flowCode=X&cmdCode=TOTAL&includeDesc=true | 2026-11-07 | approved | manifest=yes
- takeaway: The top 10 destinations took 73.3% of Senegal's goods exports in 2024. Mali led with 19.2% (vs 15.0% in 2013), then China with 15.0% (vs 1.4%).
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. The third series is Senegal's own customs report to UN Comtrade for 2024, which also books 5.7% of exports as 'bunkers' (fuel sold to foreign ships and planes), a category no partner records as an import. Six of the ten markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), precious stones and metals (mostly gold) for Switzerland (93%) and Australia (98%), and fish, crustaceans and molluscs for Côte d'Ivoire (64%).
- series: ['BACI 2024', 'BACI 2013', "Senegal's own report 2024 (Comtrade)"]

## s3-export-structure
- section 3 | type stacked_bar | rubric ['3.3', '3.6'] | script analysis/s3/structure.py
- title: What Senegal exports: goods export shares by broad product group, 2003 to 2024
- x_label: Year
- y_label: Share of goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Fuels and mining rose from 13.0% of goods exports in 2003 to 53.6% in 2024, with fuels alone (HS 27) going from 8.2% to 31.0%. Chemicals (led by inorganic and organic chemicals) fell from 21.4% to 9.4%, and fish from 25.8% to 6.2%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Total goods exports in 2024: 6.8 billion USD (BACI).
- series: ['Agriculture and food', 'Fish', 'Fuels and mining', 'Chemicals', 'Manufacturing', 'Other']

## s3-exports-imports-gdp
- section 3 | type line | rubric ['3.1', '3.2'] | script analysis/s3/openness.py
- title: Exports and imports of goods and services, % of GDP, 2003 to 2025
- x_label: Year
- y_label: % of GDP
- units: percent of GDP
- source: World Bank WDI, NE.EXP.GNFS.ZS (Exports of goods and services, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.EXP.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NE.IMP.GNFS.ZS (Imports of goods and services, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.IMP.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2025 Senegal imported 38.6% of GDP and exported 32.5%, a gap of 6.1 points of GDP. Senegal's openness is import-heavy.
- note: National-accounts exports and imports of goods and services over GDP, current prices (WDI NE.EXP.GNFS.ZS and NE.IMP.GNFS.ZS). The gap between the two lines is the trade deficit in goods and services as a share of GDP.
- series: ['Senegal: exports', 'Senegal: imports', 'Sub-Saharan Africa: exports', 'Sub-Saharan Africa: imports']

## s3-fuel-export-share
- section 3 | type line | rubric ['3.6', '3.3'] | script analysis/s3/structure.py
- title: Fuels in Senegal's exports: BACI 2003 to 2024 and Senegal's own report to 2025
- x_label: Year
- y_label: Share of total goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (totals 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true | 2026-11-07 | approved | manifest=yes
- takeaway: Fuels were 8.2% of Senegal's goods exports in 2003 and 18.7% in 2023, then 31.0% in 2024 as crude exports began (0.92 billion USD, 13.5% of exports). In Senegal's own 2025 report fuels reached 43.2% of exports and crude alone 26.4%.
- note: BACI (solid) is CEPII's reconciliation of partner reports, FOB, HS 2002. The Comtrade lines (dashed) are Senegal's own customs report in HS 2022, exports FOB, from the keyless public preview, and are not in BACI yet. The two sources overlap in 2023 and 2024 and differ by a few points. In 2023, refined products (HS 2710) were 96.9% of Senegal's fuel exports. Crude (HS 2709) jumps in 2024.
- series: ['All fuels (HS 27), BACI', 'Crude oil (HS 2709), BACI', "All fuels (HS 27), Comtrade, Senegal's own report", "Crude oil (HS 2709), Comtrade, Senegal's own report"]

## s3-fuel-exports-comtrade
- section 3 | type stacked_bar | rubric ['3.6'] | script analysis/s3/structure.py
- title: Senegal's reported fuel exports by product, 2023 to 2025 (Senegal's own Comtrade report)
- x_label: Year
- y_label: Billion current US dollars, FOB
- units: billion current USD
- source: UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2023) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2023&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), May 2026 | https://www.ansd.sn/sites/default/files/2026-07/BMSCE_MAI_2026.pdf | 2026-11-09 | approved | manifest=yes
- takeaway: Crude oil exports went from 0.76 billion USD in 2024 to 2.63 billion in 2025. Petroleum gas (HS 2711) rose from 0.01 billion in 2024 to 0.21 billion in 2025, the year ANSD's monthly bulletin first records LNG exports (May 2025). Refined products stayed near 1.46 billion.
- note: Senegal as reporter, UN Comtrade keyless public preview, HS 2022, exports FOB. This is the only source with 2025 so far and it is Senegal's own customs report, not the partner-reconciled BACI figure. 2025 crude shipments: 5.12 million tonnes. Petroleum gas (HS 2711) is not a new heading in 2025: Senegal's report shows 6.9 million dollars in 2023 and 11.0 million in 2024, and in BACI 2024 one six-digit line, HS 271113, was 99.98% of the heading. What is new in 2025 is LNG: ANSD's monthly trade bulletin first records LNG exports in May 2025 (9.0 billion FCFA, 36 thousand tonnes).
- series: ['Crude oil (HS 2709)', 'Refined petroleum products (HS 2710)', 'Petroleum gas (HS 2711)']

## s3-goods-balance-peers
- section 3 | type line | rubric ['3.2'] | script analysis/s3/balances.py
- title: Goods trade balance, % of GDP, Senegal vs peers, 2003 onward
- x_label: Year
- y_label: Net trade in goods, % of GDP (negative = deficit)
- units: percent of GDP
- source: World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's goods balance was -17.3% of GDP in 2023, the largest deficit of the four economies. Cote d'Ivoire: 6.3% in 2024 (surplus). Ghana: 12.1% in 2025 (surplus). Mali: 0.0% in 2024 (roughly balanced). As a share of GDP Senegal's deficit was widest in 2008, at -20.2%.
- note: Net trade in goods (BoP, WDI BN.GSR.MRCH.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Cote d'Ivoire's BoP series starts in 2005.
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-goods-balance
- section 3 | type line | rubric ['3.2'] | script analysis/s3/balances.py
- title: Senegal's goods trade: exports, imports and balance, 2003 to 2023
- x_label: Year
- y_label: Billion current US dollars
- units: billion current USD
- source: World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal has run a goods deficit in every one of the 21 years shown. In 2023 goods exports were 5.5 billion dollars against imports of 10.8 billion, a gap of 5.3 billion or 17.3% of GDP. Exports grew 4.4 times since 2003 and imports 5.3 times.
- note: Balance-of-payments basis, both flows FOB (WDI BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD). Senegal's BoP series end in 2023. Goods trade is recorded at customs and measured well (class, Sep 8). These official levels are lower than CEPII BACI's partner-reported import values, see the data-quality chart. The deficit was widest in dollars in 2023 (5.3 billion) and widest as a share of GDP in 2008 (20.2% of GDP, shown in s3-goods-balance-peers).
- series: ['Goods exports', 'Goods imports', 'Goods balance (exports minus imports)']

## s3-import-partners
- section 3 | type bar | rubric ['3.4'] | script analysis/s3/partners.py
- title: Where Senegal's imports come from: top 10 sources in 2024, share of goods imports
- x_label: Partner (ranked by BACI imports in the latest year)
- y_label: Share of Senegal's goods imports, %
- units: percent of goods imports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (imports by partner 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&flowCode=M&cmdCode=TOTAL&includeDesc=true | 2026-11-07 | approved | manifest=yes
- takeaway: The top 10 sources supplied 59.9% of imports in 2024. China led with 17.7% (vs 9.2% in 2013), then France with 9.1%. China is 17.7% of imports in BACI but 11.8% in Senegal's own report (2.51 vs 1.35 billion USD). The largest single piece of the gap between BACI and Senegal's own 2024 import report is China: 1.16 of the 2.78 billion USD total, or 42%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. BACI import values come mostly from partners' export reports and exceed Senegal's customs figures (see the data-quality chart). The third series is Senegal's own 2024 report to UN Comtrade (imports CIF), so shares, not levels, are the fair comparison. Five of the ten sources shown sell mostly one product group (2024, share of imports from that partner): mineral fuels and oils for Russian Federation (86%), Belgium (69%), United Arab Emirates (65%), Nigeria (94%) and Nicaragua (98%). China, the largest, is spread across products: machinery and electrical equipment 23% and textiles and clothing 14% of imports from it.
- series: ['BACI 2024', 'BACI 2013', "Senegal's own report 2024 (Comtrade)"]

## s3-import-structure
- section 3 | type stacked_bar | rubric ['3.3'] | script analysis/s3/structure.py
- title: What Senegal imports: goods import shares by broad product group, 2003 to 2024
- x_label: Year
- y_label: Share of goods imports, %
- units: percent of goods imports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Imports are dominated by manufactures: Manufacturing plus Chemicals were 52.4% of goods imports in 2024, with Agriculture and food at 19.1% and Fuels and mining at 27.7%. The mix has been stable since 2003, when manufactures plus chemicals were 53.1%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import values are built mainly from partners' export reports and sit well above Senegal's official customs figures (see the data-quality chart). Shares are more reliable than levels. Total goods imports in 2024: 14.2 billion USD (BACI).
- series: ['Agriculture and food', 'Fish', 'Fuels and mining', 'Chemicals', 'Manufacturing', 'Other']

## s3-openness-rank
- section 3 | type table | rubric ['3.1', 'G2'] | script analysis/s3/openness.py
- title: Openness rank, 2024 (1 = most open)
- units: percent of GDP and rank
- source: World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.TRD.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open). Of the three peers, Cote d'Ivoire is 130 of 172, Ghana is 106 of 172, Mali is 133 of 172.
- note: Rank 1 = highest (exports + imports) / GDP. N = economies with a value that year, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Openness is a size-sensitive ratio, so a high rank is not 'better', it means more of GDP crosses the border.
- columns: ['Economy', 'ISO3', 'Year', 'Trade, % of GDP', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)']
  - row: ['Senegal', 'SEN', 2024, 68.2, '107 of 172', '18 of 42']
  - row: ["Cote d'Ivoire", 'CIV', 2024, 51.3, '130 of 172', '23 of 42']
  - row: ['Ghana', 'GHA', 2024, 69.0, '106 of 172', '17 of 42']
  - row: ['Mali', 'MLI', 2024, 49.8, '133 of 172', '25 of 42']
  - row: ['Sub-Saharan Africa', 'SSF', 2024, 55.7, 'aggregate, not ranked', 'aggregate, not ranked']
  - row: ['Median of all ranked economies', '-', 2024, 79.9, '-', '-']
  - row: ['Median of Sub-Saharan economies', '-', 2024, 59.0, '-', '-']

## s3-openness
- section 3 | type line | rubric ['3.1', 'G2'] | script analysis/s3/openness.py
- title: Trade openness, (exports + imports) / GDP, 2003 to 2025
- subtitle: Senegal vs Cote d'Ivoire, Ghana, Mali and the Sub-Saharan Africa aggregate
- x_label: Year
- y_label: (Exports + imports of goods and services) / GDP, %
- units: percent of GDP
- rank: {"global": 107, "global_n": 172, "regional": 18, "regional_n": 42, "year": 2024, "index": "Trade openness (X+M)/GDP, 1 = most open"}
- source: World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.TRD.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's openness was 71.1% of GDP in 2025, up from 50.8% in 2003, and averaged 63.1% over 2011 to 2024, above the Sub-Saharan aggregate's 57.8%. Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open).
- note: Openness = (exports + imports of goods and services) / GDP, national-accounts basis, current prices (WDI NE.TRD.GNFS.ZS). Sub-Saharan Africa and World are World Bank aggregates. Ranks are computed across all World Bank economies with data in 2024 (aggregates dropped, 1 = most open), the latest year in which at least 160 economies report. Later years have thinner coverage. Within this window (2003 to 2025) the Sub-Saharan Africa aggregate has values only from 2011 to 2024, so the averages in the takeaway cover 2011 to 2024 (14 years). Small economies tend to look more open than large ones (class, Sep 8).
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa', 'World']

## s3-partner-hhi-exports
- section 3 | type line | rubric ['3.5', 'G2'] | script analysis/s3/partners.py
- title: Export partner concentration (HHI), Senegal vs peers, 2003 to 2024
- x_label: Year
- y_label: Herfindahl-Hirschman index of export destinations (0 = fully spread, 1 = one partner)
- units: index, 0 to 1
- rank: {"global": 62, "global_n": 208, "regional": 8, "regional_n": 48, "year": 2024, "index": "Export partner HHI, 1 = most diversified"}
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's export HHI was 0.087 in 2024, equal to about 11.5 equal-sized partners, with the top destination at 19.2% and the top two at 34.2%. Senegal's export concentration ranks 62 of 208 economies worldwide and 8 of 48 in Sub-Saharan Africa (1 = most diversified).
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of exports) squared. 1 / HHI is the 'effective number' of equally sized partners. Ranks cover every World Bank economy that exported in BACI that year: 208 economies in 2024, after dropping 18 BACI exporter codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Sub-Saharan Africa membership follows the World Bank region list. Median HHI of ranked economies in 2024: 0.126. In 2023 Senegal ranked 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-partner-hhi-imports
- section 3 | type line | rubric ['3.5', 'G2'] | script analysis/s3/partners.py
- title: Import partner concentration (HHI), Senegal vs peers, 2003 to 2024
- x_label: Year
- y_label: Herfindahl-Hirschman index of import sources (0 = fully spread, 1 = one partner)
- units: index, 0 to 1
- rank: {"global": 19, "global_n": 208, "regional": 1, "regional_n": 48, "year": 2024, "index": "Import partner HHI, 1 = most diversified"}
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's import HHI was 0.060 in 2024, about 16.7 equal-sized suppliers. The top source (China) was 17.7% of imports. Senegal's import concentration ranks 19 of 208 economies worldwide and 1 of 48 in Sub-Saharan Africa (1 = most diversified).
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of imports) squared, BACI import values (partner-based). Ranks cover every World Bank economy that imported in BACI that year: 208 economies in 2024, after dropping 18 BACI importer codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Median HHI of ranked economies in 2024: 0.125. In 2023 Senegal ranked 18 of 208 worldwide and 2 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-partner-shares
- section 3 | type line | rubric ['3.4', '3.5'] | script analysis/s3/partners.py
- title: Share of Senegal's goods exports going to its top 6 destinations of 2024, 2003 to 2024
- x_label: Year
- y_label: Share of Senegal's goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- takeaway: Mali was the top destination in 20 of the 22 years and took 19.2% of exports in 2024. Shares rose most for China from 1.5% in 2003 to 15.0% in 2024 and Mali from 10.3% in 2003 to 19.2% in 2024. The biggest fall was India from 12.9% in 2003 to 9.9% in 2024.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. Series are partner countries of Senegal (iso3 = the partner). Four of the six markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), and precious stones and metals (mostly gold) for Switzerland (93%).
- series: ['Mali', 'China', 'India', 'Switzerland', 'Spain', 'USA']

## s3-services-balance-peers
- section 3 | type line | rubric ['3.2'] | script analysis/s3/balances.py
- title: Services trade balance, % of GDP, Senegal vs peers, 2003 onward
- x_label: Year
- y_label: Services exports minus imports, % of GDP (negative = deficit)
- units: percent of GDP
- source: World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's services balance was -8.5% of GDP in 2023, averaging -2.2% since 2003. Cote d'Ivoire: -6.2% in 2024. Ghana: -4.0% in 2025. Mali: -4.8% in 2024.
- note: Services exports minus services imports (BoP, WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Services are measured less well than goods (class, Sep 8).
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-services-balance
- section 3 | type line | rubric ['3.2'] | script analysis/s3/balances.py
- title: Senegal's services trade: exports, imports and balance, 2003 to 2023
- x_label: Year
- y_label: Billion current US dollars
- units: billion current USD
- source: World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Services are a much smaller flow than goods: 1.5 billion dollars of exports and 4.1 billion of imports in 2023, a deficit of 2.6 billion (-8.5% of GDP). Senegal's services balance has not been in surplus in any of the 21 years since 2003.
- note: Balance-of-payments basis (WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD). The balance is computed as exports minus imports. Senegal's series end in 2023. Services (transport, travel, business services) are measured less well than goods (class, Sep 8), so treat small balances with care. Charted separately from goods as the rubric asks.
- series: ['Services exports', 'Services imports', 'Services balance (exports minus imports)']

## s3-services-share
- section 3 | type line | rubric ['3.6', '3.2'] | script analysis/s3/balances.py
- title: Services as a share of total exports of goods and services, 2003 onward
- x_label: Year
- y_label: Services exports / (goods + services exports), %
- units: percent of total exports
- source: World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: Services were 21.1% of Senegal's exports in 2023, against 31.1% in 2003 (peak 41.5% in 2007). The services share fell over the period, so the export mix did not move toward services.
- note: Share = BoP services exports / (BoP goods exports + BoP services exports), WDI BX.GSR.NFSV.CD and BX.GSR.MRCH.CD. Senegal's series ends in 2023. Answers the 'toward services?' part of rubric 3.6.
- series: ['Senegal', "Cote d'Ivoire", 'Ghana', 'Mali']

## s3-structure-2025-comtrade
- section 3 | type bar | rubric ['3.3', '3.6'] | script analysis/s3/structure.py
- title: Export shares by broad group: BACI 2024 vs Senegal's own Comtrade report, 2024 and 2025
- x_label: Broad product group
- y_label: Share of goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (HS2 chapters 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal as reporter (HS2 chapters 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: In Senegal's own 2025 report, Fuels and mining reached 66.1% of goods exports, up from 57.4% in 2024 on the same source. Chemicals were 7.3% and Fish 5.4%. For 2024, the year both sources cover, the largest gap between them is 3.8 points of share, in Fuels and mining.
- note: The Comtrade series is Senegal's own customs report (HS 2022 chapters, exports FOB, keyless public preview). The BACI series is CEPII's reconciliation of both partners' reports (HS 2002). HS2 chapter totals compare across the two classifications, some HS6 codes do not. Senegal's report includes bunker fuel sold to foreign ships and planes, which BACI cannot include. Total exports reported for 2025: 10.0 billion USD.
- series: ['BACI 2024 (partner-reconciled)', "Comtrade 2024 (Senegal's own report)", "Comtrade 2025 (Senegal's own report)"]

## s3-top-exports
- section 3 | type table | rubric ['3.3'] | script analysis/s3/structure.py
- title: Senegal's top 10 export products (HS4), 2024, with their shares in 2003, 2013, 2024
- units: million current USD and percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: The top 10 HS4 headings made up 67.0% of goods exports in 2024. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 17.2% of exports in 2024 against 6.0% in 2003. HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) was second at 13.5% and HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) third at 12.0%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 exports is kept. The earlier-year columns show these same headings' shares then. The single largest heading of all in 2003 was HS 2809 (Phosphoric acid) at 11.0% of exports, and in 2013 HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) at 15.2%.
- columns: ['HS4 code', 'Product (official HS 2002 heading name, shortened as the note explains)', 'Broad group', '2024 exports, million USD', 'Share of exports 2003, %', 'Share of exports 2013, %', 'Share of exports 2024, %']
  - row: ['2710', 'Petroleum oils and oils obtained from bituminous minerals, other than crude', 'Fuels and mining', 1175.7, 5.98, 6.41, 17.22]
  - row: ['2709', 'Petroleum oils and oils obtained from bituminous minerals, crude', 'Fuels and mining', 918.6, 1.83, 0.0, 13.45]
  - row: ['7108', 'Gold unwrought or in semi-manufactured forms, or in powder form', 'Fuels and mining', 822.7, 0.06, 15.2, 12.05]
  - row: ['2809', 'Phosphoric acid', 'Chemicals', 452.6, 11.01, 3.53, 6.63]
  - row: ['1202', 'Ground-nuts, not roasted or otherwise cooked', 'Agriculture and food', 310.9, 0.01, 0.95, 4.55]
  - row: ['0303', 'Fish, frozen', 'Fish', 235.6, 4.14, 8.78, 3.45]
  - row: ['2523', 'Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements', 'Fuels and mining', 176.0, 1.12, 5.81, 2.58]
  - row: ['2510', 'Natural calcium phosphates, natural aluminium calcium phosphates and phosphatic chalk', 'Fuels and mining', 168.5, 1.28, 1.49, 2.47]
  - row: ['2614', 'Titanium ores and concentrates', 'Fuels and mining', 167.7, 0.0, 0.0, 2.46]
  - row: ['2104', 'Soups and broths and preparations therefor', 'Agriculture and food', 148.7, 1.32, 3.94, 2.18]

## s3-top-imports
- section 3 | type table | rubric ['3.3'] | script analysis/s3/structure.py
- title: Senegal's top 10 import products (HS4), 2024, with their shares in 2003, 2013, 2024
- units: million current USD and percent of goods imports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: The top 10 HS4 import headings were 40.3% of goods imports in 2024, so imports are far less concentrated by product than exports. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 18.4% of imports, then HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 5.4% and HS 1006 (Rice) at 3.9%.
- note: CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import levels are partner-based and above Senegal's customs figures. Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 imports is kept. The single largest heading of all in 2003 was HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 10.3% of imports.
- columns: ['HS4 code', 'Product (official HS 2002 heading name, shortened as the note explains)', 'Broad group', '2024 imports, million USD', 'Share of imports 2003, %', 'Share of imports 2013, %', 'Share of imports 2024, %']
  - row: ['2710', 'Petroleum oils and oils obtained from bituminous minerals, other than crude', 'Fuels and mining', 2607.6, 5.09, 14.79, 18.41]
  - row: ['2709', 'Petroleum oils and oils obtained from bituminous minerals, crude', 'Fuels and mining', 760.0, 10.26, 8.88, 5.36]
  - row: ['1006', 'Rice', 'Agriculture and food', 545.9, 7.79, 5.83, 3.85]
  - row: ['8703', 'Motor cars and other motor vehicles principally designed for the transport of persons', 'Manufacturing', 315.9, 2.9, 2.07, 2.23]
  - row: ['1001', 'Wheat and meslin', 'Agriculture and food', 282.0, 1.96, 2.41, 1.99]
  - row: ['3004', 'Medicaments consisting of mixed or unmixed products for therapeutic or prophylactic uses, put up in measured doses or in forms or packings for retail sale', 'Chemicals', 268.5, 2.64, 2.13, 1.9]
  - row: ['8905', 'Light-vessels, fire-floats, dredgers, floating cranes and other vessels the navigability of which is subsidiary to their main function', 'Manufacturing', 261.2, 0.0, 2.13, 1.84]
  - row: ['1901', 'Food preparations of flour, groats, meal, starch or malt extract', 'Agriculture and food', 242.4, 1.08, 1.52, 1.71]
  - row: ['1701', 'Cane or beet sugar and chemically pure sucrose, in solid form', 'Agriculture and food', 228.7, 0.57, 1.2, 1.61]
  - row: ['8704', 'Motor vehicles for the transport of goods', 'Manufacturing', 199.4, 1.52, 1.24, 1.41]

## s4-abundance-ratios
- section 4 | type bar | rubric ['4.3', '4.4'] | script analysis/s4/endowments.py
- title: Factor abundance, 2023: share of world factor supply over share of world GDP
- x_label: Factor
- y_label: (Country share of world factor) / (country share of world GDP), ratio
- units: ratio (1 = same share of the factor as of world GDP)
- source: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's share of the world's workers is 4.5 times its share of world GDP (2.9 times for education-weighted labour), but its share of the world's capital stock is only 0.84 times. By her measure it is labour-abundant and capital-scarce, like its peers, so Heckscher-Ohlin predicts exports of labour-intensive goods.
- note: Her second abundance measure (lecture of Sep 29 2026): a country is abundant in a factor when its share of the world supply of that factor is larger than its share of world GDP. World = the 173 World Bank economies with PWT 2023 employment, capital and output data (143 for human capital). Capital = PWT capital stock at current PPPs (cn), GDP = output-side real GDP at current PPPs (cgdpo), human capital = PWT index hc (years of schooling and returns) times persons engaged.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa (45 economies combined)']

## s4-capital-per-worker-trend
- section 4 | type line | rubric ['4.3', '4.2'] | script analysis/s4/endowments.py
- title: Capital deepening: capital per worker, index 2003 = 100
- x_label: Year
- y_label: Capital stock per person engaged, index (2003 = 100)
- units: index, 2003 = 100
- source: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's capital per worker rose +69% between 2003 and 2023 (Côte d'Ivoire +101%, Ghana +42%, Mali +166%). The economy is deepening its capital, but from a low base, so its revealed advantages have stayed in resource-based goods.
- note: Built from PWT capital stock at constant 2021 national prices per person engaged (PWT.rnna_per_emp), the variable PWT recommends for change over time within a country. Each line is indexed to its own 2003 value, so the chart compares growth rates, not levels (levels are in the bar chart). Heckscher-Ohlin links a rising capital-labour ratio to a shift toward capital-intensive exports.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone']

## s4-capital-per-worker
- section 4 | type bar | rubric ['4.3'] | script analysis/s4/endowments.py
- title: Capital per worker, 2023: Senegal, peers, region and world
- x_label: Measure (one bar per economy, pick others with the switcher)
- y_label: Capital stock per person engaged, 2021 US$ at current PPPs
- units: 2021 US$ per worker (PPP)
- rank: {"global": 145, "global_n": 173, "regional": 21, "regional_n": 45, "year": 2023, "index": "capital per worker (PWT 11.0, 1 = most capital per worker)"}
- source: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's 39,760 US$ of capital per worker is 0.20 times the world median and 1.13 times the Sub-Saharan median. It ranks 145 of 173 economies worldwide and 21 of 45 in Sub-Saharan Africa, close to Côte d'Ivoire and below Ghana, well above Mali.
- note: Her first abundance measure: a factor per worker. Capital per worker = PWT capital stock at current PPPs (cn) divided by persons engaged (emp), the ratio saved in our clean data as PWT.cn_per_emp, which is the PWT variable meant for comparing levels across countries in one year. Medians are over the 173 World Bank economies with 2023 data (45 in Sub-Saharan Africa). PWT also covers Montserrat and Taiwan, China, which are not World Bank economies and are left out of the medians and ranks. Rank 1 = highest capital per worker.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa median (45 economies)', 'World median (173 economies)']

## s4-chapter-detail
- section 4 | type table | rubric ['4.1', '4.4'] | script analysis/s4/rca.py
- title: What is inside Senegal's main RCA chapters, 2023
- units: RCA index and % shares
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07 | approved | manifest=yes
- takeaway: Each chapter-level advantage is really one or two products. HS 2523 (Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements) is 47% of chapter 25. HS 0303 (Fish, frozen) is 56% of chapter 03. HS 1604 (Prepared or preserved fish) is 64% of chapter 16. HS 2809 (Phosphoric acid) is 99% of chapter 28. HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude) is 97% of chapter 27. The manufacturing entry, chapter 67, is 99% HS 6704 (Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials), a niche at 1.2% of exports.
- note: For each chapter in Senegal's top five by RCA or by export weight, the four-digit HS 2002 heading with the largest export value and its weight inside the chapter, from the BACI HS4 file. Headings are named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically, the same way as the product tables in section 3: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2023 exports is kept. This is what the chapter-level RCA actually stands for: for example chapter 28 is almost entirely phosphoric acid, not a broad chemicals industry. Within HS 6704, the manufacturing niche, Senegal's largest six-digit line in 2023 is HS 670419 (False beards, eyebrows and eyelashes, switches and the like: of synthetic textile materials).
- columns: ['HS chapter', 'RCA 2023', "Chapter share of Senegal's exports (%)", 'Leading 4-digit heading (official HS 2002 name, shortened as the note explains)', "Heading's share of the chapter (%)"]
  - row: ['HS 67 Feathers, artificial flowers, hair articles', 31.53, 1.2, 'HS 6704 Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials', 99.2]
  - row: ['HS 25 Salt, stone, cement, phosphates', 17.02, 6.0, 'HS 2523 Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements', 46.6]
  - row: ['HS 03 Fish and seafood', 14.92, 8.6, 'HS 0303 Fish, frozen', 55.9]
  - row: ['HS 16 Prepared meat and fish', 9.88, 2.7, 'HS 1604 Prepared or preserved fish', 63.6]
  - row: ['HS 28 Inorganic chemicals (phosphoric acid)', 9.81, 8.4, 'HS 2809 Phosphoric acid', 98.7]
  - row: ['HS 27 Mineral fuels and oils', 1.3, 18.7, 'HS 2710 Petroleum oils and oils obtained from bituminous minerals, other than crude', 96.9]
  - row: ['HS 71 Gold, precious stones', 4.31, 17.9, 'HS 7108 Gold unwrought or in semi-manufactured forms, or in powder form', 99.7]
  - row: ['HS 12 Oil seeds (groundnuts)', 4.48, 3.0, 'HS 1202 Ground-nuts, not roasted or otherwise cooked', 92.9]
  - row: ['HS 26 Ores, slag and ash', 3.08, 4.8, 'HS 2614 Titanium ores and concentrates', 60.8]

## s4-endowments-table
- section 4 | type table | rubric ['4.3', '4.4'] | script analysis/s4/endowments.py
- title: Endowment scorecard: is Senegal labour-abundant, capital-abundant or resource-rich?
- units: mixed, stated in each row (ranks: 1 = highest value)
- source: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.TOTL.RT.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SE.ADT.LITR.ZS (adult literacy rate) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal is labour-abundant (labour ratio 4.5) and capital-scarce (capital ratio 0.84), with capital per worker ranked 145 of 173 worldwide. Its resource rents were modest before oil (4.4% of GDP, rank 33 of 46 in the region), but fuels reached 31% of exports in 2024, rank 10 of 48 in Sub-Saharan Africa.
- note: Abundance ratios = country share of the world supply of the factor divided by its share of world GDP (her second measure), computed over the World Bank economies with PWT data, so the World cell is 1 by construction and the Sub-Saharan Africa cell treats the region as one economy. Every other region and world cell says what it is: (median) is the median across World Bank economies with data, (WDI aggregate) is the World Bank's own regional or world figure. So the fuel-share World cell here is a median across economies, not the world's own fuel share, which the fuels chart draws as an aggregate line. Fuel share ranks are among the 208 World Bank economies exporting in 2024. Literacy ranks use each economy's latest value from 2016 on (119 economies). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- columns: ['Endowment measure', 'Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa (what the cell is)', 'World (what the cell is)', 'Senegal rank, world', 'Senegal rank, Sub-Saharan Africa']
  - row: ['Capital per worker, 2023 (2021 US$, PPP)', 39760.0, 40246.0, 46135.0, 13542.0, '35,283 (median)', '199,425 (median)', '145 of 173', '21 of 45']
  - row: ['Human capital index, 2023 (PWT hc)', 1.72, 1.74, 2.66, 1.48, '1.91 (median)', '2.86 (median)', '134 of 144', '27 of 37']
  - row: ['Labour abundance ratio, 2023', 4.52, 2.84, 2.73, 5.38, '4.01 (region as one economy)', '1 (by construction)', None, None]
  - row: ['Capital abundance ratio, 2023', 0.84, 0.54, 0.59, 0.34, '0.95 (region as one economy)', '1 (by construction)', None, None]
  - row: ['Human capital abundance ratio, 2023', 2.89, 1.84, 2.7, 2.97, '2.95 (region as one economy)', '1 (by construction)', None, None]
  - row: ['Natural resource rents, 2021 (% of GDP)', 4.4, 4.7, 13.3, 18.4, '10.0 (WDI aggregate)', '3.1 (WDI aggregate)', '73 of 197', '33 of 46']
  - row: ['Fuel (HS 27) share of goods exports, 2024 (%)', 31.0, 12.3, 26.5, 10.1, '4.2 (median)', '5.1 (median)', '40 of 208', '10 of 48']
  - row: ['Adult literacy, % (latest year)', '50 (2023)', '50 (2021)', '76 (2021)', '36 (2024)', '69 (2024, WDI aggregate)', '88 (2024, WDI aggregate)', '110 of 119', '31 of 39']

## s4-fuel-share
- section 4 | type line | rubric ['4.3', '4.2'] | script analysis/s4/rca.py
- title: Fuels (HS 27) as a share of goods exports, 2003 to 2024
- x_label: Year
- y_label: HS 27 exports / total goods exports, %
- units: percent of goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- takeaway: Fuels went from 19% of Senegal's exports in 2023 to 31% in 2024, far above the world's 13%, with crude oil now almost as large as the refinery's products.
- note: Before 2024 Senegal's fuel exports were refined products from the Dakar refinery (HS 2710), made from imported crude, plus small amounts of crude. In 2024 crude oil (HS 2709) reached 919 million US$ from 18 million in 2023. WDI resource rents stop in 2021, so this share is the trade-based resource indicator for later years. Shares are rounded to one decimal, so 0 means fuels were absent or under 0.05% of the economy's exports that year (9 points among the countries in the switcher had no fuel exports at all). A gap means the economy has no exports in BACI that year. The World line is an aggregate, HS 27 over the combined exports of every BACI exporter, not a median across economies (the endowment scorecard's World cell for the fuel share is the median, so the two differ). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa (48 BACI exporters combined)', 'World (all BACI exporters combined)']

## s4-labour-rca-lpi
- section 4 | type bar | rubric ['4.4'] | script analysis/s4/labour_test.py
- title: Testing the labour prediction: RCA in apparel and footwear beside each country's LPI rank, 2023
- subtitle: Senegal and its peers against two labour-abundant exporters that built these industries. Log scale, 1 = same share as the world.
- x_label: HS 2002 chapter (labour-intensive goods)
- y_label: Balassa RCA index, log scale (1 = same share as the world)
- units: RCA index
- rank: {"global": 121, "global_n": 208, "regional": 16, "regional_n": 48, "year": 2023, "index": "RCA in apparel and footwear, HS 61, 62 and 64 combined (1 = highest)"}
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (overall score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07 | approved | manifest=yes
- source: World Bank Logistics Performance Index, LP.LPI.OVRL.RK (overall rank, used to check our ranks) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK?downloadformat=csv&source=66 | 2026-11-07 | approved | manifest=yes
- source: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: All six are labour-abundant by her measure (labour ratio 1.9 to 5.4), yet combined RCA in apparel and footwear in 2023 runs from 0.00793 (Mali) to 32.51 (Bangladesh), with Senegal at 0.0924. Senegal also has the worst LPI rank of the six (141 of 160, 1 = best), which is consistent with trade costs holding back labour-intensive exports, but Côte d'Ivoire ranks 50 of 160 with an RCA of 0.11, so logistics cannot be the whole story and this chart does not prove the link.
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. HS 61 and 62 are knitted and woven apparel and HS 64 is footwear, the labour-intensive goods a labour-abundant country is expected to export under Heckscher-Ohlin. The last group treats the three chapters as one product: Senegal 0.0924, Côte d'Ivoire 0.11, Ghana 0.0642, Mali 0.00793, Bangladesh 32.51 and Viet Nam 5.58. 2023 is the latest complete BACI year. The bars sit on a log scale so values from 0.00328 to 44.02 fit one chart, and 1 is the line between an advantage and none. Bangladesh and Viet Nam are the benchmark for what the prediction looks like when it holds. Labour abundance by her second measure, share of the world's workers over share of world GDP (PWT 2023, 173 World Bank economies): Senegal 4.5, Côte d'Ivoire 2.8, Ghana 2.7, Mali 5.4, Bangladesh 2.5 and Viet Nam 1.9. LPI = World Bank Logistics Performance Index, overall score, rank 1 = best logistics. Ranks are computed from the 2018 score, ties share the better rank, and equal the official LPI ranks for all six. 2018 is Senegal's latest edition, because Senegal is not in LPI 2023. Sub-Saharan Africa LPI ranks in 2018: Senegal 28 of 39, Côte d'Ivoire 2 of 39, Ghana 13 of 39 and Mali 10 of 39. LPI 2023 ranks for the countries it covers: Ghana 97 of 139, Mali 88 of 139, Bangladesh 88 of 139 and Viet Nam 43 of 139. Rank on the combined RCA among the 208 World Bank economies exporting in 2023 (1 = highest): Senegal 121 (16 of 48 in Sub-Saharan Africa), Côte d'Ivoire 114, Ghana 131, Mali 182, Bangladesh 1 and Viet Nam 15. A comparison across six countries is not a formal test of Heckscher-Ohlin (her lecture of Oct 15 2026).
- series: ['Senegal (LPI 2018 rank 141 of 160)', "Côte d'Ivoire (LPI 2018 rank 50 of 160)", 'Ghana (LPI 2018 rank 106 of 160)', 'Mali (LPI 2018 rank 96 of 160)', 'Bangladesh (LPI 2018 rank 100 of 160)', 'Viet Nam (LPI 2018 rank 39 of 160)']

## s4-rca-broad-groups
- section 4 | type bar | rubric ['4.1'] | script analysis/s4/rca.py
- title: RCA by broad product group, 2023
- subtitle: Senegal, its peers and Sub-Saharan Africa as a whole. Pick other West African countries with the switcher.
- x_label: Broad product group (HS 2002 chapters grouped by sector, listed in the note)
- y_label: Balassa RCA index (1 = same share as the world)
- units: RCA index
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata (HS sector groups), used for config/product_groups.csv | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: In 2023 Senegal has a revealed comparative advantage in Agriculture and food, Fish, Fuels and mining, Chemicals (RCA 2.2, 14.9, 2.3, 1.1) and none in Manufacturing (RCA 0.23).
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Groups from config/product_groups.csv: Agriculture and food (HS 01-02, 04-24), Fish (HS 03), Fuels and mining (HS 25-27, 71), Chemicals (HS 28-38), Manufacturing (HS 39-70, 72-76, 78-96), Other (HS 97). Gold (HS 71) is counted as a primary commodity after UNCTAD. 2023 is the latest complete BACI year. The Sub-Saharan Africa bar treats all 48 Sub-Saharan exporters in BACI as one economy. Inside manufacturing, Senegal's RCA in the labour-intensive apparel and footwear chapters (HS 61, 62 and 64) was 0.06, 0.06 and 0.19 in 2023, together 0.3% of its exports.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa (48 BACI exporters combined)']

## s4-rca-fuels-effect
- section 4 | type bar | rubric ['4.1', '4.2'] | script analysis/s4/rca.py
- title: Oil in the denominator: Senegal's non-fuel RCA with and without HS 27, 2024
- x_label: HS 2002 chapter (Senegal's ten largest non-fuel export chapters)
- y_label: Balassa RCA index (1 = same share as the world)
- units: RCA index
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- takeaway: First oil cut every non-fuel RCA by about 21% in 2024 purely through the denominator, against 5% in 2023. That is a 16% mechanical drop with no change in what Senegal's farms, boats or plants actually sell abroad.
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Removing fuels drops HS 27 from Senegal's total and from the world total. For every non-fuel chapter the two bars differ by the same factor, (1 - Senegal's fuel share) / (1 - world fuel share) = 0.79 in 2024 and 0.95 in 2023. Fuels were 31.0% of Senegal's 2024 exports (crude oil HS 2709 13.5%, refined products HS 2710 17.2%) against 13.1% for the world. Senegal's non-fuel exports (every chapter except HS 27) were 4,866 million US$ in 2023 and 4,709 million in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- series: ['All products in the denominator', "Fuels (HS 27) removed from Senegal's and the world's totals"]

## s4-rca-heatmap
- section 4 | type heatmap | rubric ['4.1', '4.2'] | script analysis/s4/rca.py
- title: Revealed comparative advantage by HS chapter, Senegal and peers
- subtitle: Balassa RCA, 2003 to 2024 (use the slider). Colour centred on 1.
- x_label: Country
- y_label: HS 2002 chapter (RCA capped at 5 for colour)
- units: RCA index (1 = same export share as the world)
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's biggest export chapters with RCA above 1 in 2023 are HS 27 Mineral fuels and oils (RCA 1.3, 19% of exports), HS 71 Gold, precious stones (RCA 4.3, 18% of exports), HS 03 Fish and seafood (RCA 14.9, 9% of exports), HS 28 Inorganic chemicals (phosphoric acid) (RCA 9.8, 8% of exports). Its peers are far more concentrated: Côte d'Ivoire in HS 18 Cocoa (RCA 109, 29% of exports), Ghana in HS 18 Cocoa (RCA 28, 8% of exports), Mali in HS 71 Gold, precious stones (RCA 21, 87% of exports). None of the four has an advantage in machinery, electrical equipment or vehicles (HS 84, 85, 87).
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Chapters shown: every chapter where Senegal, Côte d'Ivoire, Ghana, Mali has RCA of 1 or more and at least 1% of its exports in 2023, plus Senegal's ten largest export chapters in 2023 and 2024. The chart opens on 2023, the latest complete BACI year. Rows are sorted by Senegal's 2023 RCA. Cells showing 5 mean 5 or more, exact values are in the top-5 table. Exports are CEPII BACI mirror-reconciled values. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.

## s4-rca-senegal-trend
- section 4 | type line | rubric ['4.2'] | script analysis/s4/rca.py
- title: Senegal's RCA by broad product group, 2003 to 2024
- x_label: Year
- y_label: Balassa RCA index (1 = same share as the world)
- units: RCA index
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- source: WITS product metadata (HS sector groups), used for config/product_groups.csv | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Between 2013 and 2023 Senegal's advantage rose in Fuels and mining, Chemicals and fell in Agriculture and food, Fish, Manufacturing. Manufacturing stayed far below 1 throughout (RCA 0.23 in 2023).
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same groups as the bar chart. The Fuels and mining line mixes refined petroleum from the Dakar refinery, phosphates, cement and gold until 2023, and adds crude oil (HS 2709) in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- series: ['Agriculture and food', 'Fish', 'Fuels and mining', 'Chemicals', 'Manufacturing']

## s4-rca-shift-table
- section 4 | type table | rubric ['4.2'] | script analysis/s4/rca.py
- title: Where Senegal's comparative advantage moved, 2013 to 2023 (and 2024)
- units: RCA index and % of Senegal's goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal had 30 chapters above 1 in 2013 and 27 in 2023, covering 91% of its exports. New advantages: HS 26 Ores, slag and ash, HS 69 Ceramics, HS 27 Mineral fuels and oils. Lost: HS 15 Animal and vegetable oils, HS 41 Raw hides and leather, HS 10 Cereals, HS 89 Ships and boats.
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Lists every chapter with RCA above 1 in 2013, 2023 or 2024 that reached at least 0.5% of Senegal's exports in one of those years (7 niche chapters left out). Direction: Rising if RCA grew by a quarter or more, Falling if it lost a fifth or more, otherwise Stable. New advantage and Advantage lost mark crossings of the 1 line. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- columns: ['HS chapter', 'RCA 2013', 'RCA 2023', 'RCA 2024', 'Export share 2023 (%)', 'Direction 2013 to 2023']
  - row: ['HS 67 Feathers, artificial flowers, hair articles', 35.66, 31.53, 31.35, 1.2, 'Stable']
  - row: ['HS 25 Salt, stone, cement, phosphates', 28.39, 17.02, 21.53, 6.0, 'Falling']
  - row: ['HS 03 Fish and seafood', 26.65, 14.92, 10.98, 8.6, 'Falling']
  - row: ['HS 16 Prepared meat and fish', 2.72, 9.88, 6.91, 2.7, 'Rising']
  - row: ['HS 28 Inorganic chemicals (phosphoric acid)', 5.06, 9.81, 8.46, 8.4, 'Rising']
  - row: ['HS 21 Misc. edible preparations', 11.92, 5.95, 5.33, 2.8, 'Falling']
  - row: ['HS 08 Fruit and nuts', 4.18, 5.51, 3.34, 3.7, 'Rising']
  - row: ['HS 12 Oil seeds (groundnuts)', 2.79, 4.48, 8.07, 3.0, 'Rising']
  - row: ['HS 07 Vegetables', 6.86, 4.46, 3.72, 1.8, 'Falling']
  - row: ['HS 71 Gold, precious stones', 3.75, 4.31, 3.08, 17.9, 'Stable']
  - row: ['HS 55 Man-made staple fibres', 5.06, 4.26, 3.39, 0.7, 'Stable']
  - row: ['HS 24 Tobacco', 18.61, 3.89, 3.6, 0.9, 'Falling']
  - row: ['HS 26 Ores, slag and ash', 0.0528, 3.08, 2.63, 4.8, 'New advantage']
  - row: ['HS 69 Ceramics', 0.0391, 2.34, 2.82, 0.6, 'New advantage']
  - row: ['HS 31 Fertilisers', 1.05, 2.09, 2.1, 1.0, 'Rising']
  - row: ['HS 19 Cereal and flour preparations', 4.69, 1.64, 1.37, 0.8, 'Falling']
  - row: ['HS 72 Iron and steel', 2.21, 1.58, 1.22, 3.4, 'Falling']
  - row: ['HS 33 Perfumery, cosmetics', 2.46, 1.33, 1.05, 1.0, 'Falling']
  - row: ['HS 27 Mineral fuels and oils', 0.38, 1.3, 2.36, 18.7, 'New advantage']
  - row: ['HS 23 Food residues, animal feed', 1.09, 1.19, 1.02, 0.6, 'Stable']
  - row: ['HS 74 Copper', 1.28, 1.19, 0.87, 1.1, 'Stable']
  - row: ['HS 52 Cotton', 2.78, 1.16, 0.7, 0.3, 'Falling']
  - row: ['HS 04 Dairy, eggs, honey', 2.72, 1.03, 0.46, 0.5, 'Falling']
  - row: ['HS 15 Animal and vegetable oils', 3.4, 0.88, 0.81, 0.6, 'Advantage lost']
  - row: ['HS 41 Raw hides and leather', 6.65, 0.82, 0.22, 0.1, 'Advantage lost']
  - row: ['HS 10 Cereals', 1.91, 0.64, 1.04, 0.5, 'Advantage lost']
  - row: ['HS 89 Ships and boats', 2.12, 0.52, 0.13, 0.3, 'Advantage lost']

## s4-resource-rents
- section 4 | type line | rubric ['4.3'] | script analysis/s4/endowments.py
- title: Natural resource rents, % of GDP, 2003 to 2021
- x_label: Year
- y_label: Total natural resource rents, % of GDP
- units: percent of GDP
- rank: {"global": 73, "global_n": 197, "regional": 33, "regional_n": 46, "year": 2021, "index": "natural resource rents % of GDP (WDI, 1 = highest share)"}
- source: World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.TOTL.RT.ZS?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position extérieure globale du Sénégal 2024 (date of first oil at Sangomar) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: At 4.4% of GDP in 2021, Senegal's resource rents were above the world's 3.1% but well below Sub-Saharan Africa's 10.0% and below Ghana (13.3%) and Mali (18.4%). It ranks 73 of 197 worldwide and 33 of 46 in the region, so before oil Senegal was only mildly resource-rich.
- note: Rents = the value of extracted oil, gas, coal, minerals and forest products minus their production cost, as a share of GDP (World Bank method). The WDI series stops in 2021, before Senegal's first oil in 2024 (BCEAO) and gas, so later years use the fuel share of exports from BACI instead (see the fuels chart). Senegal's 2021 rents are mineral 2.9% (phosphates, gold), forest 1.5%, gas 0.0026% and oil 0.0% of GDP. Rank 1 = highest rents share.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Benin', 'Burkina Faso', 'Guinea-Bissau', 'Niger', 'Togo', 'Cabo Verde', 'The Gambia', 'Guinea', 'Liberia', 'Nigeria', 'Sierra Leone', 'Sub-Saharan Africa', 'World']

## s4-top5-peers
- section 4 | type table | rubric ['4.1'] | script analysis/s4/rca.py
- title: Top five industries by RCA, Senegal and peers, 2023
- units: RCA index and % of each country's goods exports
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's top five in 2023 span 5 broad groups (Agriculture and food, Chemicals, Fish, Fuels and mining, Manufacturing), a wider base than its peers: Côte d'Ivoire tops out in HS 18 Cocoa (RCA 109), Ghana tops out in HS 18 Cocoa (RCA 28), Mali tops out in HS 71 Gold, precious stones (RCA 21).
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same Problem Set 1 method applied to each country in 2023, the latest complete BACI year. A very high RCA on a small share means a niche product, so read the two columns together.
- columns: ['Country', 'Rank', 'HS chapter', 'RCA 2023', 'Share of exports 2023 (%)']
  - row: ['Senegal', 1, 'HS 67 Feathers, artificial flowers, hair articles', 31.53, 1.2]
  - row: ['Senegal', 2, 'HS 25 Salt, stone, cement, phosphates', 17.02, 6.0]
  - row: ['Senegal', 3, 'HS 03 Fish and seafood', 14.92, 8.6]
  - row: ['Senegal', 4, 'HS 16 Prepared meat and fish', 9.88, 2.7]
  - row: ['Senegal', 5, 'HS 28 Inorganic chemicals (phosphoric acid)', 9.81, 8.4]
  - row: ["Côte d'Ivoire", 1, 'HS 18 Cocoa', 109.27, 29.4]
  - row: ["Côte d'Ivoire", 2, 'HS 08 Fruit and nuts', 12.45, 8.3]
  - row: ["Côte d'Ivoire", 3, 'HS 40 Rubber', 11.03, 10.6]
  - row: ["Côte d'Ivoire", 4, 'HS 89 Ships and boats', 7.2, 4.3]
  - row: ["Côte d'Ivoire", 5, 'HS 71 Gold, precious stones', 4.53, 18.9]
  - row: ['Ghana', 1, 'HS 18 Cocoa', 28.31, 7.6]
  - row: ['Ghana', 2, 'HS 71 Gold, precious stones', 13.71, 57.0]
  - row: ['Ghana', 3, 'HS 78 Lead', 5.32, 0.2]
  - row: ['Ghana', 4, 'HS 08 Fruit and nuts', 4.2, 2.8]
  - row: ['Ghana', 5, 'HS 69 Ceramics', 2.47, 0.6]
  - row: ['Mali', 1, 'HS 71 Gold, precious stones', 20.88, 86.9]
  - row: ['Mali', 2, 'HS 52 Cotton', 19.44, 4.3]
  - row: ['Mali', 3, 'HS 01 Live animals', 14.01, 1.8]
  - row: ['Mali', 4, 'HS 13 Gums and resins', 7.07, 0.3]
  - row: ['Mali', 5, 'HS 78 Lead', 1.57, 0.1]

## s4-top5-rca
- section 4 | type table | rubric ['4.1', '4.2'] | script analysis/s4/rca.py
- title: Senegal's top five industries by RCA, 2024 (Problem Set 1 method)
- units: RCA index, % of exports, and rank (1 = highest RCA)
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Four of Senegal's five strongest RCAs in 2024 rest on natural resources or farmland (HS 25 Salt, stone, cement, phosphates, HS 03 Fish and seafood, HS 28 Inorganic chemicals (phosphoric acid), HS 12 Oil seeds (groundnuts)). The other one is a niche: HS 67 Feathers, artificial flowers, hair articles at 1.2% of exports. The largest of the five, HS 28 Inorganic chemicals (phosphoric acid), ranks 8 of 208 economies worldwide and 3 of 48 in Sub-Saharan Africa.
- note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Ranked as in Problem Set 1, Q1: compute RCA for every HS2 chapter and keep the five highest. Ranks compare Senegal's RCA in that chapter with every World Bank economy that exported anything in 2024, 208 economies (RCA counted as 0 if the economy does not export the chapter). The 18 other BACI exporter codes, territories and unspecified areas that are not World Bank economies, are left out. Sub-Saharan Africa follows the World Bank region list. Together the five chapters are 25% of Senegal's 2024 exports. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
- columns: ['Rank', 'HS chapter', 'RCA 2024', 'RCA 2023', 'RCA 2014', 'Share of exports 2024 (%)', 'World rank 2024', 'Sub-Saharan Africa rank 2024']
  - row: [1, 'HS 67 Feathers, artificial flowers, hair articles', 31.35, 31.53, 40.4, 1.2, '2 of 208', '1 of 48']
  - row: [2, 'HS 25 Salt, stone, cement, phosphates', 21.53, 17.02, 29.29, 6.2, '8 of 208', '3 of 48']
  - row: [3, 'HS 03 Fish and seafood', 10.98, 14.92, 24.37, 6.2, '25 of 208', '5 of 48']
  - row: [4, 'HS 28 Inorganic chemicals (phosphoric acid)', 8.46, 9.81, 8.55, 6.7, '8 of 208', '3 of 48']
  - row: [5, 'HS 12 Oil seeds (groundnuts)', 8.07, 4.48, 1.17, 4.8, '15 of 208', '9 of 48']

## s5-eora-gap-check
- section 5 | type table | rubric ['5.2', 'G6'] | script analysis/s5/sources.py
- title: Is gold the export Eora misses? Eora export totals vs WDI and BACI gold exports, 2015
- units: USD million (current) and percent
- source: UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), goods exports by exporter, HS chapter and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- takeaway: Yes for both Ghana and Mali: in 2015 Mali's Eora export total (USD 552 million) is below its BACI gold exports alone (USD 3,087 million, 85.7% of goods exports), and Ghana's (USD 4,484 million) is below its gold exports (USD 7,113 million, 46.6%). Eora's input-output tables miss much of the gold trade, so Ghana's and Mali's GVC shares describe only part of their exports.
- note: Our review of the value chain data asked whether gold explains Eora's low export totals for Ghana and Mali. BACI records exports by product, so HS 71 (gold, precious stones and metals) can be compared with Eora's total. BACI is used here for product mix only (trade totals on this site come from WDI), and its totals are partner-reported, so they also differ from WDI. Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted.
- columns: ['Economy', 'ISO3', 'Year', 'Eora gross exports, USD million', 'WDI exports of goods and services, USD million', 'Eora as % of WDI', 'BACI goods exports, USD million', 'BACI HS 71 (gold, precious stones), USD million', 'HS 71 as % of BACI goods exports', 'Eora total below gold exports alone?']
  - row: ['Senegal', 'SEN', 2015, 2031.0, 4031.0, 50.4, 3099.0, 356.0, 11.5, 'no']
  - row: ["Côte d'Ivoire", 'CIV', 2015, 6247.0, 12533.0, 49.8, 14389.0, 785.0, 5.5, 'no']
  - row: ['Ghana', 'GHA', 2015, 4484.0, 16725.0, 26.8, 15261.0, 7113.0, 46.6, 'yes']
  - row: ['Mali', 'MLI', 2015, 552.0, 3152.0, 17.5, 3600.0, 3087.0, 85.7, 'yes']

## s5-eora-peers-split
- section 5 | type bar | rubric ['5.2'] | script analysis/s5/sources.py
- title: Backward vs forward participation, Senegal and peers, 2015 (UNCTAD-Eora)
- x_label: Measure
- y_label: Percent of gross exports
- units: percent of gross exports
- source: UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07 | approved | manifest=yes
- source: UNCTAD-Eora GVC database web page (definitions, year status, exclusion list) | https://worldmrio.com/unctadgvc/ | 2026-11-07 | approved | manifest=yes
- takeaway: Ghana and Mali, which TiVA does not cover, look upstream in Eora: Ghana 43.0% forward vs 8.6% backward, Mali 23.6% vs 11.5%. Raw gold is Ghana's largest export chapter and most of Mali's goods exports (HS 71 gold was 46.6% of Ghana's and 85.7% of Mali's goods exports in 2015 in BACI, see s5-eora-gap-check), which fits a forward position: other countries refine and re-export it. Both show little foreign content in their own exports (backward rank 155 and 137 of 174, 1 = highest). Eora also puts Senegal at 32.0% forward vs 11.8% backward, the reading TiVA contradicts.
- note: Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted. Eora shows every one of the four with forward above backward, including Senegal, while OECD TiVA shows Senegal with backward above forward (s5-sources-disagree). We never call Senegal upstream from Eora alone. Ranks on backward in 2015 among 174 Eora economies (1 = highest): Senegal 133, Ghana 155, Mali 137. On forward: Senegal 46, Ghana 10, Mali 111.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali']

## s5-eora-peers
- section 5 | type line | rubric ['5.2', 'G2'] | script analysis/s5/sources.py
- title: GVC participation of Senegal and its peers, 1990-2015 (UNCTAD-Eora, the only source with Ghana and Mali)
- x_label: Year
- y_label: GVC participation (backward + forward), % of gross exports
- units: percent of gross exports
- source: UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07 | approved | manifest=yes
- source: UNCTAD-Eora GVC database web page (definitions, year status, exclusion list) | https://worldmrio.com/unctadgvc/ | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07 | approved | manifest=yes
- takeaway: In Eora's data Ghana shows the highest participation of the four in 2015 (51.6%), then Senegal 43.8%, Côte d'Ivoire 42.1% and Mali 35.2%. Ghana's is mostly forward (43.0%), consistent with raw gold feeding other countries' exports (HS 71 gold was 46.6% of Ghana's and 85.7% of Mali's goods exports in 2015 in BACI, see s5-eora-gap-check). Senegal ranks 109 of 174 economies worldwide and 25 of 37 Sub-Saharan economies in Eora (1 = highest). These numbers rest on export totals that cover only part of each country's trade (s5-export-coverage), so read them as rough.
- note: Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted. Participation = (FVA + DVX) / gross exports, where Eora's gross exports equal DVA + FVA by definition. Rank on participation in 2015 among the 174 Eora economies with data (1 = highest): Senegal 109, Côte d'Ivoire 122, Ghana 76, Mali 155. Among 37 Sub-Saharan economies: Senegal 25, Côte d'Ivoire 30, Ghana 14, Mali 36. Eora's own exclusion list drops Benin, Burkina Faso and Guinea for data quality, so they could not be added as peers here.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali']

## s5-export-coverage
- section 5 | type line | rubric ['5.2', 'G6'] | script analysis/s5/sources.py
- title: Data quality check: each GVC source's gross exports as a share of WDI exports of goods and services
- x_label: Year
- y_label: Source gross exports / WDI exports of goods and services, %
- units: percent of WDI exports
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07 | approved | manifest=yes
- takeaway: TiVA's export base for Senegal is 88.9% of WDI exports in 2022 (average 81.7%), while Eora's is only 50.4% in 2015 (average 57.3%). For Ghana Eora covers 38.5% on average and for Mali 19.9%, so the Ghana and Mali GVC shares rest on a small slice of their real exports. This is why TiVA is our main source.
- note: A GVC share is only as good as the export total under it. This chart divides each source's gross exports by WDI exports of goods and services (NE.EXP.GNFS.CD) for the same year. TiVA covers 78.2-90.1% of Senegal's WDI exports over 1995-2022. Eora covers 43.5-68.4% for Senegal, 26.8-48.1% for Ghana and 15.6-27.6% for Mali over 1990-2015. Eora's 2016-2018 values (provisional and nowcast) are not shown. Neither source will match WDI exactly, since input-output tables are balanced to national accounts and re-exports are treated differently, but a ratio far below 100% means the source misses much of the country's trade.
- series: ['Senegal: TiVA', "Côte d'Ivoire: TiVA", 'Senegal: Eora', "Côte d'Ivoire: Eora", 'Ghana: Eora', 'Mali: Eora']

## s5-foreign-content-share
- section 5 | type line | rubric ['5.1', 'G2'] | script analysis/s5/tiva.py
- title: Foreign value added as a share of gross exports, 1995-2022 (OECD TiVA)
- x_label: Year
- y_label: Foreign value added, % of gross exports
- units: percent of gross exports
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's foreign content of exports was 27.0% in 2022, below the median of the 80 TiVA economies (27.4%) and above the median of the 8 Sub-Saharan economies in TiVA (13.4%). It ranks 42 of 80 economies worldwide and 1 of 8 Sub-Saharan economies on foreign content (1 = highest), against 16.2% for Côte d'Ivoire.
- note: Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). The same number is the backward participation share. Medians are computed each year across the 80 TiVA economies and across the 8 Sub-Saharan economies in TiVA (Angola, Côte d'Ivoire, Cameroon, Democratic Republic of the Congo, Nigeria, Senegal, Sao Tome and Principe, South Africa). Sub-Saharan membership from the World Bank region list. A high foreign share is not good or bad in itself: it shows how much a country's exports lean on imported inputs (and how exposed they are to foreign supply shocks, the Tohoku reading).
- series: ['Senegal: foreign content', "Côte d'Ivoire: foreign content", 'Median of 80 TiVA economies', 'Median of 8 Sub-Saharan economies in TiVA']

## s5-forward-foreign-industries
- section 5 | type table | rubric ['5.3'] | script analysis/s5/sectors.py
- title: Where Senegal's forward participation goes: foreign exporting industries that carry Senegalese value added, 2022 (OECD TiVA)
- units: percent of Senegal's gross exports and USD million (current)
- source: OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's value added travels onward mostly inside other countries' exports of precious and non-ferrous metals (2.12% of Senegal's gross exports), food, beverages and tobacco (1.65%) and chemicals (1.58%). These eight foreign industries carry 50.1% of Senegal's 18.5% forward participation.
- note: TiVA's FEXGR_DVA by industry splits Senegal's forward participation by the industry of the FOREIGN exporter that embodies Senegalese value added, not by Senegal's own industry (OECD coverage workbook: 'VA source country, exporting industry'). So this table says inside which foreign industries' exports Senegal's value added travels. It cannot say which Senegalese industry is upstream (the World Bank sector forwardness chart does that). USD values = share x Senegal's gross exports, since TiVA publishes no DVX level.
- columns: ['Foreign exporting industry (TiVA)', "Senegalese value added carried, % of Senegal's gross exports", 'USD million']
  - row: ['Precious and non-ferrous metals', 2.12, 139.8]
  - row: ['Food, beverages and tobacco', 1.65, 109.0]
  - row: ['Chemicals', 1.58, 104.4]
  - row: ['Coke and refined petroleum', 0.87, 57.5]
  - row: ['Textiles, apparel and leather', 0.82, 54.2]
  - row: ['Manufacture of computer, electronic and optical products', 0.77, 50.6]
  - row: ['Wholesale and retail trade', 0.75, 49.3]
  - row: ['Basic iron and steel', 0.72, 47.4]
  - row: ['All foreign industries', 18.53, 1221.7]

## s5-forwardness-country
- section 5 | type line | rubric ['5.3', 'G2'] | script analysis/s5/sources.py
- title: Upstream or downstream? World Bank forwardness index for Senegal and Côte d'Ivoire on two input-output tables
- x_label: Year
- y_label: Forwardness index, -1 (downstream) to 1 (upstream)
- units: index from -1 to 1
- rank: {"global": 47, "global_n": 80, "regional": 8, "regional_n": 8, "year": 2022, "index": "World Bank forwardness, OECD tables (1 = most upstream)"}
- source: World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: On the OECD tables Senegal's forwardness is negative in 28 of 28 years (-0.15 in 2022), so it leans downstream, processing imported inputs. On the Eora tables it is positive in 26 of 26 years (0.46 in 2015), which would say upstream. In the overlap year 2015 the two readings are -0.12 and 0.46. We follow the OECD reading, our main source: downstream-leaning, ranked 47 of 80 economies worldwide and 8 of 8 Sub-Saharan economies on forwardness in 2022 (1 = most upstream). Côte d'Ivoire is at 0.22 on the OECD tables.
- note: World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. The World Bank applies the same formula to two sets of input-output tables: the OECD inter-country tables behind TiVA, and the Eora26 tables. For Senegal the sign flips with the table, so the upstream-or-downstream verdict depends on the data source, not the formula. The OECD-based result is our main reading, because OECD TiVA is the main value chain source on this site. Rank among the 80 economies on the OECD tables in 2022: Senegal 47 of 80 worldwide and 8 of 8 in Sub-Saharan Africa (1 = most upstream). Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted.
- series: ['Senegal: OECD tables (1995-2022)', 'Senegal: Eora tables (1990-2015)', "Côte d'Ivoire: OECD tables (1995-2022)", "Côte d'Ivoire: Eora tables (1990-2015)"]

## s5-forwardness-sectors
- section 5 | type bar | rubric ['5.3', '5.4'] | script analysis/s5/sectors.py
- title: Upstream or downstream by sector: World Bank forwardness index, Senegal, 2022 (OECD tables)
- x_label: Exporting sector (sectors with at least 1.0% of Senegal's exports)
- y_label: Forwardness index, -1 (downstream) to 1 (upstream)
- units: index from -1 to 1
- source: World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Of Senegal's 19 export sectors with at least 1.0% of exports in 2022, 10 lean upstream (forwardness above 0), led by mining of metal ores (0.76), 8 lean downstream, led by accommodation and food service activities (-0.97), and 1 sits in the middle (0.0 when rounded). Mining of metal ores sits upstream (0.76): its ore is processed and re-exported by others. Refined petroleum (-0.73) and food processing (-0.56) sit downstream, because they process imported crude and farm inputs. Chemicals sit in the middle at 0.0.
- note: World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. Computed by the World Bank from the OECD inter-country input-output tables (the same tables behind TiVA), traced in Senegal's exporting sector. Only the 19 sectors with at least 1.0% of Senegal's exports are shown, ordered from most upstream to most downstream. A sector leans upstream when its index is above 0 and downstream when it is below 0, read at two decimals. An index that rounds to 0.00 sits in the middle. Country-wide forwardness is -0.15 in 2022. The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
- series: ['Forwardness']

## s5-participation-sen-civ
- section 5 | type line | rubric ['5.2', '5.3'] | script analysis/s5/tiva.py
- title: GVC participation, backward vs forward, Senegal and Côte d'Ivoire, 1995-2022 (OECD TiVA)
- x_label: Year
- y_label: Percent of gross exports
- units: percent of gross exports
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: In 2022 Senegal's backward participation was 27.0% of gross exports and its forward participation 18.5%, so total GVC participation was 45.5% (from 36.0% in 1995). Backward exceeds forward in 28 of 28 years, which points downstream in the OECD data, while Côte d'Ivoire has backward above forward in 14 of 28 years.
- note: Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation. TiVA publishes both shares directly (EXGR_FVA and FEXGR_DVA). Backward above forward points downstream, forward above backward points upstream. Ghana and Mali are not in TiVA (see the Eora charts). No GVC source reaches the oil and gas years: TiVA ends in 2022, Eora's table estimates end in 2015, and first oil from Sangomar came in June 2024. Nothing here shows the effect of oil on Senegal's value-chain position.
- series: ['Senegal: backward', 'Senegal: forward', "Côte d'Ivoire: backward", "Côte d'Ivoire: forward"]

## s5-rank-table
- section 5 | type table | rubric ['5.1', '5.2', 'G2'] | script analysis/s5/tiva.py
- title: GVC participation ranks, 2022 (OECD TiVA, 1 = highest)
- units: percent of gross exports and rank
- rank: {"global": 54, "global_n": 80, "regional": 4, "regional_n": 8, "year": 2022, "index": "GVC participation (OECD TiVA)"}
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: On total GVC participation Senegal ranks 54 of 80 economies worldwide and 4 of 8 Sub-Saharan economies in 2022 (1 = highest). It ranks 42 of 80 economies worldwide and 1 of 8 Sub-Saharan economies on backward participation and 51 of 80 economies worldwide and 7 of 8 Sub-Saharan economies on forward participation. Côte d'Ivoire ranks 67 of 80 economies worldwide and 7 of 8 Sub-Saharan economies on participation.
- note: Rank 1 = highest value among the 80 TiVA economies, or among the 8 Sub-Saharan economies in TiVA. A high rank on backward participation means more foreign content, which is not better or worse in itself. Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation.
- columns: ['Measure', 'Senegal, %', 'Senegal global rank (of 80)', 'Senegal Sub-Saharan rank (of 8)', "Côte d'Ivoire, %", "Côte d'Ivoire global rank (of 80)", "Côte d'Ivoire Sub-Saharan rank (of 8)", 'Median of 80 TiVA economies, %', 'Median of 8 Sub-Saharan economies, %']
  - row: ['Backward (foreign value added in own exports)', 27.0, '42 of 80', '1 of 8', 16.2, '60 of 80', '4 of 8', 27.4, 13.4]
  - row: ["Forward (own value added in others' exports)", 18.5, '51 of 80', '7 of 8', 22.3, '39 of 80', '6 of 8', 21.6, 30.7]
  - row: ['Total GVC participation', 45.5, '54 of 80', '4 of 8', 38.5, '67 of 80', '7 of 8', 50.1, 44.9]

## s5-sectors-foreign-content
- section 5 | type bar | rubric ['5.4', '5.1'] | script analysis/s5/sectors.py
- title: Export share and foreign content of Senegal's top 10 export industries, 2022 (OECD TiVA)
- x_label: Exporting industry (TiVA)
- y_label: Percent
- units: percent (of Senegal's exports, and of the industry's own exports)
- source: OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- takeaway: Foreign content varies widely across Senegal's big export industries: 68.2% in coke and refined petroleum but 8.2% in crop and animal production. The largest industry, food, beverages and tobacco, has 25.3% foreign content, close to the economy-wide 27.0%.
- note: Industries ordered by their share of Senegal's gross exports in 2022. The two bars have different denominators: the first is the industry's share of all Senegalese exports, the second is the foreign share inside that industry's own exports. Economy-wide foreign content is 27.0%. A refinery that imports crude and exports fuel shows high foreign content, a mine that digs and ships ore shows low foreign content.
- series: ["Share of Senegal's gross exports, %", "Foreign value added, % of the industry's exports"]

## s5-sectors-table
- section 5 | type table | rubric ['5.4', '5.1'] | script analysis/s5/sectors.py
- title: Senegal's top 10 export industries and their foreign content, 2022 (OECD TiVA)
- units: percent of gross exports and USD million (current)
- source: OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), goods exports by exporter, HS chapter and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's three largest export industries in 2022 are food, beverages and tobacco (19.1% of exports, 25.3% foreign content), chemicals (13.6%, 25.9% foreign) and wholesale and retail trade (9.4%, 16.6% foreign). Among industries with at least 1.0% of exports, foreign content is highest in coke and refined petroleum (68.2%) and lowest in crop and animal production (8.2%), against 27.0% for the whole economy.
- note: TiVA's 50 base industries, exporting industry of Senegal, partner World. Share of exports = the industry's gross exports over Senegal's total gross exports. Foreign content = the industry's foreign value added over its own gross exports (EXGR_FVA share). The top 10 industries cover 78.2% of exports. Cross-check of one surprise we found when reviewing the TiVA data: TiVA puts basic iron and steel at 2.8% of Senegal's exports, while CEPII BACI shows HS 72-73 iron and steel at 2.9% of goods exports in 2022, so the industry is real and the two sources agree in size (TiVA USD 184 million vs BACI USD 204 million). The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
- columns: ['Industry (TiVA code)', "Share of Senegal's exports 2022, %", 'Share in 1995, %', "Foreign content of the industry's exports 2022, %", 'Exports 2022, USD million', 'Domestic value added 2022, USD million']
  - row: ['Food, beverages and tobacco (C10T12)', 19.1, 12.8, 25.3, 1260.0, 941.0]
  - row: ['Chemicals (C20)', 13.6, 8.2, 25.9, 895.0, 663.0]
  - row: ['Wholesale and retail trade (G)', 9.4, 10.2, 16.6, 617.0, 514.0]
  - row: ['Coke and refined petroleum (C19)', 9.3, 9.2, 68.2, 616.0, 196.0]
  - row: ['Professional, scientific and technical services (M)', 7.6, 7.9, 23.7, 499.0, 381.0]
  - row: ['Mining of metal ores (B07)', 6.0, 3.8, 14.2, 393.0, 337.0]
  - row: ['Crop and animal production (A01)', 4.9, 5.1, 8.2, 322.0, 296.0]
  - row: ['Textiles, apparel and leather (C13T15)', 2.9, 3.2, 16.1, 192.0, 161.0]
  - row: ['Basic iron and steel (C241_2431)', 2.8, 1.0, 17.3, 184.0, 153.0]
  - row: ['Telecommunications (J61)', 2.8, 8.8, 25.6, 181.0, 135.0]
  - row: ['All industries (_T)', 100.0, 100.0, 27.0, 6593.0, 4813.0]

## s5-sources-disagree
- section 5 | type table | rubric ['5.3', 'G6'] | script analysis/s5/sources.py
- title: The sources disagree on Senegal's position: four readings in 2015 and the latest OECD-based readings
- units: percent of gross exports, index from -1 to 1
- source: OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07 | approved | manifest=yes
- source: World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07 | approved | manifest=yes
- takeaway: Total participation differs by 7.3 points across sources (36.5% in TiVA, 43.8% in Eora, 2015), but the split flips: the OECD-based readings put backward above forward (20.0% vs 16.5%, forwardness -0.12), so Senegal leans downstream, while the Eora-based readings put forward above backward (11.8% vs 32.0%, forwardness 0.46), which would say upstream. Eora covers only 50.4% of Senegal's WDI exports against 80.2% for TiVA, so we trust the OECD reading.
- note: 2015 is the last year covered by all four readings (Eora's table estimates stop there). Backward/forward (TiVA, Eora) and pure backward/pure forward (World Bank) are different formulas, so compare rows within one method. The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family. World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. 'Source exports as % of WDI' = the source's gross exports over WDI exports of goods and services: a low value means the source misses much of the country's trade. The World Bank's OECD-table export total for Senegal is 94.6% of TiVA's own in 2022 (94.8% in 2015), a second small gap to keep in mind. The OECD-based readings are the main ones on this site, and Senegal is never called upstream from Eora alone.
- columns: ['Source (method)', 'Input-output table', 'Year', 'Backward or pure backward, % of exports', 'Forward or pure forward, % of exports', 'Total participation or GVC-related trade, % of exports', 'Forwardness (-1 to 1)', 'Verdict', 'Source exports as % of WDI exports']
  - row: ['OECD TiVA 2025 (FVA and DVX shares)', 'OECD ICIO', 2015, 20.0, 16.5, 36.5, '-', 'backward above forward: leans downstream', 80.2]
  - row: ['UNCTAD-Eora (FVA and DVX shares)', 'Eora26', 2015, 11.8, 32.0, 43.8, '-', 'forward above backward: leans upstream', 50.4]
  - row: ['World Bank GVC (Borin-Mancini)', 'OECD ICIO', 2015, 15.4, 11.9, 29.8, -0.12, 'forwardness below 0: leans downstream', 76.0]
  - row: ['World Bank GVC (Borin-Mancini)', 'Eora26', 2015, 7.6, 22.8, 32.8, 0.46, 'forwardness above 0: leans upstream', 65.1]
  - row: ['OECD TiVA 2025 (FVA and DVX shares)', 'OECD ICIO', 2022, 27.0, 18.5, 45.5, '-', 'backward above forward: leans downstream', 88.9]
  - row: ['World Bank GVC (Borin-Mancini)', 'OECD ICIO', 2022, 19.6, 13.9, 37.2, -0.15, 'forwardness below 0: leans downstream', 84.1]

## s5-ssa-participation
- section 5 | type bar | rubric ['5.2', 'G2'] | script analysis/s5/tiva.py
- title: GVC participation of the 8 Sub-Saharan economies in TiVA, 2022
- x_label: Measure
- y_label: Percent of gross exports
- units: percent of gross exports
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Among the 8 Sub-Saharan economies in TiVA, Senegal ranks 4 of 8 on total participation (45.5%) in 2022, 1 of 8 on backward and 7 of 8 on forward (1 = highest). The regional leader on participation is Democratic Republic of the Congo (61.3%), and the median of all 80 TiVA economies is 50.1%.
- note: Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation. Countries are ordered by total participation. TiVA 2025 covers 80 economies, of which 8 are in Sub-Saharan Africa (World Bank region list), so regional ranks are 'of 8'. Ghana and Mali are not in TiVA. The highest forward shares in the group are Nigeria (47.8%) and Democratic Republic of the Congo (42.1%): raw-material exporters score high on forward participation because their output is an input to other countries' exports.
- series: ['Democratic Republic of the Congo', 'Nigeria', 'South Africa', 'Senegal', 'Cameroon', 'Angola', "Côte d'Ivoire", 'Sao Tome and Principe', 'Median of 80 TiVA economies']

## s5-value-added-vs-gross
- section 5 | type stacked_bar | rubric ['5.1'] | script analysis/s5/tiva.py
- title: Senegal's gross exports split into domestic and foreign value added, 1995-2022 (OECD TiVA)
- x_label: Year
- y_label: USD million, current prices
- units: USD million (current)
- source: OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: In 2022 Senegal exported USD 6,593 million gross, but only USD 4,813 million (73.0%) was value created in Senegal. The other 27.0% (USD 1,780 million) was foreign value added, imported inputs re-exported inside Senegal's products. Gross exports grew 6.4 times since 1995 and the foreign share moved from 23.4% to 27.0%.
- note: Gross exports = domestic value added (EXGR_DVA) + foreign value added (EXGR_FVA), total economy, partner World. Gross exports count imported inputs again each time they cross a border, so domestic value added is the better measure of what Senegal earns from exporting (Oct 15 lecture). TiVA's gross exports cover goods and services and run below WDI exports of goods and services (see s5-export-coverage). No GVC source reaches the oil and gas years: TiVA ends in 2022, Eora's table estimates end in 2015, and first oil from Sangomar came in June 2024. Nothing here shows the effect of oil on Senegal's value-chain position.
- series: ['Domestic value added in exports', 'Foreign value added in exports']

## s5-wb-sectors-table
- section 5 | type table | rubric ['5.4', '5.3'] | script analysis/s5/sectors.py
- title: Most GVC-integrated sectors of Senegal, 2022 (World Bank GVC database, OECD tables)
- units: USD million (current), percent of sector exports, index from -1 to 1
- source: World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: By value, Senegal's most GVC-integrated sectors in 2022 are manufacture of coke and refined petroleum products (USD 430 million of GVC-related trade, 62.7% of its exports), manufacture of chemicals and chemical products (USD 366 million, 39.4%) and manufacture of food products, beverages and tobacco products (USD 266 million, 24.9%), together 45.8% of Senegal's GVC-related trade. As a share of the sector's own exports the most integrated are mining of metal ores (68.4%) and manufacture of coke and refined petroleum products (62.7%). Economy-wide, 37.2% of exports are GVC-related.
- note: GVC-related trade = exports that cross at least two borders (Borin and Mancini method, WDR 2020). Pure backward = made with imported inputs and sold to the final buyer. Pure forward = purely domestic value added that the buyer processes and exports again. Two-sided = made with imported inputs and re-exported by the buyer. World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. 'Leans' reads the index at two decimals: above 0 upstream, below 0 downstream, and 0.00 in the middle. Sectors with at least 1.0% of Senegal's exports, ordered by GVC-related trade in USD. The World Bank's export total for Senegal on these tables runs below TiVA's own (see s5-sources-disagree). The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
- columns: ['Sector (World Bank, OECD tables, 2022)', "Share of Senegal's exports, %", 'GVC-related trade, USD million', 'GVC-related trade, % of sector exports', 'Pure backward, %', 'Pure forward, %', 'Two-sided, %', 'Forwardness (-1 to 1)', 'Leans']
  - row: ['Manufacture of coke and refined petroleum products', 11.0, 430.0, 62.7, 50.8, 5.0, 6.8, -0.73, 'downstream']
  - row: ['Manufacture of chemicals and chemical products', 14.9, 366.0, 39.4, 17.3, 17.1, 4.9, 0.0, 'in the middle']
  - row: ['Manufacture of food products, beverages and tobacco products', 17.1, 266.0, 24.9, 18.8, 4.9, 1.2, -0.56, 'downstream']
  - row: ['Mining of metal ores', 5.9, 253.0, 68.4, 4.3, 56.4, 7.6, 0.76, 'upstream']
  - row: ['Professional, scientific and technical activities', 8.4, 203.0, 38.6, 16.6, 17.3, 4.7, 0.02, 'upstream']
  - row: ['Wholesale and retail trade', 9.8, 140.0, 22.8, 10.4, 11.0, 1.5, 0.03, 'upstream']
  - row: ['Agriculture and hunting', 4.1, 62.0, 24.3, 5.5, 17.5, 1.3, 0.5, 'upstream']
  - row: ['Land transport and transport via pipelines', 2.1, 58.0, 43.9, 22.6, 15.2, 6.1, -0.17, 'downstream']
  - row: ['Manufacture of other non-metallic mineral products', 2.2, 55.0, 40.7, 36.7, 2.5, 1.5, -0.84, 'downstream']
  - row: ['Telecommunications', 1.8, 54.0, 47.0, 32.0, 9.3, 5.6, -0.48, 'downstream']
  - row: ['Manufacture of basic iron and steel', 2.8, 52.0, 29.9, 10.9, 16.5, 2.6, 0.19, 'upstream']
  - row: ['Warehousing and support activities for transportation', 1.6, 48.0, 48.4, 18.3, 22.3, 7.9, 0.08, 'upstream']
  - row: ['Manufacture of basic precious and other non-ferrous metals', 1.3, 46.0, 54.3, 11.3, 34.5, 8.5, 0.43, 'upstream']
  - row: ['Other mining and quarrying', 1.8, 36.0, 31.8, 7.6, 21.8, 2.4, 0.45, 'upstream']
  - row: ['Manufacture of textiles, wearing apparel, leather and related products', 2.8, 31.0, 17.9, 13.3, 3.9, 0.6, -0.52, 'downstream']
  - row: ['Accommodation and food service activities', 2.1, 25.0, 19.0, 18.8, 0.2, 0.1, -0.97, 'downstream']
  - row: ['Manufacture of furniture', 1.3, 24.0, 29.7, 12.8, 14.3, 2.6, 0.05, 'upstream']
  - row: ['Administrative and support service activities', 1.2, 21.0, 27.7, 11.1, 14.4, 2.2, 0.12, 'upstream']
  - row: ['Financial and insurance activities', 1.1, 21.0, 30.0, 14.1, 13.2, 2.7, -0.03, 'downstream']
  - row: ['Whole economy', 100.0, 2321.0, 37.2, 19.6, 13.9, 3.6, -0.15, 'downstream']

## s6-debt-share-stock
- section 6 | type line | rubric ['6.5'] | script analysis/s6/instruments.py
- title: Debt share of the inward FDI stock, 2003-2024
- subtitle: Intercompany debt as a share of equity plus debt in the inward direct investment position
- x_label: Year (end of year)
- y_label: Intercompany debt, % of inward FDI position
- units: percent of the inward direct investment position
- source: IMF International Investment Position, direct investment positions by instrument (api.imf.org, IIP 13.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/IIP/13.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_P+L_P.D_F+D_F5+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: international investment position annex (PDF p.64) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Intercompany debt rose from 11.6% of Senegal's inward FDI stock at the end of 2015 to 73.7% at the end of 2024, above every peer's latest figure (Côte d'Ivoire 43.8% in 2024, Ghana 20.6% in 2025, Mali 42.3% in 2023). Most of the foreign stake in Senegal is now loans to be repaid, so inflows fall once projects start producing, as BCEAO reports for 2024.
- note: Debt share = intercompany debt / (equity + intercompany debt) in the inward direct investment position, end of year. Senegal: IMF IIP to 2021, IMF DIP official totals for 2022 (in 2021 the DIP gives 55.7% against the IIP's 55.7%), BCEAO's annex for 2023 and 2024. BCEAO's position totals are larger than equity plus debt by up to 207.3 billion CFA francs, a gap BCEAO does not explain, so the share uses equity plus debt. Peers: IMF IIP, years as reported.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali']

## s6-fdi-motives
- section 6 | type table | rubric ['6.5', '6.3'] | script analysis/s6/sectors.py
- title: What foreign firms are looking for in Senegal
- subtitle: Our reading of BCEAO's 2024 sector split and the 2019-2023 build-up
- units: percent of 2024 FDI debt inflows
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: FDI debt inflows by sector, financial account text (PDF p.44) and chart 22 (PDF p.45) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2021: summary and financial account text (PDF p.17 and p.42) | https://www.bceao.int/sites/default/files/2023-01/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202021%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2022: summary and financial account text (PDF p.16 and p.41) | https://www.bceao.int/sites/default/files/2024-05/BDP%20SENEGAL-2022.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Balance of Payments statistics, direct investment flows by instrument (api.imf.org, BOP 21.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/BOP/21.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_NFA_T+L_NIL_T+NNAFANIL_T.D_F+D_F5+D_F5A+D_F5B+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2021: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.28) | https://www.bceao.int/sites/default/files/2023-09/Rapport%20annuel%20de%20la%20balance%20des%20paiements%20et%20de%20la%20position%20ext%C3%A9rieure%20globale%20r%C3%A9gionales%20-%202021.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2022: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.31) | https://www.bceao.int/sites/default/files/2024-08/Rapport-sur-la-balance-des-paiements-regionale-2022.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2023: section 2.3.1, inward FDI stock by sector and by instrument (PDF p.27) | https://cofeb.bceao.int/sites/default/files/2025-10/Rapport_sur_la_Balance_des_Paiements_Regionale_au_titre_de_l-annee_2023.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2024: section 2.3.1, the same paragraph, which repeats the end-2023 shares (PDF p.27) | https://www.bceao.int/sites/default/files/inline-files/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%20R%C3%A9gionales%20-%202024_1.pdf | 2026-11-25 | approved | manifest=yes
- takeaway: Foreign firms in Senegal are mainly resource-seeking, with a market-seeking second leg: extractives took 41.6% of 2024 FDI debt inflows and the oil and gas build-up was financed by parent-company loans, while telecoms, construction and energy, which sell to Senegal's own market, took 37.8%. Nothing in the data shows the export-platform FDI of the Costa Rica and Intel case.
- note: The motive for each sector is our grouping of BCEAO's sector names, not BCEAO's. Resource-seeking firms go where the oil, gas or ore is. Market-seeking firms (horizontal multinationals) produce in Senegal to sell there. Efficiency-seeking firms (vertical multinationals) move one stage of production to cut costs and export. Shares are of BCEAO's 2024 FDI debt inflows into Senegal (1,694.6 billion CFA francs, 84.2% of gross FDI inflows), the only sector split. Equity is not split by sector. One year of sector flows is a thin base, so the debt and investor-country evidence carries much of the argument.
- columns: ['Motive (class concept)', "Sectors in BCEAO's 2024 split", 'Share of 2024 FDI debt inflows, %', 'Evidence']
  - row: ['Resource-seeking (oil, gas and minerals)', 'Hydrocarbons, mining', '41.6', "Intercompany debt was more than half of FDI inflows every year since 2019, and BCEAO says the loans went mostly to oil and gas projects (BCEAO 2021 report, PDF p.17). BCEAO links 2024 extractive flows to the Boto mine and the Grand Tortue Ahmeyim field. In Senegal's own reports, holdings recorded under the United Kingdom and Australia rose fastest from 2019 to 2022, and the Netherlands and Mauritius, not listed separately in 2019, held large stakes by 2022. Across the WAEMU bloc, extractive industries rose from 35.7% of the inward FDI stock at the end of 2021 to 52.6% at the end of 2023."]
  - row: ['Market-seeking (horizontal FDI, selling in Senegal)', 'Telecommunications services, construction, energy', '37.8', 'These sectors mostly sell to buyers in Senegal. BCEAO links telecoms to the national digital strategy (BCEAO 2024 report, PDF p.44) and also names banks and hotels (BCEAO 2022 report, PDF p.41).']
  - row: ['Unclear', 'Industry', '13.1', 'BCEAO does not say whether these plants sell at home or export, and its chart calls the sector industry and others, so we do not assign a motive.']
  - row: ['Efficiency-seeking (vertical FDI, an export platform as with Intel in Costa Rica)', 'None named', 'not identified', "No sector in BCEAO's list points to foreign firms using Senegal as a low-cost base to export."]
  - row: ['Not assigned to a motive', 'Fishing, services', '7.6', "These two sectors appear only in BCEAO's chart, not in the report's text, which our grouping follows, so we leave them unassigned."]

## s6-flows-by-sector
- section 6 | type bar | rubric ['6.3', '6.5'] | script analysis/s6/sectors.py
- title: Where FDI debt inflows went in 2024: intercompany loans by sector
- subtitle: Share of the 1,694.6 billion CFA francs of FDI debt inflows, 84.2% of gross FDI inflows. The only sector split for Senegal
- x_label: Sector (BCEAO's names)
- y_label: Share of 2024 FDI debt inflows, %
- units: percent of FDI debt inflows in 2024
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: FDI debt inflows by sector, financial account text (PDF p.44) and chart 22 (PDF p.45), and the annex table of direct investment flows (PDF p.56-57) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US dollar, period average) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: In 2024, hydrocarbons (24.0%) and telecoms (20.9%) took the largest shares of FDI debt inflows, the loans foreign parent companies made to their Senegalese affiliates. Extractives (hydrocarbons and mining) took 41.6% and sectors that sell to Senegal's own market (telecoms, construction and energy) 37.8%.
- note: FDI debt inflows are loans from foreign parent companies and other firms in the same group to their Senegalese affiliates, net of repayments. BCEAO splits the 2024 total across eight sectors, in billions of CFA francs: hydrocarbons 406.3, telecommunications services 354.8, mining 298.1, industry 222.1, construction 159.5, energy 125.7, fishing 94.4, services 33.7. They add up to 1,694.6 billion (2,794.8 million US dollars at WDI's 2024 rate), the same as the debt line of BCEAO's annex, which was 84.2% of gross FDI inflows (2,012.3 billion). Equity, the rest of FDI, is not split by sector. BCEAO's text (BCEAO 2024 report, PDF p.44) calls the six largest net FDI flows, but with fishing and services they add up to the debt total, not to net FDI (1,963.1 billion), so the shares here are of debt inflows. The fishing and services figures appear only in BCEAO's chart 22 (PDF p.45), a picture read by eye and checked against the total. BCEAO's chart calls industry 'industry and others'. This is one year of flows, not the stock. No source publishes Senegal's FDI stock by sector, inward or outward. We searched BCEAO's balance of payments reports for Senegal (2019-2022 and 2024) and for the WAEMU bloc (2021-2024), BCEAO's study of FDI in WAEMU over 2000-2011, the OECD's FDI statistics by industry, the IMF's direct investment positions (formerly CDIS) and UNCTADstat (BCEAO's 2023 report for Senegal could not be downloaded). BCEAO links the extractive flows to the Boto mine and the Grand Tortue Ahmeyim field and the telecoms flows to the national digital strategy (BCEAO 2024 report, PDF p.44).
- series: ['Senegal, 2024 FDI debt inflows']

## s6-greenfield-ma-peers
- section 6 | type table | rubric ['6.4'] | script analysis/s6/greenfield.py
- title: Greenfield against M&A, Senegal and peers, 2016-2025
- subtitle: Totals over ten years: announced greenfield projects and net cross-border M&A sales
- units: number of projects or deals, million current US dollars, percent of GDP
- rank: {"global": 37, "global_n": 142, "regional": 16, "regional_n": 41, "year": "2016-2025", "index": "Announced greenfield value, % of GDP (1 = highest)"}
- source: UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 17: number of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab17.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 05: value of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab05.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 07: number of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab07.xlsx | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Over 2016-2025 announced greenfield projects in Senegal were worth 3.6% of GDP, the second highest of the four countries shown, which ranks 37 of 142 worldwide and 16 of 41 in Sub-Saharan Africa. Each peer also had more greenfield projects than net acquisitions.
- note: Sums over 2016-2025. Greenfield value % of GDP = announced greenfield value over the sum of WDI GDP for the same years, only for economies with GDP in every year. Net M&A can be negative when foreign owners sell more than foreign buyers buy. Sub-Saharan Africa sums the World Bank's Sub-Saharan economies in the UNCTAD tables. Announced projects are plans, not money spent. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
- columns: ['Economy', 'Greenfield projects (number)', 'Greenfield value, million US$', 'Greenfield value, % of GDP', 'Net M&A deals (number)', 'Net M&A value, million US$', 'Greenfield projects per net M&A deal']
  - row: ['Senegal', '134', '9,519', '3.6', '17', '596', '7.9']
  - row: ["Côte d'Ivoire", '270', '11,640', '1.7', '24', '-44', '11.2']
  - row: ['Ghana', '333', '30,719', '4.1', '13', '-95', '25.6']
  - row: ['Mali', '21', '2,199', '1.0', '9', '-12', '2.3']
  - row: ['Sub-Saharan Africa (48 economies)', '5,328', '537,328', '', '806', '27,466', '6.6']

## s6-greenfield-ma
- section 6 | type bar | rubric ['6.4'] | script analysis/s6/greenfield.py
- title: Greenfield projects and cross-border acquisitions in Senegal, 2003-2025
- subtitle: Announced greenfield project value and net cross-border M&A sales, million US dollars
- x_label: Year
- y_label: Value, million current US dollars
- units: million current US dollars
- source: UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 17: number of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab17.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 05: value of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab05.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 07: number of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab07.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: Foreign firms enter Senegal mainly by building new operations: over 2016-2025, 134 announced greenfield projects worth 9.5 billion US dollars against 17 net acquisitions worth 0.6 billion. The largest greenfield year was 2019 (2,112 million).
- note: Greenfield: capital spending announced for new foreign projects in Senegal (UNCTAD, based on fDi Markets). Announcements may be delayed, scaled down or cancelled. M&A: completed purchases of Senegalese firms by foreign buyers, net of sales by foreign owners. Neither is balance of payments FDI and the two are not added. Net M&A was positive in only five of the 23 years (2007, 2013, 2020-2021 and 2024) and negative in 2010 and 2016. In 2003, 2005, 2008, 2014, 2018-2019, 2022 and 2025 UNCTAD counts net deals but records no value for them. Over 2016-2025 there were 134 greenfield projects and 17 net M&A deals.
- series: ['Announced greenfield projects (value)', 'Net cross-border M&A sales (value)']

## s6-inflows-by-instrument
- section 6 | type stacked_bar | rubric ['6.1', '6.5'] | script analysis/s6/instruments.py
- title: Senegal's FDI inflows by instrument, 2003-2024
- subtitle: New equity, reinvested earnings and intercompany debt, million US dollars
- x_label: Year
- y_label: FDI inflows, million current US dollars
- units: million current US dollars
- source: IMF Balance of Payments statistics, direct investment flows by instrument (api.imf.org, BOP 21.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/BOP/21.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_NFA_T+L_NIL_T+NNAFANIL_T.D_F+D_F5+D_F5A+D_F5B+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: annex tables of direct investment flows (PDF p.56-57) and financial account text (PDF p.44) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US dollar, period average) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2019: financial account text (PDF p.38) | https://www.bceao.int/sites/default/files/2020-12/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%20-%202019.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2020: summary and financial account text (PDF p.16 and p.44) | https://www.bceao.int/sites/default/files/2022-05/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%202020.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2021: summary and financial account text (PDF p.17 and p.42) | https://www.bceao.int/sites/default/files/2023-01/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202021%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2022: summary and financial account text (PDF p.16 and p.41) | https://www.bceao.int/sites/default/files/2024-05/BDP%20SENEGAL-2022.pdf | 2026-11-07 | approved | manifest=yes
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- takeaway: Intercompany debt was 3.8% of Senegal's FDI inflows over 2003-2014, but more than half in every year since 2019, peaking at 88.2% in 2023 and still 84.2% in 2024. From 2019 to 2023 parent companies lent 11.1 billion US dollars to their Senegalese affiliates against 1.6 billion of new equity, and BCEAO says the loans went mostly to oil and gas projects.
- note: Direct investment liabilities (inflows) by instrument, million US dollars. 2003-2023: IMF balance of payments. 2024: BCEAO's 2024 report annex (PDF p.56-57), converted from CFA francs at WDI's official rate (606.35 CFA francs per dollar in 2024). For 2023 the two sources agree: BCEAO's total converts to 4,790.0 million against the IMF's 4,790.0 million. Intercompany debt is loans between a foreign parent and its Senegalese affiliate. A negative bar is a net repayment. Where the loans went, in BCEAO's words: subsidiaries of multinationals in gold and oil exploration and production (BCEAO 2019 report, PDF p.38), oil and gas projects (BCEAO 2020 report, PDF p.16), mostly oil and gas projects (BCEAO 2021 report, PDF p.17), hydrocarbon projects, with direct investment also in banks, hotels and mining (BCEAO 2022 report, PDF p.16 and p.41). The 2024 report says debt inflows fell after the 2023 peak as production started and repayment of the Sangomar project's debt began (BCEAO 2024 report, PDF p.44). No split exists yet for 2025. IMF totals for 2003-2011 differ from UNCTAD's, which the GDP chart uses.
- series: ['New equity', 'Reinvested earnings', 'Intercompany debt']

## s6-inflows-gdp
- section 6 | type line | rubric ['6.1'] | script analysis/s6/inflows.py
- title: FDI inflows relative to GDP, 2003-2025 (2025 preliminary)
- subtitle: UNCTAD inflows over World Bank GDP, Senegal against peers and Sub-Saharan Africa
- x_label: Year
- y_label: FDI inflows, % of GDP
- units: percent of GDP
- rank: {"global": 8, "global_n": 144, "regional": 4, "regional_n": 40, "year": 2024, "index": "FDI inflows, % of GDP (1 = highest)"}
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, BX.KLT.DINV.CD.WD (FDI net inflows, BoP, current US$, used only as a cross-check) | https://api.worldbank.org/v2/en/indicator/BX.KLT.DINV.CD.WD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- takeaway: FDI inflows into Senegal averaged 1.6% of GDP in 2003-2014, then rose to a peak of 15.6% in 2023 and fell to 10.3% in 2024. Over 2015-2024 they averaged 6.9% of GDP, against 1.9% for Sub-Saharan Africa, and in 2024 Senegal ranked 8 of 144 worldwide and 4 of 40 in Sub-Saharan Africa.
- note: FDI inflows are UNCTAD's directional inward FDI flows in current US dollars (new equity, reinvested earnings and intercompany loans, net of repayments), divided by World Bank WDI GDP in current US dollars. Every share of GDP in this section uses WDI GDP. Sub-Saharan Africa is the sum of inflows over the sum of GDP of the World Bank's Sub-Saharan economies with both figures (45 of 48 in 2024, 45 in 2025). 2025 values are preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Senegal's 2025 value, 36.6 million US dollars or 0.10% of GDP, is also unexplained: UNCTAD and WDI agree on it, but the IMF's Regional Economic Outlook puts Senegal's 2025 net FDI at 3.3% of GDP. UNCTAD publishes its own % of GDP with a different GDP. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2024. The gap is largest in 2023 (15.6% on WDI GDP against 13.7% in UNCTAD). In 2003-2011 UNCTAD's US dollar inflows for Senegal differ from WDI's balance of payments figures (by up to 123.4 million in 2005). In 2012-2025 they agree (within 0.1%). Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
- series: ['Senegal', 'Senegal, 2025 preliminary', "Côte d'Ivoire", "Côte d'Ivoire, 2025 preliminary", 'Ghana', 'Ghana, 2025 preliminary', 'Mali', 'Mali, 2025 preliminary', 'Benin', 'Benin, 2025 preliminary', 'Burkina Faso', 'Burkina Faso, 2025 preliminary', 'Guinea-Bissau', 'Guinea-Bissau, 2025 preliminary', 'Niger', 'Niger, 2025 preliminary', 'Togo', 'Togo, 2025 preliminary', 'Cabo Verde', 'Cabo Verde, 2025 preliminary', 'The Gambia', 'The Gambia, 2025 preliminary', 'Guinea', 'Guinea, 2025 preliminary', 'Liberia', 'Liberia, 2025 preliminary', 'Nigeria', 'Nigeria, 2025 preliminary', 'Sierra Leone', 'Sierra Leone, 2025 preliminary', 'Sub-Saharan Africa (sum of economies)', 'Sub-Saharan Africa (sum of economies), 2025 preliminary']
- preliminary_x: [2025]

## s6-inflows-usd
- section 6 | type stacked_bar | rubric ['6.1'] | script analysis/s6/inflows.py
- title: FDI inflows into Senegal, 2003-2025, million US dollars
- subtitle: 2025 is preliminary and unexplained
- x_label: Year
- y_label: FDI inflows, million current US dollars
- units: million current US dollars
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- takeaway: Inflows grew from 52.5 million US dollars in 2003 to 4,790.0 million in 2023, then fell 31% to 3,318.7 million in 2024. The preliminary 2025 figure is only 36.6 million and should not be read as a trend until BCEAO confirms it.
- note: UNCTAD inward FDI flows, current US dollars. The two series never overlap, so the bars are not stacked on each other. Each year is one bar. 2025 is preliminary. UNCTAD and WDI both show 36.6 million US dollars for 2025, while the IMF's Regional Economic Outlook has net FDI of 3.3% of GDP. BCEAO's balance of payments report for 2025 was not on its site when we downloaded its 2024 report (2026-11-07). BCEAO says repayment of the debt that financed the Sangomar oil project began in 2024 (BCEAO 2024 report, PDF p.44). Repayments to parent companies count as negative FDI, which could explain a low 2025 figure, but no approved source says so yet.
- series: ['Senegal, final data', 'Senegal, 2025 preliminary']
- preliminary_x: [2025]

## s6-inward-stock-gdp
- section 6 | type line | rubric ['6.2'] | script analysis/s6/sources.py
- title: Inward FDI stock relative to GDP, 2003-2025 (2025 preliminary)
- subtitle: UNCTAD inward stock over World Bank GDP, end of year
- x_label: Year (end of year)
- y_label: Inward FDI stock, % of GDP
- units: percent of GDP
- rank: {"global": 35, "global_n": 144, "regional": 10, "regional_n": 41, "year": 2024, "index": "Inward FDI stock, % of GDP (1 = highest)"}
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: The stock of foreign direct investment in Senegal reached 64.1% of GDP at the end of 2024, up from 19.3% in 2015, and ranks 35 of 144 worldwide and 10 of 41 in Sub-Saharan Africa. Sub-Saharan Africa's was 37.9%.
- note: UNCTAD inward FDI stock (positions at the end of the year, at book value), current US dollars, over WDI GDP. Sub-Saharan Africa is the sum over the sum for the World Bank's Sub-Saharan economies with both figures. Stocks from different publishers differ: for the end of 2022 UNCTAD has 13,184.3 million US dollars for Senegal, Senegal's own report to the IMF 12,074.4 million. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2025. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Book value misses know-how, brands and technology, so the stock understates what foreign firms bring. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
- series: ['Senegal', 'Senegal, 2025 preliminary', "Côte d'Ivoire", "Côte d'Ivoire, 2025 preliminary", 'Ghana', 'Ghana, 2025 preliminary', 'Mali', 'Mali, 2025 preliminary', 'Benin', 'Benin, 2025 preliminary', 'Burkina Faso', 'Burkina Faso, 2025 preliminary', 'Guinea-Bissau', 'Guinea-Bissau, 2025 preliminary', 'Niger', 'Niger, 2025 preliminary', 'Togo', 'Togo, 2025 preliminary', 'Cabo Verde', 'Cabo Verde, 2025 preliminary', 'The Gambia', 'The Gambia, 2025 preliminary', 'Guinea', 'Guinea, 2025 preliminary', 'Liberia', 'Liberia, 2025 preliminary', 'Nigeria', 'Nigeria, 2025 preliminary', 'Sierra Leone', 'Sierra Leone, 2025 preliminary', 'Sub-Saharan Africa (sum of economies)', 'Sub-Saharan Africa (sum of economies), 2025 preliminary']
- preliminary_x: [2025]

## s6-outflows-gdp
- section 6 | type line | rubric ['6.7'] | script analysis/s6/outward.py
- title: Senegal's FDI outflows relative to GDP, 2003-2025 (2025 preliminary)
- subtitle: UNCTAD outflows over World Bank GDP
- x_label: Year
- y_label: FDI outflows, % of GDP
- units: percent of GDP
- rank: {"global": 71, "global_n": 124, "regional": 11, "regional_n": 31, "year": "2015-2024", "index": "FDI outflows, % of GDP, ten-year average (1 = highest)"}
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's FDI outflows averaged 0.36% of GDP over 2015-2024, against 0.32% for Sub-Saharan Africa, and were 81.0 million US dollars in 2024, only 2.4% of that year's inflows. The ten-year average ranks 71 of 124 worldwide and 11 of 31 in Sub-Saharan Africa.
- note: UNCTAD outward FDI flows (new investment abroad by Senegalese firms, net of disinvestment), current US dollars, over WDI GDP. Yearly outflows are small and swing, so the rank uses the 2015-2024 average (economies with all ten years). In 2024 alone Senegal ranked 81 of 131 worldwide and 17 of 35 in Sub-Saharan Africa. UNCTAD's published % of GDP is within 0.05 points of ours in every year. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
- series: ['Senegal', 'Senegal, 2025 preliminary', "Côte d'Ivoire", "Côte d'Ivoire, 2025 preliminary", 'Ghana', 'Ghana, 2025 preliminary', 'Mali', 'Mali, 2025 preliminary', 'Benin', 'Benin, 2025 preliminary', 'Burkina Faso', 'Burkina Faso, 2025 preliminary', 'Guinea-Bissau', 'Guinea-Bissau, 2025 preliminary', 'Niger', 'Niger, 2025 preliminary', 'Togo', 'Togo, 2025 preliminary', 'Cabo Verde', 'Cabo Verde, 2025 preliminary', 'The Gambia', 'The Gambia, 2025 preliminary', 'Guinea', 'Guinea, 2025 preliminary', 'Liberia', 'Liberia, 2025 preliminary', 'Nigeria', 'Nigeria, 2025 preliminary', 'Sierra Leone', 'Sub-Saharan Africa (sum of economies)', 'Sub-Saharan Africa (sum of economies), 2025 preliminary']
- preliminary_x: [2025]

## s6-outward-destinations
- section 6 | type bar | rubric ['6.6'] | script analysis/s6/outward.py
- title: Where Senegal invests abroad: Senegal's report (end-2022) and partners' reports (end-2024)
- subtitle: Outward direct investment position by destination economy, million US dollars
- x_label: Destination economy (immediate)
- y_label: Outward FDI position, million current US dollars
- units: million current US dollars
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 13: value of announced greenfield FDI projects by source | https://unctad.org/system/files/non-official-document/wir26_tab13.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 16: number of announced greenfield FDI projects by source | https://unctad.org/system/files/non-official-document/wir26_tab16.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 06: value of net cross-border M&A purchases by economy of purchaser | https://unctad.org/system/files/non-official-document/wir26_tab06.xlsx | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 08: number of net cross-border M&A purchases by economy of purchaser | https://unctad.org/system/files/non-official-document/wir26_tab08.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's outward FDI is mostly regional: in its own 2022 report, 80% is in Sub-Saharan Africa and 61% in WAEMU or ECOWAS countries, led by Burkina Faso, the Seychelles and Cabo Verde. Partners' reports for 2024 put France, Mali and Guinea first, and of these only France is missing from Senegal's own report. No source says which sectors the money goes to.
- note: IMF DIP outward positions by destination. Official: Senegal's own report, latest end-2022, total 925.5 million US dollars. Derived: what each destination economy reports as investment from Senegal, end-2024, total 1,157.9 million, missing destinations that keep figures confidential (Argentina, Australia, Belgium, Switzerland, Czechia, Hong Kong (China), Hungary, Lithuania, Romania, Singapore, Sweden, Uganda and the United States). WAEMU and ECOWAS membership is for the year shown (config/peers.json). Of the eight largest destinations in the partners' reports, Senegal's own report does not list France, Niger, Portugal, Zambia and Mauritius. No source splits Senegal's outward FDI by sector. We searched BCEAO's balance of payments reports for Senegal (2019-2022 and 2024) and for the WAEMU bloc (2021-2024), BCEAO's study of FDI in WAEMU over 2000-2011, the OECD's FDI statistics by industry, the IMF's direct investment positions (formerly CDIS) and UNCTADstat. Over 2016-2025 Senegalese firms announced 12 greenfield projects abroad worth 75.0 million US dollars and made 4 net cross-border acquisitions worth 43.3 million (UNCTAD), but these tables give no sector by country either.
- series: ["Senegal's own report, end-2022", "Partners' reports (derived), end-2024"]

## s6-outward-stock-gdp
- section 6 | type line | rubric ['6.7', '6.6'] | script analysis/s6/outward.py
- title: Senegal's outward FDI stock relative to GDP, 2003-2025 (2025 preliminary)
- subtitle: UNCTAD outward stock over World Bank GDP, end of year
- x_label: Year (end of year)
- y_label: Outward FDI stock, % of GDP
- units: percent of GDP
- rank: {"global": 86, "global_n": 129, "regional": 12, "regional_n": 32, "year": 2024, "index": "Outward FDI stock, % of GDP (1 = highest)"}
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal does invest abroad, but little: its outward FDI stock was 3.5% of GDP at the end of 2024 (1,110.9 million US dollars), against an inward stock of 64.1%. It ranks 86 of 129 worldwide and 12 of 32 in Sub-Saharan Africa.
- note: UNCTAD outward FDI stock (what Senegalese firms own abroad, at book value), current US dollars, over WDI GDP. For the end of 2022 UNCTAD has 990.9 million US dollars and Senegal's own report to the IMF 925.5 million. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2025. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
- series: ['Senegal', 'Senegal, 2025 preliminary', "Côte d'Ivoire", "Côte d'Ivoire, 2025 preliminary", 'Ghana', 'Ghana, 2025 preliminary', 'Mali', 'Mali, 2025 preliminary', 'Benin', 'Benin, 2025 preliminary', 'Burkina Faso', 'Burkina Faso, 2025 preliminary', 'Guinea-Bissau', 'Guinea-Bissau, 2025 preliminary', 'Niger', 'Niger, 2025 preliminary', 'Togo', 'Togo, 2025 preliminary', 'Cabo Verde', 'Cabo Verde, 2025 preliminary', 'The Gambia', 'The Gambia, 2025 preliminary', 'Guinea', 'Guinea, 2025 preliminary', 'Liberia', 'Liberia, 2025 preliminary', 'Nigeria', 'Nigeria, 2025 preliminary', 'Sub-Saharan Africa (sum of economies)', 'Sub-Saharan Africa (sum of economies), 2025 preliminary']
- preliminary_x: [2025]

## s6-rank-exclusions
- section 6 | type table | rubric ['6.1'] | script analysis/s6/ranks.py
- title: The rank rule: who is left out of the FDI ranks, and why
- subtitle: Financial centres and investment hubs named by UNCTAD, and economies under the population cut
- units: list of economies
- source: UNCTAD World Investment Report 2019: annex table 1 note a, regional investment hubs, conduits | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, chapter I: conduit flows through major European financial centres, the United Kingdom as a hub | https://unctad.org/system/files/official-document/wir2026_ch01_en.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: The rule matters for Senegal's world rank: in 2024 it moves Senegal on FDI inflows from 20 of 192 to 8 of 144 worldwide, because 12 economies above it, such as the Cayman Islands, Guyana, Hong Kong (China) and Luxembourg, are small or named financial centres. In Sub-Saharan Africa its place does not change (4 of 45 for all economies, 4 of 40 under the rule).
- note: FDI into financial centres and tiny economies is mostly money passing through holding companies, or one project that swamps a small GDP, so ranking Senegal against them says little. We use only centres that UNCTAD itself names in the World Investment Report files we downloaded, and each name was checked on the cited page. 15 of the 24 named centres also fall under the population cut. Other places sometimes called financial centres stay in the ranks unless an approved source names them. Every rank in this section is also shown for all economies, so the effect of the rule is visible.
- columns: ['Economy', 'ISO3', 'In our ranks?', 'Reason', 'Source']
  - row: ['Anguilla', 'AIA', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Antigua and Barbuda', 'ATG', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Aruba', 'ABW', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['The Bahamas', 'BHS', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Barbados', 'BRB', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['British Virgin Islands', 'VGB', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Cayman Islands', 'CYM', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Curacao', 'CUW', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Dominica', 'DMA', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Grenada', 'GRD', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Montserrat', 'MSR', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['St. Kitts and Nevis', 'KNA', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['St. Lucia', 'LCA', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['St. Vincent and the Grenadines', 'VCT', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Sint Maarten', 'SXM', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Turks and Caicos Islands', 'TCA', 'left out', "UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals", 'UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230']
  - row: ['Netherlands', 'NLD', 'left out', "UNCTAD names it as a regional investment hub, a gateway for other countries' investment", 'UNCTAD World Investment Report 2019, chapter I, PDF p.44']
  - row: ['Luxembourg', 'LUX', 'left out', "UNCTAD names it as a regional investment hub, a gateway for other countries' investment", 'UNCTAD World Investment Report 2019, chapter I, PDF p.44']
  - row: ['Hong Kong (China)', 'HKG', 'left out', "UNCTAD names it as a regional investment hub, a gateway for other countries' investment", 'UNCTAD World Investment Report 2019, chapter I, PDF p.44']
  - row: ['Singapore', 'SGP', 'left out', "UNCTAD names it as a regional investment hub, a gateway for other countries' investment", 'UNCTAD World Investment Report 2019, chapter I, PDF p.44']
  - row: ['Mauritius', 'MUS', 'left out', 'UNCTAD says it plays the regional hub role in Africa, on a smaller scale', 'UNCTAD World Investment Report 2019, chapter I, PDF p.45']
  - row: ['Cyprus', 'CYP', 'left out', 'UNCTAD names it as an important conduit for FDI from third countries', 'UNCTAD World Investment Report 2019, chapter II, PDF p.73']
  - row: ['Switzerland', 'CHE', 'left out', 'UNCTAD names it when it strips conduit flows through major European financial centres', 'UNCTAD World Investment Report 2026, chapter I, PDF p.5']
  - row: ['Ireland', 'IRL', 'left out', 'UNCTAD names it when it strips conduit flows through major European financial centres', 'UNCTAD World Investment Report 2026, chapter I, PDF p.5']
  - row: ['United Kingdom', 'GBR', 'kept in', 'UNCTAD calls it both a large market and an investment hub. Kept in the ranks because it is a large market, not only a hub', 'UNCTAD World Investment Report 2026, chapter I, PDF p.18']
  - row: ['Every economy with fewer than 1 million people', '', 'left out', 'World Bank WDI population in the rank year. In 2024, 41 economies with inflow and GDP data fall under the cut', 'World Bank WDI, SP.POP.TOTL']

## s6-rank-table
- section 6 | type table | rubric ['6.1', '6.7', '6.2', '6.4'] | script analysis/s6/ranks.py
- title: Senegal's FDI ranks, worldwide and in Sub-Saharan Africa
- subtitle: 1 = the highest value relative to GDP, always of N economies with data
- units: rank of N (1 = highest), value in percent of GDP
- rank: {"global": 8, "global_n": 144, "regional": 4, "regional_n": 40, "year": 2024, "index": "FDI inflows, % of GDP (1 = highest)"}
- source: UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07 | approved | manifest=yes
- takeaway: Relative to GDP, Senegal is in the top ten of FDI destinations worldwide under our rule: 3 of 145 in 2023 (2 of 41 in Sub-Saharan Africa) and 8 of 144 in 2024 (4 of 40). As an investor abroad it is in the lower half, 86 of 129 worldwide and 12 of 32 in Sub-Saharan Africa on its outward stock.
- note: Every value is UNCTAD's US dollar figure (greenfield: UNCTAD's announced project value) over World Bank WDI GDP. 'Our rule' leaves out economies with fewer than 1 million people in the rank year and the 24 financial centres and investment hubs UNCTAD names (rank rule table). In 2024 the rule removes 48 of the 192 economies with data (41 for population, 7 more as named financial centres). 'All economies' keeps everyone with data, World Bank aggregates aside. N changes with data coverage: fewer economies have 2025 GDP, and fewer report outward FDI. 2025 values are preliminary, so the 2025 row and the 2016-2025 average are shown only next to their final-data versions.
- columns: ['Measure (1 = highest)', 'Year or period', 'Senegal, % of GDP', 'Rank worldwide, our rule', 'Rank in Sub-Saharan Africa, our rule', 'Rank worldwide, all economies', 'Rank in Sub-Saharan Africa, all economies']
  - row: ['FDI inflows, % of GDP', '2024', '10.3', '8 of 144', '4 of 40', '20 of 192', '4 of 45']
  - row: ['FDI inflows, % of GDP (peak year)', '2023', '15.6', '3 of 145', '2 of 41', '9 of 193', '2 of 46']
  - row: ['FDI inflows, % of GDP (2025 preliminary)', '2025', '0.10', '127 of 142', '36 of 40', '163 of 182', '41 of 45']
  - row: ['FDI inflows, % of GDP, average without the preliminary year', '2015-2024', '6.9', '8 of 143', '3 of 40', '24 of 189', '5 of 45']
  - row: ['FDI inflows, % of GDP, average including preliminary 2025', '2016-2025', '6.7', '11 of 141', '5 of 40', '25 of 180', '7 of 45']
  - row: ['Inward FDI stock, % of GDP', '2024', '64.1', '35 of 144', '10 of 41', '66 of 191', '13 of 46']
  - row: ['Announced greenfield value, % of GDP', '2016-2025', '3.6', '37 of 142', '16 of 41', '47 of 178', '18 of 46']
  - row: ['Outward FDI stock, % of GDP', '2024', '3.5', '86 of 129', '12 of 32', '116 of 168', '14 of 35']
  - row: ['FDI outflows, % of GDP, average', '2015-2024', '0.36', '71 of 124', '11 of 31', '91 of 161', '12 of 35']

## s6-stock-by-source
- section 6 | type bar | rubric ['6.2'] | script analysis/s6/sources.py
- title: Who holds FDI in Senegal: Senegal's report (end-2022) and partners' reports (end-2024)
- subtitle: Inward direct investment position by immediate investor economy, million US dollars
- x_label: Investor economy (immediate investor)
- y_label: Inward FDI position, million current US dollars
- units: million current US dollars
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: OECD FDI statistics (BMD4), OECD reporters' positions in Senegal | https://sdmx.oecd.org/public/rest/data/OECD.DAF.INV,DSD_FDI@DF_FDI_CTRY_IND_SUMM,1.0/.LE_FA_F+LE_FA_F5+LE_FA_FL+T_FA_F+T_FA_F5A+T_FA_F5B+T_FA_FL.USD_EXC......SEN...A.?dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2019: regional investment hubs (PDF p.44-45) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: In Senegal's own report for 2022, the United Kingdom (19.9%), Australia (17.2%), France (15.1%) and the Netherlands (9.7%) held the most FDI, and 17.4% was not attributed to any economy. Partners' reports for 2024 put France (55.2%) and Mauritius (19.5%) first, but the United Kingdom keeps its figure confidential and Australia reports only 0.6 million US dollars.
- note: Official data are what Senegal's central bank reports about foreign money invested in Senegal. Derived (mirror) data flip the view: the IMF adds up what every other country says its own companies have invested in Senegal. Senegal's own reports stop at 2022 and skip 2013 and 2015, so the latest view is the derived one. It misses investors whose home countries keep the figure confidential (Austria, Belgium, Switzerland, Estonia, the United Kingdom, Hong Kong (China), Japan and Sweden in 2024). Both views record the immediate investor, the company that holds the shares, not the ultimate owner. UNCTAD names the Netherlands and Mauritius as regional investment hubs (UNCTAD World Investment Report 2019, PDF p.44-45), so money recorded under them may come from firms based elsewhere. The chart shows the top 8 economies of each view. A missing bar means that view has no figure for the economy: it is not listed, or its figure is confidential. A figure of zero shows as a '0' at the axis: Indonesia reports zero for the end of 2024.
- series: ["Senegal's own report, end-2022", "Partners' reports (derived), end-2024"]

## s6-stock-source-mirror
- section 6 | type table | rubric ['6.2'] | script analysis/s6/sources.py
- title: The same stock seen from both sides, end-2022
- subtitle: Senegal's report against each investor economy's own report, million US dollars
- units: million current US dollars
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: OECD FDI statistics (BMD4), OECD reporters' positions in Senegal | https://sdmx.oecd.org/public/rest/data/OECD.DAF.INV,DSD_FDI@DF_FDI_CTRY_IND_SUMM,1.0/.LE_FA_F+LE_FA_F5+LE_FA_FL+T_FA_F+T_FA_F5A+T_FA_F5B+T_FA_FL.USD_EXC......SEN...A.?dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07 | approved | manifest=yes
- source: UNCTAD World Investment Report 2019: regional investment hubs (PDF p.44-45) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: For the end of 2022, Senegal records 12,074.4 million US dollars of FDI but its partners report only 4,540.2 million. Of the three largest investors in Senegal's report, the United Kingdom and Australia keep their figures confidential, and the Netherlands reports 18.1 million against Senegal's 1,171.0 million, a gap that fits UNCTAD's description of it as an investment hub.
- note: Both columns are IMF DIP for the end of 2022: official (reported by Senegal) and derived (reported by each partner). 'Confidential' means the partner reports a figure but does not publish it. 'Not reported' means no figure. A 0.0 is a reported zero, not a small figure rounded down: Indonesia reports zero for the end of 2022. The two sides can differ because of confidentiality, different valuation, and because a firm may route its stake through a holding company in a third economy. Senegal's 2022 report is its latest.
- columns: ['Investor economy', "Senegal's report, end-2022", "Investor economy's report, end-2022", "Senegal's figure relative to the partner's"]
  - row: ['United Kingdom', '2,405.0', 'confidential', '']
  - row: ['Australia', '2,075.4', 'confidential', '']
  - row: ['France', '1,818.2', '2,141.5', '0.8 times']
  - row: ['Netherlands (UNCTAD-named hub)', '1,171.0', '18.1', '64.6 times']
  - row: ['Mauritius (UNCTAD-named hub)', '540.6', '1,011.0', '0.5 times']
  - row: ['China', '183.0', '176.8', '1.0 times']
  - row: ['Indonesia', '144.2', '0.0', '']
  - row: ['United States', '142.1', '37.0', '3.8 times']
  - row: ["Côte d'Ivoire", '108.0', '184.5', '0.6 times']
  - row: ['Nigeria', '75.7', '175.1', '0.4 times']
  - row: ['Spain', '33.6', '171.7', '0.2 times']
  - row: ['Canada', 'not listed', '162.5', '']
  - row: ['Morocco', '117.2', '154.4', '0.8 times']
  - row: ['Total, all economies', '12,074.4', '4,540.2', '2.7 times']

## s6-stock-source-trend
- section 6 | type line | rubric ['6.2', '6.5'] | script analysis/s6/sources.py
- title: Senegal's inward FDI stock by investor economy, 2011-2022
- subtitle: Senegal's own reports to the IMF, the 5 largest investors at the end of 2022
- x_label: Year (end of year)
- y_label: Inward FDI position, million current US dollars
- units: million current US dollars
- source: IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- takeaway: France's holdings grew from 546 million US dollars in 2011 to 1,818 million in 2022, but its share fell from 44.5% to 15.1%. During the debt-financed oil and gas build-up from 2019 to 2022, the United Kingdom's holdings rose from 769 to 2,405 million and Australia's from 60 to 2,075 million, and the Netherlands and Mauritius, not listed separately in 2019, reached 1,171 and 541 million.
- note: IMF DIP, official data reported by Senegal, by immediate investor. Senegal did not report for 2013 and 2015, so the lines break there. In the years it reported, an economy with no point was not listed separately, and a point at zero is a figure Senegal reported as zero (Australia in 2011-2012 and the Netherlands in 2012). Shares are of the total for all economies (1,227.4 million US dollars in 2011, 12,074.4 million in 2022).
- series: ['United Kingdom', 'Australia', 'France', 'Netherlands', 'Mauritius', 'Not specified, incl. confidential']

## s6-waemu-stock-by-sector
- section 6 | type stacked_bar | rubric ['6.3', '6.5'] | script analysis/s6/sectors.py
- title: WAEMU's inward FDI stock by sector, end-2021 to end-2023: the bloc, not Senegal
- subtitle: Share of the inward FDI stock of the eight WAEMU members together. BCEAO does not split it by member, and no source gives Senegal's own stock by sector
- x_label: End of year
- y_label: Share of WAEMU's inward FDI stock, %
- units: percent of the WAEMU inward FDI stock
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2021: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.28) | https://www.bceao.int/sites/default/files/2023-09/Rapport%20annuel%20de%20la%20balance%20des%20paiements%20et%20de%20la%20position%20ext%C3%A9rieure%20globale%20r%C3%A9gionales%20-%202021.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2022: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.31) | https://www.bceao.int/sites/default/files/2024-08/Rapport-sur-la-balance-des-paiements-regionale-2022.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2023: section 2.3.1, inward FDI stock by sector and by instrument (PDF p.27) | https://cofeb.bceao.int/sites/default/files/2025-10/Rapport_sur_la_Balance_des_Paiements_Regionale_au_titre_de_l-annee_2023.pdf | 2026-11-25 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2024: section 2.3.1, the same paragraph, which repeats the end-2023 shares (PDF p.27) | https://www.bceao.int/sites/default/files/inline-files/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%20R%C3%A9gionales%20-%202024_1.pdf | 2026-11-25 | approved | manifest=yes
- takeaway: Across the WAEMU bloc, extractive industries rose from 35.7% of the inward FDI stock at the end of 2021 to 52.6% at the end of 2023, ahead of financial intermediation, insurance and pensions (16.9%) and manufacturing (8.6%). This is the bloc, not Senegal, which received 50.2% of the bloc's gross FDI inflows in 2021 and 48.1% in 2022.
- note: BCEAO's regional balance of payments reports give the inward FDI stock of the eight WAEMU members together by sector, as shares at the end of each year. They do not split it by member, so this is the bloc, not Senegal. Senegal received 50.2% of the bloc's gross FDI inflows in 2021 and 48.1% in 2022, so the bloc's recent mix leans on Senegal's, but it is not the same. BCEAO names five sectors for end-2021 and seven for end-2023. Transport and construction are named only from end-2023, and before that they sit inside other sectors. Other sectors (not named by BCEAO) is 100 minus the named shares, so it is not the same group every year. BCEAO's 2024 edition repeats every end-2023 share, sectors and the equity and debt split alike, so end-2024 is left out as a likely copy, not new data. Intercompany debt rose from 38.1% of the bloc's stock at the end of 2021 to 49.9% at the end of 2023.
- series: ['Extractive industries', 'Financial intermediation, insurance and pensions', 'Manufacturing', 'Trade (commerce)', 'Transport', 'Communication', 'Construction', 'Other sectors (not named by BCEAO)']

## s7-agreements
- section 7 | type table | rubric ['7.2'] | script analysis/s7/agreements.py
- title: Senegal's trade agreements: partners, dates and scope
- units: dates, counts and DESTA flags
- PENDING_CLEARANCE: ['G1.9']
- source: DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), list of treaties | https://www.designoftradeagreements.org/media/filer_public/5e/11/5e11943b-8871-4e8b-bcb2-8188aa83969c/desta_list_of_treaties_02_03.csv | 2026-11-07 | approved | manifest=yes
- source: DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), depth indices | https://www.designoftradeagreements.org/media/filer_public/0c/64/0c64ec71-5728-409f-91d8-64c324bf4400/desta_indices_version_02_03.csv | 2026-11-07 | approved | manifest=yes
- source: DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), content coding | https://www.designoftradeagreements.org/media/filer_public/53/af/53af422c-29b0-48f9-bf1c-3537f5c028d4/desta_version_02_03.csv | 2026-11-07 | approved | manifest=yes
- source: DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), explanatory notes on the indices | https://www.designoftradeagreements.org/media/filer_public/bd/45/bd45e689-0b6b-451c-bfc4-064305541d1e/explanatory_notes_indices_final.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Preferential Trade Arrangements database, Senegal as beneficiary | https://ptadb.wto.org/Country.aspx?code=686 | 2026-11-07 | approved | manifest=yes
- source: WTO, least-developed countries page | https://www.wto.org/english/thewto_e/whatis_e/tif_e/org7_e.htm | 2026-11-07 | approved | manifest=yes
- source: AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07 | pending | manifest=yes
- source: African Union, AfCFTA status list (signature, ratification, deposit) | https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf | 2026-11-07 | pending | manifest=yes
- source: Federal Register notice on the AGOA extension | https://www.govinfo.gov/content/pkg/FR-2026-09-18/pdf/2026-19191.pdf | 2026-11-07 | pending | manifest=yes
- source: USTR notice in the Federal Register, AGOA designations for 2026 | https://www.govinfo.gov/content/pkg/FR-2026-06-30/pdf/2026-13177.pdf | 2026-11-07 | pending | manifest=yes
- takeaway: Senegal is a party to 3 agreements in force: WAEMU and ECOWAS, both customs unions covering goods, and the AfCFTA, the only one whose text also covers services and investment (DESTA depth 5 of 7, against 3 for WAEMU and 2 for ECOWAS). So far it trades under the two West African ones, but not yet under the AfCFTA (pending clearance). It has no reciprocal deal with the EU or the US and relies on one-way preferences instead, because the West Africa EPA is not in force.
- note: Every DESTA v2.3 (Sept 2025) base treaty that includes Senegal (18 treaties), plus two one-way preference schemes, which are not PTAs because Senegal gives nothing back. Dates: WTO RTA database where it has the agreement, otherwise DESTA's year. Scope uses DESTA's depth flags, which count a topic only when the text has a substantive provision on it. So 'goods only' for WAEMU and ECOWAS means no substantive services or investment chapter, although DESTA's detailed coding finds some services and investment language. Depth adds 7 such flags (full free trade, services, investment, standards, public procurement, competition, intellectual property). AfCFTA's depth is our own calculation, applying DESTA's published rule to DESTA's coding, so it is not an official DESTA value. The WTO notification of AfCFTA covers goods only. DESTA and the WTO list still show Burkina Faso, Mali and Niger in ECOWAS, so membership after 29 January 2025 comes from the BCEAO chronology. Partner counts for WAEMU and ECOWAS are current members, others are the largest member list DESTA records. The African Economic Community treaty is a framework treaty, so it is listed but not counted among the agreements in force. Status as of 7 November 2026.
- columns: ['Agreement', 'Type', 'Partners', 'Signed', 'In force', 'Scope (DESTA)', 'Depth (DESTA, 0 to 7)', 'Status in 2026']
  - row: ['West African Economic and Monetary Union', 'Customs union', '7 other WAEMU members', '10 January 1994', '1 August 1994 (treaty), 1 January 2000 (customs union)', 'Goods only. Also standards and competition', '3', 'In force. 8 members, all on the CFA franc (BCEAO)']
  - row: ['Economic Community of West African States (ECOWAS), revised treaty', 'Customs union', '11 other ECOWAS members since 29 January 2025', '24 July 1993', '23 August 1995', 'Goods only. Also standards', '2', 'In force. 12 members after Burkina Faso, Mali and Niger left on 29 January 2025 (BCEAO chronology)']
  - row: ['African Continental Free Trade Area (AfCFTA)', 'Free trade area', '53 other African signatories', '21 March 2018', '30 May 2019', 'Goods, services and investment. Also standards and intellectual property', '5 (derived, not an official DESTA value)', 'In force. Senegal is a party (WTO). Senegal ratified on 12 March 2019 but has not yet put its tariff schedule into national law, so it does not yet trade under AfCFTA preferences (AU, AfCFTA Secretariat) (pending clearance)']
  - row: ['African Economic Community', 'Customs union as its goal (DESTA)', '51 other African states', '1991', '1994', 'Goods only. Also standards', '2', 'Framework treaty in force since 12 May 1994 (UNCTAD). Listed, not counted as a working trade agreement here']
  - row: ['EC West African States EPA', 'Not coded', '42 other parties (the EU and West African states)', '2014', 'No date recorded', 'Not coded by DESTA', 'n/a', 'Not in force. Initialled on 30 June 2014, the WTO still lists it as under negotiation']
  - row: ['Cotonou Agreement', 'Partial scope (some goods)', '90 other parties (European Union and ACP states)', '2000', '2003', 'Goods and investment. Also standards', '2', 'One-way EU trade preferences ended on 31 December 2007 (WTO review). Successor Samoa Agreement signed, not in force (UNCTAD)']
  - row: ['Lome IV', 'Partial scope (some goods)', '79 other parties (EC and ACP states)', '1989', '1991', 'Goods, services and investment. Also competition', '3', 'Ended, followed by the Cotonou Agreement (DESTA)']
  - row: ['Lome III', 'Partial scope (some goods)', '74 other parties (EEC and ACP states)', '8 December 1984', '1 March 1986', 'Goods, services and investment. Also competition', '3', 'Inactive since 1 September 1991 (WTO)']
  - row: ['Lome II', 'Partial scope (some goods)', '66 other parties (EEC and ACP states)', '31 October 1979', '1 January 1981', 'Goods only', '0', 'Inactive since 1 March 1986 (WTO)']
  - row: ['Lome I', 'Partial scope (some goods)', '54 other parties (EEC and ACP states)', '28 February 1975', '1 April 1976', 'Goods only', '0', 'Inactive since 1 January 1981 (WTO)']
  - row: ['Yaounde II', 'Free trade area', '23 other parties (EEC and African states)', '29 July 1969', '1 January 1971', 'Goods only', '1', 'Inactive since 1 April 1976 (WTO)']
  - row: ['Yaounde I', 'Partial scope (some goods)', '23 other parties (EEC and African states)', '20 July 1963', '1 January 1964', 'Goods and investment', '1', 'Inactive since 1 January 1971 (WTO)']
  - row: ['Economic Community of West African States (ECOWAS)', 'Customs union', '14 other West African states', '1975', '1975', 'Goods only', '1', 'Replaced by the revised treaty, terminated 23 August 1995 (UNCTAD)']
  - row: ['West African Economic Community (CEAO)', 'Customs union', '6 other West African states', '1973', '1974', 'Goods only', '1', 'Historical, it succeeded UDEAO (BCEAO chronology)']
  - row: ['Customs and Economic Union of West African States (UDEAO)', 'Not coded', '6 other West African states', '1966', '1966', 'Not coded by DESTA', 'n/a', 'Historical (DESTA only)']
  - row: ['West African Customs Union (UDAO)', 'Not coded', '6 other West African states', '1959', 'No date recorded', 'Not coded by DESTA', 'n/a', 'Historical (DESTA only)']
  - row: ['Morocco Senegal', 'Partial scope (some goods)', 'Morocco', '1963', 'No date recorded', 'Goods only', '0', 'Status unclear, DESTA records no entry into force']
  - row: ['Senegal Tunisia', 'Not coded', 'Tunisia', '1962', 'No date recorded', 'Not coded by DESTA', 'n/a', 'Status unclear, DESTA records no entry into force']
  - row: ['EU Everything But Arms (part of the EU GSP)', 'One-way preference (not a PTA)', 'European Union', 'n/a', 'No end date listed (WTO preference database)', 'Goods, duty-free for all but arms', 'n/a', 'Senegal qualifies as a least developed country (WTO)']
  - row: ['US African Growth and Opportunity Act (AGOA)', 'One-way preference (not a PTA)', 'United States', 'n/a', '18 May 2000 (WTO record)', 'Goods, duty-free for eligible products', 'n/a', 'WTO still lists Senegal as a beneficiary (November 2026). USTR designated Senegal for 2026, and AGOA was extended to 31 December 2028 by Public Law 119-103 (pending clearance)']

## s7-bits-fdi-sources
- section 7 | type table | rubric ['7.5', '7.6'] | script analysis/s7/investment.py
- title: Do Senegal's biggest investors have a BIT? Top 10 sources of FDI stock, 2022
- units: US$ million, percent and treaty status
- source: IMF Direct Investment Positions (formerly CDIS), Senegal's inward positions by source economy | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07 | approved | manifest=yes
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- takeaway: Only 6 of Senegal's top 10 investor economies, holding 51% of its FDI stock, have a BIT in force. Australia, the second-largest source in 2022 with 17% of the stock, has no BIT, and neither do China and Indonesia.
- note: FDI stock by source economy as reported by Senegal itself to the IMF (official data, end 2022), from data/clean/fdi_by_source.csv, the file section 6 uses. Shares are of the total of 12,074 million US dollars, our calculation. 17% of the stock has no source economy (not specified or confidential). Sources are immediate investors, so a holding company in one country can channel money from another. BIT status from the UNCTAD IIA Navigator. Section 6 covers FDI itself, this table only asks whether the main investors are covered by a treaty.
- columns: ['Source economy', 'ISO3', 'Inward FDI stock from it, end 2022 (US$ million)', "Share of Senegal's inward FDI stock (%)", 'BIT with Senegal']
  - row: ['United Kingdom', 'GBR', '2,405', '19.9', 'In force since 1984']
  - row: ['Australia', 'AUS', '2,075', '17.2', 'No BIT']
  - row: ['France', 'FRA', '1,818', '15.1', 'In force since 2010']
  - row: ['Netherlands', 'NLD', '1,171', '9.7', 'In force since 1981']
  - row: ['Mauritius', 'MUS', '541', '4.5', 'In force since 2009']
  - row: ['China', 'CHN', '183', '1.5', 'No BIT']
  - row: ['Indonesia', 'IDN', '144', '1.2', 'No BIT']
  - row: ['United States', 'USA', '142', '1.2', 'In force since 1990']
  - row: ['India', 'IND', '138', '1.1', 'In force since 2009']
  - row: ['Morocco', 'MAR', '117', '1.0', 'Signed in 2001 and 2006, not in force']

## s7-bits-table
- section 7 | type table | rubric ['7.5'] | script analysis/s7/investment.py
- title: Senegal's bilateral investment treaties: 29 signed, 21 in force
- units: dates and years
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- source: World Bank country metadata (regions) via data/clean/regions.csv | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal has 21 BITs in force out of 29 signed. 10 of the 21 in force are with countries in the World Bank's Europe and Central Asia region, 11 were signed in 1997 or earlier, and Senegal has not signed a new BIT since 2015 (United Arab Emirates, not in force).
- note: Every bilateral investment treaty (BIT) the UNCTAD IIA Navigator lists for Senegal, saved on 8 November 2026. Morocco has 2 treaties, so the 29 BITs cover 28 partners. None has been terminated. Taiwan, China has no World Bank region. The WTO's last review counted 28 BITs signed and 16 in force in 2017 (WTO Trade Policy Review (2017), Senegal annex, para 2.28), but UNCTAD's current list dates all 21 entries into force to 2016 or earlier, so the gap reflects UNCTAD updating its records, not new treaties.
- columns: ['Partner', 'ISO3', 'World Bank region', 'Signed', 'In force since', 'Status', 'Years from signing to entry into force']
  - row: ['Canada', 'CAN', 'North America', '27 November 2014', '5 August 2016', 'In force', '1.7']
  - row: ['Turkiye', 'TUR', 'Europe & Central Asia', '15 June 2010', '17 July 2012', 'In force', '2.1']
  - row: ['India', 'IND', 'South Asia', '3 July 2008', '17 October 2009', 'In force', '1.3']
  - row: ['Spain', 'ESP', 'Europe & Central Asia', '22 November 2007', '4 February 2011', 'In force', '3.2']
  - row: ['France', 'FRA', 'Europe & Central Asia', '26 July 2007', '30 May 2010', 'In force', '2.8']
  - row: ['Mauritius', 'MUS', 'Sub-Saharan Africa', '14 March 2002', '14 October 2009', 'In force', '7.6']
  - row: ['Italy', 'ITA', 'Europe & Central Asia', '13 October 2000', '16 December 2008', 'In force', '8.2']
  - row: ['Malaysia', 'MYS', 'East Asia & Pacific', '10 February 1999', '24 October 2008', 'In force', '9.7']
  - row: ['South Africa', 'ZAF', 'Sub-Saharan Africa', '19 June 1998', '29 December 2010', 'In force', '12.5']
  - row: ['Qatar', 'QAT', 'Middle East, North Africa, Afghanistan & Pakistan', '10 June 1998', '9 January 2009', 'In force', '10.6']
  - row: ['Taiwan, China', 'TWN', 'No World Bank region', '24 October 1997', '17 May 1999', 'In force', '1.6']
  - row: ['Argentina', 'ARG', 'Latin America & Caribbean', '6 April 1993', '1 February 2010', 'In force', '16.8']
  - row: ['Korea, Rep.', 'KOR', 'East Asia & Pacific', '12 July 1984', '2 September 1985', 'In force', '1.1']
  - row: ['Tunisia', 'TUN', 'Middle East, North Africa, Afghanistan & Pakistan', '17 May 1984', '7 May 1985', 'In force', '1.0']
  - row: ['United States', 'USA', 'North America', '6 December 1983', '25 October 1990', 'In force', '6.9']
  - row: ['Romania', 'ROU', 'Europe & Central Asia', '19 June 1980', '20 May 1984', 'In force', '3.9']
  - row: ['United Kingdom', 'GBR', 'Europe & Central Asia', '7 May 1980', '9 February 1984', 'In force', '3.8']
  - row: ['Netherlands', 'NLD', 'Europe & Central Asia', '3 August 1979', '5 May 1981', 'In force', '1.8']
  - row: ['Sweden', 'SWE', 'Europe & Central Asia', '24 February 1967', '23 February 1968', 'In force', '1.0']
  - row: ['Germany', 'DEU', 'Europe & Central Asia', '24 January 1964', '16 January 1966', 'In force', '2.0']
  - row: ['Switzerland', 'CHE', 'Europe & Central Asia', '16 August 1962', '13 August 1964', 'In force', '2.0']
  - row: ['United Arab Emirates', 'ARE', 'Middle East, North Africa, Afghanistan & Pakistan', '22 October 2015', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Portugal', 'PRT', 'Europe & Central Asia', '25 January 2011', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Kuwait', 'KWT', 'Middle East, North Africa, Afghanistan & Pakistan', '25 July 2009', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Morocco', 'MAR', 'Middle East, North Africa, Afghanistan & Pakistan', '15 November 2006', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Mali', 'MLI', 'Sub-Saharan Africa', '12 April 2005', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Morocco', 'MAR', 'Middle East, North Africa, Afghanistan & Pakistan', '18 February 2001', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Egypt, Arab Rep.', 'EGY', 'Middle East, North Africa, Afghanistan & Pakistan', '5 March 1998', 'Not in force', 'Signed, not in force', 'n/a']
  - row: ['Syrian Arab Republic', 'SYR', 'Middle East, North Africa, Afghanistan & Pakistan', '14 November 1975', 'Not in force', 'Signed, not in force', 'n/a']

## s7-bits-timeline
- section 7 | type line | rubric ['7.5'] | script analysis/s7/investment.py
- title: Bilateral investment treaties signed and in force, 1962 to 2026
- x_label: Year
- y_label: Number of BITs (cumulative)
- units: count of treaties
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- takeaway: Senegal signed more BITs in the 2000s than in any other decade (9 of 29) and has signed none since 2015. The last one to enter into force was with Canada in 2016.
- note: Counts of BITs by year of signature and by year of entry into force, from the UNCTAD IIA Navigator list saved on 8 November 2026. No BIT has been terminated, so in-force counts never fall. The gap between the lines is treaties signed but never ratified (8 today). The median BIT in force took 2.8 years to go from signature to entry into force.
- series: ['Signed (cumulative)', 'In force (cumulative, by year of entry into force)']

## s7-bloc-members
- section 7 | type table | rubric ['7.3'] | script analysis/s7/agreements.py
- title: West African bloc membership and the common tariff, November 2026
- units: membership status and percent
- PENDING_CLEARANCE: ['G1.9']
- source: BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: African Union, AfCFTA status list (signature, ratification, deposit) | https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf | 2026-11-07 | pending | manifest=yes
- source: AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07 | pending | manifest=yes
- takeaway: 14 of these 15 countries apply the same 12.0% average tariff, including Burkina Faso, Mali and Niger, which left ECOWAS but stay in WAEMU. The exception is Cabo Verde (11.9%, 2024). Only Ghana and Nigeria, of these 15 West African countries, trade under the AfCFTA so far (pending clearance).
- note: WAEMU members from the BCEAO's member list, ECOWAS from the WTO RTA database less the three exits, which take effect on 29 January 2025 in the BCEAO chronology. AES = Alliance of Sahel States (BCEAO chronology). Tariffs are WTO tariff profile simple averages. AfCFTA stages are from the African Union status list (22 May 2026) and the AfCFTA Secretariat's tariff-offer tracker (September 2026). Status checked on 7 November 2026, as recorded in the clean files.
- columns: ['Country', 'ISO3', 'WAEMU', 'ECOWAS', 'AES', 'MFN applied tariff, simple average (%, year)', 'AfCFTA stage (AU and AfCFTA Secretariat) (pending clearance)']
  - row: ['Senegal', 'SEN', 'Member', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Benin', 'BEN', 'Member', 'Member', 'No', '12.0 (2025)', 'Signed, not ratified']
  - row: ['Burkina Faso', 'BFA', 'Member', 'Left on 29 January 2025', 'Member', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Cabo Verde', 'CPV', 'No', 'Member', 'No', '11.9 (2024)', 'Ratified, schedule not yet in national law']
  - row: ["Côte d'Ivoire", 'CIV', 'Member', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Ghana', 'GHA', 'No', 'Member', 'No', '12.0 (2025)', 'Trading under it']
  - row: ['Guinea', 'GIN', 'No', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Guinea-Bissau', 'GNB', 'Member', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Liberia', 'LBR', 'No', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Mali', 'MLI', 'Member', 'Left on 29 January 2025', 'Member', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Niger', 'NER', 'Member', 'Left on 29 January 2025', 'Member', '12.0 (2025)', 'Ratified, schedule not yet in national law']
  - row: ['Nigeria', 'NGA', 'No', 'Member', 'No', '12.0 (2024)', 'Trading under it']
  - row: ['Sierra Leone', 'SLE', 'No', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule in national law, not yet trading']
  - row: ['The Gambia', 'GMB', 'No', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule in national law, not yet trading']
  - row: ['Togo', 'TGO', 'Member', 'Member', 'No', '12.0 (2025)', 'Ratified, schedule not yet in national law']

## s7-bound-applied
- section 7 | type table | rubric ['7.1'] | script analysis/s7/tariffs.py
- title: Bound versus applied tariffs, Senegal and peers
- units: percent (shares of HS six-digit subheadings, or duty rates)
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Côte d'Ivoire | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/CI_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Ghana | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/GH_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Mali | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/ML_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal is the only one of the four with every tariff line bound, at no more than 30%. The common tariff's 35% top band therefore puts 10.8% of its agricultural and 0.5% of its non-agricultural subheadings above its own WTO ceiling.
- note: Bound duty = the ceiling a country promised in the WTO. Applied = what it charges today. Bound averages cover bound subheadings only, so they compare poorly across countries with different binding coverage. Applied rates above 15% are what the WTO calls international peaks (WTO Trade Policy Review (2017), WAEMU report, Table 3.7 notes). The 35% subheadings sit in the WTO's 25 to 50% applied range (2025), which in Senegal holds only the common tariff's top rate (see s7-cet-bands). Shares are pro rata shares of HS six-digit subheadings, and the WTO warns that bound and applied schedules use different nomenclatures. The WTO's last review counted 115 tariff lines applied above the binding (WTO Trade Policy Review (2017), Senegal annex, para 3.19).
- columns: ['Economy', 'ISO3', 'Subheadings with a WTO binding (%)', 'Bound duty, simple average (%)', 'Highest bound duty (%)', 'MFN applied duty, simple average 2025 (%)', 'Highest applied duty (%)', 'Applied subheadings above 15% (%)', 'What the binding means']
  - row: ['Senegal', 'SEN', 100.0, 30.0, 30.0, 12.0, 35.0, 38.6, "Every subheading has a WTO ceiling, at most 30%. The common tariff's 35% band breaks it on 10.8% of agricultural and 0.5% of non-agricultural subheadings."]
  - row: ["Côte d'Ivoire", 'CIV', 33.6, 11.2, 64.0, 12.0, 35.0, 38.6, '66.4% of subheadings have no WTO ceiling at all.']
  - row: ['Ghana', 'GHA', 14.9, 91.9, 99.0, 12.0, 35.0, 38.6, '85.1% of subheadings have no WTO ceiling at all.']
  - row: ['Mali', 'MLI', 40.0, 29.1, 75.0, 12.0, 35.0, 38.6, '60.0% of subheadings have no WTO ceiling at all.']

## s7-cet-bands
- section 7 | type bar | rubric ['7.1', '7.3'] | script analysis/s7/tariffs.py
- title: Senegal's tariff by ECOWAS common external tariff band, 2025
- subtitle: The top band (35%) is above Senegal's 30% WTO ceiling
- x_label: Common external tariff band (duty rate and the goods it covers)
- y_label: Share, % of subheadings or of import value
- units: percent
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07 | approved | manifest=yes
- takeaway: The largest group of agricultural subheadings (43.8%) is in the 20% band. The 35% top band, which breaks Senegal's 30% WTO ceiling, covers 10.8% of agricultural subheadings and 10.3% of agricultural import value, but only 0.5% of non-agricultural subheadings.
- note: The ECOWAS common external tariff took effect on 1 January 2015 with 5 bands (0%, 5%, 10%, 20% and 35%) (WTO Trade Policy Review (2017), WAEMU report, para 3.43, and WTO Trade Policy Review (2017), WAEMU report, para 3.40 for the start date). The WTO profile reports shares by duty range (duty-free, 0 to 5%, 5 to 10%, 15 to 25% and 25 to 50%). Senegal has exactly 5 distinct applied rates and a maximum of 35%, and the ranges between bands are empty, so each range holds one band and we label it with that band. Shares of subheadings are pro rata shares of HS six-digit subheadings (2025). Import shares use 2024 import values. Every subheading is bound at no more than 30%, so all of the 35% band is above the binding.
- series: ['Agricultural subheadings, 2025 (% of subheadings)', 'Non-agricultural subheadings, 2025 (% of subheadings)', 'Agricultural imports, 2024 (% of import value)', 'Non-agricultural imports, 2024 (% of import value)']

## s7-integration-stages
- section 7 | type table | rubric ['7.3'] | script analysis/s7/agreements.py
- title: How far each bloc has integrated: the integration ladder
- units: stage reached (yes, partly, no)
- PENDING_CLEARANCE: ['G1.9']
- source: BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07 | approved | manifest=yes
- source: WTO factual presentation of the WAEMU customs union | https://rtais.wto.org/rtadocs/97/FactualDocs/English/WAEMU.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07 | approved | manifest=yes
- source: DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), list of treaties | https://www.designoftradeagreements.org/media/filer_public/5e/11/5e11943b-8871-4e8b-bcb2-8188aa83969c/desta_list_of_treaties_02_03.csv | 2026-11-07 | approved | manifest=yes
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, "Histoire du franc CFA" | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07 | approved | manifest=yes
- source: AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07 | pending | manifest=yes
- source: ECOWAS, key decisions of the summit of 19 July 2026 | https://www.ecowas.int/key-decisions-of-the-69th-ecowas-summit-of-heads-of-state-and-government-held-on-19-july-2026-in-freetown-sierra-leone/ | 2026-11-07 | pending | manifest=yes
- takeaway: WAEMU is Senegal's deepest bloc. Its 8 members have been a customs union since 1 January 2000 and share one currency, the CFA franc, fixed to the euro since 1 January 1999. So Senegal sets neither its own tariff nor its own exchange rate. ECOWAS, with 12 members since 29 January 2025, is a customs union with the same tariff but no common currency. The AfCFTA, in force since 30 May 2019 with 54 signatories, is only a free trade area, which Senegal has ratified but does not yet trade under (pending clearance).
- note: The ladder runs from free trade area (no tariffs inside) to customs union (plus one external tariff), common market (plus free movement of workers and capital), economic union and monetary union (one currency). WAEMU's customs union date and member list are from the BCEAO, the euro peg from the BCEAO's history of the CFA franc. WAEMU's origin rule, the common tariff date and the single-market and single-currency points are from the WTO Trade Policy Review (2017), WAEMU report (para 3.35, para 3.40, para 2.11 to 2.12 and para 2.16), so they describe 2017. The WTO's factual presentation of the WAEMU treaty, signed in 1994, gives an older rule from the treaty's annex, value added of at least 40% of the ex-factory price, and says the Council of Ministers may change these percentages. ECOWAS membership is the WTO list less Burkina Faso, Mali and Niger, which left on 29 January 2025 (BCEAO chronology). They stay in WAEMU and still apply the common tariff. AfCFTA's in-force date and Senegal's party status are from the WTO RTA database.
- columns: ['Bloc', 'Members now', 'Free trade inside the bloc', 'Common external tariff (customs union)', 'Common market (free movement of people and capital)', 'Monetary union', 'Stage reached', 'Senegal']
  - row: ['WAEMU (UEMOA)', '8', 'Yes, for goods that meet its rules of origin. Industrial goods made with inputs from outside the bloc must change their four-digit tariff heading or have regional value added of at least 30% of the ex-factory price (2017 WTO review)', 'Yes. Customs union since 1 January 2000. Applies the ECOWAS common tariff since 1 January 2015', 'Not yet. Goods still do not move freely, with informal taxes and road checkpoints (WTO review)', 'Yes. One currency, the CFA franc, fixed to the euro since 1 January 1999, and one central bank, the BCEAO', 'Customs union plus monetary union', 'Member']
  - row: ['ECOWAS (CEDEAO)', '12', 'Yes in principle, limited in practice by rules of origin and paperwork (WTO review)', 'Yes. Common external tariff since 1 January 2015. The WTO classes ECOWAS as a customs union', 'Partly. Free movement of persons protocol signed 29 May 1979, in force 8 April 1980 (UNCTAD)', 'No. A single currency is planned. It was first targeted for 2020 (WTO review)', 'Customs union', "Member. Senegal's president has chaired ECOWAS since 19 July 2026 (pending clearance)"]
  - row: ['AfCFTA', '54 signatories (DESTA)', 'Being phased in. In force since 30 May 2019 (WTO)', 'No, each member keeps its own external tariff', 'No', 'No', 'Free trade area', 'Party (WTO). Ratified, tariff schedule adopted but not yet in national law, so not yet trading under it (pending clearance)']

## s7-investment-provisions
- section 7 | type table | rubric ['7.5'] | script analysis/s7/investment.py
- title: Other treaties with investment provisions: 15 listed by UNCTAD
- units: dates and status
- source: UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08 | approved | manifest=yes
- source: UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Beyond its BITs, Senegal is party to 10 treaties in force with investment rules, 8 of them through ECOWAS, WAEMU or the African Union, including WAEMU's 2002 trade and investment framework agreement with the United States. If the AfCFTA Investment Protocol takes effect, its 3 BITs in force with other AfCFTA parties (Mauritius, South Africa and Tunisia) would be phased out within 5 years.
- note: Treaties with investment provisions (TIPs) are trade or economic treaties that also contain rules on investment, as listed by the UNCTAD IIA Navigator. We count a treaty in force as coming through ECOWAS, WAEMU or the African Union when one of them, or the African Union's AfCFTA, is named in its title: 7 African regional treaties and WAEMU's 2002 trade and investment framework agreement with the United States, which Senegal is party to as a member of the bloc. The other two in force are the OIC Investment Agreement (1981) and the Cotonou Agreement (2000). The AfCFTA Investment Protocol, signed but not in force, says existing BITs between its parties are to be ended within 5 years of the Protocol entering into force (UNCTAD World Investment Report 2026, PDF p.171).
- columns: ['Treaty', 'Partner', 'Signed', 'In force since', 'Status']
  - row: ['ECOWAS Common Investment Code (ECOWIC) (2019)', 'Regional or plurilateral', '22 December 2019', '22 December 2019', 'In force']
  - row: ['AfCFTA (2018)', 'Regional or plurilateral', '21 March 2018', '30 May 2019', 'In force']
  - row: ['ECOWAS Supplementary Act on Investments (2008)', 'Regional or plurilateral', '19 December 2008', '19 January 2009', 'In force']
  - row: ['United States - WAEMU TIFA (2002)', 'United States of America', '24 April 2002', '24 April 2002', 'In force']
  - row: ['Cotonou Agreement (2000)', 'European Union', '23 June 2000', '1 April 2003', 'In force']
  - row: ['WAEMU Treaty (1994)', 'Regional or plurilateral', '10 January 1994', '1 August 1994', 'In force']
  - row: ['Revised ECOWAS Treaty (1993)', 'Regional or plurilateral', '24 July 1993', '23 August 1995', 'In force']
  - row: ['AU Treaty (1991)', 'Regional or plurilateral', '3 June 1991', '12 May 1994', 'In force']
  - row: ['OIC Investment Agreement (1981)', 'Regional or plurilateral', '5 June 1981', 'February 1988', 'In force']
  - row: ['ECOWAS Protocol on Movement of Persons and Establishment (1979)', 'Regional or plurilateral', '29 May 1979', '8 April 1980', 'In force']
  - row: ['ACP - EU Samoa Agreement (2023)', 'European Union', '15 November 2023', 'Not in force', 'Signed, not in force']
  - row: ['AfCFTA Protocol on Investment (2023)', 'Regional or plurilateral', '19 February 2023', 'Not in force', 'Signed, not in force']
  - row: ['ECOWAS - United States TIFA (2014)', 'United States of America', '5 August 2014', 'Not in force', 'Signed, not in force']
  - row: ['ECOWAS Energy Protocol (2003)', 'Regional or plurilateral', '31 January 2003', 'Not in force', 'Signed, not in force']
  - row: ['ECOWAS Treaty (1975)', 'Regional or plurilateral', '28 May 1975', '20 June 1975', 'Terminated on 23 August 1995']

## s7-market-access
- section 7 | type table | rubric ['7.2', '7.1'] | script analysis/s7/tariffs.py
- title: Duties Senegal's exports face in its top 5 markets for each product group
- units: US$ million and percent
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07 | approved | manifest=yes
- takeaway: Preferences do most of the work for Senegal's exporters. In its top markets the normal MFN duty would average about 6.6%, but after preferences Senegal pays about 0.1%, and 97% of the value enters duty-free. Mali, the top non-agricultural market, takes everything duty-free under regional free trade.
- note: WTO World Tariff Profiles 2026, part B (exports to major markets, as reported by each importing market, latest year available). MFN duty = the market's normal duty on these goods, weighted by Senegal's exports. Preference margin = how much lower the best duty Senegal can use is, for example under ECOWAS, the EU's Everything But Arms scheme or other schemes for least developed countries. Duty after preferences = MFN duty minus the margin, our calculation. The last row weights the 10 market and product pairs by export value, our calculation. The WTO's own figure for the duty faced in the top 5 markets, all products, is 0.1%.
- columns: ['Market', 'Products', 'Year', "Senegal's exports to it (US$ million)", "Market's MFN duty, trade-weighted (%)", 'Preference margin (points)', 'Duty after preferences (%)', 'Export value entering duty-free (%)']
  - row: ['China', 'Agricultural', '2024', '302', '14.9', '14.8', '0.1', '99.6']
  - row: ['India', 'Agricultural', '2024', '129', '5.8', '5.1', '0.7', '80.5']
  - row: ['European Union', 'Agricultural', '2024', '108', '8.9', '8.9', '0.0', '100.0']
  - row: ['Viet Nam', 'Agricultural', '2023', '81', '5.0', '0.0', '5.0', '0.6']
  - row: ['Mali', 'Agricultural', '2023', '77', '26.8', '26.8', '0.0', '100.0']
  - row: ['Mali', 'Non-agricultural', '2023', '1,315', '12.4', '12.4', '0.0', '100.0']
  - row: ['China', 'Non-agricultural', '2024', '786', '0.3', '0.3', '0.0', '100.0']
  - row: ['European Union', 'Non-agricultural', '2024', '648', '3.7', '3.7', '0.0', '100.0']
  - row: ['India', 'Non-agricultural', '2024', '610', '4.5', '4.4', '0.1', '97.5']
  - row: ['Switzerland', 'Non-agricultural', '2024', '556', '0.0', '0.0', '0.0', '100.0']
  - row: ['All 10 market and product pairs', "Weighted by Senegal's exports", '', '4,612', '6.6', '6.5', '0.1', '97.4']

## s7-ntm-chapters
- section 7 | type bar | rubric ['7.4'] | script analysis/s7/ntm.py
- title: Non-tariff measures by type, Senegal and peers (latest UNCTAD inventory)
- subtitle: Old data: Senegal's latest inventory is 2012
- x_label: Type of measure (UNCTAD chapter)
- y_label: Number of NTM records (one per product and measure)
- units: count of records
- source: UNCTAD TRAINS non-tariff measures via World Bank WITS, data availability page (counts by chapter) | https://wits.worldbank.org/tariff/non-tariff-measures/en/ntm-dataavailability | 2026-11-07 | approved | manifest=yes
- takeaway: In 2012 the largest group of Senegal's recorded non-tariff measures was food-safety (SPS) rules, 50% of 2,575 records, against 4% for product standards (TBT) and only 21 records (0.8%) of licences, quotas or bans. The data are old, so they show the type of measure Senegal relies on, not today's count.
- note: Counts as listed on the WITS NTM data availability page. A record is one measure applied to one HS six-digit product, so one rule that covers many products counts many times. Countries code their inventories differently, so compare the mix within a country more than the totals across countries. SPS = sanitary and phytosanitary (food safety, animal and plant health). TBT = technical barriers to trade (standards, labels, testing). Chapter E covers licences, quotas and prohibitions. Chapter P covers measures on exports. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
- series: ['Senegal (2012)', "Côte d'Ivoire (2012)", 'Ghana (2014)']

## s7-ntm-coverage
- section 7 | type bar | rubric ['7.4'] | script analysis/s7/ntm.py
- title: How much trade non-tariff measures touch, Senegal and peers (latest UNCTAD inventory)
- subtitle: Old data: Senegal 2012
- x_label: Trade flow and measure
- y_label: Share covered by at least one NTM, %
- units: percent
- source: UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Senegal | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/SEN | 2026-11-07 | approved | manifest=yes
- source: UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Côte d'Ivoire | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/CIV | 2026-11-07 | approved | manifest=yes
- source: UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Ghana | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/GHA | 2026-11-07 | approved | manifest=yes
- takeaway: In 2012, 48% of Senegal's import value and 29% of its imported products faced at least one non-tariff measure, more than Côte d'Ivoire (22%, 2012) but less than Ghana (51%, 2014). Measures touch value more than product count because they target big import lines such as food and fuel (see s7-ntm-sectors).
- note: Coverage ratio = share of the value of trade in products that face at least one non-tariff measure. Frequency ratio = share of products (HS six-digit lines) that face at least one. Both as published on the WITS country NTM pages, from UNCTAD TRAINS. Each country's ratios use its own inventory year, and inventories are coded with different detail across countries. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
- series: ['Senegal (2012)', "Côte d'Ivoire (2012)", 'Ghana (2014)']

## s7-ntm-sectors
- section 7 | type bar | rubric ['7.4'] | script analysis/s7/ntm.py
- title: Where Senegal's non-tariff measures bite: imports by sector, 2012
- x_label: Product sector (WITS grouping)
- y_label: Share of sector imports covered by at least one NTM, %
- units: percent
- source: UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Senegal | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/SEN | 2026-11-07 | approved | manifest=yes
- takeaway: Non-tariff measures cover essentially all of Senegal's imports of animal, fuel and vegetable products (at least 99.5% of value) and 91% of textiles and clothing, while chemicals (3.3%), machinery and electrical goods (2.3%) and metals (0.0%) are barely touched.
- note: Sectors as grouped on the WITS country NTM page. Coverage ratio = share of the sector's import value in products facing at least one NTM. Frequency ratio = share of the sector's products facing at least one. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
- series: ['Share of import value covered (2012)', 'Share of products covered (2012)']

## s7-restrictions
- section 7 | type table | rubric ['7.7'] | script analysis/s7/zones_restrictions.py
- title: Trade and investment restrictions and controversies, newest first
- units: dates and terms
- PENDING_CLEARANCE: ['G1.9']
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07 | approved | manifest=yes
- source: UNCTAD, World Investment Report 2019 (special economic zones) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, balance of payments and international investment position of Senegal, 2024 | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, tariff profile of Senegal, part B | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07 | approved | manifest=yes
- source: USTR, Federal Register notice of 29 April 2026 (trade barriers) | https://www.govinfo.gov/content/pkg/FR-2026-04-29/pdf/2026-08347.pdf | 2026-11-07 | pending | manifest=yes
- source: ECOWAS Commission press statement on the withdrawals | https://www.ecowas.int/wp-content/uploads/2025/01/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf | 2026-11-07 | pending | manifest=yes
- source: ECOWAS, final communique of the summit of 19 July 2026 | https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf | 2026-11-07 | pending | manifest=yes
- takeaway: A common thread is keeping raw materials at home for local processing: a groundnut export duty since January 2017 and a seed export restriction in Q4 2024, a scrap metal export ban since May 2013, and phosphate royalties that favour processed acid. The newest controversies are a 2025 investor-state case and the exit of Mali, its biggest regional market, from ECOWAS. On imports, the oldest sore points are tariffs above Senegal's WTO ceiling and a poultry ban that the US now calls unjustified (pending clearance).
- note: Measures dated only 'in place in 2017' come from the WTO Trade Policy Review (2017), Senegal annex, the newest WTO review of Senegal, and may have changed since. Leads that rest only on news reports or on sources we may not use (a groundnut seed export ban by ministry circular, the end of the EU fishing protocol, a mining suspension near the Faleme river, and the name of the arbitration claimant) are left out until an approved source covers them. Public debt and fiscal risks are covered in the case study.
- columns: ['Measure', 'Type', 'Since', 'What it does', 'Source']
  - row: ['Warning on bilateral deals', 'Regional trade', 'July 2026', "ECOWAS leaders warned that members' own bilateral trade deals risk undermining the ECOWAS customs union (pending clearance)", 'ECOWAS summit communique']
  - row: ['New investor-state arbitration case', 'Investment dispute', '2025', 'UNCTAD counts Senegal among 7 least developed countries facing new investor-state cases in 2025. The investor is not named in an approved source we hold', 'UNCTAD World Investment Report 2026, PDF p.111']
  - row: ['Burkina Faso, Mali and Niger leave ECOWAS', 'Regional trade', '29 January 2025', "Burkina Faso, Mali and Niger left ECOWAS. Mali was Senegal's top non-agricultural export market (1,315 million US$ in 2023, all duty-free) and stays in WAEMU with Senegal. ECOWAS says their goods keep ECOWAS free-trade treatment until further notice (pending clearance)", 'BCEAO chronology, WTO tariff profile (part B)']
  - row: ['Groundnut seed export restriction', 'Export restriction', 'Q4 2024', 'Export restrictions on groundnut seeds shifted sales toward crude groundnut oil', 'BCEAO balance of payments report']
  - row: ['Phosphate royalties that reward local processing', 'Mining royalty', '2016 (code), 2024 (reference price)', 'The 2016 Mining Code charges a 5% royalty on raw phosphate rock but 1.5% on processed phosphoric acid. Since 2024 the royalty uses the higher of an index-linked reference price and the declared price', 'UNCTAD World Investment Report 2026, PDF p.138']
  - row: ['Tighter petroleum code', 'Investment rules (oil and gas)', 'January 2019', 'Changed to reinforce the preservation of national interests and local content', 'UNCTAD World Investment Report 2019, PDF p.101']
  - row: ['Groundnut export duty', 'Export tax', 'January 2017', 'CFAF 15 per kg in the shell and CFAF 40 per kg shelled, to keep raw nuts for local oil mills', 'WTO Trade Policy Review (2017), Senegal annex, para 3.38']
  - row: ['Seasonal import freezes', 'Import restriction', 'In place in 2017', 'Onion imports frozen from January to August and potato imports from January to June to protect local growers', 'WTO Trade Policy Review (2017), Senegal annex, para 3.27']
  - row: ['Price-trigger import tax (TCI)', 'Import tax', 'In place in 2017', 'Extra tax on some foods, such as milk, fruit juices, sugar, tomatoes and wheat flour, when import prices fall below a set level. The WTO said this could be problematic under its safeguard rules', 'WTO Trade Policy Review (2017), Senegal annex, para 3.31']
  - row: ['State stake in mining companies', 'Investment rules (mining)', '2016', 'The state gets a free 10% stake in every mining company and can negotiate up to 25% more', 'WTO Trade Policy Review (2017), Senegal annex, para 4.31']
  - row: ["Applied tariffs above Senegal's WTO ceiling", 'Import tariff', '1 January 2015 (common tariff)', "The common tariff's top band is above Senegal's 30% binding on 10.8% of agricultural and 0.5% of non-agricultural subheadings (2025). Senegal reserved the right to renegotiate its schedule in 2015, not started as of 2017", 'WTO tariff profile, WTO Trade Policy Review (2017), Senegal annex, para 3.19']
  - row: ['Maritime Fisheries Code', 'Rules on foreign fishing', '2015', 'Licence for industrial fishing, a government observer on every foreign industrial vessel, and a ban on monofilament nets', 'WTO Trade Policy Review (2017), Senegal annex, para 4.23, 4.27']
  - row: ['Scrap metal export ban', 'Export ban', 'May 2013', 'Keeps scrap for local industry', 'WTO Trade Policy Review (2017), Senegal annex, para 3.39']
  - row: ['Poultry import ban', 'Health (SPS) import ban', '2005', 'Bans imports of live poultry, poultry meat and poultry products on health grounds. Most such health rules had not been notified to the WTO as of 2017. USTR (April 2026) calls it "an unjustified ban on U.S. exports of uncooked poultry" (pending clearance)', 'WTO Trade Policy Review (2017), Senegal annex, para 3.59']

## s7-sez-regime
- section 7 | type table | rubric ['7.6'] | script analysis/s7/zones_restrictions.py
- title: Senegal's special economic zones and investment incentives, from export zones to the 2025 code
- units: dates and terms
- PENDING_CLEARANCE: ['G1.9']
- source: UNCTAD, World Investment Report 2019 (special economic zones) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07 | approved | manifest=yes
- source: WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07 | approved | manifest=yes
- source: UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, balance of payments and international investment position of Senegal, 2024: FDI debt inflows by sector (PDF p.44 and p.45) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: Senegal, Loi 2017-06 on special economic zones (Journal officiel via FAOLEX) | https://faolex.fao.org/docs/pdf/sen165640.pdf | 2026-11-07 | pending | manifest=yes
- source: Senegal, Loi 2017-07 on SEZ incentives (Journal officiel via FAOLEX) | https://faolex.fao.org/docs/pdf/sen165641.pdf | 2026-11-07 | pending | manifest=yes
- source: AfCFTA Council of Ministers, regulation on goods from special economic zones | https://au-afcfta.org/wp-content/uploads/2025/04/EN-FINAL-MINISTERIAL-REGULATION-ON-SEZ-FEB-23.pdf | 2026-11-07 | pending | manifest=yes
- takeaway: Senegal has offered export zones since the 1970s and replaced its one-zone 2007 scheme with a broader zone law in January 2017 (a 15% corporate tax and duty-free inputs for up to 25 years). No approved source counts the firms in the zones or measures their FDI. In 2024, hydrocarbons, mining, construction and energy, none of them on the zone law's target list, took 58.4% of FDI debt inflows (intercompany loans) and industry 13.1%, so the zones cannot have taken most of these loans.
- note: Most terms are from the WTO Trade Policy Review (2017), Senegal annex, so they describe the rules in 2017. That review gives the zones' terms but no count of zone firms, jobs, exports or investment. Of the numbers of firms, jobs or exports and the CFAF amounts in its Senegal annex, only two concern a zone, and both are minimum requirements for firms (CFAF 100 million and 150 direct jobs). Its table of tax exemptions (Table 3.3, 2009 to 2013) has no line for the zones. No approved source we hold measures FDI in the zones, in 2017 or since. The only sector split of FDI into Senegal, charted in section 6, is the BCEAO's 2024 FDI debt inflows, the intercompany loans from foreign parent companies and other group firms to their Senegalese affiliates. The BCEAO splits all 1,694.6 billion CFA francs of these loans across eight sectors, but not equity, the rest of FDI. We count hydrocarbons, mining, construction and energy (58.4% together) as off the zone law's target list. Telecoms (20.9%) and industry (13.1%) are not in that group, because the list names information technology and manufacturing. Nor are fishing (5.6%) and services (2.0%), because the list names agribusiness and medical services, which may cover part of them. According to the zone law itself (Law 2017-06), services in general are a target as well, and the law names agribusiness without defining it, so it does not settle whether fishing counts (pending clearance). The law's own target list, the domestic-sales tax, the export-threshold rule and the AfCFTA rule come from official texts, which are pending the professor's clearance of official sources.
- columns: ['When', 'Regime or rule', 'What it offers or requires', 'Source', 'Status']
  - row: ['1970s', 'Export processing zones', 'Senegal was among the early African countries with export zones', 'UNCTAD World Investment Report 2019, PDF p.164', 'Historical']
  - row: ['1995', 'Free export enterprise (EFE) status', 'Tax breaks for exporters, including a 15% corporate tax rate against 30% normally. Firms had to export 80% of their output', 'WTO Trade Policy Review (2017), Senegal annex, para 2.30 and footnote 20, para 2.25, para 3.4', 'Expired in December 2016']
  - row: ['2007', 'Special Integrated Economic Zone (ZESI)', 'One zone near the new Blaise Diagne airport, linked to Dakar by a toll highway. Weak governance and being limited to one zone held it back', 'WTO Trade Policy Review (2017), Senegal annex, para 2.33', 'Replaced in 2017']
  - row: ['2009 to 2013', 'Tax exemptions under all incentive regimes', 'CFAF 64.0 billion in 2013 (4.8% of fiscal revenue), down from 122.1 billion at the 2012 peak. The Mining Code took 41.0 billion of the 2013 total, close to two thirds. The table has no line for the zones or the free export enterprises', 'WTO Trade Policy Review (2017), Senegal annex, para 3.44 and Table 3.3', 'Figures end in 2013']
  - row: ['January 2017', 'Special economic zone law (Law 2017-06)', 'Allows several zones and widens the target sectors to agribusiness, information technology, tourism, medical services and manufacturing', 'WTO Trade Policy Review (2017), Senegal annex, para 2.34', 'In force (as of the WTO review)']
  - row: ['January 2017', 'Domestic sales and export rule (Loi 2017-07)', 'Zone firms also pay a 3% tax on turnover they sell inside Senegal, and can have their approval withdrawn if they miss the export threshold (pending clearance)', 'Journal officiel via FAOLEX', 'In force']
  - row: ['January 2017', 'Incentives for approved zone firms', 'Up to 25 years of tax and customs breaks: duty-free imports of goods, raw materials and equipment, a 15% corporate tax rate, and exemption from some other taxes such as the business tax and property taxes', 'WTO Trade Policy Review (2017), Senegal annex, para 2.34', 'In force (as of the WTO review)']
  - row: ['May 2017', 'Diass zone created', 'Firms must invest at least CFAF 100 million, create at least 150 direct jobs in their first year and earn at least 60% of turnover from exports', 'WTO Trade Policy Review (2017), Senegal annex, para 2.35', 'In force (as of the WTO review)']
  - row: ['February 2023', 'AfCFTA rule on zone goods', 'Goods made in special economic zones get AfCFTA preferences only if they meet AfCFTA rules of origin (pending clearance)', 'AfCFTA Council of Ministers', 'Adopted']
  - row: ['2025', 'New Investment Code', 'Keeps standard incentives and adds a Strategic Investment Regime (favouring projects outside Dakar, in strategic sectors, or that export or replace imports) and a Socially Responsible Investment regime', 'UNCTAD World Investment Report 2026, PDF p.191', 'New']

## s7-tariff-peers
- section 7 | type bar | rubric ['7.1'] | script analysis/s7/tariffs.py
- title: Average MFN applied tariff, Senegal and peers, 2025
- subtitle: Simple averages are identical because all four apply the ECOWAS common external tariff
- x_label: Tariff measure
- y_label: MFN applied tariff, % (average over tariff subheadings)
- units: percent
- rank: {"global": 95, "global_n": 132, "regional": 10, "regional_n": 36, "year": 2025, "index": "MFN applied simple average tariff, all products (1 = lowest)"}
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal, Côte d'Ivoire, Ghana and Mali all charge the same 12.0% average MFN tariff because they apply one common ECOWAS tariff. Only the trade-weighted averages differ (Senegal 9.2%, Côte d'Ivoire 8.3%, Ghana 10.0% and Mali 10.4%), because each country imports a different mix of goods.
- note: MFN applied duties from the WTO World Tariff Profiles 2026. Simple average = unweighted mean over HS six-digit subheadings, 2025. Trade-weighted average = HS six-digit averages weighted by import values: 2025 tariffs weighted by 2024 imports for Senegal and Côte d'Ivoire, and by 2023 imports for Ghana and Mali. The WTO's country profiles date it by the tariff year and give the import year on a separate line. Agricultural products follow the WTO Agreement on Agriculture definition. Sub-Saharan Africa = median of the World Bank's Sub-Saharan economies with a value (36 for simple averages, 30 for the trade-weighted average), our calculation, because the WTO publishes no regional figure. Rank: 1 = lowest simple average. Economies with the same average share the best rank of their group. N = 132 economies with an applied average in the World Tariff Profiles 2026, the European Union counted once as the WTO does.
- series: ['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa, median (our calculation)']

## s7-tariff-ranks
- section 7 | type table | rubric ['7.1'] | script analysis/s7/tariffs.py
- title: Senegal's tariff ranks, worldwide and in Sub-Saharan Africa
- units: percent and rank (1 = best as stated in each row)
- rank: {"global": 95, "global_n": 132, "regional": 10, "regional_n": 36, "year": 2025, "index": "MFN applied simple average tariff, all products (1 = lowest)"}
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's 12.0% average tariff ranks 95 of 132 worldwide and 10 of 36 in Sub-Saharan Africa (1 = lowest), a rank it shares with 14 other economies that apply the same rate. It is above the global median of 7.7% and equal to the Sub-Saharan median. Weighted by what it imports, its tariff is 9.2%, below the regional median of 10.2% (11 of 30 in the region).
- note: Ranks over every economy in the WTO World Tariff Profiles 2026 with a value. For the simple average that is 132 economies, with the latest year 120 in 2025 and 12 in 2024. The European Union is one WTO member, so it counts once and its member states are not listed. 14 of the 132 have no WTO bound schedule in the file. Sub-Saharan Africa = the World Bank's Sub-Saharan economies with a value (36 of 48). Values are published to one decimal. Economies with the same value share the best rank of their group, and the group's size is shown. Every ECOWAS member on the common tariff has the same simple averages, so ties are large. Medians are our calculation.
- columns: ['Measure', 'Year', 'Senegal', 'Global rank (of N)', 'Sub-Saharan Africa rank (of N)', "Economies with Senegal's exact value", 'Rank 1 means', 'Median, all economies', 'Median, Sub-Saharan Africa']
  - row: ['MFN applied tariff, simple average, all products', '2025', '12.0%', '95 of 132', '10 of 36', '15 worldwide, 14 in the region', '1 = lowest average tariff', '7.7%', '12.0%']
  - row: ['MFN applied tariff, simple average, agricultural products', '2025', '15.7%', '84 of 132', '12 of 36', '14 worldwide, 13 in the region', '1 = lowest average tariff', '12.3%', '15.7%']
  - row: ['MFN applied tariff, simple average, non-agricultural products', '2025', '11.5%', '97 of 132', '11 of 36', '13 worldwide, 13 in the region', '1 = lowest average tariff', '7.0%', '11.5%']
  - row: ['MFN applied tariff, trade-weighted average, all products', '2025 tariffs weighted by 2024 imports', '9.2%', '77 of 111', '11 of 30', '1 worldwide, 1 in the region', '1 = lowest average tariff', '6.6%', '10.2%']
  - row: ['Share of subheadings with an applied duty above 15% (international peaks)', '2025', '38.6%', '106 of 132', '13 of 36', '14 worldwide, 14 in the region', '1 = fewest peaks', '10.8%', '38.6%']
  - row: ['Share of subheadings with a WTO binding', 'WTO schedule (no year)', '100.0%', '1 of 138', '1 of 41', '68 worldwide, 11 in the region', '1 = most subheadings bound', '99.9%', '38.9%']

## s9-current-account
- section 9 | type line | rubric ['9.1', '9.2'] | script analysis/s9/external_fiscal.py
- title: The current account swing: Senegal, 2010-2025, three sources and the World Bank's forecast to 2028
- subtitle: Percent of GDP. IMF WEO (main), BCEAO and World Bank MPO (dotted), IMF trade balance (dashed), peers via the switcher
- x_label: Year
- y_label: Balance, percent of GDP
- units: percent of GDP
- rank: {"global": 95, "global_n": 193, "regional": 15, "regional_n": 47, "year": 2025, "index": "Current account balance, % of GDP, IMF WEO (1 = largest surplus)"}
- source: IMF DataMapper, World Economic Outlook (October 2026), BCA_NGDPD: current account balance, % of GDP, all economies | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), BT_GDP: trade balance, % of GDP | https://www.imf.org/external/datamapper/api/v1/BT_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), BX_GDP: exports of goods and services, % of GDP | https://www.imf.org/external/datamapper/api/v1/BX_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), TTT: terms of trade, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/TTT/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP: net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (current account, % of GDP) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: The external side moved first and fastest: the current account deficit went from 19.8% of GDP in 2023, when the platforms were being built with imported equipment and foreign money, to 11.5% in 2024 and 1.2% in 2025 on the IMF's numbers (the World Bank puts the 2025 deficit at 5.5%). Senegal's rank moved from 184 of 193 worldwide and 46 of 47 in Sub-Saharan Africa to 95 of 193 worldwide and 15 of 47 in Sub-Saharan Africa (1 = largest surplus). This is the Norway pattern from class: borrow while you build, then export.
- note: Current account balance in percent of GDP. The main line is the IMF World Economic Outlook (October 2026). Two other approved sources disagree for the oil years: BCEAO's balance of payments report gives -11.3% for 2024 and the World Bank's April 2026 outlook -12.5% for 2024 and -5.5% for 2025, against the IMF's -11.5% and -1.2%. The gap for 2025 is large, so the size of the 2025 swing is uncertain even if its direction is not. The dashed line is the IMF Africa REO trade balance in goods and services. Exports of goods and services were 22.8% of GDP in 2023 and 32.4% in 2025, and the terms of trade index (2010 = 100) went from 93 in 2022 to 121 in 2025. Net FDI fell from 15.4% of GDP in 2023 to 3.3% in 2025 on the IMF series as the platforms moved from building to producing (chart s6-inflows-gdp shows the WDI-basis FDI series, where 2025 is preliminary). Senegal's 2025 current account ranks 95 of 193 worldwide and 15 of 47 in Sub-Saharan Africa (1 = largest surplus), from 184 of 193 worldwide and 46 of 47 in Sub-Saharan Africa in 2023. Other pages on this site divide by World Bank WDI GDP. This chart is an exception, with each source's own ratio on its own GDP: WDI's current account series for Senegal stops in 2023 (chart s3-current-account), the IMF and World Bank series here come only as shares of GDP, and BCEAO's amounts in CFA francs stop in 2024, so no approved file gives a 2025 amount to divide by WDI GDP.
- series: ['Current account (IMF WEO)', 'Trade balance, goods and services (IMF Africa REO)', 'Current account (BCEAO balance of payments)', 'Current account (World Bank MPO April 2026, with forecast)', "Côte d'Ivoire current account (IMF WEO)", 'Ghana current account (IMF WEO)', 'Mali current account (IMF WEO)']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
- preliminary_x: [2025, 2026, 2027, 2028]

## s9-debt
- section 9 | type line | rubric ['9.1', '9.2'] | script analysis/s9/external_fiscal.py
- title: Oil arrived into a debt crisis: general government gross debt, 2010-2025, with the World Bank's line to 2028
- subtitle: Percent of GDP, IMF WEO for Senegal and peers, World Bank MPO April 2026 for Senegal (dotted)
- x_label: Year
- y_label: Gross government debt, percent of GDP
- units: percent of GDP
- rank: {"global": 182, "global_n": 191, "regional": 45, "regional_n": 46, "year": 2025, "index": "General government gross debt, % of GDP, IMF WEO (1 = lowest)"}
- source: IMF DataMapper, World Economic Outlook (October 2026), GGXWDG_NGDP: general government gross debt, % of GDP, all economies | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 25/282 (26 Aug 2025): central government debt revised after an outside audit firm's reconciliation | https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Oil arrived into a debt crisis. Government debt was 128% of GDP in 2025 on the IMF's series, up from 80% in 2019, and ranks 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest). After the Court of Auditors' report of February 2025, a reconciliation by an outside audit firm led the authorities to revise the end-2023 central government figure from 74.4% to 111.0% of GDP (IMF press release, August 2025), so the first oil money met a government that had already borrowed against it.
- note: General government gross debt in percent of GDP from the IMF World Economic Outlook (October 2026) for Senegal, Côte d'Ivoire, Ghana and Mali and the IMF's Sub-Saharan Africa aggregate. The dotted line is the World Bank's April 2026 Macro Poverty Outlook debt series for Senegal (2023 actual, 2024 actual, 2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast). The sources cover different perimeters: the IMF WEO gives 120.6% for 2023, 136.1% for 2024 and 127.7% for 2025, the World Bank 111.0%, 122.7% and 118.9%, and the IMF's August 2025 statement puts central government debt at 111.0% at end-2023 (revised from 74.4% after a reconciliation by an outside audit firm, which followed the Court of Auditors' report of February 2025) and 118.8% at end-2024 (quote: 'revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023'). Whichever perimeter is used, the ratio rose by about 48 points of GDP between 2019 and 2025 on the IMF series. Senegal's 2025 ratio ranks 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest debt), against 180 of 191 worldwide and 43 of 46 in Sub-Saharan Africa in 2023. Other pages on this site divide by World Bank WDI GDP. This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved files give these debt series only as shares of GDP, not as amounts in a currency.
- series: ['Senegal (IMF WEO, general government)', 'Senegal (World Bank MPO April 2026, with forecast)', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa (IMF aggregate)']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
- preliminary_x: [2025, 2026, 2027, 2028]

## s9-export-mix
- section 9 | type stacked_bar | rubric ['9.1', '9.2'] | script analysis/s9/oil_arrival.py
- title: Oil arrives in the export mix: Senegal's goods exports by product, 2019-2025
- subtitle: BACI to 2024, Senegal's own Comtrade report for 2025, billion current US dollars
- x_label: Year (2025 = Senegal's own report, not yet in BACI)
- y_label: Goods exports, billion current US dollars
- units: billion current US dollars
- source: CEPII BACI HS02 V202601 (2002-2024), Senegal as exporter, values FOB in current US dollars | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal's own report for 2025: exports by HS chapter | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal's own report for 2025: exports of HS 2709, 2710 and 2711 | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal's own report for 2024: exports by HS chapter, used for the overlap note | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal's own report for 2024: exports of HS 2709, 2710 and 2711 | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07 | approved | manifest=yes
- takeaway: Crude oil and gas were 0.4% of Senegal's exports in 2023 and 13.6% in 2024 on BACI, and 28.5% in 2025 on Senegal's own report, when total exports reached 10.0 billion US dollars. Non-oil exports, meaning total exports minus HS 2709, 2710 and 2711, did not shrink: on Senegal's report they were 4.2 billion in 2023, 4.3 billion in 2024 and 5.7 billion in 2025.
- note: Stacked bars are Senegal's goods exports by product group in billion current US dollars. 2019 to 2024 come from CEPII BACI (HS 2002, partner-reconciled, FOB). The 2025 bar is Senegal's own customs report to UN Comtrade (HS 2022, FOB, keyless public preview), which BACI will only reconcile in 2027, so it is labeled as Senegal's own report. The two sources differ for the same year: for 2024, BACI gives total exports of 6.83 billion and crude of 0.92 billion, while Senegal's report gives 6.31 and 0.76 billion (chart s3-structure-2025-comtrade compares them chapter by chapter). Crude oil and gas in the takeaway means HS 2709 plus HS 2711. Crude alone was 13.5% of exports in 2024 on BACI and 26.4% in 2025 on Senegal's report, the shares in s3-fuel-export-share. From 2019 to 2024 the HS 2711 line is not natural gas: HS 271113 ('Petroleum gases and other gaseous hydrocarbons: liquefied, butanes' in BACI's product list) was at least 98.7% of it every year. Gold and precious metals is all of HS chapter 71. Fish is HS chapter 03 only. Refined petroleum products come from the Dakar refinery, which still imports crude (see s9-monthly-tonnes). Non-oil exports in the takeaway are total exports minus HS 2709, 2710 and 2711 on Senegal's own report.
- series: ['Crude oil (HS 2709)', 'Petroleum gas (HS 2711)', 'Refined petroleum products (HS 2710)', 'Other fuels (rest of HS 27)', 'Fish (HS 03)', 'Gold and precious metals (HS 71)', 'Everything else']

## s9-fiscal-balance
- section 9 | type line | rubric ['9.2', 'X2'] | script analysis/s9/external_fiscal.py
- title: No windfall in the budget yet: revenue and the overall balance, Senegal, 2010-2025, World Bank line to 2028
- subtitle: Percent of GDP, IMF Africa REO and WEO, World Bank MPO April 2026 (dotted)
- x_label: Year
- y_label: Percent of GDP
- units: percent of GDP
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), GGRXG_GDP: government revenue excluding grants, % of GDP | https://www.imf.org/external/datamapper/api/v1/GGRXG_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, World Economic Outlook (October 2026), GGXCNL_NGDP: general government net lending or borrowing, % of GDP | https://www.imf.org/external/datamapper/api/v1/GGXCNL_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Country Report 19/28, Selected Issues (Jan 2019), Table 3 and paragraph 35: projected hydrocarbon revenue, the 25-year average and the 2030 peak | https://www.imf.org/-/media/files/publications/cr/2019/cr1928-senegal-si.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023002.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 26/216 (22 June 2026): overall fiscal deficit 2024 and 2025 | https://www.imf.org/en/news/articles/2026/06/22/pr26216-senegal-imf-staff-concludes-visit | 2026-11-07 | approved | manifest=yes
- takeaway: Revenue has barely moved: 19.7% of GDP in 2023 and 20.3% in 2025. The IMF's 2019 plan expected the oil take to start small (0.5% of GDP in 2022 and 0.9% in 2023), to average about 1.5% of GDP a year over 25 years and to reach around 3% at the 2030 peak. Part of it is parked by law. So the spending effect that drives Dutch disease was planned to be moderate and to build toward 2030, not to be absent. The deficit fell from 13.7% of GDP in 2024 to 6.4% in 2025 through consolidation, not oil.
- note: Government revenue excluding grants (IMF Africa Regional Economic Outlook) and the general government overall balance (IMF World Economic Outlook), percent of GDP, Senegal. The dotted line is the World Bank's April 2026 fiscal balance (2023 actual, 2024 actual, 2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast). Revenue was 19.7% of GDP in 2023, 19.9% in 2024 and 20.3% in 2025, so no oil windfall is visible yet. The IMF's January 2019 plan projected hydrocarbon revenue of 0.5% of GDP in 2022 and 0.9% in 2023, the first production years it then expected, and 1.6% of GDP a year on average over 2024 to 2040 (Country Report 19/28, Table 3). The same report expects oil and gas revenue to reach around 3% of GDP at peak production in 2030 and to average about 1.5% of GDP a year over a 25-year period (paragraph 35, quote: 'Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period'). The 2022 hydrocarbon revenue law sends at least 10% of oil and gas revenue to an intergenerational fund each year (IMF Country Report 23/250 (July 2023), Annex IV (printed p.50), quote: 'at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year'). Actual oil and gas revenue for 2024 and 2025 is not yet in a published approved source. The overall deficit was 13.7% of GDP in 2024 and 6.4% in 2025 on the WEO, matching the IMF staff figures of 13.4% and 6.4% (quote: 'from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025'). Other pages on this site divide by World Bank WDI GDP. This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved IMF and World Bank files give these revenue and balance series only as shares of GDP, not as amounts in a currency.
- series: ['Revenue excluding grants (IMF Africa REO)', 'Overall fiscal balance (IMF WEO)', 'Overall fiscal balance (World Bank MPO April 2026, with forecast)']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
- preliminary_x: [2025, 2026, 2027, 2028]

## s9-growth-split
- section 9 | type line | rubric ['9.2', 'X2'] | script analysis/s9/growth_sectors.py
- title: Growth with and without oil: Senegal's real GDP growth, 2010-2025, and the World Bank's outlook to 2028
- subtitle: IMF headline and non-oil real GDP growth, percent a year, with the World Bank's April 2026 forecast
- x_label: Year
- y_label: Real GDP growth, percent a year
- units: percent a year
- rank: {"global": 21, "global_n": 194, "regional": 8, "regional_n": 47, "year": 2025, "index": "Real GDP growth, IMF WEO (1 = fastest)"}
- source: IMF DataMapper, World Economic Outlook (October 2026), NGDP_RPCH: real GDP growth, all economies | https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), NGDPXO_RPCH: real non-oil GDP growth, African economies | https://www.imf.org/external/datamapper/api/v1/NGDPXO_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 26/282 (1 Sep 2026): 2025 growth, non-hydrocarbon growth, Q1 2026 rebound | https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: Headline growth of 6.7% in 2025 ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa on the IMF file (section 2 gives 20 of 186 and 7 of 46 on World Bank WDI data), but it is an oil number: growth outside hydrocarbons slowed to 3.0% in 2024 and 2.2% in 2025, from an average of 6.2% in 2015-2019. That slowdown overlaps with the debt crisis, so it is a warning sign to watch, not proof of Dutch disease.
- note: Real GDP growth (IMF World Economic Outlook, October 2026) and real non-oil GDP growth (IMF Africa Regional Economic Outlook, October 2026) for Senegal, percent a year. The dotted World Bank line is the April 2026 Macro Poverty Outlook (2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast), used because the IMF publishes no Senegal projections past 2025. Headline growth was 6.5% in 2024 and 6.7% in 2025, non-oil growth 3.0% and 2.2%, so oil added roughly 3.5 and 4.5 points. Sources differ on 2024: the IMF gives 6.5%, BCEAO 6.1% and the World Bank's Macro Poverty Outlook 6.1%. Non-oil growth averaged 6.2% over 2015-2019. Senegal's 2025 headline growth ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa (1 = fastest), and its non-oil growth ranks 34 of 43 among Sub-Saharan economies in the IMF Africa file (no global non-oil series exists). Section 2 ranks the same 2025 growth at 20 of 186 worldwide and 7 of 46 in Sub-Saharan Africa on World Bank WDI data, so the two pages give different ranks for the same growth rate, because the IMF file has a 2025 value for 194 economies and the WDI file for 186. The non-oil slowdown coincides with the hidden-debt crisis, arrears and fiscal tightening, so it cannot be attributed to Dutch disease. The IMF's September 2026 statement adds: 'In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year'. The World Bank expects growth of 2.2% in 2026 'as hydrocarbon production, already at capacity, eases from its 2025 peak'.
- series: ['Real GDP growth (IMF)', 'Non-oil real GDP growth (IMF)', 'World Bank growth forecast (April 2026)']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]
- preliminary_x: [2025, 2026, 2027, 2028]

## s9-inflation-gap
- section 9 | type bar | rubric ['X2', '9.2'] | script analysis/s9/peg.py
- title: The Dutch disease price channel: inflation gap with the euro area, 2010-2025
- subtitle: Consumer price inflation minus euro area inflation, percentage points, three CFA franc countries
- x_label: Year
- y_label: Inflation gap with the euro area, percentage points
- units: percentage points
- rank: {"global": 46, "global_n": 194, "regional": 11, "regional_n": 47, "year": 2025, "index": "Inflation, average consumer prices, IMF WEO (1 = lowest)"}
- source: World Bank WDI, FP.CPI.TOTL.ZG (inflation, consumer prices, annual %) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, World Economic Outlook (October 2026), PCPIPCH: inflation, average consumer prices, all economies, used for the ranks | https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: The price channel has not opened. Senegal's inflation ran 1.5 points below the euro area's in 2024 and 1.0 points below in 2025, which ranks it 46 of 194 worldwide and 11 of 47 in Sub-Saharan Africa on 2025 inflation (1 = lowest). Oil money has not yet shown up as faster domestic price rises.
- note: Bars and lines are the consumer price inflation rate of each CFA franc country minus the euro area's, in percentage points, from World Bank WDI (FP.CPI.TOTL.ZG). With the nominal rate fixed to the euro, a positive gap is the only way the real exchange rate against the euro area can rise, so this is the Dutch disease price channel. Senegal's gap was 0.0 points in 2023, -1.5 in 2024 and -1.0 in 2025 (Senegal 1.5% against the euro area's 2.5%). Senegal's 2025 inflation of 1.4% in the IMF World Economic Outlook ranks 46 of 194 worldwide and 11 of 47 in Sub-Saharan Africa (1 = lowest inflation), after 16 of 194 worldwide and 2 of 47 in Sub-Saharan Africa in 2024. Food weighs heavily in Senegal's CPI, so single-year swings can come from harvests and import prices rather than oil money, and the 2022-2023 spike was imported inflation shared with the euro area.
- series: ['Senegal minus euro area', "Côte d'Ivoire minus euro area", 'Mali minus euro area']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]

## s9-monthly-ramp
- section 9 | type stacked_bar | rubric ['9.1', '9.2'] | script analysis/s9/monthly.py
- title: The ramp-up month by month: Senegal's oil and gas exports, Jan 2023 to Sep 2026 (ANSD)
- subtitle: Crude oil, LNG and other petroleum products, billion CFA francs, FOB
- x_label: Month
- y_label: Exports, billion CFA francs
- units: billion CFA francs
- source: ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09 | approved | manifest=yes
- source: ANSD, BMSCE September 2026 (the latest bulletin, which also prints the year-earlier months) | https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf | 2026-11-09 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (first oil and first GTA well dates) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Crude exports were near zero until September 2024, three months after BCEAO's first-oil date, then became lumpy cargo-sized months of 36 to 303 billion FCFA in 2025. Crude and LNG together were 28.3% of 2025 exports, and 34.5% in January to September 2026.
- note: Monthly exports of crude oil, liquefied natural gas and other petroleum products from ANSD's monthly foreign trade bulletins (BMSCE), January 2023 to September 2026, in billion CFA francs, FOB, most recently posted value for each month. Crude is not printed as a separate line before June 2023, so those months are blank. ANSD prints small crude values before first oil (10.7 billion over Jun 2023 to Dec 2023 and 8.4 billion over Jan to May 2024) that it does not explain. BCEAO dates first oil to 11 June 2024, yet crude exports stayed small in June, July and August 2024 (2.2, 0.2 and 0.5 billion). The first month in which crude passed 10% of exports was September 2024 (117.5 billion, 333 thousand tonnes), consistent with a ramp-up and the first cargoes. The July 2024 spike is other petroleum products (163.5 billion), not crude: its unit value, 549 FCFA per kg, matches refined products in June and August (556 and 553), not crude in Sep 2024 (353). LNG has its own line from January 2025 and is first positive in May 2025. Before May 2025 the other products line includes nothing for LNG. Total exports for December 2025 exist in two posted versions. The chart uses the one ANSD posted in June 2026, the most recent, and the oil lines agree in both. ANSD gives tonnes, not barrels. Values are in CFA francs and are not mixed with the US dollar charts.
- series: ['Crude oil', 'Liquefied natural gas', 'Other petroleum products']
- events: [{"id": "first_oil", "x": "2024-06", "date": "2024-06-11", "label": "Sangomar first oil", "description": "BCEAO dates Sangomar's first oil to 11 June 2024 (quote: 'First Oil de Sangomar (11 juin)').", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 and Box 3 p.8"]}, {"id": "first_gas", "x": "2024-12", "date": "2024-12-31", "label": "GTA first well opened", "description": "BCEAO dates the opening of the first GTA well to 31 December 2024.", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 p.8"]}, {"id": "first_lng", "x": "2025-05", "date": "2025-05", "label": "First LNG export recorded by ANSD", "description": "ANSD's bulletins first print an LNG export line with a positive value in May 2025 (9.0 billion FCFA, 36 thousand tonnes). No approved source gives the cargo date.", "priority": "core", "sources": ["ANSD, BMSCE monthly bulletins"]}]

## s9-monthly-tonnes
- section 9 | type line | rubric ['9.2', 'X2'] | script analysis/s9/monthly.py
- title: Volumes, not just values: crude and LNG exports and crude imports by month, Jan 2023 to Sep 2026 (ANSD)
- subtitle: Thousand tonnes, net weight
- x_label: Month
- y_label: Thousand tonnes
- units: thousand tonnes
- source: ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09 | approved | manifest=yes
- source: ANSD, BMSCE September 2026 (the latest bulletin, which also prints the year-earlier months) | https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf | 2026-11-09 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal shipped 5.1 million tonnes of crude in 2025, its first full year, and 4.3 million in the first nine months of 2026, 13% more than in the same months of 2025. The refinery still imported about 1.4 million tonnes of crude in 2025.
- note: Monthly net weight in thousand tonnes from ANSD's BMSCE bulletins: crude oil exports, LNG exports and crude oil imports for the Dakar refinery. Crude exports in 2025 totalled 5.12 million tonnes (1,528 billion FCFA). January to September 2026 shipped 4.29 million tonnes against 3.79 million in January to September 2025 (+13.1%), and the value rose +33.0% because the average value per kg also rose +17.5%. The World Bank's April 2026 outlook says hydrocarbon production is 'already at capacity, eases from its 2025 peak'. Tonnes in 2026 are still running above 2025, so the plateau is not yet visible in shipments, though cargo timing moves monthly tonnes a lot. Senegal kept importing crude for its refinery: 1.32, 1.18 and 1.42 million tonnes in 2023, 2024 and 2025. ANSD gives no barrels, and no approved source in the project gives a barrels-per-tonne factor, so BCEAO's barrel figures are not converted here.
- series: ['Crude oil exports', 'LNG exports', 'Crude oil imports (refinery)']
- events: [{"id": "first_oil", "x": "2024-06", "date": "2024-06-11", "label": "Sangomar first oil", "description": "BCEAO dates Sangomar's first oil to 11 June 2024 (quote: 'First Oil de Sangomar (11 juin)').", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 and Box 3 p.8"]}, {"id": "first_gas", "x": "2024-12", "date": "2024-12-31", "label": "GTA first well opened", "description": "BCEAO dates the opening of the first GTA well to 31 December 2024.", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 p.8"]}, {"id": "first_lng", "x": "2025-05", "date": "2025-05", "label": "First LNG export recorded by ANSD", "description": "ANSD's bulletins first print an LNG export line with a positive value in May 2025 (9.0 billion FCFA, 36 thousand tonnes). No approved source gives the cargo date.", "priority": "core", "sources": ["ANSD, BMSCE monthly bulletins"]}]

## s9-oil-destinations
- section 9 | type bar | rubric ['9.1', '9.2'] | script analysis/s9/oil_arrival.py
- title: Where the first crude went, 2024: crude oil and fish exports by destination (BACI)
- subtitle: Million current US dollars, Senegal as exporter. Crude goes to Asia and Europe, fish splits between Europe and the neighbours
- x_label: Destination
- y_label: Exports, million current US dollars
- units: million current US dollars
- source: CEPII BACI HS02 V202601 (2002-2024), Senegal as exporter, values FOB in current US dollars | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (crude export shares by volume, printed p.13, PDF page 30, quote checked by script against the saved file) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Senegal's first crude went far: 63.5% to China, 27.6% to Europe and 0.7% to Sub-Saharan Africa in 2024, by value on BACI. On BACI by value, after China the largest buyers were Netherlands (9.4%) and Spain (8.3%). BCEAO counts volume and gives a different order: China 65.0%, Italy 16.2%, Netherlands 9.0% and Spain 8.3%. Fish, the largest non-oil export, splits between Europe (40.2%) and Sub-Saharan Africa (38.5%), and its single largest buyer is next door, Côte d'Ivoire (23.9%). A homogeneous good shipped by tanker goes where the price is, so distance matters less for crude than for the goods in our gravity section.
- note: Both panels are CEPII BACI 2024 exports from Senegal in million current US dollars, FOB, partner-reconciled. Crude oil is HS 2709, fish is HS chapter 03. Partners below 0.5% of crude are grouped in All others. BACI's crude total for 2024 is 919 million US dollars across 13 partners. By value, 63.5% went to China, 27.6% to Europe (Netherlands, Spain, Germany, Italy, Gibraltar and United Kingdom) and 8.2% to the United States. BCEAO's balance of payments report counts volume, not value, and gives a different order for 2024 crude: China 65.0%, Italy 16.2%, Netherlands 9.0% and Spain 8.3% (quote: 'les exportations de pétrole brut sont majoritairement destinées à la Chine, qui absorbe 65,0% du volume exporté, suivie de l'Italie (16,2%), des Pays-Bas (9,0%) et de l'Espagne (8,3%)'). Italy, second by volume in BCEAO's report, is 3.5% of crude by value in BACI, so the two sources do not agree on the partner detail and both are shown. Fish went mostly to Sub-Saharan Africa (38.5% of 422 million) and Europe (40.2%). No partner detail exists yet for 2025 crude in the approved files (the keyless Comtrade preview gives totals only, and BACI 2025 arrives in 2027).
- series: ['Crude oil (HS 2709), 2024', 'Fish (HS 03), 2024']

## s9-rer-under-peg
- section 9 | type line | rubric ['X2', '9.2'] | script analysis/s9/peg.py
- title: The peg twist: Senegal's effective and bilateral real exchange rates, 2010-2025
- subtitle: IMF real and nominal effective rates, our bilateral real rate against the euro area, and a France-only check, 2010 = 100
- x_label: Year
- y_label: Index, 2010 = 100 (up = Senegal more expensive)
- units: index, 2010 = 100
- rank: {"global": null, "global_n": 0, "regional": 25, "regional_n": 42, "year": 2025, "index": "Real effective exchange rate change 2022-2025, IMF Africa REO (1 = smallest real appreciation, Sub-Saharan Africa only)"}
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), EREER: real effective exchange rate, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/EREER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), ENEER: nominal effective exchange rate, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/ENEER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, FP.CPI.TOTL.ZG (inflation, consumer prices, annual %, Senegal and the euro area) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, FP.CPI.TOTL (consumer price index, 2010 = 100, Senegal and France) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07 | approved | manifest=yes
- takeaway: A real appreciation did happen: the IMF real effective rate rose 8.2% from 2022 to 2025. But the nominal effective rate rose more (13.3%), and against the euro area, where the peg shuts the nominal channel, Senegal got slightly cheaper (-2.4%). The appreciation came through the euro and partner currencies, not through Senegalese prices.
- note: Every line is an index number with 2010 = 100, and a rise means Senegal became more expensive relative to its trading partners (a real appreciation). The IMF real and nominal effective exchange rates come from the IMF's Africa Regional Economic Outlook database (annual, trade-weighted, weights not published in the file). Our bilateral real rate against the euro area is the ratio of Senegal's consumer price level to the euro area's, both built by cumulating World Bank WDI inflation rates from 2010, because the CFA franc has been fixed at 655.957 per euro since 1999 so the nominal term drops out. Between 2022 and 2025 the real effective rate rose 8.2% and the nominal effective rate 13.3%, while the bilateral real rate against the euro area moved -2.4%. Since 2023, the last year before oil, the real effective rate is +5.7% and the bilateral rate -2.4%. Senegal's 2022-2025 real appreciation ranks 25 of 42 among Sub-Saharan economies in the IMF Africa file (1 = smallest real appreciation). No global rank is possible because the IMF publishes this series for Africa only and WDI has no REER for Senegal. The euro area is Senegal's main supplier but not its only partner, so the bilateral line misses the naira, the cedi, the dollar and the yuan. As a check, the dotted line is the same bilateral rate against France alone, from WDI's published CPI indexes: 106.5 in 2025, +0.3% since 2022, so about flat against France and above its 2010 level. France's inflation ran below the euro area average in 2022 and 2023, which is why the two bilateral lines differ.
- series: ['Real effective exchange rate (IMF)', 'Nominal effective exchange rate (IMF)', 'Bilateral real rate vs euro area (ours, from WDI CPIs)', 'Bilateral real rate vs France (check, WDI CPI indexes)']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]

## s9-sector-shares
- section 9 | type line | rubric ['X2', '9.2'] | script analysis/s9/growth_sectors.py
- title: Is anything moving out of farms and factories? Value added shares of GDP, Senegal, 2010-2025
- subtitle: World Bank WDI, percent of GDP
- x_label: Year
- y_label: Value added, percent of GDP
- units: percent of GDP
- source: World Bank WDI, NV.IND.MANF.ZS (Manufacturing, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.IND.MANF.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NV.AGR.TOTL.ZS (Agriculture, forestry and fishing, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.AGR.TOTL.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NV.SRV.TOTL.ZS (Services, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.SRV.TOTL.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- takeaway: Manufacturing's share of GDP was already sliding before oil, from 17.0% in 2015 to 14.5% in 2023, and reached 13.2% in 2025. The trend predates oil, and services did not boom (51.4% in 2015, 49.6% in 2023 and 46.3% in 2025), so the data show no resource movement into non-traded sectors yet.
- note: Value added of manufacturing, of agriculture, forestry and fishing, and of services as a share of GDP, World Bank WDI, Senegal, 2010-2025. The resource movement effect of Dutch disease would pull labour and capital out of farming, fishing and factories and into oil and non-traded services. Manufacturing fell from 17.0% of GDP in 2015 to 14.5% in 2023, before oil, and to 13.2% in 2025. Services went from 51.4% to 49.6% and 46.3%, agriculture from 14.3% to 17.4% and 17.1%. The shares do not sum to 100 because industry outside manufacturing (construction, mining, utilities and now oil and gas) and net taxes are left out. The 2025 values are the newest WDI release and may be revised. Offshore platforms employ few people, so this channel was expected to be weak in Senegal.
- series: ['Manufacturing', 'Agriculture, forestry and fishing', 'Services']
- events: [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]

## s9-timeline
- section 9 | type table | rubric ['9.1'] | script analysis/s9/timeline.py
- title: From discovery to first oil and a debt crisis: the dated events behind the case study
- subtitle: Each event with its approved source and the quote that supports it
- units: dates
- source: IMF Country Report 19/28, Selected Issues (Jan 2019): discoveries, the 2019 production plan and Table 1 (owners and shares in 2019) | https://www.imf.org/-/media/files/publications/cr/2019/cr1928-senegal-si.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023002.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 24/226 (June 2024): program approval date | https://www.imf.org/en/news/articles/2024/06/18/pr24226-senegal-imf-staff-concludes-mission-2nd-reviews-eff-ecf-rsf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 25/282 (Aug 2025): audit and debt revision | https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: first oil and first GTA well, local content law and the Sangomar partners (Box 3) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Histoire du franc CFA: the 1999 euro peg at 655.957 FCFA per euro | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07 | approved | manifest=yes
- source: IMF Country Report 23/435 (Dec 2023): production delay | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023003.pdf | 2026-11-07 | approved | manifest=yes
- source: IMF Press Release 26/282 (1 Sep 2026): staff-level agreement | https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement | 2026-11-07 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07 | approved | manifest=yes
- source: ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09 | approved | manifest=yes
- takeaway: Ten years passed between the 2014 discovery and first oil on 11 June 2024, and the money arrived into a hidden-debt crisis that surfaced in 2025. The policy response to the Dutch disease risk was written before production: a local content law in 2019 and a revenue law with a stabilization fund and an intergenerational fund in 2022.
- note: 19 dated events. Every row rests on a quote from a saved file of an approved source (IMF country reports and press releases, BCEAO reports and web pages, the World Bank's Macro Poverty Outlook, ANSD bulletins), checked by script before it was written here. Dates about the oil and gas start-up come from BCEAO's 2024 balance of payments report only. The owners and their shares are the IMF's table of January 2019, years before first oil, and BCEAO's 2024 report names the Sangomar partners. Not stated because no approved source gives them: the owners' shares at first oil and the first LNG cargo date. The ANSD row is a data observation, the month the LNG export line first turns positive.
- columns: ['When', 'What happened', 'Source', 'Quote checked in the source file']
  - row: ['12 January 1994', 'CFA franc devalued by 50% against the French franc', 'BCEAO chronology of the BCEAO and WAEMU (Oct 2025 edition)', 'Le franc CFA est dévalué de 50% par rapport au fran']
  - row: ['1 January 1999', 'CFA franc pegged to the euro at 655.957 FCFA per euro', 'BCEAO, Histoire du franc CFA (web page)', "Arrimage du FCFA à l'euro 1er janvier 1999 655,957 FCFA = 1 euro"]
  - row: ['2014', 'Oil found in the SNE field off Dakar, the field now called Sangomar', 'IMF Country Report 19/28, Selected Issues (Jan 2019)', 'In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field']
  - row: ['2016', 'Gas found in the Grand Tortue Ahmeyim (GTA) field, an area shared with Mauritania', 'IMF Country Report 19/28, Selected Issues (Jan 2019)', 'large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016. The GTA area is shared between Senegal and Mauritania']
  - row: ['2019', 'Local content law for the hydrocarbon sector (Loi n°2019-04)', 'BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8)', "Depuis l'adoption de la Loi n°2019-04 sur le contenu local dans le secteur des hydrocarbures"]
  - row: ['January 2019', 'IMF expected production to start in 2022', 'IMF Country Report 19/28, Selected Issues (Jan 2019)', 'production is expected to start in 2022']
  - row: ['January 2019', "IMF lists Cairn Energy as Sangomar's operator with 40%, next to Woodside (35%), FAR (15%) and Petrosen (10%)", 'IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1', 'Sangomar Block Cairn Energy PLC (40%) ● Woodside (35%)● FAR (15%)● Petrosen (10%)']
  - row: ['January 2019', 'IMF lists Kosmos as operator of the block that holds GTA with 30%, next to BP (60%) and Petrosen (10%)', 'IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1', 'Saint Louis off-shore profond Block (Greater Tortue deposit) Kosmos (30%) ● BP (60%)● Petrosen (10%)']
  - row: ['2022', 'Hydrocarbon revenue law: a fiscal rule excluding resource revenue, a stabilization fund and an intergenerational fund', 'IMF Country Report 23/250 (July 2023), Annex IV (printed p.50)', 'In 2022, the law on the management of hydrocarbons created a new fiscal framework']
  - row: ['26 June 2023', 'IMF Executive Board approves the EFF/ECF and RSF arrangements', 'IMF Press Release 24/226 (June 2024)', 'The EFF/ECF and RSF arrangements were approved by the IMF Executive Board on June 26, 2023']
  - row: ['December 2023', 'IMF expects oil production to be delayed (to the second half of 2024)', 'IMF Country Report 23/435 (Dec 2023)', 'Oil production is expected to be delayed in the Sangomar field']
  - row: ['2024', 'BCEAO names Woodside, MODEC and Subsea7 as the partners at Sangomar, with more than 775 billion FCFA of local spending', 'BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8)', 'A Sangomar, les partenaires Woodside, MODEC et Subsea7 totalisent plus de 775 milliards de francs CFA']
  - row: ['11 June 2024', 'Sangomar first oil', 'BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (printed p.6 and Box 3)', 'First Oil de Sangomar (11 juin)']
  - row: ['31 December 2024', 'First GTA well opened', 'BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (Box 3)', 'Grand Tortue Ahmeyim (GTA, 31 décembre)']
  - row: ['12 February 2025', 'Court of Auditors report on 2019-2023 public finances published', 'IMF Press Release 25/282 (Aug 2025)', "Court of Auditors' report published on February 12, 2025"]
  - row: ['May 2025', "First LNG export recorded in ANSD's monthly trade bulletin", 'ANSD, BMSCE monthly bulletins (data, not a cargo date)', 'LNG line first positive: 9.0 billion FCFA, 36 thousand tonnes']
  - row: ['August 2025', 'Central government debt revised from 74.4% to 111.0% of GDP at end-2023', 'IMF Press Release 25/282 (Aug 2025)', 'revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023']
  - row: ['April 2026', 'World Bank: hydrocarbon production is already at capacity and eases from its 2025 peak', 'World Bank Macro Poverty Outlook, Senegal, April 2026', 'as hydrocarbon production, already at capacity, eases from its 2025 peak']
  - row: ['1 September 2026', 'IMF staff-level agreement on a new 36-month ECF (about 2.2 billion US dollars), subject to Board approval', 'IMF Press Release 26/282 (1 Sep 2026)', 'Financial envelope: about US$2.2 billion']

## s9-waemu-inflation
- section 9 | type bar | rubric ['X2', '9.2'] | script analysis/s9/peg.py
- title: Inflation across the CFA franc zone: WAEMU countries, 2023-2025 averages and September 2026
- subtitle: BCEAO monthly statistical bulletin, consumer prices, percent
- x_label: Period
- y_label: Consumer price inflation, percent
- units: percent
- source: BCEAO, Bulletin mensuel des statistiques, September 2026, Tableau 2.3.2.1 (inflation by WAEMU member) | https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: Inside the CFA franc zone the picture is mixed. Senegal's 2025 inflation of 1.4% was above the WAEMU average of 0.0% and ranked 7 of 8 (1 = lowest), while in September 2026 it was 1.0% against 1.9% and ranked 2 of 8. One year above the zone average at a very low level is a point to watch, not yet a trend.
- note: Consumer price inflation in the eight WAEMU countries, which all use the CFA franc, from BCEAO's monthly statistical bulletin of September 2026: annual averages for 2023, 2024 and 2025 and the year-on-year rate for September 2026. Within a monetary union the nominal rate between members is fixed, so a country whose prices rise faster than its neighbours' loses competitiveness against them, and a spending effect from oil money would show up here first. In 2025 Senegal's inflation (1.4%) was above the WAEMU average of 0.0% and ranked 7 of 8 WAEMU countries (1 = lowest). In September 2026 (1.0%) it was below the average of 1.9% and ranked 2 of 8. Several WAEMU countries had falling prices in 2025, which pulls the zone average down. The bulletin's table gives only these periods, so this is a spot check, not a monthly series.
- series: ['Benin', 'Burkina Faso', "Côte d'Ivoire", 'Guinea-Bissau', 'Mali', 'Niger', 'Senegal', 'Togo', 'WAEMU (8 countries)']

## s9-what-to-watch
- section 9 | type table | rubric ['9.2', 'X2'] | script analysis/s9/watch.py
- title: What to watch: the indicators that would show Dutch disease, and where they stand
- subtitle: Latest readings from the section 9 charts, with the bad sign to look for
- units: mixed, stated in each row
- source: IMF DataMapper, World Economic Outlook (October 2026), PCPIPCH: inflation, all economies | https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), EREER: real effective exchange rate | https://www.imf.org/external/datamapper/api/v1/EREER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), NGDPXO_RPCH: real non-oil GDP growth | https://www.imf.org/external/datamapper/api/v1/NGDPXO_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, World Economic Outlook (October 2026), GGXWDG_NGDP: general government gross debt | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, World Economic Outlook (October 2026), BCA_NGDPD: current account balance | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: IMF DataMapper, AFR Regional Economic Outlook (October 2026), GGRXG_GDP: revenue excluding grants | https://www.imf.org/external/datamapper/api/v1/GGRXG_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, FP.CPI.TOTL.ZG (inflation) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: World Bank WDI, NV.IND.MANF.ZS (manufacturing value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.IND.MANF.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07 | approved | manifest=yes
- source: UN Comtrade public preview, Senegal's own report for 2025: exports by chapter | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07 | approved | manifest=yes
- source: ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09 | approved | manifest=yes
- source: World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (primary income and nominal GDP) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07 | approved | manifest=yes
- source: BCEAO, Bulletin mensuel des statistiques, September 2026 | https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf | 2026-11-07 | approved | manifest=yes
- takeaway: As of the latest data none of the price or sector indicators shows Dutch disease: inflation is below the euro area's, the bilateral real rate is lower than before oil, non-oil exports grew and manufacturing's slide predates oil. The live risks are fiscal and external: debt near 128% of GDP, oil revenue still unpublished, a current account that will move with the oil price, and a production plateau the World Bank already expects.
- note: Each row names an indicator, its latest reading from our charts, and what a Dutch disease signal would look like. Readings are from the IMF (WEO and Africa REO, October 2026), World Bank WDI and the April 2026 Macro Poverty Outlook, BCEAO's 2024 balance of payments report and September 2026 statistical bulletin, UN Comtrade (Senegal's own reports) and ANSD's monthly bulletins to September 2026. The primary income balance is BCEAO's figure in billion CFA francs divided by BCEAO's nominal GDP from the same table. Only 19 months of production sit in the annual data (first oil 11 June 2024 to end-2025) and 28 months in ANSD's monthly data (to September 2026). Dutch disease is a multi-year process, so none of these readings can confirm or rule it out yet.
- columns: ['What to watch', 'Latest reading', 'What would signal Dutch disease', 'Source (chart)']
  - row: ['Inflation gap with the euro area (the price channel)', '-1.0 points in 2025, -1.5 in 2024', "Senegal's inflation staying above the euro area's for several years in a row", 'World Bank WDI (s9-inflation-gap)']
  - row: ['Inflation against the other CFA franc countries', '2025: 1.4% against a WAEMU average of 0.0%, rank 7 of 8 (1 = lowest). September 2026: 1.0% against 1.9%, rank 2 of 8', 'Senegal persistently above the zone average, which it was in 2025 but not in September 2026', 'BCEAO monthly bulletin (s9-waemu-inflation)']
  - row: ['Bilateral real exchange rate against the euro area (ours)', '97.7 in 2025 (2010 = 100), -2.4% since 2022', 'A rising index, which under the peg can only come from Senegalese prices', 'Our calculation from World Bank WDI inflation (s9-rer-under-peg)']
  - row: ['IMF real effective exchange rate', '101.1 in 2025 (2010 = 100), +8.2% since 2022, rank 25 of 42 in Sub-Saharan Africa (1 = smallest rise)', 'Further real appreciation that is not explained by the euro or by partner currencies', 'IMF Africa Regional Economic Outlook (s9-rer-under-peg)']
  - row: ['Growth outside oil and gas', '2.2% in 2025 and 3.0% in 2024, against 6.2% a year in 2015-2019. IMF staff: 4.7% year on year in Q1 2026', 'Non-oil growth staying below its pre-oil average once the debt crisis fades', 'IMF Africa REO and press release (s9-growth-split)']
  - row: ['Non-oil exports (total minus HS 2709, 2710 and 2711)', "5.7 billion US dollars in 2025, 4.3 billion in 2024, 4.2 billion in 2023 (Senegal's own report)", 'Falling non-oil exports, fish and chemicals in particular, while oil exports rise', 'UN Comtrade, Senegal as reporter (s9-export-mix)']
  - row: ['Manufacturing share of GDP (the resource movement channel)', '13.2% in 2025, 14.5% in 2023, 17.0% in 2015', 'A faster decline after 2024 than before it, with services rising', 'World Bank WDI (s9-sector-shares)']
  - row: ['Government revenue and the oil take', 'Revenue excluding grants 20.3% of GDP in 2025, 19.7% in 2023. Actual oil and gas revenue for 2024 and 2025 not yet published by an approved source. IMF 2019 plan: 0.5% of GDP in 2022 and 0.9% in 2023, 1.6% a year on average over 2024 to 2040, about 1.5% over 25 years and around 3% at the 2030 peak', 'A revenue jump spent on non-traded goods and wages, rather than saved in the two funds or used to cut debt', 'IMF Africa REO and country reports (s9-fiscal-balance)']
  - row: ['Public debt', '127.7% of GDP in 2025 (IMF WEO), rank 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest). World Bank: 118.9% in 2025, 118.2% forecast for 2028. New IMF program agreed at staff level on 1 September 2026', 'Borrowing against future oil revenue, which is the Norway lesson in reverse', 'IMF WEO, World Bank MPO, IMF press release (s9-debt)']
  - row: ['Current account', '-1.2% of GDP in 2025 (IMF), -5.5% (World Bank), from -19.8% in 2023', 'The balance swinging with the oil price, as class showed for oil exporters, and widening again if volumes fall', 'IMF WEO, World Bank MPO, BCEAO (s9-current-account)']
  - row: ['Profits and interest paid abroad (GDP versus GNI)', 'BCEAO primary income balance -5.5% of GDP in 2024, -3.7% in 2023 (negative = net payments abroad)', 'A larger primary income deficit as foreign operators repatriate oil profits, so GNI grows less than GDP', 'BCEAO balance of payments 2024, Tableau 1']
  - row: ['Crude volumes (the plateau)', 'January to September 2026: 4.29 million tonnes, +13.1% on the same months of 2025. World Bank: output already at capacity, easing from its 2025 peak', 'Tonnes falling from 2026 on while export values depend on the oil price', 'ANSD monthly bulletins, World Bank MPO (s9-monthly-tonnes)']
