"""Orchestrator round Nov 29 20:32: record T5.1 result and close the T5.4 fix loop (round 3 of 3)."""
import json

PATH = "queue/queue.json"
q = json.load(open(PATH))
t = {x["id"]: x for x in q["tasks"]}

t["T5.1"]["status"] = "done"
t["T5.1"]["notes"] = (
    "Nov 29 20:32 round: attempt 3 finished, reviews/verify-report.md rewritten: 3,591 numbers, 3,591 match, "
    "0 mismatch, 0 untraceable. 621 of 621 citations match the manifest. 15 of 15 headline numbers match the "
    "live sites (ANSD, UNCTADstat, UNDP could not be opened). Findings F1 to F8 are wording, citation and rule "
    "items around correct numbers (F1 is the D2 reach question). 7 AI-check candidates. No changes outside "
    "reviews/. done_when met. "
) + t["T5.1"]["notes"]

t["T5.4"]["status"] = "done"
t["T5.4"]["notes"] = (
    "Nov 29 20:32 round: done after fix round 3 of 3. Round 4 re-check: T5.1 0 mismatches (met), T5.2 2 wrong "
    "and 1 unsupported (not met, all citation wording on the LNG start and Mauritania's ECOWAS withdrawal), "
    "T5.3 90.0 of 100 (met). Per ORCHESTRATOR the loop stops after 3 rounds: reviews/gate3-questions.md "
    "written (18 items: 3 failed claims, the D2 question, 8 wording fixes, 6 grader fixes) and leftovers listed "
    "in queue/NEEDS-YOU.md. No fix tasks added until Cayden answers Gate 3. "
) + t["T5.4"]["notes"]

json.dump(q, open(PATH, "w"), indent=1, ensure_ascii=False)
open(PATH, "a").write("\n")
print("saved")
