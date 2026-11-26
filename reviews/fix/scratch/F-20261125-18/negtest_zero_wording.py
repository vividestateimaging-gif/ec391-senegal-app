"""Negative test for the two zero-wording checks in analysis/s6/check_numbers.py (the by-source note check and the
"no section 6 text says a zero shows no bar" guard). Each broken input must make the targeted check FAIL, and the
current outputs must pass.

Mutates chart dicts and the clean fdi_by_source table in memory. Nothing in charts/, analysis/, content/ or data/ is
written. For the two text-file cases it points check_numbers at copies in tmp_text/ inside this scratch folder (removed
at the end).
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261125-18/negtest_zero_wording.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
S6 = ROOT / "analysis" / "s6"
sys.path.insert(0, str(S6))
spec = importlib.util.spec_from_file_location("cn", S6 / "check_numbers.py")
cn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cn)
REAL_CHART, REAL_RD, REAL_ROOT, REAL_HERE = cn.chart, cn.rd, cn.ROOT, cn.HERE

NOTE_CHECK = "by-source note:"
GUARD = "says a zero shows no bar"
NEW = "A figure of zero shows as a '0' at the axis: Indonesia reports zero for the end of 2024."
OLD = "A figure of zero shows no bar either: Indonesia reports zero for the end of 2024."

# copies of the two text files for the text cases: tmp_text/<case>/{takeaways.md, content/s6.md, data/MANIFEST.csv}
TMP = HERE / "tmp_text"


def text_copy(case: str, takeaways_extra: str = "", content_extra: str = "") -> str:
    base = TMP / case
    (base / "content").mkdir(parents=True, exist_ok=True)
    (base / "data").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "data" / "MANIFEST.csv", base / "data" / "MANIFEST.csv")
    (base / "takeaways.md").write_text((S6 / "takeaways.md").read_text(encoding="utf-8") + takeaways_extra,
                                       encoding="utf-8")
    (base / "content" / "s6.md").write_text((ROOT / "content" / "s6.md").read_text(encoding="utf-8") + content_extra,
                                            encoding="utf-8")
    return case


def run(label, chart_mut=None, rd_mut=None, text_from=None, expect=()) -> bool:
    def chart(cid):
        c = REAL_CHART(cid)
        if chart_mut:
            chart_mut(cid, c)
        return c

    def rd(name, **kw):
        d = REAL_RD(name, **kw)
        return rd_mut(name, d) if rd_mut else d

    cn.chart, cn.rd = chart, rd
    cn.ROOT, cn.HERE = (TMP / text_from, TMP / text_from) if text_from else (REAL_ROOT, REAL_HERE)
    cn.fails = 0
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            cn.main()
        crash = ""
    except Exception as e:  # a crash is reported, never counted as a pass
        crash = f"{type(e).__name__}: {e}"
    fails = [ln for ln in buf.getvalue().splitlines() if ln.startswith("FAIL")]
    hit = [e for e in expect if any(e in ln for ln in fails)]
    ok = (not crash) and ((not expect and not fails) or (expect and len(hit) == len(expect)))
    print(f"{'OK  ' if ok else 'BAD '} {label}: {len(fails)} FAIL line(s){' CRASH ' + crash if crash else ''}")
    for ln in fails:
        print("      ", ln[:150])
    return ok


def note(cid, old, new):
    def m(c_id, c):
        if c_id == cid:
            assert old in c["note"], (cid, old)
            c["note"] = c["note"].replace(old, new)
    return m


def idn_not_zero(name, d):
    """The clean file with Indonesia's partners' figure for end-2024 as 5.0 (no flag): no bar is a zero any more."""
    if name != "fdi_by_source.csv":
        return d
    d = d.copy()
    m = ((d["iso3"] == "SEN") & d["source"].str.startswith("IMF DIP") & (d["measure"] == "inward_position")
         & d["data_type"].str.startswith("derived") & (d["year"] == 2024) & (d["counterpart_iso3"] == "IDN"))
    assert m.sum() == 1, m.sum()
    d.loc[m, "value"] = 5.0
    d.loc[m, "flag"] = float("nan")
    return d


results = [
    run("baseline: current outputs pass"),
    run("by-source note: the old wording ('shows no bar either')", note("s6-stock-by-source", NEW, OLD),
        expect=(NOTE_CHECK, GUARD)),
    run("by-source note: zero sentence dropped while Indonesia's bar is 0", note("s6-stock-by-source", " " + NEW, ""),
        expect=(NOTE_CHECK,)),
    run("by-source note: zero sentence names the wrong economy",
        note("s6-stock-by-source", "Indonesia reports zero", "Spain reports zero"), expect=(NOTE_CHECK,)),
    run("by-source note: missing-bar sentence says a gap may be a zero",
        note("s6-stock-by-source",
             "A missing bar means that view has no figure for the economy: it is not listed, or its figure is "
             "confidential.",
             "A missing bar means that view has no separate figure for the economy: not listed, reported as zero, "
             "or confidential."), expect=(NOTE_CHECK,)),
    run("by-source note: names Indonesia although no bar is a zero (clean file changed in memory)",
        rd_mut=idn_not_zero, expect=(NOTE_CHECK,)),
    run("guard: another chart's note says a zero shows no bar",
        note("s6-greenfield-ma", "Neither is balance of payments FDI",
             "A figure of zero shows no bar. Neither is balance of payments FDI"), expect=(GUARD,)),
    run("guard: content/s6.md says a zero shows no bar",
        text_from=text_copy("content", content_extra="\nA figure of zero shows no bar either.\n"), expect=(GUARD,)),
    run("guard: takeaways.md says a zero shows no bar",
        text_from=text_copy("takeaways", takeaways_extra="\nA zero shows no bar.\n"), expect=(GUARD,)),
    run("text copies unchanged pass", text_from=text_copy("same")),
]
cn.chart, cn.rd, cn.ROOT, cn.HERE = REAL_CHART, REAL_RD, REAL_ROOT, REAL_HERE
shutil.rmtree(TMP)
print(f"\n{sum(results)} of {len(results)} cases behaved as expected")
sys.exit(0 if all(results) else 1)
