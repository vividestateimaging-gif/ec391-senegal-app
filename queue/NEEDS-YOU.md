# Needs you (updated Wed Nov 25)

**Live site: https://ec391-senegal-app.vercel.app** The three checkers are done. Fix round 1 of 3 is queued and runs from next round.

## Do this first
- **Redeploy the site.** The live site is still the Nov 21 build. 47 data files differ from the repo (for example "9 of 12" in section 2). In Terminal, from the repo folder, run `vercel deploy --prod --yes`. If it prints an error, paste it into an inbox note. Rounds can't deploy, because nobody can approve the prompt.

## Checker results, ready to read
- **Numbers (`reviews/verify-report.md`).** 21,858 numbers checked and 185 don't match. All 185 come from three ranking bugs. Some world ranks count places that aren't World Bank economies (Anguilla, Taiwan and others), and section 9 drops Kosovo and West Bank and Gaza. Example: home says capital per worker ranks 147 of 175, but the right figure is 145 of 173. Headline numbers match the original sites, and Africa ranks are all right.
- **Claims (`reviews/claims-report.md`).** 129 claims checked and 3 are wrong. The WAEMU origin rule should be 30%, not 40%. The IMF oil revenue line leaves out the 3% peak. HIPC completion was April 2004, not March. Also, Guinea-Bissau's suspension is on the section 7 page, which goes against D17(c).
- **Grade (`reviews/grade-report.md`).** 88 out of 100 on the part the grader can see. The target is 90.

## What fix round 1 does (no action needed)
- F-20261124-2, F-20261125-1 to -4 and -6 fix the three ranking bugs and the wrong claims, and correct the home page numbers.
- F-20261125-5 stops wide tables getting cut off.
- F-20261125-7 and -8 try to add FDI stock by sector from BCEAO or OECD. That's the grader's biggest point (about +2).
- The section 9 fiscal chart gets a GDP footnote. I didn't widen D2. Say so if you'd rather widen it.
- Guinea-Bissau's suspension comes off the page as D17(c) says. Say so if you'd rather keep it and change D17(c).

## Only you can do these (they hold grade points)
- **Write "Our take" on the AI-check candidates.** This is the whole of rubric row G6, and the grader marks the site down because the page says "No entries yet". Use Part 3 of `reviews/gate2-review.md`, plus everything in `reviews/ai-checks/`. That now includes `T5.1.md` (7), `T5.2.md` (4) and `T5.3.md` (1). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. That removes 37 "(pending clearance)" tags (about +1.5).
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Four design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables on phones show a scroll shadow.

## Small choices (reply in `inbox/` only if you want a change)
- **Shorter pages.** The grader says sections 3, 7 and 9 and the long chart notes could lose about a quarter. Say "trim pages" to queue it. I left it out because cutting text risks dropping rubric answers.
- **Section 1 political detail.** The grader would like more than one sentence. G1.10 keeps it strict. Say so if you want to loosen it.
- **A stray dev server** (`vite` on port 5173) was running during the checks. Stop it if it isn't yours.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. Allowing `vercel deploy`, `git status` and `.venv/bin/python` scripts in `.claude/settings.json` would help.
- **Let agents read her PDF decks.** Running `brew install poppler` once would help the next class links refresh.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
