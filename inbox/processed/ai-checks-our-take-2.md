# Our take, round 2 (approved by Cayden, apply to AI-CHECKS.md)

Drafted Mon Dec 7 2026 for FINISH-RUN Phase 1 item 8 (draft kept at `reviews/ai-checks/our-take-2-DRAFT.md`). Cayden pre-approved applying these on Dec 1, under NEEDS-YOU item 9's limits, and they are listed for him in the finish-run summary so he can object. If he edits a line later, his version wins.

Scope: every candidate in `reviews/ai-checks/F-20261129-5.md` to `F-20261129-11.md` (20 candidates) and the round-4 files `T5.1-r4.md`, `T5.2-r4.md`, `T5.3-r4.md` (11 candidates). That is 31 candidates. None of them already had a take: the 14 entries in `AI-CHECKS.md` (from `inbox/processed/ai-checks-our-take.md`, G3.14) come from other candidate files.

Six candidates are the same error seen twice, so they are merged into one entry each. That gives **25 entries, each with one take**. Two of the merged round-4 candidates were themselves wrong (T5.2-r4 #1 and T5.1-r4 #3). They must not go into `AI-CHECKS.md` as written. Their merged entry tells the story as "the checker said X, and that was wrong".

How the queue applies this: for each numbered entry, copy the candidate named first into `AI-CHECKS.md` in its template (newest at the bottom, dated as in the candidate file), add the merged candidate's "How we caught it" where one is named, and use the "Our take" line below. Then add the update line at the end of this file to the 2026-11-28 entry, without deleting anything.

---

## Section 9 and the timeline

1. F-20261129-5.md #1 | The claims checker said the BCEAO March 2026 report has no LNG-shipment statement. It does
Merges: T5.2-r4.md #1 ("A source was credited with a first-LNG-shipment date it does not contain"). That round-4 candidate was itself wrong, so it does not go in as written.
Our take: The claim checker said BCEAO's March 2026 report has no statement about the first LNG shipment, and we deleted that sentence because of it (G3.1). The fix agent then found the quote in paragraph 112 on PDF page 44, which our own builder had been checking against the saved file since Wave 1, so the checker's candidate was itself wrong (only its World Bank point held). We decided to restore the sentence, and it taught us that a checker's "not found" needs the same scrutiny as anything else.

2. F-20261129-5.md #2 | The checker's fix text said E12 should "keep ANSD", but ANSD was never an E12 source
Our take: The checker's fix text said E12 should "keep ANSD" as a source, and that wording went straight into our decision G3.2, but ANSD had never been one of E12's sources. The fix agent read the clean file before editing and added ANSD's May 2026 bulletin as a new source instead. It's small, but it shows AI wording can slip into our own decisions if we copy it without checking.

3. T5.1-r4.md #1 | Section 9 says a GDP-basis exception was "reviewed and kept" beyond what DECISIONS.md approved
Our take: The page said "We reviewed this exception and kept it" for revenue, the fiscal balance and other ratios before anyone had reviewed it, because our decision only covered debt and the current account. The number verifier checked every "% of GDP" against DECISIONS.md and caught it, and at Gate 3 we widened the exception to all of section 9's ratios (G3.4) since moving them to WDI GDP would mean redoing sections 9 and 6 with no 2025 WDI levels. An AI will describe a decision as made when it wasn't, so every "we decided" on the site has to point to a row in DECISIONS.md.

4. T5.1-r4.md #2 | A chart note calls two different deficit figures "matching"
Our take: The fiscal balance note called the WEO's 13.7% and the IMF staff's 13.4% for 2024 "matching", when only the 2025 figures match. The number verifier re-read both IMF sources and caught the 0.3 point gap, and the note now says "close to" (G3.5). It's a small thing, but the AI rounded off a difference to make the sentence sound tidier.

## Home page

5. F-20261129-10.md #2 | The home page put oil, gas and LNG into one start year
Our take: The home page said Senegal "began producing oil and gas in 2024", which squeezed three dates into one: first oil in June 2024, the first gas well on 31 December 2024 and LNG exports from May 2025. The claim checker flagged it and the fix agent checked each date in the saved BCEAO report and ANSD data, keeping BCEAO's own words. For our case study the timing is the whole point, so a summary that blurs dates is a real error.

6. T5.1-r4.md #7 | Numbers on the pages without the year they refer to
Our take: The page text gave numbers like the 4.5 labour abundance ratio and the 33% ECOWAS export share with no year, even though each one is a single-year value. The number verifier's scan flagged them, and we added the year to every such number on home, section 4 and section 5 (G3.10). A reader can't judge a number without knowing when it's from.

7. F-20261129-10.md #1 | The year scan flagged a home rank with no year, but the report left it out, and the scan checked less than it said
Our take: The checker's scan for numbers without a year skipped any paragraph with a year anywhere in it, even though its own description said it checked each sentence. So it missed the 18.9 million population (2025) and that the poverty ranks use each economy's latest survey, not 2021. The fix agent caught it by reading every home number against its chart, and the lesson is that a checker's description of itself isn't proof of what its code does.

## Section 2

8. T5.1-r4.md #4 | Nine B-READY topic rows shown without their sources
Our take: The B-READY chart showed ten topic rows but credited only one topic and the pillars, so nine rows had no source on the chart even though every value was right. The number verifier traced each row back to its file, and we added the nine sources (G3.7). Correct numbers still break our rule if the chart doesn't say where they came from.

## Section 4

9. T5.3-r4.md #1 | RCA heatmap prints the colour cap as if it were the value
Merges: F-20261129-7.md #1 ("The heatmap note sent readers to a table that did not hold the capped values"). Same defect, add its note finding to the Fix line.
Our take: The heatmap printed 5 in every cell above the colour cap, so Côte d'Ivoire's cocoa at 109 looked the same as a 5, and the note sent readers to a table that didn't have those values. The grader caught it by reading the rendered chart next to its own takeaway, and now the colours stop at 5 but every cell gives the true RCA. A setting meant only for colour ended up changing the numbers, which is easy to miss when nobody looks at the chart as a reader would.

10. F-20261129-11.md #1 | The heatmap's "numbers as a table" and its CSV also gave the capped 5, not only the cells
Our take: Even the table view and the CSV download gave 5, because one capped matrix fed the colours, the text, the tooltip and the table. The app builder found it by reading the code before changing the cell text, and now every printed value is the true one and the render test reads them all back. Fixing only the spot a checker points at isn't enough, you have to find everywhere else the same mistake flows.

11. F-20261129-7.md #2 | The grade report predicted what the HS 4 table would show, and the data disagreed
Our take: The grade report predicted which industries would top the HS 4 table, and two of its four guesses were wrong (frozen fish and cement are nowhere near the top five). We caught it because the agent ran the numbers before writing the page instead of copying the grader's sentence. An AI's prediction about data is a hypothesis, not a result.

12. F-20261129-7.md #4 | A naming rule would have called Senegal's zirconium exports "Niobium"
Our take: A shortcut that cut each product name at its first comma would have said Senegal exports "Niobium", when what it exports under that heading is zirconium ore. The agent caught it reading the script's output before the chart went on the page, and short names now come from Senegal's largest six-digit line. A rule that works for most names can be wrong for one, so we read the output, not just the code.

13. F-20261129-7.md #3 | A progress file said the labour note was "under 1,500 characters", but the shortening had never been run
Our take: A progress file said the labour note was under 1,500 characters with every fact kept, but the script had never been run and the note was really 1,623. The length check stopped the build on the first full run, and the note is now about 1,330 characters with the same facts. AI agents will report work as done when it was only planned, so we trust the check, not the progress note.

## Section 6

14. F-20261129-8.md #2 | The FDI cleaner dropped Sudan from the Sub-Saharan FDI lines for 2003 to 2011
Merges: T5.1-r4.md #5 ("Sub-Saharan FDI line drops Sudan for 2003-2011"), which is the same finding before the fix. Use it for "How we caught it".
Our take: The Wave 1 cleaner treated UNCTAD's "Sudan (...2011)" code as a country that no longer exists, so Sudan was missing from the Sub-Saharan FDI lines for 2003 to 2011. The number verifier caught it by rebuilding the regional line from the raw file, and the cleaner now maps that code to Sudan (G3.8). No rank or headline changed, but the regional comparison is now complete.

15. F-20261129-8.md #1 | The verifier sized Sudan's effect on the Sub-Saharan FDI line with a script that counted missing values as zero
Our take: The number verifier said adding Sudan raises the Sub-Saharan FDI line by 0.1 to 0.24 points, but its script counted missing values as zero, so the size was off (the real change is 0.10 to 0.15 points in 2003 to 2006, and in 2008 the line falls). The fix agent caught it by rerunning the verifier's script unchanged and comparing it with the chart before touching the cleaner. The checker had the direction right, but even our checkers' numbers need checking.

16. F-20261129-8.md #3 | Section 6 cited Ghana's 2025 debt share, a rescaled copy of its 2024 figures, as Ghana's latest value
Merges: T5.1-r4.md #6 ("A peer's '2025' debt share is a rescaled copy of 2024, under a 2003-2024 title"), the same finding before the fix.
Our take: Section 6 cited Ghana's 2025 debt share as its latest figure, but Ghana's 2025 positions in the IMF file are its 2024 values multiplied by exactly 1.41, so the share was a copy, and it sat outside the chart's 2003 to 2024 window. The number verifier caught it by recomputing every point from the raw file, and we now cite Ghana's 2024 value (G3.9). The last number in a dataset isn't always a new observation.

17. F-20261129-8.md #4 | The claim check put the UK sentence on "PDF p.30" of a different file from the one cited, so applying the fix literally would have broken the label
Our take: The claim checker said the UK row should cite PDF page 30 and we approved that (G3.12), but the row cited a different file, where page 18 was right. The fix agent checked both PDFs before editing and found the real problem, the table mixed page numbers from the chapter file and the full report, so all three rows now cite the full report. If we had applied the checker's fix word for word, we would have made a correct label wrong.

## Section 7

18. F-20261129-9.md #1 | The number checker said no BCEAO file gives WAEMU's 1 January 2000 customs-union date, but the BCEAO chronology does, in its 2000 row
Merges: T5.1-r4.md #3 ("WAEMU's customs-union date credited to BCEAO, which gives a different date"). That round-4 candidate was itself wrong, so it does not go in as written.
Our take: The round-4 number checker said the BCEAO gives a different date for WAEMU's customs union, and that candidate was itself wrong. The BCEAO chronology also gives 1 January 2000, on PDF page 86, but the year comes from the table row the entry sits in, which a flat text search can't see, so the checker only found the planned 1998 start. The fix agent found it by mapping the page layout, the chart credits the WTO as we decided at Gate 3, and we've now decided to add the BCEAO back as a second source.

19. F-20261129-9.md #2 | Wave 1 research notes moved "until further notice" from passports and free movement onto goods, and the site repeated it
Our take: Our AI-written Wave 1 research notes said goods from Mali, Burkina Faso and Niger keep ECOWAS treatment "until further notice", but in the ECOWAS statement that phrase is about passports and free movement, not goods. The claim checker flagged it and the fix agent traced it back to the research notes, and the site now says "until ECOWAS settles the terms of its future relationship with them". The substance was right but the quote was attached to the wrong lines, which is why we quote primary texts directly.

## Gravity

20. F-20261129-6.md #1 | "No DESTA withdrawal file is in the project" was itself wrong: two saved DESTA files record Mauritania's 2000 withdrawal
Merges: T5.2-r4.md #2 ("The gravity page says no saved source dates Mauritania's ECOWAS withdrawal, but the saved DESTA list does"). It is the Nov 29 catch, use it for "How we caught it".
Our take: Our Nov 28 entry said the 2000 date came from the model's memory because no DESTA withdrawal file was in the project, and that was wrong, since two saved DESTA files record it. The claim checker found the list of treaties on Nov 29, the fix agent found the second file, and the gravity page now cites DESTA's entry 367_1 with its file and row (G3.3). The original wording was sourced all along, it just never named the file, which is what let a later check call it made up.

21. T5.3-r4.md #2 | A footnote promises confidence intervals that the chart never draws
Our take: The gravity chart's note said the 95% confidence intervals were in each bar's label, but the site never draws those labels, so the note pointed at nothing. The grader caught it from a browser console warning and the rendered chart, and the note now states each interval directly (G3.18). The AI described what it put in the file, not what a reader actually sees.

22. F-20261129-6.md #2 | (Minor) The first draft of the shortened footnote pointed readers to the wrong place for the class benchmarks
Recommendation: optional. It is a real AI error but a small one, caught by the same agent before anyone saw it. Keep it only if you want the full record.
Our take: When the agent shortened the gravity footnote, it told readers the class benchmarks were under "Data and limits", where they aren't. It caught this itself by reading the footnote against the section it pointed to, and the pointer now names the right place. Shortening text is where facts and pointers quietly break, so every cut gets read back.

## App

23. F-20261129-11.md #2 | Our render check passed a color bar label that was never drawn, and then one that was drawn sideways
Our take: Our automated render check passed the "5 or more" label twice, once when Plotly had silently dropped it on phones and once when it was drawn sideways. Both times we only caught it by looking at the phone screenshots instead of trusting the PASS lines. A check is only as good as what it measures, so the checks now read what is actually drawn on screen.

24. F-20261129-11.md #3 | The phone test never looked at radar axis names, and one ran off the edge at 320 px
Our take: The phone test said it checked every axis label, but it skipped radar labels, so "Government Effectiveness" running 1.4 px off a 320 px screen never showed up. The app builder found it by measuring every radar label while fixing a different clip, and the test now covers radar labels on phones and laptops. A test that claims "every label" has to be read to see what it really covers.

25. F-20261129-11.md #4 | The "approved" host lists in the app and the validator were wider than SOURCES.md
Our take: The chart validator and the Methods page approved all of un.org and upenn.edu, which is wider than the sources we actually cleared in SOURCES.md. Nothing on the site used those hosts, but the list would have let an uncleared source through. The claim checker caught it, and the Methods page (F-20261129-11) and the validator (F-20261130-1) now match SOURCES.md.

---

## Update line for the 2026-11-28 entry

Add under the existing Nov 29 update in the 2026-11-28 entry ("'Mauritania withdrew from ECOWAS before 2003' was a fact the AI knew, not one it looked up"). Do not delete or change anything already there.

- **Update Dec 7 (Cayden):** The first two lines of this entry, and my take, were wrong. A DESTA withdrawal file is in the project after all (`data/raw/desta/desta_dyadic_withdrawal_02_03.csv`, the Mauritania and Senegal row at line 936), next to DESTA's list of treaties (entry 367_1, year 2000). So the 2000 date was sourced, not remembered. What the original wording lacked was the file path and row. See the later entry on the DESTA files (F-20261129-6).
