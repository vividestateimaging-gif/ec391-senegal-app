# Candidate AI checks from D-BUILD (design build, Sun Nov 29 2026)

Candidates only. Cayden decides whether each goes into AI-CHECKS.md and writes "Our take".

### [2026-11-29] My first section highlighter missed jumps to a section
- **Section:** app
- **What the AI said or produced:** D-BUILD's first version of the "part on screen" marker (app/src/components/SectionNav.tsx, design item 4) watched only a thin band near the top of the screen with an IntersectionObserver, on the assumption that every heading passes through that band as the reader scrolls.
- **What was actually true:** A jump (a link to a section such as /trade#3-4, or a reload halfway down a page) moves headings across the band in one step. A heading that is below the band before the jump and above it after was never inside it, so the browser never called back and no part was marked. Seen on /trade: after a scroll straight to the 3.4 chart, the side navigation marked nothing.
- **How we caught it:** Screenshot review of the built site (shoot-charts.mjs, then reviews/design/scratch/D-BUILD/probe.mjs, which reads the marked part after each jump).
- **Fix:** The observed region now runs from far above the page down to the reading line, so the state is "above the line or not" and every crossing, however large, calls back. The probe then read "3.4 Who Senegal trades with" after the jump, "Limits" after /case-study#limits, and "3.7" at the gravity part. The render test now checks the marked part after the /case-study#limits jump.
- **Caught by:** D-BUILD (Claude Opus 5.5), self-check
- **Our take:** (Cayden)

### [2026-11-29] The design audit's list of render-test points for the card change missed one check
- **Section:** app
- **What the AI said or produced:** reviews/design/audit.md (D-AUDIT), item 1 and "Checks D-BUILD must keep green": moving "Answers question 3.1" from the chart file line up to the title keeps the render test green as long as the classes .chart-units, .chart-note, .chart-sources, .chart-rank and .chart-takeaway stay.
- **What was actually true:** app/scripts/test-render.mjs also checks the field fixtures with `f.meta?.includes('Answers question 9.2.')`, reading the question number from the file line (.chart-meta). Moving the label as the audit asked would have failed that check, while the audit's list said nothing about it.
- **How we caught it:** D-BUILD read the whole render test before changing the card, then moved the check to the new label (.chart-questions) and added that label to the test's internal-id scan. The test passed 492 of 492 after the change.
- **Fix:** test-render.mjs now reads the label above the title (commit abe539c on the design branch). No page text or chart file changed.
- **Caught by:** D-BUILD (Claude Opus 5.5)
- **Our take:** (Cayden)
