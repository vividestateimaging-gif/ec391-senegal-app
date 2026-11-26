"""Orchestrator: mark F-20261125-16 and -17 running for the Nov 25 19:20 round."""
import json

P = "queue/queue.json"
q = json.load(open(P))
for t in q["tasks"]:
    if t["id"] in ("F-20261125-16", "F-20261125-17"):
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
