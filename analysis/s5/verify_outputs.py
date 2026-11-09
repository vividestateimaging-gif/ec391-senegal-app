"""Cross-checks on the section 5 chart files and takeaways (beyond scripts/validate_charts.py).

Checks: style (no em dash or semicolon anywhere in site text), every country series carries iso3,
x and y lengths match, no nulls in line series, rubric rows are section 5 rows or G-rows, the same
number agrees across charts (participation = backward + forward, rank table vs line chart vs results),
and every chart id named in takeaways.md exists.

Run: .venv/bin/python analysis/s5/verify_outputs.py
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from common import CHARTS, OUT  # noqa: E402

ALLOWED_ROWS = {"5.1", "5.2", "5.3", "5.4", "G2", "G6"}
NON_COUNTRY_PREFIXES = ("Median", "Forwardness", "Domestic value", "Foreign value", "Share of", "GVC", "Backward", "Forward", "Total")


def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_strings(v)


def main() -> int:
    files = sorted(CHARTS.glob("s5-*.json"))
    errs: list[str] = []
    charts = {}
    for f in files:
        c = json.loads(f.read_text(encoding="utf-8"))
        charts[c["id"]] = c
        for s in (c["title"], c["note"], c["takeaway"]):
            if "—" in s or ";" in s:
                errs.append(f"{f.name}: em dash or semicolon in site text")
        if c["type"] == "table":
            for s in walk_strings(c["data"]):
                if "—" in s or ";" in s:
                    errs.append(f"{f.name}: em dash or semicolon in a table cell: {s[:60]}")
        if not set(c["rubric_rows"]) <= ALLOWED_ROWS:
            errs.append(f"{f.name}: rubric rows {c['rubric_rows']} outside section 5")
        if c["type"] in {"line", "bar", "stacked_bar", "scatter"}:
            for s in c["data"]["series"]:
                if len(s["x"]) != len(s["y"]):
                    errs.append(f"{f.name}: series {s['name']} x/y length mismatch")
                if any(v is None for v in s["y"]):
                    errs.append(f"{f.name}: series {s['name']} has null values")
                if "iso3" not in s and not s["name"].startswith(NON_COUNTRY_PREFIXES):
                    errs.append(f"{f.name}: country series {s['name']} has no iso3")
        if c["type"] == "table":
            ncol = len(c["data"]["columns"])
            for row in c["data"]["rows"]:
                if len(row) != ncol:
                    errs.append(f"{f.name}: table row has {len(row)} cells, expected {ncol}")
                if any(v is None for v in row):
                    errs.append(f"{f.name}: table row has a null cell: {row}")

    # Cross-chart consistency
    T = json.loads((OUT / "results" / "tiva.json").read_text(encoding="utf-8"))
    y1 = T["years"]["last"]
    sen1 = T["sen"][str(y1)]
    if abs(sen1["backward"] + sen1["forward"] - sen1["participation"]) > 0.15:
        errs.append("tiva.json: backward + forward != participation beyond rounding")
    part = charts["s5-participation-sen-civ"]["data"]["series"]
    sen_back = next(s for s in part if s["iso3"] == "SEN" and "backward" in s["name"])
    if sen_back["y"][-1] != sen1["backward"] or sen_back["x"][-1] != y1:
        errs.append("s5-participation-sen-civ: last SEN backward value differs from tiva.json")
    rows = charts["s5-rank-table"]["data"]["rows"]
    if rows[0][1] != sen1["backward"] or rows[2][1] != sen1["participation"]:
        errs.append("s5-rank-table: SEN values differ from tiva.json")
    rk = T["ranks_last"]["SEN"]["participation"]
    if rows[2][2] != f"{rk['global']} of {rk['global_n']}":
        errs.append("s5-rank-table: participation rank text differs from tiva.json")
    if charts["s5-rank-table"]["rank"]["regional_n"] != T["n_ssa"] or T["n_ssa"] != 8:
        errs.append("regional N for TiVA should be the 8 Sub-Saharan economies (G1.2)")
    va = charts["s5-value-added-vs-gross"]["data"]["series"]
    dva_last = va[0]["y"][-1]
    fva_last = va[1]["y"][-1]
    if abs(dva_last + fva_last - round(sen1["gross_exports"])) > 1.5:
        errs.append("s5-value-added-vs-gross: DVA + FVA != gross exports beyond rounding")
    R = json.loads((OUT / "results" / "sources.json").read_text(encoding="utf-8"))
    fwc = charts["s5-forwardness-country"]["data"]["series"]
    sen_oecd = next(s for s in fwc if s["iso3"] == "SEN" and "OECD" in s["name"])
    if sen_oecd["y"][-1] != R["forwardness"]["sen_oecd_last"]:
        errs.append("s5-forwardness-country: SEN OECD last value differs from sources.json")
    if any(v >= 0 for v in sen_oecd["y"]):
        errs.append("s5-forwardness-country: a SEN OECD-table value is not negative, check the takeaway wording")
    for c in charts.values():
        for s in walk_strings([c["note"], c["takeaway"]]):
            if re.search(r"\bupstream\b", s) and "Eora" in s and "TiVA" not in s and "OECD" not in s and "G1.2" not in s:
                errs.append(f"{c['id']}: text calls something upstream from Eora without the OECD contrast (G1.2 watch item)")

    # takeaways.md references
    tk = (OUT / "takeaways.md").read_text(encoding="utf-8")
    if "—" in tk or ";" in tk:
        errs.append("takeaways.md: em dash or semicolon")
    for cid in set(re.findall(r"s5-[a-z0-9-]+", tk)):
        if cid not in charts:
            errs.append(f"takeaways.md names a chart that does not exist: {cid}")
    for row in ("5.1", "5.2", "5.3", "5.4"):
        if f"| {row} " not in tk:
            errs.append(f"takeaways.md has no row {row}")
    used = set()
    for cid in charts:
        if cid in tk:
            used.add(cid)
    unused = sorted(set(charts) - used)
    if unused:
        print("charts not named in takeaways.md:", unused)

    print(f"checked {len(files)} s5 chart files")
    if errs:
        for e in errs:
            print("FAIL", e)
        return 1
    print("all section 5 checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
