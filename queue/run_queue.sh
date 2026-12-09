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
#   EC391_EFFORT          orchestrator effort level (default max, per WORKFLOW.md section 1)

set -u
cd "$(dirname "$0")/.." || exit 1

MAX_ROUNDS=${MAX_ROUNDS:-80}
LIMIT_SLEEP=${LIMIT_SLEEP:-1800}
MODE=${EC391_PERMISSION_MODE:-acceptEdits}
MODEL=${EC391_MODEL:-claude-opus-5-5}
EFFORT=${EC391_EFFORT:-max}
LOG=queue/run-log.md

# Tools the orchestrator and its agents may use without asking (checked against
# Claude Code 2.1.303 in setup task S6). The subagent tool is Agent ("Task" is its
# old name). TodoWrite was replaced by TaskCreate/TaskUpdate/TaskList/TaskGet, which
# need no approval. Glob and Grep are off by default on macOS, where Claude
# searches with find and grep instead. An array keeps the * in each rule from
# being expanded by the shell.
TOOLS=(Read Write Edit Glob Grep WebFetch WebSearch Agent
  "Bash(python3:*)" "Bash(.venv/bin/python:*)" "Bash(.venv/bin/python3:*)" "Bash(.venv/bin/pip:*)" "Bash(pip:*)"
  "Bash(npm:*)" "Bash(npx:*)" "Bash(node:*)" "Bash(vercel:*)" "Bash(git:*)" "Bash(gh:*)" "Bash(curl:*)"
  "Bash(ls:*)" "Bash(cat:*)" "Bash(head:*)" "Bash(tail:*)" "Bash(wc:*)" "Bash(grep:*)"
  "Bash(find:*)" "Bash(mkdir:*)" "Bash(cp:*)" "Bash(mv:*)" "Bash(unzip:*)" "Bash(pdftotext:*)"
  "Bash(pdftoppm:*)" "Bash(sort:*)" "Bash(uniq:*)" "Bash(cut:*)" "Bash(sed:*)" "Bash(awk:*)" "Bash(date:*)"
  "Bash(shasum:*)")

# The venv's python3 has pandas. Putting it first means agents get it either way.
[ -d .venv/bin ] && export PATH="$PWD/.venv/bin:$PATH"

PY=python3
[ -x .venv/bin/python ] && PY=.venv/bin/python

echo "" >> "$LOG"
echo "## Run started $(date '+%Y-%m-%d %H:%M')" >> "$LOG"

round=0
while [ "$round" -lt "$MAX_ROUNDS" ]; do
  # Graceful pause: `touch queue/PAUSE` stops the loop before the next round starts.
  if [ -f queue/PAUSE ]; then
    echo "Paused (queue/PAUSE exists). Delete it and run this script again to resume."
    echo "- $(date '+%H:%M') paused by queue/PAUSE" >> "$LOG"
    exit 0
  fi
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
        --effort "$EFFORT" \
        --permission-mode "$MODE" \
        --permission-prompts none \
        --allowedTools "${TOOLS[@]}" 2>&1)
  code=$?
  echo "$out" | tail -25
  echo "$out" | tail -15 | sed 's/^/    /' >> "$LOG"

  # Any kind of usage cap ("session limit", "usage limit", "weekly limit", "rate limit").
  # A capped round doesn't count toward MAX_ROUNDS, and we wait until the reset
  # time Claude reports (plus 3 minutes), or LIMIT_SLEEP if no time is given.
  # Only look at the last 3 lines, where the CLI prints its own limit message.
  # The round's summary can mention "usage limit" in passing (Dec 8 false positive).
  if echo "$out" | tail -3 | grep -qiE "you've hit your|hit your .*limit|limit reached|resets [0-9]|resets at|rate_limit_error|API Error: 429"; then
    round=$((round - 1))
    wait_s=$($PY - "$out" "$LIMIT_SLEEP" <<'PYEOF'
import re, sys, datetime
text, default = sys.argv[1], int(sys.argv[2])
m = re.search(r"resets\s+(?:at\s+)?(\d{1,2})(?::(\d{2}))?\s*([ap]m)", text, re.I)
if not m:
    print(default); sys.exit()
h, mi, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3).lower()
h = h % 12 + (12 if ap == "pm" else 0)
now = datetime.datetime.now()
reset = now.replace(hour=h, minute=mi, second=0, microsecond=0)
if reset <= now:
    reset += datetime.timedelta(days=1)
print(int((reset - now).total_seconds()) + 180)
PYEOF
)
    echo "Usage limit hit. Sleeping $((wait_s / 60)) minutes (until it resets), then resuming."
    echo "- $(date '+%H:%M') usage limit, sleeping $((wait_s / 60)) min" >> "$LOG"
    sleep "$wait_s"
    continue
  fi
  if [ "$code" -ne 0 ]; then
    echo "Round exited with code $code. Waiting 2 minutes before the next round."
    sleep 120
  fi
done

echo "Hit MAX_ROUNDS ($MAX_ROUNDS). Check queue/STATUS.md and run again if needed."
