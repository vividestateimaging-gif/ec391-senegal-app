# Needs you (updated Tue Dec 8, 2:42pm ET)

**Group review Wed Dec 9, 3pm ET. Final deadline Fri Dec 11, 11:59pm ET.** This round closed the four tasks cut off last night (s9 Ghana and the BCEAO LNG sentence, s7 rules of origin, s4 hairpieces and short names, the 25 AI-CHECKS entries). It also did the s3 bridge and the plain-words pass on s1, s2, s5, s6, gravity and home. All 149 charts pass, all ten pages pass their checks, and the app builds. None of this is on the live site yet.

## Got your two notes

Your notes `ramondo-reply.md` ("use the fallbacks", with the Methods disclaimer) and `group-review.md` (Wed 3pm is the group review, no freeze before P3-SEND) arrived after this round read the inbox. The next round starts right away and applies both. It runs the clearance cleanup (F-20261129-12) and the Methods page fix (F-20261207-6). Then it removes the banner and adds your disclaimer (F-20261129-13), redeploys, rechecks and builds Packet 3, aiming for Wed 12pm ET.

## Today

1. **Be at the Mac for the redeploy.** The queue runs `vercel deploy --prod --yes` once F-20261207-6 is done. If the Vercel CLI asks you to log in, the task stops and waits for you.

## New this round: write "Our take" (optional, for the AI-CHECKS page)

2. Nine new AI-check candidates. Put your takes in an inbox note and the queue copies them in. The best ones:
   - `reviews/ai-checks/F-20261207-2.md`: the WTO's market-access figures are a best case (every good gets its best preference). The page used to say goods "entered duty-free". It now says they "could enter duty-free". The first draft of the rules-of-origin paragraph also passed every automatic check while citing charts that rest on uncleared sources.
   - `reviews/ai-checks/F-20261207-3.md`: the short-name rule cut product names at the first comma, giving "False beards" for hairpieces and "Metals" and "Fish" for other headings.
   - `reviews/ai-checks/F-20261207-5.md`: our own internal-id scanner reported 0 while event ids and file paths were still on the site, because it never looked for them.
   - Also `F-20261207-1.md` (3 candidates) and `F-20261207-4.md` (1).

## Optional, only if you have time

3. The new rules-of-origin sentence cites "(class, trade policy lectures)" with no date, because the class links file has no rules-of-origin entry. Tell the queue the lecture date if you know it.

## Still waiting on you (from earlier)

4. **Install poppler and rerun the blocs builder (task F-20261125-10).** One stored fact file still says 40% for WAEMU's rule where the WTO says 30%. The page and charts already use 30%, read straight from the WTO file. Steps are in the task notes. Skipping it does not change the site.
