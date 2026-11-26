"""Read-only scan: every exact 0 (and every null) in every chart file in charts/.

Run from the repo root:  .venv/bin/python reviews/fix/scratch/F-20261125-16/scan_zeros.py

Lists, per chart type, where a value is exactly 0, so the app fix (F-20261125-16)
knows which charts can change on screen. Writes nothing.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"


def is_zero(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == 0


def main():
    rows = []
    counts = {}
    for f in sorted(CHARTS.glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        t = c.get("type")
        d = c.get("data", {})
        counts[t] = counts.get(t, 0) + 1
        if t in ("line", "bar", "stacked_bar", "scatter"):
            for s in d.get("series", []):
                for x, y in zip(s.get("x", []), s.get("y", [])):
                    if is_zero(y):
                        rows.append((c["id"], t, s.get("name"), x, "y=0"))
                for i, v in enumerate(s.get("size") or []):
                    if is_zero(v):
                        rows.append((c["id"], t, s.get("name"), s["x"][i], "size=0"))
                xs = s.get("x", [])
                for x in xs:
                    if t == "scatter" and is_zero(x):
                        rows.append((c["id"], t, s.get("name"), x, "x=0"))
        elif t == "heatmap":
            mats = {"z": d.get("z", [])}
            for k, m in (d.get("frames") or {}).items():
                mats[f"frame {k}"] = m
            for label, m in mats.items():
                for i, row in enumerate(m):
                    for j, v in enumerate(row):
                        if is_zero(v):
                            rows.append((c["id"], t, f"{label} row {d['y'][i]}", d["x"][j], "z=0"))
        elif t == "radar":
            for s in d.get("series", []):
                for a, v in zip(d.get("axes", []), s.get("values", [])):
                    if is_zero(v):
                        rows.append((c["id"], t, s.get("name"), a, "value=0"))
        elif t == "treemap":
            for l, v in zip(d.get("labels", []), d.get("values", [])):
                if is_zero(v):
                    rows.append((c["id"], t, l, "", "value=0"))
        elif t == "table":
            cols = d.get("columns", [])
            for r in d.get("rows", []):
                for j, v in enumerate(r):
                    if is_zero(v):
                        rows.append((c["id"], t, str(r[0])[:40], cols[j] if j < len(cols) else j, "cell=0"))
    print("chart types:", json.dumps(counts, sort_keys=True))
    by_chart = {}
    for r in rows:
        by_chart.setdefault((r[0], r[1]), []).append(r)
    print(f"charts with an exact 0: {len(by_chart)}")
    for (cid, t), rs in sorted(by_chart.items()):
        print(f"\n{cid} ({t}): {len(rs)} zero(s)")
        for r in rs[:40]:
            print(f"   {r[2]} | {r[3]} | {r[4]}")
        if len(rs) > 40:
            print(f"   ... {len(rs) - 40} more")
    return 0


if __name__ == "__main__":
    sys.exit(main())
