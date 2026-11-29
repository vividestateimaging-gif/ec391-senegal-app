"""Orchestrator round Nov 29 02:33, step 5: mark F-20261126-10, -11 and -12 done."""
import json

NOTES = {
    'F-20261126-10': (
        'Done Sun Nov 29 (attempt 2, resumed from the plan in reviews/fix/F-20261126-10.md). content/s6.md '
        'now opens with the 6.1 answer and s6-inflows-gdp. A two-sentence rank rule (D7) sits in the intro '
        'before the first rank. "How we rank FDI" moved word for word to just before the data note, rank '
        'table first, then s6-rank-exclusions. Same 18 charts and 9 headings, one line added, none removed. '
        'Orchestrator: check_content s6 clean, check_cited_numbers s6 337/0, find_internal_ids clean, '
        'validator 144/144, npm run build passes. 1 AI-CHECK candidate. Leftover: the moved section repeats '
        '"1 is the highest value relative to GDP", left as is (order change only). '),
    'F-20261126-11': (
        'Done Sun Nov 29 (attempt 2, resumed from the plan in reviews/fix/F-20261126-11.md). Wide table charts '
        'at desktop width first drop the fixed minimum column widths from T4.1a (the cause), then widen the '
        'card into the free main column with 12px type, keeping a step only if the table then fits. Boxes '
        'under 560px never use either step, so phones keep the scroll hint and fades. 191 of 191 tables fit '
        'at 1440 (was 188), all three also at 1280. Files: TableScroll.tsx, DataTable.tsx, Chart.tsx, '
        'styles.css, app/README.md. Agent: test:render 492/492, screenshots in reviews/fix/scratch/F-20261126-11/. '
        'Orchestrator: npm run build passes, validator 144/144, no chart, analysis, content or data file '
        'changed by this task. 2 AI-CHECK candidates. Left running: the preview server on port 4311 (PID 3519), '
        'kill was not permitted for the agent or the orchestrator. '),
    'F-20261126-12': (
        'Done Sun Nov 29 (attempt 2, resumed from the plan and hash baseline in reviews/fix/F-20261126-12.md). '
        'HS4_NAMES is gone. analysis/s4/common.py loads analysis/s3/common.py by path and uses its '
        'short_heading_name and the data/clean/hs_names.csv loader (HeadingNamer mirrors s3 hs4_label). '
        'verify_outputs.py now fails if a lead heading name differs from s3-top-exports or s3-top-imports. '
        'run_all.py byte-identical twice. 14 of 15 s4 charts byte-identical to the baseline, s4-chapter-detail '
        'has 15 string changes and one added source, 0 numeric changes. content/s4.md: 4 sentences. '
        'Orchestrator: check_content s4 clean, check_cited_numbers s4 364/0, find_internal_ids clean, '
        'validator 144/144, no em dashes or semicolons added. 2 AI-CHECK candidates: the typed HS 6704 name '
        '"articles of human hair" was wrong, 98.0% of the 2023 exports are line 670419 (synthetic textile '
        'materials). Open for Cayden: SHORT_NAMES (HS2 chapter labels, 8 charts) is still typed, D13 still '
        'says "wigs", and the 4 page sentences now carry long official names. '),
}
p = 'queue/queue.json'
raw = open(p).read()
q = json.loads(raw)
for t in q['tasks']:
    if t['id'] in NOTES and t['status'] == 'running':
        t['status'] = 'done'
        t['notes'] = NOTES[t['id']] + 'EARLIER NOTES: ' + t['notes']
out = json.dumps(q, indent=1, ensure_ascii=False)
if raw.endswith('\n'):
    out += '\n'
open(p, 'w').write(out)
print([(t['id'], t['status'], t['attempts']) for t in q['tasks'] if t['id'] in NOTES])
