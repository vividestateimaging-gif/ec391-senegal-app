"""Orchestrator round Nov 29 02:33.

Step 2: F-20261126-10, -11 and -12 were left running by the Nov 28 23:00 round (cut off by the
usage limit with only plans in their progress files). Set back to todo, "resume from progress file".
Step 4: relaunch them as attempt 2 (mark running, attempts + 1).
"""
import json

IDS = ('F-20261126-10', 'F-20261126-11', 'F-20261126-12')
p = 'queue/queue.json'
raw = open(p).read()
q = json.loads(raw)
for t in q['tasks']:
    if t['id'] in IDS and t['status'] == 'running':
        t['status'] = 'todo'
        t['notes'] = ('Nov 29 02:33 round: the Nov 28 23:00 run was cut off by the usage limit with only '
                      'the plan written. Reset to todo, resume from progress file. ' + t['notes'])
for t in q['tasks']:
    if t['id'] in IDS and t['status'] == 'todo':
        t['status'] = 'running'
        t['attempts'] += 1
        t['notes'] = 'Nov 29 02:33 round: launched attempt %d. ' % t['attempts'] + t['notes']
out = json.dumps(q, indent=1, ensure_ascii=False)
if raw.endswith('\n'):
    out += '\n'
open(p, 'w').write(out)
print([(t['id'], t['status'], t['attempts']) for t in q['tasks'] if t['id'] in IDS])
