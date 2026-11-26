"""Read-only: the shape of every bar or stacked_bar chart that has an exact 0.

Run from the repo root:  .venv/bin/python reviews/fix/scratch/F-20261125-16/bar_shapes.py

For each chart: series count, categories, whether the app turns it
horizontal (same rule as isHorizontalBar in app/src/lib/figure.ts), zeros,
nulls, negatives, preliminary_x and dashed series (drawn as lines). Writes
nothing.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"
MONTH = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def year_like(v):
    if isinstance(v, str) and re.fullmatch(r"\d{4}", v.strip()):
        v = int(v)
    return isinstance(v, int) and not isinstance(v, bool) and 1800 <= v <= 2100


def is_zero(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == 0


def horizontal(series, narrow):
    xs = []
    for s in series:
        for x in s["x"]:
            if x is not None and x not in xs:
                xs.append(x)
    if not xs or any(not isinstance(x, str) or year_like(x) or MONTH.match(x) for x in xs):
        return False
    longest = max(len(str(x)) for x in xs)
    return longest > 14 or (narrow and len(xs) > 6)


def main():
    for f in sorted(CHARTS.glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        if c.get("type") not in ("bar", "stacked_bar"):
            continue
        series = c["data"]["series"]
        ys = [v for s in series for v in s["y"]]
        if not any(is_zero(v) for v in ys):
            continue
        print(f"\n== {c['id']} ({c['type']}) peer_switcher={c.get('peer_switcher', False)}")
        print(f"   horizontal desktop={horizontal(series, False)} phone={horizontal(series, True)}")
        print(f"   preliminary_x={c.get('preliminary_x')}  y_label={c.get('y_label')!r}")
        for s in series:
            dash = s.get("dash") or s.get("style")
            zeros = [x for x, y in zip(s["x"], s["y"]) if is_zero(y)]
            nulls = [x for x, y in zip(s["x"], s["y"]) if y is None]
            neg = sum(1 for y in s["y"] if isinstance(y, (int, float)) and y < 0)
            nums = [y for y in s["y"] if isinstance(y, (int, float))]
            rng = (min(nums), max(nums)) if nums else None
            print(f"   - {s['name']!r} iso3={s.get('iso3')} dash={dash} n={len(s['x'])} range={rng} negatives={neg}")
            print(f"       zeros at {zeros}")
            if nulls:
                print(f"       nulls at {nulls}")


if __name__ == "__main__":
    main()
