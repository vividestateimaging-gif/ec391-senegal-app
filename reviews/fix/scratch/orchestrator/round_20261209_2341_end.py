"""Orchestrator round Dec 9 23:41, end of round (Dec 10 ~01:00).
Step 5: T6.3 checkers finished. T5.1: 1,079 match, 1 mismatch (s4-rca-shift-hs4 '8 rose / 13 fell',
10 and 16 by the stated thresholds), 7 flags. T5.2: 90 of 94 supported, 0 wrong, 0 unsupported,
4 caveats. T5.3 (12:38 run): 92/100. Cayden's T6.3 note: this is the ONLY full recheck, fix only
blockers and wrong numbers or claims, log cosmetic items in NEEDS-YOU. So T6.3 is done, with two
targeted fix tasks (the wrong number, and the G3.4 footnote missing on s9-what-to-watch) and a
redeploy, all ahead of P3-BUILD.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))
tasks = q["tasks"]
ids = [t["id"] for t in tasks]

COMMON = ("Write only in the files of this section (analysis/<section>/, charts/<section>-*.json, content/<section>.md, "
          "analysis/<section>/takeaways.md) and reviews/fix/. Plain words, no em dashes or semicolons, no internal ids "
          "in site text (DF10). Keep a progress file at reviews/fix/<task id>.md. If it already exists, resume from it. "
          "Log any AI mistake found as a candidate in reviews/ai-checks/<task id>.md.")

new = [
    {
        "id": "F-20261210-1",
        "title": "s4: fix the '8 rose by a quarter, 13 fell by a fifth' counts on s4-rca-shift-hs4 (T6.3 number mismatch)",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "fable",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/verify-report.md (T6.3 part T5.1, mismatch on s4-rca-shift-hs4) and reviews/ai-checks/T6.3-T5.1.md",
        "done_when": ("The s4-rca-shift-hs4 takeaway and the matching sentence in content/s4.md (about line 43) and "
                      "analysis/s4/takeaways.md are true as written: the counts are computed in analysis/s4 code from the "
                      "thresholds the sentence states (the number verifier gets 10 rose by a quarter or more and 16 fell by "
                      "a fifth or more of the 29), not taken from the Rising and Falling labels. If the sentence is meant to "
                      "count labels instead, it says so in plain words. Same sentence everywhere it appears. "
                      "analysis/s4/run_all.py byte-identical twice, s4 checks pass, validator passes, check_content and "
                      "check_cited_numbers clean for s4"),
        "status": "todo", "attempts": 0,
        "notes": "Added Dec 10 by the orchestrator from the T6.3 recheck (the only wrong number it found). " + COMMON,
    },
    {
        "id": "F-20261210-2",
        "title": "s9: add the own-GDP footnote to s9-what-to-watch (G3.4, T6.3 flag)",
        "wave": "fix", "kind": "agent", "agent": "case-study-lead", "model": "fable",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/verify-report.md (T6.3 part T5.1 flags) and DECISIONS.md G3.4 and D2",
        "done_when": ("s9-what-to-watch's note says, in the same plain words the other section 9 charts use, that its "
                      "IMF and World Bank '% of GDP' figures use each source's own GDP (G3.4, footnoted on every s9 chart). "
                      "No number changes. Every other s9 chart that repeats a '% of GDP' figure already has the footnote "
                      "(check them all and add it where missing). analysis/s9/run_all.py byte-identical twice, s9 checks "
                      "pass, validator passes, check_content and check_cited_numbers clean for s9"),
        "status": "todo", "attempts": 0,
        "notes": "Added Dec 10 by the orchestrator from the T6.3 recheck. Leave the 'debt near 128%' year/unit flag alone unless the fix is one or two words in the same chart (it is logged for Cayden). " + COMMON,
    },
    {
        "id": "DEPLOY-1210",
        "title": "Redeploy the live site after the T6.3 fixes",
        "wave": "6", "kind": "main", "agent": "main", "model": "opus",
        "depends_on": ["F-20261210-1", "F-20261210-2"], "not_before": None,
        "workflow_ref": "queue/ORCHESTRATOR.md Step 4.4 (the deploy)",
        "done_when": ("cd app && npm run build passes, vercel deploy --prod --yes succeeded from the repo root, "
                      "https://ec391-senegal-app.vercel.app answers, the live bundle matches the local build, and the live "
                      "s4 and s9 data carry the two fixes"),
        "status": "todo", "attempts": 0,
        "notes": "Added Dec 10 by the orchestrator. If the Vercel CLI asks for a login, set needs_human and tell Cayden.",
    },
]

# insert the new tasks just before P3-BUILD so file order runs them first
pos = ids.index("P3-BUILD")
for t in reversed(new):
    if t["id"] not in ids:
        tasks.insert(pos, t)

for t in tasks:
    if t["id"] == "T6.3":
        t["status"] = "done"
        t["notes"] = (
            "Dec 10 ~01:00 (round started Dec 9 23:41): done. Checkers finished against app/dist (= live bundle "
            "index-BrkG8s56.js). T5.1 (reviews/verify-report.md): 1,088 checks, 1,079 match, 1 mismatch "
            "(s4-rca-shift-hs4 '8 rose / 13 fell', 10 and 16 by the stated thresholds), 0 untraceable, 1 not re-derived "
            "(HDI online check needs a browser), 7 flags, citations 661 of 664 exact (3 template URLs). T5.2 "
            "(reviews/claims-report.md): 94 claims, 90 supported, 0 wrong, 0 unsupported, 0 unlabeled exceptions, "
            "0 pending wording, 4 caveats. T5.3 (reviews/grade-report.md, 12:38 run): 92/100 on the visible 80%. "
            "Per Cayden's note below (only full recheck, fix only wrong numbers or claims, cosmetic to NEEDS-YOU) the "
            "wrong number goes to F-20261210-1 and the G3.4 footnote miss to F-20261210-2, then DEPLOY-1210, all ahead "
            "of P3-BUILD. Flags and caveats are in NEEDS-YOU. Guard: no checker change outside reviews/. "
        ) + t["notes"]
    if t["id"] == "P3-BUILD":
        for d in ("F-20261210-1", "F-20261210-2", "DEPLOY-1210"):
            if d not in t["depends_on"]:
                t["depends_on"].append(d)
        t["notes"] = ("Dec 10: now also waits for F-20261210-1, F-20261210-2 and DEPLOY-1210 (T6.3 fixes). Packet 3 "
                      "should say what T6.3 found and what changed. ") + t["notes"]

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("saved;", [t["id"] + ":" + t["status"] for t in tasks if t["status"] not in ("done", "skipped")])
