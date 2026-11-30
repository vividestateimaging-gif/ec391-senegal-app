# EC391 Senegal Country App: Build Map

Group 1, Senegal. Due Fri Dec 11, 11:59pm. **Our target: submit Sat Dec 5** (fallback Tue Dec 8).

> **Updated Sun Nov 8 after Wave 1 and Gate 1.** Phase 1 (data) is done and Gate 1 decisions are in `DECISIONS.md`. Dates and task-level detail now live in `WORKFLOW.md` (v2). Where this file and `WORKFLOW.md` or `DECISIONS.md` differ, those two win.
Goal: 90%+ on her rubric (data quality 25%, depth of trade and FDI 35%, case study and country basics 20%, group management 20%).

This file explains what we're building and why. `WORKFLOW.md` has every task, who does it, and what it depends on. `CLAUDE.md` holds the rules. `RUBRIC-CHECKLIST.md` lists every question in her guidelines, and nothing ships until each one has an answer.

---

## How the whole thing works, in one picture

```
 Phase 0  Setup ............ you + 1 Claude Code chat
             |
 Phase 1  Data pull ........ 5 agents in parallel  -> data/raw + data/MANIFEST.csv
             |   GATE: you skim the manifest
 Phase 2  Analysis ......... 10 agents in parallel -> charts/*.json + analysis/*/takeaways.md
             |   GATE: you read every takeaway (this is also your final exam studying)
 Phase 3  Writing + app .... 5 writers, 1 builder  -> content/ + app/ deployed to Vercel
             |   GATE: you click through the live site
 Phase 4  Independent check  3 fresh agents        -> reviews/ + AI-CHECKS.md
             |   GATE: fix list
 Phase 5  Group + professor  group approval packets, office hours with Ramondo (week of Nov 23 or Dec 1)
             |
 Phase 6  Polish + submit .. Sat Dec 5
```

Three ideas make this work:

1. **Agents never talk to each other directly. They talk through files.** The data agents write CSVs. The analysis agents read only those CSVs and write chart files. The app reads only chart files. So any agent can be re-run without breaking the others, and every number on the site traces back to a raw file.
2. **Every chart is a JSON file with required fields** (title, axis labels, units, source, source URL, download date, takeaway, class link). The app draws charts only from these files, and `scripts/validate_charts.py` refuses to build if a field is missing. Her "label axes, units, sources" rule is enforced by the code, so nobody can forget it.
3. **The checkers never see how the work was built.** Phase 4 agents start fresh, so they check the site the way she will, not the way we meant it.

---

## Phase 0: Setup (Sun Nov 8, about 30 minutes)

Done by you in Claude Code on your Mac (setup prompt in `KICKOFF-PROMPTS.md`).

- Move this folder to `~/Projects/ec391-senegal-app` (outside iCloud, so git works).
- `git init`, private GitHub repo, Vercel linked to it.
- Claude Code creates the 11 agents and the prompt-log hook (you approve each file), then a test prompt confirms logging works.
- Get the two free API keys (UN Comtrade, WTO) and a Vercel account. You do the sign-ups. Agents never enter credentials.

**Output:** a working repo where every prompt you type is logged automatically.

---

## Phase 1: Data pull (DONE Sat Nov 7, see `reviews/wave1-report.md`)

Five `data-puller` agents run at the same time. Each one owns a group of sources, downloads raw files to `data/raw/<source>/`, cleans them to `data/clean/`, and adds a row per file to `data/MANIFEST.csv` (file, source, URL, date downloaded, rows, notes).

| Agent | Sources | Feeds sections |
|---|---|---|
| D1 Macro and governance | World Bank WDI API, WGI (WDI source 3), Penn World Tables, UNDP HDI, Transparency International CPI, LPI, B-READY / Doing Business 2020 | 1, 2, 4 (K/L ratio, resource rents) |
| D2 Trade flows | CEPII BACI (bulk, HS6), UN Comtrade (recent years), OEC (cross-check only) | 3, 4, gravity |
| D3 Global value chains | OECD TiVA (check Senegal is covered), UNCTAD-Eora GVC CSV (free, through 2018), World Bank GVC indicators | 5 |
| D4 FDI | UNCTADstat (flows, stocks), IMF CDIS (FDI by source country), IMF BOP, UNCTAD World Investment Report | 6 |
| D5 Policy | WTO tariff profiles and API, DESTA (trade agreements), UNCTAD TRAINS (non-tariff measures), UNCTAD IIA Navigator (investment treaties), BCEAO and ANSD (national sources, which her table allows) | 7, case study |

**Peers file:** `config/peers.json` defines the comparison countries. Default peers: Côte d'Ivoire, Ghana, Mali + Sub-Saharan Africa average. Full switcher set: all WAEMU members and all ECOWAS members, with membership dates (Mali, Burkina Faso and Niger left ECOWAS on 29 Jan 2025 per the BCEAO and stayed in WAEMU. Verified in `config/peers.json`).

**No sign-ups for data files:** BACI (V202601, through 2024) is a direct download and the UNCTAD-Eora GVC indicators are a free CSV. Only the UN Comtrade and WTO APIs need free keys, which go in `.env`.

**GATE 1:** skim `data/MANIFEST.csv`. Any source not in `SOURCES.md` as approved gets flagged for her clearance.

---

## Phase 2: Analysis (Sun Nov 8 to Wed Nov 11, three batches of 3, then Gate 2 Fri Nov 13)

Eight `section-analyst` agents in parallel (one per section plus gravity), the `case-study-lead`, and the class-links agent. Each one reads only `data/clean/`, writes Python in `analysis/<section>/`, outputs chart JSON files to `charts/`, and writes `analysis/<section>/takeaways.md` answering every question for its section in `RUBRIC-CHECKLIST.md` in one or two plain sentences.

| Agent | Section | The "above and beyond" piece built in |
|---|---|---|
| A1 | 1. Country profile | Development timeline with structural breaks (independence 1960, 1994 CFA devaluation, 2024 oil) as an annotated chart, not a paragraph |
| A2 | 2. Macro and governance | WGI radar vs peers. Every index gets a global AND regional rank, auto-computed, not typed. Poverty at both $3.00 and $2.15. B-READY 2025 as main business climate measure |
| A3 | 3. Openness and trade | **Our own gravity regression** (see below) |
| A4 | 4. Comparative advantage | RCA computed from raw BACI with the formula shown. Heatmap of RCA by product group, 2003 to 2024, Senegal vs 3 peers, with and without fuels (2024 oil changes the denominator). Heckscher-Ohlin check |
| A5 | 5. Value chains | OECD TiVA 2025 as main source (SEN, CIV), Eora flagged for GHA and MLI. Backward vs forward participation, plus a "the sources disagree" box on upstream vs downstream |
| A6 | 6. FDI | The debt-financed oil and gas build-up, France's falling share, source countries and 2024 sector flows. 2025 shown as preliminary. Every % uses World Bank GDP |
| A7 | 7. Trade policy | Tariffs, agreements with scope, investment treaties, SEZs as clean tables |
| case-study-lead | 9. Case study | **Dutch disease case study with the CFA twist** (see below) |
| C1 | All | **"From class" callouts** (see below) |

### Extra 1: our own gravity regression (A3)

Her question is "is the pattern of trade following gravity?" Most groups will eyeball a chart. We'll test it.

- **Data:** Senegal's exports to every partner (BACI), partner GDP (WDI), distance between Dakar and each partner's capital, shared French language, past colonial tie to France, WAEMU and ECOWAS membership.
- **Distance:** CEPII Gravity is pending Ramondo (not yet asked. Cayden asks by email Nov 30 and at office hours Dec 1). Until then, distances are computed from World Bank capital coordinates, dropping 17 partners without coordinates (under 1% of trade).
- **Method:** her own template from Problem Set 1 Q2. Log exports on log partner GDP and log distance, plus border, language, colony, same-RTA and common-currency dummies. Plain OLS first, PPML as a robustness check (it keeps partners we export zero to). Pool 2003 to 2024 with year effects. No importer fixed effects, because with Senegal as the only exporter they would absorb distance. Compare our distance effect with her benchmarks (-1.12 in 2000, -1.46 in 2024) and Feyrer's Suez estimate (-0.46), and show her predicted-vs-observed plot.
- **Output:** a coefficient table with a plain-English line under each number ("a partner twice as far away buys about X% less from Senegal"), and a scatter of exports vs distance with bubbles sized by GDP.
- **Why it scores:** it's in the 35% depth bucket, it ties straight to her Suez Canal lecture, and very few groups will do it.

### Extra 2: Dutch disease case study with the CFA twist (case-study-lead)

- **The story:** Senegal began producing offshore oil and gas recently (Sangomar oil field and the GTA gas project with Mauritania. The case-study-lead verifies the exact start dates before anything is written).
- **The twist:** Dutch disease usually works through the currency getting stronger, which makes other exports less competitive. Senegal's CFA franc is pegged to the euro, so that channel is blocked. If Dutch disease shows up, it has to come through domestic prices rising (the real exchange rate) and workers and money moving into oil and non-traded sectors.
- **Evidence:** share of fuels in exports before and after oil, non-oil export growth, Senegal's inflation vs the euro area, the real effective exchange rate (IMF), government revenue from oil.
- **What Wave 1 found:** first oil 11 Jun 2024 and the first GTA gas well 31 Dec 2024 (BCEAO). Crude exports went from $17.5M (2023) to $918.6M (2024) in BACI, and Senegal reported $2.6B for 2025 to Comtrade. The real exchange rate rose about 8% from 2022 to 2025, but Senegal's inflation stayed below the euro area's, so the rise came through the euro and neighbors' collapsing currencies, not the Dutch disease price channel. Non-oil growth was only 2 to 3%, which the IMF blames on arrears and fiscal tightening. The windfall is small next to a debt ratio above 110% of GDP.
- **Approved framing (Gate 1):** "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch." The site says plainly that it is too early to call this Dutch disease.
- **Backup topic:** the EU fisheries agreement and fishmeal exports (scored 2.9 vs 4.4). Used only if Ramondo rejects Option A. The group can object in Packet 1 by Wed Nov 11.

### Extra 3: "From class" callouts (C1)

- C1 reads your EC391 lecture notes and study guides in the School folder (path in `CLAUDE.md`), read-only.
- It writes `config/class_links.json`: for each section, which lecture or reading it applies, with the date. Examples: comparative advantage links to Heckscher-Ohlin, gravity links to the Suez Canal reading, value chains link to the Tohoku earthquake reading, FDI links to Costa Rica and Intel.
- The app shows these as a small "From class" box in each section. The project is graded on "applying the data sources and measures covered in class," and this makes that visible on every page.

**GATE 2:** you read every `takeaways.md`. Anything you disagree with or catch as wrong goes in `AI-CHECKS.md` in your own words. This gate is the critical-analysis requirement and also your final exam prep.

---

## Phase 3: Writing and app build (Sat Nov 14 to Mon Nov 16, then iterating)

Writers turn takeaways and research briefs into page text (`content/`), then one `app-builder` agent builds the site. Task-level detail is in `WORKFLOW.md` Waves 3 and 4.

- **Stack:** Vite + React + Plotly, a static site. Data is pre-computed JSON, so the site is fast, free, and never "asleep" when she clicks the link. Deployed on Vercel from GitHub. Works on phones.
- **Pages:** Home (Senegal at a glance + 5 headline takeaways), one page per section, case study, Methods, Prompt Log.

### Extra 4: compare switcher + year slider
- A dropdown on every comparison chart: Senegal vs any WAEMU or ECOWAS country (default: Côte d'Ivoire, Ghana, Mali). Read from `config/peers.json`.
- A year slider on the RCA heatmap and trade composition charts, so she can watch the export basket shift over 20 years.

### Extra 5: Methods page
- Every formula in plain words and math: RCA, openness ratio, partner concentration (HHI), backward and forward GVC participation, the gravity equation.
- The data dictionary generated from `data/MANIFEST.csv`: every source, link and download date.
- A link to the GitHub repo so she can see the code.
- A short "How we used AI" note linking to the prompt log and AI checks.

### Prompt Log page
- Renders `prompt-log/PROMPTS.md` and `AI-CHECKS.md` on the site, in addition to submitting the Markdown files with the link.

**GATE 3:** you click through the live site on laptop and phone.

---

## Phase 4: Independent check (Mon Nov 16 to Tue Nov 17, again after every round of fixes)

Three agents that start fresh with no memory of the build, each on a different model from the agents whose work it checks.

- **V1 `number-verifier`:** takes every number shown on the site, re-derives it from `data/raw`, and spot-checks it against the original public website (WDI, OEC, UNCTAD). Every mismatch goes to `reviews/verify-report.md` and an entry in `AI-CHECKS.md`.
- **`claim-checker`:** checks every written fact (dates, agreements, history, rankings) against approved sources. Output: `reviews/claims-report.md`.
- **V2 `ramondo-grader`:** grades the site as Ramondo using her exact rubric weights and `RUBRIC-CHECKLIST.md`. Scores each criterion, lists every unanswered question, every chart missing a label or source, and the 5 changes that would raise the score most. Output: `reviews/grade-report.md`.

**GATE 4:** fix list. Re-run all three after fixes until the grader scores 90+, with zero number mismatches and zero failed claims.

---

## Phase 5: Team review and office hours

### Extra 6: show Ramondo a draft (week of Nov 23, or Tue Dec 1 latest)
- Book her office hours through the Blackboard sign-up link the week before.
- Bring the live link and 3 specific questions (the email draft in `TEAM.md` has them: sources to clear, the gravity regression, depth of the case study).
- Her feedback goes in `reviews/ramondo-feedback.md`, and fixes go back through Phase 4.

The group reviews their assigned pages on the live site the same week (Packet 2, see `WORKFLOW.md` and `TEAM.md`).

---

## Phase 6: Polish and submit

### Extra 7: submit Sat Dec 5, six days early (fallback Tue Dec 8)
- Final V1 + V2 pass.
- Export `prompt-log/PROMPTS.md` and `AI-CHECKS.md` as the Markdown files she asked for.
- Submit the link + Markdown files. Confirm the submission shows on Blackboard.
- Optional: a short slide version from the site, in case she runs presentations.

---

## Calendar

The day-by-day calendar, with your other exams marked, is in `WORKFLOW.md` section 5.
