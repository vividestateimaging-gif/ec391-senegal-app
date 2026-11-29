"""Orchestrator round Nov 29 09:12: launch D-AUDIT, F-20261129-1, F-20261129-2 (F-20261129-3 waits a round, it shares s3 files with -1)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

for tid in ("D-AUDIT", "F-20261129-1", "F-20261129-2"):
    t = by_id[tid]
    assert t["status"] == "todo", (tid, t["status"])
    t["status"] = "running"
    t["attempts"] += 1

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
for tid in ("D-AUDIT", "F-20261129-1", "F-20261129-2", "F-20261129-3"):
    print(tid, by_id[tid]["status"], by_id[tid]["attempts"])
