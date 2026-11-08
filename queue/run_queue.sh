#!/bin/bash
# Runs the EC391 work queue round after round until nothing automatable is left.
#
# Start it from the project folder, keeping the Mac awake:
#   caffeinate -i ./queue/run_queue.sh
#
# It stops by itself when:
#   DONE          every task is done
#   WAITING       only your steps or future-dated tasks remain (see queue/NEEDS-YOU.md)
#   SETUP_NEEDED  the one-time setup hasn't been done
# Run it again any time you drop a note in inbox/ or a waiting date arrives.
#
# Settings (environment variables, all optional):
#   MAX_ROUNDS            safety cap on rounds (default 80)
#   LIMIT_SLEEP           seconds to wait after a usage-limit hit (default 1800)
#   EC391_PERMISSION_MODE permission mode passed to claude (default acceptEdits)
#   EC391_MODEL           orchestrator model (default claude-opus-5-5)

set -u
cd "$(dirname "$0")/.." || exit 1

MAX_ROUNDS=${MAX_ROUNDS:-80}
LIMIT_SLEEP=${LIMIT_SLEEP:-1800}
MODE=${EC391_PERMISSION_MODE:-acceptEdits}
MODEL=${EC391_MODEL:-claude-opus-5-5}
LOG=queue/run-log.md

# Tools the orchestrator and its agents may use without asking.
# Setup task S6 checks these names against `claude --help` and the current docs.
TOOLS="Read Write Edit Glob Grep WebFetch WebSearch Task Agent TodoWrite \
Bash(python3:*) Bash(.venv/bin/python:*) Bash(.venv/bin/pip:*) Bash(pip:*) \
Bash(npm:*) Bash(npx:*) Bash(node:*) Bash(git:*) Bash(gh:*) Bash(curl:*) \
Bash(ls:*) Bash(cat:*) Bash(head:*) Bash(tail:*) Bash(wc:*) Bash(grep:*) \
Bash(find:*) Bash(mkdir:*) Bash(cp:*) Bash(mv:*) Bash(unzip:*) Bash(pdftotext:*) \
Bash(pdftoppm:*) Bash(sort:*) Bash(uniq:*) Bash(cut:*) Bash(sed:*) Bash(awk:*) Bash(date:*)"

PY=python3
[ -x .venv/bin/python ] && PY=.venv/bin/python

echo "" >> "$LOG"
echo "## Run started $(date '+%Y-%m-%d %H:%M')" >> "$LOG"

round=0
while [ "$round" -lt "$MAX_ROUNDS" ]; do
  state=$($PY queue/queue_status.py)
  case "$state" in
    SETUP_NEEDED)
      echo "Setup isn't done yet. Run the setup prompt in KICKOFF-PROMPTS.md first."
      exit 2 ;;
    DONE|WAITING)
      $PY queue/queue_status.py --summary
      echo ""
      echo "Stopped: $state. See queue/NEEDS-YOU.md for what needs you."
      echo "- $(date '+%H:%M') stopped: $state" >> "$LOG"
      exit 0 ;;
  esac

  round=$((round + 1))
  echo "=== Round $round ($(date '+%a %H:%M')) ==="
  echo "- $(date '+%H:%M') round $round started" >> "$LOG"

  out=$(claude -p "Run one round of the EC391 work queue exactly as queue/ORCHESTRATOR.md says, then stop." \
        --model "$MODEL" \
        --permission-mode "$MODE" \
        --allowedTools $TOOLS 2>&1)
  code=$?
  echo "$out" | tail -25
  echo "$out" | tail -15 | sed 's/^/    /' >> "$LOG"

  if echo "$out" | grep -qiE "usage limit|rate limit|limit reached|resets at|429"; then
    echo "Usage limit hit. Sleeping $((LIMIT_SLEEP / 60)) minutes, then resuming."
    echo "- $(date '+%H:%M') usage limit, sleeping" >> "$LOG"
    sleep "$LIMIT_SLEEP"
    continue
  fi
  if [ "$code" -ne 0 ]; then
    echo "Round exited with code $code. Waiting 2 minutes before the next round."
    sleep 120
  fi
done

echo "Hit MAX_ROUNDS ($MAX_ROUNDS). Check queue/STATUS.md and run again if needed."
