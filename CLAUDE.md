# EC391 Senegal Country App: rules for every session and agent

Group 1, Senegal. Professor Natalia Ramondo, EC391 International Trade, BU. Due Fri Dec 11, 11:59pm. Target submit Sat Dec 5, fallback Tue Dec 8.
Cayden directs the build and approves at gates. AI agents do the production work. The group reviews and approves in three rounds.
What and why: `BUILD-MAP.md`. Who, when and what depends on what: `WORKFLOW.md`. **Approved decisions: `DECISIONS.md` (always read it).** Requirements: `RUBRIC-CHECKLIST.md`. Allowed data: `SOURCES.md`. Waiting on approval: `approvals/APPROVALS.md`.

## The five rules that protect the grade

1. **Every number traces to a raw file.** No number goes on the site unless it was computed by code in `analysis/` from a file in `data/clean/`, which came from a file in `data/raw/` listed in `data/MANIFEST.csv` with its source URL and download date. A number you "know" is not allowed. Look it up and save the file.
2. **Approved sources only.** Pull only from the Approved list in `SOURCES.md`. If you need something else, add it under "Needs clearance" and stop.
3. **Every chart is a JSON file in `charts/` that passes `python3 scripts/validate_charts.py`.** The schema is in `charts/SCHEMA.md`. Axis labels, units, source, source URL, download date and a takeaway are required. Never copy or screenshot a chart from another site.
4. **Log AI mistakes.** When you find that an AI output was wrong (yours, another agent's, or a number that failed a check), add an entry to `AI-CHECKS.md` using its template. Never delete entries. Ramondo grades whether we analyzed AI output critically, so these entries are evidence, not embarrassment.
5. **Answer her questions, not just show data.** Each section's `analysis/<section>/takeaways.md` answers every row of `RUBRIC-CHECKLIST.md` for that section in one or two plain sentences, with a global and regional rank wherever an index is involved.

## Prompt logging is automatic
Hooks in `.claude/settings.json` append every prompt typed into Claude Code, and every prompt sent to a subagent, to `prompt-log/PROMPTS.md`. Don't disable them and don't edit past entries. If the hook ever errors, say so.

## Folder map
```
data/raw/<source>/      downloaded files, untouched
data/clean/             tidy CSVs (one row per country-year or country-partner-product-year)
data/MANIFEST.csv       file, source, url, retrieved (YYYY-MM-DD), rows, notes
analysis/<section>/     Python that builds charts + takeaways.md
charts/                 one JSON per chart (see charts/SCHEMA.md)
research/               research briefs and case study options
content/                page text, every claim cited
config/peers.json       comparison countries and bloc membership
config/class_links.json section -> lecture/reading from EC391
app/                    the website (Vite + React + Plotly)
reviews/                wave reports, checker reports, group feedback, Ramondo's feedback
prompt-log/PROMPTS.md   automatic prompt log (submitted with the link)
AI-CHECKS.md            critical review of AI output (submitted with the link)
CONTRIBUTIONS.md        who did what, for the peer survey
```

## Country facts to keep straight
- ISO3 code SEN. Region for rankings: Sub-Saharan Africa (World Bank grouping), and also WAEMU/ECOWAS where it helps.
- Default peers: Côte d'Ivoire (CIV), Ghana (GHA), Mali (MLI), plus the Sub-Saharan Africa aggregate (SSF in WDI).
- Currency: CFA franc (XOF), pegged to the euro. Senegal is in WAEMU (customs union + monetary union) and ECOWAS.
- Any date or fact about oil and gas start-up, bloc membership changes, or agreements must be verified from an approved source before use.

## Class material (read-only, never write here)
Cayden's EC391 notes and study guides live in:
`~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/`
Use `notes/`, `study/` and `materials/` there for the "From class" callouts. Her guidelines PDF is in `materials/Guidelines Country Team App (UPDATED)/`.

## Running agents
- The work queue (`queue/queue.json`, run by `queue/run_queue.sh` using `queue/ORCHESTRATOR.md`) decides what runs. Notes from Cayden arrive in `inbox/`.
- At most 3 agents at once (usage limit). Each keeps a progress file in `reviews/<wave>/<task>.md` so it can resume.
- Facts or charts that rest on a source still pending Ramondo's clearance get `"pending_clearance": ["G1.x"]` (chart files) or a `(pending clearance)` note (text), and use the fallback in `DECISIONS.md`.
- Wave 1 ran in a cloud session (`RUN-NOTES.md` is its record). The two biggest raw zips (BACI, WITS GVC) are not on the Mac and not needed, because their clean files exist. Re-download from the manifest URL only to re-run those cleaners.

## Working style
- Python 3 with pandas, statsmodels, requests. Pin packages in `requirements.txt`.
- Run Python with `.venv/bin/python`. The Mac's system `python3` (3.9.6) has no pandas.
- Re-runnable: every analysis script can be run again from clean data and gives the same charts.
- Plain-English takeaways. Short sentences. No em dashes or semicolons in site text.
- Never enter passwords or sign in anywhere. If a download needs a login or key, stop and tell Cayden the exact link.
- Large raw files (BACI) are git-ignored. Their URL and checksum still go in the manifest.
