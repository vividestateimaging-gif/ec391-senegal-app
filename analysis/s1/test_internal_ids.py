"""Test the section 1 internal-id guard in common.py (Gate 2, D11). Read-only: it writes nothing.

1. _walk_ids() passes every charts/s1-*.json, allows checklist ids (X1) only inside rubric_rows and ids only inside
   pending_clearance, and stops on an id anywhere else.
2. check_site_text() passes analysis/s1/takeaways.md as built and stops on an id or a process word.
3. The guard's pattern catches every sample that the finder's own pattern (read from scripts/find_internal_ids.py)
   catches, so a passing build cannot leave a chart or takeaways line for the finder to list.
Run: .venv/bin/python analysis/s1/test_internal_ids.py   (after run_all.py)
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

ROOT = HERE.parents[1]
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


# 1. charts
files = sorted(c.CHARTS.glob("s1-*.json"))
bad = [f.stem for f in files if stops(c._walk_ids, json.loads(f.read_text(encoding="utf-8")), f.stem)]
check(f"guard passes all {len(files)} s1 charts", not bad and len(files) > 0, f"stopped on {bad}")
base = {"id": "s1-test", "note": "plain words", "rubric_rows": ["1.1", "X1"], "pending_clearance": ["G1.10"]}
check("X1 allowed inside rubric_rows, G1.10 allowed in pending_clearance", not stops(c._walk_ids, base, "s1-test"))
check("X1 stopped in a note", stops(c._walk_ids, {**base, "note": "see X1"}, "s1-test"))
check("D9 stopped in a table cell", stops(c._walk_ids, {**base, "data": {"rows": [["a", "per D9"]]}}, "s1-test"))
check("G1.10 stopped in rubric_rows", stops(c._walk_ids, {**base, "rubric_rows": ["1.1", "G1.10"]}, "s1-test"))

# 2. takeaways and text
tk = (c.OUT / "takeaways.md").read_text(encoding="utf-8")
check(f"check_site_text passes analysis/s1/takeaways.md ({len(tk.splitlines())} lines)",
      not stops(c.check_site_text, tk, "takeaways"))
for s in ("as decided in D9", "fixed in F-20261118-1", "see the orchestrator", "per DECISIONS.md", "gate 2 review",
          "Wave 1 pull", "task T4.1a", "row X2"):
    check(f"check_site_text stops on {s!r}", stops(c.check_site_text, s, "test"))

# 3. the guard catches at least what the finder catches
src = (ROOT / "scripts" / "find_internal_ids.py").read_text(encoding="utf-8")
m = re.search(r'^INTERNAL_ID = re\.compile\(r"(.+?)"\)', src, flags=re.M)
check("finder pattern found in scripts/find_internal_ids.py", bool(m))
if m:
    finder = re.compile(m.group(1))
    samples = ["G1.9", "G1.10", "T1.5", "T4.1a", "D-ANSD", "D11", "D4", "F-20261124-1", "X1", "X2", "Wave 1",
               "Gate 2", "Gate 12"]
    missed = [s for s in samples if finder.search(s) and not c.INTERNAL_ID.search(s)]
    check("guard pattern catches every finder sample", not missed, f"missed {missed}")
    clean = ["G20", "2026-11-10", "s1-facts-table", "SP.POP.TOTL", "NY.GDP.PCAP.CD", "HDI 2023", "PWT 11.0"]
    false_hits = [s for s in clean if c.INTERNAL_ID.search(s)]
    check("guard pattern leaves plain tokens alone", not false_hits, f"hit {false_hits}")

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
