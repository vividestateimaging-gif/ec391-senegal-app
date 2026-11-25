# Needs you (updated Tue Nov 24)

**Live site: https://ec391-senegal-app.vercel.app** Your retry note worked. Section 2 and section 9 fixes are done, and the class links are refreshed. Section 3 to 5 and gravity fixes run next round, with a new small fix for the section 7 takeaways.

## Do this first
- **Redeploy the site.** My `vercel deploy --prod` ran for 20 minutes with no output and was stopped. The live site still shows the old section 2 and 9 text (it still says "9 of 12"). In Terminal, from the repo folder, run `vercel deploy --prod` and answer any question it asks. If you'd rather wait, the next round tries again.

## New this round (reply in `inbox/` only if you want a change)
- **Confirm three new class dates.** The class links now cite institutions on Nov 10, tariffs on Nov 17, and WTO rules and non-tariff barriers on Nov 19. No November class was recorded, so these come from her Blackboard messages and slide order. Nov 19 could be Nov 24. Correct any date in an inbox note. Details are in `reviews/wave6/T6.0.md`.
- **Let agents read her PDF decks.** The class-linker could not open the lecture PDFs, because the reader tools were blocked. Running `brew install poppler` once would let the next refresh check links against the slides.
- **One more class links refresh after Dec 1.** That would pick up trade agreements, and exchange rates if that unit starts. Say "refresh class links after Dec 1" to queue it.
- **Section 2 and 7 pages could cite the new lectures.** Section 2 still says institutions were only previewed on Sep 3. Say so if you want the pages updated too.
- **Section 2 top quarter is now 7 of 12.** That is the new rank / N rule you approved. It was 9 of 12 under the old rule.
- **Section 9 now names the oil companies.** BCEAO names Woodside, MODEC and Subsea7 at Sangomar. The IMF gives the 2019 owners and shares. The page used to say no source names them, which was wrong.
- **One Gate 2 reason was wrong, the decision stands.** D2 said no approved file gives the debt and current account in money terms. BCEAO does, through 2024. The real reason is that nothing gives a 2025 amount. The chart notes now say that. Say so if you want a line added under D2 in `DECISIONS.md`.

## When you have time
- **Write "Our take" on the AI-check candidates.** This is the only thing holding rubric row G6 ("analyze AI output critically"). Only your words can go in `AI-CHECKS.md`. Use Part 3 of `reviews/gate2-review.md` (94 candidates), plus 35 newer ones in `reviews/ai-checks/`: `T3.4.md` (5), `T4.1a.md` (3), `T4.3.md` (1), `T3.5.md` (4), `T4.2.md` (6), `T4.1.md` (3), `F-20261118-1.md` (2), `F-20261118-2.md` (3), `F-20261118-3.md` (1), `F-20261118-4.md` (3), `F-20261118-6.md` (1), `F-20261118-7.md` (2), `T6.0.md` (1). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Repository access for Ramondo.** The Methods page and every chart link to https://github.com/vividestateimaging-gif/ec391-senegal-app, which is private. Before you submit, make it public or give her access.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send". If it was never sent, it is in `approvals/`.

## Still open from earlier
- **Four design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables on phones show a scroll shadow. Say so if you want any of them back.
- **Checkers wait for the open fixes.** T5.1 to T5.3 now wait for F-20261118-5 and F-20261124-1. Say "undo the checker wait" if you want the original order.
- **The live site does not update on its own.** Pushes don't redeploy, because Vercel can't link to the private repo. The queue redeploys by command after each fix round.

## Small choices (reply in `inbox/` only if you want a change)
- **Approval prompts in queue rounds.** Nobody can answer a permission prompt during a round, so some commands get denied. This round that blocked the PDF readers and one of my queue edits. Allowing `.venv/bin/python` scripts in `.claude/settings.json` would help.
- **"Same output twice" for facts files.** The section 6 agent asked whether the repeat-run checks should cover the facts files too, not only the charts.
- **"Approved source" wording.** Several chart notes say "approved source". Say so if you want plainer wording site-wide.
- **Folded country picker.** It starts folded on desktop too. Say "unfold the picker on desktop" to change it.
- **Section 1 political system.** The facts table says "multi-party democracy since 1976". Say so if that goes further than you want.
- **Your name on the queue's prompts.** Setting `EC391_AUTHOR` in `queue/run_queue.sh` would label the queue's start command as the queue's, not yours.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. Section 7 could then name the investor and the sector: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
