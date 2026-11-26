"""Read-only: points that a line chart would not show on screen.

Run from the repo root:  .venv/bin/python reviews/fix/scratch/F-20261125-16/line_isolated.py

In app/src/lib/figure.ts (lineTraces) a line series draws a marker at every
point only when it is "sparse" (isSparse) or has mode "markers"; otherwise
only the last point gets a marker. A point with no valid neighbor on either
side is then neither on a line segment nor a marker, so it is invisible.
This lists such points for every line chart (and for dashed series drawn as
lines over bars), and says whether the value is an exact 0. It also lists
every exact 0 in line charts with its neighbors, so a zero that sits between
two gaps is easy to spot. Writes nothing.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"


def year_like(v):
    if isinstance(v, str) and re.fullmatch(r"\d{4}", v.strip()):
        v = int(v)
    return isinstance(v, int) and not isinstance(v, bool) and 1800 <= v <= 2100


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def sparse(s):
    xs = [x for x, y in zip(s["x"], s["y"]) if x is not None and num(y)]
    if not xs or not all(year_like(x) for x in xs):
        return False
    nums = [int(x) for x in xs]
    span = max(nums) - min(nums) + 1
    return len(xs) <= 8 or len(xs) < 0.6 * span


def mode_has_markers(s):
    m = s.get("mode")
    if not isinstance(m, str) or not re.fullmatch(r"(lines|markers)(\+(lines|markers))?", m):
        return None
    return "markers" in m, "lines" in m


def main():
    hidden = []
    zeros = []
    for f in sorted(CHARTS.glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        t = c.get("type")
        for s in c.get("data", {}).get("series", []) if t in ("line", "bar", "stacked_bar") else []:
            dash = s.get("dash") or s.get("style")
            as_line = t == "line" or (dash not in (None, "solid"))
            if not as_line:
                continue
            ys = s["y"]
            mm = mode_has_markers(s)
            lines_on = True if mm is None else mm[1]
            every = (t != "line") or (not lines_on) or sparse(s)
            last = max((i for i, y in enumerate(ys) if num(y)), default=-1)
            for i, y in enumerate(ys):
                if not num(y):
                    continue
                left = i > 0 and num(ys[i - 1])
                right = i + 1 < len(ys) and num(ys[i + 1])
                if y == 0:
                    zeros.append((c["id"], s["name"], s["x"][i], ys[i - 1] if i > 0 else "start", ys[i + 1] if i + 1 < len(ys) else "end", every))
                if not every and i != last and not left and not right:
                    hidden.append((c["id"], s["name"], s["x"][i], y))
    print(f"points no line chart would show (isolated, no marker): {len(hidden)}")
    for h in hidden:
        print(f"   {h[0]} | {h[1]} | x={h[2]} | y={h[3]}{'   <-- ZERO' if h[3] == 0 else ''}")
    print(f"\nexact zeros in line series: {len(zeros)}  (chart | series | x | left neighbor | right neighbor | dot at every point)")
    for z in zeros:
        print(f"   {z[0]} | {z[1]} | {z[2]} | {z[3]} | {z[4]} | {z[5]}")


if __name__ == "__main__":
    main()
