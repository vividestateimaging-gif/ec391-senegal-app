# Candidate AI-CHECKS entries from G2-REVIEW (queue round 4 and its 12:24 restart, orchestrator)

For Cayden to review before they go into `AI-CHECKS.md`. Found by the queue orchestrator while building the Gate 2 review sheet and running the Wave 3 resume passes. None reached the site.

### [2026-11-09] The orchestrator told three page writers that 13 chart files cite internal ids in their notes. It is 34 files, and 4 of the 13 were false hits
- **Section:** all (chart notes), and the Wave 3 prompts for T3.1, T3.2 and T3.3
- **What the AI said or produced:** The round 4 prompts to the page writers said "13 chart files in sections 1, 2, 7 and 9 cite internal ids such as G1.6 or T1.3 in their notes", and the T3.2 prompt said "Five s7 charts cite internal ids ... in their notes". The count came from a `grep` over whole chart files in four sections. The Wave 2 report had also named only sections 1, 2 and 7 for this issue.
- **What was actually true:** Four of the 13 (s7-bloc-members, s7-integration-stages, s7-restrictions, s7-sez-regime) hold the id only in their `pending_clearance` field, which is meant to hold ids and is not shown as text. Only one s7 chart (s7-agreements) cites an id in its note. Across all sections, 34 chart files show internal ids to readers: 33 in notes and 3 section 5 charts in the takeaway line (gravity 6, section 1: 4, 2: 2, 3: 3, 4: 8, 5: 8, 7: 1, 9: 2). Checked with `scripts/find_internal_ids.py`, which skips `pending_clearance`.
- **How we caught it:** Before writing the count into the Gate 2 decision (D11), the orchestrator re-counted with a script that reads only the text fields readers see, across every section.
- **Fix:** Gate 2 decision D11 now gives the right scope and points to the script. The writers' instruction (use plain words in page text, leave chart notes for Gate 2) did not depend on the count, so the running agents were not interrupted.
- **Caught by:** queue orchestrator (G2-REVIEW)
- **Our take:**

### [2026-11-09] The orchestrator sent two instructions to running agents that the prompt log did not record
- **Section:** process (`prompt-log/PROMPTS.md`, which is submitted with the site)
- **What the AI said or produced:** During the 12:24 restart of round 4, the orchestrator found a wrong citation on the section 1 page and an uncited list on the section 7 page while T3.1 and T3.2 were still running. It sent each agent a correction with the SendMessage tool (about 12:34 and 12:36), assuming the hook logs every prompt sent to a subagent, as CLAUDE.md says.
- **What was actually true:** The hook in `.claude/settings.json` fires only on the Task and Agent tools, and `.claude/hooks/log_prompt.py` reads only a `prompt` field, so neither message reached the log. Both changed what the agents wrote (T3.1 fixed the citation from the message). The prompt log would have been missing two instructions that shaped the site.
- **How we caught it:** Before writing the run log, the orchestrator checked that every prompt of the round was in `prompt-log/PROMPTS.md`. The three Agent prompts were there, the two messages were not.
- **Fix:** Both messages were appended to `prompt-log/PROMPTS.md` word for word with `scripts/log_sent_message.py`, which uses the hook's own format and lock and marks each entry "sent with SendMessage, added by hand". Extending the hook to SendMessage is Cayden's call, listed in `queue/NEEDS-YOU.md`.
- **Caught by:** queue orchestrator (G2-REVIEW)
- **Our take:**
