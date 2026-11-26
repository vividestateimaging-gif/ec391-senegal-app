import json, glob, os
out = []
for f in sorted(glob.glob('/Users/caydenkhullar/Projects/ec391-senegal-app/charts/*.json')):
    d = json.load(open(f))
    out.append(f"\n## {d.get('id')}  (section {d.get('section')}, type {d.get('type')})")
    out.append(f"TITLE: {d.get('title')}")
    if d.get('subtitle'): out.append(f"SUBTITLE: {d.get('subtitle')}")
    if d.get('x_label'): out.append(f"X: {d.get('x_label')}   Y: {d.get('y_label')}   UNITS: {d.get('units')}")
    if d.get('rank'): out.append(f"RANK: {json.dumps(d.get('rank'))}")
    if d.get('pending_clearance'): out.append(f"PENDING_CLEARANCE: {d.get('pending_clearance')}")
    out.append("SOURCES:")
    for s in d.get('sources', []):
        out.append(f"  - {s.get('name')} | {s.get('url')} | {s.get('retrieved')}")
    out.append(f"NOTE: {d.get('note')}")
    out.append(f"TAKEAWAY: {d.get('takeaway')}")
    if d.get('type') == 'table':
        cols = d['data'].get('columns')
        out.append(f"TABLE COLUMNS: {cols}")
        for r in d['data'].get('rows', []):
            out.append(f"  ROW: {r}")
    # series names for non-table
    else:
        ser = d.get('data', {}).get('series')
        if ser:
            out.append("SERIES: " + "; ".join(f"{s.get('name')}[{s.get('iso3')}] n={len(s.get('x', s.get('values', [])))}" for s in ser))
open('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r2_chart_text.md','w').write("\n".join(out))
print("written", len(out), "lines")
