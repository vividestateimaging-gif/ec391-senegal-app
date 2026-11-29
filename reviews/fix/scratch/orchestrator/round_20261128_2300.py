"""Orchestrator round Nov 28 23:00: mark F-20261126-10, -11 and -12 running."""
import json

p = 'queue/queue.json'
raw = open(p).read()
q = json.loads(raw)
for t in q['tasks']:
    if t['id'] in ('F-20261126-10', 'F-20261126-11', 'F-20261126-12') and t['status'] == 'todo':
        t['status'] = 'running'
        t['attempts'] += 1
        t['notes'] = 'Nov 28 23:00 round: launched attempt %d. ' % t['attempts'] + t['notes']
out = json.dumps(q, indent=1, ensure_ascii=False)
if raw.endswith('\n'):
    out += '\n'
open(p, 'w').write(out)
print([(t['id'], t['status'], t['attempts']) for t in q['tasks'] if t['id'].startswith('F-20261126-1')])
