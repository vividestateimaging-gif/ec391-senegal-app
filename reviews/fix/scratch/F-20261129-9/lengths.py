"""Read-only: note and takeaway lengths of every s2 and s7 chart, now and in the baseline snapshot (fix F-20261129-9).

Gate 3 (G3.18) asks for notes under 1,500 characters and takeaways under 600. Lists every chart over either limit.
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-9/lengths.py
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
before = json.loads((HERE / "snapshot_before.json").read_text(encoding="utf-8"))
over = []
for p in sorted(list((REPO / "charts").glob("s2-*.json")) + list((REPO / "charts").glob("s7-*.json"))):
    ch = json.loads(p.read_text(encoding="utf-8"))
    old = before.get(f"charts/{p.name}", {})
    n, t = len(ch["note"]), len(ch["takeaway"])
    n0, t0 = len(old.get("note", "")), len(old.get("takeaway", ""))
    flag = " <-- changed" if (n, t) != (n0, t0) else ""
    print(f"{p.stem:28s} note {n:5d} (was {n0:5d})  takeaway {t:4d} (was {t0:4d}){flag}")
    if n >= 1500 or t >= 600:
        over.append(p.stem)
print(f"\nover a limit now: {over}")
