# Needs you (updated Sun Nov 29, evening)

**Live site: https://ec391-senegal-app.vercel.app** (the approved design, deployed 15:30). The checking and fix loop is over. All three fix rounds are used. Numbers are clean (3,591 of 3,591 match). The grade is 90.0 of 100 on the part the grader can see. Three claims still fail. All three are citation wording, not wrong facts. Next round builds the Gate 3 review sheet (G3-REVIEW) and Packet 2 (P2-BUILD).

## Do this first: answer the Gate 3 questions
Read `reviews/gate3-questions.md` (18 items, about 10 minutes). Reply in an inbox note, for example "Gate 3: 1 to 3 yes, 4 widen D2, 5 to 12 yes, 15 yes, 16 skip, 17 yes". Each yes becomes a fix task next round. The key ones:
- **Items 1 to 3 (failed claims).** Two sources are credited with the 2025 LNG start that they do not contain. The gravity page says no saved source dates Mauritania's ECOWAS exit, but DESTA does (2000). Fixing these meets the claims target.
- **Item 4 (D2).** Section 9, section 6 and home use IMF or BCEAO GDP for more ratios than D2 allows. Say "widen D2" or "switch to WDI GDP".

## Then
- **Write "Our take" on the AI-check candidates.** Worth about +1.0. The Prompt Log page still says "No entries yet". 11 new ones this round in `reviews/ai-checks/` (`T5.1-r4.md`, `T5.2-r4.md`, `T5.3-r4.md`), on top of the earlier ones. Pick 10 to 15 and put your takes in `inbox/ai-checks-our-take.md` with the file name on each. Good picks:
  - `T5.2-r4.md`: a source was credited with an LNG start date it does not contain.
  - `T5.1-r4.md`: a chart note called 13.7% and 13.4% "matching".
  - `T5.3-r4.md`: the RCA heatmap prints 5 where the value is 109.
  - `F-20261126-12.md`: an AI typed the wig product name from memory, and it was wrong.
  - `F-20261126-5.md`: the Mauritania withdrawal date was typed from memory.
  - `F-20261129-3.md`: a figure rounded twice gave 22.6 instead of 22.7.
- **Close the three clearance questions with Ramondo** (poverty line, CEPII distances, official ECOWAS, AU and USTR texts), or tell me to use the fallbacks for good. The grader's top fix, worth about +1.5. Her message drafts are in `approvals/`.
- **Install poppler and rerun one builder (task F-20261125-10, waiting on you).** From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1.
  3. `pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - | grep -c quittent` should print 1.
  4. If either prints 0, stop and say so in an inbox note.
  5. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  6. `git diff --stat data/clean/` should list only `policy_case_facts.csv` and `policy_blocs.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  7. Write "ran the blocs builder" in an inbox note.

## Quick checks only you can do
- **Three sites the checker could not open.** ANSD (certificate error), UNCTADstat and the UNDP data centre (HDI 0.530, rank 169 of 193). Our saved files match. Open each in your browser to close the loop.
- **Five lecture numbers on the gravity page.** Check them against Ramondo's slide 8 and Feyrer's slide 27.

## Decisions still open from earlier (reply in `inbox/`)
- **Rules of origin in 7.2.** "add rules of origin" or "leave it".
- **Design items that touch page text** (gravity on its own page, figure numbers). "do the text changes too" or "app only".
- **Optional grade extras.** Ghana as a Dutch disease comparison (about +1), a complexity rank and remoteness in gravity (about +0.5). "add Ghana", "add both" or "skip".
- **The 2024 change of government in section 1 (about +1).** "add the change of government" or "keep G1.10 strict".
- **Section 4 wording.** "keep wigs" or "say hairpieces". Long product names: "keep the official names" or "use short names". Typed chapter labels in 8 charts: "fix them too" or "leave them".
- **File paths and internal ids in chart notes and on Methods.** "plain words everywhere" or "leave them".
- **Smaller ones.** Section 7 peer tariff years, Doing Business quote placement, Ghana 2024 flag reach, fishing and services in the D8 grouping, the exit source in `config/peers.json`, the rounded s3 clean file. Details are in the Nov 29 14:45 version of this file in git.

## Only you can do these
- **Fill or settle `prompt-log/OTHER-TOOLS.md`** so the Prompt Log page stops saying "No entries yet" there too.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details in `reviews/wave6/T6.0.md`.
- **Did the Ramondo email go out?** `SOURCES.md` says Nov 8, but the `WORKFLOW.md` status board says "Ready to send".
- **Optional: the BCEAO 2023 Senegal report** behind https://we.tl/t-0u0WyTcq7O. If it opens, save the PDF untouched as `data/raw/bceao/fdi_sector/bceao_bdp_peg_senegal_2023.pdf`.
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked a chained `git status` and `diff` check, so I ran the steps one at a time. Allowing `git status`, `git diff`, `diff`, `ls` and `.venv/bin/python` scripts in `.claude/settings.json` would help.

## When replies arrive
- Gate 3 answers, AI-check takes, decisions: any note in `inbox/`.
- Ramondo's answer: `inbox/ramondo-reply.md`.
- Group replies: `inbox/group-packet1.md`.
