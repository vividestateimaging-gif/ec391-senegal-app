"""Orchestrator round Nov 30 08:06: close F-20261130-1 and F-20261130-2."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
NOTES = {
    "F-20261130-1": (
        "Done Mon Nov 30 (attempt 1, orchestrator). scripts/validate_charts.py APPROVED_DOMAINS now lists "
        "comtrade.un.org and comtradeapi.un.org instead of un.org, and drops upenn.edu (Penn World Tables stays "
        "on rug.nl and dataverse.nl). SOURCES.md UN Comtrade row names comtradeapi.un.org as the same source's "
        "API. Parsed check: validator approved hosts equal manifest.ts APPROVED, and its six pending hosts equal "
        "manifest.ts PENDING. Only validate_charts.py reads the list. All 20 un.org chart sources are "
        "comtradeapi.un.org. Validator 146/146, npm run build passes. Progress in reviews/fix/F-20261130-1.md. "
        "No new AI-check candidate (already F-20261129-11 candidate 4). "
    ),
    "F-20261130-2": (
        "Done Mon Nov 30 (attempt 1). The gravity bridge paragraph in content/s3.md moved byte for byte from the "
        "end of 'A note on the data' to just above that heading, after the last 3.6 chart. Orchestrator diff "
        "check: pure move, only content/s3.md changed (plus reviews/). check_content s3 0 errors 0 warnings, "
        "check_cited_numbers s3 375 numbers 0 not found, find_internal_ids 0, before and after identical. "
        "Validator 146/146, npm run build passes (agent and orchestrator). Optional wording idea for Cayden: "
        "'these partner patterns' could become 'the partner patterns of 3.4 and 3.5'. No AI-check candidates. "
    ),
}
for t in q["tasks"]:
    if t["id"] in NOTES and t["status"] == "running":
        t["status"] = "done"
        t["notes"] = NOTES[t["id"]] + "EARLIER NOTES: " + t["notes"]
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"] in NOTES])
