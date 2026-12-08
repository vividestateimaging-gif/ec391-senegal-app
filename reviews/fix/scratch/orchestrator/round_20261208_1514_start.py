"""Orchestrator round Dec 8 15:14: inbox empty, nothing running. Ready agent task: F-20261129-13 (app-builder opus).
DEPLOY-1207 (main) is ready too and runs after F-20261129-13 passes, so the live site loses the pending banner."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}
assert not [t["id"] for t in q["tasks"] if t["status"] == "running"]
t = by_id["F-20261129-13"]
assert t["status"] == "todo"
t["status"] = "running"
t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["status"] == "running"])
