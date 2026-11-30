# Gate 3 questions (written Sun Nov 29 2026, after fix round 3 of 3)

The fix loop (T5.4) has used all three rounds, so it stops here. This file lists what the final re-check left open. Approve, change or drop each item. An inbox note like "Gate 3: 1 yes, 2 yes, 3 drop" is enough. Every approved item becomes a fix task in the next round.

## Where the site stands

| Check | Target | Result (round 4 re-check, Nov 29) | Report |
|---|---|---|---|
| Numbers (T5.1) | 0 mismatches | **Met.** 3,591 numbers re-derived, 3,591 match, 0 untraceable. 621 of 621 chart sources match the manifest. 15 of 15 headline numbers still agree with the live sites | `reviews/verify-report.md` |
| Claims (T5.2) | 0 failed | **Not met.** 130 claims, 127 supported, 2 wrong, 1 unsupported. All three are citation wording around correct facts | `reviews/claims-report.md` |
| Grade (T5.3) | 90+ on the visible 80% | **Met.** 72 of 80 = 90.0 of 100 | `reviews/grade-report.md` |

The chart validator passes 144 of 144.

## A. Failed claims (fix these to meet the target)

1. **s9 credits the BCEAO March 2026 report with the first LNG shipment in 2025.** The report says no such thing. ANSD's monthly bulletin (LNG line from May 2025) does support the fact. Proposed fix: delete the sentence in `content/s9.md` "A note on sources", and drop the BCEAO March 2026 report from the s1-timeline-events E12 sources. Owner: case-study-lead (s9) and section-analyst (s1), re-running their scripts. Claims report failed claim 1.
2. **s1-timeline-events E12 cites the World Bank June 2024 update for the 2025 LNG shipment.** That update only expected it. Proposed fix: keep ANSD and BCEAO's 2024 report (first GTA well 31 Dec 2024) as the row's sources, and drop the June 2024 update or cite it only for the expectation. Owner: section-analyst (s1). Failed claim 2. Can go in the same task as item 1.
3. **The gravity page says no saved source dates Mauritania's ECOWAS withdrawal.** DESTA's list of treaties (saved, in the manifest) records it in 2000. Proposed fix: "DESTA's list of treaties records Mauritania's withdrawal in 2000, so it is not an ECOWAS partner in our 2003 to 2024 sample", in `content/gravity.md` and the gravity-coefficients note. The regression does not change. Owner: section-analyst (gravity). Failed claim 1b.

## B. Rule question only you can settle

4. **D2 reach.** D2 lets section 9 use IMF, World Bank or BCEAO GDP for debt and current account ratios only. Section 9 also uses them for revenue, the fiscal balance, exports, the trade balance, net FDI and primary income. The home page and section 6 also quote the IMF's 3.3% net FDI. The s9 page says "We reviewed this exception and kept it", but no decision says so. Reply "widen D2" (we add a decision row and nothing on the site changes) or "switch to WDI GDP" (the case-study-lead and section 6 recompute). This was already on your list after round 2. Verify report F1.

## C. Accurate numbers with loose wording (recommended, small)

5. **s9-fiscal-balance** says the WEO deficit (13.7% in 2024) is "matching" IMF staff (13.4%). Only 2025 matches. Reword to "close to". Verify F2.
6. **s7-integration-stages** credits WAEMU's customs-union date (1 Jan 2000) to the BCEAO. The date comes from the WTO RTA database, and the BCEAO chronology gives 1 Jan 1998 as the planned start. Credit the WTO, and consider building the bloc dates from `data/clean` instead of typing them in `config/peers.json`. Verify F3.
7. **s2-bready-topics** is missing source entries for nine topic series. The values match and the files are in the manifest. Add the sources. Verify F4.
8. **s6-inflows-gdp** drops Sudan from the Sub-Saharan line for 2003 to 2011 (UNCTAD code 736). The line is 0.1 to 0.24 points too low in those years. The 2015 to 2024 headline is not affected. Map 736 to SDN in the cleaner. Verify F5.
9. **s6-debt-share-stock** says 2003 to 2024 but plots Ghana in 2025, and Ghana's 2025 value is a rescaled copy of 2024. Cite Ghana's 2024 value. Verify F6.
10. **Years missing in page text.** The ECOWAS 0.5% and 33% on home (2024), the abundance ratios 4.5 and 0.84 (2023), three s5 figures (2022) and the human capital rank (2023). Add the year. Verify F7.
11. **s9-debt** label. Name the IMF series ("IMF analytical group") because the IMF's regional series runs 1.7 to 4.2 points higher. Verify F8.
12. **Claim caveats.** Home "began producing oil and gas in 2024" becomes "first oil in June 2024, first gas at the very end of 2024 and LNG exports from 2025". s7 7.7 "until further notice" becomes "until ECOWAS settles the terms of its future relationship with them". The s6-rank-exclusions UK row page label becomes PDF p.30. The Methods host list should mirror SOURCES.md. Claims report section 3.

## D. Grader's top fixes (each raises the score)

13. **Close the pending clearances** with Ramondo, or tell us to use the fallbacks for good (about +1.5). Only you can do this.
14. **Write "Our take" on the AI-check candidates** so the Prompt Log page stops saying "No entries yet" (about +1.0). 11 new candidates this round: `reviews/ai-checks/T5.1-r4.md` (7), `T5.2-r4.md` (2), `T5.3-r4.md` (2). Only you can do this.
15. **Three chart defects** (about +1.0): the RCA heatmap prints the colour cap "5" instead of the real value, the radar's bottom label is clipped at laptop width, and the first line of each footnote should show without a click. Owner: app-builder, plus section-analyst for the heatmap file.
16. **RCA at HS 4** for the top five and the decade shift (about +0.5). Owner: section-analyst (s4).
17. **Shorter pages** (about +0.5): fold each "A note on the data" block and put the case study's watch table right after the verdict. Touches page text, so it needs your yes. Owner: research-writer and app-builder.
18. **Small fixes**: shorten the seven notes over 1,500 characters, use one legend entry per country on the FDI charts, and drop the confidence-interval sentence from gravity-peer-distance-elasticity (the site's one console warning).

## Online checks only you can do

ANSD failed a certificate check, and UNCTADstat and the UNDP data centre would not load for the checker. Their numbers match our saved files. Opening each in your browser closes the loop.
