"""Print a one-screen summary of every charts/s3-*.json file. Prints only, writes nothing.

Run: .venv/bin/python analysis/s3/inspect_charts.py
Used in the T2.3 round-2 check to confirm each chart carries iso3 on country series,
a rank field where an index is involved, a note, sources with URL and retrieved date,
rubric rows and a script path.
"""
from __future__ import annotations

import json
from pathlib import Path

CHARTS = Path(__file__).resolve().parents[2] / "charts"


def main() -> None:
    for path in sorted(CHARTS.glob("s3-*.json")):
        ch = json.loads(path.read_text(encoding="utf-8"))
        print("=" * 100)
        print(f"{ch['id']}  [{ch['type']}]  section {ch['section']}  rows {ch.get('rubric_rows')}  script {ch.get('script')}")
        print(f"  title: {ch['title']}")
        if ch.get("subtitle"):
            print(f"  subtitle: {ch['subtitle']}")
        if ch["type"] not in ("table", "radar", "treemap"):
            print(f"  x: {ch.get('x_label')!r}  y: {ch.get('y_label')!r}  units: {ch.get('units')!r}")
        else:
            print(f"  units: {ch.get('units')!r}")
        data = ch["data"]
        if "series" in data:
            for s in data["series"]:
                xs = s.get("x", [])
                span = f"{xs[0]}..{xs[-1]} ({len(xs)} pts)" if xs else "no x"
                print(f"  series: {s.get('name')!r:45} iso3={s.get('iso3')!r:8} {span}")
        elif "columns" in data:
            print(f"  columns: {data['columns']}")
            print(f"  rows: {len(data['rows'])}; first: {data['rows'][0] if data['rows'] else None}")
        elif "x" in data and "z" in data:
            print(f"  heatmap x={len(data['x'])} y={len(data['y'])}")
        for k in ("rank", "pending_clearance", "peer_switcher", "year_slider"):
            if k in ch:
                print(f"  {k}: {ch[k]}")
        print(f"  sources: {[(s['name'], s['retrieved']) for s in ch['sources']]}")
        print(f"  note ({len(ch['note'])} chars): {ch['note']}")
        print(f"  takeaway: {ch['takeaway']}")


if __name__ == "__main__":
    main()
