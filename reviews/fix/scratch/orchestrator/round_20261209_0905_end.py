"""Orchestrator round Dec 9 09:05, end: F-20261208-2 and DEPLOY-1208 done, T6.3 note, run-log entry."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))

for t in q["tasks"]:
    if t["id"] == "F-20261208-2" and t["status"] != "done":
        t["status"] = "done"
        t["attempts"] = max(t.get("attempts", 0), 1)
        t["notes"] = ("Dec 9 round: done on attempt 1. Orchestrator re-ran validator 149/149 and npm run build (passes), "
                      "changes only under app/ and reviews/. Agent ran test:render 580/580 twice. " + t["notes"])
    if t["id"] == "DEPLOY-1208" and t["status"] != "done":
        t["status"] = "done"
        t["attempts"] = max(t.get("attempts", 0), 1)
        t["notes"] = ("Dec 9 round: vercel deploy --prod --yes, dpl_GqLLXwmukbHvKLQJNpkhqxAsNdox, production, READY, aliased to "
                      "https://ec391-senegal-app.vercel.app. Live / answers 200, bundle index-BrkG8s56.js matches the local build, "
                      "live content/s7.md has the 5 label lines, live s7-sez-regime has the zone tax row and label, "
                      "bundle has the new About sentence. " + t["notes"])
    if t["id"] == "T6.3" and not t["notes"].startswith("Dec 9 09:05"):
        t["notes"] = ("Dec 9 09:05: every dependency is now done. Runs next round on its own (checkers never share a round "
                      "with builders). Group review is 3pm ET today, Packet 3 was due 12pm ET. " + t["notes"])

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

log = ROOT / "queue" / "run-log.md"
entry = """- 09:05 round (orchestrator log, Dec 9). Inbox empty. Step 2: F-20261208-1 left running by the Dec 8 17:48 round (usage limit, steps 1 to 6 of 10 done), reset with "resume from progress file" and relaunched as attempt 2. Scripts: reviews/fix/scratch/orchestrator/round_20261209_0905_start.py and _end.py.
  - F-20261208-1 (section-analyst opus, attempt 2). Done. AfCFTA ratification (AU list) and not-yet-trading (AfCFTA Secretariat Sept 2026) in 7.2 and 7.3, Ghana and Nigeria sentence back, AGOA to 31 Dec 2028 by Public Law 119-103 (govinfo, saved), Law 2017-07 3% tax and approval withdrawal (FAOLEX) with the s7-sez-regime row back. All labeled. IMF SIP/2025/071 (= CR 25/111 ch. 2) does NOT cover Senegal's AfCFTA status (para 15 only general). Validator: official-text hosts only on sources marked outside_approved_list with the label. 3 AI-check candidates.
  - Orchestrator checks: validator 149/149, s7 check_numbers 0 failed, test_g19_modes 0 failures, no changes outside s7 and reviews. SOURCES.md fallback rows for AfCFTA, AGOA and FAOLEX reworded to point at the Exception (agent's suggestion).
  - F-20261208-2 (app-builder opus, attempt 1, same round as planned). Done. Methods About note gains the two R3 sentences, three items rewritten, manifest.ts mirrors the validator (new OFFICIAL_TEXT list, badge computed from chart files), render test 580/580. 2 AI-check candidates.
  - Orchestrator checks: validator 149/149, npm run build passes, changes only under app/ and reviews/.
  - DEPLOY-1208 (main): dpl_GqLLXwmukbHvKLQJNpkhqxAsNdox, production, READY. Live / 200, bundle index-BrkG8s56.js matches local, label in live s7 text and s7-sez-regime, new About sentence in the bundle. Done.
  - Permission guard blocked two commands (a compound shell line and an inline python -c queue edit). Both redone as single commands or this script.
  - New fix tasks: none. Left for Cayden (NEEDS-YOU): AGOA day and month come from a Federal Register proclamation in code, validator accepts any govinfo.gov path on a marked source.
  - Next: T6.3 (checkers only), then P3-BUILD.
"""
txt = log.read_text(encoding="utf-8")
if "09:05 round (orchestrator log, Dec 9)" not in txt:
    log.write_text(txt.rstrip("\n") + "\n" + entry, encoding="utf-8")
print("ok")
