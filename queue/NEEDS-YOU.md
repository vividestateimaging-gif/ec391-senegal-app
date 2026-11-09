# Needs you (updated Mon Nov 9, 02:17)

Nothing is blocked on you right now. Wave 2 batch C is done: FDI (T2.7), trade policy (T2.8) and the ANSD monthly trade bulletins (D-ANSD, all 45 from Jan 2023 to Sep 2026). The next round runs the case study (T2.9) on its own, now that the ANSD data is in. Then come the Wave 2 merge (T2.10) and the Gate 2 review sheet.

## When replies arrive
- Ramondo's answer to the A1 email (CEPII distances, official texts, poverty line, case study framing, group of six): paste it into `inbox/ramondo-reply.md`. Section 7 has 11 facts waiting on her answer about official texts. The queue switches them with one setting and re-runs the section.
- Packet 1 replies from the group (due Wed Nov 11): paste them into `inbox/group-packet1.md`. The case study runs next round on Option A. If the group objects, their replies turn into a fix task.
- Both messages are in `approvals/APPROVALS.md` if you haven't sent them yet.

## Optional, needs your browser (nothing blocks)
- Save UNCTAD's page on the 2025 Woodside v. Senegal case as HTML into `data/raw/unctad_iia/`, then drop a note in `inbox/`. It lets section 7 name the investor from an approved source: https://investmentpolicy.unctad.org/investment-dispute-settlement/cases/1427/woodside-v-senegal
- Check https://trainsonline.unctad.org for a newer Senegal non-tariff measure inventory (possibly 2021). Download it only if no sign-in is needed. Section 7 uses the 2012 one.

## Saved for Gate 2 (Fri Nov 13), nothing to do now
The agents and the orchestrator raised these. They will go on the Gate 2 review sheet.

New this round (sections 6 and 7, ANSD data):
- 14 more AI-CHECKS candidates need your "Our take": 5 in `reviews/ai-checks/T2.7.md`, 5 in `T2.8.md`, 4 in `D-ANSD.md`. That makes 47 in total.
- FDI ranks leave out economies under 1 million people and 24 financial centres named in UNCTAD's World Investment Reports (2019 and 2026). The UK stays in. Ranks for all economies are shown alongside. Approve the rule or change it.
- FDI motives: the split of 2024 FDI into "resource-seeking" and "market-seeking" is our own grouping of the central bank's sector names. Energy counts as market-seeking and industry is left unassigned. Approve or change it.
- ANSD published three late-2025 totals in two versions (December 2025 exports, October and November 2025 imports). The file uses the version ANSD re-posted in June 2026, which matches ANSD's own year-to-date figure and Comtrade. The oil and gas lines are the same in both versions. Confirm the choice.
- The case study brief quotes IMF figures for FDI as a share of GDP. The site uses World Bank GDP (G1.3), which gives slightly different numbers. T2.9 has been told to use the section 6 chart or footnote the IMF figure.
- Wave 1 slip found by the ANSD agent: a case study file labels crude oil weight as "thousand tonnes", but the values are in tonnes. Nothing uses it yet, and T2.9 has been told.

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
