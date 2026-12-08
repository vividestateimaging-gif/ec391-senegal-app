"""Orchestrator round Dec 8 17:08, mid. F-20261129-13 verified and done. DEPLOY-1207 (main) starts.
Also holds T6.3 for Cayden's 5:19pm note (inbox/s7-restore-approved.md), which arrived after this round
read the inbox, so the next round applies it."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}


def prepend(tid, text):
    t = by_id[tid]
    if not t["notes"].startswith(text):
        t["notes"] = text + " " + t["notes"]


t = by_id["F-20261129-13"]
assert t["status"] == "running"
t["status"] = "done"
prepend("F-20261129-13",
        "DONE Dec 8 (round 17:08, attempt 2): PendingBanner.tsx and lib/pending.ts deleted, badges and the "
        "Methods 'Waiting for the professor' block gone, replaced by 'About our sources' (#about-our-sources) "
        "listing the six uncleared items and the true fallbacks from reviews/fix/F-20261129-12.md. manifest.ts "
        "labels the uncleared hosts 'Not cleared, not used'. prepare-data.mjs now fails the build if a chart "
        "carries pending_clearance. Orchestrator rerun: validator 149/149, npm run build passes, test:render "
        "554/554, no em dashes, semicolons or 'pending' in MethodsPage.tsx. 2 AI-check candidates. NOTE: Cayden's "
        "5:19pm s7 restore note will change three sentences of the About note and the test-render ABOUT_ITEMS "
        "and NOT_CLEARED_GROUPS checks (listed in reviews/fix/F-20261129-13.md).")

d = by_id["DEPLOY-1207"]
assert d["status"] == "todo"
d["status"] = "running"
d["attempts"] += 1

prepend("T6.3",
        "HOLD (Dec 8 17:08): do not run until the fix task from Cayden's 5:19pm note inbox/s7-restore-approved.md "
        "(restore three s7 facts with a disclaimer, 'run this before T6.3') is done and redeployed. The next round "
        "adds that task and puts it in depends_on.")

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(x["id"], x["status"], x["attempts"]) for x in q["tasks"] if x["id"] in ("F-20261129-13", "DEPLOY-1207", "T6.3")])
