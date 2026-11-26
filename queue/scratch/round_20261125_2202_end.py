"""Orchestrator queue update for the Nov 25 22:02 round (F-20261125-16 and -17 results, new fix tasks -18 and -19)."""
import json

P = "queue/queue.json"
q = json.load(open(P))
T = {t["id"]: t for t in q["tasks"]}

T["F-20261125-16"]["status"] = "done"
T["F-20261125-16"]["notes"] = (
    "Done Wed Nov 25 (attempt 2, resumed). A grouped bar of exactly 0 (vertical or horizontal) gets a small '0' label at "
    "its base. Stacked bars name their zeros in the key under the chart (s9-monthly-ramp: LNG is 0 in Jan to Apr 2025). "
    "Null still draws nothing. Line zeros stay points at zero. Extra fix: a line value with a gap on each side drew "
    "nothing (France, UK, Australia, Not specified 2014 in s6-stock-source-trend, CIV 2003 in s6-outward-stock-gdp), now "
    "gets a dot. Agent: figure dump before and after, 278 of 296 chart views identical, the 18 changed are the 9 intended "
    "charts. render test 465/465 (4 zero fixtures, 46 new checks), one old check narrowed to the default-visible series "
    "after the 18:34 s6 '2025 preliminary' series. Orchestrator checks: validator 143/143, npm run build passes, "
    "find_internal_ids clean, changes only under app/ and reviews/. Open: s6-stock-by-source note still says a zero "
    "shows no bar (F-20261125-18), phone axis title cut off on horizontal bars (F-20261125-19, was already so), phone "
    "'0' labels on s6-greenfield-ma overlap by about 1.6 px (left as is). Needs a redeploy to show live. 2 AI-CHECK "
    "candidates in reviews/ai-checks/F-20261125-16.md. EARLIER NOTES: " + T["F-20261125-16"]["notes"]
)

T["F-20261125-17"]["status"] = "done"
T["F-20261125-17"]["notes"] = (
    "Done Wed Nov 25 (attempt 2, resumed). The fix was already in HEAD (04961f6, F-20261125-2 goal line 'Draw 0.0% fuel "
    "shares as zeros in s4-fuel-share (item 10)'), so this was verification plus the second-way check. Cause: BACI lists "
    "only positive flows, the old rca.py built the fuel series from HS 27 rows, so no row became NaN. "
    "verify_outputs.py now re-derives all 374 points, the 9 zeros and the gaps from data/clean without rca.py "
    "(section 4 has no check_numbers.py, the notes allowed this). 0 true gaps exist. Negative tests 17 of 17. No chart, "
    "result, takeaway or page file changed. run_all byte-identical twice and equal to HEAD. Orchestrator checks: "
    "verify_outputs.py passes (9 zeros listed), validator 143/143, only analysis/s4/verify_outputs.py changed outside "
    "reviews/. Agent: check_content s4 clean, check_cited_numbers s4/s3/s5 0 misses. 2 AI-CHECK candidates in "
    "reviews/ai-checks/F-20261125-17.md (queued as open though already fixed, attempt 1 claimed a file it had not "
    "written). EARLIER NOTES: " + T["F-20261125-17"]["notes"]
)

new = [
    {
        "id": "F-20261125-18",
        "title": "Section 6: s6-stock-by-source note says a zero shows no bar (the site now shows '0')",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-16.md (final report, item 4)",
        "done_when": (
            "the s6-stock-by-source note no longer says a zero shows no bar and says in plain words that a reported zero "
            "shows as '0' and a gap means not listed, analysis/s6/sources.py and check_numbers.py agree with it, no other "
            "s6 note, takeaway or content/s6.md line says a zero is invisible, analysis/s6/run_all.py byte-identical "
            "twice, s6 check_numbers 0 failed, check_content.py s6 and check_cited_numbers.py s6 pass, "
            "find_internal_ids.py clean, validator passes"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 22:30 by the orchestrator from F-20261125-16: the app now labels a grouped bar of exactly 0 "
            "with '0' at its base (stacked bars name zeros in the key), so the note text 'A figure of zero shows no bar "
            "either' (analysis/s6/sources.py line 299, checked in analysis/s6/check_numbers.py line 243) is now wrong on "
            "screen. Change the wording only, no number changes. Also search s6 notes, takeaways and content/s6.md for "
            "any other line that says a zero is invisible. Do not edit app/, scripts/, data/ or other sections. "
            "F-20261125-19 (app-builder) may run in the same round. Keep a progress file at reviews/fix/F-20261125-18.md. "
            "Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-18.md."
        ),
    },
    {
        "id": "F-20261125-19",
        "title": "App: value-axis title of horizontal bar charts cut off on phones",
        "wave": "fix", "kind": "agent", "agent": "app-builder", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "reviews/fix/F-20261125-16.md (final report, item 3)",
        "done_when": (
            "at phone width the value-axis title of every horizontal bar chart is fully visible (wrapped or shortened "
            "from the chart's own axis text, never typed), checked by screenshots at phone size on the worst cases "
            "(for example s6-stock-by-source), desktop figures unchanged, npm run build and npm run test:render pass, "
            "validator passes, no chart JSON, analysis, content or data file changed"
        ),
        "status": "todo", "attempts": 0,
        "notes": (
            "Added Nov 25 22:30 by the orchestrator from F-20261125-16: on phones the value-axis title of horizontal bar "
            "charts with long category names runs off the edge ('Inward FDI position, million current U'). It was like "
            "that before F-20261125-16. The Units line under the chart still gives the unit. Fix in app/ only (likely "
            "app/src/lib/figure.ts margins or title wrapping). Do not edit analysis/, charts/, content/, data/ or "
            "scripts/. Do not deploy. F-20261125-18 (section 6) may run in the same round. Keep a progress file at "
            "reviews/fix/F-20261125-19.md. Log candidate AI-CHECKS in reviews/ai-checks/F-20261125-19.md."
        ),
    },
]
ids = [t["id"] for t in q["tasks"]]
pos = ids.index("F-20261125-17") + 1
q["tasks"][pos:pos] = new

for tid in ("T5.1", "T5.2", "T5.3"):
    for d in ("F-20261125-18", "F-20261125-19"):
        if d not in T[tid]["depends_on"]:
            T[tid]["depends_on"].append(d)

T["T5.4"]["notes"] += (
    " Nov 25 22:30: F-20261125-16 and -17 done. F-20261125-18 (s6 note wording after the app's zero labels) and -19 "
    "(phone axis titles) added. T5.1 to T5.3 now wait on them too. Still fix round 1."
)

json.dump(q, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
