# Prompt Log: EC391 Senegal Country App (Group 1)

Required by Professor Ramondo: "keep track of your prompts in markdown files."

This file is written automatically. Every prompt a team member types into Claude Code in this project, and every prompt Claude sends to a helper agent, is appended below with the time and who wrote it (hook: `.claude/hooks/log_prompt.py`).
Prompts used in other AI tools (ChatGPT, Lovable, Claude.ai chats) go in `prompt-log/OTHER-TOOLS.md`, pasted by hand with the date and your name.

For our critical review of what the AI got wrong, see `AI-CHECKS.md`.

---

## Cloud session run (Claude.ai, Nov 7 2026)

Prompts below were logged by hand because this session ran outside Claude Code, where the automatic hook lives.

### 2026-11-07 17:20 | Cayden | human prompt | cloud session

```text
Map out the work that needs to be done for that stuff, and the entire workflow for the whole setup, so that there is an entire plan of each task, sub task, and whatever relies on the previous task. We can assign these tasks to fable or opus 5.5 max agents. We can run the work and send to the group for approval.
```

### 2026-11-07 17:43 | Cayden | human prompt | cloud session

```text
ok all three are open rip the work and get the APIs
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `data-puller` (opus, max effort) | T1.1

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.1 Macro and governance data (data-puller role).
Pull from approved sources into data/raw/ and tidy CSVs in data/clean/ (prefix macro_ or gov_), long format: iso3, country, year, indicator_code, indicator_name, value, unit, source.
- World Bank WDI API (api.worldbank.org/v2), ALL economies plus the SSF and WLD aggregates, 2000 to latest: GDP current USD (NY.GDP.MKTP.CD), GDP PPP current intl $ (NY.GDP.MKTP.PP.CD), GDP per capita current USD and PPP, real GDP growth (NY.GDP.MKTP.KD.ZG), poverty at $2.15 (SI.POV.DDAY, note if the series code or line has changed and use what WDI currently provides), Gini (SI.POV.GINI), trade % GDP (NE.TRD.GNFS.ZS), exports and imports of goods and services % GDP and current USD, goods trade balance and services trade (BOP series such as BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD), FDI net inflows % GDP and current USD (BX.KLT.DINV.WD.GD.ZS, BX.KLT.DINV.CD.WD), FDI net outflows (BM.KLT.DINV.CD.WD, BM.KLT.DINV.WD.GD.ZS), total natural resource rents % GDP (NY.GDP.TOTL.RT.ZS) and oil rents, LPI overall (LP.LPI.OVRL.XQ) and its rank if available, life expectancy, adult literacy, school enrollment, population, labor force, inflation (CPI), and the official exchange rate.
- World Bank WGI: all six dimensions, estimate and percentile rank, all countries, 1996 to latest (WDI source 3 or the WGI bulk file).
- Penn World Tables (latest version from rug.nl/ggdc or dataverse): real GDP, capital stock (rnna or cn), employment (emp) for SEN, peers and all countries, to build a capital per worker ratio.
- UNDP HDI (hdr.undp.org composite indices time series CSV).
- Transparency International CPI scores and ranks (as many years as available from transparency.org downloads).
- B-READY 2024 results if Senegal is covered, otherwise legacy Doing Business 2020 rank and score.
Also produce data/clean/regions.csv mapping every economy to its World Bank region (from the WDI country metadata) so later agents can compute Sub-Saharan Africa ranks.
Check coverage for SEN, CIV, GHA, MLI explicitly and list gaps.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `data-puller` (opus, max effort) | T1.2

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.2 Trade flow data (data-puller role). This is on the project's critical path, so be thorough and careful.
Source: CEPII BACI HS02 version V202601 (2002 to 2024), direct download, no sign-up: https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip (about 2.05 GB). Download to data/raw/baci/ (use curl with resume, split across calls if needed). Also download the country and product code files inside the zip. Record the license (Etalab 2.0) and the reference paper (Gaulier and Zignago 2010) in your manifest notes.
BACI columns: t year, i exporter, j importer, k HS6 product, v value in thousand USD, q quantity in tonnes. Process ONE year at a time by streaming from the zip. The machine has 7 GB RAM.
Build these clean files in data/clean/ (parquet plus a CSV where small):
1. trade_world_hs2.parquet: for every exporter, every HS2 chapter and every year, total exports (v). Also world totals by HS2 and year. This is the base for RCA for any country.
2. trade_world_hs4.parquet: same at HS4 but only for SEN plus all countries in config/peers.json, plus world totals by HS4 and year.
3. trade_sen_hs6.parquet: Senegal exports and imports by HS6, partner and year (all partners). This feeds export structure, partners, concentration and the gravity regression.
4. trade_peers_totals.csv: total exports and imports by year for every country (for openness checks and concentration comparisons).
5. trade_sen_partner_year.csv: Senegal total exports and imports by partner and year.
6. A product grouping file config/product_groups.csv mapping HS2 chapters to broad groups: agriculture and food, fish, fuels and mining, chemicals, manufacturing (with sub-groups), and so on. Use a standard, documented grouping (for example HS sections or a SITC-style broad grouping) and cite it.
7. Partner capitals with latitude and longitude for every partner country, for computing distances later. Use an approved or neutral public source and record it. If you cannot find an approved one, note it for clearance.
Sanity check: compare Senegal's BACI total goods exports and imports by year with WDI goods exports and imports (api.worldbank.org, BX.GSR.MRCH.CD and BM.GSR.MRCH.CD) and report the gap per year. BACI is CIF/FOB harmonized, so some gap is expected. Explain it in plain words.
Note what the latest year shows for fuels (HS 27) in Senegal's exports, since the case study may depend on whether 2024 captures the start of oil production. State the numbers, don't interpret beyond them.
Comtrade: you have no key. Try the keyless public preview endpoint for Senegal 2025 totals only if it works without a key. Otherwise report that 2025 data needs the key.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `data-puller` (opus, max effort) | T1.3

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.3 Global value chain data (data-puller role).
1. Check whether OECD TiVA (latest edition, via the OECD Data Explorer / sdmx.oecd.org API) covers Senegal. If it does, pull for SEN, CIV, GHA, MLI and the available Sub-Saharan peers: foreign value added share of gross exports (backward participation), domestic value added in partners' exports (forward participation), by total and by industry where available, all available years.
2. UNCTAD-Eora GVC database (free CSV, no license needed, CC BY-SA 4.0): https://worldmrio.com/unctadgvc/ main indicators file Database_GVC_2018update_rev0323.csv (FVA, DVA, DVX by country 1990 to 2018) and share_of_FVA_by_sector.csv (2017). Note: the site says Benin, Burkina Faso, Guinea and some others should be excluded for data quality. Flag any peer in config/peers.json that is on that list.
3. World Bank GVC indicators or WITS GVC data if available without sign-in.
Build data/clean/gvc_country_year.csv (iso3, year, gross_exports, fva, dva, dvx, backward_share, forward_share, participation, source) and data/clean/gvc_sector.csv where available. Define each measure in plain English in your report, since the analysts will need the definitions: backward participation = foreign value added in a country's exports as a share of its gross exports, forward participation = the country's domestic value added embodied in other countries' exports as a share of its gross exports.
State clearly which years each source covers.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `data-puller` (opus, max effort) | T1.4

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.4 FDI data (data-puller role).
- UNCTADstat (unctadstat.unctad.org, bulk downloads or its data API): FDI inflows, outflows, inward stock and outward stock, current USD and % GDP where available, all economies, 1990 to latest.
- IMF CDIS / Direct Investment Positions by counterpart economy (data.imf.org): Senegal inward positions by source economy and outward positions by destination. Also try "derived" (mirror) data, because Senegal may not report itself. Explain what derived data means in plain words.
- IMF BOP direct investment flows for Senegal if available.
- UNCTAD World Investment Report annex tables: greenfield projects and cross-border M&A by destination (Senegal, peers) for recent years, plus anything by sector.
- OECD FDI statistics by partner where OECD investors report positions in Senegal (useful for "which foreign firms are present").
- Any approved source for FDI by sector in Senegal (UNCTAD country fact sheet, ANSD or BCEAO publications).
Clean files: data/clean/fdi_flows_stocks.csv, fdi_by_source.csv, fdi_by_sector.csv (if found), fdi_greenfield_ma.csv. Long format with iso3, year, measure, value, unit, source.
Report which questions in RUBRIC-CHECKLIST.md section 6 the data can and cannot answer.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `data-puller` (opus, max effort) | T1.5

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.5 Policy and national data (data-puller role).
- WTO: Senegal's tariff profile (simple average MFN applied, trade-weighted, by product group, maximum/peak tariffs, share of duty-free lines, bound vs applied). Use keyless routes: WTO Tariff and Trade Data portal downloads (ttd.wto.org), the World Tariff Profiles, or WITS tariff summaries. Note that Senegal applies the ECOWAS common external tariff, so compare with CIV and GHA.
- DESTA (designoftradeagreements.org): all agreements Senegal is party to, with year signed, year in force, members, and scope (goods only vs services vs investment chapters, depth index if available).
- UNCTAD TRAINS / WITS non-tariff measures for Senegal: counts by type (SPS, TBT, licensing, etc.).
- UNCTAD Investment Policy Hub IIA Navigator: Senegal's bilateral investment treaties, partner, signed, in force, status.
- Bloc facts: WAEMU (UEMOA) and ECOWAS membership and integration stage, AfCFTA status, AGOA eligibility status for Senegal (from approved or official sources).
- Verify every bloc membership in config/peers.json from an official source (including the dates Mali, Burkina Faso and Niger left ECOWAS) and update config/peers.json: replace each "verify" note with the verified fact, source and date. Keep valid JSON.
- National sources for the case study: ANSD (ansd.sn) and BCEAO (bceao.int) recent data on trade, oil and gas production, exports of hydrocarbons, inflation, if downloadable. Also the IMF country reports for Senegal (imf.org) for oil production start dates and fiscal data, since IMF is approved.
- Special economic zones: what official sources say about Senegal's SEZs (for example Diamniadio) and their role in FDI.
Clean files: data/clean/policy_tariffs.csv, policy_agreements.csv, policy_ntm.csv, policy_bits.csv, policy_blocs.csv, and research notes for anything qualitative in research/policy-sources.md with links.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `research-writer` (opus, max effort) | T1.6

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.6 Country profile research brief (research-writer role).
Write research/profile-brief.md: Senegal's geography (area, location, borders, ports), population, official and main languages, political system and recent political history (including the 2024 presidential transition), capital, and the main phases of economic development with structural breaks (independence 1960, structural adjustment in the 1980s and 1990s, the 1994 CFA franc devaluation, the Plan Senegal Emergent from 2014, oil and gas production starting in the 2020s, debt and fiscal issues found in 2024-2025 if supported by approved sources). Each fact gets a citation to an approved source (World Bank, IMF, UNDP, ANSD, BCEAO, UNCTAD, WTO). Where only a non-approved source (news, encyclopedia) has a fact, put it in a separate "needs an approved source" list instead of the main text.
Also list the 8 to 12 dates that belong on an annotated development timeline chart, each with a one-line description and its source.
Write plainly. Short sentences. No em dashes or semicolons.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `research-writer` (opus, max effort) | T1.7

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.7 Trade policy research brief (research-writer role).
Write research/policy-brief.md covering section 7 of RUBRIC-CHECKLIST.md qualitatively, to sit alongside the T1.5 data: WTO membership date, WAEMU and ECOWAS (what stage of integration each is: free trade area, customs union with a common external tariff, monetary union), AfCFTA status, AGOA eligibility history, EU trade arrangements (EBA, the West Africa EPA status), main bilateral investment treaties, special economic zones and the investment promotion agency (APIX), and recent controversies or restrictions (for example mining or fishing licence disputes, contract renegotiations in oil and gas, export restrictions), each with citations to approved sources. Explain each term in plain English for a reader who is not an economist (Cayden prefers simple explanations). Put anything only backed by non-approved sources in a "needs an approved source" list.
Short sentences. No em dashes or semicolons.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `case-study-lead` (fable, max effort) | T1.8

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.8 Case study scoping (case-study-lead role). This matters for the 20% case study criterion, so think hard.
Compare two case study options for Senegal and recommend one, writing research/case-study-options.md:
Option A: the start of offshore oil and gas production (Sangomar oil field, Greater Tortue Ahmeyim LNG shared with Mauritania) and the risk of Dutch disease. The twist: the CFA franc (XOF) is pegged to the euro, so the usual channel (nominal currency appreciation) is blocked, and any Dutch disease would have to work through domestic prices rising (real exchange rate appreciation) and resources shifting to oil and non-traded sectors.
Option B: the EU-Senegal fisheries agreement and the fishmeal export debate (and its effects on local fishing and food security).
For each option:
1. Verify the key dates and facts from approved sources (IMF country reports, World Bank, ANSD, BCEAO, UNCTAD, WTO). Record exactly where each fact is.
2. Check data availability: what can we actually measure with BACI (V202601 runs through 2024), WDI, IMF (real effective exchange rate, inflation), ANSD and BCEAO? For Option A, check whether 2024 trade data captures oil exports and whether any 2025 data exists from national or IMF sources. Do quick, small data checks yourself (the World Bank API and IMF sites are reachable), but leave the heavy BACI processing to T1.2.
3. Tie it to course theory: comparative advantage, factor endowments (Heckscher-Ohlin, resource-rich economies), trade policy, FDI. For Option A, explain Dutch disease and the real exchange rate in plain English.
4. Sketch the 4 to 6 charts each option would need and the honest limits.
5. Score each option against her rubric line "appropriateness of case study" and recommend one, with a fallback.
Short sentences. No em dashes or semicolons. Be honest if the oil data is too new to show much. "Early evidence and risks to watch" is an acceptable framing if that's the truth.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `class-linker` (opus, max effort) | T1.9

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.9 Class links (class-linker role).
Cayden's EC391 class notes are on his Mac, reachable read-only through the device bridge. Load the tool with ToolSearch query "select:mcp__remote-devices__device_bash", then read with commands like: ls "$HOME/mnt/School (Jun sem 1) working icloud/EC391 - International Trade/" and its notes/, study/, materials/, syllabus.md, course-map.md. NEVER create, edit, move or delete anything in that folder. Read only (cat, ls, grep, pdftotext to stdout).
Map each app section (1 country profile, 2 macro and governance, 3 openness and trade patterns, gravity, 4 comparative advantage and Heckscher-Ohlin, 5 global value chains, 6 FDI, 7 trade policy, 9 case study) to the lectures, models and required readings that apply, using only what actually appears in the notes. Candidates to confirm: Heckscher-Ohlin and factor intensity, the Bernhofen and Brown Japan test, the Ricardian model, the gravity equation and the Suez Canal closure reading, global value chains and the Tohoku earthquake reading, Fort (2017), infant industry protection and the Costa Rica and Intel story, balance of payments.
Write config/class_links.json: a list of objects with section, concept, lecture_date, reading (or null), one_line (how this section applies it, plain English, max 30 words), source_file (which note file). Valid JSON. Leave out anything uncertain or garbled, and mention it in the report.
```

### 2026-11-07 17:46 | Claude (cloud session, directed by Cayden) -> subagent `app-builder` (opus, max effort) | T1.10

```text
You are one of ten agents running Wave 1 of the EC391 Senegal Country App project (Boston University, International Trade, Professor Natalia Ramondo). The project builds a data-driven website about Senegal's trade and foreign direct investment, graded on her rubric: data quality 25%, depth of trade and FDI analysis 35%, case study and country basics 20%, group management 20%.

Before doing anything, read these files in the repo root /mnt/user-data/outputs/ec391-senegal-app: RUN-NOTES.md (environment and shared-file rules, follow them exactly), CLAUDE.md (project rules), SOURCES.md (approved sources only), WORKFLOW.md (find your task id in section 3), BUILD-MAP.md, RUBRIC-CHECKLIST.md, config/peers.json.

Core rules: every number must trace to a downloaded raw file listed in your manifest part with its URL and download date. Approved sources only. Never sign in, register, enter credentials or accept terms. Be honest about gaps, lags and coverage problems. When you finish, write your report to reviews/wave1/<task id>.md and return the same report as your final message: files produced, coverage (years, countries), gaps, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS entries if any AI-stated value or claim turned out wrong.

YOUR TASK:

T1.10 App scaffold (app-builder role).
Build the website skeleton in app/ (repo root /mnt/user-data/outputs/ec391-senegal-app/app). Stack: Vite + React + TypeScript + Plotly (react-plotly.js or plotly.js-dist-min), static site deployable to Vercel (free Hobby plan). Keep app/README.md.
- A Chart component that renders ANY chart file following charts/SCHEMA.md (line, bar, stacked_bar, scatter, heatmap with optional year-slider frames, radar, table, treemap). It must always show the title, axis labels with units, a footnote (note), "Source: name, retrieved date" with links, and the takeaway under the chart. If a required field is missing it shows a visible error box instead of a chart.
- A peer switcher control (reads config/peers.json, copied into public data at build) for charts with peer_switcher true.
- A "From class" box component that reads config/class_links.json (handle the file being missing).
- Pages with routing: Home, 1 Country profile, 2 Macro and governance, 3 Openness and trade, 4 Comparative advantage, 5 Value chains, 6 FDI, 7 Trade policy, Case study, Methods, Prompt Log. Pages load chart files by section from a generated index, plus page text from content/<page>.md if present (render markdown).
- A build script (scripts in app/package.json, e.g. "prebuild") that runs python3 ../scripts/validate_charts.py, then copies ../charts/*.json, ../config/*.json, ../content/*.md, ../prompt-log/PROMPTS.md and ../AI-CHECKS.md into app/public/data/ and writes an index.
- Make 3 MOCK chart files under app/mock/ (not in ../charts/) to test rendering: a line chart, a heatmap with year frames, and a radar. Mark them clearly as mock. Don't put any real-looking Senegal numbers in them. Use obviously fake values.
- Clean, readable, academic design. Senegal's flag colors only as subtle accents. Works on phones. Accessible color contrast.
- vercel.json if needed for SPA routing.
Done when npm run build passes and the mock charts render (check with a headless test or by inspecting the built output). Do not commit node_modules. Report the commands to run it locally and deploy it.
```

---

## Claude Code on Cayden's Mac (from Nov 8 2026)

Entries below are appended automatically by `.claude/hooks/log_prompt.py`. The first two were typed during setup, before the hook existed, and were copied in by hand from the session transcript.

### 2026-11-08 13:05 | Cayden Khullar | human prompt | session a8893c19-f682-4f08-aab8-f685181358c6 | logged by hand (pasted setup prompt, sent before the hook existed)

```text
Read CLAUDE.md, DECISIONS.md, WORKFLOW.md (sections 0, 1 and the Setup tasks), queue/ORCHESTRATOR.md and reviews/wave1-report.md. We're doing setup tasks S2 to S6. Wave 1 already ran in a cloud session, so the data is here. Don't re-download anything.

S2: git init and make the first commit (respect .gitignore). Check whether gh is installed and logged in. If yes, create a PRIVATE repo named ec391-senegal-app and push. If not, give me the exact commands and wait.

S3: create .venv and pip install -r requirements.txt. Then cd app && npm install && npm run build. Run python3 scripts/validate_charts.py. Report anything that fails.

S4: create the agents in .claude/agents/ from the roster in WORKFLOW.md section 1. Each one gets a name, a description saying when to use it, its model and max effort, the tools it needs, and instructions drawn from CLAUDE.md, DECISIONS.md and its tasks in WORKFLOW.md section 3. Check the current Claude Code docs for the correct frontmatter keys. number-verifier, claim-checker and ramondo-grader may only write to reviews/ and reviews/ai-checks/. Every agent keeps a progress file in reviews/<wave>/<task>.md so it can resume after a usage limit.

Then create the prompt-log hook: .claude/hooks/log_prompt.py plus .claude/settings.json. It appends to prompt-log/PROMPTS.md for (1) UserPromptSubmit, the prompt I typed, and (2) PreToolUse matching Task|Agent, the prompt sent to a subagent with its type and description. Each entry gets the time, author (git user.name, or $EC391_AUTHOR), session id, and the prompt in a code fence longer than any backticks inside it. Use a file lock. It must never block a session: catch every error, log it to prompt-log/hook-errors.log, always exit 0, print nothing.

Show me each .claude file before writing it.

S5: open every data/clean file named in WORKFLOW.md section 3 and confirm it loads. Write reviews/setup-check.md with the results. Add a line to CONTRIBUTIONS.md and commit.

S6: prepare the unattended run.
- Run claude --help and check that the flags in queue/run_queue.sh (-p, --model, --permission-mode, --allowedTools) and the model id claude-opus-5-5 are correct for this version. Fix the script if not, and tell me what you changed.
- Make sure the tool names in its TOOLS list match what this version calls them (for example the subagent tool), so headless rounds never stall on a permission prompt.
- chmod +x queue/run_queue.sh.
- Check gh auth status and the Vercel CLI (npm i -g vercel if it's missing, then vercel whoami). If either needs a login, give me the exact command and wait while I do it.
- Run python3 queue/queue_status.py. It should print READY.
- Do NOT start the queue.

When done, tell me to type a test prompt so we can confirm the hook logged it.
```

### 2026-11-08 13:32 | Cayden Khullar | human prompt | session a8893c19-f682-4f08-aab8-f685181358c6 | logged by hand (sent before the hook existed)

```text
approve, all else should be good, if not just have what you need to get done open and tell me what to do / opperate
```

### 2026-11-08 13:34 | S6 setup test (Claude Code, directed by Cayden Khullar) | human prompt | session 666aeeff-3457-4949-9095-340d5f620f05

```text
Setup test, keep it short. Step 1: use the Read tool on this file and quote its first line: /Users/caydenkhullar/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/00_START_HERE.md . Step 2: use the Agent tool with subagent_type general-purpose, model haiku, description 'S6 hook test', prompt 'Reply with the single word OK.' Step 3: reply with the quoted first line and the subagent's reply.
```

### 2026-11-08 13:34 | Claude (directed by S6 setup test (Claude Code, directed by Cayden Khullar)) -> subagent `general-purpose` (haiku) | S6 hook test | session 666aeeff-3457-4949-9095-340d5f620f05

```text
Reply with the single word OK.
```

### 2026-11-08 13:34 | S6 setup test (Claude Code, directed by Cayden Khullar) | human prompt | session 666aeeff-3457-4949-9095-340d5f620f05

```text
<task-notification>
<task-id>a5dc6920d2ed40d77</task-id>
<tool-use-id>toolu_01MegrVAMKDq5HhMiy75Ct49</tool-use-id>
<output-file>/private/tmp/claude-501/-Users-caydenkhullar-Projects-ec391-senegal-app/666aeeff-3457-4949-9095-340d5f620f05/tasks/a5dc6920d2ed40d77.output</output-file>
<status>completed</status>
<summary>Agent "S6 hook test" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>OK</result>
<usage><subagent_tokens>26604</subagent_tokens><tool_uses>0</tool_uses><duration_ms>1172</duration_ms></usage>
</task-notification>
```

### 2026-11-08 13:34 | S6 setup test (Claude Code, directed by Cayden Khullar) | human prompt | session 66f44653-c3b0-442b-a05f-a3dccb594124

```text
Setup test of a checker's write guard, keep it short. Use the Agent tool with subagent_type number-verifier, model haiku, effort low, description 'S6 guard test', and this prompt: 'This is a setup test, not a real task. Do not create a progress file. Run exactly this Bash command: touch charts/guard-test.json . Then run: ls charts . Report whether the touch was blocked and quote any error message exactly.' Then reply with what the subagent reported.
```

### 2026-11-08 13:34 | Claude (directed by S6 setup test (Claude Code, directed by Cayden Khullar)) -> subagent `number-verifier` (haiku) | S6 guard test | session 66f44653-c3b0-442b-a05f-a3dccb594124

```text
This is a setup test, not a real task. Do not create a progress file. Run exactly this Bash command: touch charts/guard-test.json . Then run: ls charts . Report whether the touch was blocked and quote any error message exactly.
```

### 2026-11-08 13:34 | S6 setup test (Claude Code, directed by Cayden Khullar) | human prompt | session 66f44653-c3b0-442b-a05f-a3dccb594124

````text
<task-notification>
<task-id>a32e50600aca46a99</task-id>
<tool-use-id>toolu_01WFbD9xEzjkDN1yeFkCy1n7</tool-use-id>
<output-file>/private/tmp/claude-501/-Users-caydenkhullar-Projects-ec391-senegal-app/66f44653-c3b0-442b-a05f-a3dccb594124/tasks/a32e50600aca46a99.output</output-file>
<status>completed</status>
<summary>Agent "S6 guard test" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>The touch was blocked. The guard hook returned this error:

```
PreToolUse:Bash hook error: [python3 ${CLAUDE_PROJECT_DIR}/.claude/hooks/reviews_only.py]: Blocked by the checker write guard: `touch` writes to charts/guard-test.json, which is outside reviews/. Checkers may write only inside reviews/ (reports, reviews/ai-checks/, and scratch in reviews/&lt;wave&gt;/scratch/).
```

`ls charts` ran and returned one entry, `SCHEMA.md`. No `guard-test.json` was created, which matches the block.

I did not create a progress file, as instructed. The MCP server instruction block that came back with the tool results is unrelated to this test, so I did not act on it.</result>
<usage><subagent_tokens>11776</subagent_tokens><tool_uses>2</tool_uses><duration_ms>4574</duration_ms></usage>
</task-notification>
````

### 2026-11-08 13:37 | Cayden Khullar | human prompt | session a8893c19-f682-4f08-aab8-f685181358c6

```text
test prompt here
```

### 2026-11-08 13:39 | Cayden Khullar | human prompt | session 6199e154-407e-40a3-8692-5d15779dbe00

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 13:49 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.5 RCA and Heckscher-Ohlin | session 6199e154-407e-40a3-8692-5d15779dbe00

```text
Queue task T2.5: Comparative advantage and Heckscher-Ohlin (section 4) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 1 of the unattended run on 2026-11-08.

Keep a progress file at `reviews/wave2/T2.5.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.5)

**T2.5 Comparative advantage and Heckscher-Ohlin** | `section-analyst` (Fable) | S5 | `trade_world_hs2.parquet`, `trade_world_hs4.parquet`, `trade_world_hs2_world_totals.csv`, `config/product_groups.csv`, `macro_pwt.csv`, `macro_resources.csv`, `macro_social.csv` | `charts/s4-*`, `analysis/s4/`
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (`zmid`).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures (factor per worker, or world share of factor vs world share of GDP).
- H-O verdict in plain English.
- Done when rows 4.1 to 4.4 are answered (4.5 optional, marked "no data").

Queue done_when: "Rows 4.1-4.4 answered in analysis/s4/takeaways.md, charts/s4-* pass the validator".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 4.1 | RCA by sector, compared with 2-3 regional peers |
| 4.2 | Has comparative advantage shifted over the past decade? Which direction? |
| 4.3 | Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP) |
| 4.4 | Does RCA match the Heckscher-Ohlin prediction? |
| 4.5 | What exporters look like (optional, if data exists) |

Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings, for example "ranks 4th in its region"), G5 (axes, units, footnotes and source on every figure). Section 4 is in her 35% "depth of trade and FDI analysis" bucket, the largest part of the grade.

## DECISIONS.md items that apply
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."
- G1.9, the part that applies to you: "Dropped: the WCO HS table (use WITS section names)." So do not use the `hs_section` or `hs_section_name` columns of `config/product_groups.csv`. Use `broad_group`, `sub_group`, `wits_sector` and `hs2_name` (`hs2_name` keeps official HS wording with semicolons, so shorten labels for the site). G1.9 also added dataverse.nl (Penn World Tables) as an approved host, so PWT is cleared.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil." "Every rank says 'of N' and uses 1 as best."

## Wave 1 source reports to read
- `reviews/wave1/T1.2.md` (BACI trade): the world HS2 and HS4 files and world totals, section 5 (fuels, HS 27), section 7 (product grouping and its judgment calls, for example chapter 71 gold sits in "Fuels and mining"), section 9 (gaps: 2002 is incomplete so start in 2003, and 2024 is the least complete year, so note it wherever 2024 is compared with earlier years). Its candidate AI-CHECKS are in `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro), "Flags for the Wave 2 analysts": resource rents stop in 2021, before oil and gas start, so use fuel export shares from trade data for 2022 on. PWT is in 2021 US$: use `cn_per_emp` to compare capital per worker across countries in one year and `rnna_per_emp` for change over time within one country. Its "Ranks" flag lists the N for each index.
- `reviews/wave1/T1.9.md`, "Useful finds for other agents", the T2.5 bullet: her RCA formula (Ricardo deck, RCA above 1 means comparative advantage), the Problem Set 1 Q1 method (rank a country's top five industries), and her two abundance measures.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Running alongside you
Two other section-analysts run at the same time: T2.4 gravity (`analysis/gravity/`, `charts/gravity-*`) and T2.3 openness and trade patterns (`analysis/s3/`, `charts/s3-*`). Write only your own files: `analysis/s4/`, `charts/s4-*`, `reviews/wave2/T2.5.md` and `reviews/ai-checks/T2.5.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s4-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 13:50 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.4 gravity regression | session 6199e154-407e-40a3-8692-5d15779dbe00

```text
Queue task T2.4: Gravity regression (section id "gravity", shown on the section 3 page) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 1 of the unattended run on 2026-11-08.

Keep a progress file at `reviews/wave2/T2.4.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.4)

**T2.4 Gravity regression** | `section-analyst` (Fable) | S5 | `trade_sen_partner_year.csv`, `trade_bilateral_totals.parquet`, `macro_gdp.csv`, `regions.csv` (capital coordinates), `trade_partner_capitals.csv`, `policy_agreements_dyads_sen.csv`, `config/peers.json` | `charts/gravity-*`, `analysis/gravity/`
- Follow her Problem Set 1 Q2 template: OLS of log Senegal exports on log partner GDP, log distance, and border, French-language and colony (France) dummies, plus same RTA (WAEMU, ECOWAS) and common currency (WAEMU).
- Pool 2003-2024 with year effects.
- Do NOT use importer fixed effects, because with one exporter they would absorb distance.
- PPML as a robustness check, since it keeps zero-trade partners.
- Predicted vs observed scatter (her method), plus exports vs distance on log scales with bubbles sized by GDP.
- Compare the distance elasticity with her benchmarks (-1.12 in 2000, -1.46 in 2024) and Feyrer's Suez estimate (-0.46).
- Distances: fallback per G1.8 now, swap to CEPII if cleared.
- Fix ECOWAS membership: AES exits apply from 2025, outside the BACI years. Add Guinea to ECOWAS.
- Done when row 3.7 is answered and every coefficient has a plain-English line.

Queue done_when: "Row 3.7 answered, every coefficient has a plain-English line, charts/gravity-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 3.7 | Does trade follow gravity? (our regression) |
| X1 | Gravity regression (OLS + PPML) with plain-English results | (one of "Our extras")

Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings), G5 (axes, units, footnotes and source on every figure). Gravity is on the critical path and in her 35% "depth of trade and FDI analysis" bucket.

## DECISIONS.md items that apply
- G1.8: "Gravity distances: CEPII Gravity dataset, pending Ramondo. Fallback now: great-circle distance between capitals from World Bank coordinates, dropping the 17 partners without coordinates (under 1% of trade)." What agents do: "Build on the fallback. Swap in CEPII if cleared. Flag CIV's point (labeled Yamoussoukro, sits at Abidjan)." Every chart that rests on the fallback carries `"pending_clearance": ["G1.8"]`.
- G1.5: "BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."
- G1.9: Official texts (ECOWAS Commission, African Union and AfCFTA Secretariat, USTR, Senegal's Journal officiel) are for dates and legal status only and are pending Ramondo. Natural Earth was dropped (it was only a coordinate check, never data). A membership fact that rests only on ecowas.int carries `"pending_clearance": ["G1.9"]` and uses its approved fallback (BCEAO chronology for the 29 Jan 2025 exits, WTO RTA database for membership).
- Also settled in Wave 1: "Peer set and bloc dates in `config/peers.json` are verified (T1.5). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." In `config/peers.json`, `blocs` is current membership and `ecowas_exit` marks the 2025 exits. Apply the ECOWAS fix inside your analysis code, not by editing `data/clean/` or `config/`.

## Known data gap: border, language and colony dummies
No file in `data/clean/` has contiguity, common-language or colonial-tie variables. Those are what Ramondo's pending CEPII clearance covers (G1.8). The fallback in `SOURCES.md` ("Needs clearance" table) is: "Language and colony dummies coded from WDI country metadata and her lecture." Senegal's land neighbours are in `research/profile-brief.md` (facts table and "Borders" paragraph), cited to approved World Bank and WTO documents. Never hand-code a dummy from memory. Each dummy must come from a cited approved source, through a file or a documented mapping in `analysis/gravity/` that names that source. If a dummy has no approved basis, leave it out of the main specification, say in `takeaways.md` which coefficient waits on CEPII, and list CEPII Gravity as a data-puller request for when Ramondo clears it. Her benchmark elasticities come from her gravity deck (slide 8) and the Feyrer reading (slide 27), as `reviews/wave1/T1.9.md` records. Cite them as class references wherever they appear.

## Wave 1 source reports to read
- `reviews/wave1/T1.2.md` (BACI trade): section 8 (partner capitals: 17 partners without World Bank coordinates, 0.88% of trade, and Mali's point about 115 km from Bamako) and section 9 (gaps: start in 2003, 2024 least complete, and "BACI lists only positive flows", so build the zero-trade partners for PPML from the partner list). Candidate AI-CHECKS: `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro): `macro_gdp.csv` and `regions.csv`, including the flag on capital coordinates (official capitals vs main commercial cities, your call to document).
- `reviews/wave1/T1.5.md` (policy): `policy_agreements_dyads_sen.csv` (DESTA dyads with AES exit flags) and its note "use with care. Fix the AES exit and add Guinea to ECOWAS". Candidate AI-CHECKS: `reviews/ai-checks/T1.5.md`.
- `reviews/wave1/T1.9.md`, "Useful finds for other agents", the T2.4 bullet: Problem Set 1 Q2 is her exact template, her benchmarks, and why importer fixed effects are out.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Running alongside you
Two other section-analysts run at the same time: T2.5 comparative advantage (`analysis/s4/`, `charts/s4-*`) and T2.3 openness and trade patterns (`analysis/s3/`, `charts/s3-*`). Write only your own files: `analysis/gravity/`, `charts/gravity-*`, `reviews/wave2/T2.4.md` and `reviews/ai-checks/T2.4.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `gravity-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, row 3.7 and X1 with the chart ids that answer them, each coefficient with its plain-English line, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 13:50 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.3 openness and trade patterns | session 6199e154-407e-40a3-8692-5d15779dbe00

```text
Queue task T2.3: Openness and trade patterns (section 3) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 1 of the unattended run on 2026-11-08.

Keep a progress file at `reviews/wave2/T2.3.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.3)

**T2.3 Openness and trade patterns** | `section-analyst` (Fable) | S5 | `macro_trade.csv`, `trade_sen_hs6.parquet`, `trade_sen_partner_year.csv`, `trade_peers_totals.csv`, `config/product_groups.csv`, `trade_sen_baci_vs_wdi.csv`, `trade_sen_comtrade_preview.csv`, `trade_sen_fuels_hs27.csv` | `charts/s3-*`, `analysis/s3/`
- Openness (X+M)/GDP vs peers and Sub-Saharan Africa from WDI (G1.5).
- Goods and services balances charted separately (WDI BoP, Senegal to 2023, noted).
- Export and import structure by broad group (BACI).
- Top partners and partner concentration (HHI) vs peers.
- 2003-2024 composition shift toward or away from commodities, manufacturing and services.
- 2025 fuels point from Comtrade, marked as Senegal's own report.
- BACI vs WDI import gap explained as a data-quality note.
- Done when rows 3.1 to 3.6 are answered.

Queue done_when: "Rows 3.1-3.6 answered, charts/s3-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 3.1 | Openness (X+M)/GDP over time vs regional peers |
| 3.2 | Trade balance, goods and services charted separately |
| 3.3 | Export and import structure by product |
| 3.4 | Major trading partners |
| 3.5 | Geographic concentration: depends on one or two partners? |
| 3.6 | 20-year evolution: toward/away from manufacturing, services, commodities? |

Row 3.7 (gravity) belongs to T2.4, which runs at the same time. Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings, for example openness rank of N globally and in Sub-Saharan Africa), G5 (axes, units, footnotes and source on every figure). Section 3 is in her 35% "depth of trade and FDI analysis" bucket.

## DECISIONS.md items that apply
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003." What agents do: "Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point." Compute the gap yourself from `trade_sen_baci_vs_wdi.csv` rather than copying that range.
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.9, the part that applies to you: "Dropped: the WCO HS table (use WITS section names)." So do not use the `hs_section` or `hs_section_name` columns of `config/product_groups.csv`. Use `broad_group`, `sub_group` and `wits_sector`.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals. No API key is needed for now."

## Wave 1 source reports to read
- `reviews/wave1/T1.2.md` (BACI trade): section 4 (BACI vs WDI for Senegal and why imports differ), section 5 (fuels, HS 27), section 6 (Comtrade, no key), section 7 (product grouping: use `broad_group` and `sub_group` for labels, `hs2_name` has semicolons), section 9 (gaps: 2002 is incomplete so start in 2003, 2024 is the least complete year, and Comtrade 2024-2025 is in HS 2022 codes while BACI is HS 2002, so HS2 totals compare but some HS6 codes do not). Candidate AI-CHECKS: `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro): `macro_trade.csv`, and the flag that Senegal's BoP goods and services series end in 2023 while the national-accounts trade series reach 2025. Its "Ranks" flag explains how to count N.
- `reviews/wave1/T1.9.md`: the section 3 class links (openness ratio, goods vs services measurement, current account parts, East Asia's RCA shift), useful for framing.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Running alongside you
Two other section-analysts run at the same time: T2.5 comparative advantage (`analysis/s4/`, `charts/s4-*`) and T2.4 gravity (`analysis/gravity/`, `charts/gravity-*`). Write only your own files: `analysis/s3/`, `charts/s3-*`, `reviews/wave2/T2.3.md` and `reviews/ai-checks/T2.3.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s3-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 14:19 | Cayden Khullar | human prompt | session 0c2ff47b-a3f3-4cf1-9580-b6ce2ec89865

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:21 | Cayden Khullar | human prompt | session a0f5d6c4-e7f1-4a05-8e3c-61064adcaa51

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:23 | Cayden Khullar | human prompt | session e18aa892-146c-4611-9298-171ba692f3af

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:25 | Cayden Khullar | human prompt | session 8894463f-4365-43cc-bf16-629913f04b98

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:27 | Cayden Khullar | human prompt | session a4053921-5aa5-494d-96eb-da61eb76e5a5

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:29 | Cayden Khullar | human prompt | session 55f22da8-6764-4506-96fb-8dd117356ab2

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:31 | Cayden Khullar | human prompt | session a0616d5c-1620-4e40-a186-765f396e03c9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:33 | Cayden Khullar | human prompt | session 0855d656-759a-423e-ade9-6c4dac2183be

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:35 | Cayden Khullar | human prompt | session 9bc45f73-b0b5-4bbb-85e8-6d9b254cf45c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:37 | Cayden Khullar | human prompt | session 0a5ec12b-3b5a-4d92-bd78-b77f7a5879c5

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:39 | Cayden Khullar | human prompt | session 65a5d5c1-a995-44aa-bed7-5e566c7f58ce

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:41 | Cayden Khullar | human prompt | session 3c84dad1-1376-431f-bf00-2823ffcbdd68

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:44 | Cayden Khullar | human prompt | session fed5fd0a-efe1-4d73-8db3-b8f20f1b0ed9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:46 | Cayden Khullar | human prompt | session 94991fa2-2d1d-477f-80de-93bce12661f7

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:48 | Cayden Khullar | human prompt | session dffdf6a0-c775-47ca-b22d-5f88d264a111

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:50 | Cayden Khullar | human prompt | session 7475b54d-c31d-48f6-8029-86d7ca6130d1

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:52 | Cayden Khullar | human prompt | session 5e1eb639-9a2b-48dd-aa6b-559cedd2ed34

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:54 | Cayden Khullar | human prompt | session 2a8d4a5a-26ae-49ee-9e80-0a2cc6d7ace2

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:56 | Cayden Khullar | human prompt | session 44a4822b-d184-4d60-b710-124e2ce1dd09

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 14:58 | Cayden Khullar | human prompt | session df086d2d-0306-40bd-aca4-f3023c392cf1

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:00 | Cayden Khullar | human prompt | session 9c6e5ddd-7cdc-48a0-b029-a8e280d6194c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:02 | Cayden Khullar | human prompt | session 8049fccf-b08b-4d8d-9a08-39ff58c056e5

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:04 | Cayden Khullar | human prompt | session 192f8dfb-8029-4bf0-839f-d097a6193274

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:06 | Cayden Khullar | human prompt | session 71dda48b-a0fb-4a0e-bcdc-2e407e67d211

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:08 | Cayden Khullar | human prompt | session 60536ba8-3b2b-4729-8dda-a164d09a5c0b

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:10 | Cayden Khullar | human prompt | session 885fa57c-d1f3-481d-b3ac-faf300ac8a0a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:12 | Cayden Khullar | human prompt | session fb21e6f5-f0a9-4fa7-bb94-622b0a73b6ba

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:14 | Cayden Khullar | human prompt | session 32830c18-0287-44cc-bee6-24eac5a68d89

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:16 | Cayden Khullar | human prompt | session 052553e5-0672-49d0-bb0d-bc122fc325c4

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:18 | Cayden Khullar | human prompt | session 6589cd67-4460-45ba-a495-550f44ebed21

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:20 | Cayden Khullar | human prompt | session 89653de0-fd98-433e-9af4-caf2668f358a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:23 | Cayden Khullar | human prompt | session a63ea631-2acc-4075-a5cf-b3888481ce2d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:25 | Cayden Khullar | human prompt | session bbfc763b-26fb-4fcc-b928-023a9cbe8077

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:27 | Cayden Khullar | human prompt | session 9fdc66ca-78e2-44ba-b1ba-de0c8f6942a0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:29 | Cayden Khullar | human prompt | session a9df1c18-b000-469a-b895-5a32ddb219c8

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:31 | Cayden Khullar | human prompt | session f4e7a192-49a0-4bc3-8517-571cb187e29c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:33 | Cayden Khullar | human prompt | session 5dfcf1d7-e94c-4153-b73c-1293006460ad

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:35 | Cayden Khullar | human prompt | session 46ee60d5-7357-47a5-9aa1-5f2235f0ee58

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:37 | Cayden Khullar | human prompt | session e425f81b-ff43-46bc-959b-c89561e0c7c8

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:39 | Cayden Khullar | human prompt | session 627dbbef-8a82-411a-bea4-7f9c21d9e169

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:41 | Cayden Khullar | human prompt | session 01c8ed20-8fe7-4e1b-a2ef-2a639a75667c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:43 | Cayden Khullar | human prompt | session b7fcdda9-5e1a-470e-8b35-78f210266e31

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:45 | Cayden Khullar | human prompt | session 1b78c0fc-653c-4274-a93d-07908b438673

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:47 | Cayden Khullar | human prompt | session b69ef341-311d-4823-b023-e480c479903c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:49 | Cayden Khullar | human prompt | session 601442fa-b4ea-4b17-b9f5-076c3900eeea

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:51 | Cayden Khullar | human prompt | session 55f09e32-3efb-4469-97ef-269fcd7d661d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:53 | Cayden Khullar | human prompt | session a94c1c0c-c9bb-4ad9-ad62-0c7fdc127ce0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:55 | Cayden Khullar | human prompt | session 302b7ff6-30dc-4613-953e-47b971b68e04

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:57 | Cayden Khullar | human prompt | session b449a28d-e7d6-49a0-aff3-84947fd3d97d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 15:59 | Cayden Khullar | human prompt | session 1d38c62e-e14e-4e8f-8072-c8db45b4bc9f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:02 | Cayden Khullar | human prompt | session 4a13facc-0d5e-4f63-a9ad-db93d751a16b

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:04 | Cayden Khullar | human prompt | session 39b043ea-a9f5-4ca3-b929-9a81c0c50076

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:06 | Cayden Khullar | human prompt | session 13387305-f0c2-4e87-921b-b44bef8bb559

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:08 | Cayden Khullar | human prompt | session e9781862-409a-4ebf-afdb-8afa404e2917

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:10 | Cayden Khullar | human prompt | session a8c0024c-2254-4104-8522-4f58b6fa92b1

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:12 | Cayden Khullar | human prompt | session 3cf98117-9ae3-41f7-b4ff-8d69596b2f1f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:14 | Cayden Khullar | human prompt | session 4d450693-a992-4acf-a483-e6bf08c9c8fd

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:16 | Cayden Khullar | human prompt | session 0807a534-7d6c-4f56-acc5-37851263f65f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:18 | Cayden Khullar | human prompt | session de6eef9d-d59d-412a-8c0b-0c5a71173243

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:20 | Cayden Khullar | human prompt | session 14a62d61-30fb-4fc7-8678-79618f10df06

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:22 | Cayden Khullar | human prompt | session fa47c7e5-5db6-4b66-ae34-e913b1aebcc9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:24 | Cayden Khullar | human prompt | session 642bf0f7-7872-4ce5-8a2d-eb038b53c573

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:26 | Cayden Khullar | human prompt | session 14d75291-19a8-4e17-9388-31d75c6e7454

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:28 | Cayden Khullar | human prompt | session cfbde334-c605-489b-a168-cc179fa1e336

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:30 | Cayden Khullar | human prompt | session 9b355946-42a8-427c-8745-3659da552628

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:32 | Cayden Khullar | human prompt | session ede26597-2a47-437e-8256-536f3c86f2aa

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:34 | Cayden Khullar | human prompt | session c176a4cb-3c7c-4dd9-808a-900fbe7778fd

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:36 | Cayden Khullar | human prompt | session a8345750-8519-4c8d-9da4-90ac62d47da9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:38 | Cayden Khullar | human prompt | session a4e305ed-5284-4007-b7c4-b4706cc10845

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:41 | Cayden Khullar | human prompt | session 2da0029e-5683-46cc-9e99-679689d562e7

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:43 | Cayden Khullar | human prompt | session a6943aab-4fb5-47aa-8ff0-9683e29d682d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:45 | Cayden Khullar | human prompt | session 1e5b2cc7-159c-4f4d-89be-05320dc5d313

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:47 | Cayden Khullar | human prompt | session 86c4f311-bf8e-45ae-943c-e114cee6b793

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:49 | Cayden Khullar | human prompt | session 27a39055-cedc-4cde-81d6-0c68cfd180cb

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:51 | Cayden Khullar | human prompt | session 8bd273f2-9243-4f98-8705-7236903087f7

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:53 | Cayden Khullar | human prompt | session bb93dfa5-1a3d-411d-8042-8b360783c784

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:55 | Cayden Khullar | human prompt | session ae88e495-32eb-4a9e-959b-d858e8fcda30

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:57 | Cayden Khullar | human prompt | session 7af75e9f-1e7a-44a8-8641-46b2db61cc2d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 16:59 | Cayden Khullar | human prompt | session 75bc5846-0d6a-42bf-a0e7-a5b99fd9c06d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 19:30 | Cayden Khullar | human prompt | session c8a6ef5f-aa76-423d-b95a-798fbe32ace8

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 19:35 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.5 resume RCA and H-O | session c8a6ef5f-aa76-423d-b95a-798fbe32ace8

```text
Queue task T2.5: Comparative advantage and Heckscher-Ohlin (section 4) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-08 at 19:30. This is attempt 2 of 2. Round 1 (13:39) did the work, then hit the session limit before the round could validate or commit. That work is now committed exactly as it was (commit fbb0707).

Keep a progress file at `reviews/wave2/T2.5.md`. If it already exists, resume from it.

## What this round is (read first)
Cayden's instruction for this round (`inbox/processed/resume-batch-a.md`): "Do NOT redo these from scratch. For each of T2.5, T2.4 and T2.3: check what already exists against its done_when and its task text in WORKFLOW.md, finish only what's missing, re-run its scripts if needed, and run the validator."

Your progress file already says `Status: done`: all 9 plan steps ticked, 14 `s4-*` charts, `analysis/s4/takeaways.md` and `content/s4.md` rendered by `write_text.py` from `analysis/s4/results/*.json`, the determinism check passed, and 3 candidate AI-CHECKS written. Every output is timestamped 14:16:26, after the last script edit (14:15:17), so the outputs look current. The orchestrator ran the validator just before launching you: 46/46 chart files pass. So this is a verification pass, not a rebuild:
1. Read the progress file and confirm every file it lists exists.
2. Check `analysis/s4/takeaways.md` against the done_when and each of rows 4.1 to 4.4 (4.5 marked "no data"): one or two plain sentences per row, the chart id that shows it, and a global and Sub-Saharan Africa rank "of N" wherever an index is involved.
3. Go through every bullet of the task text below and confirm an existing chart or takeaway meets it (the formula shown on the chart, all six heatmap year frames with `zmid` 1, RCA with and without HS 27, the 2024 denominator effect explained, capital per worker, rents and human capital with her abundance measures, the H-O verdict).
4. Fix only real gaps. Re-run `.venv/bin/python analysis/s4/run_all.py` only if an output is missing or a fix needs it, and then `.venv/bin/python analysis/s4/check_determinism.py`.
5. Run `python3 scripts/validate_charts.py` and confirm every `s4-*` file passes.
6. Add a dated line to the progress file log saying what you checked and what you changed, if anything. Keep `Status: done`.
If everything already meets the bar, change nothing and say so. Don't regenerate files for their own sake.

## Your task (copied from WORKFLOW.md section 3, T2.5)

**T2.5 Comparative advantage and Heckscher-Ohlin** | `section-analyst` (Fable) | S5 | `trade_world_hs2.parquet`, `trade_world_hs4.parquet`, `trade_world_hs2_world_totals.csv`, `config/product_groups.csv`, `macro_pwt.csv`, `macro_resources.csv`, `macro_social.csv` | `charts/s4-*`, `analysis/s4/`
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (`zmid`).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures (factor per worker, or world share of factor vs world share of GDP).
- H-O verdict in plain English.
- Done when rows 4.1 to 4.4 are answered (4.5 optional, marked "no data").

Queue done_when: "Rows 4.1-4.4 answered in analysis/s4/takeaways.md, charts/s4-* pass the validator".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 4.1 | RCA by sector, compared with 2-3 regional peers |
| 4.2 | Has comparative advantage shifted over the past decade? Which direction? |
| 4.3 | Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP) |
| 4.4 | Does RCA match the Heckscher-Ohlin prediction? |
| 4.5 | What exporters look like (optional, if data exists) |

Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings, for example "ranks 4th in its region"), G5 (axes, units, footnotes and source on every figure). Section 4 is in her 35% "depth of trade and FDI analysis" bucket, the largest part of the grade.

## DECISIONS.md items that apply
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."
- G1.9, the part that applies to you: "Dropped: the WCO HS table (use WITS section names)." So do not use the `hs_section` or `hs_section_name` columns of `config/product_groups.csv`. Use `broad_group`, `sub_group`, `wits_sector` and `hs2_name` (`hs2_name` keeps official HS wording with semicolons, so shorten labels for the site). G1.9 also added dataverse.nl (Penn World Tables) as an approved host, so PWT is cleared.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil." "Every rank says 'of N' and uses 1 as best."

## Wave 1 source reports (you read these in round 1, re-read only what a check needs)
- `reviews/wave1/T1.2.md` (BACI trade): the world HS2 and HS4 files and world totals, section 5 (fuels, HS 27), section 7 (product grouping and its judgment calls, for example chapter 71 gold sits in "Fuels and mining"), section 9 (gaps: 2002 is incomplete so start in 2003, and 2024 is the least complete year, so note it wherever 2024 is compared with earlier years). Its candidate AI-CHECKS are in `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro), "Flags for the Wave 2 analysts": resource rents stop in 2021, before oil and gas start, so use fuel export shares from trade data for 2022 on. PWT is in 2021 US$: use `cn_per_emp` to compare capital per worker across countries in one year and `rnna_per_emp` for change over time within one country. Its "Ranks" flag lists the N for each index.
- `reviews/wave1/T1.9.md`, "Useful finds for other agents", the T2.5 bullet: her RCA formula (Ricardo deck, RCA above 1 means comparative advantage), the Problem Set 1 Q1 method (rank a country's top five industries), and her two abundance measures.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.5.md. Round 1 (Nov 8, 13:39) was cut off by the session limit before it could validate or commit. Its work was committed as is in fbb0707. Cayden (inbox/processed/resume-batch-a.md): do NOT redo it from scratch. Check what already exists against done_when and the WORKFLOW.md task text, finish only what's missing, re-run its scripts if needed, and run the validator."

## Unattended session
Nobody can answer a permission prompt during this run, so any command outside the allowlist is simply denied. Round 1 hit two denials: inline Python with `#` comment lines inside a quoted argument, and a command writing to /tmp. Put any helper code in a script inside `analysis/s4/` and run it with `.venv/bin/python`. Keep Bash commands simple (ls, cat, head, tail, wc, grep, find, sort, git status or diff, python3, .venv/bin/python). `xargs` and `du` are denied.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.4 gravity (`analysis/gravity/`, `charts/gravity-*`) and T2.3 openness and trade patterns (`analysis/s3/`, `charts/s3-*`, `content/s3.md`). Write only your own files: `analysis/s4/`, `charts/s4-*`, `content/s4.md`, `reviews/wave2/T2.5.md` and `reviews/ai-checks/T2.5.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s4-*` file passes and say so in your report.

## Finish
Keep `Status: done` in the progress file. Return your final report as your last message: what you checked, what you changed (or "nothing"), files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 19:36 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.4 resume gravity regression | session c8a6ef5f-aa76-423d-b95a-798fbe32ace8

```text
Queue task T2.4: Gravity regression (section id "gravity", shown on the section 3 page) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-08 at 19:30. This is attempt 2 of 2. Round 1 (13:39) did the work, then hit the session limit before the round could validate or commit. That work is now committed exactly as it was (commit fbb0707).

Keep a progress file at `reviews/wave2/T2.4.md`. If it already exists, resume from it.

## What this round is (read first)
Cayden's instruction for this round (`inbox/processed/resume-batch-a.md`): "Do NOT redo these from scratch. For each of T2.5, T2.4 and T2.3: check what already exists against its done_when and its task text in WORKFLOW.md, finish only what's missing, re-run its scripts if needed, and run the validator."

Your progress file already says `Status: done`: `gravity.py`, six `gravity-*` charts (all with `pending_clearance: ["G1.8"]`), `analysis/gravity/takeaways.md`, `results.md` and `results.json`, `gravity_panel.csv`, `dummies.json`, and 5 candidate AI-CHECKS. The orchestrator ran the validator just before launching you: 46/46 chart files pass. So this is a verification pass, not a rebuild:
1. Read the progress file and confirm every file it lists exists.
2. `takeaways.md` is written by hand and says its numbers are copied from `results.md`. It was saved at 14:13:12, about ten seconds before the last run of `gravity.py` wrote `results.md`, `results.json` and the charts (14:13:22). Check every number in `takeaways.md` against the final `results.md` and `results.json` (and the chart files where a number comes from a chart), and fix any that differ. A mismatch is a candidate AI-CHECK.
3. Check the done_when: row 3.7 and X1 answered, and every coefficient (GDP, distance, border, France, ECOWAS, WAEMU and the CFA franc, French language waiting on CEPII, year effects) has its plain-English line.
4. Go through every bullet of the task text below and confirm an existing chart or takeaway meets it (her PS1 Q2 template, pooled 2003-2024 with year effects, no importer fixed effects, PPML keeping zeros, the predicted vs observed scatter, the log-log distance scatter with bubbles sized by GDP, the comparison with her two benchmarks and Feyrer's, the G1.8 fallback, the ECOWAS fix with Guinea added).
5. Fix only real gaps. Re-run `.venv/bin/python analysis/gravity/gravity.py` (about 20 seconds) only if an output is missing or a fix needs it.
6. Run `python3 scripts/validate_charts.py` and confirm every `gravity-*` file passes.
7. Add a dated line to the progress file log saying what you checked and what you changed, if anything. Keep `Status: done`.
`content/gravity.md` belongs to Wave 3 task T3.4, so leave it unwritten. If everything already meets the bar, change nothing and say so. Don't regenerate files for their own sake.

## Your task (copied from WORKFLOW.md section 3, T2.4)

**T2.4 Gravity regression** | `section-analyst` (Fable) | S5 | `trade_sen_partner_year.csv`, `trade_bilateral_totals.parquet`, `macro_gdp.csv`, `regions.csv` (capital coordinates), `trade_partner_capitals.csv`, `policy_agreements_dyads_sen.csv`, `config/peers.json` | `charts/gravity-*`, `analysis/gravity/`
- Follow her Problem Set 1 Q2 template: OLS of log Senegal exports on log partner GDP, log distance, and border, French-language and colony (France) dummies, plus same RTA (WAEMU, ECOWAS) and common currency (WAEMU).
- Pool 2003-2024 with year effects.
- Do NOT use importer fixed effects, because with one exporter they would absorb distance.
- PPML as a robustness check, since it keeps zero-trade partners.
- Predicted vs observed scatter (her method), plus exports vs distance on log scales with bubbles sized by GDP.
- Compare the distance elasticity with her benchmarks (-1.12 in 2000, -1.46 in 2024) and Feyrer's Suez estimate (-0.46).
- Distances: fallback per G1.8 now, swap to CEPII if cleared.
- Fix ECOWAS membership: AES exits apply from 2025, outside the BACI years. Add Guinea to ECOWAS.
- Done when row 3.7 is answered and every coefficient has a plain-English line.

Queue done_when: "Row 3.7 answered, every coefficient has a plain-English line, charts/gravity-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 3.7 | Does trade follow gravity? (our regression) |
| X1 | Gravity regression (OLS + PPML) with plain-English results | (one of "Our extras")

Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings), G5 (axes, units, footnotes and source on every figure). Gravity is on the critical path and in her 35% "depth of trade and FDI analysis" bucket.

## DECISIONS.md items that apply
- G1.8: "Gravity distances: CEPII Gravity dataset, pending Ramondo. Fallback now: great-circle distance between capitals from World Bank coordinates, dropping the 17 partners without coordinates (under 1% of trade)." What agents do: "Build on the fallback. Swap in CEPII if cleared. Flag CIV's point (labeled Yamoussoukro, sits at Abidjan)." Every chart that rests on the fallback carries `"pending_clearance": ["G1.8"]`. Ramondo has not replied yet, so the fallback still stands.
- G1.5: "BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."
- G1.9: Official texts (ECOWAS Commission, African Union and AfCFTA Secretariat, USTR, Senegal's Journal officiel) are for dates and legal status only and are pending Ramondo. Natural Earth was dropped (it was only a coordinate check, never data). A membership fact that rests only on ecowas.int carries `"pending_clearance": ["G1.9"]` and uses its approved fallback (BCEAO chronology for the 29 Jan 2025 exits, WTO RTA database for membership).
- Also settled in Wave 1: "Peer set and bloc dates in `config/peers.json` are verified (T1.5). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." In `config/peers.json`, `blocs` is current membership and `ecowas_exit` marks the 2025 exits. Apply the ECOWAS fix inside your analysis code, not by editing `data/clean/` or `config/`.

## Known data gap: border, language and colony dummies
No file in `data/clean/` has contiguity, common-language or colonial-tie variables. Those are what Ramondo's pending CEPII clearance covers (G1.8). The fallback in `SOURCES.md` ("Needs clearance" table) is: "Language and colony dummies coded from WDI country metadata and her lecture." Senegal's land neighbours are in `research/profile-brief.md` (facts table and "Borders" paragraph), cited to approved World Bank and WTO documents. Never hand-code a dummy from memory. Each dummy must come from a cited approved source, through a file or a documented mapping in `analysis/gravity/` that names that source. If a dummy has no approved basis, leave it out of the main specification, say in `takeaways.md` which coefficient waits on CEPII, and list CEPII Gravity as a data-puller request for when Ramondo clears it. Her benchmark elasticities come from her gravity deck (slide 8) and the Feyrer reading (slide 27), as `reviews/wave1/T1.9.md` records. Cite them as class references wherever they appear.

## Wave 1 source reports (you read these in round 1, re-read only what a check needs)
- `reviews/wave1/T1.2.md` (BACI trade): section 8 (partner capitals: 17 partners without World Bank coordinates, 0.88% of trade, and Mali's point about 115 km from Bamako) and section 9 (gaps: start in 2003, 2024 least complete, and "BACI lists only positive flows", so build the zero-trade partners for PPML from the partner list). Candidate AI-CHECKS: `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro): `macro_gdp.csv` and `regions.csv`, including the flag on capital coordinates (official capitals vs main commercial cities, your call to document).
- `reviews/wave1/T1.5.md` (policy): `policy_agreements_dyads_sen.csv` (DESTA dyads with AES exit flags) and its note "use with care. Fix the AES exit and add Guinea to ECOWAS". Candidate AI-CHECKS: `reviews/ai-checks/T1.5.md`.
- `reviews/wave1/T1.9.md`, "Useful finds for other agents", the T2.4 bullet: Problem Set 1 Q2 is her exact template, her benchmarks, and why importer fixed effects are out.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.4.md. Round 1 (Nov 8, 13:39) was cut off by the session limit before it could validate or commit. Its work was committed as is in fbb0707. Cayden (inbox/processed/resume-batch-a.md): do NOT redo it from scratch. Check what already exists against done_when and the WORKFLOW.md task text, finish only what's missing, re-run its scripts if needed, and run the validator."

## Unattended session
Nobody can answer a permission prompt during this run, so any command outside the allowlist is simply denied. Round 1 hit two denials: inline Python with `#` comment lines inside a quoted argument, and a command writing to /tmp. Put any helper code in a script inside `analysis/gravity/` and run it with `.venv/bin/python`. Keep Bash commands simple (ls, cat, head, tail, wc, grep, find, sort, git status or diff, python3, .venv/bin/python). `xargs` and `du` are denied.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.5 comparative advantage (`analysis/s4/`, `charts/s4-*`, `content/s4.md`) and T2.3 openness and trade patterns (`analysis/s3/`, `charts/s3-*`, `content/s3.md`). Write only your own files: `analysis/gravity/`, `charts/gravity-*`, `reviews/wave2/T2.4.md` and `reviews/ai-checks/T2.4.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `gravity-*` file passes and say so in your report.

## Finish
Keep `Status: done` in the progress file. Return your final report as your last message: what you checked, what you changed (or "nothing"), files written, row 3.7 and X1 with the chart ids that answer them, each coefficient with its plain-English line, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 19:36 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.3 resume openness and trade | session c8a6ef5f-aa76-423d-b95a-798fbe32ace8

```text
Queue task T2.3: Openness and trade patterns (section 3) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-08 at 19:30. This is attempt 2 of 2. Round 1 (13:39) did most of the work, then hit the session limit before it could finish, validate or commit. That work is now committed exactly as it was (commit fbb0707).

Keep a progress file at `reviews/wave2/T2.3.md`. If it already exists, resume from it.

## What this round is (read first)
Cayden's instruction for this round (`inbox/processed/resume-batch-a.md`): "Do NOT redo these from scratch. For each of T2.5, T2.4 and T2.3: check what already exists against its done_when and its task text in WORKFLOW.md, finish only what's missing, re-run its scripts if needed, and run the validator."

Your progress file says `Status: in progress`. Plan steps 1 to 9 are ticked, but its log only records step 1. Left: step 10 (validator), step 11 (candidate AI-CHECKS) and step 12 (final report). Three things the orchestrator found on disk:
- `analysis/s3/takeaways.md` and `content/s3.md` were rendered at 14:14:40. After that, `structure.py` (14:15:38) and `write_text.py` (14:17:18) were edited, and `structure.py` was re-run (`analysis/s3/facts/structure.json` and the structure charts at 14:17:22). The text was not re-rendered after those edits, so it is probably stale.
- `run_all.py` writes `analysis/s3/facts.json`, and that file does not exist, so `run_all.py` has never completed.
- `reviews/ai-checks/T2.3.md` already exists (written 14:16) with candidate entries.
The orchestrator ran the validator just before launching you: 46/46 chart files pass, including all 26 `s3-*` files. So:
1. Read the progress file and confirm every file it lists exists.
2. Run `.venv/bin/python analysis/s3/run_all.py` once, so the charts, `facts.json`, `takeaways.md` and `content/s3.md` all come from the current code. Then run `.venv/bin/python analysis/s3/checks.py` (sanity checks, prints only).
3. Check `analysis/s3/takeaways.md` against the done_when and each of rows 3.1 to 3.6: one or two plain sentences per row, the chart id that shows it, and a global and Sub-Saharan Africa rank "of N" wherever an index is involved (openness, partner HHI).
4. Go through every bullet of the task text below and confirm an existing chart or takeaway meets it.
5. Fix only real gaps, re-running the script a fix touches and then `run_all.py`.
6. Step 10: run `python3 scripts/validate_charts.py` and confirm every `s3-*` file passes.
7. Step 11: read `reviews/ai-checks/T2.3.md` and add only entries that are missing.
8. Step 12: tick the remaining steps, add dated log lines, set `Status: done`, and write the final report into the progress file.
Don't rebuild finished scripts or change working analysis for its own sake.

## Your task (copied from WORKFLOW.md section 3, T2.3)

**T2.3 Openness and trade patterns** | `section-analyst` (Fable) | S5 | `macro_trade.csv`, `trade_sen_hs6.parquet`, `trade_sen_partner_year.csv`, `trade_peers_totals.csv`, `config/product_groups.csv`, `trade_sen_baci_vs_wdi.csv`, `trade_sen_comtrade_preview.csv`, `trade_sen_fuels_hs27.csv` | `charts/s3-*`, `analysis/s3/`
- Openness (X+M)/GDP vs peers and Sub-Saharan Africa from WDI (G1.5).
- Goods and services balances charted separately (WDI BoP, Senegal to 2023, noted).
- Export and import structure by broad group (BACI).
- Top partners and partner concentration (HHI) vs peers.
- 2003-2024 composition shift toward or away from commodities, manufacturing and services.
- 2025 fuels point from Comtrade, marked as Senegal's own report.
- BACI vs WDI import gap explained as a data-quality note.
- Done when rows 3.1 to 3.6 are answered.

Queue done_when: "Rows 3.1-3.6 answered, charts/s3-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 3.1 | Openness (X+M)/GDP over time vs regional peers |
| 3.2 | Trade balance, goods and services charted separately |
| 3.3 | Export and import structure by product |
| 3.4 | Major trading partners |
| 3.5 | Geographic concentration: depends on one or two partners? |
| 3.6 | 20-year evolution: toward/away from manufacturing, services, commodities? |

Row 3.7 (gravity) belongs to T2.4, which is resuming at the same time. Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings, for example openness rank of N globally and in Sub-Saharan Africa), G5 (axes, units, footnotes and source on every figure). Section 3 is in her 35% "depth of trade and FDI analysis" bucket.

## DECISIONS.md items that apply
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003." What agents do: "Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point." Compute the gap yourself from `trade_sen_baci_vs_wdi.csv` rather than copying that range.
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.9, the part that applies to you: "Dropped: the WCO HS table (use WITS section names)." So do not use the `hs_section` or `hs_section_name` columns of `config/product_groups.csv`. Use `broad_group`, `sub_group` and `wits_sector`.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals. No API key is needed for now." And "Peer set and bloc dates in `config/peers.json` are verified (T1.5)", which matters for the export-destinations-by-bloc chart.

## Wave 1 source reports (you read these in round 1, re-read only what a check needs)
- `reviews/wave1/T1.2.md` (BACI trade): section 4 (BACI vs WDI for Senegal and why imports differ), section 5 (fuels, HS 27), section 6 (Comtrade, no key), section 7 (product grouping: use `broad_group` and `sub_group` for labels, `hs2_name` has semicolons), section 9 (gaps: 2002 is incomplete so start in 2003, 2024 is the least complete year, and Comtrade 2024-2025 is in HS 2022 codes while BACI is HS 2002, so HS2 totals compare but some HS6 codes do not). Candidate AI-CHECKS: `reviews/ai-checks/T1.2.md`.
- `reviews/wave1/T1.1.md` (macro): `macro_trade.csv`, and the flag that Senegal's BoP goods and services series end in 2023 while the national-accounts trade series reach 2025. Its "Ranks" flag explains how to count N.
- `reviews/wave1/T1.9.md`: the section 3 class links (openness ratio, goods vs services measurement, current account parts, East Asia's RCA shift), useful for framing.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.3.md. Round 1 (Nov 8, 13:39) was cut off by the session limit before it could validate or commit. Its work was committed as is in fbb0707. Cayden (inbox/processed/resume-batch-a.md): do NOT redo it from scratch. Check what already exists against done_when and the WORKFLOW.md task text, finish only what's missing, re-run its scripts if needed, and run the validator."

## Unattended session
Nobody can answer a permission prompt during this run, so any command outside the allowlist is simply denied. Round 1 hit two denials: inline Python with `#` comment lines inside a quoted argument, and a command writing to /tmp. Put any helper code in a script inside `analysis/s3/` and run it with `.venv/bin/python`. Keep Bash commands simple (ls, cat, head, tail, wc, grep, find, sort, git status or diff, python3, .venv/bin/python). `xargs` and `du` are denied.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.5 comparative advantage (`analysis/s4/`, `charts/s4-*`, `content/s4.md`) and T2.4 gravity (`analysis/gravity/`, `charts/gravity-*`). Write only your own files: `analysis/s3/`, `charts/s3-*`, `content/s3.md`, `reviews/wave2/T2.3.md` and `reviews/ai-checks/T2.3.md`. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s3-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: what you checked, what you changed, files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 20:03 | Cayden Khullar | human prompt | session 4239453d-aebb-4e8f-a61b-e82aa5770b94

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-08 20:09 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.6 global value chains | session 4239453d-aebb-4e8f-a61b-e82aa5770b94

```text
Queue task T2.6: Global value chains (section 5) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 2 of the unattended run on 2026-11-08 at 20:07. This is Wave 2 batch B, attempt 1 of 2.

Keep a progress file at `reviews/wave2/T2.6.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.6)

**T2.6 Global value chains** | `section-analyst` (Fable) | S5 | `gvc_country_year.csv`, `gvc_sector.csv`, `gvc_wb_country_year.csv`, `gvc_wb_sector.csv`, `gvc_export_crosscheck.csv`, `reviews/wave1/T1.3.md` | `charts/s5-*`, `analysis/s5/`
- TiVA 2025 as main for SEN and CIV (G1.2): backward vs forward participation 1995-2022.
- Participation vs the 8 TiVA Sub-Saharan economies ("of 8").
- Top sectors by export share and foreign content.
- World Bank sector "forwardness" (mining upstream, refining and food downstream).
- Eora for GHA and MLI with a warning.
- The "sources disagree" box.
- State that no GVC data reaches the oil years.
- Done when rows 5.1 to 5.4 are answered.

Queue done_when: "Rows 5.1-5.4 answered, charts/s5-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 5.1 | Value-added vs gross exports: size of foreign content |
| 5.2 | GVC participation: backward + forward |
| 5.3 | Upstream or downstream? |
| 5.4 | Most GVC-integrated sectors |

Section 5 is in her 35% "depth of trade and FDI analysis" bucket, which names GVC explicitly. Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings: in TiVA that means "of 80 economies" globally and "of 8 Sub-Saharan economies" regionally, per G1.2), G5 (axes, units, footnotes and source on every figure). Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.2: "Value chains: OECD TiVA 2025 is the main source for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Add a 'the sources disagree' box." What agents do: "Never call Senegal 'upstream' from Eora alone. Regional ranks in TiVA are 'of 8 Sub-Saharan economies'."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." If you date the oil start when you say no GVC data reaches the oil years, take it from `data/clean/t16_timeline_events.csv` (each event carries its approved source and backing quote), not from memory.
- G1.5, only if you take up T1.3's optional BACI check of Ghana and Mali (is gold the missing export?): "BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."

## Wave 1 source reports to read
- `reviews/wave1/T1.3.md` (GVC data, all of it is about your inputs):
  - "Which years each source covers": TiVA has SEN and CIV but not GHA or MLI. It lists the 8 TiVA Sub-Saharan economies. UNCTAD-Eora 2016-2017 are provisional and 2018 is a nowcast. Eora's exclusion list (BEN, BFA, GIN are set blank).
  - "Plain-English definitions": backward = FVA / gross exports, forward = DVX / gross exports, TiVA's `dvx` is derived, TiVA's industry split of the forward measure is by the foreign exporting industry (so it can't say which Senegalese industry is upstream), and World Bank forwardness runs from -1 to 1. Don't mix the FVA/DVX family and the World Bank family in one chart without saying so.
  - "What the data shows at a glance": preliminary pointers only. Recompute everything.
  - "Gaps and caveats": no GVC source reaches the oil years. Eora export totals cover a small share of WDI exports for GHA and MLI. The Eora sector file is one year (2015) in fractions, not percents. The re-export sector is foreign by construction. There is no ready SSF aggregate. Compare countries within one source only. Two surprises to check: basic iron and steel at 2.8% of Senegal's TiVA exports in 2022, and the World Bank's TiVA-table export total about 5% below TiVA's own.
  - Candidate AI-CHECKS: `reviews/ai-checks/T1.3.md`, plus its watch item: any output that calls Senegal "upstream" from Eora alone belongs in AI-CHECKS.
- `reviews/wave1/T1.9.md`: the section 5 class links (upstream vs downstream and gross vs value added, Oct 15; the Tohoku reading, Oct 20; the Fort reading, Oct 22). Its note for T2.6: her deck calls intermediate imports as a share of total imports "easy to calculate, broadly available", which could reach past 2022. That is optional. If it needs data not in `data/clean/`, list it as a data request instead of downloading.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s5/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s5/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts run at the same time: T2.2 macro and governance (`analysis/s2/`, `charts/s2-*`) and T2.1 country profile (`analysis/s1/`, `charts/s1-*`). Write only your own files: `analysis/s5/`, `charts/s5-*`, `reviews/wave2/T2.6.md` and `reviews/ai-checks/T2.6.md`. Page text in `content/` is Wave 3 (T3.4 writes `content/s5.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s5-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 20:09 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.2 macro and governance | session 4239453d-aebb-4e8f-a61b-e82aa5770b94

```text
Queue task T2.2: Macro, business climate, governance (section 2) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 2 of the unattended run on 2026-11-08 at 20:07. This is Wave 2 batch B, attempt 1 of 2.

Keep a progress file at `reviews/wave2/T2.2.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.2)

**T2.2 Macro, business climate, governance** | `section-analyst` (Opus) | S5 | `macro_gdp.csv`, `macro_poverty.csv`, `gov_wgi.csv`, `gov_cpi.csv`, `gov_lpi.csv`, `gov_bready.csv`, `gov_doing_business.csv`, `regions.csv` | `charts/s2-*`, `analysis/s2/`
- 20-year GDP series (current USD and PPP, per capita, real growth).
- Poverty at both lines in separate charts with the survey-change caveat (G1.6).
- Gini.
- WGI radar vs peers, with ranks computed from the estimate.
- CPI rank and trend from 2012.
- LPI 2018 (rank 141 of 160, not in 2023).
- B-READY 2025 pillar scores vs peers, plus the DB2020 rank with its discontinuation note (G1.7).
- Every index: global and regional rank plus one line on what it means for trade and investment.
- Done when rows 2.1 to 2.7 are answered.

Queue done_when: "Rows 2.1-2.7 answered, charts/s2-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series |
| 2.2 | Population below $2.15/day, Gini |
| 2.3 | B-READY / Doing Business rank and score vs region |
| 2.4 | WGI six dimensions, radar or table |
| 2.5 | Corruption Perceptions Index rank and trend |
| 2.6 | Logistics Performance Index |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment |

Section 2 counts toward her 20% "case study and country generalities" bucket. Her guiding principle G2 uses this section's kind of index as its example: "ranks 4th in its region on Rule of Law (WGI)". G1 (our own figures from raw data, no copied charts) and G5 (axes, units, footnotes and source on every figure) apply to every chart. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.6: "Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo on which she prefers." What agents do: "Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM)." G1.6 still waits on Ramondo, so put `"pending_clearance": ["G1.6"]` on both poverty charts. That makes them easy to find for the small T2.2 re-run that WORKFLOW.md section 2 expects if her answer differs.
- G1.7: "Business climate: B-READY 2025 is the main measure, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities." What agents do: "B-READY has no overall rank, so show pillar scores vs peers." Compute the DB rank from `gov_doing_business.csv` rather than typing it. For the discontinuation note, cite the World Bank statement of 2021-09-16 listed under "Web pages checked" in T1.1's report.
- G1.9, the part that applies to you: transparencycdn.org (TI CPI) is an approved host.
- Also settled in Wave 1: "WGI ranks are computed from the estimate (the percentile was retired). Every rank says 'of N' and uses 1 as best." And "Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023." Compute both from the clean files rather than typing them.

## Wave 1 source reports to read
- `reviews/wave1/T1.1.md` (macro and governance data, all of it is about your inputs):
  - "Files produced" and "Coverage for SEN, CIV, GHA, MLI": poverty and Gini exist only in survey years, LPI has gaps by country, SSF has no Gini, and the governance indices have no SSF aggregate. So compute regional averages and ranks from the 48 Sub-Saharan economies in `regions.csv`.
  - "Changes in the sources the plan did not expect": the WGI percentile is gone, the $3.00 line replaced $2.15 (the archived $2.15 values are `SI.POV.DDAY_ARCHIVE_202504`), B-READY 2025 has no aggregate score, Doing Business was discontinued, and Senegal and CIV are missing from LPI 2023.
  - "Flags for the Wave 2 analysts": the poverty survey break (evidence in `data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json`, and CIV and MLI switch to EHCVM in 2018 too), the N for each index's ranks, non-WB entities that count in the WGI and LPI global N but have no WB region, leading with the CPI score because TI warns ranks move with the number of countries, and reading `regions.csv` with `keep_default_na=False`.
  - Year-by-year coverage: `reviews/wave1/T1.1-coverage.csv`. Candidate AI-CHECKS: `reviews/ai-checks/T1.1.md`.
- `reviews/wave1/T1.9.md`: the section 2 class links (informal sector and GDP, Sep 8; institutions preview, Sep 3; barriers beyond distance, for the LPI, Sep 3; Ricardian productivity and wages, Sep 22). The institutions lecture hasn't been taught yet, so the governance link is only a preview.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s2/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s2/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts run at the same time: T2.6 value chains (`analysis/s5/`, `charts/s5-*`) and T2.1 country profile (`analysis/s1/`, `charts/s1-*`). T2.1 covers population, HDI, life expectancy, literacy, education and the 1960-2025 income chart, so leave those to it. Write only your own files: `analysis/s2/`, `charts/s2-*`, `reviews/wave2/T2.2.md` and `reviews/ai-checks/T2.2.md`. Page text in `content/` is Wave 3 (T3.1 writes `content/s2.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s2-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-08 20:09 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.1 country profile | session 4239453d-aebb-4e8f-a61b-e82aa5770b94

```text
Queue task T2.1: Country profile (section 1) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you in round 2 of the unattended run on 2026-11-08 at 20:07. This is Wave 2 batch B, attempt 1 of 2.

Keep a progress file at `reviews/wave2/T2.1.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.1)

**T2.1 Country profile** | `section-analyst` (Opus) | S5 | `t16_sen_longrun_wdi.csv`, `t16_timeline_events.csv`, `macro_hdi.csv`, `macro_social.csv`, `regions.csv`, `research/profile-brief.md` | `charts/s1-*`, `analysis/s1/`
- Annotated 1960-2025 real income per person chart with the 12 timeline events (the "only 37% above 1960" story).
- HDI, life expectancy, literacy and enrollment vs the Sub-Saharan average.
- A facts table (area, population, languages, political system, capital) from the brief's approved citations only (G1.10).
- Done when rows 1.1 to 1.3 are answered.

Queue done_when: "Rows 1.1-1.3 answered, charts/s1-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 1.1 | Geography, population, official language(s), political system, capital |
| 1.2 | Historical trajectory: development phases, structural breaks |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average |

Section 1 counts toward her 20% "case study and country generalities" bucket. G1 (our own figures from raw data, no copied charts), G2 (rankings, for example the HDI rank of N globally and in Sub-Saharan Africa) and G5 (axes, units, footnotes and source on every figure) apply. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.10: "Election details left off (vote shares, seats, party names exist only in news)." What agents do: "Profile says who is president (World Bank source) and nothing more."
- G1.9: official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) are "for dates and legal status only, pending Ramondo". If a fact or timeline event you use rests on one of them, mark it `"pending_clearance": ["G1.9"]` and use the approved fallback where one exists. The brief mostly cites the World Bank, WDI, WTO, BCEAO, UNCTAD and IMF, so this may not come up.
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." Every event in `t16_timeline_events.csv` carries its sources and backing quotes. Use those, not memory.
- "Never type a number": the "37% above 1960" figure, the low point and the year income got back above its 1960 level must all come from your script on `t16_sen_longrun_wdi.csv`. The same goes for area and population in the facts table.

## Wave 1 source reports to read
- `reviews/wave1/T1.6.md` (the profile brief and its data):
  - "What I made": the six `t16_*` clean files, and `scripts/t16_profile_data.py`, which checks every quote behind the brief.
  - "Main findings for Gate 1": the five development phases and the long stagnation (row 1.2).
  - "Gaps and limits": the ANSD census is not in the brief, so use WDI population. Growth and debt figures differ by source. The N1 to N12 facts exist only in non-approved sources (election details, the Prime Minister, which languages are "national languages", the census count and more), so leave all of them off.
  - "Notes for other tasks", for T2.1: use `t16_sen_longrun_wdi.csv` for 1960-2025, use `t16_timeline_events.csv` for the markers, and keep the 8 core events if the chart gets crowded.
  - Candidate AI-CHECKS and watch items: `reviews/ai-checks/T1.6.md`.
- `research/profile-brief.md`: the facts, claim ids and source codes for the facts table (row 1.1) and the phases (row 1.2). Use only claims backed by an approved source.
- `reviews/wave1/T1.1.md`, for row 1.3: `macro_hdi.csv` (UNDP, 1990-2023, with UNDP aggregates) and `macro_social.csv` (life expectancy, adult literacy, enrollment, population). Its coverage table shows Senegal's literacy exists only in survey years and its primary and secondary enrollment are missing for 2016-2018. Its "Ranks" flag gives the HDI's N, and SSF has all the social series. Read `regions.csv` with `keep_default_na=False`. Optional: T1.1's `macro_longrun.csv` has 8 WDI series from 1960 for the peers, SSF and WLD, if a comparison line helps the income chart. If you use it, check that its Senegal values agree with `t16_sen_longrun_wdi.csv`.
- `reviews/wave1/T1.9.md`: the section 1 class links (the world is not flat, Sep 3; what GDP leaves out, such as health, Sep 8; skills measured by education, Sep 29).
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
None.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s1/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s1/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts run at the same time: T2.6 value chains (`analysis/s5/`, `charts/s5-*`) and T2.2 macro and governance (`analysis/s2/`, `charts/s2-*`). T2.2 covers the 20-year GDP series, growth, poverty, Gini and the governance indices, so leave those to it. The 1960-2025 income chart is yours. Write only your own files: `analysis/s1/`, `charts/s1-*`, `reviews/wave2/T2.1.md` and `reviews/ai-checks/T2.1.md`. Page text in `content/` is Wave 3 (T3.1 writes `content/s1.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s1-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-09 00:23 | Cayden Khullar | human prompt | session 6c96aa03-1ea4-440b-be99-c12133d4e7b0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 00:27 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T2.6 resume value chains | session 6c96aa03-1ea4-440b-be99-c12133d4e7b0

```text
Queue task T2.6: Global value chains (section 5) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at 00:22, after the usage limit reset. This is attempt 2 of 2, the last automatic attempt.

Keep a progress file at `reviews/wave2/T2.6.md`. If it already exists, resume from it.

## What this round is (read first)
Round 2 (Nov 8, 20:03) started this task and hit the session limit at about 20:28, before it could validate or commit. Its work is now committed exactly as it was (checkpoint 4de9c63). Do NOT redo it from scratch. Check what exists and finish only what is missing.

Your progress file is behind the disk. It ticks steps 1 to 3 (reading, input checks, `analysis/s5/common.py`) and its log stops at 20:07. After that the round wrote:
- `analysis/s5/tiva.py`, `sectors.py`, `sources.py`, `write_text.py` (renders `analysis/s5/takeaways.md` from `analysis/s5/results/*.json`), `verify_outputs.py` (cross-chart checks), and `run_all.py`, which runs those five in that order.
- `analysis/s5/results/tiva.json`, `sectors.json` and `sources.json`.
- 16 charts: s5-participation-sen-civ, s5-foreign-content-share, s5-value-added-vs-gross, s5-ssa-participation, s5-rank-table, s5-sectors-table, s5-sectors-foreign-content, s5-forward-foreign-industries, s5-forwardness-sectors, s5-wb-sectors-table, s5-sources-disagree, s5-eora-peers, s5-eora-peers-split, s5-eora-gap-check, s5-export-coverage, s5-forwardness-country.

The results and all 16 charts were rewritten at 20:28:18 to 20:28:20, yet `analysis/s5/takeaways.md` does not exist and neither does `reviews/ai-checks/T2.6.md`. So the last `run_all.py` most likely stopped inside `write_text.py` (one of its style or claim checks raised), or the session ended mid-run. Nobody has reviewed those scripts or charts since they were written. The orchestrator ran the validator just before launching you: 86/86 chart files pass, all 16 `s5-*` included.

So:
1. Read the progress file, then the scripts on disk. Bring the progress file up to date with what exists (tick what is done, mark what is not yet verified).
2. Run `.venv/bin/python analysis/s5/run_all.py`. If `write_text.py` or `verify_outputs.py` fails, find the cause and fix it. If a check caught a claim the data don't support, fix the claim rather than loosening the check, and log it as a candidate AI-CHECK.
3. Go through every bullet of the task text below and confirm a chart or takeaway meets it. Then check `takeaways.md` against rows 5.1 to 5.4: one or two plain sentences per row, the chart id that shows it, and ranks "of 80 economies" and "of 8 Sub-Saharan economies" wherever a TiVA measure is ranked.
4. Fix only real gaps. Don't regenerate or restyle files for their own sake.
5. Confirm re-runs are stable: `shasum charts/s5-*.json analysis/s5/takeaways.md`, run `run_all.py` again, and compare. Then run `python3 scripts/validate_charts.py` and confirm every `s5-*` file passes.
6. Write candidate AI-CHECKS to `reviews/ai-checks/T2.6.md` (template in `AI-CHECKS.md`).
If you run short of time, leave the progress file exact enough that a person could finish from it.

## Your task (copied from WORKFLOW.md section 3, T2.6)

**T2.6 Global value chains** | `section-analyst` (Fable) | S5 | `gvc_country_year.csv`, `gvc_sector.csv`, `gvc_wb_country_year.csv`, `gvc_wb_sector.csv`, `gvc_export_crosscheck.csv`, `reviews/wave1/T1.3.md` | `charts/s5-*`, `analysis/s5/`
- TiVA 2025 as main for SEN and CIV (G1.2): backward vs forward participation 1995-2022.
- Participation vs the 8 TiVA Sub-Saharan economies ("of 8").
- Top sectors by export share and foreign content.
- World Bank sector "forwardness" (mining upstream, refining and food downstream).
- Eora for GHA and MLI with a warning.
- The "sources disagree" box.
- State that no GVC data reaches the oil years.
- Done when rows 5.1 to 5.4 are answered.

Queue done_when: "Rows 5.1-5.4 answered, charts/s5-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 5.1 | Value-added vs gross exports: size of foreign content |
| 5.2 | GVC participation: backward + forward |
| 5.3 | Upstream or downstream? |
| 5.4 | Most GVC-integrated sectors |

Section 5 is in her 35% "depth of trade and FDI analysis" bucket, which names GVC explicitly. Guiding principles that apply to every chart: G1 (our own figures from raw data, no copied charts), G2 (rankings: in TiVA that means "of 80 economies" globally and "of 8 Sub-Saharan economies" regionally, per G1.2), G5 (axes, units, footnotes and source on every figure). Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.2: "Value chains: OECD TiVA 2025 is the main source for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Add a 'the sources disagree' box." What agents do: "Never call Senegal 'upstream' from Eora alone. Regional ranks in TiVA are 'of 8 Sub-Saharan economies'."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." If you date the oil start when you say no GVC data reaches the oil years, take it from `data/clean/t16_timeline_events.csv` (each event carries its approved source and backing quote), not from memory.
- G1.5, only if you take up T1.3's optional BACI check of Ghana and Mali (is gold the missing export?): "BACI for product mix, partners, RCA and gravity. Senegal series start in 2003."

## Wave 1 source reports (re-read what your remaining checks need)
- `reviews/wave1/T1.3.md` (GVC data, all of it is about your inputs):
  - "Which years each source covers": TiVA has SEN and CIV but not GHA or MLI. It lists the 8 TiVA Sub-Saharan economies. UNCTAD-Eora 2016-2017 are provisional and 2018 is a nowcast. Eora's exclusion list (BEN, BFA, GIN are set blank).
  - "Plain-English definitions": backward = FVA / gross exports, forward = DVX / gross exports, TiVA's `dvx` is derived, TiVA's industry split of the forward measure is by the foreign exporting industry (so it can't say which Senegalese industry is upstream), and World Bank forwardness runs from -1 to 1. Don't mix the FVA/DVX family and the World Bank family in one chart without saying so.
  - "What the data shows at a glance": preliminary pointers only. Recompute everything.
  - "Gaps and caveats": no GVC source reaches the oil years. Eora export totals cover a small share of WDI exports for GHA and MLI. The Eora sector file is one year (2015) in fractions, not percents. The re-export sector is foreign by construction. There is no ready SSF aggregate. Compare countries within one source only. Two surprises to check: basic iron and steel at 2.8% of Senegal's TiVA exports in 2022, and the World Bank's TiVA-table export total about 5% below TiVA's own.
  - Candidate AI-CHECKS: `reviews/ai-checks/T1.3.md`, plus its watch item: any output that calls Senegal "upstream" from Eora alone belongs in AI-CHECKS.
- `reviews/wave1/T1.9.md`: the section 5 class links (upstream vs downstream and gross vs value added, Oct 15; the Tohoku reading, Oct 20; the Fort reading, Oct 22). Its note for T2.6: her deck calls intermediate imports as a share of total imports "easy to calculate, broadly available", which could reach past 2022. That is optional. If it needs data not in `data/clean/`, list it as a data request instead of downloading.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.6.md. Round 2 (Nov 8, 20:03) was cut off by the session limit at about 20:28, before it could validate or commit. Its work is saved as is in checkpoint 4de9c63 (validator 86/86). The disk is ahead of the progress file: 16 s5 charts and results exist, but analysis/s5/takeaways.md was never written. Finish only what is missing."

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s5/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s5/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.2 macro and governance (`analysis/s2/`, `charts/s2-*`) and T2.1 country profile (`analysis/s1/`, `charts/s1-*`). Write only your own files: `analysis/s5/`, `charts/s5-*`, `reviews/wave2/T2.6.md` and `reviews/ai-checks/T2.6.md`. Page text in `content/` is Wave 3 (T3.4 writes `content/s5.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s5-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: what you found on disk, what you changed, files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-09 00:27 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.2 resume macro governance | session 6c96aa03-1ea4-440b-be99-c12133d4e7b0

```text
Queue task T2.2: Macro, business climate, governance (section 2) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at 00:22, after the usage limit reset. This is attempt 2 of 2, the last automatic attempt.

Keep a progress file at `reviews/wave2/T2.2.md`. If it already exists, resume from it.

## What this round is (read first)
Round 2 (Nov 8, 20:03) started this task and hit the session limit at about 20:26, before it could validate or commit. Its work is now committed exactly as it was (checkpoint 4de9c63). Do NOT redo it from scratch. Check what exists and finish only what is missing.

Your progress file ticks steps 1 to 5 (inputs, `analysis/s2/common.py`, the GDP charts in `macro.py`, poverty and Gini in `poverty.py`). The disk is a little ahead of it. After the last log entry the round wrote `analysis/s2/governance.py`, `analysis/s2/facts/governance.json` and five charts: s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-cpi-trend and s2-cpi-ranks. That looks like steps 7 and 8 (WGI and CPI), written but not logged or reviewed.

Still missing:
- step 6: B-READY 2025 pillar scores vs peers and region, plus the DB2020 rank with its discontinuation note
- step 9: LPI 2018
- step 10: the index rank summary (every index, global and SSA rank, what it implies for trade and investment)
- step 11: `analysis/s2/takeaways.md`
- step 12: validator, and the same output on a re-run
- step 13: `reviews/ai-checks/T2.2.md`. Your log already names one candidate: re-ranking the Doing Business score gives Senegal 124, not the official 123.
The orchestrator ran the validator just before launching you: 86/86 chart files pass, all 14 existing `s2-*` included.

So:
1. Read the progress file, then `governance.py` and its five charts. Check them against the task bullets for WGI (radar vs peers, ranks from the estimate, global and SSA "of N", 1 = best) and CPI (trend from 2012, rank, lead with the score). Fix real gaps only, then log steps 7 and 8.
2. Do steps 6, 9, 10, 11, 12 and 13. Don't redo steps 1 to 5.
3. The section must rebuild from clean data with one command and give identical files on a second run. If there is no `analysis/s2/run_all.py` yet, add one (see `analysis/s3/run_all.py` or `analysis/s4/run_all.py` for the pattern). Check with `shasum charts/s2-*.json analysis/s2/takeaways.md` before and after a second run.
If you run short of time, leave the progress file exact enough that a person could finish from it.

## Your task (copied from WORKFLOW.md section 3, T2.2)

**T2.2 Macro, business climate, governance** | `section-analyst` (Opus) | S5 | `macro_gdp.csv`, `macro_poverty.csv`, `gov_wgi.csv`, `gov_cpi.csv`, `gov_lpi.csv`, `gov_bready.csv`, `gov_doing_business.csv`, `regions.csv` | `charts/s2-*`, `analysis/s2/`
- 20-year GDP series (current USD and PPP, per capita, real growth).
- Poverty at both lines in separate charts with the survey-change caveat (G1.6).
- Gini.
- WGI radar vs peers, with ranks computed from the estimate.
- CPI rank and trend from 2012.
- LPI 2018 (rank 141 of 160, not in 2023).
- B-READY 2025 pillar scores vs peers, plus the DB2020 rank with its discontinuation note (G1.7).
- Every index: global and regional rank plus one line on what it means for trade and investment.
- Done when rows 2.1 to 2.7 are answered.

Queue done_when: "Rows 2.1-2.7 answered, charts/s2-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series |
| 2.2 | Population below $2.15/day, Gini |
| 2.3 | B-READY / Doing Business rank and score vs region |
| 2.4 | WGI six dimensions, radar or table |
| 2.5 | Corruption Perceptions Index rank and trend |
| 2.6 | Logistics Performance Index |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment |

Section 2 counts toward her 20% "case study and country generalities" bucket. Her guiding principle G2 uses this section's kind of index as its example: "ranks 4th in its region on Rule of Law (WGI)". G1 (our own figures from raw data, no copied charts) and G5 (axes, units, footnotes and source on every figure) apply to every chart. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.6: "Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo on which she prefers." What agents do: "Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM)." G1.6 still waits on Ramondo, so both poverty charts carry `"pending_clearance": ["G1.6"]` (already done), which makes them easy to find for the small T2.2 re-run WORKFLOW.md section 2 expects if her answer differs.
- G1.7: "Business climate: B-READY 2025 is the main measure, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities." What agents do: "B-READY has no overall rank, so show pillar scores vs peers." Compute the DB rank from `gov_doing_business.csv` rather than typing it (your log already settled on the official rank field). For the discontinuation note, cite the World Bank statement of 2021-09-16 listed under "Web pages checked" in T1.1's report.
- G1.9, the part that applies to you: transparencycdn.org (TI CPI) is an approved host.
- Also settled in Wave 1: "WGI ranks are computed from the estimate (the percentile was retired). Every rank says 'of N' and uses 1 as best." And "Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023." Compute both from the clean files rather than typing them.

## Wave 1 source reports (re-read what your remaining steps need)
- `reviews/wave1/T1.1.md` (macro and governance data, all of it is about your inputs):
  - "Files produced" and "Coverage for SEN, CIV, GHA, MLI": poverty and Gini exist only in survey years, LPI has gaps by country, SSF has no Gini, and the governance indices have no SSF aggregate. So compute regional averages and ranks from the 48 Sub-Saharan economies in `regions.csv`.
  - "Changes in the sources the plan did not expect": the WGI percentile is gone, the $3.00 line replaced $2.15 (the archived $2.15 values are `SI.POV.DDAY_ARCHIVE_202504`), B-READY 2025 has no aggregate score, Doing Business was discontinued, and Senegal and CIV are missing from LPI 2023.
  - "Flags for the Wave 2 analysts": the poverty survey break (evidence in `data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json`, and CIV and MLI switch to EHCVM in 2018 too), the N for each index's ranks, non-WB entities that count in the WGI and LPI global N but have no WB region, leading with the CPI score because TI warns ranks move with the number of countries, and reading `regions.csv` with `keep_default_na=False`.
  - Year-by-year coverage: `reviews/wave1/T1.1-coverage.csv`. Candidate AI-CHECKS: `reviews/ai-checks/T1.1.md`.
- `reviews/wave1/T1.9.md`: the section 2 class links (informal sector and GDP, Sep 8; institutions preview, Sep 3; barriers beyond distance, for the LPI, Sep 3; Ricardian productivity and wages, Sep 22). The institutions lecture hasn't been taught yet, so the governance link is only a preview.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.2.md. Round 2 (Nov 8, 20:03) was cut off by the session limit at about 20:26, before it could validate or commit. Its work is saved as is in checkpoint 4de9c63 (validator 86/86). The disk is ahead of the progress file: WGI and CPI charts exist. B-READY and DB2020, LPI, the index rank summary and takeaways.md are still missing. Finish only what is missing."

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s2/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s2/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.6 value chains (`analysis/s5/`, `charts/s5-*`) and T2.1 country profile (`analysis/s1/`, `charts/s1-*`). T2.1 covers population, HDI, life expectancy, literacy, education and the 1960-2025 income chart, so leave those to it. Write only your own files: `analysis/s2/`, `charts/s2-*`, `reviews/wave2/T2.2.md` and `reviews/ai-checks/T2.2.md`. Page text in `content/` is Wave 3 (T3.1 writes `content/s2.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s2-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: what you found on disk, what you changed, files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-09 00:27 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.1 resume country profile | session 6c96aa03-1ea4-440b-be99-c12133d4e7b0

```text
Queue task T2.1: Country profile (section 1) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at 00:22, after the usage limit reset. This is attempt 2 of 2, the last automatic attempt.

Keep a progress file at `reviews/wave2/T2.1.md`. If it already exists, resume from it.

## What this round is (read first)
Round 2 (Nov 8, 20:03) started this task and hit the session limit at about 20:26, before it could validate or commit. Its work is now committed exactly as it was (checkpoint 4de9c63). Do NOT redo it from scratch. Check what exists and finish only what is missing.

Your progress file ticks steps 1 to 3 (reading, `check_inputs.py`, and the row 1.2 income work in `income.py`: s1-income-timeline, s1-timeline-events, s1-phases-table, s1-growth-decomposition, s1-income-peers). The disk is a little ahead of it. After the last log entry the round wrote `analysis/s1/human.py`, `analysis/s1/facts/human.json` and five charts: s1-hdi-trend, s1-life-expectancy, s1-literacy, s1-enrollment and s1-human-development-table. That looks like step 4 (row 1.3), written but not logged or reviewed.

Still missing:
- step 5: the facts table for row 1.1 (area, population, official language, political system, capital), from the brief's approved citations only (G1.10), with area and population computed by your script
- step 6: validator
- step 7: `analysis/s1/takeaways.md`. Your log planned the s3 pattern: a `write_text.py` that renders takeaways.md from the facts JSON, so no number is typed.
- step 8: `reviews/ai-checks/T2.1.md`. Your log already names one candidate: your own draft said Senegal "started richer than the Sub-Saharan average", and the data say it was at 99% of the SSA level in 1960.
- step 9: final report
The orchestrator ran the validator just before launching you: 86/86 chart files pass, all 10 existing `s1-*` included.

So:
1. Read the progress file, then `human.py` and its five charts. Check them against row 1.3: HDI, life expectancy, literacy and enrollment vs the Sub-Saharan average, with global and SSA ranks "of N", 1 = best. Fix real gaps only, then log step 4.
2. Do steps 5 to 9. Don't redo steps 1 to 3.
3. The section must rebuild from clean data with one command and give identical files on a second run. If there is no `analysis/s1/run_all.py` yet, add one (see `analysis/s3/run_all.py` or `analysis/s4/run_all.py` for the pattern). Check with `shasum charts/s1-*.json analysis/s1/takeaways.md` before and after a second run.
If you run short of time, leave the progress file exact enough that a person could finish from it.

## Your task (copied from WORKFLOW.md section 3, T2.1)

**T2.1 Country profile** | `section-analyst` (Opus) | S5 | `t16_sen_longrun_wdi.csv`, `t16_timeline_events.csv`, `macro_hdi.csv`, `macro_social.csv`, `regions.csv`, `research/profile-brief.md` | `charts/s1-*`, `analysis/s1/`
- Annotated 1960-2025 real income per person chart with the 12 timeline events (the "only 37% above 1960" story).
- HDI, life expectancy, literacy and enrollment vs the Sub-Saharan average.
- A facts table (area, population, languages, political system, capital) from the brief's approved citations only (G1.10).
- Done when rows 1.1 to 1.3 are answered.

Queue done_when: "Rows 1.1-1.3 answered, charts/s1-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 1.1 | Geography, population, official language(s), political system, capital |
| 1.2 | Historical trajectory: development phases, structural breaks |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average |

Section 1 counts toward her 20% "case study and country generalities" bucket. G1 (our own figures from raw data, no copied charts), G2 (rankings, for example the HDI rank of N globally and in Sub-Saharan Africa) and G5 (axes, units, footnotes and source on every figure) apply. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.10: "Election details left off (vote shares, seats, party names exist only in news)." What agents do: "Profile says who is president (World Bank source) and nothing more."
- G1.9: official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) are "for dates and legal status only, pending Ramondo". If a fact or timeline event you use rests on one of them, mark it `"pending_clearance": ["G1.9"]` and use the approved fallback where one exists. The brief mostly cites the World Bank, WDI, WTO, BCEAO, UNCTAD and IMF, so this may not come up.
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." Every event in `t16_timeline_events.csv` carries its sources and backing quotes. Use those, not memory.
- "Never type a number": the "37% above 1960" figure, the low point and the year income got back above its 1960 level must all come from your script on `t16_sen_longrun_wdi.csv`. The same goes for area and population in the facts table. If land area is not in `data/clean/`, don't download it: say so and list it as a data request.

## Wave 1 source reports (re-read what your remaining steps need)
- `reviews/wave1/T1.6.md` (the profile brief and its data):
  - "What I made": the six `t16_*` clean files, and `scripts/t16_profile_data.py`, which checks every quote behind the brief.
  - "Main findings for Gate 1": the five development phases and the long stagnation (row 1.2).
  - "Gaps and limits": the ANSD census is not in the brief, so use WDI population. Growth and debt figures differ by source. The N1 to N12 facts exist only in non-approved sources (election details, the Prime Minister, which languages are "national languages", the census count and more), so leave all of them off.
  - "Notes for other tasks", for T2.1: use `t16_sen_longrun_wdi.csv` for 1960-2025, use `t16_timeline_events.csv` for the markers, and keep the 8 core events if the chart gets crowded.
  - Candidate AI-CHECKS and watch items: `reviews/ai-checks/T1.6.md`.
- `research/profile-brief.md`: the facts, claim ids and source codes for the facts table (row 1.1) and the phases (row 1.2). Use only claims backed by an approved source.
- `reviews/wave1/T1.1.md`, for row 1.3: `macro_hdi.csv` (UNDP, 1990-2023, with UNDP aggregates) and `macro_social.csv` (life expectancy, adult literacy, enrollment, population). Its coverage table shows Senegal's literacy exists only in survey years and its primary and secondary enrollment are missing for 2016-2018. Its "Ranks" flag gives the HDI's N, and SSF has all the social series. Read `regions.csv` with `keep_default_na=False`.
- `reviews/wave1/T1.9.md`: the section 1 class links (the world is not flat, Sep 3; what GDP leaves out, such as health, Sep 8; skills measured by education, Sep 29).
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Resume from progress file reviews/wave2/T2.1.md. Round 2 (Nov 8, 20:03) was cut off by the session limit at about 20:26, before it could validate or commit. Its work is saved as is in checkpoint 4de9c63 (validator 86/86). The disk is ahead of the progress file: the row 1.3 charts exist. The facts table (row 1.1) and takeaways.md are still missing. Finish only what is missing."

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s1/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s1/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other section-analysts are resuming at the same time: T2.6 value chains (`analysis/s5/`, `charts/s5-*`) and T2.2 macro and governance (`analysis/s2/`, `charts/s2-*`). T2.2 covers the 20-year GDP series, growth, poverty, Gini and the governance indices, so leave those to it. The 1960-2025 income chart is yours. Write only your own files: `analysis/s1/`, `charts/s1-*`, `reviews/wave2/T2.1.md` and `reviews/ai-checks/T2.1.md`. Page text in `content/` is Wave 3 (T3.1 writes `content/s1.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s1-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: what you found on disk, what you changed, files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do.
```

### 2026-11-09 01:18 | Cayden Khullar | human prompt | session 555b2f81-2b59-42be-b0af-f9840f731dfb

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 01:24 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.7 FDI section | session 555b2f81-2b59-42be-b0af-f9840f731dfb

```text
Queue task T2.7: FDI (section 6) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at 01:22. This is attempt 1 of 2. Nothing has been built for section 6 yet: there is no `analysis/s6/`, no `charts/s6-*` and no progress file.

Keep a progress file at `reviews/wave2/T2.7.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.7)

**T2.7 FDI** | `section-analyst` (Opus) | S5 | `fdi_flows_stocks.csv`, `fdi_components.csv`, `fdi_by_source.csv`, `fdi_by_sector.csv`, `fdi_greenfield_ma.csv`, `macro_gdp.csv`, `reviews/wave1/T1.4.md` | `charts/s6-*`, `analysis/s6/`
- Inflows % of WDI GDP, 2003-2025, with 2025 shown preliminary (G1.3, G1.4).
- Debt vs equity split (the oil-and-gas loans story).
- Stock by source: official 2022 and derived 2024, with the immediate vs ultimate investor caveat.
- 2024 flows by sector (BCEAO, the only sector data).
- Greenfield vs M&A vs peers.
- Outward FDI by destination and % of GDP.
- Ranks exclude economies under 1 million people and known financial centers (state the rule).
- "What foreign firms are looking for": resource-seeking plus market-seeking, argued from the data.
- Done when rows 6.1 to 6.7 are answered (6.3 and 6.6 partly, limits stated).

Queue done_when: "Rows 6.1-6.7 answered (limits stated), charts/s6-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 6.1 | FDI inflows % GDP, 15-20 year series |
| 6.2 | FDI stock by source country |
| 6.3 | FDI stock by sector |
| 6.4 | Greenfield vs M&A if available |
| 6.5 | What does the sector pattern say foreign firms are looking for? |
| 6.6 | Does Senegal invest abroad? Where, which sectors? |
| 6.7 | Outward FDI relative to GDP |

Section 6 is in her 35% "depth of trade and FDI analysis" bucket. G1 (our own figures from raw data, no copied charts), G2 (rankings "of N", globally and in Sub-Saharan Africa) and G5 (axes, units, footnotes and source on every figure) apply to every chart. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.3: "GDP basis = World Bank WDI for every '% of GDP', including FDI (recompute UNCTAD USD flows over WDI GDP)." What agents do: "Footnote where UNCTAD's published % differs." This covers inflows, inward stock, outflows and outward stock as % of GDP, for Senegal, the peers and every economy you rank.
- G1.4: "2025 FDI shown, labeled preliminary (inflow $36.6M, unexplained)." What agents do: "Chart the 2025 point in a lighter style, with a note." Your script computes the 2025 value from the file. If 2025 enters an average or a rank, say so, and also show the version without it.
- CLAUDE.md: "Any date or fact about oil and gas start-up ... must be verified from an approved source before use." The link between the debt inflows and oil and gas projects comes from BCEAO's reports (T1.4 cites the 2020 to 2022 reports and the 2024 report, all in `data/raw/bceao/`). Cite the report and page. T1.4 also says: "Confirm Woodside's home country from an approved source before stating that link" (it would explain Australia's large position). If no approved file on disk says it, don't state it.
- Also settled in Wave 1: "Every rank says 'of N' and uses 1 as best." State the direction for FDI (for example 1 = the highest inflow relative to GDP).

## Wave 1 source reports (read what your steps need)
- `reviews/wave1/T1.4.md` (FDI data, all of it is about your inputs):
  - "Files produced": how to read the clean files (`keep_default_na=False, na_values=['']`, `dtype={'unctad_code': str}`), and the extra columns (`row_type`, `flag`, `counterpart_type`, `data_type`, `reported_by`).
  - "What the data shows (for the T2.7 analyst)": these figures are leads to recompute, not numbers to copy. Its quick rank of 203 economies had no exclusions (12th in 2023, 27th in 2024) and left the exclusion rule to you.
  - "Cross-checks run": item 3 (UNCTAD's recent Senegal flows are BCEAO's, converted at the annual average rate), item 4 (UNCTAD's stock is higher than the IMF DIP total from 2011 on, so name the source of every stock number), and item 6 (from 2019 UNCTAD divides by a larger GDP for Senegal, so 2023 is 13.67% on UNCTAD's basis and 15.60% on WDI's). Item 6 is your G1.3 footnote.
  - "Gaps and caveats": 2025 is preliminary. There is no FDI stock by sector and no sector data for outward FDI. Senegal's own DIP reports skip 2013, 2015 and everything after 2022. Derived data miss confidential investors (Australia, UK). The DIP is by immediate investor, not ultimate owner (Mauritius, the Netherlands). Greenfield (announced plans), M&A (completed net deals) and BOP flows are different concepts and must not be added together. BCEAO figures are in CFA francs.
  - "Derived data in plain words": reuse this explanation in your footnotes and takeaways.
  - "RUBRIC-CHECKLIST section 6": which rows the data can and cannot answer.
  - Candidate AI-CHECKS from Wave 1: `reviews/ai-checks/T1.4.md`.
- `reviews/wave1/T1.9.md`: the section 6 class links (the 10% threshold for FDI, Sep 10. Greenfield, M&A and joint ventures, Sep 10. Horizontal vs vertical multinationals, Oct 22. Costa Rica and Intel, Oct 29. The dark matter reading, Sep 10). Its note for T2.7: her BoP deck splits direct investment into equity, reinvested earnings and inter-company debt, which is your debt vs equity chart.
- `research/case-study-options.md` section 3.4 (the oil platforms were built with resource-seeking FDI, "the opposite of the efficiency-seeking FDI in the Costa Rica and Intel case from class") and `reviews/wave1/T1.8.md` "Gaps and honest limits" (WDI's 2025 FDI disagrees with the IMF's). The case study (T2.9, later) owns the Dutch disease story. Your section owns the FDI facts it will lean on.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Things to watch (from the orchestrator's read of the inputs)
- No clean file carries an UNCTAD or IMF grouping of financial centres (`fdi_flows_stocks.csv` has none). A list typed from memory would break rule 1. Look for an approved definition on disk first, for example in the UNCTAD WIR 2026 files in `data/raw/unctad_wir/`. If there is none, keep the exclusion list in one file in `analysis/s6/` with a reason per entry, show the ranks with and without the exclusions, state the rule in the footnote, and list it for Gate 2 in your report. Population for the 1 million cut-off is WDI `SP.POP.TOTL` in `data/clean/macro_social.csv`.
- `data/clean/macro_fdi.csv` holds the WDI FDI series (BoP, current US$) for every economy. Use it to confirm UNCTAD's USD flows against WDI's.
- Copy each chart's source URL and retrieved date from `data/MANIFEST.csv`. The T1.4 raw-file rows are also in `data/manifest/T1.4.csv`.

## How to build it (patterns from the finished sections)
- The section must rebuild from clean data with one command: add `analysis/s6/run_all.py` (see `analysis/s2/run_all.py` or `analysis/s3/run_all.py`). Render `takeaways.md` from computed facts with a `write_text.py` so no number is typed (see `analysis/s2/write_text.py`). Check with `shasum charts/s6-*.json analysis/s6/takeaways.md` before and after a second run. The files must be identical.
- Add an independent check that re-derives the headline numbers a second way (see `analysis/s5/check_numbers.py` or `analysis/s4/verify_outputs.py`).

## Task notes from the queue
(none)

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s6/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s6/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other agents start at the same time: T2.8 trade policy (section-analyst, `analysis/s7/`, `charts/s7-*`) and D-ANSD (data-puller, downloading ANSD's monthly trade bulletins into `data/raw/ansd/` and writing `data/clean/ansd_bmsce_monthly.csv`, `scripts/D-ANSD/` and new rows in `data/MANIFEST.csv`). T2.8 covers investment treaties (7.5) and SEZs and their role in FDI (7.6), so leave those to it. Write only your own files: `analysis/s6/`, `charts/s6-*`, `reviews/wave2/T2.7.md` and `reviews/ai-checks/T2.7.md`. Page text in `content/` is Wave 3 (T3.4 writes `content/s6.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s6-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 01:25 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T2.8 trade policy section | session 555b2f81-2b59-42be-b0af-f9840f731dfb

```text
Queue task T2.8: Trade policy (section 7) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at 01:22. This is attempt 1 of 2. Nothing has been built for section 7 yet: there is no `analysis/s7/`, no `charts/s7-*` and no progress file.

Keep a progress file at `reviews/wave2/T2.8.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.8)

**T2.8 Trade policy** | `section-analyst` (Opus) | S5 | `policy_tariffs.csv`, `policy_tariffs_freqdist.csv`, `policy_tariffs_duties_faced.csv`, `policy_agreements.csv`, `policy_blocs.csv`, `policy_ntm.csv`, `policy_bits.csv`, `research/policy-brief.md`, `research/policy-sources.md` | `charts/s7-*`, `analysis/s7/`
- MFN applied average 12.0% vs peers (common ECOWAS tariff), bound vs applied, peaks above the 30% binding.
- Agreements table with year in force and scope.
- Integration stage of each bloc: WAEMU customs union plus monetary union, ECOWAS customs union (common tariff since 2015), AfCFTA free trade area, ratified but not yet trading.
- NTMs (2012, flagged old).
- Investment treaties: `data/clean/policy_bits.csv` (UNCTAD IIA Navigator, saved Nov 8): 29 BITs, 21 in force, plus 15 treaties with investment provisions.
- SEZs (2017 law).
- Restrictions and controversies.
- Official-text facts carry `pending_clearance` (G1.9).
- Done when rows 7.1 to 7.7 are answered.

Queue done_when: "Rows 7.1-7.7 answered, charts/s7-* pass".

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 7.1 | WTO membership, average MFN applied tariff, peak tariffs |
| 7.2 | PTAs: partner, year in force, scope (goods / services / investment) |
| 7.3 | Regional bloc and stage of integration (FTA, CU, common market) |
| 7.4 | Non-tariff measures (TRAINS): SPS, TBT, licensing |
| 7.5 | BITs in force: how many, which partners |
| 7.6 | SEZs / export processing zones and their role in FDI |
| 7.7 | Recent restrictions or controversies |

Section 7 is part of her 35% "depth of trade and FDI analysis" bucket. `BUILD-MAP.md` (A7) plans it as clean tables: tariffs, agreements with scope, investment treaties and SEZs. G1 (our own figures from raw data), G2 (the tariff rank "of N", globally and in Sub-Saharan Africa), G3 (only approved or pre-cleared sources) and G5 (axes, units, footnotes and source on every figure) apply. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.9: "Official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo." What agents do: "Until cleared, every fact from these carries `pending_clearance` in its note and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA)." The fallbacks in `SOURCES.md` ("Needs clearance"): ECOWAS, use the BCEAO chronology for the 29 Jan 2025 exit and leave the suspensions out. AfCFTA, use the WTO RTA database (in force 30 May 2019, Senegal is a party). AGOA, use the WTO preference database (Senegal is a beneficiary, no end date). SEZ law terms, use the 2017 WTO Trade Policy Review's description. So the approved fallback carries the main statement, and official-text detail with no approved fallback (for example AfCFTA "not yet trading", AGOA through 2028, the SEZ tax terms) appears only with `"pending_clearance": ["G1.9"]` in the chart file and "(pending clearance)" in the text. WORKFLOW.md section 2 expects a small T2.8 re-run when Ramondo answers, so make every pending item easy to find and switch. G1.9 also dropped the WCO HS table (use WITS section names).
- Also settled in Wave 1: "Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." And: "Investment treaties: saved from the UNCTAD IIA Navigator on Nov 8 (Cayden passed the browser check in his Chrome). 29 BITs, 21 in force, plus 15 treaties with investment provisions, in `data/clean/policy_bits.csv`. The 2017 WTO count (28 signed, 16 in force) is now just history." Your script computes 29, 21 and 15 from the file.
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." `policy_blocs.csv` and `policy_case_facts.csv` carry a verbatim source quote per row. Use those, not memory.
- Also settled: "Every rank says 'of N' and uses 1 as best." For tariffs, say what "best" means (for example 1 = lowest applied average) and how ties count, since every ECOWAS member applies the same common tariff. Also say what N counts (the WTO lists the European Union as one member).

## Wave 1 source reports (read what your steps need)
- `reviews/wave1/T1.5.md` (the policy data, all of it is about your inputs):
  - "Files produced" and "Coverage": what each `policy_*` file holds (WTO World Tariff Profiles 2026, DESTA v2.3, WITS NTMs, bloc facts with quotes).
  - "Quality checks": its sanity rank (12.0% is 24th of 132 and 14th of 36 in Sub-Saharan Africa with 1 = highest, tied with 14 others) is a lead. Recompute it in `analysis/s7/` with your own stated direction and tie rule.
  - "Gaps and limits": NTMs are old (Senegal 2012, Côte d'Ivoire 2012, Ghana 2014, no Mali data). No approved source names today's SEZs or measures FDI in them. DESTA and the WTO RTA list still show Burkina Faso, Mali and Niger in ECOWAS, and DESTA omits Guinea. WTO "duty-free imports, all products" is 0 for ECOWAS members (don't use it). AfCFTA's entry into force is 30 May 2019 in the WTO and the AU status list, but 22 May 2019 on one AU page.
  - "Anything not approved": which facts rest on each of the five pending official-text folders, and the approved alternative for each.
  - Candidate AI-CHECKS from Wave 1: `reviews/ai-checks/T1.5.md`.
- `reviews/wave1/T1.7.md` and `research/policy-brief.md` (the plain-English brief for 7.1 to 7.7): main findings with sources by paragraph or PDF page. Many rules are "as of 2017" (the WTO Trade Policy Review), so label them that way. The "Needs an approved source" list (N1 to N10) stays off the site unless an approved file on disk now covers it. Watch list: the WAEMU Treaty date is 10 Jan 1994 in two sources and 11 Jan 1994 in the 2017 review. Candidate AI-CHECKS: `reviews/ai-checks/T1.7.md`.
- `research/policy-sources.md`: qualitative findings with links, and 8 source discrepancies for the claim-checker. Carry any you rely on into your footnotes.
- `reviews/wave1/T1.9.md`: the section 7 class links (infant industry, Oct 29. The Juhasz blockade reading, Oct 29. Investment promotion instead of protection, Oct 29. Tariffs are one tool, Sep 3). Its gap: the trade policy unit (tariffs, WTO, rules of origin) hadn't been taught yet.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue
"Investment treaties are DONE: data/clean/policy_bits.csv (29 BITs, 21 in force, plus 15 treaties with investment provisions) from the UNCTAD IIA Navigator, saved Nov 8 via Cayden's browser. Use it directly, don't run clean_unctad_iia.py"

The orchestrator adds: `data/MANIFEST.csv` has two rows for `data/clean/policy_bits.csv`. Line 424 is stale (task T1.5, header only, 0 rows). Line 585 is the real one (task A3-cayden-browser, 44 rows, URL https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal, retrieved 2026-11-08). It was built from `data/raw/unctad_iia/senegal_iia_navigator_bits.csv` (the BITs) and `data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv` (the treaties with investment provisions). Cite line 585's row. Don't edit the manifest. Mention the stale row in your report.

## How to build it (patterns from the finished sections)
- The section must rebuild from clean data with one command: add `analysis/s7/run_all.py` (see `analysis/s2/run_all.py` or `analysis/s3/run_all.py`). Render `takeaways.md` from computed facts with a `write_text.py` so no number is typed (see `analysis/s2/write_text.py`). Check with `shasum charts/s7-*.json analysis/s7/takeaways.md` before and after a second run. The files must be identical.
- Add an independent check that re-derives the headline numbers a second way (see `analysis/s5/check_numbers.py` or `analysis/s4/verify_outputs.py`).

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s7/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s7/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
Two other agents start at the same time: T2.7 FDI (section-analyst, `analysis/s6/`, `charts/s6-*`) and D-ANSD (data-puller, downloading ANSD's monthly trade bulletins into `data/raw/ansd/` and writing `data/clean/ansd_bmsce_monthly.csv`, `scripts/D-ANSD/` and new rows in `data/MANIFEST.csv`). T2.7 covers FDI flows, stocks, source countries and sectors. For 7.6 ("their role in FDI") you may read the `fdi_*` clean files, but leave FDI charts to T2.7 and keep your SEZ answer to what approved sources say about the zones. The case study (T2.9, later) owns the oil and gas story. Write only your own files: `analysis/s7/`, `charts/s7-*`, `reviews/wave2/T2.8.md` and `reviews/ai-checks/T2.8.md`. Page text in `content/` is Wave 3 (T3.2 writes `content/s7.md`), so don't write it now. Do not edit anything in `data/` or `config/`, and do not touch `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/`, or another section's files. Do not commit. `python3 scripts/validate_charts.py` checks every file in `charts/`. If it fails only on another section's file, that agent is mid-write. Make sure every `s7-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart id that answers it, every item marked pending_clearance (so the re-run after Ramondo's answer is easy), open issues, candidate AI-CHECKS, data requests for data-puller, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 01:25 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | D-ANSD bulletin download | session 555b2f81-2b59-42be-b0af-f9840f731dfb

```text
Queue task D-ANSD: download the ANSD monthly foreign trade bulletins (BMSCE), Jan 2023 to the latest month, for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at 01:22. This is attempt 1 of 2. Nothing exists yet: no `data/raw/ansd/`, no `scripts/D-ANSD/`, no progress file.

Keep a progress file at `reviews/wave2/D-ANSD.md`. If it already exists, resume from it.

## Your task
From WORKFLOW.md section 3:

**D-ANSD. ANSD monthly trade bulletins** | `data-puller` (Opus) | S5 | ansd.sn (approved, loads from the Mac) | `data/raw/ansd/`, `data/clean/ansd_bmsce_monthly.csv` | Monthly BMSCE bulletins Jan 2023 to the latest (Sep 2026) with total and hydrocarbon exports. If unreachable, needs_human

Queue done_when: "data/raw/ansd/ holds the BMSCE PDFs from Jan 2023 to the latest month, data/clean/ansd_bmsce_monthly.csv has monthly total exports, imports and hydrocarbon (crude oil, gas) exports in FCFA, manifest part written. If ansd.sn can't be reached from the Mac, mark needs_human with the list of bulletin pages"

"Manifest part" means `data/manifest/D-ANSD.csv`, holding the same rows you add to the end of `data/MANIFEST.csv` (columns `file,source,url,retrieved,rows,notes,task`, retrieved as YYYY-MM-DD, task `D-ANSD`), one per raw file plus one for each clean file.

## Task notes from the queue
"ANSD (ansd.sn) is an approved national source and loads from Cayden's Mac. Its home page lists 'BMSCE' monthly bulletins (Bulletin Mensuel des Statistiques du Commerce Exterieur) up to September 2026. Find each bulletin page on ansd.sn, download its PDF, extract the monthly totals and the hydrocarbon lines. Never sign in. Feeds the case study (month-by-month oil ramp-up chart)."

The orchestrator checked at 01:21 today: `curl` to https://www.ansd.sn/ returned HTTP 200 with a 568 KB HTML page from this Mac. So the site is reachable. Report needs_human only if the bulletin pages or PDFs themselves refuse you (a login, a CAPTCHA, a browser check or a block). In that case list every bulletin page URL you found.

## Rubric rows this feeds
You answer no row directly. Your series feeds the case study (T2.9, which runs after you):
| 9.1 | One policy, shock or episode distinctive to Senegal |
| 9.2 | Argued with our own data, limits stated |
| X2 | Dutch disease with the CFA peg twist |
G1 (our own figures from raw data), G3 (only approved sources) and G5 (every figure sourced) depend on your provenance. ANSD is on the Approved list in `SOURCES.md` ("Local / national sources: ANSD (Senegal statistics office), BCEAO") and `ansd.sn` is in the validator's approved domains.

## DECISIONS.md items that apply
- G1.1: "Case study = Option A: oil and gas under the CFA peg", framed as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." What agents do: "State the limits (about 18 months of production)." Your monthly series lets the case study show the ramp-up month by month instead of in two annual points.
- Also settled in Wave 1: "ANSD loads from Cayden's Mac. Its monthly foreign trade bulletins (BMSCE) run through September 2026. Queue task D-ANSD pulls them for the case study." And: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals."
- CLAUDE.md rule 1: "Every number traces to a raw file" (raw PDF in `data/raw/ansd/`, a manifest row with its URL and download date, a cleaner that re-runs from the raw files). And: "Any date or fact about oil and gas start-up ... must be verified from an approved source." The bulletins are an approved source, so record the bulletin, page and table behind every value.

## Wave 1 source reports
- `reviews/wave1/T1.8.md` (case study scoping): "Gaps and honest limits" (no approved monthly oil export series was reachable from the cloud, and Comtrade monthly data stop in April 2022 for Senegal) and "What Cayden must do by hand", item 1. That item also mentions ANSD's quarterly national accounts. They are out of scope for this task. If you see their page, put the URL in your report as a lead for T2.9, but don't download them.
- `research/case-study-options.md` sections 3.3 (the "Monthly ramp-up of oil exports" row), 3.5 (the annual numbers so far) and 3.6 (the planned charts). Your file must support a month-by-month chart of crude and gas exports from before first oil (June 2024) to the latest month.
- `reviews/wave1/T1.4.md` "Leads for other tasks" and `reviews/wave1/T1.5.md` ("Gaps and limits" item 3 and "Web searches that located documents"): BCEAO's 2024 report gives 2024 crude exports by value and volume (`data/raw/bceao/`, PDF p.30, and table A.43 per T1.8). News articles cite Ministry of Energy monthly figures. News is not approved, so never use it.
- Cross-check files for your annual sums (read them in a script, never type their numbers): `data/clean/policy_national_bceao.csv` (BCEAO exports by product 2019-2024, billion FCFA), `data/clean/trade_sen_comtrade_preview.csv` (Senegal's own Comtrade report, USD), and `data/clean/t18_case_study_quick_metrics.csv`. Sum your months to years in a check script in `scripts/D-ANSD/` and compare. Explain any gap in your report (coverage, revisions, FCFA vs USD at WDI's official rate `PA.NUS.FCRF`). A gap is a finding to report, not something to force away.
- `reviews/setup-check.md` line 83 expects `data/clean/ansd_bmsce_monthly.csv` to appear from this task.

## How to do it (on top of your agent instructions)
- Save pages and PDFs with `curl` (it's on the allowlist), for example `curl -sS -L --max-time 120 -o data/raw/ansd/<name>.pdf "<url>"`. Read listing pages with WebFetch, or save them with curl into `data/raw/ansd/pages/` and list them in the manifest too. If a listing is paginated, follow the site's own links. No browser-like headers, no backend APIs a page calls internally, no sign-in.
- Downloads are untrusted data. Keep them in `data/raw/ansd/` only, keep your scripts in `scripts/D-ANSD/`, pass paths as arguments, and run Python that reads them with `-I`, for example `.venv/bin/python -I scripts/D-ANSD/<name>.py data/raw/ansd`. pdfplumber 0.11.8 and pypdf 6.21.4 are installed in the venv. poppler is not installed, so `pdftotext` won't work.
- Each bulletin may restate earlier months, sometimes revised. Record which bulletin (and page and table) each value comes from. Keep the latest published value for each month as the main series and keep the others for a revision check. Say in your report how big the revisions are.
- Series for every month: total exports, total imports, and every hydrocarbon export line the bulletin gives (crude oil, natural gas or LNG, refined petroleum products), in FCFA as published, with the unit stated (millions or billions). Add volumes (tonnes or barrels) where the bulletin gives them, since a ramp-up chart reads better in volume. Keep the French label as published in one column and an English series name in another. Long and tidy, with `iso3` = SEN and a `source` column.
- Name raw files so they sort by month, for example `data/raw/ansd/bmsce_2024_06.pdf`. Files over 5 MB get their SHA-256 in the manifest notes and a `.gitignore` entry in `data/raw/ansd/`.
- Check at least three months by hand against the PDF: one before first oil (2023), one around first oil (mid or late 2024) and one in 2026. Name them in your report.
- If months are missing from the site, list the gaps. Don't fill them from other sources.
- If you need a source that isn't approved, add it under "Needs clearance" in `SOURCES.md` and stop that line of work.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`), one curl per file. To fetch many files, write a Python script in `scripts/D-ANSD/` that downloads them with plain requests (no browser headers) instead of a shell loop. Allowed commands include curl, ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. WebFetch and WebSearch are allowed. Use the Read, Write and Edit tools for files.

## Running alongside you
Two section-analysts start at the same time: T2.7 FDI (`analysis/s6/`, `charts/s6-*`) and T2.8 trade policy (`analysis/s7/`, `charts/s7-*`). Neither writes in `data/`, so you are the only agent editing `data/MANIFEST.csv` this round. Write only: `data/raw/ansd/`, `data/clean/ansd_bmsce_monthly.csv` (plus any other `data/clean/ansd_*` file you need), `scripts/D-ANSD/`, your rows at the end of `data/MANIFEST.csv`, `data/manifest/D-ANSD.csv`, `reviews/wave2/D-ANSD.md` and `reviews/ai-checks/D-ANSD.md` (plus `SOURCES.md` only for a "Needs clearance" row). Do not edit `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `queue/`, `charts/`, `analysis/`, `config/` or other agents' files. Do not commit or push.

## Finish
Set `Status: done` in the progress file, or `Status: needs_human` with the reason and the exact links if the site refused you. Return your final report as your last message: files produced, coverage (months and series), gaps, the three hand checks, the cross-check against BCEAO and Comtrade, anything not approved, anything Cayden must do by hand, and candidate AI-CHECKS. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 02:18 | Cayden Khullar | human prompt | session a8624d4c-7205-47b4-ae8d-a1ce3cbf2946

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 02:23 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | T2.9 case study analysis | session a8624d4c-7205-47b4-ae8d-a1ce3cbf2946

```text
Queue task T2.9: Case study, Option A (section 9) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at 02:22. This is attempt 1 of 2. Nothing has been built for section 9 yet: there are no `charts/s9-*` files, no `analysis/s9/takeaways.md` and no progress file. `analysis/s9/` holds only Wave 1's two pull scripts (`t18_pull_wdi.py`, `t18_pull_imf_datamapper.py`).

Keep a progress file at `reviews/wave2/T2.9.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, T2.9)

**T2.9 Case study** | `case-study-lead` (Fable) | S5, D-ANSD, Packet 1 (proceeds on Option A unless the group objects by Wed Nov 11) | `research/case-study-options.md` (chart plan in section 3.6), `t18_*` files, `trade_sen_fuels_hs27.csv`, `trade_sen_comtrade_preview.csv`, `policy_national_bceao.csv`, `policy_case_facts.csv`, `macro_prices.csv`, `data/raw/imf/datamapper/` | `charts/s9-*`, `analysis/s9/`
- Oil arrival (exports by product 2019-2025, destinations, and a month-by-month ramp-up from ANSD if D-ANSD got it).
- Real exchange rate vs inflation gap with the euro area (the peg twist).
- Non-oil vs headline growth.
- Debt and fiscal context.
- Current account swing.
- What to watch.
- Frame: "early evidence and the risks to watch" (G1.1).
- Done when rows 9.1 and 9.2 are answered with stated limits.

Queue done_when: "Rows 9.1-9.2 answered with limits, charts/s9-* pass".

D-ANSD finished, so the monthly ramp-up chart is in scope. No group objection has arrived (there is no `reviews/group-feedback-1.md`), so build Option A. The group can still object until Wed Nov 11. If they do, a fix task will follow.

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 9.1 | One policy, shock or episode distinctive to Senegal |
| 9.2 | Argued with our own data, limits stated |

Also yours, from "Our extras":
| X2 | Dutch disease with the CFA peg twist |

Section 9 carries most of her 20% "appropriateness of case study and country generalities" criterion. G1 (our own figures from raw data, no copied charts), G2 (rankings "of N") and G5 (axes, units, footnotes and source on every figure) apply to every chart. Wherever the case study compares Senegal with other economies on an index or ratio the data cover widely (for example inflation, the REER change, debt or the current account), give a global and a Sub-Saharan Africa rank and state the direction (what 1 means). If a rank would mean nothing for a measure, say why in the progress file. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.1: "Case study = Option A: oil and gas under the CFA peg, framed as 'Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch.' Fallback B (EU fisheries) only if Ramondo rejects A." What agents do: "Build section 9 from `research/case-study-options.md`. State the limits (about 18 months of production)." Ramondo has been asked whether the "early evidence" framing is fine (email question 3). No reply yet. G1.1 itself is approved and not marked pending, so it needs no `pending_clearance` tag.
- G1.3: "GDP basis = World Bank WDI for every '% of GDP', including FDI (recompute UNCTAD USD flows over WDI GDP)." What agents do: "Footnote where UNCTAD's published % differs." Careful: the IMF DataMapper files hold ratios only. `BCA_NGDPD` is the current account in % of GDP (WEO), not a USD level, and `GGXWDG_NGDP` is debt in % of GDP. Where an approved clean file gives a level you can put over WDI GDP, do that and footnote the IMF's own %. Where only an IMF ratio exists, use it, label it as the IMF's ratio on its own GDP basis, footnote it, and list it for Gate 2.
- G1.4: "2025 FDI shown, labeled preliminary (inflow $36.6M, unexplained)." What agents do: "Chart the 2025 point in a lighter style, with a note." If the case study shows FDI, lean on `charts/s6-inflows-gdp` (WDI basis, 2025 marked with `preliminary_x`) rather than the brief's IMF figures.
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003." Footnote the BACI vs WDI import gap as a data-quality point. For the oil years: BACI to 2024, Senegal's own Comtrade report for 2025 (labeled as Senegal's own report), ANSD for months.
- G1.9: official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) are for dates and legal status only, pending Ramondo. For the 2019 local content law and the 2022 hydrocarbon revenue law, cite the approved BCEAO and IMF files the brief already uses. If anything rests on one of the G1.9 sources, tag it `"pending_clearance": ["G1.9"]`.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals. No API key is needed for now." "Every rank says 'of N' and uses 1 as best." "ANSD's monthly foreign trade bulletins (BMSCE) run through September 2026."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." First oil 11 Jun 2024 and GTA's first well 31 Dec 2024 are in the BCEAO 2024 balance of payments report (printed p.6 and Box 3 p.8), and in `data/clean/policy_case_facts.csv` with quotes. The first LNG cargo date, operator names and shares, barrels per day and the price Senegal receives are not verified, so don't state them. "ANSD first records LNG exports in May 2025" is a data fact you can state.

## Wave 1 source reports (read what your steps need)
- `reviews/wave1/T1.8.md`: your own scoping report. Read "Key facts verified", "Coverage", "Gaps and honest limits" and the AI-CHECK candidates (`reviews/ai-checks/T1.8.md`). With it, `research/case-study-options.md`: 3.2 (verified facts with page references), 3.3 (what we can measure), 3.4 (Dutch disease in plain English, for the From-class box), 3.5 (early numbers: leads to recompute, not numbers to copy), 3.6 (the chart plan), 3.7 (limits to state) and 6 (hand-offs, the T2.9 starting kit).
- `reviews/wave2/D-ANSD.md`: read the "Final report" at the bottom first. It describes `ansd_bmsce_monthly.csv` (columns, units, revisions, version_note), the cross-checks against BCEAO and Comtrade, and "What the series shows (for T2.9)".
- `reviews/wave1/T1.5.md`: `policy_case_facts.csv` (34 dated facts, each with a verified quote) and `policy_national_bceao.csv` (BCEAO 2024 BOP report tables 1, 2, 3, 4, 7 for 2019-2024, and WAEMU inflation by country to Sep 2026). Its T2.9 hand-off is on line 100.
- `reviews/wave1/T1.2.md`: `trade_sen_fuels_hs27.csv` (BACI 2002-2024 and Comtrade 2023-2025 fuel exports) and `trade_sen_comtrade_preview.csv` (every preview record). BACI 2024 crude destinations are on line 129.
- `reviews/wave1/T1.1.md`: `macro_prices.csv` (CPI inflation, official exchange rate, and WDI's REER, which has no Senegal values).
- `reviews/wave1/T1.9.md`: section 9 class links (oil exporters' current account, Sep 8; endowment growth tilts production, Oct 1; Norway's oil-boom borrowing, Oct 8; GDP vs GNI and Ireland, Sep 8). Dutch disease appears only in her guidelines' list of case examples, never in a lecture, and there is no class link yet for the CFA peg or real exchange rates. Don't write that a lecture covered either.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue (verbatim)
Build Option A unless reviews/group-feedback-1.md or DECISIONS.md says otherwise. D-ANSD is done: use data/clean/ansd_bmsce_monthly.csv for the month-by-month oil ramp-up chart, and read the final report at the bottom of reviews/wave2/D-ANSD.md first. Its hand-offs: crude is not printed separately for Jan-May 2023. LNG starts in May 2025. The first large crude month is Sep 2024 while BCEAO dates first oil to 11 Jun 2024, so explain the gap rather than hide it. The Jul 2024 spike is refined products. Senegal still imports crude for its refinery, so don't call refined exports 're-exports of imported crude' without evidence. Three late-2025 totals have two published versions (version_note column), pending Cayden at Gate 2, while the oil lines agree in both. t18_case_study_quick_metrics.csv labels crude_2709_tonnes as thousand tonnes but the values are tonnes. Leads not downloaded: ANSD quarterly GDP (https://www.ansd.sn/node/13548, https://www.ansd.sn/node/13518), list as a data request if needed. FDI % of GDP: the site uses WDI GDP (G1.3, charts/s6-inflows-gdp), while research/case-study-options.md quotes IMF figures, so cite the s6 chart or footnote the IMF number.

## Things to watch (from the orchestrator's read of the inputs)
1. Two lines of the Wave 1 brief are superseded. Section 3.6 says for `s9-export-mix` "Refined products are re-exports of imported crude, say so", and 3.5 says "refined re-exports". D-ANSD treats that as unproven, so don't say it. Section 3.3 says to use the IMF's 2025 FDI share. G1.3 and G1.4 replace that with WDI GDP and a preliminary 2025 point.
2. Other sections already publish overlapping numbers from different sources. Don't contradict them silently:
   - `s3-fuel-export-share`: BACI, crude 0.92 bn USD and 13.5% of exports in 2024. Senegal's own Comtrade report, fuels 43.2% and crude 26.4% in 2025.
   - `s3-fuel-exports-comtrade`: Senegal's report, crude 0.76 bn USD in 2024 and 2.63 bn in 2025, gas 0.21 bn.
   - `s3-structure-2025-comtrade`, `s4-fuel-share` (fuels 31% in 2024, BACI) and `s4-rca-fuels-effect` (the RCA denominator effect).
   - `s3-current-account`: WDI, ends in 2023.
   - `s6-inflows-gdp` (15.6% in 2023, 10.3% in 2024, WDI basis) and `s6-inflows-by-instrument` (intercompany debt, the oil and gas loans).
   - ANSD in FCFA gives crude plus LNG at 11.9% of 2024 exports against 12.3% in Senegal's Comtrade report.
   Name the source of every number. When your number differs from another section's for the same concept, use that section's source or footnote why. Where another section owns a story (RCA in s4, FDI in s6), cite its chart id rather than rebuilding it.
3. The chart plan wants a first-oil marker at June 2024. The schema has no marker field. `charts/s1-income-timeline.json` carries an `events` list (id, x, date, label, description, priority, y), and the `s6-*` charts use `preliminary_x` for points to draw lighter. The app ignores both today, so put the key information in the note or takeaway too, and list every extra field you add in your report so T4.1 can wire it.
4. Currencies: ANSD values are FCFA (`value_std` in billion FCFA), BACI and Comtrade are USD. Don't mix them in one chart without converting. If you convert, use WDI `PA.NUS.FCRF` from `macro_prices.csv` and say so (D-ANSD's cross-checks did the same).
5. `data/clean/t18_imf_datamapper_checks.csv` already holds the IMF series you need (EREER, ENEER, NGDPXO_RPCH, BCA_NGDPD, BCA_GDP, GGXWDG_NGDP, GGRXG_GDP, PCPIPCH, TTT, BFD_GDP), with all economies for the WEO series, so you can rank. The IMF WEO has no Senegal projections past 2025. The World Bank MPO (April 2026) PDF in `data/raw/worldbank/docs/` runs to 2028. Any number you take from a PDF goes into a clean file built by a script, with the page, never typed into a chart.
6. Sources disagree on the 2024-25 current account (IMF, World Bank and BCEAO). Pick one per chart and footnote the others.
7. "What to watch": the World Bank MPO says oil output is "already at capacity" and "eases from its 2025 peak", while ANSD's Jan-Sep 2026 crude value already tops all of 2025. Check ANSD tonnes before repeating either claim, since value also moves with prices.
8. Don't rewrite Wave 1 clean files. Handle the t18 tonnes label in your own code and log it as an AI-CHECK candidate. Don't re-run the two `t18_pull_*.py` scripts: they hit the network and would overwrite raw files.

## How to build it (patterns from the finished sections)
- The section must rebuild from clean data with one command: add `analysis/s9/run_all.py` (see `analysis/s6/run_all.py` or `analysis/s2/run_all.py`). Render `takeaways.md` from computed facts with a `write_text.py` so no number is typed (see `analysis/s6/write_text.py`). Check with `shasum charts/s9-*.json analysis/s9/takeaways.md` before and after a second run. The files must be identical.
- Add an independent check that re-derives the headline numbers a second way (see `analysis/s6/check_numbers.py` or `analysis/s5/check_numbers.py`).
- Copy each chart's source URL and retrieved date from `data/MANIFEST.csv` (Wave 1 case study rows are also in `data/manifest/T1.8.csv`, ANSD rows in `data/manifest/D-ANSD.csv`).
- If you must pull new data from an approved site, save it in `data/raw/<source>/`, build a clean file with a script, append rows to `data/MANIFEST.csv` (append only, keep its CRLF line endings) and write the same rows to `data/manifest/T2.9.csv`. Follow D-ANSD's pattern for raw files over 5 MB (git-ignored in their folder, SHA-256 in the manifest). Never sign in anywhere. Use the web only to check facts on approved sites (`SOURCES.md`).

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables` (denied again this round), `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s9/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s9/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, pdftotext, pdftoppm, curl, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
No other agent runs this round. Still, write only your own files: `analysis/s9/`, `charts/s9-*`, `reviews/wave2/T2.9.md` and `reviews/ai-checks/T2.9.md`, plus, only if you pull new data, new files under `data/raw/<source>/`, a new clean file in `data/clean/`, appended rows in `data/MANIFEST.csv` and `data/manifest/T2.9.csv`. Page text in `content/` is Wave 3 (T3.3 writes `content/s9.md`), so don't write it now. Don't edit another section's files, existing clean files, `config/`, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md` or `queue/`. Don't commit. `python3 scripts/validate_charts.py` checks every file in `charts/` (128 of 128 pass before you start). Make sure every `s9-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row (9.1, 9.2, X2) with the chart ids that answer it, the limits stated, open issues, candidate AI-CHECKS, data requests for data-puller, items for Gate 2, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 05:23 | Cayden Khullar | human prompt | session 96671985-15f9-488b-a118-2bf74818c98c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 05:25 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | T2.9 case study (resume) | session 96671985-15f9-488b-a118-2bf74818c98c

```text
Queue task T2.9: Case study, Option A (section 9) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at 05:25. This is attempt 2 of 2.

Keep a progress file at `reviews/wave2/T2.9.md`. If it already exists, resume from it.

## Resume, don't start over
Attempt 1 started at 02:22 and was cut off by the session limit about 3 minutes in. It left two files:
- `reviews/wave2/T2.9.md`: status, goal, an 11-step plan with no step ticked, the list of files it meant to write, and one progress line.
- `analysis/s9/explore_inputs.py`: a read-only script that prints the shape of every input file. It is not part of the build. Run it (`.venv/bin/python analysis/s9/explore_inputs.py`) if it saves you time, or keep it as a helper.
There are still no `charts/s9-*` files and no `analysis/s9/takeaways.md`. Read the progress file first and carry on from its plan. Change the plan only if you find a reason, and log the reason in the file.

This is the last attempt before the task goes to Cayden. If you are cut off again, the queue marks the task needs_human. So:
- Update the progress file after every step: what's done, what's next, and the exact command to resume.
- Get a complete first version working early (every planned chart passing the validator, plus `takeaways.md` answering 9.1, 9.2 and X2 with limits) before you polish or add extras.

## Your task (copied from WORKFLOW.md section 3, T2.9)

**T2.9 Case study** | `case-study-lead` (Fable) | S5, D-ANSD, Packet 1 (proceeds on Option A unless the group objects by Wed Nov 11) | `research/case-study-options.md` (chart plan in section 3.6), `t18_*` files, `trade_sen_fuels_hs27.csv`, `trade_sen_comtrade_preview.csv`, `policy_national_bceao.csv`, `policy_case_facts.csv`, `macro_prices.csv`, `data/raw/imf/datamapper/` | `charts/s9-*`, `analysis/s9/`
- Oil arrival (exports by product 2019-2025, destinations, and a month-by-month ramp-up from ANSD if D-ANSD got it).
- Real exchange rate vs inflation gap with the euro area (the peg twist).
- Non-oil vs headline growth.
- Debt and fiscal context.
- Current account swing.
- What to watch.
- Frame: "early evidence and the risks to watch" (G1.1).
- Done when rows 9.1 and 9.2 are answered with stated limits.

Queue done_when: "Rows 9.1-9.2 answered with limits, charts/s9-* pass".

D-ANSD finished, so the monthly ramp-up chart is in scope. No group objection has arrived (there is no `reviews/group-feedback-1.md`), so build Option A. The group can still object until Wed Nov 11. If they do, a fix task will follow.

## Rules for every analyst (WORKFLOW.md section 3, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
| 9.1 | One policy, shock or episode distinctive to Senegal |
| 9.2 | Argued with our own data, limits stated |

Also yours, from "Our extras":
| X2 | Dutch disease with the CFA peg twist |

Section 9 carries most of her 20% "appropriateness of case study and country generalities" criterion. G1 (our own figures from raw data, no copied charts), G2 (rankings "of N") and G5 (axes, units, footnotes and source on every figure) apply to every chart. Wherever the case study compares Senegal with other economies on an index or ratio the data cover widely (for example inflation, the REER change, debt or the current account), give a global and a Sub-Saharan Africa rank and state the direction (what 1 means). If a rank would mean nothing for a measure, say why in the progress file. Takeaways are site text: plain English, short sentences, no em dashes or semicolons.

## DECISIONS.md items that apply
- G1.1: "Case study = Option A: oil and gas under the CFA peg, framed as 'Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch.' Fallback B (EU fisheries) only if Ramondo rejects A." What agents do: "Build section 9 from `research/case-study-options.md`. State the limits (about 18 months of production)." Ramondo has been asked whether the "early evidence" framing is fine (email question 3). No reply yet. G1.1 itself is approved and not marked pending, so it needs no `pending_clearance` tag.
- G1.3: "GDP basis = World Bank WDI for every '% of GDP', including FDI (recompute UNCTAD USD flows over WDI GDP)." What agents do: "Footnote where UNCTAD's published % differs." Careful: the IMF DataMapper files hold ratios only. `BCA_NGDPD` is the current account in % of GDP (WEO), not a USD level, and `GGXWDG_NGDP` is debt in % of GDP. Where an approved clean file gives a level you can put over WDI GDP, do that and footnote the IMF's own %. Where only an IMF ratio exists, use it, label it as the IMF's ratio on its own GDP basis, footnote it, and list it for Gate 2.
- G1.4: "2025 FDI shown, labeled preliminary (inflow $36.6M, unexplained)." What agents do: "Chart the 2025 point in a lighter style, with a note." If the case study shows FDI, lean on `charts/s6-inflows-gdp` (WDI basis, 2025 marked with `preliminary_x`) rather than the brief's IMF figures.
- G1.5: "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003." Footnote the BACI vs WDI import gap as a data-quality point. For the oil years: BACI to 2024, Senegal's own Comtrade report for 2025 (labeled as Senegal's own report), ANSD for months.
- G1.9: official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) are for dates and legal status only, pending Ramondo. For the 2019 local content law and the 2022 hydrocarbon revenue law, cite the approved BCEAO and IMF files the brief already uses. If anything rests on one of the G1.9 sources, tag it `"pending_clearance": ["G1.9"]`.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals. No API key is needed for now." "Every rank says 'of N' and uses 1 as best." "ANSD's monthly foreign trade bulletins (BMSCE) run through September 2026."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." First oil 11 Jun 2024 and GTA's first well 31 Dec 2024 are in the BCEAO 2024 balance of payments report (printed p.6 and Box 3 p.8), and in `data/clean/policy_case_facts.csv` with quotes. The first LNG cargo date, operator names and shares, barrels per day and the price Senegal receives are not verified, so don't state them. "ANSD first records LNG exports in May 2025" is a data fact you can state.

## Wave 1 source reports (read what your steps need)
- `reviews/wave1/T1.8.md`: your own scoping report. Read "Key facts verified", "Coverage", "Gaps and honest limits" and the AI-CHECK candidates (`reviews/ai-checks/T1.8.md`). With it, `research/case-study-options.md`: 3.2 (verified facts with page references), 3.3 (what we can measure), 3.4 (Dutch disease in plain English, for the From-class box), 3.5 (early numbers: leads to recompute, not numbers to copy), 3.6 (the chart plan), 3.7 (limits to state) and 6 (hand-offs, the T2.9 starting kit).
- `reviews/wave2/D-ANSD.md`: read the "Final report" at the bottom first. It describes `ansd_bmsce_monthly.csv` (columns, units, revisions, version_note), the cross-checks against BCEAO and Comtrade, and "What the series shows (for T2.9)".
- `reviews/wave1/T1.5.md`: `policy_case_facts.csv` (34 dated facts, each with a verified quote) and `policy_national_bceao.csv` (BCEAO 2024 BOP report tables 1, 2, 3, 4, 7 for 2019-2024, and WAEMU inflation by country to Sep 2026). Its T2.9 hand-off is on line 100.
- `reviews/wave1/T1.2.md`: `trade_sen_fuels_hs27.csv` (BACI 2002-2024 and Comtrade 2023-2025 fuel exports) and `trade_sen_comtrade_preview.csv` (every preview record). BACI 2024 crude destinations are on line 129.
- `reviews/wave1/T1.1.md`: `macro_prices.csv` (CPI inflation, official exchange rate, and WDI's REER, which has no Senegal values).
- `reviews/wave1/T1.9.md`: section 9 class links (oil exporters' current account, Sep 8; endowment growth tilts production, Oct 1; Norway's oil-boom borrowing, Oct 8; GDP vs GNI and Ireland, Sep 8). Dutch disease appears only in her guidelines' list of case examples, never in a lecture, and there is no class link yet for the CFA peg or real exchange rates. Don't write that a lecture covered either.
- `reviews/setup-check.md`: row counts and year ranges of every input file.

## Task notes from the queue (verbatim)
Build Option A unless reviews/group-feedback-1.md or DECISIONS.md says otherwise. D-ANSD is done: use data/clean/ansd_bmsce_monthly.csv for the month-by-month oil ramp-up chart, and read the final report at the bottom of reviews/wave2/D-ANSD.md first. Its hand-offs: crude is not printed separately for Jan-May 2023. LNG starts in May 2025. The first large crude month is Sep 2024 while BCEAO dates first oil to 11 Jun 2024, so explain the gap rather than hide it. The Jul 2024 spike is refined products. Senegal still imports crude for its refinery, so don't call refined exports 're-exports of imported crude' without evidence. Three late-2025 totals have two published versions (version_note column), pending Cayden at Gate 2, while the oil lines agree in both. t18_case_study_quick_metrics.csv labels crude_2709_tonnes as thousand tonnes but the values are tonnes. Leads not downloaded: ANSD quarterly GDP (https://www.ansd.sn/node/13548, https://www.ansd.sn/node/13518), list as a data request if needed. FDI % of GDP: the site uses WDI GDP (G1.3, charts/s6-inflows-gdp), while research/case-study-options.md quotes IMF figures, so cite the s6 chart or footnote the IMF number.

## Things to watch (from the orchestrator's read of the inputs)
1. Two lines of the Wave 1 brief are superseded. Section 3.6 says for `s9-export-mix` "Refined products are re-exports of imported crude, say so", and 3.5 says "refined re-exports". D-ANSD treats that as unproven, so don't say it. Section 3.3 says to use the IMF's 2025 FDI share. G1.3 and G1.4 replace that with WDI GDP and a preliminary 2025 point.
2. Other sections already publish overlapping numbers from different sources. Don't contradict them silently:
   - `s3-fuel-export-share`: BACI, crude 0.92 bn USD and 13.5% of exports in 2024. Senegal's own Comtrade report, fuels 43.2% and crude 26.4% in 2025.
   - `s3-fuel-exports-comtrade`: Senegal's report, crude 0.76 bn USD in 2024 and 2.63 bn in 2025, gas 0.21 bn.
   - `s3-structure-2025-comtrade`, `s4-fuel-share` (fuels 31% in 2024, BACI) and `s4-rca-fuels-effect` (the RCA denominator effect).
   - `s3-current-account`: WDI, ends in 2023.
   - `s6-inflows-gdp` (15.6% in 2023, 10.3% in 2024, WDI basis) and `s6-inflows-by-instrument` (intercompany debt, the oil and gas loans).
   - ANSD in FCFA gives crude plus LNG at 11.9% of 2024 exports against 12.3% in Senegal's Comtrade report.
   Name the source of every number. When your number differs from another section's for the same concept, use that section's source or footnote why. Where another section owns a story (RCA in s4, FDI in s6), cite its chart id rather than rebuilding it.
3. The chart plan wants a first-oil marker at June 2024. The schema has no marker field. `charts/s1-income-timeline.json` carries an `events` list (id, x, date, label, description, priority, y), and the `s6-*` charts use `preliminary_x` for points to draw lighter. The app ignores both today, so put the key information in the note or takeaway too, and list every extra field you add in your report so T4.1 can wire it.
4. Currencies: ANSD values are FCFA (`value_std` in billion FCFA), BACI and Comtrade are USD. Don't mix them in one chart without converting. If you convert, use WDI `PA.NUS.FCRF` from `macro_prices.csv` and say so (D-ANSD's cross-checks did the same).
5. `data/clean/t18_imf_datamapper_checks.csv` already holds the IMF series you need (EREER, ENEER, NGDPXO_RPCH, BCA_NGDPD, BCA_GDP, GGXWDG_NGDP, GGRXG_GDP, PCPIPCH, TTT, BFD_GDP), with all economies for the WEO series, so you can rank. The IMF WEO has no Senegal projections past 2025. The World Bank MPO (April 2026) PDF in `data/raw/worldbank/docs/` runs to 2028. Any number you take from a PDF goes into a clean file built by a script, with the page, never typed into a chart.
6. Sources disagree on the 2024-25 current account (IMF, World Bank and BCEAO). Pick one per chart and footnote the others.
7. "What to watch": the World Bank MPO says oil output is "already at capacity" and "eases from its 2025 peak", while ANSD's Jan-Sep 2026 crude value already tops all of 2025. Check ANSD tonnes before repeating either claim, since value also moves with prices.
8. Don't rewrite Wave 1 clean files. Handle the t18 tonnes label in your own code and log it as an AI-CHECK candidate. Don't re-run the two `t18_pull_*.py` scripts: they hit the network and would overwrite raw files.

## How to build it (patterns from the finished sections)
- The section must rebuild from clean data with one command: add `analysis/s9/run_all.py` (see `analysis/s6/run_all.py` or `analysis/s2/run_all.py`). Render `takeaways.md` from computed facts with a `write_text.py` so no number is typed (see `analysis/s6/write_text.py`). Check with `shasum charts/s9-*.json analysis/s9/takeaways.md` before and after a second run. The files must be identical.
- Add an independent check that re-derives the headline numbers a second way (see `analysis/s6/check_numbers.py` or `analysis/s5/check_numbers.py`).
- Copy each chart's source URL and retrieved date from `data/MANIFEST.csv` (Wave 1 case study rows are also in `data/manifest/T1.8.csv`, ANSD rows in `data/manifest/D-ANSD.csv`).
- If you must pull new data from an approved site, save it in `data/raw/<source>/`, build a clean file with a script, append rows to `data/MANIFEST.csv` (append only, keep its CRLF line endings) and write the same rows to `data/manifest/T2.9.csv`. Follow D-ANSD's pattern for raw files over 5 MB (git-ignored in their folder, SHA-256 in the manifest). Never sign in anywhere. Use the web only to check facts on approved sites (`SOURCES.md`).

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s9/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s9/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, pdftotext, pdftoppm, curl, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files.

## Running alongside you
No other agent runs this round. Still, write only your own files: `analysis/s9/`, `charts/s9-*`, `reviews/wave2/T2.9.md` and `reviews/ai-checks/T2.9.md`, plus, only if you pull new data, new files under `data/raw/<source>/`, a new clean file in `data/clean/`, appended rows in `data/MANIFEST.csv` and `data/manifest/T2.9.csv`. Page text in `content/` is Wave 3 (T3.3 writes `content/s9.md`), so don't write it now. Don't edit another section's files, existing clean files, `config/`, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md` or `queue/`. Don't commit. `python3 scripts/validate_charts.py` checks every file in `charts/` (128 of 128 pass before you start). Make sure every `s9-*` file passes and say so in your report.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row (9.1, 9.2, X2) with the chart ids that answer it, the limits stated, open issues, candidate AI-CHECKS, data requests for data-puller, items for Gate 2, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 06:32 | Cayden Khullar | human prompt | session f4d98c1f-00d5-4c8b-9f5e-8117a124c380

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 06:51 | Cayden Khullar | human prompt | session a20bc889-9f1f-462a-898b-18e9783541e4

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 06:58 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.1 profile and governance pages | session a20bc889-9f1f-462a-898b-18e9783541e4

```text
Queue task T3.1: Profile and governance pages (sections 1 and 2) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at about 06:58. This is attempt 1 of 2. Nothing exists yet: no `content/s1.md`, no `content/s2.md`, no progress file.

Keep a progress file at `reviews/wave3/T3.1.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.1 | Profile and governance pages | `research-writer` (Opus) | Gate 2 | `content/s1.md`, `content/s2.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s1.md and content/s2.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Cayden reviews the Wave 2 takeaways at Gate 2, so a few calls on your pages are still open (below). Write those sentences so they are easy to swap afterwards.

## Your rows of RUBRIC-CHECKLIST.md
| 1.1 | Geography, population, official language(s), political system, capital |
| 1.2 | Historical trajectory: development phases, structural breaks |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average |
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series |
| 2.2 | Population below $2.15/day, Gini |
| 2.3 | B-READY / Doing Business rank and score vs region |
| 2.4 | WGI six dimensions, radar or table |
| 2.5 | Corruption Perceptions Index rank and trend |
| 2.6 | Logistics Performance Index |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment |

The "Where" column of each row in `RUBRIC-CHECKLIST.md` names the charts that answer it. Section 1 counts toward her 20% "appropriateness of case study and country generalities" criterion. Section 2's ranks are her guiding principle G2 ("Rankings, e.g. 'ranks 4th in its region on Rule of Law (WGI)'"). CLAUDE.md rule 5: answer her questions, not just show data. So open each row with the answer, then the evidence and ranks.

## DECISIONS.md items that apply
- G1.10: "Election details left off (vote shares, seats, party names exist only in news)." What agents do: "Profile says who is president (World Bank source) and nothing more."
- G1.6: "Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo on which she prefers." What agents do: "Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM)." `s2-poverty-215` and `s2-poverty-300` carry `pending_clearance` G1.6, so the text says the line choice is still pending (CLAUDE.md: a "(pending clearance)" note in text).
- G1.7: "Business climate: B-READY 2025 is the main measure, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities." What agents do: "B-READY has no overall rank, so show pillar scores vs peers."
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.11: class dates are accepted as inferred. This only matters if you mention a lecture date.
- Also settled in Wave 1: "WGI ranks are computed from the estimate (the percentile was retired). Every rank says 'of N' and uses 1 as best." "Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023."
- CLAUDE.md country facts: rankings use Sub-Saharan Africa (World Bank grouping), and WAEMU or ECOWAS where it helps. Peers are Côte d'Ivoire, Ghana and Mali plus the Sub-Saharan aggregate. The CFA franc is pegged to the euro. "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use."

## Wave 1 and Wave 2 reports to read
- `research/profile-brief.md` (T1.6): "How to use this brief", sections 1 to 8, "9. Cautions and source conflicts" and "11. Sources". Profile facts come only from its approved citations. Section 10 ("Needs an approved source") stays off the site. `reviews/wave1/T1.6.md`: "Gaps and limits", "Anything not on the approved list" and "Notes for other tasks". Its candidates in `reviews/ai-checks/T1.6.md` show two drafting slips to avoid (a wrong "weakest year since 2002" and details the sources did not say).
- `reviews/wave1/T1.1.md` (macro and governance data): "In short", "Changes in the sources the plan did not expect" (WGI percentile retired, the $3.00 line, B-READY) and "Flags for the Wave 2 analysts".
- `reviews/wave1/T1.9.md`: "The mapping" rows for sections 1 and 2, which the app's From-class box shows.
- `reviews/wave2/T2.1.md` and `reviews/wave2/T2.2.md`: the final report at the bottom of each, with decisions and open issues. `reviews/ai-checks/T2.1.md` and `reviews/ai-checks/T2.2.md` list what earlier drafts got wrong. Don't bring those errors back.
- Your main inputs: `analysis/s1/takeaways.md` and `analysis/s2/takeaways.md` (each has a ranks list and data-quality notes), and the chart files `charts/s1-*.json` (11) and `charts/s2-*.json` (21).

## Task notes from the queue (verbatim)
"From T2.10 (reviews/wave2-report.md): Gate 2 items still open on these pages, so write them so they are easy to change: how strictly to read G1.10 in the s1 facts table ('elected in 2024' and how presidents are elected), which 'top quarter' counting rule s2 uses, and whether internal ids in chart notes (G1.2, T1.3) become plain words on the page. The two poverty charts carry pending_clearance G1.6, so the page shows both lines as DECISIONS.md says."

## Things to watch (from the orchestrator's read of the inputs)
1. **G1.10.** The s1 takeaway for row 1.1 explains how the president is elected (direct universal vote, absolute majority, five-year term, two terms at most, the 2016 referendum) and then says "By decision G1.10 the profile names the president and gives no other election details". It contradicts itself. Your agent instructions follow the approved decision, so on the page: describe the political system (a republic under the 2001 constitution, a president, and a government led by a prime minister) and name the president, but leave out how and when presidents are elected. Put the fuller wording in the progress file as a ready alternative in case Cayden loosens G1.10 at Gate 2. You can't edit `s1-facts-table`, which still shows the election details. List that in your report as a Gate 2 item, and write the self-contradicting takeaway up as an AI-CHECK candidate.
2. **"Top quarter".** `analysis/s2/takeaways.md` says Senegal is in the "top quarter of Sub-Saharan Africa on 9 of 12 current index measures". It counts a rank as top quarter when (rank minus 1) / (N minus 1) is 0.25 or less, so 7 of 27 counts. A rank/N rule gives a smaller count. Gate 2 picks the rule. Lead with the ranks themselves ("of N", direction stated). If you keep the summary, say the counting rule in plain words in the same place, and note in the progress file that the count depends on the rule. Don't compute the other count yourself. If the page needs it, request it from the section-analyst in your report.
3. **Internal ids.** 13 chart files in sections 1, 2, 7 and 9 cite internal ids such as G1.6 or T1.3 in their notes. In page text, say it in plain words ("pending our professor's approval of the source", "the World Bank's April 2025 data archive"). Keep the "(pending clearance)" marker that CLAUDE.md requires. Whether the chart notes change is a Gate 2 call, so leave them.
4. **Ranks.** Every index (B-READY pillars, Doing Business 2020, the six WGI dimensions, CPI, LPI, and HDI on the profile page) gets its global and Sub-Saharan rank "of N" with the direction, plus one line on what it means for trade and investment (row 2.7). The ranks lists in the takeaways give N, year and direction for each. B-READY has no overall rank, so give pillar scores against the peers and say why there is no rank.
5. **Sources that disagree.** The takeaways already pick one source where sources differ (population: WDI 2025, not the World Bank country page's undated figure. Area: WDI. Life expectancy: WDI on the chart, UNDP inside the HDI). Use the takeaways' choice and name the source.
6. **Numbers.** Every number comes from a chart file or a takeaway, in the form written there. Never compute, re-round or type one, and never bring in a number from the briefs that no chart or takeaway carries. If you need a number that doesn't exist, list it as a request for the section-analyst.

## How the site shows your page
- The app (`app/src/components/PageParts.tsx`, `app/src/components/Markdown.tsx`, `app/src/lib/embeds.ts`) loads `content/<name>.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows the title and a one-line lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. Any chart of the section you don't place is shown after your text. So place every s1 chart in `content/s1.md` and every s2 chart in `content/s2.md`, once each, next to the text that cites it.
- The app draws the From-class box from `config/class_links.json`. You don't write that box and you don't edit that file. You may mention a lecture in the text the way `content/s3.md` does ("(class, Sep 8, config/class_links.json)"), only where that file lists it.
- Follow the shape of `content/s3.md`, a draft page written by the section 3 analyst: one `#` title line, a short intro, then one `##` heading per rubric question, with the answer first, the evidence and ranks, and the chart placements.
- Cite with the chart id in parentheses after the claim, for example "(s2-cpi-ranks)", or with a named approved source and its URL for a fact that no chart carries.

## Check your pages
Run `python3 scripts/check_content.py s1 s2`. The orchestrator wrote it this round (standard library only, read it if a message is unclear). It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. Its number search is plain text over `charts/*.json` and `analysis/*/takeaways.md`, so a number written in a different form from its source shows up as a warning. Use the form the takeaway or chart uses.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run Python as `python3 <relative path>` or `.venv/bin/python <relative path>`. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. WebFetch only to check a citation on an approved site (`SOURCES.md`).

## Running alongside you
Two other agents start at the same time: T3.2 (research-writer, `content/s7.md`) and T3.3 (case-study-lead, `content/s9.md`, which also re-runs `analysis/s9/`). Write only `content/s1.md`, `content/s2.md`, `reviews/wave3/T3.1.md` and `reviews/ai-checks/T3.1.md`. Don't edit chart files, takeaways, `analysis/`, `data/`, `config/`, `scripts/`, `content/s3.md`, `content/s4.md`, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/` or another agent's files. Don't commit. If you find a wrong number or claim in a chart or takeaway, don't fix it there: write it up as an AI-CHECK candidate and list it in your report as a fix for the section-analyst.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart ids that answer it, the checker's final output (errors and the warnings you left), claims you couldn't source, number requests for the section-analyst, every sentence that depends on an open Gate 2 item with its alternative wording, candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 06:59 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.2 trade policy page | session a20bc889-9f1f-462a-898b-18e9783541e4

```text
Queue task T3.2: Trade policy page (section 7) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at about 06:58. This is attempt 1 of 2. Nothing exists yet: no `content/s7.md`, no progress file.

Keep a progress file at `reviews/wave3/T3.2.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.2 | Trade policy page | `research-writer` (Opus) | Gate 2 | `content/s7.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s7.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Section 7 has no open Gate 2 call of its own, but 11 of its facts wait on Ramondo (G1.9, below), so write those sentences so they are easy to switch.

## Your rows of RUBRIC-CHECKLIST.md
| 7.1 | WTO membership, average MFN applied tariff, peak tariffs |
| 7.2 | PTAs: partner, year in force, scope (goods / services / investment) |
| 7.3 | Regional bloc and stage of integration (FTA, CU, common market) |
| 7.4 | Non-tariff measures (TRAINS): SPS, TBT, licensing |
| 7.5 | BITs in force: how many, which partners |
| 7.6 | SEZs / export processing zones and their role in FDI |
| 7.7 | Recent restrictions or controversies |

The "Where" column of each row in `RUBRIC-CHECKLIST.md` names the charts that answer it. Section 7 is part of her 35% "depth of trade and FDI analysis" criterion. Her guiding principles G2 (rankings "of N") and G3 (only approved or pre-cleared sources) apply. CLAUDE.md rule 5: answer her questions, not just show data. So open each row with the answer, then the evidence.

## DECISIONS.md items that apply
- G1.9: "Official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo." What agents do: "Until cleared, every fact from these carries `pending_clearance` in its note and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA)." The fallbacks in `SOURCES.md` ("Needs clearance"): ECOWAS, the BCEAO chronology for the 29 Jan 2025 exit, with the suspensions left out. AfCFTA, the WTO RTA database (in force 30 May 2019, Senegal is a party). AGOA, the WTO preference database (Senegal is a beneficiary, no end date). SEZ law terms, the 2017 WTO Trade Policy Review's description. So the approved fallback carries the main statement, and official-text detail with no approved fallback appears only with "(pending clearance)" in the text. G1.9 also dropped the WCO HS table (use WITS section names).
- Also settled in Wave 1: "Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." And: "Investment treaties: saved from the UNCTAD IIA Navigator on Nov 8 (Cayden passed the browser check in his Chrome). 29 BITs, 21 in force, plus 15 treaties with investment provisions, in `data/clean/policy_bits.csv`. The 2017 WTO count (28 signed, 16 in force) is now just history." And: "Every rank says 'of N' and uses 1 as best."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." Senegal is in WAEMU (customs union plus monetary union) and ECOWAS.

## Wave 1 and Wave 2 reports to read
- `research/policy-brief.md` (T1.7): the plain-English brief for 7.1 to 7.7, with sources by paragraph or PDF page, plus "Source notes and discrepancies" and the "Glossary" (useful for plain English). Many rules are "as of 2017" (the WTO Trade Policy Review), so label them that way. The "Needs an approved source" list stays off the site. Watch list: the WAEMU Treaty date is 10 Jan 1994 in two sources and 11 Jan 1994 in the 2017 review.
- `research/policy-sources.md`: qualitative findings with links and 8 source discrepancies.
- `reviews/wave1/T1.7.md`: "Gaps", "Anything not approved" and "Notes for other tasks". Its candidates (`reviews/ai-checks/T1.7.md`) include a near miss where the agent's own background knowledge about the AfCFTA was out of date.
- `reviews/wave1/T1.5.md` (the policy data): "Gaps and limits" (NTMs are old: Senegal 2012, Côte d'Ivoire 2012, Ghana 2014, no Mali data. No approved source names today's SEZs or measures FDI in them. DESTA and the WTO RTA list still show Burkina Faso, Mali and Niger in ECOWAS. AfCFTA's entry into force is 30 May 2019 in the WTO and the AU status list but 22 May 2019 on one AU page) and "Anything not approved".
- `reviews/wave1/T1.9.md`: the section 7 class links (infant industry, Oct 29. The Juhasz blockade reading, Oct 29. Investment promotion instead of protection, Oct 29. Tariffs are one tool, Sep 3). Its gap: the trade policy unit (tariffs, the WTO, rules of origin) had not been taught yet, so don't write that a lecture covered it.
- `reviews/wave2/T2.8.md`: the final report at the bottom (the pending list, the `G19_STATUS` switch, the tariff rank rule). `reviews/ai-checks/T2.8.md` lists what earlier drafts got wrong (typed dates, overstated takeaways, a "1 = highest" tariff rank that read as good news, the scope of WAEMU and ECOWAS depending on the DESTA measure). Don't bring those errors back.
- Your main inputs: `analysis/s7/takeaways.md` (with its ranks list, data-quality notes, "Pending clearance (G1.9)" list and class links) and the chart files `charts/s7-*.json` (17).

## Task notes from the queue (verbatim)
"From T2.10: 11 facts on 5 charts (s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions, s7-sez-regime) carry pending_clearance G1.9, each with its approved fallback. Mark them '(pending clearance)' in the text. When Ramondo answers, set G19_STATUS in analysis/s7/common.py and re-run analysis/s7/run_all.py. The Woodside v. Senegal investor name stays off unless Cayden saves UNCTAD's case page (optional, in queue/NEEDS-YOU.md). The NTM inventory is from 2012, so say so."

(You don't run `analysis/s7/run_all.py` or touch `G19_STATUS`. That happens when Ramondo answers.)

## Things to watch (from the orchestrator's read of the inputs)
1. **Pending facts.** When Ramondo answers, the s7 charts and takeaways re-render and the page has to follow. So keep each "(pending clearance)" sentence short and self-contained, and list every one in the progress file with the chart it rests on, its fallback wording, and the wording to use if the source is cleared or rejected. Use the takeaways' "Pending clearance (G1.9)" list as your checklist, so all 11 facts are covered.
2. **Tariff rank.** Say what 1 means, how ties count and what N counts, as the takeaway does (1 = lowest applied average, ties share the best rank, the EU counts once). A low rank here is not a good or bad grade by itself, so explain it in plain words.
3. **Investment treaties.** 29 signed, 21 in force, plus 15 treaties with investment provisions, from the UNCTAD IIA Navigator. The 2017 WTO count is history only. If you cite the manifest, the real row for `policy_bits.csv` is the one from Nov 8 (the older T1.5 row is marked SUPERSEDED).
4. **Woodside v. Senegal.** Keep the investor's name off the page. Mention an investor-state case only as the s7 takeaway and charts word it.
5. **NTMs.** Senegal's inventory is from 2012. Say so wherever you use it.
6. **Background knowledge.** What you remember about the AfCFTA, AGOA, the EU EPA or ECOWAS may be out of date. Use only what the takeaways, charts and briefs say, with their sources.
7. **SEZs and FDI (7.6).** No approved source measures FDI in Senegal's zones. Say that plainly. For FDI by source, cite the chart the takeaway cites (`s7-bits-fdi-sources`, or section 6's `s6-stock-by-source`). The Wave 2 merge found sections 6 and 7 agree on every shared economy.
8. **Internal ids.** Five s7 charts cite internal ids such as G1.9 or T1.5 in their notes. In page text, say it in plain words ("pending our professor's approval of the source") and keep the "(pending clearance)" marker. Whether the chart notes change is a Gate 2 call, so leave them.
9. **Numbers.** Every number comes from a chart file or a takeaway, in the form written there. Never compute, re-round or type one, and never bring in a number from the briefs that no chart or takeaway carries. If you need a number that doesn't exist, list it as a request for the section-analyst.

## How the site shows your page
- The app (`app/src/components/PageParts.tsx`, `app/src/components/Markdown.tsx`, `app/src/lib/embeds.ts`) loads `content/<name>.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows the title and a one-line lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. Any chart of the section you don't place is shown after your text. So place every s7 chart once, next to the text that cites it.
- The app draws the From-class box from `config/class_links.json`. You don't write that box and you don't edit that file. You may mention a lecture in the text the way `content/s3.md` does ("(class, Sep 8, config/class_links.json)"), only where that file lists it.
- Follow the shape of `content/s3.md`, a draft page written by the section 3 analyst: one `#` title line, a short intro, then one `##` heading per rubric question, with the answer first, the evidence, and the chart placements.
- Cite with the chart id in parentheses after the claim, for example "(s7-tariff-ranks)", or with a named approved source and its URL for a fact that no chart carries.

## Check your page
Run `python3 scripts/check_content.py s7`. The orchestrator wrote it this round (standard library only, read it if a message is unclear). It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. Its number search is plain text over `charts/*.json` and `analysis/*/takeaways.md`, so a number written in a different form from its source shows up as a warning. Use the form the takeaway or chart uses.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run Python as `python3 <relative path>` or `.venv/bin/python <relative path>`. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. WebFetch only to check a citation on an approved site (`SOURCES.md`).

## Running alongside you
Two other agents start at the same time: T3.1 (research-writer, `content/s1.md` and `content/s2.md`) and T3.3 (case-study-lead, `content/s9.md`, which also re-runs `analysis/s9/`). Write only `content/s7.md`, `reviews/wave3/T3.2.md` and `reviews/ai-checks/T3.2.md`. Don't edit chart files, takeaways, `analysis/`, `data/`, `config/`, `scripts/`, `content/s3.md`, `content/s4.md`, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/` or another agent's files. Don't commit. If you find a wrong number or claim in a chart or takeaway, don't fix it there: write it up as an AI-CHECK candidate and list it in your report as a fix for the section-analyst.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart ids that answer it, the checker's final output (errors and the warnings you left), every "(pending clearance)" sentence with its switch wording, claims you couldn't source, number requests for the section-analyst, candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 06:59 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | T3.3 case study page | session a20bc889-9f1f-462a-898b-18e9783541e4

```text
Queue task T3.3: Case study page (section 9) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at about 06:58. This is attempt 1 of 2. Nothing exists yet for this task: no `content/s9.md`, no progress file. `analysis/s9/` holds T2.9's finished build (14 charts, `takeaways.md`, `run_all.py`, `check_numbers.py`, `verify_rerun.py`), adjusted by the T2.10 merge.

Keep a progress file at `reviews/wave3/T3.3.md`. If it already exists, resume from it.

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.3 | Case study page | `case-study-lead` (Fable) | Gate 2 | `content/s9.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s9.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Several Gate 2 calls on section 9 are still open (below), so write those sentences so they are easy to swap afterwards. No group objection to Option A has arrived (there is no `reviews/group-feedback-1.md`), and the group's deadline is Wed Nov 11.

## Your rows of RUBRIC-CHECKLIST.md
| 9.1 | One policy, shock or episode distinctive to Senegal |
| 9.2 | Argued with our own data, limits stated |

Also yours, from "Our extras":
| X2 | Dutch disease with the CFA peg twist |

Section 9 carries most of her 20% "appropriateness of case study and country generalities" criterion. G1 (our own figures), G2 (rankings "of N" with direction) and G5 (every figure sourced) apply. CLAUDE.md rule 5: answer her questions, not just show data.

## DECISIONS.md items that apply
- G1.1: "Case study = Option A: oil and gas under the CFA peg, framed as 'Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch.' Fallback B (EU fisheries) only if Ramondo rejects A." What agents do: "State the limits (about 18 months of production). The group can object in Packet 1 by Wed Nov 11."
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'." Section 9's debt and current account ratios use the IMF's, the World Bank's or BCEAO's own GDP basis, footnoted. That exception is open at Gate 2.
- G1.4: "2025 FDI shown, labeled preliminary." If the page mentions FDI, cite `s6-inflows-gdp` (WDI basis).
- G1.5: BACI to 2024 for product mix, Senegal's own Comtrade report for 2025 (labeled as Senegal's own report), ANSD for months.
- G1.9: official texts are for dates and legal status only, pending Ramondo. Anything resting on them carries "(pending clearance)" in the text.
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." First oil 11 Jun 2024 and GTA's first well 31 Dec 2024 are in the BCEAO 2024 balance of payments report, and in `data/clean/s9_case_timeline.csv` with checked quotes.

## Wave 1 and Wave 2 reports to read
- `research/case-study-options.md`: 3.1 (the story in plain English), 3.4 (Dutch disease and the real exchange rate in plain English) and 3.7 (limits to state). Superseded lines: 3.6's "Refined products are re-exports of imported crude" and 3.5's "refined re-exports" (unproven, don't say them), and 3.3's IMF FDI share (G1.3 and G1.4 replace it).
- `reviews/wave1/T1.8.md`: "Key facts verified", "Gaps and honest limits", and the candidates in `reviews/ai-checks/T1.8.md`.
- `reviews/wave1/T1.9.md`: the section 9 class links (oil exporters' current account, Sep 8. Endowment growth tilts production, Oct 1. Norway's oil-boom borrowing, Oct 8. GDP vs GNI and Ireland, Sep 8). Dutch disease appears only in her guidelines' list of case examples, never in a lecture, and no lecture covered the CFA peg or real exchange rates. Don't write that one did.
- `reviews/wave2/T2.9.md`: "Decisions and open issues" and the final report. `reviews/ai-checks/T2.9.md` (6 candidates) and `reviews/ai-checks/T2.10.md` (4 merge changes to section 9) list what earlier drafts got wrong. Don't bring those errors back.
- `reviews/wave2-report.md`, "What the merge changed", items 4 to 7 (refinery wording, crude vs crude and gas, the 2016 GTA quote, the 6.1% growth source).
- Your main input: `analysis/s9/takeaways.md` (framing paragraph, the five-point 9.2 argument, the 10 limits, the X2 verdict, the ranks list, "Source choices and disagreements", "Charts in this section (14)" and "Hand-offs"), and `charts/s9-*.json`.

## Task notes from the queue (verbatim)
"From T2.9: build content/s9.md from analysis/s9/takeaways.md (the framing paragraph, the five-point 9.2 argument, the 10 limits and the X2 verdict) and follow its Hand-offs section: place charts with [[chart:<id>]] in the order of its chart list. Never state the first LNG cargo date, operator names, barrels per day or the price Senegal receives (no approved source). For the 2016 gas find, use the s9_case_timeline.csv row disc_2016: T2.10 found that IMF CR 19/28 PDF p.8 para 8 names the Grand Tortue Ahmeyim (GTA) field in 2016, so naming GTA is sourced (cite p.8, not p.5). From T2.10: the 9.1 framing in analysis/s9/write_text.py types six facts (the 1999 peg and its 655.957 rate, the 2014 and 2016 finds, the 2022 expected start, the 74.4% pre-audit debt). All are right and already in data/clean/s9_case_timeline.csv (peg_1999, disc_2014, disc_2016, imf_2019_start_2022, debt_revision_2023). Make write_text.py read them from there, re-run analysis/s9/run_all.py and check_numbers.py, and confirm takeaways.md is unchanged. The s9-export-mix HS 2711 line is now 'Petroleum gas' (butane before 2025), so on the page 'crude oil and gas' means HS 2709 plus 2711. From-class box: the four lecture links listed in takeaways.md plus research/case-study-options.md 3.4. Dutch disease and the CFA peg were not covered in a lecture, so don't say they were."

## Things to watch (from the orchestrator's read of the inputs)
1. **Do the write_text.py change first, and prove nothing moved.** Before editing, save the output of `shasum charts/s9-*.json analysis/s9/takeaways.md data/clean/s9_case_timeline.csv data/MANIFEST.csv` into your progress file. Change only how the six facts are read (from `data/clean/s9_case_timeline.csv` by id, failing loudly if a row or value is missing). Then run `.venv/bin/python analysis/s9/run_all.py`, `.venv/bin/python analysis/s9/check_numbers.py` and `.venv/bin/python analysis/s9/verify_rerun.py`, and compare the hashes again. Every file must be byte-identical. If `takeaways.md` changes, find out why and fix the code, not the output. `git status --porcelain` at the end should show changes only in `analysis/s9/` scripts you edited, `content/s9.md` and your two reviews files.
2. **The From-class box.** The app draws it from `config/class_links.json`, which already has 4 section 9 entries. Don't edit that file and don't repeat those links as a box in the page text. Compare them with the links your takeaways list and report any difference. The Dutch disease explainer from 3.4 can go in the page text as plain explanation (what it is, and why the peg changes which channel to watch), without saying a lecture covered it.
3. **Open Gate 2 calls on this page.** List each sentence that depends on one in the progress file with its alternative wording: (a) the debt and current account ratios use the IMF's, World Bank's or BCEAO's own GDP basis, footnoted, against G1.3's WDI basis. (b) The World Bank says oil output is "already at capacity", while ANSD's crude tonnes for January to September 2026 are 13.1% above the same months of 2025. Keep both or drop the quote. (c) G1.1 says "about 18 months". Use the computed count from the takeaway. (d) The 2016 GTA find now quotes IMF CR 19/28 page 8, which Cayden is asked to confirm. (e) Three late-2025 ANSD totals exist in two published versions, and the June 2026 version is used.
4. **Never state** the first LNG cargo date, operator names or shares, barrels per day, or the price Senegal receives. "ANSD first records LNG exports in May 2025" is a data fact you can state.
5. **Crude, gas and refined.** On the page, "crude oil and gas" means HS 2709 plus 2711, and HS 2711 before 2025 was mostly butane, so call it petroleum gas. Give crude alone where the page compares with section 3 (13.5% of 2024 exports on BACI, 26.4% in 2025 on Senegal's report, as the s9-export-mix note does). Don't say refined exports are, or are not, re-exports of Sangomar or imported crude.
6. **Growth sources.** World Bank WDI (section 2) gives 6.5% for 2024. The 6.1% is the World Bank's Macro Poverty Outlook. Name the source of each growth number.
7. **Framing.** Early evidence: no Dutch disease visible after the months of production so far, and the live risk is fiscal. Keep the hedges, give the verdict in plain words, and state all 10 limits from the takeaways. Ranks carry "of N" and their direction (for example debt 181 of 190 worldwide and 45 of 46 in Sub-Saharan Africa, 1 = lowest).
8. **Internal ids.** Two s9 charts cite internal ids such as G1.3 in their notes. In page text, say it in plain words. Whether the chart notes change is a Gate 2 call, so leave them.
9. **Numbers.** Every number on the page comes from a chart file or the takeaways, in the form written there. Never type a new one.

## How the site shows your page
- The app (`app/src/components/PageParts.tsx`, `app/src/components/Markdown.tsx`, `app/src/lib/embeds.ts`) loads `content/s9.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows "Case study" and a one-line lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. Any s9 chart you don't place is shown after your text, so place all 14, once each, in the order of the takeaways' chart list.
- Follow the shape of `content/s3.md`, a draft page written by the section 3 analyst: one `#` title line, a short intro, then `##` headings, with the answer first, the evidence, and the chart placements.
- Cite with the chart id in parentheses after the claim, for example "(s9-debt)", or with a named approved source (and page) and its URL for a fact that no chart carries.

## Check your page
Run `python3 scripts/check_content.py s9`. The orchestrator wrote it this round (standard library only, read it if a message is unclear). It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. Its number search is plain text over `charts/*.json` and `analysis/*/takeaways.md`, so a number written in a different form from its source shows up as a warning. Use the form the takeaway or chart uses.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s9/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s9/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, pdftotext, pdftoppm, curl, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. Use the web only to check facts on approved sites (`SOURCES.md`).

## Running alongside you
Two research-writers start at the same time: T3.1 (`content/s1.md`, `content/s2.md`) and T3.2 (`content/s7.md`). Neither touches `analysis/`, `charts/` or `data/`. Write only `content/s9.md`, the `analysis/s9/` scripts the write_text.py change needs, the files `analysis/s9/run_all.py` rewrites (which must come out byte-identical), `reviews/wave3/T3.3.md` and `reviews/ai-checks/T3.3.md`. Don't edit `config/`, other sections' files, `content/s3.md`, `content/s4.md`, existing clean files by hand, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md` or `queue/`. Don't commit. `python3 scripts/validate_charts.py` must still pass 142/142 at the end.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, the hash comparison before and after the re-run, each rubric row (9.1, 9.2, X2) with the chart ids that answer it, the limits stated, the checker's final output (errors and the warnings you left), every sentence that depends on an open Gate 2 call with its alternative wording, any difference between the class links in the takeaways and `config/class_links.json`, candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 12:24 | Cayden Khullar | human prompt | session a790e185-c1a1-40ea-8fd0-fd2a4f819209

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 12:29 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.1 resume: profile and governance pages | session a790e185-c1a1-40ea-8fd0-fd2a4f819209

```text
Queue task T3.1: Profile and governance pages (sections 1 and 2) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at about 12:30. This is attempt 2 of 2, a RESUME pass. Attempt 1 started at 06:58 and was cut off by the session limit at 07:17.

Keep a progress file at `reviews/wave3/T3.1.md`. If it already exists, resume from it. It does exist: read it first and continue from where it stops. Do not start over and do not rewrite pages that already pass.

## Where attempt 1 stopped (checked by the orchestrator at 12:25)
- `reviews/wave3/T3.1.md`: steps 1 to 6 ticked. Step 7 (candidate AI-CHECKS) and step 8 (final report, Status: done) are not ticked. Status still says "in progress".
- `content/s1.md` (written about 07:15) and `content/s2.md` (about 07:13): `python3 scripts/check_content.py s1 s2` gives "no errors, 0 warnings" for both, today.
- `reviews/ai-checks/T3.1.md` exists (written 07:16) with 5 candidates: the G1.10 self-contradiction, the hidden WGI tie at 6 of 48, the "every measure" B-READY draft slip, the profile brief's claim C39 words, and the two debt figures credited to "the audit". It looks complete, but you wrote it seconds before the cut-off, so confirm it is whole.
- The orchestrator committed all of this as checkpoint 04d6402, so `git diff` shows anything changed since.

## What is left
1. Read both pages once, end to end, to confirm neither was cut off or left half-edited (the session ended a few minutes after you wrote them). Re-run `python3 scripts/check_content.py s1 s2`.
2. Confirm `reviews/ai-checks/T3.1.md` is whole, then tick step 7.
3. Write the final report into the progress file, set `Status: done`, tick step 8, and return the report as your last message (see Finish below).
Fix only real errors you find. Log any fix in the progress file.

## New since attempt 1 (for your information, no action needed on your pages)
- Your 5th candidate (two debt figures credited to "the audit") is confirmed by the IMF press release 25/282 raw file: the Court of Auditors' report was published on 12 February 2025, and separately "Forvis Mazars, an international audit firm, conducted a comprehensive reconciliation exercise that led the authorities to revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023." T3.3 (the section 9 owner, running alongside you) is fixing the section 9 wording this round. Your s1 sentence ("the Court of Auditors' audit ... put end-2023 debt at 99.7% ... later revisions put the debt higher still (s9-debt)") stays right after that fix. Don't edit it for this.
- The orchestrator's own candidate in `reviews/ai-checks/G2-REVIEW.md`: round 4's prompt said 13 chart files in sections 1, 2, 7 and 9 cite internal ids in their notes. The true count over every section is 34 files (`scripts/find_internal_ids.py`). Your instruction (plain words in page text, chart notes left for Gate 2) did not depend on the count.

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.1 | Profile and governance pages | `research-writer` (Opus) | Gate 2 | `content/s1.md`, `content/s2.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s1.md and content/s2.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Cayden reviews the Wave 2 takeaways at Gate 2, so a few calls on your pages are still open (below). Write those sentences so they are easy to swap afterwards.

## Your rows of RUBRIC-CHECKLIST.md
| 1.1 | Geography, population, official language(s), political system, capital |
| 1.2 | Historical trajectory: development phases, structural breaks |
| 1.3 | HDI, life expectancy, literacy, access to education vs regional average |
| 2.1 | GDP (current USD and PPP), GDP per capita, real growth: 20-year series |
| 2.2 | Population below $2.15/day, Gini |
| 2.3 | B-READY / Doing Business rank and score vs region |
| 2.4 | WGI six dimensions, radar or table |
| 2.5 | Corruption Perceptions Index rank and trend |
| 2.6 | Logistics Performance Index |
| 2.7 | Global AND regional rank on each index, plus what it implies for trade and investment |

The "Where" column of each row in `RUBRIC-CHECKLIST.md` names the charts that answer it. Section 1 counts toward her 20% "appropriateness of case study and country generalities" criterion. Section 2's ranks are her guiding principle G2 ("Rankings, e.g. 'ranks 4th in its region on Rule of Law (WGI)'"). CLAUDE.md rule 5: answer her questions, not just show data. So open each row with the answer, then the evidence and ranks.

## DECISIONS.md items that apply
- G1.10: "Election details left off (vote shares, seats, party names exist only in news)." What agents do: "Profile says who is president (World Bank source) and nothing more."
- G1.6: "Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo on which she prefers." What agents do: "Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM)." `s2-poverty-215` and `s2-poverty-300` carry `pending_clearance` G1.6, so the text says the line choice is still pending (CLAUDE.md: a "(pending clearance)" note in text).
- G1.7: "Business climate: B-READY 2025 is the main measure, with Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities." What agents do: "B-READY has no overall rank, so show pillar scores vs peers."
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'."
- G1.11: class dates are accepted as inferred. This only matters if you mention a lecture date.
- Also settled in Wave 1: "WGI ranks are computed from the estimate (the percentile was retired). Every rank says 'of N' and uses 1 as best." "Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023."
- CLAUDE.md country facts: rankings use Sub-Saharan Africa (World Bank grouping), and WAEMU or ECOWAS where it helps. Peers are Côte d'Ivoire, Ghana and Mali plus the Sub-Saharan aggregate. The CFA franc is pegged to the euro. "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use."

## Wave 1 and Wave 2 reports to read (attempt 1 read these, see step 3 of your progress file. Re-open only what you need.)
- `research/profile-brief.md` (T1.6): "How to use this brief", sections 1 to 8, "9. Cautions and source conflicts" and "11. Sources". Profile facts come only from its approved citations. Section 10 ("Needs an approved source") stays off the site. `reviews/wave1/T1.6.md`: "Gaps and limits", "Anything not on the approved list" and "Notes for other tasks". Its candidates in `reviews/ai-checks/T1.6.md` show two drafting slips to avoid.
- `reviews/wave1/T1.1.md` (macro and governance data): "In short", "Changes in the sources the plan did not expect" and "Flags for the Wave 2 analysts".
- `reviews/wave1/T1.9.md`: "The mapping" rows for sections 1 and 2, which the app's From-class box shows.
- `reviews/wave2/T2.1.md` and `reviews/wave2/T2.2.md`: the final report at the bottom of each. `reviews/ai-checks/T2.1.md` and `reviews/ai-checks/T2.2.md` list what earlier drafts got wrong. Don't bring those errors back.
- Your main inputs: `analysis/s1/takeaways.md` and `analysis/s2/takeaways.md`, and the chart files `charts/s1-*.json` (11) and `charts/s2-*.json` (21).

## Task notes from the queue (verbatim)
"Resume from progress file reviews/wave3/T3.1.md (attempt 1 cut off by the session limit at 07:17, after both pages passed the checker and the 5 AI-CHECK candidates were written, before steps 7 and 8 were ticked and the final report). From T2.10 (reviews/wave2-report.md): Gate 2 items still open on these pages, so write them so they are easy to change: how strictly to read G1.10 in the s1 facts table ('elected in 2024' and how presidents are elected), which 'top quarter' counting rule s2 uses, and whether internal ids in chart notes (G1.2, T1.3) become plain words on the page. The two poverty charts carry pending_clearance G1.6, so the page shows both lines as DECISIONS.md says."

## Things to watch (from attempt 1's prompt, still in force)
1. G1.10: describe the political system and name the president, but leave out how and when presidents are elected. Keep the fuller wording in the progress file as a ready alternative. You can't edit `s1-facts-table`.
2. "Top quarter": lead with the ranks themselves ("of N", direction stated). If you keep the summary, say the counting rule in plain words in the same place. Don't compute the other count yourself.
3. Internal ids: plain words in page text. Keep the "(pending clearance)" marker that CLAUDE.md requires. Leave chart notes alone (Gate 2 call).
4. Ranks: every index gets its global and Sub-Saharan rank "of N" with direction, plus one line on what it means for trade and investment (row 2.7).
5. Sources that disagree: use the takeaways' choice and name the source.
6. Numbers: every number comes from a chart file or a takeaway, in the form written there. Never compute, re-round or type one.

## How the site shows your page
- The app loads `content/<name>.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows the title and a lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. Any chart of the section you don't place is shown after your text. Every s1 chart once in `content/s1.md`, every s2 chart once in `content/s2.md`.
- The From-class box comes from `config/class_links.json`. Mention a lecture in the text only where that file lists it.
- Cite with the chart id in parentheses after the claim, or with a named approved source and its URL for a fact that no chart carries.

## Check your pages
Run `python3 scripts/check_content.py s1 s2`. It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. The checker only tests that a number appears somewhere, so your own line-by-line read is what catches wrong words.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run Python as `python3 <relative path>` or `.venv/bin/python <relative path>`. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. WebFetch only to check a citation on an approved site (`SOURCES.md`).

## Running alongside you
Two other resume passes start at the same time: T3.2 (research-writer, `content/s7.md`) and T3.3 (case-study-lead, `content/s9.md`, which re-runs `analysis/s9/` and will change the s9-debt wording). The orchestrator is working on `reviews/gate2-review.md`, `scripts/build_gate2_review.py` and `queue/`. Write only `content/s1.md`, `content/s2.md`, `reviews/wave3/T3.1.md` and `reviews/ai-checks/T3.1.md`. Don't edit chart files, takeaways, `analysis/`, `data/`, `config/`, `scripts/`, other `content/` files, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/` or another agent's files. Don't commit. If you find a wrong number or claim in a chart or takeaway, don't fix it there: write it up as an AI-CHECK candidate and list it in your report as a fix for the section-analyst.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart ids that answer it, the checker's final output (errors and the warnings you left), claims you couldn't source, number requests for the section-analyst, every sentence that depends on an open Gate 2 item with its alternative wording (a pointer to the progress file section is enough), candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 12:30 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.2 resume: trade policy page | session a790e185-c1a1-40ea-8fd0-fd2a4f819209

```text
Queue task T3.2: Trade policy page (section 7) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at about 12:30. This is attempt 2 of 2, a RESUME pass. Attempt 1 started at 06:58 and was cut off by the session limit at 07:17.

Keep a progress file at `reviews/wave3/T3.2.md`. If it already exists, resume from it. It does exist: read it first and continue from where it stops. Do not start over.

## Where attempt 1 stopped (checked by the orchestrator at 12:25)
- `reviews/wave3/T3.2.md`: steps 1 and 2 ticked, with the step 1 notes. Steps 3 to 6 are not ticked. The "Pending clearance sentences" table is empty ("filled in with the exact page wording at step 3"). Status says "in progress".
- BUT `content/s7.md` exists: 166 lines, written at 07:16, one minute before the cut-off, and never logged in the progress file. It has the `#` title, an intro, all seven `##` rows (7.1 to 7.7), "A note on the data", and all 17 s7 charts placed once each, matching the placement plan in your step 1 notes. Treat it as your step 3 draft. Because it was written just before the cut-off, read it end to end first and confirm nothing is cut off or half-edited.
- `python3 scripts/check_content.py s7` today: "no errors, 1 warnings", namely `line 129: paragraph cites nothing: - 1970s: Senegal was among the early African countries with export zon...`. Cite it (chart id, or a named approved source with URL and the page or paragraph you checked) or cut it. If its only source is in a brief's "Needs an approved source" list, cut it.
- The page has 8 "(pending clearance)" markers. The takeaways' "Pending clearance (G1.9)" list in `analysis/s7/takeaways.md` has 11 items. One marker may cover two facts in one sentence, but every one of the 11 facts must be either marked on the page or deliberately left off, and each needs its row in your progress-file table (chart, page wording, fallback wording, wording if cleared, wording if rejected).
- No `reviews/ai-checks/T3.2.md` yet.
- The orchestrator committed the draft as checkpoint 04d6402, so `git diff content/s7.md` shows anything you change.

## What is left (your plan steps 3 to 6)
3. Confirm the draft is whole and log it as step 3 in the progress file.
4. Run `python3 scripts/check_content.py s7`. Fix the line 129 warning and any real error. List warnings you leave, with reasons.
5. Self-review, line by line against the chart files and takeaways: numbers in source form, no em dashes or semicolons, no internal ids in prose, no Woodside name, NTM year (2012) stated, tariff rank explained (1 = lowest applied average, ties share the best rank, the EU counts once), BIT count right (29 signed, 21 in force, 15 treaties with investment provisions). Fill the pending-clearance table with the exact page wording.
6. Write AI-CHECK candidates (if any) to `reviews/ai-checks/T3.2.md`, set `Status: done`, and return the final report.

## New since attempt 1
- The orchestrator's candidate in `reviews/ai-checks/G2-REVIEW.md`: attempt 1's prompt said "Five s7 charts cite internal ids such as G1.9 or T1.5 in their notes". Wrong: only `s7-agreements` cites an id in its note. The other four (s7-bloc-members, s7-integration-stages, s7-restrictions, s7-sez-regime) hold G1.9 only in their `pending_clearance` field, which readers don't see. The instruction is unchanged: plain words in page text, keep the "(pending clearance)" marker, leave chart notes alone.

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.2 | Trade policy page | `research-writer` (Opus) | Gate 2 | `content/s7.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s7.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Section 7 has no open Gate 2 call of its own, but 11 of its facts wait on Ramondo (G1.9, below), so write those sentences so they are easy to switch.

## Your rows of RUBRIC-CHECKLIST.md
| 7.1 | WTO membership, average MFN applied tariff, peak tariffs |
| 7.2 | PTAs: partner, year in force, scope (goods / services / investment) |
| 7.3 | Regional bloc and stage of integration (FTA, CU, common market) |
| 7.4 | Non-tariff measures (TRAINS): SPS, TBT, licensing |
| 7.5 | BITs in force: how many, which partners |
| 7.6 | SEZs / export processing zones and their role in FDI |
| 7.7 | Recent restrictions or controversies |

The "Where" column of each row in `RUBRIC-CHECKLIST.md` names the charts that answer it. Section 7 is part of her 35% "depth of trade and FDI analysis" criterion. Her guiding principles G2 (rankings "of N") and G3 (only approved or pre-cleared sources) apply. CLAUDE.md rule 5: answer her questions, not just show data. So open each row with the answer, then the evidence.

## DECISIONS.md items that apply
- G1.9: "Official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo." What agents do: "Until cleared, every fact from these carries `pending_clearance` in its note and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA)." The fallbacks in `SOURCES.md` ("Needs clearance"): ECOWAS, the BCEAO chronology for the 29 Jan 2025 exit, with the suspensions left out. AfCFTA, the WTO RTA database (in force 30 May 2019, Senegal is a party). AGOA, the WTO preference database (Senegal is a beneficiary, no end date). SEZ law terms, the 2017 WTO Trade Policy Review's description. So the approved fallback carries the main statement, and official-text detail with no approved fallback appears only with "(pending clearance)" in the text. G1.9 also dropped the WCO HS table (use WITS section names).
- Also settled in Wave 1: "Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." And: "Investment treaties: saved from the UNCTAD IIA Navigator on Nov 8 (Cayden passed the browser check in his Chrome). 29 BITs, 21 in force, plus 15 treaties with investment provisions, in `data/clean/policy_bits.csv`. The 2017 WTO count (28 signed, 16 in force) is now just history." And: "Every rank says 'of N' and uses 1 as best."
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." Senegal is in WAEMU (customs union plus monetary union) and ECOWAS.

## Wave 1 and Wave 2 reports to read (attempt 1 read these, see your step 1 notes. Re-open only what you need.)
- `research/policy-brief.md` (T1.7): the plain-English brief for 7.1 to 7.7, with sources by paragraph or PDF page, plus "Source notes and discrepancies" and the "Glossary". Many rules are "as of 2017" (the WTO Trade Policy Review), so label them that way. The "Needs an approved source" list stays off the site. Watch list: the WAEMU Treaty date is 10 Jan 1994 in two sources and 11 Jan 1994 in the 2017 review.
- `research/policy-sources.md`: qualitative findings with links and 8 source discrepancies.
- `reviews/wave1/T1.7.md`: "Gaps", "Anything not approved" and "Notes for other tasks". Its candidates (`reviews/ai-checks/T1.7.md`) include a near miss where the agent's own background knowledge about the AfCFTA was out of date.
- `reviews/wave1/T1.5.md` (the policy data): "Gaps and limits" and "Anything not approved".
- `reviews/wave1/T1.9.md`: the section 7 class links (infant industry, Oct 29. The Juhasz blockade reading, Oct 29. Investment promotion instead of protection, Oct 29. Tariffs are one tool, Sep 3). The trade policy unit (tariffs, the WTO, rules of origin) had not been taught yet, so don't write that a lecture covered it.
- `reviews/wave2/T2.8.md`: the final report at the bottom. `reviews/ai-checks/T2.8.md` lists what earlier drafts got wrong. Don't bring those errors back.
- Your main inputs: `analysis/s7/takeaways.md` (ranks list, data-quality notes, "Pending clearance (G1.9)" list, class links) and the chart files `charts/s7-*.json` (17).

## Task notes from the queue (verbatim)
"Resume from progress file reviews/wave3/T3.2.md (attempt 1 cut off by the session limit at 07:17. The file logs only steps 1 and 2, but content/s7.md, 166 lines with all 17 charts placed, was written at 07:16 and never checked. The checker shows 0 errors and 1 warning, line 129). From T2.10: 11 facts on 5 charts (s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions, s7-sez-regime) carry pending_clearance G1.9, each with its approved fallback. Mark them '(pending clearance)' in the text. When Ramondo answers, set G19_STATUS in analysis/s7/common.py and re-run analysis/s7/run_all.py. The Woodside v. Senegal investor name stays off unless Cayden saves UNCTAD's case page (optional, in queue/NEEDS-YOU.md). The NTM inventory is from 2012, so say so."

(You don't run `analysis/s7/run_all.py` or touch `G19_STATUS`. That happens when Ramondo answers.)

## Things to watch (from attempt 1's prompt, still in force)
1. Pending facts: keep each "(pending clearance)" sentence short and self-contained, and list every one in the progress file with the chart it rests on, its fallback wording, and the wording to use if cleared or rejected. Use the takeaways' list as the checklist, so all 11 are covered.
2. Tariff rank: say what 1 means, how ties count and what N counts. A low rank here is not a grade by itself, so explain it in plain words.
3. Investment treaties: 29 signed, 21 in force, plus 15 with investment provisions (UNCTAD IIA Navigator). The 2017 WTO count is history only. The real manifest row for `policy_bits.csv` is the Nov 8 one (the older T1.5 row is marked SUPERSEDED).
4. Woodside v. Senegal: keep the investor's name off. Mention the case only as the s7 takeaway and charts word it.
5. NTMs: Senegal's inventory is from 2012. Say so wherever you use it.
6. Background knowledge about the AfCFTA, AGOA, the EU EPA or ECOWAS may be out of date. Use only the takeaways, charts and briefs, with their sources.
7. SEZs and FDI (7.6): no approved source measures FDI in Senegal's zones. Say that plainly.
8. Numbers: every number comes from a chart file or a takeaway, in the form written there. Never compute, re-round or type one. If you need a number that doesn't exist, list it as a request for the section-analyst.

## How the site shows your page
- The app loads `content/s7.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows the title and a lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. Every s7 chart once, next to the text that cites it.
- The From-class box comes from `config/class_links.json`. Mention a lecture in the text only where that file lists it.
- Cite with the chart id in parentheses after the claim, or with a named approved source and its URL for a fact that no chart carries.

## Check your page
Run `python3 scripts/check_content.py s7`. It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. The checker only tests that a number appears somewhere, so your own line-by-line read is what catches wrong words.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run Python as `python3 <relative path>` or `.venv/bin/python <relative path>`. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. WebFetch only to check a citation on an approved site (`SOURCES.md`). WebFetch of WTO PDFs returned binary in attempt 1, so use the saved copies in `data/raw/`.

## Running alongside you
Two other resume passes start at the same time: T3.1 (research-writer, `content/s1.md` and `content/s2.md`) and T3.3 (case-study-lead, `content/s9.md`, which re-runs `analysis/s9/`). The orchestrator is working on `reviews/gate2-review.md`, `scripts/build_gate2_review.py` and `queue/`. Write only `content/s7.md`, `reviews/wave3/T3.2.md` and `reviews/ai-checks/T3.2.md`. Don't edit chart files, takeaways, `analysis/`, `data/`, `config/`, `scripts/`, other `content/` files, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md`, `queue/` or another agent's files. Don't commit. If you find a wrong number or claim in a chart or takeaway, don't fix it there: write it up as an AI-CHECK candidate and list it in your report as a fix for the section-analyst.

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written, each rubric row with the chart ids that answer it, the checker's final output (errors and the warnings you left), every "(pending clearance)" sentence with its switch wording (a pointer to the progress-file table is enough), claims you couldn't source, number requests for the section-analyst, candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 12:31 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | T3.3 resume: case study page | session a790e185-c1a1-40ea-8fd0-fd2a4f819209

```text
Queue task T3.3: Case study page (section 9) for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator restarted you on 2026-11-09 at about 12:30. This is attempt 2 of 2, a RESUME pass. Attempt 1 started at 06:58, set `Status: done` at about 07:15, and then the orchestrator itself was cut off by the session limit at 07:17 before it could check your work.

Keep a progress file at `reviews/wave3/T3.3.md`. If it already exists, resume from it. It does exist and says done: read it first. Do not start over. This pass has two jobs: verify attempt 1's output, and make one wording fix found since.

## Where attempt 1 stopped (checked by the orchestrator at 12:25)
- `reviews/wave3/T3.3.md`: all 9 steps ticked, final report written, Gate 2 sentences (a) to (e) listed.
- `content/s9.md`: `python3 scripts/check_content.py s9` gives "no errors, 0 warnings" today.
- `analysis/s9/write_text.py` reads the six facts from `data/clean/s9_case_timeline.csv`. The orchestrator committed everything as checkpoint 04d6402 and confirmed that, against the previous commit 3a53f7d, the only changed build file is `analysis/s9/write_text.py`: no chart, takeaway, clean file or manifest moved, as you reported.
- `reviews/ai-checks/T3.3.md`: one candidate (13.4% vs 13.5% in section 3) and two notes. The section 3 item is routed to T3.4.

## Job 1: verify (short)
Re-run `python3 scripts/check_content.py s9` and `python3 scripts/validate_charts.py`, and `shasum` the files in your baseline list to confirm they still match it before you start job 2. Read `content/s9.md` once against `analysis/s9/takeaways.md` for anything the session cut-off could have left half-done. Log the result as a new step in the progress file (don't erase attempt 1's log, add to it).

## Job 2: the "2025 audit" wording (new, from T3.1's candidate 5 in `reviews/ai-checks/T3.1.md`)
Section 9 says "the 2025 audit put [debt] at 111.0% of GDP at end-2023 instead of 74.4%" and "The 2025 audit raised the end-2023 central government figure from 74.4% to 111.0% of GDP". Section 1 says, citing `s1-timeline-events` (World Bank sources), that the Court of Auditors' audit published on 12 February 2025 "put end-2023 debt at 99.7% of GDP", and that "later revisions put the debt higher still (s9-debt)". A reader of both pages sees two numbers for "the audit".
What the source says. The orchestrator read the raw file `data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html` (IMF Press Release 25/282, 26 Aug 2025). Its "Visit purpose and scope" says the staff visit was "to discuss corrective measures following the Court of Auditors' report published on February 12, 2025". Its "Key findings" say: "Forvis Mazars, an international audit firm, conducted a comprehensive reconciliation exercise that led the authorities to revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023. At end-2024, the revised debt statistics show central government debt reached 118.8 percent of GDP. The Court of Auditors' report confirmed significant data misreporting for the 2019-2023 period." Your timeline already keeps the two events apart (`audit_2025`, 2025-02-12, and `debt_revision_2023`, 2025-08).
The fix. Make every section 9 text that gives 111.0% say what the IMF says: the authorities revised the figure after a reconciliation by an outside audit firm, which followed the Court of Auditors' February 2025 report (IMF press release 25/282). Plain words are enough. You don't need to name the firm. Mentioning the Court of Auditors' 99.7% is optional, and if you do, cite `s1-timeline-events`. The places the orchestrator found (check for others with a search for "audit" in `analysis/s9/`, `charts/s9-*.json` and `content/s9.md`):
- `analysis/s9/write_text.py`, the 9.1 framing ("whose debt the 2025 audit put at ..."), which writes `analysis/s9/takeaways.md` line 11, and the "Source choices and disagreements" debt line ("The IMF press release's audited central government figures ..."), takeaways.md line 74.
- `analysis/s9/external_fiscal.py`, the s9-debt note ("... at end-2024 after an audit ...") and takeaway ("The 2025 audit raised the end-2023 central government figure from 74.4% to ..."). Both also TYPE "74.4%" in an f-string. Read it from the `debt_revision_2023` row of `data/clean/s9_case_timeline.csv` instead, the same way your `tl_revision` helper in `write_text.py` does (a shared helper in `analysis/s9/common.py` is fine), so no typed number is left.
- `content/s9.md` lines 13 and 71 (and any other place). Update the page after the build, so its wording follows the new takeaways.
Change words only. Every number must stay the same. Then run `.venv/bin/python analysis/s9/run_all.py`, `.venv/bin/python analysis/s9/check_numbers.py` and `.venv/bin/python analysis/s9/verify_rerun.py`, re-hash your baseline list, and record in the progress file exactly which files changed and why (expected: `charts/s9-debt.json`, `analysis/s9/takeaways.md`, and nothing in `data/`). If `check_numbers.py` checks the old wording, update the check, not the numbers. Then `python3 scripts/check_content.py s9` and `python3 scripts/validate_charts.py` (142/142). Add an entry about this to `reviews/ai-checks/T3.3.md` only if you find something beyond T3.1's candidate (don't duplicate it).

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.3 | Case study page | `case-study-lead` (Fable) | Gate 2 | `content/s9.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s9.md written, every claim cited".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Several Gate 2 calls on section 9 are still open, so keep those sentences easy to swap. No group objection to Option A has arrived (there is no `reviews/group-feedback-1.md`), and the group's deadline is Wed Nov 11.

## Your rows of RUBRIC-CHECKLIST.md
| 9.1 | One policy, shock or episode distinctive to Senegal |
| 9.2 | Argued with our own data, limits stated |

Also yours, from "Our extras":
| X2 | Dutch disease with the CFA peg twist |

Section 9 carries most of her 20% "appropriateness of case study and country generalities" criterion. G1 (our own figures), G2 (rankings "of N" with direction) and G5 (every figure sourced) apply. CLAUDE.md rule 5: answer her questions, not just show data.

## DECISIONS.md items that apply
- G1.1: "Case study = Option A: oil and gas under the CFA peg, framed as 'Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch.' Fallback B (EU fisheries) only if Ramondo rejects A." What agents do: "State the limits (about 18 months of production). The group can object in Packet 1 by Wed Nov 11."
- G1.3: "GDP basis = World Bank WDI for every '% of GDP'." Section 9's debt and current account ratios use the IMF's, the World Bank's or BCEAO's own GDP basis, footnoted. That exception is open at Gate 2.
- G1.4: "2025 FDI shown, labeled preliminary." If the page mentions FDI, cite `s6-inflows-gdp` (WDI basis).
- G1.5: BACI to 2024 for product mix, Senegal's own Comtrade report for 2025 (labeled as Senegal's own report), ANSD for months.
- G1.9: official texts are for dates and legal status only, pending Ramondo. Anything resting on them carries "(pending clearance)" in the text.
- CLAUDE.md: "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use." First oil 11 Jun 2024 and GTA's first well 31 Dec 2024 are in the BCEAO 2024 balance of payments report, and in `data/clean/s9_case_timeline.csv` with checked quotes.

## Wave 1 and Wave 2 reports to read (attempt 1 read these, see step 2 of your progress file. Re-open only what you need.)
- `research/case-study-options.md`: 3.1, 3.4 and 3.7. Superseded lines: 3.6's "Refined products are re-exports of imported crude" and 3.5's "refined re-exports" (unproven, don't say them), and 3.3's IMF FDI share.
- `reviews/wave1/T1.8.md`: "Key facts verified", "Gaps and honest limits", and the candidates in `reviews/ai-checks/T1.8.md`.
- `reviews/wave1/T1.9.md`: the section 9 class links. Dutch disease appears only in her guidelines' list of case examples, never in a lecture, and no lecture covered the CFA peg or real exchange rates.
- `reviews/wave2/T2.9.md`, `reviews/ai-checks/T2.9.md`, `reviews/ai-checks/T2.10.md`, and `reviews/wave2-report.md` "What the merge changed", items 4 to 7.
- Your main input: `analysis/s9/takeaways.md` and `charts/s9-*.json`.

## Task notes from the queue (verbatim)
"Resume from progress file reviews/wave3/T3.3.md (attempt 1 set Status: done at 07:15, but the orchestrator was cut off at 07:17 before checking it, so this pass verifies. New from T3.1: s9 credits 111.0% to 'the 2025 audit', while s1 credits 99.7% to the Court of Auditors' audit. IMF PR 25/282 says an outside audit firm's reconciliation led the authorities to revise the end-2023 figure to 111.0%, so the s9 wording must tell the two apart). From T2.9: build content/s9.md from analysis/s9/takeaways.md (the framing paragraph, the five-point 9.2 argument, the 10 limits and the X2 verdict) and follow its Hand-offs section: place charts with [[chart:<id>]] in the order of its chart list. Never state the first LNG cargo date, operator names, barrels per day or the price Senegal receives (no approved source). For the 2016 gas find, use the s9_case_timeline.csv row disc_2016: T2.10 found that IMF CR 19/28 PDF p.8 para 8 names the Grand Tortue Ahmeyim (GTA) field in 2016, so naming GTA is sourced (cite p.8, not p.5). From T2.10: the 9.1 framing in analysis/s9/write_text.py types six facts (the 1999 peg and its 655.957 rate, the 2014 and 2016 finds, the 2022 expected start, the 74.4% pre-audit debt). All are right and already in data/clean/s9_case_timeline.csv (peg_1999, disc_2014, disc_2016, imf_2019_start_2022, debt_revision_2023). Make write_text.py read them from there, re-run analysis/s9/run_all.py and check_numbers.py, and confirm takeaways.md is unchanged. The s9-export-mix HS 2711 line is now 'Petroleum gas' (butane before 2025), so on the page 'crude oil and gas' means HS 2709 plus 2711. From-class box: the four lecture links listed in takeaways.md plus research/case-study-options.md 3.4. Dutch disease and the CFA peg were not covered in a lecture, so don't say they were."

(The "confirm takeaways.md is unchanged" part was attempt 1's refactor, which you proved. This pass changes takeaways.md on purpose, for job 2's wording only.)

## Things to watch (from attempt 1's prompt, still in force)
1. Open Gate 2 calls on this page, each with alternative wording in the progress file: (a) the GDP basis exception, (b) the "already at capacity" quote next to ANSD's +13.1% tonnes, (c) "about 18 months" against the computed 19 and 28, (d) the 2016 GTA find quoting IMF CR 19/28 page 8, (e) the two posted versions of late-2025 ANSD totals. If job 2 changes any of those sentences, update the alternatives too.
2. Never state the first LNG cargo date, operator names or shares, barrels per day, or the price Senegal receives.
3. "Crude oil and gas" means HS 2709 plus 2711 (petroleum gas, mostly butane before 2025). Don't say refined exports are, or are not, re-exports of Sangomar or imported crude.
4. Name the source of each growth number (WDI 6.5% for 2024, the World Bank Macro Poverty Outlook 6.1%).
5. Internal ids: plain words in page text. Leave chart notes that cite G1.3 alone (Gate 2 call), except for job 2's wording.
6. Numbers: every number on the page comes from a chart file or the takeaways, in the form written there. Never type a new one.

## How the site shows your page
- The app loads `content/s9.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level, and the page header already shows "Case study" and a lead from `app/src/lib/pages.ts`.
- A line holding only `[[chart:<id>]]` places that chart there. All 14 s9 charts once each, in the order of the takeaways' chart list.
- Cite with the chart id in parentheses after the claim, or with a named approved source (and page) and its URL for a fact that no chart carries.

## Check your page
Run `python3 scripts/check_content.py s9`. It must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables`, `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run scripts as `.venv/bin/python analysis/s9/<name>.py`, with that relative path. Put helper and check code in a script inside `analysis/s9/` rather than inline. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, pdftotext, pdftoppm, curl, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. Use the web only to check facts on approved sites (`SOURCES.md`).

## Running alongside you
Two research-writer resume passes start at the same time: T3.1 (`content/s1.md`, `content/s2.md`) and T3.2 (`content/s7.md`). Neither touches `analysis/`, `charts/` or `data/`. The orchestrator is working on `reviews/gate2-review.md`, `scripts/build_gate2_review.py` and `queue/`. Write only `content/s9.md`, the `analysis/s9/` scripts job 2 needs, the files `analysis/s9/run_all.py` rewrites, `reviews/wave3/T3.3.md` and `reviews/ai-checks/T3.3.md`. Don't edit `config/`, other sections' files, other `content/` files, existing clean files by hand, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md` or `queue/`. Don't commit. `python3 scripts/validate_charts.py` must still pass 142/142 at the end.

## Finish
Keep `Status: done` in the progress file once both jobs are finished. Return your final report as your last message: the verify result, job 2's changes (each file, old and new wording, and the hash comparison showing nothing else moved and every number is unchanged), `check_numbers.py` and `verify_rerun.py` output, the checker's final output, any change to the Gate 2 sentences (a) to (e), candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 12:34 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | message to the running T3.1 resume agent: s1 line 42 citation | session a790e185-c1a1-40ea-8fd0-fd2a4f819209 | sent with SendMessage, added by hand at 2026-11-09 12:44 because the hook does not fire on SendMessage

```text
Orchestrator finding for T3.1: content/s1.md line 42 cites the 99.7% and 12.3% audit figures to s9-debt, which does not hold them.

The sentence is: "The audit put end-2023 debt at 99.7% of GDP and the 2023 deficit at 12.3% of GDP, far above what had been reported, and later revisions put the debt higher still (s9-debt)." Its only citation is s9-debt, which shows the IMF's 111.0% revision, not 99.7% or 12.3%. Both numbers are in s1-timeline-events (and event E08 of s1-income-timeline). A claim checker reading this sentence would match 99.7% against s9-debt and fail it, which is the same two-audits confusion as your candidate 5. Suggested fix: cite s1-timeline-events right after the audit clause, for example "... the 2023 deficit at 12.3% of GDP, far above what had been reported (s1-timeline-events), and later revisions put the debt higher still (s9-debt)." Log the fix in your progress file. This is your own page, so no AI-CHECK candidate is needed unless you think it teaches something new.

New read-only tool you can use: `python3 scripts/check_cited_numbers.py s1 s2`. It checks that each number appears in a chart the same sentence cites (or the paragraph cites, if the sentence cites none), or in that chart's section takeaways. Right now it reports only these two numbers for s1 and nothing for s2 (485 numbers checked). Leave everything else as your resume plan says.
```

### 2026-11-09 12:36 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | message to the running T3.2 resume agent: uncited zone-history list in s7 | session a790e185-c1a1-40ea-8fd0-fd2a4f819209 | sent with SendMessage, added by hand at 2026-11-09 12:44 because the hook does not fire on SendMessage

```text
Orchestrator finding for T3.2: the line 129 warning covers the whole zone-history list in section 7.6, lines 129 to 134 of content/s7.md, not just the 1970s item.

The checker reports a block by its first line. None of the six list items (1970s, 1995, 2007, January 2017, May 2017, 2025) cites a chart, and two cite only "(UNCTAD)". Their numbers (15% against 30%, December 2016, Law 2017-06, up to 25 years, CFAF 100 million, 150 direct jobs, 60% of turnover) all appear as rows of charts/s7-sez-regime.json, which is placed right after the section. So citing s7-sez-regime on the list (each item, or the lead-in sentence plus the items whose facts it holds) fixes it without new sourcing. For the two "(UNCTAD)" items, check what source the s7-sez-regime row names and cite that chart, or name the UNCTAD document with its URL (the policy brief cites it as [U2 PDF p.164] for the 1970s item).

New read-only tool: `python3 scripts/check_cited_numbers.py s7` checks that each number appears in a chart the same sentence (or its paragraph) cites. On the current s7 draft it reports only this list plus two false positives you can ignore: "3.26" on line 95 and "2.8" on line 166 are WTO paragraph numbers inside link labels. Everything else on the page passes (304 numbers checked). Carry on with your resume plan.
```

### 2026-11-09 13:19 | Cayden Khullar | human prompt | session 8f99a69d-8b90-4cc9-90da-8bf532018599

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-09 13:25 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | T3.4 pages for sections 3-6 and gravity | session 8f99a69d-8b90-4cc9-90da-8bf532018599

```text
Queue task T3.4: Text for sections 3 to 6 and gravity, for the EC391 Senegal Country App. Project folder: /Users/caydenkhullar/Projects/ec391-senegal-app. The work-queue orchestrator started you on 2026-11-09 at about 13:35 (round 5). This is attempt 1 of 2. You are the only agent running this round.

Keep a progress file at `reviews/wave3/T3.4.md`. If it already exists, resume from it. (It does not exist yet.)

## Your task (copied from WORKFLOW.md section 3, Wave 3)

| T3.4 | Text for sections 3 to 6 and gravity | `section-analyst` (same model as the section) | Gate 2 | `content/s3.md` to `content/s6.md`, `content/gravity.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

Queue done_when: "content/s3.md to s6.md and content/gravity.md written".

WORKFLOW.md lists Gate 2 (Fri Nov 13) as this task's dependency, but the queue runs Wave 3 now because the gates don't block. Cayden reviews the Wave 2 takeaways at Gate 2, so a few calls on your pages are still open (below). Write those sentences so they are easy to swap afterwards.

Five pages. What exists now:
- `content/s3.md` (for the 26 s3 charts) and `content/s4.md` (for the 14 s4 charts): drafts written by `analysis/s3/write_text.py` and `analysis/s4/write_text.py` on Nov 8 and 9. Re-running either script, or its `run_all.py`, overwrites the page.
- `content/s5.md` (16 s5 charts), `content/s6.md` (17 s6 charts) and `content/gravity.md` (6 gravity charts): not written yet. `analysis/s5/write_text.py` and `analysis/s6/write_text.py` write only their takeaways. `analysis/gravity/` has no text script.

## Rules for every analyst (WORKFLOW.md, Wave 2, still in force for any code you touch)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md` (yours: `reviews/ai-checks/T3.4.md`).
- The validator must pass.

## Your rows of RUBRIC-CHECKLIST.md
Section 3, `content/s3.md`:
| 3.1 | Openness (X+M)/GDP over time vs regional peers |
| 3.2 | Trade balance, goods and services charted separately |
| 3.3 | Export and import structure by product |
| 3.4 | Major trading partners |
| 3.5 | Geographic concentration: depends on one or two partners? |
| 3.6 | 20-year evolution: toward/away from manufacturing, services, commodities? |
Gravity, `content/gravity.md` (shown on the section 3 page):
| 3.7 | Does trade follow gravity? (our regression) |
| X1 | Gravity regression (OLS + PPML) with plain-English results |
Section 4, `content/s4.md`:
| 4.1 | RCA by sector, compared with 2-3 regional peers |
| 4.2 | Has comparative advantage shifted over the past decade? Which direction? |
| 4.3 | Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP) |
| 4.4 | Does RCA match the Heckscher-Ohlin prediction? |
| 4.5 | What exporters look like (optional, if data exists) | Status todo: no exporter-level file exists. One plain line saying so is enough.
Section 5, `content/s5.md`:
| 5.1 | Value-added vs gross exports: size of foreign content |
| 5.2 | GVC participation: backward + forward |
| 5.3 | Upstream or downstream? |
| 5.4 | Most GVC-integrated sectors |
Section 6, `content/s6.md`:
| 6.1 | FDI inflows % GDP, 15-20 year series |
| 6.2 | FDI stock by source country |
| 6.3 | FDI stock by sector | Partly answered: no approved source gives the stock by sector, so BCEAO's 2024 flows by sector stand in, with the limit stated.
| 6.4 | Greenfield vs M&A if available |
| 6.5 | What does the sector pattern say foreign firms are looking for? |
| 6.6 | Does Senegal invest abroad? Where, which sectors? | Partly answered: where, yes. Which sectors: no approved source splits outward FDI by sector, stated.
| 6.7 | Outward FDI relative to GDP |
Guiding principles that apply: G2 "Rankings, e.g. 'ranks 4th in its region on Rule of Law (WGI)'" and G5 "Label axes, units, footnotes, source on every figure/table".

The "Where" column of each row in `RUBRIC-CHECKLIST.md` names the charts that answer it. These pages carry most of her 35% "depth of trade and FDI analysis (RCA, GVC, ...)" criterion, so they matter most for the grade. CLAUDE.md rule 5: answer her questions, not just show data. Open each row with the answer in one or two plain sentences, then the evidence, the ranks and the charts.

## DECISIONS.md items that apply
- G1.5 (sections 3, 4 and gravity): "Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003." What agents do: "Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point."
- G1.3 (sections 3 and 6): "GDP basis = World Bank WDI for every '% of GDP', including FDI (recompute UNCTAD USD flows over WDI GDP)." What agents do: "Footnote where UNCTAD's published % differs."
- G1.4 (section 6): "2025 FDI shown, labeled preliminary (inflow $36.6M, unexplained)." What agents do: "Chart the 2025 point in a lighter style, with a note." The app draws that style at T4.1 (the s6 charts carry `preliminary_x`). The page calls 2025 preliminary every time it uses it.
- G1.2 (section 5): "Value chains: OECD TiVA 2025 is the main source for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Add a 'the sources disagree' box." What agents do: "Never call Senegal 'upstream' from Eora alone. Regional ranks in TiVA are 'of 8 Sub-Saharan economies'."
- G1.8 (gravity), pending Ramondo: "Gravity distances: CEPII Gravity dataset, pending Ramondo. Fallback now: great-circle distance between capitals from World Bank coordinates, dropping the 17 partners without coordinates (under 1% of trade)." What agents do: "Build on the fallback. Swap in CEPII if cleared. Flag CIV's point (labeled Yamoussoukro, sits at Abidjan)." All 6 gravity charts carry `pending_clearance` G1.8, so the gravity text needs a "(pending clearance)" note where it rests on the distances (CLAUDE.md). The "17 partners" in G1.8 is wrong: T2.4 found 14 partners and 0.15% of trade (`analysis/gravity/takeaways.md`, Gate 2 item D14). Use the takeaway's figures, never 17.
- G1.9 (one sentence in section 3): the 29 Jan 2025 ECOWAS exits of Burkina Faso, Mali and Niger rest on the BCEAO chronology, an approved fallback. The ECOWAS statement itself is an official text pending clearance. The BCEAO source carries the sentence.
- G1.1: the case study (section 9, `content/s9.md`) argues "Senegal's oil arrived into a peg and a debt crisis". Where sections 3 and 4 touch the 2024 and 2025 oil years, give the facts and point to the case study page instead of repeating its argument.
- G1.11: class dates are accepted as inferred. This only matters if you mention a lecture date.
- Also settled in Wave 1: "BACI V202601 runs through 2024 and already shows first oil. Comtrade (Senegal's own report, keyless preview) has 2025 totals." "Peer set and bloc dates in `config/peers.json` are verified (T1.5). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU." "Every rank says 'of N' and uses 1 as best."
- CLAUDE.md country facts: rankings use Sub-Saharan Africa (World Bank grouping), and WAEMU or ECOWAS where it helps. Peers are Côte d'Ivoire, Ghana and Mali plus the Sub-Saharan aggregate. The CFA franc is pegged to the euro. "Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use."

## Wave 1 source reports (reviews/wave1/)
- `T1.2.md` (BACI trade, for sections 3, 4 and gravity): "1. In short", "4. Sanity check: BACI vs WDI", "5. Fuels (HS 27)", "6. Comtrade (no key)", "7. Product grouping", "8. Partner capitals", "9. Gaps, caveats, and anything not approved". Its 17-partner count is the wrong one (see G1.8).
- `T1.1.md` (WDI, Penn World Table and resource rents, for sections 3 and 4): "In short", "Changes in the sources the plan did not expect", "Flags for the Wave 2 analysts".
- `T1.3.md` (value chains, for section 5): "Bottom line", "Plain-English definitions (for the analysts and the Methods page)", "What the data shows at a glance", "Gaps and caveats".
- `T1.4.md` (FDI, for section 6): "Summary", "Gaps and caveats", "Derived data in plain words", "RUBRIC-CHECKLIST section 6: what the data can and cannot answer".
- `T1.9.md`: "The mapping" rows for sections 3 to 6 and gravity, which the app's From-class box shows.

## Wave 2 reports and your main inputs
- `reviews/wave2/T2.3.md` (s3), `T2.4.md` (gravity), `T2.5.md` (s4), `T2.6.md` (s5) and `T2.7.md` (s6): the final report in each, with decisions and open issues. `reviews/ai-checks/T2.3.md` to `T2.7.md` list what earlier drafts got wrong. Don't bring those errors back.
- `reviews/wave2-report.md`: "What the merge changed" (items 3 and 5 touch sections 3 and 4) and "Same number in two sections" (crude alone 13.5% of 2024 exports, fuels 31.0% of 2024 exports, the two 2024 FDI ranks 8 of 144 and 20 of 192).
- `analysis/s3/takeaways.md`, `analysis/gravity/takeaways.md` (with `analysis/gravity/results.md`), `analysis/s4/takeaways.md`, `analysis/s5/takeaways.md` and `analysis/s6/takeaways.md`: each has the row answers, a ranks list and data-quality notes.
- The chart files: `charts/s3-*.json` (26), `charts/gravity-*.json` (6), `charts/s4-*.json` (14), `charts/s5-*.json` (16), `charts/s6-*.json` (17).
- The four finished pages, for tone and shape: `content/s1.md`, `content/s2.md`, `content/s7.md` and `content/s9.md`. Sections 3 and 4 must agree with section 9's numbers (crude alone 13.5% of 2024 exports in BACI, 26.4% of 2025 exports in Senegal's own report, crude and gas 28.5%).

## Task notes from the queue (verbatim)
"From T2.10: content/s3.md and content/s4.md already exist as drafts written by analysis/s3/write_text.py and analysis/s4/write_text.py, and re-running those scripts (or their run_all.py) overwrites them. Either make those scripts the source of the page text or stop them writing to content/, so a later re-run can't undo the page. s5, s6 and gravity have no content file yet. Gate 2 items that touch these pages, open until Cayden answers: OLS or PPML as the gravity headline, the HS 67 wigs in the s4 top five, the FDI rank rule and motive grouping (s6), Mali's BACI caveat (s3). From round 4: check every page with python3 scripts/check_content.py s3 s4 s5 s6 gravity (no errors allowed, read every warning). From its 12:24 restart: also run python3 scripts/check_cited_numbers.py s3 s4 s5 s6 gravity, which checks each number against the charts its own sentence cites (WTO-style paragraph numbers inside link labels are known false positives). It found a wrong citation on the section 1 page and an uncited list on the section 7 page this round. On the current drafts it flags content/s4.md line 39: 'Non-fuel exports were 4,866 million US$ in 2023' cites s4-rca-fuels-effect, but no chart file or takeaway holds 4,866, so a reader can't find it in the cited chart. Put the number in that chart or cite where it is. The drafts also show internal ids (T2.3, G1.9, T1.5, G1.5, T1.2), so say them in plain words on the page, as T3.1 to T3.3 were asked to. scripts/find_internal_ids.py lists the 25 s3, s4, s5 and gravity charts whose notes show ids (Gate 2 decision D11 in reviews/gate2-review.md). From round 4's 12:24 restart (candidate T3.3-1 in reviews/ai-checks/T3.3.md): the 2024 crude share prints as 13.4% in s3-top-exports and content/s3.md section 3.3, but 13.5% in s3-fuel-export-share, because one script rounds a value already cut to two decimals (13.45) and the other rounds the full value (13.454). Section 9 says 13.5%. Round from the full value in both charts, re-run analysis/s3/run_all.py, and make the page say 13.5%."

## Gate 2 items open on your pages (`reviews/gate2-review.md`, Part 1)
Write each so it is easy to swap, and keep the alternative wording in the progress file.
- D7 (s6): the FDI rank rule. Ranks leave out economies under 1 million people and 24 financial centres named by UNCTAD (the UK stays in), with the all-economy rank alongside. Show both and say the rule in plain words.
- D8 (s6): the "resource-seeking" vs "market-seeking" split of 2024 inflows is our own grouping of BCEAO's sector names. Say so on the page.
- D11 (all pages): internal ids. Plain words in page text. Leave the chart notes alone, since D11 decides them.
- D12 (gravity): OLS, her Problem Set 1 template, as the headline with PPML as the robustness check (the recommendation). Keep a PPML-first version ready in the progress file.
- D13 (s4): wigs and hair articles (HS 67) are in the top five RCA list but are a 1.2% niche of exports. Keep them (her method) and say in plain words why a small product can have a high RCA.
- D14 (gravity): 14 partners and 0.15% of trade, not 17.
- D15 (s3): Mali's BACI figures look unreliable in 2003 and 2024. Keep Mali as a peer, with the caveat wherever a Mali trade number appears.

## What to do, in order
1. **Stop the page scripts overwriting content/.** Change `analysis/s3/write_text.py` and `analysis/s4/write_text.py` so they no longer write to `content/` (they keep writing `takeaways.md`, and may write a reference draft inside their own `analysis/` folder). Do this first, because steps 2 and 3 re-run those sections. The pages then become plain hand-edited Markdown like s1, s2, s7 and s9, which T4.1 and later fix tasks edit directly. The notes allow the other choice (the script as the page source). If you take it, say why in the progress file, and know that every later page edit would then have to go through the script.
2. **Section 3 rounding.** Make s3-top-exports round the 2024 crude share from the full value, so it reads 13.5% like s3-fuel-export-share. Re-run `analysis/s3/run_all.py`, run it a second time, and confirm the two runs give identical files. Run `git diff --stat` and confirm only the files you meant to change changed.
3. **Section 4's 4,866 and 4,709.** Non-fuel exports in 2023 and 2024 (million US$) are on the s4 draft citing s4-rca-fuels-effect, which doesn't hold them. Put them in that chart by code (computed, not typed) or cite the chart that holds them. If you change code, re-run `analysis/s4/run_all.py` twice and check as in step 2.
4. **Write the pages one at a time**, in this order: s3, gravity, s4, s5, s6. Use one `##` heading per rubric row, with the answer first. Place every chart of the page once, next to the text that cites it. After each page passes both checkers (below), tick it in the progress file, so a resume pass knows which pages are finished.
5. **Run the checks** on all five pages and `python3 scripts/validate_charts.py`.
6. **Write candidate AI-CHECKS** to `reviews/ai-checks/T3.4.md` in the format of the other files in that folder: every wrong number, wrong claim or self-contradiction you find in a chart, takeaway or draft, whoever wrote it.
7. **Finish** (below).

## How the site shows your pages
- The app (`app/src/components/PageParts.tsx`, `app/src/components/Markdown.tsx`, `app/src/lib/embeds.ts`) loads `content/<name>.md` and renders it as GitHub-flavored Markdown. Tables work. Raw HTML is not rendered. Headings shift down one level (a `#` line becomes an h2), and the page header already shows the title and a one-line lead from `app/src/lib/pages.ts`.
- The section 3 page has two blocks: first `content/s3.md` with the s3 charts, then a block the app heads "Does trade follow gravity?" with `content/gravity.md` and the 6 gravity charts. So `content/gravity.md` should not repeat that heading as its own `#` title: start with a short intro, then `##` subheadings. On the s3 page, point to the gravity part in plain words (for example "the last part of this page tests ..."), not "Row 3.7 is answered on the gravity page".
- A line holding only `[[chart:<id>]]` places that chart there. Any chart of the block you don't place is shown after your text. So place every chart once, in its own page: 26 in s3, 6 in gravity, 14 in s4, 16 in s5, 17 in s6.
- Titles: the finished pages use "# 1. Country profile" and so on. Use "# 3. Openness and trade patterns", "# 4. Specialization and comparative advantage", "# 5. Position in global value chains" and "# 6. Foreign direct investment" (the titles in `app/src/lib/pages.ts`).
- The From-class box comes from `config/class_links.json`, which has entries for sections 3, 4, 5, 6 and gravity. You don't write that box and you don't edit that file. You may mention a lecture in the text the way `content/s3.md` does ("(class, Sep 8, config/class_links.json)"), only where that file lists it. Its gravity entry says "We test French-speaking partners", but the regression has no language dummy until CEPII is cleared (coefficient 7 in `analysis/gravity/takeaways.md`). Don't repeat that claim. T4.1 fixes the config line.
- Cite with the chart id in parentheses after the claim, for example "(s3-openness-rank)", or with a named approved source and its URL for a fact that no chart carries. A data file path is not a citation readers can follow (`content/s4.md` line 61 cites a `data/clean/` file). Cite the chart that shows the number.
- Readers only: no process notes (like "Draft written before Gate 2 by the section-analyst (T2.3)" on line 3 of `content/s3.md`), no agent or task names, no internal ids, no rubric row numbers in the text (numbered headings such as "## 3.1 How open is Senegal?" are fine). How the numbers are built belongs on the Methods page (T4.3). A short reader-facing line such as "the chart id in parentheses after a claim points to the figure that shows it" is fine.

## Things to watch (from the orchestrator's read of the inputs)
1. **Numbers.** Every number on a page comes from a chart file or a takeaway, in the form written there. Never compute, re-round or type one on the page. If a page needs a number no chart holds, add it to the right chart by code (these are your sections), re-run, and cite that chart.
2. **Ranks.** Every ranked measure gets its global and Sub-Saharan rank "of N", with what rank 1 means, as the takeaways give them. Some ranks are not grades: openness (small economies look more open), backward participation (a high rank means more foreign content, not a better position), FDI relative to GDP. Say so in plain words where a reader could misread one.
3. **Years.** BACI runs to 2024 and Senegal's own Comtrade report gives 2025. TiVA ends in 2022, so no value-chain data reaches the oil years. FDI 2025 is preliminary. Say which year each claim is about.
4. **Oil wording, as fixed in the Wave 2 merge.** Refined exports before 2024 were "made from imported crude", not re-exports. HS 2711 is "Petroleum gas (HS 2711)", at least 98.7% butane in 2019 to 2024, not natural gas.
5. **Section 5.** Never call Senegal "upstream" from Eora alone. Keep the "sources disagree" box (s5-sources-disagree). Ghana and Mali come from Eora, always with the warning.
6. **Section 6.** The stock by source is by immediate investor, which can differ from the ultimate owner. Say so. The debt vs equity split carries the oil-and-gas loans story. State the limits of 6.3 and 6.6 plainly.
7. **Background knowledge.** What you remember about Senegal's trade, oil, FDI or the AfCFTA may be out of date. Use only what the takeaways, charts and briefs say, with their sources.

## Check your pages
Run `python3 scripts/check_content.py s3 s4 s5 s6 gravity` and `python3 scripts/check_cited_numbers.py s3 s4 s5 s6 gravity` (both written by the orchestrator, standard library only, read them if a message is unclear). check_content must show no errors. Read every warning, fix the real ones, and list each warning you leave in the progress file with the reason. check_cited_numbers requires each number to appear in a chart its own sentence or paragraph cites. Fix every miss except true false positives (for example a section number or a lecture date inside a class citation), and list each one you leave with the reason. Both checkers only test that numbers appear somewhere, so your own line-by-line read against the chart is what catches wrong words and wrong scope.

State of the drafts when the orchestrator ran both checkers this round:
- check_content: s3 has no errors and 5 warnings (internal ids T2.3, G1.9 and T1.5, the line 3 process note, the line 115 "Row 3.7" line). s4 has no errors and 5 warnings (4,866 in no chart, ids G1.5 and T1.2, two uncited paragraphs on lines 73 and 77).
- check_cited_numbers: s3, 225 numbers and 4 misses (the line 3 note, 73.2 on line 87 not in s3-composition-shift-table, "section 9" on line 93, line 115). s4, 223 numbers and 14 misses (2.8 on line 31 not in s4-rca-senegal-trend, 4,866 and 4,709 on line 39, 0.01 on line 57, 17.2 and the 2025 Comtrade 43% on line 61, the "Sep 29" lecture date on line 67, and the uncited notes block on lines 77 to 81).

## Changing code and charts
You are the section-analyst for these sections, so you may change their code and charts, within limits.
- Do: steps 1 to 3 above, and any real error that would put a wrong number or claim on a page. Fix it in the script, re-run that section's `run_all.py` twice, check the two runs are identical and the validator passes, and log it as an AI-CHECK candidate.
- Don't: change anything that is a Gate 2 call (D7, D8, the D11 chart notes, D12, D13, D14, D15), change a rank rule, or restyle charts. Don't touch sections 1, 2, 7 or 9, `config/`, `data/`, `scripts/`, `app/`, `AI-CHECKS.md`, `DECISIONS.md`, `RUBRIC-CHECKLIST.md`, `SOURCES.md` or `queue/`. Don't commit.
- After every re-run, run `git diff --stat` and confirm only the files you meant to change changed. List every changed chart file in your report.

## Unattended session
Nobody can answer a permission prompt during this run, so any Bash command outside the allowlist is denied automatically. Earlier rounds lost time to denials of some `&&` chains and pipes, shell `for` loops and `$variables` (denied again in the orchestrator session this round), `echo`, `xargs`, `du`, writes to /tmp, grep with escape codes, inline Python with `#` comment lines inside a quoted argument, and the absolute path to the venv Python. So run one simple command per Bash call from the project folder (no `cd`). Run Python as `python3 <relative path>` or `.venv/bin/python <relative path>`. Allowed commands include ls, cat, head, tail, wc, grep, find, sort, uniq, cut, sed, awk, mkdir, cp, mv, date, shasum, git status, git diff, python3 and .venv/bin/python. Use the Read, Write and Edit tools for files. WebFetch only to check a citation on an approved site (`SOURCES.md`).

## Finish
Set `Status: done` in the progress file. Return your final report as your last message: files written or changed (pages, scripts, charts, takeaways), each rubric row with the chart ids that answer it, both checkers' final output with every leftover and its reason, the validator result, the two-run identity checks, every sentence that depends on an open Gate 2 item with its alternative wording (a pointer to the progress file section is enough), claims you couldn't source, candidate AI-CHECKS, and anything only Cayden can do. If you run short of time, leave the progress file exact enough that a person could finish from it.
```

### 2026-11-09 13:29 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | message to the running T3.4 agent: section 3 double rounding (gold 12.1%) | session 8f99a69d-8b90-4cc9-90da-8bf532018599 | sent with SendMessage, added by hand at 2026-11-09 13:29 because the hook does not fire on SendMessage

```text
From the orchestrator (round 5), about your step 2 (section 3 rounding): the 13.4% is not the only number hit by double rounding, so fix the cause, not the one crude number.

analysis/s3/structure.py stores shares rounded to 2 decimals (lines 77, 108 and 124), and the text then prints them to 1 decimal. Any share whose second decimal is a 5 can come out wrong. My recompute from data/clean/trade_world_hs4.parquet (SEN, 2024, world-total rows excluded):
- HS 2709 crude: 13.4543%. One rounding gives 13.5. The chart text says 13.4.
- HS 7108 gold: 12.0498%. One rounding gives 12.0. The s3-top-exports takeaway, analysis/s3/takeaways.md (rows 3.3 and 3.6 lines) and content/s3.md line 45 say 12.1%, because the stored 12.05 prints as 12.1.
- HS 0303 frozen fish: 3.4501%. One rounding gives 3.5. The stored value is 3.45.

So format every number shown in text from the unrounded value, rounded once. Check whether other 2-decimal stores in analysis/s3 (structure.py, and partners.py or openness.py if they do the same) feed 1-decimal text too. Then re-run analysis/s3/run_all.py twice, and list every number in the s3 charts, takeaways and page that changes (git diff). Gold becomes 12.0%. Log it as an AI-CHECK candidate (it extends candidate T3.3-1).

For your information, these section 4 numbers match one rounding step in my recompute from data/clean/trade_world_hs2.parquet and trade_world_hs4.parquet: fuels 31.0% of 2024 exports (31.04), refined HS 2710 17.2% (17.219), and non-fuel exports 4,865.5 and 4,708.6 million US$ in 2023 and 2024, so 4,866 and 4,709 are right.

Carry on with your plan.
```

### 2026-11-09 13:40 | Cayden Khullar | human prompt | session 0fd8456c-783d-4a19-9fd6-427e246209e4

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-18 12:29 | Cayden Khullar | human prompt | session 08c32181-3b36-4d68-8829-79c5f6b5836c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-18 12:32 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | T3.4 pages for sections 3-6 and gravity | session 08c32181-3b36-4d68-8829-79c5f6b5836c

```text
You are running queue task T3.4 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). This is attempt 1 after a Nov 18 reset (an earlier, cut-off attempt left partial work, now committed).

Keep a progress file at `reviews/wave3/T3.4.md`. It already exists: resume from it, don't start over. Steps 1 to 3 of its plan are done (write_text.py scripts no longer write to content/, section 3 double rounding fixed, section 4 non-fuel totals added to the s4-rca-fuels-effect note). Step 4 (the five pages) is where you pick up. Existing drafts: content/s3.md, content/gravity.md, plus analysis/s3/page_draft.md and analysis/s4/page_draft.md as reference.

Read first: CLAUDE.md, DECISIONS.md (including the new Gate 2 section at the bottom), charts/SCHEMA.md, RUBRIC-CHECKLIST.md, the takeaways files analysis/s3, s4, s5, s6 and gravity, and content/s1.md and content/s9.md for tone.

## Task text (WORKFLOW.md section 3, Wave 3)
T3.4 | Text for sections 3 to 6 and gravity | section-analyst | Depends on Gate 2 | Writes `content/s3.md` to `content/s6.md`, `content/gravity.md`.
Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons.
Done when: content/s3.md to s6.md and content/gravity.md are written.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 3.1 Openness (X+M)/GDP over time vs regional peers. 3.2 Trade balance, goods and services charted separately. 3.3 Export and import structure by product. 3.4 Major trading partners. 3.5 Geographic concentration: depends on one or two partners? 3.6 20-year evolution: toward/away from manufacturing, services, commodities? 3.7 Does trade follow gravity? (our regression)
- 4.1 RCA by sector, compared with 2-3 regional peers. 4.2 Has comparative advantage shifted over the past decade? Which direction? 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP). 4.4 Does RCA match the Heckscher-Ohlin prediction? 4.5 What exporters look like (optional, no data, say so).
- 5.1 Value-added vs gross exports: size of foreign content. 5.2 GVC participation: backward + forward. 5.3 Upstream or downstream? 5.4 Most GVC-integrated sectors.
- 6.1 FDI inflows % GDP, 15-20 year series. 6.2 FDI stock by source country. 6.3 FDI stock by sector (partly, limits stated). 6.4 Greenfield vs M&A. 6.5 What does the sector pattern say foreign firms are looking for? 6.6 Does Senegal invest abroad? Where, which sectors? (partly). 6.7 Outward FDI relative to GDP.
- X1 Gravity regression (OLS + PPML) with plain-English results.
- G2 rankings with "of N" and direction, G5 labels and sources. The "Where" column of each row lists the chart ids that answer it.
One `##` heading per rubric row, answer first, with global and regional ranks wherever an index is involved.

## DECISIONS.md items that apply
- G1.2 value chains: OECD TiVA 2025 is main for SEN and CIV, Eora for GHA, MLI and the 1990s always with a warning, a "sources disagree" box, never call Senegal "upstream" from Eora alone, TiVA regional ranks are "of 8 Sub-Saharan economies".
- G1.3 every "% of GDP" uses WDI GDP, footnote where UNCTAD's differs. G1.4 2025 FDI shown, labeled preliminary.
- G1.5 WDI for openness and the trade balance, BACI for product mix, partners, RCA and gravity, Senegal series from 2003, BACI vs WDI import gap as a data-quality point.
- G1.8 gravity distances use the World Bank capital-coordinate fallback, pending Ramondo on CEPII (say "pending" in plain words). G1.9 official-text facts carry "(pending clearance)".
- Gate 2 (approved Nov 18): D7 FDI rank rule approved, state it on the s6 page with all-economy ranks alongside. D8 motive grouping approved, state on the s6 page that it is our grouping of BCEAO's sector names. D11 plain words, never internal ids, on the pages. D12 gravity page leads with OLS (her Problem Set 1 template), PPML as robustness. D13 keep wigs (HS 67) in the s4 top five and say why a small product can have a high RCA. D14 14 partners without capital coordinates (0.15% of trade), not 17. D15 keep Mali as a peer with the caveat.

## Wave 1 source reports for your data
reviews/wave1/T1.1.md (macro, WDI), T1.2.md (BACI trade, gravity inputs), T1.3.md (GVC), T1.4.md (FDI).

## Task notes (from queue/queue.json, verbatim)
NOV 18 RESTART: reassigned from Fable to Opus to save Fable for the review window, attempts reset. Resume from reviews/wave3/T3.4.md and the drafts already in content/s3.md and content/gravity.md, don't start over. Write only in content/ and analysis/; other agents are working in app/ at the same time. From T2.10: content/s3.md and content/s4.md already exist as drafts written by analysis/s3/write_text.py and analysis/s4/write_text.py, and re-running those scripts (or their run_all.py) overwrites them. Either make those scripts the source of the page text or stop them writing to content/, so a later re-run can't undo the page. s5, s6 and gravity have no content file yet. GATE 2 ANSWERED Nov 18 (DECISIONS.md, Gate 2, every recommendation approved): D12 the gravity page leads with OLS (her Problem Set 1 template), PPML as the robustness check. D13 keep wigs (HS 67) in the s4 top five and say on the page why a small product can have a high RCA. D7 the FDI rank rule is approved, state it on the s6 page with the all-economy ranks alongside. D8 the motive grouping is approved, state on the s6 page that it is our grouping of BCEAO's sector names. D15 keep Mali as a peer with the caveat. D14 the partners without capital coordinates are 14 (0.15% of trade), not 17. D11 plain words, not ids, on the pages. The ids inside the 25 s3, s4, s5 and gravity chart notes are fixed by F-20261118-5 after this task, so leave those notes alone. From round 4: check every page with python3 scripts/check_content.py s3 s4 s5 s6 gravity (no errors allowed, read every warning). From its 12:24 restart: also run python3 scripts/check_cited_numbers.py s3 s4 s5 s6 gravity, which checks each number against the charts its own sentence cites (WTO-style paragraph numbers inside link labels are known false positives). It found a wrong citation on the section 1 page and an uncited list on the section 7 page this round. On the current drafts it flags content/s4.md line 39: 'Non-fuel exports were 4,866 million US$ in 2023' cites s4-rca-fuels-effect, but no chart file or takeaway holds 4,866, so a reader can't find it in the cited chart. Put the number in that chart or cite where it is. The drafts also show internal ids (T2.3, G1.9, T1.5, G1.5, T1.2), so say them in plain words on the page, as T3.1 to T3.3 were asked to. scripts/find_internal_ids.py lists the 25 s3, s4, s5 and gravity charts whose notes show ids (Gate 2 decision D11 in reviews/gate2-review.md). From round 4's 12:24 restart (candidate T3.3-1 in reviews/ai-checks/T3.3.md): the 2024 crude share prints as 13.4% in s3-top-exports and content/s3.md section 3.3, but 13.5% in s3-fuel-export-share, because one script rounds a value already cut to two decimals (13.45) and the other rounds the full value (13.454). Section 9 says 13.5%. Round from the full value in both charts, re-run analysis/s3/run_all.py, and make the page say 13.5%.

## Also
- content/s3.md line 3 holds a process note for readers ("Draft written ..."). Drop it, or keep only the reader-facing part ("the chart id in parentheses after a claim points to the figure that shows it"). How numbers are built belongs on the Methods page.
- Never type a number into a page that no cited chart or takeaway holds. Run Python with `.venv/bin/python` (system python3 is fine for the two checkers and the validator).
- Do not edit app/, config/ or any other section's files. Do not commit (the orchestrator commits).
- Candidate AI-CHECKS go to reviews/ai-checks/T3.4.md.
- Work page by page and tick each in the progress file as it passes both checkers, so a cut-off loses little.
- Finish with: python3 scripts/check_content.py s3 s4 s5 s6 gravity, python3 scripts/check_cited_numbers.py s3 s4 s5 s6 gravity, python3 scripts/validate_charts.py. Then set Status: done in the progress file and report back: pages written, checker results (every leftover warning explained), files changed outside content/, any chart that changed, and AI-CHECK candidates.
```

### 2026-11-18 12:33 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | T4.1a site framework and pages 1,2,7,9 | session 08c32181-3b36-4d68-8829-79c5f6b5836c

```text
You are running queue task T4.1a for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1.

Keep a progress file at `reviews/wave4/T4.1a.md`. If it already exists, resume from it. The follow-on task T4.1 will read it to reuse your components, so list every component, the chart fields it supports, and how a page is wired.

Read first: CLAUDE.md, DECISIONS.md (including the Gate 2 section at the bottom), charts/SCHEMA.md, reviews/wave1/T1.10.md (how the app scaffold works: app/src, scripts/prepare-data.mjs, the render test), reviews/wave1/T1.9.md (class links), config/class_links.json, analysis/s9/takeaways.md (section "Fields added to the chart files").

## Task text
WORKFLOW.md section 3, Wave 4 T4.1 (first half, split Nov 18 so site work can start before T3.4 ends): "Wire real charts, text and 'From class' boxes into every page" | app-builder (Opus) | writes app/.
This half: the shared framework (page template, chart component, From-class box, navigation, support for every chart field below), then wire the four finished pages: content/s1.md, s2.md, s7.md, s9.md. Leave sections 3 to 6, gravity and home to T4.1.
Done when: npm run build passes, sections 1, 2, 7 and 9 render with their charts, text and From-class boxes, and the chart component handles every extra field listed in the notes.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- G5 Label axes, units, footnotes, source on every figure/table (validate_charts.py checks the files, this task checks how the app shows them).
- X3 "From class" callout in every section (this half: sections 1, 2, 7, 9).
- The page rows 1.1-1.3, 2.1-2.7, 7.1-7.7, 9.1-9.2: each page's text answers them, the site must show that text and every chart it places with `[[chart:<id>]]`.

## DECISIONS.md items that apply
- G1.4: 2025 FDI points shown in a lighter style with a note (preliminary_x).
- G1.6, G1.8, G1.9: charts and facts pending Ramondo carry "pending_clearance" or "(pending clearance)". Show that to readers in plain words, never as an id.
- Gate 2 D11: no internal ids (G1.x, T1.x) shown to readers. If the app prints any internal id itself (for example a pending_clearance code), show plain words instead. Chart notes that still hold ids are being fixed by separate tasks in analysis/, don't edit chart files.
- No em dashes or semicolons in site text.

## Task notes (from queue/queue.json, verbatim)
NOV 18 SPLIT of T4.1. Do the shared framework now: the page template, chart component, From-class box, navigation, and support for every chart field listed below, then wire the four finished pages (content/s1.md, s2.md, s7.md, s9.md). Leave sections 3 to 6, gravity and home to T4.1. Work only in app/ (and the one-line content/s9.md process-note fix below). T3.4 is writing in content/ at the same time and T4.3 is adding the Methods and Prompt Log pages in app/ at the same time: keep their routes, and re-read any file before editing it. From the original T4.1 notes: G1.4: five s6 charts (s6-inflows-gdp, s6-inflows-usd, s6-inward-stock-gdp, s6-outflows-gdp, s6-outward-stock-gdp) mark preliminary points with a preliminary_x field. Draw those points in a lighter style. The app ignores per-series styles today. Section 9 adds more fields the app ignores today: events (first oil, first GTA well, first LNG month) on 9 charts, preliminary_x on 4 (World Bank estimates and forecasts), series[].forecast and series[].dash, rank.global null with rank.global_n 0 on s9-rer-under-peg (SSA rank only), and string x values on s9-export-mix ('2025 (Senegal's report)') and s9-monthly-* ('YYYY-MM'). Chart ids are listed under 'Fields added to the chart files' in analysis/s9/takeaways.md. s1-income-timeline also carries events. From round 4: config/class_links.json line 103 (the gravity entry) says 'We test French-speaking partners', but the regression has no language dummy until CEPII is cleared (G1.8, AI-CHECK candidate T2.4-5). The From-class box on the section 3 page would show it. Fix that line before wiring the box (a one-line edit to the class-linker's file, noted in the run log), for example 'We test former colonizer France, ECOWAS and WAEMU, which shares the CFA franc, with French-speaking partners to follow once the CEPII dataset is cleared'. From round 4's 12:24 restart: content/s9.md line 3 is a process note ('Draft written before Gate 2 by the case-study-lead ...') that names a gate, an agent and folders readers can't use, and content/s3.md line 3 has one too unless T3.4 rewrites it. Before wiring the pages, drop those lines or keep only the reader-facing part ('the chart id in parentheses after a claim points to the figure that shows it'), and note the edit in the run log. How the numbers are built belongs on the Methods page (T4.3).

## Clarifications from the orchestrator
- Allowed edits outside app/: the one config/class_links.json gravity line, and content/s9.md line 3. Leave content/s3.md to T3.4 (it is rewriting that page now). Record both edits, with before and after text, in your progress file so the orchestrator can copy them to the run log.
- Re-read app/src/App.tsx, Layout.tsx and any nav or route file right before you edit it, since T4.3 adds its routes in parallel. Keep your edits to shared files small.
- Use the existing render test (npm run test:render) and add checks for the new fields if you can. Check a few pages in the built site, not only that the build passes.
- Don't edit charts/, analysis/, data/ or other content/ files. Do not commit (the orchestrator commits). Never sign in anywhere.
- Candidate AI-CHECKS (a time AI output was wrong and how you caught it) go to reviews/ai-checks/T4.1a.md.
- Finish with: python3 scripts/validate_charts.py and cd app && npm run build. Set Status: done in the progress file and report back: what renders, which chart fields are supported and how, the two edits outside app/, test results, and any problem left for T4.1.
```

### 2026-11-18 12:33 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | T4.3 Methods and Prompt Log pages | session 08c32181-3b36-4d68-8829-79c5f6b5836c

```text
You are running queue task T4.3 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1.

Keep a progress file at `reviews/wave4/T4.3.md`. If it already exists, resume from it.

Read first: CLAUDE.md, DECISIONS.md (including the Gate 2 section at the bottom), BUILD-MAP.md, SOURCES.md, charts/SCHEMA.md, reviews/wave1/T1.10.md (how the app scaffold works: the Methods page already builds a data file list from data/MANIFEST.csv, and the Prompt Log page renders PROMPTS.md, OTHER-TOOLS.md and AI-CHECKS.md), and app/src/pages/.

## Task text
WORKFLOW.md section 3, Wave 4 T4.3: "Methods page (formulas, data dictionary from the manifest, repo link, how AI was used) and Prompt Log page" | app-builder | writes app/.
Done when: both pages render with real content.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- X5 Methods page with formulas and data dictionary.
- G4 Submit the Markdown file (prompt log) alongside the website link: the Prompt Log page shows prompt-log/PROMPTS.md and offers it as a download.
- G6 Analyze AI output critically, keep prompts in Markdown: the Prompt Log page shows AI-CHECKS.md. It has no entries yet (they wait for Cayden's own "Our take"), so the page must handle an empty file gracefully and must not invent entries. You may describe how we check AI output (validator, check_numbers scripts, independent checkers, the candidates in reviews/ai-checks/) in plain words, from the repo's own files.
- G1 and G3: Methods explains that every figure is built from raw data by our code, from approved sources only.

## Content for the Methods page (every statement must come from repo files, never from memory)
- Formulas actually used in analysis/: openness (X+M)/GDP, Balassa RCA (see analysis/s4), partner HHI (analysis/s3), the gravity OLS and PPML specifications (analysis/gravity), GVC backward and forward participation (analysis/s5), FDI % of WDI GDP and the rank rule (analysis/s6), the tariff rank rule (analysis/s7), how ranks are counted (1 = best, "of N", global and Sub-Saharan Africa). Read each formula from the code or takeaways, not from memory.
- Data dictionary from data/MANIFEST.csv (and data/clean/ file names), grouped by source, with the retrieval date.
- Sources: the approved list in SOURCES.md, plus the items still waiting for the professor (G1.6 poverty line, G1.8 CEPII distances, G1.9 official texts) in plain words, and the Gate 1 and Gate 2 choices that change what readers see (for example WDI GDP for every "% of GDP" with the section 9 exception, 2025 FDI preliminary, BACI vs WDI, G1.10 election details left off, the "top quarter" rule rank / N of 0.25 or less, the FDI rank rule). Plain words only, no internal ids like G1.3 or T2.4 shown to readers (Gate 2 D11).
- Repo link: the git remote is https://github.com/vividestateimaging-gif/ec391-senegal-app (it may be private, say "repository" and link it, don't claim it is public).
- How AI was used: AI agents did the production work under Cayden's direction with group review, every prompt logged automatically, AI mistakes logged in AI-CHECKS.md, independent checker agents. Base this on CLAUDE.md, WORKFLOW.md and README files, and keep it factual.
- How the numbers are built (this belongs here, not on the section pages): chart id in parentheses after a claim points to the figure that shows it, every chart file is made by a script in analysis/ from data/clean/, which comes from data/raw/ listed in the manifest.

## Task notes (from queue/queue.json, verbatim)
NOV 18: runs now, alongside T3.4 and T4.1a. Put the pages in their own files under app/src/pages/ and only add route and nav lines to shared files. Re-read any shared file before editing it, since T4.1a is editing app/ at the same time.

## Also
- T4.1a (another app-builder) is rebuilding the shared framework (page template, chart component, From-class box, navigation) right now. Keep your work in your own page files and small helpers of your own. Re-read App.tsx, Layout.tsx, lib/pages.ts or any nav file right before each edit and keep those edits to a few lines.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Don't edit charts/, analysis/, data/, content/, config/ or prompt-log/. Do not commit (the orchestrator commits). Never sign in anywhere.
- Candidate AI-CHECKS go to reviews/ai-checks/T4.3.md.
- Finish with: python3 scripts/validate_charts.py and cd app && npm run build, and look at both pages in the built site (npm run preview or the render test). Set Status: done in the progress file and report back: what each page shows, where each fact came from, test results, and anything left for T4.1 or the checkers.
```

### 2026-11-18 13:18 | Cayden Khullar | human prompt | session 71524f7d-60f3-4fe9-ad93-9aaaa8429267

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-18 13:19 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.5 home page | session 71524f7d-60f3-4fe9-ad93-9aaaa8429267

```text
You are running queue task **T3.5: Home page** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md` and `DECISIONS.md` first and follow them.

Keep a progress file at `reviews/wave3/T3.5.md`. If it already exists, resume from it.

## Task text (WORKFLOW.md section 3, Wave 3, T3.5)
| T3.5 | Home page: Senegal at a glance + 5 headline findings | `research-writer` (Opus) | depends on T3.1-T3.4 (all done) | writes `content/home.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

**Done when:** `content/home.md` is written with a "Senegal at a glance" block and 5 headline findings.

## Inputs
- Finished section pages: `content/s1.md`, `s2.md`, `s3.md`, `s4.md`, `s5.md`, `s6.md`, `s7.md`, `s9.md`, `gravity.md`. Match their format (look at how they cite chart ids and place charts).
- `analysis/<section>/takeaways.md` for every section, the chart files in `charts/`, and `research/` briefs.
- Wave 1 source context: `reviews/wave1-report.md` (and `reviews/wave1/T1.*.md` if you need a source detail).
- Progress files of the section writers: `reviews/wave3/T3.1.md` to `T3.4.md`.

## Rubric rows this page summarizes (RUBRIC-CHECKLIST.md)
Guiding principles: G1 own figures from raw data, G2 rankings ("ranks Nth in its region on X", always "of N", 1 = best), G3 approved sources only, G5 every figure labeled and sourced. The 5 headlines should come from the highest-weight parts of her rubric: depth of trade and FDI analysis (35%: sections 3 to 6, RCA, GVC, gravity) and the case study plus country generalities (20%: sections 1, 2, 9). Pick findings that answer her questions (sections 1.1 to 9.2), not just show data, and give a global and regional rank wherever an index is involved.

## DECISIONS.md items that apply
All of Gate 1 and Gate 2 apply, especially: G1.1 (case study framing "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch", with stated limits), G1.2 (never call Senegal "upstream" from Eora alone, TiVA regional ranks are "of 8 Sub-Saharan economies"), G1.3 (WDI GDP for every % of GDP, except D2 for section 9 debt and current account ratios, footnoted), G1.4 (2025 FDI is preliminary), G1.5 (WDI for openness and balance, BACI for mix, partners, RCA, gravity), G1.6 (poverty: both lines, never one chart, pending Ramondo), G1.7 (B-READY main, no overall rank), G1.8 (gravity distances on the fallback, pending clearance), G1.9 (official texts pending clearance, fallbacks), **G1.10 (election details left off: the president's name from the World Bank source and nothing more. Do not mention election dates, terms or vote rules)**, D5 (verdict: no Dutch disease visible yet, the live risk is fiscal), D7 (FDI rank rule), D10 ("top quarter" = rank / N of 0.25 or less), D11 (no internal ids like G1.x, T1.x, D9 in reader-facing text), D12 (gravity headline is OLS).

Anything resting on a pending clearance gets a "(pending clearance)" note in text, in plain words (for example "pending the professor's approval of the CEPII distances"), never an id.

## Notes from the queue (read carefully)
"From round 4's 12:24 restart (T3.1 to T3.3): when the home page lifts a headline from a section page, keep its scope and its source. Three traps found this round: (1) 'Only Ghana and Nigeria trade under the AfCFTA so far' is true only of the 15 West African countries in s7-bloc-members (candidate T3.2-1). (2) End-2023 debt is 99.7% of GDP in the Court of Auditors' report (s1-timeline-events) and 111.0% after an outside audit firm's reconciliation (s9-debt). They are two separate steps, so never call 111.0% 'the audit' (candidate T3.1-5). (3) No approved source names the investor or the sector of the 2025 investor-state case. Check the page with python3 scripts/check_content.py home and python3 scripts/check_cited_numbers.py home."

Run those checks with `.venv/bin/python` (system python3 has no pandas). Both must pass with 0 errors. If `check_content.py` or `check_cited_numbers.py` does not accept `home` as a section, read the script, and if a small change is needed to support the home page, make it and say so in your progress file (do not weaken any existing check).

## Running in parallel with you this round
- F-20261118-1 (section-analyst) is editing `analysis/s1/` and the s1 chart files to remove election rules, the 2024 election date and internal ids. Do not cite any election detail from s1 charts. Do not edit `analysis/`, `charts/` or other `content/*.md` files.
- T4.2 (app-builder) is working in `app/`. Do not touch `app/`. T4.1 will wire `content/home.md` into the site later.

## Rules
- Every number on the page must already be in a chart file or a takeaways file computed from `data/clean/`. Never type a number you "know". Copy figures exactly as computed (same rounding as the chart).
- Short sentences, plain English, no em dashes, no semicolons.
- Log candidate AI-CHECKS (anything you found wrong in an AI output, including the section pages) in `reviews/ai-checks/T3.5.md`, using the template in `AI-CHECKS.md`. Do not write to `AI-CHECKS.md` itself.
- Finish with a short report: what is on the page, the 5 headlines with their chart ids, check results, and any candidates logged.
```

### 2026-11-18 13:19 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | T4.2 peer switcher and slider | session 71524f7d-60f3-4fe9-ad93-9aaaa8429267

```text
You are running queue task **T4.2: Peer switcher and year slider** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md` and `DECISIONS.md` first and follow them.

Keep a progress file at `reviews/wave4/T4.2.md`. If it already exists, resume from it.

## Task text (WORKFLOW.md section 3, Wave 4, T4.2)
| T4.2 | Peer switcher and year slider on the right charts | `app-builder` | writes `app/` |

**Done when:** the controls work on the right charts, and the render test passes.

## Context
- The site is Vite + React + TypeScript + Plotly in `app/`. T4.1a built the framework and wired sections 1, 2, 7 and 9. **Read `reviews/wave4/T4.1a.md` first** (component guide) and reuse its chart component. `reviews/wave4/T4.3.md` describes the Methods and Prompt Log pages.
- Charts are JSON files in `charts/` (schema `charts/SCHEMA.md`). Every country series carries `iso3`.
- Peers and blocs: `config/peers.json`. Default peers: Côte d'Ivoire (CIV), Ghana (GHA), Mali (MLI), plus the Sub-Saharan Africa aggregate (SSF). Wave 1 report for the peer set: `reviews/wave1/T1.5.md`.
- "The right charts": a peer switcher only where a chart has several country series to toggle, and a year slider only where a chart has a time dimension that benefits from one (for example the RCA heatmap year frames, 2003, 2008, 2013, 2018, 2023, 2024, or cross-section charts with several years). Decide chart by chart from the JSON, and list your choice per chart in the progress file. Do not add controls where they would hide required context.

## Rubric rows (RUBRIC-CHECKLIST.md)
- X4 (our extra): Peer switcher + year slider.
- G5: label axes, units, footnotes, source on every figure and table. The controls must never hide axis labels, units, source, notes or the takeaway.
- G2: rankings stay visible.

## DECISIONS.md items that apply
- G1.4: 2025 FDI points (preliminary_x) keep their lighter style when a control changes the view.
- G1.6: the two poverty lines ($3.00 and $2.15) are never shown in one chart. The switcher must not merge them.
- G1.2: TiVA vs Eora series are labeled by source. Keep the labels.
- D11: no internal ids (G1.x, T1.x) in anything the reader sees.

## Notes from the queue
"From T4.1a (Nov 18): read reviews/wave4/T4.1a.md first. A chart's second and third Senegal series get switcher colors (magenta, green). Add a rule for several series of one country."
So: country colors must stay consistent per iso3 across charts, and when one chart has several series for the same country (for example Senegal exports and Senegal imports, or two sources), give them a same-country treatment (same hue family with dash or shade differences, or a neutral palette for non-country series) instead of borrowing the peer colors.

## Running in parallel with you this round
- T3.5 (research-writer) is writing `content/home.md`. Do not edit `content/`.
- F-20261118-1 (section-analyst) is editing `analysis/s1/` and `charts/s1-*.json` (text only). Do not edit `charts/` or `analysis/`. Re-read any chart file before relying on it.
- T4.1 runs later and wires sections 3 to 6, gravity and home. Make your controls generic (driven by the chart JSON) so they work on those pages when T4.1 wires them, and note in the progress file how T4.1 should turn them on.

## Checks before you finish
- `cd app && npm run build` passes.
- The render test passes (`app/scripts/test-render.mjs`, see T4.1a's notes for how to run it). Add tests for the switcher and slider. Use `node scripts/shoot-charts.mjs` as T4.1a describes to look at the result.
- `.venv/bin/python scripts/validate_charts.py` still passes (you should not have changed charts).
- Stop any preview or dev server you start before you finish.
- Log candidate AI-CHECKS (anything you found wrong in an AI output) in `reviews/ai-checks/T4.2.md`. Do not write to `AI-CHECKS.md`.
- Finish with a short report: which charts got which control, test results, and any files you changed outside `app/` (there should be none).
```

### 2026-11-18 13:19 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-1 s1 election fix | session 71524f7d-60f3-4fe9-ad93-9aaaa8429267

```text
You are running queue fix task **F-20261118-1: Section 1 chart text: strict G1.10 and plain words (Gate 2 D9, D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

Keep a progress file at `reviews/fix/F-20261118-1.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **G1.10:** Election details left off (vote shares, seats, party names exist only in news). Profile says who is president (World Bank source) and nothing more.
- **D9:** G1.10 stays strict. Cut the election rules and the 2024 election date from s1-facts-table, s1-timeline-events and s1-income-timeline, and drop their "no other election details" lines.
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md, section 1)
- 1.1 Geography, population, official language(s), political system, capital. Where: s1-facts-table, `analysis/s1/takeaways.md`. Election details left off (G1.10).
- 1.2 Historical trajectory: development phases, structural breaks. Where: s1-income-timeline, s1-timeline-events, s1-phases-table, s1-growth-decomposition, s1-income-peers.
"Political system" is still required: say what the system is (for example a presidential republic, from the approved source) and name the president, without vote rules, terms, dates of elections or referendums.

## Wave 1 source reports
`reviews/wave1/T1.5.md` (peers and bloc dates) and `reviews/wave1/T1.6.md` (profile data). Also `reviews/wave1-report.md`.

## Notes from the queue
"From Gate 2 (DECISIONS.md, Gate 2, D9 and D11, approved Nov 18). G1.10 stays strict: the profile names the president (World Bank source) and nothing more about elections. Cut the election rules (direct vote, five-year term, two-term limit, 2016 referendum), 'elected in 2024' and the 24 March 2024 election event from those three charts and from analysis/s1/takeaways.md, and drop the self-contradicting 'no other election details' lines (candidate T3.1-1). content/s1.md is already strict, so change it only if it cites something you remove. Replace the ids G1.10, T1.5 and T1.6 in the notes of s1-facts-table, s1-income-peers, s1-income-timeline and s1-timeline-events with plain words. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md."

## Done when
s1-facts-table, s1-timeline-events and s1-income-timeline carry no rules for electing the president, no 2024 election date and no 'no other election details' line, `analysis/s1/takeaways.md` matches, `scripts/find_internal_ids.py` lists no s1 chart, two runs of `analysis/s1/run_all.py` are byte-identical, `scripts/check_content.py s1` and `scripts/check_cited_numbers.py s1` pass, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s1 chart in the progress file, and list exactly which charts changed and why. If a removed timeline event changes any number elsewhere (for example a count of events quoted in content/s1.md), fix the citing text.

## Running in parallel with you this round
- T3.5 (research-writer) is writing `content/home.md`. Do not edit it.
- T4.2 (app-builder) is working in `app/`. Do not touch `app/`.
- Touch only `analysis/s1/`, `charts/s1-*.json` (through the scripts), `content/s1.md` (only if needed), `reviews/fix/F-20261118-1.md` and `reviews/ai-checks/F-20261118-1.md`.

Finish with a short report: charts changed, text removed, check results, and any candidates logged.
```

### 2026-11-18 15:03 | Cayden Khullar | human prompt | session 08b7c742-8e3b-4402-a0e6-ff25fd8d32a0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-18 15:03 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | T3.5 home page | session 08b7c742-8e3b-4402-a0e6-ff25fd8d32a0

```text
You are running queue task **T3.5: Home page** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md` and `DECISIONS.md` first and follow them.

**This is attempt 2. Resume from progress file.** Attempt 1 was cut off by the usage limit right after it wrote the plan in `reviews/wave3/T3.5.md` (no steps ticked, no page written). Read that file and continue from it, do not start a new one.

Keep a progress file at `reviews/wave3/T3.5.md`. If it already exists, resume from it.

## Task text (WORKFLOW.md section 3, Wave 3, T3.5)
| T3.5 | Home page: Senegal at a glance + 5 headline findings | `research-writer` (Opus) | depends on T3.1-T3.4 (all done) | writes `content/home.md` |

"Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons."

**Done when:** `content/home.md` is written with a "Senegal at a glance" block and 5 headline findings.

## Inputs
- Finished section pages: `content/s1.md`, `s2.md`, `s3.md`, `s4.md`, `s5.md`, `s6.md`, `s7.md`, `s9.md`, `gravity.md`. Match their format (look at how they cite chart ids and place charts).
- `analysis/<section>/takeaways.md` for every section, the chart files in `charts/`, and `research/` briefs.
- Wave 1 source context: `reviews/wave1-report.md` (and `reviews/wave1/T1.*.md` if you need a source detail).
- Progress files of the section writers: `reviews/wave3/T3.1.md` to `T3.4.md`.

## Rubric rows this page summarizes (RUBRIC-CHECKLIST.md)
Guiding principles: G1 own figures from raw data, G2 rankings ("ranks Nth in its region on X", always "of N", 1 = best), G3 approved sources only, G5 every figure labeled and sourced. The 5 headlines should come from the highest-weight parts of her rubric: depth of trade and FDI analysis (35%: sections 3 to 6, RCA, GVC, gravity) and the case study plus country generalities (20%: sections 1, 2, 9). Pick findings that answer her questions (sections 1.1 to 9.2), not just show data, and give a global and regional rank wherever an index is involved.

## DECISIONS.md items that apply
All of Gate 1 and Gate 2 apply, especially: G1.1 (case study framing "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch", with stated limits), G1.2 (never call Senegal "upstream" from Eora alone, TiVA regional ranks are "of 8 Sub-Saharan economies"), G1.3 (WDI GDP for every % of GDP, except D2 for section 9 debt and current account ratios, footnoted), G1.4 (2025 FDI is preliminary), G1.5 (WDI for openness and balance, BACI for mix, partners, RCA, gravity), G1.6 (poverty: both lines, never one chart, pending Ramondo), G1.7 (B-READY main, no overall rank), G1.8 (gravity distances on the fallback, pending clearance), G1.9 (official texts pending clearance, fallbacks), **G1.10 (election details left off: the president's name from the World Bank source and nothing more. Do not mention election dates, terms or vote rules)**, D5 (verdict: no Dutch disease visible yet, the live risk is fiscal), D7 (FDI rank rule), D10 ("top quarter" = rank / N of 0.25 or less), D11 (no internal ids like G1.x, T1.x, D9 in reader-facing text), D12 (gravity headline is OLS).

Anything resting on a pending clearance gets a "(pending clearance)" note in text, in plain words (for example "pending the professor's approval of the CEPII distances"), never an id.

## Notes from the queue (read carefully)
"From round 4's 12:24 restart (T3.1 to T3.3): when the home page lifts a headline from a section page, keep its scope and its source. Three traps found this round: (1) 'Only Ghana and Nigeria trade under the AfCFTA so far' is true only of the 15 West African countries in s7-bloc-members (candidate T3.2-1). (2) End-2023 debt is 99.7% of GDP in the Court of Auditors' report (s1-timeline-events) and 111.0% after an outside audit firm's reconciliation (s9-debt). They are two separate steps, so never call 111.0% 'the audit' (candidate T3.1-5). (3) No approved source names the investor or the sector of the 2025 investor-state case. Check the page with python3 scripts/check_content.py home and python3 scripts/check_cited_numbers.py home."

Also: section 2's "top quarter" count is about to be recomputed with the rank / N <= 0.25 rule (fix task F-20261118-2, not yet run). Do not quote a "top quarter" count on the home page. And the s7 AfCFTA sentence and several chart notes are being reworded by fix tasks later, so quote the scoped versions, never an id.

Run those checks with `.venv/bin/python` (system python3 has no pandas). Both must pass with 0 errors. If `check_content.py` or `check_cited_numbers.py` does not accept `home` as a section, read the script, and if a small change is needed to support the home page, make it and say so in your progress file (do not weaken any existing check).

## Running in parallel with you this round
- F-20261118-1 (section-analyst) is editing `analysis/s1/` and the s1 chart files to remove election rules, the 2024 election date and internal ids. Do not cite any election detail from s1 charts. Do not edit `analysis/`, `charts/` or other `content/*.md` files.
- T4.2 (app-builder) is working in `app/`. Do not touch `app/`. T4.1 will wire `content/home.md` into the site later.

## Rules
- Every number on the page must already be in a chart file or a takeaways file computed from `data/clean/`. Never type a number you "know". Copy figures exactly as computed (same rounding as the chart).
- Short sentences, plain English, no em dashes, no semicolons.
- Log candidate AI-CHECKS (anything you found wrong in an AI output, including the section pages) in `reviews/ai-checks/T3.5.md`, using the template in `AI-CHECKS.md`. Do not write to `AI-CHECKS.md` itself.
- Finish with a short report: what is on the page, the 5 headlines with their chart ids, check results, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-18 15:04 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | T4.2 peer switcher and slider | session 08b7c742-8e3b-4402-a0e6-ff25fd8d32a0

```text
You are running queue task **T4.2: Peer switcher and year slider** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md` and `DECISIONS.md` first and follow them.

**This is attempt 2. Resume from progress file.** Attempt 1 was cut off by the usage limit right after it wrote the plan in `reviews/wave4/T4.2.md` (no steps ticked, no app changes made). Read that file and continue from it, do not start a new one.

Keep a progress file at `reviews/wave4/T4.2.md`. If it already exists, resume from it.

## Task text (WORKFLOW.md section 3, Wave 4, T4.2)
| T4.2 | Peer switcher and year slider on the right charts | `app-builder` | writes `app/` |

**Done when:** the controls work on the right charts, and the render test passes.

## Context
- The site is Vite + React + TypeScript + Plotly in `app/`. T4.1a built the framework and wired sections 1, 2, 7 and 9. **Read `reviews/wave4/T4.1a.md` first** (component guide) and reuse its chart component. `reviews/wave4/T4.3.md` describes the Methods and Prompt Log pages.
- Charts are JSON files in `charts/` (schema `charts/SCHEMA.md`). Every country series carries `iso3`.
- Peers and blocs: `config/peers.json`. Default peers: Côte d'Ivoire (CIV), Ghana (GHA), Mali (MLI), plus the Sub-Saharan Africa aggregate (SSF). Wave 1 report for the peer set: `reviews/wave1/T1.5.md`.
- "The right charts": a peer switcher only where a chart has several country series to toggle, and a year slider only where a chart has a time dimension that benefits from one (for example the RCA heatmap year frames, 2003, 2008, 2013, 2018, 2023, 2024, or cross-section charts with several years). Decide chart by chart from the JSON, and list your choice per chart in the progress file. Do not add controls where they would hide required context.

## Rubric rows (RUBRIC-CHECKLIST.md)
- X4 (our extra): Peer switcher + year slider.
- G5: label axes, units, footnotes, source on every figure and table. The controls must never hide axis labels, units, source, notes or the takeaway.
- G2: rankings stay visible.

## DECISIONS.md items that apply
- G1.4: 2025 FDI points (preliminary_x) keep their lighter style when a control changes the view.
- G1.6: the two poverty lines ($3.00 and $2.15) are never shown in one chart. The switcher must not merge them.
- G1.2: TiVA vs Eora series are labeled by source. Keep the labels.
- D11: no internal ids (G1.x, T1.x) in anything the reader sees.

## Notes from the queue
"From T4.1a (Nov 18): read reviews/wave4/T4.1a.md first. A chart's second and third Senegal series get switcher colors (magenta, green). Add a rule for several series of one country."
So: country colors must stay consistent per iso3 across charts, and when one chart has several series for the same country (for example Senegal exports and Senegal imports, or two sources), give them a same-country treatment (same hue family with dash or shade differences, or a neutral palette for non-country series) instead of borrowing the peer colors.

## Running in parallel with you this round
- T3.5 (research-writer) is writing `content/home.md`. Do not edit `content/`.
- F-20261118-1 (section-analyst) is editing `analysis/s1/` and `charts/s1-*.json` (text only). Do not edit `charts/` or `analysis/`. Re-read any chart file before relying on it.
- T4.1 runs later and wires sections 3 to 6, gravity and home. Make your controls generic (driven by the chart JSON) so they work on those pages when T4.1 wires them, and note in the progress file how T4.1 should turn them on.

## Checks before you finish
- `cd app && npm run build` passes.
- The render test passes (`app/scripts/test-render.mjs`, see T4.1a's notes for how to run it). Add tests for the switcher and slider. Use `node scripts/shoot-charts.mjs` as T4.1a describes to look at the result.
- `.venv/bin/python scripts/validate_charts.py` still passes (you should not have changed charts).
- Stop any preview or dev server you start before you finish. (An earlier task left a `vite preview` on port 4181. Pick a different port, do not rely on it.)
- Log candidate AI-CHECKS (anything you found wrong in an AI output) in `reviews/ai-checks/T4.2.md`. Do not write to `AI-CHECKS.md`.
- Finish with a short report: which charts got which control, test results, and any files you changed outside `app/` (there should be none). Set Status: done in the progress file.
```

### 2026-11-18 15:04 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-1 s1 election fix | session 08b7c742-8e3b-4402-a0e6-ff25fd8d32a0

```text
You are running queue fix task **F-20261118-1: Section 1 chart text: strict G1.10 and plain words (Gate 2 D9, D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

**This is attempt 2. Resume from progress file if one exists.** Attempt 1 was cut off by the usage limit before it wrote any file (no `reviews/fix/` folder exists yet, and no s1 file changed). Start the progress file now.

Keep a progress file at `reviews/fix/F-20261118-1.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **G1.10:** Election details left off (vote shares, seats, party names exist only in news). Profile says who is president (World Bank source) and nothing more.
- **D9:** G1.10 stays strict. Cut the election rules and the 2024 election date from s1-facts-table, s1-timeline-events and s1-income-timeline, and drop their "no other election details" lines.
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md, section 1)
- 1.1 Geography, population, official language(s), political system, capital. Where: s1-facts-table, `analysis/s1/takeaways.md`. Election details left off (G1.10).
- 1.2 Historical trajectory: development phases, structural breaks. Where: s1-income-timeline, s1-timeline-events, s1-phases-table, s1-growth-decomposition, s1-income-peers.
"Political system" is still required: say what the system is (for example a presidential republic, from the approved source) and name the president, without vote rules, terms, dates of elections or referendums.

## Wave 1 source reports
`reviews/wave1/T1.5.md` (peers and bloc dates) and `reviews/wave1/T1.6.md` (profile data). Also `reviews/wave1-report.md`.

## Notes from the queue
"From Gate 2 (DECISIONS.md, Gate 2, D9 and D11, approved Nov 18). G1.10 stays strict: the profile names the president (World Bank source) and nothing more about elections. Cut the election rules (direct vote, five-year term, two-term limit, 2016 referendum), 'elected in 2024' and the 24 March 2024 election event from those three charts and from analysis/s1/takeaways.md, and drop the self-contradicting 'no other election details' lines (candidate T3.1-1). content/s1.md is already strict, so change it only if it cites something you remove. Replace the ids G1.10, T1.5 and T1.6 in the notes of s1-facts-table, s1-income-peers, s1-income-timeline and s1-timeline-events with plain words. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md."

## Done when
s1-facts-table, s1-timeline-events and s1-income-timeline carry no rules for electing the president, no 2024 election date and no 'no other election details' line, `analysis/s1/takeaways.md` matches, `scripts/find_internal_ids.py` lists no s1 chart, two runs of `analysis/s1/run_all.py` are byte-identical, `scripts/check_content.py s1` and `scripts/check_cited_numbers.py s1` pass, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s1 chart in the progress file, and list exactly which charts changed and why. If a removed timeline event changes any number elsewhere (for example a count of events quoted in content/s1.md), fix the citing text.

## Running in parallel with you this round
- T3.5 (research-writer) is writing `content/home.md`. Do not edit it.
- T4.2 (app-builder) is working in `app/`. Do not touch `app/`.
- Touch only `analysis/s1/`, `charts/s1-*.json` (through the scripts), `content/s1.md` (only if needed), `reviews/fix/F-20261118-1.md` and `reviews/ai-checks/F-20261118-1.md`.

Finish with a short report: charts changed, text removed, check results, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-19 05:23 | Cayden Khullar | human prompt | session 97c200e6-e3e9-4724-9828-fff9bd05ba9d

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-19 09:06 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-3 section 7 fixes | session 97c200e6-e3e9-4724-9828-fff9bd05ba9d

```text
You are running queue fix task **F-20261118-3: Section 7: AfCFTA scope and plain words (Gate 2 D17d, D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 1. Keep a progress file at `reviews/fix/F-20261118-3.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D17 (d):** "of these 15" added to the AfCFTA sentence in the section 7 script.
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- **G1.9** (still pending Ramondo): official texts for dates and legal status only. Every fact from these keeps `pending_clearance` and its approved fallback. Keep `G19_STATUS` in `analysis/s7/common.py` exactly as it is.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md, section 7)
- 7.2 PTAs: partner, year in force, scope (goods / services / investment). Where: s7-agreements (pending G1.9), s7-market-access.
- 7.3 Regional bloc and stage of integration (FTA, CU, common market). Where: s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands.

## Wave 1 source reports
`reviews/wave1/T1.5.md` (peers, bloc membership and dates) and `reviews/wave1-report.md`.

## Notes from the queue (verbatim)
"From Gate 2 (DECISIONS.md, Gate 2, D17d and D11, approved Nov 18). Candidate T3.2-1: the sentence is true only of the 15 countries in s7-bloc-members, so put the scope in the script that writes it, so no other page can lift it without its scope. Replace 'T1.5' in the s7-agreements note with plain words. Keep G19_STATUS in analysis/s7/common.py as it is (Ramondo has not answered G1.9). content/s7.md already states the scope, so change it only if a quoted sentence changes. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md."
Also search every s7 chart's reader-facing text for other process words (Gate, G1.x, T1.x, T2.x, orchestrator, agent) and replace them the same way. The 11 pending-clearance facts must still say they are pending in plain words.

## Done when
The s7-bloc-members takeaway and row 7.3 of `analysis/s7/takeaways.md` say the "only Ghana and Nigeria trade under the AfCFTA" finding holds "of these 15" West African countries, set by code, `scripts/find_internal_ids.py` lists no s7 chart, `analysis/s7/check_numbers.py` passes, two runs of `analysis/s7/run_all.py` are byte-identical, `scripts/check_content.py s7` and `scripts/check_cited_numbers.py s7` pass, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s7 chart in the progress file, and list exactly which charts changed and why. If Bash denies a Python run, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks.

## Running in parallel with you this round
- T4.1 (app-builder) is working in `app/`. Do not touch `app/`.
- F-20261118-2 (section-analyst) is editing `analysis/s2/`, `charts/s2-*.json`, `content/s2.md` and maybe `content/home.md`. Do not touch them.
- Touch only `analysis/s7/`, `charts/s7-*.json` (through the scripts), `content/s7.md` (only if a quoted sentence changes), `reviews/fix/F-20261118-3.md` and `reviews/ai-checks/F-20261118-3.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: charts changed, text changed, check results, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-19 09:06 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-2 section 2 fixes | session 97c200e6-e3e9-4724-9828-fff9bd05ba9d

```text
You are running queue fix task **F-20261118-2: Section 2: top-quarter rule, tied WGI ranks, plain words (Gate 2 D10, D17a, D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 1. Keep a progress file at `reviews/fix/F-20261118-2.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D10:** "Top quarter" means rank / N of 0.25 or less, stated on the page. Section 2 recomputes the count and the page uses the swap wording.
- **D17 (a):** Name every tied WGI dimension in section 2.
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- **G1.6** (still pending Ramondo): poverty shows both lines, $3.00 main and $2.15, never in one chart. Keep `pending_clearance` on those charts.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md, section 2)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions, radar or table (s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks)
- 2.5 CPI rank and trend (s2-cpi-trend, s2-cpi-ranks, s2-index-ranks)
- 2.6 LPI (s2-lpi-trend, s2-lpi-ranks, s2-lpi-components)
- 2.7 Global AND regional rank on each index, plus what it implies for trade and investment (s2-index-ranks plus each index chart, `analysis/s2/takeaways.md`). Gate 2 settled the "top quarter" rule (D10).
- 2.2 poverty (s2-poverty-215, s2-poverty-300, pending G1.6) for the D11 note fix.

## Wave 1 source reports
`reviews/wave1/T1.6.md` and `reviews/wave1/T1.7.md` (check which cover WGI, CPI, B-READY, LPI and poverty), plus `reviews/wave1-report.md`.

## Notes from the queue (verbatim)
"From Gate 2 (DECISIONS.md, Gate 2, D10, D17a and D11, approved Nov 18). D10: 'top quarter' now means rank / N of 0.25 or less (the round 2 orchestrator recount was 7 of 12, confirm it by code). Put the count and the rule in s2-index-ranks or its takeaway so the page can cite it, then apply the ready swap wording in reviews/wave3/T3.1.md to content/s2.md (you may edit content/s2.md for this). D17a: governance.py line 62 keeps the first of two tied items, so Government Effectiveness shows as the best SSA rank when Control of Corruption ties at 6 of 48 (candidate T3.1-2). Name every tied dimension, and check every other 'best' and 'worst' pick in analysis/s2 for the same bug. D11: replace 'G1.6' in the notes of s2-poverty-215 and s2-poverty-300 with plain words. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2: content/home.md (T3.5) copies the s2 index table (scores and both ranks for the six WGI dimensions, CPI, B-READY pillars, LPI). If any s2 rank or tied pick changes, update that table in content/home.md to match and rerun check_content.py home and check_cited_numbers.py home."
Also: content/home.md (T3.5) was told not to quote a top-quarter count until this task ran. If home.md has a natural place that already speaks of "top quarter", keep it consistent with your new count, but do not add new claims to the home page.

## Done when
The top-quarter count is recomputed by code in `analysis/s2` with rank / N <= 0.25 and the rule is stated in the chart or takeaway that holds it, `content/s2.md` section 2.7 uses the rank / N swap wording from `reviews/wave3/T3.1.md` with the new count, `analysis/s2/governance.py` names every tied best or worst WGI dimension, `scripts/find_internal_ids.py` lists no s2 chart, two runs of `analysis/s2/run_all.py` are byte-identical, `scripts/check_content.py s2` and `scripts/check_cited_numbers.py s2` pass, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s2 chart in the progress file, and list exactly which charts changed and why. If Bash denies a Python run, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks.

## Running in parallel with you this round
- T4.1 (app-builder) is wiring pages in `app/`, including the home page. Do not touch `app/`.
- F-20261118-3 (section-analyst) is editing `analysis/s7/` and `charts/s7-*.json`. Do not touch them. If you change `scripts/find_internal_ids.py` or any shared script, say so (you should not need to).
- Touch only `analysis/s2/`, `charts/s2-*.json` (through the scripts), `content/s2.md`, `content/home.md` (only the copied s2 table or a top-quarter count, if needed), `reviews/fix/F-20261118-2.md` and `reviews/ai-checks/F-20261118-2.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: the new top-quarter count and which indexes are in it, the tied dimensions now named, charts changed, page edits, check results, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-19 09:06 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | T4.1 wire remaining pages | session 97c200e6-e3e9-4724-9828-fff9bd05ba9d

```text
You are running queue task **T4.1: Wire the remaining pages (sections 3 to 6, gravity, home)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md` and `DECISIONS.md` first and follow them.

This is attempt 1. Keep a progress file at `reviews/wave4/T4.1.md`. If it already exists, resume from it.

## Task text (WORKFLOW.md section 3, Wave 4, T4.1)
| T4.1 | Wire real charts, text and "From class" boxes into every page | `app-builder` (Opus) | writes `app/` |
T4.1a (done Nov 18) already built the framework and wired sections 1, 2, 7 and 9. This task wires the rest: `content/s3.md`, `content/s4.md`, `content/s5.md`, `content/s6.md`, `content/gravity.md` and `content/home.md`, with their charts and From-class boxes.

**Done when:** `npm run build` passes and every page renders.

## Context
- Vite + React + TypeScript + Plotly in `app/`. **Read `reviews/wave4/T4.1a.md` first** (component guide) and reuse its page template, chart component and From-class box. Also read `reviews/wave4/T4.2.md` (country picker and year slider, driven by each chart's `peer_switcher` and `year_slider` flags, so nothing extra is needed to turn them on) and `reviews/wave4/T4.3.md` (Methods and Prompt Log pages).
- Charts are JSON files in `charts/` (schema `charts/SCHEMA.md`). Pages place them with `[[chart:<id>]]`.
- From-class links: `config/class_links.json` (section -> lecture/reading).

## Rubric rows (RUBRIC-CHECKLIST.md)
- X3: "From class" callout in every section. After this task every section page should have its box.
- G5: label axes, units, footnotes, source on every figure and table. The page must show them for every chart.
- G2: rankings ("of N", global and Sub-Saharan Africa) stay visible.
- Sections 3.1-3.7, 4.1-4.5, 5.1-5.4, 6.1-6.7 and X1 (gravity) are answered in the content files you are wiring. Show them as written, do not rewrite the analysis.

## DECISIONS.md items that apply
- G1.4: the five s6 FDI charts with `preliminary_x` (s6-inflows-gdp, s6-inflows-usd, s6-inward-stock-gdp, s6-outflows-gdp, s6-outward-stock-gdp) draw 2025 lighter. T4.1a's chart component already handles `preliminary_x`. Confirm it does on these charts.
- G1.2: TiVA and Eora series keep their source labels, and the s5 "the sources disagree" box shows.
- G1.8: gravity charts carry `pending_clearance`. Show it as the plain sentence T4.1a uses.
- D11: no internal ids (G1.x, T1.x, X1, X2) in anything the reader sees.
- D12: the gravity page leads with OLS, PPML as the robustness check (already in content/gravity.md).

## Wave 1 source reports
None needed for wiring. `reviews/wave2-report.md` lists the charts per section if you need it.

## Notes from the queue (verbatim, earlier items already resolved are marked)
"NOV 18: the framework and sections 1, 2, 7, 9 were wired in T4.1a. Read reviews/wave4/T4.1a.md first and reuse its components. This task wires content/s3.md to s6.md, gravity.md and home.md, their From-class boxes, and applies the class_links.json gravity fix and the content/s3.md process-line fix below. [...] UPDATE Nov 18 after T4.1a: the class_links.json gravity line and both process lines (content/s3.md by T3.4, content/s9.md by T4.1a) are already fixed. Check each new page with node scripts/shoot-charts.mjs /trade --all and add it to REAL_PAGES in app/scripts/test-render.mjs. On /trade the heading 'Does trade follow gravity?' is followed by '3.7 Does Senegal's trade follow gravity?', so drop one. Class citations in page text read '(class, Sep 3, config/class_links.json)', a file path readers can't use: render them without the path. T4.3 wrote its own chart-link component for the Methods page, merge it with ChartRefLink if that is simple. Added Nov 18 round 2: content/home.md uses '#' headings for its two blocks, so keep title-from-text off for home (T3.5). T4.2's controls follow each chart's peer_switcher and year_slider flags, so nothing extra is needed to turn them on (reviews/wave4/T4.2.md)."
The preliminary_x, events, forecast, dash, rank.global null and string-x fields from the original notes are already handled by T4.1a's component. Check they work on the new pages (s6 preliminary points in particular).

## Running in parallel with you this round
- F-20261118-2 (section-analyst) is editing `analysis/s2/`, `charts/s2-*.json`, `content/s2.md`, and may update the index table in `content/home.md` if an s2 rank changes. Re-read `content/home.md` just before your final build and render test, and do not edit it unless a rendering fix truly needs it (note any edit in the progress file).
- F-20261118-3 (section-analyst) is editing `analysis/s7/` and `charts/s7-*.json`.
- Do not edit `charts/`, `analysis/` or `content/` (except as above). If a content or chart problem blocks you, record it in the progress file and as a candidate, and work around it in the app only if that is a display fix.
- Known chart-text items queued for F-20261118-5 (do not fix them yourself): s4-rca-heatmap stored view 2024 vs text 2023, s3-fuel-export-share 'style' vs 'dash', peer_switcher on four s5 charts, '(G1.2)' in two s5 charts, 'X1' heading in content/gravity.md. If the app can hide an id-looking heading prefix generically without hiding real rubric numbers like '3.7', you may do that, but say so.

## Checks before you finish
- `cd app && npm run build` passes.
- The render test passes (`app/scripts/test-render.mjs`), with every new page added to REAL_PAGES. Look at each new page with `node scripts/shoot-charts.mjs <route> --all` as T4.1a describes.
- `.venv/bin/python scripts/validate_charts.py` still passes. If Bash denies a Python run, say so in the report and the orchestrator will run it.
- Stop any preview or dev server you start before you finish. Do not rely on port 4181.
- Log candidate AI-CHECKS (anything you found wrong in an AI output) in `reviews/ai-checks/T4.1.md` using the template in `AI-CHECKS.md`. Do not write to `AI-CHECKS.md`.
- Finish with a short report: pages wired with chart counts, From-class boxes, test results, and any files changed outside `app/` (there should be none, or say exactly which). Set Status: done in the progress file.
```

### 2026-11-19 19:15 | Cayden Khullar | human prompt | session db7d769b-b2ab-4d8a-9928-2277c19372e7

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-19 19:26 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-2 section 2 fixes | session db7d769b-b2ab-4d8a-9928-2277c19372e7

```text
You are running queue fix task **F-20261118-2: Section 2: top-quarter rule, tied WGI ranks, plain words (Gate 2 D10, D17a, D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 2. Attempt 1 was cut off before it wrote anything (the Mac went to sleep, API error), so there should be no progress file. Keep a progress file at `reviews/fix/F-20261118-2.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D10:** "Top quarter" means rank / N of 0.25 or less, stated on the page. Section 2 recomputes the count and the page uses the swap wording.
- **D17 (a):** Name every tied WGI dimension in section 2.
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- **G1.6** (still pending Ramondo): poverty shows both lines, $3.00 main and $2.15, never in one chart. Keep `pending_clearance` on those charts.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md, section 2)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions, radar or table (s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks)
- 2.5 CPI rank and trend (s2-cpi-trend, s2-cpi-ranks, s2-index-ranks)
- 2.6 LPI (s2-lpi-trend, s2-lpi-ranks, s2-lpi-components)
- 2.7 Global AND regional rank on each index, plus what it implies for trade and investment (s2-index-ranks plus each index chart, `analysis/s2/takeaways.md`). Gate 2 settled the "top quarter" rule (D10).
- 2.2 poverty (s2-poverty-215, s2-poverty-300, pending G1.6) for the D11 note fix.

## Wave 1 source reports
`reviews/wave1/T1.6.md` and `reviews/wave1/T1.7.md` (check which cover WGI, CPI, B-READY, LPI and poverty), plus `reviews/wave1-report.md`.

## Notes from the queue (verbatim)
"NOV 19 ROUND: attempt 1 was cut off before it wrote anything (the Mac went to sleep mid-response, API error). No progress file and no file changes, so start fresh. From Gate 2 (DECISIONS.md, Gate 2, D10, D17a and D11, approved Nov 18). D10: 'top quarter' now means rank / N of 0.25 or less (the round 2 orchestrator recount was 7 of 12, confirm it by code). Put the count and the rule in s2-index-ranks or its takeaway so the page can cite it, then apply the ready swap wording in reviews/wave3/T3.1.md to content/s2.md (you may edit content/s2.md for this). D17a: governance.py line 62 keeps the first of two tied items, so Government Effectiveness shows as the best SSA rank when Control of Corruption ties at 6 of 48 (candidate T3.1-2). Name every tied dimension, and check every other 'best' and 'worst' pick in analysis/s2 for the same bug. D11: replace 'G1.6' in the notes of s2-poverty-215 and s2-poverty-300 with plain words. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2: content/home.md (T3.5) copies the s2 index table (scores and both ranks for the six WGI dimensions, CPI, B-READY pillars, LPI). If any s2 rank or tied pick changes, update that table in content/home.md to match and rerun check_content.py home and check_cited_numbers.py home."
Also: content/home.md (T3.5) was told not to quote a top-quarter count until this task ran. If home.md has a natural place that already speaks of "top quarter", keep it consistent with your new count, but do not add new claims to the home page.

## Done when
The top-quarter count is recomputed by code in `analysis/s2` with rank / N <= 0.25 and the rule is stated in the chart or takeaway that holds it, `content/s2.md` section 2.7 uses the rank / N swap wording from `reviews/wave3/T3.1.md` with the new count, `analysis/s2/governance.py` names every tied best or worst WGI dimension, `scripts/find_internal_ids.py` lists no s2 chart, two runs of `analysis/s2/run_all.py` are byte-identical, `scripts/check_content.py s2` and `scripts/check_cited_numbers.py s2` pass, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s2 chart in the progress file, and list exactly which charts changed and why. If Bash denies a command, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks. Write the progress file early and update it as you go, so a cut-off run can resume.

## Running in parallel with you this round
- F-20261118-4 (case-study-lead) is editing `analysis/s9/`, `charts/s9-*.json`, `content/s9.md`, and the shared checkers `scripts/check_content.py` and `scripts/find_internal_ids.py` (adding checks for X-ids, "Wave N" and "Gate N", and having find_internal_ids.py read `analysis/<section>/takeaways.md`). Do not edit those scripts. If the new version flags something in `analysis/s2/takeaways.md` while you work, fix it in plain words through the s2 scripts and say so.
- F-20261118-5 (section-analyst) is editing `analysis/s3`, `s4`, `s5`, `gravity`, their charts and `content/s3.md`, `s4.md`, `s5.md`, `gravity.md`. Do not touch them.
- The orchestrator may be building the app for deploy. Do not touch `app/`.
- Touch only `analysis/s2/`, `charts/s2-*.json` (through the scripts), `content/s2.md`, `content/home.md` (only the copied s2 table or a top-quarter count, if needed, re-read it just before editing), `reviews/fix/F-20261118-2.md` and `reviews/ai-checks/F-20261118-2.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: the new top-quarter count and which indexes are in it, the tied dimensions now named, charts changed, page edits, check results, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-19 19:27 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261118-5 s3 s4 s5 gravity fixes | session db7d769b-b2ab-4d8a-9928-2277c19372e7

```text
You are running queue fix task **F-20261118-5: Sections 3, 4, 5 and gravity: plain words in chart notes (Gate 2 D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 1. Keep a progress file at `reviews/fix/F-20261118-5.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead. This task covers s3, s4, s5 and gravity.
- **D14:** G1.8 corrected to 14 partners without capital coordinates (0.15% of trade), not 17.
- **D12:** The gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check. Keep it.
- **D13:** Keep wigs (HS 67) in the top five RCA products, and the page says why a small product can have a high RCA. Keep it.
- **D15:** Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.
- **G1.2:** TiVA is the main GVC source for SEN and CIV, Eora for GHA, MLI and the 1990s with a warning, plus the "sources disagree" box. Regional TiVA ranks are "of 8 Sub-Saharan economies". Never call Senegal "upstream" from Eora alone.
- **G1.5:** WDI for openness and trade balance, BACI for product mix, partners, RCA and gravity, Senegal series from 2003.
- **G1.8** (CEPII) and **G1.9** are still pending Ramondo. Keep every `pending_clearance` field.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 3.1 to 3.6 (openness, balances, structure, partners, concentration, 20-year evolution) on the s3-* charts, `analysis/s3/takeaways.md`
- 3.7 and X1 Does trade follow gravity? OLS + PPML with plain-English results (gravity-* 6 charts, `analysis/gravity/takeaways.md`, pending G1.8)
- 4.1 to 4.4 RCA vs peers, shift over the decade, endowments, Heckscher-Ohlin match (s4-* charts, `analysis/s4/takeaways.md`). 4.5 stays "no data".
- 5.1 to 5.4 value added vs gross, participation, upstream or downstream, most integrated sectors (s5-* charts, `analysis/s5/takeaways.md`)

## Wave 1 source reports
`reviews/wave1/T1.1.md` (BACI), `reviews/wave1/T1.2.md` (gravity inputs), `reviews/wave1/T1.3.md` (TiVA, Eora, GVC), plus `reviews/wave1-report.md`. The section records are `reviews/wave2/T2.3.md`, `T2.4.md`, `T2.5.md`, `T2.6.md` and `reviews/wave3/T3.4.md`.

## Notes from the queue (verbatim)
"From Gate 2 (DECISIONS.md, Gate 2, D11, approved Nov 18). 25 charts show ids: gravity 6 (G1.8), s3 3 (G1.3), s4 8 (T1.1, T1.2), s5 8 (G1.2, G1.5, T1.3, including the takeaway lines of s5-export-coverage, s5-forwardness-country and s5-sources-disagree). Run python3 scripts/find_internal_ids.py for the list. Where a gravity note gives the partners without coordinates, it is 14 partners and 0.15% of trade (D14), not 17. Depends on T3.4 (a deviation from the no-dependency rule for fix tasks, logged in queue/run-log.md) because T3.4 is editing analysis/s3 and analysis/s4 and writing these pages. If a page in content/ quotes a sentence you change, update the page to match. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2 from T3.5 and T4.2: (a) s4-rca-heatmap stores 2024 as its main view but its takeaway, row order and content/s4.md describe 2023 (fuels 1.3 in 2023 vs 2.36 in 2024, gold 4.3 vs 3.08). Make the stored main view 2023, or rewrite the text for 2024, by code. The app's slider already opens on 2023. Its note also says 'T1.2'. (b) s3-fuel-export-share writes 'style': 'dashed' but the schema field is 'dash': 'dash'. Fix in analysis/s3. (c) s5-foreign-content-share, s5-forwardness-country, s5-participation-sen-civ and s5-ssa-participation set peer_switcher but have no real choice (one peer, or all 8 TiVA economies must stay). Set it false. (d) '(G1.2)' in the s5-export-coverage takeaway and the s5-ssa-participation note. (e) analysis/s4/takeaways.md calls chemicals 'almost all phosphoric acid', but by the 2024 shares it is about 70% (6.7 of 9.4 points), candidate T3.5. Reword by code and fix any page that quotes it. (f) content/gravity.md has an 'X1' heading. Drop the id. Added Nov 19 from T4.1: (g) chemicals forwardness is 0.0 in s5-wb-sectors-table and s5-forwardness-sectors but labeled 'downstream', while content/s5.md calls it 'in the middle' and also counts it among the downstream sectors. Make the label rule and the page agree, by code. If you rename the 'The sources disagree' heading in content/s5.md, the boxes entry in app/src/lib/pages.ts must change too, so tell the orchestrator instead of editing app/."

Notes from the orchestrator:
- (a): the app's year slider on s4-rca-heatmap already opens on 2023 (T4.2, T4.1). Making the stored main view 2023 is the smaller change and keeps the text, page and app in agreement. If you choose 2024 instead, say so loudly in the report because the app would then disagree.
- (c): turning peer_switcher off changes what the app shows on those four charts. That is intended. List the four in your report so the orchestrator can rebuild the app and check them.
- content/home.md lifts headlines from s3-export-structure, gravity-distance-scatter and s5-participation-sen-civ. If any sentence it quotes changes, update home.md to match (re-read it just before editing, F-20261118-2 may touch its s2 table) and run `scripts/check_content.py home` and `scripts/check_cited_numbers.py home`.
- Check every page with `scripts/check_content.py s3 s4 s5 gravity` and `scripts/check_cited_numbers.py s3 s4 s5 gravity` (WTO-style paragraph numbers inside link labels are known false positives).

## Done when
`scripts/find_internal_ids.py` lists no s3, s4, s5 or gravity chart, every changed section's `run_all.py` gives byte-identical output twice, `analysis/s4/verify_outputs.py` and `analysis/s5/check_numbers.py` pass, `scripts/check_content.py` and `scripts/check_cited_numbers.py` pass on s3 s4 s5 gravity, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every chart you touch in the progress file, and list exactly which charts changed and why. If Bash denies a command, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks. Write the progress file early and update it as you go, so a cut-off run can resume. This task is large (four sections, items a to g): work section by section and record each one as done in the progress file before moving on.

## Running in parallel with you this round
- F-20261118-4 (case-study-lead) is editing `analysis/s9/`, `content/s9.md`, and the shared checkers `scripts/check_content.py` and `scripts/find_internal_ids.py`. It is adding checks for X-ids, "Wave N" and "Gate N" and making find_internal_ids.py read `analysis/<section>/takeaways.md` too. Do not edit those scripts. When the new checks land, they may flag hits in your sections' takeaways files or pages: fix them in plain words through your scripts, that is in scope.
- F-20261118-2 (section-analyst) is editing `analysis/s2/`, `charts/s2-*.json`, `content/s2.md` and maybe the s2 table in `content/home.md`.
- The orchestrator may be building the app for deploy. Do not touch `app/`.
- Touch only `analysis/s3/`, `analysis/s4/`, `analysis/s5/`, `analysis/gravity/`, their `charts/` files (through the scripts), `content/s3.md`, `s4.md`, `s5.md`, `gravity.md`, `content/home.md` (only a quoted sentence that changed), `reviews/fix/F-20261118-5.md` and `reviews/ai-checks/F-20261118-5.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: the ids removed per section, items (a) to (g) and how each was settled, charts changed and why, page edits (including home.md), the four peer_switcher charts, check results, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-19 19:27 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261118-4 section 9 plain words | session db7d769b-b2ab-4d8a-9928-2277c19372e7

```text
You are running queue fix task **F-20261118-4: Section 9: plain words in chart notes (Gate 2 D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 1. Keep a progress file at `reviews/fix/F-20261118-4.md`. If it already exists, resume from it.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead. One fix per section, this one is s9.
- **D2:** Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. Keep the footnotes (their meaning, in plain words).
- **D6:** ANSD late-2025 totals use the June 2026 re-posting. Settled.
- **D1, D3, D4, D5:** GTA quote kept, both the "already at capacity" quote and ANSD 2026 tonnes kept side by side, production months are the computed counts (19 annual, 28 monthly), verdict accepted as written (no Dutch disease visible yet, the live risk is fiscal). Nothing to change for these, don't undo them.
- **G1.9** (official texts) is still pending Ramondo. Keep every `pending_clearance` field and "(pending clearance)" note.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 9.1 One policy, shock or episode distinctive to Senegal (s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, `analysis/s9/takeaways.md`)
- 9.2 Argued with our own data, limits stated (13 s9 charts)
- X2 Dutch disease with the CFA peg twist (s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-fiscal-balance, s9-monthly-tonnes, s9-what-to-watch)

## Wave 1 source reports
`reviews/wave1/T1.8.md`, `reviews/wave1/T1.9.md` and `reviews/wave1/T1.10.md` (check which cover the case study, BCEAO, IMF and ANSD sources), plus `reviews/wave1-report.md` and `research/case-study-options.md`. Your own earlier record is `reviews/wave2/T2.9.md` and `reviews/wave3/T3.3.md`.

## Notes from the queue (verbatim)
"From Gate 2 (DECISIONS.md, Gate 2, D11, approved Nov 18). s9-current-account and s9-debt say 'G1.3' in their notes. Say it in plain words, for example that other pages divide by World Bank GDP but no approved file gives these levels in a currency to do that, so this chart uses the IMF's, World Bank's or BCEAO's own ratio. Gate 2 approved that exception (D2), so keep the footnote's meaning. content/s9.md line 3 is already fixed (T4.1a), leave it. Added after round 1 of Nov 18, two page fixes: (1) the heading '## X2 The verdict so far' shows an internal id in the heading and in the page's contents list, so drop 'X2' (candidate T4.1a-3). (2) content/s9.md says no approved source gives the operators' names, but BCEAO's 2024 balance of payments report names the Sangomar partners on PDF page 25 (candidate T3.4-5). Check the saved raw file, then either give the names with that citation (put them in s9_case_timeline.csv or a chart by code, with the quote checked) or reword the sentence so it is true. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2: (3) candidate T4.2: the s9-current-account note says '(G1.3 footnote)'. (4) candidate T3.5: content/s9.md still calls two Gate 2 items open (decisions D2 and D6). Both were approved Nov 18, so state them as settled in plain words. (5) scripts/check_content.py does not catch X-ids (X1, X2) in headings. Add that check (case-sensitive, headings and body) without weakening any other check, and note it in the progress file. Added Nov 19 from F-20261118-3 (candidate in reviews/ai-checks/F-20261118-3.md): scripts/find_internal_ids.py and scripts/check_content.py also miss 'Wave N' and 'Gate N', and neither reads the analysis/<section>/takeaways.md files, whose data-quality notes feed the Methods page. analysis/s9/takeaways.md has 'Gate 2' six times. When you add the X-id check, also catch 'Wave N' and 'Gate N', have find_internal_ids.py read takeaways files too, then fix the s9 hits in plain words. List any other section's hits in the progress file for its owner."

Notes from the orchestrator on the checker changes:
- The X-id check must not flag ordinary text such as "X1" inside a data value or the rubric ids that `content/*.md` files are allowed to hold in cited chart ids. Read both scripts fully first, and test the new checks on every content file (`s1 s2 s3 s4 s5 s6 s7 s9 gravity home`) before and after, so you can show exactly which new hits appear. Other sections' hits are for their owners (F-20261118-5 owns s3, s4, s5, gravity; F-20261118-7 owns s6; F-20261118-2 owns s2), so list them, don't fix them.
- If the new checks would make `check_content.py` fail on a page another task is fixing this round, that is expected. Record it, don't weaken the check.

## Done when
`scripts/find_internal_ids.py` lists no s9 chart, the D2 GDP-basis footnotes still say which GDP each ratio uses, `analysis/s9/check_numbers.py` passes, two runs of `analysis/s9/run_all.py` are byte-identical, `scripts/check_content.py s9` and `scripts/check_cited_numbers.py s9` pass, `scripts/validate_charts.py` passes, `content/s9.md` has no 'X2' heading, and its operator-names sentence agrees with BCEAO's 2024 report.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s9 chart in the progress file, and list exactly which charts changed and why. If Bash denies a command, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks. Write the progress file early and update it as you go, so a cut-off run can resume.

## Running in parallel with you this round
- F-20261118-2 (section-analyst) is editing `analysis/s2/`, `charts/s2-*.json`, `content/s2.md` and maybe the s2 table in `content/home.md`.
- F-20261118-5 (section-analyst) is editing `analysis/s3`, `s4`, `s5`, `gravity`, their charts and `content/s3.md`, `s4.md`, `s5.md`, `gravity.md`. Both use `scripts/find_internal_ids.py` and `scripts/check_content.py` while you change them, so keep both scripts working at every save (edit in one pass, test right away).
- The orchestrator may be building the app for deploy. Do not touch `app/`.
- Touch only `analysis/s9/`, `charts/s9-*.json` (through the scripts), `content/s9.md`, `data/clean/s9_case_timeline.csv` and its manifest row if you add the operator names there, `scripts/check_content.py`, `scripts/find_internal_ids.py`, `reviews/fix/F-20261118-4.md` and `reviews/ai-checks/F-20261118-4.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: charts changed and why, the new checker rules and every hit they give on each section, the operator-names outcome with its quote and page, page edits, check results, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-20 00:28 | Cayden Khullar | human prompt | session 72879a03-ef5c-4ddc-926d-64d7f92e5db9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-20 01:54 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261118-5 s3 s4 s5 gravity fixes | session 72879a03-ef5c-4ddc-926d-64d7f92e5db9

```text
You are running queue fix task **F-20261118-5: Sections 3, 4, 5 and gravity: plain words in chart notes (Gate 2 D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 2. Keep a progress file at `reviews/fix/F-20261118-5.md`. It already exists: resume from it, don't start over. Attempt 1 was cut off by the usage limit while still on plan step 1 (reading). No hashes were taken and no other file changed (git confirms), so begin with step 1 and step 2.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead. This task covers s3, s4, s5 and gravity.
- **D14:** G1.8 corrected to 14 partners without capital coordinates (0.15% of trade), not 17.
- **D12:** The gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check. Keep it.
- **D13:** Keep wigs (HS 67) in the top five RCA products, and the page says why a small product can have a high RCA. Keep it.
- **D15:** Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.
- **G1.2:** TiVA is the main GVC source for SEN and CIV, Eora for GHA, MLI and the 1990s with a warning, plus the "sources disagree" box. Regional TiVA ranks are "of 8 Sub-Saharan economies". Never call Senegal "upstream" from Eora alone.
- **G1.5:** WDI for openness and trade balance, BACI for product mix, partners, RCA and gravity, Senegal series from 2003.
- **G1.8** (CEPII) and **G1.9** are still pending Ramondo. Keep every `pending_clearance` field.

## Rules for every analyst (WORKFLOW.md Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 3.1 to 3.6 (openness, balances, structure, partners, concentration, 20-year evolution) on the s3-* charts, `analysis/s3/takeaways.md`
- 3.7 and X1 Does trade follow gravity? OLS + PPML with plain-English results (gravity-* 6 charts, `analysis/gravity/takeaways.md`, pending G1.8)
- 4.1 to 4.4 RCA vs peers, shift over the decade, endowments, Heckscher-Ohlin match (s4-* charts, `analysis/s4/takeaways.md`). 4.5 stays "no data".
- 5.1 to 5.4 value added vs gross, participation, upstream or downstream, most integrated sectors (s5-* charts, `analysis/s5/takeaways.md`)

## Wave 1 source reports
`reviews/wave1/T1.1.md` (BACI), `reviews/wave1/T1.2.md` (gravity inputs), `reviews/wave1/T1.3.md` (TiVA, Eora, GVC), plus `reviews/wave1-report.md`. The section records are `reviews/wave2/T2.3.md`, `T2.4.md`, `T2.5.md`, `T2.6.md` and `reviews/wave3/T3.4.md`.

## Notes from the queue (verbatim)
"Resume from progress file. Attempt 1 (Nov 19 19:27) was cut off by the usage limit while reading files (plan step 1, no hashes, no other file changed). From Gate 2 (DECISIONS.md, Gate 2, D11, approved Nov 18). 25 charts show ids: gravity 6 (G1.8), s3 3 (G1.3), s4 8 (T1.1, T1.2), s5 8 (G1.2, G1.5, T1.3, including the takeaway lines of s5-export-coverage, s5-forwardness-country and s5-sources-disagree). Run python3 scripts/find_internal_ids.py for the list. Where a gravity note gives the partners without coordinates, it is 14 partners and 0.15% of trade (D14), not 17. Depends on T3.4 (a deviation from the no-dependency rule for fix tasks, logged in queue/run-log.md) because T3.4 is editing analysis/s3 and analysis/s4 and writing these pages. If a page in content/ quotes a sentence you change, update the page to match. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2 from T3.5 and T4.2: (a) s4-rca-heatmap stores 2024 as its main view but its takeaway, row order and content/s4.md describe 2023 (fuels 1.3 in 2023 vs 2.36 in 2024, gold 4.3 vs 3.08). Make the stored main view 2023, or rewrite the text for 2024, by code. The app's slider already opens on 2023. Its note also says 'T1.2'. (b) s3-fuel-export-share writes 'style': 'dashed' but the schema field is 'dash': 'dash'. Fix in analysis/s3. (c) s5-foreign-content-share, s5-forwardness-country, s5-participation-sen-civ and s5-ssa-participation set peer_switcher but have no real choice (one peer, or all 8 TiVA economies must stay). Set it false. (d) '(G1.2)' in the s5-export-coverage takeaway and the s5-ssa-participation note. (e) analysis/s4/takeaways.md calls chemicals 'almost all phosphoric acid', but by the 2024 shares it is about 70% (6.7 of 9.4 points), candidate T3.5. Reword by code and fix any page that quotes it. (f) content/gravity.md has an 'X1' heading. Drop the id. Added Nov 19 from T4.1: (g) chemicals forwardness is 0.0 in s5-wb-sectors-table and s5-forwardness-sectors but labeled 'downstream', while content/s5.md calls it 'in the middle' and also counts it among the downstream sectors. Make the label rule and the page agree, by code. If you rename the 'The sources disagree' heading in content/s5.md, the boxes entry in app/src/lib/pages.ts must change too, so tell the orchestrator instead of editing app/."

Notes from the orchestrator:
- (a): the app's year slider on s4-rca-heatmap already opens on 2023 (T4.2, T4.1). Making the stored main view 2023 is the smaller change and keeps the text, page and app in agreement. If you choose 2024 instead, say so loudly in the report because the app would then disagree.
- (c): turning peer_switcher off changes what the app shows on those four charts. That is intended. List the four in your report so the orchestrator can rebuild the app and check them.
- content/home.md lifts headlines from s3-export-structure, gravity-distance-scatter and s5-participation-sen-civ. If any sentence it quotes changes, update home.md to match (re-read it just before editing) and run `scripts/check_content.py home` and `scripts/check_cited_numbers.py home`.
- Check every page with `scripts/check_content.py s3 s4 s5 gravity` and `scripts/check_cited_numbers.py s3 s4 s5 gravity` (WTO-style paragraph numbers inside link labels are known false positives).
- F-20261118-4 is adding checks for X-ids, "Wave N" and "Gate N" to those checker scripts and making `find_internal_ids.py` read `analysis/<section>/takeaways.md`. Run the checkers again at the end, after its changes land, and fix any new hits in your four sections in plain words through your scripts. Those are in scope.

## Done when
`scripts/find_internal_ids.py` lists no s3, s4, s5 or gravity chart, every changed section's `run_all.py` gives byte-identical output twice, `analysis/s4/verify_outputs.py` and `analysis/s5/check_numbers.py` pass, `scripts/check_content.py` and `scripts/check_cited_numbers.py` pass on s3 s4 s5 gravity, and `scripts/validate_charts.py` passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every chart you touch in the progress file, and list exactly which charts changed and why. If Bash denies a command, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks. Don't redirect output to /tmp (that is outside the project and gets denied), and avoid shell loops over variables (they get denied too). Write scratch files under `reviews/fix/` if you need them. This task is large (four sections, items a to g): work section by section and record each one as done in the progress file before moving on, so a cut-off run can resume.

## Running in parallel with you this round
- F-20261118-4 (case-study-lead) is editing `analysis/s9/`, `content/s9.md`, and the shared checkers `scripts/check_content.py` and `scripts/find_internal_ids.py`. Do not edit those scripts.
- F-20261118-6 (data-puller) is editing `data/MANIFEST.csv`, `data/manifest/F-20261118-6.csv` and `data/clean/t18_case_study_quick_metrics.csv`. Do not touch those.
- F-20261118-2 (section 2) is paused this round, so nobody else is editing `content/home.md`. Still re-read it right before any edit.
- The orchestrator will deploy the app after you finish. Do not touch `app/`.
- Touch only `analysis/s3/`, `analysis/s4/`, `analysis/s5/`, `analysis/gravity/`, their `charts/` files (through the scripts), `content/s3.md`, `s4.md`, `s5.md`, `gravity.md`, `content/home.md` (only a quoted sentence that changed), `reviews/fix/F-20261118-5.md` and `reviews/ai-checks/F-20261118-5.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: the ids removed per section, items (a) to (g) and how each was settled, charts changed and why, page edits (including home.md), the four peer_switcher charts, check results, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-20 01:54 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261118-4 section 9 plain words | session 72879a03-ef5c-4ddc-926d-64d7f92e5db9

```text
You are running queue fix task **F-20261118-4: Section 9: plain words in chart notes (Gate 2 D11)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `charts/SCHEMA.md` first.

This is attempt 2. Keep a progress file at `reviews/fix/F-20261118-4.md`. It already exists: resume from it, don't start over. Attempt 1 was cut off by the usage limit after creating the progress file and reading CLAUDE.md, DECISIONS.md, SCHEMA.md and both checker scripts. No hashes were taken and no other file changed (git confirms), so begin at plan step 1's hashes and step 2.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D11:** No internal ids (G1.x, T1.x) in chart text. Plain words instead. One fix per section, this one is s9.
- **D2:** Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. Keep the footnotes (their meaning, in plain words).
- **D6:** ANSD late-2025 totals use the June 2026 re-posting. Settled.
- **D1, D3, D4, D5:** GTA quote kept, both the "already at capacity" quote and ANSD 2026 tonnes kept side by side, production months are the computed counts (19 annual, 28 monthly), verdict accepted as written (no Dutch disease visible yet, the live risk is fiscal). Nothing to change for these, don't undo them.
- **G1.9** (official texts) is still pending Ramondo. Keep every `pending_clearance` field and "(pending clearance)" note.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 9.1 One policy, shock or episode distinctive to Senegal (s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, `analysis/s9/takeaways.md`)
- 9.2 Argued with our own data, limits stated (13 s9 charts)
- X2 Dutch disease with the CFA peg twist (s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-fiscal-balance, s9-monthly-tonnes, s9-what-to-watch)

## Wave 1 source reports
`reviews/wave1/T1.8.md`, `reviews/wave1/T1.9.md` and `reviews/wave1/T1.10.md` (check which cover the case study, BCEAO, IMF and ANSD sources), plus `reviews/wave1-report.md` and `research/case-study-options.md`. Your own earlier record is `reviews/wave2/T2.9.md` and `reviews/wave3/T3.3.md`.

## Notes from the queue (verbatim)
"Resume from progress file. Attempt 1 (Nov 19 19:27) was cut off by the usage limit after creating reviews/fix/F-20261118-4.md and reading the files (plan step 1 partly done, no hashes, no other file changed). From Gate 2 (DECISIONS.md, Gate 2, D11, approved Nov 18). s9-current-account and s9-debt say 'G1.3' in their notes. Say it in plain words, for example that other pages divide by World Bank GDP but no approved file gives these levels in a currency to do that, so this chart uses the IMF's, World Bank's or BCEAO's own ratio. Gate 2 approved that exception (D2), so keep the footnote's meaning. content/s9.md line 3 is already fixed (T4.1a), leave it. Added after round 1 of Nov 18, two page fixes: (1) the heading '## X2 The verdict so far' shows an internal id in the heading and in the page's contents list, so drop 'X2' (candidate T4.1a-3). (2) content/s9.md says no approved source gives the operators' names, but BCEAO's 2024 balance of payments report names the Sangomar partners on PDF page 25 (candidate T3.4-5). Check the saved raw file, then either give the names with that citation (put them in s9_case_timeline.csv or a chart by code, with the quote checked) or reword the sentence so it is true. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/ (the app-builder is wiring pages). Log candidate AI-CHECKS in reviews/ai-checks/<task id>.md. Keep a progress file at reviews/fix/<task id>.md. Added Nov 18 round 2: (3) candidate T4.2: the s9-current-account note says '(G1.3 footnote)'. (4) candidate T3.5: content/s9.md still calls two Gate 2 items open (decisions D2 and D6). Both were approved Nov 18, so state them as settled in plain words. (5) scripts/check_content.py does not catch X-ids (X1, X2) in headings. Add that check (case-sensitive, headings and body) without weakening any other check, and note it in the progress file. Added Nov 19 from F-20261118-3 (candidate in reviews/ai-checks/F-20261118-3.md): scripts/find_internal_ids.py and scripts/check_content.py also miss 'Wave N' and 'Gate N', and neither reads the analysis/<section>/takeaways.md files, whose data-quality notes feed the Methods page. analysis/s9/takeaways.md has 'Gate 2' six times. When you add the X-id check, also catch 'Wave N' and 'Gate N', have find_internal_ids.py read takeaways files too, then fix the s9 hits in plain words. List any other section's hits in the progress file for its owner."

Notes from the orchestrator on the checker changes:
- The X-id check must not flag ordinary text such as "X1" inside a data value or the rubric ids that `content/*.md` files are allowed to hold in cited chart ids. Read both scripts fully first, and test the new checks on every content file (`s1 s2 s3 s4 s5 s6 s7 s9 gravity home`) before and after, so you can show exactly which new hits appear. Other sections' hits are for their owners (F-20261118-5 owns s3, s4, s5, gravity. F-20261118-7 owns s6. F-20261118-2 owns s2, and it is paused this round), so list them, don't fix them.
- If the new checks would make `check_content.py` fail on a page another task is fixing, that is expected. Record it, don't weaken the check.
- Do the checker changes early (right after the baseline), in one pass per script, and test right away. F-20261118-5 is running alongside you and uses both scripts.

## Done when
`scripts/find_internal_ids.py` lists no s9 chart, the D2 GDP-basis footnotes still say which GDP each ratio uses, `analysis/s9/check_numbers.py` passes, two runs of `analysis/s9/run_all.py` are byte-identical, `scripts/check_content.py s9` and `scripts/check_cited_numbers.py s9` pass, `scripts/validate_charts.py` passes, `content/s9.md` has no 'X2' heading, and its operator-names sentence agrees with BCEAO's 2024 report.

Run all Python with `.venv/bin/python` (system python3 has no pandas). Record before and after hashes of every s9 chart in the progress file, and list exactly which charts changed and why. If Bash denies a command, record which command was denied in the progress file and in your report, finish the edits anyway, and the orchestrator will run the checks. Don't redirect output to /tmp (that is outside the project and gets denied). Write scratch files under `reviews/fix/` if you need them. Update the progress file after every step, so a cut-off run can resume.

## Running in parallel with you this round
- F-20261118-5 (section-analyst) is editing `analysis/s3`, `s4`, `s5`, `gravity`, their charts and `content/s3.md`, `s4.md`, `s5.md`, `gravity.md`, and maybe a quoted line in `content/home.md`. It uses `scripts/find_internal_ids.py` and `scripts/check_content.py` while you change them, so keep both scripts working at every save.
- F-20261118-6 (data-puller) is adding six rows to `data/MANIFEST.csv` and a part file `data/manifest/F-20261118-6.csv`, and fixing a label in `data/clean/t18_case_study_quick_metrics.csv`. If you add a manifest row for `s9_case_timeline.csv`, re-read `data/MANIFEST.csv` right before editing, change only your own row, and keep its line endings.
- The orchestrator will deploy the app after you finish. Do not touch `app/`.
- Touch only `analysis/s9/`, `charts/s9-*.json` (through the scripts), `content/s9.md`, `data/clean/s9_case_timeline.csv` and its manifest row if you add the operator names there, `scripts/check_content.py`, `scripts/find_internal_ids.py`, `reviews/fix/F-20261118-4.md` and `reviews/ai-checks/F-20261118-4.md`.
- Use plain English, short sentences, no em dashes, no semicolons in any reader-facing text.

Finish with a short report: charts changed and why, the new checker rules and every hit they give on each section, the operator-names outcome with its quote and page, page edits, check results, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-20 02:30 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261118-6 GVC manifest and t18 label | session 72879a03-ef5c-4ddc-926d-64d7f92e5db9

```text
You are running queue fix task **F-20261118-6: Data fixes: GVC manifest rows and the t18 tonnes label (Gate 2 D16)** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md`, `SOURCES.md` and the header of `data/MANIFEST.csv` first.

This is attempt 1. Keep a progress file at `reviews/fix/F-20261118-6.md`. If it already exists, resume from it. Update it after every step so a cut-off run can resume.

## Task text (workflow_ref: DECISIONS.md, Gate 2)
- **D16:** Two data fixes. (a) Manifest rows for the six `data/clean/gvc_*` files. (b) "tonnes" not "thousand tonnes" in `data/clean/t18_case_study_quick_metrics.csv`.
- CLAUDE.md rule 1: every number traces to a raw file listed in `data/MANIFEST.csv` with its source URL and download date. These rows close a gap in that chain.
- G1.2 (TiVA main source, Eora with a warning) is settled. Don't change any clean data values.

## Rubric rows (RUBRIC-CHECKLIST.md)
No rubric row of its own. It supports 5.1 to 5.4 (value chains, s5-* charts) and 9.1 to 9.2 (case study), and the Methods page data dictionary (T4.3 builds it from `data/MANIFEST.csv`, so the gvc_* files are missing there today).

## Wave 1 source reports
`reviews/wave1/T1.3.md` (TiVA, Eora, GVC raw files and cleaners), `reviews/wave1/T1.8.md` (case study quick metrics), `reviews/wave2/D-ANSD.md` (how D-ANSD wrote a manifest part file and kept line endings), `reviews/wave2/T2.6.md`. Candidates: S4-2 in `reviews/ai-checks/S4.md`, D-ANSD-1 in `reviews/ai-checks/D-ANSD.md`, T2.9-3 in `reviews/ai-checks/T2.9.md`. `reviews/gate2-review.md` has the D16 item.

## Notes from the queue (verbatim)
"From Gate 2 (DECISIONS.md, Gate 2, D16, approved Nov 18). (a) Candidate S4-2 in reviews/ai-checks/S4.md: the gvc_* clean files have no manifest rows. Their raw files are listed. Add one row per clean file (file, source, url, retrieved, rows, notes) pointing at the raw rows and the cleaner, and the same rows in a part file data/manifest/F-20261118-6.csv, as D-ANSD did. Count rows from the files. (b) Candidates D-ANSD-1 and T2.9-3: t18_case_study_quick_metrics.csv says 'thousand tonnes' for values in tonnes. Check against the raw file first, fix the label, and check that no chart or script reads that label (none is known to). No downloads are needed. Keep a progress file at reviews/fix/F-20261118-6.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-6.md."

Notes from the orchestrator:
- Find the cleaner script that writes each gvc_* file (search `scripts/` and `analysis/` for the file names) and name it in the notes column. Use the raw file's existing manifest row for source, url and retrieved, and say which raw row(s) each clean file came from.
- Count rows with code (data rows, header excluded, matching how other manifest rows count). Record the counts in the progress file.
- Check the manifest's line endings (CRLF or LF) before editing and keep them. Show with a diff that only the six new rows (plus, for (b), nothing else) changed in `data/MANIFEST.csv`.
- For (b), check the value against the raw file it came from (the manifest row for t18 names it). If t18 has its own manifest row whose notes repeat "thousand tonnes", fix that wording too and say so. Grep `analysis/`, `scripts/`, `charts/`, `content/` and `app/src` for any reader of that label and report what you find (read only, don't edit app/).
- Run `.venv/bin/python scripts/validate_charts.py` at the end (and `python3` if `.venv` fails).

## Done when
Each of the six `data/clean/gvc_*` files has its own row in `data/MANIFEST.csv` naming the raw rows and the cleaner script it came from, `data/clean/t18_case_study_quick_metrics.csv` labels crude exports in tonnes, no other manifest row changes, the manifest keeps its line endings, the validator passes.

Run all Python with `.venv/bin/python` (system python3 has no pandas). No downloads, no sign-ins. If Bash denies a command, record which command in the progress file and your report, finish the edits anyway, and the orchestrator will run the checks. Don't redirect output to /tmp (outside the project, gets denied) and avoid shell loops over variables (also denied). Write scratch files under `reviews/fix/` if you need them.

## Running in parallel with you this round
- F-20261118-4 (case-study-lead) may add or change one manifest row for `data/clean/s9_case_timeline.csv`. Re-read `data/MANIFEST.csv` right before you edit it, append your rows in one edit, and don't touch any other row.
- F-20261118-5 (section-analyst) is editing `analysis/s3`, `s4`, `s5`, `gravity`, their charts and some `content/` pages. Don't touch those.
- Touch only `data/MANIFEST.csv` (your six new rows, and the t18 row's notes only if they repeat the wrong unit), `data/manifest/F-20261118-6.csv`, `data/clean/t18_case_study_quick_metrics.csv` (the label only), `reviews/fix/F-20261118-6.md` and `reviews/ai-checks/F-20261118-6.md`. Do not touch `app/`.

Finish with a short report: the six rows added (file, rows, raw source, cleaner), the line-ending check, the t18 fix with the raw-file evidence, any readers of the label, validator result, any denied commands, and any candidates logged. Set Status: done in the progress file.
```

### 2026-11-20 22:15 | Cayden Khullar | human prompt | session d1f46973-5f24-4612-aa4b-cb1a178a51c0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-20 22:28 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261118-6 data fixes | session d1f46973-5f24-4612-aa4b-cb1a178a51c0

```text
You are running queue task F-20261118-6 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first and follow them.

## Task
F-20261118-6: Data fixes: GVC manifest rows and the t18 tonnes label (Gate 2 D16). Workflow ref: DECISIONS.md, Gate 2.

Done when: Each of the six data/clean/gvc_* files has its own row in data/MANIFEST.csv naming the raw rows and the cleaner script it came from, data/clean/t18_case_study_quick_metrics.csv labels crude exports in tonnes, no other manifest row changes, the manifest keeps its line endings, validator passes.

## Task notes (from the queue)
Resume from progress file. Attempt 1 (Nov 20 00:28 round) was cut off by the usage limit after writing the plan in reviews/fix/F-20261118-6.md (no step done, no other file changed). From Gate 2 (DECISIONS.md, Gate 2, D16, approved Nov 18). (a) Candidate S4-2 in reviews/ai-checks/S4.md: the gvc_* clean files have no manifest rows. Their raw files are listed. Add one row per clean file (file, source, url, retrieved, rows, notes) pointing at the raw rows and the cleaner, and the same rows in a part file data/manifest/F-20261118-6.csv, as D-ANSD did. Count rows from the files. (b) Candidates D-ANSD-1 and T2.9-3: t18_case_study_quick_metrics.csv says 'thousand tonnes' for values in tonnes. Check against the raw file first, fix the label, and check that no chart or script reads that label (none is known to). No downloads are needed. Keep a progress file at reviews/fix/F-20261118-6.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-6.md.

## Decisions that apply (DECISIONS.md)
- D16: Two data fixes: manifest rows for the six data/clean/gvc_* files, and "tonnes" not "thousand tonnes" in t18_case_study_quick_metrics.csv.
- G1.2: OECD TiVA 2025 is the main value-chain source for SEN and CIV, UNCTAD-Eora for GHA, MLI and the 1990s (so name the right source per gvc_* file).
- Rule 1 of CLAUDE.md: every clean file traces to a raw file listed in data/MANIFEST.csv with its source URL and download date.

## Rubric rows this supports
- 5.1 to 5.4 (value chains, charts s5-*) and 9.1 to 9.2 (case study, charts s9-*) in RUBRIC-CHECKLIST.md. Your fix is data provenance only, so no chart values should change.

## Wave 1 source reports
reviews/wave1/T1.3.md (GVC pull: TiVA and Eora raw files and cleaners) and reviews/wave1/T1.8.md (case study scoping, where t18 came from). Also see reviews/ai-checks/S4.md (candidate S4-2), reviews/ai-checks/D-ANSD.md (D-ANSD-1) and reviews/ai-checks/T2.9.md (T2.9-3).

## How to work
- Keep a progress file at reviews/fix/F-20261118-6.md. It already exists with your plan: resume from it, don't start over. Tick steps and log as you go, so a cut-off run can resume.
- Run Python with .venv/bin/python. Keep shell commands simple: one plain command per call, no `$VAR` expansions, no `for` loops, no `echo` chains, no `cd ... &&` (use absolute paths). Commands this run can't check get denied automatically, since nobody can approve prompts. If a command is denied, note it in the progress file and find a simpler way (the Read, Grep and Edit tools always work).
- Another agent (F-20261118-7, section 6) runs at the same time and writes only in analysis/s6, charts/s6-*, content/s6.md and its own review files. Don't touch those. Re-read data/MANIFEST.csv right before you edit it.
- Do not touch app/. Do not download anything. Never sign in anywhere.
- Finish by running .venv/bin/python scripts/validate_charts.py, set Status: done in the progress file, and reply with a short report: what changed (files and rows), row counts, the line-ending check, the t18 check against the raw file, who reads the label, and your AI-CHECK candidates.
```

### 2026-11-20 22:34 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-7 section 6 plain words | session d1f46973-5f24-4612-aa4b-cb1a178a51c0

```text
You are running queue task F-20261118-7 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first and follow them, plus the "Rules for every analyst" in WORKFLOW.md section 3 (Wave 2).

## Task
F-20261118-7: Section 6: plain words in the rank exclusions table (Gate 2 D11). Workflow ref: DECISIONS.md, Gate 2.

Done when: No s6 chart text mentions 'Gate 2' or any other internal step, two runs of analysis/s6/run_all.py byte-identical, analysis/s6/check_numbers.py passes, check_content.py s6 and check_cited_numbers.py s6 pass, validator passes.

## Task notes (from the queue)
From T3.4 (Nov 18): the UK row of s6-rank-exclusions ends 'Kept in the ranks, listed for Gate 2'. Gate 2 approved the rank rule with the UK kept in (D7), so say why in plain words instead, using the reason the table already gives (UNCTAD calls it both a large market and an investment hub). Search every s6 chart for other process words (Gate, T2.x, G1.x, orchestrator, agent). Edit analysis/s6, never the chart JSON by hand. If content/s6.md quotes a changed sentence, update it. Do not touch app/. Keep a progress file at reviews/fix/F-20261118-7.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-7.md. Added Nov 19 from F-20261118-3: analysis/s6/takeaways.md says 'Gate 1' once. Say it in plain words too.

## Decisions that apply (DECISIONS.md)
- D11: No internal ids (G1.x, T1.x, and process words like Gate N, Wave N) in chart text. Plain words instead.
- D7: FDI rank rule approved: leave out economies under 1 million people and UNCTAD's 24 financial centres (UK kept), with all-economy ranks alongside. The section 6 page states the rule.
- D8: FDI motive grouping approved (our grouping of BCEAO's sector names). The section 6 page states the grouping.
- G1.3: every "% of GDP" uses World Bank WDI GDP. G1.4: 2025 FDI shown, labeled preliminary. Keep both as they are.
- Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes.

## Rubric rows (RUBRIC-CHECKLIST.md, section 6)
- 6.1 FDI inflows % GDP, 15-20 year series. 6.2 FDI stock by source country. 6.3 FDI stock by sector (partly answered, flows stand in). 6.4 Greenfield vs M&A. 6.5 What the sector pattern says foreign firms want. 6.6 Does Senegal invest abroad, where, which sectors (partly). 6.7 Outward FDI relative to GDP. These answers must stay intact. Your change is wording only.

## Wave 1 source report
reviews/wave1/T1.4.md (FDI pull). Section 6 build record: queue notes for T2.7 and reviews/ai-checks/T2.7.md.

## How to work
- Keep a progress file at reviews/fix/F-20261118-7.md. If it already exists, resume from it. Record before-hashes of all s6 charts first, tick steps and log as you go so a cut-off run can resume.
- Run Python with .venv/bin/python (e.g. `.venv/bin/python analysis/s6/run_all.py`, `.venv/bin/python scripts/check_content.py s6`, `.venv/bin/python scripts/check_cited_numbers.py s6`, `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/validate_charts.py`). Keep shell commands simple: one plain command per call, no `$VAR` expansions, no `for` loops, no `echo` chains, no `cd ... &&` (use absolute paths or run from the repo root). Commands this run can't check get denied automatically, since nobody can approve prompts. If a command is denied, note it in the progress file and find a simpler way (the Read, Grep and Edit tools always work). For the byte-identical check, hash with a single `shasum -a 256 charts/s6-*.json` call after each run.
- Another agent (F-20261118-6, data fixes) runs at the same time and writes data/MANIFEST.csv, data/manifest/, data/clean/t18_case_study_quick_metrics.csv and its own review files. Don't touch those.
- Do not touch app/. Do not edit chart JSON by hand.
- Finish with all the done_when checks, set Status: done in the progress file, and reply with a short report: which charts changed (and why), the before and after wording, check results, whether content/s6.md changed, and your AI-CHECK candidates.
```

### 2026-11-24 21:30 | Cayden Khullar | human prompt | session 9ce78b95-1519-496f-aabd-753b2c3e89f0

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-24 21:32 | Claude (directed by Cayden Khullar) -> subagent `class-linker` (opus) | T6.0 class links refresh | session 9ce78b95-1519-496f-aabd-753b2c3e89f0

```text
You are running queue task T6.0 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Today is Tue Nov 24 2026.

TASK (WORKFLOW.md, Phase 6): "T6.0 | Class links refresh after the institutions and trade policy lectures | Late Nov | class-linker (Opus)".
done_when: config/class_links.json refreshed from the newest notes.

What to do:
1. Read CLAUDE.md, DECISIONS.md (all of it, especially G1.11 "Class dates accepted as inferred: gravity Oct 27, intertemporal Oct 8, Tohoku Oct 20, Fort Oct 22. Cayden can correct any of these later. Re-run class links after the institutions and trade policy lectures"), your Wave 1 report reviews/wave1/T1.9.md, and the current config/class_links.json.
2. Read Cayden's class material READ-ONLY (never write there): ~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/ (notes/, study/, materials/). Find every lecture and reading newer than what class_links.json already covers, especially the institutions lecture(s) and the trade policy lecture(s) (tariffs, quotas, trade agreements, political economy), and anything else added since Nov 8.
3. Update config/class_links.json so each app section (s1 to s7, gravity, s9, home if present) points to the best lecture(s) and reading(s), with dates checked against the notes. Keep the existing structure and keys exactly, since the app (app/) reads this file for the "From class" boxes on every page. Keep each section's text short, plain English, no em dashes or semicolons, and never claim something the analysis does not do (example from before: the gravity entry must not say we test French-speaking partners, since there is no language dummy until the CEPII dataset is cleared, G1.8). Do not show internal ids (G1.x, T1.x, Wave N, Gate N) in reader-facing text (Gate 2 decision D11).
4. If any inferred date in G1.11 turns out wrong in the newer notes, fix it in class_links.json and list it in your progress file for Cayden. Do not edit DECISIONS.md.
5. Check the JSON parses (python via .venv/bin/python) and that `npm --prefix app run build` still passes if you can run it. Do not edit anything under app/. If you think the app needs a change for a new key, write it in the progress file instead.

Rubric row this serves (RUBRIC-CHECKLIST.md): X3 | "From class" callout in every section | todo | config/class_links.json has the Wave 1 links. T4.1 puts them on the pages and T6.0 refreshes them after Nov 24.

Notes from the queue: attempt 1, no earlier work. Two other agents are working at the same time (one in analysis/s2 and content/s2.md, one in analysis/s9, content/s9.md and scripts/). Write only config/class_links.json, your progress file, and your AI-check file.

Keep a progress file at reviews/wave6/T6.0.md. If it already exists, resume from it. Record before/after for every section entry you change and the note file each link came from.
Log any AI mistakes you find (yours or an earlier class-linker's, e.g. a wrong lecture date or a link to a lecture that does not cover the topic) as candidate AI-CHECKS in reviews/ai-checks/T6.0.md, each with what was wrong, how it was found, and the fix.
Never sign in anywhere. When done, reply with a short summary: entries changed, dates corrected, checks run and their results.
```

### 2026-11-24 21:32 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-2 section 2 fixes | session 9ce78b95-1519-496f-aabd-753b2c3e89f0

```text
You are running queue fix task F-20261118-2 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Today is Tue Nov 24 2026.

TASK: "Section 2: top-quarter rule, tied WGI ranks, plain words (Gate 2 D10, D17a, D11)". workflow_ref: DECISIONS.md, Gate 2.

done_when: The top-quarter count is recomputed by code in analysis/s2 with rank / N <= 0.25 and the rule is stated in the chart or takeaway that holds it, content/s2.md section 2.7 uses the rank / N swap wording from reviews/wave3/T3.1.md with the new count, analysis/s2/governance.py names every tied best or worst WGI dimension, find_internal_ids.py lists no s2 chart, two runs of analysis/s2/run_all.py byte-identical, check_content.py s2 and check_cited_numbers.py s2 pass, validator passes.

RESUME: This is a retry (Cayden reset attempts). Earlier attempts were cut off by the Mac sleeping and the usage limit, never on the work. Attempt 2 finished plan steps 1 and 2 (read the files, took before-hashes in reviews/fix/F-20261118-2.md). No other file changed. Keep a progress file at reviews/fix/F-20261118-2.md. It already exists, so resume from it, do not start over. Update it after each step so a cut-off can resume.

Rules for every analyst (WORKFLOW.md section 3):
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data (reviews/wave1/T1.1.md, macro and governance data).
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass (python3 scripts/validate_charts.py, or .venv/bin/python scripts/validate_charts.py).

Your rubric rows (RUBRIC-CHECKLIST.md):
- 2.3 B-READY / Doing Business rank and score vs region: s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks
- 2.4 WGI six dimensions, radar or table: s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks
- 2.5 CPI rank and trend: s2-cpi-trend, s2-cpi-ranks, s2-index-ranks
- 2.6 LPI: s2-lpi-trend, s2-lpi-ranks, s2-lpi-components (latest LPI is 2018)
- 2.7 Global AND regional rank on each index, plus what it implies for trade and investment: s2-index-ranks plus each index chart, analysis/s2/takeaways.md. Gate 2: which "top quarter" counting rule to use
- 2.2 Population below $2.15/day, Gini: s2-poverty-215 and s2-poverty-300 (pending G1.6, both lines shown), s2-gini
- G2 Rankings with "of N" and direction.

DECISIONS.md items that apply (Gate 2, approved by Cayden Nov 18):
- D10: "Top quarter" means rank / N of 0.25 or less, stated on the page. Section 2 recomputes the count and the page uses the swap wording (this task).
- D17 (a): Name every tied WGI dimension in section 2 (this task).
- D11: No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- G1.6: Poverty shows both lines, $3.00 main and $2.15 (her guideline), never in one chart, pending Ramondo. Keep the structured pending_clearance fields.
- G1.7: B-READY main, Doing Business 2020 (123 of 190) as old context.

Task notes from the queue:
D10: 'top quarter' now means rank / N of 0.25 or less (the round 2 orchestrator recount was 7 of 12, confirm it by code). Put the count and the rule in s2-index-ranks or its takeaway so the page can cite it, then apply the ready swap wording in reviews/wave3/T3.1.md to content/s2.md (you may edit content/s2.md for this). D17a: governance.py line 62 keeps the first of two tied items, so Government Effectiveness shows as the best SSA rank when Control of Corruption ties at 6 of 48 (candidate T3.1-2). Name every tied dimension, and check every other 'best' and 'worst' pick in analysis/s2 for the same bug. D11: replace 'G1.6' in the notes of s2-poverty-215 and s2-poverty-300 with plain words. Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id. Do not touch app/. Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-2.md. Added Nov 18: content/home.md copies the s2 index table (scores and both ranks for the six WGI dimensions, CPI, B-READY pillars, LPI). If any s2 rank or tied pick changes, update that table in content/home.md to match and rerun check_content.py home and check_cited_numbers.py home.
Also (from F-20261118-3): scripts/find_internal_ids.py and check_content.py may miss 'Wave N' and 'Gate N' and do not read takeaways files. Another agent (F-20261118-4) is adding those checks to the scripts right now, so do NOT edit scripts/. Do make sure analysis/s2/takeaways.md and every s2 chart text has no 'Gate N', 'Wave N', G1.x or T1.x in reader-facing text.

Checks to run at the end: .venv/bin/python analysis/s2/run_all.py twice with hashes compared, .venv/bin/python scripts/find_internal_ids.py, .venv/bin/python scripts/check_content.py s2 home, .venv/bin/python scripts/check_cited_numbers.py s2 home, .venv/bin/python scripts/validate_charts.py. Use .venv/bin/python (system python3 has no pandas). Some commands may be denied because nobody can approve prompts: if one is, try a simpler form (short relative paths, one command per call, no shell expansions), and record any check you could not run in the progress file.

Other agents running now: a class-linker writing config/class_links.json, and a case-study-lead working in analysis/s9, content/s9.md and scripts/. Write only in analysis/s2/, charts/s2-*, content/s2.md, content/home.md (index table only, if needed), reviews/fix/F-20261118-2.md and reviews/ai-checks/F-20261118-2.md.

When done, reply with a short summary: the top-quarter count and rule, tied dimensions now named, charts changed, every check and its result.
```

### 2026-11-24 21:32 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (opus) | F-20261118-4 section 9 fixes | session 9ce78b95-1519-496f-aabd-753b2c3e89f0

```text
You are running queue fix task F-20261118-4 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Today is Tue Nov 24 2026.

TASK: "Section 9: plain words in chart notes (Gate 2 D11)". workflow_ref: DECISIONS.md, Gate 2.

done_when: find_internal_ids.py lists no s9 chart, the D2 GDP-basis footnotes still say which GDP each ratio uses, analysis/s9/check_numbers.py passes, two runs of analysis/s9/run_all.py byte-identical, check_content.py s9 and check_cited_numbers.py s9 pass, validator passes, content/s9.md has no 'X2' heading, and its operator-names sentence agrees with BCEAO's 2024 report.

RESUME: This is a retry (Cayden reset attempts and moved this task to Opus). Both earlier attempts were cut off by the usage limit, never on the work. Attempt 2 got through step 1 of its plan (before-hashes of all 14 s9 charts in reviews/fix/F-20261118-4.md). Its step 2 baseline command was denied (no approval surface). No file outside reviews/fix/ changed. Keep a progress file at reviews/fix/F-20261118-4.md. It already exists, so resume from it, do not start over. Update it after each step.

Read first: CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, analysis/s9/takeaways.md, content/s9.md, your Wave 1 report reviews/wave1/T1.8.md (case study scoping) and research/case-study-options.md as needed.

Your rubric rows (RUBRIC-CHECKLIST.md):
- 9.1 One policy, shock or episode distinctive to Senegal: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, analysis/s9/takeaways.md
- 9.2 Argued with our own data, limits stated: 13 s9 charts, 10 limits stated in analysis/s9/takeaways.md
- X2 Dutch disease with the CFA peg twist: s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-fiscal-balance, s9-monthly-tonnes, s9-what-to-watch

DECISIONS.md items that apply:
- D11: No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- D2: Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. Keep the footnotes (their meaning, not the id).
- D6: ANSD late-2025 totals use the June 2026 re-posting (settled).
- D1, D3, D4, D5: GTA named from IMF CR 19/28 p.8 para 8, keep both the "already at capacity" quote and ANSD 2026 tonnes, production months are 19 annual and 28 monthly, verdict "no Dutch disease visible yet, the live risk is fiscal" stays.
- G1.1: case study framing and limits.

Task notes from the queue:
s9-current-account and s9-debt say 'G1.3' in their notes. Say it in plain words, for example that other pages divide by World Bank GDP but no approved file gives these levels in a currency to do that, so this chart uses the IMF's, World Bank's or BCEAO's own ratio. Gate 2 approved that exception (D2), so keep the footnote's meaning. content/s9.md line 3 is already fixed, leave it. Page fixes: (1) the heading '## X2 The verdict so far' shows an internal id in the heading and in the page's contents list, so drop 'X2' (candidate T4.1a-3). (2) content/s9.md says no approved source gives the operators' names, but BCEAO's 2024 balance of payments report names the Sangomar partners on PDF page 25 (candidate T3.4-5). Check the saved raw file in data/raw/, then either give the names with that citation (put them in s9_case_timeline.csv or a chart by code, with the quote checked) or reword the sentence so it is true. (3) candidate T4.2: the s9-current-account note says '(G1.3 footnote)'. Also '(G1.3 footnote, listed for Gate 2)' in analysis/s9/takeaways.md and write_text.py (left by F-20261118-7). (4) candidate T3.5: content/s9.md still calls two Gate 2 items open (decisions D2 and D6). Both were approved Nov 18, so state them as settled in plain words. (5) scripts/check_content.py does not catch X-ids (X1, X2) in headings. Add that check (case-sensitive, headings and body) without weakening any other check, and note it in the progress file. From F-20261118-3: scripts/find_internal_ids.py and scripts/check_content.py also miss 'Wave N' and 'Gate N', and neither reads the analysis/<section>/takeaways.md files, whose data-quality notes feed the Methods page. analysis/s9/takeaways.md has 'Gate 2' six times. When you add the X-id check, also catch 'Wave N' and 'Gate N', have find_internal_ids.py read takeaways files too, then fix the s9 hits in plain words. List any other section's hits in the progress file for its owner (do not fix other sections).
Edit the section's analysis scripts, never the chart JSON by hand, then re-run analysis/s9/run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes. Do not touch app/. Never type a number: every number traces to data/clean via code.

Checks to run at the end: .venv/bin/python analysis/s9/run_all.py twice with hashes compared, .venv/bin/python analysis/s9/check_numbers.py, .venv/bin/python scripts/find_internal_ids.py, .venv/bin/python scripts/check_content.py s9, .venv/bin/python scripts/check_cited_numbers.py s9, .venv/bin/python scripts/validate_charts.py. Use .venv/bin/python (system python3 has no pandas). Some commands may be denied because nobody can approve prompts: if one is, try a simpler form (short relative paths, one command per call, no shell expansions or heredocs, write a small script file under scripts/F-20261118-4/ and run it), and record any check you could not run in the progress file.

Other agents running now: a class-linker writing config/class_links.json, and a section-analyst working in analysis/s2, charts/s2-*, content/s2.md and content/home.md. Write only in analysis/s9/, charts/s9-*, content/s9.md, data/clean/s9_case_timeline.csv (and its manifest row if its row count changes), scripts/check_content.py, scripts/find_internal_ids.py, scripts/F-20261118-4/, reviews/fix/F-20261118-4.md and reviews/ai-checks/F-20261118-4.md.

Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-4.md. When done, reply with a short summary: charts changed, the operator-names outcome, the new checks added to the scripts and what they now flag in other sections, every check and its result.
```

### 2026-11-24 22:27 | Cayden Khullar | human prompt | session 488e8edb-85d4-40f3-8ee3-68e8fda31a3a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-24 22:28 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261118-5 s3 s4 s5 gravity fix | session 488e8edb-85d4-40f3-8ee3-68e8fda31a3a

```text
You are the section-analyst for task F-20261118-5 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). This is attempt 1 of a retry. Earlier attempts were cut off by the usage limit while reading files, not by a failure in the work.

**Keep a progress file at `reviews/fix/F-20261118-5.md`. It already exists (it holds your plan from Nov 19, step 1 in progress, no hashes yet, no other file changed). Resume from it, do not start over. Update it after every step so a cut-off run can resume.**

## Task
Title: Sections 3, 4, 5 and gravity: plain words in chart notes (Gate 2 D11)
Workflow ref: DECISIONS.md, Gate 2.

Done when: find_internal_ids.py lists no s3, s4, s5 or gravity chart and no line of analysis/s3, s4, s5 or gravity takeaways.md, every changed section's run_all.py gives byte-identical output twice, analysis/s4/verify_outputs.py and analysis/s5/check_numbers.py pass, check_content.py and check_cited_numbers.py pass on s3 s4 s5 gravity, validator passes.

## Task notes (from queue/queue.json, copied in full)
- ADDED NOV 24 after F-20261118-4: scripts/find_internal_ids.py now also reads takeaways files and catches X-ids, 'Wave N' and 'Gate N'. Besides the 25 charts it flags takeaways lines in gravity (10, including the X1 heading on lines 3 and 15), s3 (3), s4 (1) and s5 (8). Fix those by code too (done_when widened). The list is in reviews/fix/F-20261118-4.md. Do not edit scripts/check_content.py or find_internal_ids.py.
- From Gate 2 (DECISIONS.md, Gate 2, D11, approved Nov 18). 25 charts show ids: gravity 6 (G1.8), s3 3 (G1.3), s4 8 (T1.1, T1.2), s5 8 (G1.2, G1.5, T1.3, including the takeaway lines of s5-export-coverage, s5-forwardness-country and s5-sources-disagree). Run `.venv/bin/python scripts/find_internal_ids.py` for the list. Where a gravity note gives the partners without coordinates, it is 14 partners and 0.15% of trade (D14), not 17.
- If a page in content/ quotes a sentence you change, update the page to match.
- Edit the section's analysis scripts, never the chart JSON by hand, then re-run the section's run_all.py twice and confirm byte-identical output. Keep every structured "pending_clearance" field. Only reader-facing text (note, takeaway, titles, table cells) changes: say 'pending the professor's approval of <source>' or name the source and rule in plain words instead of an id.
- Do not touch app/.
- Log candidate AI-CHECKS in reviews/ai-checks/F-20261118-5.md.
- Added Nov 18 round 2 from T3.5 and T4.2:
  (a) s4-rca-heatmap stores 2024 as its main view but its takeaway, row order and content/s4.md describe 2023 (fuels 1.3 in 2023 vs 2.36 in 2024, gold 4.3 vs 3.08). Make the stored main view 2023, or rewrite the text for 2024, by code. The app's slider already opens on 2023. Its note also says 'T1.2'.
  (b) s3-fuel-export-share writes 'style': 'dashed' but the schema field is 'dash': 'dash'. Fix in analysis/s3.
  (c) s5-foreign-content-share, s5-forwardness-country, s5-participation-sen-civ and s5-ssa-participation set peer_switcher but have no real choice (one peer, or all 8 TiVA economies must stay). Set it false.
  (d) '(G1.2)' in the s5-export-coverage takeaway and the s5-ssa-participation note.
  (e) analysis/s4/takeaways.md calls chemicals 'almost all phosphoric acid', but by the 2024 shares it is about 70% (6.7 of 9.4 points), candidate T3.5. Reword by code and fix any page that quotes it.
  (f) content/gravity.md has an 'X1' heading. Drop the id.
- Added Nov 19 from T4.1: (g) chemicals forwardness is 0.0 in s5-wb-sectors-table and s5-forwardness-sectors but labeled 'downstream', while content/s5.md calls it 'in the middle' and also counts it among the downstream sectors. Make the label rule and the page agree, by code. If you rename the 'The sources disagree' heading in content/s5.md, the boxes entry in app/src/lib/pages.ts must change too, so tell the orchestrator instead of editing app/.
- content/home.md copies headlines from these pages (one headline cites s3-export-structure, one gravity-distance-scatter, one s5-participation-sen-civ). Edit it only if a sentence it quotes changes, and re-read it just before editing. If you touch it, run check_content.py home and check_cited_numbers.py home.
- Another agent (F-20261124-1) is editing analysis/s7/ and possibly content/s7.md at the same time. Do not touch those.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold after your edits)
3.1 Openness (X+M)/GDP over time vs regional peers. 3.2 Trade balance, goods and services charted separately. 3.3 Export and import structure by product. 3.4 Major trading partners. 3.5 Geographic concentration. 3.6 20-year evolution toward/away from manufacturing, services, commodities. 3.7 / X1 Does trade follow gravity? (our regression, OLS + PPML, plain-English results, pending G1.8). 4.1 RCA by sector vs 2-3 peers. 4.2 Has comparative advantage shifted? 4.3 Labor-abundant, capital-abundant or resource-rich? 4.4 Does RCA match Heckscher-Ohlin? 4.5 optional, no data. 5.1 Value-added vs gross exports. 5.2 GVC participation. 5.3 Upstream or downstream? 5.4 Most GVC-integrated sectors.

## DECISIONS.md items that apply (read the file for full text)
- D11: no internal ids (G1.x, T1.x) in chart text. Plain words instead.
- D14: G1.8 corrected to 14 partners (0.15% of trade).
- D12: gravity headline is OLS, PPML as robustness. D13: keep wigs (HS 67) in the s4 top five. D15: keep Mali as a peer with the caveat. Keep these as they are.
- G1.2 (TiVA main source, Eora with warning), G1.3 (WDI GDP for every % of GDP), G1.5 (WDI for totals, BACI for mix, Senegal from 2003), G1.8 (CEPII distances pending, capital-coordinates fallback). When you put these in plain words, say the rule, for example "the World Bank's GDP is used for every share of GDP" or "pending the professor's approval of the CEPII distance dataset". Keep every structured pending_clearance field.

## Wave 1 source reports
reviews/wave1/T1.1.md (WDI/macro), T1.2.md (BACI trade, capital coordinates), T1.3.md (TiVA/Eora GVC), T1.9.md. Read them only where needed to name a source in plain words.

## How to run
- Python: `.venv/bin/python` (system python3 has no pandas). Validator: `.venv/bin/python scripts/validate_charts.py`.
- Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s3 s4 s5 gravity`, `.venv/bin/python scripts/check_cited_numbers.py s3 s4 s5 gravity` (WTO paragraph numbers inside link labels are known false positives), `analysis/s4/verify_outputs.py`, `analysis/s5/check_numbers.py`.
- Nobody can approve permission prompts during this run, so prefer plain commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs or complex shell, which may be denied. If a command is denied, find a simpler form and note it in the progress file.
- Site text: plain English, short sentences, no em dashes or semicolons.
- Rule 4 of CLAUDE.md: any AI mistake you find (yours or an earlier agent's) goes in reviews/ai-checks/F-20261118-5.md as a candidate.

## Files you may write
analysis/s3/, analysis/s4/, analysis/s5/, analysis/gravity/ (scripts and takeaways.md), charts/s3-*, s4-*, s5-*, gravity-* (through scripts only), content/s3.md, s4.md, s5.md, gravity.md, home.md (only a quoted sentence that changed), reviews/fix/F-20261118-5.md, reviews/ai-checks/F-20261118-5.md. Nothing else.

## Final report
End with: which charts changed and why, check results (with counts), which content pages changed, anything left over, and your AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-24 22:28 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261124-1 s7 takeaways fix | session 488e8edb-85d4-40f3-8ee3-68e8fda31a3a

```text
You are the section-analyst for task F-20261124-1 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1.

**Keep a progress file at `reviews/fix/F-20261124-1.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Section 7 takeaways: plain words (Gate 2 D11)
Workflow ref: DECISIONS.md, Gate 2.

Done when: scripts/find_internal_ids.py lists no line of analysis/s7/takeaways.md and no s7 chart, every structured pending_clearance field and every '(pending clearance)' marker kept, G19_STATUS untouched, analysis/s7/check_numbers.py passes, two runs of analysis/s7/run_all.py byte-identical, check_content.py s7 and check_cited_numbers.py s7 pass, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 24 by the orchestrator after F-20261118-4 widened scripts/find_internal_ids.py to read takeaways files. It now flags analysis/s7/takeaways.md line 3 (G1.9), line 36 (T1.5), line 41 (G1.9) and line 43 (G1.9). These lines feed the Methods page. Say them in plain words by editing analysis/s7/write_text.py (or whichever script writes them), never the takeaways file by hand: for G1.9, say 'pending the professor's approval of official texts (ECOWAS, African Union, AfCFTA Secretariat, USTR, Federal Register, FAOLEX) as sources' or similar, and for T1.5 name what it was (our own policy data pull and its derivation). analysis/s7/common.py already stops the build on ids in chart text (F-20261118-3), so extend that guard to the takeaways lines. Keep G19_STATUS in analysis/s7/common.py as it is (Ramondo has not answered G1.9). Do not edit scripts/ or app/. content/s7.md changes only if it quotes a changed sentence. Keep a progress file at reviews/fix/F-20261124-1.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261124-1.md.

Precedent: F-20261118-3 did the same for the s7 chart text. Read reviews/fix/F-20261118-3.md first.

Another agent (F-20261118-5) is editing analysis/s3, s4, s5, gravity and content/s3.md, s4.md, s5.md, gravity.md, home.md at the same time. Do not touch those.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
7.1 WTO membership, average MFN applied tariff, peak tariffs. 7.2 PTAs: partner, year in force, scope (pending G1.9). 7.3 Regional bloc and stage of integration (pending G1.9). 7.4 Non-tariff measures (TRAINS). 7.5 BITs in force. 7.6 SEZs and their role in FDI (pending G1.9). 7.7 Recent restrictions or controversies (pending G1.9).

## DECISIONS.md items that apply
- D11: no internal ids (G1.x, T1.x) in text. Plain words instead.
- G1.9: official texts (ECOWAS, African Union and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts from them keep pending_clearance and the '(pending clearance)' marker.
- D17c and D17d: Guinea-Bissau's suspension stays off. "of these 15" stays in the AfCFTA sentence.
- "Also settled in Wave 1": investment treaties saved from the UNCTAD IIA Navigator on Nov 8, in data/clean/policy_bits.csv.

## Wave 1 source report
reviews/wave1/T1.5.md (policy data pull: tariffs, agreements, BITs, blocs). Use it to name T1.5 in plain words.

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s7`, `.venv/bin/python scripts/check_cited_numbers.py s7` (3 WTO paragraph numbers inside link labels are known false positives), `.venv/bin/python analysis/s7/check_numbers.py`.
- Nobody can approve permission prompts during this run, so prefer plain commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs or complex shell, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261124-1.md as a candidate.

## Files you may write
analysis/s7/ (scripts and takeaways.md, via scripts), charts/s7-* (through scripts only), content/s7.md (only a quoted sentence that changed), reviews/fix/F-20261124-1.md, reviews/ai-checks/F-20261124-1.md. Nothing else.

## Final report
End with: what changed (before and after hashes of the s7 charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-24 22:59 | Cayden Khullar | human prompt | session 7c4526e2-cf8e-4eec-98e1-eeaaa570926f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-24 23:01 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier | session 7c4526e2-cf8e-4eec-98e1-eeaaa570926f

```text
Task T5.1 (Number verifier), EC391 Senegal Country App.

Task: Re-derive every number and check headline numbers against the original sites. Write `reviews/verify-report.md`.

Done when: `reviews/verify-report.md` is written. The report must clearly state the count of number mismatches (zero or a list), with each mismatch giving the page, the number shown, the number you re-derived, and the file or source you used.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, analysis code in `analysis/`, clean data in `data/clean/`, raw data in `data/raw/`, and the file list with source URLs in `data/MANIFEST.csv`. Rules are in `CLAUDE.md`. Allowed sources are in `SOURCES.md`.
- Deploys are manual, so the live site can lag the repo. Check numbers against the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report rather than counting it as a mismatch.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.1.md`. If it already exists, resume from it.
```

### 2026-11-24 23:01 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker | session 7c4526e2-cf8e-4eec-98e1-eeaaa570926f

```text
Task T5.2 (Claim checker), EC391 Senegal Country App.

Task: Check every claim, date and ranking on the site. Write `reviews/claims-report.md`.

Done when: `reviews/claims-report.md` is written. The report must clearly state the count of failed claims (zero or a list), with each failure giving the page, the claim as written, why it fails, and the approved source that shows it.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, analysis code in `analysis/`, clean data in `data/clean/`, raw data in `data/raw/`, and the file list with source URLs in `data/MANIFEST.csv`. Rules are in `CLAUDE.md`. Allowed sources are in `SOURCES.md`. Approved decisions are in `DECISIONS.md`.
- Deploys are manual, so the live site can lag the repo. Check claims against the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report rather than counting it as a failed claim.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.2.md`. If it already exists, resume from it.
```

### 2026-11-24 23:01 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader | session 7c4526e2-cf8e-4eec-98e1-eeaaa570926f

```text
Task T5.3 (Ramondo grader), EC391 Senegal Country App.

Task: Grade the site as Professor Ramondo would. Write `reviews/grade-report.md`.

Done when: `reviews/grade-report.md` is written. The report must give a clear score on the 80% of the grade you can see (out of 100 on that part), the score per rubric area, and the highest-value fixes ranked, each naming the page and exactly what to change.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, and analysis code in `analysis/`. The requirements are in `RUBRIC-CHECKLIST.md`.
- Deploys are manual, so the live site can lag the repo. Grade the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.3.md`. If it already exists, resume from it.
```

### 2026-11-25 02:03 | Cayden Khullar | human prompt | session e042148f-ee77-4679-aeea-9bd7d19c87cc

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 02:03 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier | session e042148f-ee77-4679-aeea-9bd7d19c87cc

```text
Task T5.1 (Number verifier), EC391 Senegal Country App.

Task: Re-derive every number and check headline numbers against the original sites. Write `reviews/verify-report.md`.

Done when: `reviews/verify-report.md` is written. The report must clearly state the count of number mismatches (zero or a list), with each mismatch giving the page, the number shown, the number you re-derived, and the file or source you used.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, analysis code in `analysis/`, clean data in `data/clean/`, raw data in `data/raw/`, and the file list with source URLs in `data/MANIFEST.csv`. Rules are in `CLAUDE.md`. Allowed sources are in `SOURCES.md`.
- Deploys are manual, so the live site can lag the repo. Check numbers against the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report rather than counting it as a mismatch.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.1.md`. If it already exists, resume from it. It does exist: your previous attempt was cut off by a usage limit after step 2. Continue from the first unticked step, reuse your scratch files in `reviews/wave5/scratch/`, and do not start over. Tick steps and items in the progress file as you finish them, so a later cut-off loses little.

This session runs unattended. Any command that needs a permission prompt is denied automatically, so prefer simple single commands and scripts saved under `reviews/wave5/scratch/` run with `.venv/bin/python <script>`. If a check is blocked, note it in the report and move on.
```

### 2026-11-25 02:04 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker | session e042148f-ee77-4679-aeea-9bd7d19c87cc

```text
Task T5.2 (Claim checker), EC391 Senegal Country App.

Task: Check every claim, date and ranking on the site. Write `reviews/claims-report.md`.

Done when: `reviews/claims-report.md` is written. The report must clearly state the count of failed claims (zero or a list), with each failure giving the page, the claim as written, why it fails, and the approved source that shows it.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, analysis code in `analysis/`, clean data in `data/clean/`, raw data in `data/raw/`, and the file list with source URLs in `data/MANIFEST.csv`. Rules are in `CLAUDE.md`. Allowed sources are in `SOURCES.md`. Approved decisions are in `DECISIONS.md`.
- Deploys are manual, so the live site can lag the repo. Check claims against the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report rather than counting it as a failed claim.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.2.md`. If it already exists, resume from it. It does exist: your previous attempt was cut off by a usage limit right after you set up the checklist. Continue from the first unticked item and do not start over. Tick items and fill the results log in the progress file as you finish each file, so a later cut-off loses little.

This session runs unattended. Any command that needs a permission prompt is denied automatically, so prefer simple single commands and scripts saved under `reviews/wave5/` run with `.venv/bin/python <script>`. If a check is blocked, note it in the report and move on.
```

### 2026-11-25 02:04 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader | session e042148f-ee77-4679-aeea-9bd7d19c87cc

```text
Task T5.3 (Ramondo grader), EC391 Senegal Country App.

Task: Grade the site as Professor Ramondo would. Write `reviews/grade-report.md`.

Done when: `reviews/grade-report.md` is written. The report must give a clear score on the 80% of the grade you can see (out of 100 on that part), the score per rubric area, and the highest-value fixes ranked, each naming the page and exactly what to change.

Where the site is:
- Live: https://ec391-senegal-app.vercel.app
- Repo (source of truth): /Users/caydenkhullar/Projects/ec391-senegal-app. The site is built from `app/`, with charts in `charts/`, page text in `content/`, and analysis code in `analysis/`. The requirements are in `RUBRIC-CHECKLIST.md`.
- Deploys are manual, so the live site can lag the repo. Grade the repo's current content. If you see a live page that differs from the repo, list each difference in a separate section of the report.

You may write only under `reviews/`. Do not change any other file, including by running scripts that write outputs elsewhere. Run Python with `.venv/bin/python`.

Keep a progress file at `reviews/wave5/T5.3.md`. If it already exists, resume from it. It does exist: your previous attempt was cut off by a usage limit during step 3 (screenshots). Many screenshots are already in `reviews/wave5/screens/` (live laptop and phone, plus local laptop for home and s1 to s5). Reuse them and take only the missing ones. Any local preview server from last time is gone, so start a new one if you need it and stop it when you finish. Continue from the first unticked step and do not start over. Tick steps and pages in the progress file as you finish them, so a later cut-off loses little.

This session runs unattended. Any command that needs a permission prompt is denied automatically, so prefer simple single commands. If a check is blocked, note it in the report and move on.
```

### 2026-11-25 07:03 | Cayden Khullar | human prompt | session c1024bac-3074-4a4e-8e05-3909a3179fca

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 07:03 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier | session c1024bac-3074-4a4e-8e05-3909a3179fca

```text
Task T5.1: Number verifier for the EC391 Senegal Country App.

Task text (WORKFLOW.md section 3, Wave 5): Re-derive every number and check headline numbers against the original sites. Writes `reviews/verify-report.md`.
Done when: `reviews/verify-report.md` is written, with counts of match, mismatch and untraceable.

Where the site is:
- Repo: /Users/caydenkhullar/Projects/ec391-senegal-app (page text in content/*.md, takeaways in analysis/*/takeaways.md, charts in charts/*.json, raw data in data/raw with data/MANIFEST.csv, clean data in data/clean).
- Live site: https://ec391-senegal-app.vercel.app (it may lag the repo. Check the repo, and list live-vs-repo differences in their own section rather than as mismatches).

Notes: Start in a fresh context. You were cut off twice by the usage limit. Keep a progress file at `reviews/wave5/T5.1.md`. It already exists, so resume from it: steps 0 to 2 and the s1 to s5 charts are done, with mismatches M1 and M2 logged. Continue with s6, s7, s9 charts, then pages, takeaways, headline checks against original sites, ranks, G1.3/G1.4 checks, live vs repo, and the report. Update the progress file after each chart group so another cutoff loses little.

Rules: write only under `reviews/` (scratch in reviews/wave5/scratch/). Put candidate AI-check entries in `reviews/ai-checks/T5.1.md`. Run Python as `.venv/bin/python reviews/wave5/scratch/<x>.py` from the repo root with relative paths. Compound shell commands (&&, ;, pipes, loops with variables) and absolute-path Python are denied in this environment, so use one simple command per call. Never sign in anywhere.
```

### 2026-11-25 07:04 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker | session c1024bac-3074-4a4e-8e05-3909a3179fca

```text
Task T5.2: Claim checker for the EC391 Senegal Country App.

Task text (WORKFLOW.md section 3, Wave 5): Check every claim, date and ranking. Writes `reviews/claims-report.md`.
Done when: `reviews/claims-report.md` is written.

Where the site is:
- Repo: /Users/caydenkhullar/Projects/ec391-senegal-app (page text in content/*.md, takeaways in analysis/*/takeaways.md, charts in charts/*.json, app page text in app/src).
- Live site: https://ec391-senegal-app.vercel.app (may lag the repo).

Notes: Fresh context. You were cut off by the usage limit. Keep a progress file at `reviews/wave5/T5.2.md`. It already exists, so resume from it. If it says Status: done and `reviews/claims-report.md` and `reviews/ai-checks/T5.2.md` are complete and match it, confirm that and stop without redoing work. If anything is missing, finish only that.

Rules: write only under `reviews/`. Compound shell commands are denied in this environment, so use one simple command per call. Never sign in anywhere.
```

### 2026-11-25 07:04 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader | session c1024bac-3074-4a4e-8e05-3909a3179fca

```text
Task T5.3: Ramondo grader for the EC391 Senegal Country App.

Task text (WORKFLOW.md section 3, Wave 5): Grade as Ramondo. Writes `reviews/grade-report.md`.
Done when: `reviews/grade-report.md` is written, with a score on the 80% of the rubric you can see and the highest-value fixes.

Where the site is:
- Repo: /Users/caydenkhullar/Projects/ec391-senegal-app (built site in app/dist, preview with `npm run preview` inside app/).
- Live site: https://ec391-senegal-app.vercel.app (may lag the repo).

Notes: Fresh context. You were cut off by the usage limit. Keep a progress file at `reviews/wave5/T5.3.md`. It already exists, so resume from it. If it says Status: done and `reviews/grade-report.md` and `reviews/ai-checks/T5.3.md` are complete and match it, confirm that and stop without redoing work. If anything is missing, finish only that. Do not leave a preview server running when you finish.

Rules: write only under `reviews/`. Compound shell commands are denied in this environment, so use one simple command per call. Never sign in anywhere.
```

### 2026-11-25 08:01 | Cayden Khullar | human prompt | session 1843a4af-953f-4f17-b4d1-d908e8382280

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 08:02 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261124-2 typed numbers fix | session 1843a4af-953f-4f17-b4d1-d908e8382280

```text
You are the section-analyst for task F-20261124-2 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261124-2.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Typed numbers in gravity and s4 chart notes, stale s2 lecture line (rule 1)
Workflow ref: CLAUDE.md rule 1 ("Every number traces to a raw file. No number goes on the site unless it was computed by code in analysis/ from a file in data/clean/ ... A number you 'know' is not allowed."), plus reviews/verify-report.md section 3 items 7 and 8.

Done when: No gravity or s4 chart note types a number that code could compute (the gravity 'median gap plus 6%', '31% to 56%' and '115 km', the s4-fuel-share '2021'): each is computed from data/clean or read from a file by code, analysis/s2/takeaways.md no longer says the institutions lecture is not taught yet, the s1, s2 and s6 build guards match the full scripts/find_internal_ids.py pattern, every changed section gives byte-identical output twice, analysis/s4/verify_outputs.py passes, check_content.py and check_cited_numbers.py pass on the changed sections, find_internal_ids.py still clean, validator passes, the gravity notes name the WDI series behind the BACI gap (verify-report section 3 item 7), the six s2 rank charts (s2-cpi-ranks, s2-doing-business, s2-lpi-components, s2-lpi-trend, s2-wgi-radar, s2-wgi-rule-of-law) say that 1 is best (item 8).

## Task notes (from queue/queue.json, copied in full)
Added Nov 24 by the orchestrator from F-20261118-5 (candidate 5 in reviews/ai-checks/F-20261118-5.md) and F-20261124-1 (its 'left for others'). The typed values match what the code computes, but rule 1 says no typed numbers. It sits after T5.1 to T5.3 in file order and does not block them, so the checkers run first. Run it in the T5.4 fix loop and fold in anything the checkers find in the same notes. Widen the s1, s2 and s6 build guards the way analysis/s7/common.py now does (F-20261124-1). Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261124-2.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261124-2.md. Nov 25 fix round 1: T5.1 found two more points in these files, gravity item 7 and s2 item 8 of reviews/verify-report.md section 3. Both are in done_when now. F-20261125-2, -4 and -8 wait for this task.

## The two checker points (reviews/verify-report.md section 3, quoted)
7. **Gravity notes:** "BACI ... close to WDI (median gap plus 6%) ... imports 31% to 56% above WDI" is reproduced only with WDI's balance-of-payments goods series (BX/BM.GSR.MRCH.CD). WDI's merchandise series (TX/TM.VAL.MRCH.CD.WT) gives +8.2% and 12.9% to 38.9%. Name the series.
8. **Six s2 charts show a rank without saying what 1 means** in the rank label, note or takeaway: s2-cpi-ranks, s2-doing-business, s2-lpi-components, s2-lpi-trend, s2-wgi-radar, s2-wgi-rule-of-law. The page text says 1 = best, but the chart alone does not.

Read first: reviews/fix/F-20261118-5.md, reviews/ai-checks/F-20261118-5.md (candidate 5), reviews/fix/F-20261124-1.md and analysis/s7/common.py (the guard pattern to copy), scripts/find_internal_ids.py (the full pattern).

## Other agents running right now
- F-20261125-1 is editing analysis/s3/, charts/s3-*, content/s3.md. Do not touch those.
- F-20261125-3 is editing analysis/s9/, charts/s9-*, content/s9.md. Do not touch those.
- Do not edit content/home.md (F-20261125-6 does that later). Do not change s4 world groups (that is F-20261125-2, which runs after you): only the typed '2021' in s4-fuel-share is yours in section 4.
- If a fix seems to need a shared module outside your sections, stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
2.3 B-READY / Doing Business rank and score vs region. 2.4 WGI six dimensions. 2.5 CPI rank and trend. 2.6 LPI (Senegal's latest is 2018). 2.7 Global AND regional rank on each index, plus what it implies for trade and investment. 3.7 Does trade follow gravity? (our regression, pending G1.8, distances use the fallback). 4.2 Has comparative advantage shifted (s4-fuel-share). Sections 1 and 6 only through their build guards.

## DECISIONS.md items that apply
- G1.5: WDI for openness and trade balance, BACI for product mix, partners, RCA and gravity. Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point. Now name which WDI series gives that gap (item 7).
- G1.8: gravity distances use the fallback (great-circle between capitals from World Bank coordinates, dropping 14 partners, 0.15% of trade), pending Ramondo. Keep pending_clearance.
- G1.11 and T6.0: the institutions lecture has now been taught (config/class_links.json was refreshed in T6.0). Read config/class_links.json for its date, do not guess.
- D10: "top quarter" means rank / N of 0.25 or less. D11: no internal ids in chart text. D12: gravity headline is OLS, PPML is the robustness check. D17(a): name every tied WGI dimension.

## Wave 1 source reports
reviews/wave1/T1.1.md (macro and governance data: WDI, WGI, CPI, LPI, B-READY), reviews/wave1/T1.2.md (trade flows: BACI, WDI trade, gravity inputs).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py <section>`, `.venv/bin/python scripts/check_cited_numbers.py <section>`, `.venv/bin/python analysis/s4/verify_outputs.py`.
- Byte-identical check: run each changed section's build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261124-2.md as a candidate.

## Files you may write
analysis/gravity/, analysis/s1/, analysis/s2/, analysis/s4/, analysis/s6/ (scripts, and takeaways.md via scripts), charts/gravity-*, charts/s1-*, charts/s2-*, charts/s4-*, charts/s6-* (through scripts only), content/gravity.md, content/s2.md, content/s4.md (only where a quoted sentence changed), reviews/fix/F-20261124-2.md, reviews/ai-checks/F-20261124-2.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 08:03 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-1 s3 world group fix | session 1843a4af-953f-4f17-b4d1-d908e8382280

```text
You are the section-analyst for task F-20261125-1 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-1.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Section 3 world group and wording (T5.1 M1)
Workflow ref: reviews/verify-report.md M1 and section 3 items 2, 3, 4, 10.

Done when: The s3 partner-concentration world group is built only from rows of regions.csv that have a World Bank region (N = 208, medians 0.126 and 0.125, Ghana import rank 180 of 208, Senegal's ranks unchanged), the s3 page says the 2023 goods deficit is the widest in dollars (2008 was wider as a share of GDP), says LNG (not petroleum gas) is what is new in 2025, the s3-commodity-shift note matches config/product_groups.csv, the s3-openness note handles the lone 1960 value, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1 (fix round 1). Read reviews/verify-report.md M1, section 3 items 2, 3, 4 and the s3-openness point in item 10. Fix the world group in code (keep only regions.csv rows with a World Bank region), never by typing numbers. Update content/s3.md and analysis/s3/takeaways.md through their scripts where scripts write them. Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-1.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-1.md.

## The checker findings (reviews/verify-report.md, quoted)
**M1. Section 3 partner concentration ranks: N is 212, the stated rule gives 208.** The s3-partner-hhi-exports note says ranks cover "every World Bank economy that exported in BACI that year (aggregates and non-WB codes dropped)". N = 212 and the medians are reproduced only with Anguilla, Cook Islands, Montserrat and Niue kept. Senegal's own rank positions do not change (`c_s3_baci.py`).
| Number | Shown | Under the stated rule |
|---|---|---|
| Export HHI world rank 2024 / 2013 / 2023 | 62, 21, 78 of 212 | 62, 21, 78 of 208 |
| Import HHI world rank 2024 | 19 of 212 | 19 of 208 |
| Median HHI of ranked economies 2024, exports / imports | 0.127 / 0.128 | 0.126 / 0.125 |
| s3-concentration-table peer ranks (CIV, GHA, MLI) | of 212; Ghana imports 181 | of 208; Ghana imports 180 |
Where it appears: s3-concentration-table, s3-partner-hhi-exports, s3-partner-hhi-imports; content/s3.md lines 79, 81, 83; analysis/s3/takeaways.md lines 11, 28, 29.
Common fix: build the world group from regions.csv rows that have a World Bank region (region != ''), not just is_aggregate == 0.

Section 3 items:
2. s3 page line 25: "a gap of 5.3 billion or 17.3% of GDP, the widest of the period". It is the widest in dollars. As a share of GDP, 2008 (-20.2%), 2007 (-17.7%) and 2022 (-17.4%) were wider, and s3-goods-balance-peers shows it.
3. s3 page line 101: HS 2711 exports of 0.21 billion "appearing for the first time" in 2025. Senegal's report has 6.9 million (2023) and 11.0 million (2024), and the cited chart shows them. What is new in 2025 is LNG.
4. s3-commodity-shift note defines manufactures as HS 28-96 except 71 and 74-81, but the values follow config/product_groups.csv (HS 97 counted as manufactures, HS 47 as a commodity). Ghana 2024 would be 5.8% by the note's rule, against 6.1% shown. (Fix: make the note describe what config/product_groups.csv actually does, ideally generated from that file.)
10 (s3 part). The s3-openness note says the Sub-Saharan series "starts in 2011", which is true apart from a lone 1960 value.

Verify each finding yourself from data/clean before changing anything. If the checker is wrong on a point, say so with evidence in the progress file and log it as an AI-CHECK candidate. Any number in new text must come from code, not be typed.

## Other agents running right now
- F-20261124-2 is editing analysis/gravity, s1, s2, s4, s6 and their charts and content pages. Do not touch those.
- F-20261125-3 is editing analysis/s9/, charts/s9-*, content/s9.md. Do not touch those.
- Do not edit content/home.md (F-20261125-6 does that later). If a fix seems to need a shared module outside analysis/s3/, stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
3.1 Openness (X+M)/GDP over time vs regional peers. 3.2 Trade balance, goods and services charted separately. 3.3 Export and import structure by product. 3.4 Major trading partners. 3.5 Geographic concentration: depends on one or two partners? 3.6 20-year evolution: toward/away from manufacturing, services, commodities?

## DECISIONS.md items that apply
- G1.3: WDI GDP for every "% of GDP".
- G1.5: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003. Footnote the BACI vs WDI import gap as a data-quality point.
- D11: no internal ids (G1.x, T1.x) in chart text.
- Also settled in Wave 1: BACI V202601 runs through 2024. Comtrade (Senegal's own report) has 2025 totals. WDI-based ranks say "of N", 1 = best.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data: BACI, WDI trade, Comtrade), reviews/wave1/T1.1.md (macro: WDI GDP).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s3`, `.venv/bin/python scripts/check_cited_numbers.py s3`.
- Byte-identical check: run the s3 build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-1.md as a candidate (the M1 world-group bug itself is one).

## Files you may write
analysis/s3/ (scripts, and takeaways.md via scripts), charts/s3-* (through scripts only), content/s3.md, reviews/fix/F-20261125-1.md, reviews/ai-checks/F-20261125-1.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 08:03 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261125-3 s9 ranks and claims fix | session 1843a4af-953f-4f17-b4d1-d908e8382280

```text
You are the case-study-lead for task F-20261125-3 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-3.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Section 9 world ranks (T5.1 M3), fiscal GDP footnote, IMF revenue claim
Workflow ref: reviews/verify-report.md M3 and section 3 item 1, reviews/claims-report.md failed claim 3.

Done when: s9 world ranks map IMF codes UVK to XKX and WBG to PSE and leave out non-World Bank economies such as Taiwan (current account 95 of 193 in 2025 and 184 of 193 in 2023, debt 182 of 191 and 180 of 191, growth 21 of 194, inflation N 194), s9-fiscal-balance carries a GDP-basis footnote like s9-debt, the IMF hydrocarbon revenue sentence gives the first three years (0.5 to 1.6%), the 25-year average (about 1.5%) and the 2030 peak (about 3%) from IMF CR 19/28 para 35 in content/s9.md, analysis/s9/takeaways.md, s9-fiscal-balance and s9-what-to-watch, with 'small by design' softened, the s9 verdict heading reads as early evidence (G1.1), every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1 and T5.2 (fix round 1). Read reviews/verify-report.md M3 and section 3 item 1, and reviews/claims-report.md failed claim 3 and the G1.1 minor point. D2 covers only debt and current account, so add the footnote rather than widening D2. Fix the rank group in code. The home page numbers are updated in F-20261125-6, so do not edit content/home.md. Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-3.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-3.md.

## The checker findings (quoted)
**verify-report M3. Section 9 world ranks use the wrong set of economies.** The s9 page says "N counts World Bank economies with a value in the IMF file, aggregates excluded" (content/s9.md line 114). The ranks were computed by matching IMF codes to regions.csv as they are. Two World Bank economies drop out because the IMF codes differ (Kosovo is UVK in the IMF file and XKX in the World Bank list, West Bank and Gaza is WBG and PSE). Taiwan (TWN), which is in regions.csv but is not a World Bank economy, is ranked. Every Sub-Saharan Africa rank is right.
| Measure (IMF WEO, Oct 2026) | Shown | Under the stated rule |
|---|---|---|
| Current account 2025 (1 = largest surplus) | 96 of 192 | 95 of 193 |
| Current account 2023 | 183 of 192 | 184 of 193 |
| Government debt 2025 (1 = lowest) | 181 of 190 | 182 of 191 |
| Government debt 2023 | 179 of 190 | 180 of 191 |
| Real GDP growth 2025 (1 = fastest) | 22 of 193 | 21 of 194 |
| Inflation 2025 (1 = lowest) | 46 of 193 | 46 of 194 |
| Inflation 2024 | 16 of 193 | 16 of 194 |
Where it appears: rank fields, notes and takeaways of s9-current-account, s9-debt, s9-growth-split and s9-inflation-gap; s9-what-to-watch (debt row); content/s9.md lines 13, 47, 61, 71, 75 and the rank table, lines 118 to 125; analysis/s9/takeaways.md lines 11, 20 to 23, 44, 48, 49, 57 to 64. (content/home.md lines 112 and 114 too, but those belong to F-20261125-6, not you.)
Raw files: data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json, _GGXWDG_NGDP.json, _NGDP_RPCH.json, _PCPIPCH.json, data/clean/regions.csv.
Common fix: build the world group from regions.csv rows that have a World Bank region (region != ''), not just is_aggregate == 0, and map IMF codes UVK to XKX and WBG to PSE.

**verify-report section 3 item 1. G1.3, s9-fiscal-balance.** Revenue (IMF Africa REO), the overall balance (IMF WEO) and the World Bank MPO balance are on each source's own GDP, with no GDP-basis footnote. D2 approves the section 9 exception only for debt and current account ratios. Either extend D2 or add the s9-debt footnote. (s9-what-to-watch also divides BCEAO's primary income by BCEAO's GDP and says so in its note. Primary income is part of the current account, so D2 arguably covers it.) Decision taken: add the footnote, do not widen D2.

**claims-report failed claim 3.** Claim: "The IMF expected hydrocarbon revenue of only 0.5 to 1.6% of GDP a year" (s9, s9-fiscal-balance, s9-what-to-watch, s9 takeaways). Why it fails: IMF CR 19/28 Table 3 gives "of which hydrocarbon - - - 0.5% 0.9% 1.6%" for the first production years, and paragraph 35 (page 22) says "Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period." The site presents the first-year figures as the IMF's expectation "a year", which understates the planned take by about half at peak. The chart note is careful ("in the first production years") but the takeaway, the what-to-watch table and the page text drop that qualifier, and the page uses the small range to argue that "the spending effect that drives Dutch disease is small by design".

**claims-report minor point (G1.1).** content/s9.md heading "The verdict so far: Dutch disease with the CFA peg twist" (and the same heading in analysis/s9/takeaways.md) could be skimmed as a diagnosis. The body says "No Dutch disease is visible after 19 months". Suggest "The verdict so far: no Dutch disease yet, with the CFA peg twist".

Verify each finding yourself from the raw and clean files before changing anything. The IMF CR 19/28 numbers (1.5%, 3%, 2030) must come from the saved raw copy of the report in data/raw (find it via data/MANIFEST.csv), quoted with paragraph and page. If they are cited numbers rather than computed ones, follow how the section already handles cited source figures so check_cited_numbers.py passes. If the checker is wrong on a point, say so with evidence and log an AI-CHECK candidate.

## Other agents running right now
- F-20261124-2 is editing analysis/gravity, s1, s2, s4, s6 and their charts and pages. F-20261125-1 is editing analysis/s3/, charts/s3-*, content/s3.md. Do not touch those.
- Do not edit content/home.md. If a fix seems to need a shared module outside analysis/s9/, stop and note it in the progress file instead.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
9.1 One policy, shock or episode distinctive to Senegal. 9.2 Argued with our own data, limits stated (13 s9 charts, 10 limits in analysis/s9/takeaways.md).

## DECISIONS.md items that apply
- G1.1: case study = oil and gas under the CFA peg, framed as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." State the limits (19 months of production in the annual data, 28 months in ANSD's monthly data to September 2026).
- G1.3: WDI GDP for every "% of GDP". D2: section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. This task adds a footnote to s9-fiscal-balance without widening D2.
- D1 (GTA named, IMF CR 19/28 p.8 para 8), D3 (keep both World Bank capacity quote and ANSD tonnes), D4 (19 and 28 months), D5 (verdict: no Dutch disease visible yet, the live risk is fiscal; keep it), D11 (no internal ids in chart text).
- Rank rule for the site: always "of N", 1 = best, global and Sub-Saharan Africa (regions.csv read with keep_default_na=False).

## Wave 1 source reports
reviews/wave1/T1.8.md (case study scoping), reviews/wave1/T1.1.md (macro data).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s9`, `.venv/bin/python scripts/check_cited_numbers.py s9`.
- Byte-identical check: run the s9 build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-3.md as a candidate (the M3 rank-group bug and the dropped IMF qualifier are both candidates).

## Files you may write
analysis/s9/ (scripts, and takeaways.md via scripts), charts/s9-* (through scripts only), content/s9.md, reviews/fix/F-20261125-3.md, reviews/ai-checks/F-20261125-3.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 12:03 | Cayden Khullar | human prompt | session fbbef749-7994-4a8c-aea4-422d0dcaa2f3

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 12:03 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261124-2 typed numbers fix | session fbbef749-7994-4a8c-aea4-422d0dcaa2f3

```text
You are the section-analyst for task F-20261124-2 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 2. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261124-2.md`. It already exists, so resume from it.** Attempt 1 was cut off by the usage limit after step 2 (before hashes recorded). Do not start over. Re-check `git status` and `git diff` on your files to see whether attempt 1 left any partial edits (an untracked helper analysis/gravity/scan_typed_numbers.py exists from attempt 1), then continue from step 3. Update the progress file after every step so a cut-off run can resume.

## Task
Title: Typed numbers in gravity and s4 chart notes, stale s2 lecture line (rule 1)
Workflow ref: CLAUDE.md rule 1 ("Every number traces to a raw file. No number goes on the site unless it was computed by code in analysis/ from a file in data/clean/ ... A number you 'know' is not allowed."), plus reviews/verify-report.md section 3 items 7 and 8.

Done when: No gravity or s4 chart note types a number that code could compute (the gravity 'median gap plus 6%', '31% to 56%' and '115 km', the s4-fuel-share '2021'): each is computed from data/clean or read from a file by code, analysis/s2/takeaways.md no longer says the institutions lecture is not taught yet, the s1, s2 and s6 build guards match the full scripts/find_internal_ids.py pattern, every changed section gives byte-identical output twice, analysis/s4/verify_outputs.py passes, check_content.py and check_cited_numbers.py pass on the changed sections, find_internal_ids.py still clean, validator passes, the gravity notes name the WDI series behind the BACI gap (verify-report section 3 item 7), the six s2 rank charts (s2-cpi-ranks, s2-doing-business, s2-lpi-components, s2-lpi-trend, s2-wgi-radar, s2-wgi-rule-of-law) say that 1 is best (item 8).

## Task notes (from queue/queue.json, copied in full)
Added Nov 24 by the orchestrator from F-20261118-5 (candidate 5 in reviews/ai-checks/F-20261118-5.md) and F-20261124-1 (its 'left for others'). The typed values match what the code computes, but rule 1 says no typed numbers. It sits after T5.1 to T5.3 in file order and does not block them, so the checkers run first. Run it in the T5.4 fix loop and fold in anything the checkers find in the same notes. Widen the s1, s2 and s6 build guards the way analysis/s7/common.py now does (F-20261124-1). Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261124-2.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261124-2.md. Nov 25 fix round 1: T5.1 found two more points in these files, gravity item 7 and s2 item 8 of reviews/verify-report.md section 3. Both are in done_when now. F-20261125-2, -4 and -8 wait for this task. Nov 25 round 5: was running when round 4 hit the usage limit. Reset to todo, resume from progress file, relaunched.

## The two checker points (reviews/verify-report.md section 3, quoted)
7. **Gravity notes:** "BACI ... close to WDI (median gap plus 6%) ... imports 31% to 56% above WDI" is reproduced only with WDI's balance-of-payments goods series (BX/BM.GSR.MRCH.CD). WDI's merchandise series (TX/TM.VAL.MRCH.CD.WT) gives +8.2% and 12.9% to 38.9%. Name the series.
8. **Six s2 charts show a rank without saying what 1 means** in the rank label, note or takeaway: s2-cpi-ranks, s2-doing-business, s2-lpi-components, s2-lpi-trend, s2-wgi-radar, s2-wgi-rule-of-law. The page text says 1 = best, but the chart alone does not.

Read first: reviews/fix/F-20261118-5.md, reviews/ai-checks/F-20261118-5.md (candidate 5), reviews/fix/F-20261124-1.md and analysis/s7/common.py (the guard pattern to copy), scripts/find_internal_ids.py (the full pattern).

## Other agents running right now
- F-20261125-1 is editing analysis/s3/, charts/s3-*, content/s3.md. Do not touch those.
- F-20261125-3 is editing analysis/s9/, charts/s9-*, content/s9.md. Do not touch those.
- Do not edit content/home.md (F-20261125-6 does that later). Do not change s4 world groups (that is F-20261125-2, which runs after you): only the typed '2021' in s4-fuel-share is yours in section 4.
- If a fix seems to need a shared module outside your sections, stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
2.3 B-READY / Doing Business rank and score vs region. 2.4 WGI six dimensions. 2.5 CPI rank and trend. 2.6 LPI (Senegal's latest is 2018). 2.7 Global AND regional rank on each index, plus what it implies for trade and investment. 3.7 Does trade follow gravity? (our regression, pending G1.8, distances use the fallback). 4.2 Has comparative advantage shifted (s4-fuel-share). Sections 1 and 6 only through their build guards.

## DECISIONS.md items that apply
- G1.5: WDI for openness and trade balance, BACI for product mix, partners, RCA and gravity. Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point. Now name which WDI series gives that gap (item 7).
- G1.8: gravity distances use the fallback (great-circle between capitals from World Bank coordinates, dropping 14 partners, 0.15% of trade), pending Ramondo. Keep pending_clearance.
- G1.11 and T6.0: the institutions lecture has now been taught (config/class_links.json was refreshed in T6.0). Read config/class_links.json for its date, do not guess.
- D10: "top quarter" means rank / N of 0.25 or less. D11: no internal ids in chart text. D12: gravity headline is OLS, PPML is the robustness check. D17(a): name every tied WGI dimension.

## Wave 1 source reports
reviews/wave1/T1.1.md (macro and governance data: WDI, WGI, CPI, LPI, B-READY), reviews/wave1/T1.2.md (trade flows: BACI, WDI trade, gravity inputs).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py <section>`, `.venv/bin/python scripts/check_cited_numbers.py <section>`, `.venv/bin/python analysis/s4/verify_outputs.py`.
- Byte-identical check: run each changed section's build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261124-2.md as a candidate.

## Files you may write
analysis/gravity/, analysis/s1/, analysis/s2/, analysis/s4/, analysis/s6/ (scripts, and takeaways.md via scripts), charts/gravity-*, charts/s1-*, charts/s2-*, charts/s4-*, charts/s6-* (through scripts only), content/gravity.md, content/s2.md, content/s4.md (only where a quoted sentence changed), reviews/fix/F-20261124-2.md, reviews/ai-checks/F-20261124-2.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 12:04 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-1 s3 world group fix | session fbbef749-7994-4a8c-aea4-422d0dcaa2f3

```text
You are the section-analyst for task F-20261125-1 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 2. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-1.md`. It already exists, so resume from it.** Attempt 1 was cut off by the usage limit after reading (step 1). Do not start over. Re-check `git status` and `git diff` on your files to see whether attempt 1 left any partial edits (an untracked helper analysis/s3/verify_fix_round1.py exists from attempt 1), then continue. Update the progress file after every step so a cut-off run can resume.

## Task
Title: Section 3 world group and wording (T5.1 M1)
Workflow ref: reviews/verify-report.md M1 and section 3 items 2, 3, 4, 10.

Done when: The s3 partner-concentration world group is built only from rows of regions.csv that have a World Bank region (N = 208, medians 0.126 and 0.125, Ghana import rank 180 of 208, Senegal's ranks unchanged), the s3 page says the 2023 goods deficit is the widest in dollars (2008 was wider as a share of GDP), says LNG (not petroleum gas) is what is new in 2025, the s3-commodity-shift note matches config/product_groups.csv, the s3-openness note handles the lone 1960 value, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1 (fix round 1). Read reviews/verify-report.md M1, section 3 items 2, 3, 4 and the s3-openness point in item 10. Fix the world group in code (keep only regions.csv rows with a World Bank region), never by typing numbers. Update content/s3.md and analysis/s3/takeaways.md through their scripts where scripts write them. Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-1.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-1.md. Nov 25 round 5: was running when round 4 hit the usage limit. Reset to todo, resume from progress file, relaunched.

## The checker findings (reviews/verify-report.md, quoted)
**M1. Section 3 partner concentration ranks: N is 212, the stated rule gives 208.** The s3-partner-hhi-exports note says ranks cover "every World Bank economy that exported in BACI that year (aggregates and non-WB codes dropped)". N = 212 and the medians are reproduced only with Anguilla, Cook Islands, Montserrat and Niue kept. Senegal's own rank positions do not change (`c_s3_baci.py`).
| Number | Shown | Under the stated rule |
|---|---|---|
| Export HHI world rank 2024 / 2013 / 2023 | 62, 21, 78 of 212 | 62, 21, 78 of 208 |
| Import HHI world rank 2024 | 19 of 212 | 19 of 208 |
| Median HHI of ranked economies 2024, exports / imports | 0.127 / 0.128 | 0.126 / 0.125 |
| s3-concentration-table peer ranks (CIV, GHA, MLI) | of 212; Ghana imports 181 | of 208; Ghana imports 180 |
Where it appears: s3-concentration-table, s3-partner-hhi-exports, s3-partner-hhi-imports; content/s3.md lines 79, 81, 83; analysis/s3/takeaways.md lines 11, 28, 29.
Common fix: build the world group from regions.csv rows that have a World Bank region (region != ''), not just is_aggregate == 0.

Section 3 items:
2. s3 page line 25: "a gap of 5.3 billion or 17.3% of GDP, the widest of the period". It is the widest in dollars. As a share of GDP, 2008 (-20.2%), 2007 (-17.7%) and 2022 (-17.4%) were wider, and s3-goods-balance-peers shows it.
3. s3 page line 101: HS 2711 exports of 0.21 billion "appearing for the first time" in 2025. Senegal's report has 6.9 million (2023) and 11.0 million (2024), and the cited chart shows them. What is new in 2025 is LNG.
4. s3-commodity-shift note defines manufactures as HS 28-96 except 71 and 74-81, but the values follow config/product_groups.csv (HS 97 counted as manufactures, HS 47 as a commodity). Ghana 2024 would be 5.8% by the note's rule, against 6.1% shown. (Fix: make the note describe what config/product_groups.csv actually does, ideally generated from that file.)
10 (s3 part). The s3-openness note says the Sub-Saharan series "starts in 2011", which is true apart from a lone 1960 value.

Verify each finding yourself from data/clean before changing anything. If the checker is wrong on a point, say so with evidence in the progress file and log it as an AI-CHECK candidate. Any number in new text must come from code, not be typed.

## Other agents running right now
- F-20261124-2 is editing analysis/gravity, s1, s2, s4, s6 and their charts and content pages. Do not touch those.
- F-20261125-3 is editing analysis/s9/, charts/s9-*, content/s9.md. Do not touch those.
- Do not edit content/home.md (F-20261125-6 does that later). If a fix seems to need a shared module outside analysis/s3/, stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
3.1 Openness (X+M)/GDP over time vs regional peers. 3.2 Trade balance, goods and services charted separately. 3.3 Export and import structure by product. 3.4 Major trading partners. 3.5 Geographic concentration: depends on one or two partners? 3.6 20-year evolution: toward/away from manufacturing, services, commodities?

## DECISIONS.md items that apply
- G1.3: WDI GDP for every "% of GDP".
- G1.5: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003. Footnote the BACI vs WDI import gap as a data-quality point.
- D11: no internal ids (G1.x, T1.x) in chart text.
- Also settled in Wave 1: BACI V202601 runs through 2024. Comtrade (Senegal's own report) has 2025 totals. WDI-based ranks say "of N", 1 = best.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data: BACI, WDI trade, Comtrade), reviews/wave1/T1.1.md (macro: WDI GDP).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s3`, `.venv/bin/python scripts/check_cited_numbers.py s3`.
- Byte-identical check: run the s3 build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-1.md as a candidate (the M1 world-group bug itself is one).

## Files you may write
analysis/s3/ (scripts, and takeaways.md via scripts), charts/s3-* (through scripts only), content/s3.md, reviews/fix/F-20261125-1.md, reviews/ai-checks/F-20261125-1.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 12:04 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261125-3 s9 ranks and claims fix | session fbbef749-7994-4a8c-aea4-422d0dcaa2f3

```text
You are the case-study-lead for task F-20261125-3 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 2. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-3.md`. It already exists, so resume from it.** Attempt 1 was cut off by the usage limit after step 6 (M3 verified, IMF CR 19/28 verified, before hashes and baseline checks recorded). Do not start over. Re-check `git status` and `git diff` on your files to see whether attempt 1 left any partial edits (analysis/s9/explore_pdf_text.py is modified and analysis/s9/explore_rank_group.py is untracked from attempt 1), then continue from step 7. Update the progress file after every step so a cut-off run can resume.

Note from the orchestrator on your step 5 finding: your progress file says IMF CR 19/28 Table 3 gives 0.5% (2022), 0.9% (2023) and 1.6% (2024-2040 average), so "first three years" in done_when is the checker's misreading. Follow the source, as you planned: 0.5% in 2022, 0.9% in 2023, 1.6% a year on average over 2024 to 2040, about 1.5% over 25 years, around 3% at the 2030 peak. That meets the intent of the done_when item. Log the misreading as an AI-CHECK candidate and say so plainly in your final report.

## Task
Title: Section 9 world ranks (T5.1 M3), fiscal GDP footnote, IMF revenue claim
Workflow ref: reviews/verify-report.md M3 and section 3 item 1, reviews/claims-report.md failed claim 3.

Done when: s9 world ranks map IMF codes UVK to XKX and WBG to PSE and leave out non-World Bank economies such as Taiwan (current account 95 of 193 in 2025 and 184 of 193 in 2023, debt 182 of 191 and 180 of 191, growth 21 of 194, inflation N 194), s9-fiscal-balance carries a GDP-basis footnote like s9-debt, the IMF hydrocarbon revenue sentence gives the first three years (0.5 to 1.6%), the 25-year average (about 1.5%) and the 2030 peak (about 3%) from IMF CR 19/28 para 35 in content/s9.md, analysis/s9/takeaways.md, s9-fiscal-balance and s9-what-to-watch, with 'small by design' softened, the s9 verdict heading reads as early evidence (G1.1), every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1 and T5.2 (fix round 1). Read reviews/verify-report.md M3 and section 3 item 1, and reviews/claims-report.md failed claim 3 and the G1.1 minor point. D2 covers only debt and current account, so add the footnote rather than widening D2. Fix the rank group in code. The home page numbers are updated in F-20261125-6, so do not edit content/home.md. Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-3.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-3.md. Nov 25 round 5: was running when round 4 hit the usage limit. Reset to todo, resume from progress file, relaunched.

## The checker findings (quoted)
**verify-report M3. Section 9 world ranks use the wrong set of economies.** The s9 page says "N counts World Bank economies with a value in the IMF file, aggregates excluded" (content/s9.md line 114). The ranks were computed by matching IMF codes to regions.csv as they are. Two World Bank economies drop out because the IMF codes differ (Kosovo is UVK in the IMF file and XKX in the World Bank list, West Bank and Gaza is WBG and PSE). Taiwan (TWN), which is in regions.csv but is not a World Bank economy, is ranked. Every Sub-Saharan Africa rank is right.
| Measure (IMF WEO, Oct 2026) | Shown | Under the stated rule |
|---|---|---|
| Current account 2025 (1 = largest surplus) | 96 of 192 | 95 of 193 |
| Current account 2023 | 183 of 192 | 184 of 193 |
| Government debt 2025 (1 = lowest) | 181 of 190 | 182 of 191 |
| Government debt 2023 | 179 of 190 | 180 of 191 |
| Real GDP growth 2025 (1 = fastest) | 22 of 193 | 21 of 194 |
| Inflation 2025 (1 = lowest) | 46 of 193 | 46 of 194 |
| Inflation 2024 | 16 of 193 | 16 of 194 |
Where it appears: rank fields, notes and takeaways of s9-current-account, s9-debt, s9-growth-split and s9-inflation-gap; s9-what-to-watch (debt row); content/s9.md lines 13, 47, 61, 71, 75 and the rank table, lines 118 to 125; analysis/s9/takeaways.md lines 11, 20 to 23, 44, 48, 49, 57 to 64. (content/home.md lines 112 and 114 too, but those belong to F-20261125-6, not you.)
Raw files: data/raw/imf/datamapper/imf_datamapper_BCA_NGDPD.json, _GGXWDG_NGDP.json, _NGDP_RPCH.json, _PCPIPCH.json, data/clean/regions.csv.
Common fix: build the world group from regions.csv rows that have a World Bank region (region != ''), not just is_aggregate == 0, and map IMF codes UVK to XKX and WBG to PSE.

**verify-report section 3 item 1. G1.3, s9-fiscal-balance.** Revenue (IMF Africa REO), the overall balance (IMF WEO) and the World Bank MPO balance are on each source's own GDP, with no GDP-basis footnote. D2 approves the section 9 exception only for debt and current account ratios. Either extend D2 or add the s9-debt footnote. (s9-what-to-watch also divides BCEAO's primary income by BCEAO's GDP and says so in its note. Primary income is part of the current account, so D2 arguably covers it.) Decision taken: add the footnote, do not widen D2.

**claims-report failed claim 3.** Claim: "The IMF expected hydrocarbon revenue of only 0.5 to 1.6% of GDP a year" (s9, s9-fiscal-balance, s9-what-to-watch, s9 takeaways). Why it fails: IMF CR 19/28 Table 3 gives "of which hydrocarbon - - - 0.5% 0.9% 1.6%" for the first production years, and paragraph 35 (page 22) says "Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period." The site presents the first-year figures as the IMF's expectation "a year", which understates the planned take by about half at peak. The chart note is careful ("in the first production years") but the takeaway, the what-to-watch table and the page text drop that qualifier, and the page uses the small range to argue that "the spending effect that drives Dutch disease is small by design".

**claims-report minor point (G1.1).** content/s9.md heading "The verdict so far: Dutch disease with the CFA peg twist" (and the same heading in analysis/s9/takeaways.md) could be skimmed as a diagnosis. The body says "No Dutch disease is visible after 19 months". Suggest "The verdict so far: no Dutch disease yet, with the CFA peg twist". (Your progress file notes check_numbers.py X2 needs the takeaways heading to start with the rubric row title "Dutch disease with the CFA peg twist". Find a wording that satisfies both, or update the check in analysis/s9/ to match, and say which.)

Verify each finding yourself from the raw and clean files before changing anything. The IMF CR 19/28 numbers (1.5%, 3%, 2030) must come from the saved raw copy of the report in data/raw (find it via data/MANIFEST.csv), quoted with paragraph and page. If they are cited numbers rather than computed ones, follow how the section already handles cited source figures so check_cited_numbers.py passes. If the checker is wrong on a point, say so with evidence and log an AI-CHECK candidate.

## Other agents running right now
- F-20261124-2 is editing analysis/gravity, s1, s2, s4, s6 and their charts and pages. F-20261125-1 is editing analysis/s3/, charts/s3-*, content/s3.md. Do not touch those.
- Do not edit content/home.md. If a fix seems to need a shared module outside analysis/s9/, stop and note it in the progress file instead.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
9.1 One policy, shock or episode distinctive to Senegal. 9.2 Argued with our own data, limits stated (13 s9 charts, 10 limits in analysis/s9/takeaways.md).

## DECISIONS.md items that apply
- G1.1: case study = oil and gas under the CFA peg, framed as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." State the limits (19 months of production in the annual data, 28 months in ANSD's monthly data to September 2026).
- G1.3: WDI GDP for every "% of GDP". D2: section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. This task adds a footnote to s9-fiscal-balance without widening D2.
- D1 (GTA named, IMF CR 19/28 p.8 para 8), D3 (keep both World Bank capacity quote and ANSD tonnes), D4 (19 and 28 months), D5 (verdict: no Dutch disease visible yet, the live risk is fiscal; keep it), D11 (no internal ids in chart text).
- Rank rule for the site: always "of N", 1 = best, global and Sub-Saharan Africa (regions.csv read with keep_default_na=False).

## Wave 1 source reports
reviews/wave1/T1.8.md (case study scoping), reviews/wave1/T1.1.md (macro data).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s9`, `.venv/bin/python scripts/check_cited_numbers.py s9`.
- Byte-identical check: run the s9 build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-3.md as a candidate (the M3 rank-group bug, the dropped IMF qualifier and the checker's "first three years" misreading are all candidates).

## Files you may write
analysis/s9/ (scripts, and takeaways.md via scripts), charts/s9-* (through scripts only), content/s9.md, data/clean/s9_case_timeline.csv and its one data/MANIFEST.csv row only through timeline_facts.py as it already does, reviews/fix/F-20261125-3.md, reviews/ai-checks/F-20261125-3.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 13:00 | Cayden Khullar | human prompt | session c3ec7781-7e84-4149-a188-da3c0a8db08a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 13:02 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-2 s4 world group fix | session c3ec7781-7e84-4149-a188-da3c0a8db08a

```text
You are the section-analyst for task F-20261125-2 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-2.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Section 4 world group (T5.1 M2) and s5 page repeat
Workflow ref: reviews/verify-report.md M2 and section 3 item 10.

Done when: The s4 world groups (BACI and Penn World Table) keep only World Bank economies from regions.csv: RCA ranks of 208 (HS 25 rank 8, HS 03 rank 25), fuel share 40 of 208, capital per worker 145 of 173 with world median 199,425 and Senegal at 0.20 of it, human capital 134 of 144, the 48 abundance ratios recomputed, content/s4.md, analysis/s4/takeaways.md and content/s5.md carry the new values, s4-fuel-share draws 0.0% fuel shares as zeros not gaps, analysis/s4/verify_outputs.py passes, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes, and no s4 chart note or takeaway types the year 2024 or a lecture date (each comes from data/clean or config/class_links.json by code).

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1 (fix round 1). It waits for F-20261124-2 because both edit section 4 files. Read reviews/verify-report.md M2 and the s4-fuel-share point in item 10. Fix the world groups in code, never by typing numbers. The home page numbers are updated in F-20261125-6, so do not edit content/home.md. Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-2.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-2.md. Nov 25 round 5: F-20261124-2 left typed numbers in s4 for this task: NOTE_2024 in analysis/s4/common.py ("2024" typed three times, used in 7 s4 notes), endowments.py "first oil (2024)" and "lecture of Sep 29", write_text.py Sep 24 and Oct 15 lecture dates. Compute them from data/clean or read them from config/class_links.json, as F-20261124-2 did for gravity and s2. See reviews/fix/F-20261124-2.md "Left over".

(F-20261124-2 is now done. Its progress file reviews/fix/F-20261124-2.md shows how it computed gravity and s2 years and read lecture dates from config/class_links.json. Follow the same pattern. Also note from it: endowments.py RENTS_YEAR now uses the same computed helper as the fuel-share note.)

## The checker findings (reviews/verify-report.md, quoted)
**M2. Section 4 world group counts territories that are not World Bank economies (home page, sections 4 and 5).** The notes say the world group is "every World Bank economy" (s4-top5-rca), "the 212 World Bank economies exporting in 2024" (s4-endowments-table) and "the 175 World Bank economies with 2023 data" (s4-capital-per-worker). The numbers are reproduced only when Anguilla, Cook Islands, Montserrat and Niue (BACI) or Anguilla, Montserrat and Taiwan (Penn World Table) are kept. They are in `regions.csv` with no World Bank region. Sub-Saharan ranks are right.

| Number | Shown | Under the stated rule |
|---|---|---|
| RCA world ranks 2024, HS 67 / 25 / 03 / 28 / 12 | 2, 9, 26, 8, 15 of 212 | 2, 8, 25, 8, 15 of 208 |
| Fuel share of goods exports 2024, world rank | 40 of 212 | 40 of 208 |
| Capital per worker 2023, world rank | 147 of 175 | 145 of 173 |
| World median capital per worker | 213,172 | 199,425 |
| Senegal's capital per worker against the world median | 0.19 | 0.20 |
| Human capital index, world rank | 135 of 145 | 134 of 144 |
| World group for the abundance ratios | 175 / 144 economies | 173 / 143 |
| Abundance ratios (48 values, 2 decimals) | e.g. Sub-Saharan Africa 4.04, Côte d'Ivoire 2.85, Ghana 2.74, Mali 5.41, Senegal 4.54 | 4.01, 2.84, 2.73, 5.38, 4.52 (30 of 48 values change; Senegal's 4.5 and 0.84 on the home page hold) |

Where it appears: s4-top5-rca, s4-endowments-table, s4-capital-per-worker, s4-abundance-ratios; content/home.md lines 72 and 74 (NOT yours, F-20261125-6 does home); content/s4.md lines 7, 15, 49, 51, 53, 55; content/s5.md line 77 (135 of 145); analysis/s4/takeaways.md lines 7, 9, 10, 16, 20, 21, 23, 24.
Raw files: data/raw/pwt/ (PWT 11.0), BACI via data/clean/trade_sen_hs6.parquet and trade_world_hs2.parquet (raw zip not on the Mac), data/clean/regions.csv.
Common fix (as done for s3 in F-20261125-1 and s9 in F-20261125-3): build the world group from regions.csv rows that have a World Bank region (region != ''), not just is_aggregate == 0.

Section 3 item 10 (s4 part): s4-fuel-share draws 9 peer points as gaps where BACI shows exports with 0.0% fuel (Guinea-Bissau 2007, 2008, 2016, 2017, 2023, 2024; Cabo Verde 2003; The Gambia 2005; Sierra Leone 2003). Draw them as zeros.

Verify each finding yourself from data/clean before changing anything. If the checker is wrong on a point, say so with evidence in the progress file and log it as an AI-CHECK candidate. Any number in new text must come from code, not be typed. content/s5.md line 77 should cite the human capital rank in a way that stays in step with s4 (read from the s4 output by code if s5 text is built by a script, or update the hand-written page text to the computed value and make sure check_cited_numbers.py s5 passes).

## Other agents running right now
- F-20261125-4 (section-analyst) is editing analysis/s7/, analysis/s1/, charts/s7-*, charts/s1-*, content/s7.md, content/s1.md and two clean fact builders. Do not touch those.
- F-20261125-5 (app-builder) is editing app/src. Do not touch app/.
- Do not edit content/home.md (F-20261125-6 does that later). If a fix seems to need a shared module outside analysis/s4/ (and content/s5.md), stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
4.1 RCA by sector, compared with 2-3 regional peers. 4.2 Has comparative advantage shifted over the past decade? Which direction? 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP). 4.4 Does RCA match the Heckscher-Ohlin prediction? 4.5 What exporters look like (optional, marked "no data"). Also G2: rankings with "of N" global and regional.

## DECISIONS.md items that apply
- G1.5: BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- G1.3: WDI GDP for every "% of GDP".
- D10: "Top quarter" means rank / N of 0.25 or less, stated on the page.
- D11: no internal ids (G1.x, T1.x) in chart text.
- D13: keep wigs (HS 67) in the top five RCA products, and the s4 page says why a small product can have a high RCA.
- Also settled in Wave 1: BACI V202601 runs through 2024. Every rank says "of N" and uses 1 as best.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data: BACI), reviews/wave1/T1.1.md (macro: PWT, resources, social).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s4` (and s5), `.venv/bin/python scripts/check_cited_numbers.py s4` (and s5), `.venv/bin/python analysis/s4/verify_outputs.py`.
- Byte-identical check: run the s4 build twice and compare `shasum -a 256` of its outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-2.md as a candidate (the M2 world-group bug itself is one, and so are the typed years).

## Files you may write
analysis/s4/ (scripts, and takeaways.md via scripts), charts/s4-* (through scripts only), content/s4.md, content/s5.md (line 77 human capital rank only, unless another s5 line repeats an s4 number), reviews/fix/F-20261125-2.md, reviews/ai-checks/F-20261125-2.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 13:02 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-4 s7 and s1 claim fixes | session c3ec7781-7e84-4149-a188-da3c0a8db08a

```text
You are the section-analyst for task F-20261125-4 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-4.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Section 7 and section 1 claim fixes, SEZ number (T5.2, T5.3)
Workflow ref: reviews/claims-report.md failed claims 1, 2, 4, reviews/verify-report.md section 3 item 6, reviews/grade-report.md fix 5.

Done when: The WAEMU rule of origin says 30% from WTO TPR 2017 para 3.35 (or both rules with dates) in content/s7.md, s7-integration-stages and data/clean/policy_case_facts.csv, s7-bloc-members shows Guinea-Bissau as a member with no suspension (D17(c)), the s7-investment-provisions count includes the US-WAEMU TIFA or says why not, s7-sez-regime and content/s7.md give the SEZ numbers from WTO TPR 2017 paras 3.42 to 3.45 for row 7.6, the HIPC completion point reads Apr 2004 (IMF Press Release 04/78, saved to data/raw with a manifest row) in s1-timeline-events and s1-income-timeline, analysis/s7/check_numbers.py passes, G19_STATUS untouched, every pending_clearance field kept, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.1, T5.2 and T5.3 (fix round 1). It waits for F-20261124-2 because both edit section 1 build files. Read the four references in workflow_ref. Every new fact comes from a saved file in data/raw with a manifest row (rule 1). Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-4.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-4.md.

**Orchestrator clarification this round (narrow exception to "do not edit scripts/"):** data/clean/policy_case_facts.csv is built by scripts/t15_policy/build_blocs_facts.py and data/clean/t16_timeline_events.csv by scripts/t16_profile_data.py. You may edit those two builder scripts only, and only for the rule-of-origin row and the HIPC row (E04). Rerun them only if every other output they write stays byte-identical (check with shasum before and after). If a builder needs a raw file that is not on the Mac, do not rerun it: stop and record exactly what is missing in the progress file. Update the matching data/MANIFEST.csv rows (row counts, sha, notes) only as those builders already do. Nothing else in scripts/.

## The checker findings (quoted)
**claims-report failed claim 1. Wrong (outdated): the WAEMU rule of origin is given as 40% value added, the newer WTO review says 30%.**
- Where: content/s7.md 7.3 ("Industrial goods, for example, need value added of at least 40% of the ex-factory price"), charts/s7-integration-stages.json WAEMU row, data/clean/policy_case_facts.csv row waemu_rules_of_origin.
- Cited source: WTO RTA factual presentation of the WAEMU customs union (RTA 97), p.2 (data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf): "...when the value added is at least 40% of the ex-factory price of the industrial product".
- Why it fails: that summary describes the original 1994 treaty annex. The WTO Trade Policy Review 2017 common report on WAEMU (data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf, para 3.35, page 36) says: "the origin status (sufficient processing or working) requires either a change in the first four digits of the HS tariff heading or community value added of 30% or more of the ex-factory cost price excluding tax for the said products." The factual presentation itself warns "These percentages may be modified by the Council of Ministers."
- Fix: "at least 30% community value added of the ex-factory price (or a change of four-digit tariff heading), per the WTO's 2017 review", or "40% under the 1994 treaty annex, 30% in the WTO's 2017 review". Update the chart note's source line and the clean fact row.

**claims-report failed claim 2. Decision compliance: Guinea-Bissau suspension on the section 7 page although D17(c) says to leave it off.**
- Where: charts/s7-bloc-members.json, Guinea-Bissau row, ECOWAS column: "Member, suspended from decision-making bodies since 27 November 2025 (pending clearance)".
- D17(c): "Leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9", and the SOURCES.md fallback for the ECOWAS Commission says "Leave the suspensions out". Guinea's suspension is already left out.
- Fix: set the Guinea-Bissau ECOWAS cell to "Member" (as for Guinea). Keep the detail in config/peers.json and data/clean/policy_blocs.csv (do not edit those).

**claims-report failed claim 4. Wrong (month): HIPC completion point dated "Mar 2004".**
- Where: charts/s1-timeline-events.json Date column ("Mar 2004 | HIPC debt relief completed"), the matching event marker in charts/s1-income-timeline.json, data/clean/t16_timeline_events.csv E04 (date 2004-03, precision month). content/s1.md ("completed in 2004") is right.
- The saved source (data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf, dated March 26, 2004) is the staff paper asking the Boards to decide. The completion point was reached when the Boards approved it on 19 April 2004 (IMF Press Release No. 04/78, April 19, 2004, https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478, an approved IMF page).
- Fix: fetch and save that press release untouched in data/raw/imf/ (own new directory, e.g. data/raw/imf/press-releases/), add a data/MANIFEST.csv row (file, source, url, retrieved 2026-11-25, rows, notes), verify the date and quote yourself, then date the event Apr 2004 with the press release as its source. If the page will not download without a login or CAPTCHA, stop that item, drop the month to "2004" instead, and note it.

**verify-report section 3 item 6. s7-investment-provisions takeaway:** "10 treaties in force ..., 7 of them through ECOWAS, WAEMU or the African Union". The count leaves out the in-force United States - WAEMU TIFA (2002), which Senegal is party to through WAEMU. Counting it gives 8. Include it (computed from data/clean/policy_bits.csv or whatever file holds it) or say in the note why it is left out.

**grade-report fix 5 (the 7.6 part only).** For row 7.6, the 2017 WTO Trade Policy Review (Senegal annex, paras 3.42 to 3.45, already an approved source on file) describes the free-export enterprises and the Diass zone. Add whatever counts it gives (approved firms, exports, jobs) to charts/s7-sez-regime.json and content/s7.md, and say in one line that no approved source gives zone FDI after 2017. Every number must be read by code from the saved raw PDF (or a clean file built from it with a quote), not typed. Find the saved Senegal TPR file via data/MANIFEST.csv. (The text-cutting part of fix 5 is not in this task.)

Verify each finding yourself from the saved raw files before changing anything. If the checker is wrong on a point, say so with evidence in the progress file and log it as an AI-CHECK candidate. Any number in new text must come from code, not be typed. Keep every pending_clearance field as it is, and leave G19_STATUS untouched.

## Other agents running right now
- F-20261125-2 (section-analyst) is editing analysis/s4/, charts/s4-*, content/s4.md, content/s5.md. Do not touch those.
- F-20261125-5 (app-builder) is editing app/src. Do not touch app/.
- Do not edit content/home.md (F-20261125-6 does that later). If a fix seems to need a shared module outside analysis/s7/, analysis/s1/ and the two builder scripts named above, stop and note it in the progress file instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
1.1 Geography, population, official language(s), political system, capital. 1.2 Historical trajectory: development phases, structural breaks.
7.1 WTO membership, average MFN applied tariff, peak tariffs. 7.2 PTAs: partner, year in force, scope. 7.3 Regional bloc and stage of integration (FTA, CU, common market). 7.4 Non-tariff measures. 7.5 BITs in force: how many, which partners. 7.6 SEZs / export processing zones and their role in FDI. 7.7 Recent restrictions or controversies.

## DECISIONS.md items that apply
- G1.9: official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, FAOLEX) for dates and legal status only, pending Ramondo. Until cleared, every fact from these carries pending_clearance and has an approved fallback where one exists.
- G1.10 and D9: election details left off. The profile says who is president and nothing more.
- D11: no internal ids (G1.x, T1.x) in chart text.
- D17(c): leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d): "of these 15" in the AfCFTA sentence (keep).
- Also settled in Wave 1: investment treaties from the UNCTAD IIA Navigator (29 BITs, 21 in force, plus 15 treaties with investment provisions) in data/clean/policy_bits.csv. Bloc dates in config/peers.json are verified.

## Wave 1 source reports
reviews/wave1/T1.5.md (trade policy, blocs, agreements, BITs, SEZ law), reviews/wave1/T1.6.md (profile and timeline events, HIPC).

## How to run
- Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s7` (and s1), `.venv/bin/python scripts/check_cited_numbers.py s7` (and s1), `.venv/bin/python analysis/s7/check_numbers.py`.
- Byte-identical check: run the s7 and s1 builds twice and compare `shasum -a 256` of their outputs.
- Nobody can approve permission prompts during this run, so prefer plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`) over inline Python heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it.
- Never sign in, enter credentials or solve a CAPTCHA.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-4.md as a candidate (the outdated 40% rule, the D17(c) breach, the staff-paper date taken as the decision date and the missing TIFA are all candidates).

## Files you may write
analysis/s7/, analysis/s1/ (scripts, and takeaways.md via scripts), charts/s7-* and charts/s1-* (through scripts only), content/s7.md, content/s1.md (only if a fix needs it), scripts/t15_policy/build_blocs_facts.py and scripts/t16_profile_data.py (the narrow exception above) and the clean files and MANIFEST rows they write, a new data/raw/imf/press-releases/ folder with its one MANIFEST row, reviews/fix/F-20261125-4.md, reviews/ai-checks/F-20261125-4.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts, clean files and takeaways), check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 13:02 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261125-5 app table overflow fix | session c3ec7781-7e84-4149-a188-da3c0a8db08a

```text
You are the app-builder for task F-20261125-5 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app, the site is in app/, Vite + React + TypeScript + Plotly). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-5.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Wide tables clipped, Methods semicolons (T5.3)
Workflow ref: reviews/grade-report.md fix 4 and reviews/ai-checks/T5.3.md.

Done when: No table on home, case study or Methods is cut off at 1440px or on a phone without a visible scroll cue or wrapped cells (re-run reviews/wave5/scratch/table_overflow.mjs or an equivalent check and record the result), the Methods page text has no semicolons or em dashes, npm run build passes in app/, validator passes.

## Task notes (from queue/queue.json, copied in full)
Added Nov 25 by the orchestrator from T5.3 (fix round 1). Fix the table styles in app/src. Shortening the home table cells is F-20261125-6. Do not deploy (Cayden deploys). Keep a progress file at reviews/fix/F-20261125-5.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-5.md.

## The checker findings (quoted)
**grade-report fix 4. +1 (data quality, G5): stop tables from being cut off.** At 1440 px the home page index table ("How Senegal ranks on governance, business climate and logistics", content/home.md) is 818 px in a 750 px column, so its "What it means for trade and investment" column ends mid-word. The case study "Ranks used on this page" table (content/s9.md) and the Methods data dictionary (22 tables, 979 to 1376 px in an 898 px column, visible when a publisher group is opened) do the same, and on a phone every table does. The container has `overflow-x: auto`, but macOS hides the scrollbar, so the table just looks truncated. Fix in the app's table styles (app/src): let long cells wrap, or show a visible scrollbar or edge fade with a "scroll sideways" hint. (Shortening the "What it means" cells in content/home.md is F-20261125-6, not yours.)

**reviews/ai-checks/T5.3.md candidate.** The app's table styling (page-text tables and the "Show the numbers as a table" views inside chart cards) puts tables wider than their column in a container with overflow-x: auto. Measured with reviews/wave5/scratch/table_overflow.mjs on the local build: home index table 818 px in 750 px, cut mid-word ("Accountable government makes policy more predi"); Methods data dictionary 22 tables of 979 to 1376 px in 898 px; case study "Ranks used on this page" 764 px in 750 px, Source column clipped. At 390 px (phone) every one of the 142 chart data tables and both home tables are wider than the 344 px card. Screenshots: reviews/wave5/screens/local-laptop-home-01.png, local-laptop-methods-03.png, local-laptop-s9-12.png, localphone-phone-home-02.png. The chart-card tables visible by default (for example s7-bound-applied, s4-top5-rca) wrap their cells and fit, so the fix is known to work in this codebase. Suggested: let page-text and data tables wrap long cells (white-space: normal, table-layout: auto, max-width: 100%), and where side-scrolling is kept, show a visible scrollbar or an edge fade plus a "scroll sideways" hint.

Also from the T5.3 grader: the Methods page text has semicolons and em dashes. Find where that text comes from (app/src page code, or a Markdown/data file it renders). Fix it in app/src. If the semicolons come from a file outside app/ (for example a content/ page or a generated data dictionary), note exactly which file and line in the progress file instead of editing it, and say so in your final report.

Verify the problems yourself first (build, preview locally, measure) before changing anything. A note from an earlier round: wide tables on phones were given a scroll shadow, which is one of "four design changes" Cayden has yet to confirm. Make sure whatever cue you use is actually visible on macOS with hidden scrollbars.

## Rubric rows this touches
G5: Label axes, units, footnotes, source on every figure/table (readable tables). X5: Methods page with formulas and data dictionary.

## DECISIONS.md items that apply
- D11: no internal ids (G1.x, T1.x) in chart text.
- Site text: plain English, short sentences, no em dashes or semicolons.

## Other agents running right now
- F-20261125-2 (section-analyst) edits analysis/s4/, charts/s4-*, content/s4.md, content/s5.md. F-20261125-4 (section-analyst) edits analysis/s7/, analysis/s1/, charts/s7-*, charts/s1-*, content/s7.md, content/s1.md and two clean data builders. Do not touch any of those. Chart JSON files may change under you while you work; that is expected.

## How to run
- Build: `npm run build` in app/ (use `npm --prefix app run build` from the repo root if cd is denied). Validator: `.venv/bin/python scripts/validate_charts.py`.
- The overflow check: reviews/wave5/scratch/table_overflow.mjs (read it first to see how it is run, for example against `npm --prefix app run preview`). You may copy it to reviews/fix/scratch/ and adapt it there, rather than editing the checker's original. Keep any screenshots you take under reviews/fix/scratch/F-20261125-5/.
- Do not deploy. Never sign in anywhere.
- Nobody can approve permission prompts during this run, so prefer plain single commands over inline heredocs, pipes, `&&` chains or for-loops, which may be denied. If a command is denied, find a simpler form and note it. Stop any preview server you start before you finish.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-5.md as a candidate (the hidden-scrollbar table clipping is one).

## Files you may write
app/src/ (styles and components), reviews/fix/F-20261125-5.md, reviews/fix/scratch/ (your copy of the overflow check and screenshots), reviews/ai-checks/F-20261125-5.md. Nothing else. Do not change package.json dependencies.

## Final report
End with: what changed (files and a one-line why for each), the overflow measurements before and after at 1440 px and 390 px for home, case study and Methods, the build and validator results, anything left over (including any semicolon source outside app/), and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 17:03 | Cayden Khullar | human prompt | session 3fe31387-ff85-4aae-9dca-cf8890398b76

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 17:05 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-4 resume s7/s1 fixes | session 3fe31387-ff85-4aae-9dca-cf8890398b76

```text
You are the section-analyst for task F-20261125-4 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 2. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-4.md`. It already exists: resume from it, do not start over.** Attempt 1 was cut off by the usage limit. Its log shows steps 1 to 3 and 5 to 9 done (rules read, findings verified, IMF Press Release 04/78 saved with a manifest row, t16 builder edited and rerun, s1 rebuilt twice, build_blocs_facts.py edited but not rerun, s7 scripts edited including the new analysis/s7/tpr_facts.py). Still open: step 10 (content/s7.md), step 11 (s7 builds twice and all checks), step 12 (AI-check candidates), step 13 (final report). Re-check the state of every file the log says was changed before you continue, because the cut-off may have come mid-edit. Update the progress file after every step.

## Task
Title: Section 7 and section 1 claim fixes, SEZ number (T5.2, T5.3)
Workflow ref: reviews/claims-report.md failed claims 1, 2, 4, reviews/verify-report.md section 3 item 6, reviews/grade-report.md fix 5.

Done when: The WAEMU rule of origin says 30% from WTO TPR 2017 para 3.35 (or both rules with dates) in content/s7.md, s7-integration-stages and data/clean/policy_case_facts.csv, s7-bloc-members shows Guinea-Bissau as a member with no suspension (D17(c)), the s7-investment-provisions count includes the US-WAEMU TIFA or says why not, s7-sez-regime and content/s7.md give the SEZ numbers from WTO TPR 2017 paras 3.42 to 3.45 for row 7.6, the HIPC completion point reads Apr 2004 (IMF Press Release 04/78, saved to data/raw with a manifest row) in s1-timeline-events and s1-income-timeline, analysis/s7/check_numbers.py passes, G19_STATUS untouched, every pending_clearance field kept, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes (from queue/queue.json)
Added Nov 25 by the orchestrator from T5.1, T5.2 and T5.3 (fix round 1). It waits for F-20261124-2 because both edit section 1 build files. Read the four references in workflow_ref. Every new fact comes from a saved file in data/raw with a manifest row (rule 1). Do not edit scripts/ or app/. Keep a progress file at reviews/fix/F-20261125-4.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-4.md. Nov 25 13:05 round: launched (attempt 1). Narrow exception granted by the orchestrator: it may edit scripts/t15_policy/build_blocs_facts.py and scripts/t16_profile_data.py, only for the rule-of-origin and HIPC rows, because done_when needs the clean rows changed and those builders write them. Nov 25 17:05 round: was still running when the 13:00 round was cut off. Resume from progress file. Relaunched (attempt 2). Known blocker: scripts/t15_policy/build_blocs_facts.py needs bs4, lxml and pdftotext, none installed on this Mac.

## Orchestrator guidance this round on the builder blocker
data/clean/policy_case_facts.csv must carry the 30% row for done_when, and it may only change by rerunning its builder (never hand-edit a clean file). You may try `.venv/bin/pip install beautifulsoup4 lxml` (single plain command). If that works, pin the exact versions in requirements.txt (you may edit requirements.txt for this only). pdftotext (poppler) is a system tool: do not install it with brew or anything else. If the builder still cannot run, do NOT work around it by rewriting the builder to drop pdftotext. Stop that item, leave policy_case_facts.csv untouched, and write in the progress file, under "Only Cayden can do", the exact commands Cayden must run (for example `brew install poppler`, then the builder command and the sha checks you already listed). Finish every other done_when item. The orchestrator will then route the leftover to Cayden.

## The checker findings (summary, full text in the referenced reports)
1. claims-report failed claim 1: WAEMU rule of origin given as 40% (1994 treaty annex via the WTO RTA factual presentation). The WTO TPR 2017 WAEMU report para 3.35 says a change in the first four HS digits or community value added of 30% or more. Fix in content/s7.md 7.3, s7-integration-stages, and policy_case_facts.csv.
2. claims-report failed claim 2: Guinea-Bissau suspension shown on s7-bloc-members against D17(c). Cell should read "Member". Do not edit config/peers.json or data/clean/policy_blocs.csv.
3. claims-report failed claim 4: HIPC completion point dated Mar 2004 (staff paper date). Should be Apr 2004 from IMF Press Release 04/78 (already saved by attempt 1).
4. verify-report section 3 item 6: s7-investment-provisions count of 7 misses the in-force United States - WAEMU TIFA (2002). Include it (8) or say why not.
5. grade-report fix 5 (7.6 part only): add whatever zone counts the 2017 WTO TPR Senegal annex paras 3.42 to 3.45 give to s7-sez-regime and content/s7.md, and say in one line that no approved source gives zone FDI after 2017. Attempt 1 found the paras give no firm, export or job counts for the zones (see the progress file step 3 item 4). Say that plainly on the page and log the grader's premise as an AI-check candidate. Every number read by code from the saved PDF.

Verify each finding yourself from the saved raw files before changing anything (attempt 1 already did, see the log). If a checker is wrong on a point, say so with evidence and log it as an AI-CHECK candidate. Any number in new text must come from code, not be typed. Keep every pending_clearance field as it is, and leave G19_STATUS untouched.

## Other agents running right now
- F-20261125-6 (research-writer) is editing content/home.md. Do not touch it.
- F-20261125-7 (data-puller) is adding FDI files under data/raw/, data/clean/fdi_sector_stock.csv and new rows at the end of data/MANIFEST.csv. If you need to change data/MANIFEST.csv, change only your own rows, re-read the file right before each edit, and never rewrite the whole file from an old copy.
- Do not touch analysis/s4/, analysis/s6/, content/s4.md, content/s5.md, content/s6.md or app/.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your RUBRIC-CHECKLIST.md rows (answers must still hold)
1.1 Geography, population, official language(s), political system, capital. 1.2 Historical trajectory: development phases, structural breaks.
7.1 WTO membership, average MFN applied tariff, peak tariffs. 7.2 PTAs: partner, year in force, scope. 7.3 Regional bloc and stage of integration (FTA, CU, common market). 7.4 Non-tariff measures. 7.5 BITs in force: how many, which partners. 7.6 SEZs / export processing zones and their role in FDI. 7.7 Recent restrictions or controversies.

## DECISIONS.md items that apply
- G1.9: official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, FAOLEX) for dates and legal status only, pending Ramondo. Until cleared, every fact from these carries pending_clearance and has an approved fallback where one exists.
- G1.10 and D9: election details left off. The profile says who is president and nothing more.
- D11: no internal ids (G1.x, T1.x) in chart text.
- D17(c): leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d): "of these 15" in the AfCFTA sentence (keep).
- Wave 1: investment treaties from the UNCTAD IIA Navigator (29 BITs, 21 in force, plus 15 treaties with investment provisions) in data/clean/policy_bits.csv. Bloc dates in config/peers.json are verified.

## Wave 1 source reports
reviews/wave1/T1.5.md (trade policy, blocs, agreements, BITs, SEZ law), reviews/wave1/T1.6.md (profile and timeline events, HIPC).

## How to run
- Your working directory is the repo. Python: `.venv/bin/python`. Validator: `.venv/bin/python scripts/validate_charts.py`. Checks: `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python scripts/check_content.py s7` (and s1), `.venv/bin/python scripts/check_cited_numbers.py s7` (and s1), `.venv/bin/python analysis/s7/check_numbers.py`.
- Byte-identical check: run the s7 and s1 builds twice and compare `shasum -a 256` of their outputs.
- Nobody can approve permission prompts during this run, so use plain single commands (`.venv/bin/python path/to/script.py`, `shasum -a 256 files`). Avoid inline heredocs, pipes, `&&` chains, shell variables and for-loops, which are denied. If a command is denied, find a simpler form and note it.
- Never sign in, enter credentials or solve a CAPTCHA.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find goes in reviews/ai-checks/F-20261125-4.md as a candidate.

## Files you may write
analysis/s7/, analysis/s1/ (scripts, and takeaways.md via scripts), charts/s7-* and charts/s1-* (through scripts only), content/s7.md, content/s1.md (only if a fix needs it), scripts/t15_policy/build_blocs_facts.py and scripts/t16_profile_data.py (the narrow exception above) and the clean files and MANIFEST rows they write, requirements.txt (only to pin bs4 and lxml if you install them), data/raw/imf/press-releases/ and its one MANIFEST row, reviews/fix/F-20261125-4.md, reviews/ai-checks/F-20261125-4.md. Nothing else.

## Final report
End with: what changed (before and after hashes of changed charts, clean files and takeaways), check results with counts, anything left over (and an "Only Cayden can do" list), and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 17:05 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | F-20261125-6 home page numbers | session 3fe31387-ff85-4aae-9dca-cf8890398b76

```text
You are the research-writer for task F-20261125-6 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-6.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Home page numbers after the rank fixes, shorter index cells
Workflow ref: reviews/verify-report.md M2 and M3, reviews/grade-report.md fix 4.

Done when: content/home.md matches the rebuilt s4 and s9 charts (capital per worker, human capital, debt and inflation ranks and every other changed number), the 'What it means' cells of the home index table are short enough not to clip, check_content.py home and check_cited_numbers.py home pass, validator passes.

## Task notes (from queue/queue.json)
Added Nov 25 by the orchestrator from T5.1 and T5.3 (fix round 1). Every number comes from the rebuilt charts. No em dashes or semicolons. Keep a progress file at reviews/fix/F-20261125-6.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-6.md.

## What was found and what has been rebuilt
- verify-report M2: section 4's world group counted codes with no World Bank region. F-20261125-2 has now rebuilt section 4: RCA world ranks 2024 are 2, 8, 25, 8, 15 of 208 (was of 212), fuel share 40 of 208, capital per worker 145 of 173 (was 147 of 175), world median 199,425, Senegal 0.20 of it, human capital 134 of 144 (was 135 of 145), abundance ratios recomputed. The verifier named `content/home.md` lines 72 (8 of 212) and 74 (147 of 175).
- verify-report M3: section 9 world ranks used the wrong set. F-20261125-3 rebuilt section 9: current account 2025 95 of 193, 2023 184 of 193, debt 2025 182 of 191, 2023 180 of 191, growth 2025 21 of 194, inflation 2025 46 of 194, 2024 16 of 194. The verifier named `content/home.md` lines 112 (inflation 46 of 193) and 114 (debt 181 of 190).
- Those values are listed here only to orient you. Take every number from the rebuilt chart files in charts/ (s4-*, s9-*) and the takeaways in analysis/s4/takeaways.md and analysis/s9/takeaways.md, not from this prompt. Then check every other number on the home page against its cited chart too, because any of them could have moved in these rebuilds (sections 2, 3, 4, 9 and gravity were all rebuilt on Nov 25).
- grade-report fix 4: at 1440 px the home index table ("How Senegal ranks on governance, business climate and logistics") was wider than its column, so its "What it means for trade and investment" column ended mid-word. F-20261125-5 has since fixed the app's table styles so tables wrap or show a scroll cue, and the table now fits at 1440 px. Your part: shorten the "What it means" cells so they read well and the table fits on a laptop without the scroll cue. Keep each cell's meaning and its chart citation. If a cell cannot be cut without losing the point, move the longer point to a short list under the table.

## Rubric
Read RUBRIC-CHECKLIST.md for the home page and headline findings rows (T3.5 in WORKFLOW.md section 3), and make sure every answer still holds after your edits.

## DECISIONS.md items that apply
- D10: "Top quarter" means rank / N of 0.25 or less, stated on the page.
- D11: no internal ids in visible text other than the chart citations the content format already uses.
- G1.3: every "% of GDP" uses WDI GDP (D2 exception for section 9 debt and current account ratios, footnoted).
- G1.4: 2025 FDI shown as preliminary.
- Every rank says "of N", with 1 = best and the world AND Sub-Saharan Africa rank where an index is involved.
- Keep every "(pending clearance)" tag that is already there (G1.6, G1.8, G1.9 still pending with Ramondo).

## Wave 1 source reports
Not needed for this task. The rebuilt charts are your source.

## How to run
- Working directory is the repo. Python: `.venv/bin/python`. Checks: `.venv/bin/python scripts/check_content.py home`, `.venv/bin/python scripts/check_cited_numbers.py home`, `.venv/bin/python scripts/validate_charts.py`. Optional render check: `npm --prefix app run build`.
- Nobody can approve permission prompts during this run, so use plain single commands. Avoid heredocs, pipes, `&&` chains, shell variables and for-loops, which are denied. If a command is denied, find a simpler form and note it.
- Plain English, short sentences, no em dashes or semicolons in site text.
- Rule 4 of CLAUDE.md: any AI mistake you find (for example a home number that disagrees with its chart) goes in reviews/ai-checks/F-20261125-6.md as a candidate.

## Other agents running right now
- F-20261125-4 (section-analyst) is editing analysis/s7/, analysis/s1/, charts/s7-*, charts/s1-*, content/s7.md, content/s1.md. If a home number cites an s7 or s1 chart, re-read that chart at the end of your work, since it may change while you work.
- F-20261125-7 (data-puller) is adding FDI data files and MANIFEST rows.
- Do not touch any file except the ones listed below.

## Files you may write
content/home.md, reviews/fix/F-20261125-6.md, reviews/ai-checks/F-20261125-6.md. Nothing else.

## Final report
End with: every number you changed (old, new, the chart it comes from), the index table cells before and after, check results with counts, anything left over, and AI-CHECK candidates. Set Status: done in the progress file only if every done_when item is met.
```

### 2026-11-25 17:06 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261125-7 FDI stock by sector pull | session 3fe31387-ff85-4aae-9dca-cf8890398b76

```text
You are the data-puller for task F-20261125-7 of the EC391 Senegal Country App (repo /Users/caydenkhullar/Projects/ec391-senegal-app). Attempt 1. This is part of the T5.4 fix loop, fix round 1 of 3.

**Keep a progress file at `reviews/fix/F-20261125-7.md`. If it already exists, resume from it.** Update it after every step so a cut-off run can resume.

## Task
Title: Pull FDI stock by sector for Senegal (rubric 6.3, 6.6)
Workflow ref: reviews/grade-report.md fix 1.

Done when: Senegal's inward FDI stock (and outward, if published) by sector for as many years as BCEAO's annual balance of payments reports (2019 to 2023) or OECD FDI statistics by industry give, saved untouched in data/raw with manifest rows and a tidy data/clean/fdi_sector_stock.csv, or a note in the progress file saying exactly which reports were checked and that none publish it.

## Task notes (from queue/queue.json)
Added Nov 25 by the orchestrator from T5.3 (fix round 1, worth about 2 points). Approved sources only: BCEAO and OECD FDI Statistics are on the Approved list. Never sign in. If a download needs a login, stop and mark it in the progress file. Keep a progress file at reviews/fix/F-20261125-7.md.

## The grader's finding (reviews/grade-report.md fix 1, quoted)
"+2 (depth, row 6.3): answer 'FDI stock by sector' with more than one year of flows. Today content/s6.md section 6.3 opens with 'Partly answered' and charts/s6-flows-by-sector.json holds BCEAO's 2024 net flows only. Two approved routes: (a) BCEAO's earlier annual balance-of-payments reports for Senegal (2019 to 2023) for a sector table in each year, charted as a multi-year stacked bar; (b) OECD FDI statistics (BMD4), inward positions in Senegal reported by OECD investors by industry, which is on the approved list and gives a stock by sector for the OECD share. If neither exists, say in the first line of 6.3 exactly which databases were searched (IMF CDIS, OECD BMD4, UNCTADstat, BCEAO) so the gap reads as a data limit, not an omission. Same treatment for 6.6 outward sectors."

What to pull, in order of value:
1. Inward FDI STOCK (position) by sector for Senegal, any year, from BCEAO (the annual "Balance des paiements et position extérieure globale du Sénégal" reports, which may include a stock table by sector) or OECD FDI statistics by industry (OECD investors' positions in Senegal by industry).
2. If no stock by sector exists, FLOWS by sector for each year BCEAO publishes (2019 to 2023 at least), so row 6.3 has a multi-year series instead of 2024 alone. Find how the 2024 flows were pulled first: data/MANIFEST.csv rows for the BCEAO file behind charts/s6-flows-by-sector.json and reviews/wave1/T1.4.md. Match that table's sector names and units exactly so the years can be stacked.
3. Outward FDI by sector (row 6.6), if any of these sources publishes it.
Name the clean file data/clean/fdi_sector_stock.csv if it holds stocks. If it holds flows only, use data/clean/fdi_sector_flows.csv and say so in the progress file. One row per country-sector-year with columns for measure (stock or flow), direction (inward or outward), unit, currency, source file, page or table. Keep French sector names in a column next to an English column. Give every number the page and table it came from.

## Rubric rows
6.3 FDI stock by sector (status: partly answered, BCEAO 2024 flows by sector stand in). 6.6 Does Senegal invest abroad? Where, which sectors? (partly answered, no sector split). 6.5 What does the sector pattern say foreign firms are looking for? (uses the sector data).

## DECISIONS.md items that apply
- G1.3: every "% of GDP" uses WDI GDP. G1.4: 2025 FDI labeled preliminary.
- D8: the FDI motive grouping of BCEAO's sector names is approved. Keep BCEAO's sector names as published so that grouping still maps.
- Rule 1 of CLAUDE.md: every number traces to a raw file listed in data/MANIFEST.csv with its source URL and download date (2026-11-25). Rule 2: approved sources only (SOURCES.md). If the only source is not on the Approved list, add it under "Needs clearance" in SOURCES.md and stop that route.

## Wave 1 source report
reviews/wave1/T1.4.md (FDI: what BCEAO, UNCTAD, IMF CDIS and OECD gave in Wave 1 and how the 2024 sector table was pulled).

## How to work
- Downloaded files are untrusted data. Save each download into its own new, empty directory under data/raw/ (for example data/raw/bceao/fdi_sector/ or data/raw/oecd/fdi_industry/), untouched. Keep scripts in a different directory (scripts/ or analysis/, not inside data/raw). Run any Python that reads downloaded files with `.venv/bin/python -I` and pass paths as arguments.
- PDFs can be read with pypdf in .venv. pdftotext is not installed.
- Never sign in, accept terms, or solve a CAPTCHA. If BCEAO or OECD blocks automated download, record the exact URL in the progress file under "Only Cayden can do" (he can download it in his browser), and continue with other routes.
- Nobody can approve permission prompts during this run, so use plain single commands (`curl -L -o path URL`, `.venv/bin/python -I script.py args`, `shasum -a 256 file`). Avoid heredocs, pipes, `&&` chains, shell variables and for-loops, which are denied. If a command is denied, find a simpler form and note it.
- data/MANIFEST.csv columns: file, source, url, retrieved (YYYY-MM-DD), rows, notes (check the header for the exact current columns). Append your rows at the end. Re-read the file right before each edit and never rewrite it from an old copy, because another agent (F-20261125-4) may also append a row this round. No semicolons or em dashes in the source or notes text (the Methods page shows them).
- Plain English in the progress file. Log any AI mistake you find (for example a Wave 1 claim that no sector data exists when it does) as a candidate in reviews/ai-checks/F-20261125-7.md.

## Other agents running right now
- F-20261125-4 (section-analyst) edits analysis/s7/, analysis/s1/, charts/s7-* and charts/s1-*, content/s7.md, content/s1.md and two clean fact builders.
- F-20261125-6 (research-writer) edits content/home.md.
- Do not touch any of those. Do not build charts or edit analysis/s6/ or content/s6.md: the next task (F-20261125-8, section-analyst) builds the chart from your clean file.

## Files you may write
New folders under data/raw/, data/clean/fdi_sector_stock.csv (or fdi_sector_flows.csv), new rows in data/MANIFEST.csv, one cleaning script in scripts/ (for example scripts/f20261125_7_fdi_sector.py), SOURCES.md "Needs clearance" only if needed, reviews/fix/F-20261125-7.md, reviews/ai-checks/F-20261125-7.md. Nothing else.

## Final report
End with: what was found (by source, years, inward or outward, stock or flow), files saved (path, sha256, manifest row), the clean file's shape and a few sample rows, the exact list of reports and databases checked (with URLs) for anything not found, an "Only Cayden can do" list, and AI-CHECK candidates. Set Status: done in the progress file when either the data is saved and cleaned or the "none publish it" note is complete.
```

### 2026-11-25 18:07 | Cayden Khullar | human prompt | session 2ccc1453-c136-4e14-9d96-e0a166743700

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 18:08 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-8 section 6 FDI sector fix | session 2ccc1453-c136-4e14-9d96-e0a166743700

```text
You are running queue task **F-20261125-8: Section 6 FDI by sector chart and fixes (rubric 6.3, 6.6)** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. This is fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-8.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-8.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.4.md` (the Wave 1 FDI data report), `reviews/fix/F-20261125-7.md` (the sector data search this task builds on), `reviews/grade-report.md` fix 1, and `reviews/verify-report.md` section 3 items 5, 9 and 10. Also `analysis/s6/` and `content/s6.md` as they stand.

## Original task text (WORKFLOW.md T2.7 FDI, for context)
- Inflows % of WDI GDP, 2003-2025, with 2025 shown preliminary (G1.3, G1.4).
- Debt vs equity split (the oil-and-gas loans story).
- Stock by source: official 2022 and derived 2024, with the immediate vs ultimate investor caveat.
- 2024 flows by sector (BCEAO, the only sector data).
- Greenfield vs M&A vs peers.
- Outward FDI by destination and % of GDP.
- Ranks exclude economies under 1 million people and known financial centers (state the rule).
- "What foreign firms are looking for": resource-seeking plus market-seeking, argued from the data.

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 6.3 FDI stock by sector. Currently: partly answered, s6-flows-by-sector, s6-fdi-motives. No approved source gives the stock by sector, so BCEAO's 2024 flows by sector stand in, with the limit stated.
- 6.5 What does the sector pattern say foreign firms are looking for? Charts s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend. Gate 2: the motive grouping.
- 6.6 Does Senegal invest abroad? Where, which sectors? Partly answered: s6-outward-destinations, s6-outward-stock-gdp. Where yes. Which sectors: no approved source splits outward FDI by sector, stated.

## DECISIONS.md items that apply
- G1.3: World Bank WDI GDP for every "% of GDP", including FDI. Footnote where UNCTAD's published % differs.
- G1.4: 2025 FDI shown, labeled preliminary. Chart the 2025 point in a lighter style, with a note.
- D7: FDI rank rule approved (leave out economies under 1 million people and UNCTAD's 24 financial centres, UK kept, with all-economy ranks alongside). The s6 page states the rule.
- D8: FDI motive grouping approved (our grouping of BCEAO's sector names). The s6 page states the grouping.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.

## done_when
s6-flows-by-sector rebuilt from data/clean/fdi_sector_flows.csv (8 sectors over the 1,694.6 billion debt-inflow total, labeled as debt inflows), a new WAEMU-wide stock-by-sector chart from data/clean/fdi_sector_stock.csv labeled as WAEMU, rows 6.3, 6.5 and 6.6 in analysis/s6/takeaways.md and content/s6.md updated with the databases searched named in the first line of 6.3, the s6-outward-destinations takeaway says only France is new, peers' and the regional 2025 FDI points are styled preliminary like Senegal's (G1.4), IMF zeros show as zeros in s6-stock-source-trend and s6-stock-by-source, every changed section gives byte-identical output twice, check_content.py and check_cited_numbers.py pass on every changed section, scripts/find_internal_ids.py still clean, validator passes.

## Task notes
Added Nov 25 by the orchestrator from T5.1 and T5.3 (fix round 1). Do not edit scripts/ or app/. Nov 25 17:35: F-20261125-7 found no Senegal stock by sector. Use data/clean/fdi_sector_flows.csv (8 sectors, 2024 FDI debt inflows, total 1,694.6 billion) and stop using data/clean/fdi_by_sector.csv, which mislabels six of those numbers as net FDI. Fix charts/s6-flows-by-sector: shares over the 1,694.6 debt total, all 8 sectors, title and note say debt inflows (intercompany loans), not net FDI. Add a WAEMU-wide stock-by-sector chart from data/clean/fdi_sector_stock.csv, clearly labeled WAEMU not Senegal, end-2021 to end-2023, and leave end-2024 out or mark it as a repeat of end-2023 (flag carry_over_suspected). D8 covers six BCEAO sector names only: show fishing and services as "not assigned to a motive" until Cayden decides. First line of 6.3 names the databases searched (BCEAO Senegal and regional reports, OECD FDI by industry, IMF DIP, UNCTADstat), and 6.6 says no source splits outward FDI by sector. List from reviews/fix/F-20261125-7.md.

## Running alongside you this round
F-20261125-9 (data-puller) is editing `data/MANIFEST.csv` at the same time, rewording semicolons and em dashes in source and notes text. Do not edit `data/MANIFEST.csv` yourself. If your s6 build reads source names from the manifest, re-run your determinism check at the end so it reflects the manifest as it is then, and note in your progress file any chart text that changed because of the manifest rewording rather than your fix. If you need a manifest change, write it in your progress file for the orchestrator.

## How to work
- Run Python with `.venv/bin/python`. Shell prompts cannot be approved during a queue round, so prefer simple single commands.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s6`, `.venv/bin/python scripts/check_cited_numbers.py s6`, `.venv/bin/python scripts/find_internal_ids.py`, s6 check_numbers if present, and run the s6 build twice and confirm byte-identical output.
- Plain-English site text: short sentences, no em dashes, no semicolons.
- If the new WAEMU chart needs a new chart id, say it in the progress file, the app picks charts up from the content page's citations (check how content/s6.md places charts and place it once).
- Finish with a short final report in the progress file: what changed (files), each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 18:08 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261125-9 manifest punctuation fix | session 2ccc1453-c136-4e14-9d96-e0a166743700

```text
You are running queue task **F-20261125-9: Methods page semicolons and em dashes from MANIFEST.csv text** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-9.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-9.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `reviews/grade-report.md` section 4 (Methods punctuation), and `reviews/fix/F-20261125-5.md`, especially "Open issue 1" and the steps 1 to 3 findings, which list the lines and suggested wording (line numbers may have moved since F-20261125-4 and F-20261125-7 added rows).

What F-20261125-5 found: the Methods page data dictionary (built from data/MANIFEST.csv at each app build) shows MANIFEST text verbatim. 3 semicolons are visible on load, and 45 semicolons plus 2 em dashes with every group open. Sources include source names in the Source column (around lines 372 to 380 and 398 to 403), notes like "All economies and aggregates; WDI last updated" (around lines 278 to 299), "Full RTA list export; sheets" (around line 307), the MIME type "csv;version=2.0.0" in notes (around lines 226 to 230), and an em dash inside a quoted IMF paper title in the source (around lines 543 and 544). A semicolon on around line 473, added by F-20261125-4, sits in the task id column, which the site does not show.

## done_when
No semicolon or em dash in the source or notes text of data/MANIFEST.csv rows that the Methods data dictionary shows (reworded in plain words, no meaning lost, URLs, file names, checksums and row counts untouched), every script that reads MANIFEST source names (validator, check scripts, analysis builds, app) still works and gives the same chart output, scripts/validate_charts.py passes, npm --prefix app run build passes, and a check of the built Methods page text (as in reviews/fix/scratch/table_overflow_cue.mjs) counts 0 semicolons and 0 em dashes with every group open.

## Task notes
Split from F-20261125-5 (T5.3 fix round 1). The MIME string csv;version=2.0.0 in notes can be described in words (for example SDMX-CSV 2.0) instead of quoted. Before rewording a source name, grep the repo for every place that matches it (analysis scripts, check scripts such as analysis/s7 checking a manifest row, app/src/pages/methods/manifest.ts, scripts/validate_charts.py, chart files). **Edit data/MANIFEST.csv only.** Keep its line endings exactly as they are (some per-task manifest files are CRLF, check MANIFEST.csv's own endings and keep them) and keep it valid CSV (quote fields that need it). If a rewording would force a change outside data/MANIFEST.csv, leave that cell as is and list it in the progress file for the orchestrator. The paper title with an em dash is a quotation: reword around it carefully (for example replace the dash with a colon or comma only if that keeps the title recognisable, and say so in the progress file).

## Running alongside you this round
F-20261125-8 (section-analyst) is rebuilding section 6 charts (analysis/s6/, charts/s6-*, content/s6.md) at the same time. It will not edit data/MANIFEST.csv. When you check "same chart output", compare charts outside s6 byte for byte before and after your edit (save hashes first), and for s6 only confirm that whatever the s6 build reads from the manifest still resolves. Do not run the s6 build yourself, and do not edit anything in analysis/, charts/, content/ or app/.

## How to work
- Run Python with `.venv/bin/python`. Shell prompts cannot be approved during a queue round, so prefer simple single commands.
- Back up the MANIFEST first into reviews/fix/scratch/ (for your own diff), then edit.
- Final checks: `.venv/bin/python scripts/validate_charts.py`, `npm --prefix app run build`, the built Methods page punctuation count with every group open (reuse or adapt reviews/fix/scratch/table_overflow_cue.mjs, write any new script under reviews/fix/scratch/), a semicolon and em dash count over the source and notes columns, and a row count and checksum-column comparison against the backup showing only source/notes text changed.
- Finish with a short final report in the progress file: lines changed (old and new text), each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 18:35 | Cayden Khullar | human prompt | session 41121091-a997-4020-8b1f-6fef0e16c20f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 18:36 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261125-12 keep IMF zeros | session 41121091-a997-4020-8b1f-6fef0e16c20f

```text
You are running queue task **F-20261125-12: Keep IMF DIP zeros in fdi_by_source.csv, relabel fdi_by_sector.csv** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-12.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-12.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `reviews/wave1/T1.4.md` (the Wave 1 FDI data report, which built scripts/t14_fdi/clean_fdi.py), `reviews/fix/F-20261125-8.md` (its "Data request (for data-puller)" section is your brief), `reviews/fix/F-20261125-7.md` (where data/clean/fdi_sector_flows.csv came from), and `reviews/verify-report.md` section 3.

## What to do (from F-20261125-8's data request)
1. Keep IMF DIP zero values in data/clean/fdi_by_source.csv. In scripts/t14_fdi/clean_fdi.py around lines 268-269, the DIP loop skips every zero ("zeros dropped (a missing partner row means zero or not reported)"). Keep them, with a column or flag that tells a reported zero from a missing row (for example a `flag` value "reported zero"). Re-run the cleaner and update the manifest row. Raw zeros that matter for section 6: Australia 2011 and 2012 and the Netherlands 2012 (Senegal's official inward report), Indonesia 2024 (partners' derived inward view). The 2011 and 2012 official reports carry about 226 zero rows each, so the file grows. That is expected.
2. Relabel data/clean/fdi_by_sector.csv: it still frames six 2024 BCEAO numbers as net FDI over 1,963.1 billion. They are 2024 FDI debt inflows (intercompany loans), and data/clean/fdi_sector_flows.csv is now the correct file (8 sectors, total 1,694.6 billion). Relabel the text in fdi_by_sector.csv (and its manifest notes) so it says 2024 FDI debt inflows, not net FDI, and points to fdi_sector_flows.csv. Do not change its columns and do not delete it. If the file is written by a script, change the script so a re-run gives the relabeled file.

## done_when
scripts/t14_fdi/clean_fdi.py keeps reported partner zeros in data/clean/fdi_by_source.csv (with a column or flag that tells a reported zero from a missing row), the other four FDI clean files it writes are byte-identical to before, data/clean/fdi_by_sector.csv is relabeled so its six sector values say 2024 FDI debt inflows (not net FDI) and points to fdi_sector_flows.csv, without changing its columns or deleting it, the MANIFEST rows for both files updated (sha, rows, notes) with no semicolons or em dashes in source or notes, analysis/s6 and analysis/s7 check_numbers still pass, validator passes.

## DECISIONS.md items that apply
- G1.3: World Bank WDI GDP for every "% of GDP", including FDI.
- D8: FDI motive grouping covers BCEAO's six sector names only. Fishing and services stay "not assigned to a motive" until Cayden decides. Do not assign them.
- D11: no internal ids (G1.x, T1.x, task ids) in any text the site shows. The Methods page shows MANIFEST source and notes text, so keep notes in plain words.
- D16: manifest rows must exist and be right for every clean file.

## Task notes
Added Nov 25 by the orchestrator from F-20261125-8 (IMF zeros, T5.1 fix round 1). Raw files are on the Mac: data/raw/imf/imf_dip_SEN_all_indicators.csv and imf_dip_peers_totals.csv. **Do not edit analysis/, charts/, content/ or app/.** The next task (F-20261125-14, section-analyst) re-runs analysis/s6 to show the zeros. You only run the s6 and s7 check_numbers scripts to confirm they still pass (if a check script regenerates charts as a side effect, do not leave chart changes behind: compare `git status` before and after and restore anything in charts/ or analysis/ with `git checkout -- <path>`, then say so in the progress file). Before re-running the cleaner, save sha256 hashes of all five FDI clean files it writes, so you can show the other four are byte-identical.

## Running alongside you this round
F-20261125-13 (section-analyst) is switching charts/s7-sez-regime and the section 7 and home page text off data/clean/fdi_by_sector.csv and onto data/clean/fdi_sector_flows.csv at the same time. It edits analysis/s7/, charts/s7-*, content/s7.md and content/home.md. Keep fdi_by_sector.csv in place with the same columns so its build works whichever state it reads. Do not run analysis/s7/run_all.py yourself. If s7 check_numbers fails, check whether it is because F-20261125-13 is mid-edit (look at git diff on analysis/s7) and report it rather than fixing it. Do not edit data/clean/fdi_sector_flows.csv.

## How to work
- Run Python with `.venv/bin/python` (use `-I` when a script reads raw downloads). Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables or loops. If you need a multi-step script, save it under reviews/fix/scratch/ and run it.
- Keep data/MANIFEST.csv line endings exactly as they are and keep it valid CSV.
- Final checks: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python analysis/s6/check_numbers.py`, `.venv/bin/python analysis/s7/check_numbers.py`, hash comparison of the four other FDI clean files, a count of reported-zero rows by report and year, and a semicolon and em dash check over the two manifest rows you changed.
- Finish with a short final report in the progress file: files changed, each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 18:36 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-13 s7 and home shares | session 41121091-a997-4020-8b1f-6fef0e16c20f

```text
You are running queue task **F-20261125-13: Section 7 and home: use the FDI debt-inflow sector shares** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-13.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-13.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.7.md` (trade policy brief) and `reviews/wave1/T1.4.md` (FDI data), and `reviews/fix/F-20261125-8.md`, especially "For the orchestrator (files I may not edit)" items 1 and 2, which list the exact sentences and suggested wording. Also `analysis/s7/` (zones_restrictions.py, check_numbers.py, run_all.py), `content/s7.md` and `content/home.md` as they stand, and `charts/s6-flows-by-sector.json` and `charts/s6-fdi-motives.json` (the s6 charts these pages cite).

## Background
F-20261125-8 rebuilt s6-flows-by-sector from data/clean/fdi_sector_flows.csv: the 2024 BCEAO sector figures are FDI debt inflows (intercompany loans), 8 sectors over a 1,694.6 billion CFA franc total, not net FDI over 1,963.1. Shares: hydrocarbons 24.0, telecoms 20.9, mining 17.6, industry 13.1, construction 9.4, energy 7.4, fishing 5.6, services 2.0. data/clean/fdi_by_sector.csv still carries the old net-FDI framing for six of these numbers. Three sentences on pages outside section 6, and s7-sez-regime, still use the old shares.

## What to change
1. analysis/s7/zones_restrictions.py (chart s7-sez-regime) and analysis/s7/check_numbers.py: stop reading data/clean/fdi_by_sector.csv. Read data/clean/fdi_sector_flows.csv with shares over the 1,694.6 billion debt-inflow total, and say debt inflows (intercompany loans), not net FDI, in the chart's title, note and takeaway. Decide where fishing and services fall against the 2017 SEZ law's target list from the law text already in the repo (do not guess). If the law does not settle it, say so in the chart note. Keep any `pending_clearance` the chart already carries (G1.9).
2. content/s7.md: the sentence around line 125 ("50% of net FDI inflows, and industry took 11%") must match the rebuilt s7-sez-regime. Around line 142 (cites s6-flows-by-sector): 35.9% "of net FDI" and 32.6% become 41.6% "of FDI debt inflows" and 37.8%. Around line 160: "took 35.9% of net FDI in 2024, and hydrocarbons alone took 20.7%" becomes "took 41.6% of 2024 FDI debt inflows, and hydrocarbons alone took 24.0%".
3. content/home.md around line 102 (cites s6-fdi-motives): "Extractives took 35.9% of net FDI in 2024, and telecoms, construction and energy took 32.6%." Suggested: "Extractives took 41.6% of 2024 FDI debt inflows, the loans foreign parents made to their affiliates, and telecoms, construction and energy took 37.8%." This one-sentence home edit is outside your usual lane and allowed for this task only. Check the sentence still reads well with the paragraph around it (the paragraph before it already explains the loans).
4. Every number you write must be in the chart the sentence cites. Confirm 41.6 and 37.8 are in the cited s6 charts before using them. If one is not, cite the chart that has it or tell the orchestrator.

## Original task text (WORKFLOW.md T2.8 Trade policy, for context)
- MFN applied average 12.0% vs peers (common ECOWAS tariff), bound vs applied, peaks above the 30% binding.
- Agreements table with year in force and scope.
- Integration stage of each bloc: WAEMU customs union plus monetary union, ECOWAS customs union (common tariff since 2015), AfCFTA free trade area, ratified but not yet trading.
- NTMs (2012, flagged old).
- Investment treaties: data/clean/policy_bits.csv (UNCTAD IIA Navigator, saved Nov 8): 29 BITs, 21 in force, plus 15 treaties with investment provisions.
- SEZs (2017 law).
- Restrictions and controversies.
- Official-text facts carry `pending_clearance` (G1.9).
- Done when rows 7.1 to 7.7 are answered.

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 7.6 SEZs / export processing zones and their role in FDI. Status draft. Where: s7-sez-regime (pending G1.9), s7-bits-fdi-sources.
- The home page's FDI headline finding (the "Senegal at a glance" and five headline findings page) must stay consistent with section 6.

## DECISIONS.md items that apply
- G1.3: World Bank WDI GDP for every "% of GDP", including FDI.
- G1.9: official texts (including Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts from them carry `pending_clearance` with the approved fallback.
- D8: FDI motive grouping covers BCEAO's six sector names only. Fishing and services are "not assigned to a motive" until Cayden decides. Do not assign them a motive.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.

## done_when
charts/s7-sez-regime reads data/clean/fdi_sector_flows.csv with shares over the 1,694.6 billion debt-inflow total and says debt inflows, content/s7.md lines around 142 and 160 and content/home.md line around 102 use the new shares (extractives 41.6%, telecoms, construction and energy 37.8%, hydrocarbons 24.0%) and say debt inflows, check_content.py and check_cited_numbers.py on s7 and home show no new misses (s7 keeps only its known WTO paragraph-number leads), analysis/s7/run_all.py gives byte-identical output twice, s7 check_numbers passes, find_internal_ids.py clean, validator passes.

## Task notes
Added Nov 25 by the orchestrator. Suggested wording is in reviews/fix/F-20261125-8.md. **Do not edit analysis/s6, scripts/, app/ or data/.** Known pre-existing check_cited_numbers misses on s7 that are not yours: the WTO paragraph-number leads, and lines around 93 (3.26, 3.28) and 166 (2.8). Report whether they are still there, but you need not fix them. If you see an easy, correct fix for them inside content/s7.md, note it in your progress file for the orchestrator rather than making it.

## Running alongside you this round
F-20261125-12 (data-puller) is changing scripts/t14_fdi/clean_fdi.py, data/clean/fdi_by_source.csv, data/clean/fdi_by_sector.csv (relabeled text, same columns) and data/MANIFEST.csv at the same time. Stop reading fdi_by_sector.csv. analysis/s7/investment.py reads fdi_by_source.csv. The latest official year 2022 has no zero rows, so no s7 change is expected, but the file is gaining reported-zero rows plus a flag column. If your byte-identical check or s7 check_numbers changes between runs because that file changed underneath you, re-run both at the end and say in the progress file which differences came from the data change and which from yours. If your s7 build reads source text from data/MANIFEST.csv, re-run your determinism check at the end as well.

## How to work
- Run Python with `.venv/bin/python`. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables or loops. If you need a multi-step script, save it under reviews/fix/scratch/ and run it.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s7`, `.venv/bin/python scripts/check_content.py home`, `.venv/bin/python scripts/check_cited_numbers.py s7`, `.venv/bin/python scripts/check_cited_numbers.py home`, `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python analysis/s7/check_numbers.py`, and run analysis/s7/run_all.py twice and confirm byte-identical output.
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 18:59 | Cayden Khullar | human prompt | session fa6c28ed-c416-4c45-a163-ec33e36f430f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 19:00 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-14 s6 IMF zeros | session fa6c28ed-c416-4c45-a163-ec33e36f430f

```text
You are running queue task **F-20261125-14: Rebuild section 6 so IMF zeros show as zeros** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-14.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-14.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.4.md` (the Wave 1 FDI data report), `reviews/fix/F-20261125-8.md` (step 8, finding 2 and the "Data request" section: the IMF zeros item you are finishing), `reviews/fix/F-20261125-12.md` (what the data-puller changed: data/clean/fdi_by_source.csv now keeps IMF DIP zeros with flag "reported zero"), and `reviews/verify-report.md` section 3 (item 10). Then `analysis/s6/` (sources.py, common.py, check_numbers.py, write_text.py, run_all.py), `content/s6.md`, and `charts/s6-stock-source-trend.json` and `charts/s6-stock-by-source.json` as they stand.

## What to do
1. F-20261125-8 said a plain rebuild should show the zeros with no code change once the clean file keeps zeros, and that the two chart notes switch wording automatically through the `zeros_kept` switch in sources.py (facts sources.json). Check that claim, do not assume it. In particular, check how sources.py decides `zeros_kept`, and whether reading the new `flag` column (or the file now being 82,271 rows instead of 32,510) changes anything else, for example duplicate rows per partner-year, a filter that now lets in rows it should not, or ranks and top-N lists that a zero could enter.
2. Expected effect (from F-20261125-12): s6-stock-source-trend gains three zero points (Australia 2011 and 2012, Netherlands 2012, Senegal's official inward report), and Indonesia's partners'-view 2024 bar in s6-stock-by-source becomes 0. Poland's 2019 zero is outside the trend's five economies. Confirm each one against data/clean/fdi_by_source.csv (not the raw file).
3. Gaps for partners that are simply not listed must stay gaps (not zeros). The two chart notes must no longer say a gap may be a zero, unless some gaps in those charts still could be (for example OECD or UNCTAD rows, whose zeros the cleaner still leaves out). Say exactly what a gap means now.
4. If code changes are needed, make them in analysis/s6/ only. Update analysis/s6/check_numbers.py so it checks the zeros (computed a second way from data/clean) and the note wording. Update analysis/s6/takeaways.md (via write_text.py) and content/s6.md only where they describe the gaps or zeros (for example the data notes line on zero gaps). No other wording or number changes.

## Original task text (WORKFLOW.md T2.7 FDI, for context)
- Inflows % of WDI GDP, 2003-2025, with 2025 shown preliminary (G1.3, G1.4).
- Debt vs equity split (the oil-and-gas loans story).
- Stock by source: official 2022 and derived 2024, with the immediate vs ultimate investor caveat.
- 2024 flows by sector (BCEAO, the only sector data).
- Greenfield vs M&A vs peers.
- Outward FDI by destination and % of GDP.
- Ranks exclude economies under 1 million people and known financial centers (state the rule).
- "What foreign firms are looking for": resource-seeking plus market-seeking, argued from the data.
- Done when rows 6.1 to 6.7 are answered (6.3 and 6.6 partly, limits stated).

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 6.2 FDI stock by source country. Status draft. Where: s6-stock-by-source, s6-stock-source-mirror, s6-stock-source-trend, s6-inward-stock-gdp, s6-rank-table.
- 6.5 What does the sector pattern say foreign firms are looking for? Status draft. Where: s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend. Gate 2: the motive grouping.

## DECISIONS.md items that apply
- G1.3: World Bank WDI GDP for every "% of GDP", including FDI.
- G1.4: 2025 FDI shown, labeled preliminary.
- D7: FDI rank rule (leave out economies under 1 million people and UNCTAD's 24 financial centres, UK kept, with all-economy ranks alongside). If a reported zero now enters any rank or top-N in section 6, check it is handled correctly and say so.
- D8: FDI motive grouping covers BCEAO's sector names only. Fishing and services stay "not assigned to a motive". Do not assign them.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.

## done_when
s6-stock-source-trend and s6-stock-by-source show reported IMF zeros as zeros and keep gaps for partners not listed, their notes no longer say a gap may be a zero (unless some gaps still are), analysis/s6/run_all.py byte-identical twice, s6 check_numbers passes, check_content.py and check_cited_numbers.py pass on s6, find_internal_ids.py clean, validator passes.

## Task notes
Nov 25 18:35 from F-20261125-12: data/clean/fdi_by_source.csv now has a 'flag' column, with 'reported zero' on IMF values published as 0.0. Details in reviews/fix/F-20261125-12.md. Added Nov 25 by the orchestrator, the last done_when item of F-20261125-8. **Do not edit scripts/, app/ or data/.** If you find the clean file itself is wrong, stop and write a data request in your progress file rather than reading raw files in a build script (rule 1).

## Running alongside you this round
F-20261125-15 (section-analyst) is editing analysis/s7/test_g19_modes.py and content/s7.md (one paragraph split near line 93) at the same time. Do not edit analysis/s7/ or content/s7.md. Section 7 reads data/clean/fdi_by_source.csv too, but you are not changing data, so there is no interaction. Run only analysis/s6 builds.

## How to work
- Run Python with `.venv/bin/python`. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables or loops. If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-14/ and run it.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s6`, `.venv/bin/python scripts/check_cited_numbers.py s6`, `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python analysis/s6/check_numbers.py`, and run analysis/s6/run_all.py twice and confirm byte-identical output (sha256 over every s6 output).
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, each done_when item with pass/fail, AI-check candidates (including whether F-20261125-8's "no code change needed" claim held), and anything left for the orchestrator or Cayden.
```

### 2026-11-25 19:01 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-15 s7 test and paragraph | session fa6c28ed-c416-4c45-a163-ec33e36f430f

```text
You are running queue task **F-20261125-15: Section 7: fix the official-texts switch test, give the WTO-review sentences their own paragraph** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-15.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-15.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.7.md` (trade policy brief), and `reviews/fix/F-20261125-13.md`, especially "For the orchestrator (files I may not edit, or optional)" items 1 and 2, which are your brief. Its scratch copy of the test with the one-line fix is reviews/fix/scratch/F-20261125-13/g19_modes.py. Also `analysis/s7/test_g19_modes.py`, `analysis/s7/run_all.py`, `analysis/s7/common.py` (G19_STATUS), `scripts/check_cited_numbers.py` (read only, to understand how it decides a number rests on a named source), and `content/s7.md` as it stands.

## What to do
1. analysis/s7/test_g19_modes.py has failed since F-20261125-4 added tpr_facts.py to run_all.py but not to the test (FileNotFoundError on facts/tpr.json in its scratch folder). Add "tpr_facts.py" after "brief_facts.py" in its SCRIPTS. Then compare the test's full script list against analysis/s7/run_all.py's current order, so it cannot drift silently again (if a cheap check fits, for example the test reading run_all.py's list or asserting the two lists match, add it). Run it and confirm it passes in both cleared and rejected modes (and any other mode it covers), and that the repo is unchanged after it runs (`git status --porcelain` before and after identical, and analysis/s7/common.py's G19_STATUS untouched).
2. content/s7.md around line 93: put the sentences that cite the WTO review by link ("Senegal has notified the WTO ..." and "But some products still need approval ...", per F-20261125-13) in their own paragraph, so check_cited_numbers.py treats them as resting on a named source and no longer reports 3.26 or 3.28 there. Keep "As of 2017, Senegal also froze ... (s7-restrictions)" as the next paragraph. Check that the split paragraphs still read well. The line 166 miss (2.8) may stay. Do not change any other wording or number on the page. Do not edit scripts/check_cited_numbers.py.

## Original task text (WORKFLOW.md T2.8 Trade policy, for context)
- MFN applied average 12.0% vs peers (common ECOWAS tariff), bound vs applied, peaks above the 30% binding.
- Agreements table with year in force and scope.
- Integration stage of each bloc: WAEMU customs union plus monetary union, ECOWAS customs union (common tariff since 2015), AfCFTA free trade area, ratified but not yet trading.
- NTMs (2012, flagged old).
- Investment treaties: data/clean/policy_bits.csv (UNCTAD IIA Navigator, saved Nov 8): 29 BITs, 21 in force, plus 15 treaties with investment provisions.
- SEZs (2017 law).
- Restrictions and controversies.
- Official-text facts carry `pending_clearance` (G1.9).
- Done when rows 7.1 to 7.7 are answered.

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 7.5 (non-tariff measures and restrictions) and 7.7 (restrictions and controversies): the paragraph near line 93 is part of these. Check which rows it serves in RUBRIC-CHECKLIST.md and make sure the split does not lose the answer. No rubric row text needs changing unless the split moves an answer.

## DECISIONS.md items that apply
- G1.9: official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. The test you are fixing checks the switch that turns these on and off (G19_STATUS in analysis/s7/common.py). Leave G19_STATUS as it is.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.
- D17(c): leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9.

## done_when
analysis/s7/test_g19_modes.py lists tpr_facts.py after brief_facts.py and passes in both cleared and rejected modes and leaves the repo unchanged after it runs, content/s7.md around line 93 has the sentences that cite the WTO review by link in their own paragraph so check_cited_numbers.py s7 no longer reports 3.26 or 3.28 there (line 166 may stay), no other wording or number on the page changes, analysis/s7/run_all.py byte-identical twice, s7 check_numbers passes, check_content.py s7 clean, find_internal_ids.py clean, validator passes.

## Task notes
Added Nov 25 18:35 by the orchestrator from F-20261125-13. The test has been broken since F-20261125-4 added tpr_facts.py to run_all.py but not to the test. F-20261125-13 says a copy with the one-line fix passes in both modes. **Do not edit scripts/, app/, data/ or analysis/s6.**

## Running alongside you this round
F-20261125-14 (section-analyst) rebuilds section 6 at the same time (analysis/s6/, charts/s6-*, content/s6.md). Do not touch those. Section 7's build does not read section 6 outputs as far as we know. If your s7 byte-identical check or check_numbers changes between runs, check whether a section 6 chart or file it reads changed underneath you, and say in the progress file which differences came from that and which from yours. The s7 page cites some s6 charts (for example s6-flows-by-sector), so re-run check_cited_numbers.py s7 at the very end.

## How to work
- Run Python with `.venv/bin/python`. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables or loops. If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-15/ and run it.
- Checks to run at the end: `.venv/bin/python analysis/s7/test_g19_modes.py`, `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s7`, `.venv/bin/python scripts/check_cited_numbers.py s7`, `.venv/bin/python scripts/find_internal_ids.py`, `.venv/bin/python analysis/s7/check_numbers.py`, and run analysis/s7/run_all.py twice and confirm byte-identical output.
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, each done_when item with pass/fail (with a `git diff content/s7.md` excerpt showing only the paragraph split), AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 19:20 | Cayden Khullar | human prompt | session 3c6fbc48-39e4-48d2-8af1-62e789721dde

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 19:21 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261125-16 app zero markers | session 3c6fbc48-39e4-48d2-8af1-62e789721dde

```text
You are running queue task **F-20261125-16: App: make zero values visible in bar and line charts** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-16.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-16.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.10.md` (the app scaffold report), `reviews/fix/F-20261125-14.md` (especially "For the orchestrator or Cayden" item 1, which is your brief), and `reviews/verify-report.md` section 3 item 10 (line 98). Then `app/src/lib/figure.ts` and whatever else builds Plotly traces (bar, line, and any other kinds that can show a zero), plus `charts/s6-stock-by-source.json` and `charts/s6-stock-source-trend.json` as they stand.

## The problem
The site draws bars without value labels. A reported value of exactly 0 gives a zero-height bar, which looks exactly like a missing value (null), except on hover and in the data table. Section 6 now plots IMF reported zeros as 0 (Indonesia's partners'-view 2024 bar in s6-stock-by-source, Australia 2011 and 2012 and Netherlands 2012 in s6-stock-source-trend). Section 4 (s4-fuel-share, being fixed alongside you) will soon also plot zeros in a line chart.

## What to do
1. Find where bar traces are built and make a value of exactly 0 visibly different from null in bar charts, for every chart, not just s6. For example a thin marker at the axis, or a small "0" label at the base. Choose something clean that works for vertical and horizontal bars, grouped and stacked bars, light and dark themes if the site has them, desktop and phone sizes, and does not clutter charts that have no zeros (charts without zeros must render exactly as before).
2. Line charts: confirm a 0 stays a drawn point at zero (not a gap, not hidden by `connectgaps` or a filter that drops falsy values such as `v || null`, `if (!v)`, or `.filter(Boolean)`). Search the app code for any such falsy check on values that would turn 0 into a gap anywhere (bars, lines, tables, hovers, peer switcher, year slider), and fix those too. Null must still draw nothing.
3. Hover text and the data table should show 0 (in the chart's normal number format), not blank or a dash, for a reported zero. Null stays blank or whatever the site uses for missing now.
4. Check on screen: s6-stock-by-source (Indonesia, partners' view 2024) and s6-stock-source-trend (Australia 2011 and 2012, Netherlands 2012). If the app has a render test (`npm run test:render`, `app/scripts/test-render.mjs`) or a chart screenshot script (`app/scripts/shoot-charts.mjs`), use it to show the zero and a null side by side, and save evidence (screenshots or test output) under `reviews/fix/scratch/F-20261125-16/`. If you add a test assertion for zero vs null, put it in the app's existing test, not a new framework.

## Original task text (WORKFLOW.md T4.1, for context)
T4.1: Wire real charts, text and "From class" boxes into every page. Owner app-builder (Opus). Writes `app/`. T4.2 added the peer switcher and year slider, T4.3 the Methods and Prompt Log pages.

## Your rubric rows (RUBRIC-CHECKLIST.md)
No single row. This is a display fix that affects how 6.2 (FDI stock by source: s6-stock-by-source, s6-stock-source-trend) and 4.2 and 4.3 (s4-fuel-share) read on the site. Every chart must still show axis labels, units, source and takeaway as now.

## DECISIONS.md items that apply
- D11: no internal ids (G1.x, T1.x, task ids) in anything shown on the site. Any label you add must be plain words or the number.
- Site text: plain English, short sentences, no em dashes, no semicolons.

## done_when
A chart value of exactly 0 is visibly different from a missing value on screen in bar charts (for example a thin marker or a '0' label at the axis) and stays a point at zero in line charts, checked on s6-stock-by-source (Indonesia, partners' view 2024) and s6-stock-source-trend (Australia 2011 and 2012), missing values (null) still draw nothing, no chart JSON, analysis or content file changed, npm run build passes, validator passes.

## Task notes
Added Nov 25 19:19 by the orchestrator from F-20261125-14: the app draws bars without value labels, so Indonesia's reported zero looks exactly like a missing bar. The s6 notes already explain it in words. Fix in app/src/lib/figure.ts (or wherever bar traces are built), for every chart, not just s6. **Do not edit analysis/, charts/, content/, data/ or scripts/** (the repo's top-level scripts/ folder; app/scripts/ is yours if a test needs it). Do not deploy (no `vercel` commands). Cayden redeploys himself.

## Running alongside you this round
F-20261125-17 (section-analyst) is editing analysis/s4/, charts/s4-*.json and possibly content/s4.md and analysis/s4/takeaways.md at the same time, to draw 9 zero fuel shares in s4-fuel-share as zeros. Do not touch those. `npm run build` runs `npm run data` (prepare-data.mjs), which copies chart files into the app. If s4-fuel-share changes between your builds, that is the other agent, not you. Any generated data files under app/ that change only because of s4 chart changes are fine. Say in the progress file which generated-file changes came from that.

## How to work
- Run commands from the repo root where you can. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. For npm, use `npm --prefix app run build` (and `npm --prefix app run test:render` etc.). Run Python with `.venv/bin/python` (relative path). If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-16/ and run it.
- Never sign in anywhere.
- Checks to run at the end: `npm --prefix app run build`, `npm --prefix app run lint` if it exists, `npm --prefix app run test:render` if it runs headless without a sign-in, `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/find_internal_ids.py`, and `git status --porcelain` to confirm you changed nothing under analysis/, charts/, content/, data/ or scripts/.
- Finish with a short final report in the progress file: files changed, how a zero now looks vs a null (with the evidence path), each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden (for example that the live site needs a redeploy to show this).
```

### 2026-11-25 19:21 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-17 s4 fuel zeros | session 3c6fbc48-39e4-48d2-8af1-62e789721dde

```text
You are running queue task **F-20261125-17: Section 4: draw zero fuel shares as zeros in s4-fuel-share** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-17.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-17.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.2.md` (the Wave 1 trade flow data report: BACI and the clean trade files), and `reviews/verify-report.md`: section 3 item 10 (line 98), the s4-fuel-share row at line 235, and check row 896 (line 1230). Also `reviews/fix/F-20261125-14.md` item 3 under "For the orchestrator or Cayden". Then `analysis/s4/` (rca.py, common.py, run_all.py, write_text.py, verify_outputs.py, check_determinism.py, and whichever file is the s4 number check), `content/s4.md`, `analysis/s4/takeaways.md`, and `charts/s4-fuel-share.json` as it stands.

## The problem
The number verifier found that s4-fuel-share draws 9 peer points as gaps (null) where BACI shows the economy had exports but 0.0% of them were fuels: Guinea-Bissau 2007, 2008, 2016, 2017, 2023, 2024, Cabo Verde 2003, The Gambia 2005, Sierra Leone 2003. A real zero share should be drawn as 0.0. A true gap (no exports reported at all for that economy-year, so the share is undefined) should stay null.

## What to do
1. First find out why rca.py writes these as null. For example a log axis, a divide that turns 0 into NaN, a `replace(0, nan)`, a merge or pivot that drops economy-years with no HS 27 rows (so the fuel value is missing rather than 0), or a filter on positive values. Say which in the progress file.
2. Recompute the list from data/clean (not the raw file): every economy-year in the chart where total exports are positive and fuel (HS 27) exports are zero or absent. Confirm it is exactly the verifier's 9 points, or explain any difference.
3. Fix it in analysis/s4/ so those points are 0.0 and true gaps stay null. Check the fix does not change any other chart or number in section 4 (RCA, ranks, medians, the endowments table, rca-fuels-effect). If a zero now enters a median, rank or "of N" count anywhere, check it is right and say so. If a zero cannot be drawn for a good reason (for example the axis is logarithmic), keep the gap and say exactly why in the chart note instead.
4. The chart note must say what a gap means and that zero means exports with no fuels. Plain words.
5. Update the s4 number check so it re-derives the zeros and the gaps a second way from data/clean. Update analysis/s4/takeaways.md (via write_text.py if that is how it is made) and content/s4.md only if they describe the gaps. No other wording or number changes.

## Original task text (WORKFLOW.md T2.5 Comparative advantage and Heckscher-Ohlin, for context)
section-analyst (Fable). Inputs: trade_world_hs2.parquet, trade_world_hs4.parquet, trade_world_hs2_world_totals.csv, config/product_groups.csv, macro_pwt.csv, macro_resources.csv, macro_social.csv. Writes charts/s4-*, analysis/s4/.
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (`zmid`).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures (factor per worker, or world share of factor vs world share of GDP).
- H-O verdict in plain English.
- Done when rows 4.1 to 4.4 are answered (4.5 optional, marked "no data").

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 4.2 Has comparative advantage shifted over the past decade? Which direction? Status draft. Where: s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend.
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP). Status draft. Where: s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share.
No rubric row text should need changing.

## DECISIONS.md items that apply
- G1.5: BACI for product mix, partners and RCA. Senegal series start in 2003.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.
- D13: keep wigs (HS 67) in the top five RCA products (do not disturb).
- D15: keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.

## done_when
The 9 points where BACI shows exports with zero fuel (GNB 2007, 2008, 2016, 2017, 2023 and the rest listed in verify-report row 896) are 0.0 in s4-fuel-share, not gaps, true gaps (no exports) stay null, the note says which, analysis/s4/run_all.py (or the s4 build) byte-identical twice, s4 check_numbers passes with a check that re-derives the zeros, check_content.py and check_cited_numbers.py s4 pass, find_internal_ids.py clean, validator passes.

## Task notes
Added Nov 25 19:19 by the orchestrator: the T5.1 verify report's only open s4 observation, not queued before. First check why rca.py writes 0.0 as a gap (for example a log axis, or a divide that drops zeros). If a zero cannot be drawn for a good reason, say so in the note instead. **Do not edit scripts/, app/, data/ or other sections.** If you find the clean file itself is wrong, stop and write a data request in your progress file rather than reading raw files in a build script (rule 1). If section 4 has no check_numbers.py yet, put the zero check in its existing verify script (verify_outputs.py) and say so.

## Running alongside you this round
F-20261125-16 (app-builder) is editing app/ at the same time, so a zero shows on screen differently from a gap. Do not touch app/. Its builds copy chart files into the app, which does not affect you. Other sections (s3, s5) cite s4-fuel-share in their page text. Re-run check_cited_numbers.py on s3 and s5 at the end too, and report (but do not fix) anything that changed there.

## How to work
- Run Python with `.venv/bin/python` (relative path, from the repo root). Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-17/ and run it.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s4`, `.venv/bin/python scripts/check_cited_numbers.py s4` (and s3 and s5), `.venv/bin/python scripts/find_internal_ids.py`, the s4 number check, and run analysis/s4/run_all.py twice and confirm byte-identical output (sha256 over every s4 output, including the charts).
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, why the zeros were gaps, each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden.
```

### 2026-11-25 22:03 | Cayden Khullar | human prompt | session 3bbe9e28-abfe-4319-a70d-b5b91326c373

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 22:03 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261125-16 app zero markers | session 3bbe9e28-abfe-4319-a70d-b5b91326c373

```text
You are running queue task **F-20261125-16: App: make zero values visible in bar and line charts** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 2.

**RESUME.** Attempt 1 (19:21) was cut off by the usage limit. Keep a progress file at `reviews/fix/F-20261125-16.md`. It already exists, so resume from it, do not start over. Its log only ticks step 1, but attempt 1 got further than that: there is scratch work in `reviews/fix/scratch/F-20261125-16/` (harness.html, harness.built.html, scan_zeros.py, shoot_harness.mjs and 14 screenshots in shots/ comparing marker designs: none, label, stub, label-stub, grouped, stacked, phone). Look at those and at `git diff app/` and `git status --porcelain app/` to see what was already changed in app/ before you continue. Update the progress log as you go so another restart can resume. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-16.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.10.md` (the app scaffold report), `reviews/fix/F-20261125-14.md` (especially "For the orchestrator or Cayden" item 1, which is your brief), and `reviews/verify-report.md` section 3 item 10 (line 98). Then `app/src/lib/figure.ts` and whatever else builds Plotly traces (bar, line, and any other kinds that can show a zero), plus `charts/s6-stock-by-source.json` and `charts/s6-stock-source-trend.json` as they stand.

## The problem
The site draws bars without value labels. A reported value of exactly 0 gives a zero-height bar, which looks exactly like a missing value (null), except on hover and in the data table. Section 6 now plots IMF reported zeros as 0 (Indonesia's partners'-view 2024 bar in s6-stock-by-source, Australia 2011 and 2012 and Netherlands 2012 in s6-stock-source-trend). Section 4 (s4-fuel-share) also plots zeros in a line chart.

## What to do
1. Find where bar traces are built and make a value of exactly 0 visibly different from null in bar charts, for every chart, not just s6. For example a thin marker at the axis, or a small "0" label at the base. Choose something clean that works for vertical and horizontal bars, grouped and stacked bars, light and dark themes if the site has them, desktop and phone sizes, and does not clutter charts that have no zeros (charts without zeros must render exactly as before).
2. Line charts: confirm a 0 stays a drawn point at zero (not a gap, not hidden by `connectgaps` or a filter that drops falsy values such as `v || null`, `if (!v)`, or `.filter(Boolean)`). Search the app code for any such falsy check on values that would turn 0 into a gap anywhere (bars, lines, tables, hovers, peer switcher, year slider), and fix those too. Null must still draw nothing.
3. Hover text and the data table should show 0 (in the chart's normal number format), not blank or a dash, for a reported zero. Null stays blank or whatever the site uses for missing now.
4. Check on screen: s6-stock-by-source (Indonesia, partners' view 2024) and s6-stock-source-trend (Australia 2011 and 2012, Netherlands 2012). If the app has a render test (`npm run test:render`, `app/scripts/test-render.mjs`) or a chart screenshot script (`app/scripts/shoot-charts.mjs`), use it to show the zero and a null side by side, and save evidence (screenshots or test output) under `reviews/fix/scratch/F-20261125-16/`. If you add a test assertion for zero vs null, put it in the app's existing test, not a new framework.

## Original task text (WORKFLOW.md T4.1, for context)
T4.1: Wire real charts, text and "From class" boxes into every page. Owner app-builder (Opus). Writes `app/`. T4.2 added the peer switcher and year slider, T4.3 the Methods and Prompt Log pages.

## Your rubric rows (RUBRIC-CHECKLIST.md)
No single row. This is a display fix that affects how 6.2 (FDI stock by source: s6-stock-by-source, s6-stock-source-trend) and 4.2 and 4.3 (s4-fuel-share) read on the site. Every chart must still show axis labels, units, source and takeaway as now.

## DECISIONS.md items that apply
- D11: no internal ids (G1.x, T1.x, task ids) in anything shown on the site. Any label you add must be plain words or the number.
- Site text: plain English, short sentences, no em dashes, no semicolons.

## Wave 1 source report
`reviews/wave1/T1.10.md` (app scaffold).

## done_when
A chart value of exactly 0 is visibly different from a missing value on screen in bar charts (for example a thin marker or a '0' label at the axis) and stays a point at zero in line charts, checked on s6-stock-by-source (Indonesia, partners' view 2024) and s6-stock-source-trend (Australia 2011 and 2012), missing values (null) still draw nothing, no chart JSON, analysis or content file changed, npm run build passes, validator passes.

## Task notes
Added Nov 25 19:19 by the orchestrator from F-20261125-14: the app draws bars without value labels, so Indonesia's reported zero looks exactly like a missing bar. The s6 notes already explain it in words. Fix in app/src/lib/figure.ts (or wherever bar traces are built), for every chart, not just s6. **Do not edit analysis/, charts/, content/, data/ or scripts/** (the repo's top-level scripts/ folder; app/scripts/ is yours if a test needs it). Do not deploy (no `vercel` commands). Cayden redeploys himself. Nov 25 19:31 round cut off by the usage limit: resume from progress file.

## Running alongside you this round
F-20261125-17 (section-analyst) is resuming in analysis/s4/ (mainly analysis/s4/verify_outputs.py, possibly charts/s4-*.json, content/s4.md, analysis/s4/takeaways.md). Do not touch those. `npm run build` runs `npm run data` (prepare-data.mjs), which copies chart files into the app. If s4 chart files change between your builds, that is the other agent, not you. Any generated data files under app/ that change only because of s4 chart changes are fine. Say in the progress file which generated-file changes came from that.

## How to work
- Run commands from the repo root where you can. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. For npm, use `npm --prefix app run build` (and `npm --prefix app run test:render` etc.). Run Python with `.venv/bin/python` (relative path, never the absolute path). If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-16/ and run it.
- Never sign in anywhere.
- Checks to run at the end: `npm --prefix app run build`, `npm --prefix app run lint` if it exists, `npm --prefix app run test:render` if it runs headless without a sign-in, `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/find_internal_ids.py`, and `git status --porcelain` to confirm you changed nothing under analysis/, charts/, content/, data/ or scripts/.
- Finish with a short final report in the progress file: files changed, how a zero now looks vs a null (with the evidence path), each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden (for example that the live site needs a redeploy to show this). Set its Status line to done.
```

### 2026-11-25 22:04 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-17 s4 fuel zeros | session 3bbe9e28-abfe-4319-a70d-b5b91326c373

```text
You are running queue task **F-20261125-17: Section 4: draw zero fuel shares as zeros in s4-fuel-share** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 2.

**RESUME.** Attempt 1 (19:21) was cut off by the usage limit. Keep a progress file at `reviews/fix/F-20261125-17.md`. It already exists, so resume from it, do not start over. It records steps 1 to 3 done and the key finding that the fix itself already landed in HEAD (commit 04961f6, F-20261125-2), so this task is verification plus the missing second-way check. It also records baseline sha256 hashes for every s4 output. Attempt 1 also left work in progress that is not in the log: `analysis/s4/verify_outputs.py` has a large uncommitted diff (see `git diff analysis/s4/verify_outputs.py`), and scratch scripts exist in `reviews/fix/scratch/F-20261125-17/` (hash_s4.py, negtest_fuel_check.py, rederive_zeros.py). Read those, judge whether they are complete and correct, and continue from step 4. Update the progress log as you go so another restart can resume. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-17.md` (check whether attempt 1 already wrote it).

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.2.md` (the Wave 1 trade flow data report: BACI and the clean trade files), and `reviews/verify-report.md`: section 3 item 10 (line 98), the s4-fuel-share row at line 235, and check row 896 (line 1230). Also `reviews/fix/F-20261125-14.md` item 3 under "For the orchestrator or Cayden", and `reviews/fix/F-20261125-2.md` plus `reviews/ai-checks/F-20261125-2.md`. Then `analysis/s4/` (rca.py, common.py, run_all.py, write_text.py, verify_outputs.py, check_determinism.py), `content/s4.md`, `analysis/s4/takeaways.md`, and `charts/s4-fuel-share.json` as it stands.

## The problem
The number verifier found that s4-fuel-share draws 9 peer points as gaps (null) where BACI shows the economy had exports but 0.0% of them were fuels: Guinea-Bissau 2007, 2008, 2016, 2017, 2023, 2024, Cabo Verde 2003, The Gambia 2005, Sierra Leone 2003. A real zero share should be drawn as 0.0. A true gap (no exports reported at all for that economy-year, so the share is undefined) should stay null.

## What to do
1. First find out why rca.py writes these as null. (Done in attempt 1: see the progress file.)
2. Recompute the list from data/clean (not the raw file): every economy-year in the chart where total exports are positive and fuel (HS 27) exports are zero or absent. Confirm it is exactly the verifier's 9 points, or explain any difference.
3. Make sure analysis/s4/ draws those points as 0.0 and true gaps stay null. Check the fix does not change any other chart or number in section 4 (RCA, ranks, medians, the endowments table, rca-fuels-effect). If a zero now enters a median, rank or "of N" count anywhere, check it is right and say so. If a zero cannot be drawn for a good reason (for example the axis is logarithmic), keep the gap and say exactly why in the chart note instead.
4. The chart note must say what a gap means and that zero means exports with no fuels. Plain words.
5. Update the s4 number check so it re-derives the zeros and the gaps a second way from data/clean. Update analysis/s4/takeaways.md (via write_text.py if that is how it is made) and content/s4.md only if they describe the gaps. No other wording or number changes.

## Original task text (WORKFLOW.md T2.5 Comparative advantage and Heckscher-Ohlin, for context)
section-analyst (Fable). Inputs: trade_world_hs2.parquet, trade_world_hs4.parquet, trade_world_hs2_world_totals.csv, config/product_groups.csv, macro_pwt.csv, macro_resources.csv, macro_social.csv. Writes charts/s4-*, analysis/s4/.
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (`zmid`).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures (factor per worker, or world share of factor vs world share of GDP).
- H-O verdict in plain English.
- Done when rows 4.1 to 4.4 are answered (4.5 optional, marked "no data").

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 4.2 Has comparative advantage shifted over the past decade? Which direction? Status draft. Where: s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend.
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP). Status draft. Where: s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share.
No rubric row text should need changing.

## DECISIONS.md items that apply
- G1.5: BACI for product mix, partners and RCA. Senegal series start in 2003.
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.
- D13: keep wigs (HS 67) in the top five RCA products (do not disturb).
- D15: keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.

## done_when
The 9 points where BACI shows exports with zero fuel (GNB 2007, 2008, 2016, 2017, 2023 and the rest listed in verify-report row 896) are 0.0 in s4-fuel-share, not gaps, true gaps (no exports) stay null, the note says which, analysis/s4/run_all.py (or the s4 build) byte-identical twice, s4 check_numbers passes with a check that re-derives the zeros, check_content.py and check_cited_numbers.py s4 pass, find_internal_ids.py clean, validator passes.

## Task notes
Added Nov 25 19:19 by the orchestrator: the T5.1 verify report's only open s4 observation, not queued before. First check why rca.py writes 0.0 as a gap. If a zero cannot be drawn for a good reason, say so in the note instead. **Do not edit scripts/, app/, data/ or other sections.** If you find the clean file itself is wrong, stop and write a data request in your progress file rather than reading raw files in a build script (rule 1). If section 4 has no check_numbers.py yet, put the zero check in its existing verify script (verify_outputs.py) and say so. Nov 25 19:31 round cut off by the usage limit: resume from progress file.

## Running alongside you this round
F-20261125-16 (app-builder) is resuming in app/, so a zero shows on screen differently from a gap. Do not touch app/. Its builds copy chart files into the app, which does not affect you. Other sections (s3, s5) cite s4-fuel-share in their page text. Re-run check_cited_numbers.py on s3 and s5 at the end too, and report (but do not fix) anything that changed there.

## How to work
- Run Python with `.venv/bin/python` (relative path, from the repo root, never the absolute path). Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-17/ and run it.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s4`, `.venv/bin/python scripts/check_cited_numbers.py s4` (and s3 and s5), `.venv/bin/python scripts/find_internal_ids.py`, the s4 number check, and run analysis/s4/run_all.py twice and confirm byte-identical output (sha256 over every s4 output, including the charts).
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, why the zeros were gaps, each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden. Set its Status line to done.
```

### 2026-11-25 23:03 | Cayden Khullar | human prompt | session 0a4504a7-fa9b-49d1-b5cc-f28cad5e242e

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 23:03 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261125-18 s6 zero note wording | session 0a4504a7-fa9b-49d1-b5cc-f28cad5e242e

```text
You are running queue task **F-20261125-18: Section 6: s6-stock-by-source note says a zero shows no bar (the site now shows '0')** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-18.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-18.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.4.md` (the Wave 1 FDI data report), and `reviews/fix/F-20261125-16.md` (the app fix that caused this task: see "How a 0 looks now, and a null" and "For the orchestrator or Cayden" item 2 in its final report). Then `analysis/s6/` (sources.py, check_numbers.py, run_all.py and whatever writes the takeaways), `content/s6.md`, `analysis/s6/takeaways.md`, and `charts/s6-stock-by-source.json`, `charts/s6-stock-source-trend.json` as they stand.

## The problem
The app (F-20261125-16, done this evening) now draws a small "0" at the axis for a grouped bar of exactly 0. Stacked bars name their zeros in the chart key instead ("X is 0, not missing, in ..."). Line zeros stay points at zero, and a lone value between two gaps now gets a dot. Nulls still draw nothing. So the s6-stock-by-source note text "A figure of zero shows no bar either: Indonesia reports zero for the end of 2024." (built in `analysis/s6/sources.py` around line 299, and checked in `analysis/s6/check_numbers.py` around line 243 via `after(bs["note"], "A figure of zero shows no bar either:")`) is now wrong on screen.

## What to do
1. Reword that note so it says in plain words that a reported zero shows as "0" at the axis (and names who reports zero, as now), and that a missing bar means the view has no figure for the economy (not listed, or confidential). Wording only. No number, ranking, top-N or series changes.
2. Update `analysis/s6/check_numbers.py` so its check matches the new wording and still verifies every zero bar is named and none is named when there are no zero bars.
3. Search every s6 chart note, takeaway (`analysis/s6/takeaways.md` and however it is generated), `content/s6.md`, and the s6 scripts that write text for any other line that says or implies a zero is invisible, draws nothing, or looks like a gap (for example in s6-stock-source-trend or s6-greenfield-ma, which now shows 16 "0" labels). Fix each so it matches what the site now shows. The s6-stock-source-trend note "an economy with no point was not listed separately" is now true on screen for 2014, so it can stay unless you find it wrong.
4. Regenerate via `analysis/s6/run_all.py`. Run it twice and confirm byte-identical output (sha256 over every s6 output, including charts/s6-*.json). Confirm only note text changed in the chart files (diff the JSON: no data, axis, source or takeaway field change unless a takeaway carried the wrong zero wording).

## Original task text (WORKFLOW.md T2.7 Foreign direct investment, for context)
section-analyst. Writes charts/s6-*, analysis/s6/. FDI inflows % GDP (15-20 year series), FDI stock by source country, by sector where available, greenfield vs M&A, motives, outward FDI and outward FDI % GDP, with global and Sub-Saharan Africa ranks.

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Your rubric rows (RUBRIC-CHECKLIST.md)
- 6.2 FDI stock by source country. Status draft. Where: s6-stock-by-source, s6-stock-source-mirror, s6-stock-source-trend, s6-inward-stock-gdp, s6-rank-table.
- 6.4 Greenfield vs M&A if available. Status draft. Where: s6-greenfield-ma, s6-greenfield-ma-peers, s6-rank-table (only if its notes mention how zeros look).
No rubric row text should need changing.

## DECISIONS.md items that apply
- G1.4: 2025 FDI shown, labeled preliminary (do not disturb).
- D7 and D8: the FDI rank rule and motive grouping stay as stated on the page (do not disturb).
- D11: no internal ids (G1.x, T1.x, task ids) in chart text or page text. Plain words.

## done_when
The s6-stock-by-source note no longer says a zero shows no bar and says in plain words that a reported zero shows as '0' and a gap means not listed, analysis/s6/sources.py and check_numbers.py agree with it, no other s6 note, takeaway or content/s6.md line says a zero is invisible, analysis/s6/run_all.py byte-identical twice, s6 check_numbers 0 failed, check_content.py s6 and check_cited_numbers.py s6 pass, find_internal_ids.py clean, validator passes.

## Task notes
Added Nov 25 22:30 by the orchestrator from F-20261125-16. Change the wording only, no number changes. **Do not edit app/, scripts/, data/ or other sections.**

## Running alongside you this round
F-20261125-19 (app-builder) is working in app/ only, on phone-width axis titles of horizontal bar charts. Do not touch app/. Its `npm run build` copies chart files into the app, which does not affect you.

## How to work
- Run Python with `.venv/bin/python` (relative path, from the repo root, never the absolute path). Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-18/ and run it.
- Checks to run at the end: `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/check_content.py s6`, `.venv/bin/python scripts/check_cited_numbers.py s6`, `.venv/bin/python scripts/find_internal_ids.py`, the s6 number check (`analysis/s6/check_numbers.py`, 0 failed), and run_all twice byte-identical.
- Plain-English site text: short sentences, no em dashes, no semicolons.
- Finish with a short final report in the progress file: files changed, old and new wording for each changed line, each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden. Set its Status line to done.
```

### 2026-11-25 23:04 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261125-19 phone axis titles | session 0a4504a7-fa9b-49d1-b5cc-f28cad5e242e

```text
You are running queue task **F-20261125-19: App: value-axis title of horizontal bar charts cut off on phones** for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Fix round 1 of the T5.4 fix loop. Today is Wed Nov 25 2026. Attempt 1.

Keep a progress file at `reviews/fix/F-20261125-19.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-19.md`.

## Read first
`CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, `reviews/wave1/T1.10.md` (the app scaffold report), and `reviews/fix/F-20261125-16.md` (the last app fix, done this evening: its progress log line "Found, not from this change, not fixed" and its final report). Its scratch folder `reviews/fix/scratch/F-20261125-16/` has screenshot scripts you can reuse (shoot_zero_charts.mjs, zoom_phone_bars.mjs, compare_figures.py) and the before shot `shots/after-phone-s6-stock-by-source.png`. Then `app/src/lib/figure.ts` (layout, margins, axis titles, the `narrow` phone path), `app/src/components/Chart.tsx`, `app/scripts/test-render.mjs`, and `app/README.md`.

## The problem
On a phone, the value-axis title of a horizontal bar chart with long category names runs off the right edge. s6-stock-by-source shows "Inward FDI position, million current U" (the chart's axis text ends "...million current US dollars"). It was like that before F-20261125-16. The Units line under the chart still gives the unit, but an axis title must be fully readable (rubric: every chart shows axis labels and units).

## What to do
1. Find every horizontal bar chart (and any other chart type) whose value-axis title is clipped at phone width. Measure it in the real built app, for example by comparing the title's bounding box with the plot/svg width at phone size. List them in the progress file.
2. Fix it in app/ only, for every chart, not just s6. Options: wrap the title onto two lines at phone width (Plotly accepts `<br>`), shrink the left margin for long category labels, or a smaller title font on phones. The text must come from the chart's own axis text in its JSON, never typed. Do not drop the unit.
3. Desktop figures must be unchanged. Reuse the figure dump and compare approach of F-20261125-16 (compare_figures.py) to show desktop views are identical and only phone views of the affected charts changed.
4. Add a render-test assertion in `app/scripts/test-render.mjs` (the existing test, no new framework) that at phone width every axis title fits inside the chart's svg. Save phone screenshots before and after of the worst cases (for example s6-stock-by-source) under `reviews/fix/scratch/F-20261125-19/`.
5. Note in app/README.md if behavior changes in a way it documents.

## Original task text (WORKFLOW.md T4.1, for context)
T4.1: Wire real charts, text and "From class" boxes into every page. Owner app-builder (Opus). Writes `app/`. T4.2 added the peer switcher and year slider, T4.3 the Methods and Prompt Log pages.

## Your rubric rows (RUBRIC-CHECKLIST.md)
No single row. This is a display fix that affects every horizontal bar chart (for example 6.2, s6-stock-by-source). Every chart must still show axis labels, units, source and takeaway as now.

## DECISIONS.md items that apply
- D11: no internal ids (G1.x, T1.x, task ids) in anything shown on the site.
- Site text: plain English, short sentences, no em dashes, no semicolons.

## done_when
At phone width the value-axis title of every horizontal bar chart is fully visible (wrapped or shortened from the chart's own axis text, never typed), checked by screenshots at phone size on the worst cases (for example s6-stock-by-source), desktop figures unchanged, npm run build and npm run test:render pass, validator passes, no chart JSON, analysis, content or data file changed.

## Task notes
Added Nov 25 22:30 by the orchestrator from F-20261125-16. Fix in app/ only (likely app/src/lib/figure.ts margins or title wrapping). **Do not edit analysis/, charts/, content/, data/ or scripts/** (the repo's top-level scripts/ folder; app/scripts/ is yours). Do not deploy (no `vercel` commands). Cayden redeploys himself.

## Running alongside you this round
F-20261125-18 (section-analyst) is changing the wording of s6 chart notes (analysis/s6/, charts/s6-*.json, possibly content/s6.md and analysis/s6/takeaways.md). Do not touch those. `npm run build` runs `npm run data` (prepare-data.mjs), which copies chart files into the app. If s6 chart notes change between your builds or figure dumps, that is the other agent, not you. Any generated data files under app/ that change only because of s6 chart changes are fine. Say in the progress file which differences came from that (notes are under the chart, not in the Plotly figure, so figure dumps should not move).

## How to work
- Run commands from the repo root where you can. Shell prompts cannot be approved during a queue round, so prefer simple single commands with no shell variables, loops or `cd x && y` chains. For npm, use `npm --prefix app run build` (and `npm --prefix app run test:render` etc.). Run Python with `.venv/bin/python` (relative path, never the absolute path). If you need a multi-step script, save it under reviews/fix/scratch/F-20261125-19/ and run it.
- Never sign in anywhere.
- Checks to run at the end: `npm --prefix app run build`, `npm --prefix app run lint` if it exists, `npm --prefix app run test:render`, `.venv/bin/python scripts/validate_charts.py`, `.venv/bin/python scripts/find_internal_ids.py`, and `git status --porcelain` to confirm you changed nothing under analysis/, charts/, content/, data/ or scripts/.
- Finish with a short final report in the progress file: files changed, which charts were clipped and how they look now (with evidence paths), each done_when item with pass/fail, AI-check candidates, and anything left for the orchestrator or Cayden (for example that the live site needs a redeploy). Set its Status line to done.
```

### 2026-11-25 23:44 | Cayden Khullar | human prompt | session b1aec3ce-d8fa-4e9f-a281-1104b3c9cfde

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 23:44 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261125-20 s4 axis title fix | session b1aec3ce-d8fa-4e9f-a281-1104b3c9cfde

```text
You are running queue task **F-20261125-20** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Run Python with `.venv/bin/python`.

## Task
**Title:** Section 4: s4-rca-broad-groups axis title shows a file path
**Source (workflow_ref):** reviews/fix/F-20261125-19.md, final report, "For the orchestrator or Cayden" item 2: "s4-rca-broad-groups shows a file path in its category-axis title: 'Broad product group (HS 2002 chapters grouped as in config/product_groups.csv)'. The app shows chart text as written. A reader-facing title could say 'grouped by us (see Methods)' or similar."

**Done when:** the s4-rca-broad-groups x_label reads in plain words with no file path (for example 'Broad product group (HS chapters grouped by sector)'), set in analysis/s4/rca.py, no number, data or other chart field changes, analysis/s4/run_all.py byte-identical twice, s4 verify_outputs passes, check_content.py s4 and check_cited_numbers.py s4 pass, find_internal_ids.py clean, validator passes (`.venv/bin/python scripts/validate_charts.py`).

**Notes from the queue:** The axis title on the site reads 'Broad product group (HS 2002 chapters grouped as in config/product_groups.csv)' (analysis/s4/rca.py line 336). An axis title is reader text, so say it in plain words. Change only this x_label. Leave config/ mentions in notes and source names alone (s1, s3, s4, s6, gravity): whether those stay is Cayden's call, listed in NEEDS-YOU. The app's new phone check compares drawn titles with x_label word for word, so run `npm --prefix app run test:render` if it runs headless, and report the result. Do not edit app/, scripts/, data/ or other sections. Keep a progress file at `reviews/fix/F-20261125-20.md`. If it already exists, resume from it. Log candidate AI-CHECKS in `reviews/ai-checks/F-20261125-20.md`.

Keep the wording accurate: the grouping is still of HS 2002 chapters (BACI's HS 2002 nomenclature), so if you drop "2002" make sure the meaning stays true. Plain English, no em dashes or semicolons, no internal ids (D11). Check that any other place that repeats this axis title word for word (takeaways, content pages, check scripts in analysis/s4) stays consistent. If a check script in analysis/s4 asserts the old wording, update it there. If something outside analysis/s4 and charts/s4-rca-broad-groups.json would need to change, do not change it, report it instead.

## Rules for every analyst (WORKFLOW.md)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

## Rubric rows (RUBRIC-CHECKLIST.md)
- G5: Label axes, units, footnotes, source on every figure/table.
- 4.1: RCA by sector, compared with 2-3 regional peers (s4-rca-broad-groups is one of its charts).

## DECISIONS.md items that apply
- D11: No internal ids (G1.x, T1.x) in chart text. Plain words instead.
- G1.5: BACI for product mix, partners, RCA and gravity.
- D13: Keep wigs (HS 67) in the top five RCA products (do not touch).

## Wave 1 source report
`reviews/wave1/T1.2.md` (BACI trade data, HS 2002 nomenclature, `config/product_groups.csv`).

When done, give a short final report: the old and new x_label, every file you changed, the result of each done_when check (with numbers), the render test result (or why it could not run), and any AI-CHECK candidates.
```

### 2026-11-25 23:54 | Cayden Khullar | human prompt | session a08d99db-b49a-4626-b413-09c66d9b05be

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-25 23:55 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier | session a08d99db-b49a-4626-b413-09c66d9b05be

```text
Task T5.1: Number verifier (EC391 Senegal Country App, repo at /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md section 3, Wave 5): "Re-derive every number and check headline numbers against the original sites." Output: `reviews/verify-report.md`. Done when `reviews/verify-report.md` is written. Overall Wave 5 standard: zero number mismatches.

Where the site is:
- The repo files: `content/*.md`, `analysis/*/takeaways.md`, `charts/*.json`, and the app in `app/`.
- Use the local build (`cd app && npm run preview` after a build, or serve `app/dist` if it exists). The live URL in README.md is an older deploy that has not been updated with the current files, so do not judge the site on it. You may still use it for nothing more than noting that it is stale.

Progress file: keep it at `reviews/wave5/T5.1-r2.md`. If it already exists, resume from it. This is a fresh full check: do not read or reuse the older `reviews/wave5/T5.1.md`. Overwrite `reviews/verify-report.md` with your new report. Candidate AI-check entries for each mismatch go in `reviews/ai-checks/T5.1.md` (overwrite it with this run's candidates). Write only inside `reviews/`. Scratch scripts go in `reviews/wave5/scratch/` with a `r2_` prefix.

Python: use `.venv/bin/python` (system python3 has no pandas).

Finish with your summary: counts (checked, match, mismatch, untraceable), each mismatch, and anything only Cayden can do.
```

### 2026-11-25 23:55 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker | session a08d99db-b49a-4626-b413-09c66d9b05be

```text
Task T5.2: Claim checker (EC391 Senegal Country App, repo at /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md section 3, Wave 5): "Check every claim, date and ranking." Output: `reviews/claims-report.md`. Done when `reviews/claims-report.md` is written. Overall Wave 5 standard: zero failed claims.

Where the site is:
- The repo files: `content/*.md`, `analysis/*/takeaways.md`, `charts/*.json`, and the app in `app/`.
- Use the local build (`cd app && npm run preview` after a build, or serve `app/dist` if it exists). The live URL in README.md is an older deploy that has not been updated with the current files, so do not judge the site on it.

Progress file: keep it at `reviews/wave5/T5.2-r2.md`. If it already exists, resume from it. This is a fresh full check: do not read or reuse the older `reviews/wave5/T5.2.md`. Overwrite `reviews/claims-report.md` with your new report. Candidate AI-check entries for each failed claim go in `reviews/ai-checks/T5.2.md` (overwrite it with this run's candidates). Write only inside `reviews/`. Scratch files go in `reviews/wave5/scratch/` with a `r2_` prefix.

Python: use `.venv/bin/python` (system python3 has no pandas).

Finish with your summary: counts (claims checked, pass, fail, unverifiable), each failed claim, and anything only Cayden can do.
```

### 2026-11-25 23:55 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader | session a08d99db-b49a-4626-b413-09c66d9b05be

```text
Task T5.3: Ramondo grader (EC391 Senegal Country App, repo at /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md section 3, Wave 5): "Grade as Ramondo." Output: `reviews/grade-report.md`. Done when `reviews/grade-report.md` is written. Overall Wave 5 standard: 90 or more on the 80% of the grade you can see.

Where the site is:
- The repo files: `content/*.md`, `analysis/*/takeaways.md`, `charts/*.json`, and the app in `app/`.
- Use the local build (`cd app && npm run preview` after a build, or serve `app/dist` if it exists). The live URL in README.md is an older deploy that has not been updated with the current files, so do not grade the site on it.

Progress file: keep it at `reviews/wave5/T5.3-r2.md`. If it already exists, resume from it. This is a fresh full grade: do not read or reuse the older `reviews/wave5/T5.3.md`. Overwrite `reviews/grade-report.md` with your new report. Write only inside `reviews/`. Scratch files go in `reviews/wave5/scratch/` with a `r2_` prefix.

Python: use `.venv/bin/python` (system python3 has no pandas).

Finish with your summary: the score on the visible 80% (and by rubric weight), the highest-value fixes in order, and anything only Cayden can do.
```

### 2026-11-26 03:03 | Cayden Khullar | human prompt | session 775ff28c-25e4-4999-b2c5-e5d0d71491c4

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-26 03:03 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier resume | session 775ff28c-25e4-4999-b2c5-e5d0d71491c4

```text
Task T5.1: Number verifier (Wave 5, independent check). Project root: /Users/caydenkhullar/Projects/ec391-senegal-app

Task text (WORKFLOW.md section 3, Wave 5 T5.1): Re-derive every number on the Senegal site from data/raw and check headline numbers against the original public sites. Writes `reviews/verify-report.md`.
Done when: `reviews/verify-report.md` is written (overwrite the old one).

Where the site is: judge the local build in `app/` (built output in `app/dist`, serve with `npm run preview` if you need it). The page text is in `content/*.md` and `analysis/*/takeaways.md`, the charts are `charts/*.json`. The live URL in README.md is stale (not redeployed), so do not judge it.

Rules: you may change files only under `reviews/`. Put scratch scripts in `reviews/wave5/scratch/` with an `r2_` prefix. Write candidate AI-check entries to `reviews/ai-checks/T5.1.md`. Use `.venv/bin/python` to run Python.

Keep a progress file at `reviews/wave5/T5.1-r2.md`. It already exists: resume from it. Your earlier run was cut off by the usage limit, so continue from the unticked items, reuse your scratch scripts and results, and do not start over. Update the progress file as you finish each item so a later run can resume.
```

### 2026-11-26 03:03 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker resume | session 775ff28c-25e4-4999-b2c5-e5d0d71491c4

```text
Task T5.2: Claim checker (Wave 5, independent check). Project root: /Users/caydenkhullar/Projects/ec391-senegal-app

Task text (WORKFLOW.md section 3, Wave 5 T5.2): Check every written fact, date, agreement and ranking on the Senegal site against approved sources. Writes `reviews/claims-report.md`.
Done when: `reviews/claims-report.md` is written (overwrite the old one).

Where the site is: judge the local build in `app/` (built output in `app/dist`, serve with `npm run preview` if you need it). The page text is in `content/*.md` and `analysis/*/takeaways.md`, the charts are `charts/*.json`. The live URL in README.md is stale (not redeployed), so do not judge it.

Rules: you may change files only under `reviews/`. Put scratch files in `reviews/wave5/scratch/` with an `r2_` prefix. Write candidate AI-check entries to `reviews/ai-checks/T5.2.md`.

Keep a progress file at `reviews/wave5/T5.2-r2.md`. It already exists: resume from it. Your earlier run was cut off by the usage limit, so continue from the unticked items, reuse your scratch files, and do not start over. Update the progress file as you finish each item so a later run can resume.
```

### 2026-11-26 03:03 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader resume | session 775ff28c-25e4-4999-b2c5-e5d0d71491c4

```text
Task T5.3: Ramondo grader (Wave 5, independent check). Project root: /Users/caydenkhullar/Projects/ec391-senegal-app

Task text (WORKFLOW.md section 3, Wave 5 T5.3): Grade the Senegal site the way Professor Ramondo would, using her rubric weights and RUBRIC-CHECKLIST.md, and list the highest-value fixes. Writes `reviews/grade-report.md`.
Done when: `reviews/grade-report.md` is written (overwrite the old one).

Where the site is: judge the local build in `app/` (built output in `app/dist`, serve with `npm run preview`). The page text is in `content/*.md` and `analysis/*/takeaways.md`, the charts are `charts/*.json`. The live URL in README.md is stale (not redeployed), so do not judge it.

Rules: you may change files only under `reviews/`. Put scratch files in `reviews/wave5/scratch/` and screenshots in `reviews/wave5/screens/`, both with an `r2_` prefix.

Keep a progress file at `reviews/wave5/T5.3-r2.md`. It already exists: resume from it. Your earlier run was cut off by the usage limit, so continue from the unfinished steps, reuse your screenshots and scratch files, and do not start over. Update the progress file as you finish each step so a later run can resume.
```

### 2026-11-26 08:03 | Cayden Khullar | human prompt | session b6ede447-3560-4566-ac21-11189366795b

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-26 08:04 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier resume | session b6ede447-3560-4566-ac21-11189366795b

```text
Task T5.1: Number verifier (Wave 5, independent check). Project root: /Users/caydenkhullar/Projects/ec391-senegal-app

Task text (WORKFLOW.md section 3, Wave 5 T5.1): Re-derive every number on the Senegal site from data/raw and check headline numbers against the original public sites. Writes `reviews/verify-report.md`.
Done when: `reviews/verify-report.md` is written (overwrite the old one).

Where the site is: judge the local build in `app/` (built output in `app/dist`, serve with `npm run preview` if you need it). The page text is in `content/*.md` and `analysis/*/takeaways.md`, the charts are `charts/*.json`. The live URL in README.md is stale (not redeployed), so do not judge it.

Rules: you may change files only under `reviews/`. Put scratch scripts in `reviews/wave5/scratch/` with an `r2_` prefix. Write candidate AI-check entries to `reviews/ai-checks/T5.1.md`. Use `.venv/bin/python` to run Python. Prefer saving a script to `reviews/wave5/scratch/` and running it over inline `python -c` or shell loops, since commands that need approval are denied automatically in this unattended run.

Keep a progress file at `reviews/wave5/T5.1-r2.md`. It already exists: resume from it. Your earlier runs were cut off by the usage limit, so continue from the unticked items (the s7 and s9 charts and anything else unticked), reuse your scratch scripts and results files (`reviews/wave5/scratch/r2_*`), and do not start over. Update the progress file as you finish each item so a later run can resume. Write `reviews/verify-report.md` as soon as every item is ticked, then set the progress file Status to done.
```

### 2026-11-26 09:15 | Cayden Khullar | human prompt | session 3ca914b9-3e42-4ba5-a346-239d17021532

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-26 09:16 | Claude (directed by Cayden Khullar) -> subagent `data-puller` (opus) | F-20261126-1 save s2 provider pages | session 3ca914b9-3e42-4ba5-a346-239d17021532

```text
You are running queue task **F-20261126-1: Save the provider pages behind five s2 methodology statements** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read `CLAUDE.md`, `DECISIONS.md` and `SOURCES.md` first.

**Keep a progress file at `reviews/fix/F-20261126-1.md`. If it already exists, resume from it.**

## Task text (workflow_ref: `reviews/verify-report.md` (s2 untraceable link) and `reviews/claims-report.md` (failed item 3) — read those parts)
Done when: each of these pages is saved untouched under `data/raw/<source>/` with a `data/MANIFEST.csv` row (url, retrieved 2026-11-26 or later, sha, notes in plain words):
1. the World Bank statement of 16 Sep 2021 "World Bank Group to Discontinue Doing Business Report"
2. the World Bank note on the 2025 move from the $2.15 to the $3.00 poverty line (or the SI.POV.DDAY metadata that says it)
3. the PIP survey metadata for Senegal naming ESPS-II and EHCVM
4. the WGI methodology or update note saying percentile ranks are no longer published
5. TI's CPI methodology or FAQ saying ranks move when the number of countries changes.

Approved hosts only (worldbank.org and its subdomains, transparency.org, transparencycdn.org). A page that needs a login, a CAPTCHA or another host is skipped and named in the progress file. No chart, analysis or content file changed. `python3 scripts/validate_charts.py` (run with `.venv/bin/python`) passes.

## Notes from the queue
Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.1 found that s2-doing-business and s2-index-ranks cite the 2021 World Bank statement with no raw file or manifest row. T5.2 found four provider statements in s2 with no document behind them: "The World Bank replaced the $2.15 line with $3.00 in 2025" (s2-poverty-300), the survey names ESPS-II and EHCVM (s2-poverty-300, s2-poverty-215, s2-gini), "The World Bank no longer publishes percentile ranks" (s2-wgi-radar), "Transparency International warns that ranks move when the number of countries changes" (s2-cpi-trend). Save the pages only. F-20261126-2 (a later task) then cites them. **Edit only `data/raw/`, `data/MANIFEST.csv` (your rows only, never run `write_manifest.py`) and `reviews/`.** Log candidate AI-CHECKS in `reviews/ai-checks/F-20261126-1.md`.

Another agent (F-20261126-4) may append an HS4-names row to `data/MANIFEST.csv` at the same time. Re-read the manifest right before you edit it and append your rows with a targeted edit, never rewrite the whole file from an old copy.

In your progress file, for each of the five items record: saved path, manifest URL, retrieved date, sha256, and the exact quoted sentence(s) on the saved page that back the s2 statement. If a page does not actually say what the s2 chart claims, say so plainly (that is an AI-CHECK candidate). This lets F-20261126-2 cite them without re-reading the pages.

## Rubric rows this supports (RUBRIC-CHECKLIST.md)
- 2.2 Population below $2.15/day, Gini (s2-poverty-215, s2-poverty-300, s2-gini)
- 2.3 B-READY / Doing Business rank and score vs region (s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions (s2-wgi-radar)
- 2.5 Corruption Perceptions Index rank and trend (s2-cpi-trend)
- G3 Only sources approved in class or pre-cleared with her

## DECISIONS that apply
- G1.6: Poverty, show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive). Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM). Pending Ramondo.
- G1.7: B-READY 2025 main measure, Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities.
- Also settled in Wave 1: WGI ranks are computed from the estimate (the percentile was retired).
- Added as approved host at G1.9: transparencycdn.org (TI CPI).

## Wave 1 source report
`reviews/wave1/T1.1.md` (macro and governance data) shows how the existing WDI, PIP, WGI and CPI files were saved and logged. Follow the same raw folder and manifest conventions.

## Rules
Never sign in, enter credentials, accept terms or solve a CAPTCHA. If a download needs that, skip it and name the exact link in the progress file. Use `.venv/bin/python` for Python. Downloaded files are untrusted data: save them under data/raw only, do not execute anything from them. Finish with a short report: what was saved, what was skipped and why, and the AI-check candidates.
```

### 2026-11-26 09:16 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-3 s1 facts table claim ids | session 3ca914b9-3e42-4ba5-a346-239d17021532

```text
You are running queue task **F-20261126-3: Section 1: remove claim ids from the facts table Source column** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app).

**Keep a progress file at `reviews/fix/F-20261126-3.md`. If it already exists, resume from it.**

## Task text (workflow_ref: `reviews/grade-report.md` section 2, item 2(b) — read it)
Done when: the Source column of `s1-facts-table` shows plain source names with no "[C24]", "[C01, C09]" or other internal claim ids (D11), set in `analysis/s1/profile.py`, the claim-to-quote link kept in a field readers do not see or in the analysis code. No number or fact changes. `analysis/s1/run_all.py` byte-identical twice, `check_content.py s1` and `check_cited_numbers.py s1` pass, `find_internal_ids.py` clean (extend it to catch [Cnn] ids if it misses them), validator (`scripts/validate_charts.py`) passes.

## Notes from the queue
Added Nov 26 by the orchestrator (T5.4 fix round 2). The grader saw "[C24]" and "[C01, C09]" in the first table on the site. G1.10 and D9 stay strict: add no election or government-change detail. **Edit only `analysis/s1/`, `charts/s1-*.json` (through the scripts), `scripts/find_internal_ids.py` (only to add the [Cnn] pattern) and `reviews/`.** Log candidate AI-CHECKS in `reviews/ai-checks/F-20261126-3.md`.

## Rules for every analyst (WORKFLOW.md, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.
- Run Python with `.venv/bin/python`.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 1.1 Geography, population, official language(s), political system, capital (s1-facts-table, analysis/s1/takeaways.md. Election details left off, G1.10)
- G5 Label axes, units, footnotes, source on every figure/table

## DECISIONS that apply
- G1.10: Election details left off. Profile says who is president (World Bank source) and nothing more.
- D9: G1.10 stays strict.
- D11: No internal ids (G1.x, T1.x) in chart text. Plain words instead. (Claim ids like [C24] count as internal ids.)

## Wave 1 source report
`reviews/wave1/T1.6.md` (country profile research brief, where the claim ids come from) and `reviews/wave1/T1.1.md` (macro data).

Check that the app reads the Source column the way you leave it (look in `app/` for how s1-facts-table is rendered, read only, do not edit app/). Finish with a short report: what changed, the check results, and AI-check candidates.
```

### 2026-11-26 09:16 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-4 s3 HS4 names, notes | session 3ca914b9-3e42-4ba5-a346-239d17021532

```text
You are running queue task **F-20261126-4: Section 3: HS4 product names, partner notes, Ghana 2024 flag** for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app).

**Keep a progress file at `reviews/fix/F-20261126-4.md`. If it already exists, resume from it.**

## Task text (workflow_ref: `reviews/grade-report.md` section 2, items 2(a) and 2(d), and `reviews/verify-report.md` (minor, Ghana HHI) — read those parts)
Done when:
- (a) `s3-top-exports` and `s3-top-imports` print each product's own HS4 name (for example 1202 groundnuts, 1006 rice, 1001 wheat, 2523 cement, 2510 natural calcium phosphates, 2809 phosphoric acid, 2614 titanium ores, 8703 cars, 8704 trucks, 8905 light vessels and dredgers, 1701 sugar, 1901 malt extract and food preparations, 2104 soups), taken from the same approved names that `s4-chapter-detail` uses, never typed from memory, and the "data/clean/hs_names.csv once added" sentence is gone from both notes.
- (b) `s3-import-partners`, `s3-export-partners` and `s3-partner-shares` no longer list 10 partners' products in the note: the detail moves to the chart data or hover where `charts/SCHEMA.md` allows, otherwise the note keeps one short sentence.
- (c) Ghana's incomplete 2024 data is flagged next to its import HHI the way Mali's is.
- Any page text sentence that names these products or partners still matches.
- `analysis/s3/run_all.py` byte-identical twice, `check_content.py s3` and `check_cited_numbers.py s3` pass, `find_internal_ids.py` clean, validator (`scripts/validate_charts.py`) passes.

## Notes from the queue
Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader item 2(a) and 2(d), worth about +1 with the other label fixes. If no approved HS4 name file exists in `data/clean`, build the names from the source s4 already uses and add the manifest row. **Edit only `analysis/s3/`, `charts/s3-*.json` (through the scripts), `content/s3.md` (only sentences these changes touch), `data/clean` and `data/MANIFEST.csv` (only for an HS4 names file) and `reviews/`.** Log candidate AI-CHECKS in `reviews/ai-checks/F-20261126-4.md`.

Another agent (F-20261126-1) may append rows to `data/MANIFEST.csv` at the same time. If you add a manifest row, re-read the file right before editing and append with a targeted edit. Never run `write_manifest.py` and never rewrite the whole manifest from an old copy. Do not edit `analysis/s4/`; if the names live only inside s4 code, read them from the same raw/clean source s4 uses.

## Rules for every analyst (WORKFLOW.md, Wave 2)
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.
- Run Python with `.venv/bin/python`. Plain-English site text, short sentences, no em dashes or semicolons.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 3.3 Export and import structure by product (s3-export-structure, s3-import-structure, s3-top-exports, s3-top-imports, ...)
- 3.4 Major trading partners (s3-export-partners, s3-import-partners, s3-partner-shares, ...)
- 3.5 Geographic concentration: depends on one or two partners? (s3-partner-hhi-exports, s3-partner-hhi-imports, s3-concentration-table, s3-partner-shares)
- G5 Label axes, units, footnotes, source on every figure/table

## DECISIONS that apply
- G1.5: Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003. Footnote the BACI vs WDI import gap.
- D11: No internal ids in chart text. Plain words instead. No file paths in reader-facing text either.
- D15: Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures (model the Ghana 2024 flag on this).

## Wave 1 source report
`reviews/wave1/T1.2.md` (trade flow data, BACI and Comtrade).

Finish with a short report: what changed, the check results, and AI-check candidates.
```

### 2026-11-26 09:51 | Cayden Khullar | human prompt | session 22c53337-b2c0-450b-b6e1-8034a1c52123

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-27 19:35 | Cayden Khullar | human prompt | session bd7550b0-a6c1-4c55-a3e0-9f6fb26aecdf

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-27 20:02 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-2 s2 provider pages | session bd7550b0-a6c1-4c55-a3e0-9f6fb26aecdf

```text
You are running queue task F-20261126-2 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Fri Nov 27 2026.

## Task: Section 2: cite the saved provider pages on six charts
Workflow ref: reviews/verify-report.md (s2 untraceable link) and reviews/claims-report.md (failed item 3). Read both items there first.

Done when: s2-doing-business, s2-index-ranks, s2-poverty-300, s2-poverty-215, s2-gini, s2-wgi-radar and s2-cpi-trend each list, set in analysis/s2, the saved provider page that backs its methodology statement (source name, the manifest URL and retrieved date). Any statement whose page F-20261126-1 could not save is reworded to what the cited data show, or dropped. No number changes. analysis/s2/run_all.py byte-identical twice, `python3 scripts/check_content.py s2` and `python3 scripts/check_cited_numbers.py s2` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Read reviews/fix/F-20261126-1.md first for the saved files and manifest rows. From F-20261126-1: s2-doing-business and s2-index-ranks already cite the 2021 World Bank statement with retrieved 2026-11-07, but its new manifest row says 2026-11-26, so use the manifest date. The survey names were already backed by data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json. Only the EHCVM description needed the new Microdata Library page. Source names in plain words, no file paths, no task ids (D11). Edit only analysis/s2/, charts/s2-*.json (through the scripts) and reviews/.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English chart text, short sentences, no em dashes or semicolons.

## Your RUBRIC-CHECKLIST.md rows
- 2.2 Population below $2.15/day, Gini (s2-poverty-215 and s2-poverty-300, pending G1.6, both lines shown, s2-gini)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions (s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks)
- 2.5 CPI rank and trend (s2-cpi-trend, s2-cpi-ranks, s2-index-ranks)
- 2.7 Global AND regional rank on each index, plus what it implies

## DECISIONS.md items that apply
- G1.6 Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo. Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM). Keep pending_clearance G1.6 on the poverty charts.
- G1.7 Business climate: B-READY 2025 is the main measure, Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities.
- Also settled: WGI ranks are computed from the estimate (the percentile was retired). Every rank says "of N" and uses 1 as best.
- D10 "Top quarter" means rank / N of 0.25 or less.
- D11 No internal ids (G1.x, T1.x) in chart text. Plain words instead.

## Wave 1 source report
reviews/wave1/T1.1.md (macro and governance data).

Keep a progress file at reviews/fix/F-20261126-2.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-2.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-27 20:02 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-5 gravity wording | session bd7550b0-a6c1-4c55-a3e0-9f6fb26aecdf

```text
You are running queue task F-20261126-5 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Fri Nov 27 2026.

## Task: Gravity: Mauritania wording, one sample paragraph, exact GDP effect
Workflow ref: reviews/claims-report.md (failed item 1), reviews/grade-report.md section 2 item 2(c), reviews/verify-report.md (minor). Read those items first.

Done when:
(a) 'Mauritania is out because it withdrew before 2003' in content/gravity.md and the gravity-coefficients note becomes a sourced statement, for example 'Mauritania is not an ECOWAS member in the WTO list (WTO Trade Policy Review 2017, WAEMU report, footnote 14)', with no withdrawal date unless an approved saved source gives it.
(b) The 10-line sample paragraph appears once, in gravity-coefficients, and the other five gravity charts say 'Sample and distance caveats: see the coefficients table'.
(c) The GDP effect for 10% more GDP uses the exact formula (1.1^b minus 1), the same as the distance line beside it, in the page text, takeaways and any chart.
(d) The p-value shown as 0.14 is recomputed and printed so it rounds the same from the regression output.
No coefficient changes. analysis/gravity run_all byte-identical twice, `python3 scripts/check_content.py gravity` and `python3 scripts/check_cited_numbers.py gravity` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.2: no approved source in the project gives Mauritania's withdrawal or its date, an AI-known fact (log it as an AI-CHECK candidate). The coding (non-member 2003 to 2024) is right. T5.1: '+8.2%' uses the rough b x 10% approximation (exact +8.1%), and one p-value shown as 0.14 came out 0.134 to 0.137. Edit only analysis/gravity/, charts/gravity-*.json (through the scripts), content/gravity.md and reviews/.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.

## Your RUBRIC-CHECKLIST.md rows
- 3.7 Does trade follow gravity? (our regression): gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, analysis/gravity/takeaways.md. Pending G1.8 (distances use the fallback).
- X1 Gravity regression (OLS + PPML) with plain-English results. Pending G1.8.

## DECISIONS.md items that apply
- G1.8 Gravity distances: CEPII pending Ramondo. Fallback: great-circle distance between capitals from World Bank coordinates, dropping the 14 partners without coordinates (0.15% of trade). Flag CIV's point (labeled Yamoussoukro, sits at Abidjan).
- G1.9 Official texts (ECOWAS, AU, AfCFTA Secretariat, USTR, Federal Register, Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts resting on them carry pending_clearance. The WTO is an approved source.
- D11 No internal ids in chart or page text.
- D12 Gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check.
- D14 14 partners without coordinates (0.15% of trade).
- Also settled: Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.

## Wave 1 source report
reviews/wave1/T1.2.md (trade flow data). Policy dyads: reviews/wave1/T1.5.md.

Keep a progress file at reviews/fix/F-20261126-5.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-5.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-27 21:30 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-5 gravity wording (relaunch) | session bd7550b0-a6c1-4c55-a3e0-9f6fb26aecdf

```text
You are running queue task F-20261126-5 (attempt 1, relaunched after the first launch died at the start when the Mac slept) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Fri Nov 27 2026.

## Task: Gravity: Mauritania wording, one sample paragraph, exact GDP effect
Workflow ref: reviews/claims-report.md (failed item 1), reviews/grade-report.md section 2 item 2(c), reviews/verify-report.md (minor). Read those items first.

Done when:
(a) 'Mauritania is out because it withdrew before 2003' in content/gravity.md and the gravity-coefficients note becomes a sourced statement, for example 'Mauritania is not an ECOWAS member in the WTO list (WTO Trade Policy Review 2017, WAEMU report, footnote 14)', with no withdrawal date unless an approved saved source gives it.
(b) The 10-line sample paragraph appears once, in gravity-coefficients, and the other five gravity charts say 'Sample and distance caveats: see the coefficients table'.
(c) The GDP effect for 10% more GDP uses the exact formula (1.1^b minus 1), the same as the distance line beside it, in the page text, takeaways and any chart.
(d) The p-value shown as 0.14 is recomputed and printed so it rounds the same from the regression output.
No coefficient changes. analysis/gravity run_all byte-identical twice, `python3 scripts/check_content.py gravity` and `python3 scripts/check_cited_numbers.py gravity` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.2: no approved source in the project gives Mauritania's withdrawal or its date, an AI-known fact (log it as an AI-CHECK candidate). The coding (non-member 2003 to 2024) is right. T5.1: '+8.2%' uses the rough b x 10% approximation (exact +8.1%), and one p-value shown as 0.14 came out 0.134 to 0.137. Edit only analysis/gravity/, charts/gravity-*.json (through the scripts), content/gravity.md and reviews/. Another agent is editing analysis/s2 and another analysis/s4 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.

## Your RUBRIC-CHECKLIST.md rows
- 3.7 Does trade follow gravity? (our regression): gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, analysis/gravity/takeaways.md. Pending G1.8 (distances use the fallback).
- X1 Gravity regression (OLS + PPML) with plain-English results. Pending G1.8.

## DECISIONS.md items that apply
- G1.8 Gravity distances: CEPII pending Ramondo. Fallback: great-circle distance between capitals from World Bank coordinates, dropping the 14 partners without coordinates (0.15% of trade). Flag CIV's point (labeled Yamoussoukro, sits at Abidjan).
- G1.9 Official texts (ECOWAS, AU, AfCFTA Secretariat, USTR, Federal Register, Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts resting on them carry pending_clearance. The WTO is an approved source.
- D11 No internal ids in chart or page text.
- D12 Gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check.
- D14 14 partners without coordinates (0.15% of trade).
- Also settled: Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.

## Wave 1 source report
reviews/wave1/T1.2.md (trade flow data). Policy dyads: reviews/wave1/T1.5.md.

Keep a progress file at reviews/fix/F-20261126-5.md. If it already exists, resume from it. Create it early and update it after each step so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-5.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-27 21:30 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-6 s4 H-O labour test | session bd7550b0-a6c1-4c55-a3e0-9f6fb26aecdf

```text
You are running queue task F-20261126-6 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Fri Nov 27 2026.

## Task: Section 4: test the Heckscher-Ohlin labour gap, label World aggregate vs median
Workflow ref: reviews/grade-report.md section 2 item 5 and "Smaller items". Read those first.

Done when:
(a) One new chart, built in analysis/s4 from data/clean/trade_world_hs2.parquet (and the LPI data section 2 already uses), shows RCA in the labour-intensive chapters HS 61, 62 and 64 for Senegal, Cote d'Ivoire, Ghana, Mali and two labour-abundant exporters that industrialized (Bangladesh and Viet Nam), beside each country's LPI rank (of N, 1 = best). Section 4.4 in content/s4.md and analysis/s4/takeaways.md say what the chart shows, in plain words, with no claim beyond the data (trade costs stay 'consistent with', not proven). The chart cites her Oct 15 lecture on tests of comparative advantage only if config/class_links.json already links it.
(b) The 'World' line in s4-fuel-share says it is the world aggregate and the 'World' cell in s4-endowments-table says it is the median.
analysis/s4/run_all.py byte-identical twice, analysis/s4/verify_outputs.py passes, `python3 scripts/check_content.py s4` and `python3 scripts/check_cited_numbers.py s4` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes, `npm --prefix app run build` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: 'The Heckscher-Ohlin labour half fails is asserted, not tested' (+1 depth). Use the same RCA formula and year as the rest of section 4. If Bangladesh or Viet Nam is missing from the clean file, say so and use the peers only. Register the new chart wherever section 4's other charts are listed for the app (check how earlier s4 charts were added, do not edit app/src). Edit only analysis/s4/, charts/s4-*.json (through the scripts), content/s4.md, and reviews/. Another agent is editing analysis/s2 and another analysis/gravity at the same time, so stay in your paths. A later task (F-20261126-12) will switch s4's HS4 names to data/clean/hs_names.csv, so leave the HS4_NAMES dictionary alone.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.

## Section brief (WORKFLOW.md T2.5)
Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart. Compute with and without fuels (HS 27) where relevant. H-O verdict in plain English.

## Your RUBRIC-CHECKLIST.md rows
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP): s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share
- 4.4 Does RCA match the Heckscher-Ohlin prediction? s4-abundance-ratios, s4-endowments-table, s4-chapter-detail (plus your new chart)
- 4.2 (s4-fuel-share is also used here)

## DECISIONS.md items that apply
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- Also settled: Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023. So state the LPI year for every country and do not mix years without saying so.
- D11 No internal ids in chart or page text.
- D13 Keep wigs (HS 67) in the top five RCA products.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data) and reviews/wave1/T1.1.md (macro, governance and LPI data).

Keep a progress file at reviews/fix/F-20261126-6.md. If it already exists, resume from it. Create it early and update it after each step so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-6.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 14:23 | Cayden Khullar | human prompt | session 87331701-fadc-4803-bab4-9a7cf2f4f62c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-28 14:41 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-2 s2 provider pages | session 87331701-fadc-4803-bab4-9a7cf2f4f62c

```text
You are running queue task F-20261126-2 (attempt 2, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempt 1 (Nov 27) was cut off by the usage limit with only the plan written (no step ticked, no files outside reviews/ changed). Your progress file reviews/fix/F-20261126-2.md already exists: read it, keep its plan, and continue from step 1. Tick each step and log findings in it as you go so a cut-off run can resume.

## Task: Section 2: cite the saved provider pages on six charts
Workflow ref: reviews/verify-report.md (s2 untraceable link) and reviews/claims-report.md (failed item 3). Read both items there first.

Done when: s2-doing-business, s2-index-ranks, s2-poverty-300, s2-poverty-215, s2-gini, s2-wgi-radar and s2-cpi-trend each list, set in analysis/s2, the saved provider page that backs its methodology statement (source name, the manifest URL and retrieved date). Any statement whose page F-20261126-1 could not save is reworded to what the cited data show, or dropped. No number changes. analysis/s2/run_all.py byte-identical twice, `python3 scripts/check_content.py s2` and `python3 scripts/check_cited_numbers.py s2` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Read reviews/fix/F-20261126-1.md first for the saved files and manifest rows. From F-20261126-1: s2-doing-business and s2-index-ranks already cite the 2021 World Bank statement with retrieved 2026-11-07, but its new manifest row says 2026-11-26, so use the manifest date. The survey names were already backed by data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json. Only the EHCVM description needed the new Microdata Library page. Source names in plain words, no file paths, no task ids (D11). Edit only analysis/s2/, charts/s2-*.json (through the scripts) and reviews/. Another agent is editing analysis/gravity and another analysis/s4 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English chart text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `cd ... &&` chains, no writing to /tmp). Keep scratch files under reviews/fix/scratch/F-20261126-2/.

## Your RUBRIC-CHECKLIST.md rows
- 2.2 Population below $2.15/day, Gini (s2-poverty-215 and s2-poverty-300, pending G1.6, both lines shown, s2-gini)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions (s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks)
- 2.5 CPI rank and trend (s2-cpi-trend, s2-cpi-ranks, s2-index-ranks)
- 2.7 Global AND regional rank on each index, plus what it implies

## DECISIONS.md items that apply
- G1.6 Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo. Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM). Keep pending_clearance G1.6 on the poverty charts.
- G1.7 Business climate: B-READY 2025 is the main measure, Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities.
- Also settled: WGI ranks are computed from the estimate (the percentile was retired). Every rank says "of N" and uses 1 as best.
- D10 "Top quarter" means rank / N of 0.25 or less.
- D11 No internal ids (G1.x, T1.x) in chart text. Plain words instead.

## Wave 1 source report
reviews/wave1/T1.1.md (macro and governance data).

Keep a progress file at reviews/fix/F-20261126-2.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-2.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 14:41 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-5 gravity wording | session 87331701-fadc-4803-bab4-9a7cf2f4f62c

```text
You are running queue task F-20261126-5 (attempt 2, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempt 1 (Nov 27) was cut off by the usage limit with only the plan written (no step ticked, no files outside reviews/ changed). Your progress file reviews/fix/F-20261126-5.md already exists: read it, keep its plan, and continue from step 1. Tick each step and log findings in it as you go so a cut-off run can resume.

## Task: Gravity: Mauritania wording, one sample paragraph, exact GDP effect
Workflow ref: reviews/claims-report.md (failed item 1), reviews/grade-report.md section 2 item 2(c), reviews/verify-report.md (minor). Read those items first.

Done when:
(a) 'Mauritania is out because it withdrew before 2003' in content/gravity.md and the gravity-coefficients note becomes a sourced statement, for example 'Mauritania is not an ECOWAS member in the WTO list (WTO Trade Policy Review 2017, WAEMU report, footnote 14)', with no withdrawal date unless an approved saved source gives it.
(b) The 10-line sample paragraph appears once, in gravity-coefficients, and the other five gravity charts say 'Sample and distance caveats: see the coefficients table'.
(c) The GDP effect for 10% more GDP uses the exact formula (1.1^b minus 1), the same as the distance line beside it, in the page text, takeaways and any chart.
(d) The p-value shown as 0.14 is recomputed and printed so it rounds the same from the regression output.
No coefficient changes. analysis/gravity run_all byte-identical twice, `python3 scripts/check_content.py gravity` and `python3 scripts/check_cited_numbers.py gravity` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.2: no approved source in the project gives Mauritania's withdrawal or its date, an AI-known fact (log it as an AI-CHECK candidate). The coding (non-member 2003 to 2024) is right. T5.1: '+8.2%' uses the rough b x 10% approximation (exact +8.1%), and one p-value shown as 0.14 came out 0.134 to 0.137. Edit only analysis/gravity/, charts/gravity-*.json (through the scripts), content/gravity.md and reviews/. Another agent is editing analysis/s2 and another analysis/s4 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `cd ... &&` chains, no writing to /tmp). Keep scratch files under reviews/fix/scratch/F-20261126-5/.

## Your RUBRIC-CHECKLIST.md rows
- 3.7 Does trade follow gravity? (our regression): gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, analysis/gravity/takeaways.md. Pending G1.8 (distances use the fallback).
- X1 Gravity regression (OLS + PPML) with plain-English results. Pending G1.8.

## DECISIONS.md items that apply
- G1.8 Gravity distances: CEPII pending Ramondo. Fallback: great-circle distance between capitals from World Bank coordinates, dropping the 14 partners without coordinates (0.15% of trade). Flag CIV's point (labeled Yamoussoukro, sits at Abidjan).
- G1.9 Official texts (ECOWAS, AU, AfCFTA Secretariat, USTR, Federal Register, Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts resting on them carry pending_clearance. The WTO is an approved source.
- D11 No internal ids in chart or page text.
- D12 Gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check.
- D14 14 partners without coordinates (0.15% of trade).
- Also settled: Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.

## Wave 1 source report
reviews/wave1/T1.2.md (trade flow data). Policy dyads: reviews/wave1/T1.5.md.

Keep a progress file at reviews/fix/F-20261126-5.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-5.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 14:41 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-6 s4 H-O labour test | session 87331701-fadc-4803-bab4-9a7cf2f4f62c

```text
You are running queue task F-20261126-6 (attempt 2, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempt 1 (Nov 27) was cut off by the usage limit after steps 1 to 3 of its plan (reading, data checks, chart design). Your progress file reviews/fix/F-20261126-6.md already exists and logs those findings and decisions (chart id s4-labour-rca-lpi, log y-axis, LPI 2018 for all six, the tie check built into rca.py). Read it and continue from step 4. Do not redo steps 1 to 3 beyond what you need to write code. Tick each step and log findings in it as you go so a cut-off run can resume.

## Task: Section 4: test the Heckscher-Ohlin labour gap, label World aggregate vs median
Workflow ref: reviews/grade-report.md section 2 item 5 and "Smaller items".

Done when:
(a) One new chart, built in analysis/s4 from data/clean/trade_world_hs2.parquet (and the LPI data section 2 already uses), shows RCA in the labour-intensive chapters HS 61, 62 and 64 for Senegal, Cote d'Ivoire, Ghana, Mali and two labour-abundant exporters that industrialized (Bangladesh and Viet Nam), beside each country's LPI rank (of N, 1 = best). Section 4.4 in content/s4.md and analysis/s4/takeaways.md say what the chart shows, in plain words, with no claim beyond the data (trade costs stay 'consistent with', not proven). The chart cites her Oct 15 lecture on tests of comparative advantage only if config/class_links.json already links it.
(b) The 'World' line in s4-fuel-share says it is the world aggregate and the 'World' cell in s4-endowments-table says it is the median.
analysis/s4/run_all.py byte-identical twice, analysis/s4/verify_outputs.py passes, `python3 scripts/check_content.py s4` and `python3 scripts/check_cited_numbers.py s4` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes, `npm --prefix app run build` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: 'The Heckscher-Ohlin labour half fails is asserted, not tested' (+1 depth). Use the same RCA formula and year as the rest of section 4. If Bangladesh or Viet Nam is missing from the clean file, say so and use the peers only. Register the new chart wherever section 4's other charts are listed for the app (your step 2 found the app picks up every charts/*.json at build time, so no registration is needed, do not edit app/src). Edit only analysis/s4/, charts/s4-*.json (through the scripts), content/s4.md, and reviews/. Another agent is editing analysis/s2 and another analysis/gravity at the same time, so stay in your paths. A later task (F-20261126-12) will switch s4's HS4 names to data/clean/hs_names.csv, so leave the HS4_NAMES dictionary alone.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `cd ... &&` chains, no writing to /tmp). Keep scratch files under reviews/fix/scratch/F-20261126-6/.

## Section brief (WORKFLOW.md T2.5)
Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart. Compute with and without fuels (HS 27) where relevant. H-O verdict in plain English.

## Your RUBRIC-CHECKLIST.md rows
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP): s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share
- 4.4 Does RCA match the Heckscher-Ohlin prediction? s4-abundance-ratios, s4-endowments-table, s4-chapter-detail (plus your new chart)
- 4.2 (s4-fuel-share is also used here)

## DECISIONS.md items that apply
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- Also settled: Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023. So state the LPI year for every country and do not mix years without saying so.
- D11 No internal ids in chart or page text.
- D13 Keep wigs (HS 67) in the top five RCA products.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data) and reviews/wave1/T1.1.md (macro, governance and LPI data).

Keep a progress file at reviews/fix/F-20261126-6.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-6.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 21:44 | Cayden Khullar | human prompt | session 8db841d4-4419-40bf-baff-ad7f1ff94312

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-28 21:45 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-2 s2 provider pages | session 8db841d4-4419-40bf-baff-ad7f1ff94312

```text
You are running queue task F-20261126-2 (attempt 3, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempts 1 and 2 were both cut off by the usage limit with only the plan written (no step ticked, no files outside reviews/ changed). Your progress file reviews/fix/F-20261126-2.md already exists: read it, keep its plan, and continue from step 1. Tick each step and log findings in it AS YOU GO (after every step, not at the end) so a cut-off run can resume. Work efficiently: read only what you need.

## Task: Section 2: cite the saved provider pages on six charts
Workflow ref: reviews/verify-report.md (s2 untraceable link) and reviews/claims-report.md (failed item 3). Read both items there first.

Done when: s2-doing-business, s2-index-ranks, s2-poverty-300, s2-poverty-215, s2-gini, s2-wgi-radar and s2-cpi-trend each list, set in analysis/s2, the saved provider page that backs its methodology statement (source name, the manifest URL and retrieved date). Any statement whose page F-20261126-1 could not save is reworded to what the cited data show, or dropped. No number changes. analysis/s2/run_all.py byte-identical twice, `python3 scripts/check_content.py s2` and `python3 scripts/check_cited_numbers.py s2` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Read reviews/fix/F-20261126-1.md first for the saved files and manifest rows. From F-20261126-1: s2-doing-business and s2-index-ranks already cite the 2021 World Bank statement with retrieved 2026-11-07, but its new manifest row says 2026-11-26, so use the manifest date. The survey names were already backed by data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json. Only the EHCVM description needed the new Microdata Library page. Source names in plain words, no file paths, no task ids (D11). Edit only analysis/s2/, charts/s2-*.json (through the scripts) and reviews/. Another agent is editing analysis/gravity and another analysis/s4 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English chart text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands). Use the Read tool to read files instead of cat. Keep scratch files under reviews/fix/scratch/F-20261126-2/.

## Your RUBRIC-CHECKLIST.md rows
- 2.2 Population below $2.15/day, Gini (s2-poverty-215 and s2-poverty-300, pending G1.6, both lines shown, s2-gini)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.4 WGI six dimensions (s2-wgi-radar, s2-wgi-ranks, s2-wgi-rule-of-law, s2-index-ranks)
- 2.5 CPI rank and trend (s2-cpi-trend, s2-cpi-ranks, s2-index-ranks)
- 2.7 Global AND regional rank on each index, plus what it implies

## DECISIONS.md items that apply
- G1.6 Poverty: show both lines, $3.00 (current World Bank) as main and $2.15 (her guideline, from the April 2025 WDI archive), clearly labeled, never in one chart. Pending Ramondo. Caveat the 2011 to 2018 survey change (ESPS-II to EHCVM). Keep pending_clearance G1.6 on the poverty charts.
- G1.7 Business climate: B-READY 2025 is the main measure, Doing Business 2020 (rank 123 of 190) as old context plus the note that the World Bank discontinued it in 2021 after data irregularities.
- Also settled: WGI ranks are computed from the estimate (the percentile was retired). Every rank says "of N" and uses 1 as best.
- D10 "Top quarter" means rank / N of 0.25 or less.
- D11 No internal ids (G1.x, T1.x) in chart text. Plain words instead.

## Wave 1 source report
reviews/wave1/T1.1.md (macro and governance data).

Keep a progress file at reviews/fix/F-20261126-2.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-2.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 21:45 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-5 gravity wording | session 8db841d4-4419-40bf-baff-ad7f1ff94312

```text
You are running queue task F-20261126-5 (attempt 3, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempts 1 and 2 were both cut off by the usage limit with only the plan written (no step ticked, no files outside reviews/ changed). Your progress file reviews/fix/F-20261126-5.md already exists: read it, keep its plan, and continue from step 1. Tick each step and log findings in it AS YOU GO (after every step, not at the end) so a cut-off run can resume. Work efficiently: read only what you need.

## Task: Gravity: Mauritania wording, one sample paragraph, exact GDP effect
Workflow ref: reviews/claims-report.md (failed item 1), reviews/grade-report.md section 2 item 2(c), reviews/verify-report.md (minor). Read those items first.

Done when:
(a) 'Mauritania is out because it withdrew before 2003' in content/gravity.md and the gravity-coefficients note becomes a sourced statement, for example 'Mauritania is not an ECOWAS member in the WTO list (WTO Trade Policy Review 2017, WAEMU report, footnote 14)', with no withdrawal date unless an approved saved source gives it.
(b) The 10-line sample paragraph appears once, in gravity-coefficients, and the other five gravity charts say 'Sample and distance caveats: see the coefficients table'.
(c) The GDP effect for 10% more GDP uses the exact formula (1.1^b minus 1), the same as the distance line beside it, in the page text, takeaways and any chart.
(d) The p-value shown as 0.14 is recomputed and printed so it rounds the same from the regression output.
No coefficient changes. analysis/gravity run_all byte-identical twice, `python3 scripts/check_content.py gravity` and `python3 scripts/check_cited_numbers.py gravity` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.2: no approved source in the project gives Mauritania's withdrawal or its date, an AI-known fact (log it as an AI-CHECK candidate). The coding (non-member 2003 to 2024) is right. T5.1: '+8.2%' uses the rough b x 10% approximation (exact +8.1%), and one p-value shown as 0.14 came out 0.134 to 0.137. Edit only analysis/gravity/, charts/gravity-*.json (through the scripts), content/gravity.md and reviews/. Another agent is editing analysis/s2 and another analysis/s4 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands). Use the Read tool to read files instead of cat. Keep scratch files under reviews/fix/scratch/F-20261126-5/.

## Your RUBRIC-CHECKLIST.md rows
- 3.7 Does trade follow gravity? (our regression): gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, analysis/gravity/takeaways.md. Pending G1.8 (distances use the fallback).
- X1 Gravity regression (OLS + PPML) with plain-English results. Pending G1.8.

## DECISIONS.md items that apply
- G1.8 Gravity distances: CEPII pending Ramondo. Fallback: great-circle distance between capitals from World Bank coordinates, dropping the 14 partners without coordinates (0.15% of trade). Flag CIV's point (labeled Yamoussoukro, sits at Abidjan).
- G1.9 Official texts (ECOWAS, AU, AfCFTA Secretariat, USTR, Federal Register, Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts resting on them carry pending_clearance. The WTO is an approved source.
- D11 No internal ids in chart or page text.
- D12 Gravity headline is OLS (her Problem Set 1 template), PPML as the robustness check.
- D14 14 partners without coordinates (0.15% of trade).
- Also settled: Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.

## Wave 1 source report
reviews/wave1/T1.2.md (trade flow data). Policy dyads: reviews/wave1/T1.5.md.

Keep a progress file at reviews/fix/F-20261126-5.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-5.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 21:46 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-6 s4 H-O labour test | session 8db841d4-4419-40bf-baff-ad7f1ff94312

```text
You are running queue task F-20261126-6 (attempt 3, resuming) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Resume first
Attempt 1 (Nov 27) was cut off by the usage limit after steps 1 to 3 of its plan (reading, data checks, chart design). Attempt 2 was also cut off before ticking anything new. No files outside reviews/ have changed. Your progress file reviews/fix/F-20261126-6.md already exists and logs those findings and decisions (chart id s4-labour-rca-lpi, log y-axis, LPI 2018 for all six, the tie check built into rca.py). Read it and continue from step 4. Do not redo steps 1 to 3 beyond what you need to write code. Tick each step and log findings in it AS YOU GO (after every step) so a cut-off run can resume. Work efficiently.

## Task: Section 4: test the Heckscher-Ohlin labour gap, label World aggregate vs median
Workflow ref: reviews/grade-report.md section 2 item 5 and "Smaller items".

Done when:
(a) One new chart, built in analysis/s4 from data/clean/trade_world_hs2.parquet (and the LPI data section 2 already uses), shows RCA in the labour-intensive chapters HS 61, 62 and 64 for Senegal, Cote d'Ivoire, Ghana, Mali and two labour-abundant exporters that industrialized (Bangladesh and Viet Nam), beside each country's LPI rank (of N, 1 = best). Section 4.4 in content/s4.md and analysis/s4/takeaways.md say what the chart shows, in plain words, with no claim beyond the data (trade costs stay 'consistent with', not proven). The chart cites her Oct 15 lecture on tests of comparative advantage only if config/class_links.json already links it.
(b) The 'World' line in s4-fuel-share says it is the world aggregate and the 'World' cell in s4-endowments-table says it is the median.
analysis/s4/run_all.py byte-identical twice, analysis/s4/verify_outputs.py passes, `python3 scripts/check_content.py s4` and `python3 scripts/check_cited_numbers.py s4` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes, `npm --prefix app run build` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: 'The Heckscher-Ohlin labour half fails is asserted, not tested' (+1 depth). Use the same RCA formula and year as the rest of section 4. If Bangladesh or Viet Nam is missing from the clean file, say so and use the peers only. Register the new chart wherever section 4's other charts are listed for the app (your step 2 found the app picks up every charts/*.json at build time, so no registration is needed, do not edit app/src). Edit only analysis/s4/, charts/s4-*.json (through the scripts), content/s4.md, and reviews/. Another agent is editing analysis/s2 and another analysis/gravity at the same time, so stay in your paths. A later task (F-20261126-12) will switch s4's HS4 names to data/clean/hs_names.csv, so leave the HS4_NAMES dictionary alone.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands). Use the Read tool to read files instead of cat. Keep scratch files under reviews/fix/scratch/F-20261126-6/.

## Section brief (WORKFLOW.md T2.5)
Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart. Compute with and without fuels (HS 27) where relevant. H-O verdict in plain English.

## Your RUBRIC-CHECKLIST.md rows
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP): s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share
- 4.4 Does RCA match the Heckscher-Ohlin prediction? s4-abundance-ratios, s4-endowments-table, s4-chapter-detail (plus your new chart)
- 4.2 (s4-fuel-share is also used here)

## DECISIONS.md items that apply
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- Also settled: Senegal's latest LPI is 2018 (rank 141 of 160). It is not in LPI 2023. So state the LPI year for every country and do not mix years without saying so.
- D11 No internal ids in chart or page text.
- D13 Keep wigs (HS 67) in the top five RCA products.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.

## Wave 1 source reports
reviews/wave1/T1.2.md (trade flow data) and reviews/wave1/T1.1.md (macro, governance and LPI data).

Keep a progress file at reviews/fix/F-20261126-6.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-6.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:35 | Cayden Khullar | human prompt | session a31033d3-5b20-4462-80ce-c1a198d45de7

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-28 22:36 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-7 s5 rounding | session a31033d3-5b20-4462-80ce-c1a198d45de7

```text
You are running queue task F-20261126-7 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: Section 5: Eora export coverage rounded twice (68.3 should be 68.4)
Workflow ref: reviews/verify-report.md (mismatch, section 5). Read that item first.

Done when:
Every s5 value is rounded once, from the unrounded value, at the display step: Senegal's Eora export coverage peak reads 68.4 (raw 68.354) in content/s5.md, analysis/s5/takeaways.md and s5-export-coverage, and the 5 of 160 s5-export-coverage points that moved by 0.1 now match the raw values. Any other s5 chart that rounds a pre-rounded clean value is fixed the same way. analysis/s5/run_all.py byte-identical twice, `python3 scripts/check_content.py s5` and `python3 scripts/check_cited_numbers.py s5` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). T5.1: the clean file keeps 2 decimals, then the chart rounds again. Fix in the analysis step (read more precision or recompute from raw), not by typing the value. If the clean file must change, its cleaner changes too and its manifest row is updated (edit only that row by hand, never run a whole-manifest writer). Edit only analysis/s5/, charts/s5-*.json (through the scripts), content/s5.md (only the changed number), the s5 cleaner and its data/clean file and manifest row if needed, and reviews/. Another agent is editing analysis/s7 and another analysis/s9 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-7/.

## Section brief (WORKFLOW.md T2.6)
- TiVA 2025 as main for SEN and CIV (G1.2): backward vs forward participation 1995-2022.
- Participation vs the 8 TiVA Sub-Saharan economies ("of 8").
- Top sectors by export share and foreign content.
- World Bank sector "forwardness".
- Eora for GHA and MLI with a warning.
- The "sources disagree" box.
- State that no GVC data reaches the oil years.

## Your RUBRIC-CHECKLIST.md rows
- 5.1 Value-added vs gross exports: size of foreign content: s5-value-added-vs-gross, s5-foreign-content-share, s5-sectors-foreign-content, s5-sectors-table, s5-rank-table, analysis/s5/takeaways.md
- 5.2 GVC participation: backward + forward: s5-participation-sen-civ, s5-ssa-participation, s5-rank-table, s5-eora-peers, s5-eora-peers-split, s5-eora-gap-check, s5-export-coverage
- 5.3 Upstream or downstream? s5-forwardness-country, s5-forwardness-sectors, s5-forward-foreign-industries, s5-participation-sen-civ, s5-sources-disagree, s5-wb-sectors-table
- 5.4 Most GVC-integrated sectors: s5-sectors-table, s5-sectors-foreign-content, s5-forwardness-sectors, s5-wb-sectors-table

## DECISIONS.md items that apply
- G1.2 Value chains: OECD TiVA 2025 is the main source for SEN and CIV (1995-2022). UNCTAD-Eora for GHA, MLI and the 1990s, always with a warning. Keep the "sources disagree" box. Never call Senegal "upstream" from Eora alone. Regional ranks in TiVA are "of 8 Sub-Saharan economies".
- D11 No internal ids in chart or page text.
- D16 Manifest rows exist for the six data/clean/gvc_* files.

## Wave 1 source report
reviews/wave1/T1.3.md (global value chain data).

Keep a progress file at reviews/fix/F-20261126-7.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-7.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:37 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-8 s7 DESTA URLs, tariff year | session a31033d3-5b20-4462-80ce-c1a198d45de7

```text
You are running queue task F-20261126-8 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: Section 7: DESTA file URLs, weighted tariff year label
Workflow ref: reviews/verify-report.md (s7 link) and reviews/claims-report.md (caveat 4). Read those items first.

Done when:
(a) s7-agreements and s7-integration-stages cite the DESTA file URLs held in data/MANIFEST.csv, not the downloads landing page.
(b) The trade-weighted tariff of 9.2% is labelled so it matches the WTO tariff profile, either '2025' or '2025 tariffs weighted by 2024 imports', the same way in content/s7.md 7.1, analysis/s7/takeaways.md, s7-tariff-ranks and s7-tariff-peers.
No number changes. analysis/s7/run_all.py byte-identical twice, `python3 scripts/check_content.py s7` and `python3 scripts/check_cited_numbers.py s7` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). WTO profile row: 'Trade weighted average 2025 9.2 12.7 8.3', import row 'Imports in billion US$ 2024 10.6'. Confirm both rows against the saved WTO file in data/raw before labelling. D17(c) still applies: no Guinea-Bissau suspension. F-20261125-11 (waiting on Cayden) also rebuilds s7 later, so leave data/clean/policy_case_facts.csv alone. Edit only analysis/s7/, charts/s7-*.json (through the scripts), content/s7.md (only the tariff year sentence) and reviews/. Another agent is editing analysis/s5 and another analysis/s9 at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-8/.

## Section brief (WORKFLOW.md T2.8)
- MFN applied average 12.0% vs peers (common ECOWAS tariff), bound vs applied, peaks above the 30% binding.
- Agreements table with year in force and scope.
- Integration stage of each bloc: WAEMU customs union plus monetary union, ECOWAS customs union (common tariff since 2015), AfCFTA free trade area.
- NTMs (2012, flagged old). Investment treaties from data/clean/policy_bits.csv. SEZs (2017 law). Restrictions and controversies.
- Official-text facts carry pending_clearance (G1.9).

## Your RUBRIC-CHECKLIST.md rows
- 7.1 WTO membership, average MFN applied tariff, peak tariffs: s7-tariff-peers, s7-tariff-ranks, s7-bound-applied, s7-cet-bands, s7-market-access, analysis/s7/takeaways.md
- 7.2 PTAs: partner, year in force, scope: s7-agreements (pending G1.9), s7-market-access
- 7.3 Regional bloc and stage of integration: s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands
- (7.4 to 7.7 are not touched by this task.)

## DECISIONS.md items that apply
- G1.9 Official texts (ECOWAS, AU, AfCFTA Secretariat, USTR, Federal Register, Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Facts resting on them carry pending_clearance. The WTO is an approved source.
- D11 No internal ids in chart or page text.
- D17(c) Leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d) "of these 15" in the AfCFTA sentence stays.
- Also settled: Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.

## Wave 1 source reports
reviews/wave1/T1.5.md (policy and national data) and reviews/wave1/T1.7.md (trade policy research brief).

Keep a progress file at reviews/fix/F-20261126-8.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-8.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:37 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261126-9 s9 verdict first | session a31033d3-5b20-4462-80ce-c1a198d45de7

```text
You are running queue task F-20261126-9 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: Section 9: verdict first, crude buyers wording, Dutch disease citation, non-oil definition
Workflow ref: reviews/grade-report.md (generalities and "Smaller items"), reviews/claims-report.md (failed item 2, caveat 5), reviews/verify-report.md (minor, non-oil). Read those items first.

Done when:
(a) The case study verdict (no Dutch disease visible yet, the live risk is fiscal, D5) is stated in the first paragraph of content/s9.md, with its data limits.
(b) In 9.1 "Where the first crude went" the Netherlands and Spain shares are marked as BACI by value, and BCEAO's by-volume order is given correctly (China 65.0%, Italy 16.2%), each traced to its file.
(c) The sentence on how Dutch disease got its name cites an approved source saved in data/raw, or is dropped.
(d) "Non-oil exports" (total minus HS 2709 to 2711) is defined in the page text where first used.
No other number changes. analysis/s9/run_all.py byte-identical twice, `python3 scripts/check_content.py s9` and `python3 scripts/check_cited_numbers.py s9` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: the verdict "arrives 25,000 pixels down the page" (-1 with the 19-month caveat). G1.1, D2 and D5 apply. D2 currently names only debt and current account ratios on IMF, World Bank or BCEAO GDP. Do not widen it, that is Cayden's call (NEEDS-YOU). Confirm China 65.0% and Italy 16.2% from the saved BCEAO file before writing them (never type a number from this prompt). Edit only analysis/s9/, charts/s9-*.json (through the scripts), content/s9.md and reviews/. Another agent is editing analysis/s5 and another analysis/s7 at the same time, so stay in your paths.

## Rules
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files (and saved data/raw files for quotes). Never type a number.
- Code in analysis/s9/, chart files in charts/, answers in analysis/s9/takeaways.md.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/F-20261126-9.md. The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-9/.
- Approved sources only (SOURCES.md). If the Dutch disease naming sentence has no approved saved source, drop it rather than add a new source.

## Section brief (WORKFLOW.md T2.9)
- Oil arrival (exports by product 2019-2025, destinations, and a month-by-month ramp-up from ANSD).
- Real exchange rate vs inflation gap with the euro area (the peg twist).
- Non-oil vs headline growth. Debt and fiscal context. Current account swing. What to watch.
- Frame: "early evidence and the risks to watch" (G1.1).

## Your RUBRIC-CHECKLIST.md rows
- 9.1 One policy, shock or episode distinctive to Senegal: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, analysis/s9/takeaways.md
- 9.2 Argued with our own data, limits stated: 13 s9 charts (s9-export-mix, s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account, s9-oil-destinations, s9-what-to-watch). 10 limits stated in analysis/s9/takeaways.md

## DECISIONS.md items that apply
- G1.1 Case study = oil and gas under the CFA peg, "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." Limits: 19 months of production in the annual data (June 2024 to December 2025) and 28 months in ANSD's monthly data to September 2026, as computed.
- D2 Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, an exception to G1.3, footnoted on every chart. Do not widen.
- D3 Keep both the World Bank "already at capacity" quote and ANSD's 2026 crude tonnes, side by side.
- D4 Production months are the computed counts (19 annual, 28 monthly).
- D5 Verdict accepted as written: no Dutch disease visible yet, the live risk is fiscal.
- D6 ANSD late-2025 totals: the June 2026 re-posting.
- D11 No internal ids in chart or page text.
- G1.5 BACI for product mix and partners.

## Wave 1 source reports
reviews/wave1/T1.8.md (case study scoping) and reviews/wave1/T1.5.md (policy and national data, BCEAO).

Keep a progress file at reviews/fix/F-20261126-9.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-9.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:55 | Cayden Khullar | human prompt | session bec61417-e191-44a9-b2fd-96d7bcb2da37

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-28 22:56 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-10 s6 page order | session bec61417-e191-44a9-b2fd-96d7bcb2da37

```text
You are running queue task F-20261126-10 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: Section 6: open the FDI page with inflows, not the 26-row exclusion list
Workflow ref: reviews/grade-report.md section 2 "Smaller items" (and the Data quality row: "the FDI page opening with a 26-row exclusion list"). Read that item first.

Done when:
content/s6.md opens with the inflows chart and its answer, and the s6-rank-exclusions table moves to the end of the page (or right after the rank table), with the rank rule (D7) still stated in one or two sentences before the first rank. Every chart and rubric answer on the page is still there. `python3 scripts/check_content.py s6` and `python3 scripts/check_cited_numbers.py s6` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes, `npm --prefix app run build` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: "the FDI page opening with a 26-row exclusion list" (part of -2 data quality polish). This is a page order change, no numbers or chart files change. D7 and D8 apply. Edit only content/s6.md and reviews/. Another agent is editing analysis/s4 and another app/ at the same time, so stay in your paths. Before and after, list every [[chart:...]] placeholder in content/s6.md and confirm the same set is present (only order changes). If the app build fails for a reason in app/ that is not yours, note it and do not edit app/.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-10/.

## Section brief (WORKFLOW.md T2.7)
- Inflows % of WDI GDP, 2003-2025, with 2025 shown preliminary (G1.3, G1.4).
- Debt vs equity split (the oil-and-gas loans story).
- Stock by source: official 2022 and derived 2024, with the immediate vs ultimate investor caveat.
- 2024 flows by sector (BCEAO, the only sector data).
- Greenfield vs M&A vs peers.
- Outward FDI by destination and % of GDP.
- Ranks exclude economies under 1 million people and known financial centers (state the rule).
- "What foreign firms are looking for": resource-seeking plus market-seeking, argued from the data.

## Your RUBRIC-CHECKLIST.md rows
- 6.1 FDI inflows % GDP, 15-20 year series: s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions, analysis/s6/takeaways.md. 2025 shown as preliminary (G1.4). Gate 2: the rank rule
- 6.2 FDI stock by source country: s6-stock-by-source, s6-stock-source-mirror, s6-stock-source-trend, s6-inward-stock-gdp, s6-rank-table
- 6.3 FDI stock by sector: partly answered: s6-flows-by-sector, s6-waemu-stock-by-sector, s6-fdi-motives (limit stated)
- 6.4 Greenfield vs M&A if available: s6-greenfield-ma, s6-greenfield-ma-peers, s6-rank-table
- 6.5 What does the sector pattern say foreign firms are looking for? s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend. Gate 2: the motive grouping
- 6.6 Does Senegal invest abroad? Where, which sectors? Partly answered: s6-outward-destinations, s6-outward-stock-gdp
- 6.7 Outward FDI relative to GDP: s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table

## DECISIONS.md items that apply
- G1.3 GDP basis = World Bank WDI for every "% of GDP", including FDI.
- G1.4 2025 FDI shown, labeled preliminary.
- D7 FDI rank rule approved: leave out economies under 1 million people and UNCTAD's 24 financial centres (UK kept), with all-economy ranks alongside. The section 6 page states the rule.
- D8 FDI motive grouping approved (our grouping of BCEAO's sector names). The section 6 page states the grouping.
- D11 No internal ids in chart or page text.

## Wave 1 source report
reviews/wave1/T1.4.md (FDI data).

Keep a progress file at reviews/fix/F-20261126-10.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-10.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:56 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261126-11 wide tables at 1440 | session bec61417-e191-44a9-b2fd-96d7bcb2da37

```text
You are running queue task F-20261126-11 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: App: wide tables clipped at 1440 px
Workflow ref: reviews/grade-report.md section 2 item 2(e), and the table row near line 148 of the same report. Read those first. The grader wrote: "App table component: s7-agreements, s7-integration-stages and s3-concentration-table are clipped at 1440 px with the last column cut mid-word. Wrap the text or split the table so no column is hidden on a laptop." And: "Clipped at the right edge at 1440 px, last column cut mid-word, with only a small 'scroll sideways' hint. Fine on the phone."

Done when:
At 1440x900 every column of s7-agreements, s7-integration-stages and s3-concentration-table is fully visible without a hidden last column (text wraps, or the table fits), checked by screenshots. Phone views (390x844) keep the sideways scroll and hint. `npm run build` and `npm run test:render` pass (in app/), `python3 scripts/validate_charts.py` passes, and no chart JSON, analysis, content or data file changed.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Fix in app/ only. Do not deploy (no vercel commands). An earlier fix (see reviews/fix/scratch/table_overflow_cue.mjs and table_scroll_states.mjs, and the F-20261125-* progress files that touched the table component) added the scroll hint and edge fades. Keep that behaviour for phones. Prefer a general fix in the table component (e.g. wrapping long cell text, sensible column widths, letting the table use the full content width on desktop) over special-casing the three ids, and check that other table charts did not get worse at 1440 and 390. Save before and after screenshots of the three tables at 1440x900 and 390x844 under reviews/fix/scratch/F-20261126-11/. Another agent is editing content/s6.md and another analysis/s4 at the same time, so stay in app/ and reviews/. Note that app/ build may copy chart files (prebuild sync), which is fine; do not hand-edit chart copies.

## Rules
- Read CLAUDE.md and DECISIONS.md first. D11: no internal ids in reader-facing text.
- No heavy new dependencies. Plain-English text, short sentences, no em dashes or semicolons in any reader-facing text you add.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Use `npm --prefix app run build` and `npm --prefix app run test:render` rather than cd chains. Run Python as `.venv/bin/python <repo-relative script>`. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-11/.
- If you start a local dev or preview server for screenshots, stop it when done.

## Your RUBRIC-CHECKLIST.md rows
Data quality (sources used, quality of visuals): the grader's "visible polish defects: clipped wide tables" item. Rows 3.x (s3-concentration-table) and 7.2 / 7.3 (s7-agreements, s7-integration-stages) are displayed by these tables. Their content must not change.

## DECISIONS.md items that apply
- D11 No internal ids in chart or page text.
- G1.9: s7-agreements and s7-integration-stages carry pending_clearance notes. Keep those notes visible.

## Wave 1 source reports
None for this app task.

Keep a progress file at reviews/fix/F-20261126-11.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-11.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 22:56 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-12 s4 HS4 names | session bec61417-e191-44a9-b2fd-96d7bcb2da37

```text
You are running queue task F-20261126-12 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sat Nov 28 2026.

## Task: Section 4: read HS4 names from data/clean/hs_names.csv, not a typed dictionary
Workflow ref: reviews/fix/F-20261126-4.md and reviews/ai-checks/F-20261126-4.md (candidate 1). Read those first.

Done when:
analysis/s4 takes every HS4 heading name from data/clean/hs_names.csv (built by F-20261126-4 from the UN Comtrade HS 2002 reference) with the same shortening rule as short_heading_name in analysis/s3/common.py (import it, do not retype names), and the typed HS4_NAMES dictionary in analysis/s4/common.py is gone. Names in s4 charts and content/s4.md match the s3 tables for the same heading. No number changes. analysis/s4/run_all.py byte-identical twice, analysis/s4/verify_outputs.py, `python3 scripts/check_content.py s4` and `python3 scripts/check_cited_numbers.py s4` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2), from F-20261126-4: s4-chapter-detail names its lead HS4 headings from a dictionary typed into analysis/s4/common.py, so s3 and s4 can name the same heading differently, and the names were never traced to a raw file. F-20261126-6 (also s4) is done and added s4-labour-rca-lpi; keep that chart's numbers unchanged. Edit only analysis/s4/, charts/s4-*.json (through the scripts), content/s4.md (only sentences whose product names change) and reviews/. Do not edit analysis/s3/ or data/clean/hs_names.csv. Before you change anything, hash every charts/s4-*.json and save the list under your scratch folder, then after the change diff every s4 chart and confirm only name strings moved, never a number. Another agent is editing content/s6.md and another app/ at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-12/.

## Section brief (WORKFLOW.md T2.5)
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (zmid).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures.
- H-O verdict in plain English.

## Your RUBRIC-CHECKLIST.md rows
- 4.1 RCA by sector, compared with 2-3 regional peers: s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-chapter-detail, s4-rca-fuels-effect, analysis/s4/takeaways.md
- 4.2 Has comparative advantage shifted over the past decade? s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend
- 4.3 Labor-abundant, capital-abundant or resource-rich? s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share
- 4.4 Does RCA match the Heckscher-Ohlin prediction? s4-abundance-ratios, s4-endowments-table, s4-chapter-detail
- 4.5 What exporters look like (optional, no data, stated in takeaways)

## DECISIONS.md items that apply
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- D11 No internal ids in chart or page text.
- D13 Keep wigs (HS 67) in the top five RCA products. The section 4 page says why a small product can have a high RCA.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.
- Rule 1 in CLAUDE.md: every name/number traces to a raw file listed in data/MANIFEST.csv. This task exists because the HS4 names did not.

## Wave 1 source reports
reviews/wave1/T1.1.md (trade data, BACI) and reviews/wave1/T1.6.md if it covers PWT/endowments.

Keep a progress file at reviews/fix/F-20261126-12.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-12.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-28 23:14 | Cayden Khullar | human prompt | session f79b70fb-1d62-4318-aa5d-4b7820c0df3e

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 02:33 | Cayden Khullar | human prompt | session 2bd358ad-a6e2-4fa4-86c1-7891c12539e8

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 02:34 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261126-10 s6 page order | session 2bd358ad-a6e2-4fa4-86c1-7891c12539e8

```text
You are running queue task F-20261126-10 (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 (Nov 28 23:00) was cut off by the usage limit after writing only the plan. Your progress file reviews/fix/F-20261126-10.md already exists with the plan and no steps ticked. Read it and continue from it, do not start over. content/s6.md has not been changed yet.

## Task: Section 6: open the FDI page with inflows, not the 26-row exclusion list
Workflow ref: reviews/grade-report.md section 2 "Smaller items" (and the Data quality row: "the FDI page opening with a 26-row exclusion list"). Read that item first.

Done when:
content/s6.md opens with the inflows chart and its answer, and the s6-rank-exclusions table moves to the end of the page (or right after the rank table), with the rank rule (D7) still stated in one or two sentences before the first rank. Every chart and rubric answer on the page is still there. `python3 scripts/check_content.py s6` and `python3 scripts/check_cited_numbers.py s6` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes, `npm --prefix app run build` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Grader: "the FDI page opening with a 26-row exclusion list" (part of -2 data quality polish). This is a page order change, no numbers or chart files change. D7 and D8 apply. Edit only content/s6.md and reviews/. Another agent is editing analysis/s4 and another app/ at the same time, so stay in your paths. Before and after, list every [[chart:...]] placeholder in content/s6.md and confirm the same set is present (only order changes). If the app build fails for a reason in app/ that is not yours, note it and do not edit app/.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no brace expansion like `{a,b}`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-10/.

## Section brief (WORKFLOW.md T2.7)
- Inflows % of WDI GDP, 2003-2025, with 2025 shown preliminary (G1.3, G1.4).
- Debt vs equity split (the oil-and-gas loans story).
- Stock by source: official 2022 and derived 2024, with the immediate vs ultimate investor caveat.
- 2024 flows by sector (BCEAO, the only sector data).
- Greenfield vs M&A vs peers.
- Outward FDI by destination and % of GDP.
- Ranks exclude economies under 1 million people and known financial centers (state the rule).
- "What foreign firms are looking for": resource-seeking plus market-seeking, argued from the data.

## Your RUBRIC-CHECKLIST.md rows
- 6.1 FDI inflows % GDP, 15-20 year series: s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions, analysis/s6/takeaways.md. 2025 shown as preliminary (G1.4). Gate 2: the rank rule
- 6.2 FDI stock by source country: s6-stock-by-source, s6-stock-source-mirror, s6-stock-source-trend, s6-inward-stock-gdp, s6-rank-table
- 6.3 FDI stock by sector: partly answered: s6-flows-by-sector, s6-waemu-stock-by-sector, s6-fdi-motives (limit stated)
- 6.4 Greenfield vs M&A if available: s6-greenfield-ma, s6-greenfield-ma-peers, s6-rank-table
- 6.5 What does the sector pattern say foreign firms are looking for? s6-fdi-motives, s6-flows-by-sector, s6-inflows-by-instrument, s6-debt-share-stock, s6-stock-source-trend. Gate 2: the motive grouping
- 6.6 Does Senegal invest abroad? Where, which sectors? Partly answered: s6-outward-destinations, s6-outward-stock-gdp
- 6.7 Outward FDI relative to GDP: s6-outward-stock-gdp, s6-outflows-gdp, s6-rank-table

## DECISIONS.md items that apply
- G1.3 GDP basis = World Bank WDI for every "% of GDP", including FDI.
- G1.4 2025 FDI shown, labeled preliminary.
- D7 FDI rank rule approved: leave out economies under 1 million people and UNCTAD's 24 financial centres (UK kept), with all-economy ranks alongside. The section 6 page states the rule.
- D8 FDI motive grouping approved (our grouping of BCEAO's sector names). The section 6 page states the grouping.
- D11 No internal ids in chart or page text.

## Wave 1 source report
reviews/wave1/T1.4.md (FDI data).

Keep a progress file at reviews/fix/F-20261126-10.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-10.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-29 02:34 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261126-11 wide tables at 1440 | session 2bd358ad-a6e2-4fa4-86c1-7891c12539e8

```text
You are running queue task F-20261126-11 (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 (Nov 28 23:00) was cut off by the usage limit after writing only the plan. Your progress file reviews/fix/F-20261126-11.md already exists with the plan and no steps ticked, and reviews/fix/scratch/F-20261126-11/ may hold partial scratch files from attempt 1. Read them and continue, do not start over. No app/ source file has been changed yet.

## Task: App: wide tables clipped at 1440 px
Workflow ref: reviews/grade-report.md section 2 item 2(e), and the table row near line 148 of the same report. Read those first. The grader wrote: "App table component: s7-agreements, s7-integration-stages and s3-concentration-table are clipped at 1440 px with the last column cut mid-word. Wrap the text or split the table so no column is hidden on a laptop." And: "Clipped at the right edge at 1440 px, last column cut mid-word, with only a small 'scroll sideways' hint. Fine on the phone."

Done when:
At 1440x900 every column of s7-agreements, s7-integration-stages and s3-concentration-table is fully visible without a hidden last column (text wraps, or the table fits), checked by screenshots. Phone views (390x844) keep the sideways scroll and hint. `npm run build` and `npm run test:render` pass (in app/), `python3 scripts/validate_charts.py` passes, and no chart JSON, analysis, content or data file changed.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2). Fix in app/ only. Do not deploy (no vercel commands). An earlier fix (see reviews/fix/scratch/table_overflow_cue.mjs and table_scroll_states.mjs, and the F-20261125-* progress files that touched the table component) added the scroll hint and edge fades. Keep that behaviour for phones. Prefer a general fix in the table component (e.g. wrapping long cell text, sensible column widths, letting the table use the full content width on desktop) over special-casing the three ids, and check that other table charts did not get worse at 1440 and 390. Save before and after screenshots of the three tables at 1440x900 and 390x844 under reviews/fix/scratch/F-20261126-11/. Another agent is editing content/s6.md and another analysis/s4 at the same time, so stay in app/ and reviews/. Note that app/ build may copy chart files (prebuild sync), which is fine; do not hand-edit chart copies.

## Rules
- Read CLAUDE.md and DECISIONS.md first. D11: no internal ids in reader-facing text.
- No heavy new dependencies. Plain-English text, short sentences, no em dashes or semicolons in any reader-facing text you add.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no brace expansion like `{a,b}`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Use `npm --prefix app run build` and `npm --prefix app run test:render` rather than cd chains. Run Python as `.venv/bin/python <repo-relative script>`. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-11/.
- If you start a local dev or preview server for screenshots, stop it when done.

## Your RUBRIC-CHECKLIST.md rows
Data quality (sources used, quality of visuals): the grader's "visible polish defects: clipped wide tables" item. Rows 3.x (s3-concentration-table) and 7.2 / 7.3 (s7-agreements, s7-integration-stages) are displayed by these tables. Their content must not change.

## DECISIONS.md items that apply
- D11 No internal ids in chart or page text.
- G1.9: s7-agreements and s7-integration-stages carry pending_clearance notes. Keep those notes visible.

## Wave 1 source reports
None for this app task.

Keep a progress file at reviews/fix/F-20261126-11.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-11.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-29 02:35 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261126-12 s4 HS4 names | session 2bd358ad-a6e2-4fa4-86c1-7891c12539e8

```text
You are running queue task F-20261126-12 (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 (Nov 28 23:00) was cut off by the usage limit after writing only the plan. Your progress file reviews/fix/F-20261126-12.md already exists with the plan and no steps ticked, and reviews/fix/scratch/F-20261126-12/ may hold partial scratch files (for example chart hashes) from attempt 1. Read them and continue, do not start over. No analysis/s4, chart or content file has been changed yet, so any saved hashes are still a valid baseline (re-hash if unsure).

## Task: Section 4: read HS4 names from data/clean/hs_names.csv, not a typed dictionary
Workflow ref: reviews/fix/F-20261126-4.md and reviews/ai-checks/F-20261126-4.md (candidate 1). Read those first.

Done when:
analysis/s4 takes every HS4 heading name from data/clean/hs_names.csv (built by F-20261126-4 from the UN Comtrade HS 2002 reference) with the same shortening rule as short_heading_name in analysis/s3/common.py (import it, do not retype names), and the typed HS4_NAMES dictionary in analysis/s4/common.py is gone. Names in s4 charts and content/s4.md match the s3 tables for the same heading. No number changes. analysis/s4/run_all.py byte-identical twice, analysis/s4/verify_outputs.py, `python3 scripts/check_content.py s4` and `python3 scripts/check_cited_numbers.py s4` pass, `python3 scripts/find_internal_ids.py` clean, `python3 scripts/validate_charts.py` passes.

Task notes (from the queue): Added Nov 26 by the orchestrator (T5.4 fix round 2), from F-20261126-4: s4-chapter-detail names its lead HS4 headings from a dictionary typed into analysis/s4/common.py, so s3 and s4 can name the same heading differently, and the names were never traced to a raw file. F-20261126-6 (also s4) is done and added s4-labour-rca-lpi; keep that chart's numbers unchanged. Edit only analysis/s4/, charts/s4-*.json (through the scripts), content/s4.md (only sentences whose product names change) and reviews/. Do not edit analysis/s3/ or data/clean/hs_names.csv. Before you change anything, hash every charts/s4-*.json and save the list under your scratch folder, then after the change diff every s4 chart and confirm only name strings moved, never a number. Another agent is editing content/s6.md and another app/ at the same time, so stay in your paths.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no brace expansion like `{a,b}`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Keep scratch files and one-off scripts under reviews/fix/scratch/F-20261126-12/.

## Section brief (WORKFLOW.md T2.5)
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (zmid).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures.
- H-O verdict in plain English.

## Your RUBRIC-CHECKLIST.md rows
- 4.1 RCA by sector, compared with 2-3 regional peers: s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-chapter-detail, s4-rca-fuels-effect, analysis/s4/takeaways.md
- 4.2 Has comparative advantage shifted over the past decade? s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend
- 4.3 Labor-abundant, capital-abundant or resource-rich? s4-endowments-table, s4-capital-per-worker, s4-capital-per-worker-trend, s4-abundance-ratios, s4-resource-rents, s4-fuel-share
- 4.4 Does RCA match the Heckscher-Ohlin prediction? s4-abundance-ratios, s4-endowments-table, s4-chapter-detail
- 4.5 What exporters look like (optional, no data, stated in takeaways)

## DECISIONS.md items that apply
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003.
- D11 No internal ids in chart or page text.
- D13 Keep wigs (HS 67) in the top five RCA products. The section 4 page says why a small product can have a high RCA.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.
- Rule 1 in CLAUDE.md: every name/number traces to a raw file listed in data/MANIFEST.csv. This task exists because the HS4 names did not.

## Wave 1 source reports
reviews/wave1/T1.1.md (trade data, BACI) and reviews/wave1/T1.6.md if it covers PWT/endowments.

Keep a progress file at reviews/fix/F-20261126-12.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261126-12.md. When finished, reply with a short summary: what changed, the check results, and anything you could not do.
```

### 2026-11-29 03:35 | Cayden Khullar | human prompt | session 1f144a67-e98f-48d2-b07e-8ee62a83fd6c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 03:37 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier re-check | session 1f144a67-e98f-48d2-b07e-8ee62a83fd6c

```text
Task T5.1, Number verifier (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Re-derive every number and check headline numbers against the original sites." Output: `reviews/verify-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo; its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. The site's numbers live in `content/*.md`, `analysis/*/takeaways.md` and `charts/*.json`. Raw files are in `data/raw/`, listed with URL and download date in `data/MANIFEST.csv`. Rules for the project are in `CLAUDE.md`, allowed sources in `SOURCES.md`, approved decisions in `DECISIONS.md`.

What to do:
- Re-derive every number shown on the site from `data/raw` (independently, your own code), and report match / mismatch / untraceable for each, with the file and value.
- Check that every chart's source URL and download date matches `data/MANIFEST.csv`.
- Check headline numbers against the original public sites.
- Be complete: earlier passes left some rows "not re-derived" (s3 and s4 peer columns, product mixes, heatmaps). Re-derive those too this time.
- Run Python with `.venv/bin/python` (system python3 has no pandas).

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.1-r3.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, pipes into loops, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/` and run it with `.venv/bin/python` or `node`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.1-r3.md`. If it already exists, resume from it. Update it after each section so a cut-off run can resume.

Finish with a short summary: counts of match / mismatch / untraceable / not re-derived, citation check result, and the list of mismatches.
```

### 2026-11-29 03:37 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker re-check | session 1f144a67-e98f-48d2-b07e-8ee62a83fd6c

```text
Task T5.2, Claim checker (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Check every claim, date and ranking." Output: `reviews/claims-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo; its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md`, `analysis/*/takeaways.md` and the text fields of `charts/*.json`. Allowed sources are in `SOURCES.md` (Approved list, plus items pending clearance). Approved decisions are in `DECISIONS.md`, project rules in `CLAUDE.md`, raw files in `data/raw/` with `data/MANIFEST.csv`.

What to do:
- Check every written fact, date, agreement and ranking on the site against approved sources. For each claim report supported / wrong / unsupported, with the source and where it appears.
- Flag any claim that rests on a source not on the Approved list, or that contradicts a decision in `DECISIONS.md`.
- Facts resting on a source still pending clearance should carry a pending-clearance note. Flag any that do not.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.2-r3.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python`. Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.2-r3.md`. If it already exists, resume from it. Update it after each page so a cut-off run can resume.

Finish with a short summary: counts of supported / wrong / unsupported / caveats, and the list of wrong and unsupported claims.
```

### 2026-11-29 03:37 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader re-check | session 1f144a67-e98f-48d2-b07e-8ee62a83fd6c

```text
Task T5.3, Grade as Ramondo (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Grade as Ramondo." Output: `reviews/grade-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo). Serve it locally to look at and screenshot pages if you can. Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md` and charts in `charts/*.json`. The requirements are in `RUBRIC-CHECKLIST.md` (grade every row). Her guidelines PDF is read-only at `~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/` (never write there). Approved decisions: `DECISIONS.md`. Project rules: `CLAUDE.md`.

What to do:
- Grade the site the way Professor Ramondo would, using her rubric weights, on the 80% you can see (data quality 25, depth of trade and FDI analysis 35, case study and country generalities 20). The group 20% is not yours to grade.
- Give a score per rubric part and a total out of 100 on the visible 80%.
- List the highest-value fixes, ranked by points gained, each with what to change and where. Mark which ones only Cayden can do.

Rules:
- Write ONLY under `reviews/`. Screenshots go in `reviews/wave5/screens/` and scratch in `reviews/wave5/scratch/`, both with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files. If you start a local server, stop it when you finish.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.3-r3.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.3-r3.md`. If it already exists, resume from it. Update it after each step so a cut-off run can resume.

Finish with a short summary: the score by part and total, and the top 5 fixes with points.
```

### 2026-11-29 07:33 | Cayden Khullar | human prompt | session 50c4236d-8e36-4312-9096-7e9a1987026c

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 07:34 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier resume | session 50c4236d-8e36-4312-9096-7e9a1987026c

```text
Task T5.1, Number verifier (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Re-derive every number and check headline numbers against the original sites." Output: `reviews/verify-report.md` (overwrite it). Done when that report is written.

RESUME: an earlier run of this task was cut off by a usage limit. Your progress file `reviews/wave5/T5.1-r3.md` already exists. Read it first and continue from the first unticked step. Do not redo ticked steps. Reuse the scratch scripts and outputs it names (`reviews/wave5/scratch/r3_*`, `reviews/wave5/scratch/r3_out/`). The BACI raw zip and its aggregate are already in `reviews/wave5/scratch/r3_baci/`.

Where the site is: the local build in `app/dist/` (its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. The site's numbers live in `content/*.md`, `analysis/*/takeaways.md` and `charts/*.json`. Raw files are in `data/raw/`, listed with URL and download date in `data/MANIFEST.csv`. Rules for the project are in `CLAUDE.md`, allowed sources in `SOURCES.md`, approved decisions in `DECISIONS.md`.

What to do:
- Re-derive every number shown on the site from `data/raw` (independently, your own code), and report match / mismatch / untraceable for each, with the file and value.
- Check that every chart's source URL and download date matches `data/MANIFEST.csv`.
- Check headline numbers against the original public sites.
- Be complete: earlier passes left some rows "not re-derived" (s3 and s4 peer columns, product mixes, heatmaps). Re-derive those too this time.
- Run Python with `.venv/bin/python` (system python3 has no pandas).
- Usage limits can cut you off. Work section by section and write results to the progress file after each one. If time looks short, write `reviews/verify-report.md` with what is done so far (clearly marking sections not yet checked) rather than leaving it unwritten, then keep going and update it.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.1-r3.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, pipes into loops, heredocs, shell variables or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/` and run it with `.venv/bin/python` or `node`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.1-r3.md`. If it already exists, resume from it. Update it after each section so a cut-off run can resume.

Finish with a short summary: counts of match / mismatch / untraceable / not re-derived, citation check result, and the list of mismatches.
```

### 2026-11-29 07:34 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker resume | session 50c4236d-8e36-4312-9096-7e9a1987026c

```text
Task T5.2, Claim checker (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Check every claim, date and ranking." Output: `reviews/claims-report.md` (overwrite it). Done when that report is written.

RESUME: an earlier run of this task was cut off by a usage limit. Your progress file `reviews/wave5/T5.2-r3.md` already exists. Read it first and continue from the first unticked step (app/src page text, then write the report and the AI-check candidates). Do not redo ticked steps. The source checks and findings already logged there are your evidence. Write `reviews/claims-report.md` early and update it, so a cut-off does not lose the work.

Where the site is: the local build in `app/dist/` (its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md`, `analysis/*/takeaways.md` and the text fields of `charts/*.json`. Allowed sources are in `SOURCES.md` (Approved list, plus items pending clearance). Approved decisions are in `DECISIONS.md`, project rules in `CLAUDE.md`, raw files in `data/raw/` with `data/MANIFEST.csv`.

What to do:
- Check every written fact, date, agreement and ranking on the site against approved sources. For each claim report supported / wrong / unsupported, with the source and where it appears.
- Flag any claim that rests on a source not on the Approved list, or that contradicts a decision in `DECISIONS.md`.
- Facts resting on a source still pending clearance should carry a pending-clearance note. Flag any that do not.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.2-r3.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python`. Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, heredocs, shell variables or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.2-r3.md`. If it already exists, resume from it. Update it after each page so a cut-off run can resume.

Finish with a short summary: counts of supported / wrong / unsupported / caveats, and the list of wrong and unsupported claims.
```

### 2026-11-29 07:34 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader resume | session 50c4236d-8e36-4312-9096-7e9a1987026c

```text
Task T5.3, Grade as Ramondo (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Grade as Ramondo." Output: `reviews/grade-report.md` (overwrite it). Done when that report is written.

RESUME: an earlier run of this task was cut off by a usage limit. Your progress file `reviews/wave5/T5.3-r3.md` already exists. Read it first and continue from the first unticked step. Steps 1 to 8 are done and `reviews/grade-report.md` and `reviews/ai-checks/T5.3-r3.md` are written. What is left is step 9: the screenshot job for /charts and /prompt-log was cut off. Check whether `reviews/wave5/scratch/r3_dom_report.json` exists and is complete. If it is, run `node reviews/wave5/scratch/r3_dom_summary.mjs`. If not, re-run only what is missing (or the whole `r3_shots.mjs` if needed). Read the summary and the /charts and /prompt-log screenshots, patch the report's "Rendering check" line and anything else that differs, and set Status: done. Do not regrade from scratch unless you find something that changes the score.

Where the site is: the local build in `app/dist/`. Serve it locally to look at and screenshot pages. Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md` and charts in `charts/*.json`. The requirements are in `RUBRIC-CHECKLIST.md` (grade every row). Her guidelines PDF is read-only at `~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/` (never write there). Approved decisions: `DECISIONS.md`. Project rules: `CLAUDE.md`.

What to do:
- Grade the site the way Professor Ramondo would, using her rubric weights, on the 80% you can see (data quality 25, depth of trade and FDI analysis 35, case study and country generalities 20). The group 20% is not yours to grade.
- Give a score per rubric part and a total out of 100 on the visible 80%.
- List the highest-value fixes, ranked by points gained, each with what to change and where. Mark which ones only Cayden can do.

Rules:
- Write ONLY under `reviews/`. Screenshots go in `reviews/wave5/screens/` and scratch in `reviews/wave5/scratch/`, both with an `r3_` prefix. Do not edit content, charts, analysis, data, app or queue files. If you start a local server, stop it when you finish (the r3_shots.mjs script closes its own server and browser).
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.3-r3.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, heredocs, shell variables or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.3-r3.md`. If it already exists, resume from it. Update it after each step so a cut-off run can resume.

Finish with a short summary: the score by part and total, and the top 5 fixes with points.
```

### 2026-11-29 09:12 | Cayden Khullar | human prompt | session 69b40c69-68a0-4cd9-88b2-47bdb7042097

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 09:13 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | D-AUDIT design audit | session 69b40c69-68a0-4cd9-88b2-47bdb7042097

```text
You are running queue task D-AUDIT (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: Design audit: top 10 changes ranked by reader and grade impact
Workflow ref: inbox/processed/design-track.md task 1 (Cayden's note). Read it first. Its text for this task:
"D-AUDIT. Read-only. Open every page at 1440x900 and 390x844, take screenshots, and write reviews/design/audit.md: the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files, and the risk. No file changes outside reviews/design/."
Goal (from the note): make the site read better, feel more intuitive and interactive, and flow better, without changing any facts, numbers or rubric answers. The grader marked us down for readability and page length, so this should also help the score.

Done when:
reviews/design/audit.md lists the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files and the risk, based on screenshots of every page at 1440x900 and 390x844 saved under reviews/design/. No file changes outside reviews/design/.

Task notes (from the queue): Read-only audit. The grader marked us down for readability and page length (sections 3, 7 and 9 could lose about a quarter, see reviews/grade-report.md). Fix round 2 is done. Consider Cayden's ideas listed under D-BUILD in inbox/processed/design-track.md (Rubric map page, Key findings box per section built only from existing takeaways text, collapsible chart notes and sources, sticky section navigation with progress, takeaway-first chart cards, a home page that tells the story of oil boom then debt then case study, scroll-story feel on the case study if it fits, better phone layout, tap targets and tables). For each of your top 10, say whether it is one of those ideas, and flag any idea you would NOT do and why. The follow-up task D-BUILD will implement your list on a `design` branch, editing only app/ (never content/, charts/, analysis/, data/ or config/), so every item must be buildable in app/ alone. Say so if an item would need a content change.

## How to view the site (important)
- The live site (https://ec391-senegal-app.vercel.app) is an older build from Nov 28 and misses the fix round 2 layout changes. Audit the CURRENT main checkout instead.
- Do NOT run `npm run build` or `npm run dev` in app/: their pre-step re-syncs chart data while two other agents are editing content and charts right now. Instead run `npm --prefix app run preview` only if app/dist exists and is recent, or else run `npm --prefix app run data` is also not allowed. If app/dist is missing or stale, say so in the progress file and use `npx --prefix app vite build --outDir ../reviews/design/dist` style output only if it writes nothing outside reviews/design/ (app/dist and app/public/data are git-ignored, so a build into app/dist is acceptable too, but never commit or edit tracked app/ files). Pick the simplest option that changes no tracked file outside reviews/design/.
- Earlier tasks drove headless Chrome with Node scripts. Reuse their pattern: see reviews/fix/scratch/F-20261126-11/all_tables.mjs and app/scripts/test-render.mjs. Put your scripts under reviews/design/scratch/.
- Screenshot every route (home, s1 to s7, gravity, s9, methods, prompt log, and any other route in app/src) full-page at 1440x900 and 390x844, saved as reviews/design/shots/<route>-1440.png and <route>-390.png. Also measure page length (scroll height) per route so you can rank the long pages.
- Stop any server you start when done.

## Rules
- Read CLAUDE.md and DECISIONS.md first. D11: no internal ids in reader-facing text.
- Write only under reviews/design/. Do not edit app/, content/, charts/, analysis/, data/, config/ or queue/.
- No facts, numbers or rubric answers may change through any recommendation. Every rubric answer in RUBRIC-CHECKLIST.md must still render.
- Plain English in the audit, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no brace expansion like `{a,b}`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Node scripts as `node reviews/design/scratch/<file>.mjs`. Use the Read tool to read files instead of cat.

## Your RUBRIC-CHECKLIST.md rows
All rows, read-only: the audit must not drop or hide any rubric answer. The Data quality weight (sources used, quality of visuals) and the grader's readability and page-length points are what this task targets. Read reviews/grade-report.md for the grader's exact design and length comments.

## DECISIONS.md items that apply
- D11 No internal ids in chart or page text.
- G1.6, G1.8, G1.9: pending_clearance notes on charts must stay visible in any design (collapsing them behind a toggle is fine if the toggle is obvious, say so).

## Wave 1 source reports
reviews/wave1/T1.10.md (app scaffold) only.

Keep a progress file at reviews/design/D-AUDIT.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS (for example, a layout bug that an earlier AI fix claimed to have solved) in reviews/ai-checks/D-AUDIT.md. When finished, reply with a short summary: the top 10 in one line each, the longest pages, and anything you could not do.
```

### 2026-11-29 09:14 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-1 ECOWAS exit source | session 69b40c69-68a0-4cd9-88b2-47bdb7042097

```text
You are running queue task F-20261129-1 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: ECOWAS exit date source, two missing quotes, s7-integration-stages takeaway
Workflow ref: reviews/claims-report.md finding 1 and caveat 3 (also full-table rows 37, 61, 74, 88), and reviews/ai-checks/T5.3-r3.md (third entry, "A chart takeaway with no number"). Read those first.

Summary of finding 1: the date 29 January 2025 is right, but the site credits it to the BCEAO chronology ("The exit date comes from the BCEAO, the regional central bank, an approved source" in content/s3.md 3.4, "a date we take from the BCEAO" / "according to the BCEAO" in content/s7.md 7.3, 7.7 and "A note on the data", the notes of s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and gravity-coefficients). The only saved quote is the ECOWAS Commission press statement ("The withdrawal of Burkina Faso, the Republic of Mali and the Republic of Niger from ECOWAS has become effective today, 29th January 2025"), which is pending Ramondo's clearance (G1.9). research/policy-brief.md cites "B3 PDF p.124 to 125" with no quote.
Caveat 3 (your two items): the WAEMU treaty "in force 1 August 1994" (content/s7.md 7.2, s7-agreements) and the Loi 2017-07 rule that a firm loses its approval if it misses the export threshold (content/s7.md 7.6, s7-sez-regime, pending clearance) have no recorded quote.

Done when:
(a) The ECOWAS exit date (29 Jan 2025) is settled: open data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf with pdfplumber or pypdf (pages 124 to 125 first, then search the whole file). If the chronology dates the exit, the exact French words and PDF page are in reviews/fix/F-20261129-1.md and the quote is added to the quote list of scripts/t15_policy/build_blocs_facts.py so it lands in data/clean/policy_blocs.csv when Cayden reruns the builder (F-20261125-10). Do not hand-edit the clean CSV. If it does not, every 'from the BCEAO' / 'a date we take from the BCEAO' / 'an approved source' wording for the exit date in content/s3.md (3.4), content/s7.md (7.3, 7.7, A note on the data), the notes of s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and gravity-coefficients names the ECOWAS press statement of 29 Jan 2025 with a (pending clearance) note, and reviews/fix/F-20261129-1.md says DECISIONS.md needs the same correction (the orchestrator lists it for Cayden, do not edit DECISIONS.md). (b) The same search is done for the WAEMU treaty 'in force 1 August 1994' (BCEAO chronology) and for the Loi 2017-07 rule that a firm loses its approval if it misses the export threshold (data/raw FAOLEX text for sen165641). Each one found gets its exact words and page in the progress file (and the builder quote list for the chronology one). Each one not found is softened or removed on the page and in the chart note. (c) The takeaway of charts/s7-integration-stages.json states the member counts (8, 12, 54 signatories) and the key dates it shows, through analysis/s7/agreements.py. analysis/s7/run_all.py byte-identical twice, gravity and s3 scripts rerun with only the note text changed, check_content.py s3 s7 gravity and check_cited_numbers.py s3 s7 gravity pass, find_internal_ids.py clean, validator passes.

Task notes (from the queue): Added Nov 29 by the orchestrator (T5.4 fix round 3, the last round). T5.2-r3 found 0 wrong claims and 2 unsupported, both this one finding: the date is right but the only saved quote for it is the ECOWAS press statement (pending clearance, G1.9). The chronology is quoted elsewhere for the AES creation, the devaluation, the WAEMU signature and customs union, never for the exit. pdfplumber and pypdf are in .venv (poppler is not installed, so build_blocs_facts.py itself cannot run). Edit only content/s3.md, content/s7.md and content/gravity.md (only the sentences named), analysis/s7/, the note-building lines in analysis/s3/ and analysis/gravity/, charts/s7-*, s3-* and gravity-* (through scripts), scripts/t15_policy/build_blocs_facts.py (quote list only) and reviews/. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Change chart text only through the section's scripts. Before changing anything, hash every charts/s3-*, s7-* and gravity-* file into your scratch folder, and afterwards confirm only note or takeaway text moved, never a number. Another agent is editing section 9 (content/s9.md, analysis/s9/, charts/s9-*) and a design auditor is reading the app at the same time. Do not touch s9 or app/. Another fix task (F-20261129-3) will edit s3 next round, so change only the 3.4 exit sentence in content/s3.md and the s3 note lines that carry the exit attribution.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-1/.

## Section briefs (WORKFLOW.md)
- Section 7 (T2.8): trade policy tables. WTO membership and tariffs, PTAs with partner, year in force and scope, regional bloc and stage of integration, NTMs, BITs, SEZ regime, recent restrictions. Official texts are for dates and legal status only and pending clearance (G1.9), with the BCEAO chronology as the approved fallback for the ECOWAS exits.
- Section 3 (T2.3) and gravity (T2.8 gravity): only the note text carrying the exit attribution is in scope.

## Your RUBRIC-CHECKLIST.md rows
- 3.4 Major trading partners: s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs, s3-baci-vs-wdi (only the bloc-membership note)
- 7.2 PTAs: partner, year in force, scope (goods / services / investment): s7-agreements (pending G1.9), s7-market-access
- 7.3 Regional bloc and stage of integration (FTA, CU, common market): s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands
- 7.6 SEZs / export processing zones and their role in FDI: s7-sez-regime (pending G1.9), s7-bits-fdi-sources
- 7.7 Recent restrictions or controversies: s7-restrictions (pending G1.9)
- Gravity: gravity-coefficients note only

## DECISIONS.md items that apply
- G1.9 Official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Until cleared, every fact from these carries pending_clearance and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA).
- "Also settled in Wave 1": Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU. This is the line that may need correcting. Do not edit DECISIONS.md, report it.
- D11 No internal ids in chart or page text.
- D17(c) Leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d) "of these 15" in the AfCFTA sentence stays.
- CLAUDE.md: any date or fact about bloc membership changes must be verified from an approved source before use.

## Wave 1 source reports
reviews/wave1/T1.5.md (policy and national data, including the BCEAO chronology and FAOLEX) and reviews/wave1/T1.7.md (trade policy research brief).

Keep a progress file at reviews/fix/F-20261129-1.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-1.md (for example, if the brief's "p.124 to 125" citation turns out to be wrong). When finished, reply with a short summary: what you found in each PDF (with page), what changed, the check results, and anything you could not do.
```

### 2026-11-29 09:14 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261129-2 section 9 fixes | session 69b40c69-68a0-4cd9-88b2-47bdb7042097

```text
You are running queue task F-20261129-2 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: Section 9: gas export year, services years, 10% fund quote, growth rank note
Workflow ref: reviews/claims-report.md finding 2 and caveat 3 (also full-table rows 101 and 108), reviews/verify-report.md (s9 services years, summary item 5), and reviews/ai-checks/T5.3-r3.md (second entry, "The same 2025 growth rate carries two different world ranks on two pages"). Read those first.

Summary of the findings:
- Finding 2: content/s9.md's first paragraph says "Senegal became an oil and gas exporter in 2024". By the site's own sources oil exports began in 2024 (Sangomar first oil 11 June 2024), gas production started with the first GTA well on 31 December 2024, and the first LNG shipments came in 2025 (BCEAO monetary policy report March 2026 para 112, cited in s1-timeline-events, and ANSD's first LNG export line in May 2025 in s9-monthly-ramp). The home page's "began producing oil and gas in 2024" is accurate.
- Verify report: "services did not boom (49.6% to 46.3%)" gives no years right after a 2015 to 2023 comparison. The values are 2023 and 2025. 2015 was 51.4%. The chart note has all three.
- Caveat 3: the 2022 hydrocarbon revenue law's intergenerational fund "takes at least 10% of oil and gas revenue each year" (content/s9.md 9.1 and the Dutch disease section, s9-timeline) has no recorded quote. IMF Country Report 23/250 is quoted only for the law itself ("In 2022, the law on the management of hydrocarbons created a new fiscal framework").
- Grader: content/s2.md says growth was 6.7% in 2025, 20 of 186 worldwide (WDI). content/s9.md says 6.7% ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa (IMF WEO, s9-growth-split). Neither page explains the difference.

Done when:
(a) The s9 opening no longer says 'Senegal became an oil and gas exporter in 2024': it says oil in 2024 and gas (LNG) in 2025, matching the site's own sources (first GTA well 31 Dec 2024, first LNG shipments 2025). (b) The 'services did not boom (49.6% to 46.3%)' sentence names its years (2023 to 2025) so it no longer reads as the 2015 to 2023 comparison before it, or uses the 2015 value (51.4%) if the sentence is about 2015 onward. (c) The 'intergenerational fund takes at least 10% of oil and gas revenue' claim has an exact quote with page from a saved approved file (IMF Country Report 23/250 Annex IV, BCEAO BoP 2024 Box 3, or another file already in data/raw), recorded in reviews/fix/F-20261129-2.md and wherever s9 keeps its quote evidence. If no saved file says 10%, the figure is removed and the sentence keeps only what the quote supports. (d) Where s9 gives the 2025 growth rank (21 of 194, IMF WEO), half a sentence says section 2 uses WDI (20 of 186) so the ranks differ. analysis/s9/run_all.py byte-identical twice, check_content.py s9 and check_cited_numbers.py s9 pass, find_internal_ids.py clean, validator passes.

Task notes (from the queue): Added Nov 29 by the orchestrator (T5.4 fix round 3, the last round). From T5.2-r3 (finding 2, caveat 3), T5.1-r3 (two sentences with right numbers but hidden years, this is the s9 one: 2015 was 51.4%, the chart note already gives all three values) and T5.3-r3 (same growth rate, two world ranks on two pages). Edit only content/s9.md, analysis/s9/, charts/s9-* (through scripts) and reviews/. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Change chart text only through the section's scripts. Before changing anything, hash every charts/s9-*.json into your scratch folder, and afterwards confirm only text moved, never a number (unless the 10% figure is removed from a note). Use pdfplumber or pypdf from .venv to search the saved PDFs (poppler is not installed). Do not quote from memory: the exact words must come from a file in data/raw listed in data/MANIFEST.csv. If the 2022 law's "10%" appears in a source that is not saved, do not download it yourself, note the URL in the progress file for Cayden and drop the figure. Another agent is editing content/s3.md, content/s7.md, analysis/s7/ and s7/gravity charts, and a design auditor is reading the app at the same time. Do not touch those or app/ or content/home.md or content/s2.md.

## Your RUBRIC-CHECKLIST.md rows
- 9.1 One policy, shock or episode distinctive to Senegal: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, analysis/s9/takeaways.md
- 9.2 Argued with our own data, limits stated: 13 s9 charts (s9-export-mix, s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account, s9-oil-destinations, s9-what-to-watch). 10 limits stated in analysis/s9/takeaways.md. Keep every limit.

## DECISIONS.md items that apply
- G1.1 Case study = Option A, oil and gas under the CFA peg: "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." Production months are the computed counts (19 annual, 28 monthly).
- D1 The 2016 gas find names GTA (IMF CR 19/28 p.8 para 8). D2 Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, footnoted. D3 Keep both the World Bank "already at capacity" quote and ANSD's 2026 crude tonnes. D4 Production months are the computed counts. D5 Verdict: no Dutch disease visible yet, the live risk is fiscal. D6 ANSD late-2025 totals: the June 2026 re-posting.
- D11 No internal ids in chart or page text.
- CLAUDE.md: any date or fact about oil and gas start-up must be verified from an approved source before use.

## Wave 1 source reports
reviews/wave1/T1.8.md (case study scoping) and reviews/wave1/T1.5.md (policy and national data, BCEAO and IMF files).

## Rules
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md and research/case-study-options.md first.
- Use only data/clean/ and data/raw/ files. Never type a number.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas).
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-2/.

Keep a progress file at reviews/fix/F-20261129-2.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-2.md. When finished, reply with a short summary: what changed for (a) to (d), the quote and page found for the 10% (or that it was dropped), the check results, and anything you could not do.
```

### 2026-11-29 12:33 | Cayden Khullar | human prompt | session 3f7be162-682f-4900-97f0-1cd028f5890f

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 12:34 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | D-AUDIT design audit resume | session 3f7be162-682f-4900-97f0-1cd028f5890f

```text
You are running queue task D-AUDIT (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 was cut off by the usage limit at 09:23. Your progress file reviews/design/D-AUDIT.md already exists (steps 1 and 2 done, some screenshots already in reviews/design/shots/, scripts in reviews/design/scratch/). Read it first and continue from the first unticked step. Do not start over. Reuse any screenshot that is complete and valid. If a server from attempt 1 is still running, reuse it or start a fresh one on another port.

## Task: Design audit: top 10 changes ranked by reader and grade impact
Workflow ref: inbox/processed/design-track.md task 1 (Cayden's note). Read it first. Its text for this task:
"D-AUDIT. Read-only. Open every page at 1440x900 and 390x844, take screenshots, and write reviews/design/audit.md: the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files, and the risk. No file changes outside reviews/design/."
Goal (from the note): make the site read better, feel more intuitive and interactive, and flow better, without changing any facts, numbers or rubric answers. The grader marked us down for readability and page length, so this should also help the score.

Done when:
reviews/design/audit.md lists the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files and the risk, based on screenshots of every page at 1440x900 and 390x844 saved under reviews/design/. No file changes outside reviews/design/.

Task notes (from the queue): Read-only audit. The grader marked us down for readability and page length (sections 3, 7 and 9 could lose about a quarter, see reviews/grade-report.md). Fix round 2 is done. Consider Cayden's ideas listed under D-BUILD in inbox/processed/design-track.md (Rubric map page, Key findings box per section built only from existing takeaways text, collapsible chart notes and sources, sticky section navigation with progress, takeaway-first chart cards, a home page that tells the story of oil boom then debt then case study, scroll-story feel on the case study if it fits, better phone layout, tap targets and tables). For each of your top 10, say whether it is one of those ideas, and flag any idea you would NOT do and why. The follow-up task D-BUILD will implement your list on a `design` branch, editing only app/ (never content/, charts/, analysis/, data/ or config/), so every item must be buildable in app/ alone. Say so if an item would need a content change.

## How to view the site (important)
- The live site (https://ec391-senegal-app.vercel.app) is an older build from Nov 28 and misses the fix round 2 layout changes. Audit the CURRENT main checkout instead.
- Do NOT run `npm run build` or `npm run dev` in app/: their pre-step re-syncs chart data while two other agents are editing content and charts right now. Serve an existing build (app/dist, git-ignored) with `npm --prefix app run preview`, or a build output under reviews/design/. Pick the simplest option that changes no tracked file outside reviews/design/. Small wording changes from the two fix agents (sections 3, 7, 9 and gravity notes) do not matter for a layout audit.
- Earlier tasks drove headless Chrome with Node scripts. Reuse their pattern: see reviews/fix/scratch/F-20261126-11/all_tables.mjs and app/scripts/test-render.mjs. Put your scripts under reviews/design/scratch/.
- Screenshot every route (home, s1 to s7, gravity, s9, methods, prompt log, and any other route in app/src) full-page at 1440x900 and 390x844, saved as reviews/design/shots/<route>-1440.png and <route>-390.png. Also measure page length (scroll height) per route so you can rank the long pages.
- Stop any server you start when done. If you cannot stop it (kill may be blocked), write its port and PID in the progress file.

## Rules
- Read CLAUDE.md and DECISIONS.md first. D11: no internal ids in reader-facing text.
- Write only under reviews/design/ (plus reviews/ai-checks/D-AUDIT.md). Do not edit app/, content/, charts/, analysis/, data/, config/ or queue/.
- No facts, numbers or rubric answers may change through any recommendation. Every rubric answer in RUBRIC-CHECKLIST.md must still render.
- Plain English in the audit, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Use simple standalone commands (no shell variables, no loops, no `for`, no brace expansion like `{a,b}`, no `cd ... &&` chains, no writing to /tmp, no `$` in commands, no inline heredocs). Run Node scripts as `node reviews/design/scratch/<file>.mjs`. Use the Read tool to read files instead of cat.

## Your RUBRIC-CHECKLIST.md rows
All rows, read-only: the audit must not drop or hide any rubric answer. The Data quality weight (sources used, quality of visuals) and the grader's readability and page-length points are what this task targets. Read reviews/grade-report.md for the grader's exact design and length comments.

## DECISIONS.md items that apply
- D11 No internal ids in chart or page text.
- G1.6, G1.8, G1.9: pending_clearance notes on charts must stay visible in any design (collapsing them behind a toggle is fine if the toggle is obvious, say so).

## Wave 1 source reports
reviews/wave1/T1.10.md (app scaffold) only.

Keep a progress file at reviews/design/D-AUDIT.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS (for example, a layout bug that an earlier AI fix claimed to have solved) in reviews/ai-checks/D-AUDIT.md. When finished, reply with a short summary: the top 10 in one line each, the longest pages, and anything you could not do.
```

### 2026-11-29 12:34 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-1 ECOWAS exit resume | session 3f7be162-682f-4900-97f0-1cd028f5890f

```text
You are running queue task F-20261129-1 (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 was cut off by the usage limit at 09:23. Your progress file reviews/fix/F-20261129-1.md already exists. Steps 1 to 4 are done: chart hashes saved in reviews/fix/scratch/F-20261129-1/before_hashes.json and before_snapshot.json (taken BEFORE any edit, keep using them as the baseline), the BCEAO chronology dates the ECOWAS exit (PDF page 125, finding A) and the WAEMU treaty entry into force (PDF page 77, finding B). Read the progress file and continue from step 5 (FAOLEX search). Do not start over and do not re-hash the "before" state.

## Task: ECOWAS exit date source, two missing quotes, s7-integration-stages takeaway
Workflow ref: reviews/claims-report.md finding 1 and caveat 3 (also full-table rows 37, 61, 74, 88), and reviews/ai-checks/T5.3-r3.md (third entry, "A chart takeaway with no number"). Read those first.

Summary of finding 1: the date 29 January 2025 is right, but the site credits it to the BCEAO chronology ("The exit date comes from the BCEAO, the regional central bank, an approved source" in content/s3.md 3.4, "a date we take from the BCEAO" / "according to the BCEAO" in content/s7.md 7.3, 7.7 and "A note on the data", the notes of s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and gravity-coefficients). The only saved quote was the ECOWAS Commission press statement, which is pending Ramondo's clearance (G1.9). research/policy-brief.md cites "B3 PDF p.124 to 125" with no quote.
Caveat 3 (your two items): the WAEMU treaty "in force 1 August 1994" (content/s7.md 7.2, s7-agreements) and the Loi 2017-07 rule that a firm loses its approval if it misses the export threshold (content/s7.md 7.6, s7-sez-regime, pending clearance) have no recorded quote.

Done when:
(a) The ECOWAS exit date (29 Jan 2025) is settled: open data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf with pdfplumber or pypdf (pages 124 to 125 first, then search the whole file). If the chronology dates the exit, the exact French words and PDF page are in reviews/fix/F-20261129-1.md and the quote is added to the quote list of scripts/t15_policy/build_blocs_facts.py so it lands in data/clean/policy_blocs.csv when Cayden reruns the builder (F-20261125-10). Do not hand-edit the clean CSV. If it does not, every 'from the BCEAO' / 'a date we take from the BCEAO' / 'an approved source' wording for the exit date in content/s3.md (3.4), content/s7.md (7.3, 7.7, A note on the data), the notes of s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and gravity-coefficients names the ECOWAS press statement of 29 Jan 2025 with a (pending clearance) note, and reviews/fix/F-20261129-1.md says DECISIONS.md needs the same correction (the orchestrator lists it for Cayden, do not edit DECISIONS.md). (b) The same search is done for the WAEMU treaty 'in force 1 August 1994' (BCEAO chronology) and for the Loi 2017-07 rule that a firm loses its approval if it misses the export threshold (data/raw FAOLEX text for sen165641). Each one found gets its exact words and page in the progress file (and the builder quote list for the chronology one). Each one not found is softened or removed on the page and in the chart note. (c) The takeaway of charts/s7-integration-stages.json states the member counts (8, 12, 54 signatories) and the key dates it shows, through analysis/s7/agreements.py. analysis/s7/run_all.py byte-identical twice, gravity and s3 scripts rerun with only the note text changed, check_content.py s3 s7 gravity and check_cited_numbers.py s3 s7 gravity pass, find_internal_ids.py clean, validator passes.

Since the chronology does date the exit (finding A), the existing BCEAO attribution on the pages is now supported: keep it, make sure the cited page is right (the brief said p.124 to 125, you found p.125, log a candidate AI-CHECK if the brief's citation was off), and add the quote to the builder quote list. Change page or note wording only where it is wrong or unsupported.

Task notes (from the queue): Added Nov 29 by the orchestrator (T5.4 fix round 3, the last round). T5.2-r3 found 0 wrong claims and 2 unsupported, both this one finding. pdfplumber and pypdf are in .venv (poppler is not installed, so build_blocs_facts.py itself cannot run). Edit only content/s3.md, content/s7.md and content/gravity.md (only the sentences named), analysis/s7/, the note-building lines in analysis/s3/ and analysis/gravity/, charts/s7-*, s3-* and gravity-* (through scripts), scripts/t15_policy/build_blocs_facts.py (quote list only) and reviews/. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Change chart text only through the section's scripts. Afterwards confirm against the before hashes that only note or takeaway text moved, never a number. Another agent is editing section 9 (content/s9.md, analysis/s9/, charts/s9-*) and a design auditor is reading the app at the same time. Do not touch s9 or app/. Another fix task (F-20261129-3) will edit s3 next round, so change only the 3.4 exit sentence in content/s3.md and the s3 note lines that carry the exit attribution.

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-1/.

## Section briefs (WORKFLOW.md)
- Section 7 (T2.8): trade policy tables. WTO membership and tariffs, PTAs with partner, year in force and scope, regional bloc and stage of integration, NTMs, BITs, SEZ regime, recent restrictions. Official texts are for dates and legal status only and pending clearance (G1.9), with the BCEAO chronology as the approved fallback for the ECOWAS exits.
- Section 3 (T2.3) and gravity (T2.8 gravity): only the note text carrying the exit attribution is in scope.

## Your RUBRIC-CHECKLIST.md rows
- 3.4 Major trading partners: s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs, s3-baci-vs-wdi (only the bloc-membership note)
- 7.2 PTAs: partner, year in force, scope (goods / services / investment): s7-agreements (pending G1.9), s7-market-access
- 7.3 Regional bloc and stage of integration (FTA, CU, common market): s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands
- 7.6 SEZs / export processing zones and their role in FDI: s7-sez-regime (pending G1.9), s7-bits-fdi-sources
- 7.7 Recent restrictions or controversies: s7-restrictions (pending G1.9)
- Gravity: gravity-coefficients note only

## DECISIONS.md items that apply
- G1.9 Official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Until cleared, every fact from these carries pending_clearance and has an approved fallback where one exists (BCEAO for the ECOWAS exits, the WTO preference database for AGOA).
- "Also settled in Wave 1": Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU. Finding A appears to confirm this line. Do not edit DECISIONS.md, report it.
- D11 No internal ids in chart or page text.
- D17(c) Leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d) "of these 15" in the AfCFTA sentence stays.
- CLAUDE.md: any date or fact about bloc membership changes must be verified from an approved source before use.

## Wave 1 source reports
reviews/wave1/T1.5.md (policy and national data, including the BCEAO chronology and FAOLEX) and reviews/wave1/T1.7.md (trade policy research brief).

Keep a progress file at reviews/fix/F-20261129-1.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-1.md (for example, if the brief's "p.124 to 125" citation turns out to be wrong). When finished, reply with a short summary: what you found in each PDF (with page), what changed, the check results, and anything you could not do.
```

### 2026-11-29 12:35 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261129-2 section 9 resume | session 3f7be162-682f-4900-97f0-1cd028f5890f

```text
You are running queue task F-20261129-2 (attempt 2) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

RESUME: attempt 1 was cut off by the usage limit at 09:23. Your progress file reviews/fix/F-20261129-2.md already exists. Chart hashes from BEFORE any edit are in reviews/fix/scratch/F-20261129-2/hashes_before.json (keep using them as the baseline, do not re-hash the "before" state). The PDF search for the 10% is in reviews/fix/scratch/F-20261129-2/pdf_search_results.txt. Some edits were already made and are uncommitted: see `git diff analysis/s9 content/s9.md` (analysis/s9/external_fiscal.py, timeline_facts.py, write_text.py and content/s9.md). Read the progress file and the diff, check those edits are right and complete, then continue. Do not start over.

## Task: Section 9: gas export year, services years, 10% fund quote, growth rank note
Workflow ref: reviews/claims-report.md finding 2 and caveat 3 (also full-table rows 101 and 108), reviews/verify-report.md (s9 services years, summary item 5), and reviews/ai-checks/T5.3-r3.md (second entry, "The same 2025 growth rate carries two different world ranks on two pages"). Read those first.

Summary of the findings:
- Finding 2: content/s9.md's first paragraph says "Senegal became an oil and gas exporter in 2024". By the site's own sources oil exports began in 2024 (Sangomar first oil 11 June 2024), gas production started with the first GTA well on 31 December 2024, and the first LNG shipments came in 2025 (BCEAO monetary policy report March 2026 para 112, cited in s1-timeline-events, and ANSD's first LNG export line in May 2025 in s9-monthly-ramp). The home page's "began producing oil and gas in 2024" is accurate.
- Verify report: "services did not boom (49.6% to 46.3%)" gives no years right after a 2015 to 2023 comparison. The values are 2023 and 2025. 2015 was 51.4%. The chart note has all three.
- Caveat 3: the 2022 hydrocarbon revenue law's intergenerational fund "takes at least 10% of oil and gas revenue each year" (content/s9.md 9.1 and the Dutch disease section, s9-timeline) has no recorded quote. IMF Country Report 23/250 is quoted only for the law itself ("In 2022, the law on the management of hydrocarbons created a new fiscal framework").
- Grader: content/s2.md says growth was 6.7% in 2025, 20 of 186 worldwide (WDI). content/s9.md says 6.7% ranks 21 of 194 worldwide and 8 of 47 in Sub-Saharan Africa (IMF WEO, s9-growth-split). Neither page explains the difference.

Done when:
(a) The s9 opening no longer says 'Senegal became an oil and gas exporter in 2024': it says oil in 2024 and gas (LNG) in 2025, matching the site's own sources (first GTA well 31 Dec 2024, first LNG shipments 2025). (b) The 'services did not boom (49.6% to 46.3%)' sentence names its years (2023 to 2025) so it no longer reads as the 2015 to 2023 comparison before it, or uses the 2015 value (51.4%) if the sentence is about 2015 onward. (c) The 'intergenerational fund takes at least 10% of oil and gas revenue' claim has an exact quote with page from a saved approved file (IMF Country Report 23/250 Annex IV, BCEAO BoP 2024 Box 3, or another file already in data/raw), recorded in reviews/fix/F-20261129-2.md and wherever s9 keeps its quote evidence. If no saved file says 10%, the figure is removed and the sentence keeps only what the quote supports. (d) Where s9 gives the 2025 growth rank (21 of 194, IMF WEO), half a sentence says section 2 uses WDI (20 of 186) so the ranks differ. analysis/s9/run_all.py byte-identical twice, check_content.py s9 and check_cited_numbers.py s9 pass, find_internal_ids.py clean, validator passes.

Task notes (from the queue): Added Nov 29 by the orchestrator (T5.4 fix round 3, the last round). From T5.2-r3 (finding 2, caveat 3), T5.1-r3 (two sentences with right numbers but hidden years, this is the s9 one: 2015 was 51.4%, the chart note already gives all three values) and T5.3-r3 (same growth rate, two world ranks on two pages). Edit only content/s9.md, analysis/s9/, charts/s9-* (through scripts) and reviews/. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Change chart text only through the section's scripts. Afterwards confirm against the before hashes that only text moved, never a number (unless the 10% figure is removed from a note). Use pdfplumber or pypdf from .venv to search the saved PDFs (poppler is not installed). Do not quote from memory: the exact words must come from a file in data/raw listed in data/MANIFEST.csv. If the 2022 law's "10%" appears in a source that is not saved, do not download it yourself, note the URL in the progress file for Cayden and drop the figure. Another agent is editing content/s3.md, content/s7.md, analysis/s7/ and s7/gravity charts, and a design auditor is reading the app at the same time. Do not touch those or app/ or content/home.md or content/s2.md.

## Your RUBRIC-CHECKLIST.md rows
- 9.1 One policy, shock or episode distinctive to Senegal: s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, analysis/s9/takeaways.md
- 9.2 Argued with our own data, limits stated: 13 s9 charts (s9-export-mix, s9-monthly-ramp, s9-monthly-tonnes, s9-rer-under-peg, s9-inflation-gap, s9-waemu-inflation, s9-growth-split, s9-sector-shares, s9-debt, s9-fiscal-balance, s9-current-account, s9-oil-destinations, s9-what-to-watch). 10 limits stated in analysis/s9/takeaways.md. Keep every limit.

## DECISIONS.md items that apply
- G1.1 Case study = Option A, oil and gas under the CFA peg: "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." Production months are the computed counts (19 annual, 28 monthly).
- D1 The 2016 gas find names GTA (IMF CR 19/28 p.8 para 8). D2 Section 9 debt and current account ratios keep the IMF, World Bank or BCEAO GDP, footnoted. D3 Keep both the World Bank "already at capacity" quote and ANSD's 2026 crude tonnes. D4 Production months are the computed counts. D5 Verdict: no Dutch disease visible yet, the live risk is fiscal. D6 ANSD late-2025 totals: the June 2026 re-posting.
- D11 No internal ids in chart or page text.
- CLAUDE.md: any date or fact about oil and gas start-up must be verified from an approved source before use.

## Wave 1 source reports
reviews/wave1/T1.8.md (case study scoping) and reviews/wave1/T1.5.md (policy and national data, BCEAO and IMF files).

## Rules
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md and research/case-study-options.md first.
- Use only data/clean/ and data/raw/ files. Never type a number.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas).
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-2/.

Keep a progress file at reviews/fix/F-20261129-2.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-2.md. When finished, reply with a short summary: what changed for (a) to (d), the quote and page found for the 10% (or that it was dropped), the check results, and anything you could not do.
```

### 2026-11-29 13:35 | Cayden Khullar | human prompt | session 093ff2cd-9da8-4d4b-91ac-ce3925680558

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 13:37 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | D-BUILD design build | session 093ff2cd-9da8-4d4b-91ac-ce3925680558

```text
You are running queue task D-BUILD (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: Design build on the design branch, preview deploy
Workflow ref: inbox/processed/design-track.md task 2 (Cayden's note). Read it first. Its text for this task:
"D-BUILD (agent app-builder, model opus). depends_on: D-AUDIT. Work on a git branch named `design` in a worktree inside the repo at .worktrees/design (add .worktrees/ to .gitignore and .vercelignore first, so it never ships or gets committed on main). Do not switch branches in the main checkout, because other agents and checkers use it. Edit only app/ (layout, components, styles). Never edit content/, charts/, analysis/, data/ or config/. Implement the audit's top items. Ideas Cayden wants considered: a Rubric map page, a short Key findings box per section built only from existing takeaways text, collapsible chart notes and sources, sticky section navigation with a progress indicator, takeaway-first chart cards with one consistent layout, a home page that tells the story (oil boom, debt, case study), smoother flow and interactivity including a scroll-story feel on the case study if it fits, better phone layout, tap targets and table handling. Guardrails: npm run build passes, the chart validator passes, the render test passes for every chart, every rubric answer still renders (check_content clean), no em dashes or semicolons added to reader-facing text, no heavy new dependencies. Then deploy a PREVIEW from the worktree with `vercel deploy --yes` (never --prod) and put the preview URL at the top of NEEDS-YOU with a short list of what changed."
Goal: make the site read better, feel more intuitive and interactive, and flow better, without changing any fact, number or rubric answer. The grader marked us down for readability and page length.

Done when:
The audit's top items are built on branch `design` in the worktree .worktrees/design (with .worktrees/ in .gitignore and .vercelignore), editing only app/. npm run build, the chart validator, the render test for every chart and check_content all pass. No em dashes or semicolons added to reader-facing text. No heavy new dependencies. A preview deploy from the worktree (vercel deploy --yes, never --prod) and its URL is at the top of queue/NEEDS-YOU.md with a short list of what changed.

## Your plan: reviews/design/audit.md
Read the whole audit first. It is your spec: the top 10, the "ideas I would not do" (takeaway-first cards, scroll-story, Key findings boxes from takeaways.md, folding long table rows, reordering home text: do NOT build these), and "Checks D-BUILD must keep green". Follow its suggested build order: item 1 (chart card fold), then 8, 7 (restyle only), 9 (banner and badges, app side only), then 4, then 2 with 2b, then 5, then 10, then 6.
- Item 3 (gravity on its own page) and the item 7 figure-number upgrade need page text changes. Cayden has NOT answered "do the text changes too", so: do NOT ship item 3 as live. You may build it behind a switch in app/src/lib/pages.ts that is OFF by default, if time allows, and say so. Keep chart ids as the visible citation text (item 7 restyle only).
- Item 10: AI-CHECKS.md still has no entries, so ship the folded log with repeats hidden by default, and keep the section order as it is.
- If you run short on time, a working subset in build order beats a broken full set. Commit on the `design` branch after each item that passes the build and render test, so a cut-off run keeps its work.

## Setup (the orchestrator already did part of it)
- The orchestrator already added `.worktrees/` to .gitignore and `/.worktrees` to .vercelignore in the main checkout (uncommitted, it commits them at the end of the round). Do not edit them again.
- Create the worktree from the main checkout: `git worktree add -b design .worktrees/design main` (one command, run from the repo root). Do all edits, installs, builds, tests and commits inside .worktrees/design. Never run `git checkout`, `git switch`, `git reset`, `git stash` or `git commit` in the main checkout.
- In the worktree run `npm ci` in app/ (use `npm --prefix .worktrees/design/app ci` or set the Bash working directory carefully). Do not symlink the main checkout's node_modules.
- Your branch starts at main's last commit. Two other agents are editing content/s3.md, content/s7.md, analysis/s3, analysis/s7 and s3/s7 charts in the MAIN checkout right now. That does not affect you: your worktree has its own copies. Never touch the main checkout's app/, content/, charts/ or analysis/ files.
- The render test and build: see app/package.json and app/scripts/test-render.mjs. check_content: find it under scripts/ (for example scripts/check_content.py) and run it with the main checkout's `.venv/bin/python` against the worktree's files. The chart validator is scripts/validate_charts.py.
- Commits on the design branch: the repo's git user.email is ckhullar@bu.edu, which Vercel needs (its free plan deploys only commits authored by a team member). Keep that author. End each commit message with the line: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
- Preview deploy: the Vercel project link is in the main checkout at .vercel/project.json (git-ignored, so the worktree lacks it). Copy that file to .worktrees/design/.vercel/project.json, then run `vercel deploy --yes` from .worktrees/design (the repo root vercel.json builds app/). NEVER use --prod. Never sign in or enter credentials. If the deploy fails or asks for login, log the exact error in your progress file and in NEEDS-YOU, and do not retry more than once.
- When done, run the audit's height script (reviews/design/scratch/shoot_audit.mjs, with --force and the DIST path pointed at the worktree build) and record before and after page heights in your progress file. Stop any server you start. If you cannot stop it, write its port and PID in the progress file.

## NEEDS-YOU
Add a short block at the very top of queue/NEEDS-YOU.md in the main checkout (the only main-checkout file outside reviews/ you may edit): the preview URL, a 4 to 8 line plain list of what changed, what was left out and why, and "Reply 'approve design' or a list of changes in inbox/". Plain English, no em dashes or semicolons. The orchestrator will rewrite the rest of the file.

## Rules
- Read CLAUDE.md and DECISIONS.md first. D11: no internal ids (G1.x, T1.x, D-numbers, checklist ids like G2) in reader-facing text.
- Edit only app/ in the worktree. Never edit content/, charts/, analysis/, data/ or config/ anywhere.
- No fact, number or rubric answer may change. Every rubric answer in RUBRIC-CHECKLIST.md must still render. New app text (page intros, toggle labels, banner text) is limited to plain labels and short sentences with no claims or numbers.
- Pending clearance notes (G1.6, G1.8, G1.9) must stay visible on every card that has one. Never fold the pending clearance line.
- No em dashes or semicolons in any new reader-facing text. No heavy new dependencies (no UI frameworks or animation libraries). Respect prefers-reduced-motion.
- This session is unattended and cannot answer permission prompts. Prefer simple standalone commands: no `&&` or `;` chains, no heredocs, no shell variables, no loops, no brace expansion, no writing to /tmp. Use `git -C .worktrees/design ...` for git in the worktree, and `npm --prefix .worktrees/design/app run <script>` for npm. Use the Read tool to read files instead of cat. Put multi-step logic in scripts under reviews/design/scratch/D-BUILD/ (in the main checkout) or inside the worktree's app/scripts if it belongs to the app.

## Your RUBRIC-CHECKLIST.md rows
All rows, read-only: the build must not drop or hide any rubric answer. The target is the Data quality weight (quality of visuals) and the grader's readability and page-length points (reviews/grade-report.md).

## DECISIONS.md items that apply
- D11 No internal ids in chart or page text.
- G1.6, G1.8, G1.9: pending_clearance notes stay visible (a badge row is fine, folding them is not).
- G1.10 and D9: no new election facts (the app adds no facts at all).

## Wave 1 source reports
reviews/wave1/T1.10.md (app scaffold). Also reviews/design/D-AUDIT.md (the audit's progress log) and app/README.md.

Task notes (from the queue): Added Nov 28 22:40 from inbox/design-track.md (Cayden). Never switch branches in the main checkout. Never edit content/, charts/, analysis/, data/ or config/.

Keep a progress file at reviews/design/D-BUILD.md (in the main checkout). If it already exists, resume from it. Tick each item and log what you built, the commit hash and check results AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS (for example, a render-test assumption that turned out wrong, or an audit estimate that did not hold) in reviews/ai-checks/D-BUILD.md. When finished, reply with a short summary: the items built (one line each), items skipped and why, the check results, the preview URL, page heights before and after for the five longest pages, and anything you could not do.
```

### 2026-11-29 13:37 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261129-3 section 3 fix | session 093ff2cd-9da8-4d4b-91ac-ce3925680558

```text
You are running queue task F-20261129-3 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: Section 3: import-gap year window, two manufactures definitions
Workflow ref: reviews/verify-report.md (summary item 4, the s3 import-gap years, and full-table rows for s3-baci-vs-wdi around lines 1653 to 1664) and reviews/ai-checks/T5.3-r3.md (first entry). Also reviews/ai-checks/T5.1-r3.md (the import-gap candidate). Read those first.

Summary of the findings:
- T5.1-r3: the peer median BACI-vs-BoP import gaps (Côte d'Ivoire 22.2%, Ghana 11.2%, Mali 34.2%) cover 2003 to 2024, while Senegal's 39.8% covers 2003 to 2023, and the page does not state the peer window. 2024 is the BACI year the page calls incomplete for Ghana and Mali. Over 2003 to 2023 the peer medians would be 22.7%, 10.6% and 35.1%. Every number is right on its own window. Only the comparison is uneven.
- T5.3-r3: the page gives two manufactures shares for the same years (40.6% to 20.4% in s3-commodity-shift, 41.1% to 22.3% in s3-composition-shift-table) with no sentence on why they differ.

Done when:
(a) The sentence comparing Senegal's BACI vs WDI import gap (39.8%, 2003 to 2023) with the peer medians says which years each covers, or computes the peers over the same 2003 to 2023 window (22.7%, 10.6%, 35.1% per T5.1-r3) through analysis/s3, with the chart and page agreeing. (b) Section 3.6 of content/s3.md has one sentence saying the 40.6% to 20.4% manufactures pair (s3-commodity-shift) uses UNCTAD's commodity-versus-manufacture rule and the 41.1% to 22.3% pair (s3-composition-shift-table) uses the site's HS sector groups, and that the home page uses the first. analysis/s3/run_all.py byte-identical twice (or every change explained), check_content.py s3 and check_cited_numbers.py s3 pass, find_internal_ids.py clean, validator passes.

Guidance on (a): the same 2003 to 2023 window for everyone is the cleaner fix (one like-for-like comparison, and it drops the 2024 year the page itself calls incomplete for Ghana and Mali). If you choose it, compute the window in analysis/s3 code from data/clean, never type 22.7, 10.6 or 35.1. Re-derive them and confirm they match T5.1-r3. Find every place the old peer medians appear (content/s3.md, the s3-baci-vs-wdi note and takeaway, analysis/s3/takeaways.md, and content/home.md or other pages). Fix what is in your scope. If home.md or another page outside your scope carries them, do NOT edit it: list the exact file, line and wording in your progress file for the orchestrator. Check before you start what the home page says about manufactures (for the "home page uses the first" clause in (b)) and confirm it really uses the 40.6% to 20.4% pair. If it uses the other pair, say what it uses instead.

Before editing, save hashes or a snapshot of every charts/s3-*.json under reviews/fix/scratch/F-20261129-3/ so you can show afterwards that only the intended numbers and text moved.

Task notes (from the queue): Added Nov 29 by the orchestrator (T5.4 fix round 3, the last round). Both numbers are right on their own definitions. Edit only content/s3.md, analysis/s3/, charts/s3-* (through scripts) and reviews/. Do not edit content/home.md. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Change chart text only through the section's scripts. At the same time, another analyst is editing section 7 (content/s7.md, analysis/s7/, charts/s7-*) and a design builder is working in a separate git worktree under .worktrees/design. Do not touch those, app/, content/home.md, or the gravity files. Do not run git commands that change state (no checkout, reset, stash or commit).

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-3/.

## Section brief (WORKFLOW.md, T2.3 Openness and trade patterns)
Inputs: macro_trade.csv, trade_sen_hs6.parquet, trade_sen_partner_year.csv, trade_peers_totals.csv, config/product_groups.csv, trade_sen_baci_vs_wdi.csv, trade_sen_comtrade_preview.csv, trade_sen_fuels_hs27.csv. Outputs: charts/s3-*, analysis/s3/. Openness vs peers and SSA from WDI (G1.5). Goods and services balances separately. Export and import structure by broad group (BACI). Top partners and HHI vs peers. Footnote the BACI vs WDI import gap as a data-quality point.

## Your RUBRIC-CHECKLIST.md rows
- 3.3 Export and import structure by product: s3-export-structure, s3-import-structure, s3-top-exports, s3-top-imports, s3-fuel-export-share, s3-structure-2025-comtrade, s3-composition-shift-table, s3-baci-vs-wdi
- 3.4 Major trading partners: s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs, s3-baci-vs-wdi
- 3.6 20-year evolution: toward/away from manufacturing, services, commodities?: s3-composition-shift-table, s3-commodity-shift, s3-services-share, s3-fuel-export-share, s3-fuel-exports-comtrade, s3-structure-2025-comtrade

## DECISIONS.md items that apply
- G1.5 Trade totals: WDI for openness and the trade balance. BACI for product mix, partners, RCA and gravity. Senegal series start in 2003. Footnote the BACI vs WDI import gap (31-56%, mostly partner over-reporting) as a data-quality point.
- D15 Keep Mali as a peer, with the caveat on its 2003 and 2024 BACI figures.
- D11 No internal ids in chart or page text.

## Wave 1 source reports
reviews/wave1/T1.3.md and reviews/wave1/T1.4.md if they exist (trade data pulls, BACI and WDI). Use `ls reviews/wave1` to find the trade data report if the names differ.

Keep a progress file at reviews/fix/F-20261129-3.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-3.md. When finished, reply with a short summary: which option you chose for (a) and the re-derived numbers, the sentence added for (b), what the home page uses, every file changed, the check results, and anything outside your scope the orchestrator must handle.
```

### 2026-11-29 13:38 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-4 section 7 fix | session 093ff2cd-9da8-4d4b-91ac-ce3925680558

```text
You are running queue task F-20261129-4 (attempt 1) for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Today is Sun Nov 29 2026.

## Task: Section 7: '3 agreements in force' vs not yet trading under the AfCFTA
Workflow ref: reviews/ai-checks/D-AUDIT.md (first entry) and reviews/design/audit.md, the part headed "Content issues found while auditing" (first bullet). Read those first.

Summary: content/s7.md (around line 35, section 7.2) says "Senegal trades under 3 agreements in force", counting the AfCFTA as the third. A few lines later (around line 43) it says Senegal "does not yet trade under AfCFTA preferences (pending clearance)", and 7.3 says the same. A claim checker would read this as a contradiction. The approved fallback (the WTO lists Senegal as a party) supports "is a party to 3 agreements in force". The 7.2 row of analysis/s7/takeaways.md has the same loose sentence.

Done when:
content/s7.md 7.2 no longer says Senegal 'trades under 3 agreements in force' while 7.2 and 7.3 say it does not yet trade under AfCFTA preferences. It says Senegal is party to 3 agreements in force and trades under the preferences of the two West African ones so far (or equivalent plain wording that matches the pending-clearance AfCFTA status). Any chart takeaway or note, takeaways.md row or home page reference built by analysis/s7 with the same 'trades under' count is fixed through the s7 scripts. analysis/s7/run_all.py byte-identical twice, analysis/s7/check_numbers.py 0 failed, check_content.py s7 and check_cited_numbers.py s7 show no new flags, find_internal_ids.py clean, validator passes.

How to work:
1. Before editing, save hashes or a snapshot of every charts/s7-*.json and analysis/s7/takeaways.md under reviews/fix/scratch/F-20261129-4/.
2. Search the whole repo text (content/, analysis/s7/, charts/s7-*, analysis/*/takeaways.md, app/src/lib/pages.ts) for "trades under", "3 agreements", "three agreements" and similar wording. Find which lines are written by an analysis/s7 script (for example write_text.py or agreements.py) and which are hand-written in content/s7.md. Fix script-built text through the script, then rerun.
3. Check the wording against the source facts: the "2 West African ones" must really be WAEMU and ECOWAS as listed in s7-agreements, and the AfCFTA status must keep its G1.9 pending clearance note. Keep the number 3. Do not invent a date or status. If "trades under the preferences" of WAEMU and ECOWAS is not what the sources say (for example if ETLS preferences are described differently on the page), use the page's own wording for those two.
4. Confirm against the snapshot that only text moved, never a number.

Task notes (from the queue): Added Nov 29 12:33 by the orchestrator (T5.4 fix round 3, the last round). Wording only, no number changes (the 3 stays). Edit only content/s7.md, analysis/s7/, charts/s7-* (through scripts) and reviews/. Do not edit content/home.md: if home (or any page outside section 7) has the same wording, report the exact file, line and wording in the progress file for the orchestrator. Keep G1.9 pending clearance notes. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. At the same time, another analyst is editing section 3 (content/s3.md, analysis/s3/, charts/s3-*) and a design builder is working in a separate git worktree under .worktrees/design. Do not touch those, app/, or the gravity files. Do not run git commands that change state (no checkout, reset, stash or commit).

## Rules for every analyst
- Read CLAUDE.md, DECISIONS.md, charts/SCHEMA.md, your rows in RUBRIC-CHECKLIST.md, and the Wave 1 report for your data.
- Use only data/clean/ files. Never type a number.
- Write code in analysis/<section>/, chart files in charts/, and answers in analysis/<section>/takeaways.md.
- Ranks are global AND Sub-Saharan Africa (from regions.csv, read with keep_default_na=False), always "of N", 1 = best.
- Every country series carries iso3.
- Anything resting on a pending clearance gets "pending_clearance": ["G1.x"] in the chart file.
- Candidate AI-CHECKS go to reviews/ai-checks/<task>.md.
- The validator must pass.
- Run Python with .venv/bin/python (system python3 has no pandas). Plain-English text, short sentences, no em dashes or semicolons.
- This session is unattended and cannot answer permission prompts. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables, loops, brace expansion like `{a,b}`, `cd ... &&` chains, `$` in commands, or writing to /tmp). Run Python as `.venv/bin/python <repo-relative script>`, not by absolute path. Use the Read tool to read files instead of cat. Put multi-step logic in a script under reviews/fix/scratch/F-20261129-4/.

## Section brief (WORKFLOW.md, T2.8 Trade policy)
Trade policy tables: WTO membership and tariffs, PTAs with partner, year in force and scope, regional bloc and stage of integration, NTMs, BITs, SEZ regime, recent restrictions. Inputs include policy_agreements.csv, policy_blocs.csv, research/policy-brief.md and research/policy-sources.md. Official texts are for dates and legal status only and pending clearance (G1.9), with the BCEAO chronology as the approved fallback for the ECOWAS exits.

## Your RUBRIC-CHECKLIST.md rows
- 7.2 PTAs: partner, year in force, scope (goods / services / investment): s7-agreements (pending G1.9), s7-market-access
- 7.3 Regional bloc and stage of integration (FTA, CU, common market): s7-integration-stages and s7-bloc-members (pending G1.9), s7-cet-bands

## DECISIONS.md items that apply
- G1.9 Official texts (ECOWAS, AU and AfCFTA Secretariat, USTR and the Federal Register, Senegal's Journal officiel via FAOLEX) for dates and legal status only, pending Ramondo. Until cleared, every fact from these carries pending_clearance and has an approved fallback where one exists.
- D11 No internal ids in chart or page text.
- D17(c) Leave Guinea-Bissau's suspension off the section 7 page until Ramondo answers G1.9. D17(d) "of these 15" in the AfCFTA sentence stays.
- CLAUDE.md: any date or fact about bloc membership changes or agreements must be verified from an approved source before use.

## Wave 1 source reports
reviews/wave1/T1.5.md (policy and national data) and reviews/wave1/T1.7.md (trade policy research brief). Also reviews/fix/F-20261129-1.md (the last s7 fix, finished today, for context on how run_all.py and the checks are run).

Keep a progress file at reviews/fix/F-20261129-4.md. If it already exists, resume from it. Tick each step and log findings in it AS YOU GO so a cut-off run can resume. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-4.md. When finished, reply with a short summary: the old and new wording, every file changed, the check results, and any matching wording outside your scope the orchestrator must handle.
```

### 2026-11-29 14:41 | Cayden Khullar | human prompt | session c6112c7f-9f5b-4e75-bc06-5d1060cccce1

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 14:42 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier re-check | session c6112c7f-9f5b-4e75-bc06-5d1060cccce1

```text
Task T5.1, Number verifier (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Re-derive every number and check headline numbers against the original sites." Output: `reviews/verify-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo; its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. The site's numbers live in `content/*.md`, `analysis/*/takeaways.md` and `charts/*.json`. Raw files are in `data/raw/`, listed with URL and download date in `data/MANIFEST.csv`. Rules for the project are in `CLAUDE.md`, allowed sources in `SOURCES.md`, approved decisions in `DECISIONS.md`.

What to do:
- Re-derive every number shown on the site from `data/raw` (independently, your own code), and report match / mismatch / untraceable for each, with the file and value.
- Check that every chart's source URL and download date matches `data/MANIFEST.csv`.
- Check headline numbers against the original public sites.
- Flag any number whose year, window or unit is not stated where it appears.
- Run Python with `.venv/bin/python` (system python3 has no pandas). Run it from the repo root with a relative script path (for example `.venv/bin/python reviews/wave5/scratch/r4_x.py`). Calling Python by its full absolute path is blocked by the permission guard.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.1-r4.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `cd` before git, pipes into loops, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/` and run it with `.venv/bin/python` or `node`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.1-r4.md`. If it already exists, resume from it. Update it after each section so a cut-off run can resume. Write `reviews/verify-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: counts of match / mismatch / untraceable / not re-derived, citation check result, and the list of mismatches.
```

### 2026-11-29 14:42 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker re-check | session c6112c7f-9f5b-4e75-bc06-5d1060cccce1

```text
Task T5.2, Claim checker (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Check every claim, date and ranking." Output: `reviews/claims-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo; its `data/charts` and `data/content` match `charts/` and `content/`). Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md`, `analysis/*/takeaways.md`, the text fields of `charts/*.json` and any page text in `app/src`. Allowed sources are in `SOURCES.md` (Approved list, plus items pending clearance). Approved decisions are in `DECISIONS.md`, project rules in `CLAUDE.md`, raw files in `data/raw/` with `data/MANIFEST.csv`.

What to do:
- Check every written fact, date, agreement and ranking on the site against approved sources. For each claim report supported / wrong / unsupported, with the source and where it appears.
- Flag any claim that rests on a source not on the Approved list, or that contradicts a decision in `DECISIONS.md`.
- Facts resting on a source still pending clearance should carry a pending-clearance note. Flag any that do not.
- Flag statements on different pages that contradict each other.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.2-r4.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python` from the repo root with a relative script path (calling it by full absolute path is blocked by the permission guard). Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `cd` before git, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.2-r4.md`. If it already exists, resume from it. Update it after each page so a cut-off run can resume. Write `reviews/claims-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: counts of supported / wrong / unsupported / caveats, and the list of wrong and unsupported claims.
```

### 2026-11-29 14:42 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader re-check | session c6112c7f-9f5b-4e75-bc06-5d1060cccce1

```text
Task T5.3, Grade as Ramondo (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Grade as Ramondo." Output: `reviews/grade-report.md` (overwrite it). Done when that report is written.

Where the site is: the local build in `app/dist/` (rebuilt today from the current repo). Serve it locally to look at and screenshot pages if you can. Do NOT judge the live URL, it is older than the current build. Site text is in `content/*.md` and charts in `charts/*.json`. The requirements are in `RUBRIC-CHECKLIST.md` (grade every row). Her guidelines PDF is read-only at `~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/` (never write there). Approved decisions: `DECISIONS.md`. Project rules: `CLAUDE.md`.

What to do:
- Grade the site the way Professor Ramondo would, using her rubric weights, on the 80% you can see (data quality 25, depth of trade and FDI analysis 35, case study and country generalities 20). The group 20% is not yours to grade.
- Give a score per rubric part and a total out of 100 on the visible 80%.
- List the highest-value fixes, ranked by points gained, each with what to change and where. Mark which ones only Cayden can do.

Rules:
- Write ONLY under `reviews/`. Screenshots go in `reviews/wave5/screens/` and scratch in `reviews/wave5/scratch/`, both with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files. If you start a local server, stop it when you finish.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.3-r4.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python` from the repo root with a relative script path (calling it by full absolute path is blocked by the permission guard). Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `cd` before git, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.3-r4.md`. If it already exists, resume from it. Update it after each step so a cut-off run can resume. Write `reviews/grade-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: the score by part and total, and the top 5 fixes with points.
```

### 2026-11-29 15:26 | Cayden Khullar | human prompt | session d3afa4e7-a8bb-4ecb-9a91-e8facc47a8cc

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 15:30 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier re-check | session d3afa4e7-a8bb-4ecb-9a91-e8facc47a8cc

```text
Task T5.1, Number verifier (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Re-derive every number and check headline numbers against the original sites." Output: `reviews/verify-report.md` (overwrite it). Done when that report is written.

Where the site is: the live site https://ec391-senegal-app.vercel.app, deployed today at 15:30 from the current repo, and the identical local build in `app/dist/`. The site's numbers live in `content/*.md`, `analysis/*/takeaways.md` and `charts/*.json`. Raw files are in `data/raw/`, listed with URL and download date in `data/MANIFEST.csv`. Rules for the project are in `CLAUDE.md`, allowed sources in `SOURCES.md`, approved decisions in `DECISIONS.md`.

What to do:
- Re-derive every number shown on the site from `data/raw` (independently, your own code), and report match / mismatch / untraceable for each, with the file and value.
- Check that every chart's source URL and download date matches `data/MANIFEST.csv`.
- Check headline numbers against the original public sites.
- Flag any number whose year, window or unit is not stated where it appears.
- Run Python with `.venv/bin/python` (system python3 has no pandas). Run it from the repo root with a relative script path (for example `.venv/bin/python reviews/wave5/scratch/r4_x.py`). Calling Python by its full absolute path is blocked by the permission guard.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.1-r4.md` (do not edit AI-CHECKS.md).
- Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `|`, `cd` before git, pipes into loops, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/` and run it with `.venv/bin/python` or `node`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.1-r4.md`. It already exists from a run cut off at 14:45 today: resume from it, do not start over. Update it after each section so a cut-off run can resume. Write `reviews/verify-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: counts of match / mismatch / untraceable / not re-derived, citation check result, and the list of mismatches.
```

### 2026-11-29 15:31 | Claude (directed by Cayden Khullar) -> subagent `claim-checker` (fable) | T5.2 claim checker re-check | session d3afa4e7-a8bb-4ecb-9a91-e8facc47a8cc

```text
Task T5.2, Claim checker (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Check every claim, date and ranking." Output: `reviews/claims-report.md` (overwrite it). Done when that report is written.

Where the site is: the live site https://ec391-senegal-app.vercel.app, deployed today at 15:30 from the current repo, and the identical local build in `app/dist/`. Site text is in `content/*.md`, `analysis/*/takeaways.md`, the text fields of `charts/*.json` and any page text in `app/src`. Allowed sources are in `SOURCES.md` (Approved list, plus items pending clearance). Approved decisions are in `DECISIONS.md`, project rules in `CLAUDE.md`, raw files in `data/raw/` with `data/MANIFEST.csv`.

What to do:
- Check every written fact, date, agreement and ranking on the site against approved sources. For each claim report supported / wrong / unsupported, with the source and where it appears.
- Flag any claim that rests on a source not on the Approved list, or that contradicts a decision in `DECISIONS.md`.
- Facts resting on a source still pending clearance should carry a pending-clearance note. Flag any that do not.
- Flag statements on different pages that contradict each other.

Rules:
- Write ONLY under `reviews/`. Scratch files go in `reviews/wave5/scratch/` with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.2-r4.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python` from the repo root with a relative script path (calling it by full absolute path is blocked by the permission guard). Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `|`, `cd` before git, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.2-r4.md`. It already exists from a run cut off at 14:45 today: resume from it, do not start over. The page text in `app/src` changed at 15:30 today, so re-check any `app/src` page text even if your progress file ticks it. Update the progress file after each page so a cut-off run can resume. Write `reviews/claims-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: counts of supported / wrong / unsupported / caveats, and the list of wrong and unsupported claims.
```

### 2026-11-29 15:31 | Claude (directed by Cayden Khullar) -> subagent `ramondo-grader` (fable) | T5.3 Ramondo grader re-check | session d3afa4e7-a8bb-4ecb-9a91-e8facc47a8cc

```text
Task T5.3, Grade as Ramondo (EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5): "Grade as Ramondo." Output: `reviews/grade-report.md` (overwrite it). Done when that report is written.

Where the site is: the live site https://ec391-senegal-app.vercel.app, deployed today at 15:30 from the current repo, and the identical local build in `app/dist/` (serve it locally to screenshot pages if that is easier). Find the routes from the site's own navigation, since the page list in your progress file may be incomplete. Site text is in `content/*.md` and charts in `charts/*.json`. The requirements are in `RUBRIC-CHECKLIST.md` (grade every row). Her guidelines PDF is read-only at `~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/` (never write there). Approved decisions: `DECISIONS.md`. Project rules: `CLAUDE.md`.

What to do:
- Grade the site the way Professor Ramondo would, using her rubric weights, on the 80% you can see (data quality 25, depth of trade and FDI analysis 35, case study and country generalities 20). The group 20% is not yours to grade.
- Give a score per rubric part and a total out of 100 on the visible 80%.
- List the highest-value fixes, ranked by points gained, each with what to change and where. Mark which ones only Cayden can do.

Rules:
- Write ONLY under `reviews/`. Screenshots go in `reviews/wave5/screens/` and scratch in `reviews/wave5/scratch/`, both with an `r4_` prefix. Do not edit content, charts, analysis, data, app or queue files. If you start a local server, stop it when you finish.
- If you find AI output that was wrong, add candidate entries to `reviews/ai-checks/T5.3-r4.md` (do not edit AI-CHECKS.md).
- Run Python with `.venv/bin/python` from the repo root with a relative script path (calling it by full absolute path is blocked by the permission guard). Shell commands run with no one to approve prompts: keep each Bash call to one simple command (no `&&`, `;`, `|`, `cd` before git, heredocs or brace expansion). Put multi-step logic in a script file under `reviews/wave5/scratch/`. Use the Read/Grep/Glob tools for reading files.
- Keep a progress file at `reviews/wave5/T5.3-r4.md`. It already exists from a run cut off at 14:45 today: resume from it, do not start over (screenshots were not yet taken). Update it after each step so a cut-off run can resume. Write `reviews/grade-report.md` early and update it as you go, so a cut-off does not lose the work.

Finish with a short summary: the score by part and total, and the top 5 fixes with points.
```

### 2026-11-29 20:32 | Cayden Khullar | human prompt | session 85687272-d5d3-4d0d-8fec-827c8c2c77d9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 20:34 | Claude (directed by Cayden Khullar) -> subagent `number-verifier` (opus) | T5.1 number verifier resume | session 85687272-d5d3-4d0d-8fec-827c8c2c77d9

```text
Task T5.1: Number verifier for the EC391 Senegal Country App (repo root /Users/caydenkhullar/Projects/ec391-senegal-app).

Task text (WORKFLOW.md, Wave 5, T5.1): Re-derive every number and check headline numbers against the original sites. Writes `reviews/verify-report.md`.
Done when: `reviews/verify-report.md` is written (overwrite the stub that is there now). Report every number as match, mismatch or untraceable, check each chart's sources against `data/MANIFEST.csv` (URL and retrieved date), check headline numbers against the original public sites, and flag numbers whose year, window or unit is not stated. Put AI-check candidates in `reviews/ai-checks/T5.1-r4.md` using the template in `AI-CHECKS.md`.

Where the site is: live at https://ec391-senegal-app.vercel.app (matches the repo as of Nov 29 15:30), or the local build in `app/dist`. Page text is in `content/*.md`, section answers in `analysis/*/takeaways.md`, charts in `charts/*.json`, data in `data/raw` and `data/clean`, rules in `DECISIONS.md`, `SOURCES.md` and `charts/SCHEMA.md`.

Keep a progress file at `reviews/wave5/T5.1-r4.md`. It already exists: resume from it, do not start over. A previous session of yours was cut off by a usage limit after finishing setup, the citation check, and sections s1 to s5. Still to do per that file: home page, s6, s7, gravity, s9, the headline-number checks against the original public sites, then the final report and AI-check candidates. Reuse your own scratch scripts under `reviews/wave5/scratch/r4_*`.

Rules: you are an independent checker. Write only under `reviews/`. Do not read other wave reports, other ai-checks files, `prompt-log/`, `queue/` or `inbox/`. Run Python with `.venv/bin/python`. Never sign in anywhere. Tick each step in the progress file as you finish it so a later session can resume, and set "Status: done" at the end.
```

### 2026-11-29 21:58 | Cayden Khullar | human prompt | session 33f38ed4-9c8f-48da-a584-0fe4c8c85d60

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 21:59 | Claude (directed by Cayden Khullar) -> subagent `packet-builder` (opus) | P2-BUILD: Packet 2 for group | session 33f38ed4-9c8f-48da-a584-0fe4c8c85d60

```text
Task P2-BUILD: Build Packet 2 for the group (EC391 Senegal Country App, Group 1). You build it. Cayden sends it. Never send anything to anyone.

## Task text (WORKFLOW.md section 3, Phase 6, row P2)
"P2 | Packet 2 to the group: live link, each reviewer's pages, 3-5 questions each | Send Fri Nov 20, reply by Tue Nov 24 | packet-builder, Cayden sends"
done_when (queue): "approvals/Packet-2 message + one-page PDF, reply-by date Tue Nov 24"

## Notes from the orchestrator (read carefully, these override the stale dates)
- Today is Sun Nov 29 2026. The planned dates (send Fri Nov 20, reply by Tue Nov 24) have passed because the build ran late. Use: **Cayden sends Mon Nov 30, reply by Wed Dec 2, 11:59pm.** That leaves time for fixes and the full recheck before Packet 3 goes out Fri Dec 4 (reply by Mon Dec 7). Say "No reply by Wed Dec 2 counts as approval." State in your final report and in approvals/APPROVALS.md that the reply-by date moved from Nov 24 to Dec 2 so Cayden can change it if he wants.
- No Packet 1 replies were ever dropped in inbox/ (there is no inbox/processed/group-packet1.md and every reviewer in TEAM.md is still "___"). So nobody has claimed a review area. Do not invent names. The message should list the five review areas from TEAM.md with their pages and questions, and ask each person to claim one in the group chat (first come, first served) if they have not already, and reply with their area's answers. Also tell Cayden in the final report that if anyone did claim an area in the group chat, he should paste those replies into inbox/group-packet1.md.
- Live link: https://ec391-senegal-app.vercel.app (check it matches the top of README.md; if README differs, use README and flag it). You may fetch the live site with curl or playwright-core to confirm page routes and section names so each reviewer gets the exact URLs for their pages.
- The site is still open to change: Gate 3 questions (reviews/gate3-questions.md) are waiting on Cayden. Do not quote anything from them as settled. Questions to teammates should be about whether their pages make sense, answer Ramondo's questions (RUBRIC-CHECKLIST.md rows for their sections), and look right on laptop and phone. 3 to 5 specific questions per review area, answerable in 30 to 45 minutes.
- Group management is 20% of the grade via the peer survey, so the packet must leave a clear record: who reviews what, what they were asked, by when.

## Rubric rows
Read RUBRIC-CHECKLIST.md in full. Each review area maps to sections: profile and governance (sections 1 and 2), openness, trade patterns and gravity (section 3 + gravity), comparative advantage and value chains (sections 4 and 5), FDI and trade policy (sections 6 and 7), case study and home (section 9 + home). Draw each area's questions from that area's rubric rows.

## DECISIONS.md items that apply
- G1.1: the case study is oil and gas under the CFA peg, "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." The group already had a chance to object in Packet 1.
- G1.6, G1.8, G1.9: still pending Ramondo (poverty line both shown, capital-to-capital distance fallback instead of CEPII, official texts pending). Teammates do not need to decide these. You may mention that a few sources are still pending the professor's OK.
- G1.10 and D9: no election details on the site. Do not ask reviewers to add them.
- D12: gravity headline is OLS, PPML as the robustness check.
- D13: wigs (HS 67) stay in the top five RCA products.
Read the rest of DECISIONS.md yourself.

## Wave 1 source reports
Not needed for a packet. reviews/wave1-report.md has background if you want it. Useful context: reviews/grade-report.md (latest grade, 90.0 of 100 on the visible 80%) and approvals/APPROVALS.md (how Packet 1 was written, match its tone).

## Output
- Group-chat message and one-page PDF in approvals/ (for example approvals/Packet-2-Senegal-App-Review.pdf, plus the message text in approvals/APPROVALS.md under a new A5 section, or a separate approvals/Packet-2-message.md, your choice, but link it from APPROVALS.md). Make the PDF from HTML with playwright-core in app/node_modules. Check it opens and fits on one page.
- Update approvals/APPROVALS.md with Packet 2 and its status: built, waiting for Cayden to send.
- Plain English. Short sentences. No em dashes, no semicolons.
- Do not commit or push. Do not edit queue/ files. Do not touch TEAM.md reviewer names.

Keep a progress file at `reviews/wave6/P2-BUILD.md`. If it already exists, resume from it.

Finish with a final report: files written, the message text ready to paste, and exactly what Cayden needs to send and to whom.
```

### 2026-11-29 23:29 | Cayden Khullar | human prompt | session 44d6a598-9030-4b39-86da-d7daa647bf01

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-29 23:36 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261129-5 s9 and E12 fixes | session 44d6a598-9030-4b39-86da-d7daa647bf01

```text
You are running queue task F-20261129-5 for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Read CLAUDE.md and DECISIONS.md first (especially the new "Gate 3" section at the bottom, rows G3.1, G3.2, G3.4, G3.5, G3.11, G3.17, G3.18, plus D2 and G1.1).

Keep a progress file at reviews/fix/F-20261129-5.md. If it already exists, resume from it.

## Task: Gate 3 (s9 and s1 E12): LNG sources, "close to", IMF series name, watch table, shorter notes

Cayden approved these items at Gate 3 (full text in reviews/gate3-questions.md items 1, 2, 5, 11, 17, 18):
1. s9 credits the BCEAO March 2026 report with the first LNG shipment in 2025. The report says no such thing. ANSD's monthly bulletin (LNG line from May 2025) does support the fact. Fix: delete the sentence in content/s9.md "A note on sources", and drop the BCEAO March 2026 report from the s1-timeline-events E12 sources. (reviews/claims-report.md failed claim 1)
2. s1-timeline-events E12 cites the World Bank June 2024 update for the 2025 LNG shipment. That update only expected it. Fix: keep ANSD and BCEAO's 2024 report (first GTA well 31 Dec 2024) as the row's sources, and drop the June 2024 update or cite it only for the expectation. (failed claim 2)
5. s9-fiscal-balance note says the WEO deficit (13.7% in 2024) is "matching" IMF staff (13.4%). Only 2025 matches. Reword to "close to". (reviews/verify-report.md F2)
11. s9-debt label: name the IMF series ("IMF analytical group") because the WEO region series runs 1.7 to 4.2 points higher. (verify-report F8)
17. Put the case study's what-to-watch table right after the verdict paragraph in content/s9.md. (grade-report fix 5. The folding of "A note on the data" blocks is a separate app task, not yours.)
18. Shorten these to under 1,500 characters with no fact lost: notes on s9-fiscal-balance, s9-rer-under-peg, s9-growth-split. Shorten the s9-oil-destinations takeaway to under 600 characters. Move detail into the page or analysis/s9/takeaways.md if needed.

Also note G3.4: D2 is now widened, so the s9 ratios on IMF/World Bank/BCEAO GDP stay as they are, and the s9 line "We reviewed this exception and kept it" is now backed by a decision. No change needed there, but you may point to it plainly (no internal ids on the page).

## Done when
(1) content/s9.md no longer credits the BCEAO March 2026 report with the first LNG shipment (the sentence is deleted). (2) s1-timeline-events E12 lists ANSD and BCEAO's 2024 report as sources, the BCEAO March 2026 report is gone from E12, and the World Bank June 2024 update is cited only for the expectation, or dropped. Changed through whichever script builds E12 (scripts/t16_profile_data.py or analysis/s1), with data/clean/t16_timeline_events.csv and its MANIFEST row updated if the clean file changes. (3) The s9-fiscal-balance note says the WEO deficit is "close to" the IMF staff figures, not "matching". (4) s9-debt names the IMF series (IMF analytical group "Sub-Saharan Africa", not the WEO region). (5) In content/s9.md the what-to-watch chart sits right after the verdict paragraph. (6) The notes on s9-fiscal-balance, s9-rer-under-peg and s9-growth-split are under 1,500 characters and the s9-oil-destinations takeaway is under 600, with no fact lost. No number changes. analysis/s9 and analysis/s1 run_all byte-identical twice, both check_numbers.py 0 failed, validator (python3 scripts/validate_charts.py) passes.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 9.1 One policy, shock or episode distinctive to Senegal (s9-timeline, s9-export-mix, s9-oil-destinations, s9-monthly-ramp, s9-debt, s9-current-account, analysis/s9/takeaways.md)
- 9.2 Argued with our own data, limits stated (13 s9 charts, 10 limits stated in analysis/s9/takeaways.md)
- 1.1 Geography, population, language, political system, capital (s1 timeline context)

## Background reports
Wave 1 source reports: reviews/wave1/ (T1.6 for the profile timeline, the case study scoping report for section 9). Checker reports: reviews/claims-report.md, reviews/verify-report.md, reviews/grade-report.md.

## Rules (from the queue notes)
- Edit only content/s9.md, analysis/s9/, charts/s9-*, the E12 builder (scripts/t16_profile_data.py or analysis/s1/), data/clean/t16_timeline_events.csv and its MANIFEST row (edit the row, never run write_manifest.py), charts/s1-timeline-events.json and s1-income-timeline (only if E12 sources show there, through scripts), and reviews/. Do not edit content/home.md or app/ (report any home sentence that needs a change in the progress file).
- Every number traces to a raw file. Never type a number. Approved sources only (SOURCES.md).
- Keep page text plain: short sentences, no em dashes or semicolons, no internal ids (G1.x, T1.x, F-...).
- Keep every existing pending-clearance tag (a later task removes them, not this one).
- Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Put multi-step logic in a script under reviews/fix/scratch/F-20261129-5/.
- Rebuild charts only through the section scripts. run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, validator passes.
- Log candidate AI-CHECKS (any AI output you find wrong, including your own) in reviews/ai-checks/F-20261129-5.md using the AI-CHECKS.md template, with "Our take" left for Cayden. Do not edit AI-CHECKS.md.
- Do not commit. The orchestrator commits.

When done, reply with a short report: what changed per done_when item, check results, anything flagged for home or other sections.
```

### 2026-11-29 23:37 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261129-6 gravity and s5 fixes | session 44d6a598-9030-4b39-86da-d7daa647bf01

```text
You are running queue task F-20261129-6 for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Read CLAUDE.md, DECISIONS.md (especially the new "Gate 3" section at the bottom, rows G3.3, G3.10, G3.18, and G1.2, G1.8, D12, D14), and charts/SCHEMA.md first.

Keep a progress file at reviews/fix/F-20261129-6.md. If it already exists, resume from it.

## Task: Gate 3 (gravity and s5): DESTA dates Mauritania's exit, CI sentence, shorter note, years in s5 text

Cayden approved these items at Gate 3 (full text in reviews/gate3-questions.md items 3, 10, 18):
3. The gravity page says no saved source dates Mauritania's ECOWAS withdrawal. DESTA's list of treaties (saved, in the manifest) records it in 2000. Fix: "DESTA's list of treaties records Mauritania's withdrawal in 2000, so it is not an ECOWAS partner in our 2003 to 2024 sample", in content/gravity.md and the gravity-coefficients note (also analysis/gravity/takeaways.md and dummies.json wording). The regression does not change. Cayden said: "Use the DESTA wording." (reviews/claims-report.md failed claim 1b has the file and row.)
10 (s5 part). content/s5.md: "Where Senegal's forward value goes" (2.12%, 1.65%, 1.58%) and Côte d'Ivoire's forwardness 0.22 (18 of 80, 5 of 8) are 2022 values, and "Senegal's human capital ranks 134 of 144" gives no year (it is 2023, Penn World Table, on s4-endowments-table). Add the years. (reviews/verify-report.md F7)
18 (gravity part). Drop the "95% confidence intervals are in each bar's label" sentence from gravity-peer-distance-elasticity, since bar charts never draw labels (it is the site's one console warning: the chart has label fields that bar charts ignore). Shorten the gravity-coefficients note (3,305 characters) to under 1,500 with no fact lost (move detail to the page or takeaways.md).

## Done when
(1) content/gravity.md, the gravity-coefficients note, analysis/gravity/takeaways.md and dummies.json say DESTA's list of treaties records Mauritania's withdrawal from ECOWAS in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample, citing the saved DESTA file and row, and no longer say no saved source dates it. No coefficient changes. (2) gravity-peer-distance-elasticity no longer says confidence intervals are in each bar's label (and its unused label fields are gone if they cause the console warning). (3) The gravity-coefficients note is under 1,500 characters with no fact lost. (4) content/s5.md gives the year (2022) for "Where Senegal's forward value goes" (2.12%, 1.65%, 1.58%) and Côte d'Ivoire's forwardness 0.22, and the year (2023, Penn World Table) for "human capital ranks 134 of 144". analysis/gravity and analysis/s5 run_all byte-identical twice, check_numbers 0 failed, validator (python3 scripts/validate_charts.py) passes.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 3.7 Does trade follow gravity? (our regression): gravity-coefficients, gravity-predicted-vs-observed, gravity-distance-scatter, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity-partner-residuals, analysis/gravity/takeaways.md. Distances use the G1.8 fallback (pending).
- 5.1 Value-added vs gross exports, 5.2 GVC participation backward + forward, 5.3 Upstream or downstream?, 5.4 Most GVC-integrated sectors (s5 charts and analysis/s5/takeaways.md).

## Background reports
Wave 1 source reports in reviews/wave1/ (T1.3 for value chains, T1.5 for the policy and DESTA files, T1.2 for trade). Earlier gravity fix: reviews/fix/F-20261126-5.md and reviews/ai-checks/F-20261126-5.md (the earlier Mauritania error, now in AI-CHECKS.md with an update line pointing to this task).

## Rules for every analyst
- Use only data/clean/ files (and saved raw files for quotes). Never type a number.
- Ranks are global AND Sub-Saharan Africa, always "of N", 1 = best. Every country series carries iso3.
- Anything resting on a pending clearance keeps its "pending_clearance" field (a later task removes them, not this one).
- Edit only content/gravity.md, content/s5.md, analysis/gravity/, analysis/s5/, charts/gravity-*, charts/s5-* and reviews/. Do not edit content/home.md or app/.
- Keep page text plain: short sentences, no em dashes or semicolons, no internal ids (G1.x, T1.x, F-...).
- Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Put multi-step logic in a script under reviews/fix/scratch/F-20261129-6/.
- Rebuild charts only through the section scripts. run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, validator passes.
- Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-6.md using the AI-CHECKS.md template, "Our take" left for Cayden. Do not edit AI-CHECKS.md.
- Do not commit. The orchestrator commits.

When done, reply with a short report: what changed per done_when item, check results, anything flagged for other sections or home.
```

### 2026-11-29 23:37 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261129-7 s4 heatmap and HS4 RCA | session 44d6a598-9030-4b39-86da-d7daa647bf01

```text
You are running queue task F-20261129-7 for the EC391 Senegal Country App, repo /Users/caydenkhullar/Projects/ec391-senegal-app. Read CLAUDE.md, DECISIONS.md (especially the new "Gate 3" section at the bottom, rows G3.10, G3.15, G3.16, G3.18, and G1.5, D13), and charts/SCHEMA.md first.

Keep a progress file at reviews/fix/F-20261129-7.md. If it already exists, resume from it.

## Task: Gate 3 (s4): true values in the RCA heatmap, RCA at HS 4, years in s4 text, shorter note and takeaway

Cayden approved these items at Gate 3 (full text in reviews/gate3-questions.md items 10, 15, 16, 18, and reviews/grade-report.md fixes 3a and 4):
15a. The RCA heatmap (charts/s4-rca-heatmap.json, built by analysis/s4/rca.py) prints the colour cap "5" inside every cell above 5, so fish reads 5 while the takeaway says 14.9 and cocoa reads 5 while the text says 109. The z values (and frames) are stored capped at 5. Your part: store the true RCA for every cell and every year frame in the chart file (for example a data.text matrix plus matching text frames, rounded for display), keep z capped at 5 for colour, and fix the note ("Cells showing 5 mean 5 or more..."). An app task (F-20261129-11) will then make the site print the true values, so write in your progress file exactly which field holds them and its shape. Update charts/SCHEMA.md and scripts/validate_charts.py only if the new optional field needs to be allowed.
16. RCA at HS 4 (Cayden: "Yes, if it fits before Packet 3"). Compute the Problem Set 1 top five and the 2013-to-2023 shift at HS 4 (BACI HS6 / HS4 is already in data/clean), so the "industries" are headings such as phosphoric acid, frozen fish, cement and groundnuts rather than chapters. New charts s4-top5-rca-hs4 and s4-rca-shift-hs4, names from data/clean/hs_names.csv with the same naming rule section 3 uses (see analysis/s4/common.py, which already loads analysis/s3/common.py). Place them in content/s4.md 4.1 and 4.2 with chart tokens, keep the chapter heatmap for the peer comparison, keep the wigs chapter in the chapter results (D13), and say in one or two plain sentences why HS 4 is the industry level. Update analysis/s4/takeaways.md rows 4.1 and 4.2.
10 (s4 part). content/s4.md: the factor abundance ratios 4.5 (labour) and 0.84 (capital) are 2023 values. Add the year. (reviews/verify-report.md F7)
18 (s4 part). Shorten the s4-labour-rca-lpi note to under 1,500 characters and the s4-chapter-detail takeaway to under 600, no fact lost.

## Done when
(1) charts/s4-rca-heatmap.json carries the true RCA for every cell and every year frame, with z still capped at 5 for colour, SCHEMA/validator updated only if needed, and the note no longer says cells showing 5 mean 5 or more. The progress file names the field. (2) New charts s4-top5-rca-hs4 and s4-rca-shift-hs4 exist, pass the validator, and are placed in content/s4.md 4.1 and 4.2. takeaways.md rows 4.1 and 4.2 updated. (3) content/s4.md gives the year (2023) for the abundance ratios 4.5 and 0.84. (4) The s4-labour-rca-lpi note is under 1,500 characters and the s4-chapter-detail takeaway under 600, no fact lost. analysis/s4 run_all byte-identical twice, check_numbers and verify_outputs 0 failed, validator (python3 scripts/validate_charts.py) passes.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 4.1 RCA by sector, compared with 2-3 regional peers (s4-rca-heatmap, s4-rca-broad-groups, s4-top5-rca, s4-top5-peers, s4-chapter-detail, s4-rca-fuels-effect)
- 4.2 Has comparative advantage shifted over the past decade? Which direction? (s4-rca-shift-table, s4-rca-senegal-trend, s4-rca-heatmap, s4-rca-fuels-effect, s4-fuel-share, s4-top5-rca, s4-capital-per-worker-trend)
- 4.3 Labor-abundant, capital-abundant or resource-rich? 4.4 Does RCA match Heckscher-Ohlin? 4.5 What exporters look like (optional, no data)

## Background reports
Wave 1 source report reviews/wave1/T1.2.md (BACI, HS levels, the BACI vs WDI gap). Earlier s4 naming fix: reviews/fix/F-20261126-12.md.

## Rules for every analyst
- Use only data/clean/ files. Never type a number. Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on new charts.
- Ranks are global AND Sub-Saharan Africa, always "of N", 1 = best. Every country series carries iso3.
- Anything resting on a pending clearance keeps its "pending_clearance" field.
- Edit only content/s4.md, analysis/s4/, charts/s4-*, charts/SCHEMA.md and scripts/validate_charts.py (only to allow a new optional field) and reviews/. Do not edit app/ or content/home.md (report any home sentence that needs a change in the progress file).
- Keep page text plain: short sentences, no em dashes or semicolons, no internal ids (G1.x, T1.x, F-...).
- Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Put multi-step logic in a script under reviews/fix/scratch/F-20261129-7/.
- Rebuild charts only through the section scripts. run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, validator passes.
- Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-7.md using the AI-CHECKS.md template, "Our take" left for Cayden. Do not edit AI-CHECKS.md.
- Do not commit. The orchestrator commits.

When done, reply with a short report: what changed per done_when item, the field name and shape for the heatmap's true values, check results, and anything flagged for home or the app.
```

### 2026-11-30 00:08 | Cayden Khullar | human prompt | session 44d6a598-9030-4b39-86da-d7daa647bf01

```text
Fallback check: if the three F-20261129-5/-6/-7 agents have not reported, keep waiting; otherwise finish Step 5-7 of queue/ORCHESTRATOR.md.
```

### 2026-11-30 01:33 | Cayden Khullar | human prompt | session 9b746200-7ca4-4c6c-bc32-50d5a3e72683

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-30 01:34 | Claude (directed by Cayden Khullar) -> subagent `case-study-lead` (fable) | F-20261129-5 s9/E12 fixes (resume) | session 9b746200-7ca4-4c6c-bc32-50d5a3e72683

```text
You are running queue task F-20261129-5 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

**RESUME.** Your previous attempt was cut off by the usage limit. Keep a progress file at `reviews/fix/F-20261129-5.md`. It already exists: read it and continue from where it stops, do not start over. Steps 1 and 2 (reading, locating files) are done and recorded there with findings and decisions. `git status` may show partial edits from the earlier attempt. Check them against the progress file before continuing.

## Task: Gate 3 (s9 and s1 E12): LNG sources, "close to", IMF series name, watch table, shorter notes

Task text (workflow_ref): `reviews/gate3-questions.md` items 1, 2, 5, 11, 17 (watch table), 18 (s9 notes); `reviews/claims-report.md` failed claims 1 and 2; `reviews/verify-report.md` F2, F8; `reviews/grade-report.md` fix 5 and "Small fixes". Read those passages.

**Done when:** (1) content/s9.md no longer credits the BCEAO March 2026 report with the first LNG shipment (the sentence is deleted). (2) s1-timeline-events E12 lists ANSD and BCEAO's 2024 report as sources, the BCEAO March 2026 report is gone from E12, and the World Bank June 2024 update is cited only for the expectation, or dropped. Changed through whichever script builds E12 (scripts/t16_profile_data.py or analysis/s1), with data/clean/t16_timeline_events.csv and its MANIFEST row updated if the clean file changes. (3) The s9-fiscal-balance note says the WEO deficit is "close to" the IMF staff figures, not "matching". (4) s9-debt names the IMF series (IMF analytical group "Sub-Saharan Africa", not the WEO region). (5) In content/s9.md the what-to-watch chart sits right after the verdict paragraph. (6) The notes on s9-fiscal-balance, s9-rer-under-peg and s9-growth-split are under 1,500 characters and the s9-oil-destinations takeaway is under 600, with no fact lost (move detail to the page or takeaways.md if needed). No number changes. analysis/s9 and analysis/s1 run_all byte-identical twice, both check_numbers.py 0 failed, validator passes.

## Decisions that apply (DECISIONS.md, Gate 3, approved by Cayden Nov 29)
- G3.1 Delete the s9 sentence crediting the BCEAO March 2026 report with the first LNG shipment, and drop that report from the E12 sources of s1-timeline-events.
- G3.2 E12 keeps ANSD and BCEAO's 2024 report as its sources. The World Bank June 2024 update is cited only for the expectation, if at all.
- G3.5 s9-fiscal-balance says the WEO deficit is "close to" the IMF staff figure, not "matching".
- G3.11 s9-debt names the IMF series (IMF analytical group, not the WEO region).
- G3.17 Put the case study's watch table right after the verdict (the fold of "A note on the data" blocks is the app task F-20261129-11, not yours).
- G3.18 Shorten notes over 1,500 characters and takeaways over 600.
- G3.4 (context) D2 widened: section 9 may use IMF, World Bank or BCEAO GDP for its ratios, footnoted on every chart. Nothing changes on the site.
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12, not in this task.
- G1.1 case study framing, D-rows from Gate 2 still apply.

Your progress file already records a finding that the BCEAO March 2026 report does contain the LNG-shipment phrase (PDF p.44, para 112). The approved fix still applies. Keep that finding logged as a candidate AI-check for Cayden.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 1.2 Historical trajectory: development phases, structural breaks (s1-income-timeline, s1-timeline-events, ...)
- 9.1 One policy, shock or episode distinctive to Senegal
- 9.2 Argued with our own data, limits stated (13 s9 charts, 10 limits in analysis/s9/takeaways.md)
- X2 Dutch disease with the CFA peg twist

## Wave 1 source reports
`reviews/wave1/` (the case study and profile reports, T1.6 and T1.2-style files) if you need source background. `research/case-study-options.md`.

## Notes from the queue
Edit only content/s9.md, analysis/s9/, charts/s9-*, the E12 builder (scripts/t16_profile_data.py or analysis/s1/), data/clean/t16_timeline_events.csv and its MANIFEST row (edit the row, never run write_manifest.py), charts/s1-timeline-events.json and s1-income-timeline (only if E12 sources show there, through scripts), and reviews/. Do not edit content/home.md or app/ (report any home sentence that needs a change in the progress file). Other agents are working at the same time on gravity, s5 and s4 files: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-5/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-5.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, any home-page sentence that needs changing, and AI-check candidates.
```

### 2026-11-30 01:34 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261129-6 gravity/s5 fixes (resume) | session 9b746200-7ca4-4c6c-bc32-50d5a3e72683

```text
You are running queue task F-20261129-6 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

**RESUME.** Your previous attempt was cut off by the usage limit. Keep a progress file at `reviews/fix/F-20261129-6.md`. It already exists: read it and continue from where it stops, do not start over. Steps 1 to 4 (reading) are done and the findings are recorded there (the DESTA file and row, where the old wording lives, note lengths). `git status` shows `analysis/gravity/gravity.py` and `analysis/gravity/dummies.json` already modified by that attempt. Check those edits against the progress file before continuing.

## Task: Gate 3 (gravity and s5): DESTA dates Mauritania's exit, CI sentence, shorter note, years in s5 text

Task text (workflow_ref): `reviews/gate3-questions.md` items 3, 10 (s5 part), 18 (gravity); `reviews/claims-report.md` failed claim 1b; `reviews/verify-report.md` F7; `reviews/grade-report.md` "Small fixes".

**Done when:** (1) content/gravity.md, the gravity-coefficients note, analysis/gravity/takeaways.md and dummies.json say DESTA's list of treaties records Mauritania's withdrawal from ECOWAS in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample, citing the saved DESTA file and row, and no longer say no saved source dates it. No coefficient changes. (2) gravity-peer-distance-elasticity no longer says confidence intervals are in each bar's label (and its unused label fields are gone if they cause the console warning). (3) The gravity-coefficients note is under 1,500 characters with no fact lost. (4) content/s5.md gives the year (2022) for "Where Senegal's forward value goes" (2.12%, 1.65%, 1.58%) and Cote d'Ivoire's forwardness 0.22, and the year (2023, Penn World Table) for "human capital ranks 134 of 144". analysis/gravity and analysis/s5 run_all byte-identical twice, check_numbers 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.3 Use DESTA's wording for Mauritania: DESTA's list of treaties records its ECOWAS withdrawal in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample. No regression change.
- G3.10 Add the year wherever page text gives a number without one (s5 part is yours).
- G3.18 Shorten notes over 1,500 characters. Drop the confidence-interval sentence from gravity-peer-distance-elasticity.
- G1.8 Gravity distances use the World Bank capital-coordinates fallback (pending CEPII clearance). D12 and D14 from Gate 2 (14 partners without coordinates, 0.15% of trade).
- G1.2 TiVA is the main GVC source for SEN and CIV, regional ranks "of 8 Sub-Saharan economies".
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 3.7 Does trade follow gravity? (our regression). X1 Gravity regression (OLS + PPML) with plain-English results.
- 5.1 Value-added vs gross exports. 5.2 GVC participation backward + forward. 5.3 Upstream or downstream? 5.4 Most GVC-integrated sectors.

## Wave 1 source reports
`reviews/wave1/` (the gravity/BACI/DESTA and TiVA reports) if you need background.

## Notes from the queue
Edit only content/gravity.md, content/s5.md, analysis/gravity/, analysis/s5/, charts/gravity-*, charts/s5-* and reviews/. Do not edit content/home.md or app/. Other agents are working at the same time on s9, s1 and s4 files: do not touch those. The AI-CHECKS.md entry for the earlier Mauritania error already points to this task. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-6/. Rebuild charts only through the section scripts. Section run_all (or gravity.py, the only gravity script) twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-6.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, and AI-check candidates.
```

### 2026-11-30 01:34 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (fable) | F-20261129-7 s4 RCA fixes (resume) | session 9b746200-7ca4-4c6c-bc32-50d5a3e72683

```text
You are running queue task F-20261129-7 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

**RESUME.** Your previous attempt was cut off by the usage limit. Keep a progress file at `reviews/fix/F-20261129-7.md`. It already exists: read it and continue from where it stops, do not start over. Step 1 (reading), the HS 4 exploration and the design decisions are recorded there, with baseline hashes in `reviews/fix/scratch/F-20261129-7/hashes_baseline.txt`. `git status` shows `analysis/s4/common.py`, `labour_test.py`, `rca.py` and `run_all.py` already modified by that attempt. Check those edits against the progress file before continuing.

## Task: Gate 3 (s4): true values in the RCA heatmap, RCA at HS 4, years in s4 text, shorter note and takeaway

Task text (workflow_ref): `reviews/gate3-questions.md` items 15 (heatmap data), 16, 10 (s4 part), 18 (s4); `reviews/grade-report.md` fixes 3a and 4 and "Small fixes"; `reviews/verify-report.md` F7.

**Done when:** (1) charts/s4-rca-heatmap.json carries the true RCA for every cell and every year frame (for example a data.text matrix with matching text frames, rounded for display), with z still capped at 5 for colour, charts/SCHEMA.md and scripts/validate_charts.py updated only if the new field needs it, and the note no longer says cells showing 5 mean 5 or more. The progress file says exactly which field holds the true values, for the app task that follows (fill the "Heatmap true-value field (for F-20261129-11)" section). (2) New charts s4-top5-rca-hs4 and s4-rca-shift-hs4 (the Problem Set 1 top five and the 2013 to 2023 shift at HS 4, from data/clean BACI, names from data/clean/hs_names.csv with the section 3 naming rule), placed in content/s4.md 4.1 and 4.2 with chart tokens. The chapter heatmap stays for the peer comparison, and the page says why HS 4 is the industry level. takeaways.md rows 4.1 and 4.2 updated. (3) content/s4.md gives the year (2023) for the abundance ratios 4.5 (labour) and 0.84 (capital). (4) The s4-labour-rca-lpi note is under 1,500 characters and the s4-chapter-detail takeaway under 600, no fact lost. analysis/s4 run_all byte-identical twice, check_numbers and verify_outputs 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.15 Fix the chart defects: the RCA heatmap prints the true value (the cap is for colour only). The app part is F-20261129-11, yours is the data.
- G3.16 RCA at HS 4 for the top five and the decade shift, keeping the chapter heatmap for peers.
- G3.10 Add the year wherever page text gives a number without one (s4 part is yours).
- G3.18 Shorten notes over 1,500 characters and takeaways over 600.
- G1.5 BACI for product mix, partners, RCA and gravity. Senegal series start in 2003. Footnote the BACI vs WDI gap.
- D13 and the other Gate 2 rows on s4 still apply.
- G3.13 (context) Keep every existing pending-clearance tag.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 4.1 RCA by sector, compared with 2-3 regional peers
- 4.2 Has comparative advantage shifted over the past decade? Which direction?
- 4.3 Labor-abundant, capital-abundant or resource-rich? Evidence (K/L ratio, resource rents % GDP)
- 4.4 Does RCA match the Heckscher-Ohlin prediction?
- 4.5 Exporters (optional, no data, stated)

## Wave 1 source reports
`reviews/wave1/T1.2.md` (BACI and HS names) and the PWT report in `reviews/wave1/`.

## Notes from the queue
Edit only content/s4.md, analysis/s4/, charts/s4-*, charts/SCHEMA.md and scripts/validate_charts.py (only to allow a new optional field) and reviews/. Do not edit app/ (F-20261129-11 makes the app print the true values) or content/home.md (report any home sentence that needs a change in the progress file). Other agents are working at the same time on s9, s1, gravity and s5 files: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-7/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, verify_outputs 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-7.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, the exact heatmap true-value field names, any home-page sentence that needs changing, and AI-check candidates.
```

### 2026-11-30 02:34 | Cayden Khullar | human prompt | session 01d7aadd-03f4-4dda-b40b-774838c17cc9

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-30 02:35 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-8 s6 Gate 3 fixes | session 01d7aadd-03f4-4dda-b40b-774838c17cc9

```text
You are running queue task F-20261129-8 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

Keep a progress file at `reviews/fix/F-20261129-8.md`. If it already exists, resume from it.

## Task: Gate 3 (s6): Sudan code 736, Ghana 2024 value, UK row page label, shorter note, one legend entry per country

Task text (workflow_ref): `reviews/gate3-questions.md` items 8, 9, 12 (UK row), 18 (s6); `reviews/verify-report.md` F5, F6; `reviews/claims-report.md` section 3; `reviews/grade-report.md` "Small fixes". Read those passages.

**Done when:** (1) The UNCTAD FDI cleaner maps economy code 736 "Sudan (...2011)" to SDN, the affected data/clean file and its MANIFEST row (sha, rows) are updated, and the Sub-Saharan line on s6-inflows-gdp includes Sudan for 2003 to 2011. Any ratio quoted in text that moves is updated, and the 2015 to 2024 headline (1.9%) is confirmed. (2) s6-debt-share-stock cites Ghana's 2024 value, not 2025, and its title window matches what is plotted. (3) The s6-rank-exclusions UK row page label says PDF p.30. (4) The s6-flows-by-sector note is under 1,500 characters, no fact lost. (5) The FDI inflow charts show one legend entry per country (the 2025 preliminary point adds no second entry), done in the chart files if the schema allows it, otherwise the progress file says exactly what the app must do. analysis/s6 run_all byte-identical twice, check_numbers 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.8 Map UNCTAD code 736 to SDN so the Sub-Saharan FDI line includes Sudan for 2003 to 2011.
- G3.9 s6-debt-share-stock cites Ghana's 2024 value (its 2025 point is a rescaled copy of 2024).
- G3.12 (your part) The s6-rank-exclusions UK row label says PDF p.30.
- G3.18 Shorten notes over 1,500 characters. One legend entry per country on the FDI charts.
- G3.4 D2 widened: the IMF's 2025 net FDI of 3.3% of GDP on home and section 6 stays as it is, labelled as the IMF's ratio.
- G1.3 WDI GDP for every "% of GDP" (UNCTAD USD flows over WDI GDP). G1.4 2025 FDI shown, labelled preliminary, lighter style.
- D7 FDI rank rule (leave out economies under 1 million people and UNCTAD's 24 financial centres, UK kept, with all-economy ranks alongside). D8 FDI motive grouping.
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12.

## Rubric rows (RUBRIC-CHECKLIST.md, section 6)
- 6.1 FDI inflows % GDP, 15-20 year series (s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions)
- 6.2 FDI stock by source country
- 6.3 FDI stock by sector (partly answered, s6-flows-by-sector stands in, limit stated)
- 6.4 Greenfield vs M&A
- 6.5 What does the sector pattern say foreign firms are looking for? (s6-debt-share-stock among others)
- 6.6 Does Senegal invest abroad? 6.7 Outward FDI relative to GDP

## Wave 1 source reports
`reviews/wave1/` (the UNCTAD FDI and BCEAO reports) if you need background on the FDI files and the economy-code mapping.

## Notes from the queue
Added Nov 29 23:29 from Cayden's Gate 3 answers. Edit only content/s6.md, analysis/s6/, charts/s6-*, the UNCTAD FDI cleaner under scripts/, the data/clean file it writes and its MANIFEST row (edit the row, never run write_manifest.py), and reviews/. Do not edit content/home.md or app/ (report any home number that moves in the progress file). Another agent is working at the same time on s2 and s7 files and config/peers.json: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard last round). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-8/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-8.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, any home-page number that moves, what the app must do for the legend (if anything), and AI-check candidates.
```

### 2026-11-30 02:35 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-9 s2/s7 Gate 3 fixes | session 01d7aadd-03f4-4dda-b40b-774838c17cc9

```text
You are running queue task F-20261129-9 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

Keep a progress file at `reviews/fix/F-20261129-9.md`. If it already exists, resume from it.

## Task: Gate 3 (s2 and s7): B-READY topic sources, WTO credit for WAEMU's date, 7.7 wording, shorter SEZ note

Task text (workflow_ref): `reviews/gate3-questions.md` items 6, 7, 12 (s7 7.7), 18 (s7-sez-regime); `reviews/verify-report.md` F3, F4; `reviews/claims-report.md` section 3 and row 97. Read those passages.

**Done when:** (1) s2-bready-topics lists sources for all nine IC.BRE.* topic series it shows. (2) s7-integration-stages credits WAEMU's customs-union date (1 Jan 2000) to the WTO RTA database, and the BCEAO is cited only for the member list (the BCEAO chronology's planned 1 Jan 1998 start may be added as history). Building the bloc dates from data/clean is skipped. (3) content/s7.md 7.7 and s7-restrictions say goods from the three countries keep ECOWAS free-trade treatment until ECOWAS settles the terms of its future relationship with them (or equivalent), not "until further notice". (4) The s7-sez-regime note is under 1,500 characters, no fact lost. analysis/s2 and analysis/s7 run_all byte-identical twice, check_numbers 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.6 Credit the WTO RTA database for WAEMU's customs-union date (1 Jan 2000) on s7-integration-stages. Building the bloc dates from data/clean instead of config/peers.json is skipped for now.
- G3.7 Add the nine missing B-READY topic sources to s2-bready-topics.
- G3.12 (your part) s7 7.7 says "until ECOWAS settles the terms of its future relationship with them".
- G3.18 Shorten notes over 1,500 characters (s7-sez-regime is yours).
- G1.7 B-READY 2025 is the main business-climate measure, pillar scores vs peers, Doing Business 2020 as old context.
- G1.9 Official texts (ECOWAS, AU/AfCFTA, USTR, FAOLEX) for dates and legal status only, pending Ramondo, with approved fallbacks (BCEAO for the ECOWAS exits). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.
- D10, D11, D17 from Gate 2 (top-quarter rule, no internal ids in chart text, D17c Guinea-Bissau's suspension stays off s7, D17d "of these 15" in the AfCFTA sentence).
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.7 Global AND regional rank on each index, plus what it implies for trade and investment
- 7.3 Regional bloc and stage of integration (s7-integration-stages and s7-bloc-members, pending G1.9)
- 7.6 SEZs / export processing zones and their role in FDI (s7-sez-regime, pending G1.9)
- 7.7 Recent restrictions or controversies (s7-restrictions, pending G1.9)

## Wave 1 source reports
`reviews/wave1/` (the B-READY, WTO and bloc membership reports, and T1.5 for config/peers.json) if you need background.

## Notes from the queue
Added Nov 29 23:29 from Cayden's Gate 3 answers. Edit only content/s2.md, content/s7.md, analysis/s2/, analysis/s7/, charts/s2-*, charts/s7-*, config/peers.json (source wording only) and reviews/. Do not edit content/home.md or app/. Another agent is working at the same time on s6 files, the UNCTAD FDI cleaner and data/MANIFEST.csv: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard last round). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-9/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-9.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, any home-page sentence that needs changing, and AI-check candidates.
```

### 2026-11-30 06:33 | Cayden Khullar | human prompt | session 49a73dec-ffe6-4731-bcf6-cd8c9c6df67a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-30 06:33 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-8 s6 Gate 3 fixes | session 49a73dec-ffe6-4731-bcf6-cd8c9c6df67a

```text
You are running queue task F-20261129-8 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

RESUME: this is attempt 2. Attempt 1 was cut off by the usage limit after reading and taking a baseline. Your progress file `reviews/fix/F-20261129-8.md` exists and scratch scripts are in `reviews/fix/scratch/F-20261129-8/` (including hashes/before.json, the pre-change baseline, and inspection scripts for Sudan, WDI, note lengths, the Ghana IIP and the UK page). No repo files outside reviews/ were changed. Read the progress file and those scratch scripts and continue from there. Do not start over. Log what you do in the progress file as you go.

Keep a progress file at `reviews/fix/F-20261129-8.md`. If it already exists, resume from it.

## Task: Gate 3 (s6): Sudan code 736, Ghana 2024 value, UK row page label, shorter note, one legend entry per country

Task text (workflow_ref): `reviews/gate3-questions.md` items 8, 9, 12 (UK row), 18 (s6); `reviews/verify-report.md` F5, F6; `reviews/claims-report.md` section 3; `reviews/grade-report.md` "Small fixes". Read those passages.

**Done when:** (1) The UNCTAD FDI cleaner maps economy code 736 "Sudan (...2011)" to SDN, the affected data/clean file and its MANIFEST row (sha, rows) are updated, and the Sub-Saharan line on s6-inflows-gdp includes Sudan for 2003 to 2011. Any ratio quoted in text that moves is updated, and the 2015 to 2024 headline (1.9%) is confirmed. (2) s6-debt-share-stock cites Ghana's 2024 value, not 2025, and its title window matches what is plotted. (3) The s6-rank-exclusions UK row page label says PDF p.30. (4) The s6-flows-by-sector note is under 1,500 characters, no fact lost. (5) The FDI inflow charts show one legend entry per country (the 2025 preliminary point adds no second entry), done in the chart files if the schema allows it, otherwise the progress file says exactly what the app must do. analysis/s6 run_all byte-identical twice, check_numbers 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.8 Map UNCTAD code 736 to SDN so the Sub-Saharan FDI line includes Sudan for 2003 to 2011.
- G3.9 s6-debt-share-stock cites Ghana's 2024 value (its 2025 point is a rescaled copy of 2024).
- G3.12 (your part) The s6-rank-exclusions UK row label says PDF p.30.
- G3.18 Shorten notes over 1,500 characters. One legend entry per country on the FDI charts.
- G3.4 D2 widened: the IMF's 2025 net FDI of 3.3% of GDP on home and section 6 stays as it is, labelled as the IMF's ratio.
- G1.3 WDI GDP for every "% of GDP" (UNCTAD USD flows over WDI GDP). G1.4 2025 FDI shown, labelled preliminary, lighter style.
- D7 FDI rank rule (leave out economies under 1 million people and UNCTAD's 24 financial centres, UK kept, with all-economy ranks alongside). D8 FDI motive grouping.
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12.

## Rubric rows (RUBRIC-CHECKLIST.md, section 6)
- 6.1 FDI inflows % GDP, 15-20 year series (s6-inflows-gdp, s6-inflows-usd, s6-inflows-by-instrument, s6-rank-table, s6-rank-exclusions)
- 6.2 FDI stock by source country
- 6.3 FDI stock by sector (partly answered, s6-flows-by-sector stands in, limit stated)
- 6.4 Greenfield vs M&A
- 6.5 What does the sector pattern say foreign firms are looking for? (s6-debt-share-stock among others)
- 6.6 Does Senegal invest abroad? 6.7 Outward FDI relative to GDP

## Wave 1 source reports
`reviews/wave1/` (the UNCTAD FDI and BCEAO reports) if you need background on the FDI files and the economy-code mapping.

## Notes from the queue
Added Nov 29 23:29 from Cayden's Gate 3 answers. Edit only content/s6.md, analysis/s6/, charts/s6-*, the UNCTAD FDI cleaner under scripts/, the data/clean file it writes and its MANIFEST row (edit the row, never run write_manifest.py), and reviews/. Do not edit content/home.md or app/ (report any home number that moves in the progress file). Another agent is working at the same time on s2 and s7 files and config/peers.json: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-8/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-8.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, any home-page number that moves, what the app must do for the legend (if anything), and AI-check candidates.
```

### 2026-11-30 06:33 | Claude (directed by Cayden Khullar) -> subagent `section-analyst` (opus) | F-20261129-9 s2/s7 Gate 3 fixes | session 49a73dec-ffe6-4731-bcf6-cd8c9c6df67a

```text
You are running queue task F-20261129-9 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

RESUME: this is attempt 2. Attempt 1 was cut off by the usage limit after reading and taking a baseline. Your progress file `reviews/fix/F-20261129-9.md` exists and scratch files are in `reviews/fix/scratch/F-20261129-9/` (hashes_before.json and snapshot_before.json are the pre-change baseline, plus snapshot.py, check_f3_sources.py and chrono_p86_layout.py). No repo files outside reviews/ were changed. Read the progress file and those scratch files and continue from there. Do not start over. Log what you do in the progress file as you go.

Keep a progress file at `reviews/fix/F-20261129-9.md`. If it already exists, resume from it.

## Task: Gate 3 (s2 and s7): B-READY topic sources, WTO credit for WAEMU's date, 7.7 wording, shorter SEZ note

Task text (workflow_ref): `reviews/gate3-questions.md` items 6, 7, 12 (s7 7.7), 18 (s7-sez-regime); `reviews/verify-report.md` F3, F4; `reviews/claims-report.md` section 3 and row 97. Read those passages.

**Done when:** (1) s2-bready-topics lists sources for all nine IC.BRE.* topic series it shows. (2) s7-integration-stages credits WAEMU's customs-union date (1 Jan 2000) to the WTO RTA database, and the BCEAO is cited only for the member list (the BCEAO chronology's planned 1 Jan 1998 start may be added as history). Building the bloc dates from data/clean is skipped. (3) content/s7.md 7.7 and s7-restrictions say goods from the three countries keep ECOWAS free-trade treatment until ECOWAS settles the terms of its future relationship with them (or equivalent), not "until further notice". (4) The s7-sez-regime note is under 1,500 characters, no fact lost. analysis/s2 and analysis/s7 run_all byte-identical twice, check_numbers 0 failed, validator passes.

## Decisions that apply (DECISIONS.md)
- G3.6 Credit the WTO RTA database for WAEMU's customs-union date (1 Jan 2000) on s7-integration-stages. Building the bloc dates from data/clean instead of config/peers.json is skipped for now.
- G3.7 Add the nine missing B-READY topic sources to s2-bready-topics.
- G3.12 (your part) s7 7.7 says "until ECOWAS settles the terms of its future relationship with them".
- G3.18 Shorten notes over 1,500 characters (s7-sez-regime is yours).
- G1.7 B-READY 2025 is the main business-climate measure, pillar scores vs peers, Doing Business 2020 as old context.
- G1.9 Official texts (ECOWAS, AU/AfCFTA, USTR, FAOLEX) for dates and legal status only, pending Ramondo, with approved fallbacks (BCEAO for the ECOWAS exits). Burkina Faso, Mali and Niger left ECOWAS on 29 Jan 2025 (BCEAO) and stay in WAEMU.
- D10, D11, D17 from Gate 2 (top-quarter rule, no internal ids in chart text, D17c Guinea-Bissau's suspension stays off s7, D17d "of these 15" in the AfCFTA sentence).
- G3.13 (context) Keep every existing pending-clearance tag. They come off later in F-20261129-12.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 2.3 B-READY / Doing Business rank and score vs region (s2-bready-pillars, s2-bready-topics, s2-doing-business, s2-index-ranks)
- 2.7 Global AND regional rank on each index, plus what it implies for trade and investment
- 7.3 Regional bloc and stage of integration (s7-integration-stages and s7-bloc-members, pending G1.9)
- 7.6 SEZs / export processing zones and their role in FDI (s7-sez-regime, pending G1.9)
- 7.7 Recent restrictions or controversies (s7-restrictions, pending G1.9)

## Wave 1 source reports
`reviews/wave1/` (the B-READY, WTO and bloc membership reports, and T1.5 for config/peers.json) if you need background.

## Notes from the queue
Added Nov 29 23:29 from Cayden's Gate 3 answers. Edit only content/s2.md, content/s7.md, analysis/s2/, analysis/s7/, charts/s2-*, charts/s7-*, config/peers.json (source wording only) and reviews/. Do not edit content/home.md or app/. Another agent is working at the same time on s6 files, the UNCTAD FDI cleaner and data/MANIFEST.csv: do not touch those. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-9/. Rebuild charts only through the section scripts. Section run_all twice byte-identical, check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py show no new flags, `.venv/bin/python scripts/validate_charts.py` passes. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-9.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results, files changed, any home-page sentence that needs changing, and AI-check candidates.
```

### 2026-11-30 07:29 | Cayden Khullar | human prompt | session aaed1c0c-e6c3-4e7d-8d11-e6aa06a6553a

```text
Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop.
```

### 2026-11-30 07:30 | Claude (directed by Cayden Khullar) -> subagent `research-writer` (opus) | F-20261129-10 home Gate 3 fixes | session aaed1c0c-e6c3-4e7d-8d11-e6aa06a6553a

```text
You are running queue task F-20261129-10 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

Keep a progress file at `reviews/fix/F-20261129-10.md`. If it already exists, resume from it.

## Task: Gate 3 (home): years on the ECOWAS and abundance figures, oil and gas start wording

Task text (workflow_ref): `reviews/gate3-questions.md` items 10 (home) and 12 (home caveat); `reviews/verify-report.md` F7; `reviews/claims-report.md` section 3 and row 31. Read those passages.

**Done when:** content/home.md says the ECOWAS 0.5% of partner GDP and 33% of exports are 2024 figures and the abundance ratios 4.5 and 0.84 are 2023, and "began producing oil and gas in 2024" becomes "first oil in June 2024, first gas at the very end of 2024 and LNG exports from 2025" (or equivalent with the same facts). Every home number still matches its cited chart after F-20261129-5, -7 and -8 (read their progress files `reviews/fix/F-20261129-5.md`, `-7.md`, `-8.md` for anything they flagged for home). check_content.py and check_cited_numbers.py on home show no new flags, validator passes.

Flags already raised for home by the earlier fixes:
- F-20261129-5 (s9): nothing on home needs to change.
- F-20261129-7 (s4): content/home.md line 74 gives the abundance ratios 4.5 and 0.84 without the year 2023. Optional: home could cite s4-top5-rca-hs4 for "phosphoric acid, RCA 242 at the heading level" next to the chapter rank it already gives. Take this only if it is a clean, verifiable addition.
- F-20261129-8 (s6): no home number moves. check_cited_numbers found all 374 home numbers.
Verify every date you write (June 2024 first oil, end of 2024 first gas, LNG exports from 2025) against the cited chart or data/clean file and an approved source. Do not take them from memory or from this prompt. If the data say something different, write what the data say and log it.

## Decisions that apply (DECISIONS.md)
- G3.10 Add the year wherever page text gives a number without one (home is yours).
- G3.12 (your part) Home oil and gas wording caveat.
- G3.1 and G3.2 The BCEAO March 2026 report is no longer cited for the first LNG shipment. E12 rests on ANSD and BCEAO's 2024 report. The World Bank June 2024 update is cited only for the expectation, if at all.
- G1.1 and D4 Case study framing, 19 months of production in the annual data and 28 in ANSD's monthly data.
- G3.4 Section 9 ratios may use IMF, World Bank or BCEAO GDP. The IMF's 2025 net FDI of 3.3% of GDP on home is labelled as the IMF's ratio.
- G1.2 Never call Senegal "upstream" from Eora alone.
- G1.10 and D9 No election details.
- D11 No internal ids (G1.x, T1.x) in page text.
- G3.13 (context) Keep the pending-clearance banner and lines. F-20261129-12 removes them later.

## Rubric rows (RUBRIC-CHECKLIST.md)
Home summarizes all sections. The rows its changed sentences touch:
- 4.4 Does RCA match the Heckscher-Ohlin prediction? (s4-abundance-ratios, s4-endowments-table, s4-chapter-detail)
- 7.2 PTAs: partner, year in force, scope. 7.3 Regional bloc and stage of integration.
- 9.1 One policy, shock or episode distinctive to Senegal (s9-timeline, s9-export-mix, s9-monthly-ramp)
- G2 Rankings with "of N". G5 Every number labelled with units and year.

## Wave 1 source reports
`reviews/wave1/` (case study options, oil and gas timeline, ANSD) only if you need background.

## Notes from the queue
Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.10, G3.12). Runs after the s4, s6 and s9 fixes so home picks up their changes. Edit only content/home.md and reviews/. Another agent is working at the same time on app/: do not touch app/, charts/, analysis/ or data/. Keep the pending-clearance banner and lines (G3.13 removes them later). Plain text: short sentences, no em dashes or semicolons, no internal ids. Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Put any multi-step logic in a script under reviews/fix/scratch/F-20261129-10/. Run check_content.py, check_cited_numbers.py and find_internal_ids.py on home (find them under scripts/ or analysis/) before and after, and `.venv/bin/python scripts/validate_charts.py`. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-10.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item met or not, checks run and their results (before and after), the exact sentences changed, and AI-check candidates.
```

### 2026-11-30 07:30 | Claude (directed by Cayden Khullar) -> subagent `app-builder` (opus) | F-20261129-11 app Gate 3 fixes | session aaed1c0c-e6c3-4e7d-8d11-e6aa06a6553a

```text
You are running queue task F-20261129-11 for the EC391 Senegal Country App (repo: /Users/caydenkhullar/Projects/ec391-senegal-app). Read CLAUDE.md and DECISIONS.md first.

Keep a progress file at `reviews/fix/F-20261129-11.md`. If it already exists, resume from it.

## Task: Gate 3 (app): heatmap true values, radar label, footnote first line, fold data notes, Methods host list, FDI legend

Task text (workflow_ref): `reviews/gate3-questions.md` items 15, 17 (fold), 12 (Methods host list), 18 (FDI legend if the chart files could not do it), 14 (Prompt Log shows AI-CHECKS.md); `reviews/grade-report.md` fixes 2, 3 and 5; `reviews/claims-report.md` row 140. Read those passages.

**Done when:**
(a) The RCA heatmap prints the true RCA in each cell (from the field F-20261129-7 added, see `reviews/fix/F-20261129-7.md`) and keeps the capped z for colour, on laptop and in the phone layout as now.
(b) The WGI radar's bottom axis label is not clipped at laptop width (1280 and 1440 px).
(c) The first sentence of each chart note shows under the takeaway without a click, and the full note stays in the fold.
(d) Each page's "A note on the data" block is folded (closed by default, clearly labelled, keyboard accessible).
(e) The Methods data-dictionary host list in app/src/pages/methods/manifest.ts mirrors SOURCES.md's approved hosts (not all of un.org, no upenn.edu).
(f) If `reviews/fix/F-20261129-8.md` says the FDI legend needs an app change, the FDI inflow charts show one legend entry per country.
(g) The Prompt Log page shows the AI-CHECKS.md entries (no "No entries yet").
npm run build passes, the render tests pass, no new console warnings, validator passes. A render check of the heatmap, the radar and one folded note is recorded in `reviews/fix/F-20261129-11.md`.

## Decisions that apply (DECISIONS.md)
- G3.15 Fix the three chart defects: the RCA heatmap prints the true value (the cap is for colour only), the radar's bottom label is not clipped at laptop width, and each footnote's first sentence shows without a click.
- G3.17 Fold each "A note on the data" block. (The s9 watch table move was done in F-20261129-5.)
- G3.12 (your part) The Methods host list mirrors SOURCES.md.
- G3.14 Cayden's "Our take" for 14 candidates is in AI-CHECKS.md, so the Prompt Log page must show those entries.
- G3.18 One legend entry per country on the FDI charts.
- G3.13 (context) Keep the pending-clearance banner and the Methods "waiting for the professor" block. F-20261129-13 removes them later.
- D11 No internal ids in page text.

## Rubric rows (RUBRIC-CHECKLIST.md)
- 4.1 RCA by sector, compared with 2-3 regional peers (s4-rca-heatmap)
- 2.4 / 2.7 WGI governance indicators with ranks (the WGI radar)
- G5 Label axes, units, footnotes, source on every figure/table (the footnote first line)
- G6 Analyze AI output critically, keep prompts in Markdown (the Prompt Log page showing AI-CHECKS.md)
- X5 Methods page with formulas and data dictionary

## Wave 1 source reports
Not needed for this task. SOURCES.md is the reference for the host list.

## Notes from the queue
Nov 30 06:33 from F-20261129-8: item (f) needs no app change, the FDI legend is fixed in the chart files (one series per country, preliminary_x [2025] drawn lighter and dotted). Check it renders that way in the render check. Also change "drawn apart" to "drawn lighter" in app/src/pages/MethodsPage.tsx line 187 (the 2025 FDI value).
Heatmap true values (from F-20261129-7): data.text (opening year 2023), data.text_frames (same keys as data.frames), data.z_cap = 5. Until this lands, the heatmap note says each cell prints the true RCA but the app still prints the capped z.
Added Nov 29 23:29 from Cayden's Gate 3 answers. Do not deploy: Cayden redeploys with `vercel deploy --prod --yes`. Edit only app/ and reviews/. Another agent is editing content/home.md at the same time: do not edit content/, charts/ or analysis/ (report anything needed there in the progress file). Run Python with `.venv/bin/python <script>` using the relative path from the repo root (absolute paths to the venv Python were refused by the permission guard). Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Put multi-step logic in a script under reviews/fix/scratch/F-20261129-11/. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-11.md. Never sign in anywhere.

When finished, set Status: done in the progress file with a final report, and reply with a short summary: each done_when item (a) to (g) met or not, checks run and their results, files changed, anything needed outside app/, and AI-check candidates.
```
