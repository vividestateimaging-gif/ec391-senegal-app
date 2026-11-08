# Senegal country profile: research brief (T1.6)

Task T1.6, Wave 1. Written by the research-writer agent (Opus 5.5) on 7 November 2026.
For: T2.1 (profile charts and the annotated timeline), T3.1 (profile page text), the claim-checker, and the Section 1 reviewer.
Rubric rows covered: 1.1 (geography, population, languages, political system, capital) and 1.2 (development phases and structural breaks).

## How to use this brief

- Every fact carries a source code and a claim id, like [WB-CPF20, C01]. Section 11 lists every source code with its URL, download date and raw file.
- The exact quote behind each claim id is in `data/clean/t16_brief_evidence.csv`. The script `scripts/t16_profile_data.py` checks that every quote really is in its raw file. If one is missing, the script stops. All 80 claims (198 checks) passed on 7 November 2026.
- Numbers I computed from data, like averages, are in `data/clean/t16_profile_stats.csv`. They are cited as [stat: id].
- Facts that only news, company or encyclopedia pages carry are in section 10. They are not in the main text.
- Sentences are short and have no em dashes or semicolons, so they can move to the site.

## 1. Senegal at a glance

| Item | Fact | Source |
|---|---|---|
| Capital | Dakar | [WDI-META, C24] |
| Location | West Africa, on the Atlantic Ocean, at the westernmost point of the continent | [WB-CPF20, C01] |
| Land neighbours | Mauritania, Mali, Guinea, Guinea-Bissau and The Gambia, which is an enclave inside Senegal | [WB-OV, C02], [WTO-TPR03, C03] |
| Area | 196,710 km2 in total, of which 192,530 km2 is land (2024) | [WDI, stat: surface_area_km2_2024, land_area_km2_2024] |
| Population | 18.93 million (2025) | [WDI, stat: population_2025] |
| Urban share | 55.8% of people live in towns and cities (2025) | [WDI, stat: urban_pct_2025] |
| Official language | French, used by the state and in schools | [WB-CPF20, C15] |
| Main spoken language | Wolof | [WB-CPF20, C15] |
| Political system | A republic. A directly elected President holds executive power together with a government led by a Prime Minister. Five-year term, two consecutive terms at most | [WTO-TPR17, C17] |
| President | Bassirou Diomaye Faye, elected on 24 March 2024 | [WB-OV, C27] |
| Prime Minister | Ousmane Sonko, since 2024. The latest approved source naming him is dated April 2025 | [WB-PID25, C27] |
| Currency | CFA franc (XOF), fixed at 655.957 per euro since 1 January 1999 | [BCEAO-CFA, C49] |
| Regional blocs | WAEMU, a monetary union whose central bank (BCEAO) sits in Dakar, and ECOWAS | [WTO-TPR17, BCEAO-CFA, C23] |
| WTO | Member since 1 January 1995. GATT member since 27 September 1963 | [WTO-MEM, C48] |
| World Bank income group | Lower middle income | [WDI-META, C24] |
| UN least developed country | Yes, since April 2001. Scheduled to graduate in 2029 | [WTO-TPR03, UNCTAD-LDC, C47] |

## 2. Geography

**Location.** Senegal sits on the Atlantic Ocean at the westernmost point of Africa and of the Sahel [WB-CPF20, C01]. The climate is tropical and dry [WB-OV, C02].

**Borders.** Mauritania lies to the north, Mali to the east, and Guinea and Guinea-Bissau to the south [WTO-TPR03, C03]. The Gambia forms an enclave inside Senegal. It is 24 to 50 km wide and runs about 470 km along both banks of the Gambia River [WTO-TPR03, C03]. Senegal also shares a sea border with Cabo Verde [WB-CPF20, C04].

**Size.** WDI gives a surface area of 196,710 km2 and a land area of 192,530 km2 [WDI, stat: surface_area_km2_2024, land_area_km2_2024]. Other approved sources round this differently: 196,712 km2 (WTO, 2017), "almost 197,000" km2 of land (World Bank, 2020) and 196,000 km2 (WTO, 2003) [C06]. Use the WDI figure on the site because it comes from a data file.

**Coast and rivers.** Senegal has about 700 km of coastline and an exclusive economic zone of 180,000 km2 [WTO-TPR03, C05]. Three main rivers flow west into the Atlantic: the Senegal (1,700 km), the Gambia (750 km) and the Casamance (300 km) [WTO-TPR03, C05].

**Ports.** The Autonomous Port of Dakar is the second largest port in the subregion by capacity, after Abidjan [WTO-TPR17, C07]. Its traffic grew from 8.7 million tonnes in 2009 to 15.2 million tonnes in 2015 [WTO-TPR17, C07]. Smaller ports are at Saint-Louis, Kaolack and Ziguinchor [WTO-TPR17, C07]. Dakar was already one of the best ports in western Africa at independence [WB-CAE06, C08].

**Why location matters for trade.** Senegal is close to European and North American markets. It is also a gateway for landlocked West African countries [WB-CPF20, C09]. The Dakar to Bamako road and rail corridor links it to Mali. Transport on that corridor costs about 30 percent of the value of the goods and can take up to 24 days. The railway stopped running in 2018 [WB-CPF20, C10]. These points matter for the gravity section, since distance and transport costs shape who Senegal trades with.

## 3. Population and society

**Size and growth.** Senegal had 18.93 million people in 2025 and 18.50 million in 2024 [WDI, stat: population_2025, population_2024]. In 1960 it had 3.34 million, so the population has grown about 5.7 times [WDI, stat: population_1960, population_multiple_1960_2025]. The World Bank country page gives 18,032,473 people but does not say for which year [WB-OV, C11]. The national census (ANSD, 2023) could not be downloaded here (see sections 10 and 12).

**Where people live.** 55.8% of people lived in urban areas in 2025, up from 22.6% in 1960 [WDI, stat: urban_pct_2025, urban_pct_1960]. Nearly a quarter of the population lives in the Dakar region, which covers only 0.3% of the land [WB-OV, C11].

**A young country.** More than 60 percent of Senegalese were under 25 years old in 2020 [WB-CPF20, C12].

**Ethnic groups and religion.** The three largest groups are the Wolof (37 percent), the Pular (26 percent) and the Serer (17 percent) [WB-CPF20, C13]. More than 90 percent of the population practices a traditional form of Sufi Islam [WB-CPF20, C14].

**Languages.** French is the official language. The state and the school system work in French. Wolof is the language most people speak day to day [WB-CPF20, C15].

## 4. Political system

**Constitution.** The current constitution was adopted in January 2001. It was amended in 2009, 2012 and 2016 [WTO-TPR17, C16].

**Executive.** Executive power belongs to the President and to a government led by a Prime Minister [WTO-TPR17, C17]. The President is elected by direct universal vote and needs an absolute majority of votes cast [WTO-TPR17, C17]. Since a 2016 referendum, the term is five years instead of seven, and a President can serve at most two terms in a row [WTO-TPR17, WB-CPF20, C17, C18].

**Legislature.** Laws are made by the National Assembly, elected by direct vote for five years. It had 150 members at the time of the WTO review in 2017 [WTO-TPR17, C19]. The Senate was abolished again in 2012 [WTO-TPR17, C19]. The current number of seats needs an approved source (section 10).

**Courts and territory.** A Constitutional Council of seven members (since 2017) rules on whether laws fit the constitution [WTO-TPR17, C20]. The country is divided into 14 regions and 45 departements [WTO-TPR17, C20].

**Track record.** Senegal has had five presidents since 1960: Leopold Sedar Senghor (1960 to 1980), Abdou Diouf (1981 to 2000), Abdoulaye Wade (2000 to 2012), Macky Sall (2012 to 2024) and Bassirou Diomaye Faye (since 2024) [WB-CPF20, C21], [WB-OV, C27]. The World Bank's 2020 strategy notes that Senegal has never had a military coup and has had multi-party democracy since 1976 [WB-CPF20, C21]. The World Bank calls it one of the most stable countries in Africa [WB-OV, C22].

**Monetary policy is regional.** Because Senegal is in WAEMU, its monetary and exchange rate policy is set by the regional central bank, the BCEAO [WTO-TPR17, C23]. The BCEAO's headquarters are in Dakar [BCEAO-CFA, C23]. WAEMU has eight members: Benin, Burkina Faso, Cote d'Ivoire, Guinea-Bissau, Mali, Niger, Senegal and Togo [BCEAO-CFA, C23]. Senegal is also a member of ECOWAS [WTO-TPR17, C23].

## 5. Recent political history: the 2023 to 2025 transition

- **Unrest in 2023.** Social unrest in June 2023 led the authorities to cut mobile internet access and restrict television signals [WB-SEU24, C25].
- **An uncertain election period.** Political uncertainty around the presidential election slowed economic activity in the second half of 2023 and the first quarter of 2024 [WB-SEU24, C25]. Growth outside oil and gas slowed to 3.5 percent in 2024, largely because of the turmoil around the election [WB-MPO2504, C26].
- **24 March 2024.** Bassirou Diomaye Faye won the presidential election and became Senegal's fifth president, one of Africa's youngest leaders [WB-OV, WB-PID25, C27]. Ousmane Sonko became Prime Minister [WB-PID25, C27].
- **New priorities.** The new government promised economic sovereignty, careful use of public money and good governance [WB-PID25, C28].
- **November 2024.** The government won a parliamentary majority in legislative elections [WB-PID25, C28].
- **October 2024.** The government unveiled "Senegal 2050", a 25-year development plan that aims to make Senegal an upper-middle-income country by 2050 [WB-PID25, C29].
- **The debt audit.** The new government asked for an audit of past public finances. It found that debt and deficits had been under-reported for years (section 6, phase 5) [WB-PID25, C61].

Details such as the postponement of the election, the vote share, the party name and the number of seats are reported only by non-approved sources. They are in section 10.

## 6. Development phases and structural breaks

Senegal's story since 1960 has five phases. Each one opens with a clear break.

| Phase | Years | Average real GDP growth | Real GDP per person (constant 2015 US$) | The break that opens it |
|---|---|---|---|---|
| 1. Independence and the groundnut economy | 1960 to 1979 | 2.2% a year (1961 to 1979) | 1,151 in 1960, 998 in 1979 | Independence, 1960 |
| 2. Crisis and structural adjustment | 1980 to 1993 | 2.6% a year | 1,012 in 1980, 961 in 1993 | Oil shock of 1979 and the first structural adjustment loan, December 1980 |
| 3. Devaluation, recovery and debt relief | 1994 to 2013 | about zero in 1994 (minus 0.05%), then 3.6% a year (1995 to 2013) | 935 in 1994 (lowest in the series), 1,147 in 2013 | 50% devaluation of the CFA franc and the WAEMU treaty, January 1994 |
| 4. Plan Senegal Emergent | 2014 to 2023 | 6.2% a year (2014 to 2019), 1.34% in 2020, 4.9% a year (2021 to 2023) | 1,459 in 2023 | PSE adopted and a large oil find, 2014 |
| 5. Oil, gas and a debt reckoning | 2024 on | 6.6% a year (2024 to 2025) | 1,582 in 2025 | First oil (June 2024), a new government (2024) and the hidden debt audit (February 2025) |

Growth and income figures: [WDI, stat: growth_avg_1961_1979, growth_avg_1980_1993, growth_1994, growth_avg_1995_2013, growth_avg_2014_2019, growth_2020, growth_avg_2021_2023, growth_avg_2024_2025, gdp_pc_1960, gdp_pc_1979, gdp_pc_1980, gdp_pc_1993, gdp_pc_1994, gdp_pc_2013, gdp_pc_2023, gdp_pc_2025]. Averages are simple means of the yearly WDI growth rates.

**The big picture.** Real income per person in 2025 was only 37% higher than in 1960 [WDI, stat: gdp_pc_change_1960_2025_pct]. It fell to its lowest point in 1994 and did not get back above its 1960 level until 2010 [WDI, stat: gdp_pc_low_year, gdp_pc_first_year_above_1960_after_1961]. Since 1994 it has risen 69% [WDI, stat: gdp_pc_change_1994_2025_pct]. This is the single clearest way to show the phases on a chart.

### Phase 1. Independence and the groundnut economy (1960 to 1979)

- Senegal became independent in 1960. It first became independent as part of the Mali Federation (20 June 1960). It went its own way when the federation broke up (20 August 1960). Senegal kept 4 April as its independence day [BCEAO-CHRONO, C30].
- Conditions looked good at the start. The CFA franc was stable and convertible into French francs [WB-CAE06, C31], and Dakar had one of the best ports in western Africa [WB-CAE06, C08].
- Into the early 1990s the economy still rested on millet and groundnut farming, cattle raising, fishing, phosphate-based chemicals and a large services sector [WB-CAE06, C32]. Groundnuts remained the main crop [WB-CAE06, C32]. In the late 1980s about 70% of workers were still mainly employed in agriculture [WB-IEG89, C33].
- Rainfall drove the economy. Swings in the weather pulled farm output, and with it GDP, up and down [WB-IEG89, C33].
- Senegal joined the World Bank on 31 August 1962 [WB-IEG89, C35], was a founding member of the West African Monetary Union, created by a treaty of 12 May 1962 [BCEAO-CHRONO, C35], and joined the GATT on 27 September 1963 [WTO-MEM, C48].
- Growth was slow. Real GDP grew 2.2% a year on average from 1961 to 1979, and real income per person fell from 1,151 to 998 dollars (constant 2015 US$) [WDI, stat: growth_avg_1961_1979, gdp_pc_1960, gdp_pc_1979]. A 1989 World Bank review found that by 1987 real income per person was below its 1960 level [WB-IEG89, C34].

### Phase 2. Crisis and structural adjustment (1980 to 1993)

- Bad harvests in 1977/78 and 1979/80 and the oil price rise of 1979 caused a balance of payments crisis. In December 1979 the government launched an Economic and Financial Recovery Program [WB-SAL80, C36].
- On 18 December 1980 the World Bank approved Senegal's first structural adjustment loan and credit, about 30 million dollars each from the World Bank and from IDA. It was the first support of this kind for any West African country [WB-PROJ, WB-SAL80, C37, C78].
- More adjustment credits followed in 1986, 1987 and 1990 [WB-PROJ, C78]. Up to 1987, adjustment lending made up one third of all World Bank lending to Senegal [WB-IEG89, C38].
- In the mid-1980s the fixed exchange rate became a problem. The CFA zone's terms of trade (export prices compared with import prices) kept getting worse and the French franc rose sharply against the dollar, so the fixed rate no longer fit [WB-CAE06, C39]. Senegal could not devalue on its own because the rate is set for the whole zone [WTO-TPR17, C23]. So the adjustment had to come from cutting spending, and that did not restore competitiveness [WB-CAE06, C39]. This is the same "no exchange rate tool" problem that the case study on oil and Dutch disease looks at.
- Growth averaged 2.2% a year from 1985 to 1993, below population growth [WB-CAE06, C40]. GDP per person fell 1.6% a year from 1990 to 1993 [WB-CAE06, C40]. WDI shows real income per person sliding from 1,012 dollars in 1980 to 961 in 1993 [WDI, stat: gdp_pc_1980, gdp_pc_1993].

### Phase 3. Devaluation, recovery and debt relief (1994 to 2013)

- **The devaluation.** On 12 January 1994 the CFA franc was devalued by 50% against the French franc. One French franc now cost 100 CFA francs instead of 50, a rate that had held since 1948 [BCEAO-CHRONO, BCEAO-CFA, WB-CAE06, C41]. Against the US dollar, the official rate went from 283.2 CFA francs in 1993 to 555.2 in 1994, a rise of 96% [WDI, stat: xof_per_usd_1993, xof_per_usd_1994, fx_change_1993_1994_pct].
- **WAEMU.** Two days earlier, on 10 January 1994, the treaty creating WAEMU was signed in Dakar. It came into force on 1 August 1994 [BCEAO-CHRONO, C42].
- **Reforms.** A stabilization program and structural reforms started in 1994 with IMF and World Bank support. They freed prices and trade and privatized state firms [WTO-TPR03, C43]. Sector adjustment credits for private business and agriculture followed in 1995, and a trade reform loan in 2000 [WB-PROJ, C78].
- **The cost in dollars.** Income per person in dollars fell from 910 in 1993 to 760 in 1994 (GNI per capita, Atlas method) [WDI, stat: gni_pc_atlas_1993, gni_pc_atlas_1994]. The World Bank moved Senegal from lower-middle income to low income from fiscal year 1996 [WB-OGHIST, stat: income_group_from_FY96]. Debt ratios got worse after the devaluation [WB-CAE06, C44]. Total external debt rose from 53.6% of GNI in 1993 to 75.6% in 1994 [WDI, stat: ext_debt_pct_gni_1993, ext_debt_pct_gni_1994].
- **Recovery.** Growth averaged 4.4% a year from 1994 to 2004 [WB-CAE06, C45]. WDI shows 3.6% a year from 1995 to 2013 [WDI, stat: growth_avg_1995_2013].
- **WTO and the euro.** Senegal became a WTO member on 1 January 1995 [WTO-MEM, C48]. On 1 January 1999 the CFA franc was tied to the euro at 655.957 francs per euro [BCEAO-CFA, C49].
- **Debt relief.** Senegal qualified for HIPC debt relief in June 2000 and reached the completion point in 2004 [WB-HIPC04, WB-CAE06, C46]. Multilateral debt relief (MDRI) followed in 2005 [WB-PER12, C46]. Total external debt fell from 35.4% of GNI in 2005 to 16.6% in 2006 [WDI, stat: ext_debt_pct_gni_2005, ext_debt_pct_gni_2006].
- **LDC status.** Senegal joined the UN list of least developed countries in April 2001 [WTO-TPR03, C47].
- **A slow climb.** Real income per person only got back above its 1960 level in 2010 [WDI, stat: gdp_pc_first_year_above_1960_after_1961].

### Phase 4. The Plan Senegal Emergent (2014 to 2023)

- **The plan.** In 2014 the government adopted the Plan Senegal Emergent (PSE). Its goal was upper-middle-income status by 2035 [WTO-TPR17, C50]. It had three pillars: changing the structure of the economy, building human capital and social protection, and better governance [WB-CPF20, C51]. It ran through action plans: PAP1 for 2014 to 2018, PAP2 for 2019 to 2023 [WB-CPF20, C51], and then a PAP3 [WB-MPO2404, C51].
- **Faster growth.** Growth averaged about 6 percent a year in 2014 to 2019, then about 4 percent in 2020 to 2023 as global shocks hit [WB-PID25, C52]. WDI gives 6.2% a year for 2014 to 2019 and 1.34% for 2020, the pandemic year [WDI, stat: growth_avg_2014_2019, growth_2020], [WB-MPO2404, E11].
- **Oil and gas finds.** Large offshore oil and gas finds were made from 2014 to 2017 [WB-SEU24, WB-CPF20, C53]. In 2014, exploration found oil deposits estimated at 473 million barrels [WTO-TPR17, C53]. The Sangomar oil field holds about 560 million barrels that can be recovered [WB-SEU24, C53]. The Grand Tortue Ahmeyim (GTA) gas field sits on the sea border with Mauritania and holds about 15 trillion cubic feet of gas [WB-CPF20, C53].
- **Delays.** Start-up kept slipping. In 2017 the WTO expected oil in 2021. In 2020 the World Bank expected gas in 2022 and oil in 2023. By June 2024 the GTA gas project had been pushed back to 2023, then mid-2024, then the last quarter of 2024 [WTO-TPR17, WB-CPF20, WB-SEU24, C54].
- **Income group.** After a revision of GDP figures, the World Bank moved Senegal back to lower-middle income from fiscal year 2020 [WB-OGHIST, stat: income_group_from_FY20], [WB-CPF20, C56].
- **Hidden debt.** During 2019 to 2023 public debt and deficits were much higher than reported. This only came out after the 2024 change of government (phase 5) [WB-PID25, C61, C62].

### Phase 5. Oil, gas and a debt reckoning (2024 on)

- **First oil and gas.** Oil started flowing from Sangomar on 11 June 2024 [BCEAO-BDP24, C73], [BCEAO-RPM2409, C57]. Before that Senegal produced no oil. It only had a small gas field whose output went to power generation [WTO-TPR17, C55]. The first GTA gas well opened on 31 December 2024 [BCEAO-BDP24, C73]. Senegal shipped its first liquefied natural gas in 2025 [BCEAO-RPM2603, C58].
- **Growth jumped.** Real GDP grew 6.1% in 2024 and an estimated 6.7% in 2025, driven by oil and gas [WB-MPO2604, C59]. Growth outside oil and gas was only 2.2% in 2025 [IMF-PR26282, C76]. The World Bank expects growth to slow to 2.2% in 2026, as oil and gas output eases from its 2025 peak and fiscal tightening weighs on activity [WB-MPO2604, C59, C80].
- **Exports.** The current account deficit fell from 12.5% of GDP in 2024 to 5.5% in 2025, thanks to a surge in oil and gas exports. Foreign direct investment tied to oil and gas fell as the building phase ended [WB-MPO2604, C60].
- **The audit.** The Court of Auditors published its audit of 2019 to 2023 public finances on 12 February 2025. The new government had asked for it. It found severe misreporting [WB-PID25, WB-MPO2504, C61]. It put the 2023 deficit at 12.3% of GDP and debt at 99.7% of GDP at the end of 2023. That was 7.4 and 20 percentage points above the official figures [WB-PID25, WB-MPO2504, C62].
- **Where the money was hidden.** The audit found spending paid for by project loans that was never disclosed, spending outside the budget, and bank credit lines and Treasury advances that were not counted as debt [WB-PID25, C63].
- **More revisions.** An international audit firm also reconciled the debt data. As a result, end-2023 central government debt was revised from 74.4% to 111.0% of GDP. End-2024 debt was 118.8% [IMF-PR25282, C74]. The World Bank's own series shows how far the picture moved. See the table below.
- **Costs.** Investors and rating agencies reacted badly. Borrowing costs went up and Senegal's credit rating was cut [WB-PID25, WB-MPO2604, C64].
- **Where things stand (November 2026).** The World Bank estimates debt at 118.9% of GDP for 2025 and the deficit at 8.1% [WB-MPO2604, C65]. It says the findings make "debt treatment" urgent [WB-OV, C66]. On 1 September 2026 IMF staff and the government reached a staff-level agreement on a new 36-month program of about 2.2 billion dollars for 2026 to 2029. It still needs IMF Board approval and more action on the misreporting case. The government has said it will seek a debt treatment [IMF-PR26282, C75].

**How the World Bank's debt figures changed (central government debt and fiscal balance, % of GDP).** Each column is one edition of the World Bank Macro Poverty Outlook. "e" means estimate and "f" means forecast. Source: [WB-MPO2404, WB-MPO2504, WB-MPO2510, WB-MPO2604], parsed by code into `data/clean/t16_sen_mpo_vintages.csv`.

| Figure | April 2024 (before the audit) | April 2025 | October 2025 | April 2026 |
|---|---|---|---|---|
| Debt, end-2022 | 76.1 | 86.6 | 96.6 | not shown |
| Debt, end-2023 | 79.5 e | 99.7 | 111.0 | 111.0 |
| Debt, end-2024 | 72.4 f | 105.9 e | 122.7 | 122.7 |
| Debt, end-2025 | 67.5 f | 99.9 f | 112.5 e | 118.9 e |
| Fiscal balance, 2023 | minus 6.6 e | minus 12.3 | minus 14.8 | minus 14.8 |

The October 2024 edition has no Senegal page at all [WB-MPO2410, C67].

## 7. Economic structure in brief

- Over 2009 to 2016, services made up around 60% of GDP, agriculture around 15% and manufacturing about 13% [WTO-TPR17, C68].
- Money sent home by Senegalese abroad is about 11% of GDP a year [WTO-TPR17, C68].
- Before oil, most foreign currency came from fisheries, phosphates, groundnuts, tourism and services [WB-CPF20, C69].
- Agriculture's share of GDP fell from 23.3% in 1960 to 17.1% in 2025 [WDI, stat: agri_va_pct_gdp_1960, agri_va_pct_gdp_2025].
- France still provided about a third of new foreign investment in 2020 [WB-CPF20, C69]. This links to the FDI section.
- The CFA franc takes away control of monetary policy and tends to favour imports. In exchange it has given Senegal more stable prices and public finances than many other African countries [WB-CPF20, C70]. In December 2019, WAEMU and France agreed to reform the CFA franc. The plan was to rename it the Eco, keep a fixed rate to the euro, close the so-called operations account and take French representatives off the BCEAO's boards [BCEAO-CHRONO, C71]. The BCEAO's pages still call the currency the CFA franc in November 2026.

## 8. Dates for the annotated timeline chart

Twelve dates, eight core and four optional. If the chart gets crowded, keep the eight core dates. All twelve are in `data/clean/t16_timeline_events.csv` with dates, labels, sources and the quotes that back them. The script checked every quote against its raw file.

| # | Date | Label | One-line description | Source | Priority |
|---|---|---|---|---|---|
| E01 | 1960 | Independence | Senegal becomes independent from France, first inside the Mali Federation and on its own from 20 August 1960 | [BCEAO-CHRONO, WB-CPF20] | core |
| E02 | 18 Dec 1980 | First structural adjustment loan | After bad harvests and the 1979 oil shock, the World Bank approves its first adjustment loan for a West African country | [WB-SAL80, WB-PROJ, WB-IEG89] | core |
| E03 | 12 Jan 1994 | CFA franc devalued 50% | The CFA franc goes from 50 to 100 per French franc. The WAEMU treaty is signed in Dakar two days earlier | [BCEAO-CFA, BCEAO-CHRONO, WB-CAE06, WDI] | core |
| E04 | Mar 2004 | HIPC debt relief completed | Senegal completes the HIPC debt relief process, followed by MDRI relief in 2005 | [WB-CAE06, WB-HIPC04, WB-PER12, WDI] | core |
| E05 | 2014 | Plan Senegal Emergent and big oil find | The government adopts the PSE, and exploration finds about 473 million barrels of oil offshore | [WTO-TPR17, WB-CPF20] | core |
| E06 | 24 Mar 2024 | Political transition | Bassirou Diomaye Faye is elected fifth president. Ousmane Sonko becomes Prime Minister | [WB-OV, WB-PID25] | core |
| E07 | 11 Jun 2024 | First oil | Oil starts flowing from the offshore Sangomar field, Senegal's first oil production | [BCEAO-BDP24, BCEAO-RPM2409, WTO-TPR17, WB-MPO2604] | core |
| E08 | 12 Feb 2025 | Hidden debt revealed | The Court of Auditors puts end-2023 debt at 99.7% of GDP, 20 points above the official figure | [WB-PID25, WB-MPO2504] | core |
| E09 | 1 Jan 1995 | Joins the WTO | Senegal becomes a WTO member on 1 January 1995. It had been in the GATT since 1963 | [WTO-MEM] | optional |
| E10 | 1 Jan 1999 | Euro peg | The CFA franc is fixed to the euro at 655.957 per euro | [BCEAO-CFA] | optional |
| E11 | 2020 | COVID-19 shock | Real growth falls to 1.3% as the pandemic hits | [WDI, WB-MPO2404] | optional |
| E12 | 2025 | First LNG exports | Gas from the GTA field, shared with Mauritania, is shipped as LNG for the first time | [BCEAO-BDP24, BCEAO-RPM2603, WB-SEU24, WB-CPF20] | optional |

**Suggested chart for T2.1.** A line of real GDP per person (WDI NY.GDP.PCAP.KD, constant 2015 US$) from 1960 to 2025, with the dates above as vertical markers. It shows the long slide to 1994, the slow recovery and the faster rise after 2014. Real GDP growth (NY.GDP.MKTP.KD.ZG) works as an optional bar series underneath. Both series are in `data/clean/t16_sen_longrun_wdi.csv`. T1.1 only pulls WDI from 2003, so this file is the one to use for the long view.

## 9. Cautions and source conflicts

1. **Debt numbers depend on the edition and the measure.** The same year's debt changes a lot between World Bank editions (table in section 6). Measures also differ. For end-2024, the World Bank shows 122.7% of GDP for central government debt [WB-MPO2604, C65]. The IMF press release shows 118.8% for central government debt [IMF-PR25282, C74]. The IMF World Economic Outlook shows 136.1% for general government debt [IMF-WEO, C77]. Always name the source, edition and measure.
2. **"Previously reported" debt differs too.** The IMF says end-2023 debt was revised from 74.4% to 111.0% [IMF-PR25282, C74]. The World Bank says the audit's 99.7% was 20 points above the official figure [WB-PID25, C62]. These use different starting figures.
3. **The World Bank country page and the April 2026 MPO disagree.** The page puts the 2025 deficit at 6.4% of GDP and 2026 growth at 2.7% [WB-OV, C66]. The MPO says 8.1% and 2.2% [WB-MPO2604, C59, C65]. The page is undated. Use the dated MPO.
4. **Growth in 2024 has two values.** WDI shows 6.46% and the April 2026 MPO shows 6.1% [WDI, stat: growth_2024], [WB-MPO2604, C59]. Use one source per chart and say which.
5. **External debt in WDI is not public debt.** WDI's external debt covers public and private debt owed abroad [WDI-DEF, C72]. Do not put it next to the MPO public debt figures as if they measured the same thing. WDI has no central government debt series for Senegal at all [WDI, stat: wdi_central_gov_debt_obs].
6. **Recent forecasts are missing.** The October 2024 World Bank MPO has no Senegal page, and the current (October 2026) edition does not list Senegal [WB-MPO2410, WB-MPOSSA, C67]. The IMF's October 2026 World Economic Outlook has no Senegal figures after 2025, while Cote d'Ivoire runs to 2031 [IMF-WEO, C77]. Say so on the site and do not guess why.
7. **"Three peaceful transitions."** The World Bank page says Senegal has had three peaceful political transitions and also calls Faye the fifth president [WB-OV, C22, C27]. Five presidents means four handovers. Write "five presidents and no coup" instead of counting transitions.
8. **Income group history.** The 2020 World Bank strategy says Senegal had been low income "for several decades" before 2019 [WB-CPF20, C56]. The World Bank's own classification file shows lower-middle income in fiscal years 1989 to 1995 and 2011 to 2016 [WB-OGHIST, stat: income_group_from_FY89, income_group_from_FY11]. Do not repeat the 2020 wording.
9. **PSE target wording.** The WTO says the PSE aimed at upper-middle-income status by 2035. The World Bank says middle-income status by 2035 [WTO-TPR17, WB-CPF20, C50]. Use the WTO wording and cite it.
10. **"Start of hydrocarbon production" in 2024.** The World Bank uses this phrase [WB-MPO2604, C57], but Senegal already produced a little natural gas for power plants [WTO-TPR17, C55]. Say "first oil" for June 2024 and "first GTA gas" for December 2024.
11. **Reserve figures conflict.** The June 2024 World Bank update says GTA holds about 1 billion barrels of oil and 40 trillion cubic feet of gas. The 2020 World Bank strategy says about 15 trillion cubic feet [WB-SEU24, WB-CPF20, C79]. Leave reserve sizes off the site unless one source is chosen and named.
12. **HIPC completion date.** The World Bank evaluation says March 2004, and the staff document is dated 26 March 2004 [WB-CAE06, WB-HIPC04, C46]. The board decision date is not in these files. Use "2004" or "March 2004".
13. **WAEMU treaty date.** BCEAO gives 10 January 1994 [BCEAO-CHRONO, C42]. T1.7 found that the 2017 WTO common report gives 11 January 1994. Use the BCEAO date.
14. **The National Assembly size (150) is from 2017** [WTO-TPR17, C19]. It is out of date.
15. **Old scanned reports.** The 1989 and 2006 World Bank evaluations are scans with text recognition. Their numbers can be misread, so this brief takes only statements from them, plus numbers that the script matched exactly.

## 10. Needs an approved source

These facts appear only in non-approved sources (news, company releases, encyclopedias). They are not in the main text. To use any of them on the site, find an approved source or ask Ramondo.

| # | Fact as reported | Where it appears | Approved source to try |
|---|---|---|---|
| N1 | The presidential election was first set for 25 February 2024. President Sall postponed it on 3 February 2024. The Constitutional Council overturned the delay on 15 February 2024 | Encyclopedia and news pages | An IMF or World Bank 2024 document that describes the delay. Otherwise leave it out |
| N2 | Faye won in the first round with about 54% of the vote (54.28%) | Encyclopedia and news pages | Official results from Senegal's Constitutional Council (needs clearance) |
| N3 | Faye took office on 2 April 2024 and named Sonko Prime Minister | News pages | World Bank or IMF documents from 2024 |
| N4 | The ruling party is PASTEF. It won 130 of 165 seats in the legislative election of 17 November 2024, after the Assembly was dissolved on 12 September 2024 | Encyclopedia and news pages | Approved sources only say "a parliamentary majority in the November 2024 legislative elections" [WB-PID25, C28] |
| N5 | The National Assembly has 165 seats | Encyclopedia pages | A recent WTO or World Bank document |
| N6 | Sonko is still Prime Minister in November 2026 | Encyclopedia pages | Any approved document dated 2026 that names the Prime Minister |
| N7 | The first LNG cargo from GTA was loaded in April 2025 | Company release (bp) and trade press | BCEAO only gives the year 2025 [BCEAO-RPM2603, C58] |
| N8 | The 2023 census (RGPH-5) counted 18,126,390 people | Senegalese news citing ANSD | ANSD itself (approved, but its site was refused here). See section 12 |
| N9 | Which languages, besides French, have official "national language" status | Not checked in any source in this session | The constitution text (needs clearance) or an ANSD census report |
| N10 | On 26 September 2024 the Prime Minister said the previous government had under-reported debt and deficits, months before the Court of Auditors report | News reports (for example Bloomberg, 26 Sep 2024) | IMF press releases from late 2024 (www.imf.org pages were refused here). The April 2026 MPO only says the finds followed "government-led investigations" |
| N11 | DP World began building a deep-water port at Ndayane, near Dakar, in January 2022 | Trade press and company news | A World Bank, IFC or WTO document that mentions it |
| N12 | Woodside operates Sangomar and bp operates GTA | Company and trade press pages | Not needed for the profile. Leave out unless an approved source names them |

## 11. Sources

All files were downloaded on 7 November 2026 unless noted. Raw files are listed in `data/manifest/T1.6.csv` with size and SHA-256.

| Code | Source | URL | Raw file |
|---|---|---|---|
| WB-OV | World Bank, Senegal country overview (undated, data as of Aug 2026) | https://www.worldbank.org/en/country/senegal/overview | `data/raw/worldbank/T1.6/wb_senegal_country_overview.html` |
| WB-MPO2404 | World Bank, Macro Poverty Outlook, April 2024, Senegal pages (PDF pp. 76 to 77) | https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf | `data/raw/worldbank/T1.6/wb_mpo_ssa_2024_04.pdf` |
| WB-MPO2410 | World Bank, Macro Poverty Outlook, October 2024 (no Senegal page) | same folder, `mpo-am24-ssa.pdf` | `data/raw/worldbank/T1.6/wb_mpo_ssa_2024_10.pdf` |
| WB-MPO2504 | World Bank, Macro Poverty Outlook, April 2025, Senegal pages (PDF pp. 76 to 77) | same folder, `mpo-sm25-ssa.pdf` | `data/raw/worldbank/T1.6/wb_mpo_ssa_2025_04.pdf` |
| WB-MPO2510 | World Bank, Macro Poverty Outlook, October 2025, Senegal pages (PDF pp. 76 to 77) | same folder, `mpo-am25-ssa.pdf` | `data/raw/worldbank/T1.6/wb_mpo_ssa_2025_10.pdf` |
| WB-MPO2604 | World Bank, Macro Poverty Outlook, April 2026, Senegal pages (PDF pp. 76 to 77) | same folder, `mpo-sm26-ssa.pdf` | `data/raw/worldbank/T1.6/wb_mpo_ssa_2026_04.pdf` |
| WB-MPOSSA | World Bank, Macro Poverty Outlook Africa page, current edition | https://www.worldbank.org/en/publication/macro-poverty-outlook/mpo_ssa | `data/raw/worldbank/T1.6/wb_mpo_ssa_landing_page.html` |
| WB-CPF20 | World Bank, Senegal Country Partnership Framework FY20 to FY24 (Feb 2020), paras 5 to 9, 17, 28 to 30, Boxes 1 and 2 | https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf | `data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf` |
| WB-IEG89 | World Bank OED, The World Bank and Senegal, 1960-87 (1989), Summary paras i to vi | https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf | `data/raw/worldbank/T1.6/wb_ieg_senegal_1960_87.pdf` |
| WB-CAE06 | World Bank IEG, Senegal Country Assistance Evaluation (2006), Summary and paras 1.1 to 1.7, 2.x | https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf | `data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf` |
| WB-HIPC04 | IMF and IDA, Senegal HIPC Completion Point Document (26 Mar 2004), summary and para 1 | https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf | `data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf` |
| WB-PER12 | World Bank, Senegal Public Expenditure Review (June 2012, French), para 3 | https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf | `data/raw/worldbank/T1.6/wb_per_2012_fr.pdf` |
| WB-SEU24 | World Bank, Senegal Economic Update, June 2024, Executive Summary, Box 1.1, section 1 | https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf | `data/raw/worldbank/T1.6/wb_seu_2024_06.pdf` |
| WB-PID25 | World Bank, Program Information Document P510613 (23 Apr 2025), Country Context and Institutional Context | https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf | `data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf` |
| WB-SAL80 | World Bank News Release No. 81/39 (22 Dec 1980) | https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf | `data/raw/worldbank/T1.6/wb_sal1_news_release_1980.pdf` |
| WB-PROJ | World Bank Projects API, Senegal (projects P002311, P002334, P002340, P002338, P002364, P002356, P055471) | https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500 | `data/raw/worldbank/T1.6/wb_projects_api_SN.json` |
| WB-OGHIST | World Bank, historical income classifications, sheet Country Analytical History | https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0090754/OGHIST.xlsx | `data/raw/worldbank/T1.6/wb_oghist_income_class.xlsx` |
| WDI | World Bank WDI API, Senegal series (last updated 8 Oct 2026) | https://api.worldbank.org/v2/country/SEN/indicator/{code} | `data/raw/wdi/T1.6/SEN_{code}.json` |
| WDI-META | World Bank WDI API, country metadata | https://api.worldbank.org/v2/country/SEN?format=json | `data/raw/wdi/T1.6/country_SEN.json` |
| WDI-DEF | World Bank WDI API, definition of DT.DOD.DECT.GN.ZS | https://api.worldbank.org/v2/indicator/DT.DOD.DECT.GN.ZS?format=json | `data/raw/wdi/T1.6/indicator_meta_DT.DOD.DECT.GN.ZS.json` |
| WTO-MEM | WTO, Senegal member information page | https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm | `data/raw/wto/T1.6/wto_senegal_member_page.htm` |
| WTO-TPR17 | WTO Trade Policy Review WT/TPR/S/362, Annex 7 Senegal (14 Sep 2017), paras 1.1 to 1.10, 2.1 to 2.7, 4.38 to 4.39, 4.100 | https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf | `data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf` |
| WTO-TPR03 | WTO Trade Policy Review WT/TPR/S/119, Senegal (2003), Chapter I paras 1 to 6 | https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc | `data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc` |
| BCEAO-CFA | BCEAO, Histoire du franc CFA (web page, French) | https://www.bceao.int/fr/content/histoire-du-franc-cfa | `data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html` |
| BCEAO-CHRONO | BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed., French), entries for 1960, 1962, 1994, 1999, 2019 | https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf | `data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf` |
| BCEAO-RPM2409 | BCEAO, Rapport sur la politique monetaire dans l'UMOA, September 2024 (French) | https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf | `data/raw/bceao/T1.6/bceao_rpm_2024_09.pdf` |
| BCEAO-RPM2603 | BCEAO, Rapport sur la politique monetaire dans l'UMOA, March 2026 (French), para 112 | https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf | `data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf` |
| BCEAO-BDP24 | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026, French) | https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf | `data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf` |
| UNCTAD-LDC | UNCTAD, UN list of Least Developed Countries | https://unctad.org/topic/least-developed-countries/list | `data/raw/unctad/T1.6/unctad_ldc_list.html` |
| IMF-PR25282 | IMF Press Release No. 25/282 (26 Aug 2025). File downloaded by T1.8 | https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit | `data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html` |
| IMF-PR26282 | IMF Press Release No. 26/282 (1 Sep 2026). File downloaded by T1.8 | https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement | `data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html` |
| IMF-WEO | IMF DataMapper API, World Economic Outlook October 2026, GGXWDG_NGDP. File downloaded by T1.8 | https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN/CIV/GHA/MLI/MRT/NGA | `data/raw/imf/datamapper/imf_datamapper_GGXWDG_NGDP.json` |

Derived files (all built by `scripts/t16_profile_data.py`): `data/clean/t16_sen_longrun_wdi.csv`, `t16_sen_income_class.csv`, `t16_sen_mpo_vintages.csv`, `t16_timeline_events.csv`, `t16_brief_evidence.csv`, `t16_profile_stats.csv`.

## 12. What could not be reached

- **ANSD** (www.ansd.sn), Senegal's statistics office: refused at the session proxy. The 2023 census and the 2025 population report need a manual download (see the T1.6 report).
- **IMF web pages** (www.imf.org/en/Countries/SEN, the lending history page and, for this task, the press release pages): "Access Denied". The IMF eLibrary search showed a CAPTCHA. I did not try to get around either. The two IMF press releases cited here were downloaded earlier the same day by T1.8.
- **UNDP** (www.undp.org): "Access Denied". It was not needed for this brief.
- **World Bank MPO for Senegal, October 2026**: the PDF link returns 404. This is a gap in the source, not an access problem.
