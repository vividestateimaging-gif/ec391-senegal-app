"""Orchestrator round Nov 28 22:40: add the design track tasks, mark three fix tasks running."""
import json

p = 'queue/queue.json'
raw = open(p).read()
q = json.loads(raw)
ids = [t['id'] for t in q['tasks']]
fix26 = [i for i in ids if i.startswith('F-20261126-')]
new = [
    {"id": "D-AUDIT", "title": "Design audit: top 10 changes ranked by reader and grade impact", "wave": "design",
     "kind": "agent", "agent": "app-builder", "model": "opus",
     "depends_on": fix26, "not_before": None, "workflow_ref": "inbox/processed/design-track.md task 1",
     "done_when": "reviews/design/audit.md lists the top 10 design changes ranked by reader impact and grade impact, each with what to change, which files and the risk, based on screenshots of every page at 1440x900 and 390x844 saved under reviews/design/. No file changes outside reviews/design/",
     "status": "todo", "attempts": 0,
     "notes": "Added Nov 28 22:40 from inbox/design-track.md (Cayden). Read-only audit. Goal: the site reads better, feels more intuitive and interactive and flows better, without changing any facts, numbers or rubric answers. The grader marked us down for readability and page length (sections 3, 7 and 9 could lose about a quarter). Starts only after fix round 2 (all F-20261126-* tasks) is done. Consider Cayden's ideas listed under D-BUILD in inbox/processed/design-track.md. Keep a progress file at reviews/design/D-AUDIT.md."},
    {"id": "D-BUILD", "title": "Design build on the design branch, preview deploy", "wave": "design",
     "kind": "agent", "agent": "app-builder", "model": "opus",
     "depends_on": ["D-AUDIT"], "not_before": None, "workflow_ref": "inbox/processed/design-track.md task 2",
     "done_when": "The audit's top items are built on branch `design` in the worktree .worktrees/design (with .worktrees/ in .gitignore and .vercelignore), editing only app/. npm run build, the chart validator, the render test for every chart and check_content all pass. No em dashes or semicolons added to reader-facing text. No heavy new dependencies. A preview deploy from the worktree (vercel deploy --yes, never --prod) and its URL is at the top of queue/NEEDS-YOU.md with a short list of what changed",
     "status": "todo", "attempts": 0,
     "notes": "Added Nov 28 22:40 from inbox/design-track.md (Cayden). Never switch branches in the main checkout. Never edit content/, charts/, analysis/, data/ or config/. Ideas to consider: a Rubric map page linking each of Ramondo's numbered questions to where it is answered, a Key findings box per section built only from existing takeaways text, collapsible chart notes and sources, sticky section navigation with progress, takeaway-first chart cards, a home page that tells the story (oil boom, debt, case study), scroll-story feel on the case study if it fits, better phone layout, tap targets and tables. Keep a progress file at reviews/design/D-BUILD.md."},
    {"id": "D-MERGE", "title": "Cayden approves the design (then merge design into main)", "wave": "design",
     "kind": "human", "agent": "cayden", "model": "",
     "depends_on": ["D-BUILD"], "not_before": None, "workflow_ref": "inbox/processed/design-track.md task 3",
     "done_when": "Cayden writes 'approve design' (or a list of changes) in inbox/. On approval the orchestrator merges `design` into main, runs all checks, and deploys to production at the next deploy",
     "status": "todo", "attempts": 0,
     "notes": "Added Nov 28 22:40 from inbox/design-track.md. P2-BUILD does not wait for the design track. If approved before T6.3 starts, merge first so the full recheck grades the new design. If no decision when T6.3 is ready, T6.3 runs without waiting."},
]
for t in new:
    if t['id'] not in ids:
        q['tasks'].append(t)
for t in q['tasks']:
    if t['id'] in ('F-20261126-7', 'F-20261126-8', 'F-20261126-9') and t['status'] == 'todo':
        t['status'] = 'running'
        t['attempts'] += 1
        t['notes'] = 'Nov 28 22:40 round: launched attempt %d. ' % t['attempts'] + t['notes']
out = json.dumps(q, indent=1, ensure_ascii=False)
if raw.endswith('\n'):
    out += '\n'
open(p, 'w').write(out)
print('tasks', len(q['tasks']))
