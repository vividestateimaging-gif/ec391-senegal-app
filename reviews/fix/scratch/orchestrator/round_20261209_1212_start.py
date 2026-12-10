"""Orchestrator round Dec 9 12:12: launch T6.3 (full recheck, T5.1 to T5.3 again,
checkers only). Step 4.1: mark running, attempts + 1, save before launching.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))

for t in q["tasks"]:
    if t["id"] == "T6.3" and t["status"] == "todo":
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
        t["notes"] = ("Dec 9 12:12 round: launched number-verifier (opus), claim-checker (fable) and "
                      "ramondo-grader (fable) in parallel, against app/dist (= live bundle index-BrkG8s56.js). "
                      "Progress files reviews/wave6/T6.3-T5.1.md, -T5.2.md, -T5.3.md. " + t["notes"])

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("ok")
