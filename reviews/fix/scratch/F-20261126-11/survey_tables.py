"""F-20261126-11 scratch: list every table chart (read only).

For each chart with "type": "table": number of columns and rows, the longest
header, and per column the longest cell (characters), whether the column is
numeric, and whether DataTable would mark it "wide" (a cell over 60 characters).

Usage: .venv/bin/python reviews/fix/scratch/F-20261126-11/survey_tables.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"

rows_out = []
for f in sorted(CHARTS.glob("*.json")):
    try:
        c = json.loads(f.read_text())
    except Exception as e:  # noqa: BLE001
        print(f"skip {f.name}: {e}")
        continue
    if c.get("type") != "table":
        continue
    cols = c["data"]["columns"]
    rows = c["data"]["rows"]
    longest = []
    numeric = []
    for j, _ in enumerate(cols):
        vals = [r[j] for r in rows if j < len(r)]
        strs = [v for v in vals if isinstance(v, str)]
        longest.append(max([len(s) for s in strs] or [0]))
        numeric.append(j > 0 and any(isinstance(v, (int, float)) for v in vals) and all(v is None or isinstance(v, (int, float)) for v in vals))
    wide = [n > 60 for n in longest]
    total_chars = sum(sum(len(str(r[j])) for r in rows if j < len(r)) for j in range(len(cols)))
    rows_out.append(
        {
            "id": c["id"],
            "section": c.get("section"),
            "ncols": len(cols),
            "nrows": len(rows),
            "n_wide": sum(wide),
            "n_numeric": sum(numeric),
            "longest_header": max(len(h) for h in cols),
            "longest_cell": max(longest),
            "total_chars": total_chars,
            "cols": [
                {"name": h, "longest": longest[j], "numeric": numeric[j], "wide": wide[j]}
                for j, h in enumerate(cols)
            ],
        }
    )

print(f"{len(rows_out)} table charts")
print(f"{'id':40s} sec cols rows wide num hdr cell")
for r in sorted(rows_out, key=lambda x: (-x["ncols"], -x["n_wide"])):
    print(
        f"{r['id']:40s} {str(r['section']):3s} {r['ncols']:4d} {r['nrows']:4d} {r['n_wide']:4d} {r['n_numeric']:3d} {r['longest_header']:3d} {r['longest_cell']:4d}"
    )

print()
for target in ("s7-agreements", "s7-integration-stages", "s3-concentration-table"):
    r = next((x for x in rows_out if x["id"] == target), None)
    if not r:
        print(f"{target}: not found")
        continue
    print(f"{target}:")
    for col in r["cols"]:
        print(f"   {col['longest']:4d}  {'num ' if col['numeric'] else '    '}{'wide ' if col['wide'] else '     '}{col['name']}")

out = ROOT / "reviews/fix/scratch/F-20261126-11/survey_tables.json"
out.write_text(json.dumps(rows_out, indent=1) + "\n")
print(f"wrote {out.relative_to(ROOT)}")
