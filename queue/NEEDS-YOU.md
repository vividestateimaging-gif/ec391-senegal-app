# Needs you (updated Thu Nov 19, 18:45)

Nothing is blocked on you. This round wired the last pages (sections 3 to 6, gravity and home), so every page of the site now renders with its charts and its From class box. It also fixed the AfCFTA sentence in section 7. The section 2 fix was cut off when your Mac went to sleep, and it runs again next round.

## New this round (reply in `inbox/` only if you want a change)
- **The Mac went to sleep during the round.** That stopped the section 2 agent before it wrote anything. Keep the Mac awake while the queue runs, for example by starting the queue with `caffeinate -i queue/run_queue.sh`, or by adding `caffeinate -i` inside the script.
- **Checkers now wait for the open fixes.** I made the three Wave 5 checkers (T5.1 to T5.3) wait for the five open fix tasks (F-20261118-2, -4, -5, -6, -7). Otherwise next round would have checked chart text that is about to change and used up one of the three fix rounds. Say "undo the checker wait" if you want the original order.
- **Four design changes on the site to confirm.** The RCA heatmap color bar now runs from 0 to 5 with gray at 1, since RCA can't go below 0. The gravity heading now comes from the page text. "The sources disagree" on the value chains page shows as a box. Wide tables on phones show a soft shadow where they scroll. Say so if you want any of them back.
- **Next round:** the Vercel deploy (T4.4). If the Vercel command line tool is not logged in on this Mac, it will come back here with the exact step.

## When you have time
- **Write "Our take" on the AI-check candidates.** This is the only thing holding rubric row G6 ("analyze AI output critically"). Only your words can go in `AI-CHECKS.md`. Use Part 3 of `reviews/gate2-review.md` (94 candidates), plus 25 newer ones in `reviews/ai-checks/`: `T3.4.md` (5), `T4.1a.md` (3), `T4.3.md` (1), `T3.5.md` (4), `T4.2.md` (6), `F-20261118-1.md` (2), `F-20261118-3.md` (1), `T4.1.md` (3). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Repository access for Ramondo.** The Methods page and every chart link to https://github.com/vividestateimaging-gif/ec391-senegal-app, which is private. Before you submit, either make it public or give her access, or those links won't open for her.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send". If it was never sent, it is in `approvals/`.

## Small choices (reply in `inbox/` only if you want a change)
- **Folded country picker.** The picker starts folded on desktop as well as phones. Say "unfold the picker on desktop" if you want it open by default.
- **Section 1 political system.** The facts table says "multi-party democracy since 1976". Say so if that goes further than you want.
- **Fable or Opus for two fix tasks.** The queue's rules give Fable to F-20261118-4 (section 9 chart text) and F-20261118-5 (sections 3, 4, 5 and gravity chart text). Say "use Opus for F-4 and F-5" to save Fable for the review window.
- **Approval prompts in queue rounds.** Nobody can answer a permission prompt during a queue round, so some commands get denied. This round my rerun of the section 7 build was denied, so its "same output twice" check rests on the agent's own two runs. Allowing `.venv/bin/python` scripts in `.claude/settings.json` would stop this.
- **Your name on the queue's prompts.** Setting `EC391_AUTHOR` in `queue/run_queue.sh` would label the queue's start command as the queue's, not yours.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. Section 7 could then name the investor and the sector: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
