"""Tests for the wider internal-id checks in scripts/check_content.py and scripts/find_internal_ids.py (F-20261118-4).

Usage: .venv/bin/python scripts/F-20261118-4/test_checkers.py
check_content.py is loaded as a module and pointed at a temporary folder outside the repo, so no page is written in
content/. find_internal_ids.py's pattern is tested on strings. Prints PASS/FAIL per case. Exit code 1 if any fails.
"""
import importlib.util
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
fails = 0


def check(label, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + label)
    if not ok:
        fails += 1


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cc = load("check_content")
PAGE = """# Test page

## X2 The verdict so far: Dutch disease with the CFA peg twist

Body line with X1, Wave 1 and Gate 2 in it (s9-debt).

Old ids still caught: G1.6, T1.3 and D-ANSD (s9-debt).

New ids: T4.1a, F-20261118-4 and D11 (s9-debt).

Lowercase x2, wave 1 and gate 2 are not ids (s9-debt).

Not ids either: G20, G7, HS 2709, 2x2, a 10x2 grid and `X2` in code (s9-debt).

An em dash — and a semicolon; still fail (s9-debt).
"""

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "testpage.md").write_text(PAGE, encoding="utf-8")
    cc.CONTENT = Path(tmp)
    errors, warnings = cc.check_page("testpage", cc.load_charts(), cc.load_corpus())

ids = [w for w in warnings if "internal id" in w]


def warned(line, hit, heading=False):
    want = "line %d: internal id %s" % (line, hit)
    return any(w.startswith(want) and (("in a heading" in w) == heading) for w in ids)


check("heading '## X2 ...' is flagged as a heading hit", warned(3, "X2", heading=True))
check("X1 in body is flagged", warned(5, "X1"))
check("Wave 1 in body is flagged", warned(5, "Wave 1"))
check("Gate 2 in body is flagged", warned(5, "Gate 2"))
check("old pattern kept: G1.6, T1.3, D-ANSD", all(warned(7, h) for h in ("G1.6", "T1.3", "D-ANSD")))
check("new: T4.1a, F-20261118-4, D11", all(warned(9, h) for h in ("T4.1a", "F-20261118-4", "D11")))
check("case-sensitive: lowercase x2, wave 1, gate 2 not flagged", not any(w.startswith("line 11:") for w in ids))
check("no false hit on G20, G7, HS 2709, 2x2, 10x2 or `X2` in code", not any(w.startswith("line 13:") for w in ids))
check("em dash still an error", any("em dash" in e for e in errors))
check("semicolon still an error", any("semicolon" in e for e in errors))
check("exactly the expected id warnings (10)", len(ids) == 10)
for w in ids:
    print("      " + w)

# find_internal_ids.py: same pattern, plus the rubric_rows rule and prose stripping for takeaways.
src = (ROOT / "scripts" / "find_internal_ids.py").read_text(encoding="utf-8")
pat = re.compile(re.search(r'INTERNAL_ID = re\.compile\(r"(.+?)"\)', src).group(1))
row = re.compile(re.search(r'CHECKLIST_ROW = re\.compile\(r"(.+?)"\)', src).group(1))
check("find_internal_ids pattern equals check_content's", pat.pattern == cc.INTERNAL_ID.pattern)
check("find_internal_ids flags X2, Wave 3, Gate 2 in text",
      pat.findall("## X2 heading, Wave 3 and Gate 2") == ["X2", "Wave 3", "Gate 2"])
check("rubric_rows rule skips X2 only", bool(row.match("X2")) and not row.match("G1.3") and not row.match("9.2"))
fid = load("find_internal_ids")  # running it prints its listing, which is checked by hand in the progress file
check("takeaways prose stripping drops code spans and URLs",
      fid.INTERNAL_ID.findall(fid.prose_only("see `pending_clearance: [\"G1.8\"]` and https://x.org/T1.2 but T2.4")) == ["T2.4"])

print(f"\n{fails} case(s) failed" if fails else "\nall cases passed")
sys.exit(1 if fails else 0)
