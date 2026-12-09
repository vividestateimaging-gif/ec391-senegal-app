"""Throwaway: the AGOA end-date checks in analysis/s7/check_numbers.py part D must pass the real texts and fail when the
chain breaks.

Usage: .venv/bin/python -I reviews/fix/scratch/F-20261208-1/test_agoa_chain.py
Loads check_numbers.py as a module (main() does not run) and wraps its pdf_text() so one saved text reads differently,
then runs part_d() and looks at the two Public Law 119-103 checks. Nothing in the repo is written.
"""
import contextlib
import importlib.util
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("check_numbers_s7", ROOT / "analysis" / "s7" / "check_numbers.py")
cn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cn)
real_pdf_text = cn.pdf_text


def with_change(file_part: str, old: str, new: str):
    def fake(path):
        t = real_pdf_text(path)
        if file_part in str(path):
            if old not in t:
                sys.exit(f"test setup: {old!r} not in {path.name}")
            t = t.replace(old, new)
        return t
    return fake


cases = [
    ("real texts", real_pdf_text, True),
    ("replaced date was 30 September 2026", with_change("2026-10398", "remain in effect through December 31, 2026",
                                                         "remain in effect through September 30, 2026"), False),
    ("law changes only section 112(g), not 506B", with_change("PLAW-119publ103", "2466b) is amended by striking",
                                                              "2466b) is amended by deleting"), False),
    ("law changes 506B to a different year", with_change("PLAW-119publ103", "2466b) is amended by striking ‘‘2026’’ and "
                                                         "inserting ‘‘2028’’", "2466b) is amended by striking ‘‘2026’’ "
                                                         "and inserting ‘‘2027’’"), False),
]
bad = 0
for name, fn, should_pass in cases:
    cn.pdf_text, cn.fails = fn, 0
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        cn.part_d()
    pl_lines = [ln for ln in out.getvalue().splitlines() if "Public Law 119-103" in ln]
    passed = all(ln.startswith("PASS") for ln in pl_lines) and len(pl_lines) == 2
    ok = passed == should_pass
    bad += not ok
    print(("ok   " if ok else "WRONG ") + f"{name}: expected {'pass' if should_pass else 'fail'}, got "
          f"{'pass' if passed else 'fail'} {[ln[:90] for ln in pl_lines if ln.startswith('FAIL')]}")
print(f"{len(cases) - bad}/{len(cases)} cases went the expected way")
sys.exit(1 if bad else 0)
