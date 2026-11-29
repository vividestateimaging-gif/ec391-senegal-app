# Candidate AI-CHECKS entries from D-AUDIT (design audit, Sun Nov 29 2026)

Written by the D-AUDIT agent while auditing the current main build (app/dist, built Nov 29). These are candidates. Cayden adds "Our take" before any of them goes into AI-CHECKS.md.

### [2026-11-29] Section 7 says Senegal "trades under" the AfCFTA, then says it does not yet trade under it
- **Section:** 7
- **What the AI said or produced:** The opening sentence of 7.2 on the trade policy page (content/s7.md, line 35) says "Senegal trades under 3 agreements in force", and names the AfCFTA as the third. The bold answer for row 7.2 in analysis/s7/takeaways.md says the same ("Senegal trades under 3 agreements in force: WAEMU and ECOWAS ... and the AfCFTA").
- **What was actually true:** Eight lines later the same section (content/s7.md, line 43) says Senegal ratified the AfCFTA but "does not yet trade under AfCFTA preferences (pending clearance)". Section 7.3 (line 67) and the 7.3 bold answer in analysis/s7/takeaways.md say the same: "Senegal is not yet trading under the agreement". The approved fallback fact is narrower: the WTO lists Senegal as a party to the AfCFTA, which is in force since 30 May 2019. That supports "is a party to 3 agreements in force", not "trades under 3 agreements". If Professor Ramondo does not clear the African Union and AfCFTA Secretariat sources (DECISIONS.md G1.9), the "does not yet trade" sentence would go and the loose opening claim would be left alone.
- **How we caught it:** Common sense while reading the section 7 page and its takeaways file side by side during the design audit (checking whether takeaways.md text could feed a "Key findings" box).
- **Fix:** Not fixed by this task (D-AUDIT is read-only outside reviews/design/). Suggested owner: the section 7 writer. Suggested wording: "Senegal is a party to 3 agreements in force", in content/s7.md 7.2 and the 7.2 row of analysis/s7/takeaways.md (through analysis/s7/write_text.py if that script writes the row).
- **Caught by:** D-AUDIT agent (claude-opus-5-5)
- **Our take:** (Cayden)

### [2026-11-29] Takeaways files and page text are not always written by the same script
- **Section:** 2, 6, 7, gravity (app design input)
- **What the AI said or produced:** The design-track note proposes "Key findings" boxes built from each section's analysis/<section>/takeaways.md, on the reading that takeaways.md and the page text say the same thing.
- **What was actually true:** analysis/s1, s3, s4, s5 and s9 write_text.py write both takeaways.md and the page text in content/. For s2, s6 and s7 write_text.py writes takeaways.md only, and analysis/gravity has no write_text.py. So for those four, takeaways.md can drift from the page, and no checker in wave 5 read takeaways.md as reader-facing text. The 7.2 entry above is one case where the takeaways file carries a loose sentence.
- **How we caught it:** grep of analysis/*/write_text.py for takeaways.md and content/ paths during the design audit.
- **Fix:** None needed now. The audit (reviews/design/audit.md) recommends building the Rubric map and Key findings from chart files and page headings that the checkers already read, not from takeaways.md, unless the takeaways text first passes the content checks.
- **Caught by:** D-AUDIT agent (claude-opus-5-5)
- **Our take:** (Cayden)
