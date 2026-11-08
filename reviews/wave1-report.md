# Wave 1 Report (Nov 7 2026): read this for GATE 1

All 10 Wave 1 tasks finished in the cloud session (T1.5 paused once at the usage limit and resumed). Full agent reports are in `reviews/wave1/`. Candidate AI-CHECKS entries (24 in total) are in `reviews/ai-checks/`, each waiting for your "Our take".

## What we have now

| Task | Result | Key finding |
|---|---|---|
| T1.1 Macro and governance | 17 clean files, all economies, 2000-2025 | World Bank poverty line is now $3.00 (not $2.15). WGI dropped its percentile rank. Senegal is missing from LPI 2023 (latest 2018: rank 141 of 160). B-READY 2025 covers Senegal |
| T1.2 Trade (BACI) | 229M rows processed, 2002-2024, all checks tie out | Crude oil exports: $17.5M (2023) to $918.6M (2024). Fuels 19% to 31% of exports. Comtrade 2025: crude $2.6B. BACI imports run 31-56% above WDI |
| T1.3 Value chains | TiVA 2025 covers Senegal 1995-2022 (also CIV, not GHA or MLI) | Sources disagree on upstream vs downstream. OECD-based says downstream, Eora-based says upstream. Eora badly undercounts West African exports |
| T1.4 FDI | Flows 1990-2025, stock by source 2009-2024, greenfield vs M&A | Since 2019 FDI is mostly parent-company loans for oil and gas (88% of 2023 inflows). France's share fell from 45% to 15%. 2023 inflows 13.7% of GDP, about 12th in the world |
| T1.5 Policy | Tariffs, agreements, NTMs, blocs, BCEAO national data | MFN applied average 12.0%, same as all ECOWAS peers (common tariff). AES left ECOWAS 29 Jan 2025. AfCFTA ratified but not yet trading. AGOA through 2028 |
| T1.6 Country profile | 80 claims, all checked against saved quotes | Real income per person in 2025 only 37% above 1960. Bottom in 1994, back above 1960 only in 2010. End-2023 debt revised from 79.5% to 111% of GDP |
| T1.7 Trade policy brief | Section 7 in plain English, 16 approved sources | Sangomar first oil 11 Jun 2024 (BCEAO). 28 BITs signed, 16 in force (2017 count) |
| T1.8 Case study scoping (Fable) | Option A recommended, 4.4 vs 2.9 out of 5 | Real exchange rate up about 8% (2022-25) but inflation below the euro area, so it's not the classic Dutch disease channel. The first risk is fiscal |
| T1.9 Class links | 38 links from your notes, every section covered | Problem Set 1 Q2 is her own gravity regression template |
| T1.10 Website skeleton | Builds and passes 180 render checks | The build stops if any chart misses a label, unit, source or takeaway |

## GATE 1: decisions for you

Each one has a recommendation. Reply with "approve all" or change any number.

1. **Case study topic.** Recommend **Option A: oil and gas under the CFA peg, framed as "early evidence and the risks to watch."** Send both options to the group in Packet 1 with this recommendation.
2. **Value chains source.** Recommend **TiVA 2025** for Senegal and Côte d'Ivoire, Eora with a warning for Ghana and Mali, and a short "the sources disagree" box on the site.
3. **GDP basis for "% of GDP".** Recommend **World Bank WDI everywhere**, with a footnote that UNCTAD uses a larger GDP for Senegal since 2019.
4. **FDI 2025.** Recommend showing it, **marked preliminary** (the $37M collapse is unexplained).
5. **Trade totals.** Recommend **WDI for openness and the trade balance**, BACI for product mix, partners, comparative advantage and gravity. Start Senegal series in **2003** (2002 is incomplete).
6. **Poverty line.** Recommend showing **$3.00 as the main line and $2.15 as her guideline line**, clearly labeled, never mixed in one chart. Ask her which she prefers (it's in the email).
7. **Business climate.** Recommend **B-READY 2025** as the main measure, with the Doing Business 2020 rank (123 of 190) as old context plus the note that the World Bank discontinued it.
8. **Gravity distances.** Recommend asking Ramondo to clear the **CEPII Gravity dataset** (her own gravity slides cite CEPII data). Fallback: World Bank capital coordinates, dropping 17 tiny partners (under 1% of trade).
9. **Sources not on the approved list.** Recommend asking Ramondo to clear **official treaty and government texts used only for dates and legal status**: the ECOWAS Commission, the African Union and AfCFTA Secretariat, USTR and the Federal Register (AGOA), and Senegal's Journal officiel (SEZ law, via FAOLEX). Drop the WCO table (use WITS section names) and Natural Earth (used only as a check). The Penn World Tables and TI CPI files came from approved publishers' download hosts (dataverse.nl, transparencycdn.org), so add those two hosts to the validator's approved domains.
10. **Election details** (vote shares, seats, party names) exist only in news and Wikipedia. Recommend **leaving them off** the site.
11. **Class dates to confirm.** Six classes weren't recorded, so the class-linker inferred these: gravity on **Oct 27**, intertemporal trade on **Oct 8**, the Tohoku reading on **Oct 20** and Fort reading on **Oct 22** (could be swapped).

## Things to do by hand on your Mac (all optional except the first)

1. **Investment treaties (needed for rubric 7.5).** Open https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal, save the page as `data/raw/unctad_iia/senegal_iia_navigator.html`, and tell Claude Code to run `scripts/t15_policy/clean_unctad_iia.py`.
2. **ANSD** (ansd.sn) was unreachable from the cloud. If it opens on your Mac, the monthly foreign trade notes for 2024-2025 would let us chart the month-by-month oil ramp-up.
3. **IMF pages** returned "Access Denied" to the cloud. Optional saves: press releases 25/77 and 25/282, and the Woodside v. Senegal case page on UNCTAD.
4. **UN Comtrade key:** only needed later if the case study wants 2025 product-by-partner detail.

## Notes

- **The safety system blocked two automated attempts, and nothing was used from either.** T1.7 tried to re-check refused pages using browser-like request headers. T1.5 tried to query a portal's backend API. Both agents stopped and moved on.
- **Usage:** Wave 1 used about 4.8 million agent tokens and hit your plan's 5-hour limit once. Later waves should run fewer agents at a time.
- **Housekeeping done during the merge:**
  - Combined all manifest parts into `data/MANIFEST.csv` (581 files, all present).
  - Fixed the chart validator's date check.
  - Added optional chart fields to `charts/SCHEMA.md`.
  - Wrote `requirements.txt`.
  - Kept the big downloads (BACI 2.0 GB, World Bank GVC 2.8 GB) out of git. Their URLs and checksums are in the manifest.
