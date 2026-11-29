Design track (from Cayden via Claude chat, Nov 28 21:52). Add these tasks to queue.json at the start of the next round. They run AFTER the current fix round, not in parallel with it.

Goal: make the site read better, feel more intuitive and interactive, and flow better, without changing any facts, numbers or rubric answers. The grader marked us down for readability and page length, so this should also help the score.

Tasks:
1. D-AUDIT (agent app-builder or research-writer, model opus). depends_on: every F-20261126-* fix task (so it starts only after fix round 2 is done, including F-20261126-10 and -11, which touch the same layout). Read-only. Open every page at 1440x900 and 390x844, take screenshots, and write reviews/design/audit.md: the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files, and the risk. No file changes outside reviews/design/.
2. D-BUILD (agent app-builder, model opus). depends_on: D-AUDIT. Work on a git branch named `design` in a worktree inside the repo at .worktrees/design (add .worktrees/ to .gitignore and .vercelignore first, so it never ships or gets committed on main). Do not switch branches in the main checkout, because other agents and checkers use it. Edit only app/ (layout, components, styles). Never edit content/, charts/, analysis/, data/ or config/. Implement the audit's top items. Ideas Cayden wants considered:
   - A "Rubric map" page: each of Ramondo's numbered questions links to the exact place it is answered.
   - A short "Key findings" box at the top of each section, built only from text that already exists in the section's takeaways (no new claims or numbers).
   - Collapsible chart notes and sources ("How this was built" toggle) so pages get shorter without deleting anything.
   - Sticky section navigation with a progress indicator.
   - Takeaway-first chart cards with one consistent layout.
   - A home page that tells the story (oil boom, debt, case study) more clearly.
   - Smoother flow and interactivity, including a scroll-story feel on the case study if it fits.
   - Better phone layout, tap targets and table handling.
   Guardrails: npm run build passes, the chart validator passes, the render test passes for every chart, every rubric answer still renders (check_content clean), no em dashes or semicolons added to reader-facing text, no heavy new dependencies. Then deploy a PREVIEW from the worktree with `vercel deploy --yes` (never --prod) and put the preview URL at the top of NEEDS-YOU with a short list of what changed.
3. D-MERGE (kind human). depends_on: D-BUILD. Waits for Cayden to write "approve design" (or a list of changes) in inbox/. On approval the orchestrator merges `design` into main, runs all the checks, and deploys to production at the next deploy.

Timing: Packet 2 (P2-BUILD) does NOT wait for the design track. If Cayden approves the design before T6.3 starts, merge it first so the full recheck grades the new design. If no decision by the time T6.3 is ready, T6.3 runs without waiting.
