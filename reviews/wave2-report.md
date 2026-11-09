# Wave 2 Report (Mon Nov 9 2026): read this before GATE 2

All 10 Wave 2 tasks are done (T2.1 to T2.9 and the ANSD download). They ran Nov 8 and 9 in queue rounds of up to 3 agents. Seven needed a second attempt after their first run was cut off, and each resumed from its progress file. Then the T2.10 merge checked the sections against each other.

- **142 chart files**, all passing `scripts/validate_charts.py` (142/142).
- **Every rubric row from 1.1 to 9.2 is answered** in an `analysis/<section>/takeaways.md`, plus our extras X1 (gravity) and X2 (Dutch disease). `RUBRIC-CHECKLIST.md` now marks 47 of 55 rows `draft`. The other 8 are `todo` with the reason: 4.5 (optional, no data), G4 and X7 (submission), G6 (AI-CHECKS entries need your "Our take"), X3 to X6 (Waves 4 and 6).
- **82 candidate AI-CHECKS** wait for your "Our take": 57 from Wave 2 and 25 from Wave 1. `AI-CHECKS.md` itself has no entries yet. The list is at the end of this report.
- **Nothing is blocked.** The Gate 2 review sheet (G2-REVIEW) comes next round, with every takeaway and space for your notes.

Full agent reports are in `reviews/wave2/`, candidates in `reviews/ai-checks/`.

## What we have now

| Task | Section | Charts | Headline answer | Your call at Gate 2 |
|---|---|---|---|---|
| T2.1 Country profile | 1 | 11 | Real income per person in 2025 was only 37% above 1960. HDI 0.530 in 2023, 169 of 193 worldwide and 27 of 48 in Sub-Saharan Africa | How strictly to read G1.10 in the facts table |
| T2.2 Macro and governance | 2 | 21 | GDP 37.0 billion US dollars in 2025, real growth 4.4% a year over 2005-2025. Rule of Law 10 of 48 in the region. CPI 46 (65 of 182). LPI 2018 141 of 160. Doing Business 2020 123 of 190 | Which "top quarter" counting rule to use |
| T2.3 Openness and trade | 3 | 26 | Trade 71.1% of GDP in 2025 (107 of 172 in 2024). Deficits in goods and in services every year since 2003. Primary commodities rose from 59.4% to 79.6% of goods exports (2003 to 2024). Top buyer Mali, 19.2% | Mali's BACI caveat |
| T2.4 Gravity | 3.7, X1 | 6 | Yes, trade follows gravity. Distance elasticity -1.17 and GDP elasticity 0.82 in her Problem Set 1 template (R squared 0.45, 193 partners) | OLS or PPML as the headline. The "17 partners" slip in G1.8 |
| T2.5 Comparative advantage | 4 | 14 | RCA in fish (14.9), fuels and mining (2.3), farm and food goods (2.2) and chemicals (1.11) in 2023. Labour-abundant and capital-scarce (147 of 175 on capital per worker). Heckscher-Ohlin fits partly | Keep wigs (HS 67) in the top five or add a size filter |
| T2.6 Value chains | 5 | 16 | Foreign content 27.0% of gross exports in 2022. Participation 45.5%, 54 of 80 and 4 of 8 in the region. Downstream-leaning on OECD TiVA | None |
| T2.7 FDI | 6 | 17 | Inflows rose from 1.6% of GDP (2003-2014 average) to 15.6% in 2023 and 10.3% in 2024, mostly parent-company loans, which a BCEAO report ties to oil and gas. Resource-seeking first, market-seeking second | The rank rule and the motive grouping |
| T2.8 Trade policy | 7 | 17 | WTO member since 1995. MFN applied tariff 12.0%, 95 of 132 (1 = lowest). Three agreements in force. 21 investment treaties in force out of 29 signed | None (11 facts wait for Ramondo on G1.9) |
| D-ANSD monthly bulletins | data | 0 | 45 bulletins, Jan 2023 to Sep 2026, no gaps, no sign-in. Annual sums match BCEAO for 2023 and Comtrade for 2025 | Which version of three late-2025 totals to keep |
| T2.9 Case study | 9 | 14 | No Dutch disease visible after 19 months of oil. The live risk is fiscal: debt 127.7% of GDP in 2025, 181 of 190 (1 = lowest) | Its GDP basis, the World Bank "at capacity" quote, the "18 months" in G1.1 |

## What the merge changed (T2.10)

Six items were queued for the merge. While doing them I found three more of the same kind.

1. **Stale manifest row.** `data/MANIFEST.csv` line 424 described `policy_bits.csv` as header-only (0 rows, T1.5). It is now marked SUPERSEDED in its notes and points to the real row (44 rows, Nov 8). It is kept as history rather than deleted, because the section 7 build checks for the real row and its limits text mentions the stale one. The same mark is in `data/manifest/T1.5.csv`. Line endings unchanged.
2. **Section 6 vs section 7 FDI by source.** Both read the same 2022 IMF rows and agree for every economy they share (United Kingdom 2,405, Australia 2,075, France 1,818, Netherlands 1,171 million US dollars, and so on). India appears only in section 7, because it is ninth in Senegal's report and section 6 charts the top 8 of each view. Section 7's "51% of the stock" recomputes to 51.5% of 12,074 million. No change needed.
3. **Refinery wording, section 4.** The s4-fuel-share note now says pre-2024 refined exports were "made from imported crude", not "largely re-exports" of it.
4. **Refinery wording, section 9.** "Not re-exports of Sangomar crude" is gone from the s9-export-mix note. A search found the same claim in a second place, the s9-monthly-tonnes takeaway, and it is gone there too. The data show the refinery still imports crude, not that it never uses Sangomar's.
5. **13.5% vs 13.6%.** The s9-export-mix note now says "crude oil and gas" means HS 2709 plus 2711 and gives crude alone: 13.5% of 2024 exports (BACI) and 26.4% in 2025 (Senegal's report). Section 9 computes these from its own files and gets exactly section 3's numbers. On the way I found the HS 2711 line was labeled "Natural gas", but from 2019 to 2024 at least 98.7% of it was liquefied butane (HS 271113). It is now "Petroleum gas (HS 2711)", as in section 3, and the note says so.
6. **The 2016 gas find.** The queued fix would have removed "GTA" because the cited quote (IMF Country Report 19/28, page 5) doesn't name the field. But paragraph 8 on page 8 of the same report does: "large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016." So the fact was right and only its quote was wrong. The event now quotes page 8, which the script checks against the PDF, and uses the source's name for the field. **This departs from the queued instruction, so please confirm it at Gate 2.**
7. **New: "the World Bank 6.1%".** The s9-growth-split note credited 6.1% growth in 2024 to "the World Bank", while section 2's World Bank (WDI) data show 6.5%. The 6.1% is from the World Bank's Macro Poverty Outlook, and the note now says so.

Five charts changed, all text except one series name: s4-fuel-share, s9-export-mix, s9-growth-split, s9-monthly-tonnes and s9-timeline. One row of `data/clean/s9_case_timeline.csv` changed (the 2016 event). No takeaways file changed. After the changes, the validator passes 142/142, section 9's `check_numbers.py` passes everything, and both sections give byte-identical files when rebuilt twice (section 9: 18 files, section 4: 16 files).

## Same number in two sections

| What | Sections | Result |
|---|---|---|
| Crude exports in 2024 (BACI) | 3, 4, 9 | Agree: 0.92 billion US dollars (section 4: 919 million), crude alone 13.5% of exports |
| Fuel share of exports in 2024 | 3, 4 | Agree: 31.0% |
| Oil in 2025 exports (Senegal's report) | 3, 9 | Different measures, now labeled: crude alone 26.4%, crude and gas 28.5% |
| Current account deficit in 2023 | 3 (WDI), 9 (IMF) | Agree: 19.8% of GDP |
| Real growth in 2024 and 2025 | 2 (WDI), 9 (IMF) | Agree: 6.5% and 6.7%. The Macro Poverty Outlook's 6.1% for 2024 is now named |
| FDI stock by source in 2022 | 6, 7 | Agree (item 2) |
| FDI rank in 2024 | 6 | Two ranks by design: 8 of 144 under the rank rule, 20 of 192 for all economies. Both are shown |
| Refinery wording | 4, 9 | Now consistent |

## Waiting on Ramondo (the fallback is in use)

- **G1.6 poverty line:** s2-poverty-215 and s2-poverty-300 show both lines.
- **G1.8 CEPII distances:** all 6 gravity charts use the World Bank capital coordinates.
- **G1.9 official texts:** s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and s7-sez-regime (11 facts). When she answers, set `G19_STATUS` in `analysis/s7/common.py` and re-run `analysis/s7/run_all.py`.

## Hand-offs to the next waves (also in the queue notes)

- **T3.3 (case study page):** the 2016 gas find may name GTA now, from IMF Country Report 19/28 page 8. The 9.1 framing in `analysis/s9/write_text.py` types six facts (the 1999 peg and its 655.957 rate, the 2014 and 2016 finds, the 2022 expected start, the 74.4% pre-audit debt). All six are right and already in `data/clean/s9_case_timeline.csv` with checked quotes. Read them from there instead of typing them, then re-run.
- **T3.4 (sections 3 to 6 and gravity):** `content/s3.md` and `content/s4.md` already exist. They are drafts written by `analysis/s3/write_text.py` and `analysis/s4/write_text.py`, and a re-run of those scripts overwrites them.
- **T3.1 and T3.2:** chart notes still cite internal ids such as "G1.2" and "T1.3". Gate 2 decides whether page text says it in plain words.
- **T4.1:** the extra chart fields (preliminary points, events, forecast lines, string years) are listed in its queue note.

## Candidate AI-CHECKS (82)

Each sits in `reviews/ai-checks/<task>.md` with what the AI said, what was true, how we caught it and the fix. The Gate 2 sheet gives you space for "Our take" on each.

#### Wave 2: 57 candidates

**`reviews/ai-checks/T2.3.md` (11)**
1. First partner chart said India "rose fastest" when India's export share fell
2. Chart notes carried "facts" from the model's general knowledge, not from the data
3. Nicaragua shown as Senegal's 10th import source, with 98% of the flow being crude oil
4. Mali's 2024 partner concentration looked like a finding but rests on 14% of Mali's trade
5. Openness average compared 2003-2025 for Senegal with an aggregate that only starts in 2011
6. Round-1 text said Senegal's own Comtrade report "gives the same ranking" of import sources as BACI. It does not
7. "China is the single largest piece of the BACI vs official gap" was asserted, not computed
8. "The leading heading in 2003" was taken from the wrong set of products
9. Mali's "95.3% manufactures" in 2003 is an artefact, and the chart presented it as a finding
10. Round 1 committed page text that no longer matched the code
11. Page text cited the ECOWAS press statement without a pending-clearance note

**`reviews/ai-checks/T2.4.md` (7)**
1. Gravity panel double-counted Belgium, Germany and Sudan
2. Auto-generated takeaways said things the numbers did not
3. The plan listed "common currency" and "same WAEMU" as two separate gravity dummies
4. Clean DESTA dyads file lists Mauritania as an ECOWAS partner with no withdrawal flag
5. Class link promised a French-language test the approved data cannot run
6. Hand-written gravity takeaways drifted from the script outputs in three small places
7. T1.2 counted Hong Kong, Israel and Macao among the partners "without World Bank coordinates", but the World Bank list has coordinates for all three

**`reviews/ai-checks/T2.5.md` (5)**
1. First-draft section 4 takeaways carried typed claims, and one of them was wrong
2. "Colour centred at 1" for the RCA heatmap needed a display cap the plan did not mention
3. A first takeaway read Senegal's education-weighted labour ratio as a shortfall when it is above 1
4. Round 2 checker flagged seven series without `iso3` as failures, which would have led to a change that miscolours two charts
5. Row 4.1 of the section 4 takeaways gave a 2024 rank inside a sentence whose only year was 2023

**`reviews/ai-checks/T2.1.md` (4)**
1. A draft takeaway said Senegal "started richer than the Sub-Saharan average and lost that lead"
2. Round 2's scorecard footnote described its own ranks wrongly
3. A typed footnote copied an incomplete Wave 1 coverage summary for Senegal's enrollment
4. The first draft of the facts-table script typed document years and a census year

**`reviews/ai-checks/T2.2.md` (3)**
1. Re-ranking the Doing Business score puts Senegal at 124, not the official 123
2. "Our LPI ranks match the official ranks for every 2018 row" was true only for the overall score
3. A rank badge on the B-READY pillars chart would have shown only Senegal's best pillar

**`reviews/ai-checks/T2.6.md` (3)**
1. "Total participation is similar across sources" compared two different years
2. "Both export mostly raw gold" overstated Ghana's gold share
3. Two small slips in T1.3's "what the data shows at a glance"

**`reviews/ai-checks/T2.7.md` (5)**
1. "Australia is confidential in partner data" was wrong for the latest year
2. "BCEAO says the debt went mostly to oil and gas" was only true of one report
3. A draft footnote typed a year range that the data did not support
4. "Not listed" was read as zero in a draft takeaway
5. "Boto gold mine": a fact from memory slipped into a citation

**`reviews/ai-checks/T2.8.md` (5)**
1. First draft of the section 7 scripts typed dates and counts into site text
2. First-draft takeaways overstated what the numbers show
3. A "1 = highest" tariff rank would have read as good news
4. "Scope" of WAEMU and ECOWAS depends on which DESTA measure you read
5. The agent's own PDF check raised two false alarms

**`reviews/ai-checks/D-ANSD.md` (4)**
1. Crude export weight labelled "thousand tonnes" but stored in tonnes
2. First parse missed the LNG line because ANSD renamed it
3. A misprinted bulletin made 2024 exports weigh 300 million tonnes
4. "Latest bulletin" mixed two published versions of late 2025

**`reviews/ai-checks/T2.9.md` (6)**
1. First draft said "fish stays close" while BACI shows Europe buys more of Senegal's fish than Africa does
2. First draft said Senegal's prices were "not running ahead of its neighbours" while it ranked 7 of 8 in WAEMU in 2025
3. Wave 1 clean file labels crude tonnes as "thousand tonnes"
4. "Refined products are re-exports of imported crude" (brief 3.5 and 3.6, s4-fuel-share note) is imprecise
5. Section 9 swapped one unproven refinery claim for another: "not re-exports of Sangomar crude"
6. Progress file gave a finish time that hadn't happened yet

**`reviews/ai-checks/T2.10.md` (4, new at the merge)**
1. Last round's check said the IMF report "never names GTA". Page 8 of the same report does
2. Section 9 labeled HS 2711 "Natural gas" while Senegal's 2019-2024 HS 2711 exports were almost all butane
3. The T2.9 check fixed one copy of the "not re-exports of Sangomar" claim and missed the second
4. Section 9 credited 6.1% growth in 2024 to "the World Bank" while section 2's World Bank data show 6.5%

#### Wave 1 and setup: 25 candidates

**`reviews/ai-checks/S4.md` (2)**
1. The prompt-log hook logged subagent results as "human prompts"
2. Wave 1 left the value-chain clean files out of the manifest

**`reviews/ai-checks/T1.1.md` (5)**
1. The plan asked for WGI "percentile rank", which no longer exists
2. The "$2.15 a day" poverty line in the plan is out of date
3. The agent's first download of Doing Business ranks gave impossible numbers
4. The agent's cleaning code dropped Cote d'Ivoire from the Doing Business ranking
5. The WDI copy of the LPI calls the 2023 edition "2022"

**`reviews/ai-checks/T1.2.md` (2)**
1. The plan expected BACI to match WDI "within a few percent". For Senegal's imports it is off by 31% to 56%
2. An AI-written download script threw away 1.7 GB of a 2 GB download after a dropped connection

**`reviews/ai-checks/T1.3.md` (2)**
1. Year of the UNCTAD-Eora sector file
2. "UNCTAD-Eora data through 2018" overstates what is real data

**`reviews/ai-checks/T1.4.md` (3)**
1. Clean script read eight WIR tables as empty and a cross-check falsely passed
2. Clean script rounded every number to six significant digits
3. An IMF "access denied" error looked like a sign-in wall but was a typo

**`reviews/ai-checks/T1.5.md` (3)**
1. Draft peers.json missed Guinea-Bissau's ECOWAS suspension
2. AGOA end date was stale in the first draft of the bloc table
3. OCR plus automated parsing shifted Gambia's export values

**`reviews/ai-checks/T1.6.md` (2)**
1. AI called 2020 "the weakest year since 2002", but 2011 was weaker
2. AI draft added details that the sources did not say

**`reviews/ai-checks/T1.7.md` (2)**
1. SOURCES.md files BIT data under the wrong UNCTAD site
2. Near miss: the agent's own background knowledge was out of date on the AfCFTA

**`reviews/ai-checks/T1.8.md` (2)**
1. BACI lag was overstated and the 2025 trade data gap does not exist
2. The first pull assumed WDI would carry Senegal's real effective exchange rate

**`reviews/ai-checks/T1.9.md` (1)**
1. AI study notes for the unrecorded gravity class said no slides were posted

**`reviews/ai-checks/T1.10.md` (1)**
1. The chart validator lets through dates the schema forbids

T1.8 and T2.9 also each hold one "Not an error, but worth recording" note, which is not counted.
