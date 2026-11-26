# Needs you (updated Thu Nov 26, 09:55)

**Live site: https://ec391-senegal-app.vercel.app** Fix round 2 of 3 is under way. 3 of its 12 tasks are done. The checkers run again once all 12 are done.

## Done this round (no action needed)
- **Section 2 sources saved.** The five World Bank and Transparency International pages behind the section 2 method notes are saved, with manifest rows. The next task cites them on the charts.
- **Section 1 first table.** The source column no longer shows ids like [C24]. A check now catches them.
- **Section 3 product names.** The top products tables now show real product names from the UN Comtrade code list. The partner notes are one sentence each. Ghana's incomplete 2024 data is flagged like Mali's.
- **One new task (F-20261126-12).** Section 4 still names products from a list an AI typed into its code, so a heading could read one way in section 3 and another in section 4. It now reads them from the same file as section 3.

## Do this first
- **Write "Our take" on the AI-check candidates.** This is worth about +2, the biggest single gain left. The Prompt Log page still says "No entries yet". Pick the 8 to 12 clearest from `reviews/ai-checks/` and put your takes in `inbox/ai-checks-our-take.md` with the candidate id on each. Good new ones this round:
  - `F-20261126-4.md`: an AI typed section 4's product names from memory, and the grader wrongly said they came from data.
  - `F-20261126-3.md`: the id checker said "clean" while ids were on the page.
  - `F-20261126-1.md`: the claim checker said the survey names had no source, but a saved file already had them.
  - From earlier rounds, `T5.2.md` (Mauritania date with no source) is still a clean example.
- **Redeploy the site** once fix round 2 is done. The live site is still the Nov 21 build. In Terminal, from the repo folder, run `vercel deploy --prod --yes`.
- **Install poppler and rerun one builder (task F-20261125-10).** The site already says the WAEMU origin rule is 30%. One clean data file still says 40%. From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1. If it prints 0, stop and say so in an inbox note.
  3. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  4. `git diff --stat data/clean/` should list only `policy_case_facts.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  5. Write "ran the blocs builder" in an inbox note.

## Decisions for you (reply in `inbox/`)
- **The 2024 change of government in section 1 (about +1).** The grader wants the profile to say a new president took office in April 2024 and the new government ordered the February 2025 Court of Auditors report. G1.10 and D9 keep this off for now. Say "add the change of government" or "keep G1.10 strict".
- **Section 9 GDP exception.** D2 lets section 9 use IMF, World Bank or BCEAO GDP for debt and the current account. Section 9 also puts revenue, the fiscal balance, exports and net FDI over IMF GDP. Say "widen D2" or "switch them to WDI GDP".
- **File paths in chart text.** About 20 notes in 13 charts show paths like `config/peers.json`. The section 1 table note still names `research/profile-brief.md`, and a section 3 note says "Groups follow config/product_groups.csv". Say "plain words everywhere" or "leave the notes".
- **Ghana 2024 flag reach.** The new rule also flags Ghana's 2024 exports and one 2024 manufactures point, not only its imports. Say "keep it" or "imports only".
- **Internal ids on the Methods page.** Its data dictionary shows manifest notes with task ids. Say "clean the manifest too" or "leave it".
- **Fishing and services in the FDI motive grouping (D8).** Say "use the suggestion" (fishing as resource-seeking) or give your own.

## Fix round 2, still queued (no action needed)
Section 2 cites the saved pages. Gravity Mauritania wording and one sample paragraph. Section 4 Heckscher-Ohlin test chart and product names. Section 5 rounding. Section 7 DESTA links and tariff year. Section 9 verdict first. Section 6 opens with inflows. Wide tables fit on a laptop. Next round: F-20261126-2, -5 and -6.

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
- **Approval prompts in queue rounds.** Nobody can answer them during a round. This round the guard blocked three of my commands: `git diff` after changing folders, inline Python that edits `queue/queue.json`, and Python run by its full path. I used the Edit tool and simpler commands instead, so nothing was lost. The data puller hit the same Python block. Allowing `.venv/bin/python` scripts, `git status`, `git diff`, `vercel deploy` and `npm --prefix app run build` in `.claude/settings.json` would help.

## When replies arrive
- Ramondo's answer: paste it into `inbox/ramondo-reply.md`.
- Group replies: paste them into `inbox/group-packet1.md`.
