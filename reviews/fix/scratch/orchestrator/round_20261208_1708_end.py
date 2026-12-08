"""Orchestrator round Dec 8 17:08, end. DEPLOY-1207 verified and done."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

d = by_id["DEPLOY-1207"]
assert d["status"] == "running"
d["status"] = "done"
text = ("DONE Dec 8 17:36 (round 17:08, attempt 1): vercel deploy --prod --yes from the repo root as ckhullar-6969, "
        "deployment dpl_AdDHq9Z9f1bhGFY3ussGQ6W7BucT (target production, Ready). Live checks: / and /fdi return 200, "
        "the live JS bundle is the local build (index-BElAwMqP.js), s4-top5-peers.json says 'Hairpieces' (DF8), the "
        "bundle has 'About our sources' and no 'Waiting for the professor', data/index.json has 0 'pending clearance'. "
        "Includes F-20261129-13.")
if not d["notes"].startswith(text):
    d["notes"] = text + " " + d["notes"]

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"]) for x in q["tasks"] if x["id"] in ("F-20261129-13", "DEPLOY-1207", "T6.3")])
