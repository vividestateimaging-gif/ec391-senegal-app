"""Orchestrator round Nov 29 07:33: recover T5.1-T5.3 (cut off at 03:56) and relaunch them."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

recover = {
    "T5.1": "progress file reviews/wave5/T5.1-r3.md: setup, citations, s1 and BACI raw-to-clean done. Home, s2 to s9, gravity, headline checks and the report still to do",
    "T5.2": "progress file reviews/wave5/T5.2-r3.md: all pages checked except app/src page text. claims-report.md and ai-checks not yet written",
    "T5.3": "progress file reviews/wave5/T5.3-r3.md: grade-report.md and ai-checks written 03:54. Only step 9 left (DOM summary, rendering-check line, Status: done)",
}

for tid, state in recover.items():
    t = by_id[tid]
    assert t["status"] == "running", (tid, t["status"])
    # Step 2: recover, then Step 4: relaunch in this round
    t["status"] = "running"
    t["attempts"] += 1
    t["notes"] = (
        f"Nov 29 07:33 round: the 03:35 run (attempt {t['attempts'] - 1}) was cut off by the usage limit at 03:56. "
        f"Reset to todo, resume from progress file, relaunched as attempt {t['attempts']}. State at cut-off: {state}. "
        + t["notes"]
    )

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")

porcelain = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout
(ROOT / "reviews" / "fix" / "scratch" / "orchestrator" / "porcelain_before_20261129_0733.txt").write_text(porcelain)
print("saved queue and porcelain snapshot")
for tid in recover:
    print(tid, by_id[tid]["status"], by_id[tid]["attempts"])
