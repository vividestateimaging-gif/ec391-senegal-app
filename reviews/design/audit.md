# Design audit: the top 10 changes

Task D-AUDIT, Sunday 29 November 2026. Read-only audit, written for D-BUILD, which edits only `app/`.

Goal (Cayden's design-track note): make the site read better, feel more intuitive and interactive, and flow better, without changing any fact, number or rubric answer. The grader took points off for readability and page length.

## What I looked at

- **The build.** The current main build in `app/dist` (built 29 November at 03:36, after the last commit that touched `app/src`, `content/`, `charts/` or `config/`). The live Vercel site is older and was not used.
- **How.** `reviews/design/scratch/shoot_audit.mjs` served `app/dist` read-only on 127.0.0.1 and drove Google Chrome through playwright-core. No npm command was run. Nothing outside `reviews/design/` and `reviews/ai-checks/D-AUDIT.md` changed.
- **Screenshots.** Every route, full page, at 1440 x 900 and 390 x 844: `reviews/design/shots/<name>-1440.png` and `<name>-390.png`. Names: `home` (/), `s1` (/profile), `s2` (/macro), `s3` (/trade), `s4` (/comparative-advantage), `s5` (/value-chains), `s6` (/fdi), `s7` (/trade-policy), `s9` (/case-study), `methods`, `prompt-log`, `charts` (/charts) and `404`. `gravity-1440.png` and `gravity-390.png` show the gravity block on /trade. The first screen, the middle screen and the first chart card of each page are in `shots/detail/`.
- **Numbers.** `scratch/measure.json` (page and card layout), `scratch/measure2.json` (citations, pending labels, tables, first screen), `scratch/savings.mjs` and `scratch/gravity_split.mjs` (height estimates). The progress log is `reviews/design/D-AUDIT.md`.
- **Rules applied to every item.** No fact, number or rubric answer changes. Every rubric answer still renders. Pending clearance notes (DECISIONS.md G1.6, G1.8, G1.9) stay visible, or sit behind a toggle that is obvious. No internal ids in reader text (D11). No em dashes or semicolons in reader text.

## The problem in numbers

| Page | Height at 1440 (screens) | Height at 390 (screens) | Charts | Words of text |
|---|---|---|---|---|
| /trade (with gravity) | 44,939 px (49.9) | 71,709 px (85.0) | 32 | 4,295 |
| /trade-policy | 35,901 px (39.9) | 58,267 px (69.0) | 17, 11 of them tables | 4,964 |
| /macro | 31,292 px (34.8) | 50,096 px (59.4) | 21 | 3,263 |
| /case-study | 30,898 px (34.3) | 50,993 px (60.4) | 14 | 4,873 |
| /fdi | 30,304 px (33.7) | 49,452 px (58.6) | 18 | 3,014 |
| /prompt-log | 26,957 px (30.0) | 36,376 px (43.1) | 0 | the log |
| /comparative-advantage | 24,375 px (27.1) | 40,736 px (48.3) | 15 | 2,947 |
| /value-chains | 23,085 px (25.6) | 36,774 px (43.6) | 16 | 1,757 |
| /profile | 19,270 px (21.4) | 31,007 px (36.7) | 11 | 2,150 |
| Home | 13,872 px (15.4) | 22,827 px (27.0) | 5 | 2,825 |
| /methods | 11,783 px (13.1) | 18,330 px (21.7) | 0 | 1,872 |
| /charts | 8,019 px (8.9) | 17,728 px (21.0) | 0 | index |

What drives the length and the reading effort:

1. **Chart card footers.** Under every plot sit the takeaway, rank, units, a long note, every source, a table toggle and a file line. Notes and sources take about a fifth of all card height at 1440 and a quarter to over a third at 390. 132 of 149 cards have a note over 400 characters (median 693, longest 3,311).
2. **One page holds two topics.** The gravity block alone is 12,571 px at 1440 and 22,345 px at 390, at the bottom of /trade.
3. **Code in the prose.** Page text cites charts by file id, such as "(s3-top-exports, s3-top-imports)". There are 915 of these in running text. They are 7 to 10 percent of the prose characters on seven pages, and up to 12 sit in one paragraph (the verdict paragraph on /case-study).
4. **Slow starts.** On a phone the first question heading starts 1,546 to 2,401 px down, behind "On this page" (193 to 412 px) and the From class box (632 to 757 px). The first chart starts 9 screens down on the home page and 7 on /case-study.
5. **No sense of place.** Nothing tells a reader where they are on a 50-screen page. "On this page" is only at the top.
6. **Phone tables.** 45 of 46 table charts scroll sideways on a phone, and the row label scrolls away with the data.
7. **Labels that read as unfinished.** "pending clearance" appears 36 times on /trade-policy and 10 times on /trade.
8. **The AI review is buried.** On /prompt-log, "AI checks" and "How we check AI output" sit under a 24,733 px log of 263 entries.

No page scrolls sideways, no chart fails to draw, and no em dash or semicolon is rendered. One console warning on /trade (series labels on `gravity-peer-distance-elasticity`) is harmless and not visible.

## The top 10

Ranked by reader impact and grade impact together, with extra weight on what the grader asked for and risk as the tie-breaker. Each item says whether it is one of Cayden's ideas, which files change, whether it needs a content change, and the risk. Every item is buildable in `app/` alone unless it says otherwise.

### 1. One consistent chart card, with the note, sources and data behind one toggle

- **Reader impact: high. Grade impact: high.** This is the grader's fix 2 ("shorten chart notes ... with a toggle") and the data-quality deduction for heavy pages.
- **Cayden's idea:** yes, "collapsible chart notes and sources" and "one consistent layout".
- **What to change.** Every card shows, in this order: title, subtitle, a small "Answers question 3.1" label by the title (moved up from the file line), peer switcher (folded, as now), legend, plot, event key, takeaway, rank line, the pending clearance line (when there is one), then one short visible line, "Units: percent of GDP. Source: World Bank WDI and 1 more." Under it is one toggle with a clear label and arrow, "Note, all sources and the data", at least 44 px tall. Inside the toggle: the full note, every source with its link and retrieval date as a list (one per line, so 24 sources do not form one block), "Show the numbers as a table" with the CSV button, and the chart file line.
- **Keep visible:** title, plot, takeaway, rank, pending clearance, units and the first source. These carry the answers and G5's "units and source on every figure". The full footnote is one tap away.
- **Files:** `app/src/components/Chart.tsx` (card order and the fold), `app/src/components/DataTable.tsx` (TableView inside the fold), `app/src/styles.css`, and `app/README.md` (it documents the card).
- **Content change needed:** no.
- **Effect:** home and the section pages get 10 to 16 percent shorter at 1440 and 15 to 24 percent at 390. Over all of them it is about 14 percent at 1440 and 21 percent at 390 (estimate A in `scratch/savings.mjs`, slightly less once the short units and source line is kept). /macro goes from 34.8 to about 29.5 screens at 1440.
- **Risk: low.** Use a native details element so all text stays in the page. The render test reads `.chart-units`, `.chart-note`, `.chart-sources`, `.chart-rank` and `.chart-takeaway` with textContent, so it still passes if those classes stay. Give the first source in the short visible line its own class, so `.chart-sources` stays the one full list whose links and dates the test counts. Keep the takeaway after the plot (the test checks it). Open every fold for print. Never fold the pending clearance line.

### 2. An "Answers by question" page (the rubric map)

- **Reader impact: medium to high. Grade impact: high.** The grader's question 15: "If I want the one number for each question, where do I look?"
- **Cayden's idea:** yes, the Rubric map page.
- **What to change.** A new page, for example /answers, linked from the side navigation under Home, from the home page's first screen and from the footer. One row per numbered question from 1.1 to 9.2, grouped by section:
  - the section's own heading for that question, such as "3.1 How open is Senegal?", linked to its place on the page,
  - the charts that answer it (chart titles, linked), read from each chart's `rubric_rows`, in page order. Show at most five, then "and N more" (18 charts carry 2.7),
  - the lead chart's rank line where it has one, in the same words the card uses,
  - the lead chart's full takeaway. The lead chart is the first chart placed under that question's own heading (for 2.7 that is `s2-index-ranks`). If none sits there, use the first chart for that question in page order. Never shorten a takeaway.
  - Question 4.5 has no chart. Its row links to the heading and says the answer is in the text.
  - End with a short plain list that points to Methods (sources, formulas, how ranks are counted) and Prompt Log (prompts and AI checks). No checklist ids such as G2 (D11).
- **Optional 2b.** On each section page, turn "On this page" into "Questions on this page". Each link keeps the heading text, and the lead chart's rank line sits beside it, outside the link (the test reads the link text). This gives the one number per question at the top of every section, at almost no extra height.
- **Files:** new `app/src/pages/AnswersPage.tsx`, `app/src/App.tsx` (route), `app/src/components/Layout.tsx` (nav and footer link), `app/src/lib/pages.ts`, `app/src/lib/pageText.ts` and `app/src/lib/pageOutline.ts` (read the h2 headings of every content file), `app/src/components/PageParts.tsx` (2b), `app/src/styles.css`, and a new check in `app/scripts/test-render.mjs` that every question number appears and every link lands.
- **Content change needed:** no. It uses only text the wave 5 checkers already read: headings, chart titles, takeaways, rank objects and `rubric_rows`.
- **Effect:** one page with a sticky index of sections and 42 rows. The grading path becomes explicit.
- **Risk: low.** It is a new page, so no existing page changes, except 2b. The short page intro is new app text, so keep it to two plain sentences with no claims.

### 3. Give gravity its own page

- **Reader impact: high. Grade impact: high.** The grader's first length complaint was "the trade page is 32 charts and 45,000 px tall".
- **Cayden's idea:** no. Closest is "smoother flow".
- **What to change.** Move the gravity block to a new page, for example /gravity, titled from `content/gravity.md` ("3.7 Does Senegal's trade follow gravity?"). Show it in the navigation as "3.7 Gravity" under section 3. The reading order becomes 3, then 3.7, then 4. /trade keeps 3.1 to 3.6 and ends with a link card to the gravity page. Send old links to /trade#gravity to /gravity. Chart citation links follow automatically, because they find a chart's page from its section.
- **Files:** `app/src/lib/pages.ts`, `app/src/App.tsx`, `app/src/components/Layout.tsx`, `app/src/pages/SectionPage.tsx` and `app/src/components/PageParts.tsx` (a first block whose text has no "# " title), `app/scripts/test-render.mjs` (`SECTION_PATH.gravity`, `REAL_PAGES`, and the /trade#gravity check).
- **Content change needed: yes, two sentences.** `content/s3.md` line 3 says "The last part of the page tests whether Senegal's exports follow the gravity equation" and line 123 says "The last part of this page asks whether these partner patterns follow the gravity equation". Both become wrong after the split. The section 3 writer must reword them in the same merge. The /trade lead in `lib/pages.ts` is app text and D-BUILD can fix it. If the two sentences cannot change, do not ship this item.
- **Effect:** /trade goes from 44,939 to about 32,400 px at 1440 with nothing hidden. With items 1 and 6 as well, about 24,600 px at 1440 (45 percent shorter) and 34,000 px at 390 (53 percent shorter). The gravity page is about 9,600 px at 1440.
- **Risk: medium.** Routes, navigation and three test checks change. Nothing is hidden or deleted.

### 4. Sticky section navigation with a progress bar

- **Reader impact: high. Grade impact: medium.** It makes long pages navigable and gives the "where am I" feel the pages lack.
- **Cayden's idea:** yes, "sticky section navigation with a progress indicator".
- **What to change.**
  - Desktop (960 px and wider): under the active page in the left navigation, list that page's sections, and highlight the one on screen. The left navigation is already sticky and has about 400 px of empty space under "Prompt Log" at 1440. Add a 3 px reading progress bar under the header in a quiet green.
  - Phone: a slim sticky bar under the header that names the current section ("3.4 Who Senegal trades with") and opens the section list when tapped, with the progress line along its bottom edge. Raise `scroll-padding-top` by the bar's height, so anchor jumps are not hidden under it.
  - Keep a `.page-toc` list at the top of the page. The test checks it, and it is the first-screen summary.
- **Files:** `app/src/components/Layout.tsx`, new `app/src/components/SectionNav.tsx`, `app/src/lib/pageOutline.ts` (share the outline), new `app/src/lib/useActiveSection.ts` (IntersectionObserver on the h2 ids), `app/src/lib/useAnchorScroll.ts`, `app/src/styles.css`.
- **Content change needed:** no.
- **Risk: low to medium.** Two sticky layers on a phone must not cover headings or the open menu. Use IntersectionObserver, not a scroll handler, and respect reduced motion. Add a render check that the highlight follows a jump to a section.

### 5. A home page that tells the story first

- **Reader impact: high. Grade impact: medium.** Today the first screen is meta text ("This page shows Senegal at a glance, then our five headline findings ...") and the start of a facts table. The five findings that carry the oil, peg and debt story start about 4,000 px down at 1440 and 6,400 px down on a phone.
- **Cayden's idea:** yes, "a home page that tells the story".
- **What to change.**
  - Right under the title, a "story in five findings" strip: the five finding headings from `content/home.md` as five numbered cards, each linked to its finding further down. Style the last card, "Case study: Senegal's oil arrived into a peg and a debt crisis", as the destination, with a link to /case-study. Add two buttons, "Read the case study" and "Answers by question" (item 2).
  - Put the three "at a glance" tables (the country, the economy and society, the ranks) in one panel with three tabs, so one shows at a time. They are 2,673 px at 1440 and 4,499 px at 390 today. All three tables stay in the page for the test and for search. The poverty note under the second table carries a pending clearance label (G1.6). Keep it in that table's tab, where it shows whenever the tab is open.
  - Show the meta paragraph as a small note under the strip.
- **Do not** reorder the home text. Its first line promises "Senegal at a glance, then our five headline findings", so moving the findings first would need a content change.
- **Files:** `app/src/pages/HomePage.tsx`, `app/src/lib/pageText.ts` (read the "## " headings under "# Five headline findings"), `app/src/components/Markdown.tsx` or a small tabs component, `app/src/styles.css`.
- **Content change needed:** no.
- **Effect:** the story is on the first screen at both sizes. The tabs make home at least 1,400 px shorter at 1440 and 2,300 px at 390.
- **Risk: low to medium.** The home test checks the order of the h2 and h3 headings, three prose tables, and the count of `.card-grid .card` section cards. Give the strip its own class, not `card-grid`.

### 6. "More detail" folds for the cross-check charts the grader named

- **Reader impact: medium. Grade impact: medium to high.** It is the other half of the grader's fix 2.
- **Cayden's idea:** partly ("collapsible ... so pages get shorter without deleting anything").
- **What to change.** A list in `lib/pages.ts` names the grader's ten cross-check charts: `s3-baci-vs-wdi`, `s3-structure-2025-comtrade`, `s3-fuel-exports-comtrade`, `s3-services-balance-peers`, `gravity-distance-elasticity-by-year`, `gravity-peer-distance-elasticity`, `s6-stock-source-mirror`, `s6-rank-exclusions`, `s5-eora-gap-check`, `s5-export-coverage`. Where the text places one of them, show a one-line toggle, "More detail: <chart title>", which draws the chart when opened. Draw on open, because Plotly needs a visible box to size the plot. A citation link or a #chart link to a folded chart opens the fold and scrolls to it.
- **Files:** `app/src/lib/pages.ts`, `app/src/components/PageParts.tsx` (where placed charts render), `app/src/components/Chart.tsx`, `app/src/lib/useAnchorScroll.ts`, `app/src/styles.css`, `app/scripts/test-render.mjs` (open the folds before "every placed chart is drawn").
- **Content change needed:** no. The paragraphs that discuss these charts stay as they are.
- **Rubric check:** every question keeps its main charts in view. 3.2 keeps the goods and services balance charts, 3.3 and 3.6 the structure and shift charts, 3.7 the coefficients, scatter, residuals and predicted charts, 5.2 `s5-participation-sen-civ` and `s5-rank-table`, 6.1 `s6-inflows-gdp` and `s6-rank-table`, 6.2 `s6-stock-by-source`. Cayden can take any chart off the list at the D-MERGE gate.
- **Effect:** /trade 13 percent shorter, /fdi 12 percent, /value-chains 7 percent, before item 1.
- **Risk: medium.** Lazy drawing, anchor opening and the test change are the moving parts.

### 7. Quieter chart citations in the text

- **Reader impact: high. Grade impact: medium.** There are 915 file-like ids in running text, up to 12 in one paragraph. Every page reads like code.
- **Cayden's idea:** no.
- **What to change (no content change).** Style each citation link as a quiet reference: a little smaller (about 0.85 em), muted color, no underline until hover or focus, and a tooltip and accessible name "Go to the chart: <chart title>". Keep the id as the visible text, so the sentence "The chart id in parentheses after a claim points to the figure that shows it" stays true. The muted color must keep at least 4.5 to 1 contrast (for example `--ink-3` on the page background).
- **Optional upgrade (needs a content change).** Show figure numbers instead of ids, such as "(Fig. 3.4)", with "Figure 3.4" by each card title. That reads like an economics paper and saves about 7,800 characters of text across the site. But the sentence about chart ids appears in `content/home.md`, `s3.md`, `s4.md`, `s5.md`, `s6.md`, `s9.md` and `gravity.md` (plus the Methods page, which is app text), so those writers must change it first. The test's `wrongRefs` reads the link text as the id, so add a `data-chart-id` attribute and point the test at it.
- **Files:** `app/src/lib/chartRefs.ts` (link properties), `app/src/components/ChartRef.tsx`, `app/src/styles.css` (`.chart-ref`).
- **Risk: low** for the restyle (the link text does not change). Medium for figure numbers.

### 8. Phone layout: tables, tap targets and a shorter first screen

- **Reader impact: high on phones. Grade impact: medium.** The grader checks both sizes, and Ramondo may open the link on a phone.
- **Cayden's idea:** yes, "better phone layout, tap targets and table handling".
- **What to change.**
  - **Tables.** Freeze the first column of any table that scrolls sideways, so the row label stays in view. For text tables with five columns or fewer and a long text column (for example `s7-restrictions`, `s7-sez-regime`, `s9-timeline`, `s9-what-to-watch`), show each row as a stacked block on phones: the first cell in bold, then "Column: value" lines. Keep the scroll hint for wide number tables.
  - **Tap targets.** Give summaries, chips and buttons at least 44 px on touch screens (`pointer: coarse`). The "Show N more from class" toggle is 22 px tall today, under the 24 px target size in WCAG 2.2 (it can pass only through the spacing exception). The table toggle is 32 px, chips and buttons 36 px.
  - **First screen.** On phones, fold "On this page" to one line ("On this page: 8 parts"), or let item 4's bar replace it. Show only the first From class entry, with the rest under its existing "Show more" toggle. That brings the first question heading up by about 500 to 700 px.
  - **Heatmap.** Cell labels in `s4-rca-heatmap` are 8 px on a phone. Draw them at 10 px or more, or hide cell text under 640 px and rely on color, the tooltip and the table view. Never round or change the values.
- **Files:** `app/src/styles.css`, `app/src/components/TableScroll.tsx`, `app/src/components/DataTable.tsx`, `app/src/components/FromClass.tsx`, `app/src/components/PageParts.tsx` (PageToc), `app/src/lib/figure.ts` (heatmap text size on narrow screens).
- **Content change needed:** no.
- **Risk: low to medium.** The From class test counts every list item, which stays in the page inside a details element. Re-run the phone overflow checks for pages 2 and 4.

### 9. Pending clearance as one banner plus small badges

- **Reader impact: medium. Grade impact: medium.** The grader: "it reads as a page that is not finished. One banner per section ... would say the same thing once."
- **Cayden's idea:** no.
- **What to change.**
  - At the top of each page with pending items (/trade-policy, /trade, /macro, home, and /gravity after item 3), one short banner in plain words. Build it from the pending codes of the charts on that page, because they differ: the official texts on /trade-policy (G1.9), the distances on /trade (G1.8), the poverty line on /macro (G1.6), and both the distances and the poverty line on home. `lib/pending.ts` already has plain text for each code. Example for /trade-policy: "Some dated facts on this page come from official sources our professor has not cleared yet. Each one is marked pending clearance. The Methods page lists the fallback for each."
  - On cards, keep the pending line visible, styled as one compact badge row.
  - In running text, show the exact phrase "(pending clearance)" as the same small badge. The words do not change.
- **Files:** `app/src/components/Chart.tsx`, `app/src/lib/pending.ts`, `app/src/lib/pageText.ts` (a remark step that styles the phrase), `app/src/pages/SectionPage.tsx` and `app/src/pages/HomePage.tsx` (banner), `app/src/styles.css`.
- **Content change needed:** only to cut the count. Of the 36 mentions on /trade-policy, 12 are in page text, 10 in table cells, 3 in takeaways and 1 in a note. Only 10 are the card lines the app draws. DECISIONS.md G1.9 asks for a label on every such fact, so only the section 7 owner can merge labels, and only if that rule allows.
- **Risk: low.** Every G1.6, G1.8 and G1.9 note stays visible.

### 10. Prompt Log: the review first, the log folded

- **Reader impact: low to medium. Grade impact: medium.** The grader's question 13 says the first thing she sees is the repeated queue prompt, and the AI review is what she grades for G6.
- **Cayden's idea:** no.
- **What to change.**
  - Order the page as: How we check AI output, AI checks, Prompts in other AI tools, then the prompt log.
  - In the log, fold each day by default (the heading shows the date and the count). Turn on "Hide word-for-word repeats" by default, with a clear switch to show all 263 entries. The full file stays downloadable, and search still covers everything.
- **Files:** `app/src/pages/PromptLogPage.tsx`, `app/src/pages/promptlog/PromptLogBrowser.tsx`, `app/src/pages/docPages.css`.
- **Content change needed:** no. **But** the reorder only helps once `AI-CHECKS.md` has entries, and only Cayden can write them. If it is still empty at the D-MERGE gate, ship the folded log and leave the order as it is.
- **Effect:** the page goes from 26,957 px to roughly 4,000 px at 1440.
- **Risk: low.** The test only needs `#ai-checks .doc-body h3` to contain "AI Checks". Keep the section ids.

## Ideas I would not do, and why

- **Takeaway-first cards (the takeaway above the plot).** The paragraph above each placed chart already states the finding, so a takeaway above the plot repeats it right away. On a phone it pushes every plot down by about 200 px (the median takeaway is 301 characters). It also breaks the "takeaway right under the chart" rule in `app/README.md` and the render test's takeaway check. Item 1 gets the same benefit a better way: with the footer folded, the takeaway is the last visible line under the plot, so the card ends on its point.
- **Scroll-story on the case study.** A sticky chart beside scrolling text needs a second column. At 1440 the page column is 900 px beside a 250 px navigation, so there is no room without a new layout. It also makes a page longer (the grader wants shorter), it is fragile with Plotly resizing, and on phones it falls back to the flow we have now. The case study text is not written as steps either. Item 4 gives the step-by-step feel without moving any chart.
- **Key findings boxes built from `analysis/<section>/takeaways.md`, as written.** Not now. For s2, s6 and s7, `write_text.py` writes `takeaways.md` but not the page text, and gravity has no `write_text.py`, so those files can drift from the page. No wave 5 checker read them as reader text. The 7.2 answer repeats a loose sentence (see below). The s7 answers run 60 to 80 words each, so a box would add over 1,000 px on a phone. Item 2 and its option 2b give the answers at the top using checked text only. If the content owners confirm the bold answers, a per-section box can reuse item 2's component later.
- **Folding rows of long tables.** Most long tables are the answer: `s7-agreements` (7.2), `s7-bits-table` (7.5, "which partners"), `s1-facts-table` (1.1), `s2-index-ranks` (2.7), `s5-wb-sectors-table` (5.4), `s9-timeline` (9.1), `s9-what-to-watch` (9.2). Folding their rows would hide part of an answer. Only fold whole cross-check charts (item 6).
- **Reordering the home text.** It needs the first line of `content/home.md` to change. Item 5 does the job without it.

## Smaller fixes, not in the top 10

- **Rank line.** It repeats the rank sentence that is already in most takeaways. Inside item 1, consider a compact two-part chip row ("107th of 172 worldwide. 18th of 42 in Sub-Saharan Africa. 2024, 1 = most open.") instead of a full sentence. Same words, less weight. It saves under 1 percent of height, so it is a clarity change only.
- **All charts page.** It lists files in file-name order. Order it by place on the page and add a "Question" column from `rubric_rows`.
- **The 11 px file line.** The chart file line under each card is the only 11 px text on section pages. It moves into the fold in item 1.
- **Peer group labels and "Previous" or "Next"** are 12 px. Raise them to 13 px.

## Content issues found while auditing (for their owners, not for D-BUILD)

- **Section 7 wording conflict (candidate AI check in `reviews/ai-checks/D-AUDIT.md`).** `content/s7.md` line 35 says "Senegal trades under 3 agreements in force", with the AfCFTA as the third. Line 43 says Senegal "does not yet trade under AfCFTA preferences (pending clearance)", and 7.3 says the same. The approved fallback (the WTO lists Senegal as a party) supports "is a party to 3 agreements in force". The 7.2 row of `analysis/s7/takeaways.md` has the same loose sentence.
- **Gravity split dependency.** Two sentences in `content/s3.md` (lines 3 and 123), see item 3.
- **Figure-number dependency.** The "chart id in parentheses" sentence in seven content files, see item 7.
- **The quarter cut on /trade-policy and /case-study.** The app alone takes /trade-policy 11 percent shorter at 1440 (17 percent at 390) and /case-study 16 percent (23 percent at 390). The rest has to come from the text. These pages have the most words (4,964 and 4,873) and the longest paragraphs: /case-study has 13 paragraphs over 150 words, up to 281. This is for the fix agents now trimming sections 3, 7 and 9.
- **File paths in a chart note.** The note on `s1-facts-table` quotes repository paths (`research/profile-brief.md`, `t16_brief_evidence.csv`, `scripts/t16_profile_data.py`, `config/peers.json`). Owner: the section 1 analyst. It is less visible once item 1 folds notes.

## Suggested build order for D-BUILD

1. Item 1 (chart card). It is the base the other items sit on and gives most of the length cut.
2. Item 8 (phone), item 7 (citation restyle) and item 9 (pending badges). These are small and use CSS and the components touched in item 1.
3. Item 4 (sticky navigation), then item 2 (Answers by question with 2b), which shares its outline code.
4. Item 5 (home), then item 10 (Prompt Log folding, and the reorder only if `AI-CHECKS.md` has entries).
5. Item 6 (cross-check folds).
6. Item 3 (gravity page) last, behind a switch in `lib/pages.ts`, and switched on only once `content/s3.md` lines 3 and 123 are reworded.

## Checks D-BUILD must keep green

- `npm run build` (runs the chart validator first) and `npm run test:render`, plus `check_content` and the rule that every rubric answer still renders.
- Render test points these items touch:
  - The takeaway must come after the plot or table (`takeawayAfterBody`). Items 1 and 6 keep it.
  - Units, note, sources (every one linked and dated), takeaway and rank are read by class with textContent (`labelProblems`). Item 1 must keep those classes on the folded elements, and must not reuse `.chart-sources` for the short visible source line.
  - Citation links: the test reads the link text as the chart id (`wrongRefs`). The item 7 restyle keeps it. Figure numbers need a `data-chart-id` attribute and a test update.
  - "On this page" must list every h2 in order with working targets, and the From class box must sit after the opening text with all its entries (items 2b, 4 and 8).
  - Home: the order of the h2 and h3 headings, three prose tables, the section cards, and no "On this page" or From class box (item 5).
  - Prompt Log: `#ai-checks .doc-body h3` contains "AI Checks" (item 10).
  - /trade#gravity lands on the gravity heading (item 3 changes this check to the new page and a redirect).
  - Phone: the menu stays hidden until opened, and pages 2 and 4 do not scroll sideways (item 8).
- No em dashes or semicolons in any new app text, no internal ids (D11), and pending clearance notes visible on every card that has one.
- After the build, re-run `reviews/design/scratch/shoot_audit.mjs` against the new `dist` (with `--force`, and the DIST path pointed at the worktree build) to compare page heights with the table above.
