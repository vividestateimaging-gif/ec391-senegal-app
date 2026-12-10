# P3-BUILD progress

Task id: P3-BUILD
Status: done
Started: Thu Dec 10, 2026, about 1am ET
Finished: Thu Dec 10, 2026, about 2am ET (attempt 2)

## Goal
Build Packet 3 (final group sign-off) for the EC391 Senegal Country App. Final live link, what changed since Packet 2, what the final full recheck found, what each reviewer is asked to do (1 to 3 final questions each), the reply-by time (Fri Dec 11, 12pm ET, no reply counts as approval), and a reminder that the prompt log and the AI-checks page are submitted with the link. Cayden sends it. Nothing is sent by this agent.

## Plan
1. [x] Read CLAUDE.md, DECISIONS.md, TEAM.md, approvals/APPROVALS.md, CONTRIBUTIONS.md, WORKFLOW.md Phase 6, Packet 2 sources (build-packet-2.mjs, Packet-2-questions.md, HTML).
2. [x] Read the change sources: queue/run-log.md, queue/queue.json notes, git log since Packet 2, reviews (verify-report, claims-report, grade-report), reviews/contributions-DRAFT.md.
3. [x] Verify every number for the packet against repo files (1,088 checks and 1 mismatch, 94 claims 0 wrong 0 unsupported, 92/100, s4 count 10 rose and 16 fell, s9 watch GDP note). Record the file and line for each.
4. [x] Check the live link answers 200 with curl (no sign-in).
5. [x] Write approvals/src/build-packet-3.mjs (reply-by as one constant at the top), modeled on build-packet-2.mjs.
6. [x] Run it to produce approvals/src/Packet-3-Senegal-App-Final.html and approvals/Packet-3-Senegal-App-Final.pdf. Check the PDF opens and fits on one page.
7. [x] Write approvals/Packet-3-message.md (group-chat message ready to paste, plus per-person questions).
8. [x] Add the Packet 3 A-row and section to approvals/APPROVALS.md (status: built, waiting for Cayden to send).
9. [x] Final style check (no em dashes, no semicolons, no internal ids in group-facing text) and final report.

## Files this task will write
- reviews/wave6/P3-BUILD.md (this file)
- approvals/src/build-packet-3.mjs
- approvals/src/Packet-3-Senegal-App-Final.html
- approvals/Packet-3-Senegal-App-Final.pdf
- approvals/Packet-3-message.md
- approvals/APPROVALS.md (edit: new A-row and Packet 3 section)

## Step log
- Step 1 (done): TEAM.md reviewers all "___". No inbox/group-packet1.md or group-packet2.md (inbox or processed), no reviews/group-feedback-*.md. CONTRIBUTIONS.md has rows for Cayden and Claude agents only, no teammate rows. reviews/contributions-DRAFT.md says the same ("No teammate lines"). Packet 2: inbox/processed/done-2026-12-07.md says "sent, and approved by the group (Cayden confirmed Mon Dec 7, 2:06pm ET)". The send date itself is not recorded in the repo, so the group text says "since Packet 2" with no send date. No P3-DRAFT exists (reviews/drafts/ is empty). A shell for-loop over inbox files was refused by the permission guard (variable expansion), so the files were read one by one with Read. Nothing skipped.
- Step 2 numbers (from the reports): reviews/verify-report.md line 7 "1088 checks, 1079 match, 1 mismatch, 0 untraceable, 1 not re-derived, 7 flagged". reviews/claims-report.md line 11 "94 claims checked: 90 supported, 0 wrong, 0 unsupported ... 4 caveats". reviews/grade-report.md line 18 "73.5 of the 80 visible points ... 91.9, call it 92 of 100", graded on deploy f252922 (Dec 9), before the two T6.3 fixes. Weights at grade-report lines 13 to 16: 25, 35, 20, 20 (group management not graded).
- Step 3 (done): s4 fix in repo at content/s4.md line 43, analysis/s4/takeaways.md line 15, charts/s4-rca-shift-hs4.json line 329: "10 rose by a quarter or more ... counting the 2 new advantages, and 16 fell by a fifth or more, counting the 3 lost advantages ... The other 3 were stable." s9 fix in charts/s9-what-to-watch.json note ("This chart is an exception: the IMF and World Bank ratios ... each source's own, on its own GDP") and takeaway ("debt near 128% of GDP in 2025"). Change sources: queue/run-log.md lines 1094 to 1385, DECISIONS.md G3, DF, C, R tables, git log 96d98e9 (P2 built, Nov 29) to 9899f36 (Dec 10 00:54).
- Step 4 (done, Thu Dec 10 about 1am ET): curl https://ec391-senegal-app.vercel.app/ 200. Live /data/content/s4.md 200 and carries the "10 rose ... 16 fell" sentence. Live /data/charts/s9-what-to-watch.json 200 and carries the own-GDP note and "debt near 128% of GDP in 2025".
- Attempt 2 (Thu Dec 10, about 1:35am ET): resumed at step 5. Steps 1 to 4 look right, not redone. Re-read for content only: build-packet-2.mjs, Packet-2-questions.md, APPROVALS.md, TEAM.md, DECISIONS.md, run-log lines 1094 to 1388, queue.json P2-SEND to T7-UPLOAD, NEEDS-YOU.md, report summaries, CONTRIBUTIONS.md (line 26: Cayden sent Packet 2 and confirmed approval, Dec 7). Every change the packet lists was checked in the current page text (content/home, s2, s3, gravity, s4, s6, s7, s9, MethodsPage.tsx, PromptLogPage.tsx). Wording choices from that check: the home page's May 2025 LNG month is not quoted (the claim checker could not re-read it in the saved bulletin, claims-report caveat 1), and "years added" is claimed for home only (verify-report flags 5 and 6 are s4 takeaway lines still without a year).
- Blocked: `mkdir -p /tmp/p3-build-scratch && ls ...` was refused by the permission guard (no approval surface). Not retried. Instead the anchor listing is a `--list-anchors` mode inside approvals/src/build-packet-3.mjs, which keeps all new files under approvals/.
- Design for step 5: every number in the packet is read from a repo file at build time by a `source()` helper that records file and line (TRACE). If a file stops saying what the packet says, the build stops. REPLY_BY is the one date constant. The script also writes approvals/Packet-3-message.md, so the PDF and the message can't drift apart.
- Step 5 (done): approvals/src/build-packet-3.mjs written. `--list-anchors` read the 11 live routes (all HTTP 200, read-only, no sign-in). Every planned anchor exists except /trade#data-and-limits (gravity's sub-headings have no ids, and only "A note on..." blocks fold, per app/src/lib/pages.ts line 173). So area 2 links /trade#a-note-on-the-data (the lead-in paragraph sits just above it) and /trade#gravity ("Data and limits" is open near the end of 3.7). Questions: 2, 2, 2, 3, 2 (area 4 covers two pages, so it gets one for /fdi and two for /trade-policy).
- Step 6 (done): first build ran 110.7% of a page (1086 of 981 px). Added a `--measure` flag (block and column heights), shortened the steps, the live box and the questions to one line each, rebalanced the columns (1.3fr 1fr). Final: 958 of 981 px (97.7%), PDF 1 page, 129,453 bytes. Opened with the Read tool: text and layout correct. Built-in checks pass on the rendered PDF text, the chat message and the plain-text packet: no em dash, en dash or semicolon, no internal ids or file names. `--check-links`: all 22 links load on the live site (HTTP 200) and every anchor lands at 74 px. TRACE: 47 items, each with file and line (printed by every run), for example 1,088 checks and 1 mismatch at reviews/verify-report.md:7, old counts 8 and 13 at :13, 94 claims 0 wrong 0 unsupported at reviews/claims-report.md:11, 92 of 100 and 80 visible points at reviews/grade-report.md:18, peer survey 20 at :16, graded on the Dec 9 deploy at :5, fixes live at queue/run-log.md:1366, 10, 16, 3 of 29 at content/s4.md:43 and charts/s4-rca-shift-hs4.json:329, own-GDP note at charts/s9-what-to-watch.json:156, 15 West African economies at content/s4.md:19, 30% rule at content/s7.md:57, 3% tax at content/s7.md:141, 149 charts from charts/*.json.
- Honesty choices in the group text: the recheck box and the message say a few small wording and citation flags stay logged for Cayden, none of them a wrong number or claim (verify-report.md:15 calls its flags "not wrong numbers", claims-report.md:19 calls its caveats "supported in substance"). The grade is framed as an AI estimate, not her grade, made before the two fixes. Nothing about the Wed Dec 9 group review. No reviewer names (TEAM.md is blank), each person is asked for one line on what they did.
- Step 7 (done): approvals/Packet-3-message.md is generated by the same script from the same constants: Cayden-facing header (send to, attach, reply by, how to change the date), the chat message between two lines, then the whole packet as plain text for a second message if the PDF won't attach.
- Files written so far: approvals/src/build-packet-3.mjs, approvals/src/Packet-3-Senegal-App-Final.html, approvals/Packet-3-Senegal-App-Final.pdf, approvals/Packet-3-message.md, this file.
- Step 8 (done): approvals/APPROVALS.md. New "Updated Thu Dec 10" note at the top. A1 row: closed Tue Dec 8, no answer, fallbacks final (C1 to C5), R1 to R3 the exception (all recorded in DECISIONS.md). A5 row and section: sent and approved by the group (Cayden confirmed Mon Dec 7, inbox/processed/done-2026-12-07.md), no replies pasted. New A6 row (built Thu Dec 10, waiting for Cayden to send, reply by Fri Dec 11 12pm ET, unlocks the freeze, the bundle and the upload once P3-SEND is marked done). New A6 section: status, dates, how to change the date, send to, steps, before-sending checks (reply-by, blank reviewer names, the known small items from NEEDS-YOU 4 to 7), files, what the packet says and leaves out, and the area table with blank reviewers.
- Step 9 (done): grep finds 0 em dashes, 0 en dashes and 0 semicolons in approvals/APPROVALS.md, approvals/Packet-3-message.md and this file. The build checks the rendered PDF text, the chat message and the plain-text packet for internal ids and file names (0 found). git status: my changes are only under approvals/ plus this file. prompt-log/PROMPTS.md, queue/STATUS.md, queue/queue.json, queue/run-log.md and reviews/fix/scratch/orchestrator/status_before_0133.txt were already modified before this task and were not touched. TEAM.md, CONTRIBUTIONS.md, DECISIONS.md, the site, charts and analysis were not touched. Nothing committed, nothing sent.

## Final report

Packet 3 is built and waiting for Cayden to send. Nothing was sent to anyone.

Files written:
- approvals/Packet-3-Senegal-App-Final.pdf (attach this): 1 Letter page, 97.7% of the printable height, opens, 22 links checked live.
- approvals/Packet-3-message.md: the chat message to paste, then the whole packet as plain text for a second message if the PDF won't attach.
- approvals/src/build-packet-3.mjs: the packet text, the one date constant REPLY_BY, the TRACE of every number (47 items with file and line), text checks, `--check-links`, `--list-anchors`, `--measure`.
- approvals/src/Packet-3-Senegal-App-Final.html: the PDF's source (generated).
- approvals/APPROVALS.md: Dec 10 note, A1 and A5 status, new A6 row and A6 section.
- reviews/wave6/P3-BUILD.md: this file.

Reply-by used: Fri Dec 11, 12pm ET, no reply counts as approval.

What Cayden sends, and to whom: in the group chat (Oumou, Jae, Ethan, Xuanyi Jiang and Ayush), attach approvals/Packet-3-Senegal-App-Final.pdf and paste the message in approvals/Packet-3-message.md (between the two lines). Then drop inbox/done.md ("sent Packet 3 on <date>"), paste replies with names and dates into inbox/group-packet3.md, and when the window closes drop an inbox note that the group review is done (P3-SEND), which unlocks the freeze and the bundle.

Check before sending: the reply-by time suits you, reviewer names are blank because no claim is on record (paste any known Packet 2 claims into inbox/group-packet2.md), and the known small items in queue/NEEDS-YOU.md 4 to 7 are not fixed (the packet says small flags stay logged). TEAM.md's rounds table still shows the old Packet 3 dates.

Blocked: one command (`mkdir -p /tmp/p3-build-scratch && ls ...`) was refused by the permission guard. Not retried. The anchor listing went into the build script as `--list-anchors` instead, so nothing was lost.
