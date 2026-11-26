"""Field-level diff of two section 6 snapshots (made by snap_s6.py): for each chart, which top-level keys changed, and
for facts files and takeaways.md, whether they changed at all. For a changed text field, prints old and new.

Usage (from the repo root):
  .venv/bin/python reviews/fix/scratch/F-20261125-18/diff_fields.py <label_a> <label_b>
Exit 1 if any chart key other than "note" changed, or any facts file or takeaways.md changed (this task changes
wording in chart notes only, unless a takeaway carried the wrong zero wording). Read only.
"""
from __future__ import annotations

import difflib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALLOWED = {"note"}


def main() -> int:
    a, b = HERE / f"snap_{sys.argv[1]}", HERE / f"snap_{sys.argv[2]}"
    bad = 0
    rels = sorted({str(p.relative_to(a)) for p in a.rglob("*") if p.is_file()}
                  | {str(p.relative_to(b)) for p in b.rglob("*") if p.is_file()})
    for rel in rels:
        pa, pb = a / rel, b / rel
        if not pa.exists() or not pb.exists():
            print(f"ONLY IN ONE SNAPSHOT: {rel}")
            bad += 1
            continue
        if pa.read_bytes() == pb.read_bytes():
            continue
        if rel.startswith("charts/"):
            ja, jb = json.loads(pa.read_text(encoding="utf-8")), json.loads(pb.read_text(encoding="utf-8"))
            keys = sorted(set(ja) | set(jb))
            changed = [k for k in keys if ja.get(k) != jb.get(k)]
            print(f"{rel}: keys changed {changed}")
            for k in changed:
                if k not in ALLOWED:
                    bad += 1
                    print(f"   NOT ALLOWED: {k}")
                if isinstance(ja.get(k), str) and isinstance(jb.get(k), str):
                    sa = ja[k].split(". ")
                    sb = jb[k].split(". ")
                    for ln in difflib.unified_diff(sa, sb, "old", "new", n=0, lineterm=""):
                        if not ln.startswith(("---", "+++", "@@")):
                            print("   ", ln)
            # the raw text outside the changed keys must be identical too (key order, number formatting)
            ra = pa.read_text(encoding="utf-8").splitlines()
            rb = pb.read_text(encoding="utf-8").splitlines()
            raw = [ln for ln in difflib.unified_diff(ra, rb, n=0, lineterm="")
                   if ln.startswith(("+", "-")) and not ln.startswith(("+++", "---"))]
            print(f"   raw lines changed: {len(raw)}")
            for ln in raw:
                if not any(f'"{k}":' in ln for k in changed):
                    bad += 1
                    print("   NOT IN A CHANGED KEY:", ln[:160])
        else:
            bad += 1
            print(f"{rel}: CHANGED (not a chart file)")
            for ln in difflib.unified_diff(pa.read_text(encoding="utf-8").splitlines(),
                                           pb.read_text(encoding="utf-8").splitlines(), n=0, lineterm=""):
                if not ln.startswith(("---", "+++", "@@")):
                    print("   ", ln[:200])
    print(f"\n{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
