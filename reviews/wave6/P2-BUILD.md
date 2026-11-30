# P2-BUILD progress

Task id: P2-BUILD
Status: done
Started: Sun Nov 29 2026
Finished: Sun Nov 29 2026

## Goal
Build Packet 2 for the group (EC391 Senegal Country App, Group 1): a short group-chat message and a one-page PDF in `approvals/`. It gives the live link, each review area's pages with exact URLs, 3 to 5 specific questions per area (30 to 45 minutes of work), and the reply deadline. Cayden sends it. Nothing is sent by the agent.

Dates (orchestrator override): Cayden sends Mon Nov 30, reply by Wed Dec 2, 11:59pm. Planned dates were Fri Nov 20 and Tue Nov 24. No reply by Wed Dec 2 counts as approval.

## Plan
1. [x] Read CLAUDE.md, DECISIONS.md, TEAM.md, approvals/APPROVALS.md, CONTRIBUTIONS.md, WORKFLOW.md Phase 6, RUBRIC-CHECKLIST.md, README.md, reviews/grade-report.md, inbox state.
2. [x] Confirm the live link in README.md and the page routes and section names on the live site (curl or playwright-core).
3. [x] Read each section's page text (content/home.md, s1 to s7, gravity, s9) so the questions point at real content.
4. [x] Write 3 to 5 questions per review area from that area's rubric rows (4, 4, 4, 5, 5).
5. [x] Write the group-chat message (in approvals/APPROVALS.md, section A5, like Packet 1's A2).
6. [x] Build the one-page PDF from HTML with playwright-core (approvals/Packet-2-Senegal-App-Review.pdf). Check it opens and fits on one page.
7. [x] Update approvals/APPROVALS.md with an A5 section for Packet 2 and its status (built, waiting for Cayden to send), and note the date move.
8. [x] Final checks: no em dashes, no semicolons, no invented names, TEAM.md reviewer names untouched, nothing committed.
9. [x] Final report (below).

## Files written
- approvals/Packet-2-Senegal-App-Review.pdf (the PDF to attach)
- approvals/Packet-2-questions.md (generated, same questions as plain text)
- approvals/src/build-packet-2.mjs (holds the packet text, builds HTML, PDF and questions file, `--check-links` tests every link on the live site)
- approvals/src/Packet-2-Senegal-App-Review.html (the PDF's source, generated)
- approvals/APPROVALS.md (intro note, A5 table row, A2 status note, new A5 section with the message)
- reviews/wave6/P2-BUILD.md (this file)
- reviews/wave6/scratch/p2_live_routes.mjs, p2_live_routes.json, p2_shot.mjs, p2_packet_print.png (scratch)
- Planned but not written: approvals/Packet-2-message.md. The message sits in APPROVALS.md A5 instead, where Packet 1's message is.

## Log
- Step 1 findings: README.md live link is https://ec391-senegal-app.vercel.app (matches the orchestrator). No inbox/group-packet1.md and no inbox/processed/group-packet1.md, so no Packet 1 replies were ever logged. TEAM.md reviewers are all "___". No reviews/group-feedback-*.md exists. CONTRIBUTIONS.md has 3 rows, none from teammates.
- Routes from app/src/lib/pages.ts: / (home), /profile (s1), /macro (s2), /trade (s3, gravity block id "gravity"), /comparative-advantage (s4), /value-chains (s5), /fdi (s6), /trade-policy (s7), /case-study (s9), /answers, /methods, /prompt-log, /charts. Heading anchors come from slugify() in app/src/lib/pageText.ts.
- curl: / and /trade both return 200 on the live site (SPA shell, deep links load).
- Step 2: reviews/wave6/scratch/p2_live_routes.mjs opened all 10 live pages in Chrome (all 200, h1s match pages.ts). Output reviews/wave6/scratch/p2_live_routes.json has every question heading id (e.g. /fdi#6-3-fdi-by-sector). Gravity block anchor is /trade#gravity. app/src/lib/useAnchorScroll.ts scrolls to a hash after load. 144 chart files in charts/.
- Steps 4 and 6: approvals/src/build-packet-2.mjs holds the packet text once and writes the HTML, the PDF and the questions file. First layout ran 138% of a page, trimmed wording to 95.2% (930 of 977 px). PDF: 1 page, opened with the Read tool, text and layout correct. Built-in checks pass: no em dash, en dash or semicolon in the rendered text or the questions file. `--check-links`: all 28 packet links load on the live site, every anchor lands at 74 px (under the sticky header).
- Message decision: the message goes in approvals/APPROVALS.md under A5 (same place as Packet 1's A2), not a separate file. The questions file doubles as a paste fallback if the PDF won't attach.
- Steps 7 and 8: APPROVALS.md updated (A5 row and section, A2 status). grep finds 0 semicolons, 0 em dashes, 0 en dashes in APPROVALS.md. git status: only approvals/ files, this file and reviews/wave6/scratch/ are mine. TEAM.md, CONTRIBUTIONS.md and queue/ untouched by this task. Nothing committed or sent.

## Final report

Packet 2 is built and waiting for Cayden to send. Nothing was sent to anyone.

What Cayden sends, and to whom: in the group chat (Oumou, Jae, Ethan, Xuanyi Jiang and Ayush), on Mon Nov 30, attach approvals/Packet-2-Senegal-App-Review.pdf and paste the message in approvals/APPROVALS.md, section A5. Before that, paste any Packet 1 replies from the chat into inbox/group-packet1.md. After sending, drop inbox/done.md ("sent Packet 2 on <date>"). Paste replies, with names and dates, into inbox/group-packet2.md.

Flags for Cayden:
1. The reply-by date moved from Tue Nov 24 to Wed Dec 2, 11:59pm (send Mon Nov 30). To change it, edit REPLY_BY and REPLY_BY_DAY in approvals/src/build-packet-2.mjs, re-run it, and edit the two dates in the message.
2. No Packet 1 replies were ever logged, so no reviewer names exist. The packet asks people to claim areas, first come, first served.
3. The submission date disagrees across files: CLAUDE.md and RUBRIC-CHECKLIST.md X7 say Thu Dec 10, TEAM.md and WORKFLOW.md T7 say Tue Dec 8. The packet names only the Fri Dec 11 deadline.
4. TEAM.md's rounds table still shows Packet 2 as Fri Nov 20 and Tue Nov 24. It was left alone as instructed.
5. If the site is redeployed before sending, re-run the script with --check-links to confirm the 28 links still land on the right headings.
