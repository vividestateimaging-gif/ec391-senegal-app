"""Orchestrator queue update for the Nov 25 18:07 round (F-20261125-8 and -9 results, new fix tasks)."""
import json

P = "queue/queue.json"
q = json.load(open(P))
T = {t["id"]: t for t in q["tasks"]}

T["F-20261125-9"]["status"] = "done"
T["F-20261125-9"]["notes"] = (
    "Done Wed Nov 25 (attempt 1). 44 source or notes cells in data/MANIFEST.csv reworded (MIME type in words, "
    "'; WDI last updated' to '. WDI last updated', FAOLEX source in brackets, IMF paper title dash to colon). "
    "CRLF, URLs, files, checksums, rows, task ids unchanged. Built Methods page: 0 semicolons and 0 em dashes on load "
    "and with every group open, at 1440 and 390 px. Orchestrator check: 659 rows before and after, only source and notes "
    "columns differ (44 rows), 0 semicolons and 0 em dashes in both columns, validator 143/143, npm run build passes. "
    "Left over (not site-facing): per-task files data/manifest/T1.4.csv, T1.5.csv, T1.8.csv keep the old wording. "
    "3 AI-CHECK candidates in reviews/ai-checks/F-20261125-9.md. EARLIER NOTES: " + T["F-20261125-9"]["notes"]
)

T["F-20261125-8"]["status"] = "done"
T["F-20261125-8"]["notes"] = (
    "Done Wed Nov 25 (attempt 1) for every item except IMF zeros, moved to F-20261125-12 and F-20261125-14 "
    "(the Wave 1 cleaner scripts/t14_fdi/clean_fdi.py lines 268-269 drops every zero, so data/clean has none to show). "
    "s6-flows-by-sector now 8 sectors over the 1,694.6 billion debt-inflow total, titled debt inflows. New chart "
    "s6-waemu-stock-by-sector (WAEMU, end-2021 to end-2023, end-2024 left out as a repeat). 6.3 names the databases "
    "searched, 6.6 says no source splits outward FDI by sector, fishing and services 'not assigned to a motive', outward "
    "takeaway says only France is new, peers' and regional 2025 points are separate dotted preliminary series. Both IMF "
    "source charts say a gap means 'not listed, or reported as zero'. Orchestrator checks: validator 143/143, "
    "find_internal_ids 0, check_content s6 clean, check_cited_numbers s6 331 (0 not found), npm run build passes, shares "
    "recomputed from data/clean/fdi_sector_flows.csv (24.0, 20.9, 17.6, 13.1, 9.4, 7.4, 5.6, 2.0). Broke 3 sentences on "
    "other pages that quote the old net-FDI shares (home line 102, s7 lines 142 and 160), moved to F-20261125-13. "
    "5 AI-CHECK candidates in reviews/ai-checks/F-20261125-8.md. EARLIER NOTES: " + T["F-20261125-8"]["notes"]
)

new = [
    {
        "id": "F-20261125-12",
        "title": "Keep IMF DIP zeros in fdi_by_source.csv, relabel fdi_by_sector.csv",
        "wave": "fix", "kind": "agent", "agent": "data-puller", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-8.md (data requests), reviews/verify-report.md section 3",
        "done_when": (
            "scripts/t14_fdi/clean_fdi.py keeps reported partner zeros in data/clean/fdi_by_source.csv (with a column or "
            "flag that tells a reported zero from a missing row), the other four FDI clean files it writes are "
            "byte-identical to before, data/clean/fdi_by_sector.csv is relabeled so its six sector values say 2024 FDI "
            "debt inflows (not net FDI) and points to fdi_sector_flows.csv, without changing its columns or deleting it, "
            "the MANIFEST rows for both files updated (sha, rows, notes) with no semicolons or em dashes in source or "
            "notes, analysis/s6 and analysis/s7 check_numbers still pass, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 by the orchestrator from F-20261125-8 (IMF zeros, T5.1 fix round 1). Raw files are on the Mac: "
            "data/raw/imf/imf_dip_SEN_all_indicators.csv and imf_dip_peers_totals.csv. The zero drop is at clean_fdi.py "
            "lines 268-269. Do not edit analysis/, charts/, content/ or app/. F-20261125-13 is switching s7-sez-regime "
            "off fdi_by_sector.csv in the same round, so keep that file in place with the same columns. Keep a progress "
            "file at reviews/fix/F-20261125-12.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-12.md."
        ),
    },
    {
        "id": "F-20261125-13",
        "title": "Section 7 and home: use the FDI debt-inflow sector shares",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-8.md (breaks on pages I don't own)",
        "done_when": (
            "charts/s7-sez-regime reads data/clean/fdi_sector_flows.csv with shares over the 1,694.6 billion debt-inflow "
            "total and says debt inflows, content/s7.md lines around 142 and 160 and content/home.md line around 102 use "
            "the new shares (extractives 41.6%, telecoms, construction and energy 37.8%, hydrocarbons 24.0%) and say debt "
            "inflows, check_content.py and check_cited_numbers.py on s7 and home show no new misses (s7 keeps only its "
            "known WTO paragraph-number leads), analysis/s7/run_all.py gives byte-identical output twice, s7 "
            "check_numbers passes, find_internal_ids.py clean, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 by the orchestrator. F-20261125-8 rebuilt s6-flows-by-sector over the debt-inflow total, and "
            "three sentences on other pages still quote the old net-FDI shares (35.9%, 32.6%, 20.7%). Suggested wording "
            "is in reviews/fix/F-20261125-8.md. The home line is a one-sentence edit outside your usual lane, allowed "
            "for this task. Do not edit analysis/s6, scripts/, app/ or data/. F-20261125-12 is relabeling "
            "data/clean/fdi_by_sector.csv in the same round: stop reading it. Keep a progress file at "
            "reviews/fix/F-20261125-13.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-13.md."
        ),
    },
    {
        "id": "F-20261125-14",
        "title": "Rebuild section 6 so IMF zeros show as zeros",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "opus",
        "depends_on": ["F-20261125-12"], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-8.md (IMF zeros), reviews/verify-report.md section 3",
        "done_when": (
            "s6-stock-source-trend and s6-stock-by-source show reported IMF zeros as zeros and keep gaps for partners not "
            "listed, their notes no longer say a gap may be a zero (unless some gaps still are), analysis/s6/run_all.py "
            "byte-identical twice, s6 check_numbers passes, check_content.py and check_cited_numbers.py pass on s6, "
            "find_internal_ids.py clean, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 by the orchestrator, the last done_when item of F-20261125-8. F-20261125-8 said a plain "
            "rebuild should show the zeros with no code change once the clean file keeps them. Check that, and fix the "
            "two chart notes. Do not edit scripts/, app/ or data/. Keep a progress file at reviews/fix/F-20261125-14.md. "
            "Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-14.md."
        ),
    },
]

idx = [i for i, t in enumerate(q["tasks"]) if t["id"] == "F-20261125-11"][0]
q["tasks"][idx + 1:idx + 1] = new

for tid in ("T5.1", "T5.2", "T5.3"):
    T[tid]["depends_on"] += ["F-20261125-12", "F-20261125-13", "F-20261125-14"]
T["T5.4"]["notes"] += (
    " Nov 25 18:50: F-20261125-12 to -14 added (IMF zeros, and the old net-FDI shares on s7 and home, both from "
    "F-20261125-8). T5.1 to T5.3 now wait on them too."
)

with open(P, "w") as f:
    json.dump(q, f, indent=1, ensure_ascii=False)
    f.write("\n")
print("ok", len(q["tasks"]))
