"""Test the G1.9 switch without touching charts/ or the real facts: build section 7 in 'final' and 'cleared' mode
into a scratch folder inside analysis/s7/, check the outputs, then delete the scratch folder.

The official texts were never cleared, so since 8 Dec 2026 the fallbacks are final (DECISIONS.md C3) and the real build
runs in 'final' mode. The old 'pending' and 'rejected' modes are gone. 'cleared' is still built here so that branch
cannot rot unnoticed.
First it checks that SCRIPTS below is run_all.py's build list, in the same order. The list is read from run_all.py's
source without running it, so a script added to the build cannot be left out of this test without a FAIL that says so.
Checks per mode: every chart passes scripts/validate_charts.py's own check(), no text says "pending clearance" or
"pending the professor", no chart carries pending_clearance, and the 7.x answers in takeaways.md carry no pending tag.
In 'final' mode also: no chart cites an official-text domain, no chart text (outside the source list) and no 7.x
answer names one of the official texts, and every chart and takeaways.md are byte-identical to the real build
(charts/s7-*.json, analysis/s7/takeaways.md), so the committed files are the final mode. Run after run_all.py.
Run: .venv/bin/python analysis/s7/test_g19_modes.py
"""
from __future__ import annotations

import ast
import json
import pathlib
import runpy
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

validator = runpy.run_path(str(ROOT / "scripts" / "validate_charts.py"))
OFFICIAL = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org")
# Names of the official texts that must not appear in a 7.x answer or in chart text (notes, takeaways, cells, column
# headers) once they are left out. "African Union status list" catches the old bloc-members note credit, which the old
# 'rejected' path kept after it had dropped the column (found on 8 Dec 2026). "African Union" alone stays allowed: the
# UNCTAD treaty counts name it as a bloc.
OFFICIAL_NAMES = ("AfCFTA Secretariat", "African Union status list", "USTR", "US Trade Representative",
                  "Federal Register", "FAOLEX", "Journal officiel", "ECOWAS Commission", "communique", "Public Law")
SCRIPTS = ("brief_facts.py", "tpr_facts.py", "chrono_facts.py", "tariffs.py", "agreements.py", "ntm.py",
           "investment.py", "zones_restrictions.py", "write_text.py")


def build_order(path: pathlib.Path) -> tuple:
    """The scripts run_all.py runs, in order: its one tuple or list literal whose items are all '.py' names."""
    lists = [tuple(e.value for e in node.elts) for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
             if isinstance(node, (ast.Tuple, ast.List)) and node.elts
             and all(isinstance(e, ast.Constant) and isinstance(e.value, str) and e.value.endswith(".py")
                     for e in node.elts)]
    if len(lists) != 1:
        sys.exit(f"FAIL expected one list of scripts in {path.name}, found {len(lists)}. Update build_order().")
    return lists[0]


order = build_order(HERE / "run_all.py")
if SCRIPTS != order:
    print(f"FAIL SCRIPTS is not run_all.py's build order. Copy run_all.py's list into SCRIPTS.\n"
          f"  this test:  {', '.join(SCRIPTS)}\n  run_all.py: {', '.join(order)}\n\n1 failure(s)")
    sys.exit(1)
print(f"PASS SCRIPTS matches run_all.py's build order ({len(SCRIPTS)} scripts)")
scratch = HERE / "_g19_test"
fails = 0
real = (c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS)
REAL_CHARTS, REAL_OUT = c.CHARTS, c.OUT
if c.G19_STATUS != "final":
    print(f"FAIL common.py builds in '{c.G19_STATUS}' mode, but the fallbacks are final: set G19_STATUS = 'final'")
    sys.exit(1)
print("PASS common.py builds in 'final' mode")
# Start from an empty folder, so facts files left by an interrupted run cannot stand in for a script that did not run.
shutil.rmtree(scratch, ignore_errors=True)
try:
    for mode in ("final", "cleared"):
        d = scratch / mode
        (d / "charts").mkdir(parents=True, exist_ok=True)
        c.G19_STATUS, c.CHARTS, c.FACTS_DIR, c.OUT = mode, d / "charts", d / "facts", d
        c._pending_log.clear()
        c._written.clear()
        for s in SCRIPTS:
            runpy.run_path(str(HERE / s), run_name="__main__")
        ids = validator["rubric_ids"]()
        files = sorted((d / "charts").glob("s7-*.json"))
        for f in files:
            errs = validator["check"](f, ids)
            ch = json.loads(f.read_text(encoding="utf-8"))
            blob = json.dumps(ch, ensure_ascii=False)
            bad = list(errs)
            if "pending clearance" in blob or "pending the professor" in blob:
                bad.append("text still says pending clearance")
            if ch.get("pending_clearance"):
                bad.append(f"pending_clearance field {ch['pending_clearance']}")
            if mode == "final" and any(o in s["url"] for s in ch["sources"] for o in OFFICIAL):
                bad.append("cites an official-text domain")
            if mode == "final":
                text = json.dumps({k: v for k, v in ch.items() if k != "sources"}, ensure_ascii=False)
                named = sorted(n for n in OFFICIAL_NAMES if n in text)
                if named:
                    bad.append(f"chart text names official texts {named}")
            if mode == "final" and f.read_bytes() != (REAL_CHARTS / f.name).read_bytes():
                bad.append("differs from the real build in charts/, which should be the final mode")
            print(("FAIL " if bad else "PASS ") + f"{mode} {f.stem}" + (f" {bad}" if bad else ""))
            fails += bool(bad)
        tk = (d / "takeaways.md").read_text(encoding="utf-8")
        answers = [ln for ln in tk.splitlines() if ln.startswith("| 7.")]
        ok = len(answers) == 7 and not any("pending clearance" in ln for ln in answers)
        print(("PASS " if ok else "FAIL ") + f"{mode} takeaways.md rows carry no pending tag")
        fails += not ok
        if mode == "final":
            named = sorted({n for ln in answers for n in OFFICIAL_NAMES if n in ln})
            print(("FAIL " if named else "PASS ") + f"final takeaways.md rows name no official text"
                  + (f" {named}" if named else ""))
            fails += bool(named)
            same = tk == (REAL_OUT / "takeaways.md").read_text(encoding="utf-8")
            print(("PASS " if same else "FAIL ") + "final takeaways.md equals analysis/s7/takeaways.md")
            fails += not same
        print(f"{mode}: {len(files)} charts built")
finally:
    c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS = real
    shutil.rmtree(scratch, ignore_errors=True)
print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
