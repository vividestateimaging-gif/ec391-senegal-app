# Needs you (updated Mon Nov 30, 08:12)

**Live site: https://ec391-senegal-app.vercel.app**. This round ran the two small follow-ups. The chart validator now approves only UN Comtrade's addresses at the UN and no longer approves upenn.edu. The section 3 paragraph leading into gravity now sits above the folded data note, so readers see it. Every Gate 3 fix is now in the repo but not on the live site. The chart check passes 146 of 146 and the app builds. No agent task can run until Thu Dec 3, when the clearance cleanup and the full recheck start.

## Today and tomorrow

1. **Redeploy the site when you have a minute.** From the repo folder run `vercel deploy --prod --yes`. This puts the Gate 3 fixes for sections 2, 3, 4, 5, 6, 7, 9, home and the app on the live site before the group opens Packet 2. On the live site, check that the heatmap shows true values like 109.3 for cocoa, and that "A note on the data" opens and closes.

2. **Send Packet 2 to the group today, Mon Nov 30 (task P2-SEND).** Attach `approvals/Packet-2-Senegal-App-Review.pdf` in the group chat and paste the message in `approvals/APPROVALS.md` section A5. Replies are due Wed Dec 2, 11:59pm. Then drop `inbox/done.md` saying "sent Packet 2" with the date, and paste replies with names into `inbox/group-packet2.md`.
3. **Email Ramondo today and go to office hours Tue Dec 1.** The questions are in `reviews/office-hours.md`. Put her answers in `inbox/ramondo-reply.md`. If there is no answer by Wed Dec 2 at 6pm, the fallbacks become final (G3.13).

## New this round: decide or write

4. **Optional wording on the section 3 page.** The moved paragraph starts "these partner patterns". It now follows the 3.6 charts, so "the partner patterns of 3.4 and 3.5" would be clearer. Write "tighten the s3 bridge" or do nothing.

## From earlier rounds: decide or write

5. **Home page years.** Your Gate 3 rule was to add the year to any number without one. The agent applied it to every number on home, not only the two the checker listed. It also split the oil and gas start into three dates, each from a saved file: first oil 11 June 2024 (BCEAO), first gas well 31 December 2024 (BCEAO) and LNG exports from May 2025 (ANSD). It added one optional sentence: phosphoric acid had an RCA of 242 in 2024. Read `content/home.md` if you want to check the wording. Nothing to do unless you object.
6. **"Our take" on 6 more AI-check candidates.** `reviews/ai-checks/F-20261129-10.md` (2) and `F-20261129-11.md` (4). The best ones:
   - The checker's scan for numbers without a year skipped any paragraph with a year anywhere in it. So it missed the 18.9 million population and the basis of the poverty ranks.
   - The home intro merged three start dates into "began producing oil and gas in 2024".
   - The heatmap's table view and CSV download also showed the capped 5, not just the cells.

7. **The checker was partly wrong about WAEMU's customs-union date.** The site now credits the WTO for 1 January 2000, as you decided. The fix agent found that the BCEAO chronology also gives 1 January 2000 (PDF page 86), so the checker's claim that the BCEAO gives a different date was wrong. Write "add BCEAO as a second source" or "WTO only". If you say nothing, it stays WTO only.
8. **One Gate 3 instruction could not be applied word for word.** The UK row in the FDI exclusions table cited a different PDF from the one the checker read. Writing "p.30" against the old file would have been wrong. So the agent switched those rows to the full World Investment Report 2026, where the UK really is on p.30. Nothing to do unless you object.
9. **"Our take" on the earlier AI-check candidates.** From the 06:33 round: `reviews/ai-checks/F-20261129-8.md` (4 candidates) and `F-20261129-9.md` (2). The best ones:
   - The verifier's script treated missing values as zero, so its estimate of Sudan's effect was off.
   - The checker missed the BCEAO's 1 January 2000 entry. The round-4 candidate about this ("credited to BCEAO, which gives a different date") should not go into `AI-CHECKS.md` as written.
   - "Until further notice" came from the AI-written Wave 1 research notes. In the ECOWAS statement it is about passports and free movement, not goods.

   Still without a take: `F-20261129-5.md`, `-6.md` and `-7.md` (the BCEAO LNG quote the checker missed, and the DESTA file it said was missing), and the 11 round-4 candidates in `T5.1-r4.md`, `T5.2-r4.md` and `T5.3-r4.md`. The `AI-CHECKS.md` entry dated 2026-11-28 still says no DESTA withdrawal file exists, so it needs an update line in your words. Put everything in `inbox/ai-checks-our-take-2.md`.
10. **The BCEAO LNG sentence (from the 06:33 round).** It was deleted on the strength of a checker error. ANSD backs the LNG date, so no fact is lost. To put it back, write "restore the BCEAO LNG sentence". Otherwise do nothing.
11. **Optional data request for section 4.** The HS 4 tables rank Senegal only among 15 West African economies. World and Sub-Saharan ranks would need the full BACI file re-downloaded. Write "pull BACI HS 4" or "skip".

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

- The relative form `.venv/bin/python <script>` still works and the absolute path is still refused. This round my own run with the full path was refused too. Adding `Bash(.venv/bin/python:*)` to the allow list in `.claude/settings.json` would guard against it.
- The app agent left two `vite preview` servers running on ports 4191 and 4192 because stopping them was refused. They stop at their time limits. To stop them sooner, run `lsof -ti tcp:4191,4192 | xargs kill`.

## When replies arrive

- Ramondo's answer: `inbox/ramondo-reply.md`.
- Group replies: `inbox/group-packet2.md`.
- Anything else: any note in `inbox/`.
