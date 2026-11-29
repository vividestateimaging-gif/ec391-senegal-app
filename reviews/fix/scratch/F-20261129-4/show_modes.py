"""Print the s7-agreements takeaway and the 7.2 takeaways row in each G1.9 mode (pending, cleared, rejected).

Same method as analysis/s7/test_g19_modes.py: point common.py's output folders at a scratch folder, run the build
scripts there, read the results, then delete the scratch folder. charts/ and analysis/s7/ are never written.

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261129-4/show_modes.py
"""
from __future__ import annotations

import json
import pathlib
import runpy
import shutil
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
S7 = REPO / "analysis" / "s7"
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(S7))
import common as c  # noqa: E402

SCRIPTS = ("brief_facts.py", "tpr_facts.py", "tariffs.py", "agreements.py", "ntm.py", "investment.py",
           "zones_restrictions.py", "write_text.py")
scratch = HERE / "_modes_build"
real = (c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS)
out = {}
shutil.rmtree(scratch, ignore_errors=True)
try:
    for mode in ("pending", "cleared", "rejected"):
        d = scratch / mode
        (d / "charts").mkdir(parents=True, exist_ok=True)
        c.G19_STATUS, c.CHARTS, c.FACTS_DIR, c.OUT = mode, d / "charts", d / "facts", d
        c._pending_log.clear()
        c._written.clear()
        for s in SCRIPTS:
            runpy.run_path(str(S7 / s), run_name="__main__")
        ch = json.loads((d / "charts" / "s7-agreements.json").read_text(encoding="utf-8"))
        row = [ln for ln in (d / "takeaways.md").read_text(encoding="utf-8").splitlines() if ln.startswith("| 7.2 ")][0]
        pend = json.loads((d / "facts" / "pending_agreements.json").read_text(encoding="utf-8"))["items"]
        out[mode] = {"takeaway": ch["takeaway"], "pending_clearance": ch.get("pending_clearance"),
                     "row72_bold": row.split("**")[1],
                     "pending_items_s7_agreements": [p["key"] for p in pend if p["chart"] == "s7-agreements"]}
finally:
    c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS = real
    shutil.rmtree(scratch, ignore_errors=True)

print("\n================ results")
for mode, r in out.items():
    print(f"\n[{mode}]")
    for k, v in r.items():
        print(f"  {k}: {v}")
real_tk = json.loads((REPO / "charts" / "s7-agreements.json").read_text(encoding="utf-8"))["takeaway"]
print(f"\nreal charts/s7-agreements.json takeaway equals the pending build: {real_tk == out['pending']['takeaway']}")
