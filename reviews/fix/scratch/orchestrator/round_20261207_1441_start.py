"""Orchestrator round Dec 7 14:41: process the inbox (12 decisions, AI-check takes round 2, Packet 2 done,
blocs builder note, overnight plan), add the new fix tasks and the provisional recheck chain, then launch
F-20261207-1, -2, -3 (agents) and F-20261207-7 (main)."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

BASH_RULES = (
    "Run Python with .venv/bin/python (relative path). Keep each Bash call to one simple command "
    "(no &&, ;, heredocs, shell variables or brace expansion). Put multi-step logic in a script under "
    "reviews/fix/scratch/<task id>/. Page and chart text: short plain sentences, no em dashes or semicolons, "
    "no internal ids (G1.x, D4, T2.x, F-..., E12) and no file paths in reader-facing text."
)
CHECKS = (
    "After editing, run the section's run_all.py twice (byte-identical output), check_numbers.py for the section "
    "if it has one, scripts/check_content.py, scripts/check_cited_numbers.py and scripts/find_internal_ids.py for "
    "the pages you touched, and python3 scripts/validate_charts.py. Report each result in the progress file."
)
PLAIN = (
    "Decision 10 (plain words everywhere): in every chart file you build (note, source names, axis labels, "
    "takeaway) and every page you edit, replace internal ids and file paths (for example config/product_groups.csv, "
    "data/clean/..., G1.9, D7) with plain words. Keep source URLs and the repo links the app already builds. "
)


def task(tid, title, agent, model, ref, done_when, notes, kind="agent", depends=None, not_before=None, wave="fix"):
    return {
        "id": tid, "title": title, "wave": wave, "kind": kind, "agent": agent, "model": model,
        "depends_on": depends or [], "not_before": not_before, "workflow_ref": ref,
        "done_when": done_when, "status": "todo", "attempts": 0, "notes": notes,
    }


new = [
    task(
        "F-20261207-1",
        "s9: restore the BCEAO LNG sentence and add Ghana as the Dutch disease comparison (decisions 3 and 6)",
        "case-study-lead", "fable",
        "inbox/processed/decisions-2026-12-01.md items 3, 6 and 10; DECISIONS.md D-final rows",
        "(a) The s9 sentence crediting BCEAO's March 2026 report with the first LNG shipment is back, quoting "
        "paragraph 112, PDF page 44 of the saved file, next to ANSD. (b) Section 9 has a Ghana Dutch disease "
        "comparison built only from data/clean files on approved sources (WDI, BACI, IMF, UNCTAD and so on): at "
        "least one new or extended s9 chart comparing Senegal with Ghana before and after oil started (for example "
        "fuel share of exports, manufacturing or agriculture share of GDP, real exchange rate, or the inflation gap), "
        "with Ghana's oil start taken from a saved approved file, never from memory, and a short paragraph in "
        "content/s9.md plus a takeaways line saying what Ghana's path suggests for Senegal and the limits. "
        "(c) Plain words in all s9 charts and the page. analysis/s9/run_all.py byte-identical twice, s9 checks "
        "pass, validator passes, check_content and check_cited_numbers clean for s9",
        "Added Dec 7 from Cayden's 12 decisions. Decision 3 reverses G3.1's sentence deletion: the deletion rested "
        "on a checker error (see reviews/ai-checks/F-20261129-5.md #1 and reviews/fix/F-20261129-5.md). Decision 6: "
        "Ghana is a default peer, so use files already in data/clean. If a series you need is not in data/clean, "
        "you may pull it only from an Approved source in SOURCES.md and add the raw file and a MANIFEST row "
        "(edit only your new rows, never run write_manifest.py). Skip complexity rank and remoteness. Do not touch "
        "s1, home or app/. Do not remove any pending_clearance tag. " + PLAIN + BASH_RULES + " " + CHECKS +
        " Keep a progress file at reviews/fix/F-20261207-1.md. If it already exists, resume from it. "
        "Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-1.md.",
    ),
    task(
        "F-20261207-2",
        "s7: rules of origin in 7.2, BCEAO as a second source for WAEMU's customs-union date (decisions 2 and 5)",
        "section-analyst", "opus",
        "inbox/processed/decisions-2026-12-01.md items 2, 5 and 10; DECISIONS.md D-final rows",
        "(a) 7.2 has a short rules-of-origin paragraph (why they matter in a free trade area versus a customs union, "
        "WAEMU's 30% community value added or change of four-digit heading rule from the WTO 2017 review para 3.35, "
        "and what that means for Senegal's regional trade), resting only on approved, cleared sources, with the "
        "number traced to the saved WTO file. Nothing rests on a pending-clearance source. (b) s7-integration-stages "
        "credits the BCEAO chronology (PDF page 86) as a second source for WAEMU's 1 January 2000 customs union, "
        "next to the WTO RTA database. (c) Plain words in all s7 charts and the page. analysis/s7/run_all.py "
        "byte-identical twice, s7 checks pass, validator passes, check_content and check_cited_numbers clean for s7",
        "Added Dec 7 from Cayden's 12 decisions. The page already gives the 30% rule in 7.3 and the data note. 7.2 "
        "should explain rules of origin for the agreements listed there, without repeating 7.3 word for word. "
        "data/clean/policy_case_facts.csv still says 40% because the blocs builder needs pdftotext and has not been "
        "rerun (F-20261125-10). Do not edit that file by hand and do not run the builder. Trace the 30% the same way "
        "s7-integration-stages already does. For the BCEAO date, the year comes from the table row on PDF page 86 "
        "(see reviews/fix/F-20261129-9.md for the layout). Do not touch other sections or app/. Do not remove any "
        "pending_clearance tag. " + PLAIN + BASH_RULES + " " + CHECKS +
        " Keep a progress file at reviews/fix/F-20261207-2.md. If it already exists, resume from it. "
        "Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-2.md.",
    ),
    task(
        "F-20261207-3",
        "s4: say hairpieces, short names on the page with official names in chart notes (decisions 8 and 9)",
        "section-analyst", "fable",
        "inbox/processed/decisions-2026-12-01.md items 8, 9 and 10; DECISIONS.md D-final rows",
        "(a) Section 4 page, takeaways and chart labels say hairpieces (not wigs) for HS 67 and its HS 4 heading, "
        "with the official HS name kept in the chart note. (b) The page and chart labels use short product names, "
        "with each official HS name kept in that chart's note. (c) Plain words in all s4 charts and the page "
        "(for example the config/product_groups.csv mentions). analysis/s4/run_all.py byte-identical twice, s4 "
        "checks pass, validator passes, check_content and check_cited_numbers clean for s4",
        "Added Dec 7 from Cayden's 12 decisions. Background: AI-CHECKS entry 2026-11-29 on the heading that is 98% "
        "synthetic hairpieces, and D13 (keep HS 67 in the top five). Short names already come from Senegal's largest "
        "six-digit line for HS 4 (see reviews/fix/F-20261129-7.md), so check each short name against the data and "
        "never cut a name at its first comma. Do not touch other sections, home or app/. " + PLAIN + BASH_RULES +
        " " + CHECKS + " Keep a progress file at reviews/fix/F-20261207-3.md. If it already exists, resume from it. "
        "Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-3.md.",
    ),
    task(
        "F-20261207-4",
        "s3: tighten the s3 bridge, plain words in s3 (decisions 1 and 10)",
        "section-analyst", "fable",
        "inbox/processed/decisions-2026-12-01.md items 1 and 10",
        "The gravity lead-in paragraph in content/s3.md names which partner patterns it means (for example "
        "'the partner patterns of 3.4 and 3.5', checked against the page's real headings) instead of 'these partner "
        "patterns'. Plain words in all s3 charts and the page. analysis/s3/run_all.py byte-identical twice, "
        "validator passes, check_content and check_cited_numbers clean for s3",
        "Added Dec 7 from Cayden's 12 decisions. The paragraph was moved above the data note by F-20261130-2 "
        "(reviews/fix/F-20261130-2.md). Change only its opening words plus any plain-words fixes. Do not touch other "
        "sections or app/. " + PLAIN + BASH_RULES + " " + CHECKS +
        " Keep a progress file at reviews/fix/F-20261207-4.md. If it already exists, resume from it. "
        "Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-4.md.",
    ),
    task(
        "F-20261207-5",
        "Plain words in s1, s2, s5, s6, gravity and home, and BCEAO back as an E12 source (decisions 3 and 10)",
        "section-analyst", "opus",
        "inbox/processed/decisions-2026-12-01.md items 3 and 10",
        "No chart file for s1, s2, s5, s6 or gravity, and no page among content/s1.md, s2.md, s5.md, s6.md, "
        "gravity.md and home.md, names a file path or internal id in reader-facing text (note, source name, axis "
        "label, takeaway, page prose). s1-timeline-events lists BCEAO's March 2026 report (para 112, PDF p.44) "
        "again among E12's sources, next to ANSD and BCEAO's 2024 report. Every touched section's run_all.py "
        "byte-identical twice, check_numbers pass, validator passes, check_content and check_cited_numbers clean, "
        "find_internal_ids 0",
        "Added Dec 7 from Cayden's 12 decisions. Background: run-log Nov 26 found 21 fields in 13 charts naming "
        "config/ files. s3, s4, s7 and s9 are handled by F-20261207-1 to -4, so do not touch them. The E12 source was "
        "dropped by G3.1 on the strength of the same checker error that decision 3 reverses. Change only what the "
        "decision needs: never change a number. Do not touch app/. Do not remove any pending_clearance tag. " + PLAIN +
        BASH_RULES + " " + CHECKS + " Keep a progress file at reviews/fix/F-20261207-5.md. If it already exists, "
        "resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-5.md.",
    ),
    task(
        "F-20261207-6",
        "Methods page in plain words (decision 10)",
        "app-builder", "opus",
        "inbox/processed/decisions-2026-12-01.md item 10",
        "The Methods page's prose names no internal ids (G1.x, D4, T2.x, F-..., E12) and describes files in plain "
        "words, keeping repo links as link targets. A data dictionary column that lists file names may stay, since "
        "naming the file is its job. The 'waiting for the professor' block and the pending banner stay as they are "
        "(F-20261129-13 removes them after Tue Dec 8). npm run build passes, render tests pass, validator passes",
        "Added Dec 7 from Cayden's 12 decisions. Edit only app/ and reviews/. Do not deploy: the queue redeploys "
        "after all fixes. Do not stop any process you did not start. " + BASH_RULES +
        " Keep a progress file at reviews/fix/F-20261207-6.md. If it already exists, resume from it. "
        "Log candidate AI-CHECKS in reviews/ai-checks/F-20261207-6.md.",
    ),
    task(
        "F-20261207-7",
        "Apply Our take round 2 to AI-CHECKS.md (25 entries and the Nov 28 update line)",
        "main", "opus",
        "inbox/processed/ai-checks-our-take-2.md",
        "AI-CHECKS.md has the 25 new entries in its template, newest at the bottom, each with Cayden's take word for "
        "word, the two wrong round-4 candidates told as 'the checker said X, and that was wrong', and the Dec 7 update "
        "line under the 2026-11-28 entry. No earlier entry changed. npm run build passes and the Prompt Log page data "
        "includes the new entries",
        "Added Dec 7. Orchestrator does this itself.",
        kind="main",
    ),
    task(
        "DEPLOY-1207",
        "Redeploy the live site after the Dec 7 decision fixes",
        "main", "opus",
        "inbox/processed/overnight-2026-12-07.md item 6",
        "vercel deploy --prod --yes succeeded from the repo root, https://ec391-senegal-app.vercel.app answers, and "
        "the deployed build includes the Dec 7 fixes (check one changed string from s4 or s9)",
        "Added Dec 7. Cayden asked for this in the overnight note. If the Vercel CLI asks for a login, set "
        "needs_human and tell Cayden.",
        kind="main", wave="6",
        depends=["F-20261207-1", "F-20261207-2", "F-20261207-3", "F-20261207-4", "F-20261207-5",
                 "F-20261207-6", "F-20261207-7"],
    ),
]

pre_notes = (
    "Added Dec 7 (overnight note item 3). PROVISIONAL full recheck of the current site, called T6.3-pre. "
    "Checkers get NO build history: give only the task text from WORKFLOW.md (the matching T5 task) and where the "
    "site is (repo root, content/, charts/, app/, and https://ec391-senegal-app.vercel.app). Write only under "
    "reviews/. Run only alongside the other two checkers, never with builders. Pending-clearance tags are expected "
    "until Tue Dec 8 and are not a defect. Report to reviews/wave6/<task id>.md."
)
new += [
    task("T6.3-pre-1", "Provisional recheck: number verifier", "number-verifier", "opus", "WORKFLOW.md T5.1",
         "reviews/wave6/T6.3-pre-1.md lists every mismatch, or none", pre_notes, wave="6", depends=["DEPLOY-1207"]),
    task("T6.3-pre-2", "Provisional recheck: claim checker", "claim-checker", "fable", "WORKFLOW.md T5.2",
         "reviews/wave6/T6.3-pre-2.md lists every failed claim, or none", pre_notes, wave="6", depends=["DEPLOY-1207"]),
    task("T6.3-pre-3", "Provisional recheck: Ramondo grader", "ramondo-grader", "fable", "WORKFLOW.md T5.3",
         "reviews/wave6/T6.3-pre-3.md gives a grade and the top fixes", pre_notes, wave="6", depends=["DEPLOY-1207"]),
    task("T6.3-pre-fix", "Provisional recheck: turn findings into fix tasks", "main", "opus",
         "inbox/processed/overnight-2026-12-07.md item 3; ORCHESTRATOR.md T5.4 rules",
         "Every mismatch, failed claim and grader fix from T6.3-pre-1 to -3 is a fix task (F-YYYYMMDD-n) or is "
         "explained in the run log. A redeploy task (main) is added that depends on those fixes, and P3-DRAFT "
         "depends on it",
         "Added Dec 7. One pass only: Tuesday's T6.3 is the real recheck. Copy checker AI-check candidates into "
         "reviews/ai-checks/T6.3-pre-n.md.",
         kind="main", wave="6", depends=["T6.3-pre-1", "T6.3-pre-2", "T6.3-pre-3"]),
    task("P3-DRAFT", "Draft Packet 3 (final sign-off), marked DRAFT", "packet-builder", "opus",
         "WORKFLOW.md Phase 6 P3; inbox/processed/overnight-2026-12-07.md item 5",
         "approvals/Packet-3 message and PDF exist, both marked DRAFT, reply-by Thu Dec 10 12pm ET, built from "
         "tonight's state. Nothing sent",
         "Added Dec 7. Draft only: P3-BUILD rebuilds it after T6.3 on Tue Dec 8. Never send anything. Keep a "
         "progress file at reviews/wave6/P3-DRAFT.md. If it already exists, resume from it.",
         wave="6", depends=["T6.3-pre-fix"]),
    task("T7-DRAFT", "Draft the submission bundle, marked DRAFT", "main", "opus",
         "WORKFLOW.md T7; inbox/processed/overnight-2026-12-07.md item 5",
         "submission/ holds a DRAFT bundle from tonight's state with a checklist of every RUBRIC-CHECKLIST row. "
         "No freeze, no v1.0 tag, no upload",
         "Added Dec 7. Draft only: T7 rebuilds it Thu Dec 10 after the freeze.",
         kind="main", wave="7", depends=["P3-DRAFT"]),
]

for t in new:
    assert t["id"] not in by_id, t["id"]
    q["tasks"].append(t)

# T6.3 waits for the Dec 7 fixes too
t63 = by_id["T6.3"]
for d in ["F-20261207-1", "F-20261207-2", "F-20261207-3", "F-20261207-4", "F-20261207-5", "F-20261207-6",
          "F-20261207-7"]:
    if d not in t63["depends_on"]:
        t63["depends_on"].append(d)
by_id["P3-BUILD"]["notes"] = ("DEC 7: start from the P3-DRAFT packet if it exists and update it to the post-T6.3 "
                              "state. " + by_id["P3-BUILD"]["notes"])

# Blocs builder note (inbox/blocs-builder.md)
b = by_id["F-20261125-10"]
b["notes"] = ("Dec 7 (Cayden): not run because Homebrew is not installed on this Mac, so brew install poppler "
              "cannot run. Cayden chose to leave it waiting. To do it: install Homebrew from https://brew.sh in his "
              "own Terminal (it asks for his Mac password), then the 7 steps in NEEDS-YOU. The site already shows "
              "30%. Only the clean fact row in data/clean/policy_case_facts.csv still says 40%. " + b["notes"])

# Launch this round
for tid in ["F-20261207-1", "F-20261207-2", "F-20261207-3", "F-20261207-7"]:
    t = next(x for x in q["tasks"] if x["id"] == tid)
    t["status"] = "running"
    t["attempts"] += 1

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"].startswith(("F-202612", "DEPLOY", "T6.3-pre", "P3-D", "T7-D"))])
