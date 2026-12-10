# Approvals Package (Sun Nov 8 2026)

Everything that needs someone's OK before or during the build. **The build does not wait on any of it.** Each item has a fallback in `DECISIONS.md`, and agents switch to the approved version when the answer comes in.

Updated Thu Dec 10 2026, about 2am ET: **A6, Packet 3 to the group, is built and waiting for Cayden to send** (section A6 below). Replies by **Fri Dec 11, 12pm ET**, and no reply counts as approval. Packet 2 (A5) was sent and approved by the group (Cayden confirmed Mon Dec 7, `inbox/processed/done-2026-12-07.md`). Ramondo has not answered the source questions (A1), so the fallbacks are final (Cayden, Tue Dec 8, `DECISIONS.md` C1 to C5). The Nov 29 note below is kept as history.

Updated Sun Nov 29 2026: **A5, Packet 2 to the group, is built and approved by Cayden (Nov 29, 23:18). He sends it Mon Nov 30** (section A5 below). Packet 3 moved to Thu Dec 3 (reply by Fri Dec 4, 11:59pm). **A1 was never sent** (Cayden confirmed Nov 29, 23:32). The group has never met Ramondo or had any source approved. She only knows we are doing Senegal. A1 is replaced by Cayden's email on Mon Nov 30 and his visit to her office hours on Tue Dec 1, where he asks the source questions. Her answers go in `inbox/ramondo-reply.md`.

| # | Who approves | What | Send | Answer needed by | Unlocks |
|---|---|---|---|---|---|
| A1 | Ramondo | 5 questions (email below). **Not sent. Replaced by Cayden's email Mon Nov 30 and office hours Tue Dec 1. Closed Tue Dec 8: no answer, so the fallbacks are final (`DECISIONS.md` C1 to C5), with three labeled section 7 facts as the exception (R1 to R3)** | Mon Nov 30 (planned Sun Nov 8) | Wed Dec 2, 6pm, or the fallbacks become final (G3.13) | CEPII distances, official-text citations, poverty line, case study framing, group of 6 |
| A2 | The group | Packet 1: plan, case study topic, review areas (message + PDF below) | Today | Wed Nov 11 | Case study analysis (T2.9) proceeds on Option A unless someone objects |
| A3 | Cayden | Investment treaty page | **Done Nov 8** | | 29 BITs saved to `data/clean/policy_bits.csv`. ANSD loads from the Mac, so queue task D-ANSD downloads its bulletins. IMF press releases skipped (approved backups exist) |
| A4 | Cayden | Office hours visit | Tue Dec 1 | Tue Dec 1 | Her feedback on the draft |
| A5 | The group | Packet 2: each reviewer checks their pages on the live draft (message + PDF below). **Built Nov 29, approved by Cayden Nov 29. Sent, and approved by the group (Cayden confirmed Mon Dec 7)** | Mon Nov 30 (planned Fri Nov 20) | Wed Dec 2, 11:59pm (planned Tue Nov 24) | Each area's sign-off. Fix requests from the replies go in before Packet 3 (Thu Dec 3) |
| A6 | The group | Packet 3: final sign-off on the finished site (message + PDF below). **Built Thu Dec 10, waiting for Cayden to send** | Thu Dec 10, as soon as Cayden can (planned Thu Dec 3, then Wed Dec 9) | **Fri Dec 11, 12pm ET.** No reply counts as approval | The freeze (T6.5), the bundle (T7) and Cayden's upload, once he marks P3-SEND done (`DECISIONS.md` C5) |

When answers come in, save them as a `.md` file in `inbox/` (for example `inbox/ramondo-reply.md`). The work queue applies them on its next round.

---

## A1. Email to Ramondo

**Status: never sent.** Kept as the source of the questions Cayden asks by email on Mon Nov 30 and at office hours on Tue Dec 1.

**To:** Natalia Ramondo (BU email)
**Subject:** EC391 Country App, Group 1 (Senegal): roster and a few source questions

> Hi Professor Ramondo,
>
> I'm in Group 1 working on Senegal for the country app project. I have a few quick questions.
>
> 1. Our sign-up row has six names (Oumou, Jae, Cayden, Ethan, Xuanyi Jiang and Ayush). Is a group of six ok, or should one of us move?
> 2. For "is the pattern of trade following gravity?", we'd like to run a gravity regression on Senegal's bilateral exports, like the one in Problem Set 1. Can we use the CEPII Gravity dataset for distance, common language and colonial ties?
> 3. For the case study we're looking at Senegal's start of oil and gas production in 2024 and the risk of Dutch disease, given the CFA franc peg. Since production is so new, is it ok to frame it as "early evidence and the risks to watch"?
> 4. For dates and legal status only (for example when Mali, Burkina Faso and Niger left ECOWAS, or AGOA's renewal), can we cite official texts from ECOWAS, the African Union, USTR and Senegal's official journal?
> 5. The World Bank moved its poverty line from $2.15 to $3.00 a day in 2025. Should we report the $3.00 line, the $2.15 line from the guidelines, or both?
>
> We'd also love to show you a draft at office hours around Dec 1, if that works.
>
> Thank you,
> Cayden Khullar

---

## A2. Packet 1 to the group

Attach `approvals/Packet-1-Senegal-App-Plan.pdf` and paste this in the group chat:

> Hey everyone, it's Cayden from the EC391 Senegal group. The country app is due Dec 11 and it's 25% of our grade, so I got us a head start.
>
> I'm building it with AI agents, which she requires for this project. All the data is already pulled from her approved sources, and it's showing some strong stuff. Senegal's oil exports went from about $18M in 2023 to almost $1B in 2024, and FDI is mostly loans for oil and gas projects. The attached one-pager has the plan.
>
> I need two things from each of you by Wednesday night:
>
> 1. Approve the case study topic, or object. I'm recommending oil and gas under the CFA franc peg, framed as "early evidence and the risks to watch." The backup is the EU fisheries deal. Details are on the PDF.
> 2. Claim one review area. You'll read that part of the site, flag anything off, and sign off. It's about 30 to 45 minutes per round, and it's our record for the peer survey, so it protects all of us.
>    - Country profile and governance
>    - Trade patterns and gravity
>    - Comparative advantage and value chains
>    - FDI and trade policy
>    - Case study and home page
>
> There are three rounds: this one, the draft site around Nov 20, and a final sign-off around Dec 4. No reply by a deadline counts as approval. We're aiming to submit Dec 8, a few days early.
>
> Also, the sign-up sheet has 6 of us and her cap is 5, so I've asked her if that's ok.

When people reply, paste their replies into `inbox/group-packet1.md`. The queue logs them in `reviews/group-feedback-1.md` and `CONTRIBUTIONS.md` and fills in the reviewers in `TEAM.md`.

**Status (Sun Nov 29):** no Packet 1 replies were ever saved to `inbox/`, so `TEAM.md` still shows every reviewer as "___" and nothing from the group is in `CONTRIBUTIONS.md`. If anyone replied in the group chat (claimed an area, approved or objected), paste those replies into `inbox/group-packet1.md` before sending Packet 2, so they are on the record. Packet 2 asks anyone who hasn't claimed an area to claim one.

---

## A3. Browser saves (done Nov 8)

1. **Investment treaties: done.** You passed the UNCTAD browser check, and the treaty tables were saved to `data/raw/unctad_iia/` and `data/clean/policy_bits.csv`: 29 BITs (21 in force) plus 15 treaties with investment provisions.
2. **ANSD: it loads from your Mac.** Its monthly foreign trade bulletins (BMSCE) run through September 2026. The queue's D-ANSD task downloads them, so there's nothing to do by hand.
3. **IMF press releases: skipped.** The profile and case study already have approved backups.

---

## A4. Office hours

Book through the Blackboard office hours sign-up link once she replies. Aim for the week of Nov 23 (draft site is live Nov 16) or Tue Dec 1 at the latest. Bring `reviews/office-hours.md` (Claude Code writes it, task T6.1).

---

## A5. Packet 2 to the group (built Sun Nov 29, waiting for Cayden to send)

**Status:** built Sun Nov 29 by the packet-builder (task P2-BUILD, progress file `reviews/wave6/P2-BUILD.md`). Nothing has been sent. Cayden sends it.

**Update Thu Dec 10:** sent, and approved by the group (Cayden confirmed Mon Dec 7, 2:06pm ET, `inbox/processed/done-2026-12-07.md`). No replies were pasted into `inbox/`, so there is no `reviews/group-feedback-2.md` and no teammate rows in `CONTRIBUTIONS.md` yet. Packet 3 (A6) asks each person for one line on what they did.

**The dates moved.** The plan (`TEAM.md`, `WORKFLOW.md` row P2) said send Fri Nov 20, reply by Tue Nov 24. The build ran late, so the packet now says: send **Mon Nov 30**, reply by **Wed Dec 2, 11:59pm**, and no reply by Wed Dec 2 counts as approval. That leaves Thu Dec 3 for fixes and the full recheck before Packet 3 goes out Fri Dec 4 (reply by Mon Dec 7). To use other dates, change `REPLY_BY` and `REPLY_BY_DAY` at the top of `approvals/src/build-packet-2.mjs`, run `node approvals/src/build-packet-2.mjs` from the repo root, and change the two dates in the message below. `TEAM.md`'s rounds table still shows Nov 20 and Nov 24.

**Send to:** the group chat, the same one Packet 1 went to (Oumou, Jae, Ethan, Xuanyi Jiang and Ayush, the names in `TEAM.md`).

**Steps for Cayden:**
1. If anyone answered Packet 1 in the chat, paste those replies into `inbox/group-packet1.md` first (see A2 status).
2. Attach `approvals/Packet-2-Senegal-App-Review.pdf` and paste the message below.
3. Drop `inbox/done.md` saying "sent Packet 2 on <date>".
4. As replies come in, paste them word for word, with each person's name and the date, into `inbox/group-packet2.md`. The queue saves them to `reviews/group-feedback-2.md`, adds a line per person to `CONTRIBUTIONS.md`, fills in the reviewer in `TEAM.md` when someone claims an area, and lists one fix per concrete request (page, what to change, who asked).

**Files:**
- `approvals/Packet-2-Senegal-App-Review.pdf`: the one-page PDF to attach. Checked: it opens, it is one page, and all 28 of its links load on the live site and land on the right part of the page.
- `approvals/Packet-2-questions.md`: the same areas and questions as plain text, for the record. If the PDF won't attach, paste it as a second message.
- `approvals/src/build-packet-2.mjs` and `approvals/src/Packet-2-Senegal-App-Review.html`: the script that holds the packet text and the HTML it prints to PDF with Google Chrome.

**What each area is asked** (questions in full on the PDF and in `approvals/Packet-2-questions.md`, each drawn from that area's rows in `RUBRIC-CHECKLIST.md`):

| Review area | Pages | Questions | Reviewer |
|---|---|---|---|
| 1. Country profile and governance | /profile, /macro | 4: 1.2, 2.2, 2.3 and 2.7, laptop and phone | ___ |
| 2. Openness, trade patterns and gravity | /trade, /trade#gravity | 4: 3.2, 3.3 to 3.5, 3.7, laptop and phone | ___ |
| 3. Comparative advantage and value chains | /comparative-advantage, /value-chains | 4: 4.1, 4.3 and 4.4, 5.2 and 5.3, laptop and phone | ___ |
| 4. FDI and trade policy | /fdi, /trade-policy | 5: 6.1, 6.3 and 6.5, 7.1 to 7.3, 7.5 to 7.7, laptop and phone | ___ |
| 5. Case study and home page | /case-study, / | 5: 9.1, the Dutch disease test and verdict, what to watch, home, laptop and phone | ___ |

**What the questions leave alone.** They ask whether pages make sense, answer her questions and look right on a laptop and a phone. They don't reopen settled decisions: wigs stay in the RCA top five (D13), gravity leads with OLS (D12), and the case study topic (G1.1) and its verdict (D5) stand. Nothing asks for election details (G1.10, D9). Sources still pending the professor (G1.6, G1.8, G1.9) show as "pending clearance" on the site, and reviewers are told to skip them. Nothing from the open Gate 3 list (`reviews/gate3-questions.md`) is presented as decided.

Attach `approvals/Packet-2-Senegal-App-Review.pdf` and paste this in the group chat:

> Hey everyone, the draft site is live and it's time for Packet 2, the review round: https://ec391-senegal-app.vercel.app
>
> It took longer than planned, so this is later than the Nov 20 date in Packet 1.
>
> Each of you takes one review area. If you haven't claimed one yet, claim it here, first come, first served:
> 1. Country profile and governance: https://ec391-senegal-app.vercel.app/profile and https://ec391-senegal-app.vercel.app/macro
> 2. Openness, trade patterns and gravity: https://ec391-senegal-app.vercel.app/trade (gravity is at the bottom)
> 3. Comparative advantage and value chains: https://ec391-senegal-app.vercel.app/comparative-advantage and https://ec391-senegal-app.vercel.app/value-chains
> 4. FDI and trade policy: https://ec391-senegal-app.vercel.app/fdi and https://ec391-senegal-app.vercel.app/trade-policy
> 5. Case study and home page: https://ec391-senegal-app.vercel.app/case-study and the home page
>
> The attached one-pager has 4 or 5 questions for each area. Open your pages on your laptop and your phone, then reply here with your area, a short answer to each question, and "approve" or the fixes you want (page and question number, like "Trade 3.4"). It should take 30 to 45 minutes.
>
> Please reply by Wed Dec 2, 11:59pm. No reply by Wed Dec 2 counts as approval. Your claim and your reply are our record for the peer survey, so they protect all of us.
>
> A few sources are still waiting on the professor's OK. They're marked "pending clearance" on the site, and you don't need to do anything about them.
>
> Last round: Packet 3, the final sign-off, comes Thu Dec 3, with replies by Fri Dec 4.

---

## A6. Packet 3 to the group (built Thu Dec 10, waiting for Cayden to send)

**Status:** built Thu Dec 10, about 2am ET, by the packet-builder (task P3-BUILD, progress file `reviews/wave6/P3-BUILD.md`). Nothing has been sent. Cayden sends it.

**Reply by Fri Dec 11, 12pm ET. No reply counts as approval.** The orchestrator set this on Thu Dec 10 so there is time to freeze (T6.5), build the bundle (T7) and upload before the deadline, Fri Dec 11, 11:59pm ET. It replaces every older Packet 3 date: Fri Dec 4 (G3.19), Mon Dec 7 (the old task text), Thu Dec 10 12pm (D-final) and Wed Dec 9 12pm (the Dec 8 note). `TEAM.md`'s rounds table still shows Thu Dec 3 and Fri Dec 4. This task did not change it.

**To change the reply-by time:** edit `REPLY_BY` at the top of `approvals/src/build-packet-3.mjs` and run `node /Users/caydenkhullar/Projects/ec391-senegal-app/approvals/src/build-packet-3.mjs`. The PDF and `approvals/Packet-3-message.md` change together. Then change the date in the A6 row above. Add `--check-links` to re-test every link on the live site.

**Send to:** the group chat, the same one Packets 1 and 2 went to (Oumou, Jae, Ethan, Xuanyi Jiang and Ayush, the names in `TEAM.md`).

**Steps for Cayden:**
1. Read "Before sending" below.
2. Attach `approvals/Packet-3-Senegal-App-Final.pdf` and paste the message from `approvals/Packet-3-message.md` (everything between the two lines).
3. Drop `inbox/done.md` saying "sent Packet 3 on <date>".
4. As replies come in, paste them word for word, with each person's name and the date, into `inbox/group-packet3.md`. The queue saves them to `reviews/group-feedback-3.md`, adds a line per person to `CONTRIBUTIONS.md` (including their one line on what they did), fills in the reviewer in `TEAM.md` when someone names an area, and lists one fix per concrete request (page, what to change, who asked).
5. When everyone has replied, or at Fri Dec 11, 12pm ET, drop an inbox note saying the group review is done (P3-SEND done). The freeze and the bundle wait for that note (`DECISIONS.md` C5).

**Before sending:**
- **The reply-by time.** Fri Dec 11, 12pm ET leaves about 12 hours for the freeze, the bundle and your upload. Change it as above if you want more or less.
- **Reviewer names.** No claim on any area is on record. `TEAM.md` is all "___", and there is no `inbox/group-packet1.md` or `inbox/group-packet2.md`. So the Reviewer lines stay blank, and the packet asks everyone for one line on what they did. If you know who took which area in Packet 2, paste it into `inbox/group-packet2.md` so `TEAM.md` and `CONTRIBUTIONS.md` get it.
- **Known small items, already logged and not fixed** (`queue/NEEDS-YOU.md` items 4 to 7): the CEAO treaty dated 1973 against BCEAO's 3 June 1972 in the section 7 agreements table, three takeaway values without a year or unit, three poverty and Gini source links that open an error page, and the older rule order in the section 4 chapter table note. If a reviewer reports one, it is already known. The packet tells the group that a few small wording and citation flags stay logged, none of them a wrong number or claim.
- The optional eyeball checks (`queue/NEEDS-YOU.md` items 1 to 3) are not needed before sending.

**Files:**
- `approvals/Packet-3-Senegal-App-Final.pdf`: the one-page PDF to attach. Checked: it opens, it is one page (97.7% of the printable height), and all 22 of its links load on the live site and land on the right heading.
- `approvals/Packet-3-message.md`: the chat message to paste, then the whole packet as plain text for a second message if the PDF won't attach.
- `approvals/src/build-packet-3.mjs` and `approvals/src/Packet-3-Senegal-App-Final.html`: the script that holds the packet text and the HTML it prints to PDF with Google Chrome. The script reads every number from its repo file and prints a TRACE list with the file and line of each (47 items). If a report or page stops saying what the packet says, the build stops.

**What the packet says:**
- The final link, https://ec391-senegal-app.vercel.app, and that every section is built, with 149 charts.
- What changed since Packet 2, page by page in plain words: the fallbacks are final and the pending tags are gone (C1 to C4), the Methods "About our sources" note, the radar and business climate fixes, both poverty lines, the gravity lead-in and the distances, the HS 4 tables and the true RCA values, hairpieces, Sudan in the FDI regional line, rules of origin in 7.2, the three labeled official-text facts (R1 to R3), the watch table after the verdict, Ghana, and the home page dates.
- What the final recheck found: 1,088 number checks with 1 mismatch (the section 4 count, now 10 rose and 16 fell, it said 8 and 13), 94 claims with 0 wrong and 0 unsupported, the section 9 own-GDP note, both fixes live Dec 10, and an AI grade estimate of about 92 of 100 on the 80% of the grade the site covers, made before the two fixes and framed as an AI estimate, not her grade.
- What each area is asked: 2 questions each, 3 for FDI and trade policy, aimed at what changed on its pages. A reply is "Approve" or blocking problems only, plus one line on what the person did.
- What gets submitted with the link: the prompt log and the AI checks, both on the Prompt Log page.

**What it leaves out on purpose:** internal ids and file names (DF10), anything about the Wed Dec 9 group review (C5), reviewer names nobody has claimed, the optional eyeball checks, and the grader's ideas for extra points.

| Review area | Pages | Questions | Reviewer |
|---|---|---|---|
| 1. Country profile and governance | /profile, /macro | 2: the 2.4 radar labels, the two poverty lines | ___ |
| 2. Openness, trade patterns and gravity | /trade | 2: the gravity lead-in, distances in "Data and limits" | ___ |
| 3. Comparative advantage and value chains | /comparative-advantage, /value-chains | 2: true RCA in the heatmap, the fixed 4.2 count | ___ |
| 4. FDI and trade policy | /fdi, /trade-policy | 3: the 6.1 regional line, rules of origin, the official-text label | ___ |
| 5. Case study and home page | /case-study, / | 2: the verdict with the watch table and Ghana, the home page dates | ___ |
