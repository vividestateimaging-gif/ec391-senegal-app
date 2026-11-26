# Needs you (updated Thu Nov 26, 08:45)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 1 is checked. The three checkers ran again on the current files. Fix round 2 of 3 is now queued as 11 small tasks (F-20261126-1 to -11). The checkers run again after them.

## Checker results this round
- **Numbers (`reviews/verify-report.md`).** 472 claims checked. 457 match, 2 don't, 1 can't be traced, 12 not redone yet. Both mismatches come from one rounding slip in section 5 (68.3 should be 68.4). No headline number on the home page is wrong. IMF debt, World Bank GDP and UNCTAD FDI still match the live sites.
- **Claims (`reviews/claims-report.md`).** 141 claims checked. 138 supported, 0 wrong, 3 without a source. The worst is "Mauritania withdrew from ECOWAS before 2003" on the gravity page. No saved source says it, so an AI supplied it from memory.
- **Grade (`reviews/grade-report.md`).** Still 88 out of 100 on the part the grader can see. The target is 90. The grader says the five top fixes would take it to about 96. Two of them only you can do (below).

## Do this first
- **Write "Our take" on the AI-check candidates.** This is worth about +2, the biggest single gain on the site. The Prompt Log page quotes Ramondo's "analyze AI output critically" and then says "No entries yet". Pick the 8 to 12 clearest from `reviews/ai-checks/` and paste your takes into `inbox/ai-checks-our-take.md` with the candidate id on each. This round added `T5.1.md` (5 candidates, including the section 5 rounding) and `T5.3-r2.md` (2). The Mauritania date in `T5.2.md` is a clean example of an AI fact with no source.
- **Redeploy the site.** The live site is still the Nov 21 build. In Terminal, from the repo folder, run `vercel deploy --prod --yes`. It's fine to wait until fix round 2 is done and deploy once.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note.

## Decisions for you (reply in `inbox/`)
- **The 2024 change of government in section 1 (new from the grader, about +1).** The grader says the profile should mention that a new president took office in April 2024 and that the new government ordered the Court of Auditors report of February 2025. Without it, the case study's hidden debt has no political cause on the site. G1.10 and D9 keep this off for now. Say "add the change of government" to queue it, or "keep G1.10 strict".
- **Section 9 GDP exception (new from the number checker).** D2 lets section 9 use IMF, World Bank or BCEAO GDP for debt and the current account. Section 9 also shows revenue, the fiscal balance, exports and net FDI over IMF GDP. Say "widen D2" to name them too, or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes and source names in 13 charts show paths such as `config/peers.json`. Say "plain words everywhere" or "leave the notes".
- **Internal ids on the Methods page.** Its data dictionary shows manifest notes with task ids. Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" (fishing as resource-seeking) or give your own.

## Fix round 2, queued (no action needed)
Section 2 provider pages saved and cited. Section 1 claim ids removed from the first table. Section 3 real product names and shorter partner notes. Gravity Mauritania wording and one sample paragraph. Section 4 a new chart that tests the labour-intensive export gap against Bangladesh and Viet Nam. Section 5 rounding. Section 7 DESTA links and the tariff year label. Section 9 verdict moved to the top. Section 6 opens with inflows. Wide tables fit on a laptop. These run 3 at a time over the next rounds.

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. Worth about +1.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens in your browser, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. The scroll shadow is replaced by a hint line and edge fades.
- **Shorter pages.** The grader says sections 3, 7 and 9 could lose about a quarter. Say "trim pages" to queue it.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round three of my commands were blocked: a shell loop over the checker progress files, a `diff` of git status before and after the checker, and a command that listed data files. I used simpler commands instead, so nothing was lost. The number checker also reports that Python was blocked for its whole session, so it used Node. Allowing `.venv/bin/python` scripts, `git status`, `vercel deploy` and `npm --prefix app run build` in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
