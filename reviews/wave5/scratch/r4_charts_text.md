====================================================================================================
ID gravity-coefficients | section gravity | type table | script analysis/gravity/gravity.py
TITLE Gravity regression for Senegal's exports, 2003-2024
SUBTITLE Dependent variable: Senegal's goods exports to each partner. Her Problem Set 1 Q2 template, pooled with year effects
UNITS elasticities for log variables, log points for dummies | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07
PENDING ['G1.8']
TAKEAWAY Senegal's exports follow gravity: a partner with 10% more GDP buys 8.2% more and a partner 10% farther away buys 10.5% less (distance elasticity -1.17 in the full OLS, -0.61 in PPML, which keeps the zero flows and weights big flows more). The OLS distance effect is between Ramondo's two world-sample estimates (-1.12 for 2000 and -1.46 for 2024, class slide 8) and about 2.5 times Feyrer's Suez sea-distance estimate of -0.46 (slide 27), and sharing a border or WAEMU membership raises exports several times over in both estimators (9 and 5 times in OLS, 12 and 5 times in PPML).
NOTE log(exports) = a + b1 log(GDP partner) + b2 log(distance) + c1 border + c2 France + c3 ECOWAS + c4 WAEMU + year effects. No importer fixed effects: with one exporter they would absorb distance and every partner-level variable. Standard errors in parentheses are clustered by partner (each partner appears up to 22 times). France is a single partner, so its row uses heteroskedasticity-robust (HC1) standard errors instead. *** p below 0.01, ** p below 0.05, * p below 0.1. Cells without a star show the p-value. Percent effects for a 10% step use the exact formula, 1.1 to the power of the unrounded coefficient minus 1, for GDP and distance alike: 0.8222 gives 8.2% and -1.1659 gives -10.5%. From the rounded 0.82 the same formula gives 8.1%, so the figure in the text comes from the unrounded coefficient. Sample: Senegal's goods exports to every country that appears as an importer in BACI, 2003 to 2024 (201 partners, 4362 partner-years, of which 907 or 21% record zero exports). OLS uses the 3455 positive flows, PPML uses all 4362. Partners without World Bank coordinates or WDI GDP are dropped (0.19% of Senegal's exports). Distance is the great-circle distance between Dakar and the partner capital from World Bank coordinates, a fallback used pending the professor's approval of the CEPII Gravity dataset. Known coordinate issues: Mali's World Bank point sits 115 km from Bamako, and Cote d'Ivoire's point is labelled Yamoussoukro but sits at Abidjan. BACI values are mirror-reconciled from both partners' customs reports. Against WDI's balance-of-payments goods series (BX.GSR.MRCH.CD and BM.GSR.MRCH.CD, 2003 to 2023), they run close for Senegal's exports (median gap plus 6%), unlike imports, which are 31% to 56% above WDI and are not used here. 2003 is the first complete BACI year for Senegal. 2024 is the least complete BACI year and the year crude oil exports took off (HS 2709, 919 million US$, against at most 34 million a year in 2003-2023). Dummies: land border (Mauritania, Mali, Guinea, Guinea-Bissau, The Gambia, from the World Bank country overview and WTO TPR 2003), France as former colonial power (World Bank CPF FY20-24 and IEG 2006), ECOWAS and WAEMU membership from the WTO RTA database and BCEAO via config/peers.json, cross-checked with DESTA v2.3 and with the WTO's list of the 15 ECOWAS members (WTO Trade Policy Review of the WAEMU members, 2017, footnote 14). ECOWAS membership is as it stood in 2003 to 2024: Burkina Faso, Mali and Niger left only on 29 Jan 2025, Guinea is a member although DESTA omits it, and Mauritania is not an ECOWAS member in the WTO list although DESTA's dyads pair it with the 1993 ECOWAS treaty (no saved source gives its withdrawal, so no date is stated). Every WAEMU partner uses the CFA franc and no other partner does, so WAEMU membership and common currency are one dummy. A French-language dummy is not coded because no approved file carries official languages. It waits for the CEPII Gravity dataset, pending the professor's approval. Senegal's own GDP is absorbed by the year effects. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46.
  COLUMNS Variable | OLS, size and distance | OLS, full (her template) | PPML, full (keeps zeros) | In plain English (full OLS)
  ROW log partner GDP (current US$) | 0.77 (0.07)*** | 0.82 (0.07)*** | 0.72 (0.08)*** | A partner with 10% more GDP buys about 8.2% more from Senegal (elasticity 0.82). Exports scale almost one for one with partner size. Effect is statistically clear (p below 0.01).
  ROW log distance, Dakar to partner capital (km) | -2.37 (0.21)*** | -1.17 (0.34)*** | -0.61 (0.32)* | A partner 10% farther from Dakar buys about 10.5% less (elasticity -1.17). Doubling the distance cuts exports by about 55%. Effect is statistically clear (p below 0.01).
  ROW Shares a land border with Senegal (5 partners) |  | 2.25 (0.73)*** | 2.48 (0.43)*** | A land neighbour buys about 9.5 times what its GDP, distance and bloc membership predict (exp(2.25) = 9.47). Effect is statistically clear (p below 0.01), with only five neighbours behind it.
  ROW France, former colonial power (1 partner) |  | 2.30 (0.14)*** | 0.41 (0.14)*** | France buys about 10.0 times what its size and distance predict (exp(2.30) = 10.00). One partner carries this estimate, so it is really a France effect. Effect is statistically clear (p below 0.01).
  ROW ECOWAS member (14 partners in 2003-2024, the 15 members minus Senegal) |  | 2.62 (0.70)*** | 0.72 (0.48), p = 0.14 | An ECOWAS partner buys about 13.7 times what its size and distance predict (exp(2.62) = 13.71). Effect is statistically clear (p below 0.01).
  ROW WAEMU member, also CFA franc common currency (7 partners) |  | 1.60 (0.39)*** | 1.61 (0.32)*** | A WAEMU partner, which also uses the CFA franc, buys about 4.9 times more on top of the ECOWAS effect (exp(1.60) = 4.94). ECOWAS plus WAEMU together: 67.7 times. The extra WAEMU effect is statistically clear (p below 0.01). Common currency and WAEMU membership are the same partners, so this one number carries both.
  ROW Year effects | yes | yes | yes | One dummy per year, 2003 to 2024. They absorb Senegal's own GDP and world shocks.
  ROW Observations (partner-years) | 3455 | 3455 | 4362 | OLS drops the 907 partner-years with zero exports because log(0) is undefined. PPML keeps them.
  ROW Partners | 193 | 193 | 201 | 
  ROW R squared (PPML: squared correlation of fitted and actual exports) | 0.39 | 0.45 | 0.61 | Ramondo's world-sample OLS fits were 0.77 (2000) and 0.63 (2024), slide 8.
====================================================================================================
ID gravity-distance-elasticity-by-year | section gravity | type line | script analysis/gravity/gravity.py
TITLE Distance elasticity of Senegal's exports, year by year, against the class benchmarks
SUBTITLE Cross-section OLS for each year. More negative means distance bites harder
UNITS elasticity | X Year | Y Coefficient on log distance (elasticity, unitless)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07
PENDING ['G1.8']
TAKEAWAY With size and distance only, Senegal's distance elasticity ranges from -2.85 to -1.86 across years (pooled -2.37), which is steeper than both of Ramondo's world-sample estimates (-1.12 for 2000 and -1.46 for 2024, class slide 8) and about 5.2 times Feyrer's Suez sea-distance estimate of -0.46 (slide 27). Adding the border and bloc dummies moves the yearly average from -2.41 to -1.23, because part of what looks like distance is really the West African neighbourhood.
NOTE Each point is a separate OLS on that year's positive export flows, with HC1 standard errors. The core line uses log GDP and log distance only, the same regressors as the class slide (which also has exporter GDP, absorbed here because Senegal is the only exporter). Pooled 2003-2024 estimates with year effects: core -2.37, full -1.17, PPML full -0.61. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46. The class estimates are not our data and are shown only for comparison. Sample and distance caveats: see the coefficients table.
  SERIES Senegal, size and distance only (comparable to class slide 8) [SEN] n=22
    2003:-2.549 2004:-2.205 2005:-2.425 2006:-2.205 2007:-2.091 2008:-1.862 2009:-2.124 2010:-2.265 2011:-2.193 2012:-2.273 2013:-2.333 2014:-2.331 2015:-2.851 2016:-2.564 2017:-2.637 2018:-2.419 2019:-2.661 2020:-2.515 2021:-2.786 2022:-2.34 2023:-2.538 2024:-2.744
  SERIES 95% band, lower [SEN] n=22
    2003:-3.206 2004:-2.738 2005:-3.01 2006:-2.729 2007:-2.562 2008:-2.397 2009:-2.633 2010:-2.791 2011:-2.677 2012:-2.78 2013:-2.804 2014:-2.778 2015:-3.404 2016:-3.08 2017:-3.165 2018:-3.062 2019:-3.132 2020:-3.078 2021:-3.381 2022:-2.961 2023:-3.251 2024:-3.347
    dash: "dot"
  SERIES 95% band, upper [SEN] n=22
    2003:-1.893 2004:-1.671 2005:-1.839 2006:-1.68 2007:-1.62 2008:-1.327 2009:-1.614 2010:-1.738 2011:-1.708 2012:-1.767 2013:-1.863 2014:-1.884 2015:-2.297 2016:-2.049 2017:-2.108 2018:-1.776 2019:-2.189 2020:-1.953 2021:-2.192 2022:-1.719 2023:-1.825 2024:-2.142
    dash: "dot"
  SERIES Senegal, full model (border, France, ECOWAS, WAEMU added) [SEN] n=22
    2003:-1.427 2004:-1.064 2005:-1.177 2006:-0.85 2007:-0.794 2008:-0.168 2009:-0.75 2010:-0.864 2011:-0.9 2012:-0.946 2013:-1.349 2014:-1.407 2015:-1.978 2016:-1.617 2017:-1.643 2018:-1.077 2019:-1.814 2020:-1.213 2021:-1.849 2022:-1.15 2023:-1.497 2024:-1.426
  SERIES Ramondo, world sample (class slide 8) [None] n=2
    2000:-1.12 2024:-1.46
    mode: "markers+lines"
    dash: "dash"
  SERIES Feyrer, Suez sea-distance estimate (class slide 27) [None] n=2
    2000:-0.46 2024:-0.46
    dash: "dash"
====================================================================================================
ID gravity-distance-scatter | section gravity | type scatter | script analysis/gravity/gravity.py
TITLE Senegal's exports fall with distance, 2024
SUBTITLE Each bubble is a partner. Bubble area scales with partner GDP
UNITS US$ million, current prices, and km | X Great-circle distance from Dakar to partner capital, km (log scale) | Y Senegal's exports to partner, US$ million (log scale), 2024
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
PENDING ['G1.8']
TAKEAWAY Distance alone explains 11% of the spread in Senegal's 2024 exports across 157 partners, and the five nearest partners (Gambia, Guinea-Bissau, Mauritania, Cabo Verde, Guinea) are all West African. ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports, which is gravity at work.
NOTE Bubble size is proportional to the square root of partner GDP (current US$), so bubble area scales with GDP. The fitted line is a simple regression of log exports on log distance for 2024 alone, without GDP or dummies, slope -1.81 (HC1 standard error 0.34). The full model's distance elasticity, which holds GDP and the dummies fixed, is -1.17. Sub-Saharan Africa follows the World Bank region list. Sample and distance caveats: see the coefficients table.
OTHER {"x_scale": "log", "y_scale": "log"}
  SERIES Sub-Saharan Africa partners [SEN] n=42
    1082.9:1310.5641 170.9:265.1872 709.6:188.5098 1803.3:157.028 1742.6:141.6646 408.7:94.5358 421.6:80.6932 2255.4:30.9453 3396.8:25.7504 2378.9:24.1138 4180.9:20.1654 2144.4:18.693 649.1:15.2138 2115.1:11.7834 3361.3:10.543 2786.1:8.9673 4279.8:8.3483 834.8:5.4232 3526.2:4.9469 5600.1:3.7214 1187.2:3.0896 4189.0:2.9373 6683.2:2.3177 3123.4:1.8493 4391.2:1.5923 5727.0:0.948 6308.8:0.7467 5537.3:0.6401 7933.6:0.627 5355.6:0.3649 6230.3:0.2652 6905.6:0.2398 6042.5:0.2013 9062.3:0.1265 7054.4:0.1075 5550.0:0.0575 7304.1:0.0344 7026.5:0.0173 6435.5:0.0068 6428.4:0.005 6478.4:0.002 6136.1:0.0011
    mode: "markers"
    size: [7.0, 6.3, 7.0, 7.9, 7.0, 6.3, 6.7, 6.6, 7.5, 6.9, 6.8, 7.8, 6.3, 6.9, 6.9, 9.2, 8.0, 6.5, 6.9, 6.7, 6.4, 7.7, 10.0, 6.7, 6.3, 7.5, 7.8, 6.3, 6.8, 7.4, 8.2, 6.3, 7.0, 6.8, 6.9, 6.8, 6.3, 6.7, 7.3, 6.9, 6.7, 8.4]
    label: ["MLI", "GMB", "GIN", "CIV", "BFA", "GNB", "MRT", "TGO", "CMR", "BEN", "COG", "GHA", "CPV", "NER", "GAB", "NGA", "AGO", "SLE", "TCD", "NAM", "LBR", "COD", "ZAF", "GNQ", "CAF", "UGA", "TZA", "BDI", "MDG", "SDN", "KEN", "LSO", "ZMB", "MUS", "MOZ", "RWA", "COM", "SOM", "ZWE", "BWA", "MWI", "ETH"]
    point_name: ["Mali", "Gambia", "Guinea", "C\u00f4te d'Ivoire", "Burkina Faso", "Guinea-Bissau", "Mauritania", "Togo", "Cameroon", "Benin", "Congo", "Ghana", "Cabo Verde", "Niger", "Gabon", "Nigeria", "Angola", "Sierra Leone", "Chad", "Namibia", "Liberia", "Dem. Rep. of the Congo", "South Africa", "Equatorial Guinea", "Central African Rep.", "Uganda", "United Rep. of Tanzania", "Burundi", "Madagascar", "Sudan", "Kenya", "Lesotho", "Zambia", "Mauritius", "Mozambique", "Rwanda", "Comoros", "Somalia", "Zimbabwe", "Botswana", "Malawi", "Ethiopia"]
    gdp_usd_bn: [26.76, 2.4, 25.01, 87.11, 23.14, 2.2, 10.88, 10.64, 53.3, 21.48, 15.72, 83.29, 2.71, 19.73, 20.9, 252.26, 103.08, 6.97, 19.91, 13.64, 4.78, 75.72, 401.14, 13.25, 2.75, 53.91, 79.24, 3.04, 17.59, 49.67, 120.4, 2.39, 25.3, 14.94, 22.75, 15.11, 1.61, 11.97, 41.52, 19.29, 11.31, 149.74]
  SERIES Other partners [SEN] n=115
    12275.4:1027.2881 9674.3:673.5269 4261.6:601.3842 3153.6:294.1772 6365.8:282.9821 17366.7:201.3923 4630.0:136.1985 4168.5:106.5977 4372.4:99.9938 4204.4:95.6816 5523.2:93.4228 5007.2:93.1924 7526.9:68.9808 4764.4:67.4159 2392.6:63.319 13321.0:50.8665 5764.1:43.6409 13117.7:40.9067 13920.8:38.4843 4467.8:29.6684 12661.1:27.8055 5564.0:22.1136 8614.4:21.6542 2789.1:19.641 4793.1:19.3401 5247.8:17.5365 9208.5:14.3019 13318.7:12.3088 11094.4:9.9104 14410.3:9.3712 5378.4:8.4278 13028.9:8.3948 12495.5:6.5707 3676.2:6.251 6384.1:5.0883 13284.6:4.7055 5646.0:4.4765 5838.5:4.3011 5226.1:3.4703 4843.4:1.9306 5504.7:1.8878 16833.9:1.8127 7774.7:1.7733 3954.5:1.6565 4405.4:1.5464 4974.1:1.4945 5842.1:1.3432 4869.8:1.3232 5536.4:1.2719 14334.0:1.1465 3181.4:1.1262 6752.3:1.1242 13866.3:1.0725 6289.8:1.0623 5259.0:1.0158 4646.4:0.9378 5705.9:0.7892 4523.1:0.6907 5572.0:0.6651 7169.8:0.6493 6634.0:0.5074 7964.1:0.4889 5582.7:0.4624 4954.5:0.3995 6099.2:0.3771 4880.9:0.3616 6855.8:0.3609 7230.4:0.3484 4429.7:0.2776 6042.3:0.2569 8665.7:0.235 5848.0:0.1844 7417.7:0.1338 5746.7:0.1241 5716.1:0.1152 5720.1:0.111 4582.0:0.0909 4742.3:0.0902 6984.6:0.0897 4234.5:0.0893 4883.6:0.0846 6911.1:0.0695 4653.9:0.0691 6223.8:0.0503 17557.8:0.0456 13024.7:0.03 6857.0:0.0294 6763.0:0.0277 6518.5:0.0275 7484.3:0.021 7818.6:0.0193 4667.5:0.0183 4690.2:0.0156 11695.9:0.0146 7582.3:0.0124 7125.0:0.0118 6238.5:0.0097 9995.3:0.0082 3685.0:0.0065 4800.2:0.0063 15937.3:0.006 7230.5:0.005 6589.5:0.0041 7697.3:0.0036 7206.1:0.0024 14901.6:0.0014 6316.4:0.0013 4545.3:0.0004 5846.7:0.0003 10593.2:0.0003 6554.0:0.0002 6778.5:0.0002 7046.7:0.0002 4787.8:0.0001 8662.4:0.0
    mode: "markers"
    size: [33.2, 18.2, 12.2, 14.3, 40.0, 14.3, 12.9, 15.7, 18.1, 17.2, 10.4, 19.6, 10.7, 15.3, 8.5, 10.8, 7.8, 14.6, 18.9, 11.1, 10.3, 13.3, 14.5, 9.5, 9.2, 9.9, 9.8, 10.0, 10.2, 10.3, 12.0, 10.1, 10.6, 7.4, 15.5, 7.4, 10.6, 7.0, 10.1, 10.6, 7.1, 9.2, 9.6, 7.0, 10.9, 8.1, 8.7, 9.7, 7.2, 6.8, 9.3, 13.0, 13.4, 10.1, 9.9, 7.0, 7.0, 7.0, 6.8, 10.3, 7.2, 8.1, 8.2, 9.0, 9.4, 8.4, 8.5, 8.9, 7.9, 7.3, 8.2, 7.8, 6.9, 10.9, 7.5, 8.2, 7.7, 6.3, 11.0, 6.4, 7.9, 8.2, 7.9, 7.3, 6.2, 7.4, 7.8, 7.8, 9.3, 7.2, 8.1, 6.6, 7.1, 7.7, 6.4, 7.4, 7.5, 6.5, 7.4, 6.8, 6.3, 8.0, 7.0, 7.2, 9.4, 6.5, 6.8, 6.5, 7.3, 8.0, 6.4, 6.6, 7.7, 7.0, 9.4]
    label: ["CHN", "IND", "CHE", "ESP", "USA", "AUS", "NLD", "ITA", "GBR", "FRA", "NOR", "DEU", "ARE", "BRA", "MAR", "SGP", "LTU", "KOR", "JPN", "BEL", "VNM", "TUR", "MEX", "PRT", "GRC", "EGY", "PAK", "HKG", "BGD", "PHL", "POL", "MYS", "THA", "TUN", "CAN", "MAC", "ISR", "HTI", "DNK", "AUT", "ISL", "NZL", "CHL", "MLT", "IRL", "BGR", "UKR", "CZE", "CYP", "BRN", "DZA", "SAU", "IDN", "COL", "ROU", "ALB", "LBN", "GUY", "MDA", "IRN", "GEO", "OMN", "DOM", "HUN", "FIN", "SVK", "KWT", "QAT", "LUX", "EST", "UZB", "BLR", "NIC", "SWE", "JOR", "VEN", "SVN", "ATG", "ARG", "SUR", "SRB", "ECU", "HRV", "PRY", "TON", "KHM", "URY", "PAN", "IRQ", "HND", "GTM", "MNE", "BIH", "MMR", "BLZ", "BHR", "BOL", "MDV", "LBY", "MKD", "TLS", "CRI", "ARM", "SLV", "PER", "PYF", "BHS", "BRB", "LVA", "LKA", "DJI", "CYM", "AZE", "TTO", "KAZ"]
    point_name: ["China", "India", "Switzerland", "Spain", "USA", "Australia", "Netherlands", "Italy", "United Kingdom", "France", "Norway", "Germany", "United Arab Emirates", "Brazil", "Morocco", "Singapore", "Lithuania", "Rep. of Korea", "Japan", "Belgium", "Viet Nam", "T\u00fcrkiye", "Mexico", "Portugal", "Greece", "Egypt", "Pakistan", "China, Hong Kong SAR", "Bangladesh", "Philippines", "Poland", "Malaysia", "Thailand", "Tunisia", "Canada", "China, Macao SAR", "Israel", "Haiti", "Denmark", "Austria", "Iceland", "New Zealand", "Chile", "Malta", "Ireland", "Bulgaria", "Ukraine", "Czechia", "Cyprus", "Brunei Darussalam", "Algeria", "Saudi Arabia", "Indonesia", "Colombia", "Romania", "Albania", "Lebanon", "Guyana", "Rep. of Moldova", "Iran", "Georgia", "Oman", "Dominican Rep.", "Hungary", "Finland", "Slovakia", "Kuwait", "Qatar", "Luxembourg", "Estonia", "Uzbekistan", "Belarus", "Nicaragua", "Sweden", "Jordan", "Venezuela", "Slovenia", "Antigua and Barbuda", "Argentina", "Suriname", "Serbia", "Ecuador", "Croatia", "Paraguay", "Tonga", "Cambodia", "Uruguay", "Panama", "Iraq", "Honduras", "Guatemala", "Montenegro", "Bosnia Herzegovina", "Myanmar", "Belize", "Bahrain", "Bolivia (Plurinational State of)", "Maldives", "Libya", "North Macedonia", "Timor-Leste", "Costa Rica", "Armenia", "El Salvador", "Peru", "French Polynesia", "Bahamas", "Barbados", "Latvia", "Sri Lanka", "Djibouti", "Cayman Isds", "Azerbaijan", "Trinidad and Tobago", "Kazakhstan"]
    gdp_usd_bn: [18729.67, 3760.81, 969.92, 1725.67, 29298.01, 1757.02, 1213.94, 2383.44, 3695.54, 3160.44, 500.89, 4685.59, 552.32, 2185.82, 160.61, 572.88, 85.5, 1875.39, 4190.01, 670.98, 476.32, 1359.12, 1830.49, 313.66, 256.24, 389.06, 371.75, 408.37, 450.12, 461.67, 917.77, 422.23, 529.39, 51.41, 2270.08, 49.47, 542.28, 24.26, 424.52, 534.79, 33.19, 261.5, 329.26, 25.04, 609.16, 113.35, 190.83, 347.08, 37.63, 15.34, 269.32, 1254.14, 1396.3, 420.5, 382.56, 27.04, 25.97, 24.66, 18.21, 475.25, 34.19, 107.14, 124.28, 222.85, 298.73, 140.93, 160.9, 216.29, 93.28, 43.13, 121.36, 78.59, 19.7, 604.83, 58.62, 120.57, 72.97, 2.16, 638.37, 4.42, 90.09, 123.8, 92.98, 44.74, 0.65, 46.35, 82.32, 86.52, 279.64, 36.98, 113.22, 8.27, 29.74, 74.07, 3.2, 47.21, 54.88, 7.06, 48.49, 16.95, 1.87, 96.72, 25.96, 34.88, 291.75, 6.32, 15.83, 7.6, 44.0, 99.62, 4.15, 7.77, 74.43, 25.63, 291.48]
  SERIES Fitted line, exports on distance only (slope -1.81) [None] n=2
    170.9:385.3037 17557.8:0.0873
    mode: "lines"
====================================================================================================
ID gravity-partner-residuals | section gravity | type bar | script analysis/gravity/gravity.py
TITLE Who buys more than gravity predicts? Senegal's 20 largest markets, 2020-2024
SUBTITLE Ratio of observed to predicted exports, averaged over five years. 1 = exactly as predicted
UNITS ratio | X Partner (ISO3 code), ranked by the size-and-distance ratio | Y Observed / predicted exports (ratio, log scale)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07
PENDING ['G1.8']
TAKEAWAY Relative to size and distance alone, the biggest gaps are Australia (403 times, 98% of it HS 71, Precious stones and metals (mostly gold)), India (185 times, 76% of it HS 28, Inorganic and organic chemicals), United Arab Emirates (93 times, 96% of it HS 71, Precious stones and metals (mostly gold)), single commodities sold to a few distant buyers that no gravity variable captures. For the West African markets the border and bloc dummies close most of the gap: Mali from 86.0 to 1.5 times, Côte d'Ivoire from 17.6 to 1.5 times, Burkina Faso from 14.3 to 1.3 times.
NOTE Ratio = exp(mean of log observed minus log predicted) over 2020-2024, from the pooled OLS models. Partners ranked by total exports over the window, top 20 shown, each with at least three years of positive exports. The size-and-distance model has no dummies, so neighbours and bloc partners show up as large positive gaps. The full model gives the border, France, ECOWAS and WAEMU dummies credit for part of those gaps. Sample and distance caveats: see the coefficients table.
OTHER {"y_scale": "log"}
  SERIES Size and distance only [SEN] n=20
    AUS:402.885 IND:184.793 ARE:93.329 MLI:85.988 CHE:67.506 CHN:52.778 KOR:45.965 NOR:24.682 CIV:17.577 BFA:14.345 NLD:9.024 ESP:7.251 USA:4.785 ITA:4.74 GIN:4.701 FRA:4.171 GNB:4.088 GBR:3.714 MRT:1.308 GMB:0.991
    point_name: ["Australia", "India", "United Arab Emirates", "Mali", "Switzerland", "China", "Rep. of Korea", "Norway", "C\u00f4te d'Ivoire", "Burkina Faso", "Netherlands", "Spain", "USA", "Italy", "Guinea", "France", "Guinea-Bissau", "United Kingdom", "Mauritania", "Gambia"]
    exports_musd_window: [1068.7, 3677.3, 758.4, 6396.8, 3150.5, 2322.5, 269.9, 407.2, 950.8, 335.6, 425.3, 1072.2, 1313.3, 486.6, 818.4, 508.2, 472.0, 449.2, 464.7, 957.4]
    main_product: ["HS 71, Precious stones and metals (mostly gold)", "HS 28, Inorganic and organic chemicals", "HS 71, Precious stones and metals (mostly gold)", "HS 27, Mineral fuels and oils", "HS 71, Precious stones and metals (mostly gold)", "HS 12, Vegetable products", "HS 03, Fish, crustaceans and molluscs", "HS 26, Ores, slag and ash", "HS 03, Fish, crustaceans and molluscs", "HS 27, Mineral fuels and oils", "HS 27, Mineral fuels and oils", "HS 03, Fish, crustaceans and molluscs", "HS 71, Precious stones and metals (mostly gold)", "HS 03, Fish, crustaceans and molluscs", "HS 03, Fish, crustaceans and molluscs", "HS 03, Fish, crustaceans and molluscs", "HS 72, Base metals and articles", "HS 07, Vegetable products", "HS 72, Base metals and articles", "HS 25, Salt, stone, sulphur, lime and cement"]
    main_product_share_pct: [98.2, 76.4, 96.1, 65.5, 94.7, 50.5, 54.2, 96.6, 68.1, 45.8, 33.1, 31.4, 25.0, 35.0, 15.5, 28.4, 35.4, 51.3, 20.3, 20.6]
  SERIES Full model (border, France, ECOWAS, WAEMU added) [SEN] n=20
    AUS:125.206 IND:112.387 ARE:84.793 MLI:1.476 CHE:118.197 CHN:22.099 KOR:19.914 NOR:32.487 CIV:1.455 BFA:1.324 NLD:14.141 ESP:17.767 USA:4.348 ITA:8.138 GIN:0.671 FRA:0.698 GNB:0.258 GBR:5.9 MRT:4.968 GMB:0.882
    point_name: ["Australia", "India", "United Arab Emirates", "Mali", "Switzerland", "China", "Rep. of Korea", "Norway", "C\u00f4te d'Ivoire", "Burkina Faso", "Netherlands", "Spain", "USA", "Italy", "Guinea", "France", "Guinea-Bissau", "United Kingdom", "Mauritania", "Gambia"]
====================================================================================================
ID gravity-peer-distance-elasticity | section gravity | type bar | script analysis/gravity/gravity.py
TITLE How hard does distance bite? Senegal vs peers, 2003-2024
SUBTITLE Coefficient on log distance from the same size-and-distance OLS run with each country as the exporter
UNITS elasticity | X Exporter | Y Distance elasticity of exports (coefficient on log distance, unitless)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
PENDING ['G1.8']
TAKEAWAY Senegal's distance elasticity of -2.37 compares with Côte d'Ivoire -2.65, Ghana -2.32, Mali -1.56. Distance bites harder for Côte d'Ivoire than for Senegal. All four are steeper than the class world-sample estimate of -1.46 for 2024, so for these West African exporters distance matters more than in the world average.
NOTE Same specification for every exporter: log exports on log partner GDP and log distance from the exporter's capital, pooled 2003-2024 with year effects, positive flows, standard errors clustered by partner. Partner universe is every BACI importer with World Bank coordinates and WDI GDP. The 95% confidence intervals are in each bar's label. Coordinate caveats: Cote d'Ivoire's World Bank point is labelled Yamoussoukro but sits at Abidjan, and Mali's point sits 115 km from Bamako. These coordinates are a fallback pending the professor's approval of the CEPII Gravity dataset. Sample and distance caveats: see the coefficients table. Class benchmarks: Ramondo's gravity deck (EC391, Oct 27 2026), slide 8, OLS on a world sample with CEPII and UN Comtrade data, distance elasticity -1.12 in 2000 and -1.46 in 2024. Slide 27, Feyrer's Suez Canal study, sea-distance elasticity -0.46. Senegal: -2.37 (SE 0.21), GDP elasticity 0.77, R squared 0.39, N 3455. Côte d'Ivoire: -2.65 (SE 0.24), GDP elasticity 1.07, R squared 0.50, N 3466. Ghana: -2.32 (SE 0.19), GDP elasticity 1.32, R squared 0.56, N 3347. Mali: -1.56 (SE 0.32), GDP elasticity 0.93, R squared 0.33, N 2861.
OTHER {"peer_switcher": false}
  SERIES Senegal [SEN] n=1
    Senegal:-2.374
    label: ["-2.37 (95% CI -2.78 to -1.96), GDP elasticity 0.77, N = 3455"]
    ci_low: [-2.784]
    ci_high: [-1.965]
  SERIES Côte d'Ivoire [CIV] n=1
    Côte d'Ivoire:-2.647
    label: ["-2.65 (95% CI -3.12 to -2.18), GDP elasticity 1.07, N = 3466"]
    ci_low: [-3.116]
    ci_high: [-2.177]
  SERIES Ghana [GHA] n=1
    Ghana:-2.321
    label: ["-2.32 (95% CI -2.69 to -1.95), GDP elasticity 1.32, N = 3347"]
    ci_low: [-2.692]
    ci_high: [-1.949]
  SERIES Mali [MLI] n=1
    Mali:-1.562
    label: ["-1.56 (95% CI -2.18 to -0.94), GDP elasticity 0.93, N = 2861"]
    ci_low: [-2.18]
    ci_high: [-0.945]
  SERIES Class benchmark, world sample 2024 (slide 8) [None] n=1
    World, 2024 (class):-1.46
    label: ["-1.46, Ramondo's slide 8"]
====================================================================================================
ID gravity-predicted-vs-observed | section gravity | type scatter | script analysis/gravity/gravity.py
TITLE Predicted vs observed exports by partner, 2024
SUBTITLE Prediction from the pooled full OLS. Points on the 45-degree line are exactly as gravity predicts
UNITS US$ million, current prices | X Predicted exports from the gravity model, US$ million (log scale) | Y Observed exports to partner, US$ million (log scale), 2024
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$ | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country list (capital city, latitude, longitude), used for great-circle distances | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC World Bank, Senegal country overview | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, WAEMU members, common report (Sept 2017), list of ECOWAS members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO RTA database, full RTA list export (RTA 36 ECOWAS, RTA 97 WAEMU) | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, Presentation de l'UMOA (WAEMU members and the CFA franc) | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC DESTA v2.3 dyadic list of treaties (Sept 2025) | https://www.designoftradeagreements.org/media/filer_public/6a/45/6a454835-eef1-44c4-8af2-5557a9552167/desta_list_of_treaties_02_03_dyads.csv | 2026-11-07
PENDING ['G1.8']
TAKEAWAY The gravity model explains 45% of the variation in Senegal's log exports across 157 partners in 2024, with 34 partners more than ten times above their prediction and 30 more than ten times below. The three largest markets show how single commodities pull a few partners off the line: Mali at 1.6 times its prediction (61% of it HS 27, Mineral fuels and oils), China at 64.0 times its prediction (57% of it HS 27, Mineral fuels and oils), India at 119.0 times its prediction (67% of it HS 28, Inorganic and organic chemicals).
NOTE Her Problem Set 1 method plots predicted against observed trade. Our prediction uses partner GDP, distance, the four dummies and the 2024 year effect from the pooled OLS (positive flows, 2003-2024). The problem set swaps GDPs for exporter and importer dummies at this step, which is not possible with one exporter. Squared correlation between predicted and observed log exports in 2024: 0.45. Sample and distance caveats: see the coefficients table.
OTHER {"x_scale": "log", "y_scale": "log"}
  SERIES Partners, 2024 [SEN] n=157
    799.267:1310.5641 16.0548:1027.2881 5.6614:673.5269 4.8325:601.3842 11.0247:294.1772 49.8732:282.9821 192.2162:265.1872 1.5308:201.3923 250.6864:188.5098 122.9293:157.028 43.0123:141.6646 5.2762:136.1985 10.3845:106.5977 14.0869:99.9938 129.6914:95.6816 318.8392:94.5358 2.0745:93.4228 14.619:93.1924 16.921:80.6932 1.567:68.9808 8.2761:67.4159 2.1597:63.319 0.83:50.8665 0.4614:43.6409 2.2402:40.9067 4.048:38.4843 16.8165:30.9453 3.3781:29.6684 0.7566:27.8055 0.5795:25.7504 28.152:24.1138 4.6731:22.1136 3.5857:21.6542 0.1667:20.1654 3.1313:19.641 1.4105:19.3401 19.6101:18.693 1.7889:17.5365 4.7315:15.2138 0.8945:14.3019 0.6285:12.3088 30.1036:11.7834 0.2717:10.543 0.8425:9.9104 0.6342:9.3712 35.941:8.9673 3.5203:8.4278 0.6627:8.3948 0.7614:8.3483 0.838:6.5707 0.5131:6.251 7.6643:5.4232 6.0695:5.0883 0.2469:4.9469 0.1111:4.7055 2.1584:4.4765 0.1613:4.3011 0.1055:3.7214 1.9313:3.4703 3.7271:3.0896 0.6057:2.9373 1.3838:2.3177 2.5515:1.9306 0.2236:1.8878 0.2035:1.8493 0.3315:1.8127 0.9862:1.7733 0.2608:1.6565 0.0376:1.5923 3.1716:1.5464 0.6908:1.4945 0.8789:1.3432 1.777:1.3232 0.2463:1.2719 0.0388:1.1465 2.3696:1.1262 3.4905:1.1242 1.6476:1.0725 1.544:1.0623 1.76:1.0158 0.3182:0.948 0.2302:0.9378 0.1753:0.7892 0.3901:0.7467 0.2202:0.6907 0.1346:0.6651 1.4656:0.6493 0.0311:0.6401 0.0866:0.627 0.1843:0.5074 0.381:0.4889 0.6513:0.4624 1.2099:0.3995 1.2082:0.3771 0.3216:0.3649 0.8447:0.3616 0.6339:0.3609 0.7598:0.3484 0.6737:0.2776 0.5583:0.2652 0.2488:0.2569 0.0197:0.2398 0.3825:0.235 0.1605:0.2013 0.4233:0.1844 0.1028:0.1338 0.0649:0.1265 2.3129:0.1241 0.3416:0.1152 0.6175:0.111 0.1228:0.1075 0.5293:0.0909 0.0282:0.0902 1.9259:0.0897 0.0578:0.0893 0.5843:0.0846 0.5062:0.0695 0.6344:0.0691 0.116:0.0575 0.2477:0.0503 0.0023:0.0456 0.0134:0.0344 0.1078:0.03 0.3653:0.0294 0.3867:0.0277 1.059:0.0275 0.1708:0.021 0.4073:0.0193 0.0865:0.0183 0.0727:0.0173 0.2462:0.0156 0.1797:0.0146 0.0225:0.0124 0.2211:0.0118 0.2922:0.0097 0.0312:0.0082 0.2241:0.0068 0.4876:0.0065 0.151:0.0063 0.0061:0.006 0.1194:0.005 0.392:0.005 0.1481:0.0041 0.1576:0.0036 0.9755:0.0024 0.0763:0.002 0.0179:0.0014 0.1036:0.0013 0.6799:0.0011 0.0832:0.0004 0.2628:0.0003 0.2573:0.0003 0.033:0.0002 0.0531:0.0002 0.3257:0.0002 0.2128:0.0001 0.7865:0.0
    mode: "markers"
    label: ["MLI", "CHN", "IND", "CHE", "ESP", "USA", "GMB", "AUS", "GIN", "CIV", "BFA", "NLD", "ITA", "GBR", "FRA", "GNB", "NOR", "DEU", "MRT", "ARE", "BRA", "MAR", "SGP", "LTU", "KOR", "JPN", "TGO", "BEL", "VNM", "CMR", "BEN", "TUR", "MEX", "COG", "PRT", "GRC", "GHA", "EGY", "CPV", "PAK", "HKG", "NER", "GAB", "BGD", "PHL", "NGA", "POL", "MYS", "AGO", "THA", "TUN", "SLE", "CAN", "TCD", "MAC", "ISR", "HTI", "NAM", "DNK", "LBR", "COD", "ZAF", "AUT", "ISL", "GNQ", "NZL", "CHL", "MLT", "CAF", "IRL", "BGR", "UKR", "CZE", "CYP", "BRN", "DZA", "SAU", "IDN", "COL", "ROU", "UGA", "ALB", "LBN", "TZA", "GUY", "MDA", "IRN", "BDI", "MDG", "GEO", "OMN", "DOM", "HUN", "FIN", "SDN", "SVK", "KWT", "QAT", "LUX", "KEN", "EST", "LSO", "UZB", "ZMB", "BLR", "NIC", "MUS", "SWE", "JOR", "VEN", "MOZ", "SVN", "ATG", "ARG", "SUR", "SRB", "ECU", "HRV", "RWA", "PRY", "TON", "COM", "KHM", "URY", "PAN", "IRQ", "HND", "GTM", "MNE", "SOM", "BIH", "MMR", "BLZ", "BHR", "BOL", "MDV", "ZWE", "LBY", "MKD", "TLS", "BWA", "CRI", "ARM", "SLV", "PER", "MWI", "PYF", "BHS", "ETH", "BRB", "LVA", "LKA", "DJI", "CYM", "AZE", "TTO", "KAZ"]
    point_name: ["Mali", "China", "India", "Switzerland", "Spain", "USA", "Gambia", "Australia", "Guinea", "C\u00f4te d'Ivoire", "Burkina Faso", "Netherlands", "Italy", "United Kingdom", "France", "Guinea-Bissau", "Norway", "Germany", "Mauritania", "United Arab Emirates", "Brazil", "Morocco", "Singapore", "Lithuania", "Rep. of Korea", "Japan", "Togo", "Belgium", "Viet Nam", "Cameroon", "Benin", "T\u00fcrkiye", "Mexico", "Congo", "Portugal", "Greece", "Ghana", "Egypt", "Cabo Verde", "Pakistan", "China, Hong Kong SAR", "Niger", "Gabon", "Bangladesh", "Philippines", "Nigeria", "Poland", "Malaysia", "Angola", "Thailand", "Tunisia", "Sierra Leone", "Canada", "Chad", "China, Macao SAR", "Israel", "Haiti", "Namibia", "Denmark", "Liberia", "Dem. Rep. of the Congo", "South Africa", "Austria", "Iceland", "Equatorial Guinea", "New Zealand", "Chile", "Malta", "Central African Rep.", "Ireland", "Bulgaria", "Ukraine", "Czechia", "Cyprus", "Brunei Darussalam", "Algeria", "Saudi Arabia", "Indonesia", "Colombia", "Romania", "Uganda", "Albania", "Lebanon", "United Rep. of Tanzania", "Guyana", "Rep. of Moldova", "Iran", "Burundi", "Madagascar", "Georgia", "Oman", "Dominican Rep.", "Hungary", "Finland", "Sudan", "Slovakia", "Kuwait", "Qatar", "Luxembourg", "Kenya", "Estonia", "Lesotho", "Uzbekistan", "Zambia", "Belarus", "Nicaragua", "Mauritius", "Sweden", "Jordan", "Venezuela", "Mozambique", "Slovenia", "Antigua and Barbuda", "Argentina", "Suriname", "Serbia", "Ecuador", "Croatia", "Rwanda", "Paraguay", "Tonga
    point_region: ["SSF", "EAS", "SAS", "ECS", "ECS", "NAC", "SSF", "EAS", "SSF", "SSF", "SSF", "ECS", "ECS", "ECS", "ECS", "SSF", "ECS", "ECS", "SSF", "MEA", "LCN", "MEA", "EAS", "ECS", "EAS", "EAS", "SSF", "ECS", "EAS", "SSF", "SSF", "ECS", "LCN", "SSF", "ECS", "ECS", "SSF", "MEA", "SSF", "MEA", "EAS", "SSF", "SSF", "SAS", "EAS", "SSF", "ECS", "EAS", "SSF", "EAS", "MEA", "SSF", "NAC", "SSF", "EAS", "MEA", "LCN", "SSF", "ECS", "SSF", "SSF", "SSF", "ECS", "ECS", "SSF", "EAS", "LCN", "MEA", "SSF", "ECS", "ECS", "ECS", "ECS", "ECS", "EAS", "MEA", "MEA", "EAS", "LCN", "ECS", "SSF", "ECS", "MEA", "SSF", "LCN", "ECS", "MEA", "SSF", "SSF", "ECS", "MEA", "LCN", "ECS", "ECS", "SSF", "ECS", "MEA", "MEA", "ECS", "SSF", "ECS", "SSF", "ECS", "SSF", "ECS", "LCN", "SSF", "ECS", "MEA", "LCN", "SSF", "ECS", "LCN", "LCN", "LCN", "ECS", "LCN", "ECS", "SSF", "LCN", "EAS", "SSF", "EAS", "LCN", "LCN", "MEA", "LCN", "LCN", "ECS", "SSF", "ECS", "EAS", "LCN", "MEA", "LCN", "SAS", "SSF", "MEA", "ECS", "EAS", "SSF", "LCN", "ECS", "LCN", "LCN", "SSF", "EAS", "LCN", "SSF", "LCN", "ECS", "SAS", "MEA", "LCN", "ECS", "LCN", "ECS"]
  SERIES 45-degree line (observed = predicted) [None] n=2
    0.0:0.0 1310.5641:1310.5641
    mode: "lines"
====================================================================================================
ID s1-enrollment | section 1 | type bar | script analysis/s1/human.py
TITLE Gross school enrollment by level, latest year
UNITS percent of the official age group | X Level of education (year compared) | Y Gross enrollment ratio, %
SRC World Bank WDI, SE.PRM.ENRR (School enrollment, primary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.PRM.ENRR?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.SEC.ENRR (School enrollment, secondary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.SEC.ENRR?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.TER.ENRR (School enrollment, tertiary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.TER.ENRR?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal enrolls fewer children than the regional average in primary school (85% against 97%) and about the same share in secondary (44% against 46%), but a larger share of the age group in tertiary education (15% against 9%).
NOTE Gross enrollment ratio: pupils at a level, of any age, as a % of the official age group (WDI SE.PRM.ENRR, SE.SEC.ENRR, SE.TER.ENRR). It can pass 100 when older or repeating pupils enroll. Each level uses the latest year in which both Senegal and the Sub-Saharan aggregate (SSF) have data. Peers use their latest value in the 5 years up to that year, with these exceptions: Ghana secondary: 2022, Mali primary: 2023, Mali tertiary: no value. Senegal has no primary data for 2016 to 2018 and no secondary data for 2003, 2007, 2009 and 2016 to 2018.
  SERIES Senegal [SEN] n=3
    Primary (2024):85.3 Secondary (2023):44.1 Tertiary (2021):14.7
  SERIES Côte d'Ivoire [CIV] n=3
    Primary (2024):93.3 Secondary (2023):64.0 Tertiary (2021):10.8
  SERIES Ghana [GHA] n=3
    Primary (2024):101.0 Secondary (2023):77.8 Tertiary (2021):19.2
  SERIES Mali [MLI] n=3
    Primary (2024):72.8 Secondary (2023):38.9 Tertiary (2021):None
  SERIES Sub-Saharan Africa [SSF] n=3
    Primary (2024):97.1 Secondary (2023):45.7 Tertiary (2021):9.3
====================================================================================================
ID s1-facts-table | section 1 | type table | script analysis/s1/profile.py
TITLE Senegal at a glance
UNITS as stated in each row | X None | Y None
SRC World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, AG.SRF.TOTL.K2 (Surface area, sq. km), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/AG.SRF.TOTL.K2?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, AG.LND.TOTL.K2 (Land area, sq. km), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/AG.LND.TOTL.K2?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, SP.URB.TOTL.IN.ZS (Urban population, % of total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.URB.TOTL.IN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (Population, total) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC World Bank WDI API (country metadata) | https://api.worldbank.org/v2/country/SEN?format=json | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank, Senegal country overview page | https://www.worldbank.org/en/country/senegal/overview | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/119 Senegal (2003), Chapter I | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07
SRC WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07
TAKEAWAY Senegal is a republic of 18.9 million people (2025) on the Atlantic at Africa's westernmost point, with Dakar as its capital and French as its official language. Its population is 5.7 times its 1960 size, and more than half of its people now live in towns and cities.
NOTE Text facts come only from approved sources cited in research/profile-brief.md. analysis/s1/profile.py checks each one against its quote in t16_brief_evidence.csv, and the profile data script (scripts/t16_profile_data.py) matched every quote to the saved source file. Numbers are computed from WDI or read out of those quotes. Capital, region and income group come from the World Bank country metadata in regions.csv, and bloc membership matches config/peers.json, where it was checked against BCEAO and the WTO's regional trade agreements database. Population ranks: 1 = largest, among the 217 World Bank economies with a 2025 value (aggregates dropped), and the 48 Sub-Saharan economies. Density = 2024 population divided by 2024 land area. Sources differ. The World Bank country page gives 18,032,473 people without a year, against WDI's 18,931,966 for 2025. The WTO's 2017 review gives an area of 196,712 km2, against WDI's 196,710. Senegal's latest census (ANSD) is not in our clean data, so WDI's estimate is used.
  COLUMNS Item | Fact | Source
  ROW Capital | Dakar | World Bank country metadata
  ROW Location | On the Atlantic Ocean at the westernmost point of Africa and of the Sahel. Its position puts it close to European and North American markets and makes it a gateway for landlocked countries in West Africa. The climate is tropical and dry. | World Bank Country Partnership Framework (2020), World Bank country overview
  ROW Borders | Land borders with Mauritania, Mali, Guinea, Guinea-Bissau and The Gambia. The Gambia forms an enclave along the Gambia River. Senegal also shares a sea border with Cabo Verde. | World Bank country overview, WTO Trade Policy Review (2003), World Bank Country Partnership Framework (2020)
  ROW Coast | 700 km of Atlantic coastline and an exclusive economic zone of 180,000 km2. | WTO Trade Policy Review (2003)
  ROW Area | 196,710 km2 in total, of which 192,530 km2 is land (2024). | World Bank WDI (AG.SRF.TOTL.K2, AG.LND.TOTL.K2)
  ROW Population | 18.9 million (2025), 5.7 times the 3.3 million of 1960. By population it ranks 22 of 48 in Sub-Saharan Africa and 68 of 217 worldwide (2025, 1 = largest). | World Bank WDI (SP.POP.TOTL)
  ROW Population density | 96 people per km2 of land (2024). | World Bank WDI (SP.POP.TOTL, AG.LND.TOTL.K2), computed
  ROW Where people live | 55.8% live in towns and cities (2025), up from 22.6% in 1960. Nearly a quarter of the population lives in the Dakar region, which covers only 0.3% of the territory. | World Bank WDI (SP.URB.TOTL.IN.ZS), World Bank country overview
  ROW Official language | French, used by the state and the school system. Wolof is the language most people speak day to day. | World Bank Country Partnership Framework (2020)
  ROW Political system | A republic under the constitution of January 2001. Executive power lies with the President and a government led by a Prime Minister. The World Bank noted in 2020 that Senegal has never had a military coup and has had multi-party democracy since 1976. | WTO Trade Policy Review (2017), World Bank Country Partnership Framework (2020)
  ROW President | Bassirou Diomaye Faye | World Bank country overview
  ROW Currency | CFA franc, fixed at 655.957 francs per euro since 1 January 1999. Monetary and exchange rate policy is set by the regional central bank, the BCEAO, which is based in Dakar. | BCEAO history of the CFA franc, WTO Trade Policy Review (2017)
  ROW Regional blocs | WAEMU, a customs union and monetary union of 8 countries, and ECOWAS. | WTO Trade Policy Review (2017), BCEAO history of the CFA franc
  ROW Income group | Lower middle income (current World Bank classification), in the World Bank's Sub-Saharan Africa region. | World Bank country metadata
  ROW WTO membership | Member since 1 January 1995, and of the GATT since 27 September 1963. | WTO member page
====================================================================================================
ID s1-growth-decomposition | section 1 | type line | script analysis/s1/income.py
TITLE Why income per person barely grew: GDP vs population, 1960-2025
UNITS index, 1960 = 100 | X Year | Y Index, 1960 = 100
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07
TAKEAWAY Between 1960 and 2025 the economy grew 7.8 times in real terms, but the population grew 5.7 times, from 3.3 million to 18.9 million. That is why income per person rose only 37%.
NOTE Index, 1960 = 100. Real GDP = WDI real GDP per person (NY.GDP.PCAP.KD, constant 2015 US$) times population (SP.POP.TOTL). Average yearly growth 1960 to 2025: real GDP 3.2%, population 2.7%, real GDP per person 0.5% (compound rates). Check: compounding WDI's yearly real GDP growth rates (NY.GDP.MKTP.KD.ZG) gives the same multiple, 7.79 against 7.79.
  SERIES Real GDP [SEN] n=66
    1960:100.0 1961:103.0 1962:102.9 1963:104.8 1964:108.8 1965:110.3 1966:113.5 1967:112.1 1968:119.1 1969:111.3 1970:120.9 1971:120.7 1972:128.4 1973:121.2 1974:126.3 1975:135.8 1976:147.9 1977:144.0 1978:138.3 1979:148.0 1980:153.9 1981:161.8 1982:174.8 1983:164.9 1984:171.4 1985:177.4 1986:182.9 1987:194.3 1988:192.8 1989:200.4 1990:198.9 1991:204.2 1992:206.9 1993:209.7 1994:209.6 1995:221.1 1996:225.6 1997:232.4 1998:246.1 1999:261.6 2000:271.8 2001:283.5 2002:283.7 2003:299.5 2004:313.5 2005:327.0 2006:334.6 2007:344.0 2008:356.8 2009:366.6 2010:379.0 2011:384.1 2012:399.5 2013:409.1 2014:434.6 2015:462.2 2016:491.6 2017:528.0 2018:560.8 2019:586.7 2020:594.6 2021:633.5 2022:657.9 2023:685.9 2024:730.2 2025:779.0
  SERIES Population [SEN] n=66
    1960:100.0 1961:102.9 1962:105.8 1963:108.8 1964:112.0 1965:115.2 1966:118.7 1967:122.2 1968:125.9 1969:129.8 1970:133.7 1971:137.7 1972:141.9 1973:146.2 1974:150.5 1975:154.8 1976:158.9 1977:162.8 1978:166.7 1979:170.7 1980:175.0 1981:179.5 1982:184.3 1983:189.3 1984:194.5 1985:200.0 1986:205.9 1987:212.0 1988:218.2 1989:224.6 1990:231.1 1991:237.8 1992:244.5 1993:251.3 1994:258.1 1995:264.8 1996:271.4 1997:277.9 1998:284.4 1999:291.3 2000:298.4 2001:305.7 2002:313.3 2003:320.9 2004:328.5 2005:336.3 2006:344.2 2007:352.3 2008:360.6 2009:369.3 2010:378.2 2011:387.9 2012:398.4 2013:410.4 2014:423.6 2015:436.8 2016:450.0 2017:463.2 2018:476.4 2019:489.5 2020:502.5 2021:515.5 2022:528.3 2023:541.1 2024:553.8 2025:566.7
  SERIES Real GDP per person [SEN] n=66
    1960:100.0 1961:100.1 1962:97.2 1963:96.3 1964:97.2 1965:95.7 1966:95.6 1967:91.7 1968:94.6 1969:85.8 1970:90.4 1971:87.6 1972:90.5 1973:82.9 1974:83.9 1975:87.8 1976:93.1 1977:88.4 1978:83.0 1979:86.7 1980:87.9 1981:90.2 1982:94.9 1983:87.1 1984:88.1 1985:88.7 1986:88.8 1987:91.7 1988:88.3 1989:89.3 1990:86.1 1991:85.9 1992:84.6 1993:83.4 1994:81.2 1995:83.5 1996:83.1 1997:83.6 1998:86.5 1999:89.8 2000:91.1 2001:92.7 2002:90.6 2003:93.3 2004:95.4 2005:97.2 2006:97.2 2007:97.7 2008:98.9 2009:99.3 2010:100.2 2011:99.0 2012:100.3 2013:99.7 2014:102.6 2015:105.8 2016:109.2 2017:114.0 2018:117.7 2019:119.9 2020:118.3 2021:122.9 2022:124.5 2023:126.8 2024:131.9 2025:137.5
====================================================================================================
ID s1-hdi-trend | section 1 | type line | script analysis/s1/human.py
TITLE Human Development Index, 1990-2023
UNITS index, 0 to 1 | X Year | Y HDI, 0 to 1 (higher is better)
SRC UNDP Human Development Report 2025, composite indices time series 1990-2023 | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 169, "global_n": 193, "regional": 27, "regional_n": 48, "year": 2023, "index": "HDI"}
TAKEAWAY Senegal's HDI was 0.530 in 2023, below the Sub-Saharan average of 0.568. It ranks 169 of 193 worldwide and 27 of 48 in Sub-Saharan Africa (1 = highest).
NOTE Human Development Index (UNDP HDR 2025), a 0 to 1 summary of life expectancy, schooling and income. Ranks are ours, computed from the 2023 HDI values of the 193 economies that have one. They match UNDP's published ranks for all 193 economies (Senegal 169 of 193). The Sub-Saharan rank uses the 48 World Bank Sub-Saharan economies in regions.csv. The regional line is UNDP's own Sub-Saharan Africa aggregate. Change 1990 to 2023: Senegal +0.153, Sub-Saharan Africa +0.163. The switcher adds other WAEMU and ECOWAS members.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=34
    1990:0.377 1991:0.379 1992:0.381 1993:0.382 1994:0.382 1995:0.384 1996:0.385 1997:0.386 1998:0.389 1999:0.392 2000:0.398 2001:0.404 2002:0.409 2003:0.416 2004:0.423 2005:0.43 2006:0.438 2007:0.45 2008:0.462 2009:0.47 2010:0.477 2011:0.491 2012:0.499 2013:0.504 2014:0.508 2015:0.509 2016:0.516 2017:0.517 2018:0.522 2019:0.52 2020:0.522 2021:0.522 2022:0.526 2023:0.53
  SERIES Benin [BEN] n=34
    1990:0.351 1991:0.358 1992:0.363 1993:0.371 1994:0.375 1995:0.383 1996:0.389 1997:0.396 1998:0.401 1999:0.407 2000:0.415 2001:0.426 2002:0.435 2003:0.442 2004:0.449 2005:0.456 2006:0.462 2007:0.469 2008:0.475 2009:0.48 2010:0.485 2011:0.49 2012:0.497 2013:0.506 2014:0.509 2015:0.511 2016:0.51 2017:0.507 2018:0.507 2019:0.507 2020:0.504 2021:0.506 2022:0.512 2023:0.515
  SERIES Burkina Faso [BFA] n=19
    2005:0.333 2006:0.34 2007:0.344 2008:0.357 2009:0.366 2010:0.377 2011:0.389 2012:0.398 2013:0.405 2014:0.409 2015:0.419 2016:0.427 2017:0.438 2018:0.449 2019:0.453 2020:0.453 2021:0.454 2022:0.457 2023:0.459
  SERIES Côte d'Ivoire [CIV] n=34
    1990:0.389 1991:0.39 1992:0.392 1993:0.393 1994:0.396 1995:0.399 1996:0.403 1997:0.409 1998:0.413 1999:0.416 2000:0.419 2001:0.422 2002:0.424 2003:0.425 2004:0.43 2005:0.435 2006:0.44 2007:0.445 2008:0.452 2009:0.458 2010:0.465 2011:0.469 2012:0.478 2013:0.487 2014:0.511 2015:0.519 2016:0.53 2017:0.539 2018:0.545 2019:0.552 2020:0.553 2021:0.557 2022:0.565 2023:0.582
  SERIES Guinea-Bissau [GNB] n=19
    2005:0.412 2006:0.424 2007:0.431 2008:0.436 2009:0.444 2010:0.452 2011:0.46 2012:0.462 2013:0.469 2014:0.476 2015:0.481 2016:0.486 2017:0.491 2018:0.493 2019:0.501 2020:0.498 2021:0.502 2022:0.511 2023:0.514
  SERIES Mali [MLI] n=34
    1990:0.24 1991:0.247 1992:0.251 1993:0.259 1994:0.266 1995:0.273 1996:0.282 1997:0.293 1998:0.303 1999:0.314 2000:0.32 2001:0.332 2002:0.34 2003:0.352 2004:0.359 2005:0.368 2006:0.377 2007:0.386 2008:0.395 2009:0.403 2010:0.41 2011:0.415 2012:0.411 2013:0.409 2014:0.414 2015:0.413 2016:0.411 2017:0.416 2018:0.421 2019:0.425 2020:0.414 2021:0.414 2022:0.417 2023:0.419
  SERIES Niger [NER] n=34
    1990:0.215 1991:0.219 1992:0.222 1993:0.228 1994:0.233 1995:0.238 1996:0.245 1997:0.25 1998:0.258 1999:0.263 2000:0.266 2001:0.272 2002:0.278 2003:0.284 2004:0.292 2005:0.302 2006:0.309 2007:0.313 2008:0.323 2009:0.329 2010:0.339 2011:0.346 2012:0.356 2013:0.362 2014:0.369 2015:0.374 2016:0.38 2017:0.384 2018:0.391 2019:0.4 2020:0.404 2021:0.413 2022:0.414 2023:0.419
  SERIES Togo [TGO] n=34
    1990:0.412 1991:0.415 1992:0.406 1993:0.404 1994:0.413 1995:0.425 1996:0.433 1997:0.441 1998:0.442 1999:0.446 2000:0.448 2001:0.452 2002:0.455 2003:0.46 2004:0.461 2005:0.46 2006:0.465 2007:0.458 2008:0.465 2009:0.473 2010:0.483 2011:0.495 2012:0.5 2013:0.507 2014:0.514 2015:0.523 2016:0.528 2017:0.534 2018:0.542 2019:0.549 2020:0.554 2021:0.56 2022:0.567 2023:0.571
  SERIES Cabo Verde [CPV] n=24
    2000:0.585 2001:0.591 2002:0.6 2003:0.606 2004:0.61 2005:0.616 2006:0.631 2007:0.636 2008:0.643 2009:0.644 2010:0.648 2011:0.654 2012:0.655 2013:0.66 2014:0.659 2015:0.658 2016:0.661 2017:0.663 2018:0.663 2019:0.667 2020:0.647 2021:0.651 2022:0.664 2023:0.668
  SERIES The Gambia [GMB] n=34
    1990:0.331 1991:0.339 1992:0.347 1993:0.355 1994:0.362 1995:0.37 1996:0.377 1997:0.381 1998:0.389 1999:0.396 2000:0.403 2001:0.41 2002:0.415 2003:0.422 2004:0.432 2005:0.436 2006:0.441 2007:0.447 2008:0.455 2009:0.459 2010:0.463 2011:0.463 2012:0.469 2013:0.474 2014:0.477 2015:0.482 2016:0.487 2017:0.493 2018:0.5 2019:0.508 2020:0.512 2021:0.513 2022:0.519 2023:0.524
  SERIES Ghana [GHA] n=34
    1990:0.432 1991:0.438 1992:0.444 1993:0.45 1994:0.453 1995:0.459 1996:0.465 1997:0.469 1998:0.475 1999:0.48 2000:0.487 2001:0.486 2002:0.493 2003:0.495 2004:0.503 2005:0.515 2006:0.524 2007:0.534 2008:0.546 2009:0.551 2010:0.558 2011:0.568 2012:0.575 2013:0.582 2014:0.58 2015:0.588 2016:0.59 2017:0.594 2018:0.6 2019:0.609 2020:0.614 2021:0.618 2022:0.625 2023:0.628
  SERIES Guinea [GIN] n=34
    1990:0.282 1991:0.287 1992:0.293 1993:0.3 1994:0.307 1995:0.314 1996:0.323 1997:0.332 1998:0.342 1999:0.351 2000:0.359 2001:0.366 2002:0.377 2003:0.384 2004:0.391 2005:0.401 2006:0.409 2007:0.416 2008:0.422 2009:0.424 2010:0.43 2011:0.436 2012:0.44 2013:0.445 2014:0.451 2015:0.465 2016:0.482 2017:0.482 2018:0.479 2019:0.486 2020:0.488 2021:0.49 2022:0.498 2023:0.5
  SERIES Liberia [LBR] n=25
    1999:0.403 2000:0.443 2001:0.448 2002:0.453 2003:0.429 2004:0.442 2005:0.446 2006:0.45 2007:0.455 2008:0.459 2009:0.463 2010:0.467 2011:0.471 2012:0.475 2013:0.481 2014:0.479 2015:0.48 2016:0.485 2017:0.491 2018:0.495 2019:0.497 2020:0.498 2021:0.503 2022:0.508 2023:0.51
  SERIES Nigeria [NGA] n=34
    1990:0.379 1991:0.383 1992:0.388 1993:0.393 1994:0.397 1995:0.402 1996:0.408 1997:0.413 1998:0.419 1999:0.425 2000:0.435 2001:0.438 2002:0.451 2003:0.464 2004:0.477 2005:0.484 2006:0.489 2007:0.492 2008:0.497 2009:0.499 2010:0.502 2011:0.508 2012:0.512 2013:0.517 2014:0.524 2015:0.53 2016:0.532 2017:0.534 2018:0.537 2019:0.544 2020:0.547 2021:0.554 2022:0.557 2023:0.56
  SERIES Sierra Leone [SLE] n=34
    1990:0.313 1991:0.303 1992:0.305 1993:0.312 1994:0.312 1995:0.314 1996:0.311 1997:0.307 1998:0.304 1999:0.301 2000:0.318 2001:0.33 2002:0.345 2003:0.354 2004:0.363 2005:0.37 2006:0.372 2007:0.391 2008:0.4 2009:0.406 2010:0.41 2011:0.416 2012:0.418 2013:0.436 2014:0.438 2015:0.432 2016:0.441 2017:0.445 2018:0.451 2019:0.455 2020:0.454 2021:0.458 2022:0.463 2023:0.467
  SERIES Sub-Saharan Africa (UNDP) [SSA] n=34
    1990:0.405 1991:0.409 1992:0.408 1993:0.411 1994:0.413 1995:0.42 1996:0.423 1997:0.427 1998:0.43 1999:0.433 2000:0.435 2001:0.441 2002:0.449 2003:0.457 2004:0.466 2005:0.473 2006:0.481 2007:0.489 2008:0.497 2009:0.503 2010:0.51 2011:0.517 2012:0.523 2013:0.528 2014:0.534 2015:0.54 2016:0.543 2017:0.546 2018:0.551 2019:0.557 2020:0.557 2021:0.558 2022:0.565 2023:0.568
====================================================================================================
ID s1-human-development-table | section 1 | type table | script analysis/s1/human.py
TITLE Human development scorecard: Senegal vs Sub-Saharan Africa
UNITS units as named in each row | X None | Y None
SRC UNDP Human Development Report 2025, composite indices time series 1990-2023 | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv | 2026-11-07
SRC World Bank WDI, SP.DYN.LE00.IN (Life expectancy at birth, years) | https://api.worldbank.org/v2/en/indicator/SP.DYN.LE00.IN?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.ADT.LITR.ZS (Literacy rate, adult total, % of people ages 15 and above) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.PRM.ENRR (School enrollment, primary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.PRM.ENRR?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.SEC.ENRR (School enrollment, secondary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.SEC.ENRR?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.TER.ENRR (School enrollment, tertiary, % gross) | https://api.worldbank.org/v2/en/indicator/SE.TER.ENRR?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 169, "global_n": 193, "regional": 27, "regional_n": 48, "year": 2023, "index": "HDI"}
TAKEAWAY Senegal ranks 157 of 193 on income per person but 169 of 193 on the HDI, and schooling explains the gap: mean years of schooling is 2.9 against 6.2 in the region (41 of 48 in Sub-Saharan Africa). Health is the strength, with life expectancy 6 of 48 in the region.
NOTE Ranks: 1 = highest value, World Bank economies only, Sub-Saharan Africa = the 48 World Bank Sub-Saharan economies in regions.csv. UNDP rows rank every economy in the HDR 2025 file with a value that year (193 to 195 economies, depending on the indicator). WDI rows rank every economy with a value in the 5 years up to the year shown, so N depends on how many economies report: 217 for life expectancy at birth but only 108 for adult literacy rate. The year shown is the latest year in which both Senegal and the regional aggregate have data. Gap = Senegal minus the Sub-Saharan aggregate. Income vs HDI: Senegal's GNI per person rank minus its HDI rank is -12 (a negative number means a worse HDI rank than income rank). UNDP and WDI estimate life expectancy separately. The table shows WDI's figure. UNDP's 2023 figure, used inside the HDI, is 68.7 years (138 of 195 worldwide, 6 of 48 in Sub-Saharan Africa).
  COLUMNS Indicator | Year | Senegal | Sub-Saharan Africa | Senegal minus Sub-Saharan Africa | Senegal's global rank (of N) | Senegal's Sub-Saharan rank (of N) | Source
  ROW Human Development Index (0 to 1) | 2023 | 0.53 | 0.568 | -0.038 | 169 of 193 | 27 of 48 | UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)
  ROW Life expectancy at birth, years | 2024 | 68.9 | 62.8 | 6.1 | 161 of 217 | 6 of 48 | World Bank WDI (World Bank aggregate for Sub-Saharan Africa)
  ROW Expected years of schooling | 2023 | 9.1 | 10.3 | -1.2 | 177 of 195 | 34 of 48 | UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)
  ROW Mean years of schooling | 2023 | 2.9 | 6.2 | -3.2 | 185 of 193 | 41 of 48 | UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)
  ROW Adult literacy rate, % of people 15 and older | 2023 | 50.4 | 68.4 | -18.1 | 101 of 108 | 29 of 35 | World Bank WDI (World Bank aggregate for Sub-Saharan Africa)
  ROW Gross enrollment, primary school, % | 2024 | 85.3 | 97.1 | -11.8 | 173 of 191 | 34 of 41 | World Bank WDI (World Bank aggregate for Sub-Saharan Africa)
  ROW Gross enrollment, secondary school, % | 2023 | 44.1 | 45.7 | -1.6 | 160 of 175 | 21 of 34 | World Bank WDI (World Bank aggregate for Sub-Saharan Africa)
  ROW Gross enrollment, tertiary education, % | 2021 | 14.7 | 9.3 | 5.4 | 129 of 153 | 11 of 27 | World Bank WDI (World Bank aggregate for Sub-Saharan Africa)
  ROW GNI per person, 2021 PPP dollars | 2023 | 4202 | 4352 | -150 | 157 of 193 | 19 of 48 | UNDP HDR 2025 (UNDP aggregate for Sub-Saharan Africa)
====================================================================================================
ID s1-income-peers | section 1 | type line | script analysis/s1/income.py
TITLE Real income per person: Senegal vs West African peers, 1960-2025
UNITS constant 2015 US dollars per person | X Year | Y Real GDP per person, constant 2015 US$
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal's stagnation is the region's story too: its real income per person was 99% of the Sub-Saharan level in 1960 and 98% in 2025, as the region gained only 39% against Senegal's 37%. Peers did better: Côte d'Ivoire +67%, Ghana +105%, Mali +82% (since 1967).
NOTE Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD). Sub-Saharan Africa is the World Bank aggregate (SSF). Default view: Senegal, Côte d'Ivoire, Ghana, Mali and the aggregate. The switcher adds the other WAEMU and ECOWAS members. Series start later where WDI has no earlier data: Guinea-Bissau from 1970, Mali from 1967, Cabo Verde from 1980, The Gambia from 1966, Guinea from 1970. Of the 9 other West African economies with data back to 1960, 6 gained more than Senegal by 2025. Senegal's values match a second, separate WDI download (t16_sen_longrun_wdi.csv) exactly.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=66
    1960:1151.0 1961:1152.5 1962:1118.9 1963:1108.1 1964:1118.9 1965:1101.6 1966:1100.6 1967:1055.3 1968:1088.7 1969:987.5 1970:1040.5 1971:1008.4 1972:1041.2 1973:954.2 1974:965.7 1975:1010.1 1976:1071.7 1977:1017.8 1978:955.0 1979:997.7 1980:1012.2 1981:1037.7 1982:1091.7 1983:1002.8 1984:1014.2 1985:1020.5 1986:1022.6 1987:1055.3 1988:1016.8 1989:1027.3 1990:990.8 1991:988.6 1992:974.1 1993:960.5 1994:934.7 1995:960.8 1996:956.6 1997:962.7 1998:996.0 1999:1033.8 2000:1048.4 2001:1067.4 2002:1042.3 2003:1074.4 2004:1098.2 2005:1119.1 2006:1118.8 2007:1124.0 2008:1138.7 2009:1142.7 2010:1153.5 2011:1139.7 2012:1154.1 2013:1147.4 2014:1180.8 2015:1218.0 2016:1257.4 2017:1312.1 2018:1355.1 2019:1379.6 2020:1361.8 2021:1414.5 2022:1433.2 2023:1459.0 2024:1517.6 2025:1582.3
  SERIES Benin [BEN] n=66
    1960:655.9 1961:665.4 1962:631.4 1963:649.3 1964:679.4 1965:701.3 1966:711.9 1967:704.8 1968:716.6 1969:721.5 1970:720.6 1971:694.0 1972:721.9 1973:731.3 1974:737.9 1975:685.0 1976:674.0 1977:689.9 1978:680.7 1979:706.1 1980:733.5 1981:783.9 1982:778.6 1983:723.5 1984:758.4 1985:791.7 1986:785.1 1987:750.4 1988:752.7 1989:709.2 1990:749.5 1991:757.4 1992:756.1 1993:765.5 1994:752.3 1995:781.1 1996:793.8 1997:814.9 1998:821.5 1999:839.0 2000:861.2 2001:879.9 2002:893.1 2003:896.1 2004:907.6 2005:893.9 2006:900.6 2007:926.7 2008:943.2 2009:936.6 2010:928.2 2011:927.7 2012:943.9 2013:982.4 2014:1014.4 2015:1002.4 2016:1006.0 2017:1032.9 2018:1071.5 2019:1114.2 2020:1126.7 2021:1176.4 2022:1218.5 2023:1263.6 2024:1324.8 2025:1397.8
  SERIES Burkina Faso [BFA] n=66
    1960:244.2 1961:250.4 1962:261.9 1963:254.7 1964:256.6 1965:262.0 1966:259.1 1967:277.3 1968:281.0 1969:281.7 1970:277.2 1971:276.3 1972:277.8 1973:274.2 1974:291.3 1975:294.1 1976:312.4 1977:306.3 1978:312.5 1979:315.7 1980:309.8 1981:314.3 1982:335.0 1983:326.7 1984:311.8 1985:328.7 1986:345.0 1987:334.9 1988:344.9 1989:343.1 1990:332.2 1991:353.2 1992:345.4 1993:348.6 1994:344.4 1995:354.8 1996:384.0 1997:397.8 1998:415.3 1999:433.1 2000:428.3 2001:442.9 2002:448.1 2003:468.3 2004:474.1 2005:499.2 2006:514.1 2007:519.3 2008:533.5 2009:533.5 2010:561.8 2011:581.6 2012:600.7 2013:616.7 2014:624.6 2015:630.1 2016:648.4 2017:669.3 2018:694.5 2019:717.0 2020:713.8 2021:745.5 2022:740.3 2023:745.4 2024:764.1 2025:787.0
  SERIES Côte d'Ivoire [CIV] n=66
    1960:1495.2 1961:1584.8 1962:1544.7 1963:1701.9 1964:1925.8 1965:1795.2 1966:1927.0 1967:1939.1 1968:2099.2 1969:2209.9 1970:2340.3 1971:2453.1 1972:2445.1 1973:2475.0 1974:2466.8 1975:2551.3 1976:2765.9 1977:2861.2 1978:3055.9 1979:3010.7 1980:2576.9 1981:2562.4 1982:2466.3 1983:2276.9 1984:2128.6 1985:2138.1 1986:2123.1 1987:2035.6 1988:1981.4 1989:1962.4 1990:1866.1 1991:1794.1 1992:1719.7 1993:1649.5 1994:1598.7 1995:1647.1 1996:1707.0 1997:1801.1 1998:1808.4 1999:1770.9 2000:1718.0 2001:1636.6 2002:1551.3 2003:1441.6 2004:1451.9 2005:1431.7 2006:1437.8 2007:1420.2 2008:1454.6 2009:1473.9 2010:1540.5 2011:1426.5 2012:1503.4 2013:1632.3 2014:1742.5 2015:1814.7 2016:1889.3 2017:1972.8 2018:2013.3 2019:2093.1 2020:2055.1 2021:2146.5 2022:2227.1 2023:2315.4 2024:2395.7 2025:2490.7
  SERIES Guinea-Bissau [GNB] n=56
    1970:530.0 1971:507.7 1972:539.7 1973:540.0 1974:545.7 1975:554.5 1976:545.7 1977:474.1 1978:502.5 1979:494.9 1980:411.2 1981:478.4 1982:490.6 1983:466.5 1984:500.9 1985:513.6 1986:501.4 1987:507.8 1988:522.6 1989:545.3 1990:569.2 1991:585.6 1992:574.9 1993:567.9 1994:568.2 1995:578.4 1996:632.2 1997:660.5 1998:502.8 1999:576.3 2000:571.1 2001:585.8 2002:594.0 2003:579.1 2004:572.5 2005:595.9 2006:597.3 2007:597.5 2008:609.0 2009:608.2 2010:625.9 2011:659.0 2012:630.7 2013:634.1 2014:623.6 2015:645.1 2016:663.2 2017:677.5 2018:686.5 2019:706.3 2020:710.3 2021:729.4 2022:752.1 2023:769.5 2024:785.9 2025:813.8
  SERIES Mali [MLI] n=59
    1967:513.9 1968:524.9 1969:518.1 1970:541.2 1971:546.3 1972:568.8 1973:550.9 1974:532.9 1975:584.2 1976:652.0 1977:680.7 1978:657.9 1979:711.9 1980:667.1 1981:667.7 1982:598.5 1983:572.1 1984:544.2 1985:603.8 1986:588.2 1987:573.6 1988:624.6 1989:635.1 1990:589.8 1991:651.4 1992:606.1 1993:619.4 1994:640.1 1995:630.9 1996:656.8 1997:668.5 1998:695.1 1999:707.9 2000:682.5 2001:767.0 2002:766.1 2003:814.8 2004:800.5 2005:794.4 2006:797.1 2007:784.9 2008:787.2 2009:803.5 2010:821.2 2011:818.4 2012:786.3 2013:788.8 2014:814.0 2015:838.1 2016:860.8 2017:878.6 2018:893.0 2019:909.8 2020:872.4 2021:872.3 2022:877.8 2023:892.7 2024:910.3 2025:933.8
  SERIES Niger [NER] n=66
    1960:742.4 1961:754.0 1962:807.7 1963:858.5 1964:835.2 1965:867.9 1966:840.5 1967:818.4 1968:799.1 1969:734.9 1970:737.1 1971:758.4 1972:700.4 1973:565.6 1974:599.0 1975:566.7 1976:555.1 1977:581.7 1978:641.4 1979:667.4 1980:631.8 1981:612.2 1982:607.2 1983:566.6 1984:457.6 1985:478.5 1986:493.8 1987:479.5 1988:497.2 1989:486.9 1990:465.9 1991:449.7 1992:444.6 1993:432.2 1994:426.3 1995:422.5 1996:409.0 1997:401.7 1998:427.1 1999:411.7 2000:392.9 2001:406.9 2002:412.1 2003:406.3 2004:393.4 2005:407.2 2006:415.9 2007:413.4 2008:429.2 2009:421.7 2010:441.1 2011:435.0 2012:463.1 2013:469.7 2014:482.7 2015:485.7 2016:488.2 2017:497.2 2018:513.4 2019:526.6 2020:532.2 2021:520.9 2022:565.9 2023:562.0 2024:589.1 2025:610.4
  SERIES Togo [TGO] n=66
    1960:449.3 1961:495.3 1962:505.0 1963:520.6 1964:583.6 1965:660.5 1966:708.1 1967:731.7 1968:752.4 1969:797.2 1970:777.0 1971:752.4 1972:787.0 1973:796.1 1974:813.8 1975:813.6 1976:778.0 1977:812.7 1978:881.1 1979:814.7 1980:907.7 1981:850.8 1982:797.5 1983:736.6 1984:759.3 1985:779.2 1986:767.1 1987:748.1 1988:774.1 1989:782.0 1990:757.6 1991:730.9 1992:682.2 1993:585.8 1994:670.8 1995:687.1 1996:716.4 1997:792.1 1998:754.7 1999:754.5 2000:730.1 2001:718.1 2002:727.3 2003:757.1 2004:731.6 2005:680.5 2006:678.9 2007:650.0 2008:654.9 2009:668.7 2010:686.0 2011:706.4 2012:733.7 2013:759.8 2014:786.6 2015:813.9 2016:833.0 2017:851.7 2018:876.6 2019:900.2 2020:899.7 2021:928.3 2022:970.5 2023:1011.2 2024:1053.8 2025:1096.2
  SERIES Cabo Verde [CPV] n=46
    1980:581.8 1981:622.2 1982:630.4 1983:680.3 1984:696.0 1985:745.6 1986:756.3 1987:777.8 1988:813.0 1989:846.6 1990:835.1 1991:826.7 1992:896.5 1993:953.9 1994:1113.9 1995:1248.3 1996:1365.5 1997:1492.0 1998:1652.1 1999:1809.8 2000:2037.3 2001:2051.2 2002:2127.7 2003:2186.9 2004:2379.8 2005:2514.2 2006:2683.8 2007:3057.0 2008:3238.4 2009:3159.6 2010:3194.6 2011:3309.2 2012:3341.7 2013:3361.1 2014:3383.8 2015:3415.1 2016:3560.1 2017:3719.7 2018:3853.7 2019:4115.9 2020:3255.9 2021:3471.7 2022:3997.8 2023:4168.7 2024:4438.4 2025:4696.0
  SERIES The Gambia [GMB] n=60
    1966:541.1 1967:526.4 1968:560.9 1969:558.5 1970:576.3 1971:559.6 1972:544.8 1973:577.9 1974:594.2 1975:648.3 1976:675.0 1977:676.5 1978:696.2 1979:664.4 1980:682.1 1981:680.8 1982:652.1 1983:696.8 1984:694.3 1985:662.0 1986:662.0 1987:651.2 1988:653.0 1989:663.3 1990:658.7 1991:651.2 1992:646.4 1993:641.9 1994:622.6 1995:609.6 1996:605.4 1997:617.3 1998:621.2 1999:642.9 2000:659.9 2001:679.5 2002:640.0 2003:665.8 2004:693.6 2005:658.7 2006:636.6 2007:637.2 2008:657.7 2009:681.4 2010:701.0 2011:625.5 2012:639.1 2013:638.5 2014:611.9 2015:619.5 2016:615.2 2017:628.8 2018:658.1 2019:682.8 2020:670.8 2021:689.5 2022:710.7 2023:735.6 2024:759.0 2025:786.0
  SERIES Ghana [GHA] n=66
    1960:1100.8 1961:1106.5 1962:1124.5 1963:1146.4 1964:1144.1 1965:1132.3 1966:1058.3 1967:1064.8 1968:1043.1 1969:1078.4 1970:1152.1 1971:1179.1 1972:1117.8 1973:1117.3 1974:1159.8 1975:986.6 1976:924.8 1977:918.3 1978:966.4 1979:913.7 1980:891.6 1981:836.5 1982:756.3 1983:700.4 1984:741.6 1985:762.7 1986:784.9 1987:803.9 1988:829.0 1989:849.7 1990:855.9 1991:878.6 1992:890.3 1993:910.7 1994:918.4 1995:933.9 1996:954.3 1997:971.0 1998:992.2 1999:1010.9 2000:1022.3 2001:1035.2 2002:1052.5 2003:1077.7 2004:1108.3 2005:1143.3 2006:1185.3 2007:1205.3 2008:1282.6 2009:1311.6 2010:1381.2 2011:1537.8 2012:1640.5 2013:1718.6 2014:1726.4 2015:1722.8 2016:1740.8 2017:1841.4 2018:1915.5 2019:1999.6 2020:1970.2 2021:2030.0 2022:2067.2 2023:2091.8 2024:2173.0 2025:2260.6
  SERIES Guinea [GIN] n=56
    1970:454.0 1971:469.9 1972:472.5 1973:471.9 1974:488.6 1975:494.8 1976:525.7 1977:500.2 1978:525.8 1979:510.9 1980:515.1 1981:508.6 1982:507.4 1983:503.3 1984:499.1 1985:511.9 1986:514.9 1987:518.5 1988:536.9 1989:544.1 1990:548.4 1991:540.6 1992:540.8 1993:551.0 1994:556.0 1995:565.6 1996:574.3 1997:591.8 1998:601.9 1999:611.0 2000:614.1 2001:628.3 2002:650.6 2003:644.1 2004:645.2 2005:651.4 2006:645.5 2007:673.7 2008:684.8 2009:660.8 2010:675.7 2011:696.2 2012:719.5 2013:729.8 2014:738.3 2015:747.4 2016:807.2 2017:867.9 2018:899.9 2019:926.4 2020:945.6 2021:973.6 2022:987.5 2023:1016.9 2024:1045.9 2025:1098.1
  SERIES Liberia [LBR] n=66
    1960:2444.3 1961:2443.5 1962:2415.7 1963:2409.5 1964:2470.6 1965:2524.0 1966:2650.2 1967:2758.1 1968:2816.8 1969:2945.9 1970:3062.8 1971:3133.1 1972:3181.2 1973:3029.1 1974:3089.6 1975:2902.9 1976:2974.9 1977:2938.4 1978:2991.4 1979:2999.3 1980:2792.0 1981:2653.1 1982:2514.9 1983:2394.6 1984:2272.7 1985:2185.9 1986:2086.0 1987:2005.4 1988:1908.5 1989:1360.1 1990:754.1 1991:735.2 1992:450.5 1993:290.4 1994:227.7 1995:216.1 1996:235.4 1997:449.3 1998:528.7 1999:609.0 2000:754.9 2001:754.4 2002:762.7 2003:528.6 2004:536.0 2005:539.7 2006:551.4 2007:574.6 2008:591.2 2009:603.3 2010:621.8 2011:646.9 2012:674.4 2013:717.0 2014:707.2 2015:692.6 2016:668.0 2017:671.3 2018:665.9 2019:636.7 2020:605.0 2021:621.9 2022:638.0 2023:653.3 2024:665.1 2025:684.0
  SERIES Nigeria [NGA] n=66
    1960:1455.0 1961:1428.1 1962:1455.8 1963:1547.5 1964:1589.7 1965:1631.6 1966:1528.6 1967:1260.7 1968:1218.4 1969:1480.0 1970:1808.4 1971:2018.2 1972:2036.7 1973:2093.6 1974:2267.0 1975:2089.9 1976:2214.3 1977:2278.7 1978:2082.6 1979:2155.8 1980:2177.4 1981:1834.3 1982:1659.1 1983:1440.0 1984:1387.9 1985:1428.9 1986:1391.5 1987:1398.2 1988:1461.2 1989:1449.7 1990:1577.2 1991:1541.6 1992:1571.2 1993:1499.0 1994:1433.4 1995:1395.1 1996:1416.1 1997:1420.2 1998:1419.3 1999:1390.5 2000:1421.7 2001:1465.5 2002:1644.4 2003:1717.2 2004:1824.8 2005:1889.3 2006:1949.2 2007:2020.8 2008:2098.3 2009:2204.6 2010:2315.5 2011:2371.0 2012:2403.7 2013:2495.3 2014:2583.6 2015:2585.7 2016:2481.8 2017:2441.7 2018:2431.8 2019:2431.5 2020:2228.7 2021:2206.7 2022:2254.3 2023:2280.7 2024:2324.6 2025:2368.5
  SERIES Sierra Leone [SLE] n=66
    1960:884.1 1961:886.0 1962:911.2 1963:911.2 1964:955.2 1965:1005.4 1966:1003.8 1967:985.5 1968:986.4 1969:1050.5 1970:1119.6 1971:1137.1 1972:1126.5 1973:1130.8 1974:1148.9 1975:1146.8 1976:1121.2 1977:1101.2 1978:1106.1 1979:1133.7 1980:1165.1 1981:1174.7 1982:1205.9 1983:1155.6 1984:1176.8 1985:1089.9 1986:1076.8 1987:1124.1 1988:1016.7 1989:998.8 1990:992.3 1991:1003.8 1992:828.5 1993:841.8 1994:822.2 1995:755.3 1996:764.9 1997:710.7 1998:716.3 1999:698.5 2000:727.2 2001:642.0 2002:766.8 2003:806.1 2004:829.8 2005:842.9 2006:859.8 2007:872.7 2008:882.5 2009:872.2 2010:902.8 2011:950.8 2012:1025.0 2013:1146.8 2014:1032.2 2015:964.6 2016:1002.8 2017:1010.5 2018:1015.7 2019:1047.0 2020:1010.3 2021:1045.8 2022:1077.1 2023:1113.9 2024:1137.3 2025:1165.7
  SERIES Sub-Saharan Africa [SSF] n=66
    1960:1157.9 1961:1142.6 1962:1182.3 1963:1225.4 1964:1254.2 1965:1279.8 1966:1272.7 1967:1230.6 1968:1236.2 1969:1312.0 1970:1376.9 1971:1443.7 1972:1447.0 1973:1468.2 1974:1534.8 1975:1488.7 1976:1522.2 1977:1521.3 1978:1475.1 1979:1487.7 1980:1498.4 1981:1442.4 1982:1381.8 1983:1307.4 1984:1299.1 1985:1287.3 1986:1274.1 1987:1274.1 1988:1293.8 1989:1286.9 1990:1279.8 1991:1250.5 1992:1211.2 1993:1166.2 1994:1147.2 1995:1154.4 1996:1181.7 1997:1197.9 1998:1195.9 1999:1189.8 2000:1198.4 2001:1216.0 2002:1259.4 2003:1276.4 2004:1325.2 2005:1367.0 2006:1410.6 2007:1456.9 2008:1490.8 2009:1495.8 2010:1543.4 2011:1566.1 2012:1574.7 2013:1613.0 2014:1644.1 2015:1647.3 2016:1625.4 2017:1622.9 2018:1624.6 2019:1623.2 2020:1529.9 2021:1545.1 2022:1568.0 2023:1571.4 2024:1588.9 2025:1615.0
====================================================================================================
ID s1-income-timeline | section 1 | type line | script analysis/s1/income.py
TITLE Senegal's real income per person, 1960-2025, with key events
SUBTITLE Real GDP per person in constant 2015 US dollars, with 11 dated events
UNITS constant 2015 US dollars per person | X Year | Y Real GDP per person, constant 2015 US$
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank News Release No. 81/39 (22 Dec 1980) | https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf | 2026-11-07
SRC World Bank OED, The World Bank and Senegal, 1960-87 (1989) | https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf | 2026-11-07
SRC World Bank Projects API | https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0 | 2026-11-07
SRC BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC World Bank WDI, PA.NUS.FCRF (Official exchange rate, CFA francs per US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/PA.NUS.FCRF?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07
SRC IMF Press Release No. 04/78 (19 Apr 2004) | https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478 | 2026-11-25
SRC IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004) | https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf | 2026-11-07
SRC World Bank, Senegal Public Expenditure Review (June 2012, French) | https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf | 2026-11-07
SRC World Bank WDI, DT.DOD.DECT.GN.ZS (External debt stocks, % of GNI), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/DT.DOD.DECT.GN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2024, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024 | https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC World Bank, Program Information Document P510613 (23 Apr 2025) | https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2025, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm25-ssa.pdf | 2026-11-07
SRC BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026 | https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf | 2026-11-07
SRC World Bank, Senegal Economic Update, June 2024 | https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf | 2026-11-07
TAKEAWAY Real income per person in 2025 was only 37% above its 1960 level. It slid to a low in 1994, the year of the CFA franc devaluation, first got back above the 1960 level in 2010 and has stayed above it only since 2014.
NOTE Real GDP per person in constant 2015 US dollars (WDI NY.GDP.PCAP.KD), Senegal, 1960 to 2025. The 1960 level was 1,151 dollars and the 2025 level 1,582. The low point was 935 dollars in 1994, 19% below 1960. Income first passed the 1960 level again in 2010, fell back below it in 2011 and 2013, and has stayed above it since 2014. Event markers: 11 dated events (7 core, 4 optional) from t16_timeline_events.csv, each backed by a quote that the profile data script (scripts/t16_profile_data.py) checked against the saved source file. The table s1-timeline-events lists them with their sources. The 2025 value comes from the WDI release of October 2026 and may be revised.
OTHER {"events": [{"id": "E01", "x": 1960, "date": "1960", "label": "Independence", "description": "Senegal becomes independent from France in 1960, first inside the Mali Federation (20 June) and on its own after the federation breaks up (20 August). It keeps 4 April as its independence day.", "priority": "core", "y": 1151.0, "same_year_index": 0, "phase": "1. Independence and the groundnut economy", "sources": ["BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.)", "World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020)"]}, {"id": "E02",
  SERIES Senegal [SEN] n=66
    1960:1151.0 1961:1152.5 1962:1118.9 1963:1108.1 1964:1118.9 1965:1101.6 1966:1100.6 1967:1055.3 1968:1088.7 1969:987.5 1970:1040.5 1971:1008.4 1972:1041.2 1973:954.2 1974:965.7 1975:1010.1 1976:1071.7 1977:1017.8 1978:955.0 1979:997.7 1980:1012.2 1981:1037.7 1982:1091.7 1983:1002.8 1984:1014.2 1985:1020.5 1986:1022.6 1987:1055.3 1988:1016.8 1989:1027.3 1990:990.8 1991:988.6 1992:974.1 1993:960.5 1994:934.7 1995:960.8 1996:956.6 1997:962.7 1998:996.0 1999:1033.8 2000:1048.4 2001:1067.4 2002:1042.3 2003:1074.4 2004:1098.2 2005:1119.1 2006:1118.8 2007:1124.0 2008:1138.7 2009:1142.7 2010:1153.5 2011:1139.7 2012:1154.1 2013:1147.4 2014:1180.8 2015:1218.0 2016:1257.4 2017:1312.1 2018:1355.1 2019:1379.6 2020:1361.8 2021:1414.5 2022:1433.2 2023:1459.0 2024:1517.6 2025:1582.3
====================================================================================================
ID s1-life-expectancy | section 1 | type line | script analysis/s1/human.py
TITLE Life expectancy at birth, 2000-2024
UNITS years | X Year | Y Life expectancy at birth, years
SRC World Bank WDI, SP.DYN.LE00.IN (Life expectancy at birth, years) | https://api.worldbank.org/v2/en/indicator/SP.DYN.LE00.IN?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 161, "global_n": 217, "regional": 6, "regional_n": 48, "year": 2024, "index": "Life expectancy at birth"}
TAKEAWAY A Senegalese baby born in 2024 could expect to live 68.9 years, 6.1 years longer than the Sub-Saharan average of 62.8. Senegal ranks 161 of 217 worldwide and 6 of 48 in Sub-Saharan Africa.
NOTE Life expectancy at birth in years (WDI SP.DYN.LE00.IN). Sub-Saharan Africa is the World Bank aggregate (SSF). Rank 1 = longest life expectancy, among the 217 economies with a 2024 value, aggregates dropped. Senegal's gap over the region was 6.0 years in 2000 and 6.1 in 2024. UNDP's figure for 2023 is 68.7 years, a different estimate used inside the HDI.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=25
    2000:57.62 2001:58.16 2002:58.91 2003:59.47 2004:60.31 2005:60.98 2006:61.8 2007:62.65 2008:63.2 2009:63.75 2010:64.22 2011:64.8 2012:65.23 2013:65.64 2014:66.0 2015:66.45 2016:66.72 2017:67.06 2018:67.38 2019:67.67 2020:67.5 2021:66.87 2022:67.79 2023:68.68 2024:68.92
  SERIES Benin [BEN] n=25
    2000:56.59 2001:56.65 2002:56.85 2003:57.09 2004:57.35 2005:57.74 2006:57.97 2007:58.25 2008:58.1 2009:58.26 2010:58.39 2011:58.46 2012:58.56 2013:58.86 2014:59.01 2015:59.12 2016:59.28 2017:59.53 2018:59.71 2019:59.89 2020:60.15 2021:59.61 2022:60.48 2023:60.77 2024:60.96
  SERIES Burkina Faso [BFA] n=25
    2000:50.81 2001:51.19 2002:51.45 2003:51.96 2004:52.6 2005:53.27 2006:53.78 2007:54.38 2008:55.2 2009:55.79 2010:56.34 2011:57.0 2012:57.46 2013:57.9 2014:58.33 2015:58.78 2016:59.17 2017:59.58 2018:59.97 2019:60.18 2020:60.45 2021:60.05 2022:60.7 2023:61.09 2024:61.29
  SERIES Côte d'Ivoire [CIV] n=25
    2000:51.39 2001:51.43 2002:51.54 2003:51.44 2004:51.94 2005:52.43 2006:52.88 2007:53.45 2008:54.18 2009:54.74 2010:55.28 2011:55.97 2012:56.57 2013:57.06 2014:57.77 2015:58.28 2016:58.81 2017:59.31 2018:59.8 2019:60.27 2020:60.14 2021:60.29 2022:61.56 2023:61.94 2024:62.11
  SERIES Guinea-Bissau [GNB] n=25
    2000:50.56 2001:51.05 2002:51.61 2003:52.19 2004:52.8 2005:52.95 2006:54.09 2007:54.87 2008:55.3 2009:56.3 2010:57.0 2011:57.66 2012:58.27 2013:58.88 2014:59.48 2015:60.07 2016:60.62 2017:61.15 2018:61.65 2019:62.16 2020:61.34 2021:61.65 2022:63.6 2023:64.08 2024:64.25
  SERIES Mali [MLI] n=25
    2000:50.6 2001:51.3 2002:51.99 2003:52.63 2004:53.25 2005:53.79 2006:54.3 2007:54.76 2008:55.19 2009:55.59 2010:55.99 2011:56.37 2012:56.7 2013:57.05 2014:57.48 2015:57.85 2016:58.29 2017:58.56 2018:58.87 2019:59.22 2020:58.86 2021:59.12 2022:60.03 2023:60.44 2024:60.67
  SERIES Niger [NER] n=25
    2000:49.17 2001:49.87 2002:50.65 2003:51.55 2004:52.4 2005:53.32 2006:54.22 2007:55.06 2008:55.85 2009:56.49 2010:57.08 2011:57.6 2012:57.99 2013:58.36 2014:58.69 2015:58.85 2016:59.23 2017:59.52 2018:59.77 2019:60.03 2020:59.89 2021:59.54 2022:60.4 2023:61.18 2024:61.43
  SERIES Togo [TGO] n=25
    2000:54.59 2001:54.76 2002:55.04 2003:55.31 2004:55.61 2005:55.93 2006:56.15 2007:56.4 2008:56.66 2009:56.94 2010:57.24 2011:57.62 2012:57.95 2013:58.36 2014:58.78 2015:59.23 2016:59.68 2017:60.15 2018:60.61 2019:61.06 2020:61.14 2021:61.34 2022:62.29 2023:62.74 2024:62.94
  SERIES Cabo Verde [CPV] n=25
    2000:68.12 2001:68.71 2002:69.45 2003:70.01 2004:70.5 2005:70.94 2006:71.34 2007:71.49 2008:71.89 2009:72.14 2010:72.51 2011:72.91 2012:73.31 2013:73.48 2014:73.79 2015:74.1 2016:74.35 2017:74.71 2018:74.84 2019:75.45 2020:73.82 2021:74.42 2022:75.91 2023:76.06 2024:76.22
  SERIES The Gambia [GMB] n=25
    2000:56.9 2001:57.28 2002:57.74 2003:58.22 2004:58.75 2005:59.11 2006:59.67 2007:60.0 2008:60.47 2009:60.73 2010:61.17 2011:61.56 2012:61.9 2013:62.25 2014:62.58 2015:62.97 2016:63.39 2017:63.71 2018:64.03 2019:64.43 2020:64.42 2021:63.85 2022:64.86 2023:65.86 2024:66.06
  SERIES Ghana [GHA] n=25
    2000:58.14 2001:58.4 2002:58.71 2003:59.01 2004:59.32 2005:59.64 2006:59.98 2007:60.28 2008:60.58 2009:60.93 2010:61.3 2011:61.62 2012:61.99 2013:62.4 2014:62.83 2015:63.17 2016:63.52 2017:63.83 2018:64.14 2019:64.45 2020:64.31 2021:64.29 2022:65.25 2023:65.5 2024:65.69
  SERIES Guinea [GIN] n=25
    2000:52.42 2001:52.67 2002:53.2 2003:53.59 2004:53.98 2005:54.42 2006:54.88 2007:55.23 2008:55.7 2009:56.05 2010:56.43 2011:56.78 2012:57.12 2013:57.46 2014:57.58 2015:57.9 2016:58.49 2017:58.72 2018:59.04 2019:59.38 2020:59.35 2021:59.37 2022:60.43 2023:60.74 2024:60.9
  SERIES Liberia [LBR] n=25
    2000:51.85 2001:53.11 2002:54.06 2003:53.05 2004:55.95 2005:56.77 2006:57.49 2007:58.15 2008:58.67 2009:59.11 2010:59.36 2011:59.49 2012:59.78 2013:59.99 2014:59.21 2015:59.25 2016:60.48 2017:60.78 2018:61.0 2019:61.23 2020:61.27 2021:61.17 2022:61.93 2023:62.16 2024:62.32
  SERIES Nigeria [NGA] n=25
    2000:47.14 2001:47.55 2002:48.02 2003:48.62 2004:49.15 2005:49.54 2006:49.88 2007:50.38 2008:50.75 2009:51.08 2010:51.31 2011:51.49 2012:51.69 2013:51.83 2014:51.94 2015:51.94 2016:52.19 2017:52.4 2018:52.67 2019:53.01 2020:53.07 2021:53.45 2022:54.08 2023:54.46 2024:54.63
  SERIES Sierra Leone [SLE] n=25
    2000:44.83 2001:45.45 2002:46.17 2003:46.78 2004:47.48 2005:48.31 2006:49.55 2007:50.02 2008:50.69 2009:51.31 2010:51.93 2011:52.59 2012:53.16 2013:54.05 2014:54.28 2015:55.45 2016:56.94 2017:57.76 2018:59.06 2019:59.59 2020:59.69 2021:60.26 2022:61.27 2023:61.79 2024:61.96
  SERIES Sub-Saharan Africa [SSF] n=25
    2000:51.64 2001:51.99 2002:52.36 2003:52.83 2004:53.35 2005:53.89 2006:54.59 2007:55.26 2008:55.89 2009:56.37 2010:57.11 2011:57.47 2012:58.23 2013:58.72 2014:58.99 2015:59.4 2016:59.81 2017:60.16 2018:60.77 2019:61.13 2020:61.17 2021:60.7 2022:61.86 2023:62.6 2024:62.8
====================================================================================================
ID s1-literacy | section 1 | type scatter | script analysis/s1/human.py
TITLE Adult literacy rate, 2000-2024
UNITS percent of people aged 15 and older | X Year | Y Adult literacy rate, % of people 15 and older
SRC World Bank WDI, SE.ADT.LITR.ZS (Literacy rate, adult total, % of people ages 15 and above) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates, capital, income group) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 101, "global_n": 108, "regional": 29, "regional_n": 35, "year": 2023, "index": "Adult literacy rate"}
TAKEAWAY Only 50% of Senegalese adults could read and write in 2023, against 68% across Sub-Saharan Africa, a gap of 18 points. Senegal ranks 101 of 108 worldwide and 29 of 35 in Sub-Saharan Africa.
NOTE Adult literacy rate, % of people aged 15 and older (WDI SE.ADT.LITR.ZS). Points are survey or census years only. Senegal has 11 values from 2002 to 2023, and they jump between surveys (from 51.8% in 2011 to 43.5% in 2013), so read the trend loosely. Sub-Saharan Africa is the World Bank aggregate (SSF). Ranks compare each economy's latest value from 2019 to 2023 (108 economies worldwide, 35 in Sub-Saharan Africa), 1 = highest literacy. Only 16 of the 108 are high-income economies, because most rich economies report no literacy rate, so the global rank compares mostly developing economies.
  SERIES Senegal [SEN] n=11
    2002:39.3 2006:41.9 2009:48.0 2011:51.8 2013:43.5 2015:43.6 2016:46.1 2017:51.9 2018:46.6 2019:46.8 2023:50.4
  SERIES Côte d'Ivoire [CIV] n=5
    2000:48.7 2014:43.9 2016:50.0 2019:57.0 2021:50.0
  SERIES Ghana [GHA] n=5
    2000:57.9 2010:71.5 2015:60.2 2017:64.5 2021:76.5
  SERIES Mali [MLI] n=7
    2003:24.0 2006:26.2 2010:31.1 2011:30.6 2015:33.1 2018:35.5 2024:35.6
  SERIES Sub-Saharan Africa [SSF] n=25
    2000:56.6 2001:57.3 2002:58.0 2003:58.6 2004:59.3 2005:58.9 2006:58.0 2007:57.8 2008:58.2 2009:58.7 2010:59.3 2011:61.0 2012:62.2 2013:63.1 2014:63.7 2015:64.3 2016:64.9 2017:65.2 2018:67.1 2019:67.7 2020:67.9 2021:67.8 2022:68.2 2023:68.4 2024:68.7
====================================================================================================
ID s1-phases-table | section 1 | type table | script analysis/s1/income.py
TITLE Five development phases, 1960-2025
UNITS percent a year, constant 2015 US dollars and percent | X None | Y None
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (Population, total), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL?format=json&per_page=200&date=1960:2026 | 2026-11-07
TAKEAWAY From 1960 to 1993 population grew faster than the economy, so income per person fell. It has risen in every phase since the 1994 devaluation, fastest in the oil years (4.1% a year, 2024 to 2025) after 2.4% a year under the Plan Senegal Emergent.
NOTE Growth rates are compound yearly rates between the last year of the previous phase and the last year of the phase (phase 1 starts from 1960), so the three growth columns fit together: (1 + GDP growth) = (1 + population growth) x (1 + per-person growth). Real GDP is WDI real GDP per person (NY.GDP.PCAP.KD, constant 2015 US$) times population (SP.POP.TOTL). Phase years and names follow research/profile-brief.md, section 6, and each phase opens on the dated events in s1-timeline-events. Phase 5 covers only 2 years of data.
  COLUMNS Phase | Years | The break that opens it | Real GDP growth, % a year | Population growth, % a year | Real GDP per person growth, % a year | Real GDP per person at the end (constant 2015 US$) | Change in real GDP per person over the phase, %
  ROW 1. Independence and the groundnut economy | 1960 to 1979 | Independence | 2.1 | 2.9 | -0.7 | 998.0 | -13.3
  ROW 2. Crisis and structural adjustment | 1980 to 1993 | First structural adjustment loan | 2.5 | 2.8 | -0.3 | 961.0 | -3.7
  ROW 3. Devaluation, recovery and debt relief | 1994 to 2013 | CFA franc devalued 50% and WAEMU treaty signed | 3.4 | 2.5 | 0.9 | 1147.0 | 19.5
  ROW 4. Plan Senegal Emergent | 2014 to 2023 | Plan Senegal Emergent and big oil find | 5.3 | 2.8 | 2.4 | 1459.0 | 27.2
  ROW 5. Oil, gas and a debt reckoning | 2024 to 2025 | First oil from Sangomar, audit reveals hidden debt | 6.6 | 2.3 | 4.1 | 1582.0 | 8.5
====================================================================================================
ID s1-timeline-events | section 1 | type table | script analysis/s1/income.py
TITLE 11 dates that shaped Senegal's economy, 1960-2025
UNITS constant 2015 US dollars per person and percent | X None | Y None
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020) | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | 2026-11-07
SRC World Bank News Release No. 81/39 (22 Dec 1980) | https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf | 2026-11-07
SRC World Bank OED, The World Bank and Senegal, 1960-87 (1989) | https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf | 2026-11-07
SRC World Bank Projects API | https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0 | 2026-11-07
SRC BCEAO, Histoire du franc CFA (web page) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07
SRC World Bank IEG, Senegal Country Assistance Evaluation (2006) | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | 2026-11-07
SRC World Bank WDI, PA.NUS.FCRF (Official exchange rate, CFA francs per US$), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/PA.NUS.FCRF?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | 2026-11-07
SRC IMF Press Release No. 04/78 (19 Apr 2004) | https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478 | 2026-11-25
SRC IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004) | https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf | 2026-11-07
SRC World Bank, Senegal Public Expenditure Review (June 2012, French) | https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf | 2026-11-07
SRC World Bank WDI, DT.DOD.DECT.GN.ZS (External debt stocks, % of GNI), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/DT.DOD.DECT.GN.ZS?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362 Annex 7 Senegal (14 Sep 2017) | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2024, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %), Senegal | https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=200&date=1960:2026 | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024 | https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC World Bank, Program Information Document P510613 (23 Apr 2025) | https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2025, Sub-Saharan Africa volume | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm25-ssa.pdf | 2026-11-07
SRC BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026 | https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf | 2026-11-07
SRC World Bank, Senegal Economic Update, June 2024 | https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf | 2026-11-07
TAKEAWAY Income per person bottomed out in 1994, the year of the CFA franc devaluation, at 935 dollars, 19% below 1960. It climbed back above the 1960 level for good in 2014, 10 years before first oil, so the recovery did not come from oil.
NOTE 11 dated events from t16_timeline_events.csv, the timeline file of our profile research (research/profile-brief.md). Each one is backed by quotes that the profile data script (scripts/t16_profile_data.py) checked against the saved source file. Real GDP per person is WDI NY.GDP.PCAP.KD in constant 2015 US dollars for the event's year. 'vs 1960' = income that year divided by the 1960 level, minus one. Phases follow research/profile-brief.md, section 6. Full source titles, links and download dates are listed under the chart.
  COLUMNS Date | Event | What happened | Phase | Real GDP per person that year (constant 2015 US$) | Real GDP per person vs 1960, % | Sources
  ROW 1960 | Independence | Senegal becomes independent from France in 1960, first inside the Mali Federation (20 June) and on its own after the federation breaks up (20 August). It keeps 4 April as its independence day. | 1. Independence and the groundnut economy | 1151.0 | 0.0 | BCEAO chronology, World Bank Country Partnership Framework
  ROW 18 Dec 1980 | First structural adjustment loan | After bad harvests and the 1979 oil price rise, the World Bank approves Senegal's first structural adjustment loan and credit. It is the first support of this kind for a West African country. | 2. Crisis and structural adjustment | 1012.0 | -12.1 | World Bank news release, World Bank OED evaluation, World Bank projects database
  ROW 12 Jan 1994 | CFA franc devalued 50% and WAEMU treaty signed | On 12 January 1994 the CFA franc is devalued from 50 to 100 per French franc. Two days earlier the WAEMU treaty is signed in Dakar. Reforms to support private business follow. | 3. Devaluation, recovery and debt relief | 935.0 | -18.8 | BCEAO history of the CFA franc, BCEAO chronology, World Bank IEG evaluation, World Bank WDI
  ROW 1 Jan 1995 | Joins the WTO | Senegal joins the WTO on 1 January 1995. It had been a GATT member since 1963. | 3. Devaluation, recovery and debt relief | 961.0 | -16.5 | WTO member page
  ROW 1 Jan 1999 | CFA franc pegged to the euro | The CFA franc is tied to the euro at a fixed rate of 655.957 per euro. | 3. Devaluation, recovery and debt relief | 1034.0 | -10.2 | BCEAO history of the CFA franc
  ROW Apr 2004 | HIPC debt relief completed | Senegal reaches the completion point of the enhanced HIPC debt relief initiative in 2004, after qualifying in June 2000. Multilateral debt relief (MDRI) follows in 2005. External debt falls from 35% of GNI in 2005 to 17% in 2006. | 3. Devaluation, recovery and debt relief | 1098.0 | -4.6 | IMF press release, World Bank IEG evaluation, IMF and IDA HIPC completion point document, World Bank public expenditure review, World Bank WDI
  ROW 2014 | Plan Senegal Emergent and big oil find | The government adopts the Plan Senegal Emergent (PSE), a development plan aiming at upper-middle-income status by 2035. The same year, exploration finds large oil deposits offshore (about 473 million barrels). | 4. Plan Senegal Emergent | 1181.0 | 2.6 | WTO Trade Policy Review, World Bank Country Partnership Framework
  ROW 2020 | COVID-19 shock | Real GDP growth falls to 1.3% in 2020 as the COVID-19 pandemic hits. | 4. Plan Senegal Emergent | 1362.0 | 18.3 | World Bank Macro Poverty Outlook, World Bank WDI
  ROW 11 Jun 2024 | First oil from Sangomar | Oil production starts on 11 June 2024 at the offshore Sangomar field. Senegal had produced no oil before this. | 5. Oil, gas and a debt reckoning | 1518.0 | 31.9 | BCEAO balance of payments report, BCEAO monetary policy report, WTO Trade Policy Review, World Bank Macro Poverty Outlook
  ROW 12 Feb 2025 | Audit reveals hidden debt | The Court of Auditors publishes its audit of 2019 to 2023 public finances. It puts end-2023 debt at 99.7% of GDP and the 2023 deficit at 12.3% of GDP, far above what had been reported. | 5. Oil, gas and a debt reckoning | 1582.0 | 37.5 | World Bank program information document, World Bank Macro Poverty Outlook
  ROW 2025 | First LNG exports | The first well of the offshore GTA gas field opens on 31 December 2024 and Senegal ships its first liquefied natural gas in 2025. GTA straddles the sea border with Mauritania. | 5. Oil, gas and a debt reckoning | 1582.0 | 37.5 | BCEAO balance of payments report, BCEAO monetary policy report, World Bank Senegal Economic Update, World Bank Country Partnership Framework
====================================================================================================
ID s2-bready-pillars | section 2 | type bar | script analysis/s2/business.py
TITLE B-READY 2025: the three pillars of the business environment
UNITS B-READY score, 0 to 100 | X B-READY pillar | Y Pillar score, 0 to 100 (100 = best)
SRC World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Pillar 1: Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Pillar 2: Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Pillar 3: Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal scores 67.4 on Regulatory Framework, 44.0 on Public Services and 56.7 on Operational Efficiency, above the Sub-Saharan average on all three. In Sub-Saharan Africa it ranks 5 of 27 on Regulatory Framework but 10 of 27 on Public Services, the pillar where it falls furthest below the average of all 100 economies.
NOTE B-READY 2025 scores 100 economies on three pillars: the rules firms must follow (Regulatory Framework), the services and institutions the government provides to support them (Public Services), and how easily firms comply and use those services in practice (Operational Efficiency). The World Bank publishes no overall B-READY score or rank, so we rank each pillar on its own and do not average them. B-READY covers 27 of the 48 Sub-Saharan economies, so the Sub-Saharan average is the unweighted mean of those 27, our calculation. Use the country menu to add other WAEMU or ECOWAS members that B-READY covers.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=3
    Regulatory Framework:67.4228 Public Services:44.0008 Operational Efficiency:56.7358
  SERIES Côte d'Ivoire [CIV] n=3
    Regulatory Framework:68.46 Public Services:46.9429 Operational Efficiency:47.8974
  SERIES Ghana [GHA] n=3
    Regulatory Framework:68.8771 Public Services:49.9935 Operational Efficiency:51.7255
  SERIES Mali [MLI] n=3
    Regulatory Framework:65.9917 Public Services:35.4009 Operational Efficiency:47.5135
  SERIES Benin [BEN] n=3
    Regulatory Framework:68.5539 Public Services:57.8739 Operational Efficiency:54.2162
  SERIES Burkina Faso [BFA] n=3
    Regulatory Framework:63.2324 Public Services:40.8619 Operational Efficiency:49.9751
  SERIES Togo [TGO] n=3
    Regulatory Framework:66.2578 Public Services:60.9151 Operational Efficiency:57.3841
  SERIES Cabo Verde [CPV] n=3
    Regulatory Framework:63.7102 Public Services:34.5439 Operational Efficiency:56.5516
  SERIES The Gambia [GMB] n=3
    Regulatory Framework:53.974 Public Services:27.2193 Operational Efficiency:45.7906
  SERIES Sierra Leone [SLE] n=3
    Regulatory Framework:56.9639 Public Services:30.0029 Operational Efficiency:45.6132
  SERIES Sub-Saharan Africa, average of the 27 economies covered [SSF] n=3
    Regulatory Framework:60.353 Public Services:38.9235 Operational Efficiency:51.7282
====================================================================================================
ID s2-bready-topics | section 2 | type table | script analysis/s2/business.py
TITLE B-READY 2025: Senegal's scores and ranks on every pillar and topic
UNITS B-READY score 0 to 100 (100 = best), ranks with 1 = best | X None | Y None
SRC World Bank B-READY 2025 via WDI, IC.BRE.IT.OS (International Trade: Overall Score) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.OS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.IT.P1 (International Trade Pillar 1: Quality of Regulations for International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P1?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.IT.P2 (International Trade Pillar 2: Quality of Public Services for the Facilitation of International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P2?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.IT.P3 (International Trade Pillar 3: Efficiency of Importing Goods, Exporting Goods, and Engaging in Digital Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.P3?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Pillar 1: Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Pillar 2: Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Pillar 3: Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 59, "global_n": 100, "regional": 7, "regional_n": 27, "year": 2025, "index": "B-READY International Trade"}
TAKEAWAY Of the ten topics, Senegal ranks best in Sub-Saharan Africa on Labor (4 of 27) and worst on Business Entry (14 of 27). On International Trade it ranks 59 of 100 worldwide and 7 of 27 in the region.
NOTE Ranks are ours, computed from each score among the 100 economies B-READY 2025 covers (global) and the 27 Sub-Saharan economies among them (regional), 1 = best, ties share the better rank. The World Bank gives no overall score or rank. The ten topics follow a firm from entry to insolvency. International Trade is the topic closest to this course, so its three pillars are shown too. Averages are unweighted means, our calculation. B-READY is new, so there is no trend yet.
  COLUMNS B-READY measure | Senegal score | Sub-Saharan average (27 economies) | Average of all 100 economies | Global rank (of N) | Sub-Saharan Africa rank (of N) | Côte d'Ivoire score | Ghana score | Mali score
  ROW Pillar 1: Regulatory Framework | 67.4 | 60.4 | 66.3 | 48 of 100 | 5 of 27 | 68.5 | 68.9 | 66.0
  ROW Pillar 2: Public Services | 44.0 | 38.9 | 53.8 | 70 of 100 | 10 of 27 | 46.9 | 50.0 | 35.4
  ROW Pillar 3: Operational Efficiency | 56.7 | 51.7 | 59.9 | 61 of 100 | 7 of 27 | 47.9 | 51.7 | 47.5
  ROW Topic: Business Entry | 58.6 | 60.9 | 71.8 | 77 of 100 | 14 of 27 | 69.7 | 69.2 | 41.5
  ROW Topic: Business Location | 49.1 | 48.7 | 59.6 | 74 of 100 | 11 of 27 | 45.2 | 58.7 | 48.6
  ROW Topic: Utility Services | 64.3 | 56.6 | 70.5 | 67 of 100 | 8 of 27 | 65.7 | 65.2 | 62.4
  ROW Topic: Labor | 70.9 | 61.5 | 65.2 | 22 of 100 | 4 of 27 | 70.8 | 71.5 | 57.0
  ROW Topic: Financial Services | 65.8 | 58.5 | 69.0 | 69 of 100 | 9 of 27 | 56.2 | 72.0 | 60.1
  ROW Topic: International Trade | 55.3 | 47.2 | 59.0 | 59 of 100 | 7 of 27 | 41.0 | 53.5 | 54.0
  ROW Topic: Taxation | 54.2 | 48.3 | 54.0 | 54 of 100 | 9 of 27 | 52.0 | 50.4 | 54.1
  ROW Topic: Dispute Resolution | 45.6 | 43.3 | 52.6 | 66 of 100 | 8 of 27 | 50.4 | 47.9 | 37.3
  ROW Topic: Market Competition | 43.9 | 38.7 | 50.0 | 64 of 100 | 7 of 27 | 43.2 | 34.3 | 39.1
  ROW Topic: Business Insolvency | 52.9 | 39.8 | 48.2 | 42 of 100 | 6 of 27 | 50.2 | 45.9 | 42.3
  ROW International Trade, pillar 1: regulations | 50.2 | 50.3 | 63.4 | 79 of 100 | 14 of 27 | 48.7 | 56.2 | 67.8
  ROW International Trade, pillar 2: public services | 56.7 | 42.7 | 54.0 | 45 of 100 | 5 of 27 | 50.4 | 64.7 | 38.0
  ROW International Trade, pillar 3: efficiency of importing and exporting | 59.0 | 48.5 | 59.6 | 55 of 100 | 9 of 27 | 23.8 | 39.5 | 56.4
====================================================================================================
ID s2-cpi-ranks | section 2 | type table | script analysis/s2/governance.py
TITLE Senegal's Corruption Perceptions Index score and ranks, 2012-2025
UNITS CPI score 0 to 100, ranks with 1 = least corrupt | X None | Y None
SRC Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 65, "global_n": 182, "regional": 6, "regional_n": 48, "year": 2025, "index": "CPI"}
TAKEAWAY Senegal's global rank went from 94 of 176 in 2012 to 65 of 182 in 2025, and its Sub-Saharan rank from 16 of 47 to 6 of 48. Its best regional rank was 6 of 48 in 2025.
NOTE Ranks are computed from the score, 1 = least corrupt, ties share the better rank, and equal TI's published ranks. N = countries scored that year. Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. Overlapping confidence intervals mean two scores are not clearly different. The Sub-Saharan average is an unweighted mean, our calculation.
  COLUMNS Year | Senegal score | 90% confidence interval | Sub-Saharan average score | Global rank (of N) | Sub-Saharan Africa rank (of N) | Number of sources
  ROW 2012 | 36 | 33 to 39 | 33 | 94 of 176 | 16 of 47 | 9
  ROW 2013 | 41 | 39 to 43 | 32 | 77 of 177 | 11 of 48 | 9
  ROW 2014 | 43 | 39 to 47 | 33 | 69 of 175 | 10 of 47 | 8
  ROW 2015 | 44 | 40 to 48 | 32 | 61 of 168 | 8 of 46 | 8
  ROW 2016 | 45 | 40 to 49 | 31 | 64 of 176 | 7 of 45 | 8
  ROW 2017 | 45 | 41 to 49 | 32 | 66 of 180 | 8 of 48 | 9
  ROW 2018 | 45 | 41 to 49 | 32 | 67 of 180 | 8 of 48 | 9
  ROW 2019 | 45 | 42 to 48 | 32 | 66 of 180 | 8 of 48 | 9
  ROW 2020 | 45 | 43 to 47 | 32 | 67 of 180 | 8 of 48 | 9
  ROW 2021 | 43 | 41 to 45 | 33 | 73 of 180 | 9 of 48 | 9
  ROW 2022 | 43 | 41 to 45 | 32 | 72 of 180 | 8 of 48 | 9
  ROW 2023 | 43 | 41 to 45 | 33 | 70 of 180 | 8 of 48 | 9
  ROW 2024 | 45 | 43 to 47 | 33 | 69 of 180 | 7 of 48 | 9
  ROW 2025 | 46 | 44 to 48 | 32 | 65 of 182 | 6 of 48 | 9
====================================================================================================
ID s2-cpi-trend | section 2 | type line | script analysis/s2/governance.py
TITLE Corruption Perceptions Index score, 2012-2025
UNITS CPI score, 0 to 100 | X Year | Y CPI score, 0 (highly corrupt) to 100 (very clean)
SRC Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07
SRC Transparency International, The ABCs of the CPI: How the Corruption Perceptions Index is calculated (11 Feb 2025) | https://www.transparency.org/en/news/how-cpi-scores-are-calculated | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 65, "global_n": 182, "regional": 6, "regional_n": 48, "year": 2025, "index": "CPI"}
TAKEAWAY Senegal's CPI score rose from 36 in 2012 to 46 in 2025, above the Sub-Saharan average of 32. In 2025 it ranks 65 of 182 worldwide and 6 of 48 in Sub-Saharan Africa.
NOTE Transparency International scores perceived public-sector corruption from expert and business surveys. Scores are comparable only from 2012 on, so earlier editions are left out. TI warns that ranks move when the number of countries changes (168 to 182 over these years), so the score leads. Senegal's 2025 score has a 90% confidence interval of 44.1 to 47.9. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies scored each year, our calculation. Ranks are ours from the score, 1 = least corrupt, and match TI's published ranks (0 differences). CC BY-ND 4.0.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=14
    2012:36.0 2013:41.0 2014:43.0 2015:44.0 2016:45.0 2017:45.0 2018:45.0 2019:45.0 2020:45.0 2021:43.0 2022:43.0 2023:43.0 2024:45.0 2025:46.0
  SERIES Côte d'Ivoire [CIV] n=14
    2012:29.0 2013:27.0 2014:32.0 2015:32.0 2016:34.0 2017:36.0 2018:35.0 2019:35.0 2020:36.0 2021:36.0 2022:37.0 2023:40.0 2024:45.0 2025:43.0
  SERIES Ghana [GHA] n=14
    2012:45.0 2013:46.0 2014:48.0 2015:47.0 2016:43.0 2017:40.0 2018:41.0 2019:41.0 2020:43.0 2021:43.0 2022:43.0 2023:43.0 2024:42.0 2025:43.0
  SERIES Mali [MLI] n=14
    2012:34.0 2013:28.0 2014:32.0 2015:35.0 2016:32.0 2017:31.0 2018:32.0 2019:29.0 2020:30.0 2021:29.0 2022:28.0 2023:28.0 2024:27.0 2025:28.0
  SERIES Benin [BEN] n=14
    2012:36.0 2013:36.0 2014:39.0 2015:37.0 2016:36.0 2017:39.0 2018:40.0 2019:41.0 2020:41.0 2021:42.0 2022:43.0 2023:43.0 2024:45.0 2025:45.0
  SERIES Burkina Faso [BFA] n=14
    2012:38.0 2013:38.0 2014:38.0 2015:38.0 2016:42.0 2017:42.0 2018:41.0 2019:40.0 2020:40.0 2021:42.0 2022:42.0 2023:41.0 2024:41.0 2025:40.0
  SERIES Guinea-Bissau [GNB] n=14
    2012:25.0 2013:19.0 2014:19.0 2015:17.0 2016:16.0 2017:17.0 2018:16.0 2019:18.0 2020:19.0 2021:21.0 2022:21.0 2023:22.0 2024:21.0 2025:21.0
  SERIES Niger [NER] n=14
    2012:33.0 2013:34.0 2014:35.0 2015:34.0 2016:35.0 2017:33.0 2018:34.0 2019:32.0 2020:32.0 2021:31.0 2022:32.0 2023:32.0 2024:34.0 2025:31.0
  SERIES Togo [TGO] n=14
    2012:30.0 2013:29.0 2014:29.0 2015:32.0 2016:32.0 2017:32.0 2018:30.0 2019:29.0 2020:29.0 2021:30.0 2022:30.0 2023:31.0 2024:32.0 2025:32.0
  SERIES Cabo Verde [CPV] n=14
    2012:60.0 2013:58.0 2014:57.0 2015:55.0 2016:59.0 2017:55.0 2018:57.0 2019:58.0 2020:58.0 2021:58.0 2022:60.0 2023:64.0 2024:62.0 2025:62.0
  SERIES The Gambia [GMB] n=14
    2012:34.0 2013:28.0 2014:29.0 2015:28.0 2016:26.0 2017:30.0 2018:37.0 2019:37.0 2020:37.0 2021:37.0 2022:34.0 2023:37.0 2024:38.0 2025:37.0
  SERIES Guinea [GIN] n=14
    2012:24.0 2013:24.0 2014:25.0 2015:25.0 2016:27.0 2017:27.0 2018:28.0 2019:29.0 2020:28.0 2021:25.0 2022:25.0 2023:26.0 2024:28.0 2025:26.0
  SERIES Liberia [LBR] n=14
    2012:41.0 2013:38.0 2014:37.0 2015:37.0 2016:37.0 2017:31.0 2018:32.0 2019:28.0 2020:28.0 2021:29.0 2022:26.0 2023:25.0 2024:27.0 2025:28.0
  SERIES Nigeria [NGA] n=14
    2012:27.0 2013:25.0 2014:27.0 2015:26.0 2016:28.0 2017:27.0 2018:27.0 2019:26.0 2020:25.0 2021:24.0 2022:24.0 2023:25.0 2024:26.0 2025:26.0
  SERIES Sierra Leone [SLE] n=14
    2012:31.0 2013:30.0 2014:31.0 2015:29.0 2016:30.0 2017:30.0 2018:30.0 2019:33.0 2020:33.0 2021:34.0 2022:34.0 2023:35.0 2024:33.0 2025:34.0
  SERIES Sub-Saharan Africa, unweighted average [SSF] n=14
    2012:33.2979 2013:32.0417 2014:32.7021 2015:32.2609 2016:31.4889 2017:32.0417 2018:32.2708 2019:32.2917 2020:32.4167 2021:32.5625 2022:32.4375 2023:32.875 2024:32.5417 2025:32.1042
====================================================================================================
ID s2-doing-business | section 2 | type table | script analysis/s2/business.py
TITLE Old context: Doing Business 2020 ranks and scores (data year 2019)
UNITS score 0 to 100 (100 = best), ranks with 1 = most business-friendly rules | X None | Y None
SRC World Bank Doing Business (legacy), IC.BUS.EASE.XQ (ease of doing business rank) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.XQ?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), IC.BUS.EASE.DFRN.XQ.DB1719 (ease of doing business score) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.DFRN.XQ.DB1719?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), TRD.ACRS.BRDR.RK.DB19 (trading across borders rank) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.RK.DB19?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), TRD.ACRS.BRDR.DB1619.DFRN (trading across borders score) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.DB1619.DFRN?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank statement (16 Sep 2021), World Bank Group to Discontinue Doing Business Report | https://www.worldbank.org/en/news/statement/2021/09/16/world-bank-group-to-discontinue-doing-business-report | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 123, "global_n": 190, "regional": 16, "regional_n": 48, "year": 2019, "index": "Doing Business 2020 (discontinued)"}
TAKEAWAY In Doing Business 2020, the last edition before the World Bank dropped the report, Senegal ranked 123 of 190 worldwide and 16 of 48 in Sub-Saharan Africa. On trading across borders it ranked 142 of 190 worldwide and 22 of 48 in the region.
NOTE Doing Business 2020 was the last edition. The World Bank discontinued the report on 16 September 2021, "after data irregularities on Doing Business 2018 and 2020 were reported internally in June 2020" (World Bank statement). It is shown only as old context, and B-READY 2025 is the current measure. Global ranks are the official ranks of the 190 economies ranked, 1 = most business-friendly rules. Liechtenstein has a score but no rank, so it is left out. Sub-Saharan ranks order the official ranks of the 48 Sub-Saharan economies, our calculation. Re-ranking the scores of the ranked economies gives the official ranks (0 differences for the overall rank, 0 for trading across borders). The Sub-Saharan average is an unweighted mean, our calculation.
  COLUMNS Economy | Ease of doing business score | Global rank (of N) | Sub-Saharan Africa rank (of N) | Trading across borders score | Trading across borders, global rank (of N) | Trading across borders, Sub-Saharan rank (of N)
  ROW Senegal | 59.3 | 123 of 190 | 16 of 48 | 60.9 | 142 of 190 | 22 of 48
  ROW Côte d'Ivoire | 60.7 | 110 of 190 | 11 of 48 | 52.4 | 163 of 190 | 30 of 48
  ROW Ghana | 60.0 | 118 of 190 | 13 of 48 | 54.8 | 158 of 190 | 28 of 48
  ROW Mali | 52.9 | 148 of 190 | 23 of 48 | 73.3 | 95 of 190 | 7 of 48
  ROW Mauritius (best in Sub-Saharan Africa) | 81.5 | 13 of 190 | 1 of 48 | 81.0 | 73 of 190 | 4 of 48
  ROW Sub-Saharan average (48 economies) | 51.8 | not ranked | not ranked | 53.6 | not ranked | not ranked
====================================================================================================
ID s2-gdp-levels | section 2 | type line | script analysis/s2/macro.py
TITLE Senegal's GDP in current US dollars and at purchasing power parity, 2005-2025
UNITS billions of current US dollars (market exchange rates) or current international dollars (PPP) | X Year | Y GDP, billions (current US$ or current international $)
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.PP.CD (GDP, PPP, current international $) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.PP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US$, used for the note only) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal's GDP reached 37.0 billion US dollars in 2025, 3.4 times its 2005 level in current dollars. At purchasing power parity it was 103.4 billion international dollars, 2.8 times the dollar figure, because prices in Senegal are lower than in the United States.
NOTE Current US$ converts GDP at market exchange rates. PPP converts it at purchasing power parity, which prices the same goods the same way in every country, in current international dollars. The PPP figure divided by the dollar figure is about 1 over Senegal's price level relative to the United States. The CFA franc is pegged to the euro, so the dollar series also moves with the euro-dollar rate. In 2009, 2010, 2012 and 2015, dollar GDP fell while real GDP grew, and in each of those years the CFA franc lost value against the dollar (WDI official exchange rate). Both are current-price series, so their growth includes inflation. GDP also misses much informal and subsistence activity.
OTHER {"peer_switcher": false}
  SERIES GDP, current US$ [SEN] n=21
    2005:11.009 2006:11.6979 2007:13.9942 2008:16.854 2009:16.1459 2010:16.1213 2011:17.8143 2012:17.6609 2013:18.9187 2014:19.7973 2015:17.7748 2016:19.0403 2017:20.9651 2018:23.1167 2019:23.404 2020:24.5305 2021:27.5208 2022:27.7833 2023:30.6963 2024:32.17 2025:37.0065
  SERIES GDP, PPP (current international $) [SEN] n=21
    2005:26.4056 2006:27.8544 2007:29.4178 2008:31.095 2009:32.1478 2010:33.6418 2011:34.794 2012:36.7937 2013:37.9622 2014:40.3873 2015:43.6965 2016:46.6239 2017:49.9767 2018:53.7944 2019:59.6547 2020:63.0086 2021:71.8743 2022:79.9507 2023:86.4389 2024:94.3091 2025:103.4295
====================================================================================================
ID s2-gdp-peers | section 2 | type line | script analysis/s2/macro.py
TITLE GDP in current US dollars, Senegal and peers, 2005-2025
UNITS billions of current US dollars | X Year | Y GDP, billions of current US$
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 109, "global_n": 200, "regional": 14, "regional_n": 46, "year": 2024, "index": "GDP, current US$"}
TAKEAWAY In 2025 Senegal's economy was 37.0 billion dollars, 37% the size of Côte d'Ivoire's, 32% the size of Ghana's and 1.2 times Mali's. By size it ranks 109 of 200 worldwide and 14 of 46 in Sub-Saharan Africa (2024, 1 = largest).
NOTE GDP at market exchange rates. The Sub-Saharan Africa total is not drawn because a regional sum is not comparable with one economy. Size ranks (1 = largest) use 2024, the latest year with near-complete coverage (200 economies, against 186 in 2025). World Bank aggregates are excluded from ranks. Use the country menu to add other WAEMU or ECOWAS members.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2005:11.009 2006:11.6979 2007:13.9942 2008:16.854 2009:16.1459 2010:16.1213 2011:17.8143 2012:17.6609 2013:18.9187 2014:19.7973 2015:17.7748 2016:19.0403 2017:20.9651 2018:23.1167 2019:23.404 2020:24.5305 2021:27.5208 2022:27.7833 2023:30.6963 2024:32.17 2025:37.0065
  SERIES Côte d'Ivoire [CIV] n=21
    2005:24.0369 2006:25.2814 2007:28.7601 2008:34.0782 2009:33.8868 2010:34.9363 2011:36.6937 2012:36.3023 2013:42.7602 2014:48.843 2015:45.815 2016:48.4078 2017:52.5123 2018:58.5225 2019:60.3829 2020:63.0279 2021:72.7946 2022:70.9228 2023:80.7803 2024:87.1132 2025:99.7736
  SERIES Ghana [GHA] n=21
    2005:10.7446 2006:20.885 2007:24.8273 2008:28.6794 2009:26.0487 2010:32.1977 2011:39.3367 2012:41.2717 2013:62.8457 2014:54.6785 2015:49.4368 2016:56.1442 2017:60.3854 2018:67.2594 2019:68.3526 2020:70.0082 2021:79.5142 2022:73.919 2023:80.5471 2024:83.2886 2025:114.2099
  SERIES Mali [MLI] n=21
    2005:7.4291 2006:8.212 2007:9.699 2008:11.4625 2009:12.1552 2010:12.7107 2011:15.4528 2012:14.7951 2013:15.7472 2014:17.0817 2015:15.5832 2016:16.7438 2017:18.3084 2018:20.368 2019:20.4774 2020:20.6986 2021:22.9992 2022:22.54 2023:24.7779 2024:26.7613 2025:30.0691
  SERIES Benin [BEN] n=21
    2005:6.5677 2006:7.0341 2007:8.169 2008:9.7877 2009:9.7386 2010:9.5353 2011:10.6933 2012:11.1414 2013:12.5178 2014:13.2845 2015:11.3882 2016:11.8211 2017:12.7017 2018:14.2624 2019:14.3917 2020:15.6867 2021:17.6876 2022:17.4254 2023:19.6733 2024:21.4826 2025:24.5664
  SERIES Burkina Faso [BFA] n=21
    2005:6.1464 2006:6.5474 2007:7.6257 2008:9.4514 2009:9.4507 2010:10.1096 2011:12.0803 2012:12.561 2013:13.4443 2014:13.943 2015:11.8322 2016:12.8334 2017:14.107 2018:15.8901 2019:16.0328 2020:17.725 2021:19.6975 2022:18.6224 2023:20.1061 2024:23.1365 2025:27.6273
  SERIES Guinea-Bissau [GNB] n=21
    2005:0.6398 2006:0.6348 2007:0.7532 2008:0.9527 2009:0.8902 2010:0.9401 2011:1.1571 2012:1.0494 2013:1.1097 2014:1.1353 2015:1.1524 2016:1.2451 2017:1.47 2018:1.5541 2019:1.5962 2020:1.7051 2021:1.9076 2022:1.8562 2023:2.0767 2024:2.1978 2025:2.5279
  SERIES Niger [NER] n=21
    2005:4.3833 2006:4.7564 2007:5.7315 2008:7.2976 2009:7.3521 2010:7.8512 2011:8.773 2012:9.4269 2013:10.2249 2014:10.8629 2015:9.6839 2016:10.341 2017:11.3593 2018:12.8009 2019:12.4208 2020:13.6483 2021:14.9362 2022:15.5318 2023:16.9498 2024:19.7298 2025:21.6462
  SERIES Togo [TGO] n=21
    2005:3.2219 2006:3.3209 2007:3.76 2008:4.5788 2009:4.7219 2010:4.7464 2011:5.4224 2012:5.4135 2013:6.0217 2014:6.3933 2015:5.7555 2016:6.0712 2017:6.3874 2018:7.0292 2019:6.9929 2020:7.486 2021:8.5417 2022:8.6465 2023:9.7233 2024:10.6434 2025:11.8899
  SERIES Cabo Verde [CPV] n=21
    2005:0.9722 2006:1.1076 2007:1.6496 2008:1.9596 2009:1.8523 2010:1.8248 2011:2.0468 2012:1.9131 2013:2.0289 2014:2.0419 2015:1.7499 2016:1.8498 2017:1.9967 2018:2.2051 2019:2.2522 2020:1.8216 2021:2.0518 2022:2.247 2023:2.5045 2024:2.7137 2025:3.0566
  SERIES The Gambia [GMB] n=21
    2005:1.0277 2006:1.0541 2007:1.2797 2008:1.5618 2009:1.4501 2010:1.5433 2011:1.4097 2012:1.415 2013:1.3756 2014:1.2295 2015:1.3782 2016:1.4846 2017:1.5049 2018:1.6707 2019:1.8136 2020:1.8122 2021:2.0142 2022:2.2047 2023:2.3823 2024:2.4049 2025:2.5937
  SERIES Guinea [GIN] n=21
    2005:4.2825 2006:4.22 2007:6.2819 2008:6.9642 2009:6.7169 2010:6.8535 2011:6.7851 2012:7.638 2013:8.3766 2014:8.7785 2015:8.7942 2016:8.596 2017:10.3247 2018:11.857 2019:13.4429 2020:14.0887 2021:17.0691 2022:19.9105 2023:22.4076 2024:25.0087 2025:28.346
  SERIES Liberia [LBR] n=21
    2005:0.949 2006:1.119 2007:1.373 2008:1.726 2009:1.768 2010:1.998 2011:2.398 2012:2.7916 2013:3.1772 2014:3.2257 2015:3.2271 2016:3.3984 2017:3.3907 2018:3.4228 2019:3.3196 2020:3.1761 2021:3.513 2022:4.001 2023:4.39 2024:4.7793 2025:5.2459
  SERIES Nigeria [NGA] n=21
    2005:175.6706 2006:238.455 2007:278.2608 2008:339.4763 2009:295.0088 2010:366.9904 2011:414.4667 2012:463.971 2013:520.1172 2014:574.1838 2015:493.0267 2016:404.6491 2017:375.7457 2018:421.7393 2019:668.22 2020:598.5868 2021:609.1477 2022:646.9503 2023:487.3878 2024:252.2619 2025:290.7944
  SERIES Sierra Leone [SLE] n=21
    2005:2.5453 2006:3.2637 2007:3.633 2008:4.1579 2009:3.9534 2010:4.2628 2011:4.8616 2012:6.1417 2013:7.5028 2014:7.6861 2015:6.7884 2016:6.0843 2017:5.7498 2018:6.3905 2019:6.5236 2020:6.6883 2021:7.1669 2022:7.1211 2023:6.4159 2024:6.9711 2025:7.4642
====================================================================================================
ID s2-gdp-per-capita-ppp | section 2 | type line | script analysis/s2/macro.py
TITLE GDP per person at purchasing power parity, 2005-2025
UNITS current international dollars per person (PPP) | X Year | Y GDP per capita, PPP, current international $
SRC World Bank WDI, NY.GDP.PCAP.PP.CD (GDP per capita, PPP, current international $) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.PP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 160, "global_n": 195, "regional": 20, "regional_n": 46, "year": 2024, "index": "GDP per capita, PPP"}
TAKEAWAY At purchasing power parity Senegal's GDP per person was 5,463 international dollars in 2025, 94% of the Sub-Saharan average and above Mali but below Côte d'Ivoire and Ghana. It ranks 160 of 195 worldwide and 20 of 46 in Sub-Saharan Africa (2024, 1 = richest).
NOTE PPP values output at the same prices in every country, so it is the better measure for comparing living standards. It is in current international dollars, so the rise over time includes inflation. Sub-Saharan Africa is the World Bank aggregate. Ranks (1 = richest) use 2024, the latest year with near-complete coverage (195 economies, against 185 in 2025, and 9 of the 10 economies without a 2025 figure are richer than Senegal, so ranking on 2025 would flatter it). World Bank aggregates are excluded.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2005:2350.2004 2006:2422.0976 2007:2499.3158 2008:2580.7195 2009:2605.7228 2010:2662.5049 2011:2684.9499 2012:2764.2613 2013:2768.7682 2014:2853.8046 2015:2994.2803 2016:3101.1235 2017:3229.5103 2018:3380.216 2019:3647.9514 2020:3752.9195 2021:4173.6774 2022:4529.5026 2023:4781.5523 2024:5097.2432 2025:5463.2183
  SERIES Côte d'Ivoire [CIV] n=21
    2005:2841.8231 2006:2941.8214 2007:2984.5347 2008:3115.8379 2009:3176.6324 2010:3360.5441 2011:3175.9192 2012:3290.7231 2013:3619.0179 2014:4074.2145 2015:4403.643 2016:4530.6485 2017:4690.178 2018:4945.6252 2019:5516.3906 2020:5543.851 2021:6045.2048 2022:6718.3789 2023:7243.1468 2024:7680.3698 2025:8208.909
  SERIES Ghana [GHA] n=21
    2005:2903.8343 2006:3103.2263 2007:3241.2208 2008:3515.5892 2009:3617.2394 2010:3855.4689 2011:4381.1254 2012:4933.6525 2013:5214.5694 2014:5517.1318 2015:5191.3705 2016:5011.0793 2017:5170.9609 2018:5536.498 2019:6002.5504 2020:6047.3011 2021:6607.503 2022:7207.0156 2023:7562.6442 2024:8051.1938 2025:8610.2797
  SERIES Mali [MLI] n=21
    2005:1770.678 2006:1831.5492 2007:1852.3628 2008:1893.4951 2009:1944.6983 2010:2011.6789 2011:2046.2257 2012:1990.1481 2013:2059.2841 2014:2184.8766 2015:2330.2429 2016:2531.805 2017:2606.6961 2018:2684.4112 2019:2819.8658 2020:2723.7009 2021:2796.2279 2022:3013.9433 2023:3178.4152 2024:3321.5761 2025:3502.7613
  SERIES Benin [BEN] n=21
    2005:1945.5641 2006:2020.6057 2007:2135.5379 2008:2215.3516 2009:2213.329 2010:2220.3285 2011:2264.8419 2012:2346.0842 2013:2511.6531 2014:2670.4156 2015:2725.3372 2016:2842.0246 2017:2885.8938 2018:2965.3063 2019:3148.9797 2020:3244.5877 2021:3464.2886 2022:3843.5449 2023:4133.3701 2024:4441.0044 2025:4816.875
  SERIES Burkina Faso [BFA] n=21
    2005:1171.7643 2006:1244.0024 2007:1290.4995 2008:1351.3604 2009:1359.6922 2010:1449.4222 2011:1531.3434 2012:1571.8388 2013:1642.8921 2014:1661.3177 2015:1691.5794 2016:1881.7589 2017:2042.403 2018:2073.3235 2019:2232.1628 2020:2380.7228 2021:2486.4309 2022:2644.8215 2023:2761.5763 2024:2901.0421 2025:3071.6255
  SERIES Guinea-Bissau [GNB] n=21
    2005:1186.6263 2006:1225.9182 2007:1259.6056 2008:1308.5356 2009:1314.9708 2010:1369.6892 2011:1471.7628 2012:1401.8499 2013:1415.8251 2014:1455.9081 2015:1729.9426 2016:1824.3731 2017:2081.8129 2018:2057.9697 2019:2247.2952 2020:2339.7996 2021:2522.1287 2022:2785.7846 2023:2955.5235 2024:3093.4653 2025:3293.0953
  SERIES Niger [NER] n=21
    2005:888.3043 2006:935.1753 2007:954.8923 2008:1010.4318 2009:998.7925 2010:1057.511 2011:1064.4192 2012:1161.7891 2013:1137.769 2014:1161.3252 2015:1172.1918 2016:1181.9466 2017:1226.9588 2018:1272.3784 2019:1367.5611 2020:1486.3439 2021:1587.8478 2022:1847.5803 2023:1902.6971 2024:2044.049 2025:2177.2501
  SERIES Togo [TGO] n=21
    2005:1476.5135 2006:1518.4794 2007:1493.3565 2008:1533.4858 2009:1575.3932 2010:1635.8993 2011:1719.3682 2012:1755.8503 2013:1838.1292 2014:1942.1484 2015:2036.9456 2016:2109.3927 2017:2184.1643 2018:2288.9476 2019:2459.8566 2020:2653.9606 2021:2952.0973 2022:3305.9297 2023:3572.0042 2024:3814.8353 2025:4079.3638
  SERIES Cabo Verde [CPV] n=21
    2005:4324.2023 2006:4758.377 2007:5566.7695 2008:6010.8514 2009:5900.6609 2010:6038.5853 2011:6384.2284 2012:6318.0611 2013:6367.28 2014:6416.833 2015:6773.4868 2016:7350.7536 2017:7935.7618 2018:7916.4212 2019:8645.7565 2020:6852.5767 2021:7685.4192 2022:9479.5708 2023:10250.595 2024:11184.7207 2025:12165.2989
  SERIES The Gambia [GMB] n=21
    2005:1938.0236 2006:1930.8189 2007:1985.0403 2008:2088.2717 2009:2177.0534 2010:2266.829 2011:2064.2539 2012:2064.8144 2013:2006.7408 2014:1933.7033 2015:1990.3163 2016:2012.6765 2017:2038.9543 2018:2277.4424 2019:2421.7232 2020:2530.8041 2021:2777.7962 2022:3066.8243 2023:3291.8438 2024:3480.66 2025:3705.6418
  SERIES Guinea [GIN] n=21
    2005:1422.3509 2006:1452.9608 2007:1557.5858 2008:1613.6988 2009:1566.7009 2010:1621.6916 2011:1705.2711 2012:1789.9747 2013:1842.0023 2014:1873.2141 2015:1929.6809 2016:2255.3262 2017:2687.095 2018:2844.4643 2019:3105.8279 2020:3331.8566 2021:3738.8051 2022:4061.7176 2023:4337.3181 2024:4571.9309 2025:4934.6513
  SERIES Liberia [LBR] n=21
    2005:774.0326 2006:815.2189 2007:872.5846 2008:915.0536 2009:939.4963 2010:980.1181 2011:1040.7614 2012:1156.9532 2013:1360.1291 2014:1418.7736 2015:1340.4328 2016:1490.3358 2017:1664.9448 2018:1799.7275 2019:1899.522 2020:1659.5211 2021:1539.2089 2022:1691.3047 2023:1796.0125 2024:1873.7613 2025:1981.0948
  SERIES Nigeria [NGA] n=21
    2005:4678.0916 2006:4975.2698 2007:5297.9703 2008:5607.0084 2009:5927.4611 2010:6301.1837 2011:6585.3619 2012:6670.8383 2013:7004.1312 2014:7396.1284 2015:7307.8379 2016:7072.4969 2017:7036.6741 2018:7158.1711 2019:7551.3938 2020:7414.775 2021:7588.4789 2022:8303.6419 2023:8711.6869 2024:9099.8694 2025:9531.6107
  SERIES Sierra Leone [SLE] n=21
    2005:1614.5036 2006:1697.6968 2007:1769.7797 2008:1824.245 2009:1814.0709 2010:1900.3852 2011:2042.7001 2012:2317.1914 2013:2700.7381 2014:2762.0455 2015:2560.0499 2016:2634.9252 2017:2501.4532 2018:2640.4757 2019:2704.0584 2020:2719.0729 2021:2849.3887 2022:3143.4663 2023:3371.0935 2024:3527.4212 2025:3716.8941
  SERIES Sub-Saharan Africa [SSF] n=21
    2005:2950.5145 2006:3138.3117 2007:3328.6509 2008:3475.7037 2009:3518.3815 2010:3678.5523 2011:3815.6299 2012:3824.192 2013:3982.3439 2014:4169.2947 2015:4160.9143 2016:4182.6857 2017:4328.5432 2018:4322.1641 2019:4490.3041 2020:4403.5368 2021:4702.4056 2022:5116.6383 2023:5321.7182 2024:5525.7523 2025:5785.9949
====================================================================================================
ID s2-gdp-per-capita-usd | section 2 | type line | script analysis/s2/macro.py
TITLE GDP per person in current US dollars, 2005-2025
UNITS current US dollars per person | X Year | Y GDP per capita, current US$
SRC World Bank WDI, NY.GDP.PCAP.CD (GDP per capita, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 168, "global_n": 200, "regional": 20, "regional_n": 46, "year": 2024, "index": "GDP per capita, current US$"}
TAKEAWAY Senegal's GDP per person was 1,955 US dollars in 2025, above the Sub-Saharan average of 1,673 dollars, as it has been every year since 2023, though it is below the average at purchasing power parity. It ranks 168 of 200 worldwide and 20 of 46 in Sub-Saharan Africa (2024, 1 = richest).
NOTE GDP divided by midyear population, at market exchange rates. Sub-Saharan Africa is the World Bank aggregate. Ranks (1 = richest) use 2024, the latest year with near-complete coverage, and exclude World Bank aggregates. Dollar values move with exchange rates, so a falling line can mean a weaker currency rather than lower output. The World Bank classes Senegal as lower middle income.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2005:979.8461 2006:1017.202 2007:1188.9388 2008:1398.7922 2009:1308.694 2010:1275.8836 2011:1374.6759 2012:1326.838 2013:1379.832 2014:1398.8914 2015:1218.0061 2016:1266.4396 2017:1354.7701 2018:1452.5561 2019:1431.1813 2020:1461.0872 2021:1598.1068 2022:1574.0281 2023:1698.0339 2024:1738.7322 2025:1954.7117
  SERIES Côte d'Ivoire [CIV] n=21
    2005:1197.7462 2006:1230.4306 2007:1367.5382 2008:1583.9707 2009:1540.4539 2010:1553.5489 2011:1596.6283 2012:1546.946 2013:1786.1586 2014:1991.3654 2015:1814.7186 2016:1862.596 2017:1964.2993 2018:2130.8662 2019:2141.7684 2020:2179.7293 2021:2455.9813 2022:2333.3713 2023:2591.9659 2024:2727.8935 2025:3050.102
  SERIES Ghana [GHA] n=21
    2005:478.6119 2006:906.441 2007:1050.1246 2008:1182.6576 2009:1047.7043 2010:1263.8925 2011:1507.4357 2012:1543.7752 2013:2294.7958 2014:1949.9083 2015:1722.7728 2016:1912.4799 2017:2012.2866 2018:2195.3217 2019:2186.6582 2020:2195.4548 2021:2445.1866 2022:2229.8912 2023:2383.9041 2024:2419.2519 2025:3257.1589
  SERIES Mali [MLI] n=21
    2005:548.7304 2006:586.9854 2007:670.8534 2008:767.1948 2009:787.4826 2010:797.1515 2011:938.2929 2012:872.5061 2013:901.921 2014:947.915 2015:838.1199 2016:872.4686 2017:924.0575 2018:996.3793 2019:971.9493 2020:953.2429 2021:1027.2735 2022:976.9141 2023:1042.4422 2024:1093.2523 2025:1193.276
  SERIES Benin [BEN] n=21
    2005:779.4378 2006:809.1471 2007:912.3382 2008:1060.6025 2009:1024.1028 2010:973.2443 2011:1059.4136 2012:1071.5258 2013:1168.927 2014:1204.3992 2015:1002.4189 2016:1010.5339 2017:1054.9741 2018:1151.741 2019:1130.8214 2020:1200.1943 2021:1318.6516 2022:1266.4271 2023:1394.1778 2024:1485.3802 2025:1658.2731
  SERIES Burkina Faso [BFA] n=21
    2005:441.1641 2006:455.5137 2007:514.6845 2008:619.4375 2009:601.5695 2010:624.9573 2011:725.0248 2012:731.4701 2013:759.7621 2014:764.8617 2015:630.1248 2016:663.7424 2017:709.0915 2018:777.4656 2019:764.8531 2020:825.237 2021:895.5353 2022:827.3308 2023:873.1981 2024:982.4931 2025:1147.5713
  SERIES Guinea-Bissau [GNB] n=21
    2005:463.074 2006:448.5131 2007:519.0698 2008:640.2103 2009:583.19 2010:600.1943 2011:719.5396 2012:635.4617 2013:654.3045 2014:652.0225 2015:645.0668 2016:679.6654 2017:783.1232 2018:808.5316 2019:811.21 2020:846.9181 2021:926.5462 2022:881.6027 2023:964.4318 2024:998.3761 2025:1123.7668
  SERIES Niger [NER] n=21
    2005:318.6431 2006:333.3451 2007:387.1681 2008:475.045 2009:461.1315 2010:474.4257 2011:510.7596 2012:528.5101 2013:552.1033 2014:565.3099 2015:485.6626 2016:499.9105 2017:529.9294 2018:576.9275 2019:541.2658 2020:575.4513 2021:609.5857 2022:613.6147 2023:647.9301 2024:729.8567 2025:775.3536
  SERIES Togo [TGO] n=21
    2005:595.2002 2006:596.2492 2007:654.0837 2008:771.3512 2009:770.1729 2010:750.3234 2011:834.1467 2012:813.6115 2013:885.6985 2014:921.5397 2015:813.8947 2016:843.1142 2017:872.0764 2018:942.4808 2019:917.718 2020:961.2198 2021:1076.2952 2022:1071.6154 2023:1182.3295 2024:1266.0878 2025:1383.8997
  SERIES Cabo Verde [CPV] n=21
    2005:2004.1468 2006:2256.9967 2007:3324.5768 2008:3908.6489 2009:3659.7205 2010:3579.4601 2011:4002.0139 2012:3736.8152 2013:3960.976 2014:3985.6071 2015:3415.0627 2016:3608.9661 2017:3893.0957 2018:4294.9651 2019:4380.7812 2020:3539.2266 2021:3971.4441 2022:4323.3136 2023:4794.9012 2024:5170.2053 2025:5796.4721
  SERIES The Gambia [GMB] n=21
    2005:616.4837 2006:614.5443 2007:724.7264 2008:859.1277 2009:774.888 2010:801.0334 2011:710.6084 2012:692.5794 2013:653.8627 2014:568.0045 2015:619.5364 2016:650.0565 2017:642.5226 2018:696.2198 2019:738.1868 2020:720.3351 2021:781.8909 2022:836.2449 2023:883.0241 2024:871.3403 2025:919.0604
  SERIES Guinea [GIN] n=21
    2005:463.1777 2006:446.9806 2007:650.1486 2008:703.5328 2009:662.1859 2010:659.2353 2011:636.695 2012:699.3534 2013:748.455 2014:765.147 2015:747.357 2016:711.9965 2017:833.5986 2018:933.2736 2019:1031.3415 2020:1053.661 2021:1244.9655 2022:1416.5961 2023:1555.4938 2024:1694.9538 2025:1877.2541
  SERIES Liberia [LBR] n=21
    2005:287.4873 2006:320.5581 2007:374.2113 2008:451.7139 2009:448.3864 2010:492.2528 2011:568.0879 2012:638.3688 2013:710.7446 2014:706.7145 2015:692.5901 2016:714.6131 2017:699.2691 2018:692.2031 2019:658.1642 2020:616.7879 2021:667.9661 2022:744.6172 2023:799.1945 2024:851.4977 2025:915.329
  SERIES Nigeria [NGA] n=21
    2005:1211.377 2006:1599.5389 2007:1815.527 2008:2154.1054 2009:1820.4863 2010:2202.2567 2011:2418.4132 2012:2633.1973 2013:2872.7908 2014:3088.7213 2015:2585.7336 2016:2070.4127 2017:1876.3403 2018:2057.8794 2019:3189.8129 2020:2797.1846 2021:2787.4878 2022:2899.1605 2023:2138.7638 2024:1084.1604 2025:1224.2541
  SERIES Sierra Leone [SLE] n=21
    2005:462.6333 2006:580.268 2007:631.8899 2008:705.359 2009:652.8458 2010:685.0397 2011:761.1464 2012:937.5044 2013:1117.4718 2014:1117.7586 2015:964.576 2016:844.4164 2017:779.186 2018:845.9145 2019:843.7125 2020:845.2776 2021:885.3964 2022:860.3711 2023:758.3291 2024:806.6547 2025:846.2962
  SERIES Sub-Saharan Africa [SSF] n=21
    2005:1074.1248 2006:1234.7561 2007:1391.268 2008:1537.3833 2009:1427.5779 2010:1643.3075 2011:1796.1611 2012:1818.0613 2013:1880.3998 2014:1907.7321 2015:1647.3209 2016:1456.6521 2017:1549.1883 2018:1622.5958 2019:1797.0412 2020:1628.4387 2021:1785.9812 2022:1864.7069 2023:1682.2261 2024:1542.6584 2025:1673.0708
====================================================================================================
ID s2-gini | section 2 | type line | script analysis/s2/poverty.py
TITLE Inequality: Gini index, survey years
UNITS Gini index (0 = perfect equality, 100 = perfect inequality) | X Survey year | Y Gini index, 0 (equal) to 100 (unequal)
SRC World Bank WDI, SI.POV.GINI (Gini index) | https://api.worldbank.org/v2/en/indicator/SI.POV.GINI?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07
SRC World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 90, "global_n": 151, "regional": 14, "regional_n": 44, "year": 2021, "index": "Gini index"}
TAKEAWAY Senegal's Gini index was 36.2 in 2021, below the Sub-Saharan median of 38.4. It ranks 90 of 151 worldwide and 14 of 44 in Sub-Saharan Africa (1 = most equal, latest survey from 2015 on).
NOTE Gini index of household consumption per person from the same surveys as the poverty figures. 0 means everyone has the same, 100 means one person has everything. The World Bank publishes no regional Gini, so the regional comparison is the median of the 44 Sub-Saharan economies with a survey from 2015 on. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Ranks (1 = most equal) use each economy's latest survey from 2015 on. They mix consumption surveys, used here, with the income surveys of many richer economies, which are not directly comparable.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=6
    2001:41.2 2005:39.2 2011:40.3 2017:None 2018:38.3 2021:36.2
  SERIES Côte d'Ivoire [CIV] n=6
    2002:41.3 2008:43.2 2015:41.5 2017:None 2018:37.2 2021:35.3
  SERIES Ghana [GHA] n=3
    2005:42.8 2012:42.4 2016:43.5
  SERIES Mali [MLI] n=6
    2001:39.9 2006:38.9 2009:33.0 2017:None 2018:36.0 2021:35.7
====================================================================================================
ID s2-index-ranks | section 2 | type table | script analysis/s2/summary.py
TITLE Senegal on every governance, business and logistics index: global and Sub-Saharan Africa ranks
UNITS each index on its own scale, ranks with 1 = best | X None | Y None
SRC World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07
SRC Transparency International, Corruption Perceptions Index 2025, results and trends 2012-2025 (CC BY-ND 4.0) | https://images.transparencycdn.org/images/CPI2025_Results.xlsx | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P1.RF (Regulatory Framework) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P1.RF?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P2.PS (Public Services) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P2.PS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.P3.OE (Operational Efficiency) | https://api.worldbank.org/v2/en/indicator/IC.BRE.P3.OE?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank B-READY 2025 via WDI, IC.BRE.IT.OS (International Trade) | https://api.worldbank.org/v2/en/indicator/IC.BRE.IT.OS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank Doing Business (legacy), IC.BUS.EASE.XQ (ease of doing business rank) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.XQ?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), IC.BUS.EASE.DFRN.XQ.DB1719 (ease of doing business score) | https://api.worldbank.org/v2/country/all/indicator/IC.BUS.EASE.DFRN.XQ.DB1719?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), TRD.ACRS.BRDR.RK.DB19 (trading across borders rank) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.RK.DB19?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank Doing Business (legacy), TRD.ACRS.BRDR.DB1619.DFRN (trading across borders score) | https://api.worldbank.org/v2/country/all/indicator/TRD.ACRS.BRDR.DB1619.DFRN?source=1&format=json&per_page=20000 | 2026-11-07
SRC World Bank statement (16 Sep 2021), World Bank Group to Discontinue Doing Business Report | https://www.worldbank.org/en/news/statement/2021/09/16/world-bank-group-to-discontinue-doing-business-report | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal is in the top quarter of Sub-Saharan Africa (rank / N of 0.25 or less) on 7 of 12 current index measures, including 6 of 7 governance measures, but in the lower half on the Logistics Performance Index (28 of 39, 2018). For trade and investment, institutions are a regional strength and moving goods is the weak link.
NOTE Ranks: 1 = best, ties share the better rank, N = economies the index covers that year. Sub-Saharan Africa = World Bank Sub-Saharan economies the index covers. WGI and CPI cover all of them, the LPI and B-READY only some, so their N is smaller. Place in the region splits each regional ranking into quarters by rank / N, the rank divided by the number of economies ranked: top quarter at 0.25 or less, upper half above 0.25 up to 0.5, lower half above 0.5 up to 0.75, and bottom quarter above 0.75. All ranks are our calculation from the scores, except Doing Business, which uses the official global rank. B-READY has no overall rank, so its three pillars and its International Trade topic are shown. Doing Business is old context and is left out of the counts in the takeaway. Detail: s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks, s2-bready-topics, s2-doing-business.
  COLUMNS Index | Year | Senegal | Global rank (of N) | Sub-Saharan Africa rank (of N) | Place in Sub-Saharan Africa | What it means for trade and investment
  ROW WGI Voice and Accountability | 2025 | 60.7 of 100 | 95 of 208 | 9 of 48 | in the top quarter | Accountable government makes policy more predictable, which long-term investors value.
  ROW WGI Political Stability | 2025 | 62.7 of 100 | 137 of 215 | 16 of 48 | in the upper half | Political risk raises the return investors demand on long-lived projects such as oil, gas and ports.
  ROW WGI Government Effectiveness | 2025 | 57.5 of 100 | 89 of 213 | 6 of 48 | in the top quarter | Effective public services, such as customs and permits, cut the fixed cost of exporting and of opening a foreign-owned plant.
  ROW WGI Regulatory Quality | 2025 | 51.0 of 100 | 124 of 213 | 10 of 48 | in the top quarter | Rules that let private firms enter and compete make it easier for foreign investors and exporters to operate.
  ROW WGI Rule of Law | 2025 | 55.5 of 100 | 119 of 215 | 10 of 48 | in the top quarter | Contract enforcement matters most for goods made with relationship-specific inputs, so it shapes which industries can export (Nunn 2007, used in Problem Set 1).
  ROW WGI Control of Corruption | 2025 | 51.1 of 100 | 88 of 215 | 6 of 48 | in the top quarter | Corruption works like a hidden tax on importers, exporters and investors, for example at customs.
  ROW Corruption Perceptions Index | 2025 | 46 of 100 | 65 of 182 | 6 of 48 | in the top quarter | Lower perceived corruption lowers the hidden cost of clearing goods and getting permits, and the risk investors price in.
  ROW Logistics Performance Index (not in the 2023 edition) | 2018 | 2.25 of 5 | 141 of 160 | 28 of 39 | in the lower half | Poor logistics is a trade barrier beyond distance. Slow, unpredictable shipping raises the cost of every export and import, most of all for time-sensitive goods.
  ROW B-READY Regulatory Framework (pillar) | 2025 | 67.4 of 100 | 48 of 100 | 5 of 27 | in the top quarter | Clear rules for entry, trade, tax and disputes lower the legal risk for new and foreign firms.
  ROW B-READY Public Services (pillar) | 2025 | 44.0 of 100 | 70 of 100 | 10 of 27 | in the upper half | Public services such as digital customs and one-stop shops are what turn rules into practice. It is Senegal's weakest pillar, so firms face more friction than its rules suggest.
  ROW B-READY Operational Efficiency (pillar) | 2025 | 56.7 of 100 | 61 of 100 | 7 of 27 | in the upper half | The time and cost firms actually face is what investors compare across locations.
  ROW B-READY International Trade (topic) | 2025 | 55.3 of 100 | 59 of 100 | 7 of 27 | in the upper half | Measures trade directly: the rules, the border services and the time and cost of moving goods in and out.
  ROW Doing Business 2020, ease of doing business (discontinued) | 2019 | 59.3 of 100 | 123 of 190 | 16 of 48 | in the upper half | Old context only. The World Bank discontinued the report after data irregularities, so do not compare it with B-READY.
  ROW Doing Business 2020, trading across borders (discontinued) | 2019 | 60.9 of 100 | 142 of 190 | 22 of 48 | in the upper half | Old context only. It measured the time and cost of exporting and importing a standard shipment.
====================================================================================================
ID s2-lpi-components | section 2 | type bar | script analysis/s2/lpi.py
TITLE Logistics Performance Index 2018: overall score and its six components
UNITS LPI score, 1 to 5 | X LPI component | Y LPI score, 1 (low) to 5 (high)
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.CUST.XQ (Customs score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.CUST.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.INFR.XQ (Infrastructure score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.INFR.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.ITRN.XQ (International shipments score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.ITRN.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.LOGS.XQ (Logistics competence score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.LOGS.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.TRAC.XQ (Tracking and tracing score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TRAC.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.TIME.XQ (Timeliness score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TIME.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.RK.LB (overall rank, lower bound) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK.LB?downloadformat=csv&source=66 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.RK.UB (overall rank, upper bound) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK.UB?downloadformat=csv&source=66 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
TAKEAWAY In 2018 Senegal's LPI score was 2.25 out of 5, below the Sub-Saharan average of 2.45, ranking 141 of 160 worldwide and 28 of 39 in Sub-Saharan Africa. Its weakest components were tracking and tracing (150 of 160) and logistics competence (149 of 160).
NOTE The LPI rates how well a country moves goods across its borders, from 1 (low) to 5 (high), based on a survey of logistics professionals. Customs: efficiency of the clearance process. Infrastructure: quality of trade- and transport-related infrastructure. International shipments: ease of arranging competitively priced international shipments. Logistics competence: competence and quality of logistics services. Tracking and tracing: ability to track and trace consignments. Timeliness: frequency with which shipments reach consignee within scheduled or expected time. 2018 is Senegal's latest edition, because Senegal is not covered by LPI 2023. The Sub-Saharan average is the unweighted mean of the 39 Sub-Saharan economies scored in 2018, our calculation. Ranks use 1 = best logistics. The LPI publishes a range for each rank: Senegal's 2018 rank lies between 115 and 159 of 160, so even the best case is in the lower half. Use the country menu to add other WAEMU or ECOWAS members.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=7
    Overall LPI:2.2524 Customs:2.1692 Infrastructure:2.2243 International shipments:2.3634 Logistics competence:2.1066 Tracking and tracing:2.1066 Timeliness:2.5184
  SERIES Côte d'Ivoire [CIV] n=7
    Overall LPI:3.0823 Customs:2.7792 Infrastructure:2.8868 International shipments:3.2073 Logistics competence:3.2271 Tracking and tracing:3.1362 Timeliness:3.2271
  SERIES Ghana [GHA] n=7
    Overall LPI:2.5653 Customs:2.4522 Infrastructure:2.4429 International shipments:2.5338 Logistics competence:2.5066 Tracking and tracing:2.5709 Timeliness:2.8709
  SERIES Mali [MLI] n=7
    Overall LPI:2.5903 Customs:2.1538 Infrastructure:2.3025 International shipments:2.7025 Logistics competence:2.4505 Tracking and tracing:3.077 Timeliness:2.827
  SERIES Benin [BEN] n=7
    Overall LPI:2.7499 Customs:2.5625 Infrastructure:2.497 International shipments:2.7339 Logistics competence:2.5023 Tracking and tracing:2.7484 Timeliness:3.4157
  SERIES Burkina Faso [BFA] n=7
    Overall LPI:2.6215 Customs:2.4129 Infrastructure:2.4307 International shipments:2.9177 Logistics competence:2.46 Tracking and tracing:2.4015 Timeliness:3.0379
  SERIES Guinea-Bissau [GNB] n=7
    Overall LPI:2.3871 Customs:2.008 Infrastructure:1.7797 International shipments:2.5341 Logistics competence:2.2841 Tracking and tracing:2.7841 Timeliness:2.8563
  SERIES Niger [NER] n=7
    Overall LPI:2.0699 Customs:1.7655 Infrastructure:2.0011 International shipments:2.0011 Logistics competence:2.1 Tracking and tracing:2.2233 Timeliness:2.3344
  SERIES Togo [TGO] n=7
    Overall LPI:2.4475 Customs:2.3144 Infrastructure:2.2325 International shipments:2.5189 Logistics competence:2.2497 Tracking and tracing:2.4496 Timeliness:2.8789
  SERIES The Gambia [GMB] n=7
    Overall LPI:2.4012 Customs:2.0769 Infrastructure:1.8189 International shipments:2.7053 Logistics competence:2.2053 Tracking and tracing:2.8053 Timeliness:2.7053
  SERIES Guinea [GIN] n=7
    Overall LPI:2.2009 Customs:2.447 Infrastructure:1.5556 International shipments:2.322 Logistics competence:2.072 Tracking and tracing:2.697 Timeliness:2.0369
  SERIES Liberia [LBR] n=7
    Overall LPI:2.2292 Customs:1.9056 Infrastructure:1.9144 International shipments:2.082 Logistics competence:2.1391 Tracking and tracing:2.0482 Timeliness:3.2463
  SERIES Nigeria [NGA] n=7
    Overall LPI:2.5321 Customs:1.9667 Infrastructure:2.5597 International shipments:2.5222 Logistics competence:2.3986 Tracking and tracing:2.6847 Timeliness:3.0683
  SERIES Sierra Leone [SLE] n=7
    Overall LPI:2.078 Customs:1.8182 Infrastructure:1.8182 International shipments:2.1843 Logistics competence:2.0 Tracking and tracing:2.2727 Timeliness:2.3383
  SERIES Sub-Saharan Africa, average of 39 economies [SSF] n=7
    Overall LPI:2.449 Customs:2.2655 Infrastructure:2.203 International shipments:2.5215 Logistics competence:2.3897 Tracking and tracing:2.5041 Timeliness:2.7721
====================================================================================================
ID s2-lpi-ranks | section 2 | type table | script analysis/s2/lpi.py
TITLE Senegal's Logistics Performance Index ranks, 2018
UNITS LPI score 1 to 5, ranks with 1 = best logistics | X None | Y None
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.CUST.XQ (Customs score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.CUST.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.INFR.XQ (Infrastructure score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.INFR.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.ITRN.XQ (International shipments score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.ITRN.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.LOGS.XQ (Logistics competence score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.LOGS.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.TRAC.XQ (Tracking and tracing score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TRAC.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.TIME.XQ (Timeliness score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.TIME.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.RK (overall rank, used to check our ranks) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK?downloadformat=csv&source=66 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
TAKEAWAY In 2018 Senegal was below the Sub-Saharan average on 5 of 6 LPI components and in the bottom quarter of the region on 3: tracking and tracing (33 of 39), logistics competence (32 of 39) and timeliness (31 of 39). Its best component was infrastructure (18 of 39 in the region, 118 of 160 worldwide).
NOTE Ranks are computed from the score, 1 = best, ties share the better rank. N = economies scored in 2018, World Bank aggregates excluded. Our ranks equal the official LPI ranks in 2018 except for 4 economies with exactly tied component scores, which the official ranks split and ours do not. Senegal is not among them, so its ranks are the official ones. Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. The average is an unweighted mean, our calculation. Senegal is not covered by LPI 2023, so 2018 is its latest edition.
  COLUMNS Measure | Senegal score | Sub-Saharan average score | Global rank (of N) | Sub-Saharan Africa rank (of N) | Côte d'Ivoire, Sub-Saharan rank (of N) | Ghana, Sub-Saharan rank (of N) | Mali, Sub-Saharan rank (of N)
  ROW Overall LPI | 2.25 | 2.45 | 141 of 160 | 28 of 39 | 2 of 39 | 13 of 39 | 10 of 39
  ROW Customs | 2.17 | 2.27 | 130 of 160 | 23 of 39 | 2 of 39 | 11 of 39 | 24 of 39
  ROW Infrastructure | 2.22 | 2.20 | 118 of 160 | 18 of 39 | 2 of 39 | 9 of 39 | 14 of 39
  ROW International shipments | 2.36 | 2.52 | 128 of 160 | 25 of 39 | 3 of 39 | 18 of 39 | 12 of 39
  ROW Logistics competence | 2.11 | 2.39 | 149 of 160 | 32 of 39 | 1 of 39 | 10 of 39 | 17 of 39
  ROW Tracking and tracing | 2.11 | 2.50 | 150 of 160 | 33 of 39 | 2 of 39 | 16 of 39 | 3 of 39
  ROW Timeliness | 2.52 | 2.77 | 145 of 160 | 31 of 39 | 5 of 39 | 16 of 39 | 18 of 39
====================================================================================================
ID s2-lpi-trend | section 2 | type line | script analysis/s2/lpi.py
TITLE Logistics Performance Index overall score, 2007-2023 editions
UNITS LPI score, 1 to 5 | X LPI edition (year) | Y LPI overall score, 1 (low) to 5 (high)
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (Overall LPI score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 141, "global_n": 160, "regional": 28, "regional_n": 39, "year": 2018, "index": "Logistics Performance Index"}
TAKEAWAY Senegal's LPI score peaked at 2.86 in 2010 (58 of 155 worldwide) and fell to 2.25 in 2018 (141 of 160), its lowest score in 6 editions. It is not in LPI 2023, so 2018 is its latest score.
NOTE The LPI is published in survey editions, not every year. Senegal's global rank by edition (1 = best): 101 of 150 (2007), 58 of 155 (2010), 110 of 155 (2012), 101 of 160 (2014), 132 of 160 (2016), 141 of 160 (2018). Its Sub-Saharan rank: 16 of 39 (2007), 2 of 36 (2010), 17 of 38 (2012), 11 of 42 (2014), 26 of 40 (2016), 28 of 39 (2018). Senegal, Côte d'Ivoire and other economies are not covered by LPI 2023 (139 economies, 26 of them Sub-Saharan), so their lines stop in 2018. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies scored in each edition, and that group changes from edition to edition, our calculation. LPI 2023 scores are published to one decimal, so many economies tie. Survey respondents change between editions, so read small moves with care.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=7
    2007:2.3665 2010:2.8631 2012:2.4919 2014:2.6222 2016:2.3277 2018:2.2524 2023:None
  SERIES Côte d'Ivoire [CIV] n=7
    2007:2.3613 2010:2.5335 2012:2.7315 2014:2.762 2016:2.6026 2018:3.0823 2023:None
  SERIES Ghana [GHA] n=7
    2007:2.1622 2010:2.4729 2012:2.5077 2014:2.6269 2016:2.6609 2018:2.5653 2023:2.5
  SERIES Mali [MLI] n=7
    2007:2.294 2010:2.2681 2012:None 2014:2.4952 2016:2.5031 2018:2.5903 2023:2.6
  SERIES Benin [BEN] n=7
    2007:2.4456 2010:2.7875 2012:2.8526 2014:2.5608 2016:2.4281 2018:2.7499 2023:2.9
  SERIES Burkina Faso [BFA] n=7
    2007:2.2419 2010:2.2256 2012:2.3226 2014:2.6383 2016:2.7308 2018:2.6215 2023:2.3
  SERIES Guinea-Bissau [GNB] n=7
    2007:2.2776 2010:2.1014 2012:2.5958 2014:2.4265 2016:2.3707 2018:2.3871 2023:2.6
  SERIES Niger [NER] n=7
    2007:1.9719 2010:2.5394 2012:2.6922 2014:2.3934 2016:2.562 2018:2.0699 2023:None
  SERIES Togo [TGO] n=7
    2007:2.2458 2010:2.5994 2012:2.5792 2014:2.3185 2016:2.6178 2018:2.4475 2023:2.5
  SERIES The Gambia [GMB] n=7
    2007:2.518 2010:2.4934 2012:2.4631 2014:2.2491 2016:None 2018:2.4012 2023:2.3
  SERIES Guinea [GIN] n=7
    2007:2.7148 2010:2.596 2012:2.4813 2014:2.4642 2016:2.359 2018:2.2009 2023:2.5
  SERIES Liberia [LBR] n=7
    2007:2.3142 2010:2.382 2012:2.4483 2014:2.62 2016:2.2039 2018:2.2292 2023:2.4
  SERIES Nigeria [NGA] n=7
    2007:2.3963 2010:2.5876 2012:2.4467 2014:2.8088 2016:2.6281 2018:2.5321 2023:2.6
  SERIES Sierra Leone [SLE] n=7
    2007:1.9544 2010:1.9704 2012:2.0791 2014:None 2016:2.0254 2018:2.078 2023:None
  SERIES Sub-Saharan Africa, unweighted average [SSF] n=7
    2007:2.3478 2010:2.4214 2012:2.4597 2014:2.4612 2016:2.47 2018:2.449 2023:2.5346
====================================================================================================
ID s2-macro-ranks | section 2 | type table | script analysis/s2/macro.py
TITLE Senegal's size, income and growth: global and Sub-Saharan Africa ranks
UNITS as stated in each row, ranks with 1 = best as stated | X None | Y None
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.PP.CD (GDP, PPP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.PP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.PCAP.CD (GDP per capita, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.PCAP.PP.CD (GDP per capita, PPP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.PP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD (GDP, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal ranks 20 of 46 in Sub-Saharan Africa on GDP per person at PPP (in the upper half of the region) and 17 of 46 on average real growth from 2005 to 2025 (in the upper half). Worldwide it ranks 160 of 195 on income per person.
NOTE N = economies with a value, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Levels are ranked in the latest year with near-complete coverage, because many economies have no 2025 figure yet. Average growth is compound growth of constant 2015 US$ GDP. Ties share the better rank.
  COLUMNS Measure | Year | Senegal | Sub-Saharan Africa (World Bank aggregate) | Global rank (of N) | Sub-Saharan Africa rank (of N) | Rank 1 means
  ROW GDP, billions of current US$ | 2024 | 32.2 | 1,989.9 | 109 of 200 | 14 of 46 | largest
  ROW GDP, PPP, billions of current international $ | 2024 | 94.3 | 7,127.9 | 102 of 195 | 14 of 46 | largest
  ROW GDP per capita, current US$ | 2024 | 1,739 | 1,543 | 168 of 200 | 20 of 46 | richest
  ROW GDP per capita, PPP, current international $ | 2024 | 5,097 | 5,526 | 160 of 195 | 20 of 46 | richest
  ROW Real GDP growth, average % a year | 2005-2025 | 4.4 | 3.5 | 45 of 183 | 17 of 46 | fastest
  ROW Real GDP per capita growth, average % a year | 2005-2025 | 1.7 | 0.8 | 89 of 183 | 21 of 46 | fastest
  ROW Real GDP growth, % | 2025 | 6.7 | 4.1 | 20 of 186 | 7 of 46 | fastest
====================================================================================================
ID s2-poverty-215 | section 2 | type line | script analysis/s2/poverty.py
TITLE Share of people living on less than $2.15 a day (2017 PPP), survey years
UNITS percent of population | X Survey year | Y Population below $2.15 a day (2017 PPP), %
SRC World Bank WDI Database Archives, version 202504, SI.POV.DDAY ($2.15 a day, 2017 PPP) | https://api.worldbank.org/v2/sources/57/country/all/series/SI.POV.DDAY/version/202504/time/all?format=json&per_page=30000 | 2026-11-07
SRC World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07
SRC World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 102, "global_n": 140, "regional": 7, "regional_n": 40, "year": 2021, "index": "Poverty headcount at $2.15 a day (2017 PPP)"}
PENDING ['G1.6']
TAKEAWAY At $2.15 a day (2017 PPP), 9.9% of Senegal's population was poor in 2021 (rank 102 of 140 worldwide and 7 of 40 in Sub-Saharan Africa, 1 = least poor), against 36.7% for Sub-Saharan Africa in 2019, the latest regional estimate in this series. The fall from 41.0% in 2011 to 9.2% in 2018 spans a change of survey, while on the same survey the rate went from 9.2% in 2018 to 9.9% in 2021.
NOTE This is the line in the course guidelines. It is the line WDI used Sep 2022 to May 2025, so these values come from the April 2025 WDI archive and will not be revised. Points are household survey years, so the gaps between them are long. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Sub-Saharan Africa is the World Bank regional estimate, which fills the years between surveys. Ranks (1 = least poor) use each economy's latest survey from 2015 on, World Bank aggregates excluded. The $3.00 a day (2021 PPP) line has its own chart. Which line leads is pending the professor's guidance on which poverty line she prefers.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=6
    2001:52.4 2005:41.1 2011:41.0 2017:None 2018:9.2 2021:9.9
  SERIES Côte d'Ivoire [CIV] n=6
    2002:29.1 2008:34.4 2015:33.4 2017:None 2018:11.5 2021:9.7
  SERIES Ghana [GHA] n=3
    2005:42.5 2012:25.7 2016:25.2
  SERIES Mali [MLI] n=6
    2001:57.2 2006:49.7 2009:48.2 2017:None 2018:15.2 2021:20.8
  SERIES Sub-Saharan Africa (World Bank regional estimate) [SSF] n=20
    2000:56.0 2001:55.0 2002:54.4 2003:53.2 2004:50.4 2005:48.7 2006:47.2 2007:46.0 2008:44.5 2009:43.9 2010:42.1 2011:41.0 2012:39.8 2013:38.9 2014:38.1 2015:38.2 2016:38.0 2017:37.5 2018:36.9 2019:36.7
====================================================================================================
ID s2-poverty-300 | section 2 | type line | script analysis/s2/poverty.py
TITLE Share of people living on less than $3.00 a day (2021 PPP), survey years
UNITS percent of population | X Survey year | Y Population below $3.00 a day (2021 PPP), %
SRC World Bank WDI, SI.POV.DDAY (poverty headcount at $3.00 a day (2021 PPP)) | https://api.worldbank.org/v2/en/indicator/SI.POV.DDAY?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank factsheet (5 Jun 2025), June 2025 Update to Global Poverty Lines | https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines | 2026-11-26
SRC World Bank WDI footnotes for SI.POV.DDAY (household survey behind each year) | https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json | 2026-11-07
SRC World Bank Microdata Library, Senegal EHCVM 2018-2019 study description | https://microdata.worldbank.org/catalog/4297 | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 114, "global_n": 151, "regional": 11, "regional_n": 44, "year": 2021, "index": "Poverty headcount at $3.00 a day (2021 PPP)"}
PENDING ['G1.6']
TAKEAWAY At $3.00 a day (2021 PPP), 17.9% of Senegal's population was poor in 2021 (rank 114 of 151 worldwide and 11 of 44 in Sub-Saharan Africa, 1 = least poor), against 46.2% for Sub-Saharan Africa that year. The fall from 53.3% in 2011 to 19.1% in 2018 spans a change of survey, while on the same survey the rate went from 19.1% in 2018 to 17.9% in 2021.
NOTE This is the current World Bank line, which replaced $2.15 a day (2017 PPP), shown as the main measure. Points are household survey years, so the gaps between them are long. Survey change: Senegal's 2011 figure comes from ESPS-II and its 2018 and 2021 figures from EHCVM, the harmonized household survey of the WAEMU countries, so the change between 2011 and 2018 mixes real change with a change of survey. The line is broken there. Côte d'Ivoire (ENV to EHCVM) and Mali (ELIM to EHCVM) switch in 2018 too. Senegal's earlier points also come from other surveys: ESAM-II (2001), ESPS-I (2005). Sub-Saharan Africa is the World Bank regional estimate, which fills the years between surveys. Ranks (1 = least poor) use each economy's latest survey from 2015 on, World Bank aggregates excluded. The $2.15 a day (2017 PPP) line has its own chart. Which line leads is pending the professor's guidance on which poverty line she prefers.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=6
    2001:63.9 2005:53.6 2011:53.3 2017:None 2018:19.1 2021:17.9
  SERIES Côte d'Ivoire [CIV] n=6
    2002:43.9 2008:47.0 2015:46.6 2017:None 2018:21.7 2021:20.8
  SERIES Ghana [GHA] n=3
    2005:60.9 2012:41.8 2016:39.0
  SERIES Mali [MLI] n=6
    2001:68.6 2006:64.0 2009:63.3 2017:None 2018:29.4 2021:36.1
  SERIES Sub-Saharan Africa (World Bank regional estimate) [SSF] n=25
    2000:62.4 2001:61.2 2002:60.8 2003:59.9 2004:56.9 2005:55.4 2006:54.3 2007:53.1 2008:51.9 2009:51.4 2010:49.4 2011:48.4 2012:47.2 2013:46.1 2014:45.3 2015:45.4 2016:45.1 2017:44.6 2018:44.1 2019:43.9 2020:46.0 2021:46.2 2022:45.6 2023:45.5 2024:45.0
====================================================================================================
ID s2-real-growth | section 2 | type line | script analysis/s2/macro.py
TITLE Real GDP growth, 2005-2025
UNITS percent change in GDP at constant prices | X Year | Y Real GDP growth, % per year
SRC World Bank WDI, NY.GDP.MKTP.KD.ZG (GDP growth, annual %) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.KD (GDP, constant 2015 US$, for average growth) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$, for average growth per person) | https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.KD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 45, "global_n": 183, "regional": 17, "regional_n": 46, "year": "2005-2025", "index": "Average real GDP growth"}
TAKEAWAY Senegal's real GDP grew 4.4% a year on average from 2005 to 2025, faster than Sub-Saharan Africa (3.5%), and it picked up from 3.5% a year over 2005-2015 to 5.4% over 2015-2025. Per person it was only 1.7% a year, because the population grew about 2.6% a year.
NOTE Annual change in GDP at constant prices. Average growth is compound growth of constant 2015 US$ GDP from 2005 to 2025. Sub-Saharan Africa is the World Bank aggregate. Ranks of average growth (1 = fastest) cover the 183 economies with GDP in both 2005 and 2025, World Bank aggregates excluded.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2005:4.3102 2006:2.3308 2007:2.8271 2008:3.7032 2009:2.7521 2010:3.3909 2011:1.3341 2012:4.003 2013:2.4124 2014:6.2241 2015:6.367 2016:6.3561 2017:7.4075 2018:6.2092 2019:4.6136 2020:1.3421 2021:6.544 2022:3.8504 2023:4.2574 2024:6.4622 2025:6.6823
  SERIES Côte d'Ivoire [CIV] n=21
    2005:0.9961 2006:2.8156 2007:1.1014 2008:4.7827 2009:3.6033 2010:6.848 2011:-5.3704 2012:7.6204 2013:10.7602 2014:9.372 2015:7.1949 2016:7.1728 2017:7.4108 2018:4.8431 2019:6.7214 2020:0.6997 2021:7.0625 2022:6.3999 2023:6.6 2024:6.0195 2025:6.5
  SERIES Ghana [GHA] n=21
    2005:5.9 2006:6.3999 2007:4.3468 2008:9.1498 2009:4.8445 2010:7.8997 2011:14.0471 2012:9.2928 2013:7.3125 2014:2.8562 2015:2.1208 2016:3.3735 2017:8.1289 2018:6.2001 2019:6.5078 2020:0.5139 2021:5.0765 2022:3.8048 2023:3.1401 2024:5.8475 2025:5.9544
  SERIES Mali [MLI] n=21
    2005:2.5384 2006:3.6896 2007:1.76 2008:3.6387 2009:5.4547 2010:5.5768 2011:2.9354 2012:-1.0724 2013:3.2907 2014:6.5026 2015:6.2389 2016:6.0051 2017:5.3755 2018:4.8678 2019:5.0 2020:-1.1691 2021:3.1009 2022:3.7032 2023:4.7639 2024:5.0165 2025:5.5995
  SERIES Benin [BEN] n=21
    2005:1.7132 2006:3.9437 2007:5.9863 2008:4.8966 2009:2.3193 2010:2.1141 2011:2.9638 2012:4.8112 2013:7.1914 2014:6.3577 2015:1.7782 2016:3.3397 2017:5.6716 2018:6.6973 2019:6.8657 2020:3.8488 2021:7.1555 2022:6.2529 2023:6.3528 2024:7.4531 2025:8.0741
  SERIES Burkina Faso [BFA] n=21
    2005:8.6619 2006:6.2532 2007:4.1114 2008:5.8 2009:2.962 2010:8.4463 2011:6.6226 2012:6.4527 2013:5.7926 2014:4.3268 2015:3.9212 2016:5.958 2017:6.2035 2018:6.6046 2019:5.8892 2020:2.0108 2021:6.9425 2022:1.6267 2023:3.0003 2024:4.834 2025:5.2946
  SERIES Guinea-Bissau [GNB] n=21
    2005:6.5598 2006:2.6665 2007:2.5598 2008:4.5246 2009:2.448 2010:5.6054 2011:8.085 2012:-1.7129 2013:3.2561 2014:0.9645 2015:6.1341 2016:5.4327 2017:4.6637 2018:3.7615 2019:5.3275 2020:2.8915 2021:5.0173 2022:5.4578 2023:4.6305 2024:4.4092 2025:5.8181
  SERIES Niger [NER] n=21
    2005:7.3319 2006:5.931 2007:3.1427 2008:7.7314 2009:1.9626 2010:8.5782 2011:2.3578 2012:10.5489 2013:5.3151 2014:6.6421 2015:4.3926 2016:4.2814 2017:5.532 2018:6.8946 2019:6.0788 2020:4.4548 2021:1.1152 2022:12.2215 2023:2.6352 2024:8.3233 2025:7.0078
  SERIES Togo [TGO] n=21
    2005:-4.6663 2006:2.6501 2007:-1.1751 2008:4.0356 2009:5.4538 2010:5.8543 2011:5.8233 2012:6.3027 2013:5.8243 2014:5.6332 2015:5.468 2016:4.2149 2017:4.0079 2018:4.7952 2019:4.9195 2020:2.159 2021:5.1356 2022:6.2944 2023:6.1976 2024:6.5265 2025:6.3103
  SERIES Cabo Verde [CPV] n=21
    2005:6.9125 2006:7.9838 2007:15.1707 2008:7.039 2009:-1.5036 2010:1.8364 2011:3.9247 2012:1.0836 2013:0.6321 2014:0.6967 2015:0.936 2016:4.2807 2017:4.5513 2018:3.707 2019:6.9478 2020:-20.8053 2021:7.0335 2022:15.8437 2023:4.7948 2024:6.9889 2025:6.297
  SERIES The Gambia [GMB] n=21
    2005:-2.3517 2006:-0.5556 2007:3.0432 2008:6.2559 2009:6.6657 2010:5.9083 2011:-8.1304 2012:5.2416 2013:2.8728 2014:-1.4074 2015:4.0581 2016:1.9434 2017:4.8226 2018:7.2349 2019:6.2221 2020:0.5915 2021:5.256 2022:5.493 2023:5.9168 2024:5.5513 2025:5.8931
  SERIES Guinea [GIN] n=21
    2005:2.9973 2006:1.1896 2007:6.8175 2008:4.133 2009:-1.1226 2010:4.8134 2011:5.6121 2012:5.9153 2013:3.9457 2014:3.6966 2015:3.8259 2016:10.8206 2017:10.3 2018:6.3585 2019:5.6169 2020:4.7046 2021:5.5823 2022:3.9724 2023:5.5417 2024:5.35 2025:7.4471
  SERIES Liberia [LBR] n=21
    2005:5.2812 2006:8.0439 2007:9.5353 2008:7.1457 2009:5.3005 2010:6.0998 2011:8.2008 2012:7.9938 2013:8.6873 2014:0.7014 2015:-0.0186 2016:-1.555 2017:2.4552 2018:1.1576 2019:-2.4673 2020:-2.9825 2021:4.9867 2022:4.8081 2023:4.6838 2024:4.0219 2025:5.0166
  SERIES Nigeria [NGA] n=21
    2005:6.4385 2006:6.0594 2007:6.5911 2008:6.7645 2009:8.0369 2010:8.0057 2011:5.3079 2012:4.2301 2013:6.6713 2014:6.3097 2015:2.6527 2016:-1.6169 2017:0.8059 2018:1.9228 2019:2.2084 2020:-6.3689 2021:1.1093 2022:4.3188 2023:3.3159 2024:4.0711 2025:4.0134
  SERIES Sierra Leone [SLE] n=21
    2005:4.3535 2006:4.2831 2007:3.7498 2008:3.6861 2009:1.5308 2010:6.3557 2011:8.1007 2012:10.5783 2013:14.6633 2014:-7.815 2015:-4.3633 2016:6.4374 2017:3.2079 2018:2.8939 2019:5.5027 2020:-1.2533 2021:5.8969 2022:5.3136 2023:5.71 2024:4.2932 2025:4.6087
  SERIES Sub-Saharan Africa [SSF] n=21
    2005:6.0095 2006:6.0495 2007:6.1597 2008:5.2002 2009:3.1473 2010:6.0665 2011:4.2921 2012:3.3283 2013:5.2745 2014:4.7271 2015:2.9334 2016:1.317 2017:2.5075 2018:2.7943 2019:2.5491 2020:-3.2921 2021:3.5819 2022:4.0337 2023:2.7145 2024:3.6161 2025:4.1393
====================================================================================================
ID s2-wgi-radar | section 2 | type radar | script analysis/s2/governance.py
TITLE Worldwide Governance Indicators, six dimensions, 2025
UNITS governance score, 0 (worst) to 100 (best) | X None | Y None
SRC World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07
SRC World Bank WDI release note, WDI Quarterly Update: July 2026 | https://datatopics.worldbank.org/world-development-indicators/release-note/jul-2026.html | 2026-11-26
SRC World Bank Worldwide Governance Indicators, Documentation page | https://www.worldbank.org/en/publication/worldwide-governance-indicators/documentation | 2026-11-26
SRC World Bank Worldwide Governance Indicators, 2025 methodology paper (December 2025) | https://www.worldbank.org/content/dam/sites/govindicators/doc/The%20Worldwide%20Governance%20Indicators%202025%20Methodology%20Revision.pdf | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
TAKEAWAY Senegal scores above the Sub-Saharan average on 6 of 6 dimensions in 2025, and above all three peers on Government Effectiveness and Control of Corruption. Its strongest regional ranks are Government Effectiveness and Control of Corruption (both 6 of 48) and its weakest is Political Stability (16 of 48).
NOTE The 0 to 100 governance score is a linear rescaling of the WGI estimate between fixed best and worst benchmarks. It is not a percentile. The World Bank no longer publishes percentile ranks, so our ranks come from the estimate, with 1 = best. The Sub-Saharan average is the unweighted mean of the 48 Sub-Saharan economies with a score, our calculation, because WGI has no regional aggregate. WGI publishes margins of error, so economies with close scores are not clearly different. Use the country menu to add other WAEMU or ECOWAS members.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=0
    
    values: [60.6714, 62.6917, 57.4731, 50.9674, 55.4562, 51.0706]
  SERIES Côte d'Ivoire [CIV] n=0
    
    values: [47.7631, 53.0716, 47.1405, 52.621, 50.0373, 42.5204]
  SERIES Ghana [GHA] n=0
    
    values: [64.3342, 67.1453, 55.0962, 52.3244, 58.6117, 45.795]
  SERIES Mali [MLI] n=0
    
    values: [34.7411, 21.8204, 24.3325, 41.5822, 39.0834, 29.0958]
  SERIES Benin [BEN] n=0
    
    values: [51.4714, 58.6236, 48.9197, 50.3956, 51.1166, 43.7809]
  SERIES Burkina Faso [BFA] n=0
    
    values: [35.6327, 34.0915, 36.1518, 44.628, 43.4762, 43.5076]
  SERIES Guinea-Bissau [GNB] n=0
    
    values: [37.9891, 56.3073, 22.2487, 34.2733, 37.7308, 19.8056]
  SERIES Niger [NER] n=0
    
    values: [36.7535, 34.6344, 34.6491, 42.3124, 40.0595, 33.175]
  SERIES Togo [TGO] n=0
    
    values: [38.7206, 50.7076, 35.2197, 47.3086, 48.292, 33.8187]
  SERIES Cabo Verde [CPV] n=0
    
    values: [73.8835, 80.6565, 62.8309, 55.6353, 66.1251, 66.3359]
  SERIES The Gambia [GMB] n=0
    
    values: [53.8982, 66.2269, 43.4965, 44.4021, 52.1175, 37.7401]
  SERIES Guinea [GIN] n=0
    
    values: [36.1347, 52.7835, 33.9471, 39.1202, 38.7267, 26.5568]
  SERIES Liberia [LBR] n=0
    
    values: [58.0366, 63.2106, 28.3631, 40.6, 44.636, 28.5906]
  SERIES Nigeria [NGA] n=0
    
    values: [45.5953, 35.1427, 33.6477, 44.3834, 42.9537, 26.5008]
  SERIES Sierra Leone [SLE] n=0
    
    values: [49.1622, 58.7858, 33.2977, 36.499, 44.7449, 32.2286]
  SERIES Sub-Saharan Africa, average of 48 economies [SSF] n=0
    
    values: [44.4063, 54.207, 38.1158, 43.2336, 45.4909, 34.0524]
  AXES Voice and Accountability | Political Stability | Government Effectiveness | Regulatory Quality | Rule of Law | Control of Corruption
  RSERIES Senegal [SEN] 60.6714 62.6917 57.4731 50.9674 55.4562 51.0706
  RSERIES Côte d'Ivoire [CIV] 47.7631 53.0716 47.1405 52.621 50.0373 42.5204
  RSERIES Ghana [GHA] 64.3342 67.1453 55.0962 52.3244 58.6117 45.795
  RSERIES Mali [MLI] 34.7411 21.8204 24.3325 41.5822 39.0834 29.0958
  RSERIES Benin [BEN] 51.4714 58.6236 48.9197 50.3956 51.1166 43.7809
  RSERIES Burkina Faso [BFA] 35.6327 34.0915 36.1518 44.628 43.4762 43.5076
  RSERIES Guinea-Bissau [GNB] 37.9891 56.3073 22.2487 34.2733 37.7308 19.8056
  RSERIES Niger [NER] 36.7535 34.6344 34.6491 42.3124 40.0595 33.175
  RSERIES Togo [TGO] 38.7206 50.7076 35.2197 47.3086 48.292 33.8187
  RSERIES Cabo Verde [CPV] 73.8835 80.6565 62.8309 55.6353 66.1251 66.3359
  RSERIES The Gambia [GMB] 53.8982 66.2269 43.4965 44.4021 52.1175 37.7401
  RSERIES Guinea [GIN] 36.1347 52.7835 33.9471 39.1202 38.7267 26.5568
  RSERIES Liberia [LBR] 58.0366 63.2106 28.3631 40.6 44.636 28.5906
  RSERIES Nigeria [NGA] 45.5953 35.1427 33.6477 44.3834 42.9537 26.5008
  RSERIES Sierra Leone [SLE] 49.1622 58.7858 33.2977 36.499 44.7449 32.2286
  RSERIES Sub-Saharan Africa, average of 48 economies [SSF] 44.4063 54.207 38.1158 43.2336 45.4909 34.0524
====================================================================================================
ID s2-wgi-ranks | section 2 | type table | script analysis/s2/governance.py
TITLE Senegal's WGI ranks worldwide and in Sub-Saharan Africa, 2025
UNITS estimate (about -2.5 to 2.5), score (0 to 100), ranks with 1 = best governance | X None | Y None
SRC World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
TAKEAWAY Senegal ranks 10 of 48 in Sub-Saharan Africa on Rule of Law and 119 of 215 worldwide in 2025. Its regional rank improved since 2005 on 4 of 6 dimensions.
NOTE Ranks are computed from the WGI estimate, 1 = best, ties share the better rank. N = economies with an estimate that year. The global N counts every economy WGI covers, including a few that are not World Bank economies, such as Taiwan, China. Sub-Saharan Africa = the 48 World Bank Sub-Saharan economies. Ranking on the 0 to 100 score gives the same ranks (0 differences). The Sub-Saharan average score is an unweighted mean, our calculation.
  COLUMNS Dimension | Senegal estimate | Senegal score (0-100) | Sub-Saharan average score | Global rank (of N) | Sub-Saharan Africa rank (of N) | Sub-Saharan rank in 2005 (of N) | Côte d'Ivoire, Sub-Saharan rank (of N) | Ghana, Sub-Saharan rank (of N) | Mali, Sub-Saharan rank (of N)
  ROW Voice and Accountability | 0.16 | 60.7 | 44.4 | 95 of 208 | 9 of 48 | 12 of 47 | 18 of 48 | 7 of 48 | 35 of 48
  ROW Political Stability | -0.17 | 62.7 | 54.2 | 137 of 215 | 16 of 48 | 19 of 47 | 29 of 48 | 9 of 48 | 48 of 48
  ROW Government Effectiveness | 0.25 | 57.5 | 38.1 | 89 of 213 | 6 of 48 | 10 of 47 | 12 of 48 | 7 of 48 | 41 of 48
  ROW Regulatory Quality | -0.26 | 51.0 | 43.2 | 124 of 213 | 10 of 48 | 8 of 47 | 8 of 48 | 9 of 48 | 30 of 48
  ROW Rule of Law | -0.19 | 55.5 | 45.5 | 119 of 215 | 10 of 48 | 7 of 47 | 17 of 48 | 8 of 48 | 34 of 48
  ROW Control of Corruption | 0.15 | 51.1 | 34.1 | 88 of 215 | 6 of 48 | 8 of 47 | 13 of 48 | 9 of 48 | 28 of 48
====================================================================================================
ID s2-wgi-rule-of-law | section 2 | type line | script analysis/s2/governance.py
TITLE WGI Rule of Law score, 2005-2025
UNITS governance score, 0 to 100 | X Year | Y Rule of Law score, 0 (worst) to 100 (best)
SRC World Bank Worldwide Governance Indicators, 2026 update (data to 2025), estimate and 0-100 score | https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx | 2026-11-07
SRC World Bank Worldwide Governance Indicators, Documentation page | https://www.worldbank.org/en/publication/worldwide-governance-indicators/documentation | 2026-11-26
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 119, "global_n": 215, "regional": 10, "regional_n": 48, "year": 2025, "index": "WGI Rule of Law"}
TAKEAWAY Senegal's Rule of Law score was 55.5 in 2025, against a Sub-Saharan average of 45.5. Its regional rank went from 7 of 47 in 2005 to 10 of 48 in 2025, with its best year in 2005 (7 of 47).
NOTE Rule of Law measures confidence in the rules of society: contract enforcement, property rights, the police and the courts. Score = linear rescaling of the WGI estimate, not a percentile. Regional ranks come from the estimate, with 1 = best. The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies with a score each year, our calculation. WGI publishes margins of error, so small year-to-year moves are usually not significant.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2005:58.307 2006:54.829 2007:55.6421 2008:54.6243 2009:53.6567 2010:52.9255 2011:52.9576 2012:55.1995 2013:55.1482 2014:56.3111 2015:56.1415 2016:57.4058 2017:56.5508 2018:56.3294 2019:56.9189 2020:57.0106 2021:56.1332 2022:56.3469 2023:55.6327 2024:55.0225 2025:55.4562
  SERIES Côte d'Ivoire [CIV] n=21
    2005:32.7283 2006:34.6259 2007:35.0737 2008:35.6286 2009:38.3734 2010:37.7776 2011:36.5442 2012:41.2085 2013:42.8851 2014:47.406 2015:47.2028 2016:47.5535 2017:47.299 2018:48.5735 2019:49.0178 2020:48.7148 2021:48.1722 2022:48.906 2023:49.0788 2024:49.4864 2025:50.0373
  SERIES Ghana [GHA] n=21
    2005:57.2225 2006:61.8718 2007:61.6559 2008:60.1596 2009:59.1801 2010:58.6943 2011:61.2391 2012:60.7156 2013:61.5305 2014:60.3496 2015:61.6218 2016:61.6966 2017:62.7864 2018:61.5383 2019:60.1547 2020:60.1655 2021:59.05 2022:58.2851 2023:58.5638 2024:59.6252 2025:58.6117
  SERIES Mali [MLI] n=21
    2005:55.3234 2006:54.9426 2007:57.0456 2008:53.1435 2009:53.7169 2010:52.3265 2011:51.5691 2012:46.703 2013:45.5699 2014:47.3234 2015:46.3389 2016:46.3518 2017:46.4848 2018:46.5691 2019:45.972 2020:44.9894 2021:44.3508 2022:41.9338 2023:41.7431 2024:40.9095 2025:39.0834
  SERIES Benin [BEN] n=21
    2005:52.6816 2006:54.203 2007:54.6749 2008:53.0642 2009:51.8079 2010:52.1836 2011:51.0988 2012:51.5633 2013:50.658 2014:50.7813 2015:51.8432 2016:52.3349 2017:52.3254 2018:51.3883 2019:51.9393 2020:51.7923 2021:51.7647 2022:50.0708 2023:51.0553 2024:50.6379 2025:51.1166
  SERIES Burkina Faso [BFA] n=21
    2005:50.342 2006:52.5649 2007:53.2072 2008:53.3876 2009:55.1906 2010:55.6769 2011:52.1369 2012:52.7152 2013:50.4815 2014:49.9172 2015:50.1596 2016:50.895 2017:51.5062 2018:52.0672 2019:51.905 2020:51.5142 2021:51.9098 2022:47.8434 2023:46.3166 2024:43.5888 2025:43.4762
  SERIES Guinea-Bissau [GNB] n=21
    2005:40.1015 2006:39.4346 2007:38.6659 2008:37.1845 2009:36.6753 2010:36.6782 2011:36.5003 2012:32.4757 2013:31.8631 2014:35.371 2015:37.162 2016:36.0782 2017:36.7974 2018:40.0101 2019:39.8422 2020:39.9339 2021:38.8629 2022:38.1035 2023:38.7895 2024:38.8913 2025:37.7308
  SERIES Niger [NER] n=21
    2005:47.7508 2006:48.2741 2007:48.0836 2008:47.3265 2009:48.0871 2010:48.5534 2011:49.9049 2012:46.6134 2013:46.6829 2014:47.0692 2015:49.1851 2016:49.3943 2017:49.6767 2018:49.226 2019:50.0064 2020:50.0359 2021:49.1249 2022:47.775 2023:45.2648 2024:42.0915 2025:40.0595
  SERIES Togo [TGO] n=21
    2005:39.3578 2006:42.525 2007:42.3072 2008:44.5781 2009:44.1671 2010:44.9476 2011:45.8251 2012:43.6435 2013:42.9331 2014:43.7883 2015:45.3479 2016:45.6992 2017:45.5655 2018:47.4047 2019:47.4101 2020:48.4422 2021:48.4169 2022:47.5123 2023:48.2725 2024:48.4529 2025:48.292
  SERIES Cabo Verde [CPV] n=21
    2005:67.9489 2006:71.193 2007:71.1659 2008:70.4897 2009:69.6585 2010:68.1031 2011:68.2699 2012:68.5362 2013:68.4182 2014:69.4332 2015:69.6437 2016:69.729 2017:70.1218 2018:70.5905 2019:70.9658 2020:69.7367 2021:66.8467 2022:66.7529 2023:66.5423 2024:66.6216 2025:66.1251
  SERIES The Gambia [GMB] n=21
    2005:51.0869 2006:52.1976 2007:53.009 2008:50.1349 2009:48.1927 2010:47.3463 2011:46.9539 2012:46.2758 2013:45.5261 2014:43.9756 2015:43.5122 2016:42.8059 2017:49.512 2018:51.2979 2019:51.882 2020:53.331 2021:52.6486 2022:52.7165 2023:53.3973 2024:53.1182 2025:52.1175
  SERIES Guinea [GIN] n=21
    2005:35.7337 2006:35.7847 2007:34.8368 2008:33.0345 2009:31.547 2010:33.7151 2011:34.3982 2012:34.8144 2013:34.1535 2014:33.9376 2015:38.8882 2016:39.7826 2017:39.8724 2018:40.3706 2019:40.4389 2020:40.2781 2021:41.8383 2022:40.8547 2023:40.1344 2024:39.4196 2025:38.7267
  SERIES Liberia [LBR] n=21
    2005:37.6718 2006:44.4875 2007:42.3862 2008:43.5041 2009:42.707 2010:43.5871 2011:43.8145 2012:44.409 2013:44.3615 2014:45.7917 2015:45.4603 2016:45.3334 2017:45.6314 2018:44.9551 2019:44.4652 2020:44.4645 2021:44.7973 2022:44.2303 2023:43.7601 2024:44.1024 2025:44.636
  SERIES Nigeria [NGA] n=21
    2005:36.9325 2006:39.7915 2007:40.9139 2008:41.5391 2009:41.5081 2010:39.6701 2011:40.5208 2012:40.1274 2013:38.5798 2014:39.3454 2015:42.1715 2016:43.7763 2017:45.4593 2018:45.0518 2019:45.0199 2020:44.6673 2021:43.3332 2022:41.889 2023:42.4752 2024:42.1713 2025:42.9537
  SERIES Sierra Leone [SLE] n=21
    2005:43.1171 2006:44.6662 2007:44.928 2008:44.7903 2009:45.1282 2010:45.226 2011:46.0591 2012:46.2664 2013:44.4549 2014:44.2062 2015:46.1187 2016:45.9706 2017:46.6254 2018:46.9536 2019:46.4223 2020:47.1511 2021:46.156 2022:45.6762 2023:44.4766 2024:44.4121 2025:44.7449
  SERIES Sub-Saharan Africa, unweighted average [SSF] n=21
    2005:46.4031 2006:47.3736 2007:47.5674 2008:47.2579 2009:46.8135 2010:46.7184 2011:46.3077 2012:46.3403 2013:45.5892 2014:46.2754 2015:46.7583 2016:46.8007 2017:47.0188 2018:46.9234 2019:46.839 2020:46.8907 2021:46.5873 2022:45.9789 2023:45.7876 2024:45.614 2025:45.4909
====================================================================================================
ID s3-baci-vs-wdi | section 3 | type line | script analysis/s3/data_quality.py
TITLE Three measures of Senegal's goods trade: BACI vs WDI, 2003 to 2024
UNITS billion current USD | X Year | Y Billion current US dollars
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, TM.VAL.MRCH.CD.WT (Merchandise imports, WTO basis) | https://api.worldbank.org/v2/en/indicator/TM.VAL.MRCH.CD.WT?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, TX.VAL.MRCH.CD.WT (Merchandise exports, WTO basis) | https://api.worldbank.org/v2/en/indicator/TX.VAL.MRCH.CD.WT?downloadformat=csv&source=2 | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (totals 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true | 2026-11-07
TAKEAWAY Senegal's trade has three official-looking sizes. In 2024 BACI puts imports at 14.2 billion USD against 11.4 billion in Senegal's customs data (24.4% higher), while exports differ less (6.8 vs 6.3 billion). So this section uses WDI for levels (openness, balances) and BACI only for shares (products, partners).
NOTE Gap = BACI / WDI minus 1. Over 2003 to 2023, BACI's Senegal imports were 30.8% to 56.1% above the WDI balance-of-payments figure (median 39.8%), and exports ranged from -16.9% to 26.8% (median 6.2%). BACI removes shipping and insurance from import values, so valuation alone would make BACI smaller than Senegal's CIF customs figure, not larger. The gap comes from partners reporting more shipped to Senegal than Senegal's customs record (the partner-by-partner breakdown, computed in partners.py, is in chart s3-import-partners). Goods landing in Dakar for inland neighbours, under-recorded imports and timing differences are possible reasons, not findings. Peers show the same pattern on imports over the same 2003 to 2023 window: median BACI vs BoP gaps Cote d'Ivoire 22.7% (from 2005), Ghana 10.6%, Mali 35.1%.
  SERIES Imports: BACI (partner-reconciled, FOB) [SEN] n=22
    2003:2.7014 2004:3.261 2005:4.0336 2006:4.1968 2007:5.6882 2008:7.3673 2009:5.5249 2010:6.1596 2011:7.3216 2012:7.9427 2013:7.8707 2014:7.9223 2015:7.4936 2016:7.5002 2017:9.3459 2018:10.4951 2019:10.607 2020:10.0179 2021:12.295 2022:14.1346 2023:14.6403 2024:14.1657
  SERIES Imports: WDI merchandise, customs basis (CIF) [SEN] n=23
    2003:2.391 2004:2.839 2005:3.498 2006:3.671 2007:4.871 2008:6.528 2009:4.713 2010:4.782 2011:5.909 2012:6.434 2013:6.552 2014:6.555 2015:5.595 2016:5.478 2017:6.729 2018:8.071 2019:8.144 2020:7.812 2021:9.699 2022:12.065 2023:11.879 2024:11.389 2025:11.947
  SERIES Imports: WDI balance of payments (FOB) [SEN] n=21
    2003:2.0642 2004:2.4924 2005:2.8856 2006:3.1954 2007:4.1592 2008:5.618 2009:4.1395 2010:4.0863 2011:5.1361 2012:5.6231 2013:5.8585 2014:5.7842 2015:4.9789 2016:4.8399 2017:5.9878 2018:7.2623 2019:7.3084 2020:6.9851 2021:8.4885 2022:10.8077 2023:10.841
  SERIES Exports: BACI (partner-reconciled, FOB) [SEN] n=22
    2003:1.1228 2004:1.2641 2005:1.4922 2006:1.3601 2007:1.7943 2008:2.2203 2009:2.1178 2010:2.2963 2011:3.0868 2012:3.3749 2013:2.8212 2014:2.9762 2015:3.0993 2016:3.4882 2017:4.1652 2018:4.8499 2019:4.8815 2020:4.4465 2021:5.6318 2022:7.001 2023:5.9853 2024:6.8276
  SERIES Exports: WDI merchandise, customs basis (FOB) [SEN] n=23
    2003:1.257 2004:1.509 2005:1.578 2006:1.594 2007:1.674 2008:2.17 2009:2.017 2010:2.161 2011:2.542 2012:2.532 2013:2.661 2014:2.75 2015:2.612 2016:2.64 2017:2.989 2018:3.623 2019:4.179 2020:3.929 2021:5.202 2022:5.71 2023:5.317 2024:6.31 2025:10.243
  SERIES Exports: WDI balance of payments (FOB) [SEN] n=21
    2003:1.2566 2004:1.5203 2005:1.5936 2006:1.6012 2007:1.6837 2008:2.2173 2009:2.1053 2010:2.1665 2011:2.6245 2012:2.746 2013:2.8801 2014:2.9827 2015:2.8233 2016:2.8746 2017:3.2857 2018:3.8661 2019:4.428 2020:4.1885 2021:5.4906 2022:5.9819 2023:5.5204
====================================================================================================
ID s3-commodity-shift | section 3 | type line | script analysis/s3/structure.py
TITLE Manufactures as a share of goods exports, Senegal vs peers, 2003 to 2024
UNITS percent of goods exports | X Year | Y Manufactures share of goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
TAKEAWAY Senegal's manufactures share of goods exports went from 40.6% in 2003 to 20.4% in 2024. Cote d'Ivoire: 26.1% to 18.7%. Ghana: 14.9% to 6.1%. Mali: 95.3% to 19.3%. Mali's 2003 figure is HS 52 (cotton) counted as a manufacture, see the note. Senegal remains more manufacturing-heavy than its peers but is drifting toward commodities.
NOTE Manufactures = HS chapters 28 to 46, 48 to 70, 72 to 73 and 82 to 97, the chapters that config/product_groups.csv (column commodity_or_manufacture) maps to UNCTAD's 'Manufactured goods (SITC 5 to 8 less 667 and 68)' at the HS2 chapter level. Primary commodities = the other chapters, HS 01 to 27, 47, 71, 74 to 76 and 78 to 81: food, fish, agricultural raw materials, fuels, ores and gold. The primary chapters numbered above HS 28 follow UNCTAD's groups: HS 47 as Agricultural raw materials (SITC 2 less 22, 27 and 28), HS 71 as Pearls, precious stones and non-monetary gold (SITC 667 + 971), and HS 74 to 76 and 78 to 81 as Ores and metals (SITC 27 + 28 + 68). Whole chapters are assigned, so cement (chapter 25, a manufacture in SITC) counts as a commodity and raw cotton (chapter 52, an agricultural raw material in SITC) as a manufacture. Exports only, BACI. Mali's 2003 value is an artefact of this rule: HS 52 (cotton, sub-group 'Textiles and clothing') was 84.1% of its 0.20 billion USD of recorded BACI exports that year and is counted as a manufacture, while HS 71 (gold) was 0.7% of its recorded exports in 2003 against 55.8% in 2024, so its early BACI exports are small and cotton-heavy.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=22
    2003:40.6354 2004:43.8331 2005:49.1803 2006:36.1192 2007:36.943 2008:37.2874 2009:35.6574 2010:29.3662 2011:30.8031 2012:31.8436 2013:26.7721 2014:27.4721 2015:24.0881 2016:22.428 2017:26.9083 2018:25.5351 2019:21.4074 2020:23.6041 2021:24.6329 2022:28.7751 2023:22.9762 2024:20.421
  SERIES Cote d'Ivoire [CIV] n=22
    2003:26.0563 2004:31.3305 2005:29.5582 2006:25.8002 2007:24.8827 2008:20.1419 2009:20.4351 2010:24.7839 2011:20.4461 2012:20.1552 2013:34.3772 2014:23.7223 2015:25.5552 2016:18.9513 2017:22.343 2018:18.8286 2019:19.8548 2020:19.4176 2021:22.2756 2022:22.9104 2023:21.7253 2024:18.6985
  SERIES Ghana [GHA] n=22
    2003:14.8643 2004:16.2757 2005:25.9177 2006:12.9975 2007:16.9993 2008:14.6198 2009:10.2938 2010:9.4116 2011:11.9342 2012:6.6695 2013:11.6755 2014:8.7447 2015:8.7565 2016:6.361 2017:6.1974 2018:4.7896 2019:6.2766 2020:5.641 2021:7.7505 2022:5.3104 2023:5.6455 2024:6.0658
  SERIES Mali [MLI] n=22
    2003:95.3349 2004:44.5673 2005:32.6429 2006:26.9289 2007:19.6354 2008:17.9372 2009:69.5898 2010:21.9508 2011:23.1644 2012:22.8077 2013:16.3652 2014:14.8202 2015:11.1767 2016:16.9272 2017:27.836 2018:18.2758 2019:11.7143 2020:8.4313 2021:4.0453 2022:8.6354 2023:7.9653 2024:19.3182
====================================================================================================
ID s3-composition-shift-table | section 3 | type table | script analysis/s3/structure.py
TITLE Twenty-year shift in Senegal's goods trade mix, 2003, 2013 and 2024
UNITS percent of goods exports or imports, and percentage-point change | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
SRC UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
TAKEAWAY Exports moved toward commodities: fuels plus other mining went from 13.0% of goods exports in 2003 to 53.6% in 2024, while Chemicals plus Manufacturing went from 41.1% to 22.3%. The import mix barely changed.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Fuels (HS 27) are split from the rest of Fuels and mining so the oil effect is visible. Services are in a separate chart (s3-services-share) because they come from the balance of payments.
  COLUMNS Flow | Product group | 2003, % | 2013, % | 2024, % | Change 2003 to 2024, points
  ROW Exports | Agriculture and food | 20.1 | 24.2 | 17.9 | -2.2
  ROW Exports | Fish | 25.8 | 15.2 | 6.2 | -19.6
  ROW Exports | Fuels (HS 27) | 8.2 | 6.7 | 31.0 | 22.9
  ROW Exports | Mining excluding fuels (gold, phosphates, cement, ores) | 4.8 | 25.3 | 22.6 | 17.8
  ROW Exports | Chemicals | 21.4 | 7.7 | 9.4 | -12.0
  ROW Exports | Manufacturing | 19.8 | 20.8 | 12.9 | -6.9
  ROW Exports | Other | 0.0 | 0.0 | 0.0 | -0.0
  ROW Imports | Agriculture and food | 26.8 | 22.3 | 19.1 | -7.6
  ROW Imports | Fish | 0.2 | 0.3 | 0.7 | 0.5
  ROW Imports | Fuels (HS 27) | 17.3 | 25.9 | 26.8 | 9.5
  ROW Imports | Mining excluding fuels (gold, phosphates, cement, ores) | 2.6 | 0.7 | 0.9 | -1.7
  ROW Imports | Chemicals | 8.9 | 8.0 | 6.3 | -2.7
  ROW Imports | Manufacturing | 44.1 | 42.9 | 46.2 | 2.0
  ROW Imports | Other | 0.0 | 0.0 | 0.0 | -0.0
====================================================================================================
ID s3-concentration-table | section 3 | type table | script analysis/s3/partners.py
TITLE Does Senegal depend on one or two partners? Concentration measures, 2024
UNITS HHI (0 to 1), percent shares, counts and ranks | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal does not depend on one or two partners: its top destination (Mali) took 19.2% of exports and the top two 34.2% in 2024, and its export HHI of 0.087 ranks 62 of 208 worldwide and 8 of 48 in Sub-Saharan Africa. Cote d'Ivoire: HHI 0.076, top partner Switzerland 21.2%. Ghana (2024 data incomplete): HHI 0.113, top partner Switzerland 26.7%. Mali (2024 data incomplete): HHI 0.155, top partner Uganda 28.6%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum of squared partner shares. Ranks: 1 = lowest HHI among World Bank economies with BACI flows that year (208 exporters and 208 importers in 2024, after dropping BACI codes that are not World Bank economies). Senegal's export HHI peaked at 0.105 in 2022 and was lowest at 0.055 in 2015. In 2023 Senegal's export HHI was 0.093, rank 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
  COLUMNS Economy | ISO3 | Year | Export HHI | Top export partner | Top-1 share of exports, % | Top-2 share of exports, % | Export partners (count) | Export HHI global rank (of N, 1 = most diversified) | Export HHI Sub-Saharan Africa rank (of N) | Import HHI | Top import source | Top-1 share of imports, % | Import partners (count) | Import HHI global rank (of N) | Import HHI Sub-Saharan Africa rank (of N)
  ROW Senegal | SEN | 2024 | 0.087 | Mali | 19.2 | 34.2 | 165 | 62 of 208 | 8 of 48 | 0.06 | China | 17.7 | 166 | 19 of 208 | 1 of 48
  ROW Cote d'Ivoire | CIV | 2024 | 0.076 | Switzerland | 21.2 | 32.0 | 152 | 48 of 208 | 7 of 48 | 0.062 | China | 16.7 | 195 | 24 of 208 | 3 of 48
  ROW Ghana (2024 data incomplete, see note) | GHA | 2024 | 0.113 | Switzerland | 26.7 | 39.1 | 125 | 95 of 208 | 17 of 48 | 0.247 | China | 48.3 | 113 | 180 of 208 | 41 of 48
  ROW Mali (2024 data incomplete, see note) | MLI | 2024 | 0.155 | Uganda | 28.6 | 45.7 | 107 | 131 of 208 | 27 of 48 | 0.154 | Cote d'Ivoire | 27.2 | 88 | 130 of 208 | 29 of 48
  ROW Median of ranked economies | - | 2024 | 0.126 | - | None | None | None | - | - | 0.125 | - | None | None | - | -
====================================================================================================
ID s3-current-account | section 3 | type line | script analysis/s3/openness.py
TITLE Current account balance, % of GDP, 2003 to 2023
UNITS percent of GDP | X Year | Y Current account balance, % of GDP
SRC World Bank WDI, BN.CAB.XOKA.GD.ZS (Current account balance, % of GDP) | https://api.worldbank.org/v2/en/indicator/BN.CAB.XOKA.GD.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BN.GSR.GNFS.CD (Net trade in goods and services, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.GNFS.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal ran a current account deficit in 21 of 21 years since 2003, averaging -8.6% of GDP, with the widest gap of -19.9% in 2022. In 2023 the current account deficit (19.8% of GDP) was smaller than the goods and services deficit (25.8%), so net income and transfers such as remittances offset part of the trade gap.
NOTE Current account = net exports of goods and services + net primary income + net secondary income (transfers, including migrant remittances) (class, Sep 8). WDI BN.CAB.XOKA.GD.ZS. The goods and services balance quoted in the takeaway is WDI BN.GSR.GNFS.CD over WDI GDP, the World Bank GDP used for every share of GDP on this site. Senegal's series ends in 2023. No Sub-Saharan Africa aggregate exists for this series.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2003:-4.9897 2004:-5.0745 2005:-6.1415 2006:-7.3687 2007:-9.3791 2008:-11.2221 2009:-5.3092 2010:-3.6565 2011:-6.4453 2012:-8.6519 2013:-8.1923 2014:-6.8029 2015:-5.3162 2016:-4.1788 2017:-7.2801 2018:-9.5829 2019:-8.1095 2020:-10.8532 2021:-12.09 2022:-19.9486 2023:-19.7803
  SERIES Cote d'Ivoire [CIV] n=20
    2005:0.1651 2006:1.8962 2007:-0.4841 2008:1.3304 2009:4.7927 2010:1.331 2011:7.2661 2012:-0.883 2013:-1.4801 2014:1.0456 2015:-0.4395 2016:-0.8558 2017:-1.9978 2018:-3.9036 2019:-2.2338 2020:-3.1324 2021:-3.9483 2022:-7.6052 2023:-8.05 2024:-4.4681
  SERIES Ghana [GHA] n=23
    2003:1.3322 2004:-6.6452 2005:-10.2806 2006:-5.0566 2007:-9.5813 2008:-11.6022 2009:-7.2831 2010:-8.5327 2011:-9.0026 2012:-11.9009 2013:-9.0762 2014:-6.7569 2015:-5.7116 2016:-5.0442 2017:-3.3164 2018:-3.0399 2019:-2.727 2020:-3.0482 2021:-2.8206 2022:-2.3313 2023:-0.9119 2024:1.9192 2025:8.2242
  SERIES Mali [MLI] n=22
    2003:-4.8448 2004:-6.3169 2005:-5.8943 2006:-2.6638 2007:-5.9996 2008:-9.315 2009:-5.4092 2010:-9.3708 2011:-4.2535 2012:-1.8428 2013:-2.3801 2014:-3.9618 2015:-4.4773 2016:-6.067 2017:-6.6249 2018:-4.1057 2019:-6.2935 2020:-1.8343 2021:-6.3851 2022:-6.5458 2023:-6.499 2024:-4.3297
====================================================================================================
ID s3-export-destinations-blocs | section 3 | type stacked_bar | script analysis/s3/partners.py
TITLE Senegal's goods exports by destination bloc, 2003 to 2024
UNITS percent of goods exports | X Year | Y Share of Senegal's goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY In 2024, 25.9% of Senegal's goods exports went to WAEMU partners and 33.3% to ECOWAS as a whole, against 33.7% in 2003. Imports are the mirror image: only 5.5% of imports came from ECOWAS in 2024.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. WAEMU = the seven other members of the West African Economic and Monetary Union (config/peers.json, BCEAO). ECOWAS uses membership as of the data years, so Burkina Faso, Mali and Niger count as ECOWAS members through 2024 (they left on 29 January 2025, after the last BACI year). Sub-Saharan Africa follows the World Bank region list.
  SERIES WAEMU (customs and monetary union) [SEN] n=22
    2003:25.5623 2004:28.8893 2005:26.2867 2006:30.07 2007:34.6977 2008:34.5043 2009:29.2831 2010:35.5556 2011:29.1747 2012:30.4272 2013:26.4144 2014:26.2509 2015:24.3013 2016:31.5271 2017:30.9449 2018:30.5689 2019:30.4671 2020:31.4272 2021:28.2522 2022:27.3484 2023:30.993 2024:25.9333
  SERIES Other ECOWAS members (membership as of the data years) [SEN] n=22
    2003:8.1411 2004:9.8201 2005:9.1892 2006:10.4785 2007:9.5732 2008:9.0727 2009:9.8936 2010:9.1905 2011:10.0114 2012:10.5308 2013:10.5351 2014:8.575 2015:16.548 2016:6.8197 2017:7.0612 2018:6.641 2019:5.9891 2020:7.4733 2021:6.7218 2022:6.6263 2023:7.2966 2024:7.3976
  SERIES Other Sub-Saharan Africa [SEN] n=22
    2003:5.8534 2004:5.8224 2005:9.222 2006:6.7887 2007:7.6796 2008:10.9624 2009:9.0652 2010:10.1736 2011:9.0815 2012:7.6033 2013:10.4703 2014:9.1451 2015:7.435 2016:8.158 2017:5.1415 2018:4.0308 2019:4.3593 2020:4.6097 2021:4.019 2022:3.2169 2023:3.3308 2024:2.4497
  SERIES Rest of the world [SEN] n=22
    2003:60.4432 2004:55.4681 2005:55.3021 2006:52.6628 2007:48.0495 2008:45.4606 2009:51.7581 2010:45.0802 2011:51.7323 2012:51.4387 2013:52.5802 2014:56.029 2015:51.7157 2016:53.4952 2017:56.8523 2018:58.7594 2019:59.1845 2020:56.4898 2021:61.007 2022:62.8084 2023:58.3795 2024:64.2193
====================================================================================================
ID s3-export-partners | section 3 | type bar | script analysis/s3/partners.py
TITLE Where Senegal's exports go: top 10 destinations in 2024, share of goods exports
UNITS percent of goods exports | X Partner (ranked by BACI exports in the latest year) | Y Share of Senegal's goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (exports by partner 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&flowCode=X&cmdCode=TOTAL&includeDesc=true | 2026-11-07
TAKEAWAY The top 10 destinations took 73.3% of Senegal's goods exports in 2024. Mali led with 19.2% (vs 15.0% in 2013), then China with 15.0% (vs 1.4%).
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. The third series is Senegal's own customs report to UN Comtrade for 2024, which also books 5.7% of exports as 'bunkers' (fuel sold to foreign ships and planes), a category no partner records as an import. Six of the ten markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), precious stones and metals (mostly gold) for Switzerland (93%) and Australia (98%), and fish, crustaceans and molluscs for Côte d'Ivoire (64%).
  SERIES BACI 2024 [SEN] n=10
    Mali:19.195 China:15.046 India:9.8647 Switzerland:8.8081 Spain:4.3086 USA:4.1447 Gambia:3.884 Australia:2.9497 Guinea:2.761 Côte d'Ivoire:2.2999
    x_iso3: ["MLI", "CHN", "IND", "CHE", "ESP", "USA", "GMB", "AUS", "GIN", "CIV"]
  SERIES BACI 2013 [SEN] n=10
    Mali:15.0443 China:1.3995 India:4.8433 Switzerland:11.504 Spain:3.0083 USA:1.1402 Gambia:3.6303 Australia:0.0139 Guinea:4.0986 Côte d'Ivoire:3.5616
    x_iso3: ["MLI", "CHN", "IND", "CHE", "ESP", "USA", "GMB", "AUS", "GIN", "CIV"]
  SERIES Senegal's own report 2024 (Comtrade) [SEN] n=10
    Mali:20.7703 China:11.3599 India:9.2127 Switzerland:12.0463 Spain:3.958 USA:3.4738 Gambia:2.7076 Australia:2.304 Guinea:2.9872 Côte d'Ivoire:2.7209
    x_iso3: ["MLI", "CHN", "IND", "CHE", "ESP", "USA", "GMB", "AUS", "GIN", "CIV"]
====================================================================================================
ID s3-export-structure | section 3 | type stacked_bar | script analysis/s3/structure.py
TITLE What Senegal exports: goods export shares by broad product group, 2003 to 2024
UNITS percent of goods exports | X Year | Y Share of goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
SRC UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
TAKEAWAY Fuels and mining rose from 13.0% of goods exports in 2003 to 53.6% in 2024, with fuels alone (HS 27) going from 8.2% to 31.0%. Chemicals (led by inorganic and organic chemicals) fell from 21.4% to 9.4%, and fish from 25.8% to 6.2%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Total goods exports in 2024: 6.8 billion USD (BACI).
OTHER {"year_slider": false}
  SERIES Agriculture and food [SEN] n=22
    2003:20.0834 2004:17.4446 2005:16.2982 2006:20.8616 2007:20.6897 2008:13.3948 2009:19.1543 2010:19.0106 2011:21.1018 2012:14.7043 2013:24.1562 2014:22.6626 2015:22.0101 2016:19.4656 2017:19.0047 2018:17.4922 2019:20.8462 2020:20.3651 2021:22.8325 2022:15.8481 2023:18.8476 2024:17.9167
  SERIES Fish [SEN] n=22
    2003:25.7747 2004:21.8672 2005:18.1575 2006:19.7199 2007:19.058 2008:14.1101 2009:15.2489 2010:12.4666 2011:14.4096 2012:13.5063 2013:15.2406 2014:14.9538 2015:14.1169 2016:14.9318 2017:13.2925 2018:12.3245 2019:11.408 2020:10.6561 2021:8.9498 2022:7.0354 2023:8.588 2024:6.1807
  SERIES Fuels and mining [SEN] n=22
    2003:12.9514 2004:16.2005 2005:15.7452 2006:21.4377 2007:21.2824 2008:33.7777 2009:29.0357 2010:37.8207 2011:32.0319 2012:38.2953 2013:31.982 2014:33.3721 2015:38.4232 2016:42.0739 2017:39.3591 2018:43.1687 2019:45.1932 2020:44.2301 2021:41.9775 2022:46.5046 2023:47.4454 2024:53.589
  SERIES Chemicals [SEN] n=22
    2003:21.3565 2004:25.134 2005:24.6553 2006:14.144 2007:14.0162 2008:14.4628 2009:14.4427 2010:11.8029 2011:14.3841 2012:13.7023 2013:7.7386 2014:10.7844 2015:9.2143 2016:10.6756 2017:14.9201 2018:14.0644 2019:11.2361 2020:10.6425 2021:12.5099 2022:18.3694 2023:11.3766 2024:9.3742
  SERIES Manufacturing [SEN] n=22
    2003:19.7854 2004:19.2622 2005:25.0961 2006:23.7759 2007:24.8972 2008:24.1674 2009:22.0688 2010:18.8506 2011:18.0025 2012:19.7585 2013:20.8457 2014:18.1843 2015:16.2045 2016:12.8223 2017:13.3796 2018:12.9265 2019:11.2859 2020:14.0892 2021:13.5631 2022:12.2172 2023:13.7035 2024:12.9102
  SERIES Other [SEN] n=22
    2003:0.0485 2004:0.0916 2005:0.0476 2006:0.061 2007:0.0564 2008:0.0872 2009:0.0496 2010:0.0485 2011:0.0701 2012:0.0333 2013:0.0369 2014:0.0428 2015:0.0311 2016:0.0308 2017:0.0441 2018:0.0238 2019:0.0306 2020:0.017 2021:0.1672 2022:0.0252 2023:0.0388 2024:0.0292
====================================================================================================
ID s3-exports-imports-gdp | section 3 | type line | script analysis/s3/openness.py
TITLE Exports and imports of goods and services, % of GDP, 2003 to 2025
UNITS percent of GDP | X Year | Y % of GDP
SRC World Bank WDI, NE.EXP.GNFS.ZS (Exports of goods and services, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.EXP.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NE.IMP.GNFS.ZS (Imports of goods and services, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.IMP.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY In 2025 Senegal imported 38.6% of GDP and exported 32.5%, a gap of 6.1 points of GDP. Senegal's openness is import-heavy.
NOTE National-accounts exports and imports of goods and services over GDP, current prices (WDI NE.EXP.GNFS.ZS and NE.IMP.GNFS.ZS). The gap between the two lines is the trade deficit in goods and services as a share of GDP.
  SERIES Senegal: exports [SEN] n=23
    2003:18.218 2004:19.1017 2005:19.8066 2006:19.2521 2007:20.5544 2008:20.8463 2009:19.3939 2010:19.9812 2011:21.3035 2012:22.4744 2013:22.3497 2014:21.7783 2015:22.6772 2016:21.5609 2017:21.963 2018:22.9491 2019:24.9831 2020:20.7006 2021:24.6396 2022:26.6992 2023:23.1065 2024:25.4821 2025:32.4879
  SERIES Senegal: imports [SEN] n=23
    2003:32.6032 2004:34.5575 2005:35.0966 2006:34.8842 2007:38.7169 2008:41.9155 2009:32.9134 2010:32.4766 2011:36.2733 2012:39.5009 2013:38.277 2014:36.6642 2015:35.4331 2016:32.5473 2017:35.8535 2018:38.8407 2019:39.2531 2020:39.3463 2021:44.7364 2022:52.6983 2023:48.4878 2024:42.7542 2025:38.5808
  SERIES Sub-Saharan Africa: exports [SSF] n=23
    2003:26.1389 2004:26.3546 2005:27.5647 2006:27.7607 2007:29.3093 2008:31.2964 2009:25.7273 2010:27.3973 2011:29.2468 2012:27.4944 2013:25.5749 2014:24.0438 2015:21.4247 2016:21.8517 2017:23.5032 2018:24.4669 2019:20.7401 2020:19.291 2021:22.9238 2022:24.4095 2023:24.894 2024:28.0149 2025:27.8582
  SERIES Sub-Saharan Africa: imports [SSF] n=23
    2003:25.4755 2004:25.7773 2005:26.0591 2006:25.6327 2007:27.7434 2008:29.7305 2009:27.4128 2010:26.5462 2011:27.7745 2012:27.9721 2013:27.5358 2014:26.2594 2015:25.574 2016:25.0384 2017:25.1142 2018:25.3731 2019:21.775 2020:20.1387 2021:22.3005 2022:24.7721 2023:26.3316 2024:28.6331 2025:27.878
====================================================================================================
ID s3-fuel-export-share | section 3 | type line | script analysis/s3/structure.py
TITLE Fuels in Senegal's exports: BACI 2003 to 2024 and Senegal's own report to 2025
UNITS percent of goods exports | X Year | Y Share of total goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (totals 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true | 2026-11-07
TAKEAWAY Fuels were 8.2% of Senegal's goods exports in 2003 and 18.7% in 2023, then 31.0% in 2024 as crude exports began (0.92 billion USD, 13.5% of exports). In Senegal's own 2025 report fuels reached 43.2% of exports and crude alone 26.4%.
NOTE BACI (solid) is CEPII's reconciliation of partner reports, FOB, HS 2002. The Comtrade lines (dashed) are Senegal's own customs report in HS 2022, exports FOB, from the keyless public preview, and are not in BACI yet. The two sources overlap in 2023 and 2024 and differ by a few points. In 2023, refined products (HS 2710) were 96.9% of Senegal's fuel exports. Crude (HS 2709) jumps in 2024.
  SERIES All fuels (HS 27), BACI [SEN] n=22
    2003:8.15 2004:10.071 2005:9.524 2006:13.667 2007:13.139 2008:22.695 2009:9.861 2010:18.186 2011:13.884 2012:12.659 2013:6.723 2014:8.864 2015:13.812 2016:15.666 2017:15.489 2018:18.082 2019:18.477 2020:16.141 2021:13.89 2022:17.99 2023:18.709 2024:31.036
  SERIES Crude oil (HS 2709), BACI [SEN] n=22
    2003:1.833 2004:1.635 2005:2.094 2006:1.837 2007:0.0 2008:0.0 2009:0.0 2010:0.0 2011:0.005 2012:0.002 2013:0.004 2014:0.004 2015:0.137 2016:0.211 2017:0.21 2018:0.517 2019:0.688 2020:0.156 2021:0.311 2022:0.381 2023:0.293 2024:13.454
  SERIES All fuels (HS 27), Comtrade, Senegal's own report [SEN] n=2
    2024:32.711 2025:43.23
    dash: "dash"
  SERIES Crude oil (HS 2709), Comtrade, Senegal's own report [SEN] n=3
    2023:0.495 2024:12.105 2025:26.374
    dash: "dash"
====================================================================================================
ID s3-fuel-exports-comtrade | section 3 | type stacked_bar | script analysis/s3/structure.py
TITLE Senegal's reported fuel exports by product, 2023 to 2025 (Senegal's own Comtrade report)
UNITS billion current USD | X Year | Y Billion current US dollars, FOB
SRC UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (HS 2709, 2710, 2711 exports 2023) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2023&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), May 2026 | https://www.ansd.sn/sites/default/files/2026-07/BMSCE_MAI_2026.pdf | 2026-11-09
TAKEAWAY Crude oil exports went from 0.76 billion USD in 2024 to 2.63 billion in 2025. Petroleum gas (HS 2711) rose from 0.01 billion in 2024 to 0.21 billion in 2025, the year ANSD's monthly bulletin first records LNG exports (May 2025). Refined products stayed near 1.46 billion.
NOTE Senegal as reporter, UN Comtrade keyless public preview, HS 2022, exports FOB. This is the only source with 2025 so far and it is Senegal's own customs report, not the partner-reconciled BACI figure. 2025 crude shipments: 5.12 million tonnes. Petroleum gas (HS 2711) is not a new heading in 2025: Senegal's report shows 6.9 million dollars in 2023 and 11.0 million in 2024, and in BACI 2024 one six-digit line, HS 271113, was 99.98% of the heading. What is new in 2025 is LNG: ANSD's monthly trade bulletin first records LNG exports in May 2025 (9.0 billion FCFA, 36 thousand tonnes).
  SERIES Crude oil (HS 2709) [SEN] n=3
    2023:0.0263 2024:0.7639 2025:2.6306
  SERIES Refined petroleum products (HS 2710) [SEN] n=3
    2023:1.1019 2024:1.2788 2025:1.4604
  SERIES Petroleum gas (HS 2711) [SEN] n=3
    2023:0.0069 2024:0.011 2025:0.2086
====================================================================================================
ID s3-goods-balance-peers | section 3 | type line | script analysis/s3/balances.py
TITLE Goods trade balance, % of GDP, Senegal vs peers, 2003 onward
UNITS percent of GDP | X Year | Y Net trade in goods, % of GDP (negative = deficit)
SRC World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal's goods balance was -17.3% of GDP in 2023, the largest deficit of the four economies. Cote d'Ivoire: 6.3% in 2024 (surplus). Ghana: 12.1% in 2025 (surplus). Mali: 0.0% in 2024 (roughly balanced). As a share of GDP Senegal's deficit was widest in 2008, at -20.2%.
NOTE Net trade in goods (BoP, WDI BN.GSR.MRCH.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Cote d'Ivoire's BoP series starts in 2005.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2003:-9.2098 2004:-9.6462 2005:-11.736 2006:-13.6279 2007:-17.6893 2008:-20.1774 2009:-12.5986 2010:-11.9096 2011:-14.0992 2012:-16.2909 2013:-15.7431 2014:-14.1508 2015:-12.1272 2016:-10.3222 2017:-12.8885 2018:-14.6916 2019:-12.3071 2020:-11.4006 2021:-10.8935 2022:-17.3694 2023:-17.3329
  SERIES Cote d'Ivoire [CIV] n=20
    2005:10.3723 2006:12.4811 2007:9.0906 2008:9.9266 2009:12.6122 2010:10.3764 2011:16.2871 2012:8.4472 2013:7.0041 2014:7.9399 2015:6.9187 2016:6.3368 2017:6.4257 2018:3.7638 2019:5.2189 2020:4.7315 2021:4.1943 2022:1.5152 2023:2.168 2024:6.2623
  SERIES Ghana [GHA] n=23
    2003:-8.7814 2004:-17.9342 2005:-23.6874 2006:-14.4936 2007:-15.6842 2008:-17.4298 2009:-8.4709 2010:-9.1995 2011:-7.7595 2012:-10.2027 2013:-6.1234 2014:-2.5298 2015:-6.3594 2016:-3.1585 2017:1.9658 2018:2.6891 2019:3.3017 2020:2.9182 2021:1.3819 2022:3.3475 2023:2.1196 2024:4.5303 2025:12.0794
  SERIES Mali [MLI] n=22
    2003:-1.0293 2004:-1.7673 2005:-1.9213 2006:0.9394 2007:-2.9813 2008:-5.5611 2009:-1.7353 2010:-5.2339 2011:-2.1568 2012:0.7548 2013:-1.5789 2014:-2.9795 2015:-3.0533 2016:-3.4476 2017:-3.8525 2018:-1.8792 2019:-3.1137 2020:2.435 2021:-1.327 2022:-0.9581 2023:-0.3013 2024:-0.0448
====================================================================================================
ID s3-goods-balance | section 3 | type line | script analysis/s3/balances.py
TITLE Senegal's goods trade: exports, imports and balance, 2003 to 2023
UNITS billion current USD | X Year | Y Billion current US dollars
SRC World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BM.GSR.MRCH.CD (Goods imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BN.GSR.MRCH.CD (Net trade in goods, BoP) | https://api.worldbank.org/v2/en/indicator/BN.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal has run a goods deficit in every one of the 21 years shown. In 2023 goods exports were 5.5 billion dollars against imports of 10.8 billion, a gap of 5.3 billion or 17.3% of GDP. Exports grew 4.4 times since 2003 and imports 5.3 times.
NOTE Balance-of-payments basis, both flows FOB (WDI BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD). Senegal's BoP series end in 2023. Goods trade is recorded at customs and measured well (class, Sep 8). These official levels are lower than CEPII BACI's partner-reported import values, see the data-quality chart. The deficit was widest in dollars in 2023 (5.3 billion) and widest as a share of GDP in 2008 (20.2% of GDP, shown in s3-goods-balance-peers).
  SERIES Goods exports [SEN] n=21
    2003:1.2566 2004:1.5203 2005:1.5936 2006:1.6012 2007:1.6837 2008:2.2173 2009:2.1053 2010:2.1665 2011:2.6245 2012:2.746 2013:2.8801 2014:2.9827 2015:2.8233 2016:2.8746 2017:3.2857 2018:3.8661 2019:4.428 2020:4.1885 2021:5.4906 2022:5.9819 2023:5.5204
  SERIES Goods imports [SEN] n=21
    2003:2.0642 2004:2.4924 2005:2.8856 2006:3.1954 2007:4.1592 2008:5.618 2009:4.1395 2010:4.0863 2011:5.1361 2012:5.6231 2013:5.8585 2014:5.7842 2015:4.9789 2016:4.8399 2017:5.9878 2018:7.2623 2019:7.3084 2020:6.9851 2021:8.4885 2022:10.8077 2023:10.841
  SERIES Goods balance (exports minus imports) [SEN] n=21
    2003:-0.8076 2004:-0.972 2005:-1.292 2006:-1.5942 2007:-2.4755 2008:-3.4007 2009:-2.0342 2010:-1.92 2011:-2.5117 2012:-2.8771 2013:-2.9784 2014:-2.8015 2015:-2.1556 2016:-1.9654 2017:-2.7021 2018:-3.3962 2019:-2.8804 2020:-2.7966 2021:-2.998 2022:-4.8258 2023:-5.3206
====================================================================================================
ID s3-import-partners | section 3 | type bar | script analysis/s3/partners.py
TITLE Where Senegal's imports come from: top 10 sources in 2024, share of goods imports
UNITS percent of goods imports | X Partner (ranked by BACI imports in the latest year) | Y Share of Senegal's goods imports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (imports by partner 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&flowCode=M&cmdCode=TOTAL&includeDesc=true | 2026-11-07
TAKEAWAY The top 10 sources supplied 59.9% of imports in 2024. China led with 17.7% (vs 9.2% in 2013), then France with 9.1%. China is 17.7% of imports in BACI but 11.8% in Senegal's own report (2.51 vs 1.35 billion USD). The largest single piece of the gap between BACI and Senegal's own 2024 import report is China: 1.16 of the 2.78 billion USD total, or 42%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. BACI import values come mostly from partners' export reports and exceed Senegal's customs figures (see the data-quality chart). The third series is Senegal's own 2024 report to UN Comtrade (imports CIF), so shares, not levels, are the fair comparison. Five of the ten sources shown sell mostly one product group (2024, share of imports from that partner): mineral fuels and oils for Russian Federation (86%), Belgium (69%), United Arab Emirates (65%), Nigeria (94%) and Nicaragua (98%). China, the largest, is spread across products: machinery and electrical equipment 23% and textiles and clothing 14% of imports from it.
  SERIES BACI 2024 [SEN] n=10
    China:17.7188 France:9.1272 Russian Federation:6.7201 India:4.8684 Belgium:4.5601 United Arab Emirates:4.5548 Nigeria:3.3036 Spain:3.1806 Türkiye:3.1726 Nicaragua:2.7061
    x_iso3: ["CHN", "FRA", "RUS", "IND", "BEL", "ARE", "NGA", "ESP", "TUR", "NIC"]
  SERIES BACI 2013 [SEN] n=10
    China:9.2333 France:13.1711 Russian Federation:0.8694 India:6.1285 Belgium:3.2652 United Arab Emirates:1.312 Nigeria:8.9776 Spain:4.3421 Türkiye:2.5759 Nicaragua:0.0007
    x_iso3: ["CHN", "FRA", "RUS", "IND", "BEL", "ARE", "NGA", "ESP", "TUR", "NIC"]
  SERIES Senegal's own report 2024 (Comtrade) [SEN] n=10
    China:11.8127 France:9.8909 Russian Federation:8.3585 India:4.5846 Belgium:5.5911 United Arab Emirates:5.6676 Nigeria:4.5394 Spain:2.6754 Türkiye:3.286 Nicaragua:3.3165
    x_iso3: ["CHN", "FRA", "RUS", "IND", "BEL", "ARE", "NGA", "ESP", "TUR", "NIC"]
====================================================================================================
ID s3-import-structure | section 3 | type stacked_bar | script analysis/s3/structure.py
TITLE What Senegal imports: goods import shares by broad product group, 2003 to 2024
UNITS percent of goods imports | X Year | Y Share of goods imports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
SRC UNCTADstat product groups, SITC Rev. 3 (basis of the commodity vs manufacture split, HS2 approximation) | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
TAKEAWAY Imports are dominated by manufactures: Manufacturing plus Chemicals were 52.4% of goods imports in 2024, with Agriculture and food at 19.1% and Fuels and mining at 27.7%. The mix has been stable since 2003, when manufactures plus chemicals were 53.1%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import values are built mainly from partners' export reports and sit well above Senegal's official customs figures (see the data-quality chart). Shares are more reliable than levels. Total goods imports in 2024: 14.2 billion USD (BACI).
  SERIES Agriculture and food [SEN] n=22
    2003:26.7519 2004:25.136 2005:26.1407 2006:21.581 2007:22.6238 2008:23.5146 2009:21.5472 2010:19.5574 2011:21.225 2012:22.0063 2013:22.2884 2014:21.3948 2015:20.8318 2016:21.2562 2017:21.4827 2018:19.0048 2019:17.4708 2020:21.5006 2021:19.2495 2022:18.5649 2023:19.3373 2024:19.1087
  SERIES Fish [SEN] n=22
    2003:0.1921 2004:0.1544 2005:0.7947 2006:0.1169 2007:0.1337 2008:0.0484 2009:0.0364 2010:0.1096 2011:0.3253 2012:0.2466 2013:0.3 2014:0.317 2015:0.3091 2016:0.32 2017:0.3995 2018:0.8007 2019:0.5882 2020:0.6308 2021:0.5548 2022:0.4533 2023:0.5108 2024:0.7309
  SERIES Fuels and mining [SEN] n=22
    2003:19.947 2004:19.6107 2005:22.298 2006:24.2214 2007:27.8239 2008:28.2587 2009:25.0833 2010:35.0721 2011:29.145 2012:29.7228 2013:26.5395 2014:26.1548 2015:23.234 2016:19.786 2017:22.2984 2018:27.8154 2019:24.9665 2020:21.6349 2021:25.444 2022:28.4311 2023:25.0469 2024:27.7332
  SERIES Chemicals [SEN] n=22
    2003:8.9465 2004:9.5684 2005:6.9846 2006:8.3347 2007:6.8926 2008:6.4661 2009:7.4289 2010:6.2427 2011:7.9207 2012:7.7781 2013:7.9795 2014:8.4087 2015:7.3605 2016:9.3248 2017:7.1283 2018:6.89 2019:7.2423 2020:8.0316 2021:7.2038 2022:7.2577 2023:6.6996 2024:6.2696
  SERIES Manufacturing [SEN] n=22
    2003:44.1467 2004:45.5138 2005:43.7718 2006:45.7238 2007:42.5188 2008:41.6857 2009:45.8978 2010:39.0013 2011:41.3668 2012:40.2371 2013:42.8755 2014:43.7012 2015:48.2265 2016:49.2911 2017:48.6865 2018:45.4808 2019:49.718 2020:48.1904 2021:47.5407 2022:45.2818 2023:48.4028 2024:46.1553
  SERIES Other [SEN] n=22
    2003:0.0157 2004:0.0167 2005:0.0104 2006:0.0222 2007:0.0072 2008:0.0266 2009:0.0064 2010:0.0169 2011:0.0172 2012:0.0091 2013:0.0172 2014:0.0235 2015:0.0382 2016:0.0218 2017:0.0046 2018:0.0083 2019:0.0143 2020:0.0117 2021:0.0073 2022:0.0113 2023:0.0026 2024:0.0023
====================================================================================================
ID s3-openness-rank | section 3 | type table | script analysis/s3/openness.py
TITLE Openness rank, 2024 (1 = most open)
UNITS percent of GDP and rank | X None | Y None
SRC World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.TRD.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open). Of the three peers, Cote d'Ivoire is 130 of 172, Ghana is 106 of 172, Mali is 133 of 172.
NOTE Rank 1 = highest (exports + imports) / GDP. N = economies with a value that year, World Bank aggregates excluded. Sub-Saharan Africa membership from the World Bank region list. Openness is a size-sensitive ratio, so a high rank is not 'better', it means more of GDP crosses the border.
  COLUMNS Economy | ISO3 | Year | Trade, % of GDP | Global rank (of N) | Sub-Saharan Africa rank (of N)
  ROW Senegal | SEN | 2024 | 68.2 | 107 of 172 | 18 of 42
  ROW Cote d'Ivoire | CIV | 2024 | 51.3 | 130 of 172 | 23 of 42
  ROW Ghana | GHA | 2024 | 69.0 | 106 of 172 | 17 of 42
  ROW Mali | MLI | 2024 | 49.8 | 133 of 172 | 25 of 42
  ROW Sub-Saharan Africa | SSF | 2024 | 55.7 | aggregate, not ranked | aggregate, not ranked
  ROW Median of all ranked economies | - | 2024 | 79.9 | - | -
  ROW Median of Sub-Saharan economies | - | 2024 | 59.0 | - | -
====================================================================================================
ID s3-openness | section 3 | type line | script analysis/s3/openness.py
TITLE Trade openness, (exports + imports) / GDP, 2003 to 2025
SUBTITLE Senegal vs Cote d'Ivoire, Ghana, Mali and the Sub-Saharan Africa aggregate
UNITS percent of GDP | X Year | Y (Exports + imports of goods and services) / GDP, %
SRC World Bank WDI, NE.TRD.GNFS.ZS (Trade, % of GDP) | https://api.worldbank.org/v2/en/indicator/NE.TRD.GNFS.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 107, "global_n": 172, "regional": 18, "regional_n": 42, "year": 2024, "index": "Trade openness (X+M)/GDP, 1 = most open"}
TAKEAWAY Senegal's openness was 71.1% of GDP in 2025, up from 50.8% in 2003, and averaged 63.1% over 2011 to 2024, above the Sub-Saharan aggregate's 57.8%. Senegal ranks 107 of 172 economies worldwide and 18 of 42 in Sub-Saharan Africa on openness in 2024 (1 = most open).
NOTE Openness = (exports + imports of goods and services) / GDP, national-accounts basis, current prices (WDI NE.TRD.GNFS.ZS). Sub-Saharan Africa and World are World Bank aggregates. Ranks are computed across all World Bank economies with data in 2024 (aggregates dropped, 1 = most open), the latest year in which at least 160 economies report. Later years have thinner coverage. Within this window (2003 to 2025) the Sub-Saharan Africa aggregate has values only from 2011 to 2024, so the averages in the takeaway cover 2011 to 2024 (14 years). Small economies tend to look more open than large ones (class, Sep 8).
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=23
    2003:50.8212 2004:53.6592 2005:54.9032 2006:54.1362 2007:59.2713 2008:62.7618 2009:52.3073 2010:52.4579 2011:57.5769 2012:61.9753 2013:60.6268 2014:58.4425 2015:58.1103 2016:54.1082 2017:57.8166 2018:61.7898 2019:64.2363 2020:60.0469 2021:69.376 2022:79.3974 2023:71.5943 2024:68.2364 2025:71.0687
  SERIES Cote d'Ivoire [CIV] n=23
    2003:53.2601 2004:58.1183 2005:62.8209 2006:63.6904 2007:61.4309 2008:61.9406 2009:66.6729 2010:67.4729 2011:64.7159 2012:70.3011 2013:58.3527 2014:53.6804 2015:52.7154 2016:47.5656 2017:48.6625 2018:46.0375 2019:44.6604 2020:41.9426 2021:45.114 2022:52.8664 2023:48.817 2024:51.265 2025:54.5579
  SERIES Ghana [GHA] n=22
    2003:97.2871 2004:99.6703 2005:98.1715 2006:64.5191 2007:65.3543 2008:69.5142 2009:71.5947 2010:75.3778 2011:86.2955 2012:93.168 2013:60.7593 2014:63.8366 2015:76.5213 2016:67.877 2017:70.5484 2018:67.9585 2019:76.8248 2020:66.5755 2021:62.7078 2022:70.1155 2023:64.3879 2024:68.9669
  SERIES Mali [MLI] n=23
    2003:46.8915 2004:44.0121 2005:44.9124 2006:49.0191 2007:46.8978 2008:53.643 2009:40.5414 2010:48.8167 2011:43.1815 2012:49.4252 2013:54.6032 2014:51.0787 2015:53.5752 2016:53.6126 2017:49.492 2018:50.6998 2019:53.9987 2020:56.0415 2021:56.7151 2022:61.5613 2023:57.6292 2024:49.7665 2025:48.7722
  SERIES Sub-Saharan Africa [SSF] n=14
    2011:65.1572 2012:63.9961 2013:62.3322 2014:60.7766 2015:57.3254 2016:55.0854 2017:54.1787 2018:56.5842 2019:55.5341 2020:51.0746 2021:55.7522 2022:58.9994 2023:57.2937 2024:55.6768
  SERIES World [WLD] n=23
    2003:50.6554 2004:54.1946 2005:56.2196 2006:58.3626 2007:58.7424 2008:60.3226 2009:51.8943 2010:56.1928 2011:59.3107 2012:59.2954 2013:58.6308 2014:58.0268 2015:55.6182 2016:53.7909 2017:55.4552 2018:56.9897 2019:55.8007 2020:51.8676 2021:56.499 2022:62.1471 2023:58.0659 2024:56.7228 2025:68.4921
====================================================================================================
ID s3-partner-hhi-exports | section 3 | type line | script analysis/s3/partners.py
TITLE Export partner concentration (HHI), Senegal vs peers, 2003 to 2024
UNITS index, 0 to 1 | X Year | Y Herfindahl-Hirschman index of export destinations (0 = fully spread, 1 = one partner)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 62, "global_n": 208, "regional": 8, "regional_n": 48, "year": 2024, "index": "Export partner HHI, 1 = most diversified"}
TAKEAWAY Senegal's export HHI was 0.087 in 2024, equal to about 11.5 equal-sized partners, with the top destination at 19.2% and the top two at 34.2%. Senegal's export concentration ranks 62 of 208 economies worldwide and 8 of 48 in Sub-Saharan Africa (1 = most diversified).
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of exports) squared. 1 / HHI is the 'effective number' of equally sized partners. Ranks cover every World Bank economy that exported in BACI that year: 208 economies in 2024, after dropping 18 BACI exporter codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Sub-Saharan Africa membership follows the World Bank region list. Median HHI of ranked economies in 2024: 0.126. In 2023 Senegal ranked 78 of 208 worldwide and 13 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=22
    2003:0.0722 2004:0.0786 2005:0.0868 2006:0.0758 2007:0.0929 2008:0.0961 2009:0.0725 2010:0.1005 2011:0.0812 2012:0.087 2013:0.0557 2014:0.0578 2015:0.0547 2016:0.0813 2017:0.0905 2018:0.0928 2019:0.0933 2020:0.0893 2021:0.0877 2022:0.1054 2023:0.0925 2024:0.087
  SERIES Cote d'Ivoire [CIV] n=22
    2003:0.0732 2004:0.086 2005:0.0757 2006:0.0625 2007:0.0602 2008:0.0532 2009:0.0552 2010:0.0513 2011:0.0515 2012:0.0449 2013:0.0511 2014:0.0425 2015:0.0419 2016:0.0473 2017:0.0454 2018:0.0483 2019:0.0426 2020:0.0424 2021:0.0389 2022:0.0416 2023:0.0588 2024:0.0763
  SERIES Ghana [GHA] n=22
    2003:0.0859 2004:0.0761 2005:0.0772 2006:0.0825 2007:0.0964 2008:0.0985 2009:0.1446 2010:0.1429 2011:0.0791 2012:0.1087 2013:0.0849 2014:0.07 2015:0.0987 2016:0.1326 2017:0.1222 2018:0.1231 2019:0.1123 2020:0.096 2021:0.0917 2022:0.1114 2023:0.1124 2024:0.1134
  SERIES Mali [MLI] n=22
    2003:0.0999 2004:0.1418 2005:0.2009 2006:0.4204 2007:0.4155 2008:0.5043 2009:0.0812 2010:0.3052 2011:0.2919 2012:0.2087 2013:0.5294 2014:0.5385 2015:0.5068 2016:0.204 2017:0.148 2018:0.1946 2019:0.2742 2020:0.2482 2021:0.432 2022:0.341 2023:0.3052 2024:0.1549
====================================================================================================
ID s3-partner-hhi-imports | section 3 | type line | script analysis/s3/partners.py
TITLE Import partner concentration (HHI), Senegal vs peers, 2003 to 2024
UNITS index, 0 to 1 | X Year | Y Herfindahl-Hirschman index of import sources (0 = fully spread, 1 = one partner)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions, aggregates) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 19, "global_n": 208, "regional": 1, "regional_n": 48, "year": 2024, "index": "Import partner HHI, 1 = most diversified"}
TAKEAWAY Senegal's import HHI was 0.060 in 2024, about 16.7 equal-sized suppliers. The top source (China) was 17.7% of imports. Senegal's import concentration ranks 19 of 208 economies worldwide and 1 of 48 in Sub-Saharan Africa (1 = most diversified).
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. HHI = sum over partners of (partner share of imports) squared, BACI import values (partner-based). Ranks cover every World Bank economy that imported in BACI that year: 208 economies in 2024, after dropping 18 BACI importer codes that are not World Bank economies (territories without a World Bank region and areas not elsewhere specified). Median HHI of ranked economies in 2024: 0.125. In 2023 Senegal ranked 18 of 208 worldwide and 2 of 48 in Sub-Saharan Africa. Ghana's and Mali's 2024 BACI data look incomplete, so their 2024 concentration figures are unreliable: Ghana's exports are 58% of their 2023 value and import partners fell from 206 to 113, and Mali's exports are 14% of their 2023 value and import partners fell from 154 to 88. A flow is flagged when its 2024 value or partner count is below two thirds of 2023, which is the case for 24 of the 208 ranked exporters and 30 of the 208 ranked importers with flows in both years (partner reports for 2024 are still arriving).
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=22
    2003:0.0827 2004:0.0767 2005:0.0635 2006:0.0692 2007:0.0675 2008:0.0555 2009:0.0621 2010:0.066 2011:0.053 2012:0.0508 2013:0.0541 2014:0.054 2015:0.057 2016:0.0516 2017:0.0514 2018:0.0535 2019:0.0563 2020:0.0519 2021:0.0532 2022:0.0523 2023:0.0578 2024:0.06
  SERIES Cote d'Ivoire [CIV] n=22
    2003:0.1324 2004:0.1384 2005:0.1296 2006:0.1274 2007:0.1025 2008:0.1069 2009:0.0743 2010:0.0903 2011:0.0685 2012:0.0897 2013:0.0877 2014:0.0768 2015:0.0735 2016:0.0623 2017:0.0525 2018:0.0523 2019:0.0655 2020:0.0612 2021:0.0545 2022:0.054 2023:0.0569 2024:0.0623
  SERIES Ghana [GHA] n=22
    2003:0.0542 2004:0.0533 2005:0.043 2006:0.0427 2007:0.0443 2008:0.0477 2009:0.0431 2010:0.0487 2011:0.0539 2012:0.0615 2013:0.0625 2014:0.0498 2015:0.0628 2016:0.0606 2017:0.0642 2018:0.065 2019:0.0937 2020:0.1788 2021:0.0798 2022:0.076 2023:0.0849 2024:0.247
  SERIES Mali [MLI] n=22
    2003:0.1184 2004:0.0683 2005:0.0632 2006:0.0661 2007:0.0796 2008:0.0762 2009:0.0984 2010:0.0721 2011:0.0715 2012:0.0767 2013:0.0753 2014:0.0764 2015:0.0734 2016:0.0729 2017:0.0765 2018:0.0836 2019:0.0868 2020:0.0879 2021:0.0846 2022:0.0946 2023:0.1024 2024:0.1536
====================================================================================================
ID s3-partner-shares | section 3 | type line | script analysis/s3/partners.py
TITLE Share of Senegal's goods exports going to its top 6 destinations of 2024, 2003 to 2024
UNITS percent of goods exports | X Year | Y Share of Senegal's goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
TAKEAWAY Mali was the top destination in 20 of the 22 years and took 19.2% of exports in 2024. Shares rose most for China from 1.5% in 2003 to 15.0% in 2024 and Mali from 10.3% in 2003 to 19.2% in 2024. The biggest fall was India from 12.9% in 2003 to 9.9% in 2024.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. 2024 is the least complete BACI year. Series are partner countries of Senegal (iso3 = the partner). Four of the six markets shown buy mostly one product group (2024, share of exports to that partner): mineral fuels and oils for Mali (61%) and China (57%), inorganic and organic chemicals for India (67%), and precious stones and metals (mostly gold) for Switzerland (93%).
  SERIES Mali [MLI] n=22
    2003:10.2652 2004:15.5285 2005:16.8154 2006:20.0192 2007:25.2143 2008:25.7424 2009:19.6108 2010:27.336 2011:21.3779 2012:22.2241 2013:15.0443 2014:15.7917 2015:14.2423 2016:22.7271 2017:23.2192 2018:23.3548 2019:23.1232 2020:23.0251 2021:20.705 2022:21.2869 2023:23.4916 2024:19.195
    reporter_iso3: "SEN"
  SERIES China [CHN] n=22
    2003:1.5086 2004:0.4093 2005:1.1206 2006:0.7986 2007:1.3299 2008:0.2946 2009:2.0478 2010:2.2522 2011:2.0201 2012:1.2964 2013:1.3995 2014:1.5365 2015:3.7282 2016:4.4699 2017:4.1258 2018:2.8246 2019:6.7279 2020:6.9239 2021:7.1729 2022:3.8877 2023:5.1995 2024:15.046
    reporter_iso3: "SEN"
  SERIES India [IND] n=22
    2003:12.8648 2004:15.0405 2005:17.4973 2006:7.8159 2007:7.3228 2008:10.3046 2009:10.4323 2010:8.3461 2011:12.8339 2012:11.4324 2013:4.8433 2014:6.8575 2015:7.2424 2016:9.2059 2017:13.0506 2018:12.0782 2019:9.6587 2020:8.724 2021:10.3923 2022:19.2522 2023:11.4073 2024:9.8647
    reporter_iso3: "SEN"
  SERIES Switzerland [CHE] n=22
    2003:0.8232 2004:0.4493 2005:0.3296 2006:0.7451 2007:0.5122 2008:0.4935 2009:7.7454 2010:7.4284 2011:7.2051 2012:10.4276 2013:11.504 2014:9.6966 2015:7.7254 2016:8.139 2017:7.1102 2018:11.0027 2019:12.744 2020:11.1543 2021:13.6183 2022:9.4412 2023:10.4454 2024:8.8081
    reporter_iso3: "SEN"
  SERIES Spain [ESP] n=22
    2003:5.1494 2004:5.1987 2005:5.25 2006:4.605 2007:4.0628 2008:3.8134 2009:2.6796 2010:2.979 2011:3.6373 2012:2.6858 2013:3.0083 2014:3.8899 2015:2.9271 2016:3.2789 2017:3.9554 2018:4.2447 2019:4.1843 2020:3.4907 2021:3.6251 2022:3.4144 2023:3.0013 2024:4.3086
    reporter_iso3: "SEN"
  SERIES USA [USA] n=22
    2003:0.9539 2004:0.372 2005:1.2409 2006:1.8143 2007:1.4524 2008:0.8091 2009:0.3552 2010:0.2434 2011:0.252 2012:0.5966 2013:1.1402 2014:1.2694 2015:2.639 2016:2.0304 2017:2.3936 2018:3.2118 2019:3.067 2020:2.8796 2021:3.172 2022:7.5604 2023:3.2462 2024:4.1447
    reporter_iso3: "SEN"
====================================================================================================
ID s3-services-balance-peers | section 3 | type line | script analysis/s3/balances.py
TITLE Services trade balance, % of GDP, Senegal vs peers, 2003 onward
UNITS percent of GDP | X Year | Y Services exports minus imports, % of GDP (negative = deficit)
SRC World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Senegal's services balance was -8.5% of GDP in 2023, averaging -2.2% since 2003. Cote d'Ivoire: -6.2% in 2024. Ghana: -4.0% in 2025. Mali: -4.8% in 2024.
NOTE Services exports minus services imports (BoP, WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). Senegal's series ends in 2023. Services are measured less well than goods (class, Sep 8).
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2003:-0.2866 2004:-0.4121 2005:-0.4419 2006:-0.3562 2007:-0.388 2008:-0.7947 2009:-0.8161 2010:-0.4385 2011:-0.6982 2012:-0.609 2013:-0.5984 2014:-0.6616 2015:-0.6518 2016:-0.6363 2017:-0.9734 2018:-1.1976 2019:-1.939 2020:-7.2044 2021:-9.0842 2022:-8.832 2023:-8.4531
  SERIES Cote d'Ivoire [CIV] n=20
    2005:-5.5643 2006:-5.6696 2007:-5.5613 2008:-4.9589 2009:-4.7504 2010:-5.168 2011:-4.8692 2012:-5.3605 2013:-5.3486 2014:-4.4281 2015:-4.4076 2016:-4.1115 2017:-4.5082 2018:-3.9324 2019:-3.7117 2020:-3.8246 2021:-4.1398 2022:-5.3751 2023:-6.1276 2024:-6.2202
  SERIES Ghana [GHA] n=23
    2003:-3.8254 2004:-4.2727 2005:-1.5506 2006:-0.7181 2007:-0.6715 2008:-1.7335 2009:-4.5047 2010:-4.7393 2011:-4.719 2012:-2.3654 2013:-3.8885 2014:-4.7594 2015:-2.3598 2016:-2.3035 2017:-4.7578 2018:-3.7384 2019:-5.2269 2020:-6.4439 2021:-2.9106 2022:-3.5393 2023:-2.9858 2024:-2.6709 2025:-4.0095
  SERIES Mali [MLI] n=22
    2003:-4.6648 2004:-4.5209 2005:-4.2504 2006:-4.4273 2007:-4.1391 2008:-4.9999 2009:-3.9136 2010:-5.0706 2011:-4.6491 2012:-4.8615 2013:-10.9823 2014:-10.0787 2015:-10.0254 2016:-10.6928 2017:-8.1645 2018:-7.4237 2019:-7.2225 2020:-7.96 2021:-8.3048 2022:-8.299 2023:-7.5114 2024:-4.7888
====================================================================================================
ID s3-services-balance | section 3 | type line | script analysis/s3/balances.py
TITLE Senegal's services trade: exports, imports and balance, 2003 to 2023
UNITS billion current USD | X Year | Y Billion current US dollars
SRC World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BM.GSR.NFSV.CD (Service imports, BoP) | https://api.worldbank.org/v2/en/indicator/BM.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Services are a much smaller flow than goods: 1.5 billion dollars of exports and 4.1 billion of imports in 2023, a deficit of 2.6 billion (-8.5% of GDP). Senegal's services balance has not been in surplus in any of the 21 years since 2003.
NOTE Balance-of-payments basis (WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD). The balance is computed as exports minus imports. Senegal's series end in 2023. Services (transport, travel, business services) are measured less well than goods (class, Sep 8), so treat small balances with care. Charted separately from goods as the rubric asks.
  SERIES Services exports [SEN] n=21
    2003:0.568 2004:0.6623 2005:0.7621 2006:0.8017 2007:1.194 2008:1.2908 2009:1.0218 2010:1.0493 2011:1.1683 2012:1.2211 2013:1.3294 2014:1.3225 2015:1.1936 2016:1.2186 2017:1.3076 2018:1.4209 2019:1.4076 2020:0.8742 2021:1.289 2022:1.436 2023:1.4804
  SERIES Services imports [SEN] n=21
    2003:0.5931 2004:0.7038 2005:0.8107 2006:0.8434 2007:1.2483 2008:1.4247 2009:1.1536 2010:1.12 2011:1.2927 2012:1.3287 2013:1.4426 2014:1.4535 2015:1.3095 2016:1.3398 2017:1.5117 2018:1.6978 2019:1.8614 2020:2.6415 2021:3.789 2022:3.8899 2023:4.0752
  SERIES Services balance (exports minus imports) [SEN] n=21
    2003:-0.0251 2004:-0.0415 2005:-0.0486 2006:-0.0417 2007:-0.0543 2008:-0.1339 2009:-0.1318 2010:-0.0707 2011:-0.1244 2012:-0.1076 2013:-0.1132 2014:-0.131 2015:-0.1159 2016:-0.1212 2017:-0.2041 2018:-0.2769 2019:-0.4538 2020:-1.7673 2021:-2.5 2022:-2.4538 2023:-2.5948
====================================================================================================
ID s3-services-share | section 3 | type line | script analysis/s3/balances.py
TITLE Services as a share of total exports of goods and services, 2003 onward
UNITS percent of total exports | X Year | Y Services exports / (goods + services exports), %
SRC World Bank WDI, BX.GSR.MRCH.CD (Goods exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.MRCH.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, BX.GSR.NFSV.CD (Service exports, BoP) | https://api.worldbank.org/v2/en/indicator/BX.GSR.NFSV.CD?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY Services were 21.1% of Senegal's exports in 2023, against 31.1% in 2003 (peak 41.5% in 2007). The services share fell over the period, so the export mix did not move toward services.
NOTE Share = BoP services exports / (BoP goods exports + BoP services exports), WDI BX.GSR.NFSV.CD and BX.GSR.MRCH.CD. Senegal's series ends in 2023. Answers the 'toward services?' part of rubric 3.6.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2003:31.1294 2004:30.3435 2005:32.3508 2006:33.3631 2007:41.4902 2008:36.7947 2009:32.6763 2010:32.6296 2011:30.8028 2012:30.7813 2013:31.5814 2014:30.7183 2015:29.7152 2016:29.7717 2017:28.4676 2018:26.876 2019:24.1208 2020:17.2681 2021:19.0128 2022:19.3591 2023:21.1464
  SERIES Cote d'Ivoire [CIV] n=20
    2005:10.9632 2006:10.234 2007:10.9073 2008:10.1274 2009:9.4961 2010:9.3943 2011:7.4475 2012:7.5126 2013:7.2011 2014:6.5097 2015:6.1286 2016:7.7474 2017:7.5716 2018:8.9171 2019:8.4275 2020:5.5302 2021:5.6081 2022:5.3046 2023:5.4993 2024:5.5204
  SERIES Ghana [GHA] n=23
    2003:19.7335 2004:20.6151 2005:28.3085 2006:27.0641 2007:30.5107 2008:25.4701 2009:23.2569 2010:15.6537 2011:12.4018 2012:19.389 2013:15.1428 2014:13.3977 2015:37.3082 2016:36.2509 2017:32.3044 2018:33.6314 2019:38.7804 2020:34.45 2021:38.2995 2022:32.6752 2023:35.752 2024:32.6013 2025:24.3534
  SERIES Mali [MLI] n=22
    2003:19.4782 2004:19.8055 2005:19.9473 2006:16.8144 2007:19.514 2008:17.8636 2009:16.7194 2010:15.7495 2011:14.6708 2012:10.3094 2013:12.9794 2014:14.1041 2015:13.7445 2016:13.9895 2017:14.9391 2018:14.3554 2019:17.2599 2020:7.7278 2021:9.7221 2022:8.1745 2023:7.7469 2024:8.6146
====================================================================================================
ID s3-structure-2025-comtrade | section 3 | type bar | script analysis/s3/structure.py
TITLE Export shares by broad group: BACI 2024 vs Senegal's own Comtrade report, 2024 and 2025
UNITS percent of goods exports | X Broad product group | Y Share of goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (HS2 chapters 2024) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal as reporter (HS2 chapters 2025) | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
TAKEAWAY In Senegal's own 2025 report, Fuels and mining reached 66.1% of goods exports, up from 57.4% in 2024 on the same source. Chemicals were 7.3% and Fish 5.4%. For 2024, the year both sources cover, the largest gap between them is 3.8 points of share, in Fuels and mining.
NOTE The Comtrade series is Senegal's own customs report (HS 2022 chapters, exports FOB, keyless public preview). The BACI series is CEPII's reconciliation of both partners' reports (HS 2002). HS2 chapter totals compare across the two classifications, some HS6 codes do not. Senegal's report includes bunker fuel sold to foreign ships and planes, which BACI cannot include. Total exports reported for 2025: 10.0 billion USD.
  SERIES BACI 2024 (partner-reconciled) [SEN] n=6
    Agriculture and food:17.9167 Fish:6.1807 Fuels and mining:53.589 Chemicals:9.3742 Manufacturing:12.9102 Other:0.0292
  SERIES Comtrade 2024 (Senegal's own report) [SEN] n=6
    Agriculture and food:14.83 Fish:6.9055 Fuels and mining:57.3666 Chemicals:9.6709 Manufacturing:11.2155 Other:0.0115
  SERIES Comtrade 2025 (Senegal's own report) [SEN] n=6
    Agriculture and food:9.8408 Fish:5.3633 Fuels and mining:66.1258 Chemicals:7.2564 Manufacturing:11.3818 Other:0.0318
====================================================================================================
ID s3-top-exports | section 3 | type table | script analysis/s3/structure.py
TITLE Senegal's top 10 export products (HS4), 2024, with their shares in 2003, 2013, 2024
UNITS million current USD and percent of goods exports | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
TAKEAWAY The top 10 HS4 headings made up 67.0% of goods exports in 2024. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 17.2% of exports in 2024 against 6.0% in 2003. HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) was second at 13.5% and HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) third at 12.0%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 exports is kept. The earlier-year columns show these same headings' shares then. The single largest heading of all in 2003 was HS 2809 (Phosphoric acid) at 11.0% of exports, and in 2013 HS 7108 (Gold unwrought or in semi-manufactured forms, or in powder form) at 15.2%.
  COLUMNS HS4 code | Product (official HS 2002 heading name, shortened as the note explains) | Broad group | 2024 exports, million USD | Share of exports 2003, % | Share of exports 2013, % | Share of exports 2024, %
  ROW 2710 | Petroleum oils and oils obtained from bituminous minerals, other than crude | Fuels and mining | 1175.7 | 5.98 | 6.41 | 17.22
  ROW 2709 | Petroleum oils and oils obtained from bituminous minerals, crude | Fuels and mining | 918.6 | 1.83 | 0.0 | 13.45
  ROW 7108 | Gold unwrought or in semi-manufactured forms, or in powder form | Fuels and mining | 822.7 | 0.06 | 15.2 | 12.05
  ROW 2809 | Phosphoric acid | Chemicals | 452.6 | 11.01 | 3.53 | 6.63
  ROW 1202 | Ground-nuts, not roasted or otherwise cooked | Agriculture and food | 310.9 | 0.01 | 0.95 | 4.55
  ROW 0303 | Fish, frozen | Fish | 235.6 | 4.14 | 8.78 | 3.45
  ROW 2523 | Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements | Fuels and mining | 176.0 | 1.12 | 5.81 | 2.58
  ROW 2510 | Natural calcium phosphates, natural aluminium calcium phosphates and phosphatic chalk | Fuels and mining | 168.5 | 1.28 | 1.49 | 2.47
  ROW 2614 | Titanium ores and concentrates | Fuels and mining | 167.7 | 0.0 | 0.0 | 2.46
  ROW 2104 | Soups and broths and preparations therefor | Agriculture and food | 148.7 | 1.32 | 3.94 | 2.18
====================================================================================================
ID s3-top-imports | section 3 | type table | script analysis/s3/structure.py
TITLE Senegal's top 10 import products (HS4), 2024, with their shares in 2003, 2013, 2024
UNITS million current USD and percent of goods imports | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), values in current USD, FOB | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07
SRC WITS product metadata, HS sector groups (basis of config/product_groups.csv) | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
TAKEAWAY The top 10 HS4 import headings were 40.3% of goods imports in 2024, so imports are far less concentrated by product than exports. The largest, HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude), was 18.4% of imports, then HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 5.4% and HS 1006 (Rice) at 3.9%.
NOTE CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in 2003 because 2002 is incomplete for Senegal. 2024 is the least complete BACI year (world exports 7% below WDI), so its shares can move when CEPII revises. Groups follow config/product_groups.csv: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining (25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing (39-96 except 71), Other (97). BACI import levels are partner-based and above Senegal's customs figures. Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2024 imports is kept. The single largest heading of all in 2003 was HS 2709 (Petroleum oils and oils obtained from bituminous minerals, crude) at 10.3% of imports.
  COLUMNS HS4 code | Product (official HS 2002 heading name, shortened as the note explains) | Broad group | 2024 imports, million USD | Share of imports 2003, % | Share of imports 2013, % | Share of imports 2024, %
  ROW 2710 | Petroleum oils and oils obtained from bituminous minerals, other than crude | Fuels and mining | 2607.6 | 5.09 | 14.79 | 18.41
  ROW 2709 | Petroleum oils and oils obtained from bituminous minerals, crude | Fuels and mining | 760.0 | 10.26 | 8.88 | 5.36
  ROW 1006 | Rice | Agriculture and food | 545.9 | 7.79 | 5.83 | 3.85
  ROW 8703 | Motor cars and other motor vehicles principally designed for the transport of persons | Manufacturing | 315.9 | 2.9 | 2.07 | 2.23
  ROW 1001 | Wheat and meslin | Agriculture and food | 282.0 | 1.96 | 2.41 | 1.99
  ROW 3004 | Medicaments consisting of mixed or unmixed products for therapeutic or prophylactic uses, put up in measured doses or in forms or packings for retail sale | Chemicals | 268.5 | 2.64 | 2.13 | 1.9
  ROW 8905 | Light-vessels, fire-floats, dredgers, floating cranes and other vessels the navigability of which is subsidiary to their main function | Manufacturing | 261.2 | 0.0 | 2.13 | 1.84
  ROW 1901 | Food preparations of flour, groats, meal, starch or malt extract | Agriculture and food | 242.4 | 1.08 | 1.52 | 1.71
  ROW 1701 | Cane or beet sugar and chemically pure sucrose, in solid form | Agriculture and food | 228.7 | 0.57 | 1.2 | 1.61
  ROW 8704 | Motor vehicles for the transport of goods | Manufacturing | 199.4 | 1.52 | 1.24 | 1.41
====================================================================================================
ID s4-abundance-ratios | section 4 | type bar | script analysis/s4/endowments.py
TITLE Factor abundance, 2023: share of world factor supply over share of world GDP
UNITS ratio (1 = same share of the factor as of world GDP) | X Factor | Y (Country share of world factor) / (country share of world GDP), ratio
SRC Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal's share of the world's workers is 4.5 times its share of world GDP (2.9 times for education-weighted labour), but its share of the world's capital stock is only 0.84 times. By her measure it is labour-abundant and capital-scarce, like its peers, so Heckscher-Ohlin predicts exports of labour-intensive goods.
NOTE Her second abundance measure (lecture of Sep 29 2026): a country is abundant in a factor when its share of the world supply of that factor is larger than its share of world GDP. World = the 173 World Bank economies with PWT 2023 employment, capital and output data (143 for human capital). Capital = PWT capital stock at current PPPs (cn), GDP = output-side real GDP at current PPPs (cgdpo), human capital = PWT index hc (years of schooling and returns) times persons engaged.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=3
    Labour (persons engaged):4.52 Physical capital (capital stock):0.84 Human capital (hc x persons engaged):2.89
  SERIES Côte d'Ivoire [CIV] n=3
    Labour (persons engaged):2.84 Physical capital (capital stock):0.54 Human capital (hc x persons engaged):1.84
  SERIES Ghana [GHA] n=3
    Labour (persons engaged):2.73 Physical capital (capital stock):0.59 Human capital (hc x persons engaged):2.7
  SERIES Mali [MLI] n=3
    Labour (persons engaged):5.38 Physical capital (capital stock):0.34 Human capital (hc x persons engaged):2.97
  SERIES Benin [BEN] n=3
    Labour (persons engaged):4.04 Physical capital (capital stock):0.67 Human capital (hc x persons engaged):3.08
  SERIES Burkina Faso [BFA] n=3
    Labour (persons engaged):6.24 Physical capital (capital stock):0.43 Human capital (hc x persons engaged):3.2
  SERIES Guinea-Bissau [GNB] n=3
    Labour (persons engaged):5.27 Physical capital (capital stock):0.3 Human capital (hc x persons engaged):None
  SERIES Niger [NER] n=3
    Labour (persons engaged):9.32 Physical capital (capital stock):0.72 Human capital (hc x persons engaged):4.37
  SERIES Togo [TGO] n=3
    Labour (persons engaged):6.09 Physical capital (capital stock):0.67 Human capital (hc x persons engaged):4.84
  SERIES Cabo Verde [CPV] n=3
    Labour (persons engaged):1.96 Physical capital (capital stock):0.99 Human capital (hc x persons engaged):None
  SERIES The Gambia [GMB] n=3
    Labour (persons engaged):5.01 Physical capital (capital stock):0.5 Human capital (hc x persons engaged):2.78
  SERIES Guinea [GIN] n=3
    Labour (persons engaged):3.15 Physical capital (capital stock):0.33 Human capital (hc x persons engaged):None
  SERIES Liberia [LBR] n=3
    Labour (persons engaged):6.01 Physical capital (capital stock):0.52 Human capital (hc x persons engaged):4.54
  SERIES Nigeria [NGA] n=3
    Labour (persons engaged):3.58 Physical capital (capital stock):2.08 Human capital (hc x persons engaged):2.85
  SERIES Sierra Leone [SLE] n=3
    Labour (persons engaged):5.82 Physical capital (capital stock):0.31 Human capital (hc x persons engaged):3.75
  SERIES Sub-Saharan Africa (45 economies combined) [SSF] n=3
    Labour (persons engaged):4.01 Physical capital (capital stock):0.95 Human capital (hc x persons engaged):2.95
====================================================================================================
ID s4-capital-per-worker-trend | section 4 | type line | script analysis/s4/endowments.py
TITLE Capital deepening: capital per worker, index 2003 = 100
UNITS index, 2003 = 100 | X Year | Y Capital stock per person engaged, index (2003 = 100)
SRC Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07
TAKEAWAY Senegal's capital per worker rose +69% between 2003 and 2023 (Côte d'Ivoire +101%, Ghana +42%, Mali +166%). The economy is deepening its capital, but from a low base, so its revealed advantages have stayed in resource-based goods.
NOTE Built from PWT capital stock at constant 2021 national prices per person engaged (PWT.rnna_per_emp), the variable PWT recommends for change over time within a country. Each line is indexed to its own 2003 value, so the chart compares growth rates, not levels (levels are in the bar chart). Heckscher-Ohlin links a rising capital-labour ratio to a shift toward capital-intensive exports.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=21
    2003:100.0 2004:100.5 2005:101.8 2006:103.4 2007:105.1 2008:107.3 2009:108.7 2010:109.3 2011:110.2 2012:110.7 2013:112.6 2014:116.1 2015:117.8 2016:122.7 2017:128.3 2018:134.3 2019:131.3 2020:139.5 2021:149.4 2022:159.9 2023:169.1
  SERIES Côte d'Ivoire [CIV] n=21
    2003:100.0 2004:98.6 2005:97.1 2006:96.0 2007:96.4 2008:95.9 2009:94.9 2010:95.7 2011:94.5 2012:96.4 2013:100.4 2014:108.6 2015:119.0 2016:129.1 2017:142.0 2018:152.6 2019:163.3 2020:172.0 2021:178.8 2022:188.7 2023:201.3
  SERIES Ghana [GHA] n=21
    2003:100.0 2004:102.2 2005:103.1 2006:105.8 2007:111.1 2008:115.6 2009:117.3 2010:112.2 2011:107.7 2012:110.5 2013:109.2 2014:114.6 2015:120.8 2016:121.8 2017:118.4 2018:120.9 2019:125.7 2020:130.8 2021:136.7 2022:142.7 2023:142.4
  SERIES Mali [MLI] n=21
    2003:100.0 2004:104.0 2005:108.3 2006:113.7 2007:118.8 2008:128.1 2009:136.6 2010:145.6 2011:149.7 2012:145.5 2013:146.4 2014:154.5 2015:166.5 2016:195.5 2017:192.3 2018:211.1 2019:226.3 2020:241.9 2021:248.6 2022:254.2 2023:265.6
  SERIES Benin [BEN] n=21
    2003:100.0 2004:99.8 2005:98.7 2006:97.5 2007:98.2 2008:98.5 2009:99.1 2010:100.4 2011:103.5 2012:106.2 2013:112.9 2014:120.6 2015:128.7 2016:136.3 2017:147.0 2018:159.5 2019:169.8 2020:181.3 2021:196.8 2022:205.6 2023:220.1
  SERIES Burkina Faso [BFA] n=21
    2003:100.0 2004:104.2 2005:108.9 2006:114.4 2007:117.1 2008:118.8 2009:125.0 2010:133.2 2011:147.1 2012:161.8 2013:173.8 2014:173.4 2015:180.5 2016:188.1 2017:195.4 2018:203.1 2019:205.2 2020:222.0 2021:239.3 2022:253.2 2023:255.5
  SERIES Guinea-Bissau [GNB] n=21
    2003:100.0 2004:98.2 2005:96.1 2006:94.4 2007:93.1 2008:91.4 2009:89.5 2010:87.9 2011:85.9 2012:84.5 2013:82.6 2014:80.9 2015:79.1 2016:77.2 2017:76.2 2018:75.5 2019:74.5 2020:73.4 2021:72.6 2022:71.3 2023:70.3
  SERIES Niger [NER] n=21
    2003:100.0 2004:98.6 2005:98.0 2006:96.6 2007:95.0 2008:95.4 2009:95.9 2010:96.9 2011:97.4 2012:101.8 2013:104.3 2014:107.2 2015:108.9 2016:108.7 2017:108.3 2018:109.0 2019:110.7 2020:112.4 2021:113.4 2022:112.9 2023:112.1
  SERIES Togo [TGO] n=21
    2003:100.0 2004:99.0 2005:98.9 2006:99.3 2007:100.1 2008:101.6 2009:103.4 2010:105.4 2011:108.9 2012:112.1 2013:115.8 2014:121.2 2015:127.5 2016:130.0 2017:129.7 2018:130.0 2019:130.3 2020:134.4 2021:138.0 2022:142.4 2023:145.3
  SERIES Cabo Verde [CPV] n=21
    2003:100.0 2004:104.5 2005:107.8 2006:112.6 2007:121.0 2008:129.0 2009:135.0 2010:143.7 2011:151.9 2012:156.0 2013:158.3 2014:161.6 2015:163.3 2016:165.4 2017:169.2 2018:184.1 2019:181.2 2020:198.9 2021:198.9 2022:187.6 2023:182.4
  SERIES The Gambia [GMB] n=21
    2003:100.0 2004:101.1 2005:101.3 2006:101.5 2007:101.5 2008:101.2 2009:100.9 2010:100.1 2011:99.5 2012:99.1 2013:96.1 2014:92.6 2015:91.2 2016:91.5 2017:90.9 2018:90.1 2019:92.2 2020:99.2 2021:101.4 2022:103.0 2023:105.0
  SERIES Guinea [GIN] n=21
    2003:100.0 2004:105.0 2005:112.4 2006:119.9 2007:130.9 2008:140.6 2009:147.2 2010:153.6 2011:164.6 2012:176.6 2013:187.2 2014:197.1 2015:207.9 2016:252.3 2017:264.9 2018:270.7 2019:274.8 2020:281.7 2021:281.8 2022:278.5 2023:272.4
  SERIES Liberia [LBR] n=21
    2003:100.0 2004:97.8 2005:92.6 2006:86.7 2007:85.4 2008:78.9 2009:73.8 2010:69.5 2011:69.6 2012:71.9 2013:79.2 2014:75.4 2015:77.4 2016:78.1 2017:78.2 2018:78.5 2019:78.0 2020:79.8 2021:81.0 2022:81.1 2023:82.2
  SERIES Nigeria [NGA] n=21
    2003:100.0 2004:96.4 2005:92.7 2006:91.0 2007:87.5 2008:83.8 2009:81.6 2010:78.2 2011:75.4 2012:73.6 2013:72.5 2014:70.7 2015:68.5 2016:67.0 2017:63.8 2018:63.1 2019:63.0 2020:62.7 2021:62.0 2022:60.4 2023:58.6
  SERIES Sierra Leone [SLE] n=21
    2003:100.0 2004:93.3 2005:92.7 2006:92.0 2007:91.4 2008:90.7 2009:90.2 2010:104.8 2011:126.1 2012:136.4 2013:141.3 2014:144.7 2015:147.8 2016:151.3 2017:158.9 2018:163.3 2019:168.5 2020:172.3 2021:174.5 2022:177.2 2023:183.9
====================================================================================================
ID s4-capital-per-worker | section 4 | type bar | script analysis/s4/endowments.py
TITLE Capital per worker, 2023: Senegal, peers, region and world
UNITS 2021 US$ per worker (PPP) | X Measure (one bar per economy, pick others with the switcher) | Y Capital stock per person engaged, 2021 US$ at current PPPs
SRC Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 145, "global_n": 173, "regional": 21, "regional_n": 45, "year": 2023, "index": "capital per worker (PWT 11.0, 1 = most capital per worker)"}
TAKEAWAY Senegal's 39,760 US$ of capital per worker is 0.20 times the world median and 1.13 times the Sub-Saharan median. It ranks 145 of 173 economies worldwide and 21 of 45 in Sub-Saharan Africa, close to Côte d'Ivoire and below Ghana, well above Mali.
NOTE Her first abundance measure: a factor per worker. Capital per worker = PWT capital stock at current PPPs (cn) divided by persons engaged (emp), the ratio saved in our clean data as PWT.cn_per_emp, which is the PWT variable meant for comparing levels across countries in one year. Medians are over the 173 World Bank economies with 2023 data (45 in Sub-Saharan Africa). PWT also covers Montserrat and Taiwan, China, which are not World Bank economies and are left out of the medians and ranks. Rank 1 = highest capital per worker.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=1
    Capital per worker, 2023:39760.0
  SERIES Côte d'Ivoire [CIV] n=1
    Capital per worker, 2023:40246.0
  SERIES Ghana [GHA] n=1
    Capital per worker, 2023:46135.0
  SERIES Mali [MLI] n=1
    Capital per worker, 2023:13542.0
  SERIES Benin [BEN] n=1
    Capital per worker, 2023:35283.0
  SERIES Burkina Faso [BFA] n=1
    Capital per worker, 2023:14647.0
  SERIES Guinea-Bissau [GNB] n=1
    Capital per worker, 2023:12239.0
  SERIES Niger [NER] n=1
    Capital per worker, 2023:16530.0
  SERIES Togo [TGO] n=1
    Capital per worker, 2023:23596.0
  SERIES Cabo Verde [CPV] n=1
    Capital per worker, 2023:108256.0
  SERIES The Gambia [GMB] n=1
    Capital per worker, 2023:21269.0
  SERIES Guinea [GIN] n=1
    Capital per worker, 2023:22150.0
  SERIES Liberia [LBR] n=1
    Capital per worker, 2023:18430.0
  SERIES Nigeria [NGA] n=1
    Capital per worker, 2023:124033.0
  SERIES Sierra Leone [SLE] n=1
    Capital per worker, 2023:11451.0
  SERIES Sub-Saharan Africa median (45 economies) [SSF] n=1
    Capital per worker, 2023:35283.0
  SERIES World median (173 economies) [WLD] n=1
    Capital per worker, 2023:199425.0
====================================================================================================
ID s4-chapter-detail | section 4 | type table | script analysis/s4/rca.py
TITLE What is inside Senegal's main RCA chapters, 2023
UNITS RCA index and % shares | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
SRC UN Comtrade HS 2002 classification reference (official chapter, heading and subheading names) | https://comtradeapi.un.org/files/v1/app/reference/H2.json | 2026-11-07
TAKEAWAY Each chapter-level advantage is really one or two products. HS 2523 (Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements) is 47% of chapter 25. HS 0303 (Fish, frozen) is 56% of chapter 03. HS 1604 (Prepared or preserved fish) is 64% of chapter 16. HS 2809 (Phosphoric acid) is 99% of chapter 28. HS 2710 (Petroleum oils and oils obtained from bituminous minerals, other than crude) is 97% of chapter 27. The manufacturing entry, chapter 67, is 99% HS 6704 (Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials), a niche at 1.2% of exports.
NOTE For each chapter in Senegal's top five by RCA or by export weight, the four-digit HS 2002 heading with the largest export value and its weight inside the chapter, from the BACI HS4 file. Headings are named with the official heading names from UN Comtrade's HS 2002 classification list and shortened mechanically, the same way as the product tables in section 3: text in parentheses and the qualifiers that follow 'whether or not', 'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's 2023 exports is kept. This is what the chapter-level RCA actually stands for: for example chapter 28 is almost entirely phosphoric acid, not a broad chemicals industry. Within HS 6704, the manufacturing niche, Senegal's largest six-digit line in 2023 is HS 670419 (False beards, eyebrows and eyelashes, switches and the like: of synthetic textile materials).
  COLUMNS HS chapter | RCA 2023 | Chapter share of Senegal's exports (%) | Leading 4-digit heading (official HS 2002 name, shortened as the note explains) | Heading's share of the chapter (%)
  ROW HS 67 Feathers, artificial flowers, hair articles | 31.53 | 1.2 | HS 6704 Wigs, false beards, eyebrows and eyelashes, switches and the like, of human or animal hair or of textile materials | 99.2
  ROW HS 25 Salt, stone, cement, phosphates | 17.02 | 6.0 | HS 2523 Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements | 46.6
  ROW HS 03 Fish and seafood | 14.92 | 8.6 | HS 0303 Fish, frozen | 55.9
  ROW HS 16 Prepared meat and fish | 9.88 | 2.7 | HS 1604 Prepared or preserved fish | 63.6
  ROW HS 28 Inorganic chemicals (phosphoric acid) | 9.81 | 8.4 | HS 2809 Phosphoric acid | 98.7
  ROW HS 27 Mineral fuels and oils | 1.3 | 18.7 | HS 2710 Petroleum oils and oils obtained from bituminous minerals, other than crude | 96.9
  ROW HS 71 Gold, precious stones | 4.31 | 17.9 | HS 7108 Gold unwrought or in semi-manufactured forms, or in powder form | 99.7
  ROW HS 12 Oil seeds (groundnuts) | 4.48 | 3.0 | HS 1202 Ground-nuts, not roasted or otherwise cooked | 92.9
  ROW HS 26 Ores, slag and ash | 3.08 | 4.8 | HS 2614 Titanium ores and concentrates | 60.8
====================================================================================================
ID s4-endowments-table | section 4 | type table | script analysis/s4/endowments.py
TITLE Endowment scorecard: is Senegal labour-abundant, capital-abundant or resource-rich?
UNITS mixed, stated in each row (ranks: 1 = highest value) | X None | Y None
SRC Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07
SRC World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.TOTL.RT.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SE.ADT.LITR.ZS (adult literacy rate) | https://api.worldbank.org/v2/en/indicator/SE.ADT.LITR.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal is labour-abundant (labour ratio 4.5) and capital-scarce (capital ratio 0.84), with capital per worker ranked 145 of 173 worldwide. Its resource rents were modest before oil (4.4% of GDP, rank 33 of 46 in the region), but fuels reached 31% of exports in 2024, rank 10 of 48 in Sub-Saharan Africa.
NOTE Abundance ratios = country share of the world supply of the factor divided by its share of world GDP (her second measure), computed over the World Bank economies with PWT data, so the World cell is 1 by construction and the Sub-Saharan Africa cell treats the region as one economy. Every other region and world cell says what it is: (median) is the median across World Bank economies with data, (WDI aggregate) is the World Bank's own regional or world figure. So the fuel-share World cell here is a median across economies, not the world's own fuel share, which the fuels chart draws as an aggregate line. Fuel share ranks are among the 208 World Bank economies exporting in 2024. Literacy ranks use each economy's latest value from 2016 on (119 economies). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
  COLUMNS Endowment measure | Senegal | Côte d'Ivoire | Ghana | Mali | Sub-Saharan Africa (what the cell is) | World (what the cell is) | Senegal rank, world | Senegal rank, Sub-Saharan Africa
  ROW Capital per worker, 2023 (2021 US$, PPP) | 39760.0 | 40246.0 | 46135.0 | 13542.0 | 35,283 (median) | 199,425 (median) | 145 of 173 | 21 of 45
  ROW Human capital index, 2023 (PWT hc) | 1.72 | 1.74 | 2.66 | 1.48 | 1.91 (median) | 2.86 (median) | 134 of 144 | 27 of 37
  ROW Labour abundance ratio, 2023 | 4.52 | 2.84 | 2.73 | 5.38 | 4.01 (region as one economy) | 1 (by construction) | None | None
  ROW Capital abundance ratio, 2023 | 0.84 | 0.54 | 0.59 | 0.34 | 0.95 (region as one economy) | 1 (by construction) | None | None
  ROW Human capital abundance ratio, 2023 | 2.89 | 1.84 | 2.7 | 2.97 | 2.95 (region as one economy) | 1 (by construction) | None | None
  ROW Natural resource rents, 2021 (% of GDP) | 4.4 | 4.7 | 13.3 | 18.4 | 10.0 (WDI aggregate) | 3.1 (WDI aggregate) | 73 of 197 | 33 of 46
  ROW Fuel (HS 27) share of goods exports, 2024 (%) | 31.0 | 12.3 | 26.5 | 10.1 | 4.2 (median) | 5.1 (median) | 40 of 208 | 10 of 48
  ROW Adult literacy, % (latest year) | 50 (2023) | 50 (2021) | 76 (2021) | 36 (2024) | 69 (2024, WDI aggregate) | 88 (2024, WDI aggregate) | 110 of 119 | 31 of 39
====================================================================================================
ID s4-fuel-share | section 4 | type line | script analysis/s4/rca.py
TITLE Fuels (HS 27) as a share of goods exports, 2003 to 2024
UNITS percent of goods exports | X Year | Y HS 27 exports / total goods exports, %
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
TAKEAWAY Fuels went from 19% of Senegal's exports in 2023 to 31% in 2024, far above the world's 13%, with crude oil now almost as large as the refinery's products.
NOTE Before 2024 Senegal's fuel exports were refined products from the Dakar refinery (HS 2710), made from imported crude, plus small amounts of crude. In 2024 crude oil (HS 2709) reached 919 million US$ from 18 million in 2023. WDI resource rents stop in 2021, so this share is the trade-based resource indicator for later years. Shares are rounded to one decimal, so 0 means fuels were absent or under 0.05% of the economy's exports that year (9 points among the countries in the switcher had no fuel exports at all). A gap means the economy has no exports in BACI that year. The World line is an aggregate, HS 27 over the combined exports of every BACI exporter, not a median across economies (the endowment scorecard's World cell for the fuel share is the median, so the two differ). 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=22
    2003:8.2 2004:10.1 2005:9.5 2006:13.7 2007:13.1 2008:22.7 2009:9.9 2010:18.2 2011:13.9 2012:12.7 2013:6.7 2014:8.9 2015:13.8 2016:15.7 2017:15.5 2018:18.1 2019:18.5 2020:16.1 2021:13.9 2022:18.0 2023:18.7 2024:31.0
  SERIES Côte d'Ivoire [CIV] n=22
    2003:8.2 2004:16.4 2005:25.9 2006:33.0 2007:28.9 2008:29.7 2009:26.2 2010:22.7 2011:21.9 2012:24.1 2013:19.0 2014:18.3 2015:12.8 2016:12.4 2017:14.1 2018:16.8 2019:15.6 2020:11.4 2021:11.6 2022:17.8 2023:15.7 2024:12.3
  SERIES Ghana [GHA] n=22
    2003:3.2 2004:5.9 2005:5.6 2006:4.9 2007:3.5 2008:3.6 2009:2.0 2010:2.0 2011:21.9 2012:18.4 2013:20.7 2014:25.0 2015:14.5 2016:9.3 2017:17.6 2018:22.5 2019:20.7 2020:23.8 2021:23.0 2022:25.0 2023:20.1 2024:26.5
  SERIES Mali [MLI] n=22
    2003:0.0 2004:0.5 2005:0.6 2006:0.5 2007:0.5 2008:0.6 2009:5.5 2010:4.8 2011:4.0 2012:0.1 2013:0.0 2014:0.0 2015:0.0 2016:0.0 2017:0.0 2018:0.1 2019:0.1 2020:0.5 2021:0.3 2022:0.2 2023:0.9 2024:10.1
  SERIES Benin [BEN] n=22
    2003:3.0 2004:35.0 2005:31.1 2006:34.4 2007:17.8 2008:23.0 2009:12.8 2010:45.7 2011:39.3 2012:15.5 2013:2.9 2014:34.6 2015:7.9 2016:8.9 2017:5.8 2018:10.5 2019:22.9 2020:4.2 2021:2.3 2022:4.6 2023:3.3 2024:2.8
  SERIES Burkina Faso [BFA] n=22
    2003:0.0 2004:0.3 2005:1.2 2006:7.0 2007:7.3 2008:7.0 2009:8.1 2010:2.1 2011:0.8 2012:1.0 2013:2.6 2014:3.5 2015:0.6 2016:0.1 2017:0.2 2018:0.3 2019:1.7 2020:0.1 2021:0.1 2022:0.3 2023:0.3 2024:0.5
  SERIES Guinea-Bissau [GNB] n=22
    2003:3.2 2004:25.4 2005:0.2 2006:0.4 2007:0.0 2008:0.0 2009:0.0 2010:42.6 2011:13.3 2012:0.4 2013:0.0 2014:0.0 2015:0.0 2016:0.0 2017:0.0 2018:0.0 2019:0.0 2020:0.9 2021:10.7 2022:0.0 2023:0.0 2024:0.0
  SERIES Niger [NER] n=22
    2003:1.3 2004:11.2 2005:16.6 2006:19.5 2007:1.3 2008:10.0 2009:14.8 2010:4.0 2011:23.6 2012:24.1 2013:12.8 2014:20.1 2015:10.6 2016:13.3 2017:20.4 2018:25.1 2019:17.8 2020:7.7 2021:5.9 2022:4.1 2023:6.5 2024:28.7
  SERIES Togo [TGO] n=22
    2003:0.5 2004:19.0 2005:14.9 2006:20.2 2007:15.4 2008:15.3 2009:15.5 2010:19.9 2011:14.2 2012:28.8 2013:22.5 2014:30.0 2015:29.4 2016:30.7 2017:43.9 2018:55.1 2019:58.4 2020:40.2 2021:44.8 2022:33.4 2023:31.6 2024:18.3
  SERIES Cabo Verde [CPV] n=22
    2003:0.0 2004:0.0 2005:0.0 2006:0.1 2007:45.3 2008:0.2 2009:18.7 2010:13.3 2011:9.6 2012:17.8 2013:0.0 2014:0.5 2015:0.5 2016:0.3 2017:0.8 2018:0.3 2019:29.8 2020:0.6 2021:17.3 2022:25.2 2023:24.2 2024:0.2
  SERIES The Gambia [GMB] n=22
    2003:0.0 2004:0.0 2005:0.0 2006:2.2 2007:3.6 2008:0.3 2009:0.3 2010:2.5 2011:0.8 2012:3.8 2013:0.9 2014:0.2 2015:0.0 2016:0.3 2017:1.2 2018:7.8 2019:4.1 2020:0.5 2021:5.0 2022:9.3 2023:34.2 2024:6.6
  SERIES Guinea [GIN] n=22
    2003:9.2 2004:4.7 2005:6.3 2006:16.0 2007:41.2 2008:14.1 2009:4.1 2010:42.3 2011:35.3 2012:17.9 2013:25.9 2014:27.5 2015:6.9 2016:5.6 2017:5.2 2018:2.1 2019:1.4 2020:0.8 2021:0.1 2022:0.4 2023:0.7 2024:0.5
  SERIES Liberia [LBR] n=22
    2003:2.7 2004:0.0 2005:0.7 2006:14.0 2007:4.4 2008:26.9 2009:14.2 2010:24.7 2011:14.9 2012:14.3 2013:2.5 2014:0.5 2015:1.5 2016:9.3 2017:8.3 2018:15.6 2019:4.5 2020:2.0 2021:3.1 2022:5.8 2023:7.6 2024:7.5
  SERIES Nigeria [NGA] n=22
    2003:94.8 2004:96.6 2005:97.0 2006:96.8 2007:95.4 2008:93.4 2009:91.0 2010:91.2 2011:93.8 2012:90.2 2013:93.8 2014:90.2 2015:87.1 2016:89.4 2017:89.7 2018:89.8 2019:85.1 2020:86.3 2021:88.4 2022:87.9 2023:86.3 2024:85.6
  SERIES Sierra Leone [SLE] n=22
    2003:0.0 2004:2.4 2005:1.2 2006:2.8 2007:5.0 2008:15.0 2009:0.6 2010:0.0 2011:0.0 2012:0.0 2013:0.0 2014:0.2 2015:0.4 2016:0.1 2017:0.3 2018:1.3 2019:0.4 2020:0.0 2021:0.8 2022:0.1 2023:0.0 2024:0.0
  SERIES Sub-Saharan Africa (48 BACI exporters combined) [SSF] n=22
    2003:37.0 2004:40.8 2005:46.9 2006:52.0 2007:51.5 2008:54.0 2009:47.2 2010:50.3 2011:52.6 2012:50.4 2013:47.5 2014:46.6 2015:33.4 2016:28.0 2017:31.3 2018:34.4 2019:32.7 2020:25.0 2021:26.6 2022:32.3 2023:27.9 2024:29.3
  SERIES World (all BACI exporters combined) [WLD] n=22
    2003:10.1 2004:10.9 2005:13.5 2006:14.8 2007:14.1 2008:17.7 2009:14.7 2010:15.8 2011:17.8 2012:18.5 2013:17.8 2014:16.6 2015:11.6 2016:10.0 2017:11.6 2018:13.5 2019:12.6 2020:9.2 2021:12.1 2022:17.0 2023:14.4 2024:13.1
====================================================================================================
ID s4-labour-rca-lpi | section 4 | type bar | script analysis/s4/labour_test.py
TITLE Testing the labour prediction: RCA in apparel and footwear beside each country's LPI rank, 2023
SUBTITLE Senegal and its peers against two labour-abundant exporters that built these industries. Log scale, 1 = same share as the world.
UNITS RCA index | X HS 2002 chapter (labour-intensive goods) | Y Balassa RCA index, log scale (1 = same share as the world)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.XQ (overall score) | https://api.worldbank.org/v2/country/all/indicator/LP.LPI.OVRL.XQ?source=66&format=json&per_page=20000 | 2026-11-07
SRC World Bank Logistics Performance Index, LP.LPI.OVRL.RK (overall rank, used to check our ranks) | https://api.worldbank.org/v2/en/indicator/LP.LPI.OVRL.RK?downloadformat=csv&source=66 | 2026-11-07
SRC Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), capital stock, employment, human capital, real GDP | https://dataverse.nl/api/access/datafile/554105 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 121, "global_n": 208, "regional": 16, "regional_n": 48, "year": 2023, "index": "RCA in apparel and footwear, HS 61, 62 and 64 combined (1 = highest)"}
TAKEAWAY All six are labour-abundant by her measure (labour ratio 1.9 to 5.4), yet combined RCA in apparel and footwear in 2023 runs from 0.00793 (Mali) to 32.51 (Bangladesh), with Senegal at 0.0924. Senegal also has the worst LPI rank of the six (141 of 160, 1 = best), which is consistent with trade costs holding back labour-intensive exports, but Côte d'Ivoire ranks 50 of 160 with an RCA of 0.11, so logistics cannot be the whole story and this chart does not prove the link.
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. HS 61 and 62 are knitted and woven apparel and HS 64 is footwear, the labour-intensive goods a labour-abundant country is expected to export under Heckscher-Ohlin. The last group treats the three chapters as one product: Senegal 0.0924, Côte d'Ivoire 0.11, Ghana 0.0642, Mali 0.00793, Bangladesh 32.51 and Viet Nam 5.58. 2023 is the latest complete BACI year. The bars sit on a log scale so values from 0.00328 to 44.02 fit one chart, and 1 is the line between an advantage and none. Bangladesh and Viet Nam are the benchmark for what the prediction looks like when it holds. Labour abundance by her second measure, share of the world's workers over share of world GDP (PWT 2023, 173 World Bank economies): Senegal 4.5, Côte d'Ivoire 2.8, Ghana 2.7, Mali 5.4, Bangladesh 2.5 and Viet Nam 1.9. LPI = World Bank Logistics Performance Index, overall score, rank 1 = best logistics. Ranks are computed from the 2018 score, ties share the better rank, and equal the official LPI ranks for all six. 2018 is Senegal's latest edition, because Senegal is not in LPI 2023. Sub-Saharan Africa LPI ranks in 2018: Senegal 28 of 39, Côte d'Ivoire 2 of 39, Ghana 13 of 39 and Mali 10 of 39. LPI 2023 ranks for the countries it covers: Ghana 97 of 139, Mali 88 of 139, Bangladesh 88 of 139 and Viet Nam 43 of 139. Rank on the combined RCA among the 208 World Bank economies exporting in 2023 (1 = highest): Senegal 121 (16 of 48 in Sub-Saharan Africa), Côte d'Ivoire 114, Ghana 131, Mali 182, Bangladesh 1 and Viet Nam 15. A comparison across six countries is not a formal test of Heckscher-Ohlin (her lecture of Oct 15 2026).
OTHER {"y_scale": "log"}
  SERIES Senegal (LPI 2018 rank 141 of 160) [SEN] n=4
    HS 61 Knitted apparel:0.0581 HS 62 Woven apparel:0.0594 HS 64 Footwear:0.19 HS 61, 62 and 64 together:0.0924
  SERIES Côte d'Ivoire (LPI 2018 rank 50 of 160) [CIV] n=4
    HS 61 Knitted apparel:0.00742 HS 62 Woven apparel:0.00987 HS 64 Footwear:0.41 HS 61, 62 and 64 together:0.11
  SERIES Ghana (LPI 2018 rank 106 of 160) [GHA] n=4
    HS 61 Knitted apparel:0.14 HS 62 Woven apparel:0.0107 HS 64 Footwear:0.0189 HS 61, 62 and 64 together:0.0642
  SERIES Mali (LPI 2018 rank 96 of 160) [MLI] n=4
    HS 61 Knitted apparel:0.0124 HS 62 Woven apparel:0.00328 HS 64 Footwear:0.00766 HS 61, 62 and 64 together:0.00793
  SERIES Bangladesh (LPI 2018 rank 100 of 160) [BGD] n=4
    HS 61 Knitted apparel:44.02 HS 62 Woven apparel:40.2 HS 64 Footwear:3.66 HS 61, 62 and 64 together:32.51
  SERIES Viet Nam (LPI 2018 rank 39 of 160) [VNM] n=4
    HS 61 Knitted apparel:3.87 HS 62 Woven apparel:4.34 HS 64 Footwear:10.02 HS 61, 62 and 64 together:5.58
====================================================================================================
ID s4-rca-broad-groups | section 4 | type bar | script analysis/s4/rca.py
TITLE RCA by broad product group, 2023
SUBTITLE Senegal, its peers and Sub-Saharan Africa as a whole. Pick other West African countries with the switcher.
UNITS RCA index | X Broad product group (HS 2002 chapters grouped by sector, listed in the note) | Y Balassa RCA index (1 = same share as the world)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
SRC WITS product metadata (HS sector groups), used for config/product_groups.csv | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
SRC UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
TAKEAWAY In 2023 Senegal has a revealed comparative advantage in Agriculture and food, Fish, Fuels and mining, Chemicals (RCA 2.2, 14.9, 2.3, 1.1) and none in Manufacturing (RCA 0.23).
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Groups from config/product_groups.csv: Agriculture and food (HS 01-02, 04-24), Fish (HS 03), Fuels and mining (HS 25-27, 71), Chemicals (HS 28-38), Manufacturing (HS 39-70, 72-76, 78-96), Other (HS 97). Gold (HS 71) is counted as a primary commodity after UNCTAD. 2023 is the latest complete BACI year. The Sub-Saharan Africa bar treats all 48 Sub-Saharan exporters in BACI as one economy. Inside manufacturing, Senegal's RCA in the labour-intensive apparel and footwear chapters (HS 61, 62 and 64) was 0.06, 0.06 and 0.19 in 2023, together 0.3% of its exports.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=6
    Agriculture and food:2.17 Fish:14.92 Fuels and mining:2.32 Chemicals:1.11 Manufacturing:0.23 Other:0.31
  SERIES Côte d'Ivoire [CIV] n=6
    Agriculture and food:4.84 Fish:0.11 Fuels and mining:1.75 Chemicals:0.2 Manufacturing:0.33 Other:0.21
  SERIES Ghana [GHA] n=6
    Agriculture and food:1.54 Fish:0.56 Fuels and mining:3.89 Chemicals:0.085 Manufacturing:0.0973 Other:0.51
  SERIES Mali [MLI] n=6
    Agriculture and food:0.42 Fish:0.00901 Fuels and mining:4.31 Chemicals:0.0827 Manufacturing:0.12 Other:0.2
  SERIES Benin [BEN] n=6
    Agriculture and food:2.46 Fish:0.0507 Fuels and mining:2.05 Chemicals:0.0382 Manufacturing:0.61 Other:0.16
  SERIES Burkina Faso [BFA] n=6
    Agriculture and food:0.84 Fish:0.000599 Fuels and mining:4.27 Chemicals:0.0181 Manufacturing:0.0873 Other:0.0336
  SERIES Guinea-Bissau [GNB] n=6
    Agriculture and food:9.73 Fish:24.02 Fuels and mining:0.000312 Chemicals:0.00116 Manufacturing:0.0247 Other:0.01
  SERIES Niger [NER] n=6
    Agriculture and food:3.53 Fish:0.14 Fuels and mining:2.46 Chemicals:1.52 Manufacturing:0.0553 Other:0.0239
  SERIES Togo [TGO] n=6
    Agriculture and food:1.94 Fish:0.00794 Fuels and mining:3.7 Chemicals:0.0455 Manufacturing:0.12 Other:0.024
  SERIES Cabo Verde [CPV] n=6
    Agriculture and food:3.92 Fish:18.34 Fuels and mining:1.19 Chemicals:0.0863 Manufacturing:0.5 Other:0.13
  SERIES The Gambia [GMB] n=6
    Agriculture and food:3.66 Fish:20.73 Fuels and mining:2.09 Chemicals:0.0118 Manufacturing:0.22 Other:0.0531
  SERIES Guinea [GIN] n=6
    Agriculture and food:0.23 Fish:0.57 Fuels and mining:4.72 Chemicals:0.0229 Manufacturing:0.0151 Other:0.00633
  SERIES Liberia [LBR] n=6
    Agriculture and food:0.84 Fish:0.00835 Fuels and mining:2.98 Chemicals:0.0167 Manufacturing:0.53 Other:0.0622
  SERIES Nigeria [NGA] n=6
    Agriculture and food:0.52 Fish:0.28 Fuels and mining:4.42 Chemicals:0.19 Manufacturing:0.0512 Other:0.0949
  SERIES Sierra Leone [SLE] n=6
    Agriculture and food:0.57 Fish:1.34 Fuels and mining:4.23 Chemicals:0.0497 Manufacturing:0.12 Other:0.0513
  SERIES Sub-Saharan Africa (48 BACI exporters combined) [SSF] n=6
    Agriculture and food:1.31 Fish:1.3 Fuels and mining:3.05 Chemicals:0.33 Manufacturing:0.37 Other:0.24
====================================================================================================
ID s4-rca-fuels-effect | section 4 | type bar | script analysis/s4/rca.py
TITLE Oil in the denominator: Senegal's non-fuel RCA with and without HS 27, 2024
UNITS RCA index | X HS 2002 chapter (Senegal's ten largest non-fuel export chapters) | Y Balassa RCA index (1 = same share as the world)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
TAKEAWAY First oil cut every non-fuel RCA by about 21% in 2024 purely through the denominator, against 5% in 2023. That is a 16% mechanical drop with no change in what Senegal's farms, boats or plants actually sell abroad.
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Removing fuels drops HS 27 from Senegal's total and from the world total. For every non-fuel chapter the two bars differ by the same factor, (1 - Senegal's fuel share) / (1 - world fuel share) = 0.79 in 2024 and 0.95 in 2023. Fuels were 31.0% of Senegal's 2024 exports (crude oil HS 2709 13.5%, refined products HS 2710 17.2%) against 13.1% for the world. Senegal's non-fuel exports (every chapter except HS 27) were 4,866 million US$ in 2023 and 4,709 million in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
  SERIES All products in the denominator [None] n=10
    HS 71 Gold, precious stones:3.08 HS 28 Inorganic chemicals (phosphoric acid):8.46 HS 25 Salt, stone, cement, phosphates:21.53 HS 03 Fish and seafood:10.98 HS 12 Oil seeds (groundnuts):8.07 HS 26 Ores, slag and ash:2.63 HS 21 Misc. edible preparations:5.33 HS 72 Iron and steel:1.22 HS 08 Fruit and nuts:3.34 HS 16 Prepared meat and fish:6.91
  SERIES Fuels (HS 27) removed from Senegal's and the world's totals [None] n=10
    HS 71 Gold, precious stones:3.88 HS 28 Inorganic chemicals (phosphoric acid):10.66 HS 25 Salt, stone, cement, phosphates:27.13 HS 03 Fish and seafood:13.83 HS 12 Oil seeds (groundnuts):10.16 HS 26 Ores, slag and ash:3.32 HS 21 Misc. edible preparations:6.71 HS 72 Iron and steel:1.54 HS 08 Fruit and nuts:4.21 HS 16 Prepared meat and fish:8.7
====================================================================================================
ID s4-rca-heatmap | section 4 | type heatmap | script analysis/s4/rca.py
TITLE Revealed comparative advantage by HS chapter, Senegal and peers
SUBTITLE Balassa RCA, 2003 to 2024 (use the slider). Colour centred on 1.
UNITS RCA index (1 = same export share as the world) | X Country | Y HS 2002 chapter (RCA capped at 5 for colour)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
TAKEAWAY Senegal's biggest export chapters with RCA above 1 in 2023 are HS 27 Mineral fuels and oils (RCA 1.3, 19% of exports), HS 71 Gold, precious stones (RCA 4.3, 18% of exports), HS 03 Fish and seafood (RCA 14.9, 9% of exports), HS 28 Inorganic chemicals (phosphoric acid) (RCA 9.8, 8% of exports). Its peers are far more concentrated: Côte d'Ivoire in HS 18 Cocoa (RCA 109, 29% of exports), Ghana in HS 18 Cocoa (RCA 28, 8% of exports), Mali in HS 71 Gold, precious stones (RCA 21, 87% of exports). None of the four has an advantage in machinery, electrical equipment or vehicles (HS 84, 85, 87).
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Chapters shown: every chapter where Senegal, Côte d'Ivoire, Ghana, Mali has RCA of 1 or more and at least 1% of its exports in 2023, plus Senegal's ten largest export chapters in 2023 and 2024. The chart opens on 2023, the latest complete BACI year. Rows are sorted by Senegal's 2023 RCA. Cells showing 5 mean 5 or more, exact values are in the top-5 table. Exports are CEPII BACI mirror-reconciled values. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
OTHER {"year_slider": true}
  HX Senegal | Côte d'Ivoire | Ghana | Mali
  HY HS 67 Feathers, artificial flowers, hair articles | HS 25 Salt, stone, cement, phosphates | HS 03 Fish and seafood | HS 16 Prepared meat and fish | HS 28 Inorganic chemicals (phosphoric acid) | HS 21 Misc. edible preparations | HS 08 Fruit and nuts | HS 12 Oil seeds (groundnuts) | HS 07 Vegetables | HS 71 Gold, precious stones | HS 26 Ores, slag and ash | HS 72 Iron and steel | HS 33 Perfumery, cosmetics | HS 27 Mineral fuels and oils | HS 74 Copper | HS 52 Cotton | HS 15 Animal and vegetable oils | HS 89 Ships and boats | HS 18 Cocoa | HS 40 Rubber | HS 01 Live animals
  HZ 5.0 0.0824 0.2 3.45e-05
  HZ 5.0 0.35 0.42 0.0579
  HZ 5.0 0.11 0.56 0.00901
  HZ 5.0 1.92 1.98 0.000161
  HZ 5.0 0.0419 0.15 0.0201
  HZ 5.0 1.35 0.42 0.00896
  HZ 5.0 5.0 4.2 0.46
  HZ 4.48 0.13 0.62 1.02
  HZ 4.46 0.0992 0.56 0.27
  HZ 4.31 4.53 5.0 5.0
  HZ 3.08 0.66 1.39 0.29
  HZ 1.58 0.0288 0.27 0.14
  HZ 1.33 1.1 0.0356 0.00743
  HZ 1.3 1.09 1.4 0.0595
  HZ 1.19 0.26 0.36 0.011
  HZ 1.16 3.46 0.0176 5.0
  HZ 0.88 2.19 1.09 0.12
  HZ 0.52 5.0 0.0102 0.0
  HZ 0.36 5.0 5.0 0.00267
  HZ 0.15 5.0 0.76 0.14
  HZ 0.0154 0.00112 0.24 5.0
  FRAME 2003
   FZ 5.0 0.23 0.11 0.0
   FZ 5.0 0.72 0.26 0.0419
   FZ 5.0 0.33 3.69 0.18
   FZ 5.0 5.0 5.0 0.00222
   FZ 5.0 0.12 0.00658 0.83
   FZ 4.34 5.0 0.17 0.1
   FZ 1.58 5.0 5.0 2.37
   FZ 0.9 0.76 2.11 0.69
   FZ 3.63 0.0575 3.26 1.09
   FZ 0.0517 0.16 3.71 0.34
   FZ 0.0 0.0368 5.0 8.62e-05
   FZ 0.71 0.17 0.0226 0.0213
   FZ 3.8 2.33 0.0329 0.0822
   FZ 0.8 0.81 0.32 0.00109
   FZ 0.53 0.0639 0.25 0.67
   FZ 5.0 5.0 0.53 5.0
   FZ 5.0 2.21 1.03 0.47
   FZ 0.024 2.16 0.32 0.00215
   FZ 0.8 5.0 5.0 0.00684
   FZ 0.084 2.62 0.69 0.23
   FZ 0.4 0.0568 0.54 2.22
  FRAME 2008
   FZ 5.0 0.0421 0.15 0.011
   FZ 5.0 1.8 0.79 0.0301
   FZ 5.0 0.33 2.72 0.0373
   FZ 4.77 5.0 5.0 0.0155
   FZ 5.0 0.12 0.25 0.16
   FZ 4.64 4.11 0.22 0.0237
   FZ 2.06 5.0 5.0 1.1
   FZ 0.55 0.4 2.24 1.51
   FZ 5.0 0.0778 2.87 0.35
   FZ 0.93 0.27 5.0 5.0
   FZ 0.0139 0.32 5.0 0.00112
   FZ 1.58 0.2 0.32 0.0684
   FZ 2.77 1.9 0.0629 0.0791
   FZ 1.28 1.68 0.21 0.0347
   FZ 1.01 0.12 0.36 0.062
   FZ 4.45 3.03 0.48 5.0
   FZ 3.57 2.92 1.0 0.59
   FZ 1.86 0.85 0.66 0.0169
   FZ 0.84 5.0 5.0 0.00577
   FZ 0.11 5.0 0.81 0.0885
   FZ 0.25 0.00407 0.18 5.0
  FRAME 2013
   FZ 5.0 0.4 0.14 0.00241
   FZ 5.0 0.36 0.63 0.0151
   FZ 5.0 0.41 0.51 0.00802
   FZ 2.72 4.83 3.07 0.00194
   FZ 5.0 0.0862 0.13 0.026
   FZ 5.0 2.23 0.23 0.0267
   FZ 4.18 5.0 4.8 0.72
   FZ 2.79 0.34 0.98 1.87
   FZ 5.0 0.04 0.63 0.0497
   FZ 3.75 0.87 5.0 5.0
   FZ 0.0528 0.21 1.37 0.43
   FZ 2.21 0.14 0.17 0.00909
   FZ 2.46 1.24 0.18 0.00979
   FZ 0.38 1.07 1.16 0.000373
   FZ 1.28 0.14 0.34 0.0789
   FZ 2.78 5.0 0.36 5.0
   FZ 3.4 2.77 2.21 0.11
   FZ 2.12 5.0 4.44 0.000295
   FZ 0.71 5.0 5.0 0.0169
   FZ 0.11 5.0 0.42 0.0372
   FZ 0.16 0.00368 0.0414 0.13
  FRAME 2018
   FZ 5.0 0.19 0.47 0.000332
   FZ 5.0 0.23 0.56 0.0587
   FZ 5.0 0.21 0.74 0.0138
   FZ 5.0 3.28 2.64 0.00188
   FZ 5.0 0.12 0.0476 0.0738
   FZ 5.0 2.55 0.13 0.0388
   FZ 3.05 5.0 4.58 0.62
   FZ 2.94 0.35 0.29 1.15
   FZ 5.0 0.052 0.51 0.11
   FZ 4.15 1.69 5.0 5.0
   FZ 3.66 1.24 2.01 0.000434
   FZ 1.02 0.0902 0.11 0.0557
   FZ 1.54 1.63 0.0792 0.0184
   FZ 1.34 1.24 1.67 0.00538
   FZ 0.76 0.18 0.24 0.00212
   FZ 2.28 5.0 0.13 5.0
   FZ 2.63 2.85 1.47 0.0483
   FZ 0.057 1.15 0.00808 0.000269
   FZ 0.55 5.0 5.0 0.0052
   FZ 0.12 5.0 0.33 0.15
   FZ 0.0757 0.000705 0.1 5.0
  FRAME 2023
   FZ 5.0 0.0824 0.2 3.45e-05
   FZ 5.0 0.35 0.42 0.0579
   FZ 5.0 0.11 0.56 0.00901
   FZ 5.0 1.92 1.98 0.000161
   FZ 5.0 0.0419 0.15 0.0201
   FZ 5.0 1.35 0.42 0.00896
   FZ 5.0 5.0 4.2 0.46
   FZ 4.48 0.13 0.62 1.02
   FZ 4.46 0.0992 0.56 0.27
   FZ 4.31 4.53 5.0 5.0
   FZ 3.08 0.66 1.39 0.29
   FZ 1.58 0.0288 0.27 0.14
   FZ 1.33 1.1 0.0356 0.00743
   FZ 1.3 1.09 1.4 0.0595
   FZ 1.19 0.26 0.36 0.011
   FZ 1.16 3.46 0.0176 5.0
   FZ 0.88 2.19 1.09 0.12
   FZ 0.52 5.0 0.0102 0.0
   FZ 0.36 5.0 5.0 0.00267
   FZ 0.15 5.0 0.76 0.14
   FZ 0.0154 0.00112 0.24 5.0
  FRAME 2024
   FZ 5.0 0.0478 0.17 8.56e-05
   FZ 5.0 0.45 0.45 0.0136
   FZ 5.0 0.067 0.26 0.034
   FZ 5.0 0.95 3.18 0.000587
   FZ 5.0 0.0477 0.059 0.0721
   FZ 5.0 1.39 0.24 0.0454
   FZ 3.34 5.0 3.65 2.14
   FZ 5.0 0.17 0.99 5.0
   FZ 3.72 0.0885 1.04 1.04
   FZ 3.08 5.0 5.0 5.0
   FZ 2.63 0.48 2.62 2.18
   FZ 1.22 0.0346 0.13 0.037
   FZ 1.05 1.14 0.0403 0.0178
   FZ 2.36 0.94 2.02 0.77
   FZ 0.87 0.15 0.52 0.0157
   FZ 0.7 5.0 0.0343 5.0
   FZ 0.81 2.1 2.09 0.69
   FZ 0.13 0.61 0.0169 0.00981
   FZ 0.28 5.0 5.0 0.00103
   FZ 0.13 5.0 1.44 0.0235
   FZ 0.0279 0.00238 0.0887 0.19
  DATA-OTHER {"zmid": 1}
====================================================================================================
ID s4-rca-senegal-trend | section 4 | type line | script analysis/s4/rca.py
TITLE Senegal's RCA by broad product group, 2003 to 2024
UNITS RCA index | X Year | Y Balassa RCA index (1 = same share as the world)
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
SRC WITS product metadata (HS sector groups), used for config/product_groups.csv | https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx | 2026-11-07
SRC UNCTADstat product groups (SITC Rev. 3), basis of the commodity vs manufacture split | https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf | 2026-11-07
TAKEAWAY Between 2013 and 2023 Senegal's advantage rose in Fuels and mining, Chemicals and fell in Agriculture and food, Fish, Manufacturing. Manufacturing stayed far below 1 throughout (RCA 0.23 in 2023).
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same groups as the bar chart. The Fuels and mining line mixes refined petroleum from the Dakar refinery, phosphates, cement and gold until 2023, and adds crude oil (HS 2709) in 2024. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
  SERIES Agriculture and food [None] n=22
    2003:2.78 2004:2.54 2005:2.48 2006:3.34 2007:3.16 2008:1.91 2009:2.37 2010:2.55 2011:2.79 2012:1.97 2013:3.09 2014:2.84 2015:2.64 2016:2.26 2017:2.28 2018:2.18 2019:2.54 2020:2.22 2021:2.69 2022:1.92 2023:2.17 2024:2.04
  SERIES Fish [None] n=22
    2003:36.63 2004:34.14 2005:29.45 2006:33.42 2007:34.54 2008:27.28 2009:24.11 2010:21.64 2011:25.51 2012:24.55 2013:26.65 2014:24.37 2015:22.36 2016:21.44 2017:20.51 2018:19.79 2019:17.84 2020:16.82 2021:15.1 2022:11.89 2023:14.92 2024:10.98
  SERIES Fuels and mining [None] n=22
    2003:1.0 2004:1.16 2005:0.94 2006:1.18 2007:1.19 2008:1.56 2009:1.55 2010:1.85 2011:1.37 2012:1.58 2013:1.34 2014:1.51 2015:2.27 2016:2.69 2017:2.32 2018:2.33 2019:2.51 2020:2.9 2021:2.28 2022:2.05 2023:2.32 2024:2.83
  SERIES Chemicals [None] n=22
    2003:2.31 2004:2.75 2005:2.74 2006:1.64 2007:1.6 2008:1.64 2009:1.45 2010:1.29 2011:1.59 2012:1.57 2013:0.88 2014:1.21 2015:0.99 2016:1.12 2017:1.59 2018:1.46 2019:1.15 2020:0.99 2021:1.19 2022:1.77 2023:1.11 2024:0.91
  SERIES Manufacturing [None] n=22
    2003:0.28 2004:0.28 2005:0.37 2006:0.36 2007:0.38 2008:0.39 2009:0.35 2010:0.3 2011:0.3 2012:0.34 2013:0.35 2014:0.3 2015:0.25 2016:0.2 2017:0.21 2018:0.2 2019:0.18 2020:0.22 2021:0.22 2022:0.21 2023:0.23 2024:0.21
====================================================================================================
ID s4-rca-shift-table | section 4 | type table | script analysis/s4/rca.py
TITLE Where Senegal's comparative advantage moved, 2013 to 2023 (and 2024)
UNITS RCA index and % of Senegal's goods exports | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
TAKEAWAY Senegal had 30 chapters above 1 in 2013 and 27 in 2023, covering 91% of its exports. New advantages: HS 26 Ores, slag and ash, HS 69 Ceramics, HS 27 Mineral fuels and oils. Lost: HS 15 Animal and vegetable oils, HS 41 Raw hides and leather, HS 10 Cereals, HS 89 Ships and boats.
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Lists every chapter with RCA above 1 in 2013, 2023 or 2024 that reached at least 0.5% of Senegal's exports in one of those years (7 niche chapters left out). Direction: Rising if RCA grew by a quarter or more, Falling if it lost a fifth or more, otherwise Stable. New advantage and Advantage lost mark crossings of the 1 line. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
  COLUMNS HS chapter | RCA 2013 | RCA 2023 | RCA 2024 | Export share 2023 (%) | Direction 2013 to 2023
  ROW HS 67 Feathers, artificial flowers, hair articles | 35.66 | 31.53 | 31.35 | 1.2 | Stable
  ROW HS 25 Salt, stone, cement, phosphates | 28.39 | 17.02 | 21.53 | 6.0 | Falling
  ROW HS 03 Fish and seafood | 26.65 | 14.92 | 10.98 | 8.6 | Falling
  ROW HS 16 Prepared meat and fish | 2.72 | 9.88 | 6.91 | 2.7 | Rising
  ROW HS 28 Inorganic chemicals (phosphoric acid) | 5.06 | 9.81 | 8.46 | 8.4 | Rising
  ROW HS 21 Misc. edible preparations | 11.92 | 5.95 | 5.33 | 2.8 | Falling
  ROW HS 08 Fruit and nuts | 4.18 | 5.51 | 3.34 | 3.7 | Rising
  ROW HS 12 Oil seeds (groundnuts) | 2.79 | 4.48 | 8.07 | 3.0 | Rising
  ROW HS 07 Vegetables | 6.86 | 4.46 | 3.72 | 1.8 | Falling
  ROW HS 71 Gold, precious stones | 3.75 | 4.31 | 3.08 | 17.9 | Stable
  ROW HS 55 Man-made staple fibres | 5.06 | 4.26 | 3.39 | 0.7 | Stable
  ROW HS 24 Tobacco | 18.61 | 3.89 | 3.6 | 0.9 | Falling
  ROW HS 26 Ores, slag and ash | 0.0528 | 3.08 | 2.63 | 4.8 | New advantage
  ROW HS 69 Ceramics | 0.0391 | 2.34 | 2.82 | 0.6 | New advantage
  ROW HS 31 Fertilisers | 1.05 | 2.09 | 2.1 | 1.0 | Rising
  ROW HS 19 Cereal and flour preparations | 4.69 | 1.64 | 1.37 | 0.8 | Falling
  ROW HS 72 Iron and steel | 2.21 | 1.58 | 1.22 | 3.4 | Falling
  ROW HS 33 Perfumery, cosmetics | 2.46 | 1.33 | 1.05 | 1.0 | Falling
  ROW HS 27 Mineral fuels and oils | 0.38 | 1.3 | 2.36 | 18.7 | New advantage
  ROW HS 23 Food residues, animal feed | 1.09 | 1.19 | 1.02 | 0.6 | Stable
  ROW HS 74 Copper | 1.28 | 1.19 | 0.87 | 1.1 | Stable
  ROW HS 52 Cotton | 2.78 | 1.16 | 0.7 | 0.3 | Falling
  ROW HS 04 Dairy, eggs, honey | 2.72 | 1.03 | 0.46 | 0.5 | Falling
  ROW HS 15 Animal and vegetable oils | 3.4 | 0.88 | 0.81 | 0.6 | Advantage lost
  ROW HS 41 Raw hides and leather | 6.65 | 0.82 | 0.22 | 0.1 | Advantage lost
  ROW HS 10 Cereals | 1.91 | 0.64 | 1.04 | 0.5 | Advantage lost
  ROW HS 89 Ships and boats | 2.12 | 0.52 | 0.13 | 0.3 | Advantage lost
====================================================================================================
ID s4-resource-rents | section 4 | type line | script analysis/s4/endowments.py
TITLE Natural resource rents, % of GDP, 2003 to 2021
UNITS percent of GDP | X Year | Y Total natural resource rents, % of GDP
SRC World Bank WDI, NY.GDP.TOTL.RT.ZS (total natural resources rents, % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.TOTL.RT.ZS?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC BCEAO, Balance des paiements et position extérieure globale du Sénégal 2024 (date of first oil at Sangomar) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
RANK {"global": 73, "global_n": 197, "regional": 33, "regional_n": 46, "year": 2021, "index": "natural resource rents % of GDP (WDI, 1 = highest share)"}
TAKEAWAY At 4.4% of GDP in 2021, Senegal's resource rents were above the world's 3.1% but well below Sub-Saharan Africa's 10.0% and below Ghana (13.3%) and Mali (18.4%). It ranks 73 of 197 worldwide and 33 of 46 in the region, so before oil Senegal was only mildly resource-rich.
NOTE Rents = the value of extracted oil, gas, coal, minerals and forest products minus their production cost, as a share of GDP (World Bank method). The WDI series stops in 2021, before Senegal's first oil in 2024 (BCEAO) and gas, so later years use the fuel share of exports from BACI instead (see the fuels chart). Senegal's 2021 rents are mineral 2.9% (phosphates, gold), forest 1.5%, gas 0.0026% and oil 0.0% of GDP. Rank 1 = highest rents share.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=19
    2003:2.7 2004:2.0 2005:2.0 2006:2.0 2007:2.3 2008:3.1 2009:3.8 2010:3.0 2011:3.6 2012:4.9 2013:3.4 2014:3.2 2015:3.5 2016:4.0 2017:3.2 2018:2.9 2019:2.8 2020:2.9 2021:4.4
  SERIES Côte d'Ivoire [CIV] n=19
    2003:2.6 2004:2.5 2005:3.7 2006:5.6 2007:5.0 2008:5.6 2009:3.9 2010:4.3 2011:5.5 2012:5.4 2013:4.2 2014:3.4 2015:3.1 2016:3.2 2017:3.4 2018:3.1 2019:3.0 2020:2.6 2021:4.7
  SERIES Ghana [GHA] n=19
    2003:15.6 2004:12.4 2005:11.7 2006:7.6 2007:8.8 2008:9.2 2009:10.8 2010:10.1 2011:16.1 2012:15.8 2013:10.9 2014:12.2 2015:10.6 2016:8.6 2017:10.4 2018:9.8 2019:9.8 2020:8.5 2021:13.3
  SERIES Mali [MLI] n=19
    2003:5.3 2004:3.9 2005:2.8 2006:7.4 2007:7.9 2008:6.9 2009:8.6 2010:7.7 2011:8.9 2012:12.1 2013:8.5 2014:7.2 2015:7.4 2016:9.0 2017:7.8 2018:7.7 2019:7.9 2020:9.5 2021:18.4
  SERIES Benin [BEN] n=19
    2003:4.1 2004:3.1 2005:3.1 2006:3.0 2007:3.6 2008:3.6 2009:3.7 2010:3.4 2011:3.5 2012:3.9 2013:3.6 2014:3.7 2015:4.3 2016:4.5 2017:4.1 2018:2.6 2019:2.5 2020:2.4 2021:2.3
  SERIES Burkina Faso [BFA] n=19
    2003:6.3 2004:5.4 2005:6.4 2006:6.4 2007:7.8 2008:8.6 2009:9.6 2010:11.1 2011:13.6 2012:12.4 2013:10.8 2014:10.3 2015:11.6 2016:12.6 2017:12.3 2018:8.9 2019:8.3 2020:9.2 2021:20.1
  SERIES Guinea-Bissau [GNB] n=19
    2003:17.8 2004:14.1 2005:13.4 2006:13.4 2007:16.7 2008:16.0 2009:17.2 2010:14.9 2011:13.2 2012:17.1 2013:16.9 2014:18.7 2015:19.9 2016:18.7 2017:16.0 2018:9.9 2019:9.9 2020:11.2 2021:10.4
  SERIES Niger [NER] n=19
    2003:9.3 2004:7.5 2005:7.2 2006:6.9 2007:8.3 2008:7.9 2009:8.0 2010:6.9 2011:8.1 2012:10.3 2013:11.5 2014:10.3 2015:9.7 2016:9.7 2017:9.4 2018:6.8 2019:5.8 2020:5.6 2021:6.4
  SERIES Togo [TGO] n=19
    2003:9.3 2004:6.3 2005:6.9 2006:8.4 2007:10.5 2008:15.2 2009:14.7 2010:11.3 2011:17.9 2012:21.0 2013:15.6 2014:13.4 2015:12.7 2016:9.0 2017:7.8 2018:4.9 2019:4.3 2020:4.7 2021:7.9
  SERIES Cabo Verde [CPV] n=19
    2003:14.4 2004:25.7 2005:32.2 2006:30.9 2007:22.1 2008:49.2 2009:21.7 2010:33.3 2011:40.1 2012:25.1 2013:16.6 2014:12.0 2015:9.5 2016:10.2 2017:12.3 2018:14.3 2019:13.2 2020:11.6 2021:17.7
  SERIES The Gambia [GMB] n=19
    2003:6.1 2004:2.5 2005:2.6 2006:2.7 2007:3.0 2008:3.2 2009:3.3 2010:3.0 2011:4.5 2012:5.8 2013:5.9 2014:5.2 2015:5.6 2016:6.6 2017:6.5 2018:2.7 2019:2.8 2020:3.0 2021:2.9
  SERIES Guinea [GIN] n=19
    2003:14.9 2004:14.2 2005:21.1 2006:17.8 2007:16.3 2008:15.2 2009:15.6 2010:15.3 2011:18.2 2012:16.6 2013:14.3 2014:14.9 2015:14.1 2016:18.1 2017:19.0 2018:13.7 2019:4.7 2020:4.8 2021:4.5
  SERIES Liberia [LBR] n=19
    2003:34.2 2004:19.8 2005:20.1 2006:17.6 2007:21.6 2008:21.8 2009:22.1 2010:18.4 2011:23.3 2012:26.7 2013:28.4 2014:26.2 2015:19.4 2016:20.1 2017:21.3 2018:14.0 2019:14.3 2020:17.5 2021:21.9
  SERIES Nigeria [NGA] n=19
    2003:15.5 2004:16.8 2005:19.4 2006:16.7 2007:15.9 2008:17.6 2009:10.7 2010:13.8 2011:17.6 2012:15.1 2013:11.6 2014:8.8 2015:4.6 2016:4.7 2017:7.8 2018:9.8 2019:8.4 2020:5.1 2021:8.6
  SERIES Sierra Leone [SLE] n=19
    2003:12.9 2004:11.1 2005:9.9 2006:9.4 2007:12.3 2008:11.6 2009:12.3 2010:10.5 2011:11.0 2012:9.8 2013:7.2 2014:8.0 2015:10.6 2016:14.7 2017:14.9 2018:8.6 2019:7.5 2020:8.2 2021:9.0
  SERIES Sub-Saharan Africa [SSF] n=19
    2003:9.3 2004:10.2 2005:12.7 2006:13.1 2007:14.2 2008:18.3 2009:10.7 2010:12.9 2011:15.5 2012:13.6 2013:11.7 2014:9.6 2015:6.4 2016:6.8 2017:8.3 2018:8.6 2019:7.7 2020:6.0 2021:10.0
  SERIES World [WLD] n=19
    2003:2.0 2004:2.5 2005:3.2 2006:3.5 2007:3.6 2008:5.0 2009:2.8 2010:3.7 2011:4.8 2012:4.1 2013:3.6 2014:3.1 2015:1.7 2016:1.6 2017:2.0 2018:2.5 2019:2.2 2020:1.5 2021:3.1
====================================================================================================
ID s4-top5-peers | section 4 | type table | script analysis/s4/rca.py
TITLE Top five industries by RCA, Senegal and peers, 2023
UNITS RCA index and % of each country's goods exports | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
TAKEAWAY Senegal's top five in 2023 span 5 broad groups (Agriculture and food, Chemicals, Fish, Fuels and mining, Manufacturing), a wider base than its peers: Côte d'Ivoire tops out in HS 18 Cocoa (RCA 109), Ghana tops out in HS 18 Cocoa (RCA 28), Mali tops out in HS 71 Gold, precious stones (RCA 21).
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Same Problem Set 1 method applied to each country in 2023, the latest complete BACI year. A very high RCA on a small share means a niche product, so read the two columns together.
  COLUMNS Country | Rank | HS chapter | RCA 2023 | Share of exports 2023 (%)
  ROW Senegal | 1 | HS 67 Feathers, artificial flowers, hair articles | 31.53 | 1.2
  ROW Senegal | 2 | HS 25 Salt, stone, cement, phosphates | 17.02 | 6.0
  ROW Senegal | 3 | HS 03 Fish and seafood | 14.92 | 8.6
  ROW Senegal | 4 | HS 16 Prepared meat and fish | 9.88 | 2.7
  ROW Senegal | 5 | HS 28 Inorganic chemicals (phosphoric acid) | 9.81 | 8.4
  ROW Côte d'Ivoire | 1 | HS 18 Cocoa | 109.27 | 29.4
  ROW Côte d'Ivoire | 2 | HS 08 Fruit and nuts | 12.45 | 8.3
  ROW Côte d'Ivoire | 3 | HS 40 Rubber | 11.03 | 10.6
  ROW Côte d'Ivoire | 4 | HS 89 Ships and boats | 7.2 | 4.3
  ROW Côte d'Ivoire | 5 | HS 71 Gold, precious stones | 4.53 | 18.9
  ROW Ghana | 1 | HS 18 Cocoa | 28.31 | 7.6
  ROW Ghana | 2 | HS 71 Gold, precious stones | 13.71 | 57.0
  ROW Ghana | 3 | HS 78 Lead | 5.32 | 0.2
  ROW Ghana | 4 | HS 08 Fruit and nuts | 4.2 | 2.8
  ROW Ghana | 5 | HS 69 Ceramics | 2.47 | 0.6
  ROW Mali | 1 | HS 71 Gold, precious stones | 20.88 | 86.9
  ROW Mali | 2 | HS 52 Cotton | 19.44 | 4.3
  ROW Mali | 3 | HS 01 Live animals | 14.01 | 1.8
  ROW Mali | 4 | HS 13 Gums and resins | 7.07 | 0.3
  ROW Mali | 5 | HS 78 Lead | 1.57 | 0.1
====================================================================================================
ID s4-top5-rca | section 4 | type table | script analysis/s4/rca.py
TITLE Senegal's top five industries by RCA, 2024 (Problem Set 1 method)
UNITS RCA index, % of exports, and rank (1 = highest RCA) | X None | Y None
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), exports by exporter, HS6 and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC CEPII BACI documentation page | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Four of Senegal's five strongest RCAs in 2024 rest on natural resources or farmland (HS 25 Salt, stone, cement, phosphates, HS 03 Fish and seafood, HS 28 Inorganic chemicals (phosphoric acid), HS 12 Oil seeds (groundnuts)). The other one is a niche: HS 67 Feathers, artificial flowers, hair articles at 1.2% of exports. The largest of the five, HS 28 Inorganic chemicals (phosphoric acid), ranks 8 of 208 economies worldwide and 3 of 48 in Sub-Saharan Africa.
NOTE Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports). RCA above 1 means revealed comparative advantage. Ranked as in Problem Set 1, Q1: compute RCA for every HS2 chapter and keep the five highest. Ranks compare Senegal's RCA in that chapter with every World Bank economy that exported anything in 2024, 208 economies (RCA counted as 0 if the economy does not export the chapter). The 18 other BACI exporter codes, territories and unspecified areas that are not World Bank economies, are left out. Sub-Saharan Africa follows the World Bank region list. Together the five chapters are 25% of Senegal's 2024 exports. 2024 is the newest and least complete BACI year (world exports 7.0% below WDI's WTO-based total), so treat 2024 values as provisional.
  COLUMNS Rank | HS chapter | RCA 2024 | RCA 2023 | RCA 2014 | Share of exports 2024 (%) | World rank 2024 | Sub-Saharan Africa rank 2024
  ROW 1 | HS 67 Feathers, artificial flowers, hair articles | 31.35 | 31.53 | 40.4 | 1.2 | 2 of 208 | 1 of 48
  ROW 2 | HS 25 Salt, stone, cement, phosphates | 21.53 | 17.02 | 29.29 | 6.2 | 8 of 208 | 3 of 48
  ROW 3 | HS 03 Fish and seafood | 10.98 | 14.92 | 24.37 | 6.2 | 25 of 208 | 5 of 48
  ROW 4 | HS 28 Inorganic chemicals (phosphoric acid) | 8.46 | 9.81 | 8.55 | 6.7 | 8 of 208 | 3 of 48
  ROW 5 | HS 12 Oil seeds (groundnuts) | 8.07 | 4.48 | 1.17 | 4.8 | 15 of 208 | 9 of 48
====================================================================================================
ID s5-eora-gap-check | section 5 | type table | script analysis/s5/sources.py
TITLE Is gold the export Eora misses? Eora export totals vs WDI and BACI gold exports, 2015
UNITS USD million (current) and percent | X None | Y None
SRC UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07
SRC World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), goods exports by exporter, HS chapter and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
TAKEAWAY Yes for both Ghana and Mali: in 2015 Mali's Eora export total (USD 552 million) is below its BACI gold exports alone (USD 3,087 million, 85.7% of goods exports), and Ghana's (USD 4,484 million) is below its gold exports (USD 7,113 million, 46.6%). Eora's input-output tables miss much of the gold trade, so Ghana's and Mali's GVC shares describe only part of their exports.
NOTE Our review of the value chain data asked whether gold explains Eora's low export totals for Ghana and Mali. BACI records exports by product, so HS 71 (gold, precious stones and metals) can be compared with Eora's total. BACI is used here for product mix only (trade totals on this site come from WDI), and its totals are partner-reported, so they also differ from WDI. Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted.
  COLUMNS Economy | ISO3 | Year | Eora gross exports, USD million | WDI exports of goods and services, USD million | Eora as % of WDI | BACI goods exports, USD million | BACI HS 71 (gold, precious stones), USD million | HS 71 as % of BACI goods exports | Eora total below gold exports alone?
  ROW Senegal | SEN | 2015 | 2031.0 | 4031.0 | 50.4 | 3099.0 | 356.0 | 11.5 | no
  ROW Côte d'Ivoire | CIV | 2015 | 6247.0 | 12533.0 | 49.8 | 14389.0 | 785.0 | 5.5 | no
  ROW Ghana | GHA | 2015 | 4484.0 | 16725.0 | 26.8 | 15261.0 | 7113.0 | 46.6 | yes
  ROW Mali | MLI | 2015 | 552.0 | 3152.0 | 17.5 | 3600.0 | 3087.0 | 85.7 | yes
====================================================================================================
ID s5-eora-peers-split | section 5 | type bar | script analysis/s5/sources.py
TITLE Backward vs forward participation, Senegal and peers, 2015 (UNCTAD-Eora)
UNITS percent of gross exports | X Measure | Y Percent of gross exports
SRC UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07
SRC UNCTAD-Eora GVC database web page (definitions, year status, exclusion list) | https://worldmrio.com/unctadgvc/ | 2026-11-07
TAKEAWAY Ghana and Mali, which TiVA does not cover, look upstream in Eora: Ghana 43.0% forward vs 8.6% backward, Mali 23.6% vs 11.5%. Raw gold is Ghana's largest export chapter and most of Mali's goods exports (HS 71 gold was 46.6% of Ghana's and 85.7% of Mali's goods exports in 2015 in BACI, see s5-eora-gap-check), which fits a forward position: other countries refine and re-export it. Both show little foreign content in their own exports (backward rank 155 and 137 of 174, 1 = highest). Eora also puts Senegal at 32.0% forward vs 11.8% backward, the reading TiVA contradicts.
NOTE Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted. Eora shows every one of the four with forward above backward, including Senegal, while OECD TiVA shows Senegal with backward above forward (s5-sources-disagree). We never call Senegal upstream from Eora alone. Ranks on backward in 2015 among 174 Eora economies (1 = highest): Senegal 133, Ghana 155, Mali 137. On forward: Senegal 46, Ghana 10, Mali 111.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=3
    Backward:11.8 Forward:32.0 Total GVC participation:43.8
  SERIES Côte d'Ivoire [CIV] n=3
    Backward:7.4 Forward:34.6 Total GVC participation:42.1
  SERIES Ghana [GHA] n=3
    Backward:8.6 Forward:43.0 Total GVC participation:51.6
  SERIES Mali [MLI] n=3
    Backward:11.5 Forward:23.6 Total GVC participation:35.2
====================================================================================================
ID s5-eora-peers | section 5 | type line | script analysis/s5/sources.py
TITLE GVC participation of Senegal and its peers, 1990-2015 (UNCTAD-Eora, the only source with Ghana and Mali)
UNITS percent of gross exports | X Year | Y GVC participation (backward + forward), % of gross exports
SRC UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07
SRC UNCTAD-Eora GVC database web page (definitions, year status, exclusion list) | https://worldmrio.com/unctadgvc/ | 2026-11-07
SRC World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07
TAKEAWAY In Eora's data Ghana shows the highest participation of the four in 2015 (51.6%), then Senegal 43.8%, Côte d'Ivoire 42.1% and Mali 35.2%. Ghana's is mostly forward (43.0%), consistent with raw gold feeding other countries' exports (HS 71 gold was 46.6% of Ghana's and 85.7% of Mali's goods exports in 2015 in BACI, see s5-eora-gap-check). Senegal ranks 109 of 174 economies worldwide and 25 of 37 Sub-Saharan economies in Eora (1 = highest). These numbers rest on export totals that cover only part of each country's trade (s5-export-coverage), so read them as rough.
NOTE Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted. Participation = (FVA + DVX) / gross exports, where Eora's gross exports equal DVA + FVA by definition. Rank on participation in 2015 among the 174 Eora economies with data (1 = highest): Senegal 109, Côte d'Ivoire 122, Ghana 76, Mali 155. Among 37 Sub-Saharan economies: Senegal 25, Côte d'Ivoire 30, Ghana 14, Mali 36. Eora's own exclusion list drops Benin, Burkina Faso and Guinea for data quality, so they could not be added as peers here.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=26
    1990:33.5 1991:33.4 1992:33.7 1993:33.5 1994:36.5 1995:37.6 1996:38.2 1997:39.3 1998:38.8 1999:39.3 2000:40.9 2001:40.7 2002:40.6 2003:39.7 2004:40.3 2005:41.5 2006:43.7 2007:45.2 2008:47.0 2009:42.8 2010:44.0 2011:45.9 2012:45.7 2013:46.2 2014:46.0 2015:43.8
  SERIES Côte d'Ivoire [CIV] n=26
    1990:36.9 1991:37.0 1992:36.4 1993:35.0 1994:37.0 1995:37.9 1996:38.5 1997:38.4 1998:37.7 1999:37.2 2000:39.6 2001:39.9 2002:39.6 2003:40.0 2004:41.8 2005:42.8 2006:45.2 2007:46.2 2008:47.0 2009:43.6 2010:45.1 2011:45.7 2012:45.4 2013:44.9 2014:44.4 2015:42.1
  SERIES Ghana [GHA] n=26
    1990:41.9 1991:42.6 1992:42.9 1993:42.9 1994:45.3 1995:46.1 1996:47.2 1997:47.0 1998:47.5 1999:47.4 2000:50.7 2001:51.5 2002:51.0 2003:51.3 2004:52.6 2005:53.3 2006:54.4 2007:54.9 2008:55.9 2009:52.7 2010:54.2 2011:55.6 2012:54.9 2013:54.3 2014:53.8 2015:51.6
  SERIES Mali [MLI] n=26
    1990:33.1 1991:33.3 1992:35.1 1993:34.2 1994:39.9 1995:38.3 1996:38.6 1997:38.5 1998:38.3 1999:39.2 2000:43.1 2001:42.4 2002:41.5 2003:41.1 2004:41.0 2005:42.1 2006:42.6 2007:42.0 2008:40.5 2009:37.0 2010:35.8 2011:38.8 2012:38.2 2013:38.2 2014:38.0 2015:35.2
====================================================================================================
ID s5-export-coverage | section 5 | type line | script analysis/s5/sources.py
TITLE Data quality check: each GVC source's gross exports as a share of WDI exports of goods and services
UNITS percent of WDI exports | X Year | Y Source gross exports / WDI exports of goods and services, %
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07
SRC World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07
TAKEAWAY TiVA's export base for Senegal is 88.9% of WDI exports in 2022 (average 81.7%), while Eora's is only 50.4% in 2015 (average 57.3%). For Ghana Eora covers 38.5% on average and for Mali 19.9%, so the Ghana and Mali GVC shares rest on a small slice of their real exports. This is why TiVA is our main source.
NOTE A GVC share is only as good as the export total under it. This chart divides each source's gross exports by WDI exports of goods and services (NE.EXP.GNFS.CD) for the same year. TiVA covers 78.2-90.1% of Senegal's WDI exports over 1995-2022. Eora covers 43.5-68.4% for Senegal, 26.8-48.1% for Ghana and 15.6-27.6% for Mali over 1990-2015. Eora's 2016-2018 values (provisional and nowcast) are not shown. Neither source will match WDI exactly, since input-output tables are balanced to national accounts and re-exports are treated differently, but a ratio far below 100% means the source misses much of the country's trade.
OTHER {"peer_switcher": true}
  SERIES Senegal: TiVA [SEN] n=28
    1995:78.6 1996:85.9 1997:90.1 1998:82.0 1999:80.1 2000:78.2 2001:78.8 2002:78.4 2003:80.5 2004:80.5 2005:81.0 2006:79.8 2007:82.7 2008:82.2 2009:81.0 2010:81.5 2011:81.2 2012:82.5 2013:81.9 2014:81.2 2015:80.2 2016:81.4 2017:81.5 2018:80.9 2019:81.4 2020:83.8 2021:82.6 2022:88.9
  SERIES Côte d'Ivoire: TiVA [CIV] n=28
    1995:73.6 1996:78.4 1997:80.8 1998:80.3 1999:74.3 2000:74.9 2001:79.9 2002:79.9 2003:84.0 2004:85.9 2005:89.0 2006:88.3 2007:86.5 2008:86.5 2009:80.8 2010:86.3 2011:80.9 2012:82.2 2013:83.4 2014:80.6 2015:79.4 2016:80.2 2017:85.4 2018:90.5 2019:90.2 2020:84.8 2021:87.5 2022:91.8
  SERIES Senegal: Eora [SEN] n=26
    1990:43.5 1991:52.6 1992:55.2 1993:59.8 1994:55.8 1995:52.8 1996:63.6 1997:65.1 1998:67.8 1999:49.7 2000:54.7 2001:68.4 2002:62.8 2003:64.2 2004:60.8 2005:58.8 2006:63.6 2007:58.7 2008:53.5 2009:51.2 2010:66.9 2011:54.7 2012:51.4 2013:52.5 2014:51.2 2015:50.4
  SERIES Côte d'Ivoire: Eora [CIV] n=26
    1990:40.1 1991:41.8 1992:42.7 1993:40.3 1994:41.4 1995:36.9 1996:37.4 1997:37.9 1998:37.8 1999:36.9 2000:40.7 2001:41.3 2002:38.6 2003:42.0 2004:43.8 2005:44.5 2006:48.0 2007:52.3 2008:52.0 2009:42.7 2010:52.5 2011:46.5 2012:46.8 2013:52.2 2014:48.8 2015:49.8
  SERIES Ghana: Eora [GHA] n=26
    1990:44.1 1991:42.1 1992:48.1 1993:39.8 1994:40.0 1995:43.7 1996:33.7 1997:34.9 1998:37.9 1999:40.2 2000:44.3 2001:42.6 2002:41.7 2003:41.5 2004:42.8 2005:42.9 2006:40.2 2007:39.8 2008:39.5 2009:35.8 2010:37.8 2011:30.8 2012:27.2 2013:30.1 2014:32.3 2015:26.8
  SERIES Mali: Eora [MLI] n=26
    1990:23.6 1991:21.2 1992:24.0 1993:21.0 1994:21.8 1995:20.3 1996:23.7 1997:22.7 1998:22.8 1999:21.4 2000:27.6 2001:19.5 2002:17.7 2003:17.8 2004:17.2 2005:16.8 2006:15.6 2007:17.9 2008:16.3 2009:16.2 2010:23.9 2011:18.9 2012:15.6 2013:16.9 2014:18.2 2015:17.5
====================================================================================================
ID s5-foreign-content-share | section 5 | type line | script analysis/s5/tiva.py
TITLE Foreign value added as a share of gross exports, 1995-2022 (OECD TiVA)
UNITS percent of gross exports | X Year | Y Foreign value added, % of gross exports
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal's foreign content of exports was 27.0% in 2022, below the median of the 80 TiVA economies (27.4%) and above the median of the 8 Sub-Saharan economies in TiVA (13.4%). It ranks 42 of 80 economies worldwide and 1 of 8 Sub-Saharan economies on foreign content (1 = highest), against 16.2% for Côte d'Ivoire.
NOTE Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). The same number is the backward participation share. Medians are computed each year across the 80 TiVA economies and across the 8 Sub-Saharan economies in TiVA (Angola, Côte d'Ivoire, Cameroon, Democratic Republic of the Congo, Nigeria, Senegal, Sao Tome and Principe, South Africa). Sub-Saharan membership from the World Bank region list. A high foreign share is not good or bad in itself: it shows how much a country's exports lean on imported inputs (and how exposed they are to foreign supply shocks, the Tohoku reading).
OTHER {"peer_switcher": false}
  SERIES Senegal: foreign content [SEN] n=28
    1995:23.4 1996:24.0 1997:24.3 1998:26.1 1999:26.8 2000:30.2 2001:29.3 2002:28.6 2003:27.2 2004:27.1 2005:26.4 2006:25.4 2007:25.9 2008:27.1 2009:23.8 2010:23.3 2011:25.9 2012:26.7 2013:26.1 2014:26.6 2015:20.0 2016:18.4 2017:20.5 2018:23.0 2019:22.0 2020:22.1 2021:24.1 2022:27.0
  SERIES Côte d'Ivoire: foreign content [CIV] n=28
    1995:15.2 1996:16.8 1997:16.7 1998:16.7 1999:14.3 2000:16.2 2001:15.9 2002:16.1 2003:15.4 2004:17.6 2005:19.5 2006:19.3 2007:19.1 2008:17.8 2009:17.9 2010:17.3 2011:14.0 2012:14.9 2013:11.4 2014:9.6 2015:9.1 2016:8.1 2017:10.3 2018:12.4 2019:11.8 2020:10.3 2021:10.9 2022:16.2
  SERIES Median of 80 TiVA economies [None] n=28
    1995:18.9 1996:19.4 1997:20.2 1998:20.7 1999:20.9 2000:22.0 2001:21.8 2002:21.1 2003:21.7 2004:21.8 2005:21.8 2006:23.2 2007:22.8 2008:23.9 2009:20.6 2010:22.6 2011:24.4 2012:24.4 2013:23.3 2014:23.8 2015:22.7 2016:22.3 2017:23.0 2018:23.5 2019:23.7 2020:23.2 2021:24.3 2022:27.4
  SERIES Median of 8 Sub-Saharan economies in TiVA [None] n=28
    1995:14.3 1996:15.7 1997:15.7 1998:16.0 1999:14.5 2000:16.4 2001:17.3 2002:16.7 2003:15.1 2004:14.9 2005:16.8 2006:17.3 2007:18.8 2008:17.8 2009:17.8 2010:16.2 2011:14.3 2012:15.7 2013:14.6 2014:14.4 2015:11.4 2016:9.6 2017:10.5 2018:11.5 2019:11.9 2020:8.8 2021:10.2 2022:13.4
====================================================================================================
ID s5-forward-foreign-industries | section 5 | type table | script analysis/s5/sectors.py
TITLE Where Senegal's forward participation goes: foreign exporting industries that carry Senegalese value added, 2022 (OECD TiVA)
UNITS percent of Senegal's gross exports and USD million (current) | X None | Y None
SRC OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
TAKEAWAY Senegal's value added travels onward mostly inside other countries' exports of precious and non-ferrous metals (2.12% of Senegal's gross exports), food, beverages and tobacco (1.65%) and chemicals (1.58%). These eight foreign industries carry 50.1% of Senegal's 18.5% forward participation.
NOTE TiVA's FEXGR_DVA by industry splits Senegal's forward participation by the industry of the FOREIGN exporter that embodies Senegalese value added, not by Senegal's own industry (OECD coverage workbook: 'VA source country, exporting industry'). So this table says inside which foreign industries' exports Senegal's value added travels. It cannot say which Senegalese industry is upstream (the World Bank sector forwardness chart does that). USD values = share x Senegal's gross exports, since TiVA publishes no DVX level.
  COLUMNS Foreign exporting industry (TiVA) | Senegalese value added carried, % of Senegal's gross exports | USD million
  ROW Precious and non-ferrous metals | 2.12 | 139.8
  ROW Food, beverages and tobacco | 1.65 | 109.0
  ROW Chemicals | 1.58 | 104.4
  ROW Coke and refined petroleum | 0.87 | 57.5
  ROW Textiles, apparel and leather | 0.82 | 54.2
  ROW Manufacture of computer, electronic and optical products | 0.77 | 50.6
  ROW Wholesale and retail trade | 0.75 | 49.3
  ROW Basic iron and steel | 0.72 | 47.4
  ROW All foreign industries | 18.53 | 1221.7
====================================================================================================
ID s5-forwardness-country | section 5 | type line | script analysis/s5/sources.py
TITLE Upstream or downstream? World Bank forwardness index for Senegal and Côte d'Ivoire on two input-output tables
UNITS index from -1 to 1 | X Year | Y Forwardness index, -1 (downstream) to 1 (upstream)
SRC World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
SRC World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07
RANK {"global": 47, "global_n": 80, "regional": 8, "regional_n": 8, "year": 2022, "index": "World Bank forwardness, OECD tables (1 = most upstream)"}
TAKEAWAY On the OECD tables Senegal's forwardness is negative in 28 of 28 years (-0.15 in 2022), so it leans downstream, processing imported inputs. On the Eora tables it is positive in 26 of 26 years (0.46 in 2015), which would say upstream. In the overlap year 2015 the two readings are -0.12 and 0.46. We follow the OECD reading, our main source: downstream-leaning, ranked 47 of 80 economies worldwide and 8 of 8 Sub-Saharan economies on forwardness in 2022 (1 = most upstream). Côte d'Ivoire is at 0.22 on the OECD tables.
NOTE World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. The World Bank applies the same formula to two sets of input-output tables: the OECD inter-country tables behind TiVA, and the Eora26 tables. For Senegal the sign flips with the table, so the upstream-or-downstream verdict depends on the data source, not the formula. The OECD-based result is our main reading, because OECD TiVA is the main value chain source on this site. Rank among the 80 economies on the OECD tables in 2022: Senegal 47 of 80 worldwide and 8 of 8 in Sub-Saharan Africa (1 = most upstream). Warning: UNCTAD-Eora's export totals for West Africa are far below WDI exports of goods and services, so its shares rest on incomplete trade data. Ghana and Mali appear in no other GVC source. Only 1990-2015 are Eora table estimates (2016-2017 are provisional, 2018 is a nowcast), so those later years are not charted.
OTHER {"peer_switcher": false}
  SERIES Senegal: OECD tables (1995-2022) [SEN] n=28
    1995:-0.19 1996:-0.2 1997:-0.26 1998:-0.29 1999:-0.27 2000:-0.31 2001:-0.32 2002:-0.33 2003:-0.24 2004:-0.25 2005:-0.24 2006:-0.28 2007:-0.31 2008:-0.28 2009:-0.25 2010:-0.18 2011:-0.25 2012:-0.24 2013:-0.2 2014:-0.24 2015:-0.12 2016:-0.1 2017:-0.14 2018:-0.21 2019:-0.17 2020:-0.11 2021:-0.13 2022:-0.15
  SERIES Senegal: Eora tables (1990-2015) [SEN] n=26
    1990:0.5 1991:0.46 1992:0.39 1993:0.35 1994:0.32 1995:0.29 1996:0.32 1997:0.32 1998:0.39 1999:0.23 2000:0.19 2001:0.33 2002:0.34 2003:0.33 2004:0.33 2005:0.34 2006:0.38 2007:0.39 2008:0.41 2009:0.39 2010:0.41 2011:0.4 2012:0.41 2013:0.42 2014:0.44 2015:0.46
  SERIES Côte d'Ivoire: OECD tables (1995-2022) [CIV] n=28
    1995:0.1 1996:0.02 1997:-0.01 1998:-0.01 1999:0.1 2000:0.02 2001:0.01 2002:0.0 2003:0.04 2004:-0.02 2005:-0.11 2006:-0.05 2007:-0.04 2008:-0.01 2009:-0.05 2010:-0.07 2011:0.13 2012:0.06 2013:0.18 2014:0.27 2015:0.3 2016:0.36 2017:0.35 2018:0.31 2019:0.32 2020:0.37 2021:0.35 2022:0.22
  SERIES Côte d'Ivoire: Eora tables (1990-2015) [CIV] n=26
    1990:0.39 1991:0.43 1992:0.5 1993:0.58 1994:0.5 1995:0.53 1996:0.53 1997:0.53 1998:0.55 1999:0.58 2000:0.58 2001:0.59 2002:0.6 2003:0.58 2004:0.56 2005:0.54 2006:0.55 2007:0.56 2008:0.57 2009:0.58 2010:0.57 2011:0.57 2012:0.58 2013:0.59 2014:0.59 2015:0.6
====================================================================================================
ID s5-forwardness-sectors | section 5 | type bar | script analysis/s5/sectors.py
TITLE Upstream or downstream by sector: World Bank forwardness index, Senegal, 2022 (OECD tables)
UNITS index from -1 to 1 | X Exporting sector (sectors with at least 1.0% of Senegal's exports) | Y Forwardness index, -1 (downstream) to 1 (upstream)
SRC World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
SRC World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07
TAKEAWAY Of Senegal's 19 export sectors with at least 1.0% of exports in 2022, 10 lean upstream (forwardness above 0), led by mining of metal ores (0.76), 8 lean downstream, led by accommodation and food service activities (-0.97), and 1 sits in the middle (0.0 when rounded). Mining of metal ores sits upstream (0.76): its ore is processed and re-exported by others. Refined petroleum (-0.73) and food processing (-0.56) sit downstream, because they process imported crude and farm inputs. Chemicals sit in the middle at 0.0.
NOTE World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. Computed by the World Bank from the OECD inter-country input-output tables (the same tables behind TiVA), traced in Senegal's exporting sector. Only the 19 sectors with at least 1.0% of Senegal's exports are shown, ordered from most upstream to most downstream. A sector leans upstream when its index is above 0 and downstream when it is below 0, read at two decimals. An index that rounds to 0.00 sits in the middle. Country-wide forwardness is -0.15 in 2022. The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
  SERIES Forwardness [SEN] n=19
    Mining of metal ores:0.76 Agriculture and hunting:0.5 Other mining and quarrying:0.45 Manufacture of basic precious and other non-ferrous metals:0.43 Manufacture of basic iron and steel:0.19 Administrative and support service activities:0.12 Warehousing and support activities for transportation:0.08 Manufacture of furniture:0.05 Wholesale and retail trade:0.03 Professional, scientific and technical activities:0.02 Manufacture of chemicals and chemical products:0.0 Financial and insurance activities:-0.03 Land transport and transport via pipelines:-0.17 Telecommunications:-0.48 Manufacture of textiles, wearing apparel, leather and related products:-0.52 Manufacture of food products, beverages and tobacco products:-0.56 Manufacture of coke and refined petroleum products:-0.73 Manufacture of other non-metallic mineral products:-0.84 Accommodation and food service activities:-0.97
====================================================================================================
ID s5-participation-sen-civ | section 5 | type line | script analysis/s5/tiva.py
TITLE GVC participation, backward vs forward, Senegal and Côte d'Ivoire, 1995-2022 (OECD TiVA)
UNITS percent of gross exports | X Year | Y Percent of gross exports
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
TAKEAWAY In 2022 Senegal's backward participation was 27.0% of gross exports and its forward participation 18.5%, so total GVC participation was 45.5% (from 36.0% in 1995). Backward exceeds forward in 28 of 28 years, which points downstream in the OECD data, while Côte d'Ivoire has backward above forward in 14 of 28 years.
NOTE Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation. TiVA publishes both shares directly (EXGR_FVA and FEXGR_DVA). Backward above forward points downstream, forward above backward points upstream. Ghana and Mali are not in TiVA (see the Eora charts). No GVC source reaches the oil and gas years: TiVA ends in 2022, Eora's table estimates end in 2015, and first oil from Sangomar came in June 2024. Nothing here shows the effect of oil on Senegal's value-chain position.
OTHER {"peer_switcher": false}
  SERIES Senegal: backward [SEN] n=28
    1995:23.4 1996:24.0 1997:24.3 1998:26.1 1999:26.8 2000:30.2 2001:29.3 2002:28.6 2003:27.2 2004:27.1 2005:26.4 2006:25.4 2007:25.9 2008:27.1 2009:23.8 2010:23.3 2011:25.9 2012:26.7 2013:26.1 2014:26.6 2015:20.0 2016:18.4 2017:20.5 2018:23.0 2019:22.0 2020:22.1 2021:24.1 2022:27.0
  SERIES Senegal: forward [SEN] n=28
    1995:12.6 1996:12.4 1997:11.3 1998:10.8 1999:11.9 2000:11.7 2001:11.7 2002:11.2 2003:12.9 2004:13.4 2005:14.6 2006:13.1 2007:14.4 2008:15.1 2009:14.4 2010:15.9 2011:13.6 2012:18.4 2013:18.4 2014:18.3 2015:16.5 2016:15.2 2017:15.8 2018:16.1 2019:16.3 2020:16.5 2021:17.7 2022:18.5
  SERIES Côte d'Ivoire: backward [CIV] n=28
    1995:15.2 1996:16.8 1997:16.7 1998:16.7 1999:14.3 2000:16.2 2001:15.9 2002:16.1 2003:15.4 2004:17.6 2005:19.5 2006:19.3 2007:19.1 2008:17.8 2009:17.9 2010:17.3 2011:14.0 2012:14.9 2013:11.4 2014:9.6 2015:9.1 2016:8.1 2017:10.3 2018:12.4 2019:11.8 2020:10.3 2021:10.9 2022:16.2
  SERIES Côte d'Ivoire: forward [CIV] n=28
    1995:16.0 1996:15.0 1997:14.7 1998:15.0 1999:15.4 2000:15.3 2001:15.2 2002:14.4 2003:15.0 2004:14.8 2005:13.8 2006:14.5 2007:15.0 2008:15.1 2009:13.9 2010:13.5 2011:16.0 2012:15.5 2013:16.1 2014:15.4 2015:16.4 2016:17.1 2017:21.9 2018:20.9 2019:22.1 2020:22.3 2021:22.2 2022:22.3
====================================================================================================
ID s5-rank-table | section 5 | type table | script analysis/s5/tiva.py
TITLE GVC participation ranks, 2022 (OECD TiVA, 1 = highest)
UNITS percent of gross exports and rank | X None | Y None
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 54, "global_n": 80, "regional": 4, "regional_n": 8, "year": 2022, "index": "GVC participation (OECD TiVA)"}
TAKEAWAY On total GVC participation Senegal ranks 54 of 80 economies worldwide and 4 of 8 Sub-Saharan economies in 2022 (1 = highest). It ranks 42 of 80 economies worldwide and 1 of 8 Sub-Saharan economies on backward participation and 51 of 80 economies worldwide and 7 of 8 Sub-Saharan economies on forward participation. Côte d'Ivoire ranks 67 of 80 economies worldwide and 7 of 8 Sub-Saharan economies on participation.
NOTE Rank 1 = highest value among the 80 TiVA economies, or among the 8 Sub-Saharan economies in TiVA. A high rank on backward participation means more foreign content, which is not better or worse in itself. Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation.
  COLUMNS Measure | Senegal, % | Senegal global rank (of 80) | Senegal Sub-Saharan rank (of 8) | Côte d'Ivoire, % | Côte d'Ivoire global rank (of 80) | Côte d'Ivoire Sub-Saharan rank (of 8) | Median of 80 TiVA economies, % | Median of 8 Sub-Saharan economies, %
  ROW Backward (foreign value added in own exports) | 27.0 | 42 of 80 | 1 of 8 | 16.2 | 60 of 80 | 4 of 8 | 27.4 | 13.4
  ROW Forward (own value added in others' exports) | 18.5 | 51 of 80 | 7 of 8 | 22.3 | 39 of 80 | 6 of 8 | 21.6 | 30.7
  ROW Total GVC participation | 45.5 | 54 of 80 | 4 of 8 | 38.5 | 67 of 80 | 7 of 8 | 50.1 | 44.9
====================================================================================================
ID s5-sectors-foreign-content | section 5 | type bar | script analysis/s5/sectors.py
TITLE Export share and foreign content of Senegal's top 10 export industries, 2022 (OECD TiVA)
UNITS percent (of Senegal's exports, and of the industry's own exports) | X Exporting industry (TiVA) | Y Percent
SRC OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
TAKEAWAY Foreign content varies widely across Senegal's big export industries: 68.2% in coke and refined petroleum but 8.2% in crop and animal production. The largest industry, food, beverages and tobacco, has 25.3% foreign content, close to the economy-wide 27.0%.
NOTE Industries ordered by their share of Senegal's gross exports in 2022. The two bars have different denominators: the first is the industry's share of all Senegalese exports, the second is the foreign share inside that industry's own exports. Economy-wide foreign content is 27.0%. A refinery that imports crude and exports fuel shows high foreign content, a mine that digs and ships ore shows low foreign content.
  SERIES Share of Senegal's gross exports, % [SEN] n=10
    Food, beverages and tobacco:19.1 Chemicals:13.6 Wholesale and retail trade:9.4 Coke and refined petroleum:9.3 Professional, scientific and technical services:7.6 Mining of metal ores:6.0 Crop and animal production:4.9 Textiles, apparel and leather:2.9 Basic iron and steel:2.8 Telecommunications:2.8
  SERIES Foreign value added, % of the industry's exports [SEN] n=10
    Food, beverages and tobacco:25.3 Chemicals:25.9 Wholesale and retail trade:16.6 Coke and refined petroleum:68.2 Professional, scientific and technical services:23.7 Mining of metal ores:14.2 Crop and animal production:8.2 Textiles, apparel and leather:16.1 Basic iron and steel:17.3 Telecommunications:25.6
====================================================================================================
ID s5-sectors-table | section 5 | type table | script analysis/s5/sectors.py
TITLE Senegal's top 10 export industries and their foreign content, 2022 (OECD TiVA)
UNITS percent of gross exports and USD million (current) | X None | Y None
SRC OECD TiVA 2025 edition, principal indicators (levels) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares) by industry, Sub-Saharan economies | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.SEN+CIV+NGA+CMR+COD+AGO+STP+ZAF+F..W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), goods exports by exporter, HS chapter and year | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
TAKEAWAY Senegal's three largest export industries in 2022 are food, beverages and tobacco (19.1% of exports, 25.3% foreign content), chemicals (13.6%, 25.9% foreign) and wholesale and retail trade (9.4%, 16.6% foreign). Among industries with at least 1.0% of exports, foreign content is highest in coke and refined petroleum (68.2%) and lowest in crop and animal production (8.2%), against 27.0% for the whole economy.
NOTE TiVA's 50 base industries, exporting industry of Senegal, partner World. Share of exports = the industry's gross exports over Senegal's total gross exports. Foreign content = the industry's foreign value added over its own gross exports (EXGR_FVA share). The top 10 industries cover 78.2% of exports. Cross-check of one surprise we found when reviewing the TiVA data: TiVA puts basic iron and steel at 2.8% of Senegal's exports, while CEPII BACI shows HS 72-73 iron and steel at 2.9% of goods exports in 2022, so the industry is real and the two sources agree in size (TiVA USD 184 million vs BACI USD 204 million). The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
  COLUMNS Industry (TiVA code) | Share of Senegal's exports 2022, % | Share in 1995, % | Foreign content of the industry's exports 2022, % | Exports 2022, USD million | Domestic value added 2022, USD million
  ROW Food, beverages and tobacco (C10T12) | 19.1 | 12.8 | 25.3 | 1260.0 | 941.0
  ROW Chemicals (C20) | 13.6 | 8.2 | 25.9 | 895.0 | 663.0
  ROW Wholesale and retail trade (G) | 9.4 | 10.2 | 16.6 | 617.0 | 514.0
  ROW Coke and refined petroleum (C19) | 9.3 | 9.2 | 68.2 | 616.0 | 196.0
  ROW Professional, scientific and technical services (M) | 7.6 | 7.9 | 23.7 | 499.0 | 381.0
  ROW Mining of metal ores (B07) | 6.0 | 3.8 | 14.2 | 393.0 | 337.0
  ROW Crop and animal production (A01) | 4.9 | 5.1 | 8.2 | 322.0 | 296.0
  ROW Textiles, apparel and leather (C13T15) | 2.9 | 3.2 | 16.1 | 192.0 | 161.0
  ROW Basic iron and steel (C241_2431) | 2.8 | 1.0 | 17.3 | 184.0 | 153.0
  ROW Telecommunications (J61) | 2.8 | 8.8 | 25.6 | 181.0 | 135.0
  ROW All industries (_T) | 100.0 | 100.0 | 27.0 | 6593.0 | 4813.0
====================================================================================================
ID s5-sources-disagree | section 5 | type table | script analysis/s5/sources.py
TITLE The sources disagree on Senegal's position: four readings in 2015 and the latest OECD-based readings
UNITS percent of gross exports, index from -1 to 1 | X None | Y None
SRC OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC UNCTAD-Eora GVC database (2018 update): DVA, FVA, DVX and GVC participation by country, 1990-2018 | https://worldmrio.com/unctadgvc/Database_GVC_2018update_rev0323.csv | 2026-11-07
SRC World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
SRC World Bank WDI, NE.EXP.GNFS.CD (exports of goods and services, current US$), used to test each source's export totals | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;NGA;CMR;COD;AGO;STP;ZAF/indicator/NE.EXP.GNFS.CD?format=json&date=1990:2024&per_page=1000 | 2026-11-07
TAKEAWAY Total participation differs by 7.3 points across sources (36.5% in TiVA, 43.8% in Eora, 2015), but the split flips: the OECD-based readings put backward above forward (20.0% vs 16.5%, forwardness -0.12), so Senegal leans downstream, while the Eora-based readings put forward above backward (11.8% vs 32.0%, forwardness 0.46), which would say upstream. Eora covers only 50.4% of Senegal's WDI exports against 80.2% for TiVA, so we trust the OECD reading.
NOTE 2015 is the last year covered by all four readings (Eora's table estimates stop there). Backward/forward (TiVA, Eora) and pure backward/pure forward (World Bank) are different formulas, so compare rows within one method. The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family. World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. 'Source exports as % of WDI' = the source's gross exports over WDI exports of goods and services: a low value means the source misses much of the country's trade. The World Bank's OECD-table export total for Senegal is 94.6% of TiVA's own in 2022 (94.8% in 2015), a second small gap to keep in mind. The OECD-based readings are the main ones on this site, and Senegal is never called upstream from Eora alone.
  COLUMNS Source (method) | Input-output table | Year | Backward or pure backward, % of exports | Forward or pure forward, % of exports | Total participation or GVC-related trade, % of exports | Forwardness (-1 to 1) | Verdict | Source exports as % of WDI exports
  ROW OECD TiVA 2025 (FVA and DVX shares) | OECD ICIO | 2015 | 20.0 | 16.5 | 36.5 | - | backward above forward: leans downstream | 80.2
  ROW UNCTAD-Eora (FVA and DVX shares) | Eora26 | 2015 | 11.8 | 32.0 | 43.8 | - | forward above backward: leans upstream | 50.4
  ROW World Bank GVC (Borin-Mancini) | OECD ICIO | 2015 | 15.4 | 11.9 | 29.8 | -0.12 | forwardness below 0: leans downstream | 76.0
  ROW World Bank GVC (Borin-Mancini) | Eora26 | 2015 | 7.6 | 22.8 | 32.8 | 0.46 | forwardness above 0: leans upstream | 65.1
  ROW OECD TiVA 2025 (FVA and DVX shares) | OECD ICIO | 2022 | 27.0 | 18.5 | 45.5 | - | backward above forward: leans downstream | 88.9
  ROW World Bank GVC (Borin-Mancini) | OECD ICIO | 2022 | 19.6 | 13.9 | 37.2 | -0.15 | forwardness below 0: leans downstream | 84.1
====================================================================================================
ID s5-ssa-participation | section 5 | type bar | script analysis/s5/tiva.py
TITLE GVC participation of the 8 Sub-Saharan economies in TiVA, 2022
UNITS percent of gross exports | X Measure | Y Percent of gross exports
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC OECD TiVA 2025 edition, principal indicators (shares): EXGR_FVA backward and FEXGR_DVA forward shares, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/EXGR_DVA+EXGR_FVA+FEXGR_DVA.._T.W..A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Among the 8 Sub-Saharan economies in TiVA, Senegal ranks 4 of 8 on total participation (45.5%) in 2022, 1 of 8 on backward and 7 of 8 on forward (1 = highest). The regional leader on participation is Democratic Republic of the Congo (61.3%), and the median of all 80 TiVA economies is 50.1%.
NOTE Backward participation = foreign value added in a country's own exports, as a percent of its gross exports (imported inputs that are re-exported inside its products). Forward participation = the country's domestic value added that other countries use as inputs and export again, as a percent of its gross exports. GVC participation = backward plus forward participation. Countries are ordered by total participation. TiVA 2025 covers 80 economies, of which 8 are in Sub-Saharan Africa (World Bank region list), so regional ranks are 'of 8'. Ghana and Mali are not in TiVA. The highest forward shares in the group are Nigeria (47.8%) and Democratic Republic of the Congo (42.1%): raw-material exporters score high on forward participation because their output is an input to other countries' exports.
OTHER {"peer_switcher": false}
  SERIES Democratic Republic of the Congo [COD] n=3
    Backward (foreign value added in own exports):19.2 Forward (own value added in others' exports):42.1 Total GVC participation:61.3
  SERIES Nigeria [NGA] n=3
    Backward (foreign value added in own exports):9.3 Forward (own value added in others' exports):47.8 Total GVC participation:57.0
  SERIES South Africa [ZAF] n=3
    Backward (foreign value added in own exports):25.5 Forward (own value added in others' exports):24.8 Total GVC participation:50.3
  SERIES Senegal [SEN] n=3
    Backward (foreign value added in own exports):27.0 Forward (own value added in others' exports):18.5 Total GVC participation:45.5
  SERIES Cameroon [CMR] n=3
    Backward (foreign value added in own exports):7.8 Forward (own value added in others' exports):36.6 Total GVC participation:44.3
  SERIES Angola [AGO] n=3
    Backward (foreign value added in own exports):4.5 Forward (own value added in others' exports):39.2 Total GVC participation:43.7
  SERIES Côte d'Ivoire [CIV] n=3
    Backward (foreign value added in own exports):16.2 Forward (own value added in others' exports):22.3 Total GVC participation:38.5
  SERIES Sao Tome and Principe [STP] n=3
    Backward (foreign value added in own exports):10.5 Forward (own value added in others' exports):13.4 Total GVC participation:23.9
  SERIES Median of 80 TiVA economies [None] n=3
    Backward (foreign value added in own exports):27.4 Forward (own value added in others' exports):21.6 Total GVC participation:50.1
====================================================================================================
ID s5-value-added-vs-gross | section 5 | type stacked_bar | script analysis/s5/tiva.py
TITLE Senegal's gross exports split into domestic and foreign value added, 1995-2022 (OECD TiVA)
UNITS USD million (current) | X Year | Y USD million, current prices
SRC OECD TiVA 2025 edition, principal indicators (levels): gross exports, domestic and foreign value added, total economy | https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINLV@DF_MAINLV,1.1/EXGR+EXGR_DVA+EXGR_FVA.._T.W.USD.A?startPeriod=1995&endPeriod=2022&dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
TAKEAWAY In 2022 Senegal exported USD 6,593 million gross, but only USD 4,813 million (73.0%) was value created in Senegal. The other 27.0% (USD 1,780 million) was foreign value added, imported inputs re-exported inside Senegal's products. Gross exports grew 6.4 times since 1995 and the foreign share moved from 23.4% to 27.0%.
NOTE Gross exports = domestic value added (EXGR_DVA) + foreign value added (EXGR_FVA), total economy, partner World. Gross exports count imported inputs again each time they cross a border, so domestic value added is the better measure of what Senegal earns from exporting (Oct 15 lecture). TiVA's gross exports cover goods and services and run below WDI exports of goods and services (see s5-export-coverage). No GVC source reaches the oil and gas years: TiVA ends in 2022, Eora's table estimates end in 2015, and first oil from Sangomar came in June 2024. Nothing here shows the effect of oil on Senegal's value-chain position.
  SERIES Domestic value added in exports [SEN] n=28
    1995:787.0 1996:775.0 1997:755.0 1998:733.0 1999:734.0 2000:583.0 2001:642.0 2002:769.0 2003:936.0 2004:1131.0 2005:1300.0 2006:1341.0 2007:1762.0 2008:2105.0 2009:1933.0 2010:2014.0 2011:2284.0 2012:2398.0 2013:2562.0 2014:2570.0 2015:2586.0 2016:2726.0 2017:2983.0 2018:3306.0 2019:3712.0 2020:3314.0 2021:4254.0 2022:4813.0
  SERIES Foreign value added in exports [SEN] n=28
    1995:240.0 1996:244.0 1997:243.0 1998:258.0 1999:270.0 2000:253.0 2001:266.0 2002:308.0 2003:350.0 2004:420.0 2005:467.0 2006:456.0 2007:616.0 2008:784.0 2009:603.0 2010:611.0 2011:799.0 2012:875.0 2013:903.0 2014:929.0 2015:646.0 2016:614.0 2017:768.0 2018:988.0 2019:1045.0 2020:940.0 2021:1349.0 2022:1780.0
====================================================================================================
ID s5-wb-sectors-table | section 5 | type table | script analysis/s5/sectors.py
TITLE Most GVC-integrated sectors of Senegal, 2022 (World Bank GVC database, OECD tables)
UNITS USD million (current), percent of sector exports, index from -1 to 1 | X None | Y None
SRC World Bank GVC database on WITS (Borin, Mancini and Taglioni, WDR 2020 method): GVC-related trade by exporter, sector, year and source table | https://wits.worldbank.org/data/public/gvc_trade.zip | 2026-11-07
SRC World Bank GVC database user guide (definitions of pure backward, pure forward, two-sided and forwardness) | https://wits.worldbank.org/docs/gvc-data-usage-guide.pdf | 2026-11-07
TAKEAWAY By value, Senegal's most GVC-integrated sectors in 2022 are manufacture of coke and refined petroleum products (USD 430 million of GVC-related trade, 62.7% of its exports), manufacture of chemicals and chemical products (USD 366 million, 39.4%) and manufacture of food products, beverages and tobacco products (USD 266 million, 24.9%), together 45.8% of Senegal's GVC-related trade. As a share of the sector's own exports the most integrated are mining of metal ores (68.4%) and manufacture of coke and refined petroleum products (62.7%). Economy-wide, 37.2% of exports are GVC-related.
NOTE GVC-related trade = exports that cross at least two borders (Borin and Mancini method, WDR 2020). Pure backward = made with imported inputs and sold to the final buyer. Pure forward = purely domestic value added that the buyer processes and exports again. Two-sided = made with imported inputs and re-exported by the buyer. World Bank forwardness = (pure forward minus pure backward) / GVC-related trade, from -1 to 1. Above 0 leans upstream (the country sells inputs that others process and re-export), below 0 leans downstream (the country assembles or processes imported inputs). The world value is 0 by construction. 'Leans' reads the index at two decimals: above 0 upstream, below 0 downstream, and 0.00 in the middle. Sectors with at least 1.0% of Senegal's exports, ordered by GVC-related trade in USD. The World Bank's export total for Senegal on these tables runs below TiVA's own (see s5-sources-disagree). The FVA/DVX family (TiVA, UNCTAD-Eora) and the World Bank's Borin-Mancini family (pure backward, pure forward, two-sided) use different formulas, so values are compared only within one family.
  COLUMNS Sector (World Bank, OECD tables, 2022) | Share of Senegal's exports, % | GVC-related trade, USD million | GVC-related trade, % of sector exports | Pure backward, % | Pure forward, % | Two-sided, % | Forwardness (-1 to 1) | Leans
  ROW Manufacture of coke and refined petroleum products | 11.0 | 430.0 | 62.7 | 50.8 | 5.0 | 6.8 | -0.73 | downstream
  ROW Manufacture of chemicals and chemical products | 14.9 | 366.0 | 39.4 | 17.3 | 17.1 | 4.9 | 0.0 | in the middle
  ROW Manufacture of food products, beverages and tobacco products | 17.1 | 266.0 | 24.9 | 18.8 | 4.9 | 1.2 | -0.56 | downstream
  ROW Mining of metal ores | 5.9 | 253.0 | 68.4 | 4.3 | 56.4 | 7.6 | 0.76 | upstream
  ROW Professional, scientific and technical activities | 8.4 | 203.0 | 38.6 | 16.6 | 17.3 | 4.7 | 0.02 | upstream
  ROW Wholesale and retail trade | 9.8 | 140.0 | 22.8 | 10.4 | 11.0 | 1.5 | 0.03 | upstream
  ROW Agriculture and hunting | 4.1 | 62.0 | 24.3 | 5.5 | 17.5 | 1.3 | 0.5 | upstream
  ROW Land transport and transport via pipelines | 2.1 | 58.0 | 43.9 | 22.6 | 15.2 | 6.1 | -0.17 | downstream
  ROW Manufacture of other non-metallic mineral products | 2.2 | 55.0 | 40.7 | 36.7 | 2.5 | 1.5 | -0.84 | downstream
  ROW Telecommunications | 1.8 | 54.0 | 47.0 | 32.0 | 9.3 | 5.6 | -0.48 | downstream
  ROW Manufacture of basic iron and steel | 2.8 | 52.0 | 29.9 | 10.9 | 16.5 | 2.6 | 0.19 | upstream
  ROW Warehousing and support activities for transportation | 1.6 | 48.0 | 48.4 | 18.3 | 22.3 | 7.9 | 0.08 | upstream
  ROW Manufacture of basic precious and other non-ferrous metals | 1.3 | 46.0 | 54.3 | 11.3 | 34.5 | 8.5 | 0.43 | upstream
  ROW Other mining and quarrying | 1.8 | 36.0 | 31.8 | 7.6 | 21.8 | 2.4 | 0.45 | upstream
  ROW Manufacture of textiles, wearing apparel, leather and related products | 2.8 | 31.0 | 17.9 | 13.3 | 3.9 | 0.6 | -0.52 | downstream
  ROW Accommodation and food service activities | 2.1 | 25.0 | 19.0 | 18.8 | 0.2 | 0.1 | -0.97 | downstream
  ROW Manufacture of furniture | 1.3 | 24.0 | 29.7 | 12.8 | 14.3 | 2.6 | 0.05 | upstream
  ROW Administrative and support service activities | 1.2 | 21.0 | 27.7 | 11.1 | 14.4 | 2.2 | 0.12 | upstream
  ROW Financial and insurance activities | 1.1 | 21.0 | 30.0 | 14.1 | 13.2 | 2.7 | -0.03 | downstream
  ROW Whole economy | 100.0 | 2321.0 | 37.2 | 19.6 | 13.9 | 3.6 | -0.15 | downstream
====================================================================================================
ID s6-debt-share-stock | section 6 | type line | script analysis/s6/instruments.py
TITLE Debt share of the inward FDI stock, 2003-2024
SUBTITLE Intercompany debt as a share of equity plus debt in the inward direct investment position
UNITS percent of the inward direct investment position | X Year (end of year) | Y Intercompany debt, % of inward FDI position
SRC IMF International Investment Position, direct investment positions by instrument (api.imf.org, IIP 13.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/IIP/13.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_P+L_P.D_F+D_F5+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: international investment position annex (PDF p.64) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
TAKEAWAY Intercompany debt rose from 11.6% of Senegal's inward FDI stock at the end of 2015 to 73.7% at the end of 2024, above every peer's latest figure (Côte d'Ivoire 43.8% in 2024, Ghana 20.6% in 2025, Mali 42.3% in 2023). Most of the foreign stake in Senegal is now loans to be repaid, so inflows fall once projects start producing, as BCEAO reports for 2024.
NOTE Debt share = intercompany debt / (equity + intercompany debt) in the inward direct investment position, end of year. Senegal: IMF IIP to 2021, IMF DIP official totals for 2022 (in 2021 the DIP gives 55.7% against the IIP's 55.7%), BCEAO's annex for 2023 and 2024. BCEAO's position totals are larger than equity plus debt by up to 207.3 billion CFA francs, a gap BCEAO does not explain, so the share uses equity plus debt. Peers: IMF IIP, years as reported.
OTHER {"peer_switcher": true}
  SERIES Senegal [SEN] n=22
    2003:14.4124 2004:17.8306 2005:23.8918 2006:7.6211 2007:6.4015 2008:5.1838 2009:9.8894 2010:8.2951 2011:9.3774 2012:7.5179 2013:5.9311 2014:6.9934 2015:11.565 2016:16.3336 2017:19.8567 2018:25.3266 2019:31.7102 2020:45.9176 2021:55.6741 2022:65.8161 2023:71.6474 2024:73.731
  SERIES Côte d'Ivoire [CIV] n=23
    2003:None 2004:None 2005:None 2006:None 2007:None 2008:None 2009:None 2010:None 2011:None 2012:None 2013:None 2014:None 2015:None 2016:None 2017:33.5388 2018:35.5914 2019:32.6377 2020:32.5479 2021:33.2455 2022:35.4056 2023:40.2213 2024:43.7768 2025:None
  SERIES Ghana [GHA] n=23
    2003:None 2004:None 2005:None 2006:50.0026 2007:51.9583 2008:50.1968 2009:46.8911 2010:57.2456 2011:55.4502 2012:60.3611 2013:79.855 2014:70.9727 2015:78.3219 2016:78.8666 2017:62.7597 2018:62.1429 2019:34.7618 2020:48.2616 2021:46.5781 2022:29.41 2023:21.1567 2024:20.5664 2025:20.5664
  SERIES Mali [MLI] n=23
    2003:19.2239 2004:9.7157 2005:24.901 2006:29.797 2007:32.2314 2008:37.7526 2009:69.5074 2010:58.4695 2011:40.8336 2012:44.5543 2013:37.8245 2014:56.6638 2015:62.8679 2016:59.3228 2017:52.0713 2018:42.6834 2019:45.6679 2020:33.6681 2021:32.1586 2022:34.4211 2023:42.2638 2024:None 2025:None
====================================================================================================
ID s6-fdi-motives | section 6 | type table | script analysis/s6/sectors.py
TITLE What foreign firms are looking for in Senegal
SUBTITLE Our reading of BCEAO's 2024 sector split and the 2019-2023 build-up
UNITS percent of 2024 FDI debt inflows | X None | Y None
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: FDI debt inflows by sector, financial account text (PDF p.44) and chart 22 (PDF p.45) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2021: summary and financial account text (PDF p.17 and p.42) | https://www.bceao.int/sites/default/files/2023-01/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202021%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2022: summary and financial account text (PDF p.16 and p.41) | https://www.bceao.int/sites/default/files/2024-05/BDP%20SENEGAL-2022.pdf | 2026-11-07
SRC IMF Balance of Payments statistics, direct investment flows by instrument (api.imf.org, BOP 21.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/BOP/21.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_NFA_T+L_NIL_T+NNAFANIL_T.D_F+D_F5+D_F5A+D_F5B+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2021: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.28) | https://www.bceao.int/sites/default/files/2023-09/Rapport%20annuel%20de%20la%20balance%20des%20paiements%20et%20de%20la%20position%20ext%C3%A9rieure%20globale%20r%C3%A9gionales%20-%202021.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2022: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.31) | https://www.bceao.int/sites/default/files/2024-08/Rapport-sur-la-balance-des-paiements-regionale-2022.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2023: section 2.3.1, inward FDI stock by sector and by instrument (PDF p.27) | https://cofeb.bceao.int/sites/default/files/2025-10/Rapport_sur_la_Balance_des_Paiements_Regionale_au_titre_de_l-annee_2023.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2024: section 2.3.1, the same paragraph, which repeats the end-2023 shares (PDF p.27) | https://www.bceao.int/sites/default/files/inline-files/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%20R%C3%A9gionales%20-%202024_1.pdf | 2026-11-25
TAKEAWAY Foreign firms in Senegal are mainly resource-seeking, with a market-seeking second leg: extractives took 41.6% of 2024 FDI debt inflows and the oil and gas build-up was financed by parent-company loans, while telecoms, construction and energy, which sell to Senegal's own market, took 37.8%. Nothing in the data shows the export-platform FDI of the Costa Rica and Intel case.
NOTE The motive for each sector is our grouping of BCEAO's sector names, not BCEAO's. Resource-seeking firms go where the oil, gas or ore is. Market-seeking firms (horizontal multinationals) produce in Senegal to sell there. Efficiency-seeking firms (vertical multinationals) move one stage of production to cut costs and export. Shares are of BCEAO's 2024 FDI debt inflows into Senegal (1,694.6 billion CFA francs, 84.2% of gross FDI inflows), the only sector split. Equity is not split by sector. One year of sector flows is a thin base, so the debt and investor-country evidence carries much of the argument.
  COLUMNS Motive (class concept) | Sectors in BCEAO's 2024 split | Share of 2024 FDI debt inflows, % | Evidence
  ROW Resource-seeking (oil, gas and minerals) | Hydrocarbons, mining | 41.6 | Intercompany debt was more than half of FDI inflows every year since 2019, and BCEAO says the loans went mostly to oil and gas projects (BCEAO 2021 report, PDF p.17). BCEAO links 2024 extractive flows to the Boto mine and the Grand Tortue Ahmeyim field. In Senegal's own reports, holdings recorded under the United Kingdom and Australia rose fastest from 2019 to 2022, and the Netherlands and Mauritius, not listed separately in 2019, held large stakes by 2022. Across the WAEMU bloc, extractive industries rose from 35.7% of the inward FDI stock at the end of 2021 to 52.6% at the end of 2023.
  ROW Market-seeking (horizontal FDI, selling in Senegal) | Telecommunications services, construction, energy | 37.8 | These sectors mostly sell to buyers in Senegal. BCEAO links telecoms to the national digital strategy (BCEAO 2024 report, PDF p.44) and also names banks and hotels (BCEAO 2022 report, PDF p.41).
  ROW Unclear | Industry | 13.1 | BCEAO does not say whether these plants sell at home or export, and its chart calls the sector industry and others, so we do not assign a motive.
  ROW Efficiency-seeking (vertical FDI, an export platform as with Intel in Costa Rica) | None named | not identified | No sector in BCEAO's list points to foreign firms using Senegal as a low-cost base to export.
  ROW Not assigned to a motive | Fishing, services | 7.6 | These two sectors appear only in BCEAO's chart, not in the report's text, which our grouping follows, so we leave them unassigned.
====================================================================================================
ID s6-flows-by-sector | section 6 | type bar | script analysis/s6/sectors.py
TITLE Where FDI debt inflows went in 2024: intercompany loans by sector
SUBTITLE Share of the 1,694.6 billion CFA francs of FDI debt inflows, 84.2% of gross FDI inflows. The only sector split for Senegal
UNITS percent of FDI debt inflows in 2024 | X Sector (BCEAO's names) | Y Share of 2024 FDI debt inflows, %
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: FDI debt inflows by sector, financial account text (PDF p.44) and chart 22 (PDF p.45), and the annex table of direct investment flows (PDF p.56-57) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US dollar, period average) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07
TAKEAWAY In 2024, hydrocarbons (24.0%) and telecoms (20.9%) took the largest shares of FDI debt inflows, the loans foreign parent companies made to their Senegalese affiliates. Extractives (hydrocarbons and mining) took 41.6% and sectors that sell to Senegal's own market (telecoms, construction and energy) 37.8%.
NOTE FDI debt inflows are loans from foreign parent companies and other firms in the same group to their Senegalese affiliates, net of repayments. BCEAO splits the 2024 total across eight sectors, in billions of CFA francs: hydrocarbons 406.3, telecommunications services 354.8, mining 298.1, industry 222.1, construction 159.5, energy 125.7, fishing 94.4, services 33.7. They add up to 1,694.6 billion (2,794.8 million US dollars at WDI's 2024 rate), the same as the debt line of BCEAO's annex, which was 84.2% of gross FDI inflows (2,012.3 billion). Equity, the rest of FDI, is not split by sector. BCEAO's text (BCEAO 2024 report, PDF p.44) calls the six largest net FDI flows, but with fishing and services they add up to the debt total, not to net FDI (1,963.1 billion), so the shares here are of debt inflows. The fishing and services figures appear only in BCEAO's chart 22 (PDF p.45), a picture read by eye and checked against the total. BCEAO's chart calls industry 'industry and others'. This is one year of flows, not the stock. No source publishes Senegal's FDI stock by sector, inward or outward. We searched BCEAO's balance of payments reports for Senegal (2019-2022 and 2024) and for the WAEMU bloc (2021-2024), BCEAO's study of FDI in WAEMU over 2000-2011, the OECD's FDI statistics by industry, the IMF's direct investment positions (formerly CDIS) and UNCTADstat (BCEAO's 2023 report for Senegal could not be downloaded). BCEAO links the extractive flows to the Boto mine and the Grand Tortue Ahmeyim field and the telecoms flows to the national digital strategy (BCEAO 2024 report, PDF p.44).
  SERIES Senegal, 2024 FDI debt inflows [SEN] n=8
    Hydrocarbons:23.9762 Telecommunications services:20.9371 Mining:17.5912 Industry:13.1063 Construction:9.4123 Energy:7.4177 Fishing:5.5706 Services:1.9887
====================================================================================================
ID s6-greenfield-ma-peers | section 6 | type table | script analysis/s6/greenfield.py
TITLE Greenfield against M&A, Senegal and peers, 2016-2025
SUBTITLE Totals over ten years: announced greenfield projects and net cross-border M&A sales
UNITS number of projects or deals, million current US dollars, percent of GDP | X None | Y None
SRC UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 17: number of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab17.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 05: value of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab05.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 07: number of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab07.xlsx | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 37, "global_n": 142, "regional": 16, "regional_n": 41, "year": "2016-2025", "index": "Announced greenfield value, % of GDP (1 = highest)"}
TAKEAWAY Over 2016-2025 announced greenfield projects in Senegal were worth 3.6% of GDP, the second highest of the four countries shown, which ranks 37 of 142 worldwide and 16 of 41 in Sub-Saharan Africa. Each peer also had more greenfield projects than net acquisitions.
NOTE Sums over 2016-2025. Greenfield value % of GDP = announced greenfield value over the sum of WDI GDP for the same years, only for economies with GDP in every year. Net M&A can be negative when foreign owners sell more than foreign buyers buy. Sub-Saharan Africa sums the World Bank's Sub-Saharan economies in the UNCTAD tables. Announced projects are plans, not money spent. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
  COLUMNS Economy | Greenfield projects (number) | Greenfield value, million US$ | Greenfield value, % of GDP | Net M&A deals (number) | Net M&A value, million US$ | Greenfield projects per net M&A deal
  ROW Senegal | 134 | 9,519 | 3.6 | 17 | 596 | 7.9
  ROW Côte d'Ivoire | 270 | 11,640 | 1.7 | 24 | -44 | 11.2
  ROW Ghana | 333 | 30,719 | 4.1 | 13 | -95 | 25.6
  ROW Mali | 21 | 2,199 | 1.0 | 9 | -12 | 2.3
  ROW Sub-Saharan Africa (48 economies) | 5,328 | 537,328 |  | 806 | 27,466 | 6.6
====================================================================================================
ID s6-greenfield-ma | section 6 | type bar | script analysis/s6/greenfield.py
TITLE Greenfield projects and cross-border acquisitions in Senegal, 2003-2025
SUBTITLE Announced greenfield project value and net cross-border M&A sales, million US dollars
UNITS million current US dollars | X Year | Y Value, million current US dollars
SRC UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 17: number of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab17.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 05: value of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab05.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 07: number of net cross-border M&A sales by economy of seller | https://unctad.org/system/files/non-official-document/wir26_tab07.xlsx | 2026-11-07
TAKEAWAY Foreign firms enter Senegal mainly by building new operations: over 2016-2025, 134 announced greenfield projects worth 9.5 billion US dollars against 17 net acquisitions worth 0.6 billion. The largest greenfield year was 2019 (2,112 million).
NOTE Greenfield: capital spending announced for new foreign projects in Senegal (UNCTAD, based on fDi Markets). Announcements may be delayed, scaled down or cancelled. M&A: completed purchases of Senegalese firms by foreign buyers, net of sales by foreign owners. Neither is balance of payments FDI and the two are not added. Net M&A was positive in only five of the 23 years (2007, 2013, 2020-2021 and 2024) and negative in 2010 and 2016. In 2003, 2005, 2008, 2014, 2018-2019, 2022 and 2025 UNCTAD counts net deals but records no value for them. Over 2016-2025 there were 134 greenfield projects and 17 net M&A deals.
  SERIES Announced greenfield projects (value) [SEN] n=23
    2003:602.7 2004:322.6 2005:22.6 2006:814.5 2007:535.8 2008:1324.1 2009:498.0 2010:801.4 2011:101.5 2012:1095.54 2013:1835.4978 2014:358.48 2015:1472.9 2016:218.8322 2017:735.6717 2018:331.0 2019:2112.02 2020:705.9 2021:656.78 2022:1297.7 2023:341.6 2024:1542.07 2025:1577.45
  SERIES Net cross-border M&A sales (value) [SEN] n=23
    2003:0.0 2004:0.0 2005:0.0 2006:0.0 2007:80.0 2008:0.0 2009:0.0 2010:-456.539 2011:0.0 2012:0.0 2013:28.85 2014:0.0 2015:0.0 2016:-8.625 2017:0.0 2018:0.0 2019:0.0 2020:400.0 2021:187.824 2022:0.0 2023:0.0 2024:17.0 2025:0.0
====================================================================================================
ID s6-inflows-by-instrument | section 6 | type stacked_bar | script analysis/s6/instruments.py
TITLE Senegal's FDI inflows by instrument, 2003-2024
SUBTITLE New equity, reinvested earnings and intercompany debt, million US dollars
UNITS million current US dollars | X Year | Y FDI inflows, million current US dollars
SRC IMF Balance of Payments statistics, direct investment flows by instrument (api.imf.org, BOP 21.0.0) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/BOP/21.0.0/SEN+BEN+BFA+CIV+GNB+MLI+NER+TGO+CPV+GMB+GHA+GIN+LBR+NGA+SLE.A_NFA_T+L_NIL_T+NNAFANIL_T.D_F+D_F5+D_F5A+D_F5B+D_FL.USD.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: annex tables of direct investment flows (PDF p.56-57) and financial account text (PDF p.44) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC World Bank WDI, PA.NUS.FCRF (official exchange rate, CFA francs per US dollar, period average) | https://api.worldbank.org/v2/en/indicator/PA.NUS.FCRF?downloadformat=csv&source=2 | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2019: financial account text (PDF p.38) | https://www.bceao.int/sites/default/files/2020-12/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%20-%202019.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2020: summary and financial account text (PDF p.16 and p.44) | https://www.bceao.int/sites/default/files/2022-05/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%202020.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2021: summary and financial account text (PDF p.17 and p.42) | https://www.bceao.int/sites/default/files/2023-01/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202021%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2022: summary and financial account text (PDF p.16 and p.41) | https://www.bceao.int/sites/default/files/2024-05/BDP%20SENEGAL-2022.pdf | 2026-11-07
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
TAKEAWAY Intercompany debt was 3.8% of Senegal's FDI inflows over 2003-2014, but more than half in every year since 2019, peaking at 88.2% in 2023 and still 84.2% in 2024. From 2019 to 2023 parent companies lent 11.1 billion US dollars to their Senegalese affiliates against 1.6 billion of new equity, and BCEAO says the loans went mostly to oil and gas projects.
NOTE Direct investment liabilities (inflows) by instrument, million US dollars. 2003-2023: IMF balance of payments. 2024: BCEAO's 2024 report annex (PDF p.56-57), converted from CFA francs at WDI's official rate (606.35 CFA francs per dollar in 2024). For 2023 the two sources agree: BCEAO's total converts to 4,790.0 million against the IMF's 4,790.0 million. Intercompany debt is loans between a foreign parent and its Senegalese affiliate. A negative bar is a net repayment. Where the loans went, in BCEAO's words: subsidiaries of multinationals in gold and oil exploration and production (BCEAO 2019 report, PDF p.38), oil and gas projects (BCEAO 2020 report, PDF p.16), mostly oil and gas projects (BCEAO 2021 report, PDF p.17), hydrocarbon projects, with direct investment also in banks, hotels and mining (BCEAO 2022 report, PDF p.16 and p.41). The 2024 report says debt inflows fell after the 2023 peak as production started and repayment of the Sangomar project's debt began (BCEAO 2024 report, PDF p.44). No split exists yet for 2025. IMF totals for 2003-2011 differ from UNCTAD's, which the GDP chart uses.
  SERIES New equity [SEN] n=22
    2003:72.7336 2004:90.3917 2005:96.1199 2006:288.309 2007:299.9789 2008:409.6636 2009:234.8959 2010:268.3863 2011:274.248 2012:266.5857 2013:283.8269 2014:302.2337 2015:215.0737 2016:223.6889 2017:313.0026 2018:352.6846 2019:307.7012 2020:225.4874 2021:335.7167 2022:320.3825 2023:403.462 2024:428.7222
  SERIES Reinvested earnings [SEN] n=22
    2003:24.4767 2004:51.4452 2005:56.424 2006:36.5794 2007:41.5558 2008:34.5291 2009:10.3765 2010:4.1229 2011:22.2091 2012:26.7649 2013:47.6958 2014:49.576 2015:44.4061 2016:47.8448 2017:54.9419 2018:85.9588 2019:106.7633 2020:93.0711 2021:74.395 2022:107.3993 2023:162.672 2024:95.1829
  SERIES Intercompany debt [SEN] n=22
    2003:-10.7105 2004:-4.2534 2005:15.3815 2006:-35.0481 2007:9.9241 2008:11.5471 2009:86.2015 2010:-0.4163 2011:42.2049 2012:-17.1911 2013:-20.1559 2014:51.2883 2015:149.6863 2016:200.8761 2017:220.3484 2018:409.1982 2019:650.9968 2020:1527.1068 2021:2178.0155 2022:2500.8937 2023:4223.8628 2024:2794.7663
====================================================================================================
ID s6-inflows-gdp | section 6 | type line | script analysis/s6/inflows.py
TITLE FDI inflows relative to GDP, 2003-2025 (2025 preliminary)
SUBTITLE UNCTAD inflows over World Bank GDP, Senegal against peers and Sub-Saharan Africa
UNITS percent of GDP | X Year | Y FDI inflows, % of GDP
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank WDI, BX.KLT.DINV.CD.WD (FDI net inflows, BoP, current US$, used only as a cross-check) | https://api.worldbank.org/v2/en/indicator/BX.KLT.DINV.CD.WD?downloadformat=csv&source=2 | 2026-11-07
RANK {"global": 8, "global_n": 144, "regional": 4, "regional_n": 40, "year": 2024, "index": "FDI inflows, % of GDP (1 = highest)"}
TAKEAWAY FDI inflows into Senegal averaged 1.6% of GDP in 2003-2014, then rose to a peak of 15.6% in 2023 and fell to 10.3% in 2024. Over 2015-2024 they averaged 6.9% of GDP, against 1.9% for Sub-Saharan Africa, and in 2024 Senegal ranked 8 of 144 worldwide and 4 of 40 in Sub-Saharan Africa.
NOTE FDI inflows are UNCTAD's directional inward FDI flows in current US dollars (new equity, reinvested earnings and intercompany loans, net of repayments), divided by World Bank WDI GDP in current US dollars. Every share of GDP in this section uses WDI GDP. Sub-Saharan Africa is the sum of inflows over the sum of GDP of the World Bank's Sub-Saharan economies with both figures (45 of 48 in 2024, 45 in 2025). 2025 values are preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Senegal's 2025 value, 36.6 million US dollars or 0.10% of GDP, is also unexplained: UNCTAD and WDI agree on it, but the IMF's Regional Economic Outlook puts Senegal's 2025 net FDI at 3.3% of GDP. UNCTAD publishes its own % of GDP with a different GDP. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2024. The gap is largest in 2023 (15.6% on WDI GDP against 13.7% in UNCTAD). In 2003-2011 UNCTAD's US dollar inflows for Senegal differ from WDI's balance of payments figures (by up to 123.4 million in 2005). In 2012-2025 they agree (within 0.1%). Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
OTHER {"peer_switcher": true, "preliminary_x": [2025]}
  SERIES Senegal [SEN] n=22
    2003:0.5987 2004:0.7644 2005:0.405 2006:1.8834 2007:2.1254 2008:2.3593 2009:1.9821 2010:1.6507 2011:1.8986 2012:1.5638 2013:1.6458 2014:2.0361 2015:2.3019 2016:2.4811 2017:2.8061 2018:3.6677 2019:4.5525 2020:7.524 2021:9.4043 2022:10.5411 2023:15.6045 2024:10.316
  SERIES Senegal, 2025 preliminary [SEN] n=2
    2024:10.316 2025:0.0988
    preliminary: true
    dash: "dot"
  SERIES Côte d'Ivoire [CIV] n=22
    2003:0.7782 2004:1.2036 2005:1.2977 2006:1.2613 2007:1.4839 2008:1.3092 2009:1.1129 2010:0.9702 2011:0.8219 2012:0.9098 2013:0.9532 2014:0.8995 2015:1.0791 2016:1.1938 2017:1.8567 2018:1.06 2019:1.4058 2020:1.1311 2021:1.9127 2022:2.2548 2023:3.0764 2024:1.6952
  SERIES Côte d'Ivoire, 2025 preliminary [CIV] n=2
    2024:1.6952 2025:2.0301
    preliminary: true
    dash: "dot"
  SERIES Ghana [GHA] n=22
    2003:1.4414 2004:1.5681 2005:1.3492 2006:3.0453 2007:3.4454 2008:4.2554 2009:11.1219 2010:7.8495 2011:8.23 2012:7.9799 2013:5.1337 2014:6.1395 2015:6.4573 2016:6.2078 2017:5.3904 2018:4.4441 2019:5.6762 2020:2.6794 2021:3.1863 2022:1.9324 2023:1.6379 2024:2.1198
  SERIES Ghana, 2025 preliminary [GHA] n=2
    2024:2.1198 2025:1.6708
    preliminary: true
    dash: "dot"
  SERIES Mali [MLI] n=22
    2003:2.3594 2004:1.5573 2005:3.0125 2006:1.0155 2007:0.7505 2008:1.5728 2009:6.1566 2010:3.1934 2011:3.599 2012:2.6892 2013:1.9555 2014:0.8443 2015:1.7681 2016:2.129 2017:3.0762 2018:2.2943 2019:3.5192 2020:2.5937 2021:2.7825 2022:3.1751 2023:2.8354 2024:3.4417
  SERIES Mali, 2025 preliminary [MLI] n=2
    2024:3.4417 2025:2.806
    preliminary: true
    dash: "dot"
  SERIES Benin [BEN] n=22
    2003:0.8362 2004:1.0314 2005:0.8077 2006:0.7563 2007:3.1245 2008:1.7352 2009:1.3789 2010:1.8542 2011:1.5065 2012:2.5272 2013:2.8786 2014:3.0542 2015:1.315 2016:1.1149 2017:1.5817 2018:1.3607 2019:1.5162 2020:1.1093 2021:1.9561 2022:2.1577 2023:2.2516 2024:1.8452
  SERIES Benin, 2025 preliminary [BEN] n=2
    2024:1.8452 2025:1.9606
    preliminary: true
    dash: "dot"
  SERIES Burkina Faso [BFA] n=22
    2003:0.6143 2004:0.2632 2005:0.5556 2006:0.5131 2007:4.5049 2008:1.1191 2009:1.0676 2010:0.3424 2011:1.1892 2012:2.6216 2013:3.6477 2014:2.5561 2015:1.9599 2016:3.0438 2017:0.0182 2018:1.6892 2019:1.0165 2020:-0.5768 2021:-0.4059 2022:3.5964 2023:2.5201 2024:-0.874
  SERIES Burkina Faso, 2025 preliminary [BFA] n=2
    2024:-0.874 2025:1.1289
    preliminary: true
    dash: "dot"
  SERIES Guinea-Bissau [GNB] n=22
    2003:0.6302 2004:1.577 2005:1.25 2006:2.7296 2007:2.4669 2008:0.5399 2009:1.9606 2010:3.534 2011:2.1627 2012:0.6313 2013:1.7703 2014:2.5449 2015:1.6126 2016:1.9275 2017:1.0674 2018:1.3232 2019:4.4893 2020:1.231 2021:0.9714 2022:1.7832 2023:0.9557 2024:1.2126
  SERIES Guinea-Bissau, 2025 preliminary [GNB] n=2
    2024:1.2126 2025:1.3281
    preliminary: true
    dash: "dot"
  SERIES Niger [NER] n=22
    2003:0.338 2004:0.5404 2005:0.6911 2006:1.0627 2007:2.2514 2008:4.6649 2009:10.7556 2010:11.9767 2011:12.1486 2012:8.9242 2013:7.0352 2014:7.5759 2015:5.4676 2016:2.9139 2017:2.9818 2018:3.6407 2019:5.7737 2020:2.6425 2021:3.9825 2022:6.2193 2023:6.0505 2024:1.8149
  SERIES Niger, 2025 preliminary [NER] n=2
    2024:1.8149 2025:1.1875
    preliminary: true
    dash: "dot"
  SERIES Togo [TGO] n=22
    2003:1.129 2004:1.8598 2005:2.3896 2006:2.3288 2007:1.3075 2008:0.5216 2009:1.0278 2010:1.8083 2011:13.1138 2012:2.2447 2013:3.0489 2014:0.8449 2015:4.4803 2016:-0.7628 2017:1.3865 2018:-2.6089 2019:4.9435 2020:-0.7909 2021:-1.5948 2022:-2.0043 2023:0.8201 2024:1.9004
  SERIES Togo, 2025 preliminary [TGO] n=2
    2024:1.9004 2025:1.8611
    preliminary: true
    dash: "dot"
  SERIES Cabo Verde [CPV] n=22
    2003:1.5263 2004:3.8412 2005:5.4965 2006:11.796 2007:9.8738 2008:8.6811 2009:8.0779 2010:5.5371 2011:5.5537 2012:5.0558 2013:3.5261 2014:7.1313 2015:4.603 2016:5.2667 2017:4.1061 2018:3.5001 2019:4.4215 2020:2.7981 2021:3.7522 2022:4.7596 2023:5.163 2024:2.375
  SERIES Cabo Verde, 2025 preliminary [CPV] n=2
    2024:2.375 2025:5.0083
    preliminary: true
    dash: "dot"
  SERIES The Gambia [GMB] n=22
    2003:2.1978 2004:5.7725 2005:5.2204 2006:7.7988 2007:5.9749 2008:4.4886 2009:2.7199 2010:2.4049 2011:2.5608 2012:2.9117 2013:1.8537 2014:2.8956 2015:0.907 2016:-1.8658 2017:1.2257 2018:3.1089 2019:3.9194 2020:10.4613 2021:12.5026 2022:10.4996 2023:8.628 2024:9.6619
  SERIES The Gambia, 2025 preliminary [GMB] n=2
    2024:9.6619 2025:10.2773
    preliminary: true
    dash: "dot"
  SERIES Guinea [GIN] n=22
    2003:1.6477 2004:1.8469 2005:2.4519 2006:2.9621 2007:6.143 2008:5.4835 2009:None 2010:None 2011:14.0905 2012:0.0038 2013:-1.5746 2014:-0.8402 2015:0.6058 2016:18.5825 2017:5.5837 2018:2.9778 2019:0.3226 2020:1.2517 2021:1.1577 2022:3.3063 2023:5.8682 2024:5.6054
  SERIES Guinea, 2025 preliminary [GIN] n=2
    2024:5.6054 2025:27.3882
    preliminary: true
    dash: "dot"
  SERIES Liberia [LBR] n=22
    2003:49.762 2004:8.4011 2005:8.7258 2006:9.6382 2007:9.5849 2008:16.4427 2009:12.3192 2010:22.5205 2011:32.7481 2012:35.2699 2013:33.4027 2014:8.5781 2015:7.2102 2016:9.1719 2017:7.3095 2018:3.7727 2019:2.6112 2020:-2.9602 2021:-0.3737 2022:3.0934 2023:7.1132 2024:9.8663
  SERIES Liberia, 2025 preliminary [LBR] n=2
    2024:9.8663 2025:9.5312
    preliminary: true
    dash: "dot"
  SERIES Nigeria [NGA] n=22
    2003:2.0731 2004:1.5667 2005:2.8339 2006:2.054 2007:2.1874 2008:2.4298 2009:2.932 2010:1.6619 2011:2.1509 2012:1.5362 2013:1.0783 2014:0.8175 2015:0.6215 2016:0.8534 2017:0.6422 2018:0.1838 2019:0.345 2020:0.3985 2021:0.5439 2022:0.1383 2023:0.3842 2024:0.6398
  SERIES Nigeria, 2025 preliminary [NGA] n=2
    2024:0.6398 2025:1.3774
    preliminary: true
    dash: "dot"
  SERIES Sierra Leone [SLE] n=22
    2003:0.4021 2004:2.7333 2005:3.2681 2006:1.8007 2007:2.6584 2008:1.3859 2009:2.8038 2010:5.5934 2011:19.5506 2012:11.763 2013:5.7267 2014:4.8801 2015:3.7187 2016:2.2766 2017:7.1954 2018:2.905 2019:1.8668 2020:0.7625 2021:2.9859 2022:2.0362 2023:2.2742 2024:1.747
  SERIES Sierra Leone, 2025 preliminary [SLE] n=2
    2024:1.747 2025:2.3719
    preliminary: true
    dash: "dot"
  SERIES Sub-Saharan Africa (sum of economies) [SSF] n=22
    2003:2.3887 2004:1.6646 2005:2.2415 2006:1.3592 2007:2.6147 2008:3.0054 2009:3.3355 2010:2.3067 2011:2.5262 2012:2.5959 2013:2.179 2014:2.307 2015:2.8266 2016:2.2885 2017:1.2485 2018:0.9903 2019:1.3175 2020:1.2099 2021:3.2745 2022:1.5285 2023:1.9664 2024:2.2263
  SERIES Sub-Saharan Africa (sum of economies), 2025 preliminary [SSF] n=2
    2024:2.2263 2025:2.1895
    preliminary: true
    dash: "dot"
====================================================================================================
ID s6-inflows-usd | section 6 | type stacked_bar | script analysis/s6/inflows.py
TITLE FDI inflows into Senegal, 2003-2025, million US dollars
SUBTITLE 2025 is preliminary and unexplained
UNITS million current US dollars | X Year | Y FDI inflows, million current US dollars
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
TAKEAWAY Inflows grew from 52.5 million US dollars in 2003 to 4,790.0 million in 2023, then fell 31% to 3,318.7 million in 2024. The preliminary 2025 figure is only 36.6 million and should not be read as a trend until BCEAO confirms it.
NOTE UNCTAD inward FDI flows, current US dollars. The two series never overlap, so the bars are not stacked on each other. Each year is one bar. 2025 is preliminary. UNCTAD and WDI both show 36.6 million US dollars for 2025, while the IMF's Regional Economic Outlook has net FDI of 3.3% of GDP. BCEAO's balance of payments report for 2025 was not on its site when we downloaded its 2024 report (2026-11-07). BCEAO says repayment of the debt that financed the Sangomar oil project began in 2024 (BCEAO 2024 report, PDF p.44). Repayments to parent companies count as negative FDI, which could explain a low 2025 figure, but no approved source says so yet.
OTHER {"preliminary_x": [2025]}
  SERIES Senegal, final data [SEN] n=22
    2003:52.495 2004:77.028 2005:44.588 2006:220.32 2007:297.427 2008:397.633 2009:320.033 2010:266.108 2011:338.219 2012:276.175 2013:311.367 2014:403.098 2015:409.166 2016:472.41 2017:588.293 2018:847.842 2019:1065.463 2020:1845.664 2021:2588.125 2022:2928.676 2023:4789.997 2024:3318.671
  SERIES Senegal, 2025 preliminary [SEN] n=1
    2025:36.577
    preliminary: true
====================================================================================================
ID s6-inward-stock-gdp | section 6 | type line | script analysis/s6/sources.py
TITLE Inward FDI stock relative to GDP, 2003-2025 (2025 preliminary)
SUBTITLE UNCTAD inward stock over World Bank GDP, end of year
UNITS percent of GDP | X Year (end of year) | Y Inward FDI stock, % of GDP
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 35, "global_n": 144, "regional": 10, "regional_n": 41, "year": 2024, "index": "Inward FDI stock, % of GDP (1 = highest)"}
TAKEAWAY The stock of foreign direct investment in Senegal reached 64.1% of GDP at the end of 2024, up from 19.3% in 2015, and ranks 35 of 144 worldwide and 10 of 41 in Sub-Saharan Africa. Sub-Saharan Africa's was 37.9%.
NOTE UNCTAD inward FDI stock (positions at the end of the year, at book value), current US dollars, over WDI GDP. Sub-Saharan Africa is the sum over the sum for the World Bank's Sub-Saharan economies with both figures. Stocks from different publishers differ: for the end of 2022 UNCTAD has 13,184.3 million US dollars for Senegal, Senegal's own report to the IMF 12,074.4 million. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2025. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Book value misses know-how, brands and technology, so the stock understates what foreign firms bring. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
OTHER {"peer_switcher": true, "preliminary_x": [2025]}
  SERIES Senegal [SEN] n=22
    2003:3.9524 2004:4.3781 2005:3.2539 2006:4.0785 2007:5.9922 2008:6.9453 2009:9.5578 2010:10.541 2011:11.0044 2012:12.9246 2013:14.3202 2014:17.0658 2015:19.3031 2016:19.8102 2017:23.4487 2018:23.8593 2019:27.69 2020:36.9585 2021:39.4101 2022:47.4542 2023:60.4419 2024:64.13
  SERIES Senegal, 2025 preliminary [SEN] n=2
    2024:64.13 2025:67.4784
    preliminary: true
    dash: "dot"
  SERIES Côte d'Ivoire [CIV] n=22
    2003:19.884 2004:20.7042 2005:18.7701 2006:21.2472 2007:22.4729 2008:19.1739 2009:21.1138 2010:19.9742 2011:19.1805 2012:20.7036 2013:19.3619 2014:15.7447 2015:16.1105 2016:15.8998 2017:18.6471 2018:17.0023 2019:17.7225 2020:19.764 2021:17.605 2022:19.3036 2023:20.7017 2024:19.6763
  SERIES Côte d'Ivoire, 2025 preliminary [CIV] n=2
    2024:19.6763 2025:21.5464
    preliminary: true
    dash: "dot"
  SERIES Ghana [GHA] n=22
    2003:23.7436 2004:21.9734 2005:19.9594 2006:12.3512 2007:13.8353 2008:16.2324 2009:28.9931 2010:31.3057 2011:33.88 2012:40.2741 2013:31.5823 2014:42.4392 2015:53.3963 2016:53.225 2017:54.877 2018:53.7126 2019:58.5297 2020:59.8249 2021:55.9588 2022:62.1269 2023:58.6525 2024:58.8417
  SERIES Ghana, 2025 preliminary [GHA] n=2
    2024:58.8417 2025:44.5817
    preliminary: true
    dash: "dot"
  SERIES Mali [MLI] n=22
    2003:12.1777 2004:11.6618 2005:11.7322 2006:11.7588 2007:9.9672 2008:8.529 2009:15.4893 2010:15.4483 2011:15.6547 2012:19.4342 2013:21.116 2014:17.9089 2015:19.3384 2016:19.4533 2017:23.5074 2018:22.398 2019:25.3894 2020:30.2295 2021:27.7745 2022:29.9093 2023:31.0846 2024:30.3644
  SERIES Mali, 2025 preliminary [MLI] n=2
    2024:30.3644 2025:33.4893
    preliminary: true
    dash: "dot"
  SERIES Benin [BEN] n=22
    2003:4.3222 2004:4.3454 2005:4.3294 2006:5.4669 2007:6.8095 2008:6.1544 2009:7.8327 2010:6.3355 2011:6.8728 2012:9.3216 2013:11.6611 2014:12.4646 2015:14.3288 2016:14.427 2017:16.9555 2018:15.7357 2019:16.8217 2020:18.0494 2021:16.648 2022:18.0992 2023:18.9093 2024:18.0528
  SERIES Benin, 2025 preliminary [BEN] n=2
    2024:18.0528 2025:19.8986
    preliminary: true
    dash: "dot"
  SERIES Burkina Faso [BFA] n=22
    2003:1.0941 2004:0.8954 2005:1.2262 2006:2.5896 2007:7.3366 2008:3.4445 2009:6.0459 2010:3.5002 2011:5.3551 2012:7.9437 2013:11.5453 2014:12.1365 2015:14.7476 2016:16.0635 2017:16.6456 2018:15.7464 2019:16.3318 2020:15.5151 2021:12.4976 2022:16.0964 2023:18.0204 2024:13.884
  SERIES Burkina Faso, 2025 preliminary [BFA] n=2
    2024:13.884 2025:14.3271
    preliminary: true
    dash: "dot"
  SERIES Guinea-Bissau [GNB] n=22
    2003:8.3029 2004:8.184 2005:0.9267 2006:0.2084 2007:1.2947 2008:1.6482 2009:1.5368 2010:6.6534 2011:7.2476 2012:8.7969 2013:10.5339 2014:11.3905 2015:11.6445 2016:12.2706 2017:12.9581 2018:12.9844 2019:16.9083 2020:18.6156 2021:16.2876 2022:17.5716 2023:17.2478 2024:16.4875
  SERIES Guinea-Bissau, 2025 preliminary [GNB] n=2
    2024:16.4875 2025:17.5965
    preliminary: true
    dash: "dot"
  SERIES Niger [NER] n=22
    2003:2.3222 2004:3.0624 2005:2.2806 2006:3.387 2007:4.8268 2008:8.548 2009:19.1005 2010:28.6734 2011:36.156 2012:43.475 2013:49.2009 2014:47.6937 2015:53.3399 2016:51.1378 2017:56.132 2018:51.085 2019:57.4486 2020:59.9532 2021:54.3781 2022:55.5534 2023:58.9212 2024:49.3339
  SERIES Niger, 2025 preliminary [NER] n=2
    2024:49.3339 2025:52.0948
    preliminary: true
    dash: "dot"
  SERIES Togo [TGO] n=22
    2003:4.4308 2004:5.8494 2005:7.2853 2006:10.3355 2007:11.61 2008:9.8314 2009:10.9344 2010:11.9139 2011:22.3044 2012:25.0864 2013:26.7391 2014:22.944 2015:27.2506 2016:24.2861 2017:27.7353 2018:21.5324 2019:26.1963 2020:25.8781 2021:19.4063 2022:16.0211 2023:15.5976 2024:15.2218
  SERIES Togo, 2025 preliminary [TGO] n=2
    2024:15.2218 2025:17.3511
    preliminary: true
    dash: "dot"
  SERIES Cabo Verde [CPV] n=22
    2003:34.006 2004:35.2466 2005:37.0338 2006:48.6761 2007:48.8631 2008:49.0932 2009:63.5216 2010:260.0129 2011:251.1324 2012:327.8842 2013:344.9857 2014:329.3828 2015:374.6781 2016:362.8781 2017:409.5595 2018:96.1634 2019:97.404 2020:135.8047 2021:115.0845 2022:104.4336 2023:103.1841 2024:94.3702
  SERIES Cabo Verde, 2025 preliminary [CPV] n=2
    2024:94.3702 2025:99.5525
    preliminary: true
    dash: "dot"
  SERIES The Gambia [GMB] n=22
    2003:57.2141 2004:34.0741 2005:36.2412 2006:42.0893 2007:26.0382 2008:21.0216 2009:19.5316 2010:20.9137 2011:25.9599 2012:26.5216 2013:27.2348 2014:27.6417 2015:28.9755 2016:24.2424 2017:25.1405 2018:25.755 2019:27.6446 2020:38.1457 2021:46.6604 2022:53.1267 2023:57.7957 2024:66.9138
  SERIES The Gambia, 2025 preliminary [GMB] n=2
    2024:66.9138 2025:72.3207
    preliminary: true
    dash: "dot"
  SERIES Guinea [GIN] n=22
    2003:7.518 2004:8.974 2005:13.5597 2006:16.7224 2007:17.3767 2008:3.5022 2009:5.7273 2010:7.0928 2011:21.2553 2012:24.6686 2013:24.0921 2014:23.8294 2015:24.3929 2016:43.7835 2017:21.2029 2018:20.9905 2019:18.5242 2020:24.843 2021:27.6277 2022:29.3549 2023:32.0466 2024:32.1524
  SERIES Guinea, 2025 preliminary [GIN] n=2
    2024:32.1524 2025:55.7551
    preliminary: true
    dash: "dot"
  SERIES Liberia [LBR] n=22
    2003:485.2781 2004:413.07 2005:399.1619 2006:348.1588 2007:293.3355 2008:244.9303 2009:380.0876 2010:510.7893 2011:333.8356 2012:373.959 2013:278.3425 2014:235.5782 2015:244.1748 2016:241.0357 2017:248.8938 2018:250.3357 2019:260.7263 2020:269.5434 2021:243.3188 2022:216.7353 2023:204.6458 2024:197.8425
  SERIES Liberia, 2025 preliminary [LBR] n=2
    2024:197.8425 2025:189.7752
    preliminary: true
    dash: "dot"
  SERIES Nigeria [NGA] n=22
    2003:27.9508 2004:23.1301 2005:14.9968 2006:13.1022 2007:13.4153 2008:13.426 2009:18.3817 2010:18.2012 2011:19.3354 2012:21.0173 2013:22.7092 2014:24.8729 2015:28.9544 2016:22.2421 2017:20.0961 2018:19.0621 2019:12.6646 2020:14.5363 2021:14.3685 2022:13.3302 2023:15.4287 2024:34.1565
  SERIES Nigeria, 2025 preliminary [NGA] n=2
    2024:34.1565 2025:31.9443
    preliminary: true
    dash: "dot"
  SERIES Sierra Leone [SLE] n=22
    2003:14.6012 2004:16.7162 2005:11.7821 2006:13.8798 2007:16.8473 2008:11.8069 2009:6.9021 2010:11.3119 2011:26.9594 2012:23.0784 2013:13.4715 2014:14.2429 2015:15.3515 2016:13.873 2017:26.0677 2018:25.8651 2019:26.0858 2020:26.2001 2021:27.5759 2022:30.0651 2023:37.3427 2024:37.0455
  SERIES Sierra Leone, 2025 preliminary [SLE] n=2
    2024:37.0455 2025:36.9704
    preliminary: true
    dash: "dot"
  SERIES Sub-Saharan Africa (sum of economies) [SSF] n=22
    2003:28.1472 2004:27.8047 2005:24.947 2006:23.7394 2007:25.1536 2008:19.8682 2009:28.0428 2010:30.2106 2011:28.1766 2012:29.9798 2013:29.998 2014:30.0508 2015:34.9858 2016:37.0072 2017:36.3902 2018:33.7414 2019:31.219 2020:34.6109 2021:33.7111 2022:31.9455 2023:33.0086 2024:37.9364
  SERIES Sub-Saharan Africa (sum of economies), 2025 preliminary [SSF] n=2
    2024:37.9364 2025:37.6667
    preliminary: true
    dash: "dot"
====================================================================================================
ID s6-outflows-gdp | section 6 | type line | script analysis/s6/outward.py
TITLE Senegal's FDI outflows relative to GDP, 2003-2025 (2025 preliminary)
SUBTITLE UNCTAD outflows over World Bank GDP
UNITS percent of GDP | X Year | Y FDI outflows, % of GDP
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 71, "global_n": 124, "regional": 11, "regional_n": 31, "year": "2015-2024", "index": "FDI outflows, % of GDP, ten-year average (1 = highest)"}
TAKEAWAY Senegal's FDI outflows averaged 0.36% of GDP over 2015-2024, against 0.32% for Sub-Saharan Africa, and were 81.0 million US dollars in 2024, only 2.4% of that year's inflows. The ten-year average ranks 71 of 124 worldwide and 11 of 31 in Sub-Saharan Africa.
NOTE UNCTAD outward FDI flows (new investment abroad by Senegalese firms, net of disinvestment), current US dollars, over WDI GDP. Yearly outflows are small and swing, so the rank uses the 2015-2024 average (economies with all ten years). In 2024 alone Senegal ranked 81 of 131 worldwide and 17 of 35 in Sub-Saharan Africa. UNCTAD's published % of GDP is within 0.05 points of ours in every year. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
OTHER {"peer_switcher": true, "preliminary_x": [2025]}
  SERIES Senegal [SEN] n=22
    2003:0.0303 2004:0.1296 2005:-0.0701 2006:0.0846 2007:0.1765 2008:0.7492 2009:0.4777 2010:0.0138 2011:0.2664 2012:0.317 2013:0.1762 2014:0.1387 2015:0.1765 2016:1.1757 2017:0.3931 2018:0.2284 2019:0.3036 2020:0.4043 2021:0.1878 2022:0.2523 2023:0.2304 2024:0.2519
  SERIES Senegal, 2025 preliminary [SEN] n=2
    2024:0.2519 2025:0.0017
    preliminary: true
    dash: "dot"
  SERIES Côte d'Ivoire [CIV] n=22
    2003:0.109 2004:-0.1085 2005:None 2006:None 2007:None 2008:None 2009:-0.0279 2010:0.0712 2011:0.0416 2012:0.0394 2013:-0.015 2014:0.0332 2015:0.0314 2016:0.0592 2017:1.2874 2018:0.2472 2019:0.1979 2020:0.0021 2021:0.3918 2022:0.2363 2023:0.5967 2024:0.3082
  SERIES Côte d'Ivoire, 2025 preliminary [CIV] n=2
    2024:0.3082 2025:0.3631
    preliminary: true
    dash: "dot"
  SERIES Ghana [GHA] n=22
    2003:0.1408 2004:-0.011 2005:None 2006:None 2007:None 2008:0.0278 2009:0.0266 2010:None 2011:0.0644 2012:0.0026 2013:0.014 2014:0.0216 2015:0.4478 2016:0.0262 2017:0.0263 2018:0.1204 2019:0.86 2020:0.7748 2021:0.1505 2022:-0.0597 2023:0.0137 2024:0.0064
  SERIES Ghana, 2025 preliminary [GHA] n=2
    2024:0.0064 2025:0.034
    preliminary: true
    dash: "dot"
  SERIES Mali [MLI] n=22
    2003:0.0254 2004:0.0121 2005:-0.0126 2006:0.0152 2007:0.0754 2008:0.0053 2009:-0.0084 2010:0.0583 2011:0.0283 2012:0.1078 2013:0.0181 2014:0.0036 2015:0.5286 2016:0.5794 2017:0.0806 2018:0.0014 2019:0.0049 2020:0.0056 2021:0.2429 2022:0.1936 2023:0.1197 2024:0.2917
  SERIES Mali, 2025 preliminary [MLI] n=2
    2024:0.2917 2025:0.1941
    preliminary: true
    dash: "dot"
  SERIES Benin [BEN] n=22
    2003:0.0059 2004:-0.0212 2005:-0.0059 2006:-0.0246 2007:-0.0746 2008:-0.0408 2009:0.3202 2010:-0.1879 2011:0.5578 2012:0.362 2013:0.4681 2014:0.1301 2015:0.2871 2016:0.147 2017:0.2512 2018:0.0685 2019:0.1887 2020:0.1372 2021:0.2426 2022:0.2673 2023:0.0661 2024:0.064
  SERIES Benin, 2025 preliminary [BEN] n=2
    2024:0.064 2025:0.2166
    preliminary: true
    dash: "dot"
  SERIES Burkina Faso [BFA] n=22
    2003:0.0405 2004:-0.1641 2005:-0.0032 2006:0.0154 2007:0.003 2008:-0.0025 2009:0.0898 2010:-0.0349 2011:0.8463 2012:0.5808 2013:0.4337 2014:0.4988 2015:0.1192 2016:0.3936 2017:0.0728 2018:0.4261 2019:0.1025 2020:-0.0403 2021:-0.2189 2022:0.1264 2023:0.2243 2024:0.2465
  SERIES Burkina Faso, 2025 preliminary [BFA] n=2
    2024:0.2465 2025:0.1099
    preliminary: true
    dash: "dot"
  SERIES Guinea-Bissau [GNB] n=22
    2003:0.0932 2004:-1.2886 2005:0.1088 2006:0.0654 2007:-0.0332 2008:-0.0867 2009:-0.0109 2010:0.5865 2011:0.0742 2012:-0.0142 2013:0.0002 2014:0.2423 2015:0.2036 2016:0.0361 2017:0.0227 2018:-0.0261 2019:0.0244 2020:0.0184 2021:0.0496 2022:0.0288 2023:0.0144 2024:0.0177
  SERIES Guinea-Bissau, 2025 preliminary [GNB] n=2
    2024:0.0177 2025:0.0262
    preliminary: true
    dash: "dot"
  SERIES Niger [NER] n=22
    2003:0.0001 2004:0.1882 2005:-0.1009 2006:-0.0206 2007:0.1405 2008:0.334 2009:0.806 2010:-0.7609 2011:0.1059 2012:0.0232 2013:0.9854 2014:0.8162 2015:0.3525 2016:0.3889 2017:0.2561 2018:0.3017 2019:0.2579 2020:0.1098 2021:0.2628 2022:0.0561 2023:0.0493 2024:0.1051
  SERIES Niger, 2025 preliminary [NER] n=2
    2024:0.1051 2025:0.0301
    preliminary: true
    dash: "dot"
  SERIES Togo [TGO] n=22
    2003:-0.212 2004:-0.3941 2005:-0.4616 2006:-0.4337 2007:-0.0187 2008:-0.3481 2009:0.7924 2010:0.7834 2011:19.5442 2012:7.7644 2013:-0.3434 2014:5.6148 2015:6.0578 2016:4.2326 2017:-0.51 2018:0.9988 2019:0.6126 2020:-1.4996 2021:-0.8305 2022:-0.6276 2023:-1.0186 2024:0.7039
  SERIES Togo, 2025 preliminary [TGO] n=2
    2024:0.7039 2025:1.592
    preliminary: true
    dash: "dot"
  SERIES Cabo Verde [CPV] n=22
    2003:None 2004:None 2005:None 2006:None 2007:-0.0222 2008:-0.0029 2009:-0.0448 2010:-0.0089 2011:-0.0752 2012:-0.5818 2013:1.5922 2014:0.4502 2015:-0.9035 2016:0.4255 2017:0.7839 2018:0.3826 2019:0.663 2020:0.1479 2021:-0.054 2022:0.7969 2023:0.2807 2024:0.7556
  SERIES Cabo Verde, 2025 preliminary [CPV] n=2
    2024:0.7556 2025:0.7743
    preliminary: true
    dash: "dot"
  SERIES The Gambia [GMB] n=22
    2003:None 2004:None 2005:None 2006:None 2007:None 2008:None 2009:None 2010:None 2011:-4.1286 2012:-0.7067 2013:-3.5693 2014:None 2015:-1.6544 2016:-0.0943 2017:0.157 2018:0.0288 2019:-0.0897 2020:-0.1923 2021:-0.1681 2022:0.0907 2023:-0.0256 2024:-0.0277
  SERIES The Gambia, 2025 preliminary [GMB] n=2
    2024:-0.0277 2025:-0.0336
    preliminary: true
    dash: "dot"
  SERIES Guinea [GIN] n=22
    2003:None 2004:None 2005:None 2006:None 2007:None 2008:0.9138 2009:-0.7414 2010:-1.4788 2011:0.0121 2012:0.0263 2013:-0.0104 2014:0.0376 2015:0.057 2016:0.2455 2017:0.0108 2018:-0.0028 2019:0.0076 2020:0.0168 2021:-0.0183 2022:0.0412 2023:0.0885 2024:0.0001
  SERIES Guinea, 2025 preliminary [GIN] n=2
    2024:0.0001 2025:0.005
    preliminary: true
    dash: "dot"
  SERIES Liberia [LBR] n=22
    2003:23.1255 2004:33.946 2005:46.032 2006:30.9555 2007:26.4076 2008:22.1285 2009:20.5676 2010:75.9995 2011:-9.2707 2012:49.7337 2013:10.2962 2014:-1.1015 2015:0.9417 2016:4.9336 2017:1.5977 2018:2.4564 2019:3.0718 2020:0.4194 2021:1.8019 2022:2.3556 2023:2.0214 2024:1.5672
  SERIES Liberia, 2025 preliminary [LBR] n=2
    2024:1.5672 2025:1.6387
    preliminary: true
    dash: "dot"
  SERIES Nigeria [NGA] n=22
    2003:0.1598 2004:-0.1921 2005:0.0083 2006:0.1352 2007:0.3144 2008:0.3117 2009:0.5227 2010:0.2514 2011:0.1987 2012:0.3325 2013:0.2379 2014:0.2811 2015:0.2911 2016:0.0829 2017:0.0827 2018:0.1341 2019:0.0427 2020:0.2461 2021:0.2984 2022:0.4345 2023:0.0525 2024:0.1617
  SERIES Nigeria, 2025 preliminary [NGA] n=2
    2024:0.1617 2025:0.408
    preliminary: true
    dash: "dot"
  SERIES Sierra Leone [SLE] n=22
    2003:None 2004:None 2005:-0.2966 2006:None 2007:None 2008:None 2009:None 2010:None 2011:None 2012:None 2013:None 2014:None 2015:None 2016:None 2017:None 2018:None 2019:None 2020:None 2021:None 2022:None 2023:None 2024:None
  SERIES Sub-Saharan Africa (sum of economies) [SSF] n=22
    2003:0.2588 2004:0.3828 2005:0.2589 2006:0.9071 2007:0.606 2008:0.126 2009:0.3683 2010:0.4549 2011:0.2637 2012:0.4903 2013:0.668 2014:0.5847 2015:0.5721 2016:0.529 2017:0.7447 2018:0.4305 2019:0.1725 2020:0.1702 2021:0.1999 2022:0.3841 2023:-0.091 2024:0.09
  SERIES Sub-Saharan Africa (sum of economies), 2025 preliminary [SSF] n=2
    2024:0.09 2025:0.0035
    preliminary: true
    dash: "dot"
====================================================================================================
ID s6-outward-destinations | section 6 | type bar | script analysis/s6/outward.py
TITLE Where Senegal invests abroad: Senegal's report (end-2022) and partners' reports (end-2024)
SUBTITLE Outward direct investment position by destination economy, million US dollars
UNITS million current US dollars | X Destination economy (immediate) | Y Outward FDI position, million current US dollars
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 13: value of announced greenfield FDI projects by source | https://unctad.org/system/files/non-official-document/wir26_tab13.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 16: number of announced greenfield FDI projects by source | https://unctad.org/system/files/non-official-document/wir26_tab16.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 06: value of net cross-border M&A purchases by economy of purchaser | https://unctad.org/system/files/non-official-document/wir26_tab06.xlsx | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 08: number of net cross-border M&A purchases by economy of purchaser | https://unctad.org/system/files/non-official-document/wir26_tab08.xlsx | 2026-11-07
TAKEAWAY Senegal's outward FDI is mostly regional: in its own 2022 report, 80% is in Sub-Saharan Africa and 61% in WAEMU or ECOWAS countries, led by Burkina Faso, the Seychelles and Cabo Verde. Partners' reports for 2024 put France, Mali and Guinea first, and of these only France is missing from Senegal's own report. No source says which sectors the money goes to.
NOTE IMF DIP outward positions by destination. Official: Senegal's own report, latest end-2022, total 925.5 million US dollars. Derived: what each destination economy reports as investment from Senegal, end-2024, total 1,157.9 million, missing destinations that keep figures confidential (Argentina, Australia, Belgium, Switzerland, Czechia, Hong Kong (China), Hungary, Lithuania, Romania, Singapore, Sweden, Uganda and the United States). WAEMU and ECOWAS membership is for the year shown (config/peers.json). Of the eight largest destinations in the partners' reports, Senegal's own report does not list France, Niger, Portugal, Zambia and Mauritius. No source splits Senegal's outward FDI by sector. We searched BCEAO's balance of payments reports for Senegal (2019-2022 and 2024) and for the WAEMU bloc (2021-2024), BCEAO's study of FDI in WAEMU over 2000-2011, the OECD's FDI statistics by industry, the IMF's direct investment positions (formerly CDIS) and UNCTADstat. Over 2016-2025 Senegalese firms announced 12 greenfield projects abroad worth 75.0 million US dollars and made 4 net cross-border acquisitions worth 43.3 million (UNCTAD), but these tables give no sector by country either.
  SERIES Senegal's own report, end-2022 [SEN] n=14
    Burkina Faso:231.3796 Seychelles:153.3377 Cabo Verde:109.8338 Côte d'Ivoire:85.6617 Mali:70.7238 Guinea:38.1414 Ghana:31.1307 Mauritania:18.194 France:None Niger:None Portugal:None Zambia:None Mauritius:None Not specified, incl. confidential:186.4472
  SERIES Partners' reports (derived), end-2024 [SEN] n=14
    Burkina Faso:74.8133 Seychelles:None Cabo Verde:None Côte d'Ivoire:None Mali:313.9988 Guinea:207.38 Ghana:0.2978 Mauritania:None France:350.1842 Niger:113.3913 Portugal:46.283 Zambia:45.5248 Mauritius:17.0 Not specified, incl. confidential:None
====================================================================================================
ID s6-outward-stock-gdp | section 6 | type line | script analysis/s6/outward.py
TITLE Senegal's outward FDI stock relative to GDP, 2003-2025 (2025 preliminary)
SUBTITLE UNCTAD outward stock over World Bank GDP, end of year
UNITS percent of GDP | X Year (end of year) | Y Outward FDI stock, % of GDP
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 86, "global_n": 129, "regional": 12, "regional_n": 32, "year": 2024, "index": "Outward FDI stock, % of GDP (1 = highest)"}
TAKEAWAY Senegal does invest abroad, but little: its outward FDI stock was 3.5% of GDP at the end of 2024 (1,110.9 million US dollars), against an inward stock of 64.1%. It ranks 86 of 129 worldwide and 12 of 32 in Sub-Saharan Africa.
NOTE UNCTAD outward FDI stock (what Senegalese firms own abroad, at book value), current US dollars, over WDI GDP. For the end of 2022 UNCTAD has 990.9 million US dollars and Senegal's own report to the IMF 925.5 million. UNCTAD's published % of GDP differs from ours by 0.05 points or more in 2019-2025. 2025 is preliminary for every economy, so each economy's 2025 segment is a separate, lighter series. Ranks: 1 = the highest value relative to GDP. Economies with fewer than 1 million people (WDI population) and the 24 financial centres and investment hubs that UNCTAD names in its World Investment Report are left out (listed with sources in the rank rule table). World Bank aggregates are never ranked.
OTHER {"peer_switcher": true, "preliminary_x": [2025]}
  SERIES Senegal [SEN] n=22
    2003:0.8611 2004:0.7792 2005:0.5294 2006:0.6939 2007:0.9405 2008:1.1472 2009:1.7361 2010:1.6283 2011:1.6749 2012:2.0483 2013:2.1816 2014:1.9621 2015:2.1328 2016:3.0474 2017:3.5662 2018:3.3093 2019:3.5117 2020:4.0951 2021:3.5488 2022:3.5664 2023:3.5796 2024:3.4532
  SERIES Senegal, 2025 preliminary [SEN] n=2
    2024:3.4532 2025:3.3668
    preliminary: true
    dash: "dot"
  SERIES Côte d'Ivoire [CIV] n=22
    2003:0.1057 2004:None 2005:0.204 2006:0.0862 2007:0.2974 2008:0.2095 2009:0.2181 2010:0.268 2011:0.2859 2012:0.3351 2013:0.2818 2014:0.2476 2015:0.2675 2016:0.3015 2017:1.6829 2018:1.6814 2019:1.701 2020:1.7823 2021:1.7995 2022:1.9789 2023:2.4098 2024:2.3969
  SERIES Côte d'Ivoire, 2025 preliminary [CIV] n=2
    2024:2.3969 2025:2.7454
    preliminary: true
    dash: "dot"
  SERIES Ghana [GHA] n=22
    2003:None 2004:None 2005:None 2006:None 2007:0.2707 2008:0.2651 2009:0.3183 2010:0.2575 2011:0.2752 2012:0.265 2013:0.188 2014:0.2377 2015:0.7108 2016:0.652 2017:0.6326 2018:0.6883 2019:1.5373 2020:2.2757 2021:2.2538 2022:2.3647 2023:2.1838 2024:2.1183
  SERIES Ghana, 2025 preliminary [GHA] n=2
    2024:2.1183 2025:1.5788
    preliminary: true
    dash: "dot"
  SERIES Mali [MLI] n=22
    2003:0.1179 2004:0.1569 2005:0.1059 2006:0.0457 2007:0.1251 2008:0.0956 2009:0.0869 2010:0.1385 2011:0.1367 2012:0.2563 2013:0.2705 2014:0.2229 2015:0.7377 2016:1.2166 2017:1.3515 2018:1.1612 2019:1.1381 2020:1.2359 2021:1.2592 2022:1.4064 2023:1.4477 2024:1.5404
  SERIES Mali, 2025 preliminary [MLI] n=2
    2024:1.5404 2025:1.7529
    preliminary: true
    dash: "dot"
  SERIES Benin [BEN] n=22
    2003:0.3686 2004:0.1507 2005:0.2983 2006:0.2057 2007:0.3634 2008:0.248 2009:0.5901 2010:0.2246 2011:0.7132 2012:1.0698 2013:1.4812 2014:1.3476 2015:1.6914 2016:1.7177 2017:2.0855 2018:1.8396 2019:1.978 2020:2.1296 2021:1.9756 2022:2.1591 2023:2.0488 2024:1.8255
  SERIES Benin, 2025 preliminary [BEN] n=2
    2024:1.8255 2025:2.0312
    preliminary: true
    dash: "dot"
  SERIES Burkina Faso [BFA] n=22
    2003:0.0709 2004:0.0667 2005:0.1206 2006:0.1288 2007:0.1291 2008:0.0411 2009:0.1254 2010:0.075 2011:0.8759 2012:1.4554 2013:1.8716 2014:2.0446 2015:2.2775 2016:2.4079 2017:2.5695 2018:2.591 2019:2.6224 2020:2.5476 2021:1.9063 2022:2.0271 2023:2.1742 2024:2.0132
  SERIES Burkina Faso, 2025 preliminary [BFA] n=2
    2024:2.0132 2025:2.0213
    preliminary: true
    dash: "dot"
  SERIES Guinea-Bissau [GNB] n=22
    2003:None 2004:None 2005:0.1032 2006:0.0687 2007:0.0268 2008:None 2009:None 2010:0.5016 2011:0.4637 2012:0.5068 2013:0.5011 2014:0.6527 2015:0.7764 2016:0.7302 2017:0.7278 2018:0.6319 2019:0.6282 2020:0.6622 2021:0.5938 2022:0.6039 2023:0.5739 2024:0.5269
  SERIES Guinea-Bissau, 2025 preliminary [GNB] n=2
    2024:0.5269 2025:0.5453
    preliminary: true
    dash: "dot"
  SERIES Niger [NER] n=22
    2003:None 2004:0.2177 2005:0.0437 2006:0.1269 2007:0.0876 2008:0.177 2009:1.0177 2010:0.1163 2011:0.1993 2012:0.2129 2013:1.2284 2014:1.7638 2015:2.1202 2016:2.2926 2017:2.6465 2018:2.5346 2019:2.8216 2020:2.9232 2021:2.7171 2022:2.5176 2023:2.4404 2024:2.072
  SERIES Niger, 2025 preliminary [NER] n=2
    2024:2.072 2025:2.1673
    preliminary: true
    dash: "dot"
  SERIES Togo [TGO] n=22
    2003:0.093 2004:None 2005:None 2006:None 2007:None 2008:1.189 2009:2.0152 2010:2.6499 2011:20.4374 2012:28.8475 2013:26.7508 2014:27.3128 2015:33.1502 2016:34.4583 2017:36.7223 2018:32.8269 2019:32.9895 2020:32.0464 2021:25.1278 2022:22.7402 2023:19.909 2024:17.7758
  SERIES Togo, 2025 preliminary [TGO] n=2
    2024:17.7758 2025:19.6563
    preliminary: true
    dash: "dot"
  SERIES Cabo Verde [CPV] n=22
    2003:None 2004:None 2005:None 2006:None 2007:None 2008:None 2009:0.1216 2010:0.1167 2011:0.1659 2012:2.4223 2013:5.8691 2014:13.8672 2015:8.2261 2016:8.6429 2017:10.5237 2018:2.4224 2019:3.0501 2020:4.6029 2021:3.9295 2022:4.2148 2023:4.2119 2024:4.4291
  SERIES Cabo Verde, 2025 preliminary [CPV] n=2
    2024:4.4291 2025:5.2408
    preliminary: true
    dash: "dot"
  SERIES The Gambia [GMB] n=22
    2003:None 2004:None 2005:None 2006:None 2007:None 2008:None 2009:None 2010:None 2011:None 2012:None 2013:None 2014:None 2015:None 2016:None 2017:None 2018:None 2019:None 2020:3.2558 2021:1.8251 2022:2.1514 2023:1.9655 2024:1.9193
  SERIES The Gambia, 2025 preliminary [GMB] n=2
    2024:1.9193 2025:1.746
    preliminary: true
    dash: "dot"
  SERIES Guinea [GIN] n=22
    2003:0.348 2004:0.33 2005:0.4084 2006:0.4145 2007:0.2784 2008:2.062 2009:2.1377 2010:2.0951 2011:2.1376 2012:1.9371 2013:0.8034 2014:0.8043 2015:0.849 2016:1.1141 2017:0.0359 2018:0.0367 2019:0.0399 2020:0.0548 2021:0.027 2022:0.0648 2023:0.0836 2024:0.075
  SERIES Guinea, 2025 preliminary [GIN] n=2
    2024:0.075 2025:0.0712
    preliminary: true
    dash: "dot"
  SERIES Liberia [LBR] n=22
    2003:264.6432 2004:253.4613 2005:308.6921 2006:289.2538 2007:262.1506 2008:230.6643 2009:245.7524 2010:235.9502 2011:179.7593 2012:204.1472 2013:136.7526 2014:133.5969 2015:134.4797 2016:132.6329 2017:134.5325 2018:135.7291 2019:143.0187 2020:149.8985 2021:137.3241 2022:122.9307 2023:114.0605 2024:106.3368
  SERIES Liberia, 2025 preliminary [LBR] n=2
    2024:106.3368 2025:98.5166
    preliminary: true
    dash: "dot"
  SERIES Nigeria [NGA] n=22
    2003:4.3701 2004:3.5635 2005:0.1719 2006:0.2619 2007:0.5414 2008:0.7555 2009:1.396 2010:3.4269 2011:3.0178 2012:2.8332 2013:2.6348 2014:2.2884 2015:2.3589 2016:1.9156 2017:1.8134 2018:1.7119 2019:1.8283 2020:2.05 2021:2.5563 2022:2.8282 2023:3.4596 2024:6.9631
  SERIES Nigeria, 2025 preliminary [NGA] n=2
    2024:6.9631 2025:6.3721
    preliminary: true
    dash: "dot"
  SERIES Sub-Saharan Africa (sum of economies) [SSF] n=22
    2003:7.4166 2004:8.2382 2005:5.6577 2006:6.0787 2007:6.8867 2008:6.0188 2009:8.4645 2010:8.6614 2011:8.6329 2012:9.4614 2013:10.1064 2014:10.776 2015:12.9001 2016:15.7894 2017:21.2489 2018:17.8677 2019:14.1626 2020:17.7164 2021:14.5021 2022:13.1144 2023:11.141 2024:12.5278
  SERIES Sub-Saharan Africa (sum of economies), 2025 preliminary [SSF] n=2
    2024:12.5278 2025:12.9768
    preliminary: true
    dash: "dot"
====================================================================================================
ID s6-rank-exclusions | section 6 | type table | script analysis/s6/ranks.py
TITLE The rank rule: who is left out of the FDI ranks, and why
SUBTITLE Financial centres and investment hubs named by UNCTAD, and economies under the population cut
UNITS list of economies | X None | Y None
SRC UNCTAD World Investment Report 2019: annex table 1 note a, regional investment hubs, conduits | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07
SRC UNCTAD World Investment Report 2026, chapter I: conduit flows through major European financial centres, the United Kingdom as a hub | https://unctad.org/system/files/official-document/wir2026_ch01_en.pdf | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY The rule matters for Senegal's world rank: in 2024 it moves Senegal on FDI inflows from 20 of 192 to 8 of 144 worldwide, because 12 economies above it, such as the Cayman Islands, Guyana, Hong Kong (China) and Luxembourg, are small or named financial centres. In Sub-Saharan Africa its place does not change (4 of 45 for all economies, 4 of 40 under the rule).
NOTE FDI into financial centres and tiny economies is mostly money passing through holding companies, or one project that swamps a small GDP, so ranking Senegal against them says little. We use only centres that UNCTAD itself names in the World Investment Report files we downloaded, and each name was checked on the cited page. 15 of the 24 named centres also fall under the population cut. Other places sometimes called financial centres stay in the ranks unless an approved source names them. Every rank in this section is also shown for all economies, so the effect of the rule is visible.
  COLUMNS Economy | ISO3 | In our ranks? | Reason | Source
  ROW Anguilla | AIA | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Antigua and Barbuda | ATG | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Aruba | ABW | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW The Bahamas | BHS | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Barbados | BRB | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW British Virgin Islands | VGB | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Cayman Islands | CYM | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Curacao | CUW | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Dominica | DMA | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Grenada | GRD | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Montserrat | MSR | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW St. Kitts and Nevis | KNA | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW St. Lucia | LCA | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW St. Vincent and the Grenadines | VCT | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Sint Maarten | SXM | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Turks and Caicos Islands | TCA | left out | UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals | UNCTAD World Investment Report 2019, annex table 1, note a, PDF p.230
  ROW Netherlands | NLD | left out | UNCTAD names it as a regional investment hub, a gateway for other countries' investment | UNCTAD World Investment Report 2019, chapter I, PDF p.44
  ROW Luxembourg | LUX | left out | UNCTAD names it as a regional investment hub, a gateway for other countries' investment | UNCTAD World Investment Report 2019, chapter I, PDF p.44
  ROW Hong Kong (China) | HKG | left out | UNCTAD names it as a regional investment hub, a gateway for other countries' investment | UNCTAD World Investment Report 2019, chapter I, PDF p.44
  ROW Singapore | SGP | left out | UNCTAD names it as a regional investment hub, a gateway for other countries' investment | UNCTAD World Investment Report 2019, chapter I, PDF p.44
  ROW Mauritius | MUS | left out | UNCTAD says it plays the regional hub role in Africa, on a smaller scale | UNCTAD World Investment Report 2019, chapter I, PDF p.45
  ROW Cyprus | CYP | left out | UNCTAD names it as an important conduit for FDI from third countries | UNCTAD World Investment Report 2019, chapter II, PDF p.73
  ROW Switzerland | CHE | left out | UNCTAD names it when it strips conduit flows through major European financial centres | UNCTAD World Investment Report 2026, chapter I, PDF p.5
  ROW Ireland | IRL | left out | UNCTAD names it when it strips conduit flows through major European financial centres | UNCTAD World Investment Report 2026, chapter I, PDF p.5
  ROW United Kingdom | GBR | kept in | UNCTAD calls it both a large market and an investment hub. Kept in the ranks because it is a large market, not only a hub | UNCTAD World Investment Report 2026, chapter I, PDF p.18
  ROW Every economy with fewer than 1 million people |  | left out | World Bank WDI population in the rank year. In 2024, 41 economies with inflow and GDP data fall under the cut | World Bank WDI, SP.POP.TOTL
====================================================================================================
ID s6-rank-table | section 6 | type table | script analysis/s6/ranks.py
TITLE Senegal's FDI ranks, worldwide and in Sub-Saharan Africa
SUBTITLE 1 = the highest value relative to GDP, always of N economies with data
UNITS rank of N (1 = highest), value in percent of GDP | X None | Y None
SRC UNCTADstat, FDI flows and stocks (US.FdiFlowsStock), inflows, outflows and stocks in current US dollars | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | 2026-11-07
SRC World Bank WDI, NY.GDP.MKTP.CD (GDP, current US$, the denominator of every % of GDP) | https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank WDI, SP.POP.TOTL (population, used for the 1 million people rank rule) | https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv&source=2 | 2026-11-07
SRC World Bank API country metadata (regions used for Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC UNCTAD World Investment Report 2026, annex table 14: value of announced greenfield FDI projects by destination | https://unctad.org/system/files/non-official-document/wir26_tab14.xlsx | 2026-11-07
RANK {"global": 8, "global_n": 144, "regional": 4, "regional_n": 40, "year": 2024, "index": "FDI inflows, % of GDP (1 = highest)"}
TAKEAWAY Relative to GDP, Senegal is in the top ten of FDI destinations worldwide under our rule: 3 of 145 in 2023 (2 of 41 in Sub-Saharan Africa) and 8 of 144 in 2024 (4 of 40). As an investor abroad it is in the lower half, 86 of 129 worldwide and 12 of 32 in Sub-Saharan Africa on its outward stock.
NOTE Every value is UNCTAD's US dollar figure (greenfield: UNCTAD's announced project value) over World Bank WDI GDP. 'Our rule' leaves out economies with fewer than 1 million people in the rank year and the 24 financial centres and investment hubs UNCTAD names (rank rule table). In 2024 the rule removes 48 of the 192 economies with data (41 for population, 7 more as named financial centres). 'All economies' keeps everyone with data, World Bank aggregates aside. N changes with data coverage: fewer economies have 2025 GDP, and fewer report outward FDI. 2025 values are preliminary, so the 2025 row and the 2016-2025 average are shown only next to their final-data versions.
  COLUMNS Measure (1 = highest) | Year or period | Senegal, % of GDP | Rank worldwide, our rule | Rank in Sub-Saharan Africa, our rule | Rank worldwide, all economies | Rank in Sub-Saharan Africa, all economies
  ROW FDI inflows, % of GDP | 2024 | 10.3 | 8 of 144 | 4 of 40 | 20 of 192 | 4 of 45
  ROW FDI inflows, % of GDP (peak year) | 2023 | 15.6 | 3 of 145 | 2 of 41 | 9 of 193 | 2 of 46
  ROW FDI inflows, % of GDP (2025 preliminary) | 2025 | 0.10 | 127 of 142 | 36 of 40 | 163 of 182 | 41 of 45
  ROW FDI inflows, % of GDP, average without the preliminary year | 2015-2024 | 6.9 | 8 of 143 | 3 of 40 | 24 of 189 | 5 of 45
  ROW FDI inflows, % of GDP, average including preliminary 2025 | 2016-2025 | 6.7 | 11 of 141 | 5 of 40 | 25 of 180 | 7 of 45
  ROW Inward FDI stock, % of GDP | 2024 | 64.1 | 35 of 144 | 10 of 41 | 66 of 191 | 13 of 46
  ROW Announced greenfield value, % of GDP | 2016-2025 | 3.6 | 37 of 142 | 16 of 41 | 47 of 178 | 18 of 46
  ROW Outward FDI stock, % of GDP | 2024 | 3.5 | 86 of 129 | 12 of 32 | 116 of 168 | 14 of 35
  ROW FDI outflows, % of GDP, average | 2015-2024 | 0.36 | 71 of 124 | 11 of 31 | 91 of 161 | 12 of 35
====================================================================================================
ID s6-stock-by-source | section 6 | type bar | script analysis/s6/sources.py
TITLE Who holds FDI in Senegal: Senegal's report (end-2022) and partners' reports (end-2024)
SUBTITLE Inward direct investment position by immediate investor economy, million US dollars
UNITS million current US dollars | X Investor economy (immediate investor) | Y Inward FDI position, million current US dollars
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC OECD FDI statistics (BMD4), OECD reporters' positions in Senegal | https://sdmx.oecd.org/public/rest/data/OECD.DAF.INV,DSD_FDI@DF_FDI_CTRY_IND_SUMM,1.0/.LE_FA_F+LE_FA_F5+LE_FA_FL+T_FA_F+T_FA_F5A+T_FA_F5B+T_FA_FL.USD_EXC......SEN...A.?dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC UNCTAD World Investment Report 2019: regional investment hubs (PDF p.44-45) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07
TAKEAWAY In Senegal's own report for 2022, the United Kingdom (19.9%), Australia (17.2%), France (15.1%) and the Netherlands (9.7%) held the most FDI, and 17.4% was not attributed to any economy. Partners' reports for 2024 put France (55.2%) and Mauritius (19.5%) first, but the United Kingdom keeps its figure confidential and Australia reports only 0.6 million US dollars.
NOTE Official data are what Senegal's central bank reports about foreign money invested in Senegal. Derived (mirror) data flip the view: the IMF adds up what every other country says its own companies have invested in Senegal. Senegal's own reports stop at 2022 and skip 2013 and 2015, so the latest view is the derived one. It misses investors whose home countries keep the figure confidential (Austria, Belgium, Switzerland, Estonia, the United Kingdom, Hong Kong (China), Japan and Sweden in 2024). Both views record the immediate investor, the company that holds the shares, not the ultimate owner. UNCTAD names the Netherlands and Mauritius as regional investment hubs (UNCTAD World Investment Report 2019, PDF p.44-45), so money recorded under them may come from firms based elsewhere. The chart shows the top 8 economies of each view. A missing bar means that view has no figure for the economy: it is not listed, or its figure is confidential. A figure of zero shows as a '0' at the axis: Indonesia reports zero for the end of 2024.
  SERIES Senegal's own report, end-2022 [SEN] n=14
    United Kingdom:2405.0103 Australia:2075.4038 France:1818.2336 Netherlands:1171.0418 Mauritius:540.6 China:182.9893 Indonesia:144.1536 United States:142.072 Morocco:117.1691 Spain:33.5527 Portugal:None Nigeria:75.7108 Algeria:None Not specified, incl. confidential:2095.982
  SERIES Partners' reports (derived), end-2024 [SEN] n=14
    United Kingdom:None Australia:0.6217 France:3119.3332 Netherlands:23.8947 Mauritius:1102.981 China:239.3237 Indonesia:0.0 United States:52.0 Morocco:285.6578 Spain:147.5238 Portugal:137.353 Nigeria:134.1677 Algeria:133.3494 Not specified, incl. confidential:None
====================================================================================================
ID s6-stock-source-mirror | section 6 | type table | script analysis/s6/sources.py
TITLE The same stock seen from both sides, end-2022
SUBTITLE Senegal's report against each investor economy's own report, million US dollars
UNITS million current US dollars | X None | Y None
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC OECD FDI statistics (BMD4), OECD reporters' positions in Senegal | https://sdmx.oecd.org/public/rest/data/OECD.DAF.INV,DSD_FDI@DF_FDI_CTRY_IND_SUMM,1.0/.LE_FA_F+LE_FA_F5+LE_FA_FL+T_FA_F+T_FA_F5A+T_FA_F5B+T_FA_FL.USD_EXC......SEN...A.?dimensionAtObservation=AllDimensions&format=csvfilewithlabels | 2026-11-07
SRC UNCTAD World Investment Report 2019: regional investment hubs (PDF p.44-45) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07
TAKEAWAY For the end of 2022, Senegal records 12,074.4 million US dollars of FDI but its partners report only 4,540.2 million. Of the three largest investors in Senegal's report, the United Kingdom and Australia keep their figures confidential, and the Netherlands reports 18.1 million against Senegal's 1,171.0 million, a gap that fits UNCTAD's description of it as an investment hub.
NOTE Both columns are IMF DIP for the end of 2022: official (reported by Senegal) and derived (reported by each partner). 'Confidential' means the partner reports a figure but does not publish it. 'Not reported' means no figure. A 0.0 is a reported zero, not a small figure rounded down: Indonesia reports zero for the end of 2022. The two sides can differ because of confidentiality, different valuation, and because a firm may route its stake through a holding company in a third economy. Senegal's 2022 report is its latest.
  COLUMNS Investor economy | Senegal's report, end-2022 | Investor economy's report, end-2022 | Senegal's figure relative to the partner's
  ROW United Kingdom | 2,405.0 | confidential | 
  ROW Australia | 2,075.4 | confidential | 
  ROW France | 1,818.2 | 2,141.5 | 0.8 times
  ROW Netherlands (UNCTAD-named hub) | 1,171.0 | 18.1 | 64.6 times
  ROW Mauritius (UNCTAD-named hub) | 540.6 | 1,011.0 | 0.5 times
  ROW China | 183.0 | 176.8 | 1.0 times
  ROW Indonesia | 144.2 | 0.0 | 
  ROW United States | 142.1 | 37.0 | 3.8 times
  ROW Côte d'Ivoire | 108.0 | 184.5 | 0.6 times
  ROW Nigeria | 75.7 | 175.1 | 0.4 times
  ROW Spain | 33.6 | 171.7 | 0.2 times
  ROW Canada | not listed | 162.5 | 
  ROW Morocco | 117.2 | 154.4 | 0.8 times
  ROW Total, all economies | 12,074.4 | 4,540.2 | 2.7 times
====================================================================================================
ID s6-stock-source-trend | section 6 | type line | script analysis/s6/sources.py
TITLE Senegal's inward FDI stock by investor economy, 2011-2022
SUBTITLE Senegal's own reports to the IMF, the 5 largest investors at the end of 2022
UNITS million current US dollars | X Year (end of year) | Y Inward FDI position, million current US dollars
SRC IMF Direct Investment Positions (DIP, formerly CDIS), Senegal by counterpart economy (api.imf.org, DIP 12.0.1) | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
TAKEAWAY France's holdings grew from 546 million US dollars in 2011 to 1,818 million in 2022, but its share fell from 44.5% to 15.1%. During the debt-financed oil and gas build-up from 2019 to 2022, the United Kingdom's holdings rose from 769 to 2,405 million and Australia's from 60 to 2,075 million, and the Netherlands and Mauritius, not listed separately in 2019, reached 1,171 and 541 million.
NOTE IMF DIP, official data reported by Senegal, by immediate investor. Senegal did not report for 2013 and 2015, so the lines break there. In the years it reported, an economy with no point was not listed separately, and a point at zero is a figure Senegal reported as zero (Australia in 2011-2012 and the Netherlands in 2012). Shares are of the total for all economies (1,227.4 million US dollars in 2011, 12,074.4 million in 2022).
  SERIES United Kingdom [GBR] n=12
    2011:16.8739 2012:0.6626 2013:None 2014:15.8332 2015:None 2016:19.9105 2017:270.1463 2018:363.4863 2019:769.1068 2020:1588.2521 2021:1870.6332 2022:2405.0103
  SERIES Australia [AUS] n=12
    2011:0.0 2012:0.0 2013:None 2014:22.5808 2015:None 2016:35.6746 2017:44.8213 2018:58.3587 2019:60.0493 2020:95.6707 2021:1264.099 2022:2075.4038
  SERIES France [FRA] n=12
    2011:546.4788 2012:526.7469 2013:None 2014:822.7677 2015:None 2016:721.5397 2017:1032.7217 2018:1186.3082 2019:1609.2013 2020:1886.8236 2021:1818.49 2022:1818.2336
  SERIES Netherlands [NLD] n=12
    2011:84.5173 2012:0.0 2013:None 2014:25.6292 2015:None 2016:None 2017:None 2018:None 2019:None 2020:1040.0392 2021:978.419 2022:1171.0418
  SERIES Mauritius [MUS] n=12
    2011:13.3419 2012:16.9984 2013:None 2014:58.9854 2015:None 2016:None 2017:None 2018:None 2019:None 2020:208.4336 2021:324.2487 2022:540.6
  SERIES Not specified, incl. confidential [None] n=12
    2011:192.5284 2012:190.5477 2013:None 2014:601.9367 2015:None 2016:960.0962 2017:1231.04 2018:1174.2415 2019:1132.7219 2020:1211.6826 2021:1460.4691 2022:2095.982
====================================================================================================
ID s6-waemu-stock-by-sector | section 6 | type stacked_bar | script analysis/s6/sectors.py
TITLE WAEMU's inward FDI stock by sector, end-2021 to end-2023: the bloc, not Senegal
SUBTITLE Share of the inward FDI stock of the eight WAEMU members together. BCEAO does not split it by member, and no source gives Senegal's own stock by sector
UNITS percent of the WAEMU inward FDI stock | X End of year | Y Share of WAEMU's inward FDI stock, %
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2021: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.28) | https://www.bceao.int/sites/default/files/2023-09/Rapport%20annuel%20de%20la%20balance%20des%20paiements%20et%20de%20la%20position%20ext%C3%A9rieure%20globale%20r%C3%A9gionales%20-%202021.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2022: section 2.3.1, inward FDI stock by sector and by instrument, and Senegal's share of the bloc's gross FDI inflows (PDF p.31) | https://www.bceao.int/sites/default/files/2024-08/Rapport-sur-la-balance-des-paiements-regionale-2022.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2023: section 2.3.1, inward FDI stock by sector and by instrument (PDF p.27) | https://cofeb.bceao.int/sites/default/files/2025-10/Rapport_sur_la_Balance_des_Paiements_Regionale_au_titre_de_l-annee_2023.pdf | 2026-11-25
SRC BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA 2024: section 2.3.1, the same paragraph, which repeats the end-2023 shares (PDF p.27) | https://www.bceao.int/sites/default/files/inline-files/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%20R%C3%A9gionales%20-%202024_1.pdf | 2026-11-25
TAKEAWAY Across the WAEMU bloc, extractive industries rose from 35.7% of the inward FDI stock at the end of 2021 to 52.6% at the end of 2023, ahead of financial intermediation, insurance and pensions (16.9%) and manufacturing (8.6%). This is the bloc, not Senegal, which received 50.2% of the bloc's gross FDI inflows in 2021 and 48.1% in 2022.
NOTE BCEAO's regional balance of payments reports give the inward FDI stock of the eight WAEMU members together by sector, as shares at the end of each year. They do not split it by member, so this is the bloc, not Senegal. Senegal received 50.2% of the bloc's gross FDI inflows in 2021 and 48.1% in 2022, so the bloc's recent mix leans on Senegal's, but it is not the same. BCEAO names five sectors for end-2021 and seven for end-2023. Transport and construction are named only from end-2023, and before that they sit inside other sectors. Other sectors (not named by BCEAO) is 100 minus the named shares, so it is not the same group every year. BCEAO's 2024 edition repeats every end-2023 share, sectors and the equity and debt split alike, so end-2024 is left out as a likely copy, not new data. Intercompany debt rose from 38.1% of the bloc's stock at the end of 2021 to 49.9% at the end of 2023.
  SERIES Extractive industries [WAEMU] n=3
    2021:35.7 2022:36.8 2023:52.6
  SERIES Financial intermediation, insurance and pensions [WAEMU] n=3
    2021:22.0 2022:22.8 2023:16.9
  SERIES Manufacturing [WAEMU] n=3
    2021:11.9 2022:12.6 2023:8.6
  SERIES Trade (commerce) [WAEMU] n=3
    2021:7.7 2022:7.4 2023:5.4
  SERIES Transport [WAEMU] n=3
    2021:None 2022:None 2023:4.7
  SERIES Communication [WAEMU] n=3
    2021:5.9 2022:4.8 2023:3.6
  SERIES Construction [WAEMU] n=3
    2021:None 2022:None 2023:3.4
  SERIES Other sectors (not named by BCEAO) [None] n=3
    2021:16.8 2022:15.6 2023:4.8
====================================================================================================
ID s7-agreements | section 7 | type table | script analysis/s7/agreements.py
TITLE Senegal's trade agreements: partners, dates and scope
UNITS dates, counts and DESTA flags | X None | Y None
SRC DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), list of treaties | https://www.designoftradeagreements.org/media/filer_public/5e/11/5e11943b-8871-4e8b-bcb2-8188aa83969c/desta_list_of_treaties_02_03.csv | 2026-11-07
SRC DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), depth indices | https://www.designoftradeagreements.org/media/filer_public/0c/64/0c64ec71-5728-409f-91d8-64c324bf4400/desta_indices_version_02_03.csv | 2026-11-07
SRC DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), content coding | https://www.designoftradeagreements.org/media/filer_public/53/af/53af422c-29b0-48f9-bf1c-3537f5c028d4/desta_version_02_03.csv | 2026-11-07
SRC DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), explanatory notes on the indices | https://www.designoftradeagreements.org/media/filer_public/bd/45/bd45e689-0b6b-451c-bfc4-064305541d1e/explanatory_notes_indices_final.pdf | 2026-11-07
SRC WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO Preferential Trade Arrangements database, Senegal as beneficiary | https://ptadb.wto.org/Country.aspx?code=686 | 2026-11-07
SRC WTO, least-developed countries page | https://www.wto.org/english/thewto_e/whatis_e/tif_e/org7_e.htm | 2026-11-07
SRC AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07
SRC African Union, AfCFTA status list (signature, ratification, deposit) | https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf | 2026-11-07
SRC Federal Register notice on the AGOA extension | https://www.govinfo.gov/content/pkg/FR-2026-09-18/pdf/2026-19191.pdf | 2026-11-07
SRC USTR notice in the Federal Register, AGOA designations for 2026 | https://www.govinfo.gov/content/pkg/FR-2026-06-30/pdf/2026-13177.pdf | 2026-11-07
PENDING ['G1.9']
TAKEAWAY Senegal is a party to 3 agreements in force: WAEMU and ECOWAS, both customs unions covering goods, and the AfCFTA, the only one whose text also covers services and investment (DESTA depth 5 of 7, against 3 for WAEMU and 2 for ECOWAS). So far it trades under the two West African ones, but not yet under the AfCFTA (pending clearance). It has no reciprocal deal with the EU or the US and relies on one-way preferences instead, because the West Africa EPA is not in force.
NOTE Every DESTA v2.3 (Sept 2025) base treaty that includes Senegal (18 treaties), plus two one-way preference schemes, which are not PTAs because Senegal gives nothing back. Dates: WTO RTA database where it has the agreement, otherwise DESTA's year. Scope uses DESTA's depth flags, which count a topic only when the text has a substantive provision on it. So 'goods only' for WAEMU and ECOWAS means no substantive services or investment chapter, although DESTA's detailed coding finds some services and investment language. Depth adds 7 such flags (full free trade, services, investment, standards, public procurement, competition, intellectual property). AfCFTA's depth is our own calculation, applying DESTA's published rule to DESTA's coding, so it is not an official DESTA value. The WTO notification of AfCFTA covers goods only. DESTA and the WTO list still show Burkina Faso, Mali and Niger in ECOWAS, so membership after 29 January 2025 comes from the BCEAO chronology. Partner counts for WAEMU and ECOWAS are current members, others are the largest member list DESTA records. The African Economic Community treaty is a framework treaty, so it is listed but not counted among the agreements in force. Status as of 7 November 2026.
  COLUMNS Agreement | Type | Partners | Signed | In force | Scope (DESTA) | Depth (DESTA, 0 to 7) | Status in 2026
  ROW West African Economic and Monetary Union | Customs union | 7 other WAEMU members | 10 January 1994 | 1 August 1994 (treaty), 1 January 2000 (customs union) | Goods only. Also standards and competition | 3 | In force. 8 members, all on the CFA franc (BCEAO)
  ROW Economic Community of West African States (ECOWAS), revised treaty | Customs union | 11 other ECOWAS members since 29 January 2025 | 24 July 1993 | 23 August 1995 | Goods only. Also standards | 2 | In force. 12 members after Burkina Faso, Mali and Niger left on 29 January 2025 (BCEAO chronology)
  ROW African Continental Free Trade Area (AfCFTA) | Free trade area | 53 other African signatories | 21 March 2018 | 30 May 2019 | Goods, services and investment. Also standards and intellectual property | 5 (derived, not an official DESTA value) | In force. Senegal is a party (WTO). Senegal ratified on 12 March 2019 but has not yet put its tariff schedule into national law, so it does not yet trade under AfCFTA preferences (AU, AfCFTA Secretariat) (pending clearance)
  ROW African Economic Community | Customs union as its goal (DESTA) | 51 other African states | 1991 | 1994 | Goods only. Also standards | 2 | Framework treaty in force since 12 May 1994 (UNCTAD). Listed, not counted as a working trade agreement here
  ROW EC West African States EPA | Not coded | 42 other parties (the EU and West African states) | 2014 | No date recorded | Not coded by DESTA | n/a | Not in force. Initialled on 30 June 2014, the WTO still lists it as under negotiation
  ROW Cotonou Agreement | Partial scope (some goods) | 90 other parties (European Union and ACP states) | 2000 | 2003 | Goods and investment. Also standards | 2 | One-way EU trade preferences ended on 31 December 2007 (WTO review). Successor Samoa Agreement signed, not in force (UNCTAD)
  ROW Lome IV | Partial scope (some goods) | 79 other parties (EC and ACP states) | 1989 | 1991 | Goods, services and investment. Also competition | 3 | Ended, followed by the Cotonou Agreement (DESTA)
  ROW Lome III | Partial scope (some goods) | 74 other parties (EEC and ACP states) | 8 December 1984 | 1 March 1986 | Goods, services and investment. Also competition | 3 | Inactive since 1 September 1991 (WTO)
  ROW Lome II | Partial scope (some goods) | 66 other parties (EEC and ACP states) | 31 October 1979 | 1 January 1981 | Goods only | 0 | Inactive since 1 March 1986 (WTO)
  ROW Lome I | Partial scope (some goods) | 54 other parties (EEC and ACP states) | 28 February 1975 | 1 April 1976 | Goods only | 0 | Inactive since 1 January 1981 (WTO)
  ROW Yaounde II | Free trade area | 23 other parties (EEC and African states) | 29 July 1969 | 1 January 1971 | Goods only | 1 | Inactive since 1 April 1976 (WTO)
  ROW Yaounde I | Partial scope (some goods) | 23 other parties (EEC and African states) | 20 July 1963 | 1 January 1964 | Goods and investment | 1 | Inactive since 1 January 1971 (WTO)
  ROW Economic Community of West African States (ECOWAS) | Customs union | 14 other West African states | 1975 | 1975 | Goods only | 1 | Replaced by the revised treaty, terminated 23 August 1995 (UNCTAD)
  ROW West African Economic Community (CEAO) | Customs union | 6 other West African states | 1973 | 1974 | Goods only | 1 | Historical, it succeeded UDEAO (BCEAO chronology)
  ROW Customs and Economic Union of West African States (UDEAO) | Not coded | 6 other West African states | 1966 | 1966 | Not coded by DESTA | n/a | Historical (DESTA only)
  ROW West African Customs Union (UDAO) | Not coded | 6 other West African states | 1959 | No date recorded | Not coded by DESTA | n/a | Historical (DESTA only)
  ROW Morocco Senegal | Partial scope (some goods) | Morocco | 1963 | No date recorded | Goods only | 0 | Status unclear, DESTA records no entry into force
  ROW Senegal Tunisia | Not coded | Tunisia | 1962 | No date recorded | Not coded by DESTA | n/a | Status unclear, DESTA records no entry into force
  ROW EU Everything But Arms (part of the EU GSP) | One-way preference (not a PTA) | European Union | n/a | No end date listed (WTO preference database) | Goods, duty-free for all but arms | n/a | Senegal qualifies as a least developed country (WTO)
  ROW US African Growth and Opportunity Act (AGOA) | One-way preference (not a PTA) | United States | n/a | 18 May 2000 (WTO record) | Goods, duty-free for eligible products | n/a | WTO still lists Senegal as a beneficiary (November 2026). USTR designated Senegal for 2026, and AGOA was extended to 31 December 2028 by Public Law 119-103 (pending clearance)
====================================================================================================
ID s7-bits-fdi-sources | section 7 | type table | script analysis/s7/investment.py
TITLE Do Senegal's biggest investors have a BIT? Top 10 sources of FDI stock, 2022
UNITS US$ million, percent and treaty status | X None | Y None
SRC IMF Direct Investment Positions (formerly CDIS), Senegal's inward positions by source economy | https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/DIP/12.0.1/SEN.*.*.*.A?attributes=STATUS%2CDERIVATION_TYPE%2CSCALE%2CPUBLICATION_DATE%2CUPDATE_DATE | 2026-11-07
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
TAKEAWAY Only 6 of Senegal's top 10 investor economies, holding 51% of its FDI stock, have a BIT in force. Australia, the second-largest source in 2022 with 17% of the stock, has no BIT, and neither do China and Indonesia.
NOTE FDI stock by source economy as reported by Senegal itself to the IMF (official data, end 2022), from data/clean/fdi_by_source.csv, the file section 6 uses. Shares are of the total of 12,074 million US dollars, our calculation. 17% of the stock has no source economy (not specified or confidential). Sources are immediate investors, so a holding company in one country can channel money from another. BIT status from the UNCTAD IIA Navigator. Section 6 covers FDI itself, this table only asks whether the main investors are covered by a treaty.
  COLUMNS Source economy | ISO3 | Inward FDI stock from it, end 2022 (US$ million) | Share of Senegal's inward FDI stock (%) | BIT with Senegal
  ROW United Kingdom | GBR | 2,405 | 19.9 | In force since 1984
  ROW Australia | AUS | 2,075 | 17.2 | No BIT
  ROW France | FRA | 1,818 | 15.1 | In force since 2010
  ROW Netherlands | NLD | 1,171 | 9.7 | In force since 1981
  ROW Mauritius | MUS | 541 | 4.5 | In force since 2009
  ROW China | CHN | 183 | 1.5 | No BIT
  ROW Indonesia | IDN | 144 | 1.2 | No BIT
  ROW United States | USA | 142 | 1.2 | In force since 1990
  ROW India | IND | 138 | 1.1 | In force since 2009
  ROW Morocco | MAR | 117 | 1.0 | Signed in 2001 and 2006, not in force
====================================================================================================
ID s7-bits-table | section 7 | type table | script analysis/s7/investment.py
TITLE Senegal's bilateral investment treaties: 29 signed, 21 in force
UNITS dates and years | X None | Y None
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
SRC World Bank country metadata (regions) via data/clean/regions.csv | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
TAKEAWAY Senegal has 21 BITs in force out of 29 signed. 10 of the 21 in force are with countries in the World Bank's Europe and Central Asia region, 11 were signed in 1997 or earlier, and Senegal has not signed a new BIT since 2015 (United Arab Emirates, not in force).
NOTE Every bilateral investment treaty (BIT) the UNCTAD IIA Navigator lists for Senegal, saved on 8 November 2026. Morocco has 2 treaties, so the 29 BITs cover 28 partners. None has been terminated. Taiwan, China has no World Bank region. The WTO's last review counted 28 BITs signed and 16 in force in 2017 (WTO Trade Policy Review (2017), Senegal annex, para 2.28), but UNCTAD's current list dates all 21 entries into force to 2016 or earlier, so the gap reflects UNCTAD updating its records, not new treaties.
  COLUMNS Partner | ISO3 | World Bank region | Signed | In force since | Status | Years from signing to entry into force
  ROW Canada | CAN | North America | 27 November 2014 | 5 August 2016 | In force | 1.7
  ROW Turkiye | TUR | Europe & Central Asia | 15 June 2010 | 17 July 2012 | In force | 2.1
  ROW India | IND | South Asia | 3 July 2008 | 17 October 2009 | In force | 1.3
  ROW Spain | ESP | Europe & Central Asia | 22 November 2007 | 4 February 2011 | In force | 3.2
  ROW France | FRA | Europe & Central Asia | 26 July 2007 | 30 May 2010 | In force | 2.8
  ROW Mauritius | MUS | Sub-Saharan Africa | 14 March 2002 | 14 October 2009 | In force | 7.6
  ROW Italy | ITA | Europe & Central Asia | 13 October 2000 | 16 December 2008 | In force | 8.2
  ROW Malaysia | MYS | East Asia & Pacific | 10 February 1999 | 24 October 2008 | In force | 9.7
  ROW South Africa | ZAF | Sub-Saharan Africa | 19 June 1998 | 29 December 2010 | In force | 12.5
  ROW Qatar | QAT | Middle East, North Africa, Afghanistan & Pakistan | 10 June 1998 | 9 January 2009 | In force | 10.6
  ROW Taiwan, China | TWN | No World Bank region | 24 October 1997 | 17 May 1999 | In force | 1.6
  ROW Argentina | ARG | Latin America & Caribbean | 6 April 1993 | 1 February 2010 | In force | 16.8
  ROW Korea, Rep. | KOR | East Asia & Pacific | 12 July 1984 | 2 September 1985 | In force | 1.1
  ROW Tunisia | TUN | Middle East, North Africa, Afghanistan & Pakistan | 17 May 1984 | 7 May 1985 | In force | 1.0
  ROW United States | USA | North America | 6 December 1983 | 25 October 1990 | In force | 6.9
  ROW Romania | ROU | Europe & Central Asia | 19 June 1980 | 20 May 1984 | In force | 3.9
  ROW United Kingdom | GBR | Europe & Central Asia | 7 May 1980 | 9 February 1984 | In force | 3.8
  ROW Netherlands | NLD | Europe & Central Asia | 3 August 1979 | 5 May 1981 | In force | 1.8
  ROW Sweden | SWE | Europe & Central Asia | 24 February 1967 | 23 February 1968 | In force | 1.0
  ROW Germany | DEU | Europe & Central Asia | 24 January 1964 | 16 January 1966 | In force | 2.0
  ROW Switzerland | CHE | Europe & Central Asia | 16 August 1962 | 13 August 1964 | In force | 2.0
  ROW United Arab Emirates | ARE | Middle East, North Africa, Afghanistan & Pakistan | 22 October 2015 | Not in force | Signed, not in force | n/a
  ROW Portugal | PRT | Europe & Central Asia | 25 January 2011 | Not in force | Signed, not in force | n/a
  ROW Kuwait | KWT | Middle East, North Africa, Afghanistan & Pakistan | 25 July 2009 | Not in force | Signed, not in force | n/a
  ROW Morocco | MAR | Middle East, North Africa, Afghanistan & Pakistan | 15 November 2006 | Not in force | Signed, not in force | n/a
  ROW Mali | MLI | Sub-Saharan Africa | 12 April 2005 | Not in force | Signed, not in force | n/a
  ROW Morocco | MAR | Middle East, North Africa, Afghanistan & Pakistan | 18 February 2001 | Not in force | Signed, not in force | n/a
  ROW Egypt, Arab Rep. | EGY | Middle East, North Africa, Afghanistan & Pakistan | 5 March 1998 | Not in force | Signed, not in force | n/a
  ROW Syrian Arab Republic | SYR | Middle East, North Africa, Afghanistan & Pakistan | 14 November 1975 | Not in force | Signed, not in force | n/a
====================================================================================================
ID s7-bits-timeline | section 7 | type line | script analysis/s7/investment.py
TITLE Bilateral investment treaties signed and in force, 1962 to 2026
UNITS count of treaties | X Year | Y Number of BITs (cumulative)
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
TAKEAWAY Senegal signed more BITs in the 2000s than in any other decade (9 of 29) and has signed none since 2015. The last one to enter into force was with Canada in 2016.
NOTE Counts of BITs by year of signature and by year of entry into force, from the UNCTAD IIA Navigator list saved on 8 November 2026. No BIT has been terminated, so in-force counts never fall. The gap between the lines is treaties signed but never ratified (8 today). The median BIT in force took 2.8 years to go from signature to entry into force.
  SERIES Signed (cumulative) [SEN] n=65
    1962:1 1963:1 1964:2 1965:2 1966:2 1967:3 1968:3 1969:3 1970:3 1971:3 1972:3 1973:3 1974:3 1975:4 1976:4 1977:4 1978:4 1979:5 1980:7 1981:7 1982:7 1983:8 1984:10 1985:10 1986:10 1987:10 1988:10 1989:10 1990:10 1991:10 1992:10 1993:11 1994:11 1995:11 1996:11 1997:12 1998:15 1999:16 2000:17 2001:18 2002:19 2003:19 2004:19 2005:20 2006:21 2007:23 2008:24 2009:25 2010:26 2011:27 2012:27 2013:27 2014:28 2015:29 2016:29 2017:29 2018:29 2019:29 2020:29 2021:29 2022:29 2023:29 2024:29 2025:29 2026:29
  SERIES In force (cumulative, by year of entry into force) [SEN] n=65
    1962:0 1963:0 1964:1 1965:1 1966:2 1967:2 1968:3 1969:3 1970:3 1971:3 1972:3 1973:3 1974:3 1975:3 1976:3 1977:3 1978:3 1979:3 1980:3 1981:4 1982:4 1983:4 1984:6 1985:8 1986:8 1987:8 1988:8 1989:8 1990:9 1991:9 1992:9 1993:9 1994:9 1995:9 1996:9 1997:9 1998:9 1999:10 2000:10 2001:10 2002:10 2003:10 2004:10 2005:10 2006:10 2007:10 2008:12 2009:15 2010:18 2011:19 2012:20 2013:20 2014:20 2015:20 2016:21 2017:21 2018:21 2019:21 2020:21 2021:21 2022:21 2023:21 2024:21 2025:21 2026:21
====================================================================================================
ID s7-bloc-members | section 7 | type table | script analysis/s7/agreements.py
TITLE West African bloc membership and the common tariff, November 2026
UNITS membership status and percent | X None | Y None
SRC BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07
SRC African Union, AfCFTA status list (signature, ratification, deposit) | https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf | 2026-11-07
SRC AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07
PENDING ['G1.9']
TAKEAWAY 14 of these 15 countries apply the same 12.0% average tariff, including Burkina Faso, Mali and Niger, which left ECOWAS but stay in WAEMU. The exception is Cabo Verde (11.9%, 2024). Only Ghana and Nigeria, of these 15 West African countries, trade under the AfCFTA so far (pending clearance).
NOTE WAEMU members from the BCEAO's member list, ECOWAS from the WTO RTA database less the three exits, which take effect on 29 January 2025 in the BCEAO chronology. AES = Alliance of Sahel States (BCEAO chronology). Tariffs are WTO tariff profile simple averages. AfCFTA stages are from the African Union status list (22 May 2026) and the AfCFTA Secretariat's tariff-offer tracker (September 2026). Status checked on 7 November 2026, as recorded in the clean files.
  COLUMNS Country | ISO3 | WAEMU | ECOWAS | AES | MFN applied tariff, simple average (%, year) | AfCFTA stage (AU and AfCFTA Secretariat) (pending clearance)
  ROW Senegal | SEN | Member | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Benin | BEN | Member | Member | No | 12.0 (2025) | Signed, not ratified
  ROW Burkina Faso | BFA | Member | Left on 29 January 2025 | Member | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Cabo Verde | CPV | No | Member | No | 11.9 (2024) | Ratified, schedule not yet in national law
  ROW Côte d'Ivoire | CIV | Member | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Ghana | GHA | No | Member | No | 12.0 (2025) | Trading under it
  ROW Guinea | GIN | No | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Guinea-Bissau | GNB | Member | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Liberia | LBR | No | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Mali | MLI | Member | Left on 29 January 2025 | Member | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Niger | NER | Member | Left on 29 January 2025 | Member | 12.0 (2025) | Ratified, schedule not yet in national law
  ROW Nigeria | NGA | No | Member | No | 12.0 (2024) | Trading under it
  ROW Sierra Leone | SLE | No | Member | No | 12.0 (2025) | Ratified, schedule in national law, not yet trading
  ROW The Gambia | GMB | No | Member | No | 12.0 (2025) | Ratified, schedule in national law, not yet trading
  ROW Togo | TGO | Member | Member | No | 12.0 (2025) | Ratified, schedule not yet in national law
====================================================================================================
ID s7-bound-applied | section 7 | type table | script analysis/s7/tariffs.py
TITLE Bound versus applied tariffs, Senegal and peers
UNITS percent (shares of HS six-digit subheadings, or duty rates) | X None | Y None
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Côte d'Ivoire | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/CI_e.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Ghana | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/GH_e.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Mali | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/ML_e.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
TAKEAWAY Senegal is the only one of the four with every tariff line bound, at no more than 30%. The common tariff's 35% top band therefore puts 10.8% of its agricultural and 0.5% of its non-agricultural subheadings above its own WTO ceiling.
NOTE Bound duty = the ceiling a country promised in the WTO. Applied = what it charges today. Bound averages cover bound subheadings only, so they compare poorly across countries with different binding coverage. Applied rates above 15% are what the WTO calls international peaks (WTO Trade Policy Review (2017), WAEMU report, Table 3.7 notes). The 35% subheadings sit in the WTO's 25 to 50% applied range (2025), which in Senegal holds only the common tariff's top rate (see s7-cet-bands). Shares are pro rata shares of HS six-digit subheadings, and the WTO warns that bound and applied schedules use different nomenclatures. The WTO's last review counted 115 tariff lines applied above the binding (WTO Trade Policy Review (2017), Senegal annex, para 3.19).
  COLUMNS Economy | ISO3 | Subheadings with a WTO binding (%) | Bound duty, simple average (%) | Highest bound duty (%) | MFN applied duty, simple average 2025 (%) | Highest applied duty (%) | Applied subheadings above 15% (%) | What the binding means
  ROW Senegal | SEN | 100.0 | 30.0 | 30.0 | 12.0 | 35.0 | 38.6 | Every subheading has a WTO ceiling, at most 30%. The common tariff's 35% band breaks it on 10.8% of agricultural and 0.5% of non-agricultural subheadings.
  ROW Côte d'Ivoire | CIV | 33.6 | 11.2 | 64.0 | 12.0 | 35.0 | 38.6 | 66.4% of subheadings have no WTO ceiling at all.
  ROW Ghana | GHA | 14.9 | 91.9 | 99.0 | 12.0 | 35.0 | 38.6 | 85.1% of subheadings have no WTO ceiling at all.
  ROW Mali | MLI | 40.0 | 29.1 | 75.0 | 12.0 | 35.0 | 38.6 | 60.0% of subheadings have no WTO ceiling at all.
====================================================================================================
ID s7-cet-bands | section 7 | type bar | script analysis/s7/tariffs.py
TITLE Senegal's tariff by ECOWAS common external tariff band, 2025
SUBTITLE The top band (35%) is above Senegal's 30% WTO ceiling
UNITS percent | X Common external tariff band (duty rate and the goods it covers) | Y Share, % of subheadings or of import value
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07
TAKEAWAY The largest group of agricultural subheadings (43.8%) is in the 20% band. The 35% top band, which breaks Senegal's 30% WTO ceiling, covers 10.8% of agricultural subheadings and 10.3% of agricultural import value, but only 0.5% of non-agricultural subheadings.
NOTE The ECOWAS common external tariff took effect on 1 January 2015 with 5 bands (0%, 5%, 10%, 20% and 35%) (WTO Trade Policy Review (2017), WAEMU report, para 3.43, and WTO Trade Policy Review (2017), WAEMU report, para 3.40 for the start date). The WTO profile reports shares by duty range (duty-free, 0 to 5%, 5 to 10%, 15 to 25% and 25 to 50%). Senegal has exactly 5 distinct applied rates and a maximum of 35%, and the ranges between bands are empty, so each range holds one band and we label it with that band. Shares of subheadings are pro rata shares of HS six-digit subheadings (2025). Import shares use 2024 import values. Every subheading is bound at no more than 30%, so all of the 35% band is above the binding.
  SERIES Agricultural subheadings, 2025 (% of subheadings) [SEN] n=5
    0% (essential social goods):0.0 5% (raw materials and capital goods):26.6 10% (intermediate goods):18.9 20% (final consumer goods):43.8 35% (goods specifically for economic development):10.8
  SERIES Non-agricultural subheadings, 2025 (% of subheadings) [SEN] n=5
    0% (essential social goods):2.0 5% (raw materials and capital goods):40.5 10% (intermediate goods):21.4 20% (final consumer goods):35.5 35% (goods specifically for economic development):0.5
  SERIES Agricultural imports, 2024 (% of import value) [SEN] n=5
    0% (essential social goods):0.0 5% (raw materials and capital goods):37.9 10% (intermediate goods):36.0 20% (final consumer goods):15.8 35% (goods specifically for economic development):10.3
  SERIES Non-agricultural imports, 2024 (% of import value) [SEN] n=5
    0% (essential social goods):15.7 5% (raw materials and capital goods):36.7 10% (intermediate goods):29.8 20% (final consumer goods):17.5 35% (goods specifically for economic development):0.3
====================================================================================================
ID s7-integration-stages | section 7 | type table | script analysis/s7/agreements.py
TITLE How far each bloc has integrated: the integration ladder
UNITS stage reached (yes, partly, no) | X None | Y None
SRC BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC BCEAO, presentation of the West African Monetary Union (UMOA), member list | https://www.bceao.int/fr/content/presentation-de-lumoa | 2026-11-07
SRC WTO factual presentation of the WAEMU customs union | https://rtais.wto.org/rtadocs/97/FactualDocs/English/WAEMU.pdf | 2026-11-07
SRC WTO Regional Trade Agreements database, full export | https://rtais.wto.org/UI/ExportAllRTAList.aspx | 2026-11-07
SRC DESTA, Design of Trade Agreements database, v2.3 (Sept 2025), list of treaties | https://www.designoftradeagreements.org/media/filer_public/5e/11/5e11943b-8871-4e8b-bcb2-8188aa83969c/desta_list_of_treaties_02_03.csv | 2026-11-07
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, common report on WAEMU members | https://www.wto.org/english/tratop_e/tpr_e/s362-00_e.pdf | 2026-11-07
SRC BCEAO, "Histoire du franc CFA" | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07
SRC AfCFTA Secretariat, status of tariff offers (September 2026) | https://au-afcfta.org/etat-des-lieux-des-offres-tarifaires-septembre-2026/ | 2026-11-07
SRC ECOWAS, key decisions of the summit of 19 July 2026 | https://www.ecowas.int/key-decisions-of-the-69th-ecowas-summit-of-heads-of-state-and-government-held-on-19-july-2026-in-freetown-sierra-leone/ | 2026-11-07
PENDING ['G1.9']
TAKEAWAY WAEMU is Senegal's deepest bloc. Its 8 members have been a customs union since 1 January 2000 and share one currency, the CFA franc, fixed to the euro since 1 January 1999. So Senegal sets neither its own tariff nor its own exchange rate. ECOWAS, with 12 members since 29 January 2025, is a customs union with the same tariff but no common currency. The AfCFTA, in force since 30 May 2019 with 54 signatories, is only a free trade area, which Senegal has ratified but does not yet trade under (pending clearance).
NOTE The ladder runs from free trade area (no tariffs inside) to customs union (plus one external tariff), common market (plus free movement of workers and capital), economic union and monetary union (one currency). WAEMU's customs union date and member list are from the BCEAO, the euro peg from the BCEAO's history of the CFA franc. WAEMU's origin rule, the common tariff date and the single-market and single-currency points are from the WTO Trade Policy Review (2017), WAEMU report (para 3.35, para 3.40, para 2.11 to 2.12 and para 2.16), so they describe 2017. The WTO's factual presentation of the WAEMU treaty, signed in 1994, gives an older rule from the treaty's annex, value added of at least 40% of the ex-factory price, and says the Council of Ministers may change these percentages. ECOWAS membership is the WTO list less Burkina Faso, Mali and Niger, which left on 29 January 2025 (BCEAO chronology). They stay in WAEMU and still apply the common tariff. AfCFTA's in-force date and Senegal's party status are from the WTO RTA database.
  COLUMNS Bloc | Members now | Free trade inside the bloc | Common external tariff (customs union) | Common market (free movement of people and capital) | Monetary union | Stage reached | Senegal
  ROW WAEMU (UEMOA) | 8 | Yes, for goods that meet its rules of origin. Industrial goods made with inputs from outside the bloc must change their four-digit tariff heading or have regional value added of at least 30% of the ex-factory price (2017 WTO review) | Yes. Customs union since 1 January 2000. Applies the ECOWAS common tariff since 1 January 2015 | Not yet. Goods still do not move freely, with informal taxes and road checkpoints (WTO review) | Yes. One currency, the CFA franc, fixed to the euro since 1 January 1999, and one central bank, the BCEAO | Customs union plus monetary union | Member
  ROW ECOWAS (CEDEAO) | 12 | Yes in principle, limited in practice by rules of origin and paperwork (WTO review) | Yes. Common external tariff since 1 January 2015. The WTO classes ECOWAS as a customs union | Partly. Free movement of persons protocol signed 29 May 1979, in force 8 April 1980 (UNCTAD) | No. A single currency is planned. It was first targeted for 2020 (WTO review) | Customs union | Member. Senegal's president has chaired ECOWAS since 19 July 2026 (pending clearance)
  ROW AfCFTA | 54 signatories (DESTA) | Being phased in. In force since 30 May 2019 (WTO) | No, each member keeps its own external tariff | No | No | Free trade area | Party (WTO). Ratified, tariff schedule adopted but not yet in national law, so not yet trading under it (pending clearance)
====================================================================================================
ID s7-investment-provisions | section 7 | type table | script analysis/s7/investment.py
TITLE Other treaties with investment provisions: 15 listed by UNCTAD
UNITS dates and status | X None | Y None
SRC UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal | https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal | 2026-11-08
SRC UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07
TAKEAWAY Beyond its BITs, Senegal is party to 10 treaties in force with investment rules, 8 of them through ECOWAS, WAEMU or the African Union, including WAEMU's 2002 trade and investment framework agreement with the United States. If the AfCFTA Investment Protocol takes effect, its 3 BITs in force with other AfCFTA parties (Mauritius, South Africa and Tunisia) would be phased out within 5 years.
NOTE Treaties with investment provisions (TIPs) are trade or economic treaties that also contain rules on investment, as listed by the UNCTAD IIA Navigator. We count a treaty in force as coming through ECOWAS, WAEMU or the African Union when one of them, or the African Union's AfCFTA, is named in its title: 7 African regional treaties and WAEMU's 2002 trade and investment framework agreement with the United States, which Senegal is party to as a member of the bloc. The other two in force are the OIC Investment Agreement (1981) and the Cotonou Agreement (2000). The AfCFTA Investment Protocol, signed but not in force, says existing BITs between its parties are to be ended within 5 years of the Protocol entering into force (UNCTAD World Investment Report 2026, PDF p.171).
  COLUMNS Treaty | Partner | Signed | In force since | Status
  ROW ECOWAS Common Investment Code (ECOWIC) (2019) | Regional or plurilateral | 22 December 2019 | 22 December 2019 | In force
  ROW AfCFTA (2018) | Regional or plurilateral | 21 March 2018 | 30 May 2019 | In force
  ROW ECOWAS Supplementary Act on Investments (2008) | Regional or plurilateral | 19 December 2008 | 19 January 2009 | In force
  ROW United States - WAEMU TIFA (2002) | United States of America | 24 April 2002 | 24 April 2002 | In force
  ROW Cotonou Agreement (2000) | European Union | 23 June 2000 | 1 April 2003 | In force
  ROW WAEMU Treaty (1994) | Regional or plurilateral | 10 January 1994 | 1 August 1994 | In force
  ROW Revised ECOWAS Treaty (1993) | Regional or plurilateral | 24 July 1993 | 23 August 1995 | In force
  ROW AU Treaty (1991) | Regional or plurilateral | 3 June 1991 | 12 May 1994 | In force
  ROW OIC Investment Agreement (1981) | Regional or plurilateral | 5 June 1981 | February 1988 | In force
  ROW ECOWAS Protocol on Movement of Persons and Establishment (1979) | Regional or plurilateral | 29 May 1979 | 8 April 1980 | In force
  ROW ACP - EU Samoa Agreement (2023) | European Union | 15 November 2023 | Not in force | Signed, not in force
  ROW AfCFTA Protocol on Investment (2023) | Regional or plurilateral | 19 February 2023 | Not in force | Signed, not in force
  ROW ECOWAS - United States TIFA (2014) | United States of America | 5 August 2014 | Not in force | Signed, not in force
  ROW ECOWAS Energy Protocol (2003) | Regional or plurilateral | 31 January 2003 | Not in force | Signed, not in force
  ROW ECOWAS Treaty (1975) | Regional or plurilateral | 28 May 1975 | 20 June 1975 | Terminated on 23 August 1995
====================================================================================================
ID s7-market-access | section 7 | type table | script analysis/s7/tariffs.py
TITLE Duties Senegal's exports face in its top 5 markets for each product group
UNITS US$ million and percent | X None | Y None
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, country profile of Senegal | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07
TAKEAWAY Preferences do most of the work for Senegal's exporters. In its top markets the normal MFN duty would average about 6.6%, but after preferences Senegal pays about 0.1%, and 97% of the value enters duty-free. Mali, the top non-agricultural market, takes everything duty-free under regional free trade.
NOTE WTO World Tariff Profiles 2026, part B (exports to major markets, as reported by each importing market, latest year available). MFN duty = the market's normal duty on these goods, weighted by Senegal's exports. Preference margin = how much lower the best duty Senegal can use is, for example under ECOWAS, the EU's Everything But Arms scheme or other schemes for least developed countries. Duty after preferences = MFN duty minus the margin, our calculation. The last row weights the 10 market and product pairs by export value, our calculation. The WTO's own figure for the duty faced in the top 5 markets, all products, is 0.1%.
  COLUMNS Market | Products | Year | Senegal's exports to it (US$ million) | Market's MFN duty, trade-weighted (%) | Preference margin (points) | Duty after preferences (%) | Export value entering duty-free (%)
  ROW China | Agricultural | 2024 | 302 | 14.9 | 14.8 | 0.1 | 99.6
  ROW India | Agricultural | 2024 | 129 | 5.8 | 5.1 | 0.7 | 80.5
  ROW European Union | Agricultural | 2024 | 108 | 8.9 | 8.9 | 0.0 | 100.0
  ROW Viet Nam | Agricultural | 2023 | 81 | 5.0 | 0.0 | 5.0 | 0.6
  ROW Mali | Agricultural | 2023 | 77 | 26.8 | 26.8 | 0.0 | 100.0
  ROW Mali | Non-agricultural | 2023 | 1,315 | 12.4 | 12.4 | 0.0 | 100.0
  ROW China | Non-agricultural | 2024 | 786 | 0.3 | 0.3 | 0.0 | 100.0
  ROW European Union | Non-agricultural | 2024 | 648 | 3.7 | 3.7 | 0.0 | 100.0
  ROW India | Non-agricultural | 2024 | 610 | 4.5 | 4.4 | 0.1 | 97.5
  ROW Switzerland | Non-agricultural | 2024 | 556 | 0.0 | 0.0 | 0.0 | 100.0
  ROW All 10 market and product pairs | Weighted by Senegal's exports |  | 4,612 | 6.6 | 6.5 | 0.1 | 97.4
====================================================================================================
ID s7-ntm-chapters | section 7 | type bar | script analysis/s7/ntm.py
TITLE Non-tariff measures by type, Senegal and peers (latest UNCTAD inventory)
SUBTITLE Old data: Senegal's latest inventory is 2012
UNITS count of records | X Type of measure (UNCTAD chapter) | Y Number of NTM records (one per product and measure)
SRC UNCTAD TRAINS non-tariff measures via World Bank WITS, data availability page (counts by chapter) | https://wits.worldbank.org/tariff/non-tariff-measures/en/ntm-dataavailability | 2026-11-07
TAKEAWAY In 2012 the largest group of Senegal's recorded non-tariff measures was food-safety (SPS) rules, 50% of 2,575 records, against 4% for product standards (TBT) and only 21 records (0.8%) of licences, quotas or bans. The data are old, so they show the type of measure Senegal relies on, not today's count.
NOTE Counts as listed on the WITS NTM data availability page. A record is one measure applied to one HS six-digit product, so one rule that covers many products counts many times. Countries code their inventories differently, so compare the mix within a country more than the totals across countries. SPS = sanitary and phytosanitary (food safety, animal and plant health). TBT = technical barriers to trade (standards, labels, testing). Chapter E covers licences, quotas and prohibitions. Chapter P covers measures on exports. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
  SERIES Senegal (2012) [SEN] n=7
    Sanitary and phytosanitary measures (A):1286.0 Technical barriers to trade (B):103.0 Pre-shipment inspection and other formalities (C):729.0 Price control measures (D):0.0 Licences, quotas, prohibitions and other quantity control measures (E):21.0 Charges, taxes and other para-tariff measures (F):9.0 Export related measures (P):427.0
  SERIES Côte d'Ivoire (2012) [CIV] n=7
    Sanitary and phytosanitary measures (A):192.0 Technical barriers to trade (B):175.0 Pre-shipment inspection and other formalities (C):547.0 Price control measures (D):22.0 Licences, quotas, prohibitions and other quantity control measures (E):5.0 Charges, taxes and other para-tariff measures (F):2.0 Export related measures (P):105.0
  SERIES Ghana (2014) [GHA] n=7
    Sanitary and phytosanitary measures (A):4348.0 Technical barriers to trade (B):8467.0 Pre-shipment inspection and other formalities (C):162.0 Price control measures (D):0.0 Licences, quotas, prohibitions and other quantity control measures (E):41.0 Charges, taxes and other para-tariff measures (F):12.0 Export related measures (P):1490.0
====================================================================================================
ID s7-ntm-coverage | section 7 | type bar | script analysis/s7/ntm.py
TITLE How much trade non-tariff measures touch, Senegal and peers (latest UNCTAD inventory)
SUBTITLE Old data: Senegal 2012
UNITS percent | X Trade flow and measure | Y Share covered by at least one NTM, %
SRC UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Senegal | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/SEN | 2026-11-07
SRC UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Côte d'Ivoire | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/CIV | 2026-11-07
SRC UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Ghana | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/GHA | 2026-11-07
TAKEAWAY In 2012, 48% of Senegal's import value and 29% of its imported products faced at least one non-tariff measure, more than Côte d'Ivoire (22%, 2012) but less than Ghana (51%, 2014). Measures touch value more than product count because they target big import lines such as food and fuel (see s7-ntm-sectors).
NOTE Coverage ratio = share of the value of trade in products that face at least one non-tariff measure. Frequency ratio = share of products (HS six-digit lines) that face at least one. Both as published on the WITS country NTM pages, from UNCTAD TRAINS. Each country's ratios use its own inventory year, and inventories are coded with different detail across countries. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
  SERIES Senegal (2012) [SEN] n=4
    Imports: share of import value covered:48.3 Imports: share of products covered:28.77 Exports: share of export value covered:32.94 Exports: share of products covered:10.49
  SERIES Côte d'Ivoire (2012) [CIV] n=4
    Imports: share of import value covered:21.87 Imports: share of products covered:18.71 Exports: share of export value covered:38.39 Exports: share of products covered:3.38
  SERIES Ghana (2014) [GHA] n=4
    Imports: share of import value covered:51.34 Imports: share of products covered:41.27 Exports: share of export value covered:93.3 Exports: share of products covered:24.14
====================================================================================================
ID s7-ntm-sectors | section 7 | type bar | script analysis/s7/ntm.py
TITLE Where Senegal's non-tariff measures bite: imports by sector, 2012
UNITS percent | X Product sector (WITS grouping) | Y Share of sector imports covered by at least one NTM, %
SRC UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for Senegal | https://wits.worldbank.org/tariff/non-tariff-measures/en/country/SEN | 2026-11-07
TAKEAWAY Non-tariff measures cover essentially all of Senegal's imports of animal, fuel and vegetable products (at least 99.5% of value) and 91% of textiles and clothing, while chemicals (3.3%), machinery and electrical goods (2.3%) and metals (0.0%) are barely touched.
NOTE Sectors as grouped on the WITS country NTM page. Coverage ratio = share of the sector's import value in products facing at least one NTM. Frequency ratio = share of the sector's products facing at least one. These are the latest inventories WITS shows: Senegal (2012), Côte d'Ivoire (2012) and Ghana (2014). Senegal's was 14 years old when we pulled it in 2026, so it shows the kind of rules Senegal uses, not today's list. WITS has no NTM data for Mali.
  SERIES Share of import value covered (2012) [SEN] n=15
    Animal:100.0 Fuels:100.0 Vegetable:99.94 Textiles and Clothing:90.84 Transportation:64.17 Food Products:23.45 Hides and Skins:7.82 Footwear:6.52 Chemicals:3.28 Minerals:2.86 Machinery and electrical:2.28 Wood:1.7 Stone and Glass:1.19 Miscellaneous:0.64 Metals:0.01
  SERIES Share of products covered (2012) [SEN] n=15
    Animal:100.0 Fuels:100.0 Vegetable:96.98 Textiles and Clothing:98.8 Transportation:16.38 Food Products:36.67 Hides and Skins:40.82 Footwear:24.49 Chemicals:2.17 Minerals:1.52 Machinery and electrical:2.93 Wood:3.79 Stone and Glass:1.19 Miscellaneous:0.87 Metals:0.21
====================================================================================================
ID s7-restrictions | section 7 | type table | script analysis/s7/zones_restrictions.py
TITLE Trade and investment restrictions and controversies, newest first
UNITS dates and terms | X None | Y None
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07
SRC UNCTAD, World Investment Report 2019 (special economic zones) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07
SRC BCEAO, balance of payments and international investment position of Senegal, 2024 | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, chronology of key events of the BCEAO and UMOA | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC WTO, ITC and UNCTAD, tariff profile of Senegal, part B | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf | 2026-11-07
SRC USTR, Federal Register notice of 29 April 2026 (trade barriers) | https://www.govinfo.gov/content/pkg/FR-2026-04-29/pdf/2026-08347.pdf | 2026-11-07
SRC ECOWAS Commission press statement on the withdrawals | https://www.ecowas.int/wp-content/uploads/2025/01/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf | 2026-11-07
SRC ECOWAS, final communique of the summit of 19 July 2026 | https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf | 2026-11-07
PENDING ['G1.9']
TAKEAWAY A common thread is keeping raw materials at home for local processing: a groundnut export duty since January 2017 and a seed export restriction in Q4 2024, a scrap metal export ban since May 2013, and phosphate royalties that favour processed acid. The newest controversies are a 2025 investor-state case and the exit of Mali, its biggest regional market, from ECOWAS. On imports, the oldest sore points are tariffs above Senegal's WTO ceiling and a poultry ban that the US now calls unjustified (pending clearance).
NOTE Measures dated only 'in place in 2017' come from the WTO Trade Policy Review (2017), Senegal annex, the newest WTO review of Senegal, and may have changed since. Leads that rest only on news reports or on sources we may not use (a groundnut seed export ban by ministry circular, the end of the EU fishing protocol, a mining suspension near the Faleme river, and the name of the arbitration claimant) are left out until an approved source covers them. Public debt and fiscal risks are covered in the case study.
  COLUMNS Measure | Type | Since | What it does | Source
  ROW Warning on bilateral deals | Regional trade | July 2026 | ECOWAS leaders warned that members' own bilateral trade deals risk undermining the ECOWAS customs union (pending clearance) | ECOWAS summit communique
  ROW New investor-state arbitration case | Investment dispute | 2025 | UNCTAD counts Senegal among 7 least developed countries facing new investor-state cases in 2025. The investor is not named in an approved source we hold | UNCTAD World Investment Report 2026, PDF p.111
  ROW Burkina Faso, Mali and Niger leave ECOWAS | Regional trade | 29 January 2025 | Burkina Faso, Mali and Niger left ECOWAS. Mali was Senegal's top non-agricultural export market (1,315 million US$ in 2023, all duty-free) and stays in WAEMU with Senegal. ECOWAS says their goods keep ECOWAS free-trade treatment until further notice (pending clearance) | BCEAO chronology, WTO tariff profile (part B)
  ROW Groundnut seed export restriction | Export restriction | Q4 2024 | Export restrictions on groundnut seeds shifted sales toward crude groundnut oil | BCEAO balance of payments report
  ROW Phosphate royalties that reward local processing | Mining royalty | 2016 (code), 2024 (reference price) | The 2016 Mining Code charges a 5% royalty on raw phosphate rock but 1.5% on processed phosphoric acid. Since 2024 the royalty uses the higher of an index-linked reference price and the declared price | UNCTAD World Investment Report 2026, PDF p.138
  ROW Tighter petroleum code | Investment rules (oil and gas) | January 2019 | Changed to reinforce the preservation of national interests and local content | UNCTAD World Investment Report 2019, PDF p.101
  ROW Groundnut export duty | Export tax | January 2017 | CFAF 15 per kg in the shell and CFAF 40 per kg shelled, to keep raw nuts for local oil mills | WTO Trade Policy Review (2017), Senegal annex, para 3.38
  ROW Seasonal import freezes | Import restriction | In place in 2017 | Onion imports frozen from January to August and potato imports from January to June to protect local growers | WTO Trade Policy Review (2017), Senegal annex, para 3.27
  ROW Price-trigger import tax (TCI) | Import tax | In place in 2017 | Extra tax on some foods, such as milk, fruit juices, sugar, tomatoes and wheat flour, when import prices fall below a set level. The WTO said this could be problematic under its safeguard rules | WTO Trade Policy Review (2017), Senegal annex, para 3.31
  ROW State stake in mining companies | Investment rules (mining) | 2016 | The state gets a free 10% stake in every mining company and can negotiate up to 25% more | WTO Trade Policy Review (2017), Senegal annex, para 4.31
  ROW Applied tariffs above Senegal's WTO ceiling | Import tariff | 1 January 2015 (common tariff) | The common tariff's top band is above Senegal's 30% binding on 10.8% of agricultural and 0.5% of non-agricultural subheadings (2025). Senegal reserved the right to renegotiate its schedule in 2015, not started as of 2017 | WTO tariff profile, WTO Trade Policy Review (2017), Senegal annex, para 3.19
  ROW Maritime Fisheries Code | Rules on foreign fishing | 2015 | Licence for industrial fishing, a government observer on every foreign industrial vessel, and a ban on monofilament nets | WTO Trade Policy Review (2017), Senegal annex, para 4.23, 4.27
  ROW Scrap metal export ban | Export ban | May 2013 | Keeps scrap for local industry | WTO Trade Policy Review (2017), Senegal annex, para 3.39
  ROW Poultry import ban | Health (SPS) import ban | 2005 | Bans imports of live poultry, poultry meat and poultry products on health grounds. Most such health rules had not been notified to the WTO as of 2017. USTR (April 2026) calls it "an unjustified ban on U.S. exports of uncooked poultry" (pending clearance) | WTO Trade Policy Review (2017), Senegal annex, para 3.59
====================================================================================================
ID s7-sez-regime | section 7 | type table | script analysis/s7/zones_restrictions.py
TITLE Senegal's special economic zones and investment incentives, from export zones to the 2025 code
UNITS dates and terms | X None | Y None
SRC UNCTAD, World Investment Report 2019 (special economic zones) | https://unctad.org/system/files/official-document/wir2019_en.pdf | 2026-11-07
SRC WTO Trade Policy Review WT/TPR/S/362, 14 Sep 2017, Annex 7: Senegal | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | 2026-11-07
SRC UNCTAD, World Investment Report 2026 | https://unctad.org/system/files/official-document/wir2026_en.pdf | 2026-11-07
SRC BCEAO, balance of payments and international investment position of Senegal, 2024: FDI debt inflows by sector (PDF p.44 and p.45) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC Senegal, Loi 2017-06 on special economic zones (Journal officiel via FAOLEX) | https://faolex.fao.org/docs/pdf/sen165640.pdf | 2026-11-07
SRC Senegal, Loi 2017-07 on SEZ incentives (Journal officiel via FAOLEX) | https://faolex.fao.org/docs/pdf/sen165641.pdf | 2026-11-07
SRC AfCFTA Council of Ministers, regulation on goods from special economic zones | https://au-afcfta.org/wp-content/uploads/2025/04/EN-FINAL-MINISTERIAL-REGULATION-ON-SEZ-FEB-23.pdf | 2026-11-07
PENDING ['G1.9']
TAKEAWAY Senegal has offered export zones since the 1970s and replaced its one-zone 2007 scheme with a broader zone law in January 2017 (a 15% corporate tax and duty-free inputs for up to 25 years). No approved source counts the firms in the zones or measures their FDI. In 2024, hydrocarbons, mining, construction and energy, none of them on the zone law's target list, took 58.4% of FDI debt inflows (intercompany loans) and industry 13.1%, so the zones cannot have taken most of these loans.
NOTE Most terms are from the WTO Trade Policy Review (2017), Senegal annex, so they describe the rules in 2017. That review gives the zones' terms but no count of zone firms, jobs, exports or investment. Of the numbers of firms, jobs or exports and the CFAF amounts in its Senegal annex, only two concern a zone, and both are minimum requirements for firms (CFAF 100 million and 150 direct jobs). Its table of tax exemptions (Table 3.3, 2009 to 2013) has no line for the zones. No approved source we hold measures FDI in the zones, in 2017 or since. The only sector split of FDI into Senegal, charted in section 6, is the BCEAO's 2024 FDI debt inflows, the intercompany loans from foreign parent companies and other group firms to their Senegalese affiliates. The BCEAO splits all 1,694.6 billion CFA francs of these loans across eight sectors, but not equity, the rest of FDI. We count hydrocarbons, mining, construction and energy (58.4% together) as off the zone law's target list. Telecoms (20.9%) and industry (13.1%) are not in that group, because the list names information technology and manufacturing. Nor are fishing (5.6%) and services (2.0%), because the list names agribusiness and medical services, which may cover part of them. According to the zone law itself (Law 2017-06), services in general are a target as well, and the law names agribusiness without defining it, so it does not settle whether fishing counts (pending clearance). The law's own target list, the domestic-sales tax, the export-threshold rule and the AfCFTA rule come from official texts, which are pending the professor's clearance of official sources.
  COLUMNS When | Regime or rule | What it offers or requires | Source | Status
  ROW 1970s | Export processing zones | Senegal was among the early African countries with export zones | UNCTAD World Investment Report 2019, PDF p.164 | Historical
  ROW 1995 | Free export enterprise (EFE) status | Tax breaks for exporters, including a 15% corporate tax rate against 30% normally. Firms had to export 80% of their output | WTO Trade Policy Review (2017), Senegal annex, para 2.30 and footnote 20, para 2.25, para 3.4 | Expired in December 2016
  ROW 2007 | Special Integrated Economic Zone (ZESI) | One zone near the new Blaise Diagne airport, linked to Dakar by a toll highway. Weak governance and being limited to one zone held it back | WTO Trade Policy Review (2017), Senegal annex, para 2.33 | Replaced in 2017
  ROW 2009 to 2013 | Tax exemptions under all incentive regimes | CFAF 64.0 billion in 2013 (4.8% of fiscal revenue), down from 122.1 billion at the 2012 peak. The Mining Code took 41.0 billion of the 2013 total, close to two thirds. The table has no line for the zones or the free export enterprises | WTO Trade Policy Review (2017), Senegal annex, para 3.44 and Table 3.3 | Figures end in 2013
  ROW January 2017 | Special economic zone law (Law 2017-06) | Allows several zones and widens the target sectors to agribusiness, information technology, tourism, medical services and manufacturing | WTO Trade Policy Review (2017), Senegal annex, para 2.34 | In force (as of the WTO review)
  ROW January 2017 | Domestic sales and export rule (Loi 2017-07) | Zone firms also pay a 3% tax on turnover they sell inside Senegal, and can have their approval withdrawn if they miss the export threshold (pending clearance) | Journal officiel via FAOLEX | In force
  ROW January 2017 | Incentives for approved zone firms | Up to 25 years of tax and customs breaks: duty-free imports of goods, raw materials and equipment, a 15% corporate tax rate, and exemption from some other taxes such as the business tax and property taxes | WTO Trade Policy Review (2017), Senegal annex, para 2.34 | In force (as of the WTO review)
  ROW May 2017 | Diass zone created | Firms must invest at least CFAF 100 million, create at least 150 direct jobs in their first year and earn at least 60% of turnover from exports | WTO Trade Policy Review (2017), Senegal annex, para 2.35 | In force (as of the WTO review)
  ROW February 2023 | AfCFTA rule on zone goods | Goods made in special economic zones get AfCFTA preferences only if they meet AfCFTA rules of origin (pending clearance) | AfCFTA Council of Ministers | Adopted
  ROW 2025 | New Investment Code | Keeps standard incentives and adds a Strategic Investment Regime (favouring projects outside Dakar, in strategic sectors, or that export or replace imports) and a Socially Responsible Investment regime | UNCTAD World Investment Report 2026, PDF p.191 | New
====================================================================================================
ID s7-tariff-peers | section 7 | type bar | script analysis/s7/tariffs.py
TITLE Average MFN applied tariff, Senegal and peers, 2025
SUBTITLE Simple averages are identical because all four apply the ECOWAS common external tariff
UNITS percent | X Tariff measure | Y MFN applied tariff, % (average over tariff subheadings)
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07
SRC World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 95, "global_n": 132, "regional": 10, "regional_n": 36, "year": 2025, "index": "MFN applied simple average tariff, all products (1 = lowest)"}
TAKEAWAY Senegal, Côte d'Ivoire, Ghana and Mali all charge the same 12.0% average MFN tariff because they apply one common ECOWAS tariff. Only the trade-weighted averages differ (Senegal 9.2%, Côte d'Ivoire 8.3%, Ghana 10.0% and Mali 10.4%), because each country imports a different mix of goods.
NOTE MFN applied duties from the WTO World Tariff Profiles 2026. Simple average = unweighted mean over HS six-digit subheadings, 2025. Trade-weighted average = HS six-digit averages weighted by import values: 2025 tariffs weighted by 2024 imports for Senegal and Côte d'Ivoire, and by 2023 imports for Ghana and Mali. The WTO's country profiles date it by the tariff year and give the import year on a separate line. Agricultural products follow the WTO Agreement on Agriculture definition. Sub-Saharan Africa = median of the World Bank's Sub-Saharan economies with a value (36 for simple averages, 30 for the trade-weighted average), our calculation, because the WTO publishes no regional figure. Rank: 1 = lowest simple average. Economies with the same average share the best rank of their group. N = 132 economies with an applied average in the World Tariff Profiles 2026, the European Union counted once as the WTO does.
OTHER {"peer_switcher": false}
  SERIES Senegal [SEN] n=4
    Simple average, all products:12.0 Simple average, agricultural products:15.7 Simple average, non-agricultural products:11.5 Trade-weighted average, all products:9.2
  SERIES Côte d'Ivoire [CIV] n=4
    Simple average, all products:12.0 Simple average, agricultural products:15.7 Simple average, non-agricultural products:11.5 Trade-weighted average, all products:8.3
  SERIES Ghana [GHA] n=4
    Simple average, all products:12.0 Simple average, agricultural products:15.7 Simple average, non-agricultural products:11.5 Trade-weighted average, all products:10.0
  SERIES Mali [MLI] n=4
    Simple average, all products:12.0 Simple average, agricultural products:15.7 Simple average, non-agricultural products:11.5 Trade-weighted average, all products:10.4
  SERIES Sub-Saharan Africa, median (our calculation) [SSF] n=4
    Simple average, all products:12.0 Simple average, agricultural products:15.7 Simple average, non-agricultural products:11.5 Trade-weighted average, all products:10.2
====================================================================================================
ID s7-tariff-ranks | section 7 | type table | script analysis/s7/tariffs.py
TITLE Senegal's tariff ranks, worldwide and in Sub-Saharan Africa
UNITS percent and rank (1 = best as stated in each row) | X None | Y None
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary tariff tables (all WTO members) | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip | 2026-11-07
SRC WTO, ITC and UNCTAD, World Tariff Profiles 2026, summary trade tables | https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip | 2026-11-07
SRC World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 95, "global_n": 132, "regional": 10, "regional_n": 36, "year": 2025, "index": "MFN applied simple average tariff, all products (1 = lowest)"}
TAKEAWAY Senegal's 12.0% average tariff ranks 95 of 132 worldwide and 10 of 36 in Sub-Saharan Africa (1 = lowest), a rank it shares with 14 other economies that apply the same rate. It is above the global median of 7.7% and equal to the Sub-Saharan median. Weighted by what it imports, its tariff is 9.2%, below the regional median of 10.2% (11 of 30 in the region).
NOTE Ranks over every economy in the WTO World Tariff Profiles 2026 with a value. For the simple average that is 132 economies, with the latest year 120 in 2025 and 12 in 2024. The European Union is one WTO member, so it counts once and its member states are not listed. 14 of the 132 have no WTO bound schedule in the file. Sub-Saharan Africa = the World Bank's Sub-Saharan economies with a value (36 of 48). Values are published to one decimal. Economies with the same value share the best rank of their group, and the group's size is shown. Every ECOWAS member on the common tariff has the same simple averages, so ties are large. Medians are our calculation.
  COLUMNS Measure | Year | Senegal | Global rank (of N) | Sub-Saharan Africa rank (of N) | Economies with Senegal's exact value | Rank 1 means | Median, all economies | Median, Sub-Saharan Africa
  ROW MFN applied tariff, simple average, all products | 2025 | 12.0% | 95 of 132 | 10 of 36 | 15 worldwide, 14 in the region | 1 = lowest average tariff | 7.7% | 12.0%
  ROW MFN applied tariff, simple average, agricultural products | 2025 | 15.7% | 84 of 132 | 12 of 36 | 14 worldwide, 13 in the region | 1 = lowest average tariff | 12.3% | 15.7%
  ROW MFN applied tariff, simple average, non-agricultural products | 2025 | 11.5% | 97 of 132 | 11 of 36 | 13 worldwide, 13 in the region | 1 = lowest average tariff | 7.0% | 11.5%
  ROW MFN applied tariff, trade-weighted average, all products | 2025 tariffs weighted by 2024 imports | 9.2% | 77 of 111 | 11 of 30 | 1 worldwide, 1 in the region | 1 = lowest average tariff | 6.6% | 10.2%
  ROW Share of subheadings with an applied duty above 15% (international peaks) | 2025 | 38.6% | 106 of 132 | 13 of 36 | 14 worldwide, 14 in the region | 1 = fewest peaks | 10.8% | 38.6%
  ROW Share of subheadings with a WTO binding | WTO schedule (no year) | 100.0% | 1 of 138 | 1 of 41 | 68 worldwide, 11 in the region | 1 = most subheadings bound | 99.9% | 38.9%
====================================================================================================
ID s9-current-account | section 9 | type line | script analysis/s9/external_fiscal.py
TITLE The current account swing: Senegal, 2010-2025, three sources and the World Bank's forecast to 2028
SUBTITLE Percent of GDP. IMF WEO (main), BCEAO and World Bank MPO (dotted), IMF trade balance (dashed), peers via the switcher
UNITS percent of GDP | X Year | Y Balance, percent of GDP
SRC IMF DataMapper, World Economic Outlook (October 2026), BCA_NGDPD: current account balance, % of GDP, all economies | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), BT_GDP: trade balance, % of GDP | https://www.imf.org/external/datamapper/api/v1/BT_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), BX_GDP: exports of goods and services, % of GDP | https://www.imf.org/external/datamapper/api/v1/BX_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), TTT: terms of trade, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/TTT/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), BFD_GDP: net FDI, % of GDP | https://www.imf.org/external/datamapper/api/v1/BFD_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (current account, % of GDP) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 95, "global_n": 193, "regional": 15, "regional_n": 47, "year": 2025, "index": "Current account balance, % of GDP, IMF WEO (1 = largest surplus)"}
TAKEAWAY The external side moved first and fastest: the current account deficit went from 19.8% of GDP in 2023, when the platforms were being built with imported equipment and foreign money, to 11.5% in 2024 and 1.2% in 2025 on the IMF's numbers (the World Bank puts the 2025 deficit at 5.5%). Senegal's rank moved from 184 of 193 worldwide and 46 of 47 in Sub-Saharan Africa to 95 of 193 worldwide and 15 of 47 in Sub-Saharan Africa (1 = largest surplus). This is the Norway pattern from class: borrow while you build, then export.
NOTE Current account balance in percent of GDP. The main line is the IMF World Economic Outlook (October 2026). Two other approved sources disagree for the oil years: BCEAO's balance of payments report gives -11.3% for 2024 and the World Bank's April 2026 outlook -12.5% for 2024 and -5.5% for 2025, against the IMF's -11.5% and -1.2%. The gap for 2025 is large, so the size of the 2025 swing is uncertain even if its direction is not. The dashed line is the IMF Africa REO trade balance in goods and services. Exports of goods and services were 22.8% of GDP in 2023 and 32.4% in 2025, and the terms of trade index (2010 = 100) went from 93 in 2022 to 121 in 2025. Net FDI fell from 15.4% of GDP in 2023 to 3.3% in 2025 on the IMF series as the platforms moved from building to producing (chart s6-inflows-gdp shows the WDI-basis FDI series, where 2025 is preliminary). Senegal's 2025 current account ranks 95 of 193 worldwide and 15 of 47 in Sub-Saharan Africa (1 = largest surplus), from 184 of 193 worldwide and 46 of 47 in Sub-Saharan Africa in 2023. Other pages on this site divide by World Bank WDI GDP. This chart is an exception, with each source's own ratio on its own GDP: WDI's current account series for Senegal stops in 2023 (chart s3-current-account), the IMF and World Bank series here come only as shares of GDP, and BCEAO's amounts in CFA francs stop in 2024, so no approved file gives a 2025 amount to divide by WDI GDP.
OTHER {"peer_switcher": true, "events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}], "preliminary_x": [2025, 2026, 2027, 2028]}
  SERIES Current account (IMF WEO) [SEN] n=16
    2010:-3.5 2011:-6.5 2012:-8.8 2013:-8.3 2014:-7.0 2015:-5.7 2016:-4.2 2017:-7.3 2018:-8.8 2019:-7.9 2020:-11.9 2021:-12.1 2022:-19.9 2023:-19.8 2024:-11.5 2025:-1.2
  SERIES Trade balance, goods and services (IMF Africa REO) [SEN] n=16
    2010:-11.9165 2011:-14.0972 2012:-16.345 2013:-15.8132 2014:-14.2654 2015:-12.1282 2016:-10.3232 2017:-12.8693 2018:-13.9147 2019:-12.3074 2020:-12.3097 2021:-10.8937 2022:-17.3692 2023:-17.3329 2024:-12.2156 2025:-1.1381
    dash: "dash"
  SERIES Current account (BCEAO balance of payments) [SEN] n=6
    2019:-8.1 2020:-10.9 2021:-12.1 2022:-19.9 2023:-19.8 2024:-11.3
    dash: "dot"
  SERIES Current account (World Bank MPO April 2026, with forecast) [SEN] n=6
    2023:-19.8 2024:-12.5 2025:-5.5 2026:-6.2 2027:-5.1 2028:-5.1
    dash: "dot"
    forecast: true
  SERIES Côte d'Ivoire current account (IMF WEO) [CIV] n=16
    2010:1.4 2011:7.5 2012:-0.9 2013:-1.0 2014:1.0 2015:-0.4 2016:-0.9 2017:-2.0 2018:-3.9 2019:-2.2 2020:-3.1 2021:-3.9 2022:-7.6 2023:-8.0 2024:-4.5 2025:-0.6
  SERIES Ghana current account (IMF WEO) [GHA] n=16
    2010:-6.1 2011:-6.6 2012:-8.8 2013:-9.1 2014:-6.8 2015:-5.7 2016:-5.1 2017:-3.3 2018:-3.0 2019:-2.2 2020:-2.5 2021:-2.8 2022:-2.3 2023:-0.8 2024:1.8 2025:8.1
  SERIES Mali current account (IMF WEO) [MLI] n=16
    2010:-9.2 2011:-4.2 2012:-1.8 2013:-2.4 2014:-4.0 2015:-4.5 2016:-6.1 2017:-6.1 2018:-4.1 2019:-6.3 2020:-1.8 2021:-6.4 2022:-6.5 2023:-6.5 2024:-4.3 2025:0.1
====================================================================================================
ID s9-debt | section 9 | type line | script analysis/s9/external_fiscal.py
TITLE Oil arrived into a debt crisis: general government gross debt, 2010-2025, with the World Bank's line to 2028
SUBTITLE Percent of GDP, IMF WEO for Senegal and peers, World Bank MPO April 2026 for Senegal (dotted)
UNITS percent of GDP | X Year | Y Gross government debt, percent of GDP
SRC IMF DataMapper, World Economic Outlook (October 2026), GGXWDG_NGDP: general government gross debt, % of GDP, all economies | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC IMF Press Release 25/282 (26 Aug 2025): central government debt revised after an outside audit firm's reconciliation | https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 182, "global_n": 191, "regional": 45, "regional_n": 46, "year": 2025, "index": "General government gross debt, % of GDP, IMF WEO (1 = lowest)"}
TAKEAWAY Oil arrived into a debt crisis. Government debt was 128% of GDP in 2025 on the IMF's series, up from 80% in 2019, and ranks 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest). After the Court of Auditors' report of February 2025, a reconciliation by an outside audit firm led the authorities to revise the end-2023 central government figure from 74.4% to 111.0% of GDP (IMF press release, August 2025), so the first oil money met a government that had already borrowed against it.
NOTE General government gross debt in percent of GDP from the IMF World Economic Outlook (October 2026) for Senegal, Côte d'Ivoire, Ghana and Mali and the IMF's Sub-Saharan Africa aggregate. The dotted line is the World Bank's April 2026 Macro Poverty Outlook debt series for Senegal (2023 actual, 2024 actual, 2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast). The sources cover different perimeters: the IMF WEO gives 120.6% for 2023, 136.1% for 2024 and 127.7% for 2025, the World Bank 111.0%, 122.7% and 118.9%, and the IMF's August 2025 statement puts central government debt at 111.0% at end-2023 (revised from 74.4% after a reconciliation by an outside audit firm, which followed the Court of Auditors' report of February 2025) and 118.8% at end-2024 (quote: 'revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023'). Whichever perimeter is used, the ratio rose by about 48 points of GDP between 2019 and 2025 on the IMF series. Senegal's 2025 ratio ranks 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest debt), against 180 of 191 worldwide and 43 of 46 in Sub-Saharan Africa in 2023. Other pages on this site divide by World Bank WDI GDP. This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved files give these debt series only as shares of GDP, not as amounts in a currency.
OTHER {"peer_switcher": true, "events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}], "preliminary_x": [2025, 2026, 2027, 2028]}
  SERIES Senegal (IMF WEO, general government) [SEN] n=16
    2010:34.6 2011:32.9 2012:34.5 2013:36.9 2014:42.4 2015:44.5 2016:47.5 2017:61.1 2018:61.5 2019:79.5 2020:90.5 2021:98.9 2022:106.9 2023:120.6 2024:136.1 2025:127.7
  SERIES Senegal (World Bank MPO April 2026, with forecast) [SEN] n=6
    2023:111.0 2024:122.7 2025:118.9 2026:118.7 2027:119.3 2028:118.2
    dash: "dot"
    forecast: true
  SERIES Côte d'Ivoire [CIV] n=16
    2010:45.6 2011:50.0 2012:24.7 2013:24.6 2014:26.7 2015:29.2 2016:31.1 2017:32.6 2018:35.3 2019:37.2 2020:46.3 2021:50.2 2022:56.0 2023:56.7 2024:59.5 2025:57.1
  SERIES Ghana [GHA] n=16
    2010:32.9 2011:31.2 2012:35.5 2013:42.9 2014:50.1 2015:53.9 2016:55.9 2017:57.0 2018:62.0 2019:62.9 2020:79.1 2021:86.9 2022:92.7 2023:79.1 2024:70.1 2025:48.8
  SERIES Mali [MLI] n=16
    2010:21.8 2011:20.1 2012:21.3 2013:22.2 2014:22.6 2015:25.8 2016:30.1 2017:30.1 2018:31.4 2019:34.3 2020:39.8 2021:43.2 2022:42.9 2023:44.2 2024:44.0 2025:40.3
  SERIES Sub-Saharan Africa (IMF aggregate) [SSF] n=16
    2010:22.7 2011:24.5 2012:24.3 2013:26.0 2014:28.8 2015:32.9 2016:37.5 2017:39.7 2018:42.1 2019:44.4 2020:51.4 2021:51.4 2022:51.9 2023:56.6 2024:57.4 2025:56.8
====================================================================================================
ID s9-export-mix | section 9 | type stacked_bar | script analysis/s9/oil_arrival.py
TITLE Oil arrives in the export mix: Senegal's goods exports by product, 2019-2025
SUBTITLE BACI to 2024, Senegal's own Comtrade report for 2025, billion current US dollars
UNITS billion current US dollars | X Year (2025 = Senegal's own report, not yet in BACI) | Y Goods exports, billion current US dollars
SRC CEPII BACI HS02 V202601 (2002-2024), Senegal as exporter, values FOB in current US dollars | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC UN Comtrade public preview, Senegal's own report for 2025: exports by HS chapter | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal's own report for 2025: exports of HS 2709, 2710 and 2711 | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal's own report for 2024: exports by HS chapter, used for the overlap note | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07
SRC UN Comtrade public preview, Senegal's own report for 2024: exports of HS 2709, 2710 and 2711 | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2024&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true | 2026-11-07
TAKEAWAY Crude oil and gas were 0.4% of Senegal's exports in 2023 and 13.6% in 2024 on BACI, and 28.5% in 2025 on Senegal's own report, when total exports reached 10.0 billion US dollars. Non-oil exports, meaning total exports minus HS 2709, 2710 and 2711, did not shrink: on Senegal's report they were 4.2 billion in 2023, 4.3 billion in 2024 and 5.7 billion in 2025.
NOTE Stacked bars are Senegal's goods exports by product group in billion current US dollars. 2019 to 2024 come from CEPII BACI (HS 2002, partner-reconciled, FOB). The 2025 bar is Senegal's own customs report to UN Comtrade (HS 2022, FOB, keyless public preview), which BACI will only reconcile in 2027, so it is labeled as Senegal's own report. The two sources differ for the same year: for 2024, BACI gives total exports of 6.83 billion and crude of 0.92 billion, while Senegal's report gives 6.31 and 0.76 billion (chart s3-structure-2025-comtrade compares them chapter by chapter). Crude oil and gas in the takeaway means HS 2709 plus HS 2711. Crude alone was 13.5% of exports in 2024 on BACI and 26.4% in 2025 on Senegal's report, the shares in s3-fuel-export-share. From 2019 to 2024 the HS 2711 line is not natural gas: HS 271113 ('Petroleum gases and other gaseous hydrocarbons: liquefied, butanes' in BACI's product list) was at least 98.7% of it every year. Gold and precious metals is all of HS chapter 71. Fish is HS chapter 03 only. Refined petroleum products come from the Dakar refinery, which still imports crude (see s9-monthly-tonnes). Non-oil exports in the takeaway are total exports minus HS 2709, 2710 and 2711 on Senegal's own report.
  SERIES Crude oil (HS 2709) [SEN] n=7
    2019:0.0336 2020:0.007 2021:0.0175 2022:0.0267 2023:0.0175 2024:0.9186 2025 (Senegal's report):2.6306
  SERIES Petroleum gas (HS 2711) [SEN] n=7
    2019:0.0057 2020:0.0063 2021:0.0125 2022:0.0131 2023:0.0069 2024:0.0112 2025 (Senegal's report):0.2086
  SERIES Refined petroleum products (HS 2710) [SEN] n=7
    2019:0.8517 2020:0.6971 2021:0.7444 2022:1.2117 2023:1.0854 2024:1.1757 2025 (Senegal's report):1.4604
  SERIES Other fuels (rest of HS 27) [SEN] n=7
    2019:0.0109 2020:0.0074 2021:0.0079 2022:0.0081 2023:0.0099 2024:0.0135 2025 (Senegal's report):0.0122
  SERIES Fish (HS 03) [SEN] n=7
    2019:0.5569 2020:0.4738 2021:0.504 2022:0.4926 2023:0.514 2024:0.422 2025 (Senegal's report):0.5349
  SERIES Gold and precious metals (HS 71) [SEN] n=7
    2019:0.7962 2020:0.8005 2021:1.0659 2022:1.352 2023:1.0726 2024:0.826 2025 (Senegal's report):1.6849
  SERIES Everything else [SEN] n=7
    2019:2.6264 2020:2.4545 2021:3.2796 2022:3.897 2023:3.2789 2024:3.4606 2025 (Senegal's report):3.4424
====================================================================================================
ID s9-fiscal-balance | section 9 | type line | script analysis/s9/external_fiscal.py
TITLE No windfall in the budget yet: revenue and the overall balance, Senegal, 2010-2025, World Bank line to 2028
SUBTITLE Percent of GDP, IMF Africa REO and WEO, World Bank MPO April 2026 (dotted)
UNITS percent of GDP | X Year | Y Percent of GDP
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), GGRXG_GDP: government revenue excluding grants, % of GDP | https://www.imf.org/external/datamapper/api/v1/GGRXG_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, World Economic Outlook (October 2026), GGXCNL_NGDP: general government net lending or borrowing, % of GDP | https://www.imf.org/external/datamapper/api/v1/GGXCNL_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC IMF Country Report 19/28, Selected Issues (Jan 2019), Table 3 and paragraph 35: projected hydrocarbon revenue, the 25-year average and the 2030 peak | https://www.imf.org/-/media/files/publications/cr/2019/cr1928-senegal-si.pdf | 2026-11-07
SRC IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023002.pdf | 2026-11-07
SRC IMF Press Release 26/216 (22 June 2026): overall fiscal deficit 2024 and 2025 | https://www.imf.org/en/news/articles/2026/06/22/pr26216-senegal-imf-staff-concludes-visit | 2026-11-07
TAKEAWAY Revenue has barely moved: 19.7% of GDP in 2023 and 20.3% in 2025. The IMF's 2019 plan expected the oil take to start small (0.5% of GDP in 2022 and 0.9% in 2023), to average about 1.5% of GDP a year over 25 years and to reach around 3% at the 2030 peak. Part of it is parked by law. So the spending effect that drives Dutch disease was planned to be moderate and to build toward 2030, not to be absent. The deficit fell from 13.7% of GDP in 2024 to 6.4% in 2025 through consolidation, not oil.
NOTE Government revenue excluding grants (IMF Africa Regional Economic Outlook) and the general government overall balance (IMF World Economic Outlook), percent of GDP, Senegal. The dotted line is the World Bank's April 2026 fiscal balance (2023 actual, 2024 actual, 2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast). Revenue was 19.7% of GDP in 2023, 19.9% in 2024 and 20.3% in 2025, so no oil windfall is visible yet. The IMF's January 2019 plan projected hydrocarbon revenue of 0.5% of GDP in 2022 and 0.9% in 2023, the first production years it then expected, and 1.6% of GDP a year on average over 2024 to 2040 (Country Report 19/28, Table 3). The same report expects oil and gas revenue to reach around 3% of GDP at peak production in 2030 and to average about 1.5% of GDP a year over a 25-year period (paragraph 35, quote: 'Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period'). The 2022 hydrocarbon revenue law sends at least 10% of oil and gas revenue to an intergenerational fund each year (IMF Country Report 23/250 (July 2023), Annex IV (printed p.50), quote: 'at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year'). Actual oil and gas revenue for 2024 and 2025 is not yet in a published approved source. The overall deficit was 13.7% of GDP in 2024 and 6.4% in 2025 on the WEO, matching the IMF staff figures of 13.4% and 6.4% (quote: 'from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025'). Other pages on this site divide by World Bank WDI GDP. This chart is an exception: each ratio is the IMF's or the World Bank's own, on its own GDP, because the approved IMF and World Bank files give these revenue and balance series only as shares of GDP, not as amounts in a currency.
OTHER {"events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}], "preliminary_x": [2025, 2026, 2027, 2028]}
  SERIES Revenue excluding grants (IMF Africa REO) [SEN] n=16
    2010:15.732 2011:16.5403 2012:16.5024 2013:15.7471 2014:16.6104 2015:17.0756 2016:18.5254 2017:17.3253 2018:16.8924 2019:18.7017 2020:17.6728 2021:19.0984 2022:19.1203 2023:19.7168 2024:19.8763 2025:20.3146
  SERIES Overall fiscal balance (IMF WEO) [SEN] n=16
    2010:-3.9 2011:-4.9 2012:-4.2 2013:-4.3 2014:-3.9 2015:-3.7 2016:-3.3 2017:-3.0 2018:-3.7 2019:-13.9 2020:-9.6 2021:-13.7 2022:-16.1 2023:-14.8 2024:-13.7 2025:-6.4
  SERIES Overall fiscal balance (World Bank MPO April 2026, with forecast) [SEN] n=6
    2023:-14.8 2024:-13.4 2025:-8.1 2026:-6.7 2027:-4.9 2028:-4.0
    dash: "dot"
    forecast: true
====================================================================================================
ID s9-growth-split | section 9 | type line | script analysis/s9/growth_sectors.py
TITLE Growth with and without oil: Senegal's real GDP growth, 2010-2025, and the World Bank's outlook to 2028
SUBTITLE IMF headline and non-oil real GDP growth, percent a year, with the World Bank's April 2026 forecast
UNITS percent a year | X Year | Y Real GDP growth, percent a year
SRC IMF DataMapper, World Economic Outlook (October 2026), NGDP_RPCH: real GDP growth, all economies | https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), NGDPXO_RPCH: real non-oil GDP growth, African economies | https://www.imf.org/external/datamapper/api/v1/NGDPXO_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07
SRC IMF Press Release 26/282 (1 Sep 2026): 2025 growth, non-hydrocarbon growth, Q1 2026 rebound | https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 21, "global_n": 194, "regional": 8, "regional_n": 47, "year": 2025, "index": "Real GDP growth, IMF WEO (1 = fastest)"}
TAKEAWAY Headline growth of 6.7% in 2025 ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa on the IMF file (section 2 gives 20 of 186 and 7 of 46 on World Bank WDI data), but it is an oil number: growth outside hydrocarbons slowed to 3.0% in 2024 and 2.2% in 2025, from an average of 6.2% in 2015-2019. That slowdown overlaps with the debt crisis, so it is a warning sign to watch, not proof of Dutch disease.
NOTE Real GDP growth (IMF World Economic Outlook, October 2026) and real non-oil GDP growth (IMF Africa Regional Economic Outlook, October 2026) for Senegal, percent a year. The dotted World Bank line is the April 2026 Macro Poverty Outlook (2025 estimate, 2026 forecast, 2027 forecast, 2028 forecast), used because the IMF publishes no Senegal projections past 2025. Headline growth was 6.5% in 2024 and 6.7% in 2025, non-oil growth 3.0% and 2.2%, so oil added roughly 3.5 and 4.5 points. Sources differ on 2024: the IMF gives 6.5%, BCEAO 6.1% and the World Bank's Macro Poverty Outlook 6.1%. Non-oil growth averaged 6.2% over 2015-2019. Senegal's 2025 headline growth ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa (1 = fastest), and its non-oil growth ranks 34 of 43 among Sub-Saharan economies in the IMF Africa file (no global non-oil series exists). Section 2 ranks the same 2025 growth at 20 of 186 worldwide and 7 of 46 in Sub-Saharan Africa on World Bank WDI data, so the two pages give different ranks for the same growth rate, because the IMF file has a 2025 value for 194 economies and the WDI file for 186. The non-oil slowdown coincides with the hidden-debt crisis, arrears and fiscal tightening, so it cannot be attributed to Dutch disease. The IMF's September 2026 statement adds: 'In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year'. The World Bank expects growth of 2.2% in 2026 'as hydrocarbon production, already at capacity, eases from its 2025 peak'.
OTHER {"events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}], "preliminary_x": [2025, 2026, 2027, 2028]}
  SERIES Real GDP growth (IMF) [SEN] n=16
    2010:3.4 2011:1.3 2012:4.0 2013:2.4 2014:6.2 2015:6.4 2016:6.4 2017:7.4 2018:6.2 2019:4.6 2020:1.3 2021:6.5 2022:3.9 2023:4.3 2024:6.5 2025:6.7
  SERIES Non-oil real GDP growth (IMF) [SEN] n=16
    2010:3.3909 2011:1.3341 2012:4.003 2013:2.4124 2014:6.2241 2015:6.367 2016:6.3205 2017:7.4175 2018:6.1813 2019:4.649 2020:1.3476 2021:6.4014 2022:3.8867 2023:4.2966 2024:3.0145 2025:2.2274
  SERIES World Bank growth forecast (April 2026) [SEN] n=4
    2025:6.7 2026:2.2 2027:2.6 2028:3.0
    dash: "dot"
    forecast: true
====================================================================================================
ID s9-inflation-gap | section 9 | type bar | script analysis/s9/peg.py
TITLE The Dutch disease price channel: inflation gap with the euro area, 2010-2025
SUBTITLE Consumer price inflation minus euro area inflation, percentage points, three CFA franc countries
UNITS percentage points | X Year | Y Inflation gap with the euro area, percentage points
SRC World Bank WDI, FP.CPI.TOTL.ZG (inflation, consumer prices, annual %) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC IMF DataMapper, World Economic Outlook (October 2026), PCPIPCH: inflation, average consumer prices, all economies, used for the ranks | https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": 46, "global_n": 194, "regional": 11, "regional_n": 47, "year": 2025, "index": "Inflation, average consumer prices, IMF WEO (1 = lowest)"}
TAKEAWAY The price channel has not opened. Senegal's inflation ran 1.5 points below the euro area's in 2024 and 1.0 points below in 2025, which ranks it 46 of 194 worldwide and 11 of 47 in Sub-Saharan Africa on 2025 inflation (1 = lowest). Oil money has not yet shown up as faster domestic price rises.
NOTE Bars and lines are the consumer price inflation rate of each CFA franc country minus the euro area's, in percentage points, from World Bank WDI (FP.CPI.TOTL.ZG). With the nominal rate fixed to the euro, a positive gap is the only way the real exchange rate against the euro area can rise, so this is the Dutch disease price channel. Senegal's gap was 0.0 points in 2023, -1.5 in 2024 and -1.0 in 2025 (Senegal 1.5% against the euro area's 2.5%). Senegal's 2025 inflation of 1.4% in the IMF World Economic Outlook ranks 46 of 194 worldwide and 11 of 47 in Sub-Saharan Africa (1 = lowest inflation), after 16 of 194 worldwide and 2 of 47 in Sub-Saharan Africa in 2024. Food weighs heavily in Senegal's CPI, so single-year swings can come from harvests and import prices rather than oil money, and the 2022-2023 spike was imported inflation shared with the euro area.
OTHER {"events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]}
  SERIES Senegal minus euro area [SEN] n=16
    2010:-0.2968 2011:0.1138 2012:-1.1791 2013:-0.5097 2014:-1.2884 2015:0.2398 2016:0.6885 2017:-0.0615 2018:-1.2426 2019:0.3145 2020:2.3241 2021:-0.3466 2022:1.1499 2023:-0.007 2024:-1.452 2025:-1.0071
  SERIES Côte d'Ivoire minus euro area [CIV] n=16
    2010:-0.2991 2011:1.623 2012:-1.2929 2013:1.3612 2014:0.2506 2015:1.3561 2016:0.5744 2017:-0.6938 2018:-1.3023 2019:-0.6548 2020:2.1935 2021:1.6323 2022:-3.3133 2023:-1.5767 2024:1.194 2025:-2.341
    dash: "dot"
  SERIES Mali minus euro area [MLI] n=16
    2010:-0.4166 2011:-0.3338 2012:2.7258 2013:-1.8267 2014:0.6857 2015:1.5553 2016:-1.9485 2017:0.3802 2018:-1.4041 2019:-3.1039 2020:0.219 2021:1.3987 2022:1.0746 2023:-3.8876 2024:0.9499 2025:0.8122
    dash: "dot"
====================================================================================================
ID s9-monthly-ramp | section 9 | type stacked_bar | script analysis/s9/monthly.py
TITLE The ramp-up month by month: Senegal's oil and gas exports, Jan 2023 to Sep 2026 (ANSD)
SUBTITLE Crude oil, LNG and other petroleum products, billion CFA francs, FOB
UNITS billion CFA francs | X Month | Y Exports, billion CFA francs
SRC ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09
SRC ANSD, BMSCE September 2026 (the latest bulletin, which also prints the year-earlier months) | https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf | 2026-11-09
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (first oil and first GTA well dates) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
TAKEAWAY Crude exports were near zero until September 2024, three months after BCEAO's first-oil date, then became lumpy cargo-sized months of 36 to 303 billion FCFA in 2025. Crude and LNG together were 28.3% of 2025 exports, and 34.5% in January to September 2026.
NOTE Monthly exports of crude oil, liquefied natural gas and other petroleum products from ANSD's monthly foreign trade bulletins (BMSCE), January 2023 to September 2026, in billion CFA francs, FOB, most recently posted value for each month. Crude is not printed as a separate line before June 2023, so those months are blank. ANSD prints small crude values before first oil (10.7 billion over Jun 2023 to Dec 2023 and 8.4 billion over Jan to May 2024) that it does not explain. BCEAO dates first oil to 11 June 2024, yet crude exports stayed small in June, July and August 2024 (2.2, 0.2 and 0.5 billion). The first month in which crude passed 10% of exports was September 2024 (117.5 billion, 333 thousand tonnes), consistent with a ramp-up and the first cargoes. The July 2024 spike is other petroleum products (163.5 billion), not crude: its unit value, 549 FCFA per kg, matches refined products in June and August (556 and 553), not crude in Sep 2024 (353). LNG has its own line from January 2025 and is first positive in May 2025. Before May 2025 the other products line includes nothing for LNG. Total exports for December 2025 exist in two posted versions. The chart uses the one ANSD posted in June 2026, the most recent, and the oil lines agree in both. ANSD gives tonnes, not barrels. Values are in CFA francs and are not mixed with the US dollar charts.
OTHER {"events": [{"id": "first_oil", "x": "2024-06", "date": "2024-06-11", "label": "Sangomar first oil", "description": "BCEAO dates Sangomar's first oil to 11 June 2024 (quote: 'First Oil de Sangomar (11 juin)').", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 and Box 3 p.8"]}, {"id": "first_gas", "x": "2024-12", "date": "2024-12-31", "label": "GTA first well opened", "description": "BCEAO dates the opening of the first GTA well to 31 December 2024.", "priority": "core", "sources": ["BCEAO, Balance des paiements et positi
  SERIES Crude oil [SEN] n=45
    2023-01:None 2023-02:None 2023-03:None 2023-04:None 2023-05:None 2023-06:0.348 2023-07:0.199 2023-08:2.525 2023-09:1.904 2023-10:3.195 2023-11:1.678 2023-12:0.852 2024-01:7.661 2024-02:0.129 2024-03:0.211 2024-04:0.191 2024-05:0.19 2024-06:2.23 2024-07:0.199 2024-08:0.528 2024-09:117.459 2024-10:99.319 2024-11:170.54 2024-12:65.899 2025-01:36.253 2025-02:303.079 2025-03:141.051 2025-04:158.876 2025-05:73.242 2025-06:150.771 2025-07:76.311 2025-08:112.239 2025-09:108.813 2025-10:215.567 2025-11:45.535 2025-12:106.259 2026-01:135.039 2026-02:142.271 2026-03:227.521 2026-04:138.48 2026-05:208.84 2026-06:87.746 2026-07:273.423 2026-08:206.718 2026-09:123.282
  SERIES Liquefied natural gas [SEN] n=45
    2023-01:None 2023-02:None 2023-03:None 2023-04:None 2023-05:None 2023-06:None 2023-07:None 2023-08:None 2023-09:None 2023-10:None 2023-11:None 2023-12:None 2024-01:None 2024-02:None 2024-03:None 2024-04:None 2024-05:None 2024-06:None 2024-07:None 2024-08:None 2024-09:None 2024-10:None 2024-11:None 2024-12:None 2025-01:0.0 2025-02:0.0 2025-03:0.0 2025-04:0.0 2025-05:9.004 2025-06:9.044 2025-07:20.735 2025-08:5.445 2025-09:21.873 2025-10:13.701 2025-11:15.17 2025-12:20.896 2026-01:14.631 2026-02:17.756 2026-03:30.664 2026-04:21.061 2026-05:15.125 2026-06:45.154 2026-07:29.334 2026-08:28.351 2026-09:17.296
  SERIES Other petroleum products [SEN] n=45
    2023-01:68.383 2023-02:44.644 2023-03:71.48 2023-04:54.839 2023-05:44.001 2023-06:56.683 2023-07:79.943 2023-08:55.782 2023-09:40.96 2023-10:56.185 2023-11:35.625 2023-12:67.914 2024-01:65.434 2024-02:55.889 2024-03:54.846 2024-04:35.13 2024-05:43.085 2024-06:64.624 2024-07:163.522 2024-08:53.859 2024-09:68.541 2024-10:60.597 2024-11:47.573 2024-12:78.842 2025-01:101.08 2025-02:39.061 2025-03:44.962 2025-04:69.682 2025-05:93.102 2025-06:71.889 2025-07:67.812 2025-08:59.155 2025-09:73.429 2025-10:136.405 2025-11:34.54 2025-12:69.529 2026-01:50.919 2026-02:40.749 2026-03:48.569 2026-04:48.475 2026-05:50.935 2026-06:57.15 2026-07:73.031 2026-08:95.294 2026-09:92.556
====================================================================================================
ID s9-monthly-tonnes | section 9 | type line | script analysis/s9/monthly.py
TITLE Volumes, not just values: crude and LNG exports and crude imports by month, Jan 2023 to Sep 2026 (ANSD)
SUBTITLE Thousand tonnes, net weight
UNITS thousand tonnes | X Month | Y Thousand tonnes
SRC ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09
SRC ANSD, BMSCE September 2026 (the latest bulletin, which also prints the year-earlier months) | https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf | 2026-11-09
SRC World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07
TAKEAWAY Senegal shipped 5.1 million tonnes of crude in 2025, its first full year, and 4.3 million in the first nine months of 2026, 13% more than in the same months of 2025. The refinery still imported about 1.4 million tonnes of crude in 2025.
NOTE Monthly net weight in thousand tonnes from ANSD's BMSCE bulletins: crude oil exports, LNG exports and crude oil imports for the Dakar refinery. Crude exports in 2025 totalled 5.12 million tonnes (1,528 billion FCFA). January to September 2026 shipped 4.29 million tonnes against 3.79 million in January to September 2025 (+13.1%), and the value rose +33.0% because the average value per kg also rose +17.5%. The World Bank's April 2026 outlook says hydrocarbon production is 'already at capacity, eases from its 2025 peak'. Tonnes in 2026 are still running above 2025, so the plateau is not yet visible in shipments, though cargo timing moves monthly tonnes a lot. Senegal kept importing crude for its refinery: 1.32, 1.18 and 1.42 million tonnes in 2023, 2024 and 2025. ANSD gives no barrels, and no approved source in the project gives a barrels-per-tonne factor, so BCEAO's barrel figures are not converted here.
OTHER {"events": [{"id": "first_oil", "x": "2024-06", "date": "2024-06-11", "label": "Sangomar first oil", "description": "BCEAO dates Sangomar's first oil to 11 June 2024 (quote: 'First Oil de Sangomar (11 juin)').", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 and Box 3 p.8"]}, {"id": "first_gas", "x": "2024-12", "date": "2024-12-31", "label": "GTA first well opened", "description": "BCEAO dates the opening of the first GTA well to 31 December 2024.", "priority": "core", "sources": ["BCEAO, Balance des paiements et positi
  SERIES Crude oil exports [SEN] n=45
    2023-01:None 2023-02:None 2023-03:None 2023-04:None 2023-05:None 2023-06:0.617 2023-07:0.452 2023-08:10.668 2023-09:8.509 2023-10:11.682 2023-11:9.288 2023-12:1.514 2024-01:16.059 2024-02:0.278 2024-03:0.451 2024-04:0.528 2024-05:0.433 2024-06:4.662 2024-07:0.416 2024-08:1.139 2024-09:333.141 2024-10:312.898 2024-11:553.085 2024-12:204.852 2025-01:109.193 2025-02:906.851 2025-03:431.313 2025-04:504.56 2025-05:257.436 2025-06:544.45 2025-07:264.241 2025-08:387.792 2025-09:384.127 2025-10:770.286 2025-11:169.629 2025-12:390.009 2026-01:533.009 2026-02:542.969 2026-03:735.312 2026-04:287.56 2026-05:435.452 2026-06:204.421 2026-07:692.081 2026-08:549.953 2026-09:306.783
  SERIES LNG exports [SEN] n=45
    2023-01:None 2023-02:None 2023-03:None 2023-04:None 2023-05:None 2023-06:None 2023-07:None 2023-08:None 2023-09:None 2023-10:None 2023-11:None 2023-12:None 2024-01:None 2024-02:None 2024-03:None 2024-04:None 2024-05:None 2024-06:None 2024-07:None 2024-08:None 2024-09:None 2024-10:None 2024-11:None 2024-12:None 2025-01:0.0 2025-02:0.0 2025-03:0.0 2025-04:0.0 2025-05:35.721 2025-06:42.624 2025-07:107.302 2025-08:36.083 2025-09:106.788 2025-10:71.964 2025-11:79.792 2025-12:113.072 2026-01:81.283 2026-02:101.454 2026-03:172.518 2026-04:115.734 2026-05:70.456 2026-06:173.617 2026-07:112.741 2026-08:72.479 2026-09:60.605
  SERIES Crude oil imports (refinery) [SEN] n=45
    2023-01:133.527 2023-02:133.081 2023-03:128.09 2023-04:0.0 2023-05:133.798 2023-06:133.88 2023-07:0.0 2023-08:133.156 2023-09:127.728 2023-10:133.333 2023-11:0.0 2023-12:261.593 2024-01:127.973 2024-02:0.0 2024-03:127.954 2024-04:0.0 2024-05:128.118 2024-06:128.421 2024-07:0.0 2024-08:267.436 2024-09:53.894 2024-10:207.662 2024-11:133.871 2024-12:0.0 2025-01:128.089 2025-02:127.685 2025-03:127.985 2025-04:128.068 2025-05:128.01 2025-06:0.0 2025-07:262.734 2025-08:128.246 2025-09:127.952 2025-10:128.326 2025-11:133.772 2025-12:0.0 2026-01:134.624 2026-02:269.801 2026-03:135.075 2026-04:0.0 2026-05:131.043 2026-06:0.002 2026-07:219.068 2026-08:0.0 2026-09:127.255
    dash: "dot"
====================================================================================================
ID s9-oil-destinations | section 9 | type bar | script analysis/s9/oil_arrival.py
TITLE Where the first crude went, 2024: crude oil and fish exports by destination (BACI)
SUBTITLE Million current US dollars, Senegal as exporter. Crude goes to Asia and Europe, fish splits between Europe and the neighbours
UNITS million current US dollars | X Destination | Y Exports, million current US dollars
SRC CEPII BACI HS02 V202601 (2002-2024), Senegal as exporter, values FOB in current US dollars | https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (crude export shares by volume, printed p.13, PDF page 30, quote checked by script against the saved file) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
TAKEAWAY Senegal's first crude went far: 63.5% to China, 27.6% to Europe and 0.7% to Sub-Saharan Africa in 2024, by value on BACI. On BACI by value, after China the largest buyers were Netherlands (9.4%) and Spain (8.3%). BCEAO counts volume and gives a different order: China 65.0%, Italy 16.2%, Netherlands 9.0% and Spain 8.3%. Fish, the largest non-oil export, splits between Europe (40.2%) and Sub-Saharan Africa (38.5%), and its single largest buyer is next door, Côte d'Ivoire (23.9%). A homogeneous good shipped by tanker goes where the price is, so distance matters less for crude than for the goods in our gravity section.
NOTE Both panels are CEPII BACI 2024 exports from Senegal in million current US dollars, FOB, partner-reconciled. Crude oil is HS 2709, fish is HS chapter 03. Partners below 0.5% of crude are grouped in All others. BACI's crude total for 2024 is 919 million US dollars across 13 partners. By value, 63.5% went to China, 27.6% to Europe (Netherlands, Spain, Germany, Italy, Gibraltar and United Kingdom) and 8.2% to the United States. BCEAO's balance of payments report counts volume, not value, and gives a different order for 2024 crude: China 65.0%, Italy 16.2%, Netherlands 9.0% and Spain 8.3% (quote: 'les exportations de pétrole brut sont majoritairement destinées à la Chine, qui absorbe 65,0% du volume exporté, suivie de l'Italie (16,2%), des Pays-Bas (9,0%) et de l'Espagne (8,3%)'). Italy, second by volume in BCEAO's report, is 3.5% of crude by value in BACI, so the two sources do not agree on the partner detail and both are shown. Fish went mostly to Sub-Saharan Africa (38.5% of 422 million) and Europe (40.2%). No partner detail exists yet for 2025 crude in the approved files (the keyless Comtrade preview gives totals only, and BACI 2025 arrives in 2027).
  SERIES Crude oil (HS 2709), 2024 [SEN] n=9
    China:583.2352 Netherlands:86.5242 Spain:76.4075 United States:75.1467 Germany:51.6017 Italy:32.3808 Gibraltar:6.1607 Mali:5.2949 All others:1.8597
  SERIES Fish (HS 03), 2024 [SEN] n=7
    Côte d'Ivoire:100.855 Spain:68.1592 France:30.3649 Italy:28.4859 Guinea:25.6982 China:21.4507 All others:146.9828
====================================================================================================
ID s9-rer-under-peg | section 9 | type line | script analysis/s9/peg.py
TITLE The peg twist: Senegal's effective and bilateral real exchange rates, 2010-2025
SUBTITLE IMF real and nominal effective rates, our bilateral real rate against the euro area, and a France-only check, 2010 = 100
UNITS index, 2010 = 100 | X Year | Y Index, 2010 = 100 (up = Senegal more expensive)
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), EREER: real effective exchange rate, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/EREER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), ENEER: nominal effective exchange rate, 2010 = 100 | https://www.imf.org/external/datamapper/api/v1/ENEER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank WDI, FP.CPI.TOTL.ZG (inflation, consumer prices, annual %, Senegal and the euro area) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC World Bank WDI, FP.CPI.TOTL (consumer price index, 2010 = 100, Senegal and France) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC World Bank API country metadata (regions used for the Sub-Saharan Africa ranks) | https://api.worldbank.org/v2/country?format=json&per_page=400 | 2026-11-07
RANK {"global": null, "global_n": 0, "regional": 25, "regional_n": 42, "year": 2025, "index": "Real effective exchange rate change 2022-2025, IMF Africa REO (1 = smallest real appreciation, Sub-Saharan Africa only)"}
TAKEAWAY A real appreciation did happen: the IMF real effective rate rose 8.2% from 2022 to 2025. But the nominal effective rate rose more (13.3%), and against the euro area, where the peg shuts the nominal channel, Senegal got slightly cheaper (-2.4%). The appreciation came through the euro and partner currencies, not through Senegalese prices.
NOTE Every line is an index number with 2010 = 100, and a rise means Senegal became more expensive relative to its trading partners (a real appreciation). The IMF real and nominal effective exchange rates come from the IMF's Africa Regional Economic Outlook database (annual, trade-weighted, weights not published in the file). Our bilateral real rate against the euro area is the ratio of Senegal's consumer price level to the euro area's, both built by cumulating World Bank WDI inflation rates from 2010, because the CFA franc has been fixed at 655.957 per euro since 1999 so the nominal term drops out. Between 2022 and 2025 the real effective rate rose 8.2% and the nominal effective rate 13.3%, while the bilateral real rate against the euro area moved -2.4%. Since 2023, the last year before oil, the real effective rate is +5.7% and the bilateral rate -2.4%. Senegal's 2022-2025 real appreciation ranks 25 of 42 among Sub-Saharan economies in the IMF Africa file (1 = smallest real appreciation). No global rank is possible because the IMF publishes this series for Africa only and WDI has no REER for Senegal. The euro area is Senegal's main supplier but not its only partner, so the bilateral line misses the naira, the cedi, the dollar and the yuan. As a check, the dotted line is the same bilateral rate against France alone, from WDI's published CPI indexes: 106.5 in 2025, +0.3% since 2022, so about flat against France and above its 2010 level. France's inflation ran below the euro area average in 2022 and 2023, which is why the two bilateral lines differ.
OTHER {"events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]}
  SERIES Real effective exchange rate (IMF) [SEN] n=16
    2010:100.0 2011:100.7929 2012:95.8333 2013:97.0978 2014:95.842 2015:88.0438 2016:90.058 2017:90.3967 2018:92.2388 2019:90.5766 2020:93.7147 2021:93.8903 2022:93.4143 2023:95.6235 2024:98.3296 2025:101.0905
  SERIES Nominal effective exchange rate (IMF) [SEN] n=16
    2010:100.0 2011:102.1024 2012:99.4673 2013:103.1715 2014:105.4035 2015:99.2037 2016:102.6169 2017:104.5823 2018:109.4024 2019:108.2406 2020:111.7459 2021:113.2072 2022:111.0105 2023:118.0463 2024:121.2239 2025:125.7763
    dash: "dot"
  SERIES Bilateral real rate vs euro area (ours, from WDI CPIs) [SEN] n=16
    2010:100.0 2011:100.1102 2012:98.9596 2013:98.4612 2014:97.1952 2015:97.4286 2016:98.0983 2017:98.0388 2018:96.8409 2019:97.1411 2020:99.3938 2021:99.0578 2022:100.1072 2023:100.1007 2024:98.6793 2025:97.7095
  SERIES Bilateral real rate vs France (check, WDI CPI indexes) [SEN] n=16
    2010:100.0 2011:101.2684 2012:100.7351 2013:100.5828 2014:98.9837 2015:99.0775 2016:99.7232 2017:100.0084 2018:98.6423 2019:99.2797 2020:101.3206 2021:101.8583 2022:106.1891 2023:107.2618 2024:106.0073 2025:106.5483
    dash: "dot"
====================================================================================================
ID s9-sector-shares | section 9 | type line | script analysis/s9/growth_sectors.py
TITLE Is anything moving out of farms and factories? Value added shares of GDP, Senegal, 2010-2025
SUBTITLE World Bank WDI, percent of GDP
UNITS percent of GDP | X Year | Y Value added, percent of GDP
SRC World Bank WDI, NV.IND.MANF.ZS (Manufacturing, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.IND.MANF.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC World Bank WDI, NV.AGR.TOTL.ZS (Agriculture, forestry and fishing, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.AGR.TOTL.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC World Bank WDI, NV.SRV.TOTL.ZS (Services, value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.SRV.TOTL.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07
TAKEAWAY Manufacturing's share of GDP was already sliding before oil, from 17.0% in 2015 to 14.5% in 2023, and reached 13.2% in 2025. The trend predates oil, and services did not boom (51.4% in 2015, 49.6% in 2023 and 46.3% in 2025), so the data show no resource movement into non-traded sectors yet.
NOTE Value added of manufacturing, of agriculture, forestry and fishing, and of services as a share of GDP, World Bank WDI, Senegal, 2010-2025. The resource movement effect of Dutch disease would pull labour and capital out of farming, fishing and factories and into oil and non-traded services. Manufacturing fell from 17.0% of GDP in 2015 to 14.5% in 2023, before oil, and to 13.2% in 2025. Services went from 51.4% to 49.6% and 46.3%, agriculture from 14.3% to 17.4% and 17.1%. The shares do not sum to 100 because industry outside manufacturing (construction, mining, utilities and now oil and gas) and net taxes are left out. The 2025 values are the newest WDI release and may be revised. Offshore platforms employ few people, so this channel was expected to be weak in Senegal.
OTHER {"events": [{"id": "first_oil", "x": 2024, "date": "2024-06-11", "label": "First oil (June 2024)", "description": "Sangomar first oil on 11 June 2024 (BCEAO).", "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024"]}]}
  SERIES Manufacturing [SEN] n=16
    2010:15.5729 2011:17.2457 2012:16.9951 2013:17.38 2014:16.9974 2015:17.0431 2016:16.4127 2017:15.8291 2018:15.5256 2019:14.8921 2020:14.6422 2021:15.0896 2022:15.5609 2023:14.5435 2024:14.2223 2025:13.2025
  SERIES Agriculture, forestry and fishing [SEN] n=16
    2010:15.9453 2011:12.9471 2012:14.0977 2013:13.7249 2014:13.3688 2015:14.2826 2016:14.414 2017:15.0045 2018:14.9875 2019:14.8963 2020:16.1488 2021:15.5513 2022:16.3333 2023:17.4113 2024:15.5698 2025:17.0839
  SERIES Services [SEN] n=16
    2010:52.4271 2011:53.7637 2012:53.736 2013:52.6932 2014:53.6085 2015:51.4369 2016:51.9681 2017:52.1227 2018:52.1728 2019:50.9548 2020:50.5248 2021:50.5239 2022:49.7964 2023:49.5867 2024:49.0753 2025:46.331
====================================================================================================
ID s9-timeline | section 9 | type table | script analysis/s9/timeline.py
TITLE From discovery to first oil and a debt crisis: the dated events behind the case study
SUBTITLE Each event with its approved source and the quote that supports it
UNITS dates | X None | Y None
SRC IMF Country Report 19/28, Selected Issues (Jan 2019): discoveries, the 2019 production plan and Table 1 (owners and shares in 2019) | https://www.imf.org/-/media/files/publications/cr/2019/cr1928-senegal-si.pdf | 2026-11-07
SRC IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023002.pdf | 2026-11-07
SRC IMF Press Release 24/226 (June 2024): program approval date | https://www.imf.org/en/news/articles/2024/06/18/pr24226-senegal-imf-staff-concludes-mission-2nd-reviews-eff-ecf-rsf | 2026-11-07
SRC IMF Press Release 25/282 (Aug 2025): audit and debt revision | https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: first oil and first GTA well, local content law and the Sangomar partners (Box 3) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025) | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | 2026-11-07
SRC BCEAO, Histoire du franc CFA: the 1999 euro peg at 655.957 FCFA per euro | https://www.bceao.int/fr/content/histoire-du-franc-cfa | 2026-11-07
SRC IMF Country Report 23/435 (Dec 2023): production delay | https://www.imf.org/-/media/files/publications/cr/2023/english/1senea2023003.pdf | 2026-11-07
SRC IMF Press Release 26/282 (1 Sep 2026): staff-level agreement | https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement | 2026-11-07
SRC World Bank Macro Poverty Outlook, Senegal, April 2026 (two-page country note) | https://documents.worldbank.org/curated/en/099816508072670334/pdf/Bulk-912454e4-43cb-4187-b79d-bce49842500a.pdf | 2026-11-07
SRC ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09
TAKEAWAY Ten years passed between the 2014 discovery and first oil on 11 June 2024, and the money arrived into a hidden-debt crisis that surfaced in 2025. The policy response to the Dutch disease risk was written before production: a local content law in 2019 and a revenue law with a stabilization fund and an intergenerational fund in 2022.
NOTE 19 dated events. Every row rests on a quote from a saved file of an approved source (IMF country reports and press releases, BCEAO reports and web pages, the World Bank's Macro Poverty Outlook, ANSD bulletins), checked by script before it was written here. Dates about the oil and gas start-up come from BCEAO's 2024 balance of payments report only. The owners and their shares are the IMF's table of January 2019, years before first oil, and BCEAO's 2024 report names the Sangomar partners. Not stated because no approved source gives them: the owners' shares at first oil and the first LNG cargo date. The ANSD row is a data observation, the month the LNG export line first turns positive.
  COLUMNS When | What happened | Source | Quote checked in the source file
  ROW 12 January 1994 | CFA franc devalued by 50% against the French franc | BCEAO chronology of the BCEAO and WAEMU (Oct 2025 edition) | Le franc CFA est dévalué de 50% par rapport au fran
  ROW 1 January 1999 | CFA franc pegged to the euro at 655.957 FCFA per euro | BCEAO, Histoire du franc CFA (web page) | Arrimage du FCFA à l'euro 1er janvier 1999 655,957 FCFA = 1 euro
  ROW 2014 | Oil found in the SNE field off Dakar, the field now called Sangomar | IMF Country Report 19/28, Selected Issues (Jan 2019) | In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field
  ROW 2016 | Gas found in the Grand Tortue Ahmeyim (GTA) field, an area shared with Mauritania | IMF Country Report 19/28, Selected Issues (Jan 2019) | large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016. The GTA area is shared between Senegal and Mauritania
  ROW 2019 | Local content law for the hydrocarbon sector (Loi n°2019-04) | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8) | Depuis l'adoption de la Loi n°2019-04 sur le contenu local dans le secteur des hydrocarbures
  ROW January 2019 | IMF expected production to start in 2022 | IMF Country Report 19/28, Selected Issues (Jan 2019) | production is expected to start in 2022
  ROW January 2019 | IMF lists Cairn Energy as Sangomar's operator with 40%, next to Woodside (35%), FAR (15%) and Petrosen (10%) | IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1 | Sangomar Block Cairn Energy PLC (40%) ● Woodside (35%)● FAR (15%)● Petrosen (10%)
  ROW January 2019 | IMF lists Kosmos as operator of the block that holds GTA with 30%, next to BP (60%) and Petrosen (10%) | IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1 | Saint Louis off-shore profond Block (Greater Tortue deposit) Kosmos (30%) ● BP (60%)● Petrosen (10%)
  ROW 2022 | Hydrocarbon revenue law: a fiscal rule excluding resource revenue, a stabilization fund and an intergenerational fund | IMF Country Report 23/250 (July 2023), Annex IV (printed p.50) | In 2022, the law on the management of hydrocarbons created a new fiscal framework
  ROW 26 June 2023 | IMF Executive Board approves the EFF/ECF and RSF arrangements | IMF Press Release 24/226 (June 2024) | The EFF/ECF and RSF arrangements were approved by the IMF Executive Board on June 26, 2023
  ROW December 2023 | IMF expects oil production to be delayed (to the second half of 2024) | IMF Country Report 23/435 (Dec 2023) | Oil production is expected to be delayed in the Sangomar field
  ROW 2024 | BCEAO names Woodside, MODEC and Subsea7 as the partners at Sangomar, with more than 775 billion FCFA of local spending | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8) | A Sangomar, les partenaires Woodside, MODEC et Subsea7 totalisent plus de 775 milliards de francs CFA
  ROW 11 June 2024 | Sangomar first oil | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (printed p.6 and Box 3) | First Oil de Sangomar (11 juin)
  ROW 31 December 2024 | First GTA well opened | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (Box 3) | Grand Tortue Ahmeyim (GTA, 31 décembre)
  ROW 12 February 2025 | Court of Auditors report on 2019-2023 public finances published | IMF Press Release 25/282 (Aug 2025) | Court of Auditors' report published on February 12, 2025
  ROW May 2025 | First LNG export recorded in ANSD's monthly trade bulletin | ANSD, BMSCE monthly bulletins (data, not a cargo date) | LNG line first positive: 9.0 billion FCFA, 36 thousand tonnes
  ROW August 2025 | Central government debt revised from 74.4% to 111.0% of GDP at end-2023 | IMF Press Release 25/282 (Aug 2025) | revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023
  ROW April 2026 | World Bank: hydrocarbon production is already at capacity and eases from its 2025 peak | World Bank Macro Poverty Outlook, Senegal, April 2026 | as hydrocarbon production, already at capacity, eases from its 2025 peak
  ROW 1 September 2026 | IMF staff-level agreement on a new 36-month ECF (about 2.2 billion US dollars), subject to Board approval | IMF Press Release 26/282 (1 Sep 2026) | Financial envelope: about US$2.2 billion
====================================================================================================
ID s9-waemu-inflation | section 9 | type bar | script analysis/s9/peg.py
TITLE Inflation across the CFA franc zone: WAEMU countries, 2023-2025 averages and September 2026
SUBTITLE BCEAO monthly statistical bulletin, consumer prices, percent
UNITS percent | X Period | Y Consumer price inflation, percent
SRC BCEAO, Bulletin mensuel des statistiques, September 2026, Tableau 2.3.2.1 (inflation by WAEMU member) | https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf | 2026-11-07
TAKEAWAY Inside the CFA franc zone the picture is mixed. Senegal's 2025 inflation of 1.4% was above the WAEMU average of 0.0% and ranked 7 of 8 (1 = lowest), while in September 2026 it was 1.0% against 1.9% and ranked 2 of 8. One year above the zone average at a very low level is a point to watch, not yet a trend.
NOTE Consumer price inflation in the eight WAEMU countries, which all use the CFA franc, from BCEAO's monthly statistical bulletin of September 2026: annual averages for 2023, 2024 and 2025 and the year-on-year rate for September 2026. Within a monetary union the nominal rate between members is fixed, so a country whose prices rise faster than its neighbours' loses competitiveness against them, and a spending effect from oil money would show up here first. In 2025 Senegal's inflation (1.4%) was above the WAEMU average of 0.0% and ranked 7 of 8 WAEMU countries (1 = lowest). In September 2026 (1.0%) it was below the average of 1.9% and ranked 2 of 8. Several WAEMU countries had falling prices in 2025, which pulls the zone average down. The bulletin's table gives only these periods, so this is a spot check, not a monthly series.
  SERIES Benin [BEN] n=4
    2023 average:2.7 2024 average:1.2 2025 average:1.1 September 2026 (year on year):1.9
  SERIES Burkina Faso [BFA] n=4
    2023 average:0.7 2024 average:4.2 2025 average:-0.5 September 2026 (year on year):3.6
  SERIES Côte d'Ivoire [CIV] n=4
    2023 average:4.4 2024 average:3.5 2025 average:0.1 September 2026 (year on year):1.6
  SERIES Guinea-Bissau [GNB] n=4
    2023 average:7.2 2024 average:3.7 2025 average:0.9 September 2026 (year on year):-0.7
  SERIES Mali [MLI] n=4
    2023 average:2.1 2024 average:3.2 2025 average:2.3 September 2026 (year on year):3.4
  SERIES Niger [NER] n=4
    2023 average:3.7 2024 average:9.1 2025 average:-4.7 September 2026 (year on year):1.3
  SERIES Senegal [SEN] n=4
    2023 average:5.9 2024 average:0.8 2025 average:1.4 September 2026 (year on year):1.0
  SERIES Togo [TGO] n=4
    2023 average:5.3 2024 average:2.9 2025 average:0.4 September 2026 (year on year):2.4
  SERIES WAEMU (8 countries) [WAEMU] n=4
    2023 average:3.7 2024 average:3.5 2025 average:0.0 September 2026 (year on year):1.9
====================================================================================================
ID s9-what-to-watch | section 9 | type table | script analysis/s9/watch.py
TITLE What to watch: the indicators that would show Dutch disease, and where they stand
SUBTITLE Latest readings from the section 9 charts, with the bad sign to look for
UNITS mixed, stated in each row | X None | Y None
SRC IMF DataMapper, World Economic Outlook (October 2026), PCPIPCH: inflation, all economies | https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), EREER: real effective exchange rate | https://www.imf.org/external/datamapper/api/v1/EREER/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), NGDPXO_RPCH: real non-oil GDP growth | https://www.imf.org/external/datamapper/api/v1/NGDPXO_RPCH/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, World Economic Outlook (October 2026), GGXWDG_NGDP: general government gross debt | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, World Economic Outlook (October 2026), BCA_NGDPD: current account balance | https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC IMF DataMapper, AFR Regional Economic Outlook (October 2026), GGRXG_GDP: revenue excluding grants | https://www.imf.org/external/datamapper/api/v1/GGRXG_GDP/SEN/CIV/GHA/MLI/MRT/NGA | 2026-11-07
SRC World Bank WDI, FP.CPI.TOTL.ZG (inflation) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/FP.CPI.TOTL.ZG?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC World Bank WDI, NV.IND.MANF.ZS (manufacturing value added, % of GDP) | https://api.worldbank.org/v2/country/SEN;CIV;GHA;MLI;MRT;NGA;SSF;EMU;FRA;WLD/indicator/NV.IND.MANF.ZS?format=json&date=2000:2025&per_page=2000 | 2026-11-07
SRC UN Comtrade public preview, Senegal's own report for 2025: exports by chapter | https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=2025&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true | 2026-11-07
SRC ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), monthly bulletins January 2023 to September 2026 (listing page) | https://www.ansd.sn/node/13514 | 2026-11-09
SRC World Bank Macro Poverty Outlook, April 2026, Sub-Saharan Africa volume, Senegal table (actuals 2023-2024, estimate 2025, forecasts 2026-2028) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf | 2026-11-07
SRC BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Tableau 1 (primary income and nominal GDP) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | 2026-11-07
SRC BCEAO, Bulletin mensuel des statistiques, September 2026 | https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf | 2026-11-07
TAKEAWAY As of the latest data none of the price or sector indicators shows Dutch disease: inflation is below the euro area's, the bilateral real rate is lower than before oil, non-oil exports grew and manufacturing's slide predates oil. The live risks are fiscal and external: debt near 128% of GDP, oil revenue still unpublished, a current account that will move with the oil price, and a production plateau the World Bank already expects.
NOTE Each row names an indicator, its latest reading from our charts, and what a Dutch disease signal would look like. Readings are from the IMF (WEO and Africa REO, October 2026), World Bank WDI and the April 2026 Macro Poverty Outlook, BCEAO's 2024 balance of payments report and September 2026 statistical bulletin, UN Comtrade (Senegal's own reports) and ANSD's monthly bulletins to September 2026. The primary income balance is BCEAO's figure in billion CFA francs divided by BCEAO's nominal GDP from the same table. Only 19 months of production sit in the annual data (first oil 11 June 2024 to end-2025) and 28 months in ANSD's monthly data (to September 2026). Dutch disease is a multi-year process, so none of these readings can confirm or rule it out yet.
  COLUMNS What to watch | Latest reading | What would signal Dutch disease | Source (chart)
  ROW Inflation gap with the euro area (the price channel) | -1.0 points in 2025, -1.5 in 2024 | Senegal's inflation staying above the euro area's for several years in a row | World Bank WDI (s9-inflation-gap)
  ROW Inflation against the other CFA franc countries | 2025: 1.4% against a WAEMU average of 0.0%, rank 7 of 8 (1 = lowest). September 2026: 1.0% against 1.9%, rank 2 of 8 | Senegal persistently above the zone average, which it was in 2025 but not in September 2026 | BCEAO monthly bulletin (s9-waemu-inflation)
  ROW Bilateral real exchange rate against the euro area (ours) | 97.7 in 2025 (2010 = 100), -2.4% since 2022 | A rising index, which under the peg can only come from Senegalese prices | Our calculation from World Bank WDI inflation (s9-rer-under-peg)
  ROW IMF real effective exchange rate | 101.1 in 2025 (2010 = 100), +8.2% since 2022, rank 25 of 42 in Sub-Saharan Africa (1 = smallest rise) | Further real appreciation that is not explained by the euro or by partner currencies | IMF Africa Regional Economic Outlook (s9-rer-under-peg)
  ROW Growth outside oil and gas | 2.2% in 2025 and 3.0% in 2024, against 6.2% a year in 2015-2019. IMF staff: 4.7% year on year in Q1 2026 | Non-oil growth staying below its pre-oil average once the debt crisis fades | IMF Africa REO and press release (s9-growth-split)
  ROW Non-oil exports (total minus HS 2709, 2710 and 2711) | 5.7 billion US dollars in 2025, 4.3 billion in 2024, 4.2 billion in 2023 (Senegal's own report) | Falling non-oil exports, fish and chemicals in particular, while oil exports rise | UN Comtrade, Senegal as reporter (s9-export-mix)
  ROW Manufacturing share of GDP (the resource movement channel) | 13.2% in 2025, 14.5% in 2023, 17.0% in 2015 | A faster decline after 2024 than before it, with services rising | World Bank WDI (s9-sector-shares)
  ROW Government revenue and the oil take | Revenue excluding grants 20.3% of GDP in 2025, 19.7% in 2023. Actual oil and gas revenue for 2024 and 2025 not yet published by an approved source. IMF 2019 plan: 0.5% of GDP in 2022 and 0.9% in 2023, 1.6% a year on average over 2024 to 2040, about 1.5% over 25 years and around 3% at the 2030 peak | A revenue jump spent on non-traded goods and wages, rather than saved in the two funds or used to cut debt | IMF Africa REO and country reports (s9-fiscal-balance)
  ROW Public debt | 127.7% of GDP in 2025 (IMF WEO), rank 182 of 191 worldwide and 45 of 46 in Sub-Saharan Africa (1 = lowest). World Bank: 118.9% in 2025, 118.2% forecast for 2028. New IMF program agreed at staff level on 1 September 2026 | Borrowing against future oil revenue, which is the Norway lesson in reverse | IMF WEO, World Bank MPO, IMF press release (s9-debt)
  ROW Current account | -1.2% of GDP in 2025 (IMF), -5.5% (World Bank), from -19.8% in 2023 | The balance swinging with the oil price, as class showed for oil exporters, and widening again if volumes fall | IMF WEO, World Bank MPO, BCEAO (s9-current-account)
  ROW Profits and interest paid abroad (GDP versus GNI) | BCEAO primary income balance -5.5% of GDP in 2024, -3.7% in 2023 (negative = net payments abroad) | A larger primary income deficit as foreign operators repatriate oil profits, so GNI grows less than GDP | BCEAO balance of payments 2024, Tableau 1
  ROW Crude volumes (the plateau) | January to September 2026: 4.29 million tonnes, +13.1% on the same months of 2025. World Bank: output already at capacity, easing from its 2025 peak | Tonnes falling from 2026 on while export values depend on the oil price | ANSD monthly bulletins, World Bank MPO (s9-monthly-tonnes)
