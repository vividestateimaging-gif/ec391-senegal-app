# Queue status (2026-11-29 14:39)

Done: 67 of 86

## Ready to run
- T5.1: Number verifier
- T5.2: Claim checker
- T5.3: Ramondo grader

## Waiting on Cayden
- F-20261125-10: Install poppler and rerun the blocs builder (WAEMU origin rule row) (Nov 29 12:33: done_when updated because F-20261129-1 added two BCEAO chronology quotes to the builder (ECOWAS exit, PDF p.125, and WAEMU treaty in force, PDF p.77). If the builder stops on a new quote, run pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - and check the word 'quittent' appears once (steps in reviews/fix/F-20261129-1.md). Split from F-20261125-4 on Nov 25. Agents may not install system tools. The site already shows 30%. Only the clean fact row still says 40%. Steps in reviews/fix/F-20261125-4.md under Only Cayden can do.)
- D-BUILD: Design build on the design branch, preview deploy (Nov 29 13:35 round: everything built except the preview deploy. Branch design (head ba3436c, all commits by ckhullar@bu.edu) in .worktrees/design: audit items 1, 2 with 2b, 4, 5, 6, 7 (restyle), 8, 9, 10 (fold only). Item 3 and figure numbers left out (need page text). npm run build, validator 144/144, render test 514/514, check_content clean, no em dashes or semicolons. Heights at 1440: /trade 44,939 to 34,029, /fdi 30,304 to 22,719, /macro 31,292 to 27,251. Missing: preview URL. `vercel deploy --yes` failed with 'fetch failed' for the agent (whoami x3, deploy x1, also with the sandbox off) and once for the orchestrator (--cwd .worktrees/design). Per inbox/processed/vercel-fix.md, not retried. needs_human: Cayden runs `vercel deploy --yes` from .worktrees/design and puts the URL in an inbox note (or approves from the screenshots in reviews/design/scratch/D-BUILD/after/shots/). Mark done when the preview URL exists. Added Nov 28 22:40 from inbox/design-track.md (Cayden). Never switch branches in the main checkout. Never edit content/, charts/, analysis/, data/ or config/. Ideas to consider: a Rubric map page linking each of Ramondo's numbered questions to where it is answered, a Key findings box per section built only from existing takeaways text, collapsible chart notes and sources, sticky section navigation with progress, takeaway-first chart cards, a home page that tells the story (oil boom, debt, case study), scroll-story feel on the case study if it fits, better phone layout, tap targets and tables. Keep a progress file at reviews/design/D-BUILD.md.)

## Waiting on other tasks
- T5.4: Fix loop (needs T5.1, T5.2, T5.3)
- G3-REVIEW: Gate 3 review sheet for Cayden (does not block) (needs T5.4)
- P2-BUILD: Build Packet 2 for the group (needs T5.4)
- P2-SEND: Send Packet 2 to the group (needs P2-BUILD)
- T6.1: Office hours prep sheet (needs T5.4)
- T6.3: Full recheck after group and Ramondo feedback (needs T5.4, T6.0)
- T6.4: Slides (only if presentations are confirmed in DECISIONS.md) (needs T6.3)
- P3-BUILD: Build Packet 3 (final sign-off) (needs T6.3)
- P3-SEND: Send Packet 3 to the group (needs P3-BUILD)
- T6.5: Freeze: final checks, tag v1.0 (needs P3-BUILD)
- T7: Build the submission bundle (needs T6.5)
- T7-UPLOAD: Upload to Blackboard (needs T7)
- F-20261125-11: After the blocs builder rerun: s7 and s9 rebuild, MANIFEST row (needs F-20261125-10)
- D-MERGE: Cayden approves the design (then merge design into main) (needs D-BUILD)

