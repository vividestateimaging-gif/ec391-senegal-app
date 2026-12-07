# Finish run (plan written Dec 1, run Mon Dec 7 2026)

Claude Code session, Cayden nearby approving prompts. Plan: `FINISH-RUN.md` (with the Dec 7 update at its top). `queue/NEEDS-YOU.md` had not changed since Nov 30, 08:12, so there were no new items to add.

## Phase 1

### 1. Redeploy the live site: done
- `vercel deploy --prod --yes` (Vercel CLI 65.12.1, logged in as ckhullar-6969). Deployment `dpl_ArBC68PjG9Y7UjtPFjUPnZ8L3XNL`, readyState READY, aliased to https://ec391-senegal-app.vercel.app.
- `curl -L https://ec391-senegal-app.vercel.app` gives 200 with no login (Vercel Authentication protects only preview URLs).
- Live `/data/charts/s4-rca-heatmap.json` has cocoa at 109.27 (shown as 109.3), with "Cocoa at 109.27 in 2023" in its text. The cap now only sets the colour.
- Live `/data/content/s3.md` has the "## A note on the data" heading, with the gravity paragraph ("these partner patterns...") just above it. The live JS bundle has the fold rule (`/^A note on\b/i`).

### 2. Poppler and the blocs builder (F-20261125-10): NOT run
- `brew install poppler` gives `command not found: brew`. Homebrew is not installed (no `/opt/homebrew/bin/brew` or `/usr/local/bin/brew`).
- `scripts/t15_policy/build_blocs_facts.py` line 75 calls `pdftotext` directly, so the builder can't run without poppler.
- Cayden chose (Dec 7) to leave it waiting. Note written: `inbox/blocs-builder.md`. Nothing in `data/clean/` changed.

### 3. Leftover preview servers: none
- `lsof -ti tcp:4191,4192` printed nothing (exit 1). They had already stopped.

### 4. Permission guard: done
- The first edit was refused by the permission check. Cayden approved it (Dec 7), and `Bash(.venv/bin/python:*)` is now in the allow list in `.claude/settings.json`, after the School folder Read rule.

### 5. The three sites the checker couldn't open
All three loaded from the Mac on Dec 7, and every figure checked matches. The round-4 checker had written "Not possible online: ANSD (TLS certificate error), UNCTADstat and UNDP (JS apps)" (`reviews/wave5/T5.1-r4.md` line 61). Today ANSD loaded without the certificate error. For UNCTAD and UNDP the site cites direct data files, not the JavaScript pages, and both load. Each file is byte-identical to our copy in `data/raw` (same SHA-256 as the manifest), so nothing has been revised. Cayden doesn't need to open anything. No AI-CHECKS entry is needed, because no number was wrong.

| Site | URL the site cites | What it says | Result |
|---|---|---|---|
| ANSD | https://www.ansd.sn/sites/default/files/2026-11/BMSCE_SEPT_2026.pdf and the other bulletins (listing https://www.ansd.sn/node/13514) | Sept 2026 Tableau 14: crude 30,24 + LNG 4,30 = 34.5% of Jan to Sep 2026 exports. Tableau 12: crude 4 287 538 thousand kg, +13,13%. Dec 2025: crude 5 119 888 t and 1 527 997 m FCFA. May 2026, mai-25 column: LNG 9 004 m FCFA and 35 721 t | matches (s9, home) |
| UNCTADstat | https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock | Senegal inward flow 52.495 (2003), 4789.997 (2023, 13.66572% of GDP), 3318.671 (2024), 36.577 (2025). Inward stock 13184.347 (2022) | matches (s6) |
| UNDP | https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv | Senegal hdi_2023 = 0.53, hdi_rank_2023 = 169 of 193 ranked, hdi_1990 = 0.377. Sub-Saharan aggregate 0.568 | matches (s1, s2, home) |

One small thing with no effect on the site: the Dec 2025 bulletin's Tableau 12 header says "Cumul des 11 mois", but its numbers are 12-month totals.

### 6. Gravity lecture numbers: all 5 match
Deck: School folder `materials/Class Material- Lecture notes and readings/7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf` (27 pages, page number = slide number). "Feyrer's slide 27" is slide 27 of this Ramondo deck, which presents Feyrer (2009). All five numbers are in `content/gravity.md` line 36.

| Our page | Slide text | Result |
|---|---|---|
| -1.12 for 2000 (slide 8) | "log Ye,i = Cons -1.12 log diste,i +1.11 log GDPe + 0.98 log GDPi" (year 2000) | matches |
| -1.46 for 2024 (slide 8) | "log Ye,i = Cons -1.46 log diste,i +1.35 log GDPe + 1.00 log GDPi" (year 2024) | matches |
| Feyrer's -0.46 (slide 27) | "α = -0.46**" | matches |
| her 0.98 (GDP) | "0.98 log GDPi" (importer GDP, 2000) | matches |
| and 1.00 (GDP) | "1.00 log GDPi" (importer GDP, 2024) | matches |

- The same numbers in `charts/gravity-distance-elasticity-by-year.json`, `gravity-peer-distance-elasticity.json` and the R squared values in `gravity-coefficients.json` (0.77 and 0.63) also match. The ratios on the page check out (-2.37 / -0.46 = 5.15, shown as 5.2 times).
- Worth knowing: Feyrer's paper (OPTIONAL SUEZ CANAL FEYRER.pdf, p.12) gives a range "between 0.15 and 0.46", with -0.458 in Table 1 column 4. The slide's -0.46 is the top of that range. Our line calling it "a lower bound" is our reading, not the slide's words.

### 7. Class dates
The School folder's `notes/` stop at 2026-10-29 and no deck carries a date, so the evidence is Ramondo's Blackboard messages (`email-log.md`) and deck posting times (`course.json`).

| Class | We use | What the folder shows | Result |
|---|---|---|---|
| Institutions | Nov 10 | Her Nov 8 message: "Nov 10 topic: institutions as a source of comparative advantage. Reading: Nunn." Notes of Oct 29: "Institutions is next week" | confirmed |
| Small-country tariffs | Nov 17 | Her Nov 12 message: "Trade policy readings covered the week of Nov 17." Deck posted Nov 12. Tariffs are slides 19 to 24, early in the deck | confirmed |
| WTO rules and non-tariff barriers | Nov 19 | Slides 43 to 50 (WTO slide 49, non-tariff barriers slide 50). The study PDFs split the deck about 19 slides a class, which puts slides 32 to 50 on Nov 19 and slide 51 onward on Nov 24, but that split is estimated | probable, not confirmed. Nothing supports Nov 24. Keep Nov 19 unless Cayden remembers otherwise |

### 8. AI-check takes: drafted
25 takes covering 31 candidates (6 merged as repeats), in `reviews/ai-checks/our-take-2-DRAFT.md`, plus the update line for the 2026-11-28 entry. None of the 31 already had a take. The round-4 claim that BCEAO "gives a different date" is told as the checker's own error (take 18). I changed the update line's date from Nov 30 to Dec 7.

### 9. Contributions: drafted
`reviews/contributions-DRAFT.md`: 17 Cayden lines from Nov 8 to Dec 7. No teammate lines, because no `inbox/group-packet1.md`, `inbox/group-packet2.md` or `reviews/group-feedback-*.md` exists.

## Phase 3
- `inbox/decisions-2026-12-01.md`: the 12 decisions, word for word.
- `inbox/ai-checks-our-take-2.md`: the 25 takes, for the queue to copy into `AI-CHECKS.md`.
- `CONTRIBUTIONS.md`: the 17 lines appended.
- Repo public. Secrets scan of every tracked file and the full git history: no `.env`, `.vercel/`, key or credential files ever committed (`.env` and `.vercel` are git-ignored). No API keys, tokens, private keys or password assignments. The only key-like hits were a World Bank URL slug ("ask-nicole-..."). The only personal item beyond names is Cayden's BU email, in 5 tracked files and as the author email on every commit since Nov 24. Cayden saw this and approved public (Dec 7). `gh repo edit ... --visibility public` then `gh repo view --json visibility` gives `"visibility":"PUBLIC"`.
- `inbox/done.md` was already written by Cayden (Packet 2 sent and approved), so it was left as is.

## Phase 4
- `inbox/overnight-2026-12-07.md` written. Item 3 says "Tuesday's T6.3" (not Thursday) and drops "the group replies". Item 7 uses the Dec 7 calendar, because the plan's text still had the old Wed and Thu dates.
