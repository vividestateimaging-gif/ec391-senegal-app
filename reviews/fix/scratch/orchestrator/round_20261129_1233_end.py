"""Orchestrator round Nov 29 12:33, end: mark D-AUDIT, F-20261129-1, F-20261129-2 done, add F-20261129-4, update F-20261125-10 and -11 for the new builder quotes."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

done_notes = {
    "D-AUDIT": "Nov 29 12:33 round: done (attempt 2). reviews/design/audit.md has the top 10 ranked, each with what to change, files and risk, plus ideas not to do, a build order and the checks to keep green. Shots of 13 routes plus the gravity block at 1440x900 and 390x844 in reviews/design/shots/. Longest pages: /trade 44,939 px at 1440, /trade-policy 35,901, /macro 31,292, /case-study 30,898. Items 1, 3 and 6 cut /trade by about 45%. Item 3 (gravity page) and item 7 (figure numbers) need content sentences changed, so D-BUILD must leave those parts out or flag them. No changes outside reviews/design/ and reviews/ai-checks/D-AUDIT.md. No server left running. ",
    "F-20261129-1": "Nov 29 12:33 round: done (attempt 2). The BCEAO chronology dates the ECOWAS exit (PDF p.125, printed p.122, row 2025, 29 janvier: 'Le Burkina Faso, le Mali et le Niger quittent officiellement la ... CEDEAO') and the WAEMU treaty entry into force (PDF p.77, printed p.74, 1er aout 1994). Both quotes added to the builder quote list. The site's BCEAO attribution stays. DECISIONS.md needs no correction. FAOLEX sen165641 Art. 3 says the approval 'peut faire l'objet de retrait' (may be withdrawn), so s7 7.6 and s7-sez-regime were softened. s7-integration-stages takeaway now gives 8, 12, 54 signatories and the key dates. run_all byte-identical twice, s3 and gravity reruns unchanged, 2 of 49 charts changed (text only), validator 144/144, s7 check_numbers 0 failed. Builder rerun (F-20261125-10) now changes more rows: done_when updated. ",
    "F-20261129-2": "Nov 29 12:33 round: done (attempt 2). (a) 'an oil exporter in 2024 and a liquefied natural gas exporter in 2025' (LNG year from analysis/s9/facts/monthly.json). (b) services 51.4% in 2015, 49.6% in 2023, 46.3% in 2025. (c) 10% kept: IMF CR 23/250 PDF p.54 (printed p.50) Annex IV para 1 'at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year', now on the page and in the s9-fiscal-balance note. (d) growth rank note names section 2's WDI rank (20 of 186, 7 of 46), read from charts/s2-macro-ranks.json. run_all byte-identical, 4 charts text-only changes, data/clean/s9_case_timeline.csv source cell gained '(printed p.50)' (script output, no numbers, 27 rows). check_content and check_cited_numbers s9 clean (573/0), validator 144/144, s9 check_numbers passes. ",
}
for tid, n in done_notes.items():
    t = by_id[tid]
    assert t["status"] == "running", (tid, t["status"])
    t["status"] = "done"
    t["notes"] = n + t["notes"]

new = {
    "id": "F-20261129-4",
    "title": "Section 7: '3 agreements in force' vs not yet trading under the AfCFTA",
    "wave": "fix",
    "kind": "agent",
    "agent": "section-analyst",
    "model": "opus",
    "depends_on": [],
    "not_before": None,
    "workflow_ref": "reviews/ai-checks/D-AUDIT.md (first entry), reviews/design/audit.md 'Content issues found while auditing'",
    "done_when": "content/s7.md 7.2 no longer says Senegal 'trades under 3 agreements in force' while 7.2 and 7.3 say it does not yet trade under AfCFTA preferences. It says Senegal is party to 3 agreements in force and trades under the preferences of the two West African ones so far (or equivalent plain wording that matches the pending-clearance AfCFTA status). Any chart takeaway or note, takeaways.md row or home page reference built by analysis/s7 with the same 'trades under' count is fixed through the s7 scripts. analysis/s7/run_all.py byte-identical twice, analysis/s7/check_numbers.py 0 failed, check_content.py s7 and check_cited_numbers.py s7 show no new flags, find_internal_ids.py clean, validator passes",
    "status": "todo",
    "attempts": 0,
    "notes": "Added Nov 29 12:33 by the orchestrator (T5.4 fix round 3, the last round). Found by the D-AUDIT design audit: content/s7.md says 'Senegal trades under 3 agreements in force' counting the AfCFTA, and a few lines later says 'it does not yet trade under AfCFTA preferences (pending clearance)'. A claim checker would read this as a contradiction. Wording only, no number changes (the 3 stays). Edit only content/s7.md, analysis/s7/, charts/s7-* (through scripts) and reviews/. Do not edit content/home.md: if home has the same wording, report it in the progress file for the orchestrator. Keep G1.9 pending clearance notes. Keep page text plain: short sentences, no em dashes or semicolons, no internal ids. Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/F-20261129-4/. Keep a progress file at reviews/fix/F-20261129-4.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-4.md.",
}
assert "F-20261129-4" not in by_id
idx = next(i for i, t in enumerate(q["tasks"]) if t["id"] == "F-20261129-3")
q["tasks"].insert(idx + 1, new)

for tid in ("T5.1", "T5.2", "T5.3"):
    deps = by_id[tid]["depends_on"]
    if "F-20261129-4" not in deps:
        deps.append("F-20261129-4")

t = by_id["T5.4"]
t["notes"] = t["notes"].replace(
    "Fix tasks F-20261129-1 to -3.",
    "Fix tasks F-20261129-1 to -4 (-4 added Nov 29 12:33 from the design audit).",
    1,
)

t = by_id["F-20261125-10"]
t["done_when"] = (
    "brew install poppler done, scripts/t15_policy/build_blocs_facts.py rerun. Expected changes: in data/clean/policy_case_facts.csv the waemu_rules_of_origin row changes to 30 and two new rows appear (ecowas_aes_exit_bceao and waemu_treaty_in_force, 34 to 36 rows). "
    "In data/clean/policy_blocs.csv only the three ECOWAS former-member rows (Burkina Faso, Mali, Niger) change, to quote the BCEAO chronology. Nothing else changes. Cayden says so in inbox/"
)
t["notes"] = (
    "Nov 29 12:33: done_when updated because F-20261129-1 added two BCEAO chronology quotes to the builder (ECOWAS exit, PDF p.125, and WAEMU treaty in force, PDF p.77). If the builder stops on a new quote, run pdftotext -f 125 -l 125 data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf - and check the word 'quittent' appears once (steps in reviews/fix/F-20261129-1.md). "
    + t["notes"]
)

t = by_id["F-20261125-11"]
t["done_when"] = (
    "data/clean/policy_case_facts.csv has the 30% row from WTO TPR 2017 para 3.35 and the two new BCEAO chronology rows, data/clean/policy_blocs.csv has the three new ECOWAS quotes, and the MANIFEST rows for both files (sha, rows, notes, task) match. "
    "analysis/s7/run_all.py gives byte-identical output twice and its new BCEAO exit checks in agreements.py are active and pass, analysis/s9/run_all.py output unchanged or every change explained, check_numbers.py passes, validator passes"
)
t["notes"] = (
    "Nov 29 12:33: widened after F-20261129-1 (builder now also writes the ECOWAS exit and WAEMU treaty quotes, and agreements.py checks them once the clean files have them). Edit only the MANIFEST rows for policy_case_facts.csv and policy_blocs.csv (never run write_manifest.py). "
    + t["notes"]
)

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
for tid in ("D-AUDIT", "F-20261129-1", "F-20261129-2", "F-20261129-3", "F-20261129-4", "D-BUILD", "T5.1"):
    print(tid, by_id.get(tid, new)["status"] if tid in by_id else new["status"])
