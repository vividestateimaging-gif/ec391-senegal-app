# Needs you (updated Sun Nov 29, 14:45)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 3 of 3 is complete. The new design is built on a separate branch and waits for a preview link from you. Next round, the three checkers re-check the site one last time.

## Do this first: make the design preview (task D-BUILD)
The design is built and every check passes, but the Vercel tool failed with "fetch failed" in this session, both for the build agent and for me. It is not your login. The Mac reaches Vercel fine. From the repo folder, one command at a time:
1. `cd .worktrees/design`
2. `vercel deploy --yes` (a preview link only, never `--prod`)
3. Put the link in an inbox note, then reply "approve design" or a list of changes.
4. If the deploy fails for you too, run `npm --prefix .worktrees/design/app run preview` from the repo folder and open http://localhost:4173. Or look at the screenshots in `reviews/design/scratch/D-BUILD/after/shots/`.

What changed (branch `design`, app only, no page text, chart or number changed):
- Every chart card has one layout. The question it answers sits above the title. Pending clearance lines always show. One toggle holds the note, all sources, the numbers and the chart file.
- New "Answers by question" page: every question from 1.1 to 9.2, linked to where it is answered, with the lead chart's rank and takeaway.
- Home tells the story first: the five findings as a numbered strip that ends at the case study, and the "at a glance" tables as tabs.
- The left menu marks the part of the page on screen. Phones get a bar that does the same, plus a thin progress line.
- Phones: tables read better, buttons are bigger, and the first question starts near the top.
- The ten cross-check charts the grader named fold into one "More detail" line each. Chart ids in the text are quieter. Pending clearance is one banner per page plus small badges. The Prompt Log folds each day.
- Pages are shorter. On a laptop: trade 44,939 to 34,029 px, FDI 30,304 to 22,719, macro 31,292 to 27,251. Home is 25% shorter and the Prompt Log 87% shorter.
- Left out: gravity on its own page and figure numbers (both need page text, see Decisions). Key findings boxes and a scroll-story (the audit advises against both).

## Then
- **Write "Our take" on the AI-check candidates.** The grader's top fix, worth about +1.5. The Prompt Log page still says "No entries yet" under AI checks. Pick 10 to 15 from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the file name on each. Good ones:
  - `F-20261129-4.md` (new): the section 7 number check required the loose "trades under 3 agreements" wording, so it passed a sentence it should have caught.
  - `F-20261129-3.md` (new): a figure rounded twice gave 22.6 instead of 22.7, and the Wave 1 report labeled its peer window wrong.
  - `F-20261126-12.md`: an AI typed the wig product name from memory, and it was wrong.
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory, in two places.
  - `F-20261129-1.md`: the SEZ law said "may be withdrawn" but the site said "lose".
  - `F-20261129-2.md`: the 10% quote sat in the data for weeks but was never shown, so a checker called it unsupported.
  - `D-AUDIT.md`: "trades under 3 agreements" next to "does not yet trade under the AfCFTA".
  - `T5.1-r3.md`: the checker's own first pass flagged about 40 false mismatches before it traced them to its own reading of the files.
- **Redeploy the live site now.** Fix round 3 is done. The live site is still the Nov 28 21:42 build. Run `vercel deploy --prod --yes` from the repo folder. If you approve the design first, I merge it and you deploy once.
- **Install poppler and rerun one builder (task F-20261125-10).** From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1.
  3. `pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - | grep -c quittent` should print 1.
  4. If either prints 0, stop and say so in an inbox note.
  5. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  6. `git diff --stat data/clean/` should list only `policy_case_facts.csv` (2 new rows and the 30% row) and `policy_blocs.csv` (the three ECOWAS exit rows). Anything else changed: run `git checkout -- data/clean/` and say so in an inbox note.
  7. Write "ran the blocs builder" in an inbox note.

## Done this round (no action needed)
- **Section 3 (F-20261129-3).** The import-gap comparison now uses the same years for everyone, 2003 to 2023. Peer medians: Côte d'Ivoire 22.7%, Ghana 10.6%, Mali 35.1%. Senegal stays 39.8%. A new sentence in 3.6 explains the two manufactures shares (40.6% to 20.4% by UNCTAD's rule, used on home, and 41.1% to 22.3% by our sector groups).
- **Section 7 (F-20261129-4).** 7.2 now says Senegal "is a party to 3 agreements in force", trades under WAEMU and ECOWAS, and does not yet trade under the AfCFTA (pending clearance). No number changed.
- **My checks:** all 144 charts pass, the app builds, and the section 3 and 7 checks are clean (the only flag is the old "2.8" in a WTO link).

## Quick checks only you can do
- **Five lecture numbers on the gravity page.** Check them against Ramondo's slide 8 and Feyrer's slide 27. No data file holds them.
- **HDI 0.530, rank 169 of 193.** Confirm it on hdr.undp.org. The checker's tool could not load that page.

## Decisions for you (reply in `inbox/`)
- **New: rules of origin in 7.2.** The page now says Senegal "trades under both" WAEMU and ECOWAS. Our sources say ECOWAS free trade is limited in practice by rules of origin and paperwork, which 7.3 covers. Say "add rules of origin" (adds "for goods that meet their rules of origin") or "leave it".
- **Design items that touch page text.** Gravity on its own page needs two section 3 sentences reworded. Figure numbers instead of chart ids need changes in seven page files. Say "do the text changes too" or "app only".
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
- **Optional: the s3 clean file.** `data/clean/trade_sen_baci_vs_wdi.csv` stores its gap columns rounded to 2 decimals. Section 3 now recomputes them, and gravity is not affected. Say "fix the cleaner" or "leave it".

## Only you can do these (they hold grade points)
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts), or tell me to use the fallbacks for good. Worth about +1. Also mention that the site cites IMF press releases, IMF country reports and World Bank country documents. If she rejects the official texts, the new African Union sentence in 7.2 has to come out by hand.
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet" there too.
- **Optional: the BCEAO 2023 Senegal report.** It is only behind a WeTransfer link: https://we.tl/t-0u0WyTcq7O. If it opens, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf` and say so in an inbox note.

## Still open from earlier
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, and WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details are in `reviews/wave6/T6.0.md`.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Did the Ramondo email go out?** `SOURCES.md` says she was asked on Nov 8, but the `WORKFLOW.md` status board still says "Ready to send".
- **Leftover preview server.** If port 4311 is still in use, run `kill 3519`.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked my chained rerun of the section 3 and 7 scripts. I relied on the agents' own identical-output runs instead. Allowing `git status`, `git diff`, `ls`, `md5` and `.venv/bin/python` scripts in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
- Design: "approve design" or a list of changes in any inbox note.
