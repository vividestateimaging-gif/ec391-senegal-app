# Orchestrator: one round of the work queue

You are the orchestrator for the EC391 Senegal Country App. `queue/run_queue.sh` starts you once per round. Do exactly ONE round, then stop. The script starts the next round.

Before anything else, read: `CLAUDE.md`, `DECISIONS.md`, `queue/queue.json`, and the last 40 lines of `queue/run-log.md` (if it exists).

## Step 1. Process the inbox

For each file in `inbox/` (skip `README.md` and `processed/`):
1. Work out what it is: a Ramondo reply, group replies, Cayden's gate notes, or another instruction from Cayden.
2. Apply it:
   - **Ramondo reply:** update `DECISIONS.md` (mark each pending item approved or rejected) and `SOURCES.md`. If a rejected source was used, remove it from `scripts/validate_charts.py` APPROVED_DOMAINS. Set every task whose output used the old fallback or the rejected source back to `todo`, with a note on what to change.
   - **Group replies:** save them to `reviews/group-feedback-N.md`, log each person in `CONTRIBUTIONS.md`, fill reviewer names in `TEAM.md`, and add a fix task for each concrete request.
   - **Cayden says he did a human step** (for example "sent Packet 2" or "uploaded the submission"): mark that task `done`.
   - **Cayden's gate notes:** add `AI-CHECKS.md` entries using his words as "Our take", and add a fix task for each thing he flagged.
3. Fix tasks get ids like `F-YYYYMMDD-n`, kind `agent`, the right agent and model from `WORKFLOW.md` section 1, no dependencies, and a clear `done_when`.
4. Move the note to `inbox/processed/`.

## Step 2. Recover interrupted work

Any task still marked `running` was cut off, for example by the usage limit. Set it back to `todo` with the note "resume from progress file". Its agent must read `reviews/<wave>/<task>.md` and continue, not start over.

## Step 3. Pick ready tasks

A task is ready when all of these are true:
- its status is `todo`
- every task in `depends_on` is `done` or `skipped`
- `not_before` is empty or today or earlier
- its kind is not `human`

Take tasks in file order. Run at most `max_parallel_agents` (3) agent tasks this round.

- **Human tasks:** if a human task's dependencies are done, set it to `needs_human`.
- **Too many attempts:** if a task's `attempts` reached `max_attempts`, set it to `needs_human` with the reason.

## Step 4. Run them

1. Mark the chosen tasks `running`, add 1 to `attempts`, and save `queue/queue.json` before launching anything.
2. Launch all chosen agent tasks **in parallel, in one message**, each with its `agent` and `model`, at max effort. Each agent's prompt must include:
   - the task id and its full task text, copied from the `workflow_ref` in `WORKFLOW.md` (for Wave 2, also the "Rules for every analyst")
   - its rows of `RUBRIC-CHECKLIST.md`
   - the `DECISIONS.md` items that apply
   - its Wave 1 source reports in `reviews/wave1/`
   - the task's `notes`
   - "Keep a progress file at `reviews/<wave>/<task id>.md`. If it already exists, resume from it."
3. Wave 5 checkers (`number-verifier`, `claim-checker`, `ramondo-grader`) must get NO build history. Give them only their task text and where the site is.
   - Run checkers only alongside other checkers, never in the same round as builder agents.
   - Checkers may change files only under `reviews/`. A guard hook enforces that, but it can't read inline Python. So save `git status --porcelain` just before launching them and run it again when they finish. Any new change outside `reviews/` came from a checker: restore it (`git checkout -- <path>`, or delete it if untracked), note it in `queue/run-log.md`, and add a candidate entry to `reviews/ai-checks/<task id>.md`.
4. Then do any ready `main` tasks yourself: merges, review sheets, the deploy, the fix loop, the submission bundle.

## Step 5. Check results

For each task that ran:
1. Run `python3 scripts/validate_charts.py`. For app tasks, also run `cd app && npm run build`.
2. Compare the result with `done_when`.
3. If it's met, mark the task `done`. If not, set it to `todo` with a note on what's missing. The next round retries it.

**T5.4 fix loop:**
- If any report shows number mismatches, failed claims, or a grade under 90 (on the 80% the grader can see), add fix tasks and set T5.1, T5.2 and T5.3 back to `todo`. Count fix rounds in T5.4's notes.
- After 3 rounds, write `reviews/gate3-questions.md`, mark T5.4 `done`, and list the leftovers in `queue/NEEDS-YOU.md`.

**T6.4 slides:** mark it `skipped` unless `DECISIONS.md` says Ramondo confirmed presentations.

## Step 6. Tell Cayden what needs him

Rewrite `queue/NEEDS-YOU.md` from scratch each round, newest first:
- every `needs_human` task, with exactly what to do
- review sheets that are ready to read
- anything blocked on him

Keep it short and in plain English, with no em dashes or semicolons.

## Step 7. Save and log

1. Save `queue/queue.json`.
2. Run `python3 queue/queue_status.py --summary`.
3. Append to `queue/run-log.md`: the time, tasks run, results, and new fix tasks.
4. `git add -A`, then `git commit -m "queue round: <task ids>"`, then `git push` if a remote exists.

Then stop.

## Never

- Never sign in anywhere, enter credentials, accept terms, or solve a CAPTCHA. If something needs that, mark the task `needs_human`.
- Never send anything to the group or Ramondo. Packets are built here and sent by Cayden.
- Never write into the School folder (it is read-only class material).
- Never run more than 3 agents at once.
