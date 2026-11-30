"""Orchestrator round Nov 29 20:32: recover the 15:26 round's checkers, launch T5.1 attempt 3."""
import json

PATH = "queue/queue.json"
q = json.load(open(PATH))
t = {x["id"]: x for x in q["tasks"]}

t["T5.1"]["status"] = "running"
t["T5.1"]["attempts"] += 1
t["T5.1"]["notes"] = (
    "Nov 29 20:32 round: attempt 2 (15:26) was cut off by the usage limit at 16:06. Reset to todo, "
    "resume from progress file, relaunched as attempt 3. State at cut-off: reviews/wave5/T5.1-r4.md has "
    "setup, citations (621 of 621), s1 to s5 done, all match. Home, s6, s7, gravity, s9, headline web "
    "checks and the report still to do. reviews/verify-report.md is still a stub. "
) + t["T5.1"]["notes"]

for tid, report in (("T5.2", "claims-report.md"), ("T5.3", "grade-report.md")):
    t[tid]["status"] = "done"
    t[tid]["notes"] = (
        f"Nov 29 20:32 round: done. Attempt 2 (15:26) finished before the 16:06 usage limit: "
        f"reviews/{report} rewritten and reviews/wave5/{tid}-r4.md says Status: done, so not relaunched. "
    ) + t[tid]["notes"]

json.dump(q, open(PATH, "w"), indent=1, ensure_ascii=False)
open(PATH, "a").write("\n")
print("saved")
