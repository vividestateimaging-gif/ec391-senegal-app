"""Orchestrator: mark F-20261125-14 and -15 running for the Nov 25 18:59 round."""
import json

P = "queue/queue.json"
q = json.load(open(P))
for t in q["tasks"]:
    if t["id"] in ("F-20261125-14", "F-20261125-15"):
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
