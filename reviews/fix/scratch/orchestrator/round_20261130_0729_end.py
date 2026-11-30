"""Orchestrator round Nov 30 07:29 end: F-20261129-10 and -11 done, two follow-up fix tasks added."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

by_id["F-20261129-10"]["status"] = "done"
by_id["F-20261129-10"]["notes"] = (
    "Nov 30 done (attempt 1): ECOWAS 0.5% and 33% labelled 2024, abundance 4.5 and 0.84 labelled 2023, oil and gas "
    "start split into first oil June 2024 (BCEAO 2024 BoP report), first gas well 31 Dec 2024 (same, Box 3) and LNG "
    "exports from May 2025 (ANSD monthly). Years added to other home numbers under G3.10, plus the optional phosphoric "
    "acid HS 4 RCA sentence. check_cited_numbers 393 numbers 0 not found, check_content 0 warnings, find_internal_ids 0, "
    "validator 146/146. 2 AI-check candidates. " + by_id["F-20261129-10"]["notes"])

by_id["F-20261129-11"]["status"] = "done"
by_id["F-20261129-11"]["notes"] = (
    "Nov 30 done (attempt 1): (a) to (g) met. npm run build passes, test:render 532/532, 0 console warnings on 13 pages, "
    "validator 146/146. Not deployed (Cayden redeploys). Follow-ups outside app/ became F-20261130-1 (validator and "
    "SOURCES.md hosts) and F-20261130-2 (s3 lead-in paragraph now folds with the data note). 4 AI-check candidates. "
    + by_id["F-20261129-11"]["notes"])

new = [
    {
        "id": "F-20261130-1",
        "title": "Narrow the validator's approved hosts to SOURCES.md (UN Comtrade addresses, no upenn.edu)",
        "wave": "fix",
        "kind": "main",
        "agent": "main",
        "model": "opus",
        "depends_on": [],
        "not_before": None,
        "workflow_ref": "reviews/fix/F-20261129-11.md (needed outside app/); DECISIONS.md G3.12; SOURCES.md",
        "done_when": "scripts/validate_charts.py APPROVED_DOMAINS lists comtrade.un.org and comtradeapi.un.org instead of un.org and drops upenn.edu (Penn World Tables is on rug.nl and dataverse.nl). The SOURCES.md UN Comtrade row names comtradeapi.un.org as the API address of the same approved source. It matches app/src/pages/methods/manifest.ts. validator still passes 146/146 and npm run build passes",
        "status": "todo",
        "attempts": 0,
        "notes": "Added Nov 30 from F-20261129-11. The app's Methods host list was narrowed to SOURCES.md, but the validator still approves all of un.org and upenn.edu. All 20 un.org chart sources use UN Comtrade's address and none use upenn.edu, so no chart should fail. comtradeapi.un.org is UN Comtrade's own API host, not a new source.",
    },
    {
        "id": "F-20261130-2",
        "title": "s3: move the gravity lead-in paragraph above 'A note on the data' so it does not fold away",
        "wave": "fix",
        "kind": "agent",
        "agent": "section-analyst",
        "model": "fable",
        "depends_on": [],
        "not_before": None,
        "workflow_ref": "reviews/fix/F-20261129-11.md (needed outside app/, content/s3.md); DECISIONS.md G3.17",
        "done_when": "The closing paragraph of content/s3.md that leads into the gravity section sits above the 'A note on the data' heading (or is otherwise outside the fold), with no wording or number changed. check_content.py, check_cited_numbers.py and find_internal_ids.py on s3 show no new flags, validator passes, npm run build passes",
        "status": "todo",
        "attempts": 0,
        "notes": "Added Nov 30 from F-20261129-11: since G3.17 folds every 'A note on the data' block, the s3 lead-in to gravity now hides inside the closed fold. Edit only content/s3.md and reviews/. Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). Keep a progress file at reviews/fix/F-20261130-2.md. If it already exists, resume from it.",
    },
]
existing = {t["id"] for t in q["tasks"]}
idx = next(i for i, t in enumerate(q["tasks"]) if t["id"] == "F-20261129-11") + 1
for t in reversed(new):
    if t["id"] not in existing:
        q["tasks"].insert(idx, t)

# The recheck covers the new fixes, and the clearance sweep edits content/ after the s3 move.
for dep_holder, deps in (("T6.3", ["F-20261130-1", "F-20261130-2"]), ("F-20261129-12", ["F-20261130-2"])):
    for d in deps:
        if d not in by_id[dep_holder]["depends_on"]:
            by_id[dep_holder]["depends_on"].append(d)

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
for t in q["tasks"]:
    if t["id"] in {"F-20261129-10", "F-20261129-11", "F-20261130-1", "F-20261130-2", "T6.3", "F-20261129-12"}:
        print(t["id"], t["status"], t["depends_on"])
