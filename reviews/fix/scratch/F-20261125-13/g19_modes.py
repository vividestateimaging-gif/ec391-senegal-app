"""F-20261125-13 scratch: analysis/s7/test_g19_modes.py with tpr_facts.py added (the repo copy stops at HEAD because it
never builds facts/tpr.json). Builds section 7 in 'cleared' and 'rejected' mode into a scratch folder next to this file,
checks the outputs as the repo test does, prints the s7-sez-regime note in each mode, then deletes the scratch folder.
Writes nothing under charts/ or analysis/.

Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-13/g19_modes.py
"""
from __future__ import annotations

import json
import pathlib
import runpy
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
S7 = ROOT / "analysis" / "s7"
sys.path.insert(0, str(S7))
import common as c  # noqa: E402

validator = runpy.run_path(str(ROOT / "scripts" / "validate_charts.py"))
OFFICIAL = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org")
SCRIPTS = ("brief_facts.py", "tpr_facts.py", "tariffs.py", "agreements.py", "ntm.py", "investment.py",
           "zones_restrictions.py", "write_text.py")
scratch = HERE / "_g19_test"
fails = 0
real = (c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS)
try:
    for mode in ("cleared", "rejected"):
        d = scratch / mode
        (d / "charts").mkdir(parents=True, exist_ok=True)
        c.G19_STATUS, c.CHARTS, c.FACTS_DIR, c.OUT = mode, d / "charts", d / "facts", d
        c._pending_log.clear()
        c._written.clear()
        for s in SCRIPTS:
            runpy.run_path(str(S7 / s), run_name="__main__")
        ids = validator["rubric_ids"]()
        files = sorted((d / "charts").glob("s7-*.json"))
        for f in files:
            errs = validator["check"](f, ids)
            ch = json.loads(f.read_text(encoding="utf-8"))
            blob = json.dumps(ch, ensure_ascii=False)
            bad = list(errs)
            if "pending clearance" in blob or "pending the professor" in blob:
                bad.append("text still says pending")
            if ch.get("pending_clearance"):
                bad.append(f"pending_clearance field {ch['pending_clearance']}")
            if mode == "rejected" and any(o in s["url"] for s in ch["sources"] for o in OFFICIAL):
                bad.append("cites an official-text domain")
            if mode == "rejected" and f.stem == "s7-sez-regime" and ("Law 2017-06" in ch["note"]
                                                                   or "official texts" in ch["note"]):
                bad.append("zone note still uses the law text")
            print(("FAIL " if bad else "PASS ") + f"{mode} {f.stem}" + (f" {bad}" if bad else ""))
            fails += bool(bad)
            if f.stem == "s7-sez-regime":
                print(f"  {mode} note tail: ...{ch['note'][-640:]}")
                print(f"  {mode} sources: {[s['name'] for s in ch['sources']]}")
        tk = (d / "takeaways.md").read_text(encoding="utf-8")
        answers = [ln for ln in tk.splitlines() if ln.startswith("| 7.")]
        ok = len(answers) == 7 and not any("pending clearance" in ln for ln in answers)
        print(("PASS " if ok else "FAIL ") + f"{mode} takeaways.md rows carry no pending tag")
        fails += not ok
        print(f"{mode}: {len(files)} charts built")
finally:
    c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS = real
    shutil.rmtree(scratch, ignore_errors=True)
print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
