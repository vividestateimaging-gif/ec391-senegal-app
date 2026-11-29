# Needs you (updated Sun Nov 29, 13:04)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 3 of 3 is mostly done. The design audit is ready to read. Two small fixes run next with the design build, then the checkers re-check one last time.

## Done this round (no action needed)
- **ECOWAS exit date (F-20261129-1).** The BCEAO chronology does date it, on page 125: "Le Burkina Faso, le Mali et le Niger quittent officiellement la ... CEDEAO". So the site was right to credit the BCEAO. Only the saved quote was missing. It is now in the builder's quote list, with the WAEMU treaty start date (page 77). The SEZ law says a firm's approval "may be withdrawn", not that it is lost, so that section 7 sentence was softened. The integration-stages chart now gives its member counts and dates.
- **Section 9 (F-20261129-2).** It now says oil exports began in 2024 and LNG exports in 2025. The services sentence names its years (51.4% in 2015, 49.6% in 2023, 46.3% in 2025). The 10% fund share stays, with its IMF quote now on the page. The growth rank now says why section 2 shows 20 of 186 and section 9 shows 21 of 194.
- **Design audit (D-AUDIT).** Ready to read in `reviews/design/audit.md`, with screenshots in `reviews/design/shots/`. Top ideas: fold each chart's long note and sources behind one toggle, add an "Answers by question" page, give gravity its own page, and add sticky section navigation. The trade page is 44,939 px tall today. The top three changes cut it by about 45%.
- **My checks:** all 144 charts pass, the app builds, and the section 7 and 9 checks pass with no new flags.

## Runs next
- **D-BUILD.** Builds the audit's top items on a separate `design` branch, editing only the app, and makes a preview link for you. The live site does not change until you approve.
- **F-20261129-3.** Section 3: name the years behind the import-gap comparison, and say why there are two "manufactures" shares.
- **F-20261129-4 (new).** Section 7 says Senegal "trades under 3 agreements in force", then says it does not yet trade under the AfCFTA. The audit caught it. The fix rewords the first sentence. No numbers change.
- After these, the checkers run one last time, and I write the Gate 3 questions.

## Do this first
- **Write "Our take" on the AI-check candidates.** The grader's top fix, worth about +1.5. The Prompt Log page still says "No entries yet" under AI checks. Pick 10 to 15 from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the file name on each. Good ones:
  - `F-20261126-12.md`: an AI typed the wig product name from memory, and it was wrong.
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory, in two places.
  - `F-20261129-1.md`: the SEZ law said "may be withdrawn" but the site said "lose".
  - `F-20261129-2.md`: the 10% quote sat in the data for weeks but was never shown, so a checker called it unsupported.
  - `D-AUDIT.md`: "trades under 3 agreements" next to "does not yet trade under the AfCFTA".
  - `T5.1-r3.md`: the checker's own first pass flagged about 40 false mismatches before it traced them to its own reading of the files.
- **Redeploy after fix round 3.** The live site is the Nov 28 21:42 build. Run `vercel deploy --prod --yes` from the repo folder once F-20261129-3 and -4 are done.
- **Install poppler and rerun one builder (task F-20261125-10).** It now also saves the two new BCEAO quotes. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1.
  3. `pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - | grep -c quittent` should print 1.
  4. If either prints 0, stop and say so in an inbox note.
  5. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  6. `git diff --stat data/clean/` should list only `policy_case_facts.csv` (2 new rows and the 30% row) and `policy_blocs.csv` (the three ECOWAS exit rows). Anything else changed: run `git checkout -- data/clean/` and say so in an inbox note.
  7. Write "ran the blocs builder" in an inbox note.

## Quick checks only you can do
- **Five lecture numbers on the gravity page.** Check them against Ramondo's slide 8 and Feyrer's slide 27. No data file holds them.
- **HDI 0.530, rank 169 of 193.** Confirm it on hdr.undp.org. The checker's tool could not load that page.

## Decisions for you (reply in `inbox/`)
- **New: design audit items that touch page text.** Giving gravity its own page needs two section 3 sentences reworded. Figure numbers instead of chart ids in the text need changes in seven page files. D-BUILD edits only the app, so it leaves both out. Say "do the text changes too" or "app only".
- **Optional grade extras.** Add Ghana as a Dutch disease comparison (about +1). Add a complexity rank and a remoteness term in gravity (about +0.5). Say "add Ghana", "add both" or "skip".
- **File names in section 1 chart notes.** Say "plain words" or "leave them".
- **Long product names on the section 4 page.** Say "keep the official names" or "use short names in page text".
- **"Wigs" in section 4.** The data say synthetic hairpieces. Say "keep wigs" or "say hairpieces".
- **Typed chapter labels in section 4.** 8 charts still have them. Say "fix them too" or "leave them".
- **Section 7 peer tariff years.** They read "(2024 imports)". Say "keep it" or "revert that sentence".
- **The 2024 change of government in section 1 (about +1).** G1.10 and D9 keep it off. Say "add the change of government" or "keep G1.10 strict".
- **Doing Business quote placement.** Say "reword the quote" or "leave it".
- **Section 9 GDP exception.** Revenue, the fiscal balance, exports and net FDI also use IMF GDP. Say "widen D2" or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes in 13 charts show paths. Say "plain words everywhere" or "leave the notes".
- **Ghana 2024 flag reach.** Say "keep it" or "imports only".
- **Internal ids on the Methods page.** Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" or give your own.
- **Optional: exit source in the peers file.** `config/peers.json` credits only the ECOWAS statement for the exits. Say "add the BCEAO page" or "leave it".

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts), or tell me to use the fallbacks for good. Worth about +1. Also mention that the site cites IMF press releases, IMF country reports and World Bank country documents.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet" there too.
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Leftover preview server.** If port 4311 is still in use, run `kill 3519`.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked two of my commands: a `git status` run after changing folder, and a Python script run by its full path. I reran the script from the repo folder and nothing was lost. Allowing `git status`, `git diff`, `ls` and `.venv/bin/python` scripts in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
