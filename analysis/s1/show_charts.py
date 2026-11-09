"""Print the text fields of every charts/s1-*.json file for review.

Run: .venv/bin/python analysis/s1/show_charts.py [chart-id ...]
Read-only. Tables also print their rows. Series charts print series names,
first and last points.
"""
from __future__ import annotations

import json
import sys

from common import CHARTS


def show(path) -> None:
    c = json.loads(path.read_text(encoding="utf-8"))
    print("=" * 78)
    print(c["id"], "|", c["type"], "| rows", c["rubric_rows"], "| switcher", c.get("peer_switcher", False))
    print("TITLE:", c["title"])
    if c.get("subtitle"):
        print("SUBTITLE:", c["subtitle"])
    if c.get("x_label"):
        print("AXES:", c["x_label"], "|", c["y_label"], "| units:", c["units"])
    else:
        print("UNITS:", c["units"])
    if c.get("rank"):
        print("RANK:", c["rank"])
    if c.get("pending_clearance"):
        print("PENDING:", c["pending_clearance"])
    print("TAKEAWAY:", c["takeaway"])
    print("NOTE:", c["note"])
    print("SOURCES:")
    for s in c["sources"]:
        print("   -", s["name"], "|", s["url"], "|", s["retrieved"])
    d = c["data"]
    if c["type"] == "table":
        print("COLUMNS:", d["columns"])
        for r in d["rows"]:
            print("   ", r)
    elif "series" in d:
        for s in d["series"]:
            xs, ys = s["x"], s["y"]
            print(f"   series {s['name']} [{s.get('iso3')}] n={len(xs)} first=({xs[0]}, {ys[0]}) last=({xs[-1]}, {ys[-1]})")
    if c.get("events"):
        print("EVENTS:")
        for e in c["events"]:
            print("   ", e["id"], e["x"], e["priority"], "|", e["label"], "| y", e["y"], "|", e["description"][:90])
    if c.get("reference_lines"):
        print("REFERENCE LINES:", c["reference_lines"])


def main() -> None:
    ids = sys.argv[1:]
    paths = sorted(CHARTS.glob("s1-*.json"))
    if ids:
        paths = [p for p in paths if p.stem in ids]
    for p in paths:
        show(p)


if __name__ == "__main__":
    main()
