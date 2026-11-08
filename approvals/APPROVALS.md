# Approvals Package (Sun Nov 8 2026)

Everything that needs someone's OK before or during the build. **The build does not wait on any of it.** Each item has a fallback in `DECISIONS.md`, and agents switch to the approved version when the answer comes in.

| # | Who approves | What | Send | Answer needed by | Unlocks |
|---|---|---|---|---|---|
| A1 | Ramondo | 5 questions (email below) | Today | Before Gate 2 (Fri Nov 13) ideally | CEPII distances, official-text citations, poverty line, case study framing, group of 6 |
| A2 | The group | Packet 1: plan, case study topic, review areas (message + PDF below) | Today | Wed Nov 11 | Case study analysis (T2.9) proceeds on Option A unless someone objects |
| A3 | Cayden | Investment treaty page | **Done Nov 8** | | 29 BITs saved to `data/clean/policy_bits.csv`. ANSD loads from the Mac, so queue task D-ANSD downloads its bulletins. IMF press releases skipped (approved backups exist) |
| A4 | Cayden | Office hours booking | When she replies to A1 | Week of Nov 23 or Dec 1 | Her feedback on the draft |

When answers come in, save them as a `.md` file in `inbox/` (for example `inbox/ramondo-reply.md`). The work queue applies them on its next round.

---

## A1. Email to Ramondo

**To:** Natalia Ramondo (BU email)
**Subject:** EC391 Country App, Group 1 (Senegal): roster and a few source questions

> Hi Professor Ramondo,
>
> I'm in Group 1 working on Senegal for the country app project. I have a few quick questions.
>
> 1. Our sign-up row has six names (Oumou, Jae, Cayden, Ethan, Xuanyi Jiang and Ayush). Is a group of six ok, or should one of us move?
> 2. For "is the pattern of trade following gravity?", we'd like to run a gravity regression on Senegal's bilateral exports, like the one in Problem Set 1. Can we use the CEPII Gravity dataset for distance, common language and colonial ties?
> 3. For the case study we're looking at Senegal's start of oil and gas production in 2024 and the risk of Dutch disease, given the CFA franc peg. Since production is so new, is it ok to frame it as "early evidence and the risks to watch"?
> 4. For dates and legal status only (for example when Mali, Burkina Faso and Niger left ECOWAS, or AGOA's renewal), can we cite official texts from ECOWAS, the African Union, USTR and Senegal's official journal?
> 5. The World Bank moved its poverty line from $2.15 to $3.00 a day in 2025. Should we report the $3.00 line, the $2.15 line from the guidelines, or both?
>
> We'd also love to show you a draft at office hours around Dec 1, if that works.
>
> Thank you,
> Cayden Khullar

---

## A2. Packet 1 to the group

Attach `approvals/Packet-1-Senegal-App-Plan.pdf` and paste this in the group chat:

> Hey everyone, it's Cayden from the EC391 Senegal group. The country app is due Dec 11 and it's 25% of our grade, so I got us a head start.
>
> I'm building it with AI agents, which she requires for this project. All the data is already pulled from her approved sources, and it's showing some strong stuff. Senegal's oil exports went from about $18M in 2023 to almost $1B in 2024, and FDI is mostly loans for oil and gas projects. The attached one-pager has the plan.
>
> I need two things from each of you by Wednesday night:
>
> 1. Approve the case study topic, or object. I'm recommending oil and gas under the CFA franc peg, framed as "early evidence and the risks to watch." The backup is the EU fisheries deal. Details are on the PDF.
> 2. Claim one review area. You'll read that part of the site, flag anything off, and sign off. It's about 30 to 45 minutes per round, and it's our record for the peer survey, so it protects all of us.
>    - Country profile and governance
>    - Trade patterns and gravity
>    - Comparative advantage and value chains
>    - FDI and trade policy
>    - Case study and home page
>
> There are three rounds: this one, the draft site around Nov 20, and a final sign-off around Dec 4. No reply by a deadline counts as approval. We're aiming to submit Dec 8, a few days early.
>
> Also, the sign-up sheet has 6 of us and her cap is 5, so I've asked her if that's ok.

When people reply, paste their replies into `inbox/group-packet1.md`. The queue logs them in `reviews/group-feedback-1.md` and `CONTRIBUTIONS.md` and fills in the reviewers in `TEAM.md`.

---

## A3. Browser saves (done Nov 8)

1. **Investment treaties: done.** You passed the UNCTAD browser check, and the treaty tables were saved to `data/raw/unctad_iia/` and `data/clean/policy_bits.csv`: 29 BITs (21 in force) plus 15 treaties with investment provisions.
2. **ANSD: it loads from your Mac.** Its monthly foreign trade bulletins (BMSCE) run through September 2026. The queue's D-ANSD task downloads them, so there's nothing to do by hand.
3. **IMF press releases: skipped.** The profile and case study already have approved backups.

---

## A4. Office hours

Book through the Blackboard office hours sign-up link once she replies. Aim for the week of Nov 23 (draft site is live Nov 16) or Tue Dec 1 at the latest. Bring `reviews/office-hours.md` (Claude Code writes it, task T6.1).
