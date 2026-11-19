# Needs you (updated Wed Nov 18, 21:25)

Nothing is blocked on you. This round wrote the home page, finished the country picker and year slider, and removed the election details from section 1. Next round wires the remaining pages (sections 3 to 6, gravity, home) and starts the Gate 2 chart text fixes.

## New this round (reply in `inbox/` only if you want a change)
- **Folded country picker.** The picker now starts folded on desktop as well as phones. Open, it takes about 300px above each chart, and the macro page has 13 of them. The folded line still names the countries shown. Say "unfold the picker on desktop" if you want it open by default.
- **Section 1 political system.** The facts table now says Senegal is a republic under the January 2001 constitution, with a President and a government led by a Prime Minister, no military coup, and multi-party democracy since 1976. It names the president and nothing about elections. Say so if "multi-party democracy since 1976" goes further than you want.

## When you have time
- **Write "Our take" on the AI-check candidates.** This is the only thing holding rubric row G6 ("analyze AI output critically"). Only your words can go in `AI-CHECKS.md`. Use Part 3 of `reviews/gate2-review.md` (94 candidates), plus 21 newer ones in `reviews/ai-checks/`: `T3.4.md` (5), `T4.1a.md` (3), `T4.3.md` (1), `T3.5.md` (4), `T4.2.md` (6), `F-20261118-1.md` (2). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Repository access for Ramondo.** The Methods page and every chart link to https://github.com/vividestateimaging-gif/ec391-senegal-app, which is private. Before you submit, either make it public or give her access, or those links won't open for her.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send". If it was never sent, it is in `approvals/`.

## Small choices (reply in `inbox/` only if you want a change)
- **Fable or Opus for two fix tasks.** The queue's rules give Fable to F-20261118-4 (section 9 chart text) and F-20261118-5 (sections 3, 4, 5 and gravity chart text). Both are small wording fixes. Say "use Opus for F-4 and F-5" to save Fable for the review window.
- **Your name on the queue's prompts.** Most "human" prompts in the log are the queue's own start command. Setting `EC391_AUTHOR` in `queue/run_queue.sh` would label them as the queue's.
- **Approval prompts in queue rounds.** Nobody can answer a permission prompt during a queue round, so some commands get denied. This round, the home page writer could not run its two checks (I ran them, both pass) and my own rerun of the section 1 build was denied. Allowing `.venv/bin/python` scripts in `.claude/settings.json` would stop this.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. Section 7 could then name the investor and the sector: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
