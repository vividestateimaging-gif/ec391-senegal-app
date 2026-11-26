"""Compare figures-<a>.json with figures-<b>.json (written by dump_figures.mjs).

Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261125-16/compare_figures.py before after

For every chart view (page, size, chart id) it says whether what the page
hands Plotly (traces and layout), the key under the chart, the table text and
the text Plotly drew are identical. For a view that differs it lists the trace
fields and layout paths that differ, so the change can be checked against what
F-20261125-16 meant to change. A chart whose file changed between the two
dumps (chartSha) is reported separately: that is another agent's chart edit,
not this app change. Prints a report and writes it to compare-<a>-<b>.txt.

layout.autosize is left out of the comparison: the app never sets it
(grep autosize app/src finds nothing). Plotly writes it back when a chart is
resized after drawing (Plots.resize, run by PlotlyFigure's ResizeObserver),
so it flips page by page between two runs of the same build.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def paths(a, b, prefix=""):
    """Paths where two JSON values differ."""
    if type(a) is not type(b):
        return [prefix or "(root)"]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{prefix}.{k}" if prefix else k)
            else:
                out += paths(a[k], b[k], f"{prefix}.{k}" if prefix else k)
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [f"{prefix}[len {len(a)}->{len(b)}]"]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += paths(x, y, f"{prefix}[{i}]")
        return out
    return [] if a == b else [prefix or "(root)"]


def squash(ps):
    """Trace field paths without point indexes: data[1].text[4] -> data[1].text."""
    seen = []
    for p in ps:
        parts = p.split(".")
        short = ".".join(part.split("[")[0] if i > 0 else part for i, part in enumerate(parts))
        if short not in seen:
            seen.append(short)
    return seen


def main():
    a_label, b_label = sys.argv[1], sys.argv[2]
    a = json.loads((HERE / f"figures-{a_label}.json").read_text())
    b = json.loads((HERE / f"figures-{b_label}.json").read_text())
    lines = []
    same, changed, other_agent, missing = [], [], [], []
    for key in sorted(set(a) | set(b)):
        if key not in a or key not in b:
            missing.append(key)
            continue
        x, y = a[key], b[key]
        if x["chartSha"] != y["chartSha"]:
            other_agent.append(key)
            continue
        diffs = {f: paths(x[f], y[f]) for f in ("data", "layout", "key", "table", "svgText", "state")}
        diffs["layout"] = [p for p in diffs["layout"] if p != "autosize"]
        if not any(diffs.values()):
            same.append(key)
        else:
            changed.append((key, diffs))
    lines.append(f"chart views compared: {len(set(a) | set(b))}")
    lines.append(f"identical (traces, layout, key, table, drawn text): {len(same)}")
    lines.append(f"chart file changed between the dumps (another agent, not compared): {len(other_agent)}")
    for k in other_agent:
        lines.append(f"   {k}")
    lines.append(f"in one dump only: {len(missing)}")
    for k in missing:
        lines.append(f"   {k}")
    ids = sorted({k.split(' ')[2] for k, _ in changed})
    lines.append(f"changed views: {len(changed)} (charts: {', '.join(ids) if ids else 'none'})")
    for key, diffs in changed:
        lines.append(f"\n== {key}")
        for f, ps in diffs.items():
            if not ps:
                continue
            if f in ("data", "layout"):
                lines.append(f"   {f}: {', '.join(squash(ps))}")
            elif f == "svgText":
                lines.append(f"   drawn text: '{a[key]['svgText'][:0]}...' differs; '0' labels before {a[key]['svgText'].split('|').count('0')}, after {b[key]['svgText'].split('|').count('0')}")
            else:
                lines.append(f"   {f}: {a[key][f]!r} -> {b[key][f]!r}")
    report = "\n".join(lines)
    print(report)
    (HERE / f"compare-{a_label}-{b_label}.txt").write_text(report + "\n")


if __name__ == "__main__":
    main()
