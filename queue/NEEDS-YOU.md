# Needs you (updated Thu Dec 10, about 1am ET)

**Final deadline Fri Dec 11, 11:59pm ET.** The final recheck (T6.3) is done. It found one wrong number and one missing footnote and nothing else wrong. The next round fixes both, redeploys, then builds Packet 3. Nothing freezes until you mark the group review done in the inbox.

## What the final recheck found

- **Numbers:** 1,079 of 1,088 checks match. One is wrong. Section 4 says "of the 29 industries, 8 rose by a quarter or more and 13 fell by a fifth or more". By those thresholds the counts are 10 and 16. The 8 and 13 only count the rows labelled Rising and Falling. Fix task F-20261210-1 makes the sentence true, using counts computed in code.
- **Claims:** 90 of 94 supported, none wrong, none unsupported. The three labeled official-text facts in section 7 carry the exact label everywhere. No pending-clearance wording is left.
- **Grade as Ramondo:** 92 of 100 on the part a checker can see.
- **One decision missed:** the s9 "what to watch" table gives IMF and World Bank "% of GDP" figures without the note that they use each source's own GDP (G3.4). Fix task F-20261210-2 adds it.
- Reports: `reviews/verify-report.md`, `reviews/claims-report.md`, `reviews/grade-report.md`.

## Optional, only you can do

1. **Open one ANSD bulletin by eye.** The site says ANSD first records LNG exports in May 2025. The saved bulletin's product tables are images, so no script can read them. Open `data/raw/ansd/bmsce_2025_05.pdf` and look for the LNG (GNL) line. BCEAO's March 2026 report already confirms 2025 LNG exports, so this is extra proof only.
2. **Check one Mining Code clause.** Section 7 says the state can negotiate "up to 25% more" on top of its free 10% stake. The 10% is confirmed in the WTO 2017 review (annex para 4.31). The 25% part was cut off when the text was extracted. Open the annex at para 4.31 and tell the queue to keep or drop "up to 25% more".
3. **Confirm the HDI online.** Open https://hdr.undp.org/data-center/specific-country-data#/countries/SEN and check 0.530 (2023). It matches the saved UNDP file. The UNDP page needs a browser.

## Small things the checkers noted (not fixed, tell the queue if you want any)

4. The CEAO treaty is dated 1973 in the s7 agreements table, following DESTA as its note says. The BCEAO chronology cited in the same row says 3 June 1972.
5. Four takeaway lines give a value without its year or unit: two in section 4 (resource rents and human capital, apparel RCAs), Cabo Verde's 11.9% tariff in section 7, and "debt near 128%" in section 9.
6. Three poverty and Gini charts (s2-gini, s2-poverty-215, s2-poverty-300) list a template source link with a placeholder in it. It matches the manifest, but clicking it gives an error.
7. The grader's top optional ideas (about +1 to +3 points in total): name the foreign firms in section 6 from IMF and BCEAO tables, fold some secondary charts, put the accent on Côte d'Ivoire in 12 chart files, and add a WTO SPS and TBT table or an OEC complexity rank. See `reviews/grade-report.md`.

## For the AI-CHECKS page

8. New candidates waiting for your "Our take": `reviews/ai-checks/T6.3-T5.1.md` (the wrong s4 count and two flags), `T6.3-T5.2.md` (one note) and `T6.3-T5.3.md` (one note). That makes about 28 in total with the 24 from earlier rounds. Put your takes in an inbox note and the queue copies them in.

## Still waiting on you (from earlier)

9. **AGOA date, optional.** The page cites only the public law, but the code takes "31 December" from a Federal Register proclamation. The date is right either way.
10. The rules-of-origin sentence in section 7 cites "(class, trade policy lectures)" with no date. Tell the queue the date if you know it.
11. **Install poppler and rerun the blocs builder (task F-20261125-10).** One stored fact file still says 40% for WAEMU's rule where the WTO says 30%. The page already uses 30%. Steps are in the task notes.

## Coming next (no action)

Next round: F-20261210-1 (section 4) and F-20261210-2 (section 9), then the redeploy, then Packet 3. When the group review is done, put a note in the inbox saying so (P3-SEND), and the freeze and bundle follow. Before you upload, check that the GitHub repo is still public so the Methods repo link works.
