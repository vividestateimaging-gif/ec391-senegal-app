"""Read-only scan: every s6 chart text field, analysis/s6/takeaways.md, content/s6.md and the s6 scripts, for any line
that says or implies how a zero or a gap looks on screen. Prints each hit with its place.

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261125-18/scan_zero_wording.py
"""
from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
PAT = re.compile(r"(zero|no bar|missing bar|no point|nothing|invisible|blank|gap|empty|shows no|draw|"
                 r"not shown|no height|hidden|unseen|not visible|\b0\b|0\.0\b)", re.I)
TEXT_KEYS = ("title", "subtitle", "x_label", "y_label", "units", "note", "takeaway")


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def main() -> None:
    print("=== charts/s6-*.json text fields (sentence level)")
    for p in sorted((ROOT / "charts").glob("s6-*.json")):
        cj = json.loads(p.read_text(encoding="utf-8"))
        for k in TEXT_KEYS:
            for s in sentences(str(cj.get(k, ""))):
                if PAT.search(s):
                    print(f"{p.stem} [{k}] {s}")
        if cj["type"] == "table":
            for i, row in enumerate(cj["data"]["rows"]):
                for j, cell in enumerate(row):
                    if isinstance(cell, str) and PAT.search(cell):
                        print(f"{p.stem} [row {i} col {j}] {cell}")
            for j, col in enumerate(cj["data"]["columns"]):
                if PAT.search(str(col)):
                    print(f"{p.stem} [column {j}] {col}")
        # count exact zeros in the data, by type
        zeros = []
        if cj["type"] in ("bar", "line", "stacked_bar", "scatter"):
            for s in cj["data"]["series"]:
                for x, y in zip(s["x"], s["y"]):
                    if y == 0 and y is not None and not isinstance(y, bool):
                        zeros.append((s["name"], x))
        if zeros:
            print(f"{p.stem} ({cj['type']}): {len(zeros)} exact zeros: {zeros[:20]}")
    print()
    for rel in ("analysis/s6/takeaways.md", "content/s6.md"):
        print(f"=== {rel} (sentence level)")
        for n, ln in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), 1):
            for s in sentences(ln):
                if PAT.search(s):
                    print(f"{rel}:{n} {s}")
        print()
    print("=== analysis/s6/*.py (line level, zero/gap words only)")
    pat2 = re.compile(r"(zero|no bar|missing bar|no point|nothing|invisible|blank|no height|shows no|not shown|hidden)",
                      re.I)
    for p in sorted((ROOT / "analysis" / "s6").glob("*.py")):
        for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if pat2.search(ln):
                print(f"{p.relative_to(ROOT)}:{n} {ln.strip()}")


if __name__ == "__main__":
    main()
