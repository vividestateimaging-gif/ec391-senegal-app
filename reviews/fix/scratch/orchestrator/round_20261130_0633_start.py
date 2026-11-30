"""Orchestrator round Nov 30 06:33: recover F-20261129-8 and -9 (cut off at 02:42) and relaunch them."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
IDS = {"F-20261129-8", "F-20261129-9"}
for t in q["tasks"]:
    if t["id"] in IDS and t["status"] == "running":
        # Step 2: recover interrupted work
        t["status"] = "todo"
        t["notes"] = "Nov 30 06:33: resume from progress file (cut off by the usage limit at 02:42 after reading and baseline only, no repo files changed). " + t["notes"]
for t in q["tasks"]:
    if t["id"] in IDS and t["status"] == "todo":
        # Step 4: launch
        t["status"] = "running"
        t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"] in IDS])
