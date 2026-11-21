"""Test the plain-words guard in common.py (print-only, writes nothing).

1. check_text() stops on the two sentences the guard was added for (the old United Kingdom row of
   s6-rank-exclusions and the old takeaways.md intro) and passes their plain-words versions as built now.
2. check_internal_ids() stops on an id anywhere in a chart, but not inside pending_clearance.
3. Ordinary words that contain the patterns do not trip it.
4. No string in the current charts/s6-*.json (outside pending_clearance) and no line of takeaways.md trips it.
Prints PASS/FAIL per check. Exit code 1 if any check fails.
Run: .venv/bin/python analysis/s6/test_plain_words.py
"""
from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402
import exclusions as ex  # noqa: E402

fails = 0


def check(label: str, ok: bool) -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label)
    fails += 0 if ok else 1


def text_stops(s: str) -> bool:
    try:
        c.check_text(s, "test")
    except ValueError:
        return True
    return False


def chart_stops(chart: dict) -> bool:
    try:
        c.check_internal_ids(chart)
    except ValueError:
        return True
    return False


# 1. the two sentences this guard was added for, before and after
OLD_UK = "UNCTAD calls it both a large market and an investment hub. Kept in the ranks, listed for Gate 2"
OLD_INTRO = "Every share of GDP divides by WDI GDP (Gate 1, G1.3). 2025 values are preliminary and shown apart (G1.4)."
check("old UK reason is stopped", text_stops(OLD_UK))
check("old takeaways intro sentence is stopped", text_stops(OLD_INTRO))
uk = next(e for e in ex.entries() if e["iso3"] == "GBR")
check(f"new UK reason passes: {uk['reason']!r}", not text_stops(uk["reason"]))
tk = (c.OUT / "takeaways.md").read_text(encoding="utf-8").splitlines()
intro = next(ln for ln in tk if ln.startswith("Rendered by"))
check("new takeaways intro passes", not text_stops(intro))

# 2. the walk over a whole chart
base = {"id": "s6-test", "note": "plain words", "pending_clearance": ["G1.9"]}
check("an id inside pending_clearance only passes", not chart_stops(base))
check("an id in a table cell is stopped", chart_stops(dict(base, data={"rows": [["a", "see T2.7"]]})))
check("an id in a source name is stopped", chart_stops(dict(base, sources=[{"name": "decision D7"}])))
check("a process word in a series name is stopped", chart_stops(dict(base, data={"series": [{"name": "Wave 1 pull"}]})))

# 3. no false alarms on ordinary words
for s in ("Sub-Saharan aggregate 2024", "a microwave 3 times", "capital spending", "UNCTAD World Investment Report 2019, "
          "annex table 1, note a, PDF p.230", "World Bank WDI, SP.POP.TOTL", "Table 1.2", "G20 members", "BPM6"):
    check(f"ordinary text passes: {s!r}", not text_stops(s))

# 4. the outputs on disk
for p in sorted(c.CHARTS.glob("s6-*.json")):
    check(f"{p.stem}: no internal id outside pending_clearance",
          not chart_stops(json.loads(p.read_text(encoding="utf-8"))))
check(f"takeaways.md: no internal id in its {len(tk)} lines", not any(c.INTERNAL_ID.search(ln) for ln in tk))

print(f"\n{fails} check(s) failed")
sys.exit(1 if fails else 0)
