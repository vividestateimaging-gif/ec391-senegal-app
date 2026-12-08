"""Orchestrator round Dec 8 14:13: inbox has Cayden's deadline note (submit by Wed Dec 9, 3pm ET) and the
resume note. Nothing is marked running. F-20261207-1, -3 and -7 have finished work in the working tree, so the
orchestrator verifies them itself (Cayden's priority 1: verify, finish, commit). Agents this round:
F-20261207-2 (s7, interrupted mid-fix, resume), F-20261207-4 (s3) and F-20261207-5 (plain words, E12).
F-20261129-12 and -13 hold until 6pm ET today (or inbox/ramondo-reply.md)."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

assert not [t["id"] for t in q["tasks"] if t["status"] == "running"]

for tid in ["F-20261207-2", "F-20261207-4", "F-20261207-5", "F-20261207-1", "F-20261207-3", "F-20261207-7"]:
    t = by_id[tid]
    assert t["status"] == "todo", tid
    t["status"] = "running"
    t["attempts"] += 1

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"].startswith("F-20261207")])
