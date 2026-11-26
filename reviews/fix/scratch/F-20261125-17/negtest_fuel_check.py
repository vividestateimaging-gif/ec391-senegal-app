"""F-20261125-17 scratch: negative tests for verify_outputs.fuel_share_problems().

Mutates copies of the chart and results in memory and checks that each broken input trips the check,
while the current outputs pass. Writes nothing.

Run: .venv/bin/python reviews/fix/scratch/F-20261125-17/negtest_fuel_check.py
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "analysis" / "s4"))
import verify_outputs as vo  # noqa: E402  (importing runs only the module-level setup, not main())

chart = json.loads((ROOT / "charts" / "s4-fuel-share.json").read_text(encoding="utf-8"))
res = json.loads((ROOT / "analysis" / "s4" / "results" / "rca.json").read_text(encoding="utf-8"))


def set_pt(c, iso3, year, val):
    for s in c["data"]["series"]:
        if s.get("iso3") == iso3:
            s["y"][s["x"].index(year)] = val
            return
    raise KeyError(iso3)


def get_pt(c, iso3, year):
    for s in c["data"]["series"]:
        if s.get("iso3") == iso3:
            return s["y"][s["x"].index(year)]
    raise KeyError(iso3)


def drop_iso3(c, iso3):
    for s in c["data"]["series"]:
        if s.get("iso3") == iso3:
            del s["iso3"]
            return


def run(mutate):
    c, r = copy.deepcopy(chart), copy.deepcopy(res)
    mutate(c, r)
    return vo.fuel_share_problems(c, r)[0]


cases = [
    ("GNB 2007 zero -> null (the old bug)", lambda c, r: set_pt(c, "GNB", 2007, None)),
    ("SLE 2003 zero -> null", lambda c, r: set_pt(c, "SLE", 2003, None)),
    ("GNB 2007 zero -> 0.1", lambda c, r: set_pt(c, "GNB", 2007, 0.1)),
    ("SEN 2024 (a real value) -> null", lambda c, r: set_pt(c, "SEN", 2024, None)),
    ("SEN 2024 31.0 -> 31.1", lambda c, r: set_pt(c, "SEN", 2024, round(get_pt(c, "SEN", 2024) + 0.1, 1))),
    ("SSF 2010 aggregate + 0.1", lambda c, r: set_pt(c, "SSF", 2010, round(get_pt(c, "SSF", 2010) + 0.1, 1))),
    ("WLD 2010 world + 0.1", lambda c, r: set_pt(c, "WLD", 2010, round(get_pt(c, "WLD", 2010) + 0.1, 1))),
    ("MLI 2003 (rounds to 0.0 but fuels present) -> null", lambda c, r: set_pt(c, "MLI", 2003, None)),
    ("note count 9 -> 8", lambda c, r: c.__setitem__("note", c["note"].replace("(9 points among", "(8 points among"))),
    ("note count sentence removed", lambda c, r: c.__setitem__("note", vo.ZERO_COUNT.sub("", c["note"]))),
    ("note gap sentence removed", lambda c, r: c.__setitem__("note", c["note"].replace(vo.GAP_SENTENCE, ""))),
    ("results zero_fuel_points drops one", lambda c, r: r["fuel"]["zero_fuel_points"].pop()),
    ("results zero_fuel_points adds a fake point", lambda c, r: r["fuel"]["zero_fuel_points"].append(["SEN", 2003])),
    ("results fuel block missing", lambda c, r: r.pop("fuel")),
    ("GNB series loses its iso3", lambda c, r: drop_iso3(c, "GNB")),
    ("a whole series removed (GNB)", lambda c, r: c["data"]["series"].__delitem__([s.get("iso3") for s in c["data"]["series"]].index("GNB"))),
]

base_p, base_i = vo.fuel_share_problems(chart, res)
ok = not base_p
print(f"current outputs: {'PASS (0 problems)' if ok else 'FAIL ' + str(base_p)}")
for line in base_i:
    print("  info:", line)
n_ok = int(ok)
for name, mut in cases:
    probs = run(mut)
    tripped = bool(probs)
    n_ok += int(tripped)
    print(f"{'tripped ' if tripped else 'MISSED  '} {name}: {probs[0] if probs else ''}{' (+%d more)' % (len(probs) - 1) if len(probs) > 1 else ''}")
total = len(cases) + 1
print(f"{n_ok} of {total} cases behave as expected")
sys.exit(0 if n_ok == total else 1)
