"""Orchestrator round Dec 8 17:08: inbox empty. F-20261129-13 was left 'running' by the 15:14 round
(usage limit hit at 15:34 before the agent changed any app file). Step 2 sets it back to todo with
'resume from progress file', then Step 4 relaunches it (app-builder opus).
DEPLOY-1207 (main) runs after F-20261129-13 passes."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}
t = by_id["F-20261129-13"]

# Step 2: recover interrupted work
assert t["status"] == "running"
t["status"] = "todo"
note = "Resume from progress file (Dec 8 17:08: the 15:14 run was cut off by the usage limit with only a plan written)."
if not t["notes"].startswith(note):
    t["notes"] = note + " " + t["notes"]

# Step 4: launch
assert t["attempts"] < q["max_attempts"]
t["status"] = "running"
t["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"], x["attempts"]) for x in q["tasks"] if x["status"] == "running"])
