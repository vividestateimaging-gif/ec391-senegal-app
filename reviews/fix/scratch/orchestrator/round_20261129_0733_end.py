"""Orchestrator round Nov 29 07:33, end: T5.1-T5.3 done, T5.4 fix round 3 queued."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

RULES = (
    "Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. "
    "Change chart text only through the section's scripts. "
    "Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/<task id>/. "
)

new_tasks = [
    {
        "id": "F-20261129-1",
        "title": "ECOWAS exit date source, two missing quotes, s7-integration-stages takeaway",
        "wave": "fix",
        "kind": "agent",
        "agent": "section-analyst",
        "model": "opus",
        "depends_on": [],
        "not_before": None,
        "workflow_ref": "reviews/claims-report.md finding 1 and caveat 3, reviews/ai-checks/T5.3-r3.md (third entry)",
        "done_when": (
            "(a) The ECOWAS exit date (29 Jan 2025) is settled: open data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf with pdfplumber or pypdf (pages 124 to 125 first, then search the whole file). "
            "If the chronology dates the exit, the exact French words and PDF page are in reviews/fix/F-20261129-1.md and the quote is added to the quote list of scripts/t15_policy/build_blocs_facts.py so it lands in data/clean/policy_blocs.csv when Cayden reruns the builder (F-20261125-10). Do not hand-edit the clean CSV. "
            "If it does not, every 'from the BCEAO' / 'a date we take from the BCEAO' / 'an approved source' wording for the exit date in content/s3.md (3.4), content/s7.md (7.3, 7.7, A note on the data), the notes of s7-agreements, s7-bloc-members, s7-integration-stages, s7-restrictions and gravity-coefficients names the ECOWAS press statement of 29 Jan 2025 with a (pending clearance) note, and reviews/fix/F-20261129-1.md says DECISIONS.md needs the same correction (the orchestrator lists it for Cayden, do not edit DECISIONS.md). "
            "(b) The same search is done for the WAEMU treaty 'in force 1 August 1994' (BCEAO chronology) and for the Loi 2017-07 rule that a firm loses its approval if it misses the export threshold (data/raw FAOLEX text for sen165641). Each one found gets its exact words and page in the progress file (and the builder quote list for the chronology one). Each one not found is softened or removed on the page and in the chart note. "
            "(c) The takeaway of charts/s7-integration-stages.json states the member counts (8, 12, 54 signatories) and the key dates it shows, through analysis/s7/agreements.py. "
            "analysis/s7/run_all.py byte-identical twice, gravity and s3 scripts rerun with only the note text changed, check_content.py s3 s7 gravity and check_cited_numbers.py s3 s7 gravity pass, find_internal_ids.py clean, validator passes"
        ),
        "status": "todo",
        "attempts": 0,
        "notes": (
            "Added Nov 29 by the orchestrator (T5.4 fix round 3). T5.2-r3 found 0 wrong claims and 2 unsupported, both this one finding: the date is right but the only saved quote for it is the ECOWAS press statement (pending clearance, G1.9). The chronology is quoted elsewhere for the AES creation, the devaluation, the WAEMU signature and customs union, never for the exit. pdfplumber and pypdf are in .venv (poppler is not installed, so build_blocs_facts.py itself cannot run). "
            "Edit only content/s3.md, content/s7.md and content/gravity.md (only the sentences named), analysis/s7/, the note-building lines in analysis/s3/ and analysis/gravity/, charts/s7-*, s3-* and gravity-* (through scripts), scripts/t15_policy/build_blocs_facts.py (quote list only) and reviews/. "
            + RULES
            + "Keep a progress file at reviews/fix/F-20261129-1.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-1.md."
        ),
    },
    {
        "id": "F-20261129-2",
        "title": "Section 9: gas export year, services years, 10% fund quote, growth rank note",
        "wave": "fix",
        "kind": "agent",
        "agent": "case-study-lead",
        "model": "fable",
        "depends_on": [],
        "not_before": None,
        "workflow_ref": "reviews/claims-report.md finding 2 and caveat 3, reviews/verify-report.md (s9 services years), reviews/ai-checks/T5.3-r3.md (second entry)",
        "done_when": (
            "(a) The s9 opening no longer says 'Senegal became an oil and gas exporter in 2024': it says oil in 2024 and gas (LNG) in 2025, matching the site's own sources (first GTA well 31 Dec 2024, first LNG shipments 2025). "
            "(b) The 'services did not boom (49.6% to 46.3%)' sentence names its years (2023 to 2025) so it no longer reads as the 2015 to 2023 comparison before it, or uses the 2015 value (51.4%) if the sentence is about 2015 onward. "
            "(c) The 'intergenerational fund takes at least 10% of oil and gas revenue' claim has an exact quote with page from a saved approved file (IMF Country Report 23/250 Annex IV, BCEAO BoP 2024 Box 3, or another file already in data/raw), recorded in reviews/fix/F-20261129-2.md and wherever s9 keeps its quote evidence. If no saved file says 10%, the figure is removed and the sentence keeps only what the quote supports. "
            "(d) Where s9 gives the 2025 growth rank (21 of 194, IMF WEO), half a sentence says section 2 uses WDI (20 of 186) so the ranks differ. "
            "analysis/s9/run_all.py byte-identical twice, check_content.py s9 and check_cited_numbers.py s9 pass, find_internal_ids.py clean, validator passes"
        ),
        "status": "todo",
        "attempts": 0,
        "notes": (
            "Added Nov 29 by the orchestrator (T5.4 fix round 3). From T5.2-r3 (finding 2, caveat 3), T5.1-r3 (two sentences with right numbers but hidden years, this is the s9 one: 2015 was 51.4%, the chart note already gives all three values) and T5.3-r3 (same growth rate, two world ranks on two pages). "
            "Edit only content/s9.md, analysis/s9/, charts/s9-* (through scripts) and reviews/. "
            + RULES
            + "Keep a progress file at reviews/fix/F-20261129-2.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-2.md."
        ),
    },
    {
        "id": "F-20261129-3",
        "title": "Section 3: import-gap year window, two manufactures definitions",
        "wave": "fix",
        "kind": "agent",
        "agent": "section-analyst",
        "model": "fable",
        "depends_on": [],
        "not_before": None,
        "workflow_ref": "reviews/verify-report.md (s3 import-gap years), reviews/ai-checks/T5.3-r3.md (first entry)",
        "done_when": (
            "(a) The sentence comparing Senegal's BACI vs WDI import gap (39.8%, 2003 to 2023) with the peer medians says which years each covers, or computes the peers over the same 2003 to 2023 window (22.7%, 10.6%, 35.1% per T5.1-r3) through analysis/s3, with the chart and page agreeing. "
            "(b) Section 3.6 of content/s3.md has one sentence saying the 40.6% to 20.4% manufactures pair (s3-commodity-shift) uses UNCTAD's commodity-versus-manufacture rule and the 41.1% to 22.3% pair (s3-composition-shift-table) uses the site's HS sector groups, and that the home page uses the first. "
            "analysis/s3/run_all.py byte-identical twice (or every change explained), check_content.py s3 and check_cited_numbers.py s3 pass, find_internal_ids.py clean, validator passes"
        ),
        "status": "todo",
        "attempts": 0,
        "notes": (
            "Added Nov 29 by the orchestrator (T5.4 fix round 3). T5.1-r3 found the s3 peer medians (22.2%, 11.2%, 34.2%) cover 2003 to 2024 while Senegal's 39.8% covers 2003 to 2023, and 2024 is the year the page calls incomplete for Ghana and Mali. T5.3-r3 found two manufactures shares for the same years with no sentence on why they differ. Both numbers are right on their own definitions. "
            "Edit only content/s3.md, analysis/s3/, charts/s3-* (through scripts) and reviews/. Do not edit content/home.md. "
            + RULES
            + "Keep a progress file at reviews/fix/F-20261129-3.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-3.md."
        ),
    },
]

existing = {t["id"] for t in q["tasks"]}
for nt in new_tasks:
    assert nt["id"] not in existing, nt["id"]
    q["tasks"].append(nt)
new_ids = [nt["id"] for nt in new_tasks]

results = {
    "T5.1": ("reviews/verify-report.md rewritten: 3,693 numbers (15,102 points), 3,686 match, 0 mismatch, 0 untraceable, 7 not re-derived (5 lecture numbers, ANSD monthly series spot-checked, AfCFTA depth score). 621 of 621 citations match the manifest. 19 of 20 headline numbers match the live sites (UNDP page would not load). Two sentences with right numbers but hidden years (s3 import-gap window, s9 services) went to F-20261129-3 and -2. 3 AI-check candidates", "T5.1-r4", "verify-report.md"),
    "T5.2": ("reviews/claims-report.md rewritten: 136 claims, 121 supported, 0 wrong, 2 unsupported (one finding: ECOWAS exit date credited to the BCEAO), 1 imprecise wording (s9 gas exporter year), 3 cited facts with no recorded quote. Fixes F-20261129-1 and -2", "T5.2-r4", "claims-report.md"),
    "T5.3": ("reviews/grade-report.md rewritten: 72.0 of 80 visible = 90.0 of 100 (data 22.5/25, depth 31.5/35, case and generalities 18.0/20). Target met. Its fix 5 (three cross-page inconsistencies) went to F-20261129-1 to -3. Fixes 2 to 4 (page length, Ghana comparison, ECI and remoteness) not queued: page length is the design track, the other two listed for Cayden", "T5.3-r4", "grade-report.md"),
}
for tid, (res, prog, report) in results.items():
    t = by_id[tid]
    t["status"] = "todo"
    t["attempts"] = 0
    t["depends_on"] = t["depends_on"] + [i for i in new_ids if i not in t["depends_on"]]
    t["notes"] = (
        f"Nov 29 07:33 round: attempt 2 finished, {res}. done_when met. T5.4 fix round 3 then set it back to todo: re-run after F-20261129-1 to -3. "
        f"Attempts reset to 0 for the round 3 re-check. Re-check fresh: new progress file reviews/wave5/{prog}.md, overwrite reviews/{report}. "
        + t["notes"]
    )

t54 = by_id["T5.4"]
t54["notes"] = t54["notes"].replace("Fix rounds: 2.", "Fix rounds: 3.", 1)
t54["notes"] = t54["notes"].replace(
    "Fix rounds: 3.",
    "Fix rounds: 3. Round 3 started Nov 29 from the round 2 re-check: T5.1 (0 mismatches, 0 untraceable, two sentences with hidden years), T5.2 (0 wrong, 2 unsupported from one finding, 1 imprecise wording, 3 facts with no recorded quote) and T5.3 (90.0 of 100 on the visible 80%, target met). Fix tasks F-20261129-1 to -3. This is the last fix round: after the round 3 re-check, write reviews/gate3-questions.md, mark T5.4 done and list leftovers in queue/NEEDS-YOU.md. Round 2:",
    1,
)

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print("added", new_ids)
for tid in ("T5.1", "T5.2", "T5.3", "T5.4"):
    print(tid, by_id[tid]["status"], by_id[tid]["attempts"], by_id[tid]["notes"][:90])
