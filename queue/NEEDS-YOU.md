# Needs you (updated Mon Nov 9, 00:50)

Nothing is blocked on you right now. Sections 1, 2 and 5 are done (T2.1, T2.2, T2.6), on top of sections 3, 4 and gravity. The next round starts Wave 2 batch C: T2.7 FDI, T2.8 trade policy and D-ANSD (the ANSD monthly trade bulletins). The case study (T2.9) runs once D-ANSD is done.

## When replies arrive
- Ramondo's answer to the A1 email (CEPII distances, official texts, poverty line, case study framing, group of six): paste it into `inbox/ramondo-reply.md`.
- Packet 1 replies from the group (due Wed Nov 11): paste them into `inbox/group-packet1.md`.
- Both messages are in `approvals/APPROVALS.md` if you haven't sent them yet.

## Saved for Gate 2 (Fri Nov 13), nothing to do now
The agents and the orchestrator raised these. They will go on the Gate 2 review sheet.

New this round (sections 1, 2 and 5):
- 10 more AI-CHECKS candidates need your "Our take": 4 in `reviews/ai-checks/T2.1.md`, 3 in `T2.2.md`, 3 in `T2.6.md`. That makes 33 in total with the 23 below.
- Election details (G1.10): the facts table says the president was "elected in 2024". It also explains how presidents are elected (five-year term, two terms at most) and that a Prime Minister leads the government, without a name. G1.10 says "who is president and nothing more". Keep it, or cut it to the name only (one line in `analysis/s1/profile.py`).
- Section 2 says Senegal is "in the top quarter" of the region on 9 of 12 index measures. The script counts 7 of 27 as top quarter. Under the simpler rule (rank of 27 divided by 27, 26%) it would be 7 of 12. Pick the rule the site should use.
- Chart notes cite our internal ids, such as "G1.2" and "T1.3". Decide before Wave 3 whether site text should say it in plain words instead.
- Data the agents asked for (none blocks anything):
  - Manifest rows for the six `gvc_*` clean files. Rule 1 wants every file traced. Their raw files are listed already.
  - A clean file of poverty survey names. Section 2 reads them from a raw footnotes file.
  - Optional: WDI land area for every country (to rank Senegal's size), the ANSD 2023 census total, and a BEC to HS6 table (for intermediate imports past 2022).
  - Optional, needs your browser: the OECD TiVA country note for Senegal, as a cross-check.

From batch A (sections 3, 4 and gravity):
- 23 AI-CHECKS candidates: 11 in `reviews/ai-checks/T2.3.md`, 7 in `T2.4.md`, 5 in `T2.5.md`.
- Gravity: should the headline be the full OLS (her template, the agents' pick) or PPML?
- Section 4: wigs and hair articles (HS 67) top the Problem Set 1 top-five list but are only 1.2% of exports. Keep them, or add a size filter.
- Wave 1 slip: T1.2 counted Hong Kong, Israel and Macao among the "17 partners without coordinates". They do have coordinates, so the real count is 14 (0.15% of trade). G1.8 in `DECISIONS.md` repeats the 17. No chart changes.
- Mali's BACI data looks unreliable in 2003 and 2024. Section 3 keeps Mali with a caveat.
