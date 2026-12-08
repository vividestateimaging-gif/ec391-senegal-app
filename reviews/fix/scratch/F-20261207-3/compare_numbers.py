"""Read-only: confirm the fix changed text only, never a number.

For every section 4 chart file and results file, compare the working copy with the last committed version (git HEAD):
the ordered list of every numeric value under the chart's "data" (or the whole results file) must be identical. Strings
are compared separately and only counted, so renamed labels, notes and new string columns are expected. Numbers that
appear inside strings (notes, takeaways) are listed when they are new, so the reviewer can see exactly which numbers
were added (the hairpieces shares) and that none disappeared.
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261207-3/compare_numbers.py
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
NUM_IN_TEXT = re.compile(r"\d[\d,]*\.?\d*")


def numbers(obj, out):
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            numbers(v, out)
    elif isinstance(obj, list):
        for v in obj:
            numbers(v, out)


def strings(obj, out):
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            strings(v, out)
    elif isinstance(obj, list):
        for v in obj:
            strings(v, out)


def head_version(rel: str):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def main() -> int:
    files = sorted(ROOT.glob("charts/s4-*.json")) + sorted((ROOT / "analysis" / "s4" / "results").glob("*.json"))
    bad = 0
    for f in files:
        rel = str(f.relative_to(ROOT))
        new = json.loads(f.read_text(encoding="utf-8"))
        old = head_version(rel)
        if old is None:
            print(f"{rel}: not in HEAD (new file)")
            continue
        scope_old = old.get("data", old) if rel.startswith("charts/") else old
        scope_new = new.get("data", new) if rel.startswith("charts/") else new
        n_old, n_new = [], []
        numbers(scope_old, n_old)
        numbers(scope_new, n_new)
        s_old, s_new = [], []
        strings(old, s_old)
        strings(new, s_new)
        in_text_old = set(x for s in s_old for x in NUM_IN_TEXT.findall(s))
        in_text_new = set(x for s in s_new for x in NUM_IN_TEXT.findall(s))
        same = n_old == n_new
        if not same:
            bad += 1
        status = "numbers identical" if same else "NUMBERS DIFFER"
        changed_strings = sum(1 for a, b in zip(s_old, s_new) if a != b) + abs(len(s_new) - len(s_old))
        print(f"{rel}: {status} ({len(n_new)} numeric values), {changed_strings} string changes")
        if not same:
            print("   old:", n_old[:40])
            print("   new:", n_new[:40])
        added = sorted(in_text_new - in_text_old)
        gone = sorted(in_text_old - in_text_new)
        if added:
            print("   numbers newly appearing inside text:", added)
        if gone:
            print("   numbers no longer appearing inside text:", gone)
    print("RESULT:", "every numeric value identical to HEAD" if not bad else f"{bad} file(s) with different numbers")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
