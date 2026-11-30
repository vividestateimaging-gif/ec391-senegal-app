"""F-20261129-8: compare each changed s6 chart with its committed version (git HEAD), field by field.

For the line and bar charts whose 2025 point used to be a separate "<name>, 2025 preliminary" series, the old final and
preliminary series are joined per economy and compared with the new single series point by point, so the only value
changes that may show are the intended ones (the Sub-Saharan line in 2003-2011 on the inflow and inward-stock charts).
Read-only. Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-8/s9_diff_charts.py
"""
from __future__ import annotations

import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[4]
IDS = ["s6-inflows-gdp", "s6-inflows-usd", "s6-inward-stock-gdp", "s6-outflows-gdp", "s6-outward-stock-gdp",
       "s6-debt-share-stock", "s6-rank-exclusions", "s6-flows-by-sector"]


def old(cid: str) -> dict:
    out = subprocess.run(["git", "show", f"HEAD:charts/{cid}.json"], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def new(cid: str) -> dict:
    return json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))


def joined(series: list[dict]) -> dict[str, dict]:
    """iso3 -> {x: y} over every series of that economy (old final + old preliminary, or the new single one)."""
    out: dict[str, dict] = {}
    for s in series:
        d = out.setdefault(s["iso3"], {})
        for x, y in zip(s["x"], s["y"]):
            if y is not None or x not in d:
                d[x] = y if y is not None else d.get(x)
    return out


for cid in IDS:
    a, b = old(cid), new(cid)
    keys = sorted(set(a) | set(b))
    changed = [k for k in keys if a.get(k) != b.get(k) and k != "data"]
    print(f"\n== {cid}: top-level fields changed: {changed}")
    for k in changed:
        if k in ("note", "takeaway", "title", "subtitle", "type"):
            print(f"   {k}: {len(str(a.get(k, '')))} -> {len(str(b.get(k, '')))} characters" if k in ("note", "takeaway")
                  else f"   {k}: {a.get(k)!r} -> {b.get(k)!r}")
        elif k == "sources":
            for s in a[k]:
                if s not in b[k]:
                    print(f"   source out: {s['name'][:90]} | {s['url']}")
            for s in b[k]:
                if s not in a[k]:
                    print(f"   source in:  {s['name'][:90]} | {s['url']} | {s['retrieved']}")
        else:
            print(f"   {k}: {a.get(k)!r} -> {b.get(k)!r}")
    if a["type"] == "table":
        ra, rb = a["data"]["rows"], b["data"]["rows"]
        print(f"   rows {len(ra)} -> {len(rb)}, columns equal: {a['data']['columns'] == b['data']['columns']}")
        for r1, r2 in zip(ra, rb):
            if r1 != r2:
                print(f"   row {r1[1] or r1[0][:30]}: " + "; ".join(f"{x!r} -> {y!r}" for x, y in zip(r1, r2) if x != y))
        continue
    sa, sb = a["data"]["series"], b["data"]["series"]
    print(f"   series {len(sa)} -> {len(sb)}; names in new: {len(sb)} unique iso3: {len({s['iso3'] for s in sb})}")
    ja, jb = joined(sa), joined(sb)
    if set(ja) != set(jb):
        print(f"   economies only old {sorted(set(ja) - set(jb))}, only new {sorted(set(jb) - set(ja))}")
    for iso in sorted(set(ja) & set(jb)):
        xs = sorted(set(ja[iso]) | set(jb[iso]))
        diffs = [(x, ja[iso].get(x), jb[iso].get(x)) for x in xs if ja[iso].get(x) != jb[iso].get(x)]
        if diffs:
            print(f"   {iso}: {len(diffs)} points differ: " + ", ".join(f"{x}: {u} -> {v}" for x, u, v in diffs[:12]))
