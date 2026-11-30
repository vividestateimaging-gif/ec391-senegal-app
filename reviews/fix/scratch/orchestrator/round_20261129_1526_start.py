"""Orchestrator round Nov 29 15:26: inbox (design preview, approve design), recover T5.1 to T5.3, relaunch them."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(p.read_text())
for t in q["tasks"]:
    if t["id"] == "D-BUILD":
        t["status"] = "done"
        t["notes"] = (
            "Nov 29 15:26 round: done. Cayden deployed the preview at 15:23 from .worktrees/design-deploy "
            "(https://ec391-senegal-p6f3ss535-app-project12.vercel.app, behind Vercel Deployment Protection), "
            "inbox/processed/design-preview.md. The earlier 'fetch failed' came from a control character in the "
            "Mac's hostname, reset by Cayden with scutil. " + t["notes"]
        )
    elif t["id"] == "D-MERGE":
        t["status"] = "done"
        t["notes"] = (
            "Nov 29 15:26 round: done. Cayden wrote 'approve design' (inbox/processed/approve-design.md). "
            "Orchestrator merged design (ba3436c, 11 commits, app/ only) into main with --no-ff, no conflicts. "
            "Checks after the merge: validator 144/144, npm run build passes, render test 514/514, "
            "check_content clean on all 10 pages, no mock charts in app/dist. Deployed to production with "
            "'vercel deploy --prod --yes' (dpl_8zc3tpPABVWQ1imugZ27Jx836Zj4, aliased to "
            "https://ec391-senegal-app.vercel.app). /, /fdi, /answers and /data/index.json return 200. " + t["notes"]
        )
    elif t["id"] in ("T5.1", "T5.2", "T5.3"):
        # Step 2: cut off by the 14:45 usage limit. Step 4: relaunch.
        t["status"] = "running"
        t["attempts"] = t.get("attempts", 0) + 1
        t["notes"] = (
            "Nov 29 15:26 round: attempt 1 (14:41) was cut off by the usage limit at 14:45. Reset to todo, "
            "resume from progress file, relaunched as attempt 2. The live site now matches the repo "
            "(design merged and deployed 15:30), so the checkers may use the live URL or app/dist. "
            "Layout notes and screenshots taken before 15:30 are out of date. " + t["notes"]
        )
p.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print({t["id"]: (t["status"], t["attempts"]) for t in q["tasks"] if t["id"] in ("D-BUILD", "D-MERGE", "T5.1", "T5.2", "T5.3")})
