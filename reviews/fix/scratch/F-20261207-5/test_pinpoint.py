"""Read-only test of check_pinpoint in scripts/t16_profile_data.py (F-20261207-5, decision 3).

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261207-5/test_pinpoint.py
The pinpoint as written must pass, and a wrong page, a wrong paragraph number or a quote from elsewhere must stop.
"""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("t16", ROOT / "scripts" / "t16_profile_data.py")
t16 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t16)

path = t16.SRC["BCEAO-RPM2603"][2]
page, para, opening, quote = t16.PINPOINTS[("E12", "BCEAO-RPM2603")]


def stops(*args) -> bool:
    try:
        t16.check_pinpoint(*args)
    except SystemExit:
        return True
    return False


cases = [
    ("as written passes", not stops(path, page, para, opening, quote)),
    ("page 43 stops", stops(path, page - 1, para, opening, quote)),
    ("page 45 stops", stops(path, page + 1, para, opening, quote)),
    ("paragraph 111 stops", stops(path, page, "111", opening, quote)),
    ("paragraph 113 stops", stops(path, page, "113", opening, quote)),
    ("a quote not on the page stops", stops(path, page, para, opening, "GAZ NATUREL LIQUEFIE")),
]
fails = 0
for label, ok in cases:
    print(("PASS " if ok else "FAIL ") + label)
    fails += not ok
print(f"{fails} failure(s)")
sys.exit(1 if fails else 0)
