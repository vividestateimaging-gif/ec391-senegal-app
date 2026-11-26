"""Orchestrator queue update for the Nov 25 18:35 round (F-20261125-12 and -13 results, new fix task -15)."""
import json

P = "queue/queue.json"
q = json.load(open(P))
T = {t["id"]: t for t in q["tasks"]}

T["F-20261125-12"]["status"] = "done"
T["F-20261125-12"]["notes"] = (
    "Done Wed Nov 25 (attempt 1). clean_fdi.py keeps every IMF DIP value published as 0.0 with flag 'reported zero' "
    "(49,761 rows, file 32,510 to 82,271 rows, 16.6 MB). The brief's estimate of about 452 rows counted one series only. "
    "OECD and UNCTAD bilateral zeros still left out. The four named zeros are in (Australia 2011, 2012, Netherlands 2012 "
    "official, Indonesia 2024 partners' view). fdi_by_sector.csv: 9 notes rewritten to say 2024 FDI debt inflows, not net "
    "FDI, pointing to fdi_sector_flows.csv. Columns, values and the measure id net_fdi_inflow_by_sector unchanged (rename "
    "or retire once nothing reads it). fdi_flows_stocks, fdi_components, fdi_greenfield_ma byte-identical. The done_when "
    "asked for four byte-identical files while also relabeling fdi_by_sector, a contradiction in the task text. Added a "
    "pypdf fallback because poppler is not installed. It reproduced all 42 BCEAO annex rows. MANIFEST lines 257 and 258 "
    "updated, CRLF kept, no semicolons, em dashes or ids. Orchestrator checks: flag counts confirmed, validator 143/143, "
    "s6 and s7 check_numbers 0 failed. 3 AI-CHECK candidates in reviews/ai-checks/F-20261125-12.md. EARLIER NOTES: "
    + T["F-20261125-12"]["notes"]
)

T["F-20261125-13"]["status"] = "done"
T["F-20261125-13"]["notes"] = (
    "Done Wed Nov 25 (attempt 1). s7-sez-regime reads fdi_sector_flows.csv over the 1,694.6 billion debt-inflow total. "
    "Takeaway: sectors off the zone law's target list (hydrocarbons, mining, construction, energy) took 58.4% of debt "
    "inflows, industry 13.1%, so the zones 'cannot have taken most of these loans' (the old 50% was 50.41% over the wrong "
    "total). Build now stops if the share falls to 50% or below. Services are on the law's target list (Law 2017-06 and "
    "its Article 12). Fishing is not settled by the law text, said in the note (pending clearance). content/s7.md lines "
    "125, 142, 160 and content/home.md line 102 use 58.4/13.1 and 41.6/37.8/24.0 and say debt inflows. Orchestrator "
    "checks: validator 143/143, find_internal_ids clean, check_cited_numbers home 0 misses, s7 3 known WTO paragraph "
    "leads only, s7 check_numbers 66 checks 0 failed, npm run build passes, changes stayed in allowed files. Found "
    "analysis/s7/test_g19_modes.py broken since F-20261125-4, moved to F-20261125-15. 4 AI-CHECK candidates in "
    "reviews/ai-checks/F-20261125-13.md. EARLIER NOTES: " + T["F-20261125-13"]["notes"]
)

T["F-20261125-14"]["notes"] = (
    "Nov 25 18:35 from F-20261125-12: data/clean/fdi_by_source.csv now has a 'flag' column, with 'reported zero' on IMF "
    "values published as 0.0. Expected effect: s6-stock-source-trend gains three zero points (Australia 2011 and 2012, "
    "Netherlands 2012) and Indonesia's partners'-view 2024 bar in s6-stock-by-source becomes 0. Poland's 2019 zero is "
    "outside the trend's five economies. Details in reviews/fix/F-20261125-12.md. " + T["F-20261125-14"]["notes"]
)

new = {
    "id": "F-20261125-15",
    "title": "Section 7: fix the official-texts switch test, give the WTO-review sentences their own paragraph",
    "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "opus",
    "depends_on": [], "not_before": None,
    "workflow_ref": "reviews/fix/F-20261125-13.md (For the orchestrator 1 and 2)",
    "done_when": (
        "analysis/s7/test_g19_modes.py lists tpr_facts.py after brief_facts.py and passes in both cleared and rejected "
        "modes and leaves the repo unchanged after it runs, content/s7.md around line 93 has the sentences that cite the "
        "WTO review by link in their own paragraph so check_cited_numbers.py s7 no longer reports 3.26 or 3.28 there "
        "(line 166 may stay), no other wording or number on the page changes, analysis/s7/run_all.py byte-identical "
        "twice, s7 check_numbers passes, check_content.py s7 clean, find_internal_ids.py clean, validator passes"
    ),
    "status": "todo", "attempts": 0,
    "notes": (
        "Added Nov 25 18:35 by the orchestrator from F-20261125-13. The test has been broken since F-20261125-4 added "
        "tpr_facts.py to run_all.py but not to the test. F-20261125-13 says a copy with the one-line fix passes in both "
        "modes. Do not edit scripts/, app/, data/ or analysis/s6. F-20261125-14 rebuilds section 6 in the same round. "
        "Keep a progress file at reviews/fix/F-20261125-15.md. Log candidate AI-CHECKS in "
        "reviews/ai-checks/F-20261125-15.md."
    ),
}
ids = [t["id"] for t in q["tasks"]]
if "F-20261125-15" not in ids:
    i = ids.index("F-20261125-14") + 1
    q["tasks"].insert(i, new)

for tid in ("T5.1", "T5.2", "T5.3"):
    if "F-20261125-15" not in T[tid]["depends_on"]:
        T[tid]["depends_on"].append("F-20261125-15")

json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
