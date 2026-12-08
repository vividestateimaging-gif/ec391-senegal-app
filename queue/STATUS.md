# Queue status (2026-12-08 14:42)

Done: 99 of 111

## Ready to run
- F-20261129-12: Clearances final (G3.13): remove pending-clearance tags and lines from content and charts
- F-20261207-6: Methods page in plain words (decision 10)

## Waiting on Cayden
- F-20261125-10: Install poppler and rerun the blocs builder (WAEMU origin rule row) (Dec 7 (Cayden): not run because Homebrew is not installed on this Mac, so brew install poppler cannot run. Cayden chose to leave it waiting. To do it: install Homebrew from https://brew.sh in his own Terminal (it asks for his Mac password), then the 7 steps in NEEDS-YOU. The site already shows 30%. Only the clean fact row in data/clean/policy_case_facts.csv still says 40%. Nov 29 12:33: done_when updated because F-20261129-1 added two BCEAO chronology quotes to the builder (ECOWAS exit, PDF p.125, and WAEMU treaty in force, PDF p.77). If the builder stops on a new quote, run pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - and check the word 'quittent' appears once (steps in reviews/fix/F-20261129-1.md). Split from F-20261125-4 on Nov 25. Agents may not install system tools. The site already shows 30%. Only the clean fact row still says 40%. Steps in reviews/fix/F-20261125-4.md under Only Cayden can do.)

## Waiting on other tasks
- T6.3: Full recheck after group and Ramondo feedback (needs T5.4, T6.0, F-20261129-5, F-20261129-6, F-20261129-7, F-20261129-8, F-20261129-9, F-20261129-10, F-20261129-11, F-20261129-12, F-20261129-13, F-20261130-1, F-20261130-2, F-20261207-1, F-20261207-2, F-20261207-3, F-20261207-4, F-20261207-5, F-20261207-6, F-20261207-7, DEPLOY-1207)
- P3-BUILD: Build Packet 3 (final sign-off) (needs T6.3)
- P3-SEND: Send Packet 3 to the group (needs P3-BUILD)
- T6.5: Freeze: final checks, tag v1.0 (needs P3-BUILD, T6.3, P3-SEND)
- T7: Build the submission bundle (needs T6.5)
- T7-UPLOAD: Upload to Blackboard (needs T7)
- F-20261125-11: After the blocs builder rerun: s7 and s9 rebuild, MANIFEST row (needs F-20261125-10)
- F-20261129-13: Clearances final (G3.13): remove the pending banner and the Methods 'waiting for the professor' block (needs F-20261129-12)
- DEPLOY-1207: Redeploy the live site after the Dec 7 decision fixes (needs F-20261207-1, F-20261207-2, F-20261207-3, F-20261207-4, F-20261207-5, F-20261207-6, F-20261207-7)

## Unprocessed inbox notes
- group-review.md: will be processed next round
- ramondo-reply.md: will be processed next round

