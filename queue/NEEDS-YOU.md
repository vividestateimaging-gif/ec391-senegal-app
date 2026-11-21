# Needs you (updated Sat Nov 21)

**The site is live: https://ec391-senegal-app.vercel.app** It opens with no login. Two fixes also finished this round (the value chain manifest rows and the section 6 table wording).

## Do this first
- **Retry three fix tasks.** F-20261118-2 (section 2), F-20261118-4 (section 9) and F-20261118-5 (sections 3, 4, 5 and gravity) hit the two-try limit. None of them failed on the work. Every try was cut off by the usage limit or the Mac sleeping, and each one has a progress file to resume from. The three Wave 5 checkers wait on them. To restart them, drop a note in `inbox/` that says "retry F-20261118-2, F-20261118-4 and F-20261118-5". If you also want Opus instead of Fable for F-4 and F-5, add "use Opus for F-4 and F-5".

## New this round (reply in `inbox/` only if you want a change)
- **The live site does not update on its own.** Vercel could not link to the GitHub repo, because the repo is private under vividestateimaging-gif. So pushes don't redeploy. The queue runs `vercel deploy --prod` after each fix round instead. The live site still shows a few internal ids until the three fixes above run.
- **Section 6 build is now repeatable.** The F-7 agent found that one stored total changed its last decimal from run to run, and fixed it. No chart changed. It asks whether the "same output twice" checks should also cover the facts files, not only the charts.
- **"Approved source" wording.** Several chart notes on every page say "approved source". Say so if you want plain wording there site-wide.

## Still open from earlier
- **Four design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables on phones show a scroll shadow. Say so if you want any of them back.
- **Checkers wait for the open fixes.** T5.1 to T5.3 wait for F-20261118-2, -4 and -5. Say "undo the checker wait" if you want the original order.

## When you have time
- **Write "Our take" on the AI-check candidates.** This is the only thing holding rubric row G6 ("analyze AI output critically"). Only your words can go in `AI-CHECKS.md`. Use Part 3 of `reviews/gate2-review.md` (94 candidates), plus 28 newer ones in `reviews/ai-checks/`: `T3.4.md` (5), `T4.1a.md` (3), `T4.3.md` (1), `T3.5.md` (4), `T4.2.md` (6), `F-20261118-1.md` (2), `F-20261118-3.md` (1), `T4.1.md` (3), `F-20261118-6.md` (1), `F-20261118-7.md` (2). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Repository access for Ramondo.** The Methods page and every chart link to https://github.com/vividestateimaging-gif/ec391-senegal-app, which is private. Before you submit, make it public or give her access.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send". If it was never sent, it is in `approvals/`.

## Small choices (reply in `inbox/` only if you want a change)
- **Approval prompts in queue rounds.** Nobody can answer a permission prompt during a round, so some commands get denied. This round my rerun of the section 6 build was denied, so its "same output twice" check rests on the agent's three runs. Allowing `.venv/bin/python` scripts in `.claude/settings.json` would stop this.
- **Folded country picker.** It starts folded on desktop too. Say "unfold the picker on desktop" to change it.
- **Section 1 political system.** The facts table says "multi-party democracy since 1976". Say so if that goes further than you want.
- **Your name on the queue's prompts.** Setting `EC391_AUTHOR` in `queue/run_queue.sh` would label the queue's start command as the queue's, not yours.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. Section 7 could then name the investor and the sector: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
