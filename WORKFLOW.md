# EC391 Senegal Country App: Full Workflow (v2, remapped Sun Nov 8 2026)

The master plan: every remaining task, its subtasks, who or what does it, what it depends on, what it reads, what it produces, and when it counts as done.
- `BUILD-MAP.md`: **what** we're building and why
- `DECISIONS.md`: every approved decision (Gate 1 is done)
- `approvals/APPROVALS.md`: what's waiting on Ramondo, the group and you
- `KICKOFF-PROMPTS.md`: the one-time setup prompt and the one command that runs the queue
- `queue/`: the work queue (`queue.json`), the loop (`run_queue.sh`), what each round does (`ORCHESTRATOR.md`), live status (`STATUS.md`, `NEEDS-YOU.md`)

**Operating model:** AI agents do the production work in **Claude Code on Cayden's Mac** from here on. Cayden directs and approves at gates. The group reviews in three rounds. Every prompt and every AI catch is logged.

**Target: submit Sat Dec 5** (moved earlier Nov 29), fallback Tue Dec 8. Official deadline Fri Dec 11, 11:59pm.

---

## 0. Status board

| Stage | Status |
|---|---|
| Plan, rules, rubric checklist, sources | Done |
| Wave 1: data, research, case study scoping, class links, site skeleton | **Done** (ran in the cloud Nov 7, copied to the Mac). Report: `reviews/wave1-report.md` |
| Gate 1 | **Done** (Nov 8, all recommendations approved). See `DECISIONS.md` |
| Approvals out: Ramondo email, group Packet 1 | **Ready to send** (`approvals/`) |
| Investment treaty page (A3) | **Done** Nov 8 (`data/clean/policy_bits.csv`: 29 BITs, 21 in force) |
| Mac setup (folder, git, Python, Node, agents, prompt log, loop check) | Next (S1 to S6) |
| Waves 2 to 7 | Run by the work queue: `caffeinate -i ./queue/run_queue.sh` (see `queue/`). Task detail below |

---

## 1. The agent roster

Models: **Fable 5.1** (`claude-fable-5-1`) for the deepest reasoning, **Opus 5.5** (`claude-opus-5-5`) for everything else, both at max effort.
- **A checker never uses the same model as the agent whose work it checks.**
- **At most 3 agents at once.** Wave 1 ran 10 and hit the 5-hour usage limit. Batches of 3 keep the work moving.
- **Every agent keeps a progress file** (`reviews/<wave>/<task>.md`) as it goes, so a task cut off by the limit can resume from its files instead of starting over.

| Agent | Model | Does |
|---|---|---|
| `section-analyst` | Fable 5.1 for sections 3, 4, 5 and gravity. Opus 5.5 for 1, 2, 6, 7 | Clean data to chart files, ranks, and plain-English takeaways |
| `case-study-lead` | Fable 5.1 | Case study analysis and page |
| `research-writer` | Opus 5.5 | Section text and home page from charts, takeaways and research briefs |
| `class-linker` | Opus 5.5 | Refreshes `config/class_links.json` after new lectures |
| `app-builder` | Opus 5.5 | Wires charts and text into the site, deploys |
| `number-verifier` | Opus 5.5 | Re-derives every number from raw files and checks headline numbers against the original sites |
| `claim-checker` | Fable 5.1 | Checks every written fact, date and ranking against approved sources |
| `ramondo-grader` | Fable 5.1 | Grades the site with her rubric and lists the highest-value fixes |
| `packet-builder` | Opus 5.5 | Builds group packets, turns replies into fix lists |
| `slide-builder` | Opus 5.5 | Slides from the final site, only if she holds presentations |
| `data-puller` | Opus 5.5 | Only for follow-up pulls (the IIA page, ANSD, a Comtrade key pull) |

---

## 2. Dependency map (from today)

```mermaid
flowchart TD
  S[Setup on Mac S1-S5] --> BA{{Wave 2 batch A}}
  AP[Approvals sent: Ramondo, Packet 1, IIA save]

  BA --> A5[T2.5 RCA + H-O, Fable]
  BA --> A4[T2.4 Gravity, Fable]
  BA --> A3[T2.3 Openness + trade, Fable]
  A5 & A4 & A3 --> BB{{Wave 2 batch B}}
  BB --> A6[T2.6 Value chains, Fable]
  BB --> A2[T2.2 Macro + governance, Opus]
  BB --> A1[T2.1 Profile, Opus]
  A6 & A2 & A1 --> BC{{Wave 2 batch C}}
  AP --> A8
  AP --> CS
  BC --> A7[T2.7 FDI, Opus]
  BC --> A8[T2.8 Trade policy, Opus]
  BC --> CS[T2.9 Case study, Fable]
  A7 & A8 & CS --> M2[T2.10 Merge]
  M2 --> G2[["GATE 2: you, Fri Nov 13"]]

  G2 --> W3[Wave 3: T3.1-T3.4 writing, then T3.5 home]
  W3 --> W4[Wave 4: T4.1-T4.3 site, T4.4 deploy]
  W4 --> W5[Wave 5: T5.1-T5.3 checks]
  W5 --> FX[T5.4 Fix loop]
  FX --> G3[["GATE 3: you, Wed Nov 18"]]
  G3 --> P2[["Packet 2: group, Nov 20-24"]]
  G3 --> OH[["Office hours with Ramondo"]]
  P2 & OH --> F6[T6.2 Apply fixes]
  CLR[T6.0 Class links refresh, late Nov] --> F6
  F6 --> RC[T6.3 Full recheck]
  RC --> SL[T6.4 Slides if needed]
  RC --> P3[["Packet 3: group sign-off, Dec 3-4"]]
  P3 --> SUB[T7 Submit Sat Dec 5]
```

**Critical path:** setup, then T2.5 RCA and T2.4 gravity (the 35% depth bucket), then Gate 2, writing, the site, checks, Packet 2 and office hours, fixes, submit.
**Ramondo's answers** change T2.4 (CEPII distances), T2.2 (poverty line) and T2.8 (official-text citations). All three build on fallbacks now and get a small re-run if her answer differs.

---

## 3. Every task

Format: **ID. Task** | Owner | Depends on | Reads | Writes | Done when

### Setup on the Mac (today, about 30 minutes, Cayden + Claude Code)

**S1. Move the folder** | Cayden, Terminal | none | `~/Desktop/ec391-senegal-app` | `~/Projects/ec391-senegal-app` | Claude Code opens there

**S2. Git and GitHub** | Claude Code | S1 | `.gitignore` | Private repo `ec391-senegal-app`, first commit | Push succeeds. Big zips (BACI 2.0 GB, WITS GVC 2.8 GB) are not on the Mac and not needed. Their URLs are in `data/MANIFEST.csv`

**S3. Python and Node** | Claude Code | S1 | `requirements.txt`, `app/package.json` | `.venv`, `app/node_modules` | `python3 scripts/validate_charts.py` runs and `cd app && npm run build` passes. Optional: `brew install poppler` (only for re-running the BCEAO PDF cleaners)

**S4. Agents and the prompt-log hook** | Claude Code, Cayden approves each file | S1 | Section 1 of this file, `CLAUDE.md` | `.claude/agents/*.md`, `.claude/hooks/log_prompt.py`, `.claude/settings.json` | `/agents` lists them and a test prompt shows up in `prompt-log/PROMPTS.md`. Checkers can only write to `reviews/` and `reviews/ai-checks/`

**S5. Read-in check** | Claude Code | S2-S4 | `DECISIONS.md`, `reviews/wave1-report.md`, `data/MANIFEST.csv` | `reviews/setup-check.md` | Every clean file listed in section 3 opens, and the validator and app build pass

**S6. Prepare the unattended run** | Claude Code | S2-S5 | `queue/run_queue.sh`, `queue/ORCHESTRATOR.md` | fixed script if needed | Script flags match this Claude Code version, it's executable, gh and Vercel are logged in, `queue_status.py` prints READY

**The work queue.** After S6, every task below is in `queue/queue.json` with its dependencies, date gates and owner. `queue/run_queue.sh` runs one orchestrator round at a time (`queue/ORCHESTRATOR.md`): it reads `inbox/`, picks up to 3 ready tasks, runs them, validates, commits, and repeats until only Cayden's steps or future dates remain. Gates 2 and 3 are review sheets that don't block the queue. Cayden's notes come back through `inbox/` and become fix tasks.

### Wave 2: analysis (Sun Nov 8 to Wed Nov 11, three batches of 3)

Rules for every analyst:
- Read `CLAUDE.md`, `DECISIONS.md`, `charts/SCHEMA.md`, your rows in `RUBRIC-CHECKLIST.md`, and the Wave 1 report for your data.
- Use only `data/clean/` files. Never type a number.
- Write code in `analysis/<section>/`, chart files in `charts/`, and answers in `analysis/<section>/takeaways.md`.
- Ranks are global AND Sub-Saharan Africa (from `regions.csv`, read with `keep_default_na=False`), always "of N", 1 = best.
- Every country series carries `iso3`.
- Anything resting on a pending clearance gets `"pending_clearance": ["G1.x"]` in the chart file.
- Candidate AI-CHECKS go to `reviews/ai-checks/<task>.md`.
- The validator must pass.

**Batch A (start today): the 35% depth bucket**

**T2.5 Comparative advantage and Heckscher-Ohlin** | `section-analyst` (Fable) | S5 | `trade_world_hs2.parquet`, `trade_world_hs4.parquet`, `trade_world_hs2_world_totals.csv`, `config/product_groups.csv`, `macro_pwt.csv`, `macro_resources.csv`, `macro_social.csv` | `charts/s4-*`, `analysis/s4/`
- Balassa RCA = (Senegal's exports of k / Senegal's total exports) / (world exports of k / world total exports). Show the formula on the chart.
- RCA by HS2 and by broad group for SEN, CIV, GHA, MLI.
- Heatmap with year frames (2003, 2008, 2013, 2018, 2023, 2024), color centered at 1 (`zmid`).
- Top 5 RCA industries (her Problem Set 1 Q1 method).
- Compute with and without fuels (HS 27), and explain the denominator effect of 2024 oil.
- Endowments: capital per worker (PWT 11.0), resource rents % GDP (to 2021), human capital, using her abundance measures (factor per worker, or world share of factor vs world share of GDP).
- H-O verdict in plain English.
- Done when rows 4.1 to 4.4 are answered (4.5 optional, marked "no data").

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

**T2.3 Openness and trade patterns** | `section-analyst` (Fable) | S5 | `macro_trade.csv`, `trade_sen_hs6.parquet`, `trade_sen_partner_year.csv`, `trade_peers_totals.csv`, `config/product_groups.csv`, `trade_sen_baci_vs_wdi.csv`, `trade_sen_comtrade_preview.csv`, `trade_sen_fuels_hs27.csv` | `charts/s3-*`, `analysis/s3/`
- Openness (X+M)/GDP vs peers and Sub-Saharan Africa from WDI (G1.5).
- Goods and services balances charted separately (WDI BoP, Senegal to 2023, noted).
- Export and import structure by broad group (BACI).
- Top partners and partner concentration (HHI) vs peers.
- 2003-2024 composition shift toward or away from commodities, manufacturing and services.
- 2025 fuels point from Comtrade, marked as Senegal's own report.
- BACI vs WDI import gap explained as a data-quality note.
- Done when rows 3.1 to 3.6 are answered.

**Batch B (when A finishes, Mon Nov 9)**

**T2.6 Global value chains** | `section-analyst` (Fable) | S5 | `gvc_country_year.csv`, `gvc_sector.csv`, `gvc_wb_country_year.csv`, `gvc_wb_sector.csv`, `gvc_export_crosscheck.csv`, `reviews/wave1/T1.3.md` | `charts/s5-*`, `analysis/s5/`
- TiVA 2025 as main for SEN and CIV (G1.2): backward vs forward participation 1995-2022.
- Participation vs the 8 TiVA Sub-Saharan economies ("of 8").
- Top sectors by export share and foreign content.
- World Bank sector "forwardness" (mining upstream, refining and food downstream).
- Eora for GHA and MLI with a warning.
- The "sources disagree" box.
- State that no GVC data reaches the oil years.
- Done when rows 5.1 to 5.4 are answered.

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

**T2.1 Country profile** | `section-analyst` (Opus) | S5 | `t16_sen_longrun_wdi.csv`, `t16_timeline_events.csv`, `macro_hdi.csv`, `macro_social.csv`, `regions.csv`, `research/profile-brief.md` | `charts/s1-*`, `analysis/s1/`
- Annotated 1960-2025 real income per person chart with the 12 timeline events (the "only 37% above 1960" story).
- HDI, life expectancy, literacy and enrollment vs the Sub-Saharan average.
- A facts table (area, population, languages, political system, capital) from the brief's approved citations only (G1.10).
- Done when rows 1.1 to 1.3 are answered.

**Batch C (when B finishes, by Wed Nov 11)**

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

**D-ANSD. ANSD monthly trade bulletins** | `data-puller` (Opus) | S5 | ansd.sn (approved, loads from the Mac) | `data/raw/ansd/`, `data/clean/ansd_bmsce_monthly.csv` | Monthly BMSCE bulletins Jan 2023 to the latest (Sep 2026) with total and hydrocarbon exports. If unreachable, needs_human

**T2.9 Case study** | `case-study-lead` (Fable) | S5, D-ANSD, Packet 1 (proceeds on Option A unless the group objects by Wed Nov 11) | `research/case-study-options.md` (chart plan in section 3.6), `t18_*` files, `trade_sen_fuels_hs27.csv`, `trade_sen_comtrade_preview.csv`, `policy_national_bceao.csv`, `policy_case_facts.csv`, `macro_prices.csv`, `data/raw/imf/datamapper/` | `charts/s9-*`, `analysis/s9/`
- Oil arrival (exports by product 2019-2025, destinations, and a month-by-month ramp-up from ANSD if D-ANSD got it).
- Real exchange rate vs inflation gap with the euro area (the peg twist).
- Non-oil vs headline growth.
- Debt and fiscal context.
- Current account swing.
- What to watch.
- Frame: "early evidence and the risks to watch" (G1.1).
- Done when rows 9.1 and 9.2 are answered with stated limits.

**T2.10 Merge** | main session | T2.1-T2.9 | all Wave 2 outputs | `reviews/wave2-report.md`, `RUBRIC-CHECKLIST.md` statuses | Validator passes, every row is `draft` or explains why not, candidate AI-CHECKS are listed

**GATE 2 (Fri Nov 13, about 1 hour, also your final exam review)** | Cayden | T2.10
- Read every takeaway. Do you understand it, believe it, and does it answer her question?
- Your flags become `AI-CHECKS.md` entries in your words, including "Our take" on the Wave 1 candidates.
- Paste in any Ramondo answers so the affected tasks re-run.

### Wave 3: writing (Sat Nov 14 to Sun Nov 15, batches of 3)

| ID | Task | Owner | Depends on | Writes |
|---|---|---|---|---|
| T3.1 | Profile and governance pages | `research-writer` (Opus) | Gate 2 | `content/s1.md`, `content/s2.md` |
| T3.2 | Trade policy page | `research-writer` (Opus) | Gate 2 | `content/s7.md` |
| T3.3 | Case study page | `case-study-lead` (Fable) | Gate 2 | `content/s9.md` |
| T3.4 | Text for sections 3 to 6 and gravity | `section-analyst` (same model as the section) | Gate 2 | `content/s3.md` to `content/s6.md`, `content/gravity.md` |
| T3.5 | Home page: Senegal at a glance + 5 headline findings | `research-writer` (Opus) | T3.1-T3.4 | `content/home.md` |

Writers place charts with `[[chart:<id>]]`, cite every claim (source or chart id), and use plain English with no em dashes or semicolons.

### Wave 4: the site (Sun Nov 15 to Mon Nov 16)

| ID | Task | Owner | Depends on | Writes |
|---|---|---|---|---|
| T4.1 | Wire real charts, text and "From class" boxes into every page | `app-builder` (Opus) | Wave 3 | `app/` |
| T4.2 | Peer switcher and year slider on the right charts | `app-builder` | T4.1 | `app/` |
| T4.3 | Methods page (formulas, data dictionary from the manifest, repo link, how AI was used) and Prompt Log page | `app-builder` | T4.1 | `app/` |
| T4.4 | Deploy to Vercel (Hobby plan, Root Directory `app`), live URL in `README.md` | `app-builder` + Cayden's Vercel login | T4.2, T4.3 | live link |

### Wave 5: independent checks (Mon Nov 16 to Tue Nov 17, runs unattended during exams)

Fresh session (`/clear`).

| ID | Task | Owner | Writes |
|---|---|---|---|
| T5.1 | Re-derive every number and check headline numbers against the original sites | `number-verifier` (Opus) | `reviews/verify-report.md` |
| T5.2 | Check every claim, date and ranking | `claim-checker` (Fable) | `reviews/claims-report.md` |
| T5.3 | Grade as Ramondo | `ramondo-grader` (Fable) | `reviews/grade-report.md` |
| T5.4 | Fix loop: route each fix, re-run T5.1-T5.3 | main session | clean reports |

Done when there are zero number mismatches, zero failed claims, and the grader gives 90+ on the 80% it can see.

**GATE 3 (Wed Nov 18, 30 minutes)** | Cayden | Click every page on laptop and phone, approve the fix list.

### Phase 6: group, Ramondo, final

| ID | Task | When | Owner |
|---|---|---|---|
| P2 | Packet 2 to the group: live link, each reviewer's pages, 3-5 questions each | Send Fri Nov 20, reply by Tue Nov 24 | `packet-builder`, Cayden sends |
| T6.1 | Office hours prep sheet | Before the meeting | main session |
| OH | Office hours with Ramondo | Week of Nov 23, or Tue Dec 1 latest | Cayden |
| T6.0 | Class links refresh after the institutions and trade policy lectures | Late Nov | `class-linker` (Opus) |
| T6.2 | Apply group, Ramondo and class-link changes | After P2 and OH | routed agents |
| T6.3 | Full recheck (T5.1-T5.3 again) | After T6.2 | checkers |
| T6.4 | Slides, only if she confirms presentations | After T6.3 | `slide-builder` |
| P3 | Packet 3 to the group: final link + what changed | Send Thu Dec 3, sign-off by Fri Dec 4, 11:59pm | `packet-builder`, Cayden sends |
| T6.5 | Freeze: final checks, tag v1.0 | Sat Dec 5 | main session |

### T7. Submit (Sat Dec 5, fallback Tue Dec 8)

`submission/` with a README holding the live link, plus `prompt-log/PROMPTS.md`, `prompt-log/OTHER-TOOLS.md` and `AI-CHECKS.md`. Cayden uploads to Blackboard and confirms it shows as submitted.

---

## 4. Calendar

| Day | Agents | You | Also that day |
|---|---|---|---|
| **Sun Nov 8** | Setup S2-S6, then the queue starts Wave 2 batch A | Send A1 email + A2 Packet 1, run setup and approve its files, start the queue | |
| Mon Nov 9 to Wed Nov 11 | Wave 2 batches B and C, D-ANSD | Nothing required. Drop replies in `inbox/` as they come | Packet 1 replies due Wed |
| Thu Nov 12 | (idle or merge) | | **EC202 Midterm 2** |
| **Fri Nov 13** | T2.10 merge | **GATE 2** (1 hr) | |
| Sat Nov 14 to Sun Nov 15 | Wave 3 writing, Wave 4 site | Vercel login when asked | |
| Mon Nov 16 to Tue Nov 17 | Wave 5 checks and fix loop | Nothing | **EC403 Exam 2 + IR393 presentation Tue Nov 17** |
| **Wed Nov 18** | | **GATE 3** (30 min) | |
| Fri Nov 20 | Packet 2 built | Send Packet 2 | |
| Week of Nov 23 | Office hours prep | Office hours (if booked) | Thanksgiving Thu Nov 26 |
| Late Nov | Class links refresh, fixes | Approve fixes | |
| Mon Nov 30 | Gate 3 fix tasks | Send Packet 2 (reply by Wed Dec 2, 11:59pm) | |
| Tue Dec 1 | Gate 3 fix tasks | Office hours with Ramondo | |
| Thu Dec 3 | T6.3 full recheck, then Packet 3 built | Send Packet 3 (reply by Fri Dec 4, 11:59pm) | **EC391 Quiz 3** |
| **Sat Dec 5** | Freeze (T6.5), submission bundle (T7) | **Submit (target)** | |
| Tue Dec 8 | | Fallback submit | IR393 final week |
| Tue Dec 8 to Fri Dec 11 | | Buffer | Deadline Fri 11:59pm |

Schedule moved earlier by Cayden on Nov 29 (`inbox/processed/schedule-earlier.md`).

---

## 5. Everything only Cayden can do

1. **Today:** send the Ramondo email and Packet 1 (`approvals/APPROVALS.md`), move the folder (S1), run the setup prompt and approve its files (S2 to S6), then start the queue with `caffeinate -i ./queue/run_queue.sh`.
2. **Drop replies and notes in `inbox/`** as they arrive (Ramondo, group, your gate notes). Restart the queue if it stopped.
3. **Gates:** Gate 2 Fri Nov 13 (1 hr), Gate 3 Wed Nov 18 (30 min).
4. **Vercel login** at T4.4.
5. **Send Packets 2 and 3**, book and attend office hours.
6. **Upload the submission** Sat Dec 5 (fallback Tue Dec 8).

---

## 6. Record: Wave 1 (Sat Nov 7, cloud session)

- T1.1 macro and governance
- T1.2 BACI trade
- T1.3 GVC
- T1.4 FDI
- T1.5 policy
- T1.6 profile research
- T1.7 policy research
- T1.8 case study scoping
- T1.9 class links
- T1.10 site skeleton

All done. Reports are in `reviews/wave1/`, 24 candidate AI-CHECKS are in `reviews/ai-checks/`, and the manifest has 581 files. Prompts are logged by hand in `prompt-log/PROMPTS.md`. The safety system blocked two automated access attempts, and nothing from them was used.
