# Needs you (updated Wed Nov 25, 12:30)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 1 of 3 is under way. 3 of its 9 fix tasks are done (sections 3 and 9, gravity, and section 2 chart notes). The next round runs the section 4, section 7 and table fixes.

## Do this first
- **Redeploy the site.** The live site is still the Nov 21 build. This round changed 25 more chart files (the section 3, 9 and gravity ranks and notes). In Terminal, from the repo folder, run `vercel deploy --prod --yes`. If it prints an error, paste it into an inbox note. Rounds can't deploy, because nobody can approve the prompt.

## New this round, worth a look (no action needed)
- **Section 9 IMF oil revenue.** The claim checker said the IMF's 0.5% to 1.6% were the "first three production years". The IMF table shows 0.5% in 2022, 0.9% in 2023 and 1.6% as the average for 2024 to 2040. The page now follows the table and adds the IMF's 3% peak in 2030 and its 1.5% average over 25 years. The checker's misreading is logged as an AI-check candidate.
- **Gravity page correction.** A chart note said 2024 was "the first year of crude oil exports". BACI shows Senegal exported some crude in 19 of the 21 years before. The note now says 2024 is when crude exports took off.
- **Section 9 verdict heading** now reads "The verdict so far: no Dutch disease visible yet, with the CFA peg twist".

## Only you can do these (they hold grade points)
- **Write "Our take" on the AI-check candidates.** This is the whole of rubric row G6, and the grader marks the site down because the page says "No entries yet". Use Part 3 of `reviews/gate2-review.md`, plus everything in `reviews/ai-checks/`. This round added 14 more: `F-20261124-2.md` (5), `F-20261125-1.md` (5) and `F-20261125-3.md` (4). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. That removes 37 "(pending clearance)" tags (about +1.5).
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".

## Checker results from the last check (still the latest)
- **Numbers (`reviews/verify-report.md`).** 185 of 21,858 numbers don't match, all from three ranking bugs. Sections 3 and 9 are now fixed. Section 4 is next.
- **Claims (`reviews/claims-report.md`).** 3 claims are wrong and 1 goes against D17(c). The IMF revenue one is fixed. The other three are in the section 7 and section 1 fix, which runs next round.
- **Grade (`reviews/grade-report.md`).** 88 out of 100 on the part the grader can see. The target is 90.

## Choices I made (reply in `inbox/` only if you want a change)
- The section 9 fiscal chart got a GDP footnote. I didn't widen D2.
- Guinea-Bissau's suspension comes off the section 7 page, as D17(c) says.
- Mauritania's ECOWAS exit year (2000) is only in a raw file, so the gravity note now says "had withdrawn before 2003". Say so if you want a data pull to bring the year back.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Four design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables on phones show a scroll shadow.
- **Shorter pages.** The grader says sections 3, 7 and 9 and the long chart notes could lose about a quarter. Say "trim pages" to queue it.
- **Section 1 political detail.** The grader would like more than one sentence. G1.10 keeps it strict. Say so if you want to loosen it.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round a chained check command was blocked again, and agents found `.venv/bin/python` with a full path and subprocess wrappers blocked. Allowing `vercel deploy`, `git status` and `.venv/bin/python` scripts in `.claude/settings.json` would help.
- **Let agents read her PDF decks.** Running `brew install poppler` once would help the next class links refresh.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
