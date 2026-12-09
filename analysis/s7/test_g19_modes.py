"""Test the G1.9 switch without touching charts/ or the real facts: build section 7 in 'restored' and 'final' mode
into a scratch folder inside analysis/s7/, check the outputs, then delete the scratch folder.

The official texts were never cleared, so since 8 Dec 2026 the fallbacks are final (DECISIONS.md C3). The same evening
Cayden restored three facts with a label (R1 to R3): Senegal's AfCFTA status (with the one-sentence Ghana and Nigeria
point), AGOA's end date and the zone tax. So the real build runs in 'restored' mode. 'final' is still built here so the
site can go back to the fallbacks alone without a rotten branch. The old 'pending', 'rejected' and 'cleared' modes are
gone ('cleared' would show official texts as approved sources, which the validator now refuses).
First it checks that SCRIPTS below is run_all.py's build list, in the same order. The list is read from run_all.py's
source without running it, so a script added to the build cannot be left out of this test without a FAIL that says so.
Checks per mode: every chart passes scripts/validate_charts.py's own check(), no text says "pending clearance" or
"pending the professor", no chart carries pending_clearance, and no chart text names an official text that stays out
in both modes (ECOWAS and USTR texts, the Federal Register).
'restored' mode: exactly the expected (chart, fact) pairs are restored and everything else is left out, official-text
sources appear only marked and only in the charts with a restored fact, the 7.2, 7.3 and 7.6 answers carry the label
and the other answers do not, and every chart and takeaways.md are byte-identical to the real build (charts/s7-*.json,
analysis/s7/takeaways.md), so the committed files are the restored mode.
'final' mode: nothing is restored, no chart cites an official-text domain, no chart text (outside the source list) and
no 7.x answer names one of the official texts or carries the label.
Run after run_all.py. Run: .venv/bin/python analysis/s7/test_g19_modes.py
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
OFFICIAL = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "congress.gov", "faolex.fao.org")
# Names of the official texts that must not appear in a 7.x answer or in chart text (notes, takeaways, cells, column
# headers) once they are left out. "African Union status list" catches the old bloc-members note credit, which the old
# 'rejected' path kept after it had dropped the column (found on 8 Dec 2026). "African Union" alone stays allowed: the
# UNCTAD treaty counts name it as a bloc.
OFFICIAL_NAMES = ("AfCFTA Secretariat", "African Union status list", "USTR", "US Trade Representative",
                  "Federal Register", "FAOLEX", "Journal officiel", "ECOWAS Commission", "communique", "Public Law")
# The official texts that stay out in every mode (R2): their names may never appear in chart text.
NEVER_NAMES = ("USTR", "US Trade Representative", "Federal Register", "ECOWAS Commission", "communique")
# The (chart, official() key) pairs restored in 'restored' mode, and the charts that may cite an official text.
RESTORED_PAIRS = {("s7-agreements", "afcfta_senegal_stage"), ("s7-agreements", "agoa_extension"),
                  ("s7-integration-stages", "afcfta_senegal_stage"), ("s7-bloc-members", "afcfta_trading_west_africa"),
                  ("s7-sez-regime", "sez_law_terms")}
LABELED_ROWS = ("7.2", "7.3", "7.6")
SCRIPTS = ("brief_facts.py", "tpr_facts.py", "chrono_facts.py", "official_facts.py", "tariffs.py", "agreements.py",
           "ntm.py", "investment.py", "zones_restrictions.py", "write_text.py")


def build_order(path: pathlib.Path) -> tuple:
    """The scripts run_all.py runs, in order: its one tuple or list literal whose items are all '.py' names."""
    lists = [tuple(e.value for e in node.elts) for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
             if isinstance(node, (ast.Tuple, ast.List)) and node.elts
             and all(isinstance(e, ast.Constant) and isinstance(e.value, str) and e.value.endswith(".py")
                     for e in node.elts)]
    if len(lists) != 1:
        sys.exit(f"FAIL expected one list of scripts in {path.name}, found {len(lists)}. Update build_order().")
    return lists[0]


def report(ok: bool, label: str, detail="") -> int:
    print(("PASS " if ok else "FAIL ") + label + (f" {detail}" if detail and not ok else ""))
    return 0 if ok else 1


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
if c.G19_STATUS != "restored":
    print(f"FAIL common.py builds in '{c.G19_STATUS}' mode, but three facts are restored: set G19_STATUS = 'restored'")
    sys.exit(1)
print("PASS common.py builds in 'restored' mode")
# Start from an empty folder, so facts files left by an interrupted run cannot stand in for a script that did not run.
shutil.rmtree(scratch, ignore_errors=True)
try:
    for mode in ("restored", "final"):
        d = scratch / mode
        (d / "charts").mkdir(parents=True, exist_ok=True)
        c.G19_STATUS, c.CHARTS, c.FACTS_DIR, c.OUT = mode, d / "charts", d / "facts", d
        c._pending_log.clear()
        c._written.clear()
        for s in SCRIPTS:
            runpy.run_path(str(HERE / s), run_name="__main__")
        ids = validator["rubric_ids"]()
        files = sorted((d / "charts").glob("s7-*.json"))
        restored_charts = {ch for ch, _ in RESTORED_PAIRS} if mode == "restored" else set()
        for f in files:
            errs = validator["check"](f, ids)
            ch = json.loads(f.read_text(encoding="utf-8"))
            blob = json.dumps(ch, ensure_ascii=False)
            text = json.dumps({k: v for k, v in ch.items() if k != "sources"}, ensure_ascii=False)
            bad = list(errs)
            if "pending clearance" in blob or "pending the professor" in blob:
                bad.append("text still says pending clearance")
            if ch.get("pending_clearance"):
                bad.append(f"pending_clearance field {ch['pending_clearance']}")
            never = sorted(n for n in NEVER_NAMES if n in text)
            if never:
                bad.append(f"chart text names official texts that stay out {never}")
            off = [s for s in ch["sources"] if any(o in s["url"] for o in OFFICIAL)]
            if f.stem not in restored_charts and (off or c.LABEL in blob):
                bad.append(f"official-text source or label in a chart with no restored fact: {[s['url'] for s in off]}")
            if f.stem in restored_charts and not (off and all(s.get(c.OUTSIDE_FIELD) is True for s in off)
                                                  and c.LABEL in ch["note"]):
                bad.append("a restored fact without its marked source or without the label in the note")
            if mode == "final":
                named = sorted(n for n in OFFICIAL_NAMES if n in text)
                if named:
                    bad.append(f"chart text names official texts {named}")
            if mode == "restored" and f.read_bytes() != (REAL_CHARTS / f.name).read_bytes():
                bad.append("differs from the real build in charts/, which should be the restored mode")
            fails += report(not bad, f"{mode} {f.stem}", bad)
        items = []
        for p in sorted((d / "facts").glob("pending_*.json")):
            items += json.loads(p.read_text(encoding="utf-8"))["items"]
        got = {(it["chart"], it["key"]) for it in items if it["status"] == "restored"}
        want = RESTORED_PAIRS if mode == "restored" else set()
        fails += report(got == want, f"{mode} restored items are exactly the expected ones ({len(got)}), "
                        f"{len(items) - len(got)} left out", f"got {sorted(got)}")
        tk = (d / "takeaways.md").read_text(encoding="utf-8")
        answers = [ln for ln in tk.splitlines() if ln.startswith("| 7.")]
        ok = len(answers) == 7 and not any("pending clearance" in ln for ln in answers)
        fails += report(ok, f"{mode} takeaways.md rows carry no pending tag")
        labeled = sorted(ln[2:5] for ln in answers if c.LABEL in ln)
        if mode == "final":
            named = sorted({n for ln in answers for n in OFFICIAL_NAMES if n in ln})
            fails += report(not named and not labeled, "final takeaways.md rows name no official text and carry no "
                            "label", f"{named} {labeled}")
        else:
            fails += report(labeled == list(LABELED_ROWS), f"restored takeaways.md labels rows {', '.join(LABELED_ROWS)}"
                            " and no other", str(labeled))
            same = tk == (REAL_OUT / "takeaways.md").read_text(encoding="utf-8")
            fails += report(same, "restored takeaways.md equals analysis/s7/takeaways.md")
        print(f"{mode}: {len(files)} charts built")
finally:
    c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS = real
    shutil.rmtree(scratch, ignore_errors=True)
print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
