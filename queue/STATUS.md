# Queue status (2026-11-29 03:05)

Done: 62 of 82

## Ready to run
- T5.1: Number verifier
- T5.2: Claim checker
- T5.3: Ramondo grader
- D-AUDIT: Design audit: top 10 changes ranked by reader and grade impact

## Waiting on Cayden
- F-20261125-10: Install poppler and rerun the blocs builder (WAEMU origin rule row) (Split from F-20261125-4 on Nov 25. Agents may not install system tools. The site already shows 30%. Only the clean fact row still says 40%. Steps in reviews/fix/F-20261125-4.md under Only Cayden can do.)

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
- D-BUILD: Design build on the design branch, preview deploy (needs D-AUDIT)
- D-MERGE: Cayden approves the design (then merge design into main) (needs D-BUILD)

