"""Orchestrator: Nov 25 22:02 round. Recover F-20261125-16 and -17 (cut off by the
usage limit at 19:31), then mark them running again for attempt 2."""
import json

P = "queue/queue.json"
q = json.load(open(P))
for t in q["tasks"]:
    if t["id"] in ("F-20261125-16", "F-20261125-17"):
        # Step 2: interrupted work goes back to todo with the resume note.
        t["status"] = "todo"
        t["notes"] = t["notes"] + " Nov 25 19:31 round cut off by the usage limit: resume from progress file."
        # Step 4: relaunch this round.
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
