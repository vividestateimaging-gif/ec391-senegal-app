"""Orchestrator round Dec 8 14:43: inbox has ramondo-reply.md (Cayden: "use the fallbacks" now, plus the Methods
disclaimer) and group-review.md (Wed 3pm is a group review, no freeze or bundle before P3-SEND). Nothing is marked
running. Ready agent tasks this round: F-20261129-12 (section-analyst opus) and F-20261207-6 (app-builder opus).
F-20261129-13 waits for -12."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

assert not [t["id"] for t in q["tasks"] if t["status"] == "running"]


def prepend(tid, text):
    t = by_id[tid]
    if not t["notes"].startswith(text):
        t["notes"] = text + " " + t["notes"]


prepend("F-20261129-12",
        "DEC 8 2:15pm (Cayden, inbox/processed/ramondo-reply.md): 'use the fallbacks'. Ramondo did not answer, "
        "so the fallbacks are final now (DECISIONS.md C1 to C3). Run now, the 6pm hold is lifted. No Ramondo "
        "reply was processed, so the done_when condition holds.")
prepend("F-20261129-13",
        "DEC 8 2:15pm (Cayden, inbox/processed/ramondo-reply.md, DECISIONS.md C4): do NOT simply delete the "
        "Methods 'waiting for the professor' block. Replace it with a short plain-words 'About our sources' "
        "disclaimer in the Methods sources section. Cayden's model text is in inbox/processed/ramondo-reply.md. "
        "Keep the wording true to what F-20261129-12 actually changed (read reviews/fix/F-20261129-12.md): if a "
        "fallback differs from his example, say what it really is. Also remove the site-wide pending banner and "
        "badges. The Methods source lists (app/src/pages/methods/manifest.ts) mirror SOURCES.md, whose "
        "'Needs clearance' table is now 'Not cleared, fallbacks final'. No em dashes, no semicolons.")
group = ("DEC 8 2:17pm (Cayden, inbox/processed/group-review.md): Wed Dec 9 3pm ET is a group review, not the "
         "submission. Final-candidate site, redeploy and Packet 3 by Wed 12pm ET. No freeze or bundle until Cayden "
         "marks P3-SEND done. Deadline stays Fri Dec 11, 11:59pm ET. Cayden uploads himself.")
for tid in ["T7", "P3-BUILD", "T6.3"]:
    prepend(tid, group)
prepend("T7-UPLOAD", "DEC 8 (Cayden): he uploads himself. Leave this out of NEEDS-YOU's to-do list.")

for tid in ["F-20261129-12", "F-20261207-6"]:
    t = by_id[tid]
    assert t["status"] == "todo", tid
    t["status"] = "running"
    t["attempts"] += 1

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["status"] == "running"])
