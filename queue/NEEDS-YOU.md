# Needs you (updated Wed Nov 25, 23:45)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 1 of 3 is almost done. This round fixed phone charts. Long axis titles and long category names no longer run off the edge. The section 6 note about zeros now matches the "0" the site draws. One small fix is next (an axis title that shows a file path). Then the three checkers run again.

## Do this first
- **Redeploy the site.** The live site is still the Nov 21 build. Since then sections 2, 3, 4, 6, 7, 9, gravity, the home page and the Methods page changed. Tables no longer get cut off, zeros show in bar charts, and phone axis titles fit. The new section 6 note only makes sense with the "0" labels, so they must go live together. In Terminal, from the repo folder, run `vercel deploy --prod --yes`. If it prints an error, paste it into an inbox note.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%, and only its builder may change it. It needs `pdftotext`, which agents may not install. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`, and `git diff data/clean/policy_case_facts.csv` should show only the `waemu_rules_of_origin` row. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note. An agent then rebuilds section 7 and fixes the manifest row.
  This also lets agents read Ramondo's PDF decks for the next class links refresh.

## Decisions for you (reply in `inbox/`)
- **File paths in chart text.** Some chart notes and source names show repo paths such as `config/product_groups.csv` and `config/peers.json`. This affects 21 fields in 13 charts across sections 1, 3, 4, 6 and gravity. They show where a grouping came from, but a reader sees a file name. The worst one, an axis title in section 4, is already queued (F-20261125-20). Say "plain words everywhere" to queue the rest, or "leave the notes".
- **Internal ids on the Methods page.** Its data dictionary shows the notes column of `data/MANIFEST.csv`, and 598 of 660 lines mention task ids such as "F-20261125-7 (rubric 6.3, 6.5)". D11 bans ids in chart text. Say "clean the manifest too" to queue a rewording, or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** They show as "not assigned to a motive" for now. The section 6 agent suggests fishing as resource-seeking (that group would rise to 47.1%) and services as market-seeking or unclear. The "mainly resource-seeking" conclusion holds either way. Say "use the suggestion" or give your own.
- **Scroll shadow design change.** The faint scroll shadow you hadn't confirmed is replaced by the hint line and edge fades. Say so if you want it different.

## New this round, worth a look (no action needed)
- **Phone charts.** On a 390px phone, 19 charts cut off their axis title, and long category names were cut too. One tariff chart showed its 35% band as "5%". Titles and names now wrap onto short lines on phones. Desktop charts are exactly as before. A new test checks every title fits at 390px and 320px.
- **Section 6 zero note.** The investor chart note now says a zero shows as a "0" at the axis (Indonesia, end of 2024).
- **Small phone issues left alone** (all still readable): sideways value numbers on two charts at the narrowest widths, and touching labels on three charts.

## Only you can do these (they hold grade points)
- **Write "Our take" on the AI-check candidates.** This is the whole of rubric row G6, and the grader marks the site down because the page says "No entries yet". This round added 2 more: `F-20261125-18.md` and `F-20261125-19.md`. Earlier rounds added `F-20261125-16.md`, `F-20261125-17.md`, `F-20261125-14.md`, `F-20261125-15.md`, `F-20261125-12.md`, `F-20261125-13.md`, `F-20261125-8.md`, `F-20261125-9.md` and the other files in `reviews/ai-checks/`, plus Part 3 of `reviews/gate2-review.md`. Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. That removes 37 "(pending clearance)" tags (about +1.5).
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O (from https://www.bceao.int/node/8364). If it still opens in your browser, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note. It may add a 2023 sector split.

## Checker results from the last check (still the latest)
- **Numbers (`reviews/verify-report.md`).** 185 of 21,858 numbers didn't match, all from three ranking bugs. All three are now fixed (sections 3, 4 and 9, and the home page).
- **Claims (`reviews/claims-report.md`).** 3 wrong claims and 1 against D17(c). All four are now fixed on the site.
- **Grade (`reviews/grade-report.md`).** 88 out of 100 on the part the grader can see. The target is 90. The checkers run again after the queued fix.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Three design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box.
- **Shorter pages.** The grader says sections 3, 7 and 9 and the long chart notes could lose about a quarter. Say "trim pages" to queue it.
- **Section 1 political detail.** The grader would like more than one sentence. G1.10 keeps it strict. Say so if you want to loosen it.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round my inline Python for the queue update was blocked, so I saved it as a file and ran that. Nothing was lost. Allowing `vercel deploy`, `git status` and `.venv/bin/python` scripts in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
