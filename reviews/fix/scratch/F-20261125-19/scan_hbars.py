"""List every chart that figure.ts draws as horizontal bars on a phone, with
its category names and axis texts, plus every other chart's axis texts by
length. Read-only scan of charts/ for F-20261125-19.

Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261125-19/scan_hbars.py

Mirrors isHorizontalBar() in app/src/lib/figure.ts: a bar or stacked_bar chart
whose x values are all text (not years, not "YYYY-MM" months) turns horizontal
when its longest category name is over 14 characters, or on a phone when it has
more than 6 categories. (Uses every series, as the default peer view may draw
fewer, which only matters for charts with a peer switcher.)
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
YEAR = re.compile(r"^\d{4}$")
MONTH = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def year_like(v):
    if isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return float(v).is_integer() and 1800 <= v <= 2100
    return isinstance(v, str) and bool(YEAR.match(v.strip()))


def union_x(series):
    seen = []
    for s in series:
        for x in s.get("x", []):
            if x is not None and x not in seen:
                seen.append(x)
    return seen


def main():
    rows = []
    others = []
    for f in sorted((ROOT / "charts").glob("*.json")):
        c = json.loads(f.read_text())
        if c["type"] not in ("bar", "stacked_bar"):
            if c["type"] in ("line", "scatter", "heatmap"):
                others.append((c["id"], c["type"], c.get("x_label", ""), c.get("y_label", "")))
            continue
        xs = union_x(c["data"]["series"])
        texts = xs and all(isinstance(x, str) and not year_like(x) and not MONTH.match(x) for x in xs)
        if not texts:
            others.append((c["id"], c["type"], c.get("x_label", ""), c.get("y_label", "")))
            continue
        longest = max(len(str(x)) for x in xs)
        desk = longest > 14
        phone = desk or len(xs) > 6
        if not phone:
            others.append((c["id"], c["type"], c.get("x_label", ""), c.get("y_label", "")))
            continue
        rows.append((c, xs, longest, desk))
    print(f"Horizontal bar charts on a phone: {len(rows)}")
    for c, xs, longest, desk in rows:
        n = len([s for s in c["data"]["series"] if not s.get("dash")])
        print(f"\n{c['id']} ({c['type']}, {len(xs)} categories, {n} series, longest name {longest}, horizontal on desktop too: {desk})")
        print(f"   value axis (y_label, {len(c['y_label'])}): {c['y_label']}")
        print(f"   category axis (x_label, {len(c['x_label'])}): {c['x_label']}")
        for x in xs:
            print(f"     [{len(str(x)):>2}] {x}")
    print("\nOther charts with an x_label over 36 characters (x title on phones):")
    for cid, typ, xl, yl in others:
        if len(xl) > 36:
            print(f"   {cid} ({typ}) [{len(xl)}] {xl}")


if __name__ == "__main__":
    main()
