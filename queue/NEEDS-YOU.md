# Needs you (updated Mon Nov 9, 06:00)

Nothing is blocked on you right now. The case study (T2.9) is done, so every Wave 2 section now has charts and answers. The next round merges Wave 2 (T2.10). The Gate 2 review sheet comes right after it.

## When replies arrive
- Ramondo's answer to the A1 email (CEPII distances, official texts, poverty line, case study framing, group of six): paste it into `inbox/ramondo-reply.md`. Section 7 has 11 facts waiting on her answer about official texts. The queue switches them with one setting and re-runs the section.
- Packet 1 replies from the group (due Wed Nov 11): paste them into `inbox/group-packet1.md`. The case study is now built on Option A. If the group objects, their replies turn into a fix task.
- Both messages are in `approvals/APPROVALS.md` if you haven't sent them yet.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's page on the 2025 Woodside v. Senegal case as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. It lets section 7 name the investor from an approved source: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a newer Senegal non-tariff measure inventory (possibly 2021). Download it only if no sign-in is needed. Section 7 uses the 2012 one.

## Saved for Gate 2 (Fri Nov 13), nothing to do now
The agents and the orchestrator raised these. They will go on the Gate 2 review sheet.

New this round (case study, section 9):
- The verdict to check: no Dutch disease is visible after 19 months of oil. Inflation stayed below the euro area's, the real exchange rate against the euro area fell 2.4%, exports other than oil grew, and factories' share of GDP was falling before oil arrived. The live risk is debt: 127.7% of GDP in 2025, 181 of 190 countries (1 = lowest debt). Do you believe it, and does it answer her question?
- 6 AI-CHECKS candidates in `reviews/ai-checks/T2.9.md`: 4 from the agent and 2 the orchestrator found. That makes 53 in total. One of the 4 is the Wave 1 "thousand tonnes" label slip flagged last round.
- Every ratio in section 9 (debt, current account, deficit, revenue) uses the IMF's, the World Bank's or BCEAO's own GDP figure, because no approved file has these amounts in money terms to divide by World Bank GDP. Your rule G1.3 says World Bank GDP for every "% of GDP". Approve the footnoted exception, or ask for more data.
- The World Bank says oil output is "already at capacity" and easing from its 2025 peak. Yet ANSD's crude tonnes for January to September 2026 are 13.1% above the same months of 2025. The page shows both and picks no side. Keep that, or drop the World Bank quote.
- DECISIONS.md G1.1 says "about 18 months of production". The computed count is 19 months to the end of 2025 (28 in ANSD's monthly data), and the text uses those. Update G1.1 if you like.
- Optional data: ANSD's quarterly GDP (https://www.ansd.sn/node/13548 and https://www.ansd.sn/node/13518) would show growth outside oil quarter by quarter. Say if you want a data task for it. The case study works without it.
- Four small wording fixes go into the merge next round. Two say too much about where the refinery's crude comes from (sections 4 and 9). One makes 13.5% (crude only, section 3) and 13.6% (crude and gas, section 9) clearly different measures. One names the 2016 gas find more carefully than the IMF does. Nothing for you to do.

From batch C (sections 6 and 7, ANSD data):
- 14 AI-CHECKS candidates: 5 in `reviews/ai-checks/T2.7.md`, 5 in `T2.8.md`, 4 in `D-ANSD.md`.
- FDI ranks leave out economies under 1 million people and 24 financial centres named in UNCTAD's World Investment Reports (2019 and 2026). The UK stays in. Ranks for all economies are shown alongside. Approve the rule or change it.
- FDI motives: the split of 2024 FDI into "resource-seeking" and "market-seeking" is our own grouping of the central bank's sector names. Energy counts as market-seeking and industry is left unassigned. Approve or change it.
- ANSD published three late-2025 totals in two versions (December 2025 exports, October and November 2025 imports). The file uses the version ANSD re-posted in June 2026, which matches ANSD's own year-to-date figure and Comtrade. The oil and gas lines are the same in both versions, so the case study doesn't depend on it. Confirm the choice.

From sections 1, 2 and 5:
- 10 AI-CHECKS candidates: 4 in `reviews/ai-checks/T2.1.md`, 3 in `T2.2.md`, 3 in `T2.6.md`.
- Election details (G1.10): the facts table says the president was "elected in 2024". It also explains how presidents are elected and that a Prime Minister leads the government, without a name. G1.10 says "who is president and nothing more". Keep it, or cut it to the name only (one line in `analysis/s1/profile.py`).
- Section 2 says Senegal is "in the top quarter" of the region on 9 of 12 index measures. The script counts 7 of 27 as top quarter. Under the simpler rule (rank of 27 divided by 27, 26%) it would be 7 of 12. Pick the rule the site should use.
- Chart notes cite our internal ids, such as "G1.2" and "T1.3". Decide before Wave 3 whether site text should say it in plain words instead.
- Data the agents asked for (none blocks anything): manifest rows for the six `gvc_*` clean files, a clean file of poverty survey names, and optionally WDI land area, the ANSD 2023 census total, a BEC to HS6 table and the OECD TiVA country note for Senegal.

From batch A (sections 3, 4 and gravity):
- 23 AI-CHECKS candidates: 11 in `reviews/ai-checks/T2.3.md`, 7 in `T2.4.md`, 5 in `T2.5.md`.
- Gravity: should the headline be the full OLS (her template, the agents' pick) or PPML?
- Section 4: wigs and hair articles (HS 67) top the Problem Set 1 top-five list but are only 1.2% of exports. Keep them, or add a size filter.
- Wave 1 slip: T1.2 counted Hong Kong, Israel and Macao among the "17 partners without coordinates". They do have coordinates, so the real count is 14 (0.15% of trade). G1.8 in `DECISIONS.md` repeats the 17. No chart changes.
- Mali's BACI data looks unreliable in 2003 and 2024. Section 3 keeps Mali with a caveat.
