"""Negative test for the zero checks in analysis/s6/check_numbers.py: each mutation must make the targeted check FAIL.

Mutates the chart and facts dicts in memory (nothing in charts/ or analysis/ is written). For the two text files it
points check_numbers at copies in this scratch folder: the HEAD takeaways.md and content/s6.md (old wording).
Run: .venv/bin/python reviews/fix/scratch/F-20261125-14/negtest_checks.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
S6 = ROOT / "analysis" / "s6"
sys.path.insert(0, str(S6))
spec = importlib.util.spec_from_file_location("cn", S6 / "check_numbers.py")
cn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cn)
REAL_CHART, REAL_FACTS, REAL_ROOT, REAL_HERE = cn.chart, cn.facts, cn.ROOT, cn.HERE

# copies for the text tests: HEAD versions (old wording) in tmp_head/, current ones in tmp_now/
for tag, rev in (("tmp_head", "HEAD"), ("tmp_now", None)):
    base = HERE / tag
    (base / "content").mkdir(parents=True, exist_ok=True)
    (base / "data").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "data" / "MANIFEST.csv", base / "data" / "MANIFEST.csv")
    for rel, dest in (("analysis/s6/takeaways.md", base / "takeaways.md"), ("content/s6.md", base / "content" / "s6.md")):
        if rev:
            dest.write_text(subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{rel}"], capture_output=True,
                                           text=True, check=True).stdout, encoding="utf-8")
        else:
            shutil.copyfile(ROOT / rel, dest)


def series_of(c: dict, name: str) -> dict:
    return next(s for s in c["data"]["series"] if s["name"] == name)


def run(label: str, chart_mut=None, facts_mut=None, text_from: str | None = None, expect: tuple[str, ...] = ()) -> bool:
    def chart(cid):
        c = REAL_CHART(cid)
        if chart_mut:
            chart_mut(cid, c)
        return c

    def facts(name):
        f = REAL_FACTS(name)
        if facts_mut:
            facts_mut(name, f)
        return f

    cn.chart, cn.facts = chart, facts
    cn.ROOT, cn.HERE = (HERE / text_from, HERE / text_from) if text_from else (REAL_ROOT, REAL_HERE)
    cn.fails = 0
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            cn.main()
        crash = ""
    except Exception as e:  # a crash is a failure to report cleanly
        crash = f"{type(e).__name__}: {e}"
    fails = [ln for ln in buf.getvalue().splitlines() if ln.startswith("FAIL")]
    hit = [e for e in expect if any(e in ln for ln in fails)]
    ok = (not expect and not fails and not crash) or (expect and len(hit) == len(expect) and not crash)
    print(f"{'OK  ' if ok else 'BAD '} {label}: {len(fails)} FAIL line(s){' CRASH ' + crash if crash else ''}")
    for ln in fails:
        print("      ", ln[:140])
    return ok


def set_point(cid, iso, x, y):
    def m(c_id, c):
        if c_id == cid:
            s = next(s for s in c["data"]["series"] if s.get("iso3") == iso)
            s["y"][s["x"].index(x)] = y
    return m


def set_bar(series_idx, label, y):
    def m(c_id, c):
        if c_id == "s6-stock-by-source":
            s = c["data"]["series"][series_idx]
            s["y"][s["x"].index(label)] = y
    return m


def replace_note(cid, old, new):
    def m(c_id, c):
        if c_id == cid:
            assert old in c["note"], (cid, old)
            c["note"] = c["note"].replace(old, new)
    return m


def mirror_cell(name, val):
    def m(c_id, c):
        if c_id == "s6-stock-source-mirror":
            row = next(r for r in c["data"]["rows"] if r[0] == name)
            row[2] = val
    return m


results = [
    run("baseline: current outputs pass"),
    run("trend: Australia 2011 drawn as a gap", set_point("s6-stock-source-trend", "AUS", 2011, None),
        expect=("trend: every point matches",)),
    run("trend: Netherlands 2016 (not listed) drawn as zero", set_point("s6-stock-source-trend", "NLD", 2016, 0.0),
        expect=("trend: every point matches",)),
    run("trend note: old wording", replace_note("s6-stock-source-trend",
        "In the years it reported, an economy with no point was not listed separately, and a point at zero is a figure "
        "Senegal reported as zero (Australia in 2011-2012 and the Netherlands in 2012). ",
        "An economy with no point in a year has no separate figure that year: it was not listed, or reported as zero. "),
        expect=("trend note",)),
    run("trend note: a zero point left unnamed", replace_note("s6-stock-source-trend", " and the Netherlands in 2012", ""),
        expect=("trend note",)),
    run("by-source: Indonesia's zero drawn as a gap", set_bar(1, "Indonesia", None),
        expect=("by-source: every bar matches",)),
    run("by-source: Portugal (not in Senegal's report) drawn as zero", set_bar(0, "Portugal", 0.0),
        expect=("by-source: every bar matches",)),
    run("by-source note: old wording", replace_note("s6-stock-by-source",
        "A missing bar means that view has no figure for the economy: it is not listed, or its figure is confidential. "
        "A figure of zero shows no bar either: Indonesia reports zero for the end of 2024.",
        "A missing bar means that view has no separate figure for the economy: not listed, reported as zero, or "
        "confidential."), expect=("by-source note",)),
    run("by-source facts: a zero among the top economies",
        facts_mut=lambda n, f: f["derived_top"].__setitem__(-1, {"iso3": "IDN", "name": "Indonesia", "value": 0.0,
                                                                  "share": 0.0}) if n == "sources" else None,
        expect=("by-source: top economies recomputed",)),
    run("mirror: Indonesia shown as not reported", mirror_cell("Indonesia", "not reported"),
        expect=("mirror: partner column",)),
    run("mirror note: zero unexplained", replace_note("s6-stock-source-mirror",
        "A 0.0 is a reported zero, not a small figure rounded down: Indonesia reports zero for the end of 2022. ", ""),
        expect=("mirror note",)),
    run("facts: zeros_kept false", facts_mut=lambda n, f: f.__setitem__("zeros_kept", False) if n == "sources" else None,
        expect=("facts: zeros_kept",)),
    run("facts: UK zero year counted as published",
        facts_mut=lambda n, f: f["derived_flags_big3"]["GBR"].update(value_years=[2015, 2017], zero_years=[])
        if n == "sources" else None, expect=("GBR: years reported as zero",)),
    run("text: HEAD takeaways.md and content/s6.md (old wording)", text_from="tmp_head",
        expect=("takeaways.md: the mirror-data line", "content/s6.md: a gap means not listed")),
    run("text: current copies pass", text_from="tmp_now"),
]
cn.chart, cn.facts, cn.ROOT, cn.HERE = REAL_CHART, REAL_FACTS, REAL_ROOT, REAL_HERE
for tag in ("tmp_head", "tmp_now"):
    shutil.rmtree(HERE / tag)
print(f"\n{sum(results)} of {len(results)} cases behaved as expected")
sys.exit(0 if all(results) else 1)
