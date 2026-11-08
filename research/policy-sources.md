# Policy and national sources: research notes (T1.5)

Written by T1.5 (data-puller, Wave 1) on 2026-11-07. Every fact below comes from a file saved in `data/raw/` and listed in `data/manifest/T1.5.csv`. Numbers for the site must still be computed in `analysis/` from the clean files. The figures here are leads for T2.8 (trade policy), T2.9 (case study) and T3.2 (policy page).

T1.7's brief (`research/policy-brief.md`) covers the 2017 WTO Trade Policy Review in depth. These notes add what T1.5 found and flag where the two agree or differ.

Status labels used below: **approved** means the source is on the Approved list in `SOURCES.md`. **official, needs clearance** means a government or treaty body that is not on that list (see the report for each one).

---

## 1. Tariffs (rubric 7.1)

Source: WTO, ITC and UNCTAD, World Tariff Profiles 2026 (approved: WTO tariff data). Country profiles and all-member summary tables. Clean file: `data/clean/policy_tariffs.csv`.

- **Senegal applies the ECOWAS common external tariff.** Its 2025 MFN applied simple average is 12.0% (agriculture 15.7%, non-agriculture 11.5%). Côte d'Ivoire, Ghana, Mali and every other ECOWAS/WAEMU member in the file show the same 12.0 / 15.7 / 11.5 and the same duty bands. The CET makes applied tariffs identical across the bloc. ([SN profile](https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf))
- **Differences between peers come from bound rates and import mix, not applied rates.** Trade-weighted averages: Senegal 9.2%, Côte d'Ivoire 8.3%, Ghana 10.0%, Mali 10.4%. Bound rates: Senegal binds 100% of lines at an average of 30.0% (maximum 30). Ghana binds only 14.9% of lines (average 91.9%), Côte d'Ivoire 33.6% (average 11.2%), Mali 40.0% (average 29.1%).
- **Peaks.** The top CET band is 35%. 38.6% of Senegal's HS6 subheadings carry applied duties above 15% (the WTO's "international peak" line). No line is above three times the national average. Duty-free lines: 1.7%.
- **Applied above bound.** Senegal's highest bound rate is 30% and its binding coverage is 100%, yet 10.8% of its agricultural subheadings and 0.5% of non-agricultural ones sit in the 25 to 50% applied band, which under the CET means 35%. So those lines are applied above Senegal's WTO ceiling. T1.7 found the same point in the 2017 WTO review (115 tariff lines, [W2 ¶3.19] in its brief). Two independent sources agree.
- **By product group** (applied average, 2025): highest for live animals and meat (21.5%), beverages and tobacco (20.5%), clothing (20.0%). Lowest for cotton (5.0%), mechanical machinery (6.2%), chemicals (7.1%) and petroleum (7.7%).
- **Duties Senegal's exporters face** (WTP Part B): top non-agricultural market is Mali (US$1,315 million in 2023, 100% duty-free). China is the top agricultural market (US$302 million in 2024, 99.6% of value duty-free despite a 14.9% MFN weighted average, so preferences matter).
- **Sanity-check ranks** (computed by T1.5 for this note only, ties counted with the "min" method, 1 = highest): applied simple average 12.0% ranks 24th of 132 economies and 14th of 36 in Sub-Saharan Africa, tied with 14 other economies. The analyst should recompute in `analysis/s7/`.
- **Time series.** WDI (approved) carries WITS/TRAINS tariff series for all economies, Senegal 2001 to 2022 (`data/clean/policy_tariffs_wdi.csv`). Trap for the analyst: WDI's "applied, simple mean" for Senegal (about 13%) is above its "MFN, simple mean" (about 12%). WITS averages "applied" over traded partner-product pairs, so the two are not directly comparable. Use the MFN series or the WTO profiles for the headline.
- **Trade taxes in revenue.** WDI GC.TAX.IMPT.ZS: customs and other import duties were 12.9% to 15.6% of tax revenue in 2015 to 2023.
- **Not covered here.** Other duties and charges collected on top of the CET (statistical fee, community levies) are not in the MFN averages. T1.7's 2017 WTO review files describe them.

## 2. Agreements and integration stage (rubric 7.2, 7.3)

Sources: DESTA v2.3 (approved), WTO RTA database (WTO, approved for tariffs, here used for agreement records), BCEAO (approved). Clean files: `data/clean/policy_agreements.csv`, `data/clean/policy_agreements_dyads_sen.csv`.

| Agreement | Type (WTO / DESTA) | Signed | In force | Scope (DESTA) | DESTA depth (0-7) | Status |
|---|---|---|---|---|---|---|
| WAEMU (UEMOA) | Customs union | 10 Jan 1994 | Treaty 1 Aug 1994, customs union 1 Jan 2000 | Goods only | 3 | In force |
| ECOWAS (revised treaty) | Customs union | 24 Jul 1993 | 23 Aug 1995 (WTO). DESTA says 1993 | Goods only | 2 | In force. Burkina Faso, Mali and Niger left 29 Jan 2025 |
| AfCFTA | Free trade area | 21 Mar 2018 | 30 May 2019 | Goods + services + investment | 5 (derived, see below) | In force. Senegal not yet trading under it |
| EU-West Africa EPA | Region-region | Initialled 30 Jun 2014 | Not in force | n.a. | not coded | WTO: early announcement |
| Lomé I to IV, Yaoundé I and II, Cotonou | Partial scope | 1963 to 2000 | various | mostly goods | 0 to 3 | Lomé I to III and Yaoundé inactive (WTO) |
| UDAO 1959, UDEAO 1966, CEAO 1973 | Historical West African customs arrangements | | | | | Superseded |

- **AfCFTA depth.** DESTA publishes no depth index for AfCFTA. T1.5 applied DESTA's own published rule to DESTA's own coding of the AfCFTA text. The rule reproduces all 692 published depth values exactly before it is applied. Result: 5 of 7 (full FTA, standards, investment, services, intellectual property, no procurement, no competition chapter in the 2018 text). Flagged in the file as derived, not an official DESTA value.
- **Integration stage.** WAEMU is a customs union and a monetary union (CFA franc, BCEAO). ECOWAS is a customs union for goods (notified under GATT Art. XXIV). AfCFTA is a free trade area. T1.7's brief has the CET start date (1 Jan 2015) from the WTO review.

## 3. Bloc facts (rubric 7.3) and config/peers.json

Clean file: `data/clean/policy_blocs.csv` (each row has a verbatim quote that the build script checks against the saved source).

- **ECOWAS exits.** "The withdrawal of Burkina Faso, the Republic of Mali and the Republic of Niger from ECOWAS has become effective today, 29th January 2025." ([ECOWAS press statement](https://www.ecowas.int/wp-content/uploads/2025/01/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf), official, needs clearance). BCEAO's chronology (approved) gives the same date. Goods from the three states are still treated under the ECOWAS Trade Liberalization Scheme "until further notice". They remain in WAEMU (BCEAO lists the 8 UMOA members on its site as of 7 Nov 2026). They formed the AES on 16 Sep 2023 (BCEAO chronology).
- **Guinea-Bissau** was suspended from all ECOWAS decision-making bodies on 27 Nov 2025 after the coup of 26 Nov 2025 ([MSC communique](https://www.ecowas.int/wp-content/uploads/2025/11/Final-Communique-on-Guinea-Bissau_ENG_251127_220518.pdf)). The 19 Jul 2026 summit still describes a transition, with general elections set for 6 Dec 2026. No lifting was found.
- **Guinea** was suspended after the September 2021 coup. ECOWAS lifted all residual sanctions and fully reintegrated it on 28 Jan 2026 (communique published as an image, OCR transcription saved next to it).
- **ECOWAS today has 12 members** (the ECOWAS site footer also says "12 Member States").
- **Senegal's role.** President Faye took the ECOWAS chair on 19 Jul 2026 ([key decisions](https://www.ecowas.int/key-decisions-of-the-69th-ecowas-summit-of-heads-of-state-and-government-held-on-19-july-2026-in-freetown-sierra-leone/)). Dakar hosted the first ECOWAS-AES ministerial dialogue on 17 Oct 2026.
- **AfCFTA.** AU status list of 22 May 2026: Senegal signed 21 Mar 2018, ratified 12 Mar 2019, deposited 2 Apr 2019. The Agreement "ENTERED INTO FORCE ON 30th MAY 2019" ([AU status list](https://au.int/sites/default/files/treaties/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf)). The AfCFTA Secretariat's September 2026 tracker puts Senegal among the 22 states that adopted their tariff schedule but have not yet domesticated it, so Senegal is **not yet trading under AfCFTA preferences**. Ghana and Nigeria have notified trading. This closes T1.7's gap N2.
- **AGOA.** USTR's notice of 30 Jun 2026 lists Senegal (no. 28) among the 33 countries designated for 2026. Côte d'Ivoire and Ghana are designated. Mali, Niger, Burkina Faso and Guinea are not. AGOA lapsed after 30 Sep 2025, was restored through 31 Dec 2026 (Proclamation 11030, 19 May 2026), and then extended through 31 Dec 2028 by Public Law 119-103 ([Federal Register notice 2026-19191, 18 Sep 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-18/pdf/2026-19191.pdf)). This confirms T1.7's news-based note N1 from an official US source. Note: T1.7's "32 countries eligible" is the 2024 count. It is 33 for 2026 (Gabon re-designated).
- **WTO.** Senegal has been a WTO member since 1 Jan 1995 and a GATT member since 27 Sep 1963 (WTO member page).

## 4. Non-tariff measures (rubric 7.4)

Source: UNCTAD TRAINS data as published on WITS (approved). Clean file: `data/clean/policy_ntm.csv`.

- **Latest inventory on WITS is old.** Senegal 2012, Côte d'Ivoire 2012, Ghana 2014. Mali has no WITS NTM page.
- **Counts by chapter, Senegal 2012:** SPS (A) 1,286, TBT (B) 103, pre-shipment inspection and formalities (C) 729, licences, quotas and prohibitions (E) 21, para-tariff charges (F) 9, export measures (P) 427. Counts are as listed on the WITS availability page (product-measure records), so compare them across countries with care.
- **Coverage.** 48.3% of Senegal's import value and 28.8% of product lines face at least one NTM. Côte d'Ivoire: 21.9% and 18.7%. Ghana: 51.3% and 41.3%. In Senegal, 99.9% to 100% of import value is covered for animal products, fuels and vegetable products.
- **Possible newer data.** The UNCTAD TRAINS portal may hold a 2021 Senegal inventory. T1.5 could not use it (see the report). Cayden can check https://trainsonline.unctad.org in a browser.

## 5. Investment treaties (rubric 7.5)

- The UNCTAD IIA Navigator blocks automated access, so no treaty list was saved. `data/clean/policy_bits.csv` has headers only. The manual step and a ready parser are in `data/raw/unctad_iia/README.md`.
- Until then, the only approved count is the 2017 WTO review figure in T1.7's brief: 28 BITs signed, 16 in force [W2 ¶2.28].

## 6. Special economic zones (rubric 7.6)

Sources: Journal officiel texts via FAOLEX and the AfCFTA Council of Ministers (official, need clearance). T1.7 has the WTO review's account (Diass zone created May 2017).

- **Loi n° 2017-06 of 6 Jan 2017** sets the SEZ framework. Its preamble ties SEZs to the Plan Sénégal Emergent goal of a regional logistics and industrial hub, to attract foreign investors and raise exports. It replaced the 2007 integrated SEZ (ZESI) law, which "peine à connaître un déploiement effectif" eight years on.
- **Loi n° 2017-07** sets the incentives. Approved firms import goods and equipment free of duties and taxes collected at the border, except community levies. They pay corporate income tax at 15% and an extra 3% tax on turnover sold inside Senegal's customs territory. Approval can be withdrawn if a firm misses the export threshold. Hydrocarbon trading and processing, banking and telecom operators are excluded unless purely export-oriented. Labour rules are looser (repeat fixed-term contracts up to 5 years, no prior approval for economic dismissals).
- **AfCFTA rule.** Ministerial Regulations 1/2023: SEZ goods count as originating, and get AfCFTA preferences, only if they meet the AfCFTA rules of origin.
- **Gap.** No approved or official source saved here names today's zones (for example Diamniadio) or measures investment in them. APIX (the national investment agency) and the decrees creating each zone are the official sources. News reports with investment totals are not approved.

## 7. National data for the case study (rubric 9)

Sources: BCEAO (approved), IMF (approved). Clean files: `data/clean/policy_national_bceao.csv`, `data/clean/policy_case_facts.csv`.

- **Oil and gas start dates.** Sangomar first oil on 11 June 2024 and the first Grand Tortue Ahmeyim well opened on 31 Dec 2024 (BCEAO, BOP 2024 report, box 3). BCEAO's chronology gives the same Sangomar date.
- **2024 crude exports.** 16.4 million barrels worth an estimated 472.0 billion FCFA. China took 65.0% of the volume, then Italy 16.2%, the Netherlands 9.0% and Spain 8.3%.
- **Export structure** (BCEAO table 4, billion FCFA): petroleum products 692.4 in 2023 and 1,285.8 in 2024, out of total unadjusted exports of 3,223.9 and 3,938.3. Exports to China rose from 135.7 to 455.0. The trade deficit fell from 17.2% to 12.0% of GDP and the current account deficit from 19.8% to 11.3% of GDP.
- **Inflation** (BCEAO bulletin, Sep 2026): 5.9% (2023), 0.8% (2024), 1.4% (2025), 1.0% year on year in Sep 2026. No inflation surge after oil started. Useful for the Dutch disease test under the peg.
- **IMF (Sep 2026).** Real GDP grew 6.7% in 2025 "as oil production entered its first full year", but non-hydrocarbon growth eased to 2.2%. The fiscal deficit fell from 13.4% of GDP (2024) to 6.4% (2025). Staff-level agreement on a US$2.2 billion ECF, conditional on resolving the misreporting case. The IMF's Dec 2023 report (CR 23/435) expected oil production delays and predates the misreporting findings, so do not use its fiscal tables without that warning.
- **Not reachable.** ANSD (ansd.sn) and BCEAO's EDEN database were refused by the network, so monthly oil and gas production volumes are not in this pull. News reports cite Ministry of Energy monthly figures (not approved).

## 8. Recent restrictions and controversies (rubric 7.7)

- **Groundnut seed export restriction, Q4 2024.** BCEAO's BOP 2024 report (approved) says export restrictions on groundnut seeds were applied in the last quarter of 2024, shifting sales toward crude groundnut oil. This gives an approved source for part of T1.7's note N8.
- **US claim on poultry.** USTR (29 Apr 2026) says "Senegal maintains an unjustified ban on U.S. exports of uncooked poultry". This is USTR's wording, so attribute it.
- **ECOWAS warns members.** The 19 Jul 2026 summit said "the proliferation of bilateral trade agreements by individual Member States risks undermining the ECOWAS Customs Union."
- **AES exit and trade.** The ETLS treatment of goods from Mali, Burkina Faso and Niger continues "until further notice". Mali was Senegal's largest single export market in 2024 (842.6 billion FCFA, BCEAO table 3).

## 9. Source discrepancies found (for the claim-checker)

1. AfCFTA entry into force: AU status list and WTO say 30 May 2019. The AU treaty web page says 22 May 2019. Use 30 May.
2. ECOWAS revised treaty: DESTA says in force 1993. WTO says 23 Aug 1995. Use the WTO date and say "signed 1993".
3. DESTA v2.3 and the WTO RTA list still show Burkina Faso, Mali and Niger in ECOWAS. DESTA also omits Guinea from ECOWAS. Fix both in any ECOWAS dummy (the dyad file flags the AES pairs).
4. WAEMU treaty date: 10 Jan 1994 in BCEAO and the WTO RTA record, 11 Jan 1994 in the 2017 WTO review (T1.7 found this). Use 10 Jan.
5. WTO trade summary table: "duty-free imports, all products" is 0 for every ECOWAS member while the non-agricultural value is positive. Flagged in the clean file. Do not use it.
6. BCEAO BOP table 1: the 2022 current account (-3,457.1) is 0.3 billion FCFA off the sum of its parts (-3,456.8). The page image confirms the printed values.
7. BCEAO BOP table 3: in 2023 and 2024, Nigeria + Gambia + Guinea exceed the "other ECOWAS" subtotal (2024: 231.1 vs 137.8). Cross-check ECOWAS export totals with BACI or Comtrade before use.
8. WDI applied versus MFN tariff averages (section 1): different bases, not an error, but easy to misread.
