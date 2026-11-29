"""Orchestrator round Nov 28 22:40: mark F-20261126-7, -8 and -9 done after the checks."""
import json

p = 'queue/queue.json'
raw = open(p).read()
q = json.loads(raw)
notes = {
    'F-20261126-7': "DONE Nov 28 (attempt 1). Cause: scripts/t13_gvc/build_gvc.py wrote gvc_export_crosscheck.csv at 2 decimals, then sources.py rounded again. Cleaner now writes 4 decimals like its siblings, clean file rebuilt (514 rows), its MANIFEST row updated by hand. Senegal Eora peak now 68.4 in content/s5.md, takeaways and s5-export-coverage. The 5 of 160 points now match raw (0 of 160 differ). Other 15 s5 charts byte-identical. Agent: run_all byte-identical twice, check_content s5 clean, check_cited_numbers s5 205/0. Orchestrator: validator 144/144, find_internal_ids clean, app build passes (prebuild syncs the app copy). ",
    'F-20261126-8': "DONE Nov 28 (attempt 1). (a) agreements.py reads each DESTA file URL from data/MANIFEST.csv (build stops on the landing page). s7-agreements cites the treaty list, depth and coding files plus the DESTA notes PDF. s7-integration-stages cites the treaty list. (b) '2025 tariffs weighted by 2024 imports' in content/s7.md 7.1, takeaways, s7-tariff-ranks and s7-tariff-peers, checked against the saved WTO profiles. No number changed. Went one sentence past scope: peer years now read '(2024 imports)' etc. Clean DESTA files still hold the landing URL (no chart uses it). Agent: byte-identical twice, check_content s7 clean, check_cited_numbers s7 1 flag (pre-existing 'para 2.8' in a citation). Orchestrator: validator 144/144, find_internal_ids clean, app build passes. ",
    'F-20261126-9': "DONE Nov 28 (attempt 1). (a) content/s9.md opens with the verdict (no Dutch disease visible after 19 months, the risk is fiscal) and its limits. (b) 9.1 keeps BACI by value (China 63.5%, Netherlands 9.4%, Spain 8.3%) apart from BCEAO by volume (China 65.0%, Italy 16.2%, Netherlands 9.0%, Spain 8.3%), quote verified against the BCEAO 2024 PDF p.30 via a new row in s9_case_timeline.csv (pipeline rewrites its MANIFEST row). (c) No approved saved source tells the naming story, so the sentence is dropped. (d) Non-oil exports defined at first use. Series untouched. Agent: byte-identical twice, check_content s9 clean, check_cited_numbers s9 545/0. Orchestrator: validator 144/144, find_internal_ids clean, app build passes. research/case-study-options.md 3.4 still has the uncited story (research file, left alone). ",
}
for t in q['tasks']:
    if t['id'] in notes and t['status'] == 'running':
        t['status'] = 'done'
        t['notes'] = notes[t['id']] + t['notes']
out = json.dumps(q, indent=1, ensure_ascii=False)
if raw.endswith('\n'):
    out += '\n'
open(p, 'w').write(out)
print([(t['id'], t['status']) for t in q['tasks'] if t['id'] in notes])
