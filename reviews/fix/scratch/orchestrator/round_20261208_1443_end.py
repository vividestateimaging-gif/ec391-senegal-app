"""Orchestrator round Dec 8 14:43, end. F-20261129-12 and F-20261207-6 verified and done."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}


def prepend(tid, text):
    t = by_id[tid]
    if not t["notes"].startswith(text):
        t["notes"] = text + " " + t["notes"]


for tid in ["F-20261129-12", "F-20261207-6"]:
    assert by_id[tid]["status"] == "running", tid
    by_id[tid]["status"] = "done"

prepend("F-20261129-12",
        "DONE Dec 8 (round 14:43): 0 pending_clearance fields in charts, 0 pending phrases in content and takeaways, "
        "validator 149/149, check_numbers 0 failed (s5, s6, s7, s9), check_content and check_cited_numbers clean, "
        "find_internal_ids 0, two rebuilds byte-identical (362 files), no number changed. s7 lost 11 facts that "
        "rested only on official texts (AfCFTA status and ratification date, AGOA extension, USTR poultry quote, "
        "ECOWAS chair and AES treatment, Law 2017-07 tax). 4 AI-check candidates.")
prepend("F-20261207-6",
        "DONE Dec 8 (round 14:43): Methods prose has 0 file paths and 0 internal ids (42 paths before), repo links "
        "kept as link targets via new RepoLink.tsx. Build passes, test:render 532/532, validator 149/149. "
        "4 AI-check candidates.")
prepend("F-20261129-13",
        "Dec 8 round 14:43: the true fallback for each source is the table 'What the site now uses instead' in "
        "reviews/fix/F-20261129-12.md. Use it, not Cayden's example, where they differ: there is NO language "
        "dummy, the France dummy comes from two World Bank documents, the zone law comes from the WTO 2017 review, "
        "and the AfCFTA trading status was cut (the site no longer says whether Senegal trades under it). The "
        "Methods block is in app/src/pages/MethodsPage.tsx, Sources function, h3 id='pending' (about lines "
        "262 to 283). Other 'until the professor' wording: MethodsPage.tsx about lines 207, 231, 253, "
        "methods/Formulas.tsx about line 452, methods/manifest.ts about lines 65 and 102 (relabel the pending host "
        "list as not cleared and not used, matching SOURCES.md). Also drop the pending badge code path in "
        "Chart.tsx/ChartRef.tsx/lib/pending.ts if nothing uses it.")
prepend("F-20261125-11",
        "Dec 8: before or right after the rerun, reword the two '(pending clearance)' phrases in "
        "scripts/t15_policy/build_blocs_facts.py (lines about 154 to 161) to say the ECOWAS texts were not cleared "
        "and are not used (fallbacks final Dec 8). No script puts that column on a page today.")

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"]) for t in q["tasks"] if t["id"] in ("F-20261129-12", "F-20261207-6", "F-20261129-13", "DEPLOY-1207")])
