# D-BUILD progress

Task id: D-BUILD (attempt 1), queue task from inbox/processed/design-track.md task 2.
Status: done (preview deploy blocked by the Vercel CLI, handed to Cayden in NEEDS-YOU)
Started: Sun Nov 29 2026.

## Goal
Build the audit's top items (reviews/design/audit.md) on branch `design` in the worktree .worktrees/design, editing only app/. Keep npm run build, the chart validator, the render test for every chart and check_content green. No fact, number or rubric answer changes. No em dashes or semicolons in new reader text. No heavy dependencies. Then deploy a PREVIEW from the worktree (vercel deploy --yes, never --prod) and put the URL at the top of queue/NEEDS-YOU.md.

## Plan (audit build order)
0. [x] Setup: worktree .worktrees/design on branch design from main, npm ci in app/, baseline build + render test + check_content.
   - `git worktree add -b design .worktrees/design main` (HEAD c9da807). `npm ci` in the worktree app/ (exit 0).
   - Baseline: `npm run build` passes (validator 144/144). Render test 492/492 (run with reviews/design/scratch/D-BUILD/run_render.mjs on port 4391, because the `env TEST_PORT=...` prefix was not allowed and 4179 may be used by a fix agent in the main checkout). check_content: no errors, 0 warnings on all 10 files (system python3, the venv path form was not allowed. The script is standard library only).
   - Height script: reviews/design/scratch/D-BUILD/heights.mjs, a copy of the audit's shoot_audit.mjs with --dist and --out arguments (the original hard-codes the main checkout's app/dist and would overwrite the audit's shots and measure.json). Before: --out=before.
1. [x] Item 1: one consistent chart card, note + all sources + table + file line behind one toggle. Short visible units and first source line. Pending line never folded.
   - Commit abe539c. Files: app/src/components/Chart.tsx, app/src/components/Layout.tsx (folds open before printing), app/src/styles.css, app/scripts/test-render.mjs (question label check now reads .chart-questions, the app-text id scan also covers .chart-questions and the toggle label).
   - Card order: "Answers question 3.1" above the title, title, subtitle, switcher, slider, plot or table, key, takeaway, rank, pending line (compact badge row, never folded), one line "Units: ... Source(s): <first source linked> and N more.", then one toggle "Note, all N sources and the numbers" (44 px tall) holding the note, every source with link and date as a list (.chart-sources), the table view with CSV, and the chart file line.
   - Checks: build passes, render test 492/492. /trade at 1440 went from 44,939 to 38,441 px (shoot-charts scroll height).
2. [x] Item 8: phone layout (frozen first column, stacked text tables, 44 px touch targets, shorter first screen, heatmap labels).
3. [x] Item 7: quieter chart citations (restyle only, id stays the visible text).
4. [x] Item 9: pending clearance banner per page plus badges (app side only, words unchanged).
   - Items 8, 7 and 9 tested and committed together: commit a443ed5. Build passes, render test 492/492.
   - Item 8 files: DataTable.tsx (stacked tables: table charts with 5 or fewer columns and a long text column, or 2 or more long text columns, show each row as a block under 640 px, with explicit table roles), styles.css (frozen first column whenever a table scrolls sideways, separate borders so the frozen cells keep their rule, 44 px touch targets under pointer: coarse, arrows on every small fold, 12 px labels raised to 13 px), FromClass.tsx (one entry first on phones, the rest under Show more, every entry still in the page), PageParts.tsx (On this page folds to "On this page, N parts" on phones), figure.ts (phone heatmap numbers only at 10 px or more, else left to color, tooltip and table).
   - Decision: stacking also covers tables with 2 or more long text columns (s7-agreements, s7-integration-stages, s1-timeline-events), not only the audit's 5-column rule, because their rows read far better as blocks on a phone. 15 table charts stack.
   - Item 7 files: chartRefs.ts, ChartRef.tsx, Markdown.tsx, styles.css. Decision: a light dotted underline instead of no underline, so the muted links still read as links without color (WCAG 1.4.1, the muted gray vs body text is under 3:1). Tooltip "Go to the chart: <title>". Link text is still the id (the test's wrongRefs and the pages' sentence about ids stay true).
   - Item 9 files: PendingBanner.tsx (new), pending.ts (topics, mark splitter), pageText.ts (remark plugin for the marks), pageOutline.ts (placed and marked charts), prepare-data.mjs + data.ts + types.ts (index carries pending ids, rubric rows, rank), SectionPage.tsx, HomePage.tsx, Chart.tsx (takeaway marks). Banner text: "Some items on this page wait for our professor's approval: <topics>. Each one is marked where it appears, and the Methods page explains them." Shown on home, /macro, /trade, /trade-policy.
5. [x] Item 4: sticky section navigation with a progress bar (desktop nested nav, phone bar).
   - Commit 90a1ff7. Build passes, render test 497/497 (5 new checks: phone bar shown, list starts closed, lists every part, Escape closes it, desktop highlight follows the jump to /case-study#limits).
   - Files: app/src/components/SectionNav.tsx (new: useSectionLinks, useActiveSection, NavSections, SectionBar), Layout.tsx (bar in the header, progress line, parts under the active page link, .nav-page on page links), styles.css (--bar-h, nested list, phone bar, CSS scroll-driven progress line), test-render.mjs (page link locators use .nav-page so a part title can never collide with a page name).
   - Found and fixed while building: an IntersectionObserver watching only a band at the reading line misses headings that jump straight over it (anchor links, reloads), so nothing was marked after a jump. The observed region now runs from far above the page down to the line ("inside" means "above the line"), so every crossing calls back. Candidate AI check logged in reviews/ai-checks/D-BUILD.md.
6. [x] Item 2 + 2b: Answers by question page (/answers) and "Questions on this page".
   - Commit 8f9277a. Build passes, render test 504/504 (7 new answers checks: all 42 questions in checklist order, each linked to its own heading, chart links to the right pages, takeaways are the chart files' own in full, 4.5 links to its text, no internal ids, no console errors).
   - Files: pages/AnswersPage.tsx (new), lib/answers.ts (new: page chart order, charts per question, lead chart rule, all outlines), lib/rank.ts (new: rank words shared with the card), App.tsx (route), Layout.tsx (nav link under Home, footer link), SectionNav.tsx (answers groups as "Section N questions"), pages.ts (ANSWERS_PATH), SectionPage.tsx + PageParts.tsx (2b rank lines outside the links), Chart.tsx (RankLine uses lib/rank.ts, same words), styles.css, test-render.mjs (realAnswers).
   - Decisions: kept the title "On this page" (not "Questions on this page") because the list also has non-question parts such as "A note on the data". The 2b rank line uses the card's full label with the index name, because a short "Rank in 2025:" under 2.4 did not say which of the six WGI dimensions it was. In the side navigation the answers groups read "Section 3 questions" so they never look like the page links under them.
7. [x] Item 5: home story strip and the three at-a-glance tables in tabs.
   - Commit 6728f7e. Build passes, render test 504/504 (every home check: h2 and h3 order, 3 tables, 8 section cards, 5 placed charts, 86 chart links).
   - Files: pages/HomePage.tsx (story strip, GlanceTabs with the WAI-ARIA tab pattern and arrow keys, HomeBlock), lib/pageText.ts (splitHomeText, returns null if home.md changes shape, then the old one-block layout shows), components/Markdown.tsx (idUpTo, so the finding h3 headings get anchors), components/PageParts.tsx (renderParts exported), styles.css.
   - Home text order and words unchanged (the opening note still says "Senegal at a glance, then our five headline findings", and that is the order below the strip). Hidden tab panels use hidden="until-found" where the browser has it, so find-in-page still reaches them. Found and fixed: until-found hides only the contents, so the hidden panels' borders showed as two empty strips. Their box now folds to nothing.
   - Home at 1440: 13,872 to 10,517 px. At 390: 22,827 to 16,176 px (probe measurement).
8. [x] Item 10: Prompt Log days folded, repeats hidden by default (AI-CHECKS.md has no entries, so keep section order).
   - Commit d95c815 (tested in one run with item 6: build passes, render test 514/514). Files: pages/promptlog/PromptLogBrowser.tsx, pages/docPages.css.
   - Days are folds (date and count in the heading), repeats hidden at first with "Show all N entries", a search opens every day with a match, a link to one entry opens its day (and shows repeats if it is one). /prompt-log at 1440: 28,389 to 3,781 px.
9. [x] Item 6: More detail folds for the ten cross-check charts.
   - Commit 8c15da9. Files: components/ChartFold.tsx (new), lib/pages.ts (MORE_DETAIL_CHARTS), components/PageParts.tsx (placed and unplaced charts), styles.css, test-render.mjs (openFolds before every page check, 8 "start folded" checks, the link check).
   - The 10 charts sit on /trade (6), /value-chains (2) and /fdi (2). Drawn on open. A link to #chart-<id> opens the fold and lands on the chart.
   - README: commit 6b219ba documents every change in app/README.md.
10. [x] Item 3 (optional): NOT built. It needs content/s3.md lines 3 and 123 reworded, and Cayden has not answered "do the text changes too". A switch that is OFF could never be tested in the ON position by this run (the render test hard-codes gravity on /trade), so it would leave an untested path. The audit's item 3 is still the spec once the two sentences can change.
11. [x] Final checks (build, validator, render test, check_content, em dash and semicolon scan), height script before and after.
   - Build passes, validator 144/144. check_content: no errors, 0 warnings on all 10 files. Rendered text on every page at both sizes: 0 em dashes, 0 semicolons (heights.mjs counts them in body text). git diff of app/src: no em or en dash added, every added semicolon is in TypeScript types or CSS.
   - Last item change: phone parts bar 44 to 45 px so its button is a full 44 px (the 1 px rule sat inside it). Final render test on that exact code: see below.
   - After heights, re-measured on the final build at 2f5342c (reviews/design/scratch/D-BUILD/after/measure.json, full-page shots in after/shots/), compared by compare.mjs:
     | Page | 1440 before to after | 390 before to after |
     |---|---|---|
     | / (home) | 13,872 to 10,469 (-24.5%) | 22,827 to 16,128 (-29.3%) |
     | /profile | 19,270 to 16,673 (-13.5%) | 31,007 to 25,216 (-18.7%) |
     | /macro | 31,292 to 27,251 (-12.9%) | 50,096 to 39,030 (-22.1%) |
     | /trade | 44,939 to 34,029 (-24.3%) | 71,709 to 49,385 (-31.1%) |
     | /comparative-advantage | 24,375 to 21,703 (-11.0%) | 40,736 to 34,108 (-16.3%) |
     | /value-chains | 23,085 to 18,768 (-18.7%) | 36,774 to 26,754 (-27.2%) |
     | /fdi | 30,304 to 22,719 (-25.0%) | 49,452 to 32,704 (-33.9%) |
     | /trade-policy | 35,954 to 32,701 (-9.0%) | 58,370 to 54,040 (-7.4%) |
     | /case-study | 31,358 to 26,739 (-14.7%) | 51,945 to 42,308 (-18.6%) |
     | /answers (new) | 11,945 | 19,542 |
     | /methods | 11,783 to 11,785 | 18,330 to 18,329 |
     | /prompt-log | 28,389 to 3,781 (-86.7%) | 38,396 to 5,221 (-86.4%) |
     | /charts | 8,019 to 8,019 | 17,728 to 17,751 (footer line) |
   - /trade-policy gets least shorter on phones because its text tables now stack as row blocks (no sideways scrolling) instead of scrolling. That trades some height for reading. The rest of its length is page text (content owners).
   - Every page at 390: no sideways scrolling, no chart errors, no console errors. Controls under 44 px at 390 fell from 1,160 to 443 over the twelve pages measured both times, and the rest under 24 px are the 1 px checkboxes inside the 44 px country chips (the label is the target).
   - Servers: heights.mjs, probe.mjs and shoot-charts.mjs close their own servers when they end. The render test closes vite preview at the end.
12. [x] Preview deploy from the worktree (vercel deploy --yes), NEEDS-YOU block. Deploy FAILED (details below), NEEDS-YOU block written at the top of queue/NEEDS-YOU.md with the commands for Cayden and a local preview fallback.
   - Last polish: on phones the folded "On this page" in the page gives way to the header bar, which lists the same parts (the audit allowed it: "or let item 4's bar replace it"). It stays in the page for the test and on wider screens (2f5342c, render test 514/514). Then the reading progress line is left out under prefers-reduced-motion (transitions were already off there, but the line is a scroll-linked animation). CSS only, heights unchanged.
   - `vercel whoami` failed twice with "Error: An unexpected error occurred in whoami: TypeError: fetch failed" (not a logged-out message), once more with the sandbox override, same error. `vercel whoami --debug` shows six retries of "TypeError: fetch failed" within 10 seconds.
   - Network is fine: curl to https://api.vercel.com/v2/user returns HTTP 403 (expected without a token), and Node v24.21.0's own fetch reaches the same address (403). No proxy variables are set. So the failure is inside Vercel CLI 65.12.1 in this session. Earlier rounds' `vercel whoami` worked (ckhullar-6969).
   - One deploy attempt, `vercel deploy --yes --cwd <repo>/.worktrees/design --debug` (preview, never --prod), failed at once: `{"status": "error", "reason": "deploy_failed", "message": "fetch failed"}`. Its debug output also says "Error while parsing repo data: ENOTDIR: not a directory, open '.../.worktrees/design/.git/config'" (in a worktree .git is a file, so the CLI cannot read the commit data). Not retried. .vercel/project.json was copied into .worktrees/design/.vercel/ (git-ignored by app and root rules).

## Files I will change
- Worktree only: .worktrees/design/app/** (src components, pages, lib, styles, scripts/test-render.mjs, README.md)
- Main checkout: reviews/design/D-BUILD.md (this file), reviews/design/scratch/D-BUILD/* (scripts), reviews/ai-checks/D-BUILD.md (candidates), queue/NEEDS-YOU.md (top block only)

## Log

### Page heights before (worktree build at c9da807, CSS px, from reviews/design/scratch/D-BUILD/before/measure.json)
| Page | 1440 | 390 |
|---|---|---|
| / (home) | 13,872 | 22,827 |
| /profile | 19,270 | 31,007 |
| /macro | 31,292 | 50,096 |
| /trade | 44,939 | 71,709 |
| /comparative-advantage | 24,375 | 40,736 |
| /value-chains | 23,085 | 36,774 |
| /fdi | 30,304 | 49,452 |
| /trade-policy | 35,954 | 58,370 |
| /case-study | 31,358 | 51,945 |
| /methods | 11,783 | 18,330 |
| /prompt-log | 28,389 | 38,396 |
| /charts | 8,019 | 17,728 |
(/trade-policy, /case-study and /prompt-log are a little taller than in the audit's table because fix round 3 and the prompt log changed since its build.)

## Decisions and open issues
- Item 3 (gravity page) not built, see step 10. Figure numbers (item 7 upgrade) not built: needs the "chart id in parentheses" sentence changed in seven content files.
- Not built, as the audit advises: takeaway-first cards, scroll-story on the case study, Key findings boxes from takeaways.md, folding rows of answer tables, reordering the home text.
- Render test changes (all in app/scripts/test-render.mjs, each checks the same thing as before or more): the question label is read from .chart-questions, page links are found by .nav-page, every page check opens the "More detail" folds first, plus new checks for the answers page (7), the folds (9), the section navigation (5) and the phone parts bar.
- Deploy blocked by the Vercel CLI ("fetch failed"), see step 12. Cayden's commands are in NEEDS-YOU.
- For D-MERGE: merging `design` into main touches only app/. Content agents changed content/s3.md and s7.md in main meanwhile, which do not conflict. The render test reads content and charts from the repo, so it should be re-run on main after the merge.

## Final report
- Items built (branch `design` in .worktrees/design, commits on top of main c9da807):
  1. Item 1, one chart card layout with note, all sources, the numbers and the chart file behind one toggle (abe539c).
  2. Items 8, 7, 9, phone tables and tap targets, quieter chart id citations, pending clearance banner and badges (a443ed5).
  3. Item 4, section navigation with the part on screen, phone parts bar, reading progress line (90a1ff7).
  4. Item 2 with 2b, Answers by question page and rank lines in On this page (8f9277a).
  5. Item 5, home story strip and the at-a-glance tables as tabs (6728f7e).
  6. Item 10, Prompt Log days folded, repeats hidden at first (d95c815).
  7. Item 6, More detail folds for the ten cross-check charts (8c15da9).
  8. README (6b219ba), phone bar 45 px (1ef6450), phone duplicate list removed (2f5342c), progress line off under prefers-reduced-motion (ba3436c, the branch head). 30 files changed, all under app/, no new dependencies (package.json unchanged).
- Skipped: item 3 and the figure-number upgrade (need page text changes, Cayden has not answered), and the audit's "would not do" list.
- Checks: npm run build passes (validator 144/144), render test 514/514 on the final code, check_content clean (0 errors, 0 warnings on all 10 files), 0 em dashes and 0 semicolons rendered on every page at both sizes, no sideways scrolling, chart errors or console errors on any page at 390.
- Preview URL: none. Vercel CLI 65.12.1 fails with "TypeError: fetch failed" in this session (whoami x3, deploy x1) although curl and Node reach api.vercel.com. Cayden's commands are at the top of queue/NEEDS-YOU.md.
- Page heights (CSS px, before to after), the five longest pages before: /trade 44,939 to 34,029 at 1440 and 71,709 to 49,385 at 390. /trade-policy 35,954 to 32,701 and 58,370 to 54,040. /case-study 31,358 to 26,739 and 51,945 to 42,308. /macro 31,292 to 27,251 and 50,096 to 39,030. /fdi 30,304 to 22,719 and 49,452 to 32,704. (/prompt-log 28,389 to 3,781 and 38,396 to 5,221.)
- Candidate AI checks: reviews/ai-checks/D-BUILD.md (my first section highlighter missed jumps, and the audit's test-point list for item 1 missed the field-fixture check on the file line).

Status: done
