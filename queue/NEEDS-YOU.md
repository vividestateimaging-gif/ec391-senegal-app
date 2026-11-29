# Needs you (updated Sat Nov 28, 22:05)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 2 of 3 is under way. 6 of its 12 tasks are done. The checkers run again once all 12 are done.

## Done this round (no action needed)
- **Section 2 sources.** Seven charts now cite the saved World Bank and Transparency International pages behind their method notes. The wrong Doing Business date was fixed at its cause, a script that read the wrong manifest row. A new build check stops if a saved page no longer says what a note claims.
- **Gravity wording.** The Mauritania sentence now cites the WTO's 2017 list and gives no date. The old "withdrew in 2000" was also from memory and is gone. The long sample paragraph now appears once. The GDP effect now uses the exact formula (8.2%). The p-value 0.14 is printed from the regression (0.1354).
- **Section 4 labour test.** A new chart compares RCA in clothing and footwear (HS 61, 62, 64) for Senegal, its peers, Bangladesh and Viet Nam, with each country's 2018 LPI rank. Senegal is 121 of 208. Côte d'Ivoire has good logistics (LPI 50) but still no RCA, so the page says trade costs are "consistent with" the gap, not proof. "World" now says whether it is the aggregate or the median.
- **Your design track note is queued.** `inbox/design-track.md` arrived during this round. It will be added to the queue at the start of the next round, as it asks.

## Do this first
- **Write "Our take" on the AI-check candidates.** This is worth about +2, the biggest single gain left. The Prompt Log page still says "No entries yet". Pick the 8 to 12 clearest from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the candidate id on each. Good ones:
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory, in two places.
  - `F-20261126-2.md`: a script took the Doing Business date from the wrong file.
  - `F-20261126-6.md`: section 4 said trade costs explain the gap without testing it, and the test shows the link is loose.
  - `F-20261126-4.md`: an AI typed section 4's product names from memory.
  - `F-20261126-3.md`: the id checker said "clean" while ids were on the page.
- **Redeploy the site** once fix round 2 is done. The live site is still the Nov 21 build. In Terminal, from the repo folder, run `vercel deploy --prod --yes`.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note.

## Decisions for you (reply in `inbox/`)
- **The 2024 change of government in section 1 (about +1).** The grader wants the profile to say a new president took office in April 2024 and the new government ordered the February 2025 Court of Auditors report. G1.10 and D9 keep this off for now. Say "add the change of government" or "keep G1.10 strict".
- **Doing Business quote (new).** The quote on s2-doing-business is exact, but on the World Bank page it opens the sentence about pausing the report, not the one about stopping it. Say "reword the quote" (changes section 2 code and page text) or "leave it".
- **Section 9 GDP exception.** D2 lets section 9 use IMF, World Bank or BCEAO GDP for debt and the current account. Section 9 also puts revenue, the fiscal balance, exports and net FDI over IMF GDP. Say "widen D2" or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes in 13 charts show paths like `config/peers.json`. Say "plain words everywhere" or "leave the notes".
- **Ghana 2024 flag reach.** The new rule also flags Ghana's 2024 exports and one 2024 manufactures point, not only its imports. Say "keep it" or "imports only".
- **Internal ids on the Methods page.** Its data dictionary shows manifest notes with task ids. Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" (fishing as resource-seeking) or give your own.

## Fix round 2, still queued (no action needed)
Section 5 rounding. Section 7 DESTA links and tariff year. Section 9 verdict first. Section 6 opens with inflows. Wide tables fit on a laptop. Section 4 product names from the shared file. Next round: F-20261126-7, -8 and -9.

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. Worth about +1.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens in your browser, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.
- **Check the new section 4 chart on a phone** once it is deployed. Its legend names are long and may get cut off.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. The scroll shadow is replaced by a hint line and edge fades.
- **Shorter pages.** The grader says sections 3, 7 and 9 could lose about a quarter. Your design track may cover this.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked a shell loop that read three files, and `.venv/bin/python` run by its full path. Agents used the Read tool and repo-relative paths instead, so nothing was lost. Allowing `.venv/bin/python` scripts, `git status`, `git diff`, `vercel deploy` and `npm --prefix app run build` in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
