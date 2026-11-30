"""Rebuild sections 2 and 7 twice and check the F-20261129-9 done-when items. One PASS/FAIL line per check.

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261129-9/rebuild.py
Writes nothing of its own except snapshot copies under reviews/fix/scratch/F-20261129-9/snap/ (safe to delete).

Steps:
 1. analysis/s2/run_all.py twice: charts/s2-*.json, analysis/s2/takeaways.md and analysis/s2/facts/*.json byte-identical.
 2. analysis/s7/run_all.py (with -I) twice: the same for section 7.
 3. Done-when checks:
    (1) s2-bready-topics has a source for each of the 16 IC.BRE.* series its rows show (the 9 topics included), each
        with the URL and retrieved date of its data/MANIFEST.csv row, and no other source changed.
    (2) s7-integration-stages credits the customs union date to the WTO RTA database, the BCEAO only for the member list.
    (3) "until ECOWAS settles the terms of its future relationship with them" in s7-restrictions, content/s7.md and the
        s7 takeaways pending list, and "until further notice" nowhere in section 7 outputs.
    (4) s7-sez-regime note under 1,500 characters.
"""
from __future__ import annotations

import csv
import filecmp
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PY = sys.executable
SNAP = HERE / "snap"
results: list[tuple[str, bool, str]] = []
NEW_PHRASE = "until ECOWAS settles the terms of its future relationship with them"


def rec(label: str, ok: bool, detail: str = "") -> None:
    results.append((label, ok, detail))
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""), flush=True)


def run(args: list[str], label: str) -> bool:
    print(f"\n=== {label}: {' '.join(args)}", flush=True)
    r = subprocess.run([PY] + args, cwd=ROOT, text=True, capture_output=True)
    tail = (r.stdout + r.stderr).strip().splitlines()
    for line in tail[-8:]:
        print("   ", line[:220])
    rec(label, r.returncode == 0, f"exit {r.returncode}")
    return r.returncode == 0


def outputs(sec: str) -> list[Path]:
    out = sorted((ROOT / "charts").glob(f"{sec}-*.json"))
    out.append(ROOT / "analysis" / sec / "takeaways.md")
    out += sorted((ROOT / "analysis" / sec / "facts").glob("*.json"))
    return out


def snapshot(name: str, paths: list[Path]) -> Path:
    d = SNAP / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for p in paths:
        shutil.copy2(p, d / p.name)
    return d


def differs(d: Path, paths: list[Path]) -> list[str]:
    names = {p.name for p in paths}
    out = [p.name for p in paths if not (d / p.name).exists() or not filecmp.cmp(p, d / p.name, shallow=False)]
    out += [q.name + " (gone)" for q in d.iterdir() if q.name not in names]
    return out


def chart(cid: str) -> dict:
    return json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))


def main() -> None:
    # 1 and 2. rebuild each section twice, byte-identical
    for sec, extra in (("s2", []), ("s7", ["-I"])):
        run(extra + [f"analysis/{sec}/run_all.py"], f"{sec} run_all (first)")
        d = snapshot(sec, outputs(sec))
        run(extra + [f"analysis/{sec}/run_all.py"], f"{sec} run_all (second)")
        diff = differs(d, outputs(sec))
        rec(f"{sec} outputs byte-identical across two runs ({len(outputs(sec))} files)", not diff, f"differ: {diff}")

    # 3 (1). B-READY topic sources against the rows and the manifest
    bt = chart("s2-bready-topics")
    with open(ROOT / "data" / "MANIFEST.csv", encoding="utf-8", newline="") as fh:
        man = list(csv.DictReader(fh))
    codes = []
    for s in bt["sources"]:
        if "IC.BRE." in s["name"]:
            code = s["name"].split("via WDI, ")[1].split(" ")[0]
            codes.append(code)
            row = [m for m in man if m["file"].startswith(f"data/raw/wdi/{code}/")]
            rec(f"s2-bready-topics source {code} matches its manifest row", len(row) == 1
                and (row[0]["url"], row[0]["retrieved"]) == (s["url"], s["retrieved"]), s["name"][:80])
    with open(ROOT / "data" / "clean" / "gov_bready.csv", encoding="utf-8", newline="") as fh:
        shown = sorted({r["indicator_code"] for r in csv.DictReader(fh)})
    rec("s2-bready-topics cites each of the series in the clean file once", sorted(codes) == shown and len(codes) == 16,
        f"{len(codes)} cited, {len(shown)} in the file, missing {sorted(set(shown) - set(codes))}")
    topics = [c for c in codes if c.endswith(".OS") and c != "IC.BRE.IT.OS"]
    rec("the 9 topic series other than International Trade are cited", len(topics) == 9, str(topics))
    rec("table still has 16 rows", len(bt["data"]["rows"]) == 16, str(len(bt["data"]["rows"])))

    # 3 (2). integration stages credits
    ist = chart("s7-integration-stages")
    note = ist["note"]
    rec("integration-stages note credits the WTO RTA database for the customs union date",
        "WAEMU's customs union date is its entry into force in the WTO RTA database." in note, note[:400])
    rec("integration-stages note credits the BCEAO for the member list only",
        "Its member list is from the BCEAO" in note and "customs union date and member list are from the BCEAO" not in note)
    cell = ist["data"]["rows"][0][3]
    rec("WAEMU customs union cell says 1 January 2000 (WTO)", cell.startswith("Yes. Customs union since 1 January 2000 (WTO)."), cell)
    rec("integration-stages lists the WTO RTA database among its sources",
        any(s["name"].startswith("WTO Regional Trade Agreements database") for s in ist["sources"]))
    rec("takeaway still gives 1 January 2000", "customs union since 1 January 2000" in ist["takeaway"])

    # 3 (3). 7.7 wording
    rs = json.dumps(chart("s7-restrictions"), ensure_ascii=False)
    page = (ROOT / "content" / "s7.md").read_text(encoding="utf-8")
    tk = (ROOT / "analysis" / "s7" / "takeaways.md").read_text(encoding="utf-8")
    rec("s7-restrictions has the new wording", NEW_PHRASE in rs)
    rec("content/s7.md 7.7 has the new wording", f"free-trade treatment {NEW_PHRASE} (pending clearance)" in page)
    rec("s7 takeaways pending list has the new wording", NEW_PHRASE in tk)
    left = [p.name for p in outputs("s7") + [ROOT / "content" / "s7.md"] if "further notice" in p.read_text(encoding="utf-8")]
    rec("'until further notice' gone from section 7 outputs and page", not left, str(left))

    # 3 (4). SEZ note length
    sz = chart("s7-sez-regime")
    rec("s7-sez-regime note under 1,500 characters", len(sz["note"]) < 1500, f"{len(sz['note'])} characters")
    print("\n    s7-sez-regime note:", sz["note"])

    bad = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(bad)} passed, {len(bad)} failed")
    for label, _, detail in bad:
        print("  FAIL", label, detail)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
