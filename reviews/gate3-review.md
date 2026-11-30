# Gate 3 review sheet (about 30 minutes)

Written Sun Nov 29 2026, 22:00, by the orchestrator for queue task G3-REVIEW. It does not block anything. The queue keeps going while you read it.

**Live site: https://ec391-senegal-app.vercel.app** (the approved design, deployed Nov 29, 15:30)

Gate 3 in `WORKFLOW.md` is: click every page on laptop and phone, then approve the fix list. The fix list is `reviews/gate3-questions.md` (18 items). This sheet adds the page-by-page click list and a summary of what changed since Gate 2.

## How to use this sheet

1. **Part 1, click every page (about 15 minutes).** Open each link on your laptop, then on your phone. Note anything that looks wrong, is hard to read, or does not answer her question.
2. **Part 2, what changed since Gate 2 (2 minutes).** Skim it so you know what to expect.
3. **Part 3, approve the fix list (about 10 minutes).** Read `reviews/gate3-questions.md` and answer each item.
4. **Hand it back.** Put your answers and page notes in `inbox/gate3-notes.md`, for example: "Gate 3: 1 to 3 yes, 4 widen D2, 5 to 12 yes, 15 yes, 16 skip, 17 yes. Pages: trade page radar label cut off on phone." The next round turns each yes and each page note into a fix task.

## Where the site stands (round 4 re-check, Nov 29)

| Check | Target | Result |
|---|---|---|
| Numbers (T5.1) | 0 mismatches | Met. 3,591 of 3,591 match. 621 of 621 chart sources match the manifest. 15 of 15 headline numbers agree with the live sites |
| Claims (T5.2) | 0 failed | Not met. 127 of 130 supported. The 3 that fail are citation wording around correct facts (items 1 to 3 in the questions file) |
| Grade (T5.3) | 90+ on the visible 80% | Met. 72 of 80, so 90.0 of 100 |
| Chart validator | all pass | 144 of 144 |

## Part 1. Click every page

Check each page on a laptop and on a phone. For each, ask: does it load, are the charts readable, does the page answer her questions for that section, and is anything cut off or confusing?

| Page | Link | Rubric rows | Look especially at |
|---|---|---|---|
| Home | https://ec391-senegal-app.vercel.app/ | Home, generalities | The story at the top, the at-a-glance tabs, the five headline findings |
| Answers by question | https://ec391-senegal-app.vercel.app/answers | All | Does each of her questions have a clear one-line answer with a link |
| 1. Country profile | https://ec391-senegal-app.vercel.app/profile | 1.x | Facts table, timeline, HDI rank |
| 2. Macro and governance | https://ec391-senegal-app.vercel.app/macro | 2.x | Two poverty lines kept apart (G1.6), WGI ties named, B-READY pillars |
| 3. Openness and trade, plus gravity | https://ec391-senegal-app.vercel.app/trade | 3.x, gravity | OLS headline, PPML as the check (D12), the Mauritania sentence (item 3) |
| 4. Comparative advantage | https://ec391-senegal-app.vercel.app/comparative-advantage | 4.x | RCA heatmap prints "5" where the value is 109 (item 15), the radar label on laptop |
| 5. Value chains | https://ec391-senegal-app.vercel.app/value-chains | 5.x | "The sources disagree" box (G1.2) |
| 6. FDI | https://ec391-senegal-app.vercel.app/fdi | 6.x | Opens with inflows, rank rule stated (D7), 2025 point shown as preliminary (G1.4) |
| 7. Trade policy | https://ec391-senegal-app.vercel.app/trade-policy | 7.x | Bloc dates, AfCFTA wording, pending clearance badges |
| Case study | https://ec391-senegal-app.vercel.app/case-study | 9.x | Verdict first, the watch table, the D2 GDP footnotes (item 4) |
| Methods | https://ec391-senegal-app.vercel.app/methods | Generalities | Host list should mirror `SOURCES.md` (item 12). The repo link only works for Ramondo once the repo is public or shared |
| Prompt Log | https://ec391-senegal-app.vercel.app/prompt-log | AI use | Still says "No entries yet" for AI checks and other tools. Only your "Our take" words can fill it |
| All charts | https://ec391-senegal-app.vercel.app/charts | All | Every chart in one place, a quick scan for anything broken |

Phone checks the design track already made: 44 px tap targets, the parts bar on phones, tables that scroll instead of clipping. Flag anything that still breaks.

## Part 2. What changed since Gate 2 (Nov 18 to Nov 29)

- **Gate 2 decisions applied.** Election details cut (D9), "top quarter" rule (D10), no internal ids in chart text (D11, every section), tied WGI ranks named, AfCFTA "of these 15", GVC manifest rows and the tonnes label (D16).
- **Site built and deployed.** All pages wired, peer switcher and year slider, Methods and Prompt Log pages, Vercel deploy (T4.1 to T4.4). Class links refreshed after the institutions and trade policy lectures (T6.0).
- **Three fix rounds from the checkers (T5.4).** 36 fix tasks (F-20261125-1 to F-20261129-4). The main ones: world group and rank fixes in sections 3, 4 and 9. A new FDI by sector chart from BCEAO (rubric 6.3 and 6.6). IMF zeros shown as zeros. Provider pages saved behind six section 2 statements. HS4 product names read from a file, not typed from memory. ECOWAS exit dates sourced to the BCEAO chronology. Case study page leads with the verdict.
- **Design track (approved by you Nov 29, 15:26).** One chart card layout, an Answers by question page, section navigation, a phone parts bar, folded detail for long notes, pending clearance badges.
- **Still waiting on you.** One builder rerun (F-20261125-10, poppler). Its follow-up task F-20261125-11 runs once you do it.

Full detail: `git log --since=2026-11-18`, `queue/run-log.md` and `reviews/fix/`.

## Part 3. Approve the fix list

Open `reviews/gate3-questions.md`. In short:

- **Items 1 to 3** fix the three failed claims. Saying yes meets the claims target.
- **Item 4** is a rule call only you can make: "widen D2" (nothing on the site changes) or "switch to WDI GDP" (sections 6 and 9 recompute).
- **Items 5 to 12** are accurate numbers with loose wording. Small, recommended.
- **Items 13 to 18** are the grader's top fixes. 13 and 14 only you can do (Ramondo clearances, AI-check "Our take"). 15 to 18 are agent work. 17 changes page text, so it needs your yes.

## Part 4. AI-check "Our take" (the biggest open grade item you control)

`AI-CHECKS.md` still has no entries. There are 88 candidate files in `reviews/ai-checks/`. Pick 10 to 15 and write one or two sentences each in your own words: why the AI got it wrong and what it teaches. Put them in `inbox/ai-checks-our-take.md` with the file name on each. `queue/NEEDS-YOU.md` lists six good picks.
