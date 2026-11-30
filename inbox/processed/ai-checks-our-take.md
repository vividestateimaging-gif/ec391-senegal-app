# DRAFT: Our take on the AI-check candidates (for Cayden to edit)

Drafted by Claude (chat) on Nov 29 for Cayden to rewrite in his own words. Ramondo wants OUR critical analysis, so edit every line until it sounds like you, cut any you don't agree with, and add your own.
When you're happy with it, move this file into the inbox (command at the bottom). The queue copies each candidate into AI-CHECKS.md with your take.

Format: candidate file | candidate title | Our take

---

1. T1.1.md | The plan asked for WGI "percentile rank", which no longer exists
Our take: The AI planned the governance section from how the World Bank data looked a few years ago, not how it looks now. Lesson for us: check the live source before trusting an AI's description of what a dataset contains.

2. T1.1.md | The "$2.15 a day" poverty line in the plan is out of date
Our take: The AI (and even the guidelines) used the old $2.15 line, but the World Bank switched to $3.00 in June 2025, and the two give 9.9% vs 17.9% poverty for Senegal. A model's knowledge has a cutoff, so anything that changes over time has to be checked against the current source.

3. T1.2.md | The plan expected BACI to match WDI "within a few percent". For Senegal's imports it is off by 31% to 56%
Our take: The AI's assumption sounded reasonable, so it would have been easy to never test it. We only found the gap because we compared the two sources directly, and now the site explains why they differ instead of hiding it.

4. T2.3.md | First partner chart said India "rose fastest" when India's export share fell
Our take: The code grabbed the 2nd and 3rd biggest partners and the AI wrote "rose fastest" over them, so the sentence contradicted its own numbers. Reading every AI sentence next to the numbers it quotes is the cheapest check there is, and it caught this right away.

5. T2.10.md | Section 9 labeled HS 2711 "Natural gas" while Senegal's 2019-2024 HS 2711 exports were almost all butane
Our take: The AI went with the obvious label for the product code, but the 6-digit data showed it was butane, not natural gas. For our oil and gas case study that difference matters, because LNG exports only started in 2025.

6. F-20261126-12.md | Section 4's typed heading names: "wigs and other articles of human hair" for a heading that is 98% synthetic hairpieces
Our take: An AI typed product names from memory instead of pulling them from the data, and our top RCA product turned out to be synthetic hairpieces, not human hair wigs. It showed us that anything typed by an AI, even a label, has to trace back to a file.

7. F-20261126-5.md | "Mauritania withdrew from ECOWAS before 2003" was a fact the AI knew, not one it looked up
Our take: The coding was right, but the AI cited a "DESTA withdrawal file" that doesn't exist in our project. That is the scariest kind of AI error, a real-sounding source for a fact it remembered, and it's why we check every citation.

8. F-20261125-4.md | WAEMU's rule of origin was given as 40% value added, from a summary of the 1994 treaty, while the 2017 WTO review gives 30%
Our take: The AI used an old summary instead of the newest official review. Rules change over time, so for policy facts we now go to the most recent primary source and keep the old number only as history.

9. F-20261125-4.md | The HIPC completion point was dated March 2004 from the staff paper that only recommended it
Our take: The AI read the date on a staff recommendation as the date of the decision. The IMF press release a month later is the real milestone, which taught us to separate "recommended" from "approved" in official documents.

10. F-20261125-3.md | Section 9 world ranks used the wrong set of economies (two World Bank economies lost, Taiwan counted)
Our take: The rank code matched country codes as-is, so Kosovo and West Bank and Gaza fell out and Taiwan got counted. Senegal barely moved, but almost every "of N" was off by one, and only re-deriving the ranks from raw files caught it.

11. F-20261118-4.md | The case study said no approved source names the oil operators, but two approved reports the project already used give names, shares and barrels per day
Our take: The AI said "no source has this" without actually searching, even though the answer sat in a report we already cited. Claims that something doesn't exist need checking just as much as claims that it does.

12. F-20261129-1.md | Law 2017-07: the site said zone firms "lose their approval", the law says the approval "may be withdrawn"
Our take: One word changed the meaning of the law, from automatic to possible. AI summaries tend to make rules sound firmer than they are, so we quote the legal text itself for anything about policy.

13. T3.4.md | My own first drafts of the section 4, 5 and 6 pages passed both checkers with wrong words around right numbers
Our take: Our automated checks confirmed every number but couldn't judge the sentences around them, so wrong claims passed. That's why we added a human-style reread and an independent claim checker, because a correct number can still sit inside a false sentence.

14. F-20261129-4.md | Our own number check locked in the loose wording instead of testing the claim
Our take: The check meant to catch errors was written to expect the AI's wording, so it protected the mistake. Checks written by the same AI that wrote the content can inherit its blind spots, which is why we used separate checker agents that never saw the build.

---

To submit after editing (Terminal):
mv ~/Projects/ec391-senegal-app/reviews/drafts/ai-checks-our-take-DRAFT.md ~/Projects/ec391-senegal-app/inbox/ai-checks-our-take.md
