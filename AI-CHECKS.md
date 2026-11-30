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
