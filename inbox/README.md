# Inbox

Drop a note here and the queue picks it up on its next round. You don't need to open Claude Code.

One file per note, any name ending in `.md`, for example:
- `ramondo-reply.md`: paste her email
- `group-packet1.md`: paste the group chat replies
- `gate2-notes.md`: your notes after reading `reviews/gate2-review.md`, including your "Our take" on the AI checks
- `done.md`: tell it you finished a step ("sent Packet 2", "uploaded the submission")
- `change.md`: any instruction ("make the case study shorter", "drop chart s3-hhi")

The orchestrator applies each note (updating `DECISIONS.md`, `AI-CHECKS.md`, `TEAM.md` and `CONTRIBUTIONS.md`, and adding fix tasks), then moves it to `inbox/processed/`.

If the loop has stopped (it says WAITING), start it again after dropping a note:
```sh
caffeinate -i ./queue/run_queue.sh
```
