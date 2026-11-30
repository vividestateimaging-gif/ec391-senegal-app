# Office hours with Professor Ramondo: prep sheet

Group 1, Senegal. Written Sun Nov 29 2026 for queue task T6.1. Aim for Tue Dec 1 at the latest (book through the Blackboard sign-up link). Bring the laptop with the site open. Every number below is copied from the live site, which the number checker re-derived on Nov 29 (3,591 of 3,591 match).

**Live site: https://ec391-senegal-app.vercel.app** (start on Home, then Answers by question at /answers)

## The site in one minute

- **What it is.** A web app on Senegal's trade and FDI. Every chart is built by our own code from raw files saved from her approved sources. The Methods page lists every file, URL and download date. The Prompt Log page holds every AI prompt.
- **Five headline findings (home page).**
  1. Exports moved toward commodities. Fuels, gold and other mining went from 13.0% of goods exports in 2003 to 53.6% in 2024. RCA is 14.9 in fish and 0.23 in manufacturing (2023). Heckscher-Ohlin fits only if natural resources count as factors, because Senegal is labour-abundant yet its RCA in apparel was 0.06 in 2023.
  2. Exports follow gravity. Her Problem Set 1 OLS says a partner with 10% more GDP buys about 8.2% more. The distance elasticity, -1.17, sits between her world estimates for 2000 (-1.12) and 2024 (-1.46). Land neighbours buy about 9.5 times what gravity predicts. PPML is the robustness check.
  3. In value chains Senegal mostly processes imported inputs: 27.0% foreign value added in gross exports in 2022 (OECD TiVA), and TiVA and Eora disagree, which the page shows.
  4. The oil and gas build-up made Senegal a top FDI destination for its size: 10.3% of GDP in 2024, rank 8 of 144 worldwide and 4 of 40 in Sub-Saharan Africa, mostly as loans from parent companies.
  5. Case study: "Senegal's oil arrived into a peg and a debt crisis." No Dutch disease is visible yet. The live risk is fiscal.
- **How we checked the AI.** Three independent checker agents re-derived every number, checked every claim against the source, and graded the site against her rubric. Mistakes they caught are logged for `AI-CHECKS.md`.

## Our 3 most important questions

1. **Can we use these sources, or should we keep our fallbacks?** (First time she sees these: the Nov 8 email was never sent. Cayden emails her Mon Nov 30 and asks in person Tue Dec 1.)
   - CEPII Gravity for distance, language and colonial ties. Our fallback is capital-to-capital distance from World Bank coordinates.
   - Official texts (ECOWAS, African Union and AfCFTA, USTR and the Federal Register, Senegal's Journal officiel) for dates and legal status only. Our fallback is the BCEAO chronology and the WTO databases.
   - Poverty line: we show both the $3.00 line (current World Bank) and the $2.15 line from her guidelines, in separate charts. Is that right, or does she want only one?
2. **Is the case study deep enough?** Production started in June 2024, so we frame it as "early evidence and the risks to watch", with 19 months in the annual data and 28 months in ANSD's monthly data. Would she rather see a comparison country (Ghana's oil since 2010 is the natural one), or more on the peg and the debt?
3. **GDP basis for the case study ratios.** We use World Bank WDI GDP for every "% of GDP" on the site, except some case study ratios (debt, current account, fiscal balance and a few others) and the IMF's 3.3% net FDI figure. Those use the IMF's, World Bank's or BCEAO's own GDP, because no approved file gives the 2024 and 2025 levels to divide by WDI GDP. Every chart footnotes it. Is that acceptable? (This depends on your Gate 3 answer to item 4. If you choose "switch to WDI GDP", drop this question.)

## Quick yes or no, if there is time

- Is a group of six fine? (Our sign-up row has six names.)
- Are there presentations? (We only build slides if she says yes.)
- Section 1 names the president but leaves out election details, since those exist only in news. Is that enough for "political system"?

## After the meeting

Write what she said in `reviews/ramondo-feedback.md` or an inbox note (`inbox/ramondo-reply.md`). The queue turns each point into a decision or a fix task.
