"""Orchestrator round Nov 29 13:35: launch D-BUILD, F-20261129-3 and F-20261129-4 (inbox empty, nothing left running)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

assert not [t["id"] for t in q["tasks"] if t["status"] == "running"]

for tid in ("D-BUILD", "F-20261129-3", "F-20261129-4"):
    t = by_id[tid]
    assert t["status"] == "todo", (tid, t["status"])
    assert t["attempts"] < q["max_attempts"], tid
    t["status"] = "running"
    t["attempts"] += 1

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
for tid in ("D-BUILD", "F-20261129-3", "F-20261129-4"):
    print(tid, by_id[tid]["status"], by_id[tid]["attempts"])
