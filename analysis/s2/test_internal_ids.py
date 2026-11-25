"""Test the section 2 internal-id guard in common.py (Gate 2, D11). Read-only: it writes nothing.

1. check_internal_ids() passes every charts/s2-*.json, allows checklist ids (X1) only inside rubric_rows and ids only
   inside pending_clearance, and stops on an id anywhere else (series names, sources and rank labels too).
2. check_text() passes every line of analysis/s2/takeaways.md as built and stops on an id or a process word.
3. The guard's pattern catches every sample that the finder's own pattern (read from scripts/find_internal_ids.py)
   catches, so a passing build cannot leave a chart or takeaways line for the finder to list.
Run: .venv/bin/python analysis/s2/test_internal_ids.py   (after run_all.py)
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


# 1. charts
files = sorted(c.CHARTS.glob("s2-*.json"))
bad = [f.stem for f in files if stops(c.check_internal_ids, json.loads(f.read_text(encoding="utf-8")))]
check(f"guard passes all {len(files)} s2 charts", not bad and len(files) > 0, f"stopped on {bad}")
base = {"id": "s2-test", "note": "plain words", "rubric_rows": ["2.7", "X1"], "pending_clearance": ["G1.6"]}
check("X1 allowed inside rubric_rows, G1.6 allowed in pending_clearance", not stops(c.check_internal_ids, base))
check("X1 stopped in a note", stops(c.check_internal_ids, {**base, "note": "see X1"}))
check("D10 stopped in a series name", stops(c.check_internal_ids, {**base, "data": {"series": [{"name": "rule D10"}]}}))
check("G1.7 stopped in a rank label", stops(c.check_internal_ids, {**base, "rank": {"index": "B-READY (G1.7)"}}))
check("T1.1 stopped in a source name", stops(c.check_internal_ids, {**base, "sources": [{"name": "pulled by T1.1"}]}))
check("G1.6 stopped in rubric_rows", stops(c.check_internal_ids, {**base, "rubric_rows": ["2.2", "G1.6"]}))

# 2. takeaways lines and text fields
tk = (c.OUT / "takeaways.md").read_text(encoding="utf-8").splitlines()
bad = [i for i, ln in enumerate(tk, 1) if stops(c.check_text, ln, f"line {i}")]
check(f"check_text passes all {len(tk)} lines of analysis/s2/takeaways.md", not bad, f"stopped on lines {bad}")
for s in ("as decided in D10", "fixed in F-20261118-2", "see the orchestrator", "per DECISIONS.md", "gate 2 review",
          "Wave 1 pull", "task T4.1a"):
    check(f"check_text stops on {s!r}", stops(c.check_text, s, "test"))
check("the old stale class-links sentence is gone",
      not any("has not been taught yet" in ln for ln in tk))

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
    clean = ["G20", "G2", "2026-11-10", "s2-wgi-radar", "IC.BRE.P1.RF", "TRD.ACRS.BRDR.RK.DB19",
             "IC.BUS.EASE.DFRN.XQ.DB1719", "Doing Business 2020", "LPI 2023", "Section IV.B", "Problem Set 1"]
    false_hits = [s for s in clean if c.INTERNAL_ID.search(s)]
    check("guard pattern leaves plain tokens alone", not false_hits, f"hit {false_hits}")

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
