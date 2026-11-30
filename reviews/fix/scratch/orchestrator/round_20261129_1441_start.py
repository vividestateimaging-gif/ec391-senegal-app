"""Orchestrator round Nov 29 14:41: mark T5.1 to T5.3 running for the round 3 re-check."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(p.read_text())
for t in q["tasks"]:
    if t["id"] in ("T5.1", "T5.2", "T5.3"):
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
        t["notes"] = (
            "Nov 29 14:41 round: launched the round 3 re-check (attempt 1) against the local build "
            "app/dist, rebuilt this round (the live site is still the Nov 28 build). " + t["notes"]
        )
p.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print("marked running:", [t["id"] for t in q["tasks"] if t["status"] == "running"])
