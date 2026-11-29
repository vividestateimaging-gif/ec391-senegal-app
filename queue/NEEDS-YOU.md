# Needs you (updated Sun Nov 29, 02:33)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 2 of 3 is finished. All 12 of its tasks are done. The three checkers run next round.

## Done this round (no action needed)
- **Section 6 opens with inflows.** The FDI page now starts with the inflows answer and chart. The rank rule is stated in two sentences before the first rank. The 26-row exclusion table moved to the end, right after the rank table. Nothing was cut.
- **Wide tables fit on a laptop.** At 1440 px all three clipped tables now show every column. On phones they still scroll sideways with the hint. All 191 tables on the site fit at 1440.
- **Section 4 product names come from the data file.** The typed list of product names is gone. Names now match section 3 exactly. One typed name was wrong: HS 6704 said "articles of human hair", but 98% of Senegal's exports there are hairpieces of synthetic material. The page now says so.

## Do this first
- **Redeploy the site now, before the checkers run.** The live site is still the Nov 21 build. In Terminal, from the repo folder, run `vercel deploy --prod --yes`. Then the checkers can test the live site.
- **Stop a leftover preview server.** A screenshot server from this round is still running on port 4311. Neither the agent nor I could stop it. Run `kill 3519`, or let it stop by itself after 2 hours.
- **Write "Our take" on the AI-check candidates.** This is worth about +2, the biggest single gain left. The Prompt Log page still says "No entries yet". Pick the 8 to 12 clearest from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the candidate id on each. Good ones:
  - `F-20261126-12.md`: an AI typed the wig product name from memory, and it was wrong (synthetic, not human hair).
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory, in two places.
  - `F-20261126-9.md`: the Dutch disease naming story had no source, and the crude buyer shares mixed value and volume.
  - `F-20261126-7.md`: a cleaner rounded a number, then the chart rounded it again.
  - `F-20261126-2.md`: a script took the Doing Business date from the wrong file.
  - `F-20261126-6.md`: section 4 said trade costs explain the gap without testing it, and the test shows the link is loose.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note.

## Decisions for you (reply in `inbox/`)
- **Long product names on the section 4 page (new).** Four sentences now use full official names so they match section 3, for example "HS 2523 (Portland cement, aluminous cement, slag cement, supersulphate cement and similar hydraulic cements)". Say "keep the official names" or "use short names in page text".
- **"Wigs" in section 4 (new).** D13 and the heading "Why wigs top the list" say wigs. The data say hairpieces of synthetic material, other than complete wigs. Say "keep wigs" or "say hairpieces".
- **Typed chapter labels in section 4 (new).** The two-digit chapter labels in 8 section 4 charts are still typed into the code. Say "fix them too" or "leave them".
- **Section 7 peer tariff years.** The peers' years now read "(2024 imports)" and not just "(2024)". Say "keep it" or "revert that sentence".
- **The 2024 change of government in section 1 (about +1).** The grader wants the profile to say a new president took office in April 2024 and the new government ordered the February 2025 Court of Auditors report. G1.10 and D9 keep this off for now. Say "add the change of government" or "keep G1.10 strict".
- **Doing Business quote.** The quote on s2-doing-business is exact, but on the World Bank page it opens the sentence about pausing the report, not the one about stopping it. Say "reword the quote" or "leave it".
- **Section 9 GDP exception.** D2 lets section 9 use IMF, World Bank or BCEAO GDP for debt and the current account. Section 9 also puts revenue, the fiscal balance, exports and net FDI over IMF GDP. Say "widen D2" or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes in 13 charts show paths like `config/peers.json`. Say "plain words everywhere" or "leave the notes".
- **Ghana 2024 flag reach.** The new rule also flags Ghana's 2024 exports and one 2024 manufactures point, not only its imports. Say "keep it" or "imports only".
- **Internal ids on the Methods page.** Its data dictionary shows manifest notes with task ids. Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" (fishing as resource-seeking) or give your own.

## Coming up (no action needed)
Next round: the three checkers re-check the site (numbers, claims, and the grade). They run on their own, with no builder agents alongside. After them, the design audit (D-AUDIT) starts.

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts). Or tell me to use the fallbacks for good. Worth about +1.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet".
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens in your browser, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.
- **Check two things on a phone after the redeploy.** The new section 4 chart has long legend names that may get cut off. The wide tables should still scroll sideways with the hint.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Design changes to confirm.** The RCA color bar runs from 0 to 5 with gray at 1. The gravity heading comes from the page text. "The sources disagree" shows as a box. Wide tables now widen on a laptop and scroll on a phone.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked a file read that used brace expansion, a `ps` check and a `kill`. Nothing was lost. Allowing `.venv/bin/python` scripts, `git status`, `git diff`, `ps`, `kill`, `vercel deploy` and `npm --prefix app run build` in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
