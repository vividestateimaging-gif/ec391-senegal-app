"""Test the section 7 internal-id guard in common.py (Gate 2, D11). Read-only: it writes nothing.

1. check_internal_ids_line() stops on the four takeaways lines that scripts/find_internal_ids.py flagged on Nov 24
   (shortened here to the words that held the ids) and passes every line of analysis/s7/takeaways.md as built.
2. check_internal_ids() passes every charts/s7-*.json, allows checklist ids (X1) only inside rubric_rows, and stops
   on an id anywhere else.
3. The guard's pattern catches every sample that the finder's own pattern (read from scripts/find_internal_ids.py)
   catches, so a passing build cannot leave a line or chart for the finder to list.
4. The file-path guard (plain words everywhere, Cayden's decision of 1 Dec 2026) passes every charts/s7-*.json,
   stops on the four paths that were in s7 charts before 7 Dec 2026, and leaves the script field and source URLs alone.
Run: .venv/bin/python analysis/s7/test_internal_ids.py   (after run_all.py)
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

fails = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    fails += not ok


def stops(fn, *args) -> bool:
    try:
        fn(*args)
    except ValueError:
        return True
    return False


# 1. takeaways lines
OLD = {"line 3": "Facts from official texts (G1.9) are marked as pending clearance in the text.",
       "line 36": "data/MANIFEST.csv has a stale row for data/clean/policy_bits.csv (task T1.5, header only).",
       "line 41": "## Pending clearance (G1.9)",
       "line 43": "Official texts await the professor's clearance (DECISIONS.md G1.9)."}
for where, line in OLD.items():
    check(f"guard stops on the old takeaways {where}", stops(c.check_internal_ids_line, line, where))
check("guard stops on an id inside inline code", stops(c.check_internal_ids_line, "see `G1.9`", "code"))
check("guard ignores an id-like token inside a URL", not stops(c.check_internal_ids_line,
                                                              "(source: https://example.org/G1.9/T1.5)", "url"))
check("guard ignores the switch name G19_STATUS", not stops(c.check_internal_ids_line, "`G19_STATUS` is set", "s"))
tk = (c.OUT / "takeaways.md").read_text(encoding="utf-8").splitlines()
bad = [i for i, ln in enumerate(tk, 1) if stops(c.check_internal_ids_line, ln, f"line {i}")]
check(f"guard passes all {len(tk)} lines of analysis/s7/takeaways.md", not bad, f"stopped on lines {bad}")

# 2. charts
files = sorted(c.CHARTS.glob("s7-*.json"))
bad = [f.stem for f in files if stops(c.check_internal_ids, json.loads(f.read_text(encoding="utf-8")))]
check(f"guard passes all {len(files)} s7 charts", not bad and len(files) > 0, f"stopped on {bad}")
base = {"id": "s7-test", "note": "plain words", "rubric_rows": ["7.1", "X1"], "pending_clearance": ["G1.9"]}
check("X1 allowed inside rubric_rows, G1.9 allowed in pending_clearance", not stops(c.check_internal_ids, base))
check("X1 stopped in a note", stops(c.check_internal_ids, {**base, "note": "see X1"}))
check("D11 stopped in a takeaway", stops(c.check_internal_ids, {**base, "takeaway": "as D11 says"}))
check("G1.9 stopped in rubric_rows", stops(c.check_internal_ids, {**base, "rubric_rows": ["7.2", "G1.9"]}))

# 3. the guard catches at least what the finder catches
src = (c.ROOT / "scripts" / "find_internal_ids.py").read_text(encoding="utf-8")
m = re.search(r'^INTERNAL_ID = re\.compile\(r"(.+?)"\)', src, flags=re.M)
check("finder pattern found in scripts/find_internal_ids.py", bool(m))
if m:
    finder = re.compile(m.group(1))
    samples = ["G1.9", "G1.10", "T1.5", "T4.1a", "D-ANSD", "D11", "D4", "F-20261124-1", "X1", "X2", "Wave 1",
               "Gate 2", "Gate 12"]
    missed = [s for s in samples if finder.search(s) and not c.INTERNAL_ID.search(s)]
    check("guard pattern catches every finder sample", not missed, f"missed {missed}")
    clean = ["G19_STATUS", "G20", "HS 67", "CFAF 100 million", "2026-11-08", "s7-agreements", "WAEMU"]
    false_hits = [s for s in clean if c.INTERNAL_ID.search(s)]
    check("guard pattern leaves plain tokens alone", not false_hits, f"hit {false_hits}")

# 4. file paths
bad = [f.stem for f in files if stops(c.check_file_paths, json.loads(f.read_text(encoding="utf-8")))]
check(f"path guard passes all {len(files)} s7 charts", not bad and len(files) > 0, f"stopped on {bad}")
old_paths = {"note": "from data/clean/fdi_by_source.csv, the file section 6 uses",
             "source name": "World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list)",
             "takeaway": "as listed in config/peers.json", "column": "Partner (policy_bits.csv)"}
for where, text in old_paths.items():
    chart = {**base, "sources": [{"name": text, "url": "https://example.org", "retrieved": "2026-11-07"}]} \
        if where == "source name" else {**base, "data": {"columns": [text], "rows": []}} if where == "column" \
        else {**base, where: text}
    check(f"path guard stops on an old path in a {where}", stops(c.check_file_paths, chart))
addr = {**base, "script": "analysis/s7/agreements.py",
        "sources": [{"name": "BCEAO, chronology", "url": "https://example.org/data/raw/Chronologie.pdf",
                     "retrieved": "2026-11-07"}]}
check("path guard leaves the script field and source URLs alone", not stops(c.check_file_paths, addr))
plain = {**base, "note": "Metadata/regions, HS 67, Law 2017-06, s7-agreements, 30% value added, e.g. WAEMU."}
check("path guard leaves plain text alone", not stops(c.check_file_paths, plain))

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
