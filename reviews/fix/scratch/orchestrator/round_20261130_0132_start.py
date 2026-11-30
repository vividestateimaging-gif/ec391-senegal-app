"""Orchestrator round Nov 30 01:32: recover the three cut-off fix tasks and relaunch them."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
IDS = {"F-20261129-5", "F-20261129-6", "F-20261129-7"}
for t in q["tasks"]:
    if t["id"] in IDS and t["status"] == "running":
        # Step 2: cut off by the usage limit at 00:08
        t["status"] = "todo"
        t["notes"] += " Nov 30 01:32: resume from progress file (round of Nov 29 23:29 was cut off by the usage limit at 00:08)."
for t in q["tasks"]:
    if t["id"] in IDS and t["status"] == "todo":
        # Step 4: launch
        t["status"] = "running"
        t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"] in IDS])
