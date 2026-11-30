"""Orchestrator round Nov 30 07:29: launch F-20261129-10 (home) and F-20261129-11 (app)."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
IDS = {"F-20261129-10", "F-20261129-11"}
for t in q["tasks"]:
    if t["id"] in IDS and t["status"] == "todo":
        # Step 4: launch
        t["status"] = "running"
        t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"] in IDS])
