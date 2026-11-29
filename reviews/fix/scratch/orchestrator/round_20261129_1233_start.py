"""Orchestrator round Nov 29 12:33: recover D-AUDIT, F-20261129-1, F-20261129-2 (cut off by the usage limit at 09:23) and relaunch them as attempt 2."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

state = {
    "D-AUDIT": "progress file reviews/design/D-AUDIT.md: steps 1 and 2 done (routes and serving plan), some shots in reviews/design/shots/. Screenshot script, review, ideas check and audit.md still to do.",
    "F-20261129-1": "progress file reviews/fix/F-20261129-1.md: chart hashes saved, BCEAO chronology dates the ECOWAS exit (PDF p.125) and the WAEMU treaty entry into force (PDF p.77). FAOLEX search and all edits still to do.",
    "F-20261129-2": "progress file reviews/fix/F-20261129-2.md: chart hashes saved, PDF search for the 10% done (results in scratch), first edits to analysis/s9 and content/s9.md made but not yet checked.",
}

for tid, s in state.items():
    t = by_id[tid]
    assert t["status"] == "running", (tid, t["status"])
    t["notes"] = (
        f"Nov 29 12:33 round: the 09:12 run (attempt {t['attempts']}) was cut off by the usage limit at 09:23. "
        f"Reset to todo, resume from progress file, relaunched as attempt {t['attempts'] + 1}. State at cut-off: {s} "
        + t["notes"]
    )
    t["status"] = "running"
    t["attempts"] += 1

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
for tid in ("D-AUDIT", "F-20261129-1", "F-20261129-2", "F-20261129-3"):
    print(tid, by_id[tid]["status"], by_id[tid]["attempts"])
