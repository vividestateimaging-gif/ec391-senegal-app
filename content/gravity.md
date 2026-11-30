The gravity equation says trade between two countries rises with both their GDPs and falls with the distance between them (class, Oct 27, config/class_links.json). We test it on Senegal's goods exports to every partner in BACI from 2003 to 2024, using Professor Ramondo's Problem Set 1 template: ordinary least squares (OLS) of log exports on log partner GDP, log distance and dummies for a shared land border, France as the former colonial power, ECOWAS membership and WAEMU membership, with year effects (gravity-coefficients). A Poisson (PPML) estimate that keeps the zero-trade partners is the robustness check. Distances are great-circle distances from Dakar to each partner's capital, built from World Bank coordinates. That is our fallback while the CEPII Gravity dataset, which her class estimates use, waits for her clearance (pending clearance) (gravity-coefficients, gravity-distance-elasticity-by-year). The chart id in parentheses after a claim points to the figure that shows it.

## 3.7 Does Senegal's trade follow gravity?

Yes. A partner with 10% more GDP buys about 8.2% more from Senegal, and a partner 10% farther from Dakar buys about 10.5% less. The distance elasticity is -1.17 (clustered standard error 0.34) and the GDP elasticity 0.82 (standard error 0.07), both clear at the 1% level, with an R squared of 0.45 over 3,455 positive partner-years and 193 partners (gravity-coefficients).

The fit is visible partner by partner. In 2024 the model explains 45% of the variation in log exports across 157 partners, with 34 partners more than ten times above their prediction and 30 more than ten times below (gravity-predicted-vs-observed). Distance alone explains 11% of the spread in Senegal's 2024 exports, and the five nearest partners, Gambia, Guinea-Bissau, Mauritania, Cabo Verde and Guinea, are all West African (gravity-distance-scatter). ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports, which is gravity at work (gravity-distance-scatter).

[[chart:gravity-coefficients]]

[[chart:gravity-predicted-vs-observed]]

[[chart:gravity-distance-scatter]]

## Our regression in plain English: OLS first, PPML as the check

**The headline is OLS, her Problem Set 1 template. Size and distance work as gravity predicts, and on top of them a land border multiplies exports about 9.5 times and WAEMU membership about 4.9 times. PPML, the robustness check, keeps every sign and the border and WAEMU effects but gives a flatter distance effect of -0.61** (gravity-coefficients).

Each coefficient in one line, with the PPML estimate in brackets (gravity-coefficients).

1. **Log partner GDP, 0.82 (PPML 0.72).** A partner with 10% more GDP buys about 8.2% more from Senegal. Exports scale almost one for one with partner size. Statistically clear (gravity-coefficients).
2. **Log distance, -1.17 (PPML -0.61).** A partner 10% farther from Dakar buys about 10.5% less. Doubling the distance cuts exports by about 55% (PPML about 35%). Clear in OLS, borderline in PPML (p = 0.06) (gravity-coefficients).
3. **Land border, 2.25 (PPML 2.48).** A land neighbour buys about 9.5 times (PPML 11.9 times) what its GDP, distance and bloc membership predict. Clear in both, but only five neighbours carry it (gravity-coefficients).
4. **France, the former colonial power, 2.30 (PPML 0.41).** France buys about 10 times (PPML 1.5 times) what its size and distance predict. One partner carries this estimate, so it is really a France effect, and its standard error is heteroskedasticity-robust rather than clustered (gravity-coefficients).
5. **ECOWAS member, 2.62 (PPML 0.72).** An ECOWAS partner buys about 13.7 times what its size and distance predict in OLS. In PPML the effect is 2.0 times and not distinguishable from zero (p = 0.14), because the dollar-weighted estimator gives the near-market premium to the border and WAEMU dummies instead (gravity-coefficients).
6. **WAEMU member, which also means the CFA franc, 1.60 (PPML 1.61).** A WAEMU partner buys about 4.9 times (PPML 5.0 times) more on top of the ECOWAS effect. Clear in both. For Senegal every WAEMU partner uses the CFA franc and no other partner does, so one dummy carries both "same customs and monetary union" and "common currency". ECOWAS plus WAEMU together: 68 times in OLS, 10 times in PPML (gravity-coefficients).
7. **French language: not estimated.** No approved file lists official languages, so this coefficient waits on the CEPII Gravity dataset (pending clearance) (gravity-coefficients).
8. **Year effects**, one per year, absorb Senegal's own GDP and world shocks, which is why exporter GDP does not appear (gravity-coefficients).

### Robustness: the PPML check

PPML (Poisson pseudo-maximum likelihood) estimates exports in levels, so it keeps the 907 partner-years with zero exports, 20.8% of the 4,362 in the sample, which OLS in logs must drop, and it weights large flows more (gravity-coefficients). On the same regressors and the same 2003 to 2024 sample, with 201 partners, it gives GDP 0.72, distance -0.61, border 2.48, France 0.41, ECOWAS 0.72 and WAEMU 1.61, with a squared correlation of fitted and actual exports of 0.61 (gravity-coefficients). It agrees with OLS on the signs and on the size of the border and WAEMU effects, but it attributes more of the near-market pattern to the border and WAEMU dummies and less to distance itself, so its distance coefficient is flatter and only borderline. The France and ECOWAS effects also shrink under PPML, because they are large in log points for many small flows but small in dollars (gravity-coefficients).

## Year by year, and against the class benchmarks

With size and distance only, the specification closest to her slide, Senegal's pooled distance elasticity is -2.37 (GDP 0.77, R squared 0.39) and ranges from -2.85 in 2015 to -1.86 in 2008 year by year (gravity-distance-elasticity-by-year). That is steeper than both of her world-sample estimates, -1.12 for 2000 and -1.46 for 2024 (class slide 8), and about 5.2 times Feyrer's Suez Canal sea-distance estimate of -0.46 (slide 27) (gravity-distance-elasticity-by-year). Adding the border and bloc dummies moves the yearly average from -2.41 to -1.23, because part of what looks like distance is really the West African neighbourhood (gravity-distance-elasticity-by-year). The full OLS elasticity of -1.17 sits between her two numbers and is about 2.5 times Feyrer's, and our GDP elasticity of 0.82 is a little below her 0.98 and 1.00 (gravity-coefficients). Feyrer's number is a lower bound on the distance effect, because the canal closure isolates sea distance alone, while ours bundles every cost that rises with distance (class, Oct 27, config/class_links.json).

[[chart:gravity-distance-elasticity-by-year]]

## Who buys more than gravity predicts?

The exceptions are single commodities sold to a few distant buyers. Over 2020 to 2024, relative to size and distance alone, Senegal sold 403 times what the model predicts to Australia (98% of it gold, HS 71), 185 times to India (76% inorganic chemicals, HS 28), 93 times to the United Arab Emirates (96% gold) and 68 times to Switzerland (95% gold) (gravity-partner-residuals). Those gaps survive every dummy. The West African gaps do not: Mali falls from 86 times to 1.5 times, Côte d'Ivoire from 17.6 to 1.5 and Burkina Faso from 14.3 to 1.3 once the border and bloc dummies are in (gravity-partner-residuals). In 2024, the first oil year, China sits 64.0 times above its prediction, 57% of it fuels (HS 27), and India 119.0 times, 67% of it inorganic chemicals, while Mali is at 1.6 times (gravity-predicted-vs-observed).

[[chart:gravity-partner-residuals]]

## Distance bites harder for West African exporters

The same size-and-distance OLS with each peer as the exporter gives distance elasticities of -2.65 for Côte d'Ivoire, -2.37 for Senegal, -2.32 for Ghana and -1.56 for Mali (gravity-peer-distance-elasticity). All four are steeper than her world-sample estimate of -1.46 for 2024, so distance matters more for these West African exporters than in the world average (gravity-peer-distance-elasticity). No index is involved here, so there is no global or regional rank to report. Among the four exporters, Senegal's distance elasticity is the 2nd steepest of 4, behind Côte d'Ivoire (gravity-peer-distance-elasticity). Two coordinate issues sit under the peer bars: Côte d'Ivoire's World Bank point is labelled Yamoussoukro but sits at Abidjan, and Mali's point sits 115 km from Bamako. The CEPII distances would settle both (pending clearance) (gravity-peer-distance-elasticity).

[[chart:gravity-peer-distance-elasticity]]

## Data and limits

- **Trade data.** CEPII BACI HS02, Senegal's goods exports by partner, FOB, reconciled from both partners' customs reports. Against WDI's balance-of-payments goods series for 2003 to 2023, BACI's exports run close (median gap plus 6%), while its imports run 31% to 56% above WDI and are not used here (gravity-coefficients). 2003 is the first complete BACI year for Senegal. 2024 is the least complete BACI year and the year crude oil exports took off, at 919 million US$ against at most 34 million a year in 2003 to 2023 (gravity-coefficients).
- **Sample.** Every country that appears as a BACI importer in a year is a potential partner that year: 201 partners, 4,362 partner-years, 907 of them zeros (20.8%). Partners without World Bank coordinates or WDI GDP are dropped. They carry 0.19% of Senegal's exports. Only 14 partners lack capital coordinates, 0.15% of Senegal's trade, because the World Bank list gives coordinates for Hong Kong, Israel and Macao even though it leaves their capital name blank (gravity-coefficients).
- **Distances (pending clearance).** Great-circle distance between Dakar and the partner capital from World Bank coordinates, the fallback while the CEPII Gravity dataset waits for clearance. If CEPII is cleared, the distances are swapped in and a French-language dummy added (gravity-coefficients). Two coordinate caveats: Mali's World Bank point sits 115 km from Bamako, and Côte d'Ivoire's point is labelled Yamoussoukro but sits at Abidjan (gravity-peer-distance-elasticity).
- **Dummies.** The land border covers Mauritania, Mali, Guinea, Guinea-Bissau and The Gambia. ECOWAS membership is as it stood in 2003 to 2024, 14 partners, and it matches the WTO's list of the 15 members in its 2017 Trade Policy Review of the WAEMU members (footnote 14): Burkina Faso, Mali and Niger left only on 29 January 2025, outside the sample, and Guinea is a member although the DESTA database omits it. DESTA's list of treaties (entry 367_1) records Mauritania's withdrawal from ECOWAS in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample, and the WTO list omits it too. WAEMU has 7 partners. The border and France dummies rest on the World Bank and WTO documents listed under the table, and the bloc dummies on the WTO RTA database and the BCEAO, cross-checked with DESTA (gravity-coefficients).
- **Standard errors** are clustered by partner, since each partner appears up to 22 times. France is one partner, so its row uses heteroskedasticity-robust errors. Only five neighbours carry the border coefficient. Table cells without a significance star show the p-value (gravity-coefficients).
- **Percent effects.** The GDP and distance sentences use one exact formula, 1.1 to the power of the unrounded coefficient, minus 1. The GDP coefficient 0.8222 gives 8.2% and the distance coefficient -1.1659 gives -10.5%. From the rounded 0.82 the same formula gives 8.1%, which is why the text says 8.2% (gravity-coefficients).
- **No importer fixed effects.** With one exporter they would absorb distance and every partner-level variable, so the problem set's second step, swapping GDPs for country dummies, cannot be run here (gravity-predicted-vs-observed).
