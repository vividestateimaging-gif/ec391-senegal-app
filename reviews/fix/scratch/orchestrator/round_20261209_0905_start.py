"""Orchestrator round Dec 9 09:05: recover F-20261208-1 (cut off by the usage limit
in the Dec 8 17:48 round) and relaunch it as attempt 2.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))

for t in q["tasks"]:
    if t["id"] == "F-20261208-1" and t["status"] == "running":
        # Step 2: recover
        t["status"] = "todo"
        if not t["notes"].startswith("resume from progress file"):
            t["notes"] = ("resume from progress file (Dec 9 09:05: the Dec 8 17:48 round hit the usage limit "
                          "with steps 1 to 6 of 10 done). " + t["notes"])
        # Step 4: launch
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("ok")
