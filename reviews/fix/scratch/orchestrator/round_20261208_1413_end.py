"""Orchestrator round Dec 8 14:13, end: every task that ran met its done_when (orchestrator checks: validator 149/149,
find_internal_ids 0, check_content and check_cited_numbers clean on all ten pages, s4 and s9 rebuilt byte-identical
to the agents' final hashes, check_numbers s9 and verify_outputs s4 pass, AI-CHECKS check 0 problems, npm run build
passes with the new AI-CHECKS entries in dist, render tests 532/532)."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

results = {
    "F-20261207-1": "Dec 8 14:13 round: verified by the orchestrator (run_all byte-identical to the agent's final run D, check_numbers all passed, check_content and check_cited_numbers clean, 642 numbers). Done.",
    "F-20261207-2": "Dec 8 14:13 round: resumed and finished by the agent (the four draft problems fixed, best-case wording for the WTO preference figures). s7 checks pass, 367 numbers 0 misses. Done.",
    "F-20261207-3": "Dec 8 14:13 round: verified by the orchestrator (run_all byte-identical, verify_outputs all passed, no 'wig' on the page). Done.",
    "F-20261207-4": "Dec 8 14:13 round: done by the agent. Bridge reads 'the partner patterns of 3.4 and 3.5', nine s3 charts reworded, no number changed.",
    "F-20261207-5": "Dec 8 14:13 round: done by the agent. E12 lists BCEAO March 2026 (para 112, PDF p.44) again, 8 chart notes and 20 class citations in plain words, no number changed.",
    "F-20261207-7": "Dec 8 14:13 round: verified by the orchestrator (check_ai_checks_1207.py 0 problems, 228 lines added and 0 deleted, new entries in app/dist). Done.",
}
for tid, note in results.items():
    t = by_id[tid]
    assert t["status"] == "running", tid
    t["status"] = "done"
    t["notes"] = note + " " + t["notes"]

assert not [t["id"] for t in q["tasks"] if t["status"] == "running"]
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"]) for t in q["tasks"] if t["status"] not in ("done", "skipped")])
