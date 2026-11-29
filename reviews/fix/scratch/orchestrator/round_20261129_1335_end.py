"""Orchestrator round Nov 29 13:35, end: record results for D-BUILD, F-20261129-3 and F-20261129-4."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
QUEUE = ROOT / "queue" / "queue.json"

q = json.loads(QUEUE.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

for tid in ("D-BUILD", "F-20261129-3", "F-20261129-4"):
    assert by_id[tid]["status"] == "running", (tid, by_id[tid]["status"])

by_id["F-20261129-3"]["status"] = "done"
by_id["F-20261129-3"]["notes"] = (
    "Nov 29 13:35 round: done. (a) Same window: analysis/s3/data_quality.py takes the peer medians over Senegal's BoP window "
    "2003 to 2023 from the data (CIV 22.7, 19 years from 2005, GHA 10.6, MLI 35.1, matching T5.1-r3). It also recomputes the gap "
    "columns from levels to avoid double rounding (CIV gave 22.6 from the 2-decimal clean columns). (b) One 3.6 sentence explains the "
    "UNCTAD pair (40.6 to 20.4, used on home) vs the HS sector group pair (41.1 to 22.3). 4 outputs changed (s3-baci-vs-wdi note, "
    "takeaways, two facts files), run_all byte-identical runs 2 and 3, checks clean, validator 144/144. 3 AI-check candidates. "
    + by_id["F-20261129-3"]["notes"]
)

by_id["F-20261129-4"]["status"] = "done"
by_id["F-20261129-4"]["notes"] = (
    "Nov 29 13:35 round: done. content/s7.md 7.2 now says Senegal 'is a party to 3 agreements in force', trades under WAEMU and "
    "ECOWAS, and does not yet trade under the AfCFTA (pending clearance). s7-agreements takeaway and takeaways.md row 7.2 rebuilt "
    "through agreements.py (G1.9 mode switch kept). check_numbers.py line 90 had required the old loose wording, now checks the new "
    "one. run_all 73 of 73 identical, check_numbers 0 failed, checks clean (old '2.8' lead only), validator 144/144. Home has no "
    "matching wording. If Ramondo rejects the official texts, the new AU sentence in 7.2 must be deleted by hand. "
    + by_id["F-20261129-4"]["notes"]
)

by_id["D-BUILD"]["status"] = "needs_human"
by_id["D-BUILD"]["notes"] = (
    "Nov 29 13:35 round: everything built except the preview deploy. Branch design (head ba3436c, all commits by ckhullar@bu.edu) "
    "in .worktrees/design: audit items 1, 2 with 2b, 4, 5, 6, 7 (restyle), 8, 9, 10 (fold only). Item 3 and figure numbers left out "
    "(need page text). npm run build, validator 144/144, render test 514/514, check_content clean, no em dashes or semicolons. "
    "Heights at 1440: /trade 44,939 to 34,029, /fdi 30,304 to 22,719, /macro 31,292 to 27,251. Missing: preview URL. "
    "`vercel deploy --yes` failed with 'fetch failed' for the agent (whoami x3, deploy x1, also with the sandbox off) and once for "
    "the orchestrator (--cwd .worktrees/design). Per inbox/processed/vercel-fix.md, not retried. needs_human: Cayden runs "
    "`vercel deploy --yes` from .worktrees/design and puts the URL in an inbox note (or approves from the screenshots in "
    "reviews/design/scratch/D-BUILD/after/shots/). Mark done when the preview URL exists. "
    + by_id["D-BUILD"]["notes"]
)

recheck = (
    "Nov 29 13:35: F-20261129-3 and -4 done, so fix round 3 is complete. Re-check note: s3 peer import-gap medians are now over "
    "2003 to 2023 (22.7, 10.6, 35.1), and s7 7.2 says 'is a party to 3 agreements in force'. "
)
for tid in ("T5.1", "T5.2", "T5.3"):
    by_id[tid]["notes"] = recheck + by_id[tid]["notes"]

QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")

done = {t["id"] for t in q["tasks"] if t["status"] in ("done", "skipped")}
for tid in ("D-BUILD", "F-20261129-3", "F-20261129-4", "T5.1", "T5.2", "T5.3"):
    t = by_id[tid]
    waiting = [d for d in t["depends_on"] if d not in done]
    print(tid, t["status"], t["attempts"], "waiting on:", waiting)
