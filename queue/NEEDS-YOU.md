# Needs you (updated Mon Nov 30, 06:58)

**Live site: https://ec391-senegal-app.vercel.app**. This round finished two more Gate 3 fix tasks: section 6 (FDI) and sections 2 and 7. They are in the repo but not on the live site yet. The chart check passes 146 of 146. Next round runs the home page fixes and the app fixes. The clearance cleanup follows from Thu Dec 3.

## Today and tomorrow

1. **Send Packet 2 to the group today, Mon Nov 30 (task P2-SEND).** Attach `approvals/Packet-2-Senegal-App-Review.pdf` in the group chat and paste the message in `approvals/APPROVALS.md` section A5. Replies are due Wed Dec 2, 11:59pm. Then drop `inbox/done.md` saying "sent Packet 2" with the date, and paste replies with names into `inbox/group-packet2.md`.
2. **Email Ramondo today and go to office hours Tue Dec 1.** The questions are in `reviews/office-hours.md`. Put her answers in `inbox/ramondo-reply.md`. If there is no answer by Wed Dec 2 at 6pm, the fallbacks become final (G3.13).

## New this round: decide or write

3. **The checker was partly wrong about WAEMU's customs-union date.** The site now credits the WTO for 1 January 2000, as you decided. The fix agent found that the BCEAO chronology also gives 1 January 2000 (PDF page 86), so the checker's claim that the BCEAO gives a different date was wrong. Write "add BCEAO as a second source" or "WTO only". If you say nothing, it stays WTO only.
4. **One Gate 3 instruction could not be applied word for word.** The UK row in the FDI exclusions table cited a different PDF from the one the checker read. Writing "p.30" against the old file would have been wrong. So the agent switched those rows to the full World Investment Report 2026, where the UK really is on p.30. Nothing to do unless you object.
5. **"Our take" on the AI-check candidates.** New this round: `reviews/ai-checks/F-20261129-8.md` (4 candidates) and `F-20261129-9.md` (2). The best ones:
   - The verifier's script treated missing values as zero, so its estimate of Sudan's effect was off.
   - The checker missed the BCEAO's 1 January 2000 entry. The round-4 candidate about this ("credited to BCEAO, which gives a different date") should not go into `AI-CHECKS.md` as written.
   - "Until further notice" came from the AI-written Wave 1 research notes. In the ECOWAS statement it is about passports and free movement, not goods.

   Still without a take: `F-20261129-5.md`, `-6.md` and `-7.md` (the BCEAO LNG quote the checker missed, and the DESTA file it said was missing), and the 11 round-4 candidates in `T5.1-r4.md`, `T5.2-r4.md` and `T5.3-r4.md`. The `AI-CHECKS.md` entry dated 2026-11-28 still says no DESTA withdrawal file exists, so it needs an update line in your words. Put everything in `inbox/ai-checks-our-take-2.md`.
6. **The BCEAO LNG sentence (from last round).** It was deleted on the strength of a checker error. ANSD backs the LNG date, so no fact is lost. To put it back, write "restore the BCEAO LNG sentence". Otherwise do nothing.
7. **Optional data request for section 4.** The HS 4 tables rank Senegal only among 15 West African economies. World and Sub-Saharan ranks would need the full BACI file re-downloaded. Write "pull BACI HS 4" or "skip".

## Still waiting on you

- **Install poppler and rerun one builder (task F-20261125-10).** From the repo folder, one command at a time:
  1. `brew install poppler`
  2. `pdftotext -f 36 -l 36 data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf - | grep -c "community value added of 30% or more"` should print 1.
  3. `pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - | grep -c quittent` should print 1.
  4. If either prints 0, stop and say so in an inbox note.
  5. `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
  6. `git diff --stat data/clean/` should list only `policy_case_facts.csv` and `policy_blocs.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
  7. Write "ran the blocs builder" in an inbox note.
- **Three sites the checker could not open.** ANSD, UNCTADstat and the UNDP data centre (HDI 0.530, rank 169 of 193). Open each in your browser and confirm.
- **Five lecture numbers on the gravity page.** Check them against Ramondo's slide 8 and Feyrer's slide 27.
- **Repository access for Ramondo.** The Methods page and every chart link to a private repo. Make it public or give her access before you submit.
- **Confirm three class dates.** Institutions Nov 10, tariffs Nov 17, WTO rules and non-tariff barriers Nov 19 (could be Nov 24). Details in `reviews/wave6/T6.0.md`.

## Decisions still open from earlier (reply in `inbox/`)

- **Rules of origin in 7.2.** "add rules of origin" or "leave it".
- **Optional grade extras.** Ghana as a Dutch disease comparison (about +1), a complexity rank and remoteness in gravity (about +0.5). "add Ghana", "add both" or "skip".
- **The 2024 change of government in section 1 (about +1).** "add the change of government" or "keep G1.10 strict".
- **Section 4 wording.** "keep wigs" or "say hairpieces". "Keep the official names" or "use short names".
- **File paths and internal ids in chart notes and on Methods.** "plain words everywhere" or "leave them".

## Queue note

This round both agents ran Python with the relative form `.venv/bin/python <script>` and were not blocked. Adding `Bash(.venv/bin/python:*)` to the allow list in `.claude/settings.json` would still guard against the earlier refusals.

## When replies arrive

- Ramondo's answer: `inbox/ramondo-reply.md`.
- Group replies: `inbox/group-packet2.md`.
- Anything else: any note in `inbox/`.
