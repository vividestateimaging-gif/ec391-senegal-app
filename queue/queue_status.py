#!/usr/bin/env python3
"""Read queue/queue.json and say what the loop should do next.

Usage:
  python3 queue/queue_status.py            # one word: SETUP_NEEDED, READY, WAITING or DONE
  python3 queue/queue_status.py --summary  # human-readable summary (also written to queue/STATUS.md)

READY        there is an automatable task to run, or an unprocessed note in inbox/
WAITING      nothing automatable is left right now (only human steps or future dates)
DONE         every task is done or skipped
SETUP_NEEDED the one-time setup (agents, prompt-log hook) hasn't been done yet
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
Q = ROOT / "queue" / "queue.json"
FINISHED = {"done", "skipped"}


def load():
    return json.loads(Q.read_text(encoding="utf-8"))


def inbox_items():
    box = ROOT / "inbox"
    if not box.exists():
        return []
    return sorted(p for p in box.iterdir()
                  if p.is_file() and p.name != "README.md" and not p.name.startswith("."))


def setup_done():
    agents = ROOT / ".claude" / "agents"
    hook = ROOT / ".claude" / "settings.json"
    return agents.is_dir() and any(agents.glob("*.md")) and hook.exists()


def classify(data):
    today = datetime.date.today().isoformat()
    by_id = {t["id"]: t for t in data["tasks"]}
    ready, human, dated, blocked = [], [], [], []
    for t in data["tasks"]:
        if t["status"] in FINISHED:
            continue
        deps_ok = all(by_id.get(d, {}).get("status") in FINISHED for d in t["depends_on"])
        if t["status"] == "needs_human" or (t["kind"] == "human" and deps_ok):
            human.append(t)
        elif t["status"] in ("todo", "running") and deps_ok:
            if t.get("not_before") and t["not_before"] > today:
                dated.append(t)
            else:
                ready.append(t)
        else:
            blocked.append(t)
    return ready, human, dated, blocked


def summary(data):
    ready, human, dated, blocked = classify(data)
    done = [t for t in data["tasks"] if t["status"] in FINISHED]
    lines = [f"# Queue status ({datetime.datetime.now():%Y-%m-%d %H:%M})", "",
             f"Done: {len(done)} of {len(data['tasks'])}", ""]
    def block(title, items, extra=lambda t: ""):
        if items:
            lines.append(f"## {title}")
            lines.extend(f"- {t['id']}: {t['title']}{extra(t)}" for t in items)
            lines.append("")
    block("Ready to run", ready)
    block("Waiting on Cayden", human, lambda t: f" ({t.get('notes') or t['done_when']})")
    block("Waiting for a date", dated, lambda t: f" (not before {t['not_before']})")
    block("Waiting on other tasks", blocked, lambda t: f" (needs {', '.join(t['depends_on'])})")
    items = inbox_items()
    if items:
        block("Unprocessed inbox notes", [{"id": p.name, "title": "will be processed next round"} for p in items])
    text = "\n".join(lines)
    (ROOT / "queue" / "STATUS.md").write_text(text + "\n", encoding="utf-8")
    return text


def main():
    data = load()
    if "--summary" in sys.argv:
        print(summary(data))
        return
    if not setup_done():
        print("SETUP_NEEDED")
        return
    ready, human, dated, blocked = classify(data)
    if ready or inbox_items():
        print("READY")
    elif all(t["status"] in FINISHED for t in data["tasks"]):
        print("DONE")
    else:
        print("WAITING")


if __name__ == "__main__":
    main()
