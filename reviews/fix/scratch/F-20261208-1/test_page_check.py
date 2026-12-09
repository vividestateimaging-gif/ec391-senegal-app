"""Throwaway: the page check added to analysis/s7/check_numbers.py part D must pass the real page and fail broken copies.

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/test_page_check.py
Loads check_numbers.py as a module (main() does not run), points its PAGE at a temporary copy of content/s7.md with one
change, runs part_d() and counts the failed checks. The charts are the real ones, so every failure comes from the page.
Nothing in the repo is written.
"""
import contextlib
import importlib.util
import io
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("check_numbers_s7", ROOT / "analysis" / "s7" / "check_numbers.py")
cn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cn)

real = (ROOT / "content" / "s7.md").read_text(encoding="utf-8")
L = cn.LABEL


def swap(old: str, new: str) -> str:
    if real.count(old) < 1:
        sys.exit(f"test setup: {old!r} is not on the page")
    return real.replace(old, new, 1)


cases = [
    ("real page", real, True),
    ("label dropped after the ratification date", swap(f"ratified it on 12 March 2019 {L}", "ratified it on 12 March 2019"), False),
    ("label dropped after the AGOA fact", swap(f"signed on 2 September 2026 {L}", "signed on 2 September 2026"), False),
    ("label dropped after the zone tax", swap(f"miss the export threshold {L}", "miss the export threshold"), False),
    ("label dropped after the Ghana and Nigeria sentence", swap(f"so far {L}", "so far"), False),
    ("label reworded once", swap(f"national law {L}", "national law (official text, not on the approved list)"), False),
    ("stray label on a fact that is not restored", swap("Senegal does not set its own import tariff.",
                                                         f"Senegal does not set its own import tariff {L}."), False),
    ("closing note no longer quotes the label", swap(f'"{L}"', "the label"), False),
    ("wrong ratification date", swap("ratified it on 12 March 2019", "ratified it on 21 March 2018"), False),
    ("wrong AGOA end date", swap("extended to 31 December 2028", "extended to 30 September 2025"), False),
    ("wrong tax rate", swap("pay a 3% tax", "pay a 5% tax"), False),
    ("USTR poultry quote back", real + "\nUSTR calls it an unjustified ban on poultry.\n", False),
    ("ECOWAS chair back", real + "\nSenegal's president has chaired ECOWAS since July 2026.\n", False),
    ("AfCFTA stage column back", real + "\nThe bloc table has an AfCFTA stage column.\n", False),
]

bad = 0
with tempfile.TemporaryDirectory() as d:
    tmp = pathlib.Path(d) / "s7.md"
    for name, text, should_pass in cases:
        tmp.write_text(text, encoding="utf-8")
        cn.PAGE, cn.fails = tmp, 0
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cn.part_d()
        page_fails = [ln for ln in out.getvalue().splitlines() if ln.startswith("FAIL page:")]
        other_fails = [ln for ln in out.getvalue().splitlines() if ln.startswith("FAIL") and not ln.startswith("FAIL page:")]
        passed = cn.fails == 0
        ok = passed == should_pass and not other_fails
        bad += not ok
        print(("ok   " if ok else "WRONG ") + f"{name}: expected {'pass' if should_pass else 'fail'}, got "
              f"{'pass' if passed else 'fail'} {[ln[5:70] for ln in page_fails]}")
print(f"{len(cases) - bad}/{len(cases)} cases went the expected way")
sys.exit(1 if bad else 0)
