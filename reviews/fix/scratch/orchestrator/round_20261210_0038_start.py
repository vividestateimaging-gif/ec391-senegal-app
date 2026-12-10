"""Orchestrator round Dec 10 00:38: inbox empty, nothing left running.
Ready agent tasks: F-20261210-1 (section-analyst fable) and F-20261210-2 (case-study-lead fable).
DEPLOY-1210 (main) waits on both. Step 4.1: mark both running and add an attempt before launch."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}
assert not [t for t in q["tasks"] if t["status"] == "running"]
for tid in ("F-20261210-1", "F-20261210-2"):
    t = by_id[tid]
    assert t["status"] == "todo" and t["attempts"] < q["max_attempts"]
    t["status"] = "running"
    t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"], x["attempts"]) for x in q["tasks"] if x["status"] == "running"])
