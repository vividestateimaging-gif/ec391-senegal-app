"""Orchestrator queue update for the Nov 25 18:59 round (F-20261125-14 and -15 results, new fix tasks -16 and -17)."""
import json

P = "queue/queue.json"
q = json.load(open(P))
T = {t["id"]: t for t in q["tasks"]}

T["F-20261125-14"]["status"] = "done"
T["F-20261125-14"]["notes"] = (
    "Done Wed Nov 25 (attempt 1). Australia 2011 and 2012 and Netherlands 2012 now plot at zero in s6-stock-source-trend, "
    "Indonesia's partners'-view 2024 bar in s6-stock-by-source is 0, unlisted partners stay gaps. F-20261125-8's 'no code "
    "change needed' held only in part: s6-stock-source-mirror also changed (Indonesia 2022 'not reported' became 0.0), the "
    "takeaways line called zeros 'published', content/s6.md (hand-written) still said a gap may be a zero, and the "
    "zeros_kept switch tested values, not the flag. sources.py now reads the flag, stops if a 0.0 and the flag disagree, "
    "keeps zeros out of every 'largest' list, and each note says what a gap means and names the zeros. outward.py same "
    "rule (no output change). write_text.py and content/s6.md data-notes line updated. check_numbers.py re-derives every "
    "zero and gap. Orchestrator checks: validator 143/143, check_content s6 clean, check_cited_numbers s6 334 numbers 0 "
    "misses, s6 check_numbers 0 failed, find_internal_ids clean, npm run build passes, changes stayed in allowed files. "
    "Agent: run_all byte-identical on three runs. Open: a zero bar is invisible on screen (F-20261125-16). 3 AI-CHECK "
    "candidates in reviews/ai-checks/F-20261125-14.md. EARLIER NOTES: " + T["F-20261125-14"]["notes"]
)

T["F-20261125-15"]["status"] = "done"
T["F-20261125-15"]["notes"] = (
    "Done Wed Nov 25 (attempt 1). test_g19_modes.py lists tpr_facts.py after brief_facts.py, checks its list matches "
    "run_all.py's (fails on drift), empties its scratch folder first, and also fails on 'pending the professor' leaking "
    "into cleared mode. Passes in cleared and rejected modes (17 charts each, 0 failures), repo unchanged after it runs. "
    "content/s7.md: one space at line 93 became a blank line, no other change (orchestrator read the diff). "
    "check_cited_numbers s7: 356 numbers, 1 miss (the known para 2.8, now line 168). Orchestrator checks: validator "
    "143/143, check_content s7 clean, s7 check_numbers 0 failed, test_g19_modes 0 failures, find_internal_ids clean. "
    "Lines after 93 moved down by 2. The licensing paragraph is rubric row 7.4, not 7.5 as the brief said. 3 AI-CHECK "
    "candidates in reviews/ai-checks/F-20261125-15.md. EARLIER NOTES: " + T["F-20261125-15"]["notes"]
)

new = [
    {
        "id": "F-20261125-16",
        "title": "App: make zero values visible in bar and line charts",
        "wave": "fix", "kind": "agent", "agent": "app-builder", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-14.md (For the orchestrator)",
        "done_when": (
            "a chart value of exactly 0 is visibly different from a missing value on screen in bar charts (for example a "
            "thin marker or a '0' label at the axis) and stays a point at zero in line charts, checked on "
            "s6-stock-by-source (Indonesia, partners' view 2024) and s6-stock-source-trend (Australia 2011 and 2012), "
            "missing values (null) still draw nothing, no chart JSON, analysis or content file changed, npm run build "
            "passes, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 19:19 by the orchestrator from F-20261125-14: the app draws bars without value labels, so "
            "Indonesia's reported zero looks exactly like a missing bar. The s6 notes already explain it in words. Fix in "
            "app/src/lib/figure.ts (or wherever bar traces are built), for every chart, not just s6. Do not edit "
            "analysis/, charts/, content/, data/ or scripts/. F-20261125-17 (section 4) may run in the same round. Keep a "
            "progress file at reviews/fix/F-20261125-16.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-16.md."
        ),
    },
    {
        "id": "F-20261125-17",
        "title": "Section 4: draw zero fuel shares as zeros in s4-fuel-share",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "fable",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/verify-report.md (s4-fuel-share row, line 235, and check row 896)",
        "done_when": (
            "the 9 points where BACI shows exports with zero fuel (GNB 2007, 2008, 2016, 2017, 2023 and the rest listed "
            "in verify-report row 896) are 0.0 in s4-fuel-share, not gaps, true gaps (no exports) stay null, the note "
            "says which, analysis/s4/run_all.py (or the s4 build) byte-identical twice, s4 check_numbers passes with a "
            "check that re-derives the zeros, check_content.py and check_cited_numbers.py s4 pass, find_internal_ids.py "
            "clean, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 19:19 by the orchestrator: the T5.1 verify report's only open s4 observation, not queued "
            "before. First check why rca.py writes 0.0 as a gap (for example a log axis, or a divide that drops zeros). "
            "If a zero cannot be drawn for a good reason, say so in the note instead. Do not edit scripts/, app/, data/ "
            "or other sections. F-20261125-16 (app-builder) may run in the same round. Keep a progress file at "
            "reviews/fix/F-20261125-17.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-17.md."
        ),
    },
]
ids = [t["id"] for t in q["tasks"]]
at = ids.index("F-20261125-15") + 1
for t in new:
    if t["id"] not in ids:
        q["tasks"].insert(at, t)
        at += 1

for tid in ("T5.1", "T5.2", "T5.3"):
    for dep in ("F-20261125-16", "F-20261125-17"):
        if dep not in T[tid]["depends_on"]:
            T[tid]["depends_on"].append(dep)

json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
