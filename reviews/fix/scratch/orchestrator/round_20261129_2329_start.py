"""Queue updates for the Nov 29 23:29 round: Gate 3 fix tasks, inbox, launch marks."""
import json
from pathlib import Path

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
QP = ROOT / "queue" / "queue.json"
q = json.loads(QP.read_text())
tasks = q["tasks"]
by_id = {t["id"]: t for t in tasks}

COMMON = (
    " Keep page text plain: short sentences, no em dashes or semicolons, no internal ids (G1.x, T1.x, F-...). "
    "Keep every existing pending-clearance tag (G3.13 removes them later, not this task). "
    "Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell "
    "variables or brace expansion), put multi-step logic in a script under reviews/fix/scratch/{id}/. "
    "Rebuild charts only through the section scripts, never by hand. Section run_all twice byte-identical, "
    "the section's check_numbers.py 0 failed, check_content.py, check_cited_numbers.py and find_internal_ids.py "
    "show no new flags, and python3 scripts/validate_charts.py passes. "
    "Keep a progress file at reviews/fix/{id}.md. If it already exists, resume from it. "
    "Log candidate AI-CHECKS in reviews/ai-checks/{id}.md."
)

NEW = [
    dict(
        id="F-20261129-5",
        title="Gate 3 (s9 and s1 E12): LNG sources, 'close to', IMF series name, watch table, shorter notes",
        agent="case-study-lead", model="fable", depends_on=[],
        workflow_ref="reviews/gate3-questions.md items 1, 2, 5, 11, 17 (watch table), 18 (s9 notes); reviews/claims-report.md failed claims 1 and 2; reviews/verify-report.md F2, F8; reviews/grade-report.md fix 5 and 'Small fixes'",
        done_when=(
            "(1) content/s9.md no longer credits the BCEAO March 2026 report with the first LNG shipment (the sentence is deleted). "
            "(2) s1-timeline-events E12 lists ANSD and BCEAO's 2024 report as sources, the BCEAO March 2026 report is gone from E12, "
            "and the World Bank June 2024 update is cited only for the expectation, or dropped. Changed through scripts/t16_profile_data.py "
            "or analysis/s1 (whichever builds E12) with data/clean/t16_timeline_events.csv and its MANIFEST row updated. "
            "(3) s9-fiscal-balance note says the WEO deficit is 'close to' the IMF staff figures, not 'matching'. "
            "(4) s9-debt names the IMF series (IMF analytical group 'Sub-Saharan Africa', not the WEO region). "
            "(5) In content/s9.md the what-to-watch chart sits right after the verdict paragraph. "
            "(6) Notes on s9-fiscal-balance, s9-rer-under-peg and s9-growth-split are under 1,500 characters and the s9-oil-destinations takeaway under 600, with no fact lost (move detail to the page or the takeaways file if needed). "
            "No number changes. analysis/s9 and analysis/s1 run_all byte-identical twice, both check_numbers.py 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.1, G3.2, G3.5, G3.11, G3.17, G3.18). Priority 1. "
            "Edit only content/s9.md, analysis/s9/, charts/s9-*, the E12 builder (scripts/t16_profile_data.py or analysis/s1/), "
            "data/clean/t16_timeline_events.csv, its MANIFEST row (edit the row, never run write_manifest.py), charts/s1-timeline-events.json "
            "and s1-income-timeline only if E12 sources show there, and reviews/. Do not edit content/home.md or app/."
        ),
    ),
    dict(
        id="F-20261129-6",
        title="Gate 3 (gravity and s5): DESTA dates Mauritania's exit, CI sentence, shorter note, years in s5 text",
        agent="section-analyst", model="fable", depends_on=[],
        workflow_ref="reviews/gate3-questions.md items 3, 10 (s5 part), 18 (gravity); reviews/claims-report.md failed claim 1b; reviews/verify-report.md F7; reviews/grade-report.md 'Small fixes'",
        done_when=(
            "(1) content/gravity.md and the gravity-coefficients note (plus takeaways.md and dummies.json wording) say DESTA's list of treaties records "
            "Mauritania's withdrawal from ECOWAS in 2000, so it is not an ECOWAS partner in the 2003 to 2024 sample, quoting the saved DESTA file "
            "and row, and no longer say no saved source dates it. No coefficient changes. "
            "(2) gravity-peer-distance-elasticity no longer says confidence intervals are in each bar's label (and its unused label fields are gone if they cause the console warning). "
            "(3) The gravity-coefficients note is under 1,500 characters with no fact lost. "
            "(4) content/s5.md gives the year (2022) for 'Where Senegal's forward value goes' (2.12%, 1.65%, 1.58%) and Cote d'Ivoire's forwardness 0.22, "
            "and the year (2023, Penn World Table) for 'human capital ranks 134 of 144'. "
            "analysis/gravity and analysis/s5 run_all byte-identical twice, check_numbers 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.3, G3.10, G3.18). Priority 1. "
            "Edit only content/gravity.md, content/s5.md, analysis/gravity/, analysis/s5/, charts/gravity-*, charts/s5-* and reviews/. "
            "Do not edit content/home.md or app/. The AI-CHECKS.md entry for the earlier Mauritania error already points to this task."
        ),
    ),
    dict(
        id="F-20261129-7",
        title="Gate 3 (s4): true values in the RCA heatmap, RCA at HS 4, years in s4 text, shorter note and takeaway",
        agent="section-analyst", model="fable", depends_on=[],
        workflow_ref="reviews/gate3-questions.md items 15 (heatmap data), 16, 10 (s4 part), 18 (s4); reviews/grade-report.md fixes 3a and 4 and 'Small fixes'; reviews/verify-report.md F7",
        done_when=(
            "(1) charts/s4-rca-heatmap.json carries the true RCA for every cell and frame (for example a data.text matrix and matching text frames, rounded for display), "
            "with z still capped at 5 for colour, the schema and validator updated if needed, and the note no longer says cells showing 5 mean 5 or more. "
            "Write in the progress file exactly which field holds the true values, for the app task that follows. "
            "(2) New charts s4-top5-rca-hs4 and s4-rca-shift-hs4 (Problem Set 1 top five and the 2013 to 2023 shift at HS 4, from data/clean BACI HS6 or HS4, "
            "names from data/clean/hs_names.csv with the section 3 naming rule), wired into content/s4.md 4.1 and 4.2 with [[chart:...]] tokens. "
            "The chapter heatmap stays for the peer comparison, and the page says why HS 4 is the industry level. Takeaways.md rows 4.1 and 4.2 updated. "
            "(3) content/s4.md gives the year (2023) for the abundance ratios 4.5 (labour) and 0.84 (capital). "
            "(4) The s4-labour-rca-lpi note is under 1,500 characters and the s4-chapter-detail takeaway under 600, no fact lost. "
            "analysis/s4 run_all byte-identical twice, check_numbers and verify_outputs 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.10, G3.15, G3.16, G3.18). Priority 2 (heatmap). "
            "Edit only content/s4.md, analysis/s4/, charts/s4-*, charts/SCHEMA.md and scripts/validate_charts.py (only if a new optional field needs to be allowed) and reviews/. "
            "Do not edit app/ (F-20261129-11 makes the app print the true values) or content/home.md (report any home sentence that needs a change in the progress file)."
        ),
    ),
    dict(
        id="F-20261129-8",
        title="Gate 3 (s6): Sudan code 736, Ghana 2024 value, UK row page label, shorter note, one legend entry per country",
        agent="section-analyst", model="opus", depends_on=[],
        workflow_ref="reviews/gate3-questions.md items 8, 9, 12 (UK row), 18 (s6); reviews/verify-report.md F5, F6; reviews/claims-report.md section 3; reviews/grade-report.md 'Small fixes'",
        done_when=(
            "(1) The UNCTAD FDI cleaner maps economy code 736 'Sudan (...2011)' to SDN, the affected data/clean file and its MANIFEST row (sha, rows) are updated, "
            "and s6-inflows-gdp's Sub-Saharan line includes Sudan for 2003 to 2011. Any ratio quoted in text that moves is updated, and the 2015 to 2024 headline (1.9%) is confirmed. "
            "(2) s6-debt-share-stock cites Ghana's 2024 value, not 2025, and the title window matches what is plotted. "
            "(3) The s6-rank-exclusions UK row page label says PDF p.30. "
            "(4) The s6-flows-by-sector note is under 1,500 characters, no fact lost. "
            "(5) The FDI inflow charts show one legend entry per country (the 2025 preliminary point does not add a second entry), done in the chart file if the schema allows it, "
            "otherwise the progress file says exactly what the app must do. "
            "analysis/s6 run_all byte-identical twice, check_numbers 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.8, G3.9, G3.12, G3.18). "
            "D2 was widened at Gate 3 (G3.4), so the IMF 3.3% net FDI line stays as it is. "
            "Edit only content/s6.md, analysis/s6/, charts/s6-*, the UNCTAD FDI cleaner under scripts/, the data/clean file it writes and its MANIFEST row (edit the row, never run write_manifest.py), and reviews/. "
            "Do not edit content/home.md or app/ (report any home number that moves in the progress file)."
        ),
    ),
    dict(
        id="F-20261129-9",
        title="Gate 3 (s2 and s7): B-READY topic sources, WTO credit for WAEMU's date, 7.7 wording, shorter SEZ note",
        agent="section-analyst", model="opus", depends_on=[],
        workflow_ref="reviews/gate3-questions.md items 6, 7, 12 (s7 7.7), 18 (s7-sez-regime); reviews/verify-report.md F3, F4; reviews/claims-report.md section 3 and row 97",
        done_when=(
            "(1) s2-bready-topics lists sources for all nine IC.BRE.* topic series it shows. "
            "(2) s7-integration-stages credits WAEMU's customs-union date (1 Jan 2000) to the WTO RTA database, and if the BCEAO is still cited it is only for the member list "
            "(the BCEAO chronology's planned 1 Jan 1998 start may be added as history). Building the bloc dates from data/clean is skipped. "
            "(3) content/s7.md 7.7 and s7-restrictions say goods from the three countries keep ECOWAS free-trade treatment 'until ECOWAS settles the terms of its future relationship with them' (or equivalent), not 'until further notice'. "
            "(4) The s7-sez-regime note is under 1,500 characters, no fact lost. "
            "analysis/s2 and analysis/s7 run_all byte-identical twice, check_numbers 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.6, G3.7, G3.12, G3.18). "
            "Edit only content/s2.md, content/s7.md, analysis/s2/, analysis/s7/, charts/s2-*, charts/s7-*, config/peers.json (source wording only) and reviews/. "
            "Do not edit content/home.md or app/."
        ),
    ),
    dict(
        id="F-20261129-10",
        title="Gate 3 (home): years on the ECOWAS and abundance figures, oil and gas start wording",
        agent="research-writer", model="opus", depends_on=["F-20261129-5", "F-20261129-7", "F-20261129-8"],
        workflow_ref="reviews/gate3-questions.md items 10 (home), 12 (home caveat); reviews/verify-report.md F7; reviews/claims-report.md section 3 and row 31",
        done_when=(
            "content/home.md says the ECOWAS 0.5% of partner GDP and 33% of exports are 2024 figures, the abundance ratios 4.5 and 0.84 are 2023, "
            "and 'began producing oil and gas in 2024' becomes 'first oil in June 2024, first gas at the very end of 2024 and LNG exports from 2025' (or equivalent with the same facts). "
            "Every home number still matches its cited chart after F-20261129-5, -7 and -8 (read their progress files for anything they flagged for home). "
            "check_content.py and check_cited_numbers.py on home show no new flags, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.10, G3.12). Runs after the s4, s6 and s9 fixes so home picks up their changes. "
            "Edit only content/home.md and reviews/. Keep the pending-clearance banner and lines (G3.13 removes them later). "
            "Plain text, no em dashes or semicolons, no internal ids. Run Python with .venv/bin/python. Keep each Bash call to one simple command. "
            "Keep a progress file at reviews/fix/F-20261129-10.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-10.md."
        ),
    ),
    dict(
        id="F-20261129-11",
        title="Gate 3 (app): heatmap true values, radar label, footnote first line, fold data notes, Methods host list, FDI legend",
        agent="app-builder", model="opus", depends_on=["F-20261129-7", "F-20261129-8"],
        workflow_ref="reviews/gate3-questions.md items 15, 17 (fold), 12 (Methods host list), 18 (FDI legend if the chart files could not do it), 14 (Prompt Log shows AI-CHECKS.md); reviews/grade-report.md fixes 2, 3 and 5; reviews/claims-report.md row 140",
        done_when=(
            "(a) The RCA heatmap prints the true RCA in each cell (from the field F-20261129-7 added, see reviews/fix/F-20261129-7.md) and keeps the capped z for colour, on laptop and in the phone layout as now. "
            "(b) The WGI radar's bottom axis label is not clipped at laptop width (1280 and 1440 px). "
            "(c) The first sentence of each chart note shows under the takeaway without a click, and the full note stays in the fold. "
            "(d) Each page's 'A note on the data' block is folded (closed by default, clearly labelled, keyboard accessible). "
            "(e) The Methods data-dictionary host list in app/src/pages/methods/manifest.ts mirrors SOURCES.md's approved hosts (no all of un.org, no upenn.edu). "
            "(f) If reviews/fix/F-20261129-8.md says the FDI legend needs an app change, the FDI inflow charts show one legend entry per country. "
            "(g) The Prompt Log page shows the AI-CHECKS.md entries (no 'No entries yet'). "
            "npm run build passes, the render tests pass, no new console warnings, validator passes. Screenshots or a render check of the heatmap, radar and one folded note in reviews/fix/F-20261129-11.md"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answers (DECISIONS.md G3.14, G3.15, G3.17, G3.18, G3.12). Do not deploy: Cayden redeploys with vercel deploy --prod --yes. "
            "Edit only app/ and reviews/. Do not edit content/, charts/ or analysis/ (report anything needed there in the progress file). "
            "Run Python with .venv/bin/python. Keep each Bash call to one simple command (no &&, ;, heredocs, shell variables or brace expansion). "
            "Keep a progress file at reviews/fix/F-20261129-11.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-11.md."
        ),
    ),
    dict(
        id="F-20261129-12",
        title="Clearances final (G3.13): remove pending-clearance tags and lines from content and charts",
        agent="section-analyst", model="opus",
        depends_on=["F-20261129-5", "F-20261129-6", "F-20261129-7", "F-20261129-8", "F-20261129-9", "F-20261129-10", "F-20261129-11"],
        not_before="2026-12-03",
        workflow_ref="DECISIONS.md G3.13; reviews/grade-report.md fix 1 (the list of files); SOURCES.md fallbacks; DECISIONS.md G1.6, G1.8, G1.9",
        done_when=(
            "Only if no Ramondo answer was processed by the time this runs (check inbox/processed/ for a Ramondo reply and DECISIONS.md for a Ramondo section). "
            "The orchestrator first marks G1.6, G1.8 and G1.9 final in DECISIONS.md. Then: every 'pending_clearance' field is gone from charts/ (through the section scripts), "
            "every '(pending clearance)' phrase is gone from content/ and analysis/*/takeaways.md, facts that rest only on an uncleared source use the approved fallback named in DECISIONS.md "
            "or are cut (for example the AU sentence in s7 7.2 if official texts stay uncleared), and each affected page states the final choice in one plain footnote "
            "(capital-to-capital distances, both poverty lines, the official texts used for dates only or dropped). Every section's run_all byte-identical twice, check_numbers 0 failed, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29 from Cayden's Gate 3 answer 13: he asks Ramondo at office hours on Tue Dec 1. If there is no answer by Wed Dec 2 at 6pm, the fallbacks become final. "
            "If her answer arrives first, the orchestrator applies it as a Ramondo reply and rewrites or skips this task. "
            "Edit content/, analysis/, charts/ (through scripts) and reviews/. Do not edit app/ (F-20261129-13 removes the banner and the Methods block). "
            "Run Python with .venv/bin/python. Keep each Bash call to one simple command. Keep a progress file at reviews/fix/F-20261129-12.md. If it already exists, resume from it. "
            "Log candidate AI-CHECKS in reviews/ai-checks/F-20261129-12.md."
        ),
    ),
    dict(
        id="F-20261129-13",
        title="Clearances final (G3.13): remove the pending banner and the Methods 'waiting for the professor' block",
        agent="app-builder", model="opus", depends_on=["F-20261129-12"],
        workflow_ref="DECISIONS.md G3.13; reviews/grade-report.md fix 1",
        done_when=(
            "No page shows a pending-clearance banner or the 'Waiting for the professor' block (app/src/components/PendingBanner.tsx and the Methods page), "
            "and the Methods page states the final source choices in plain words. npm run build passes, render tests pass, validator passes"
        ),
        notes=(
            "Added Nov 29 23:29. Runs only after F-20261129-12. Do not deploy: Cayden redeploys. Edit only app/ and reviews/. "
            "Keep each Bash call to one simple command. Keep a progress file at reviews/fix/F-20261129-13.md. If it already exists, resume from it."
        ),
    ),
]

for n in NEW:
    if n["id"] in by_id:
        continue
    tid = n["id"]
    notes = n["notes"]
    if n["agent"] in ("case-study-lead", "section-analyst"):
        notes = notes + COMMON.format(id=tid)
    t = {
        "id": tid,
        "title": n["title"],
        "wave": "fix",
        "kind": "agent",
        "agent": n["agent"],
        "model": n["model"],
        "depends_on": n["depends_on"],
        "not_before": n.get("not_before"),
        "workflow_ref": n["workflow_ref"],
        "done_when": n["done_when"],
        "status": "todo",
        "attempts": 0,
        "notes": notes,
    }
    tasks.append(t)
    by_id[tid] = t

# T6.3 waits for every Gate 3 fix task.
t63 = by_id["T6.3"]
for n in NEW:
    if n["id"] not in t63["depends_on"]:
        t63["depends_on"].append(n["id"])
t63["notes"] = t63["notes"].rstrip() + " Nov 29 23:29: now depends on the Gate 3 fix tasks F-20261129-5 to -13."

# done.md: Packet 2 approved to send, not yet sent.
p2 = by_id["P2-SEND"]
p2["notes"] = (
    "Nov 29 23:29: Cayden approved Packet 2 (inbox/processed/done.md, 23:18). The PDF was rebuilt the same night with the new Packet 3 dates "
    "(Thu Dec 3, reply by Fri Dec 4). Send Mon Nov 30 in the group chat: attach approvals/Packet-2-Senegal-App-Review.pdf and paste the message in "
    "approvals/APPROVALS.md A5. Then drop an inbox note saying \"sent Packet 2\" with the date, and paste replies into inbox/group-packet2.md. "
) + p2["notes"]

# Launch marks for this round.
LAUNCH = ["F-20261129-5", "F-20261129-6", "F-20261129-7"]
for tid in LAUNCH:
    by_id[tid]["status"] = "running"
    by_id[tid]["attempts"] += 1

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False))
print("tasks:", len(tasks))
for tid in [n["id"] for n in NEW]:
    t = by_id[tid]
    print(tid, t["status"], t["attempts"], t["depends_on"], t["not_before"])
