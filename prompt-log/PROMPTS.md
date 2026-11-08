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
