# Needs you (updated Mon Nov 9, 12:48)

Nothing is blocked on you. The pages for sections 1, 2, 7 and 9 are written and checked. Next round writes the pages for sections 3 to 6 and gravity.

## Ready to read now
- **Your Gate 2 sheet: `reviews/gate2-review.md`** (for Fri Nov 13, about 1 hour). It has 18 decisions, each with our recommendation, all 45 takeaways and all 94 AI-check candidates. Every item has a line for your answer. Every Gate 2 item from earlier rounds is in its Part 1.
- To hand it back, save a filled-in copy as `inbox/gate2-notes.md` (or paste only your answers there) and restart the queue. Don't write in the sheet itself, because the queue rebuilds it.
- The rubric row "analyze AI output critically" stays open until your "Our take" goes in. Only your words can go there.

## New this round
- **New decision D17 in the sheet.** Four small things the page writers found: a tied regional rank in section 2, three lecture mentions filed under other sections, Guinea-Bissau's ECOWAS suspension (on a chart but left out of the page text), and an AfCFTA sentence that needs "of these 15" in its chart.
- **Your D9 and D10 answers are easy to apply.** The section 1 page follows G1.10 strictly, and the looser wording is ready to paste. The same goes for the "top quarter" rule on the section 2 page.
- **Fixed this round.** Section 9 called the 111.0% debt figure "the 2025 audit", while section 1 gives 99.7% for the Court of Auditors' audit. Section 9 now explains they are two steps: the audit report, then an outside audit firm's reconciliation. No number changed.
- **Optional, the prompt log.** The hook that writes `prompt-log/PROMPTS.md` doesn't record a message sent to an agent that is already running (the SendMessage tool). I sent two this round and added both to the log by hand, marked as such. To log them automatically, the hook's matcher in `.claude/settings.json` needs `SendMessage`, and `.claude/hooks/log_prompt.py` needs to read the `message` field. Drop a note in `inbox/` if you want that. Otherwise the queue keeps adding them by hand with `scripts/log_sent_message.py`.

## When replies arrive
- Ramondo's answer to the A1 email: paste it into `inbox/ramondo-reply.md`. Section 7's 11 pending facts switch with one setting, and the page edits are written out in `reviews/wave3/T3.2.md`.
- Packet 1 replies from the group (due Wed Nov 11): paste them into `inbox/group-packet1.md`.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's Woodside v. Senegal case page as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. Section 7 could then name the investor and the sector: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a Senegal non-tariff measure list newer than 2012. Download it only if no sign-in is needed.
- ANSD's quarterly GDP (https://www.ansd.sn/node/13548 and https://www.ansd.sn/node/13518) would show growth outside oil by quarter. Say if you want a data task for it.
