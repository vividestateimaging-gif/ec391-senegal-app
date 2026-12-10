"""Orchestrator round Dec 9 23:41.
Step 2: T6.3 was left running by the 12:38 round (cut off), so it goes back to todo
with "resume from progress file". Step 3/4.1: it is the only ready task, so mark it running,
attempts + 1, and save before launching. Part T5.3 (grader) already finished in the 12:38 run,
so only T5.1 and T5.2 are relaunched. Also save git status --porcelain for the checker guard.
"""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[4]
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))

for t in q["tasks"]:
    if t["status"] == "running":
        t["status"] = "todo"
        t["notes"] = "resume from progress file. " + t["notes"]
        print("reset", t["id"])

for t in q["tasks"]:
    if t["id"] == "T6.3" and t["status"] == "todo":
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
        t["notes"] = ("Dec 9 23:41 round: part T5.3 (grader) finished in the 12:38 run (92/100, reviews/grade-report.md). "
                      "Relaunched only number-verifier and claim-checker (attempt %d) to resume from "
                      "reviews/wave6/T6.3-T5.1.md and -T5.2.md. " % t["attempts"]) + t["notes"]
        print("running", t["id"], "attempts", t["attempts"])

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

out = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout
(ROOT / "reviews/fix/scratch/orchestrator/status_before_2341.txt").write_text(out, encoding="utf-8")
print("saved status,", len(out.splitlines()), "lines")
