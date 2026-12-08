# AI Checks: where we caught AI output being wrong

Ramondo requires us to "analyze AI output critically." This file is our record of it, submitted alongside the prompt log.
Add an entry every time an AI output turns out to be wrong, misleading, unsupported, or not from an approved source.
Never delete entries. Newest at the bottom.

**Who can add:** anyone on the team, and the checker agents. Cayden reviews every entry and adds "Our take" in his own words.

---

## Template (copy this block)

### [YYYY-MM-DD] Short title
- **Section:** (1-7, 9, gravity, app)
- **What the AI said or produced:**
- **What was actually true:** (with the source and where in it)
- **How we caught it:** (cross-check vs source, number-verifier, a teammate, common sense, her lecture)
- **Fix:** (what changed, which file or chart)
- **Caught by:** (name or agent)
- **Our take:** (one or two sentences on why it happened and what it teaches us about using AI for data work)

---

## Entries

The first 14 entries were copied on Nov 29 2026 from the agents' candidate files in `reviews/ai-checks/` (named in each "Caught by" line). "Our take" is Cayden's own wording from `inbox/processed/ai-checks-our-take.md`.

### [2026-11-07] The plan asked for WGI "percentile rank", which no longer exists
- **Section:** 2
- **What the AI said or produced:** The AI-written task plan asked for the six Worldwide Governance Indicators as "estimate and percentile rank".
- **What was actually true:** The WGI 2025 methodology revision dropped percentile ranks and recalculated every year back to 1996. The 2026 update reports an estimate (about -2.5 to +2.5) and a 0-100 governance score, which is a linear rescaling, not a percentile (World Bank, "The Worldwide Governance Indicators 2025 Methodology Revision", section 3.3 and Annex 1. The bulk file `data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx` has no percentile column).
- **How we caught it:** Listing the WGI series in the World Bank API, then reading the methodology document and the bulk file headers.
- **Fix:** `data/clean/gov_wgi.csv` carries the estimate and the 0-100 score. Every governance rank on the site is computed from the estimate, "of N", with 1 as best.
- **Caught by:** T1.1 data-puller agent (Opus 5.5), `reviews/ai-checks/T1.1.md`
- **Our take:** The AI planned the governance section from how the World Bank data looked a few years ago, not how it looks now. Lesson for us: check the live source before trusting an AI's description of what a dataset contains.

### [2026-11-07] The "$2.15 a day" poverty line in the plan is out of date
- **Section:** 2
- **What the AI said or produced:** The AI-written plan listed "poverty $2.15" as the WDI series to pull, treating `SI.POV.DDAY` as the $2.15 line. (Her guideline row 2.2 also says $2.15.)
- **What was actually true:** Since the World Bank's June 5, 2025 update, `SI.POV.DDAY` is the $3.00 a day line in 2021 PPP, which replaces the $2.15 line (World Bank factsheet "June 2025 Update to Global Poverty Lines"). Senegal 2021 is 17.9% at $3.00 and 9.9% at $2.15.
- **How we caught it:** Checking the live series name in the World Bank API, then comparing values across WDI archive versions (202207, 202504, 202506, 202607).
- **Fix:** `data/clean/macro_poverty.csv` holds both lines ($3.00 current, $2.15 from the April 2025 archive). Section 2 shows them in separate, clearly labelled charts (decision G1.6).
- **Caught by:** T1.1 data-puller agent (Opus 5.5), `reviews/ai-checks/T1.1.md`
- **Our take:** The AI (and even the guidelines) used the old $2.15 line, but the World Bank switched to $3.00 in June 2025, and the two give 9.9% vs 17.9% poverty for Senegal. A model's knowledge has a cutoff, so anything that changes over time has to be checked against the current source.

### [2026-11-07] The plan expected BACI to match WDI "within a few percent". For Senegal's imports it is off by 31% to 56%
- **Section:** 3, also 4 and gravity
- **What the AI said or produced:** The AI-written plan set the test "Senegal exports and imports by product and partner reconcile with WDI totals within a few percent", and the task prompt suggested any gap would come from CIF/FOB valuation.
- **What was actually true:** For 2003 to 2023, BACI's Senegal imports are 30.8% to 56.1% above WDI goods imports (median 39.8%), and 17% to 24% above Senegal's own Comtrade report for 2022 to 2024. Valuation would make BACI smaller, not bigger. In 2024 China alone is 1.16 bn of the 2.78 bn USD gap (`data/clean/trade_sen_baci_vs_wdi.csv`, `data/clean/trade_sen_gap_2024_by_hs2_partner.csv`).
- **How we caught it:** Comparing BACI totals with WDI and with Senegal's Comtrade totals year by year, then by chapter and partner for 2024.
- **Fix:** WDI for trade levels (openness, balance), BACI for shares, RCA and gravity (decision G1.5). The gap is explained on the site as a data-quality point.
- **Caught by:** T1.2 data-puller agent (Opus 5.5), `reviews/ai-checks/T1.2.md`
- **Our take:** The AI's assumption sounded reasonable, so it would have been easy to never test it. We only found the gap because we compared the two sources directly, and now the site explains why they differ instead of hiding it.

### [2026-11-08] First partner chart said India "rose fastest" when India's export share fell
- **Section:** 3
- **What the AI said or produced:** The first `charts/s3-partner-shares.json` takeaway said "China, India rose fastest: China from 1.5% in 2003 to 15.0%, India from 12.9% in 2003 to 9.9%". The code took the second and third largest destinations in 2024 and called them the fastest risers.
- **What was actually true:** India's share fell from 12.9% to 9.9% (`data/clean/trade_sen_partner_year.csv`). The two biggest increases were China (1.5% to 15.0%) and Mali (10.3% to 19.2%).
- **How we caught it:** Reading the generated takeaway next to the numbers it quoted. The sentence contradicted itself.
- **Fix:** `analysis/s3/partners.py` computes the change in share for each partner and names the two largest rises and the largest fall.
- **Caught by:** T2.3 section-analyst (Fable 5.1), self-review, `reviews/ai-checks/T2.3.md`
- **Our take:** The code grabbed the 2nd and 3rd biggest partners and the AI wrote "rose fastest" over them, so the sentence contradicted its own numbers. Reading every AI sentence next to the numbers it quotes is the cheapest check there is, and it caught this right away.

### [2026-11-09] Section 9 labeled HS 2711 "Natural gas" while Senegal's 2019-2024 HS 2711 exports were almost all butane
- **Section:** 9 (chart s9-export-mix)
- **What the AI said or produced:** The HS 2711 series was named "Natural gas (HS 2711)", which made it read as if Senegal exported natural gas before the GTA field started.
- **What was actually true:** HS 2711 is "petroleum gases and other gaseous hydrocarbons". In BACI, liquefied butanes (271113) were at least 98.7% of Senegal's HS 2711 exports in every year from 2019 to 2024, and LNG (271111) was close to zero. ANSD first records LNG exports in May 2025 (`data/clean/trade_sen_hs6.parquet`, `data/raw/baci/product_codes_HS02_V202601.csv`).
- **How we caught it:** Reconciling section 3's 13.5% (crude only) with section 9's 13.6% (crude and gas) for 2024. A gas share in the year before any LNG did not fit.
- **Fix:** The series is now "Petroleum gas (HS 2711)", the note states the butane share, and `analysis/s9/oil_arrival.py` stops the build if the main HS 2711 line is ever natural gas.
- **Caught by:** queue orchestrator (T2.10 merge), `reviews/ai-checks/T2.10.md`
- **Our take:** The AI went with the obvious label for the product code, but the 6-digit data showed it was butane, not natural gas. For our oil and gas case study that difference matters, because LNG exports only started in 2025.

### [2026-11-18] First drafts of the section 4, 5 and 6 pages passed both checkers with wrong words around right numbers
- **Section:** 4, 5, 6
- **What the AI said or produced:** Six wrong sentences around correct numbers, for example "Senegal's new advantages are minerals and fuels, not new manufactures", that first oil cut every non-fuel RCA "by about 21% in 2024 against 5% in 2023" as if oil caused both, and a greenfield project defined as "a new plant or office".
- **What was actually true:** Ceramics (HS 69), one of the three new advantages since 2013, is a manufacture (s4-rca-shift-table). The 5% cut in 2023 came from refined fuel exports before any crude was shipped (s4-rca-fuels-effect). The class definition of greenfield is "a new plant" (`config/class_links.json`, Sep 10).
- **How we caught it:** A sentence-by-sentence reread of each page against the cited charts after both automated checks had passed. `check_cited_numbers.py` confirms each number is in a cited chart but cannot judge the words around it.
- **Fix:** All six corrected in `content/s4.md`, `content/s5.md` and `content/s6.md` before the pages were ticked.
- **Caught by:** T3.4 section-analyst, checking its own output, `reviews/ai-checks/T3.4.md`
- **Our take:** Our automated checks confirmed every number but couldn't judge the sentences around them, so wrong claims passed. That's why we added a human-style reread and an independent claim checker, because a correct number can still sit inside a false sentence.

### [2026-11-24] The case study said no approved source names the oil operators, but two approved reports the project already used give names, shares and barrels per day
- **Section:** 9
- **What the AI said or produced:** `content/s9.md` said "No approved source in the project gives the first LNG cargo date, the operators' names or shares, barrels per day or the price Senegal receives".
- **What was actually true:** IMF Country Report 19/28, already cited on the page, has Table 1 with each block's operator, partners and shares, and paragraph 9 gives "around 100,000 barrels per day". BCEAO's 2024 balance of payments report (Box 3, PDF p.25) names Woodside, MODEC and Subsea7 at Sangomar, and BCEAO's September 2024 monetary policy report (PDF p.26) gives a capacity of 34,000 barrels a day. Only the shares at first oil and the first LNG cargo date were really missing.
- **How we caught it:** Following up an earlier candidate, then searching every saved raw file for the firms' names, "barrels per day", "barils", "cargo", "LNG" and "GNL".
- **Fix:** Three checked rows in `data/clean/s9_case_timeline.csv`, a "Who owns the fields" paragraph on the page, and a "not stated" list that now holds only the two items no source gives.
- **Caught by:** section-analyst agent (F-20261118-4), `reviews/ai-checks/F-20261118-4.md`
- **Our take:** The AI said "no source has this" without actually searching, even though the answer sat in a report we already cited. Claims that something doesn't exist need checking just as much as claims that it does.

### [2026-11-25] WAEMU's rule of origin was given as 40% value added, from a summary of the 1994 treaty, while the 2017 WTO review gives 30%
- **Section:** 7
- **What the AI said or produced:** The Wave 1 policy pull wrote "value added at least 40% of ex-factory price" from the WTO's factual presentation of the WAEMU customs union, and section 7 put it on `s7-integration-stages` and the page.
- **What was actually true:** That presentation summarises the 1994 treaty annex and warns "These percentages may be modified by the Council of Ministers". The 2017 WTO Trade Policy Review of WAEMU (para 3.35, PDF p.36) gives "a change in the first four digits of the HS tariff heading or community value added of 30% or more".
- **How we caught it:** The claim checker compared the cited summary with the newer approved source on file, then the fix task re-read both passages from the saved PDFs with code.
- **Fix:** `analysis/s7/tpr_facts.py` reads both rules from the PDFs. The chart and page give the 2017 rule and keep 40% as dated history.
- **Caught by:** T5.2 claims checker, confirmed by section-analyst (F-20261125-4), `reviews/ai-checks/F-20261125-4.md`
- **Our take:** The AI used an old summary instead of the newest official review. Rules change over time, so for policy facts we now go to the most recent primary source and keep the old number only as history.

### [2026-11-25] The HIPC completion point was dated March 2004 from the staff paper that only recommended it
- **Section:** 1
- **What the AI said or produced:** Timeline event E04 was dated "2004-03" from an IMF and IDA document dated March 26, 2004, and the timeline showed "Mar 2004".
- **What was actually true:** That document says "The staffs of the IMF and IDA are of the view that Senegal has broadly met the conditions needed to reach the completion point", a recommendation to the Boards. IMF Press Release No. 04/78 (April 19, 2004) says "Senegal has reached its completion point".
- **How we caught it:** The claim checker read the cited document's first page. The fix task saved the press release and checked its wording with code.
- **Fix:** E04 is dated April 2004 from the press release. `s1-timeline-events` and `s1-income-timeline` show "Apr 2004".
- **Caught by:** T5.2 claims checker, fixed in F-20261125-4, `reviews/ai-checks/F-20261125-4.md`
- **Our take:** The AI read the date on a staff recommendation as the date of the decision. The IMF press release a month later is the real milestone, which taught us to separate "recommended" from "approved" in official documents.

### [2026-11-25] Section 9 world ranks used the wrong set of economies (two World Bank economies lost, Taiwan counted)
- **Section:** 9
- **What the AI said or produced:** The case-study code matched IMF country codes to the World Bank list as they were. Kosovo (IMF UVK) and West Bank and Gaza (IMF WBG) dropped out, and Taiwan, which has no World Bank region, was counted. The section's own re-check used the same group, so it passed.
- **What was actually true:** Under the stated rule the ranks are, for example, current account 95 of 193 (not 96 of 192) and debt 182 of 191 (not 181 of 190). Every Sub-Saharan rank was already right (`data/raw/imf/datamapper/`, `data/clean/regions.csv`).
- **How we caught it:** The number verifier rebuilt the ranks from the raw files.
- **Fix:** `analysis/s9/common.py` maps IMF codes to World Bank codes before ranking and counts only economies with a World Bank region. `check_numbers.py` re-derives seven ranks with the stated rule.
- **Caught by:** number-verifier (T5.1), fixed by case-study-lead (F-20261125-3), `reviews/ai-checks/F-20261125-3.md`
- **Our take:** The rank code matched country codes as-is, so Kosovo and West Bank and Gaza fell out and Taiwan got counted. Senegal barely moved, but almost every "of N" was off by one, and only re-deriving the ranks from raw files caught it.

### [2026-11-28] "Mauritania withdrew from ECOWAS before 2003" was a fact the AI knew, not one it looked up
- **Section:** gravity
- **What the AI said or produced:** The gravity code and page said Mauritania "withdrew in 2000, recorded in DESTA's withdrawal file". No DESTA withdrawal file is in the project.
- **What was actually true:** The coding (Mauritania not an ECOWAS member for 2003 to 2024) was right. The saved 2017 WTO review lists the 15 ECOWAS members without Mauritania (footnote 14). But the cited "withdrawal file" did not exist, so the date came from the model's memory.
- **How we caught it:** The claim checker searched every saved source for the withdrawal and found no such file.
- **Fix:** The gravity code checks the WTO member list. The page said no saved source dates the withdrawal. Update Nov 29: the next claim check found that DESTA's list of treaties, which we did save, does record the withdrawal in 2000, so that sentence was itself too strong. Fix task F-20261129-6 cites DESTA's list for the 2000 date.
- **Caught by:** T5.2 claims checker, confirmed by F-20261126-5, `reviews/ai-checks/F-20261126-5.md`
- **Our take:** The coding was right, but the AI cited a "DESTA withdrawal file" that doesn't exist in our project. That is the scariest kind of AI error, a real-sounding source for a fact it remembered, and it's why we check every citation.
- **Update Dec 7 (Cayden):** The first two lines of this entry, and my take, were wrong. A DESTA withdrawal file is in the project after all (`data/raw/desta/desta_dyadic_withdrawal_02_03.csv`, the Mauritania and Senegal row at line 936), next to DESTA's list of treaties (entry 367_1, year 2000). So the 2000 date was sourced, not remembered. What the original wording lacked was the file path and row. See the later entry on the DESTA files (F-20261129-6).

### [2026-11-29] Section 4's typed heading names: "wigs and other articles of human hair" for a heading that is 98% synthetic hairpieces
- **Section:** 4
- **What the AI said or produced:** The section 4 analyst typed a dictionary of heading names into `analysis/s4/common.py`. The chart and page said "HS 67 is 99% wigs and other articles of human hair".
- **What was actually true:** 98.0% of Senegal's 2023 exports under heading 6704 are line 670419, "False beards, eyebrows and eyelashes, switches and the like: of synthetic textile materials". Articles of human hair (670420) are 0.1% (`data/clean/trade_sen_hs6.parquet`). No clean file fed the typed names, which broke rule 1.
- **How we caught it:** Applying section 3's naming rule, which needs each heading's largest six-digit line, and reading the description the data returned.
- **Fix:** The typed dictionary is deleted. Section 4 names every heading from `data/clean/hs_names.csv` with the same rule as section 3, and a check fails if the two sections name a heading differently.
- **Caught by:** section-analyst (F-20261126-12, Fable 5.1), `reviews/ai-checks/F-20261126-12.md`
- **Our take:** An AI typed product names from memory instead of pulling them from the data, and our top RCA product turned out to be synthetic hairpieces, not human hair wigs. It showed us that anything typed by an AI, even a label, has to trace back to a file.

### [2026-11-29] Law 2017-07: the site said zone firms "lose their approval", the law says the approval "may be withdrawn"
- **Section:** 7
- **What the AI said or produced:** `content/s7.md` and `s7-sez-regime` said zone firms "lose their approval if they miss the export threshold".
- **What was actually true:** Loi n° 2017-07, Article 3 (PDF p.2 of `data/raw/sez_official/faolex_sen165641.pdf`): "L'agrément accordé aux entreprises exonérées peut faire l'objet de retrait pour non-respect des critères d'éligibilité, notamment celui relatif au seuil d'exportation." Withdrawal is possible, not automatic.
- **How we caught it:** The claim checker flagged that no quote had been recorded. The fix task read the saved PDF with code to find it.
- **Fix:** Both now say firms "can have their approval withdrawn if they miss the export threshold".
- **Caught by:** fixer agent (F-20261129-1), after the claims checker's caveat, `reviews/ai-checks/F-20261129-1.md`
- **Our take:** One word changed the meaning of the law, from automatic to possible. AI summaries tend to make rules sound firmer than they are, so we quote the legal text itself for anything about policy.

### [2026-11-29] Our own number check locked in the loose wording instead of testing the claim
- **Section:** 7
- **What the AI said or produced:** The section 7 re-check script (`analysis/s7/check_numbers.py`) passed the agreement count only if the takeaway started with the exact words "Senegal trades under 3 agreements".
- **What was actually true:** The WTO status supports "Senegal is a party to 3 agreements in force", not "trades under", because Senegal does not yet trade under the AfCFTA. A check that matched the wording could only confirm the sentence as written.
- **How we caught it:** Common sense while fixing the wording. A search for "trades under" found the phrase inside the check itself.
- **Fix:** The check now tests the count with the new wording and fails if the takeaway says Senegal trades under all 3. The build stops if the WTO in-force list stops matching the count.
- **Caught by:** fix agent F-20261129-4 (Opus 5.5), `reviews/ai-checks/F-20261129-4.md`
- **Our take:** The check meant to catch errors was written to expect the AI's wording, so it protected the mistake. Checks written by the same AI that wrote the content can inherit its blind spots, which is why we used separate checker agents that never saw the build.

The next 25 entries were copied on Dec 7 2026 from the candidate files `reviews/ai-checks/F-20261129-5.md` to `F-20261129-11.md` and the round-4 files `T5.1-r4.md`, `T5.2-r4.md` and `T5.3-r4.md` (31 candidates, six of them merged with a twin). "Our take" is Cayden's wording from `inbox/processed/ai-checks-our-take-2.md`. Two round-4 candidates were themselves wrong. They appear only inside the entries that tell that story ("the checker said X, and that was wrong").

### [2026-11-29] Section 9 says a GDP-basis exception was "reviewed and kept" beyond what DECISIONS.md approved
- **Section:** 9 (also 6 and the home page)
- **What the AI said or produced:** `content/s9.md` (limit 4) said the revenue and fiscal balance series are also on the IMF's or World Bank's own GDP and "We reviewed this exception and kept it". Section 9 also showed exports of goods and services (22.8%, 32.4% of GDP), the trade balance, net FDI (15.4%, 3.3% of GDP) and BCEAO's primary income (-3.7%, -5.5% of GDP) on non-WDI GDP. `content/s6.md`, `analysis/s6/takeaways.md` and the home page quoted the IMF's 2025 net FDI of 3.3% of GDP.
- **What was actually true:** DECISIONS.md D2 allowed the exception only for section 9's "debt and current account ratios". G1.3 says every "% of GDP" uses WDI GDP, FDI included. No decision extended D2 to revenue, the fiscal balance, exports, net FDI or primary income. The values themselves match their sources (IMF DataMapper GGRXG_GDP, GGXCNL_NGDP, BX_GDP, BFD_GDP. BCEAO 2024 report p.54 and Tableau 1).
- **How we caught it:** number-verifier, checking each "% of GDP" against DECISIONS.md G1.3 and D2.
- **Fix:** At Gate 3 Cayden widened D2 to all of section 9's ratios and the IMF's 2025 net FDI figure on home and section 6 (G3.4), so the "reviewed and kept" line is now backed by a decision row.
- **Caught by:** T5.1 number verifier (Claude agent), round 4, `reviews/ai-checks/T5.1-r4.md`
- **Our take:** The page said "We reviewed this exception and kept it" for revenue, the fiscal balance and other ratios before anyone had reviewed it, because our decision only covered debt and the current account. The number verifier checked every "% of GDP" against DECISIONS.md and caught it, and at Gate 3 we widened the exception to all of section 9's ratios (G3.4) since moving them to WDI GDP would mean redoing sections 9 and 6 with no 2025 WDI levels. An AI will describe a decision as made when it wasn't, so every "we decided" on the site has to point to a row in DECISIONS.md.

### [2026-11-29] A chart note calls two different deficit figures "matching"
- **Section:** 9
- **What the AI said or produced:** `charts/s9-fiscal-balance.json` note: "The overall deficit was 13.7% of GDP in 2024 and 6.4% in 2025 on the WEO, matching the IMF staff figures of 13.4% and 6.4%".
- **What was actually true:** IMF WEO (DataMapper GGXCNL_NGDP, `data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json`) gives -13.7 for 2024. IMF Press Release 26/216 (`data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt`) says "from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025". Only 2025 matches. The 2024 figures differ by 0.3 points.
- **How we caught it:** number-verifier, re-reading both sources for every number in the note.
- **Fix:** The note now says the WEO deficit is "close to" the IMF staff figures (G3.5, fix task F-20261129-5).
- **Caught by:** T5.1 number verifier (Claude agent), round 4, `reviews/ai-checks/T5.1-r4.md`
- **Our take:** The fiscal balance note called the WEO's 13.7% and the IMF staff's 13.4% for 2024 "matching", when only the 2025 figures match. The number verifier re-read both IMF sources and caught the 0.3 point gap, and the note now says "close to" (G3.5). It's a small thing, but the AI rounded off a difference to make the sentence sound tidier.

### [2026-11-29] Numbers on the pages without the year they refer to
- **Section:** home, 4, 5
- **What the AI said or produced:** Home finding 2: "ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports", right after a paragraph about 2003 to 2024. Home finding 1 and `content/s4.md`: factor abundance ratios of 4.5 (labour) and 0.84 (capital). `content/s5.md`: forward value by foreign industry (2.12%, 1.65%, 1.58%), Côte d'Ivoire's forwardness of 0.22 (18 of 80, 5 of 8), and "Senegal's human capital ranks 134 of 144".
- **What was actually true:** These are single-year values: 2024 for the ECOWAS shares (`gravity-distance-scatter`), 2023 for the abundance ratios (`s4-abundance-ratios`) and the human capital rank (PWT hc, `s4-endowments-table`), and 2022 for the TiVA and World Bank GVC values. The charts state the years. The page text did not.
- **How we caught it:** number-verifier scan for numbers with no year or window in their paragraph or heading (`reviews/wave5/scratch/r4_v_units.py`), then read by hand.
- **Fix:** The year was added to every such number on home, section 4 and section 5 (G3.10, fix tasks F-20261129-6, -7 and -10).
- **Caught by:** T5.1 number verifier (Claude agent), round 4, `reviews/ai-checks/T5.1-r4.md`
- **Our take:** The page text gave numbers like the 4.5 labour abundance ratio and the 33% ECOWAS export share with no year, even though each one is a single-year value. The number verifier's scan flagged them, and we added the year to every such number on home, section 4 and section 5 (G3.10). A reader can't judge a number without knowing when it's from.

### [2026-11-29] Nine B-READY topic rows shown without their sources
- **Section:** 2
- **What the AI said or produced:** `charts/s2-bready-topics.json` showed scores and ranks for all ten B-READY topics and three pillars, but its `sources` list named only International Trade (IC.BRE.IT) and the three pillars.
- **What was actually true:** The nine other topics (Business Entry, Business Location, Utility Services, Labor, Financial Services, Taxation, Dispute Resolution, Market Competition, Business Insolvency) come from their own IC.BRE.* WDI files, which are in `data/MANIFEST.csv`. Every value matches those files.
- **How we caught it:** number-verifier, tracing each table row to the file it came from and comparing with the chart's sources.
- **Fix:** The nine IC.BRE.* sources were added to the chart with their manifest URL and date (G3.7, fix task F-20261129-9).
- **Caught by:** T5.1 number verifier (Claude agent), round 4, `reviews/ai-checks/T5.1-r4.md`
- **Our take:** The B-READY chart showed ten topic rows but credited only one topic and the pillars, so nine rows had no source on the chart even though every value was right. The number verifier traced each row back to its file, and we added the nine sources (G3.7). Correct numbers still break our rule if the chart doesn't say where they came from.

### [2026-11-29] RCA heatmap prints the colour cap as if it were the value
- **Section:** 4
- **What the AI said or produced:** `charts/s4-rca-heatmap.json`, as drawn on /comparative-advantage, printed "5" inside every cell whose RCA is above 5. On the 2023 frame Senegal's fish (HS 03) read 5, its hairpieces chapter (HS 67) read 5, inorganic chemicals (HS 28) read 5, and Côte d'Ivoire's cocoa (HS 18) read 5. The y-axis label said "RCA capped at 5 for colour", which told the reader the numbers were not capped. The note also said "Cells showing 5 mean 5 or more, exact values are in the top-5 table".
- **What was actually true:** The same chart's takeaway gave fish 14.9, inorganic chemicals 9.8 and Côte d'Ivoire's cocoa 109 for 2023, and s4-top5-rca gave HS 67 31.35 and HS 25 21.53 for 2024, all from CEPII BACI HS02 V202601 via `analysis/s4/rca.py`. The z matrix written to the chart file held the capped values, so the cell text and the hover showed 5 where the computed RCA is 10 to 109. The top-5 table the note pointed to lists Senegal's five chapters only. The 2023 frame has 16 cells at or above the cap and the six frames 98, and most of them (Côte d'Ivoire's cocoa, Ghana's cocoa, Mali's gold, Senegal's fish and inorganic chemicals) were in no table on the site.
- **How we caught it:** The grader read the rendered card (`reviews/wave5/screens/r4_grade_laptop_card_s4-rca-heatmap.png`) against its own takeaway during the grading pass. The section 4 fix agent then re-read the note while adding the true values.
- **Fix:** The chart now carries `data.text` and `data.text_frames` (true RCA, every frame) and `data.z_cap`, and the note counts the capped cells and names the highest value (G3.15, fix task F-20261129-7). `analysis/s4/verify_outputs.py` re-derives all 504 cells from `data/clean/trade_world_hs2.parquet` and checks that `data.z` is `data.text` capped at `data.z_cap`. The app prints the true values (next entry).
- **Caught by:** T5.3 r4 grader agent, `reviews/ai-checks/T5.3-r4.md`. Note finding by the F-20261129-7 section analyst, `reviews/ai-checks/F-20261129-7.md`
- **Our take:** The heatmap printed 5 in every cell above the colour cap, so Côte d'Ivoire's cocoa at 109 looked the same as a 5, and the note sent readers to a table that didn't have those values. The grader caught it by reading the rendered chart next to its own takeaway, and now the colours stop at 5 but every cell gives the true RCA. A setting meant only for colour ended up changing the numbers, which is easy to miss when nobody looks at the chart as a reader would.

### [2026-11-29] A footnote promises confidence intervals that the chart never draws
- **Section:** gravity
- **What the AI said or produced:** The note of `charts/gravity-peer-distance-elasticity.json` said "The 95% confidence intervals are in each bar's label", and the chart file carried `label`, `ci_low` and `ci_high` fields on each bar series.
- **What was actually true:** The site's bar renderer ignores `label` (the browser console logged "data.series[0].label is only used by scatter charts" on /trade, the only console warning on the site), and `ci_low` and `ci_high` are not in `charts/SCHEMA.md`, so no label and no error bar was drawn. The intervals existed only as standard errors inside the note's last sentences.
- **How we caught it:** The console warning captured by the screenshot run (`reviews/wave5/scratch/r4_grade_dom_check.md`) and the rendered card, which showed plain bars.
- **Fix:** The confidence-interval sentence was dropped and the note states each interval directly (G3.18, fix task F-20261129-6).
- **Caught by:** T5.3 r4 grader agent, `reviews/ai-checks/T5.3-r4.md`
- **Our take:** The gravity chart's note said the 95% confidence intervals were in each bar's label, but the site never draws those labels, so the note pointed at nothing. The grader caught it from a browser console warning and the rendered chart, and the note now states each interval directly (G3.18). The AI described what it put in the file, not what a reader actually sees.

### [2026-11-30] The claims checker said the BCEAO March 2026 report has no LNG-shipment statement. It does
- **Section:** 9 and 1
- **What the AI said or produced:** The round-4 claims checker (`reviews/claims-report.md`, failed claim 1 and row 33, and its candidate in `reviews/ai-checks/T5.2-r4.md`, "A source was credited with a first-LNG-shipment date it does not contain") marked the s9 sentence "BCEAO's March 2026 monetary policy report also puts the first LNG shipment in 2025" as **wrong**. It said the report's only LNG mention is about world prices (page 19) and that there is "no first-shipment statement". Gate 3 decision G3.1 (delete the sentence, drop the report from E12's sources) rested on that finding. The checker said this, and that was wrong.
- **What was actually true:** The report does contain the statement. `data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf`, PDF page 44, paragraph 112 (on 2025): the 2025 current account improvement came partly from "le démarrage des expéditions de gaz naturel liquéfié au Sénégal". `scripts/t16_profile_data.py` has checked that exact quote against the saved file on every run since Wave 1 (event E12 and brief claim C58, where it stays), and the file's row in `data/MANIFEST.csv` records it too ("Para. 112: start of LNG shipments from Senegal in 2025"). The checker's text search missed it. Only its World Bank point held: the June 2024 update can only say GTA was "poised to commence production in 2025".
- **How we caught it:** Re-reading the E12 quotes in the t16 builder before removing them, then searching the saved PDF page by page with the builder's own normalisation (`reviews/fix/scratch/F-20261129-5/search_pdf.py`, first attempt of fix task F-20261129-5).
- **Fix:** G3.1 was still applied at the time, because it lost no fact: ANSD's monthly export line carries the LNG evidence and became an E12 source. On Dec 1 Cayden decided to restore the sentence (DECISIONS.md DF3, fix tasks F-20261207-1 and F-20261207-5).
- **Caught by:** F-20261129-5 agent (Claude), `reviews/ai-checks/F-20261129-5.md`
- **Our take:** The claim checker said BCEAO's March 2026 report has no statement about the first LNG shipment, and we deleted that sentence because of it (G3.1). The fix agent then found the quote in paragraph 112 on PDF page 44, which our own builder had been checking against the saved file since Wave 1, so the checker's candidate was itself wrong (only its World Bank point held). We decided to restore the sentence, and it taught us that a checker's "not found" needs the same scrutiny as anything else.

### [2026-11-30] The checker's fix text said E12 should "keep ANSD", but ANSD was never an E12 source
- **Section:** 1
- **What the AI said or produced:** Gate 3 item 2 and decision G3.2 say "E12 keeps ANSD and BCEAO's 2024 report as its sources", wording that follows the claims checker's fix text for failed claim 2.
- **What was actually true:** E12's sources in `data/clean/t16_timeline_events.csv` were BCEAO-BDP24, BCEAO-RPM2603, WB-SEU24 and WB-CPF20. ANSD was not among them. The LNG evidence from ANSD lived only in section 9 (s9-monthly-ramp, `data/clean/ansd_bmsce_monthly.csv`).
- **How we caught it:** Reading the E12 row of the clean file and the EVENTS list in `scripts/t16_profile_data.py` before editing.
- **Fix:** "Keep ANSD" was read as "add ANSD". The May 2026 ANSD bulletin, the only bulletin that prints the May 2025 LNG value (9 004 million FCFA, Tableau 11, PDF page 13, per the clean file), was added as an E12 source with its quotes checked by the builder on every run.
- **Caught by:** F-20261129-5 agent (Claude), `reviews/ai-checks/F-20261129-5.md`
- **Our take:** The checker's fix text said E12 should "keep ANSD" as a source, and that wording went straight into our decision G3.2, but ANSD had never been one of E12's sources. The fix agent read the clean file before editing and added ANSD's May 2026 bulletin as a new source instead. It's small, but it shows AI wording can slip into our own decisions if we copy it without checking.

### [2026-11-30] The home page put oil, gas and LNG into one start year
- **Section:** home
- **What the AI said or produced:** The home intro (written by the home-page writer agent) said Senegal "began producing oil and gas in 2024".
- **What was actually true:** Three different dates. First oil came on 11 June 2024 (BCEAO, Balance des paiements et position extérieure globale du Sénégal 2024, PDF p.23: "le Sénégal a officiellement intégré le groupe des pays producteurs de pétrole depuis le 11 juin 2024"). For gas, the same report's Box 3 (PDF p.25) gives "l'ouverture du premier puits de Grand Tortue Ahmeyim (GTA, 31 décembre)", the opening of the first well on the last day of 2024. LNG exports first appear in ANSD's monthly bulletin in May 2025 (`data/clean/ansd_bmsce_monthly.csv`, series exports_lng: 0 in January to April 2025, then 9,004 million FCFA and 35,721 tonnes in May 2025, bulletin BMSCE 2026-05). So "producing gas in 2024" rested on one day of 2024.
- **How we caught it:** The claim checker (T5.2 round 4) marked the sentence "supported with a caveat" (`reviews/claims-report.md`, section 3 and row 31). The fix checked each date in the saved raw PDF (`reviews/fix/scratch/F-20261129-10/bceao_quotes.py`) and the clean ANSD file (`oil_gas_dates.py`). It kept to BCEAO's own words ("first gas well opened") rather than the checker's suggested "first gas", which is a paraphrase.
- **Fix:** `content/home.md` intro: "Its first oil came in June 2024, the first gas well opened at the very end of 2024, on 31 December, and its exports of liquefied natural gas (LNG) began in 2025 (s9-timeline)." The "Oil and gas" row of the at-a-glance table adds that ANSD first records LNG exports in May 2025.
- **Caught by:** T5.2 claim checker (round 4), confirmed and fixed by F-20261129-10 (Claude agent), `reviews/ai-checks/F-20261129-10.md`
- **Our take:** The home page said Senegal "began producing oil and gas in 2024", which squeezed three dates into one: first oil in June 2024, the first gas well on 31 December 2024 and LNG exports from May 2025. The claim checker flagged it and the fix agent checked each date in the saved BCEAO report and ANSD data, keeping BCEAO's own words. For our case study the timing is the whole point, so a summary that blurs dates is a real error.

### [2026-11-30] The year scan flagged a home rank with no year, but the report left it out, and the scan checked less than it said
- **Section:** home
- **What the AI said or produced:** The number verifier's report (`reviews/verify-report.md`, F7) listed two home numbers without a year: the ECOWAS shares (0.5% and 33%) and the abundance ratios (4.5 and 0.84). Its own scan (`reviews/wave5/scratch/r4_v_units.py`) had also flagged "it ranks 6 of 48 in the region on Government Effectiveness, Control of Corruption and the Corruption Perceptions Index" (line 21 of `r4_v_units_out.txt`), but the report dropped it after reading by hand. The scan's docstring says it checks "the sentence, the previous sentence or the section heading" for a year, but the code (line 28) skips any paragraph with a year anywhere in it. So numbers in a paragraph that names a different year passed. On home the intro gave "18.9 million people" in a paragraph whose only year was 2024 (first oil). In the poverty and Gini rows the ranks came straight after "in 2021", so they read as 2021 ranks.
- **What was actually true:** The "6 of 48" ranks are for 2025 (`s2-wgi-radar` title "2025", `s2-cpi-ranks` row 2025). The 18.9 million is for 2025 (`s1-facts-table`, "18.9 million (2025)"). The poverty and Gini ranks, and the Sub-Saharan Gini median, compare each economy's latest survey from 2015 on, not one year (notes of `s2-poverty-300`, `s2-poverty-215` and `s2-gini`).
- **How we caught it:** While adding the years (G3.10), every home number was read against its cited chart's title, note and data (`reviews/fix/scratch/F-20261129-10/year_evidence.py`, `year_evidence2.py`). The verifier's saved scan output and code were then read to see why these were not on its list.
- **Fix:** `content/home.md`: "18.9 million people (2025)", "In 2025 Senegal scored above ... and it ranked 6 of 48", "on the latest data, from 2018", the poverty ranks say "(each economy's latest survey from 2015 on, 1 = least poor)", and the Gini row says "The median and the ranks use each economy's latest survey from 2015 on". The same pass added "(2024)" to the area, "that year" to the Sub-Saharan 46.2%, "its 2025 edition" to the B-READY coverage and "in 2022" to the refinery's 68.2%, which were not wrong but had no year in their sentence.
- **Caught by:** F-20261129-10 (Claude agent, home page fix), `reviews/ai-checks/F-20261129-10.md`
- **Our take:** The checker's scan for numbers without a year skipped any paragraph with a year anywhere in it, even though its own description said it checked each sentence. So it missed the 18.9 million population (2025) and that the poverty ranks use each economy's latest survey, not 2021. The fix agent caught it by reading every home number against its chart, and the lesson is that a checker's description of itself isn't proof of what its code does.

### [2026-11-30] The heatmap's "numbers as a table" and its CSV also gave the capped 5, not only the cells
- **Section:** app (4)
- **What the AI said or produced:** The app's heatmap code (`app/src/lib/figure.ts`, buildHeatmap, written in Wave 4) built the cell text, the tooltip and the "Show the numbers as a table" rows from the color matrix. For s4-rca-heatmap that matrix is capped at 5, so the table view and its "Download these numbers (CSV)" button also gave 5 for every capped cell: Senegal's fish (true RCA 14.92 in 2023), Côte d'Ivoire's cocoa (109.27), Mali's gold (20.88), 16 cells in 2023 and 98 across the six years.
- **What was actually true:** The true values are in `charts/s4-rca-heatmap.json` (`data.text` and `data.text_frames`, added by F-20261129-7 and checked cell by cell against `data/clean/trade_world_hs2.parquet` by `analysis/s4/verify_outputs.py`). The grader's candidate and the note candidate were about the printed cells and the note. The table and the CSV are the place a reader goes for exact numbers, and they were wrong in the same way.
- **How we caught it:** Reading buildHeatmap before changing the cell text: one `z` fed the colors, the text, the tooltip and the table.
- **Fix:** printedValues() in `app/src/lib/figure.ts`. The cells, tooltips, table and CSV print the true values of the year shown, the colors stay capped, the color bar's top label reads "5 or more" ("5+" on a phone's flat bar) and the table caption says "Colours stop at 5, but every number here is the true value." `app/scripts/test-render.mjs` now reads every printed cell and table cell of every slider year back as a number and compares it with `data.text_frames`.
- **Caught by:** F-20261129-11 app builder, `reviews/ai-checks/F-20261129-11.md`
- **Our take:** Even the table view and the CSV download gave 5, because one capped matrix fed the colours, the text, the tooltip and the table. The app builder found it by reading the code before changing the cell text, and now every printed value is the true one and the render test reads them all back. Fixing only the spot a checker points at isn't enough, you have to find everywhere else the same mistake flows.

### [2026-11-30] The grade report predicted what the HS 4 table would show, and the data disagreed
- **Section:** 4
- **What the AI said or produced:** `reviews/grade-report.md`, fix 4, said that computing the Problem Set 1 top five at HS 4 would make "the 'industries' ... phosphoric acid, frozen fish, cement and groundnuts rather than chapters, and the wigs chapter stops leading the list."
- **What was actually true:** On RCA alone at HS 4 in 2024 the leader is another niche, synthetic staple fibres (HS 5506, RCA 392.1, 0.6% of exports), smaller than the hairpieces chapter it was meant to displace. Frozen fish (HS 0303, RCA 29.67) and cement (HS 2523, 40.64) are nowhere near the top five. Among headings of at least 1% of exports the five are phosphoric acid (242.37), groundnuts (213.34), zirconium ores (173.88), titanium ores (151.46) and natural calcium phosphates (106.07), and the hairpieces heading HS 6704 is 8th on RCA alone (70.26). Two of the four named industries were right, two were guesses.
- **How we caught it:** Running `analysis/s4/rca_hs4.py` before writing the page text, instead of writing the page from the grader's sentence.
- **Fix:** The table applies a 1% share floor, its note names the heading the floor skips, and the page says why the floor is there (the niche effect returns one level down). Files: `analysis/s4/rca_hs4.py`, `charts/s4-top5-rca-hs4.json`, `content/s4.md` 4.1.
- **Caught by:** F-20261129-7 section analyst (s4), `reviews/ai-checks/F-20261129-7.md`
- **Our take:** The grade report predicted which industries would top the HS 4 table, and two of its four guesses were wrong (frozen fish and cement are nowhere near the top five). We caught it because the agent ran the numbers before writing the page instead of copying the grader's sentence. An AI's prediction about data is a hypothesis, not a result.

### [2026-11-30] A naming rule would have called Senegal's zirconium exports "Niobium"
- **Section:** 4
- **What the AI said or produced:** The first draft of the HS 4 takeaway shortened each heading to the text before its first comma, so HS 2615 "Niobium, tantalum, vanadium or zirconium ores and concentrates" became "Niobium (RCA 174)" in the takeaway of `charts/s4-top5-rca-hs4.json`.
- **What was actually true:** Senegal's exports under HS 2615 are the six-digit line 261510, zirconium ores and concentrates (`data/clean/trade_sen_hs6.parquet` and `hs_names.csv`). Senegal does not export niobium. The rule was mechanical but wrong for a heading whose official name is a list.
- **How we caught it:** Reading the console summary of `analysis/s4/rca_hs4.py` before placing the chart on the page.
- **Fix:** Takeaways keep the shortened official name when it is at most 40 characters and otherwise use the CEPII description of Senegal's largest six-digit line under the heading, cut at its first colon or comma ("Zirconium ores and concentrates", "Ground-nuts", "Natural calcium phosphates"). The tables always carry the full official name, and both chart notes state the rule. File: `analysis/s4/rca_hs4.py` (takeaway_name).
- **Caught by:** F-20261129-7 section analyst (s4), `reviews/ai-checks/F-20261129-7.md`
- **Our take:** A shortcut that cut each product name at its first comma would have said Senegal exports "Niobium", when what it exports under that heading is zirconium ore. The agent caught it reading the script's output before the chart went on the page, and short names now come from Senegal's largest six-digit line. A rule that works for most names can be wrong for one, so we read the output, not just the code.

### [2026-11-30] A progress file said the labour note was "under 1,500 characters", but the shortening had never been run
- **Section:** 4
- **What the AI said or produced:** The first attempt at fix task F-20261129-7 (cut off by the usage limit on Nov 29) rewrote the s4-labour-rca-lpi note in `analysis/s4/labour_test.py` and recorded in `reviews/fix/F-20261129-7.md` that it was "under 1,500 characters" with "every fact kept".
- **What was actually true:** The rewritten note was 1,623 characters. The attempt had added the length limit to common.write_chart but had not run the script, so the claim rested on an estimate.
- **How we caught it:** The limit itself. `analysis/s4/run_all.py` stopped with "chart s4-labour-rca-lpi note is 1623 characters, over the 1500 limit" on the first full run of Nov 30.
- **Fix:** The list of six combined RCAs left the note (they are the chart's own bars, and the takeaway gives Senegal's value and the range) and the three rank lists share one "(of N)" each. The note is now about 1,330 characters with the same facts. Files: `analysis/s4/labour_test.py`, `charts/s4-labour-rca-lpi.json`.
- **Caught by:** F-20261129-7 section analyst (s4), by the length check in `analysis/s4/common.py`, `reviews/ai-checks/F-20261129-7.md`
- **Our take:** A progress file said the labour note was under 1,500 characters with every fact kept, but the script had never been run and the note was really 1,623. The length check stopped the build on the first full run, and the note is now about 1,330 characters with the same facts. AI agents will report work as done when it was only planned, so we trust the check, not the progress note.

### [2026-11-30] The FDI cleaner dropped Sudan from the Sub-Saharan FDI lines for 2003 to 2011
- **Section:** 6 (data step T1.4, charts s6-inflows-gdp and s6-inward-stock-gdp)
- **What the AI said or produced:** The Wave 1 cleaner `scripts/t14_fdi/clean_fdi.py` listed UNCTAD code 736, "Sudan (...2011)", among the former economies with no ISO3 code, next to the USSR and Czechoslovakia. Section 6 aggregates only rows with an ISO3 code, so Sudan was missing from the Sub-Saharan inflow and inward-stock lines in 2003 to 2011.
- **What was actually true:** UNCTADstat files Sudan under 736 up to 2011 and under 729, "Sudan", from 2012, when South Sudan (728) starts. The two codes never have a value in the same year (`data/raw/unctadstat/US_FdiFlowsStock.csv`). So 736 is Sudan's own series before 2012, not a state that no longer exists.
- **How we caught it:** The number verifier (T5.1 round 4, finding F5) rebuilt the regional line from the raw file. The shown line was reproduced only when code 736 was left unmapped (`reviews/wave5/scratch/r4_v_s6_sudan.py`, candidate "Sub-Saharan FDI line drops Sudan for 2003-2011" in `reviews/ai-checks/T5.1-r4.md`).
- **Fix:** The cleaner now maps 736 to SDN (`SUCCESSOR_M49`), and stops if the mapping ever gives Sudan two rows for one year (G3.8). Only `data/clean/fdi_flows_stocks.csv` was rebuilt. It has the same 141,064 rows, and the 176 code-736 rows now carry SDN (its MANIFEST row has the new sha256). The regional inflow line rises 0.10 to 0.15 points in 2003 to 2006. No rank or headline changes. Both chart notes say UNCTAD's "Sudan (...2011)" is counted as Sudan.
- **Caught by:** T5.1 number verifier (F5), fixed by F-20261129-8, `reviews/ai-checks/F-20261129-8.md`
- **Our take:** The Wave 1 cleaner treated UNCTAD's "Sudan (...2011)" code as a country that no longer exists, so Sudan was missing from the Sub-Saharan FDI lines for 2003 to 2011. The number verifier caught it by rebuilding the regional line from the raw file, and the cleaner now maps that code to Sudan (G3.8). No rank or headline changed, but the regional comparison is now complete.

### [2026-11-30] The verifier sized Sudan's effect on the Sub-Saharan FDI line with a script that counted missing values as zero
- **Section:** 6 (chart s6-inflows-gdp)
- **What the AI said or produced:** Finding F5 of the Nov 29 number check (T5.1 round 4, `reviews/verify-report.md`): "With Sudan the ratio is 0.1 to 0.24 points higher (2003: 2.54% against 2.39% shown; 2006: 1.49% against 1.36%). I reproduced the shown line exactly only by leaving 736 unmapped." Gate 3 item 8 repeated "The line is 0.1 to 0.24 points too low in those years".
- **What was actually true:** Recomputed with the chart's own method (the sum of UNCTAD inflows over the sum of WDI GDP, for economies with both figures), mapping code 736 raises the line by 0.10 to 0.15 points in 2003 to 2006 (2003: 2.39% to 2.54%, 2006: 1.36% to 1.48%). In 2007 to 2011 it moves the line by -0.02 to +0.05 points. In 2008 the line falls, from 3.01% to 2.98%, because Sudan's own ratio was below the region's. The verifier's script (`reviews/wave5/scratch/r4_v_s6_sudan.py`) built its table with `pivot_table(aggfunc="sum")`, which returns 0 where every value is missing. In its "unmapped" run, Sudan therefore entered 2003 to 2011 with zero inflows but its full GDP. That run gave 2.297% for 2003, not the chart's 2.389%, so it did not reproduce the shown line. In its "mapped" run, South Sudan entered 2008 to 2011 with zero inflows and its GDP. Its "0.1 to 0.24" is its own mapped line minus its own unmapped line, not the gap to the chart. Its 1.49% for 2006 is 1.4847 rounded twice (1.485, then 1.49). The direction of the error and the 2003 figure were right. So was "the 2015 to 2024 headline (1.9%) is not affected": that average is 1.8877 before and after, identical to the last bit.
- **How we caught it:** Before changing the cleaner, the fix task simulated the mapping read-only (`s6_sudan_effect.py`) and got different sizes. It then ran the verifier's script unchanged and compared its printed lines with the chart.
- **Fix:** The decision stands (G3.8: map 736 to SDN). The progress file records the size of the change from the chart's own method. `analysis/s6/check_numbers.py` now re-derives the regional line for 2003, 2006 and 2011 on its own and requires Sudan in it.
- **Caught by:** F-20261129-8 (Opus 5.5), `reviews/ai-checks/F-20261129-8.md`
- **Our take:** The number verifier said adding Sudan raises the Sub-Saharan FDI line by 0.1 to 0.24 points, but its script counted missing values as zero, so the size was off (the real change is 0.10 to 0.15 points in 2003 to 2006, and in 2008 the line falls). The fix agent caught it by rerunning the verifier's script unchanged and comparing it with the chart before touching the cleaner. The checker had the direction right, but even our checkers' numbers need checking.

### [2026-11-30] Section 6 cited Ghana's 2025 debt share, a rescaled copy of its 2024 figures, as Ghana's latest value
- **Section:** 6 (chart s6-debt-share-stock)
- **What the AI said or produced:** The section 6 code plotted the peers over every year in the IMF file. So a chart titled "2003-2024" drew Ghana in 2025, and its takeaway, `takeaways.md` and `content/s6.md` all said "Ghana 20.6% in 2025".
- **What was actually true:** In `data/raw/imf/imf_iip_di_positions.csv`, Ghana's 2025 equity (17,408.3 million US dollars) and debt (4,507.2 million) are both exactly 1.406699 times its 2024 values. The 2025 debt share (20.566%) therefore only repeats 2024's. It is not a new observation, and it sat outside the chart's stated window.
- **How we caught it:** The number verifier (T5.1 round 4, F6) compared Ghana's 2025 and 2024 positions while recomputing every point of the chart from the raw positions (candidate "A peer's '2025' debt share is a rescaled copy of 2024, under a 2003-2024 title" in `reviews/ai-checks/T5.1-r4.md`).
- **Fix:** Every series of `s6-debt-share-stock` now stops at Senegal's last year, 2024, and each peer's latest figure comes from inside that window (Ghana 20.6% in 2024, G3.9). The note states the 1.41 rescaling, computed from the data. `check_numbers.py` checks the window, the citation on the chart and the page, and the rescaling.
- **Caught by:** T5.1 number verifier (F6), fixed by F-20261129-8, `reviews/ai-checks/F-20261129-8.md`
- **Our take:** Section 6 cited Ghana's 2025 debt share as its latest figure, but Ghana's 2025 positions in the IMF file are its 2024 values multiplied by exactly 1.41, so the share was a copy, and it sat outside the chart's 2003 to 2024 window. The number verifier caught it by recomputing every point from the raw file, and we now cite Ghana's 2024 value (G3.9). The last number in a dataset isn't always a new observation.

### [2026-11-30] The claim check put the UK sentence on "PDF p.30" of a different file from the one cited, so applying the fix literally would have broken the label
- **Section:** 6 (chart s6-rank-exclusions)
- **What the AI said or produced:** The Nov 29 claim check (T5.2 round 4, `reviews/claims-report.md` section 3) said the United Kingdom row's "chapter I, PDF p.18" should change, because the sentence "is on PDF page 30 of t17_unctad_wir2026_en.pdf (printed page 18)". Gate 3 decision G3.12 then asked for the row to say PDF p.30.
- **What was actually true:** The row cited a different file, the separate chapter I PDF (`data/raw/unctad_wir/wir2026_ch01_en.pdf`). In that file the sentence is on PDF p.18, and PDF and printed pages coincide. So the label was right for its own file, and writing "p.30" against that file would have been wrong. The real defect was different: the table mixed two page systems. The WIR 2019 rows give pages of the full report, while the WIR 2026 rows gave pages of the chapter file, so "World Investment Report 2026, chapter I, PDF p.18" reads as page 18 of the full report. The check also missed that the Switzerland and Ireland rows had the same problem (chapter-file p.5, full-report p.17).
- **How we caught it:** Before editing, the fix task searched both PDFs for the UK sentence and the conduit sentence with code (`s5_find_uk_page.py`).
- **Fix:** All three WIR 2026 rows now cite the full report, the file section 7 already cites. The United Kingdom is on PDF p.30, as G3.12 asks, and Switzerland and Ireland are on PDF p.17. The chart's source entry is the full report's manifest row. `verify_exclusions.py` finds each name on its new page, and `check_numbers.py` checks that every row's cell matches its report and page.
- **Caught by:** F-20261129-8 (Opus 5.5), checking the claim report's page before applying the decision, `reviews/ai-checks/F-20261129-8.md`
- **Our take:** The claim checker said the UK row should cite PDF page 30 and we approved that (G3.12), but the row cited a different file, where page 18 was right. The fix agent checked both PDFs before editing and found the real problem, the table mixed page numbers from the chapter file and the full report, so all three rows now cite the full report. If we had applied the checker's fix word for word, we would have made a correct label wrong.

### [2026-11-30] The number checker said no BCEAO file gives WAEMU's 1 January 2000 customs-union date, but the BCEAO chronology does, in its 2000 row
- **Section:** 7
- **What the AI said or produced:** The round-4 number verifier (`reviews/verify-report.md` F3, and its candidate in `reviews/ai-checks/T5.1-r4.md`) wrote: "No BCEAO file on disk states 1 January 2000. The BCEAO chronology (`data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf`, PDF p.81, 1996 entry) says the customs union was to start 'à partir du 1er janvier 1998'." It titled the candidate "WAEMU's customs-union date credited to BCEAO, which gives a different date". It also wrote that the date "reaches the chart through `config/peers.json` (`bloc_facts`, entered by hand), not through `data/clean`". The checker said this, and that was wrong.
- **What was actually true:** The same chronology, PDF p.86 (printed p.83), has an entry dated "1er janvier" that reads "Entrée en vigueur de l'Union Douanière de l'UEMOA." It sits in the 2000 row. The page draws full-width rules between years at y=185 and y=65 (PDF points), and the entry (y=161 to 151) lies between them, in the same band as the "2000" label (y=121.9). The 24 December 1999 coup in Côte d'Ivoire sits above the y=185 rule, in the 1999 row, as it should. So the BCEAO also gives 1 January 2000 as the date the customs union entered into force. The 1998 date in the 1996 row is the start planned at the time. `data/clean/policy_case_facts.csv` (row `waemu_customs_union`) already quoted this entry with 2000-01-01, and `analysis/s7/agreements.py` read the chart's date from that clean row, not from `config/peers.json`. Only s7-agreements reads the date from `config/peers.json`. The entry's own text carries no year. The year comes from the row it sits in, which a flattened text dump does not show.
- **How we caught it:** While making the fix, the fix agent searched the chronology for "union douanière" with code, found a second hit on PDF p.86, and printed the position of every text piece and every drawn rule on PDF pages 85, 86 and 77 to see which year row each entry is in (`reviews/fix/scratch/F-20261129-9/check_f3_sources.py`, `chrono_rows.py`).
- **Fix:** s7-integration-stages credits the date to the WTO RTA database (G3.6) and reads it from the WTO columns of `data/clean/policy_agreements.csv`. The build stops unless the WTO date, the BCEAO clean row and `config/peers.json` agree. On Dec 1 Cayden decided to add the BCEAO chronology back as a second source for the date (DECISIONS.md DF2, fix task F-20261207-2).
- **Caught by:** F-20261129-9 fix agent (claude-opus-5-5), `reviews/ai-checks/F-20261129-9.md`
- **Our take:** The round-4 number checker said the BCEAO gives a different date for WAEMU's customs union, and that candidate was itself wrong. The BCEAO chronology also gives 1 January 2000, on PDF page 86, but the year comes from the table row the entry sits in, which a flat text search can't see, so the checker only found the planned 1998 start. The fix agent found it by mapping the page layout, the chart credits the WTO as we decided at Gate 3, and we've now decided to add the BCEAO back as a second source.

### [2026-11-30] Wave 1 research notes moved "until further notice" from passports and free movement onto goods, and the site repeated it
- **Section:** 7
- **What the AI said or produced:** `research/policy-sources.md`, written by the Wave 1 data-puller (T1.5) on 2026-11-07: "Goods from the three states are still treated under the ECOWAS Trade Liberalization Scheme 'until further notice'" (line 46), and "The ETLS treatment of goods from Mali, Burkina Faso and Niger continues 'until further notice'" (line 94). The site then said "goods from the three countries keep ECOWAS free-trade treatment until further notice" in `content/s7.md` 7.7, in chart s7-restrictions and in the list of pending items in `analysis/s7/takeaways.md`.
- **What was actually true:** The ECOWAS Commission press statement of 29 January 2025 (`data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf`, one page) lists four arrangements. Item (b), "continue to treat goods and services coming from the three countries in accordance with the ECOWAS Trade Liberalization Scheme (ETLS) and investment policy", has no time limit of its own. "until further notice" ends items (a), passports and identity cards, and (c), visa-free movement, residence and establishment. All four hold "until the full determination of the modalities of our future engagement with the three countries by the ECOWAS Authority of Heads of State and Government". The substance (goods keep ETLS treatment) was right. The time limit was taken from the wrong lines.
- **How we caught it:** The independent claim checker (round 4) marked the sentence "supported, with a caveat" and quoted the statement (`reviews/claims-report.md` section 3 and row 97). The fix agent re-read the saved statement with code and searched the repo for the phrase, which led back to the Wave 1 research notes.
- **Fix:** `content/s7.md` 7.7, s7-restrictions (built by `analysis/s7/zones_restrictions.py`) and the pending list in `analysis/s7/takeaways.md` now say goods keep ECOWAS free-trade treatment "until ECOWAS settles the terms of its future relationship with them" (G3.12). A code comment quotes the statement. `research/policy-sources.md` still has the old phrase on lines 46 and 94. It is not on the site.
- **Caught by:** claim checker, round 4 (T5.2), traced to its origin by the F-20261129-9 fix agent (claude-opus-5-5), `reviews/ai-checks/F-20261129-9.md`
- **Our take:** Our AI-written Wave 1 research notes said goods from Mali, Burkina Faso and Niger keep ECOWAS treatment "until further notice", but in the ECOWAS statement that phrase is about passports and free movement, not goods. The claim checker flagged it and the fix agent traced it back to the research notes, and the site now says "until ECOWAS settles the terms of its future relationship with them". The substance was right but the quote was attached to the wrong lines, which is why we quote primary texts directly.

### [2026-11-30] "No DESTA withdrawal file is in the project" was itself wrong: two saved DESTA files record Mauritania's 2000 withdrawal
- **Section:** gravity
- **What the AI said or produced:** The Nov 26 claim check (T5.2, the first version of `reviews/claims-report.md`) said no saved source gives Mauritania's ECOWAS withdrawal or its date. The Nov 28 fix (F-20261126-5) acted on that: the `gravity-coefficients` note, `content/gravity.md` and `analysis/gravity/takeaways.md` were changed to say "no saved source gives its withdrawal, so no date is stated", and its AI-check candidate (now the entry dated 2026-11-28 above) said "No DESTA withdrawal file is in the project" and that the date "came from the model's memory".
- **What was actually true:** Two saved, approved DESTA files record the withdrawal, both in `data/MANIFEST.csv` with URL and retrieval date 2026-11-07. (1) `data/raw/desta/desta_list_of_treaties_02_03.csv` (manifest row 300), line 603: number 367_1, base_treaty 367, name "Economic Community Of West African States (ECOWAS) withdrawal Mauritania", entry_type withdrawal, year 2000. The same row is in the clean file `data/clean/policy_agreements.csv` (desta_number 367_1, entry_type withdrawal, year_signed 2000). (2) `data/raw/desta/desta_dyadic_withdrawal_02_03.csv` (manifest rows 302 and 486), lines 926 to 939: the same entry as one dyad per remaining member, Mauritania-Senegal at line 936. The manifest note on row 486 even reads "Only ECOWAS withdrawal recorded is Mauritania (2000)". T2.4's own candidate entry of Nov 8 (`reviews/ai-checks/T2.4.md`) had cited the dyadic withdrawal file correctly. So the original T2.4 wording ("withdrew in 2000, recorded in DESTA's withdrawal file but not flagged in the clean dyads file") was sourced after all. What it lacked was the file path and row, which is what let a later check call it unsourced.
- **How we caught it:** The round-4 claim checker (T5.2, Nov 29) found the row in the list of treaties while re-reading the DESTA CSVs in latin-1 to check the depth values on the trade policy page (`reviews/wave5/scratch/r4_t52_desta.py`, candidate "The gravity page says no saved source dates Mauritania's ECOWAS withdrawal, but the saved DESTA list does" in `reviews/ai-checks/T5.2-r4.md`). The fix task then confirmed both raw files and the manifest rows with grep before changing any text.
- **Fix:** The note, page, takeaways and `dummies.json` now use the Gate 3 wording, "DESTA's list of treaties (entry 367_1) records Mauritania's ECOWAS withdrawal in 2000, so it is not an ECOWAS partner in our 2003 to 2024 sample" (G3.3), and `dummies.json` names the file and row. `analysis/gravity/gravity.py` reads the withdrawal year from the clean file (never typed), checks that the row matches the saved raw file, and stops if the year were inside the 2003 to 2024 sample. The coding (Mauritania a non-member for 2003 to 2024) was right throughout, so no coefficient changed at any point. The 2026-11-28 entry above has an update line.
- **Caught by:** T5.2 (Nov 29 re-check), confirmed and traced by F-20261129-6 (Fable 5.1), `reviews/ai-checks/F-20261129-6.md`
- **Our take:** Our Nov 28 entry said the 2000 date came from the model's memory because no DESTA withdrawal file was in the project, and that was wrong, since two saved DESTA files record it. The claim checker found the list of treaties on Nov 29, the fix agent found the second file, and the gravity page now cites DESTA's entry 367_1 with its file and row (G3.3). The original wording was sourced all along, it just never named the file, which is what let a later check call it made up.

### [2026-11-30] (Minor) The first draft of the shortened footnote pointed readers to the wrong place for the class benchmarks
- **Section:** gravity
- **What the AI said or produced:** The first session of fix task F-20261129-6 cut the `gravity-coefficients` footnote from 3,305 to under 1,500 characters and ended it with "Sources, membership checks, coordinate caveats and class benchmarks: see Data and limits on this page." The page's Data and limits section has no class benchmarks (they sit in the section "Year by year, and against the class benchmarks", in the table's own R squared row and takeaway, and in the year-by-year and peer chart footnotes), and at that time it had no coordinate caveats either (those were only in the peer-chart paragraph).
- **What was actually true:** A pointer that names a place must name the place where the fact is. The first run of that session wrote the sentence into the chart file before it was read back.
- **How we caught it:** Reading the new footnote against the page section it pointed to, while checking that no fact from the long footnote had been lost.
- **Fix:** The pointer now reads "Sources are under the table. Membership checks and coordinate caveats: see Data and limits on this page", the class benchmarks are left to the places that already carry them, and the Distances bullet in `content/gravity.md` now states the two coordinate caveats (Mali's point 115 km from Bamako, Côte d'Ivoire's point at Abidjan), citing the peer chart. The full footnote text is printed in `analysis/gravity/results.md` so every fact the long version held is still in a file the script writes.
- **Caught by:** F-20261129-6 (Fable 5.1), second session, `reviews/ai-checks/F-20261129-6.md`
- **Our take:** When the agent shortened the gravity footnote, it told readers the class benchmarks were under "Data and limits", where they aren't. It caught this itself by reading the footnote against the section it pointed to, and the pointer now names the right place. Shortening text is where facts and pointers quietly break, so every cut gets read back.

### [2026-11-30] Our render check passed a color bar label that was never drawn, and then one that was drawn sideways
- **Section:** app (4)
- **What the AI said or produced:** The app builder's first version of the "5 or more" color bar label and the check it wrote for it (`reviews/fix/scratch/F-20261129-11/render_check.mjs`). The check read the label list the app hands to Plotly (colorbar.ticktext) and passed at 1280, 1440 and 390 px. The second version kept the label inside the chart and its check, which by then measured the drawn labels' positions, passed again.
- **What was actually true:** On a phone the color bar lies flat, 100 to 220 px wide, and its right end is the chart's edge. In the first version a centered "5 or more" ran about 25 px past the edge and Plotly silently dropped it, so the phone bar read 0 to 4 with no top label. In the second version the label fit, but six labels with a long last one crowded the bar, so Plotly tilted every label 30 degrees at 390 px and turned them on their side at 320 px, with "5 or more" lying across the end of the bar. (Before this task the phone bar read 0, 2 and 4 and never named the cap, `reviews/wave5/screens/r4_grade_phone_card_s4-rca-heatmap.png`.) The same check also failed a folded note at first for the opposite reason: it measured the folded text's layout height, which a closed details element still reports when a script asks, though it never paints it.
- **How we caught it:** Looking at the phone screenshots (shots/heatmap-390.png and heatmap-320.png) instead of trusting the PASS lines, both times.
- **Fix:** The flat phone bar labels the cap "5+", which fits like a plain number, and laptops keep "5 or more" beside the upright bar. The checks now read what is drawn: each color bar label's text, whether it sits inside the svg and whether Plotly rotated it (in the scratch check and in `app/scripts/test-render.mjs`, laptop and phone), and the fold's own height.
- **Caught by:** F-20261129-11 app builder, `reviews/ai-checks/F-20261129-11.md`
- **Our take:** Our automated render check passed the "5 or more" label twice, once when Plotly had silently dropped it on phones and once when it was drawn sideways. Both times we only caught it by looking at the phone screenshots instead of trusting the PASS lines. A check is only as good as what it measures, so the checks now read what is actually drawn on screen.

### [2026-11-30] The phone test never looked at radar axis names, and one ran off the edge at 320 px
- **Section:** app (2)
- **What the AI said or produced:** The phone checks in `app/scripts/test-render.mjs` (F-20261125-19) say "every axis title and tick label of every chart must sit inside the chart's svg" on 390 and 320 px phones, and the grade report (`reviews/grade-report.md`) said the radar "keeps all six labels" on the phone.
- **What was actually true:** The check measured axis titles and the x and y tick labels only. Radar axis names are drawn as angular axis ticks (g.angularaxistick), which it never looked at. At 320 px "Government Effectiveness" on s2-wgi-radar ran 1.4 px past the right edge. At 390 px, the size the grader used, all six fit.
- **How we caught it:** Measuring every radar axis name against the svg at 1280, 1440, 390 and 320 px while fixing the laptop clip of "Regulatory Quality" (DECISIONS.md G3.15).
- **Fix:** The radar circle is a little narrower under 360 px (`app/src/lib/figure.ts`, buildRadar). The phone checks count radar axis names as tick labels, and a new laptop check measures them at 1280 and 1440 px.
- **Caught by:** F-20261129-11 app builder, `reviews/ai-checks/F-20261129-11.md`
- **Our take:** The phone test said it checked every axis label, but it skipped radar labels, so "Government Effectiveness" running 1.4 px off a 320 px screen never showed up. The app builder found it by measuring every radar label while fixing a different clip, and the test now covers radar labels on phones and laptops. A test that claims "every label" has to be read to see what it really covers.

### [2026-11-30] The "approved" host lists in the app and the validator were wider than SOURCES.md
- **Section:** app (Methods)
- **What the AI said or produced:** The Methods data dictionary marked a source "Approved" when its web address was on a list copied from APPROVED_DOMAINS in `scripts/validate_charts.py`, which approved all of un.org and upenn.edu.
- **What was actually true:** SOURCES.md approves UN Comtrade (comtrade.un.org), not the whole United Nations domain, and hosts the Penn World Table at rug.nl and dataverse.nl, not upenn.edu. No manifest row used either host (the only un.org address is comtradeapi.un.org, UN Comtrade's data service), so nothing on the page was mislabeled, but the list would have passed a source nobody cleared.
- **How we caught it:** The claims checker (`reviews/claims-report.md`, row 140). The fix was checked with `reviews/fix/scratch/F-20261129-11/manifest_hosts.py`: 40 hosts, 598 manifest rows, no host changes status.
- **Fix:** `app/src/pages/methods/manifest.ts` mirrors SOURCES.md (comtrade.un.org and comtradeapi.un.org instead of un.org, no upenn.edu), G3.12 and fix task F-20261129-11. `scripts/validate_charts.py` was narrowed the same way the next day (F-20261130-1).
- **Caught by:** T5.2 claims checker (round 4), fixed by F-20261129-11 app builder and F-20261130-1, `reviews/ai-checks/F-20261129-11.md`
- **Our take:** The chart validator and the Methods page approved all of un.org and upenn.edu, which is wider than the sources we actually cleared in SOURCES.md. Nothing on the site used those hosts, but the list would have let an uncleared source through. The claim checker caught it, and the Methods page (F-20261129-11) and the validator (F-20261130-1) now match SOURCES.md.
