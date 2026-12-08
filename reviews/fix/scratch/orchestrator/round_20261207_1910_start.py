"""Orchestrator round Dec 7 19:10: inbox empty. Recover the four tasks cut off by the usage limit at 15:11
(F-20261207-1, -2, -3, -7) and relaunch them: -1, -2, -3 as agents (resume from progress files), -7 by me."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

# Step 2: recover interrupted work
for t in q["tasks"]:
    if t["status"] == "running":
        t["status"] = "todo"
        t["notes"] = "Dec 7 19:10: resume from progress file (cut off by the usage limit at 15:11). " + t["notes"]

# Step 4: launch this round
for tid in ["F-20261207-1", "F-20261207-2", "F-20261207-3", "F-20261207-7"]:
    t = by_id[tid]
    assert t["status"] == "todo", tid
    t["status"] = "running"
    t["attempts"] += 1

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"].startswith("F-20261207")])
