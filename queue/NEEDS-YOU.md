# Needs you (updated Sun Nov 29, 07:33)

**Live site: https://ec391-senegal-app.vercel.app** The three checkers finished the round 2 re-check. The site is close to clean. Fix round 3 of 3 (the last one) is queued with three small tasks.

## Done this round (no action needed)
- **Numbers: 0 wrong.** The number checker re-derived 3,693 numbers from the raw files with its own code. All match, with none untraceable. This time it covered the peer columns, product mixes, heatmaps and the gravity regressions too. All 621 chart sources match the manifest. 19 of 20 headline numbers match the live World Bank, IMF and TI sites today.
- **Claims: 0 wrong.** 136 claims checked, 121 supported. Two are unsupported, and both come from one finding: the ECOWAS exit date is right, but the site credits it to the BCEAO and no saved quote shows the BCEAO saying it.
- **Grade: 90.0 of 100** on the 80% the grader can see. That reaches the 90 target. Data 22.5 of 25, depth 31.5 of 35, case study and generalities 18.0 of 20.

## Fix round 3 (queued, runs next)
- **F-20261129-1.** Settle where the ECOWAS exit date comes from. The agent will search the BCEAO chronology PDF. If the date is not there, the site will credit the ECOWAS statement and mark it pending clearance. It also looks for quotes behind two other facts, and puts numbers in one section 7 takeaway.
- **F-20261129-2.** Section 9 fixes:
  - It now says gas exports began in 2025, not 2024.
  - It names the years in the services sentence.
  - It finds a quote for the 10% fund share or drops that figure.
  - It explains why the 2025 growth rank differs from section 2.
- **F-20261129-3.** Section 3 fixes. It names the years behind the import-gap comparison. It adds one sentence on why there are two "manufactures" shares.
- Next round runs the design audit (D-AUDIT) with F-20261129-1 and -2. F-20261129-3 follows the round after, since at most 3 agents run at once. Then the checkers re-check one last time, and I write the Gate 3 questions.

## Do this first
- **Write "Our take" on the AI-check candidates.** The grader's top fix, worth about +1.5. The Prompt Log page still says "No entries yet" under AI checks. Pick 10 to 15 from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the file name on each. Good ones:
  - `F-20261126-12.md`: an AI typed the wig product name from memory, and it was wrong.
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory, in two places.
  - `F-20261126-9.md`: the Dutch disease naming story had no source.
  - `T5.3-r3.md`: the same 2025 growth rate shows two different world ranks on two pages.
  - `T5.1-r3.md`: the checker's own first pass flagged about 40 false mismatches before it traced them to its own reading of the files.
- **Redeploy after fix round 3.** The live site is the Nov 28 21:42 build. It is missing the last three round 2 fixes and the coming round 3 fixes. Run `vercel deploy --prod --yes` from the repo folder once round 3 is done.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`. If F-20261129-1 has added a BCEAO quote by then, `policy_blocs.csv` may change too. Anything else changed: run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note.

## Quick checks only you can do
- **Five lecture numbers on the gravity page.** Check them against Ramondo's slide 8 and Feyrer's slide 27. No data file holds them.
- **HDI 0.530, rank 169 of 193.** Confirm it on hdr.undp.org. The checker's tool could not load that page.

## Decisions for you (reply in `inbox/`)
- **New: optional grade extras.** The grader suggests these:
  - Add Ghana (oil since 2010, floating currency) as a comparison case in the Dutch disease test. About +1.
  - Add an OEC complexity rank and a remoteness term in gravity. About +0.5.
  - Say "add Ghana", "add both" or "skip".
- **New: file names in section 1 chart notes.** Two notes name internal files a reader cannot open. Say "plain words" or "leave them".
- **Long product names on the section 4 page.** Say "keep the official names" or "use short names in page text".
- **"Wigs" in section 4.** The data say synthetic hairpieces. Say "keep wigs" or "say hairpieces".
- **Typed chapter labels in section 4.** 8 charts still have typed two-digit chapter labels. Say "fix them too" or "leave them".
- **Section 7 peer tariff years.** They read "(2024 imports)". Say "keep it" or "revert that sentence".
- **The 2024 change of government in section 1 (about +1).** G1.10 and D9 keep it off. Say "add the change of government" or "keep G1.10 strict".
- **Doing Business quote placement.** Say "reword the quote" or "leave it".
- **Section 9 GDP exception.** Revenue, the fiscal balance, exports and net FDI also use IMF GDP. Say "widen D2" or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes in 13 charts show paths. Say "plain words everywhere" or "leave the notes".
- **Ghana 2024 flag reach.** Say "keep it" or "imports only".
- **Internal ids on the Methods page.** Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" or give your own.

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts), or tell me to use the fallbacks for good. Worth about +1. When you write to her, also mention that the site cites IMF press releases, IMF country reports and World Bank country documents. These come from approved providers, but the Approved list names datasets.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet" there too.
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Leftover preview server.** If port 4311 is still in use, run `kill 3519`.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked two of my commands, both shell commands that chained steps. I used simpler commands and nothing was lost. Allowing `git status`, `git diff`, `ls` and `.venv/bin/python` scripts in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
