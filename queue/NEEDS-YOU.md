# Needs you (updated Tue Nov 24, 23:00)

**Live site: https://ec391-senegal-app.vercel.app** All open fix tasks are done. The three checkers (numbers, claims, grader) run next round.

## Do this first
- **Redeploy the site.** Thanks for the Vercel note. The newest commit (f2bf556) is now authored as ckhullar@bu.edu. My first deploy this round started before I saw your note. It ran 8 minutes with no output and I stopped it. My second try, after the commit, was blocked by the approval check, and nobody can approve during a round. So I didn't retry. In Terminal, from the repo folder, run `vercel deploy --prod --yes`. If it prints an error, paste it into an inbox note. The live site still shows the old text from sections 2, 3, 4, 5, 7, 9 and gravity (for example "9 of 12" in section 2). The checkers will read the live site next round, so this matters before then.

## New this round (reply in `inbox/` only if you want a change)
- **Internal codes are gone from every chart and takeaways file.** The checker now finds none anywhere on the site.
- **Two small numbers were wrong and are fixed.** The 2024 gap between the two trade sources was typed as 7.1% but computes to 7.0%. Chemicals were labelled "downstream" on a third decimal the charts don't show, and are now "in the middle".
- **Section 4 now says phosphoric acid is 73% of chemical exports.** It used to say "almost all".
- **The section 4 heatmap now opens on 2023**, which matches its text.
- **New small fix, F-20261124-2.** A few gravity and section 4 notes still type numbers instead of computing them (they match the code, but break rule 1). Section 2 still says the institutions lecture hasn't been taught. This runs after the checkers, in the fix loop, so it doesn't hold them up.
- **Gravity takeaways were edited by hand.** No script writes that file, so the agent edited it directly. I read the diff and no number changed.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). They come from her messages, not recordings. Details are in `reviews/wave6/T6.0.md`.
- **Write "Our take" on the AI-check candidates.** This is the only thing holding rubric row G6. Use Part 3 of `reviews/gate2-review.md` (94 candidates), plus 42 newer ones in `reviews/ai-checks/`: `T3.4.md` (5), `T4.1a.md` (3), `T4.3.md` (1), `T3.5.md` (4), `T4.2.md` (6), `T4.1.md` (3), `F-20261118-1.md` (2), `F-20261118-2.md` (3), `F-20261118-3.md` (1), `F-20261118-4.md` (3), `F-20261118-5.md` (5), `F-20261118-6.md` (1), `F-20261118-7.md` (2), `F-20261124-1.md` (2), `T6.0.md` (1). Paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Before you submit, make it public or give her access.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send". If it was never sent, it is in `approvals/`.
- **Four design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables on phones show a scroll shadow.

## Small choices (reply in `inbox/` only if you want a change)
- **Approval prompts in queue rounds.** Nobody can answer a permission prompt during a round. This round that blocked the deploy and one queue edit (redone another way). Allowing `vercel deploy` and `.venv/bin/python` scripts in `.claude/settings.json` would help.
- **Let agents read her PDF decks.** Running `brew install poppler` once would let the next class links refresh read the slides.
- **One more class links refresh after Dec 1.** Say "refresh class links after Dec 1" to queue it.
- **"Same output twice" for facts files.** Should the repeat-run checks cover the facts files too, not only the charts?
- **Folded country picker.** It starts folded on desktop too. Say "unfold the picker on desktop" to change it.
- **Section 1 political system.** The facts table says "multi-party democracy since 1976". Say so if that goes further than you want.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
