# Contributions log

Who did what, with dates. This is our evidence for the group self-assessment (20% of the grade) and protects everyone against the free-riding rule.
Add a line whenever you finish something. Keep it factual.

## Division of work summary (Group 1 — 5 members)

| Phase | Cayden | Jae | Ayush | Xuanyi Jiang | Oumou |
|---|---|---|---|---|---|
| **1. Planning** | Designed the app structure, data workflow, and deployment approach. | Planned the country profile, macro, and institutions analysis. | Planned the trade patterns and comparative advantage analysis. | Planned the GVC and FDI analysis. | Planned the trade policy and Senegal case study analysis. |
| **2. Source collection** | Set up shared data formats and chart requirements. | Gathered approved sources for Sections 1–2 and regional/global comparisons. | Gathered trade-flow, RCA, and factor-endowment sources for Sections 3–4. | Gathered value-added trade, GVC, and FDI sources for Sections 5–6. | Gathered WTO/UNCTAD policy sources and case study evidence for Sections 7 and 9. |
| **3. Data work** | Built the Python pipeline that turns supplied data into original charts and tables. | Prepared the HDI, GDP, poverty, governance, CPI, and LPI series and rankings. | Calculated openness, trade balances, partner/product patterns, and peer RCAs. | Prepared backward/forward GVC measures, value-added trade figures, and FDI trends and breakdowns. | Prepared tariff, agreement, NTM, BIT, and SEZ data and case study evidence. |
| **4. Analysis and writing** | Built the React interface and placed the team’s analysis and figures into the app. | Wrote the country context and explained what development and institutional measures imply for trade and investment. | Wrote the gravity, trade evolution, RCA, and H-O interpretations. | Wrote the GVC positioning and inward/outward FDI interpretations. | Wrote the trade policy analysis and connected the Senegal case study to course concepts. |
| **5. Review and release** | Integrated revisions, fixed app and chart issues, compiled the Markdown prompt log, tested, and deployed the final site. | Checked Sections 1–2 against sources, calculations, charts, and citations. | Checked Sections 3–4 against sources, calculations, charts, and citations. | Checked Sections 5–6 against sources, calculations, charts, and citations. | Checked Sections 7 and 9 against sources, calculations, charts, and citations; reviewed rubric coverage. |

## Dated build and verification log

| Date | Who | What | Where (file, chart, page) |
|---|---|---|---|
| 2026-11-07 | Cayden | Wrote build map, rubric checklist, team roles, set up the repo and prompt logging | BUILD-MAP.md, TEAM.md |
| 2026-11-07 | Cayden (directed), Claude agents | Wave 1: all data pulls, research briefs, case study scoping, class links, website skeleton. Gate 1 report written | reviews/wave1-report.md |
| 2026-11-08 | Cayden (directed and approved), Claude Code | Mac setup S2 to S6: private GitHub repo, Python venv and app build, 11 agent definitions, automatic prompt-log hook, write guard for the checker agents, read-in check of all 51 data files, unattended queue script checked against Claude Code 2.1.303 | .claude/, reviews/setup-check.md, queue/run_queue.sh |
| 2026-11-08 | Cayden | Approved Gate 1 (11 decisions, G1.1 to G1.11), including oil and gas under the CFA peg as the case study | DECISIONS.md Gate 1, reviews/wave1-report.md |
| 2026-11-08 | Cayden | Passed the UNCTAD IIA Navigator browser check in his own Chrome so the investment treaty data could be saved | DECISIONS.md "Also settled in Wave 1", data/clean/policy_bits.csv |
| 2026-11-08 to 2026-11-09 | Cayden (directed), Claude agents | Wave 2: analysis, charts and takeaways for sections 1 to 7, gravity and the case study, plus the ANSD monthly trade pull. Gate 2 review written. Wave 3 page text for the profile, governance, trade policy and case study pages | analysis/, charts/, content/, reviews/gate2-review.md |
| 2026-11-18 | Cayden | Approved Gate 2 (18 decisions, D1 to D18) and restarted the queue | DECISIONS.md Gate 2, inbox/processed/gate2-notes.md |
| 2026-11-18 to 2026-11-21 | Cayden (directed), Claude agents | Wave 3 and 4: page text for sections 3 to 6, gravity and home. Website built with charts, peer switcher, year slider, Methods and Prompt Log pages, then deployed. Gate 2 fixes applied | content/, app/, ec391-senegal-app.vercel.app |
| 2026-11-24 | Cayden | Found why Vercel deploys failed (commit author email) and fixed it | inbox/processed/vercel-fix.md |
| 2026-11-24 | Cayden (directed), Claude agents | Wave 6 class links: each section mapped to EC391 lectures and readings for the "From class" boxes | config/class_links.json, reviews/wave6/T6.0.md |
| 2026-11-25 to 2026-11-29 | Cayden (directed), Claude agents | Wave 5: independent number, claim and grade checks over four rounds, with three fix rounds in between | reviews/verify-report.md, reviews/claims-report.md, reviews/grade-report.md, reviews/fix/ |
| 2026-11-28 | Cayden | Set the design track: readability, navigation, phone layout and a home page that tells the story | inbox/processed/design-track.md |
| 2026-11-29 | Cayden | Deployed the design preview himself after fixing the Mac's hostname, then approved the design merge | inbox/processed/design-preview.md, inbox/processed/approve-design.md |
| 2026-11-29 | Cayden | Approved Gate 3 (19 decisions, G3.1 to G3.19), approved "Our take" on 14 AI-check candidates (drafted with Claude chat), moved the schedule earlier and approved Packet 2 | DECISIONS.md Gate 3, inbox/processed/gate3-notes.md, AI-CHECKS.md, inbox/processed/done.md |
| 2026-11-29 | Cayden (directed), Claude agents | Design changes merged. Gate 3 sheet, office hours prep and Packet 2 built | app/, reviews/gate3-review.md, reviews/office-hours.md, approvals/Packet-2-Senegal-App-Review.pdf |
| 2026-11-29 | Cayden | Corrected the record on Ramondo: the Nov 8 email was never sent | inbox/processed/ramondo-status.md, approvals/APPROVALS.md A1 |
| 2026-11-30 | Cayden (directed), Claude agents | Gate 3 fixes for every section, home and the app, and the chart checker narrowed to our approved sources | reviews/fix/F-20261129-5.md to F-20261130-2.md |
| 2026-12-01 | Cayden | Settled the last 12 open decisions (Ghana as a Dutch disease comparison, rules of origin in 7.2, BCEAO as a second source, plain words, short names and others) | inbox/decisions-2026-12-01.md |
| 2026-12-07 | Cayden | Sent Packet 2 to the group and confirmed the group approved it | inbox/done.md |
| 2026-12-07 | Cayden (directed and approved), Claude Code | Finish run: live site redeployed with the Gate 3 fixes, repo made public after a secrets scan, gravity lecture numbers and class dates checked against the slides, 25 AI-check takes approved | reviews/finish-run-2026-12-01.md, inbox/ai-checks-our-take-2.md |
| 2026-12-11 | Cayden, Jae, Ayush, Xuanyi Jiang, Oumou | Finalized 5-person division of work across all sections (Jae: Sections 1–2; Ayush: Sections 3–4; Xuanyi Jiang: Sections 5–6; Oumou: Sections 7, 9, and rubric coverage; Cayden: app, pipeline, prompt log, and release) and aligned repo docs and live Methods/Prompt Log pages | TEAM.md, CONTRIBUTIONS.md, README.md, app/src/pages/MethodsPage.tsx, app/src/pages/PromptLogPage.tsx |
