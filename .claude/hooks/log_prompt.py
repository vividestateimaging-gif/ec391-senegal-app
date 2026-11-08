#!/usr/bin/env python3
"""Prompt-log hook for the EC391 Senegal app (set up in .claude/settings.json).

Appends one entry to prompt-log/PROMPTS.md for:
  UserPromptSubmit         the prompt a person typed into Claude Code
  PreToolUse (Task|Agent)  the prompt Claude sent to a subagent, with its type and description

Each entry has the time, the author ($EC391_AUTHOR if set, else git user.name), the
session id, and the prompt in a code fence longer than any run of backticks inside it.
Writes take an exclusive file lock so parallel agents never interleave.

It must never block a session: every error goes to prompt-log/hook-errors.log,
it prints nothing, and it always exits 0.
"""
import datetime
import fcntl
import json
import os
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "prompt-log" / "PROMPTS.md"
ERRORS = ROOT / "prompt-log" / "hook-errors.log"
LOCK_WAIT = 5  # seconds to wait for the lock before writing anyway


def log_error(message):
    try:
        with open(ERRORS, "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} log_prompt.py: {message}\n")
    except Exception:
        pass


def author():
    name = os.environ.get("EC391_AUTHOR", "").strip()
    if name:
        return name
    try:
        out = subprocess.run(["git", "config", "user.name"], cwd=ROOT,
                             capture_output=True, text=True, timeout=3)
        name = out.stdout.strip()
    except Exception as e:
        log_error(f"git config user.name failed: {e!r}")
    return name or "unknown"


def fenced(text):
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}text\n{text.rstrip()}\n{fence}"


def entry(event):
    now = f"{datetime.datetime.now():%Y-%m-%d %H:%M}"
    who = author()
    session = event.get("session_id") or "unknown"
    kind = event.get("hook_event_name")
    if kind == "UserPromptSubmit":
        head = f"### {now} | {who} | human prompt | session {session}"
        text = event.get("prompt") or ""
        if text.lstrip().startswith("<task-notification>"):
            return None  # a finished subagent's result handed back to Claude, not a prompt
    elif kind == "PreToolUse":
        tool = event.get("tool_input") or {}
        agent = tool.get("subagent_type") or "general-purpose"
        model = tool.get("model") or "default model"
        caller = event.get("agent_type")
        sender = f"subagent `{caller}`" if caller else "Claude"
        what = " ".join((tool.get("description") or "").split())
        head = (f"### {now} | {sender} (directed by {who}) -> subagent `{agent}` ({model})"
                f" | {what} | session {session}")
        text = tool.get("prompt") or ""
    else:
        return None
    return f"\n{head}\n\n{fenced(text)}\n"


def append(text):
    with open(LOG, "a", encoding="utf-8") as f:
        locked = False
        deadline = time.monotonic() + LOCK_WAIT
        while not locked:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                locked = True
            except BlockingIOError:
                if time.monotonic() > deadline:
                    log_error("lock wait timed out, wrote the entry without the lock")
                    break
                time.sleep(0.05)
        f.write(text)
        f.flush()
        if locked:
            fcntl.flock(f, fcntl.LOCK_UN)


def main():
    try:
        sys.stdout = sys.stderr = open(os.devnull, "w")  # print nothing, ever
        text = entry(json.loads(sys.stdin.read()))
        if text:
            append(text)
    except Exception:
        log_error(traceback.format_exc().rstrip())
    os._exit(0)


if __name__ == "__main__":
    main()
