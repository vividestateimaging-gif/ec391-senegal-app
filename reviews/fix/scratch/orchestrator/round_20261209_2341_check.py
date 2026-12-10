"""Orchestrator round Dec 9 23:41, checker guard + task info.
Compares git status --porcelain now with the snapshot saved before launch and lists any
new or changed path outside reviews/ and the expected orchestrator files.
Prints T6.3 done_when and the related tasks.
"""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[4]
before = set((ROOT / "reviews/fix/scratch/orchestrator/status_before_2341.txt").read_text(encoding="utf-8").splitlines())
now = set(subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines())
expected = ("reviews/", "queue/queue.json", "prompt-log/PROMPTS.md", "queue/run-log.md", "queue/STATUS.md")
new = sorted(now - before)
outside = [l for l in new if not l[3:].startswith(expected)]
print("new status lines:", len(new))
print("outside reviews/:", outside or "none")

q = json.loads((ROOT / "queue/queue.json").read_text(encoding="utf-8"))
for t in q["tasks"]:
    if t["id"] in ("T6.3", "T5.4", "P3-BUILD"):
        print("\n==", t["id"], t["status"], "| done_when:", t.get("done_when"))
        print("notes:", t.get("notes", "")[:1500])
