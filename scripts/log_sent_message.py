"""Append prompts sent to a running subagent with SendMessage to prompt-log/PROMPTS.md.

Usage: python3 scripts/log_sent_message.py <payload.txt>

The prompt-log hook (.claude/hooks/log_prompt.py) fires on the Task and Agent tools only, so a
message sent to a running subagent with SendMessage is not logged. This appends each message in
the hook's own format, with the hook's file lock, and marks the entry as added by hand.

payload.txt holds one or more messages, each starting with a header line:
=== YYYY-MM-DD HH:MM | agent type | model | session id | short label
followed by the message text exactly as sent.
"""

import datetime
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("log_prompt", ROOT / ".claude" / "hooks" / "log_prompt.py")
hook = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hook)


def parse(text):
    items, cur = [], None
    for line in text.splitlines():
        if line.startswith("=== "):
            parts = [p.strip() for p in line[4:].split("|")]
            if len(parts) != 5:
                raise SystemExit("bad header line: %s" % line)
            cur = {"time": parts[0], "agent": parts[1], "model": parts[2], "session": parts[3],
                   "what": parts[4], "lines": []}
            items.append(cur)
        elif cur is not None:
            cur["lines"].append(line)
    return items


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    items = parse(Path(argv[0]).read_text(encoding="utf-8"))
    who = hook.author()
    added = f"{datetime.datetime.now():%Y-%m-%d %H:%M}"
    for it in items:
        message = "\n".join(it["lines"]).strip()
        head = (f"### {it['time']} | Claude (directed by {who}) -> subagent `{it['agent']}` ({it['model']})"
                f" | {it['what']} | session {it['session']}"
                f" | sent with SendMessage, added by hand at {added} because the hook does not fire on SendMessage")
        hook.append(f"\n{head}\n\n{hook.fenced(message)}\n")
    print("appended %d entries to %s" % (len(items), hook.LOG.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
