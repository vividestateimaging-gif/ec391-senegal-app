# D-AUDIT progress

Task id: D-AUDIT (attempt 1, resumed as attempt 2), queue task from inbox/processed/design-track.md task 1.
Status: done
Started: Sun Nov 29 2026. Attempt 1 was cut off by the usage limit at 09:23. Attempt 2 resumed from step 3.

## Goal
Read-only design audit of the current main checkout. Screenshot every route full-page at 1440x900 and 390x844, measure page length per route, and write reviews/design/audit.md with the top 10 design changes ranked by reader impact and grade impact. Each item says what to change, which files, the risk, whether it is one of Cayden's D-BUILD ideas, and whether it is buildable in app/ alone. No file changes outside reviews/design/ (plus reviews/ai-checks/D-AUDIT.md for candidate AI-CHECKS).

## Plan
1. [x] Read CLAUDE.md, DECISIONS.md, design-track note, grade report, T1.10 report, app README, app/src routes and layout.
   - Routes in app/src/App.tsx: / (home), /profile, /macro, /trade (with the gravity block #gravity), /comparative-advantage, /value-chains, /fdi, /trade-policy, /case-study, /methods, /prompt-log, /charts, and a 404 page for anything else.
   - Key layout files: app/src/components/Layout.tsx (header, side nav, footer), app/src/components/PageParts.tsx (page header, "On this page", blocks, prev/next), app/src/components/Chart.tsx (chart card), app/src/styles.css, app/src/pages/HomePage.tsx, app/src/lib/pages.ts.
   - Grader (reviews/grade-report.md r3): data quality 22.5 of 25. Deductions include "pages are very heavy (trade page 32 charts, 45,000 px tall, chart notes 1,000 to 3,300 characters)". Fix 2 there: collapse notes to about 400 characters with a toggle and move cross-check charts behind "More detail". Question 15: "where do I look for the one number for each question?" (a rubric map). "pending clearance" written 36 times on /trade-policy and 10 times on /trade.
2. [x] Decide how to serve the site without touching tracked files.
   - app/dist was built Nov 29 03:36 local, after the last commit touching app/src, content, charts or config (9c0ff87, Nov 29 03:05). The working tree has no changes in those folders. diff -rq of app/dist/data/content and app/dist/data/charts against content/ and charts/ shows only README.md and SCHEMA.md missing, which prepare-data leaves out by design. So app/dist is the current main.
   - Decision: no npm command at all. A Node script in reviews/design/scratch/ serves app/dist read-only on 127.0.0.1 (pattern from reviews/wave5/scratch/r3_shots2.mjs) and drives Chrome with playwright-core from app/node_modules. Nothing outside reviews/design/ is written.
3. [x] Write the screenshot and measure script in reviews/design/scratch/ (reuse test-render.mjs and all_tables.mjs patterns).
   - reviews/design/scratch/shoot_audit.mjs (serves app/dist on 127.0.0.1, port 4291, skips pages already shot, merges into scratch/measure.json).
4. [x] Take full-page shots of every route at 1440x900 and 390x844 into reviews/design/shots/, and record scroll heights.
   - Attempt 1 finished: home, s1 to s7, s9, gravity (block on /trade), 404, both sizes, plus detail shots.
   - Attempt 2 finished: methods, prompt-log, charts (both sizes). Port 4291 was free, so attempt 1 left no server running. The script now falls back to the next free port anyway.
   - All 13 routes plus the gravity block are in reviews/design/shots/. Numbers in reviews/design/scratch/measure.json.
5. [x] Review the shots page by page and log findings below. (Attempt 2: viewed first screen, middle screen and first card shots for home, s1, s3, s4, s7, s9, methods, prompt-log, charts, plus measure2 for every page.)
6. [x] Check Cayden's D-BUILD ideas one by one (do or do not, and why). Decisions in "Decisions and open issues" below.
7. [x] Write reviews/design/audit.md (top 10, ranked, with files and risk). Numbers re-checked against measure.json and measure2.json after writing (fixed: home story at about 4,000 px, citations 7 to 10 percent on seven pages, phone first heading 1,546 to 2,401 px from the document top, 42 question rows). No em dashes, en dashes or semicolons in the file.
8. [x] Log candidate AI-CHECKS in reviews/ai-checks/D-AUDIT.md if any. Two candidates: the section 7 AfCFTA "trades under" wording conflict, and takeaways.md not written by the same script as the page for s2, s6, s7 and gravity. No layout claim from fix round 2 was found false (F-20261126-11 confirmed).
9. [x] Stop any server, set Status: done, add the final report. Every script closes its own server when it ends. scratch/port_check.mjs found nothing listening on 4291 to 4312. git status shows my changes only under reviews/design/ and in reviews/ai-checks/D-AUDIT.md (the other changes belong to the fix agents running at the same time).

## Files changed
- reviews/design/D-AUDIT.md (this file)
- reviews/design/audit.md (the deliverable)
- reviews/design/scratch/shoot_audit.mjs (attempt 1, port fallback added in attempt 2), measure.json, summarize.mjs, savings.mjs, measure2.mjs, measure2.json, summarize2.mjs, gravity_split.mjs, port_check.mjs
- reviews/design/shots/<name>-1440.png and <name>-390.png for home, s1 to s7, s9, methods, prompt-log, charts, 404, plus gravity-1440.png and gravity-390.png, and shots/detail/ (top, middle and first card per page)
- reviews/ai-checks/D-AUDIT.md (two candidate entries)
- No reviews/design/dist was needed (app/dist was current and was served read-only).

## Final report
- Deliverable: reviews/design/audit.md. Top 10, ranked by reader and grade impact together:
  1. One consistent chart card with note, sources, data table and file line behind one toggle (Cayden idea). About 14 percent shorter at 1440 and 21 percent at 390 over home and the section pages.
  2. "Answers by question" page, the rubric map, from headings, chart rubric_rows, titles, rank lines and takeaways (Cayden idea). Option 2b: "Questions on this page" with the rank line.
  3. Gravity on its own page. /trade 44,939 to about 32,400 px at 1440 with nothing hidden. Needs two sentences in content/s3.md (lines 3 and 123).
  4. Sticky section navigation with a progress bar (Cayden idea).
  5. Home story strip of the five findings and the three fact tables in tabs (Cayden idea). No reorder of the home text.
  6. "More detail" folds for the ten cross-check charts the grader named.
  7. Quieter chart-id citations (915 in running text). Figure numbers only after seven content sentences change.
  8. Phone layout: frozen first column, stacked text tables, 44 px touch targets (From class toggle is 22 px now), shorter first screen, heatmap labels (Cayden idea).
  9. Pending clearance as one banner per page plus small badges (words unchanged).
  10. Prompt Log: review sections first, days folded, repeats hidden by default. Reorder only once AI-CHECKS.md has entries.
- Not recommended: takeaway-first cards, scroll-story on the case study, Key findings from takeaways.md as written, folding rows of answer tables, reordering home text.
- Longest pages: /trade 44,939 px at 1440 (71,709 at 390), /trade-policy 35,901 (58,267), /macro 31,292 (50,096), /case-study 30,898 (50,993), /fdi 30,304 (49,452), /prompt-log 26,957 (36,376).
- With items 1, 3 and 6, /trade drops to about 24,600 px at 1440 (45 percent shorter). /trade-policy and /case-study get only 11 and 16 percent shorter at 1440 from the app alone. The rest of the quarter must come from text trims (content owners).
- Candidate AI checks: section 7 says Senegal "trades under" the AfCFTA (content/s7.md line 35) and then that it "does not yet trade under" it (lines 43 and 67), still present in the working tree at the end of this task. And takeaways.md is not written by the same script as the page for s2, s6, s7 and gravity.
- Could not do: lsof and ps were blocked, so I checked ports with a Node probe instead. I did not open the live Vercel site (older build, as instructed). I did not view every full-page PNG at full size (they are up to 71,709 px tall). I reviewed the first screen, middle screen and first card shots plus DOM measurements for every page.

## Findings log

### Page length (scroll height in CSS px. Screens = height / viewport height)
| Route | 1440 px | screens | 390 px | screens | charts | words of text |
|---|---|---|---|---|---|---|
| /trade (s3, incl. gravity) | 44,939 | 49.9 | 71,709 | 85.0 | 32 | 4,295 |
| /trade-policy (s7) | 35,901 | 39.9 | 58,267 | 69.0 | 17 (11 tables) | 4,964 |
| /macro (s2) | 31,292 | 34.8 | 50,096 | 59.4 | 21 | 3,263 |
| /case-study (s9) | 30,898 | 34.3 | 50,993 | 60.4 | 14 | 4,873 |
| /fdi (s6) | 30,304 | 33.7 | 49,452 | 58.6 | 18 | 3,014 |
| /prompt-log | 26,957 | 30.0 | 36,376 | 43.1 | 0 | 460 (plus the log itself) |
| /comparative-advantage (s4) | 24,375 | 27.1 | 40,736 | 48.3 | 15 | 2,947 |
| /value-chains (s5) | 23,085 | 25.6 | 36,774 | 43.6 | 16 | 1,757 |
| /profile (s1) | 19,270 | 21.4 | 31,007 | 36.7 | 11 | 2,150 |
| / (home) | 13,872 | 15.4 | 22,827 | 27.0 | 5 | 2,825 |
| /methods | 11,783 | 13.1 | 18,330 | 21.7 | 0 | 1,872 |
| /charts | 8,019 | 8.9 | 17,728 | 21.0 | 0 | 0 |
| 404 | 900 | 1 | 844 | 1 | 0 | 0 |
- Gravity block on /trade alone: 12,571 px at 1440 (6 charts), 22,345 px at 390.
- No chart errors on any page. No horizontal overflow at 390 on any page. One console warning on /trade (gravity-peer-distance-elasticity has series labels that only scatter charts use, harmless).

### Where the height goes inside chart cards (share of all chart-card height)
- 1440: plot 43 to 59 percent. Notes 10 to 16 percent. Sources 6 to 11 percent. Takeaway 7 to 12 percent. Units, meta, table toggle about 6 percent together.
- 390: plot only 28 to 49 percent. Notes 14 to 23 percent. Sources 10 to 17 percent. Takeaway 9 to 18 percent.
- So notes plus sources are about a fifth of chart height at desktop and about a third on a phone. On /trade at 390 they are 15,918 px (22 percent of the whole page).
- Notes over 400 characters: s3 25 of 32 charts (max 3,311 chars), s6 18 of 18, s5 16 of 16, s2 16 of 21, s7 16 of 17, s9 14 of 14, s4 13 of 15, s1 9 of 11, home 5 of 5.

### Text
- Intro before the first h2 (header, "On this page", From class, intro text): 1,000 to 1,400 px at 1440 and 1,450 to 2,300 px at 390. So on a phone the first section starts two to three screens down.
- Paragraphs over 100 words: s9 22 (max 281 words), s7 19, s3 17, s4 14, s6 7, s2 5, home 4, s5 3, s1 2.
- "pending clearance" in page text: /trade-policy 36 times, /trade 10, /macro 3, home 3, methods 2.
- No em dashes or semicolons rendered on any page.

### Section heights (1440 px), the biggest blocks
- /trade: 3.7 gravity 12,708 px (6 charts, 938 words). 3.6 Twenty years 7,010 px (6 charts). 3.2 Trade balance 5,382 px (5 charts).
- /case-study: 9.2 What our data show 13,198 px (8 charts, 1,606 words). 9.1 The episode 8,891 px (5 charts, 1,031 words).
- /profile: 1.2 phases 7,971 px (5 charts). /macro: 2.1 6,642 px (6 charts). /comparative-advantage: 4.1 7,522 px and 4.3 7,104 px.
- /comparative-advantage 4.5 "What do Senegal's exporters look like?" is only 167 px and 38 words with no chart. Check what it says (likely a data gap note).
- /prompt-log: the log itself is one 24,733 px block (820,000 characters at 14 px).

### Tap targets and type at 390
- Peer chips 36 px tall, table toggle 32 px, buttons 36 px. All pass the 24 px WCAG 2.5.8 minimum, below the 44 px comfort size.
- "Show N more from class" toggle is 22 px tall on s2 to s7 and s9. Fails the 24 px minimum.
- Prompt log filter checkboxes are 13 px, but they sit inside labels (check that the label is the target).
- /comparative-advantage at 390: 84 plot labels at 8 px (the heatmap). Too small to read on a phone.
- Body text 17 px at 1440 and 16 px at 390. Chart notes, sources and tables are 13 to 14 px. Some 11 px text on every section page (check which).

### Page by page review (step 5, in progress)
- Home top (1440 and 390): the first screen is meta text ("This page shows Senegal at a glance, then our five headline findings... The chart id in parentheses...") and then the facts table. No finding and no story on the first screen. The oil, peg and debt story first shows inside "Five headline findings", about 4,000 px down at 1440 and 6,400 px down at 390 (the "Senegal at a glance" block before it is 3,500 and 5,831 px tall).
- Chart ids in running text: content cites charts as "(s3-top-exports, s3-top-imports)". lib/chartRefs.ts turns them into links whose visible text is the raw id. They read as code. The app can keep the link and change only the label (for example the chart's short title or "see chart"), with no change to content/. Files: app/src/lib/chartRefs.ts (remark plugin), app/src/components/ChartRef.tsx. Check test-render.mjs for any rule that expects the id as the link text.
- Section top (s3, 1440): kicker, title, lead, "On this page" box, intro paragraph about data sources, then From class. The first answer sits below the fold. At 390 the "On this page" box alone fills most of the first screen.
- Layout widths: nav 250 px sticky on the left, page column 900 px, prose 70ch (750 px). At 1440 the left nav has about 400 px of empty height under "Prompt Log" and there is no room for a right rail. So sticky section links fit best nested under the active page in the left nav (desktop) and as a slim "current section" bar under the header (phone).
- Chart card (s3-openness at 1440 and 390): order is title, subtitle, peer switcher (folded), legend, plot, takeaway, rank line, units, note, sources, table toggle, chart file line. The rank line repeats the rank sentence that is already in the takeaway. At 390 the plot is about 330 px of a 1,240 px card. The text under it is about 700 px.
- scroll-padding-top is set on html, so anchor jumps clear the sticky header (the header over the card in the 1440 card shot is a Playwright screenshot artifact, not a site bug).
- Case study top: the verdict leads in bold (good), but the paragraph carries 13 chart-id links. One paragraph in 9.2 cites "(s9-growth-split)" six times.
- Prompt log: a filterable browser (all, human, helper agents, search) with 263 entries all listed, about 90 px each. "AI checks" and "How we check AI output" sit under the 24,733 px log. A reader who scrolls never reaches them, and they are what the grader reads for G6.
- Methods: pill links at the top, clear. All charts: index table per page, sorted by file name, not by order on the page and with no question column.
- Home text (content/home.md): first line is meta text that promises "Senegal at a glance, then our five headline findings". So reordering the home blocks would make that sentence wrong (needs a content change). A story strip of the five finding headings at the top does not.

### Render test constraints for D-BUILD (app/scripts/test-render.mjs)
- checkCommon requires the takeaway AFTER the plot or table in DOM order (takeawayAfterBody, "takeaway under the chart"). Takeaway-first cards fail it. The rule comes from app/README.md (T1.10), not from DECISIONS or the rubric.
- labelProblems reads units, note, sources, rank and takeaway with textContent and class names. Content inside a closed details element still counts. So folding notes and sources keeps the test green if the classes stay.
- wrongRefs uses the chart-ref link text as the chart id. Relabeling chart-ref links needs a data-chart-id attribute and a matching test change.
- Home test checks the order of the home h2 and h3 headings and that there is no .page-toc on home. Section test checks .page-toc lists every h2 in order and the From class box sits after the opening text.

### Height savings estimate (scratch/savings.mjs)
- A. Fold units, note, sources, table toggle and file line into one row: 11 to 16 percent per page at 1440, 17 to 24 percent at 390.
- C. Fold the 10 cross-check charts the grader named: /trade 13 percent, /fdi 12 percent, /value-chains 7 percent.
- A plus C: /trade 44,939 to 33,263 px (26 percent) at 1440 and 71,709 to 48,562 (32 percent) at 390. /fdi 27 and 35 percent. /trade-policy only 11 and 17 percent. /case-study 16 and 23 percent. All section pages plus home: 18 percent shorter at 1440, 25 percent at 390.
- Rank line merge saves almost nothing (under 1 percent). Not worth a top 10 slot on length, only on clarity.
- Tallest cards at 390 are all tables: gravity-coefficients 4,430 px, s7-agreements 4,295, s6-rank-exclusions 3,981, s1-timeline-events 3,663, s9-timeline 3,641, s7-restrictions 3,548, s2-index-ranks 3,495, s7-sez-regime 3,486, s9-what-to-watch 3,471.
- Takeaways: median 301 characters, p90 508, max 658. Notes: median 693, p90 1,239, max 3,311. Sources per chart up to 24 (s1-income-timeline, s1-timeline-events).

### Second pass (scratch/measure2.mjs, measure2.json, summarize2.mjs)
- Chart-id links in running text: 915 across the site. /case-study 169, /trade 142, /trade-policy 137, /fdi 104, /comparative-advantage 94, home 86, /macro 71, /value-chains 60, /profile 42. They are 7 to 10 percent of all prose characters on /trade, /fdi, /value-chains, /comparative-advantage and /case-study. Up to 12 in one paragraph (/case-study verdict paragraph), 11 on /trade ("Oil is the newest force..."), 8 on /comparative-advantage.
- "pending clearance" on /trade-policy (36): page text 12, table cells 10, pending lines on cards 10 (5 cards, label plus text), takeaways 3, note 1. On /trade (10): page text 4, pending lines 6. So the app can cut at most the card lines. The other 26 on /trade-policy sit in content and chart files (owner: section 7 analyst and writer).
- First chart on the page (px from top): at 1440 home 4,802, /case-study 3,617, /comparative-advantage 2,874, /profile 2,424, others 1,586 to 2,008. At 390 home 7,775, /case-study 6,248, /comparative-advantage 4,786, /profile 3,780, others 2,355 to 3,349. First takeaway at 390: /case-study 8,626 px (10 screens), home 8,286, /comparative-advantage 6,138, /profile 5,877.
- Every table chart scrolls sideways at 390 except s5-forward-foreign-industries (all show the scroll hint). Tables have 3 to 16 columns. Long tables: s7-bits-table 29 rows, s4-rca-shift-table 27, s6-rank-exclusions 26, s7-agreements 20, s4-top5-peers 20, s5-wb-sectors-table 20, s9-timeline 19, s2-bready-topics 16.
- 11 px text on section pages is only the chart file line (code in .chart-meta). 12 px: peer group labels, "Previous" and "Next". Prompt log entry heads use 11 px code.
- Paragraphs over 150 words: /case-study 13 (max 281), /comparative-advantage 5, /trade 3.
- Every section h2 starts with its question number (1.1 to 9.2), and chart cards carry "Answers question x.y" from rubric_rows. A Rubric map page can be generated from this alone. Question 4.5 has a heading and no chart (no data, stated in text).
- Table row clipping estimate (first 8 rows plus "Show all N rows" for tables over 10 rows): /trade-policy about 3,600 px at 1440 and 5,300 px at 390. /case-study about 1,500 px and 2,100 px. But s7-agreements (7.2) and s7-bits-table (7.5) rows are the rubric answer, so clipping them hides part of an answer. See the decision in the audit.

### Takeaways files as a source for Key findings (checked)
- analysis/<section>/takeaways.md has one row per rubric question with a bold one or two sentence answer, then "Detail:". Good raw material, but: s2, s6, s7 write_text.py write takeaways.md only (not content/), and gravity has no write_text.py, so those can drift from page text. Wave 5 checkers did not read takeaways.md as reader text. Bold answers in s7 run 60 to 80 words. Row 3.7 in s3 is an internal pointer ("analysis/gravity/, charts gravity-*").
- Found a content wording conflict on /trade-policy: 7.2 opens "Senegal trades under 3 agreements in force" (AfCFTA third), then line 43 says it "does not yet trade under AfCFTA preferences". Candidate written to reviews/ai-checks/D-AUDIT.md (owner: section 7 writer). Takeaways row 7.2 has the same loose sentence.
- Decision: recommend Key findings and the Rubric map built from what checkers already read (section h2 headings, chart takeaways and rank objects, rubric_rows), not from takeaways.md.
- Also seen: s1-facts-table note quotes repo paths (research/profile-brief.md, t16_brief_evidence.csv, scripts/t16_profile_data.py, config/peers.json). Content owner issue, less visible once notes fold.

### Phone first screen (390)
- Before the first question heading: 1,464 to 2,319 px. "On this page" 193 to 412 px and From class 632 to 757 px of it.

### Earlier AI fix claims checked
- F-20261126-11 (wide tables at 1440): claimed no table cut off at 1440, phone tables scroll with a cue, no page overflow. Confirmed by measure2 (no table scrolls sideways at 1440, all phone tables show the hint, overflowX 0 on every page at 390). No candidate.
- F-20261126-10 was a content reorder of /fdi, not layout.

## Decisions and open issues (step 6: Cayden's D-BUILD ideas)
- Rubric map page: DO (as "Answers by question"), from h2 headings, chart rubric_rows, chart titles, rank objects and chart takeaways. Not from takeaways.md.
- Key findings box per section: NOT as specified for now (takeaways.md drift for s2, s6, s7, gravity, unchecked as reader text, 7.2 loose sentence, s7 answers 60 to 80 words, adds 1,000+ px on phones). Instead upgrade "On this page" to "Questions on this page" with the lead chart's rank line per question. Add full boxes later if content owners confirm the bold answers.
- Collapsible chart notes and sources: DO, top item. Keep units, a short source line, takeaway, rank and the pending line visible.
- Sticky section navigation with progress: DO.
- Takeaway-first cards: NOT as specified (breaks app README rule and render test check, pushes every phone plot down about 200 px, and the paragraph above each placed chart already states the finding). Do one consistent card where the takeaway is the last visible line under the plot.
- Home story: DO as a story strip of the five finding headings plus folded fact tables. Do not reorder home text (first line of home.md promises the order).
- Scroll-story on the case study: NOT (no room for a sticky chart column next to the 250 px nav in a 900 px column, makes the page longer, fragile Plotly resizing, phones fall back to the same flow, text not written as steps). Sticky nav gives the step feel.
- Phone layout, tap targets, tables: DO (sticky first column, stacked text tables, 44 px touch targets, heatmap labels, fold the phone intro).
- Extra items not on Cayden's list: gravity on its own page (needs two sentences in content/s3.md, lines 3 and 123), quiet chart-id citations, pending clearance badges and banner, Prompt Log order.
- Row clipping of answer tables: NOT (hides answers for 7.2, 7.5, 1.1, 2.7, 5.4, 9.1, 9.2).

## Decisions and open issues
(filled as I go)
