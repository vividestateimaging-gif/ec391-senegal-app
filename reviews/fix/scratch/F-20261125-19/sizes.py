"""Phone size, plot area and x-title lines of every chart whose phone view
changed, before and after F-20261125-19 (from measure_titles.mjs output).

Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261125-19/sizes.py before after1 phone
Prints a table and writes sizes-<a>-<b>-<size>.txt next to this file.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def x_lines(f):
    return next((t["lines"] for t in f["titles"] if t["axis"] == "g-xtitle"), 0)


def main():
    a_label, b_label, size = sys.argv[1], sys.argv[2], sys.argv[3]
    ta = json.loads((HERE / f"titles-{a_label}-{size}.json").read_text())
    tb = json.loads((HERE / f"titles-{b_label}-{size}.json").read_text())
    out = [f"{'chart':<34} {'svg height':>16} {'plot width':>16} {'plot height':>16}  x title lines"]
    seen = set()
    for k, y in tb.items():
        x = ta.get(k)
        if not x or not y.get("plot") or not y.get("area") or not x.get("area") or y["id"] in seen:
            continue
        seen.add(y["id"])
        if (x["svg"]["h"], x["area"]["w"], x_lines(x)) == (y["svg"]["h"], y["area"]["w"], x_lines(y)):
            continue
        out.append(
            f"{y['id']:<34} {x['svg']['h']:>7} -> {y['svg']['h']:<6} {x['area']['w']:>7} -> {y['area']['w']:<6} "
            f"{x['area']['h']:>7} -> {y['area']['h']:<6}  {x_lines(x)} -> {x_lines(y)}"
        )
    report = "\n".join(out)
    print(report)
    (HERE / f"sizes-{a_label}-{b_label}-{size}.txt").write_text(report + "\n")


if __name__ == "__main__":
    main()
