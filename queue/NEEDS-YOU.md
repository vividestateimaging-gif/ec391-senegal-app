# Needs you (updated Wed Nov 25, 17:36)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 1 of 3 is nearly done. 8 of its 12 fix tasks are done. Next round runs the section 6 FDI by sector fix and the Methods page punctuation fix. Then the three checkers run again.

## Do this first
- **Redeploy the site.** The live site is still the Nov 21 build. Since then sections 2, 3, 4, 7, 9, gravity and the home page changed, and tables no longer get cut off. In Terminal, from the repo folder, run `vercel deploy --prod --yes`. If it prints an error, paste it into an inbox note.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%, and only its builder may change it. It needs `pdftotext`, which agents may not install. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`, and `git diff data/clean/policy_case_facts.csv` should show only the `waemu_rules_of_origin` row. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note. An agent then rebuilds section 7 and fixes the manifest row.
  This also lets agents read Ramondo's PDF decks for the next class links refresh.

## New this round, worth a look (no action needed)
- **FDI by sector (section 6).** No source publishes Senegal's FDI stock by sector. The data pull found two useful things instead. First, a WAEMU-wide stock by sector for 2021 to 2023 (2024 repeats 2023 word for word in BCEAO's report, so it is flagged). Second, the 2024 Senegal chart has 8 sectors, not 6, and they are intercompany loans, not all FDI. So the current section 6 sector chart uses the wrong total. The next round fixes it.
- **Section 7.** The origin rule is now 30% (the 2017 WTO review), with the 1994 treaty's 40% kept as history. Guinea-Bissau shows as a plain member. The treaty count is 8 of 10 through a bloc, now including the 2002 US-WAEMU TIFA. The grader thought the 2017 WTO review counted zone firms. It doesn't, and the page now says so.
- **HIPC debt relief** is dated April 2004 (IMF press release), not March, which was the date of the staff paper.
- **Home page ranks** updated to the fixed sections 4 and 9. The "What it means" cells in the index table are shorter and the table fits on a laptop.
- **Tables** on every page now wrap or show "Scroll sideways to see the whole table." with a fade on the edge.

## Decisions for you (reply in `inbox/`)
- **FDI motive grouping (D8).** The approved grouping covers six BCEAO sector names. Fishing and services are new. Until you say otherwise they show as "not assigned to a motive". Say which motive each belongs to if you want them grouped.
- **Scroll shadow design change.** The faint scroll shadow you hadn't confirmed is replaced by the hint line and edge fades. Say so if you want it different.

## Only you can do these (they hold grade points)
- **Write "Our take" on the AI-check candidates.** This is the whole of rubric row G6, and the grader marks the site down because the page says "No entries yet". This round added 16 more: `F-20261125-2.md` (3), `F-20261125-4.md` (6), `F-20261125-5.md` (2), `F-20261125-6.md` (1) and `F-20261125-7.md` (4), all in `reviews/ai-checks/`, on top of the earlier ones and Part 3 of `reviews/gate2-review.md`. Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. That removes 37 "(pending clearance)" tags (about +1.5).
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O (from https://www.bceao.int/node/8364). If it still opens in your browser, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note. It may add a 2023 sector split.

## Checker results from the last check (still the latest)
- **Numbers (`reviews/verify-report.md`).** 185 of 21,858 numbers didn't match, all from three ranking bugs. All three are now fixed (sections 3, 4 and 9, and the home page).
- **Claims (`reviews/claims-report.md`).** 3 wrong claims and 1 against D17(c). All four are now fixed on the site.
- **Grade (`reviews/grade-report.md`).** 88 out of 100 on the part the grader can see. The target is 90. The checkers run again after the next round.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Three design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box.
- **Shorter pages.** The grader says sections 3, 7 and 9 and the long chart notes could lose about a quarter. Say "trim pages" to queue it.
- **Section 1 political detail.** The grader would like more than one sentence. G1.10 keeps it strict. Say so if you want to loosen it.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round shell commands with variables or loops were blocked again. Allowing `vercel deploy`, `git status` and `.venv/bin/python` scripts in `.claude/settings.json` would help.
- **Two preview servers** (ports 4191 and 4196) were started by agents and stop on their own within the hour. Close them by hand if a port is busy.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
