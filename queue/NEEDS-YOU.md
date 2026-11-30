# Needs you (updated Mon Nov 30, 02:05)

**Live site: https://ec391-senegal-app.vercel.app**. This round finished three Gate 3 fix tasks: section 9 and the 2025 first-LNG-shipment row of the section 1 timeline, gravity and section 5, and section 4. They are in the repo but not on the live site yet, because the deploy comes later in the fix chain. The chart check passes 146 of 146. Next round runs the section 6 fixes and the section 2 and 7 fixes. The home and app fixes follow, then the clearance cleanup from Thu Dec 3.

## Today and tomorrow

1. **Send Packet 2 to the group today, Mon Nov 30 (task P2-SEND).** Attach `approvals/Packet-2-Senegal-App-Review.pdf` in the group chat and paste the message in `approvals/APPROVALS.md` section A5. Replies are due Wed Dec 2, 11:59pm. Then drop `inbox/done.md` saying "sent Packet 2" with the date, and paste replies with names into `inbox/group-packet2.md`.
2. **Email Ramondo today and go to office hours Tue Dec 1.** Your correction is applied: A1 is marked never sent in `approvals/APPROVALS.md`, and `SOURCES.md`, `BUILD-MAP.md` and `DECISIONS.md` no longer say she was asked Nov 8. The questions are in `reviews/office-hours.md`. Put her answers in `inbox/ramondo-reply.md`. If there is no answer by Wed Dec 2 at 6pm, the fallbacks become final (G3.13).

## New this round: decide or write

3. **Your Gate 3 item 1 rested on a checker error.** The fix agent found that the BCEAO March 2026 report does say LNG shipments started (PDF page 44, paragraph 112). The claim checker missed it. The sentence is deleted as you asked, and no fact is lost, because ANSD now backs the LNG date. To restore it, write "restore the BCEAO LNG sentence" in an inbox note. Otherwise do nothing.
4. **"Our take" on the new AI-check candidates.** They are in `reviews/ai-checks/F-20261129-5.md`, `F-20261129-6.md` and `F-20261129-7.md`. The best ones are the checker missing the BCEAO LNG quote and the checker claiming that no DESTA withdrawal file was saved (two were). Also, the `AI-CHECKS.md` entry dated 2026-11-28 still says no DESTA withdrawal file exists. It needs an update line in your words. Put everything in `inbox/ai-checks-our-take-2.md`. The 11 round-4 candidates (`reviews/ai-checks/T5.1-r4.md`, `T5.2-r4.md`, `T5.3-r4.md`) also still have no take.
5. **Optional data request for section 4.** The new HS 4 tables rank Senegal only among the 15 West African economies. World and Sub-Saharan ranks at HS 4 would need the full BACI file re-downloaded (it is large and not on the Mac). Write "pull BACI HS 4" or "skip".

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

Fix agents could run Python only when the command used the relative form `.venv/bin/python <script>`. Absolute paths were refused, because nobody can answer a permission prompt during a round. Two agents lost time to this before the gravity agent found the form that works. Adding `Bash(.venv/bin/python:*)` to the allow list in `.claude/settings.json` would prevent it. Nothing was skipped.

## When replies arrive

- Ramondo's answer: `inbox/ramondo-reply.md`.
- Group replies: `inbox/group-packet2.md`.
- Anything else: any note in `inbox/`.
