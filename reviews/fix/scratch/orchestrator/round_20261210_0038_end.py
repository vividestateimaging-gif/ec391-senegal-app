"""Orchestrator round Dec 10 00:38, end: DEPLOY-1210 met done_when (build passes,
dpl_Aq2uLpDTES4HzVw2fJaRc3sSXAf1 production Ready, live / 200, bundle index-BrkG8s56.js matches local,
live s4-rca-shift-hs4 chart and s4 page carry the 10/16 sentence, live s9-what-to-watch carries the own-GDP note).
P3-BUILD became ready mid-round and is left for the next round."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}
d = by_id["DEPLOY-1210"]
assert d["status"] == "running"
d["status"] = "done"
d["notes"] = ("Done Dec 10 00:38 round: dpl_Aq2uLpDTES4HzVw2fJaRc3sSXAf1, production, Ready. Live / 200, "
              "bundle index-BrkG8s56.js matches local, live s4 and s9 data carry both fixes. " + d["notes"])
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"]) for x in q["tasks"] if x["status"] not in ("done", "skipped")])
