"""Orchestrator round Nov 29 21:58: close G3-REVIEW, P2-BUILD, T6.1 and open P2-SEND for Cayden."""
import json

P = 'queue/queue.json'
NOTES = {
    'G3-REVIEW': 'Done Nov 29 22:20 by the orchestrator. reviews/gate3-review.md: live link, click list for all 13 pages (laptop and phone), what changed since Gate 2, pointer to reviews/gate3-questions.md (18 items). NEEDS-YOU.md updated.',
    'P2-BUILD': 'Done Nov 29 22:14 (attempt 1). approvals/Packet-2-Senegal-App-Review.pdf (one page), message in approvals/APPROVALS.md A5, questions in approvals/Packet-2-questions.md, builder approvals/src/build-packet-2.mjs. 22 questions over 5 areas, 28 live links checked. Reply-by moved from Tue Nov 24 (passed) to Wed Dec 2 11:59pm, send Mon Nov 30. No reviewer names (no Packet 1 replies in inbox). Progress file reviews/wave6/P2-BUILD.md.',
    'T6.1': 'Done Nov 29 22:20 by the orchestrator. reviews/office-hours.md: one-page site summary, 3 questions for Ramondo (clearances, case study depth, D2 GDP basis), quick yes or no items (group of six, presentations, G1.10).',
}
SEND_NOTE = ('P2-BUILD done Nov 29. Send Mon Nov 30 in the group chat: attach approvals/Packet-2-Senegal-App-Review.pdf '
             'and paste the message in approvals/APPROVALS.md A5. Then drop inbox/done.md saying "sent Packet 2" with the date, '
             'and paste replies into inbox/group-packet2.md.')

q = json.load(open(P))
for t in q['tasks']:
    if t['id'] in NOTES:
        t['status'] = 'done'
        t['notes'] = NOTES[t['id']]
    elif t['id'] == 'P2-SEND':
        t['status'] = 'needs_human'
        t['notes'] = SEND_NOTE
open(P, 'w').write(json.dumps(q, indent=1, ensure_ascii=False) + '\n')
print('ok')
