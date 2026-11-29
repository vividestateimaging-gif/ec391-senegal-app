"""Orchestrator round Nov 29 03:35: mark T5.1 to T5.3 running before launch."""
import json

p = 'queue/queue.json'
q = json.load(open(p))
for t in q['tasks']:
    if t['id'] in ('T5.1', 'T5.2', 'T5.3') and t['status'] != 'running':
        t['status'] = 'running'
        t['attempts'] = t.get('attempts', 0) + 1
        t['notes'] = (
            f"Nov 29 03:35 round: launched the round 2 re-check (attempt {t['attempts']}) against the local build "
            "app/dist, rebuilt this round (the live site was last deployed Nov 28 21:42, before F-20261126-10 to -12). "
            + t['notes']
        )
with open(p, 'w') as f:
    json.dump(q, f, indent=1, ensure_ascii=False)
    f.write('\n')
print('marked running')
