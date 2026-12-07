# UPDATE Mon Dec 7, 2:10pm ET: read this first. It overrides any older date or step below

This plan was written Dec 1 but never ran. Nothing has changed in the repo since Nov 30. The queue dates in `queue/queue.json` were already updated today, so don't change them again.

- **Deadline:** Fri Dec 11, 11:59pm (Ramondo confirmed it on Blackboard, Nov 29). **New target: upload Thu Dec 10.**
- **Packet 2 is sent and approved by the group** (Cayden, Dec 7). `inbox/done.md` already says so, and P2-SEND is marked done. Skip every Packet 2 step below.
- **Ramondo:** Cayden asks the 3 source questions at her office hours **Tue Dec 8, 9:30 to 11:30am ET**. Don't write `inbox/ramondo-reply.md`. The clearance cleanup (F-20261129-12 and -13) is held until Tue Dec 8 and must not remove any pending-clearance tag before Tue Dec 8 at 12pm ET. If she hasn't answered by Tue Dec 8 at 6pm ET, the fallbacks become final under G3.13.
- **Slides (T6.4) are skipped.** No presentations were announced.
- **The 12 decisions, repo public, AI-check takes and contributions update below still stand.** Do them today.
- **Phase 4 overnight note:** write it as `inbox/overnight-2026-12-07.md`, with the dates below already corrected.

New calendar (replaces the one at the bottom):

| When | What | Who |
|---|---|---|
| Mon Dec 7 tonight | Finish session, then the overnight queue: decisions, Ghana, rules of origin, AI checks, provisional full recheck, draft Packet 3 and bundle | automatic |
| Tue Dec 8, 9:30 to 11:30am | Office hours. Paste her answers into `inbox/ramondo-reply.md`, or write "use the fallbacks" | Cayden |
| Tue Dec 8 afternoon and night | Clearance cleanup, final full recheck (T6.3), Packet 3 built | automatic, Cayden restarts the queue |
| Wed Dec 9 | Send Packet 3, replies by Thu Dec 10, 12pm | Cayden |
| **Thu Dec 10** | Freeze, tag v1.0, submission bundle, then **upload to Blackboard** and confirm it shows as submitted | automatic, then Cayden |
| Fri Dec 11, 11:59pm | Hard deadline (buffer only) | |
| Before Dec 11 | Team assessment survey. `CONTRIBUTIONS.md` must be current | everyone |

---

# FINISH-RUN: clear everything waiting on Cayden, then hand back to the queue

Written Tue Dec 1, 2026. This file folds every open item in `queue/NEEDS-YOU.md` (as of Nov 30, 08:12) into a single Claude Code session. Cayden starts it with one prompt and stays nearby to approve permission prompts. His decisions are already below, so the run doesn't stop to ask him.

Queue state when this was written: **85 of 97 tasks done.** Nothing in the queue can run until the items below are cleared and Thu Dec 3 arrives. Target submit **Sat Dec 5**, fallback Tue Dec 8, hard deadline **Fri Dec 11, 11:59pm**.

## Cayden's answers (Tue Dec 1, 5:32pm). These are final, so don't ask again

Because these are already settled, **don't stop for a Phase 2 batch.** Run Phases 1, 3 and 4 straight through. Stop only if something below says to stop, or a step fails in a way that needs him.

**Packet 2: already sent** (by Dec 1). Write `inbox/done.md` with "sent Packet 2 (Cayden confirmed Tue Dec 1)". Replies are still due Wed Dec 2, 11:59pm. If any replies are already pasted in the repo, process them as usual.

**Ramondo: no answer.** Don't write `inbox/ramondo-reply.md`. An email with the questions is in Cayden's drafts. If she answers before Wed Dec 2 at 6pm, he'll paste it into the inbox. Otherwise the fallbacks become final under G3.13, which needs nothing from you.

**Repo: make it public.** First scan the whole repo and its git history for secrets: `.env` files, API keys, tokens, `.vercel/` project or org ids, passwords, and any personal info beyond names in TEAM.md and CONTRIBUTIONS.md. If the scan is clean, run `gh repo edit vividestateimaging-gif/ec391-senegal-app --visibility public --accept-visibility-change-consequences`, then confirm with `gh repo view --json visibility`. **If you find anything, stop and show Cayden before changing the visibility.**

**The 12 decisions.** Write them word for word to `inbox/decisions-2026-12-01.md`:
1. tighten the s3 bridge
2. add BCEAO as a second source (WAEMU customs union date, BCEAO chronology PDF p.86)
3. restore the BCEAO LNG sentence
4. skip (no BACI HS 4 re-download)
5. add rules of origin to 7.2, using only approved sources (the WAEMU 30% community value added rule from the WTO trade policy review). Nothing that rests on a pending-clearance source
6. add Ghana as the Dutch disease comparison, from data already on approved sources (Ghana is a default peer). Skip complexity rank and remoteness
7. keep G1.10 strict (no change of government in section 1)
8. say hairpieces
9. use short names on the page, with the official name kept in the chart note
10. plain words everywhere
11. home page years, dates and the phosphoric acid sentence are fine as is
12. the World Investment Report 2026 switch for the FDI table is fine as is

**AI-check takes and the CONTRIBUTIONS.md update.** Cayden pre-approved applying them, under these limits:
- Takes stay factual, in his voice, and follow NEEDS-YOU item 9.
- Teammate lines only where the repo shows what that teammate did.

Put the takes in `inbox/ai-checks-our-take-2.md` and apply the contributions update. In your final message, list every take and every new contributions line, so he can object.

## Before you start

1. Read, in this order: `AGENTS.md`, `CLAUDE.md`, `DECISIONS.md`, `queue/NEEDS-YOU.md`, `queue/STATUS.md`, `approvals/APPROVALS.md`.
2. Check whether `queue/NEEDS-YOU.md` has changed since Nov 30, 08:12. If it lists new items, add them to the right phase below and tell Cayden.
3. Make a task list from the phases below, so Cayden can see progress.

## Rules (on top of AGENTS.md)

- Run one shell command at a time. The permission guard refuses chained commands (`&&`, `;`, `|` used to chain steps).
- Run Python as `.venv/bin/python` (relative path).
- Never enter a password and never sign in anywhere. If a step needs a login, stop and tell Cayden the exact link.
- Never send a message or email for Cayden. Prepare it and show him the text.
- Never delete files. Never edit past entries in `AI-CHECKS.md` or `prompt-log/`.
- Never invent a teammate's contribution or a professor's answer.
- Anything Cayden reads uses plain conversational English, with no em dashes or semicolons.
- Notes for the queue go in `inbox/` as `.md` files. The queue applies them on its next round. Only drop a note in `inbox/` once Cayden has approved what it says.

---

## Phase 1: do it yourself (no decisions needed)

Work through these in order. Record each result in `reviews/finish-run-2026-12-01.md` (what you did, the command output that proves it, and anything that failed).

1. **Redeploy the live site.** `vercel deploy --prod --yes` from the repo root. Then fetch https://ec391-senegal-app.vercel.app and confirm it answers. If you can, confirm the heatmap data shows 109.3 for cocoa and that the "A note on the data" toggle is in the section 3 page HTML. If the Vercel CLI asks for a login, stop and tell Cayden.

2. **Install poppler and rerun the blocs builder (task F-20261125-10).** Follow the 7 steps under "Still waiting on you" in `queue/NEEDS-YOU.md` exactly:
   - `brew install poppler` (Cayden approves the prompt)
   - Both `pdftotext ... | grep -c` checks must print 1. If either prints 0, stop this item and write an inbox note saying which one.
   - `.venv/bin/python -I scripts/t15_policy/build_blocs_facts.py .`
   - `git diff --stat data/clean/` must list only `policy_case_facts.csv` and `policy_blocs.csv`. If anything else changed, run `git checkout -- data/clean/` and say so in an inbox note.
   - Then write `inbox/blocs-builder.md` with "ran the blocs builder" and the date. This counts as a fact, not a decision, so no approval is needed.

3. **Stop the leftover preview servers.** `lsof -ti tcp:4191,4192` and then `kill` each PID it prints, one at a time.

4. **Fix the permission guard.** Add `Bash(.venv/bin/python:*)` to the allow list in `.claude/settings.json`, as the queue note asks. Show Cayden the diff first.

5. **Check the three sites the checker couldn't open.** Use web fetch, or curl from the Mac:
   - ANSD (the Senegal statistics agency figure the site cites)
   - UNCTADstat
   - UNDP data centre: HDI 0.530, rank 169 of 193

   For each, record the URL, what the page says, and whether it matches the site. If a page won't load from here either, list it for Cayden to open in his browser.

6. **Check the 5 lecture numbers on the gravity page** against Ramondo's slide 8 and Feyrer's slide 27. The slides are in Cayden's School folder (read only, never write there):
   `~/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/`
   Use `pdftotext` once poppler is installed. Record each number as "matches" or "differs", with the slide text.

7. **Confirm the 3 class dates** (institutions Nov 10, tariffs Nov 17, WTO rules and non-tariff barriers Nov 19 or Nov 24). Details are in `reviews/wave6/T6.0.md`. Check them against the School folder's `EC391 - International Trade/notes/` (files are named by date) and `materials/`. Record what each one shows.

8. **Draft "Our take" for every AI-check candidate still without one.** The candidates are in:
   - `reviews/ai-checks/F-20261129-5.md`, `-6.md`, `-7.md`, `-8.md`, `-9.md`, `-10.md`, `-11.md`
   - the 11 round-4 candidates in `T5.1-r4.md`, `T5.2-r4.md`, `T5.3-r4.md`
   - plus the update line the 2026-11-28 `AI-CHECKS.md` entry needs (it says no DESTA withdrawal file exists)

   Follow the guidance in NEEDS-YOU item 9. The round-4 candidate claiming BCEAO "gives a different date" was itself wrong, so the take should say that. Write 1 to 3 plain sentences per candidate, in Cayden's voice: what the AI got wrong, how we caught it, what we changed. Save the drafts to `reviews/ai-checks/our-take-2-DRAFT.md` (not the inbox yet).

9. **Draft the `CONTRIBUTIONS.md` update.** The last entry is Nov 8. Build Cayden's lines from `git log`, `queue/run-log.md`, `inbox/processed/` and the gate reviews (Gate 2, Gate 3, design approval Nov 29, Packet 2 approval Nov 29, Ramondo email and office hours). Add a line for a teammate **only** where `inbox/group-packet1.md`, `inbox/group-packet2.md` or `reviews/group-feedback-*.md` shows what they did. Save as `reviews/contributions-DRAFT.md`. Never edit `CONTRIBUTIONS.md` itself before Cayden approves.

## Phase 2: already answered (see "Cayden's answers" at the top). Skip to Phase 3

Kept for the record. Cayden answered all of this on Dec 1:

**A. The open decisions, each with your recommendation and one line on why.** Base each recommendation on `DECISIONS.md`, `RUBRIC-CHECKLIST.md` and the grade notes in NEEDS-YOU. Number them so he can reply "1 yes, 2 skip...":
1. Tighten the s3 bridge ("the partner patterns of 3.4 and 3.5")
2. WAEMU customs union date: add BCEAO as a second source, or WTO only
3. Restore the BCEAO LNG sentence
4. Pull BACI HS 4 for world and Sub-Saharan ranks in section 4, or skip
5. Rules of origin in 7.2: add or leave
6. Grade extras: Ghana as a Dutch disease comparison (about +1), complexity rank and remoteness in gravity (about +0.5). Add Ghana, add both, or skip
7. The 2024 change of government in section 1 (about +1): add, or keep G1.10 strict
8. Section 4: "keep wigs" or "say hairpieces"
9. "Keep the official names" or "use short names"
10. File paths and internal ids in chart notes and on Methods: plain words everywhere, or leave them
11. Home page years, the three oil and gas dates, and the phosphoric acid sentence (NEEDS-YOU item 5): fine as is, or object
12. FDI table switched to the full World Investment Report 2026 (item 8): fine as is, or object

**B. The repo question.** Ramondo needs to open the private GitHub repo (`vividestateimaging-gif/ec391-senegal-app`), since the Methods page and every chart link to it. Ask: make it public, or add her as a collaborator (she'd need a GitHub username)? Before making it public, scan the repo for secrets (`.env`, keys, tokens, `.vercel/` project files) and list anything you find. Change the setting with `gh` only after Cayden answers.

**C. The Phase 1 results** that need his eyes: the AI-check drafts, the contributions draft, any site or slide number that differs, and any class date that changed.

**D. Packet 2.** Remind him it isn't sent yet. Give him the file path `approvals/Packet-2-Senegal-App-Review.pdf` and the message from `approvals/APPROVALS.md` section A5, ready to paste into the group chat. Keep the reply date of Wed Dec 2, 11:59pm, unless he says otherwise. If he changes it, update `REPLY_BY` and `REPLY_BY_DAY` in `approvals/src/build-packet-2.mjs`, rebuild with `node approvals/src/build-packet-2.mjs`, and change the dates in the message.

**E. Ramondo.** Ask whether she answered the source questions, at office hours or by email. A draft email with the questions is already in his BU Gmail drafts. If she answered, write her answers word for word into `inbox/ramondo-reply.md`. If not, remind him that the fallbacks become final Wed Dec 2 at 6pm (G3.13), and that no action is needed for that to happen.

## Phase 3: apply his answers

1. Write `inbox/decisions-2026-12-01.md` (the 12 decisions above, word for word).
2. Move the AI-check takes into `inbox/ai-checks-our-take-2.md`, and apply the contributions draft to `CONTRIBUTIONS.md`.
3. Make the repo public, after a clean secrets scan.
4. Write `inbox/done.md` saying Packet 2 was sent.
5. Commit with a plain message, one command at a time. Push.

## Phase 4: set up the overnight run, then hand back

Cayden wants the app **submit-ready tonight, apart from the two approvals that can't arrive tonight**: Ramondo's sources (fallbacks become final Wed Dec 2, 6pm) and the group's Packet 2 replies (due Wed Dec 2, 11:59pm). The queue runs overnight after this session ends. Don't start `run_queue.sh` yourself. Cayden's terminal command starts it when he exits this session.

1. Write `inbox/overnight-2026-12-07.md` (Cayden approved this text on Dec 1, dates updated Dec 7), word for word:

   > Overnight run, Mon Dec 7 into Tue Dec 8. Goal: everything submit-ready except what waits on Ramondo's sources (office hours Tue Dec 8). Packet 2 is already approved by the group.
   > 1. Turn decisions-2026-12-01.md into fix tasks and run them all tonight, including the Ghana Dutch disease comparison and rules of origin in 7.2, approved sources only. Every new number and chart passes the usual checks (validate_charts, check_content, check_cited_numbers, find_internal_ids) and the app builds.
   > 2. Apply ai-checks-our-take-2.md to AI-CHECKS.md and rebuild, so the Prompt Log page shows the entries.
   > 3. Run a provisional full recheck tonight (call it T6.3-pre) on the current site, with all three checkers: the number verifier, the claim checker and the Ramondo grader. Turn every problem it finds into a fix task and run those too. That way Thursday's T6.3 only has to recheck what changes after the clearances and the group replies.
   > 4. Prepare the clearance cleanup (F-20261129-12 and F-20261129-13) so it's ready to run, but do not remove any pending-clearance tags before Tue Dec 8 at 12pm ET. Their earliest date is already Tue Dec 8 in queue.json. If Cayden adds inbox/ramondo-reply.md, follow her answer. If he writes "use the fallbacks", or it is past Tue Dec 8 at 6pm ET with no answer, the fallbacks become final.
   > 5. Draft Packet 3 (final sign-off) and the submission bundle (T7) from tonight's state, both marked DRAFT. Don't freeze, tag v1.0 or upload. Those wait for the clearances and the Packet 3 replies.
   > 6. Redeploy the live site with vercel deploy --prod --yes after the fixes, so the group reviews the newest version.
   > 7. When nothing more can run, rewrite queue/NEEDS-YOU.md with what's left and when, in this order: Wed 6pm clearances, Wed 11:59pm group replies, Thu Packet 3, freeze and bundle, Blackboard upload.

2. Commit the inbox note (one command at a time).
3. Tell Cayden, in a short final message:
   - what Phase 1 found and what you applied (including every AI-check take and contributions line)
   - that he can type `/exit` to end this session, and the queue then starts overnight from his terminal command
   - to keep the Mac plugged in with the lid open overnight (`caffeinate -i` stops idle sleep, not lid-close sleep)
4. Show him this calendar for the rest of the app:

| When | What | Who |
|---|---|---|
| Tonight | Overnight queue run: decisions, Ghana, rules of origin, AI checks, provisional full recheck, draft Packet 3 and bundle | automatic |
| Wed Dec 2, 6pm | Ramondo cut-off. Fallbacks become final if she hasn't answered | automatic |
| Wed Dec 2, 11:59pm | Packet 2 replies due. Cayden pastes them into `inbox/group-packet2.md` | group, then Cayden |
| Wed night (before bed) | Rerun `caffeinate -i ./queue/run_queue.sh`: clearance cleanup, group fixes, final recheck, Packet 3 | Cayden starts it |
| Thu Dec 3 | Send Packet 3 (final sign-off), replies by Fri Dec 4 | Cayden |
| Fri Dec 4 night | Rerun the queue: freeze, tag v1.0, final submission bundle (T6.5, T7) | Cayden starts it |
| **Sat Dec 5** (fallback Tue Dec 8) | **Upload to Blackboard** (T7-UPLOAD). Cayden signs in and uploads. Then confirm it shows as submitted | Cayden |
| Before Dec 11 | Team assessment survey. `CONTRIBUTIONS.md` must be current | everyone |

## Done when

- The live site has the Gate 3 fixes
- The blocs builder has been rerun, or the reason it stopped is in an inbox note
- The site checks, lecture numbers and class dates are recorded in `reviews/finish-run-2026-12-01.md`
- Cayden's decisions, the AI-check takes and the contributions update are in `inbox/` or applied
- The repo visibility is settled
- Packet 2 is sent, or Cayden has said why not
- `inbox/overnight-2026-12-07.md` is committed and Cayden knows to `/exit` so the overnight queue starts
