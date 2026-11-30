"""Rebuild and check everything F-20261129-5 touches, in order, and print one PASS/FAIL line per step.

Usage (from anywhere): .venv/bin/python reviews/fix/scratch/F-20261129-5/rebuild_and_check.py
Writes nothing of its own except snapshot copies under reviews/fix/scratch/F-20261129-5/snap/ (safe to delete).

Steps:
 1. scripts/t16_profile_data.py: rebuilds the six T1.6 clean files. Only t16_timeline_events.csv may change (E12 row).
    Prints the new sha256 for the data/MANIFEST.csv row, which is edited by hand afterwards.
 2. analysis/s1/run_all.py twice: charts/s1-*.json, analysis/s1/takeaways.md and analysis/s1/facts must be byte-identical.
 3. analysis/s9/run_all.py twice: same for charts/s9-*.json, analysis/s9/takeaways.md and analysis/s9/facts.
 4. analysis/s9/check_numbers.py (0 failed), scripts/validate_charts.py, scripts/check_content.py s9 s1,
    scripts/check_cited_numbers.py s9 s1, scripts/find_internal_ids.py, and the note and takeaway lengths of the five
    charts G3.18 names (notes under 1,500 characters, takeaways under 600).
 5. Prints the E12 row and sources of s1-timeline-events and the E12 event of s1-income-timeline.
"""
from __future__ import annotations

import filecmp
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PY = sys.executable
SNAP = HERE / "snap"
T16_FILES = ["t16_sen_longrun_wdi.csv", "t16_sen_income_class.csv", "t16_sen_mpo_vintages.csv",
             "t16_timeline_events.csv", "t16_brief_evidence.csv", "t16_profile_stats.csv"]
LENGTH_CHARTS = ["s9-fiscal-balance", "s9-rer-under-peg", "s9-growth-split", "s9-oil-destinations", "s9-debt"]
results: list[tuple[str, bool, str]] = []


def rec(label: str, ok: bool, detail: str = "") -> None:
    results.append((label, ok, detail))
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""), flush=True)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(args: list[str], label: str) -> bool:
    print(f"\n=== {label}: {' '.join(args)}", flush=True)
    r = subprocess.run([PY] + args, cwd=ROOT, text=True, capture_output=True)
    tail = (r.stdout + r.stderr).strip().splitlines()
    for line in tail[-25:]:
        print("   ", line)
    rec(label, r.returncode == 0, f"exit {r.returncode}")
    return r.returncode == 0


def snapshot(name: str, paths: list[Path]) -> Path:
    d = SNAP / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for p in paths:
        shutil.copy2(p, d / p.name)
    return d


def same_as_snapshot(d: Path, paths: list[Path]) -> list[str]:
    diff = []
    for p in paths:
        q = d / p.name
        if not q.exists() or not filecmp.cmp(p, q, shallow=False):
            diff.append(p.name)
    return diff


def section_outputs(sec: str) -> list[Path]:
    out = sorted((ROOT / "charts").glob(f"{sec}-*.json"))
    out.append(ROOT / "analysis" / sec / "takeaways.md")
    out += sorted((ROOT / "analysis" / sec / "facts").glob("*.json"))
    return out


def main() -> None:
    clean = ROOT / "data" / "clean"

    # 1. t16 builder: only the timeline file may change
    before = {f: sha(clean / f) for f in T16_FILES}
    run(["scripts/t16_profile_data.py"], "t16_profile_data.py")
    after = {f: sha(clean / f) for f in T16_FILES}
    changed = [f for f in T16_FILES if before[f] != after[f]]
    rec("t16: only t16_timeline_events.csv changed", changed in ([], ["t16_timeline_events.csv"]), f"changed: {changed}")
    print("    new sha256 t16_timeline_events.csv:", after["t16_timeline_events.csv"])
    for line in (clean / "t16_timeline_events.csv").read_text(encoding="utf-8").splitlines():
        if line.startswith("E12,"):
            print("    E12 row:", line)
            rec("E12 drops the BCEAO March 2026 report", "BCEAO-RPM2603" not in line)
            rec("E12 drops the World Bank June 2024 update", "WB-SEU24" not in line)
            rec("E12 cites ANSD and BCEAO's 2024 report", "ANSD-BMSCE2605" in line and "BCEAO-BDP24" in line)

    # 2 and 3. section rebuilds, twice, byte-identical
    for sec in ("s1", "s9"):
        run([f"analysis/{sec}/run_all.py"], f"{sec} run_all (first)")
        d = snapshot(sec, section_outputs(sec))
        run([f"analysis/{sec}/run_all.py"], f"{sec} run_all (second)")
        diff = same_as_snapshot(d, section_outputs(sec))
        rec(f"{sec} outputs byte-identical across two runs", not diff, f"differ: {diff}")

    # 4. checks
    run(["analysis/s9/check_numbers.py"], "s9 check_numbers.py")
    run(["scripts/validate_charts.py"], "validate_charts.py")
    run(["scripts/check_content.py", "s9", "s1"], "check_content.py s9 s1")
    run(["scripts/check_cited_numbers.py", "s9", "s1"], "check_cited_numbers.py s9 s1")
    run(["scripts/find_internal_ids.py"], "find_internal_ids.py")
    for cid in LENGTH_CHARTS:
        ch = json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))
        n, t = len(ch.get("note", "")), len(ch.get("takeaway", ""))
        rec(f"{cid} note under 1,500 and takeaway under 600", n < 1500 and t < 600, f"note {n}, takeaway {t}")
    fb = json.loads((ROOT / "charts" / "s9-fiscal-balance.json").read_text(encoding="utf-8"))
    rec("s9-fiscal-balance says 'close to', not 'matching'", "close to" in fb["note"] and "matching" not in fb["note"])
    debt = json.loads((ROOT / "charts" / "s9-debt.json").read_text(encoding="utf-8"))
    rec("s9-debt names the IMF analytical group", "analytical group" in debt["note"]
        and any("analytical group" in s["name"] for s in debt["data"]["series"]))
    page = (ROOT / "content" / "s9.md").read_text(encoding="utf-8")
    rec("s9 page no longer credits the BCEAO March 2026 report", "March 2026" not in page)
    rec("watch chart placed once, before 9.1", page.count("[[chart:s9-what-to-watch]]") == 1
        and page.index("[[chart:s9-what-to-watch]]") < page.index("## 9.1"))

    # 5. the E12 row as the site shows it
    ev = json.loads((ROOT / "charts" / "s1-timeline-events.json").read_text(encoding="utf-8"))
    for row in ev["data"]["rows"]:
        if "LNG" in row[1]:
            print("\n    s1-timeline-events E12 row:", row)
    names = [s["name"] for s in ev["sources"]]
    rec("s1-timeline-events sources drop the March 2026 report", not any("Mars 2026" in n for n in names))
    rec("s1-timeline-events sources include the ANSD May 2026 bulletin", any("May 2026" in n and "ANSD" in n for n in names))
    it = json.loads((ROOT / "charts" / "s1-income-timeline.json").read_text(encoding="utf-8"))
    for e in it.get("events", []):
        if e["id"] == "E12":
            print("    s1-income-timeline E12 event sources:", e["sources"])

    bad = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(bad)} passed, {len(bad)} failed")
    for label, _, detail in bad:
        print("  FAIL", label, detail)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
