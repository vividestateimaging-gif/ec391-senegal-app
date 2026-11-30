# Kickoff Prompts (v3, Claude Code on your Mac)

## The short version

1. **Once:** run S1 in Terminal, then paste the **setup prompt** (S2 to S6) into Claude Code and approve the files it shows you (about 30 minutes).
2. **Then one command** in Terminal, from the project folder:
   ```sh
   caffeinate -i ./queue/run_queue.sh
   ```
   It works through `queue/queue.json` round after round: up to 3 agents at a time, the validator after each round, a git commit after each round. If it hits the usage limit, it sleeps 30 minutes and picks up where it left off. It stops when only your steps or future dates remain, and tells you why in `queue/NEEDS-YOU.md`.
3. **While it runs:** read `queue/STATUS.md` and `queue/NEEDS-YOU.md` whenever you like. To tell it anything (a Ramondo reply, group replies, your gate notes, "sent Packet 2"), drop a `.md` file in `inbox/`. It's applied on the next round.
4. **When it stops with WAITING:** do what `NEEDS-YOU.md` says, then run the same command again. The queue has date-gated steps (class-links refresh Nov 24, recheck Nov 30, Packet 3 Dec 4, freeze Dec 7), so expect to restart it a few times.

`caffeinate -i` keeps the Mac awake while the queue runs. Leave the lid open and the charger plugged in. If the Mac sleeps anyway, just run the command again and it resumes.

The per-wave prompts further down are the manual fallback, if you'd rather run a step by hand.

---

Two prompts you'll reuse anytime (inside Claude Code):
- **Hit the usage limit?** After it resets: `Continue <task id> from its progress file in reviews/ and the files it already wrote. Don't start over.`
- **An answer came in?** `Ramondo replied: <paste>.` or `Group replies: <paste>.` then `Update DECISIONS.md, SOURCES.md, TEAM.md and CONTRIBUTIONS.md as needed, and tell me which tasks need re-running.`

---

## S1. Move the folder (Terminal, once)

```sh
mkdir -p ~/Projects
mv ~/Desktop/ec391-senegal-app ~/Projects/
cd ~/Projects/ec391-senegal-app
claude
```
Say yes to trusting the folder. Run `/model` and check that Fable 5.1 and Opus 5.5 are both available.

---

## S2 to S6. Setup (Sun Nov 8)

```
Read CLAUDE.md, DECISIONS.md, WORKFLOW.md (sections 0, 1 and the Setup tasks), queue/ORCHESTRATOR.md and reviews/wave1-report.md. We're doing setup tasks S2 to S6. Wave 1 already ran in a cloud session, so the data is here. Don't re-download anything.

S2: git init and make the first commit (respect .gitignore). Check whether gh is installed and logged in. If yes, create a PRIVATE repo named ec391-senegal-app and push. If not, give me the exact commands and wait.

S3: create .venv and pip install -r requirements.txt. Then cd app && npm install && npm run build. Run python3 scripts/validate_charts.py. Report anything that fails.

S4: create the agents in .claude/agents/ from the roster in WORKFLOW.md section 1. Each one gets a name, a description saying when to use it, its model and max effort, the tools it needs, and instructions drawn from CLAUDE.md, DECISIONS.md and its tasks in WORKFLOW.md section 3. Check the current Claude Code docs for the correct frontmatter keys. number-verifier, claim-checker and ramondo-grader may only write to reviews/ and reviews/ai-checks/. Every agent keeps a progress file in reviews/<wave>/<task>.md so it can resume after a usage limit.

Then create the prompt-log hook: .claude/hooks/log_prompt.py plus .claude/settings.json. It appends to prompt-log/PROMPTS.md for (1) UserPromptSubmit, the prompt I typed, and (2) PreToolUse matching Task|Agent, the prompt sent to a subagent with its type and description. Each entry gets the time, author (git user.name, or $EC391_AUTHOR), session id, and the prompt in a code fence longer than any backticks inside it. Use a file lock. It must never block a session: catch every error, log it to prompt-log/hook-errors.log, always exit 0, print nothing.

Show me each .claude file before writing it.

S5: open every data/clean file named in WORKFLOW.md section 3 and confirm it loads. Write reviews/setup-check.md with the results. Add a line to CONTRIBUTIONS.md and commit.

S6: prepare the unattended run.
- Run claude --help and check that the flags in queue/run_queue.sh (-p, --model, --permission-mode, --allowedTools) and the model id claude-opus-5-5 are correct for this version. Fix the script if not, and tell me what you changed.
- Make sure the tool names in its TOOLS list match what this version calls them (for example the subagent tool), so headless rounds never stall on a permission prompt.
- chmod +x queue/run_queue.sh.
- Check gh auth status and the Vercel CLI (npm i -g vercel if it's missing, then vercel whoami). If either needs a login, give me the exact command and wait while I do it.
- Run python3 queue/queue_status.py. It should print READY.
- Do NOT start the queue.

When done, tell me to type a test prompt so we can confirm the hook logged it.
```

After the test prompt: `Show me the last entry in prompt-log/PROMPTS.md and confirm the hook logged my test prompt.`

Then quit Claude Code and start the queue from Terminal:
```sh
caffeinate -i ./queue/run_queue.sh
```

---

# Manual fallback: one prompt per step

Use these only if you'd rather run a step by hand instead of the queue. If you do, mark the task `done` in `queue/queue.json` afterward so the queue doesn't repeat it.

---

## Wave 2, batch A (Sun Nov 8)

```
Run Wave 2 batch A from WORKFLOW.md: T2.5 (comparative advantage and H-O), T2.4 (gravity) and T2.3 (openness and trade patterns). Launch the three section-analyst agents in parallel in one message, all on Fable 5.1 at max effort. Give each its full task text from WORKFLOW.md section 3, the "Rules for every analyst", its rows of RUBRIC-CHECKLIST.md, the decisions in DECISIONS.md that apply, and its Wave 1 source reports in reviews/wave1/. When they finish, run the validator, list each agent's charts and takeaways, and commit.
```

## Wave 2, batch B (when A is done)

```
Run Wave 2 batch B from WORKFLOW.md: T2.6 (value chains, Fable 5.1), T2.2 (macro and governance, Opus 5.5) and T2.1 (country profile, Opus 5.5), in parallel, max effort. Same briefing as batch A. When they finish, run the validator and commit.
```

## Wave 2, batch C (when B is done)

The investment treaties are already saved (`data/clean/policy_bits.csv`).
```
Run Wave 2 batch C from WORKFLOW.md: T2.7 (FDI, Opus 5.5), T2.8 (trade policy, Opus 5.5) and T2.9 (case study, case-study-lead on Fable 5.1), in parallel, max effort. T2.9 builds Option A unless reviews/group-feedback-1.md shows an objection. Same briefing as batch A. Then run T2.10: validator passes, update RUBRIC-CHECKLIST.md statuses, and write reviews/wave2-report.md with every takeaway grouped by section, every open issue and all candidate AI-CHECKS. Commit.
```

---

## GATE 2 (Fri Nov 13, about 1 hour)

Read `reviews/wave2-report.md`, then:
```
GATE 2 review. My notes: <notes>. My "Our take" on the AI-CHECKS candidates: <notes, or "write a draft for me to edit">. For each thing I flagged as wrong, add an AI-CHECKS.md entry with my words as "Our take", route the fix to the right agent, and re-run the validator. Then apply any Ramondo answers from DECISIONS.md.
```

---

## Waves 3 and 4: writing and the site (Sat Nov 14)

```
Run Wave 3 from WORKFLOW.md: T3.1, T3.2 and T3.3 in parallel (max 3 at once), then T3.4, then T3.5. Then run Wave 4: T4.1 to T4.3 with app-builder, then T4.4. For the deploy, if the Vercel CLI needs a login, give me the exact steps and wait. Use the free Hobby plan with Root Directory set to app. Put the live URL at the top of README.md and commit.
```

## Wave 5: independent checks (Mon Nov 16, runs while you're in exams)

Type `/clear` first so the checkers start fresh.
```
Run Wave 5 from WORKFLOW.md: number-verifier, claim-checker and ramondo-grader in parallel on the live site at <URL>. Don't fix anything until all three finish. Then run T5.4: one fix list ordered by points gained. Fix everything that doesn't need my judgment, re-run the three checkers, and repeat until zero number mismatches, zero failed claims, and the grader at 90+. Put anything that needs my judgment in reviews/gate3-questions.md.
```

## GATE 3 (Wed Nov 18)

Click every page on your laptop and phone, read `reviews/gate3-questions.md`, then: `GATE 3: <approvals and notes>. Apply them and re-run the checkers.`

---

## Phase 6

Packet 2 (Fri Nov 20):
```
Have packet-builder make Packet 2 per WORKFLOW.md: the live link, each reviewer's pages from TEAM.md, 3 to 5 specific questions per page, reply by Tue Nov 24. A short group-chat message plus a one-page PDF in approvals/.
```
Office hours prep:
```
Run T6.1: write reviews/office-hours.md, a one-page summary of the site plus our 3 most important open questions for Ramondo.
```
Class links refresh (late Nov, after the institutions and trade policy lectures):
```
Run T6.0: class-linker refreshes config/class_links.json from my newest EC391 notes, read-only, and adds links for the CFA peg, real exchange rate, institutions and trade policy if they now appear.
```
After office hours and the Packet 2 replies:
```
Ramondo said: <notes>. Group replies: <paste>. Save them to reviews/ramondo-feedback.md and reviews/group-feedback-2.md, log contributions, then run T6.2 and T6.3. If she confirmed presentations, run T6.4 too.
```
Packet 3 (Fri Dec 4):
```
Have packet-builder make Packet 3: the final link, a summary of what changed since Packet 2, approve or flag by Mon Dec 7.
```
Freeze (Mon Dec 7): `Run T6.5: log the Packet 3 replies, run all three checkers one last time, tag v1.0, save the final reports.`

---

## T7. Submit (Sat Dec 5, fallback Tue Dec 8)

```
Run T7: build submission/ with a README holding the live link, plus prompt-log/PROMPTS.md, prompt-log/OTHER-TOOLS.md and AI-CHECKS.md. Confirm every RUBRIC-CHECKLIST.md row is verified. Tell me exactly what to upload to Blackboard.
```
