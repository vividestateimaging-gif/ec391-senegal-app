"""Orchestrator round Dec 10 00:38, Step 5: both fix tasks met done_when (validator 149/149,
check_content and check_cited_numbers clean for s4 and s9, s4 verify_outputs and s9 check_numbers pass
after the orchestrator restored CRLF on MANIFEST lines 672 to 675). Mark them done and start DEPLOY-1210."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

notes = {
    "F-20261210-1": "Done Dec 10 00:38 round (attempt 1): sentence now '10 rose by a quarter or more ... counting the 2 new advantages, and 16 fell by a fifth or more, counting the 3 lost advantages. The other 3 were stable', generated in analysis/s4/rca_hs4.py and checked in verify_outputs.py. run_all deterministic, validator 149/149, check_content and check_cited_numbers clean.",
    "F-20261210-2": "Done Dec 10 00:38 round (attempt 1): own-GDP footnote added to s9-what-to-watch from the shared GDP_BASIS constant in analysis/s9/watch.py, 'in 2025' added to the debt reading, limit 4 names all five footnoted charts. run_all byte-identical twice, validator 149/149, checks clean after the orchestrator restored CRLF on four MANIFEST lines (672 to 675, from the Dec 9 round).",
}
for tid, note in notes.items():
    t = by_id[tid]
    assert t["status"] == "running"
    t["status"] = "done"
    t["notes"] = note + " " + t["notes"]

d = by_id["DEPLOY-1210"]
assert d["status"] == "todo"
d["status"] = "running"
d["attempts"] += 1
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"], x["attempts"]) for x in q["tasks"] if x["id"] in (*notes, "DEPLOY-1210")])
