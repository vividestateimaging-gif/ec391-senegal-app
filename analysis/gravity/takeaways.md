# Gravity: takeaways (section id `gravity`, shown on the section 3 page)

Rubric rows: **3.7** (Does trade follow gravity? our regression) and the checklist's extra gravity row (gravity regression, OLS plus PPML, with plain-English results).
Charts: `gravity-coefficients`, `gravity-predicted-vs-observed`, `gravity-distance-scatter`, `gravity-distance-elasticity-by-year`, `gravity-partner-residuals`, `gravity-peer-distance-elasticity`.
Every number below is computed by `analysis/gravity/gravity.py` and copied from `analysis/gravity/results.md` (auto-generated) or from the takeaway of the chart cited in brackets, which the same script writes. Checked number by number against the final run on 2026-11-08 (second review round). Re-run on 2026-11-24 after a wording-only change to the chart notes: every number is identical. Re-run on 2026-11-25 after the chart notes were changed to compute their last typed figures (the BACI vs WDI gaps, Mali's coordinate offset, the clustering count and the lecture and ECOWAS exit dates): every regression number is identical, and the figures the notes quote are in the "Data checks" section of `results.md`. Every chart carries `pending_clearance: ["G1.8"]` because distances use the World Bank capital fallback until Ramondo clears the CEPII Gravity dataset.

## 3.7 Does Senegal's trade follow gravity?

Yes. In her Problem Set 1 Q2 template (OLS of log exports on log partner GDP, log distance and the dummies, pooled 2003 to 2024 with year effects), a partner with 10% more GDP buys 8.2% more from Senegal and a partner 10% farther from Dakar buys 10.5% less. The distance elasticity is -1.17 (clustered SE 0.34) and the GDP elasticity 0.82 (SE 0.07), both clear at the 1% level, with R squared 0.45 over 3,455 positive partner-years and 193 partners [gravity-coefficients].

The fit is visible partner by partner. In 2024 the model explains 45% of the variation in log exports across 157 partners, and the five nearest partners (Gambia, Guinea-Bissau, Mauritania, Cabo Verde, Guinea) are all West African [gravity-predicted-vs-observed, gravity-distance-scatter]. ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports, which is gravity at work [gravity-distance-scatter].

The exceptions are single commodities sold to a few distant buyers. Over 2020 to 2024, Senegal sold 403 times what size and distance predict to Australia (98% gold, HS 71), 185 times to India (76% inorganic chemicals, HS 28), 93 times to the United Arab Emirates (96% gold) and 68 times to Switzerland (95% gold). Those gaps survive every dummy. The West African gaps do not: Mali falls from 86 times to 1.5 times, Côte d'Ivoire from 17.6 to 1.5 and Burkina Faso from 14.3 to 1.3 once the border and bloc dummies are in [gravity-partner-residuals].

## Gravity regression (OLS plus PPML) with plain-English results

Two estimators, same regressors, same 2003 to 2024 sample [gravity-coefficients]:

- **OLS, her template** (log exports, 3,455 positive flows, 193 partners, year effects, SEs clustered by partner): GDP 0.82, distance -1.17, border 2.25, France 2.30, ECOWAS 2.62, WAEMU 1.60. R squared 0.45.
- **PPML, robustness** (exports in levels, all 4,362 partner-years including the 907 zeros, 201 partners): GDP 0.72, distance -0.61 (p = 0.06), border 2.48, France 0.41, ECOWAS 0.72 (p = 0.14), WAEMU 1.61. Squared correlation of fitted and actual exports 0.61.
- **OLS, size and distance only** (comparable to her slide 8): GDP 0.77, distance -2.37, R squared 0.39.

PPML weights large flows more and keeps the 20.8% of partner-years with zero exports. It agrees with OLS on the signs and on the size of the border and WAEMU effects, but it attributes more of the near-market pattern to the border and WAEMU dummies and less to distance itself, so its distance coefficient is flatter and only borderline. The France and ECOWAS effects also shrink under PPML, because they are large in log points for many small flows but small in dollars.

### Every coefficient in one plain-English line (full OLS, PPML in brackets)

1. **Log partner GDP, 0.82 (PPML 0.72).** A partner with 10% more GDP buys about 8.2% more from Senegal. Exports scale almost one for one with partner size. Statistically clear.
2. **Log distance, -1.17 (PPML -0.61).** A partner 10% farther from Dakar buys about 10.5% less. Doubling the distance cuts exports by about 55% (PPML: about 35%). Clear in OLS, borderline in PPML (p = 0.06).
3. **Land border, 2.25 (PPML 2.48).** A land neighbour buys about 9.5 times (PPML 11.9 times) what its GDP, distance and bloc membership predict. Clear in both, but only five neighbours carry it.
4. **France, former colonial power, 2.30 (PPML 0.41).** France buys about 10 times (PPML 1.5 times) what its size and distance predict. One partner carries this estimate, so it is really a France effect, and its standard error is HC1 rather than clustered.
5. **ECOWAS member, 2.62 (PPML 0.72).** An ECOWAS partner buys about 13.7 times what its size and distance predict in OLS. In PPML the effect is 2.0 times and not distinguishable from zero (p = 0.14), because the dollar-weighted estimator gives the near-market premium to the border and WAEMU dummies instead.
6. **WAEMU member, also the CFA franc, 1.60 (PPML 1.61).** A WAEMU partner buys about 4.9 times (PPML 5.0 times) more on top of the ECOWAS effect. Clear in both. For Senegal every WAEMU partner uses the CFA franc and no other partner does, so one dummy carries both "same customs and monetary union" and "common currency". ECOWAS plus WAEMU together: 68 times in OLS, 10 times in PPML.
7. **French language: not estimated.** No approved file lists official languages, so this coefficient waits on the CEPII Gravity dataset, pending the professor's approval. See "No data" below.
8. **Year effects** (one per year) absorb Senegal's own GDP and world shocks, which is why exporter GDP does not appear.

### How this compares with class

- Her slide 8 world-sample estimates are -1.12 (2000) and -1.46 (2024) for distance, with importer GDP elasticities of 0.98 and 1.00. Our full-OLS distance elasticity of -1.17 sits between her two numbers and our GDP elasticity of 0.82 is a little below hers [gravity-coefficients].
- With size and distance only, the comparable specification, Senegal's distance elasticity is -2.37 pooled and ranges from -2.85 (2015) to -1.86 (2008) year by year, steeper than both of her estimates. Adding the border and bloc dummies moves the yearly average from -2.41 to -1.23, because part of what looks like distance is really the West African neighbourhood [gravity-distance-elasticity-by-year].
- Feyrer's Suez estimate of -0.46 (slide 27) isolates sea distance alone. Our full-OLS elasticity is about 2.5 times that, and the size-and-distance one about 5.2 times. Feyrer's number is a lower bound on the distance effect, ours bundles every cost that rises with distance.
- Peers, same size-and-distance OLS with each country as exporter: Côte d'Ivoire -2.65, Senegal -2.37, Ghana -2.32, Mali -1.56. All four are steeper than her -1.46 for 2024, so distance matters more for these West African exporters than in the world average [gravity-peer-distance-elasticity].

### Ranks

No index is involved in this section, so there is no global or Sub-Saharan Africa rank to report. Among the four West African exporters we ran, Senegal's distance elasticity is the 2nd steepest of 4 (Côte d'Ivoire is steeper) [gravity-peer-distance-elasticity].

## Data notes and limits (also in every chart footnote)

- **Trade data.** BACI HS02 V202601, Senegal's goods exports by partner, FOB, mirror-reconciled. Against WDI's balance-of-payments goods series (BX.GSR.MRCH.CD and BM.GSR.MRCH.CD, 2003 to 2023), BACI's exports run close (median gap plus 6%) and its imports are 31% to 56% above, so imports are not used here. Against WDI's merchandise series (TX.VAL.MRCH.CD.WT and TM.VAL.MRCH.CD.WT, 2003 to 2024) the gaps are plus 8% and 13% to 39%, which is why the notes name the series. 2003 is the first complete BACI year for Senegal. 2024 is the least complete BACI year and the year crude oil exports took off: 919 million US$ of crude (HS 2709), against at most 34 million a year in 2003 to 2023, when BACI records small crude exports in 19 of 21 years. That is why China sits 64 times above its 2024 prediction (57% of it fuels, HS 27).
- **Sample.** Every country that appears as a BACI importer in a year is a potential partner that year. 201 partners, 4,362 partner-years, 907 zeros (20.8%). Partners without World Bank coordinates or WDI GDP are dropped. They carry 0.19% of Senegal's exports (largest: Other Asia nes 0.11%, Gibraltar 0.05%, from the sample line of `results.md`). Hong Kong, Israel and Macao stay in the sample: the World Bank list leaves their capital name blank but gives coordinates for all three, so the first data pull's count of 17 partners without coordinates (0.88% of trade), which included them, overstated the gap. The true gap is 14 partners and 0.15% of Senegal's 2002-2024 trade (see `reviews/ai-checks/T2.4.md` and `analysis/gravity/check_capitals.py`).
- **Distances (a fallback, pending the professor's approval of the CEPII Gravity dataset).** Great-circle distance between Dakar and the partner capital from World Bank coordinates. Mali's World Bank point sits 115 km from Bamako and Côte d'Ivoire's point is labelled Yamoussoukro but sits at Abidjan. Swap to CEPII distances if Ramondo clears them.
- **Dummies.** Border from the World Bank country overview and WTO TPR 2003 (via `research/profile-brief.md`). France from the World Bank CPF FY20-24 (p. 9) and IEG 2006 (p. 15), both say "independence from France in 1960". ECOWAS and WAEMU from the WTO RTA database and BCEAO via `config/peers.json`, cross-checked with DESTA v2.3. The mapping is in `analysis/gravity/dummies.json`.
- **ECOWAS fix.** Membership is as it stood in 2003 to 2024: Burkina Faso, Mali and Niger left only on 29 Jan 2025 (outside the sample), Guinea is a member although DESTA omits it, and Mauritania is out because it withdrew before 2003 (DESTA's withdrawal file, which is not in `data/clean/`, so the notes give no year). 14 ECOWAS partners, 7 WAEMU partners.
- **Standard errors.** Clustered by partner (each partner appears up to 22 times). France is one partner, so its row uses HC1. Only five neighbours carry the border coefficient.
- **No importer fixed effects.** With one exporter they would absorb distance and every partner-level variable, so her problem set's second step (swap GDPs for country dummies) cannot be run here.

## No data

- **French-language dummy:** no data. No approved file carries official languages, and the rules forbid coding it from memory. It waits on CEPII Gravity `comlang_off`, pending the professor's approval.
- **Common currency separate from WAEMU:** not identifiable. The two columns are identical for Senegal, so one coefficient carries both.

## Requests for data-puller (when Ramondo approves the CEPII Gravity dataset)

- CEPII Gravity dataset: for all SEN pairs (and CIV, GHA, MLI as exporters) 2003 to 2024, variables `dist`, `distcap`, `distw`, `contig`, `comlang_off`, `comlang_ethno`, `col45`, `col_dep_ever`, `comcol`, `comcur`, `rta`. Then re-run `gravity.py` with CEPII distances and add the language dummy.
