"""Test the section 1 internal-id guard in common.py (Gate 2, D11). Read-only: it writes nothing.

1. _walk_ids() passes every charts/s1-*.json, allows checklist ids (X1) only inside rubric_rows and ids only inside
   pending_clearance, and stops on an id anywhere else, a bracketed claim id ("[C24]") included.
2. check_site_text() passes analysis/s1/takeaways.md as built and stops on an id, a claim id or a process word.
3. The guard's pattern catches every sample that the finder's own two patterns (INTERNAL_ID and CLAIM_ID, read from
   scripts/find_internal_ids.py) catch, so a passing build cannot leave a chart or takeaways line for the finder to
   list. The claim pattern leaves OECD TiVA industry codes such as "Chemicals (C20)" alone.
4. s1-facts-table's Source column names its documents in plain words with no claim id, and the link from each row to
   its quotes survives in analysis/s1/facts/profile.json (claims_by_row): every claim id there is a checked quote in
   t16_brief_evidence.csv, and each row's Source cell names the same documents.
5. _walk_paths() (decision 10 of Dec 1, plain words) passes every charts/s1-*.json, stops on a file path or file name
   in a note, a table cell or a source name, and leaves the script field, source URLs and public codes alone.
Run: .venv/bin/python analysis/s1/test_internal_ids.py   (after run_all.py)
"""
from __future__ import annotations

import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

ROOT = HERE.parents[1]
fails = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    fails += not ok


def stops(fn, *args) -> bool:
    try:
        fn(*args)
    except ValueError:
        return True
    return False


# 1. charts
files = sorted(c.CHARTS.glob("s1-*.json"))
bad = [f.stem for f in files if stops(c._walk_ids, json.loads(f.read_text(encoding="utf-8")), f.stem)]
check(f"guard passes all {len(files)} s1 charts", not bad and len(files) > 0, f"stopped on {bad}")
base = {"id": "s1-test", "note": "plain words", "rubric_rows": ["1.1", "X1"], "pending_clearance": ["G1.10"]}
check("X1 allowed inside rubric_rows, G1.10 allowed in pending_clearance", not stops(c._walk_ids, base, "s1-test"))
check("X1 stopped in a note", stops(c._walk_ids, {**base, "note": "see X1"}, "s1-test"))
check("D9 stopped in a table cell", stops(c._walk_ids, {**base, "data": {"rows": [["a", "per D9"]]}}, "s1-test"))
check("G1.10 stopped in rubric_rows", stops(c._walk_ids, {**base, "rubric_rows": ["1.1", "G1.10"]}, "s1-test"))
check("claim id [C24] stopped in a table cell",
      stops(c._walk_ids, {**base, "data": {"rows": [["Capital", "Dakar", "World Bank country metadata [C24]"]]}},
            "s1-test"))

# 2. takeaways and text
tk = (c.OUT / "takeaways.md").read_text(encoding="utf-8")
check(f"check_site_text passes analysis/s1/takeaways.md ({len(tk.splitlines())} lines)",
      not stops(c.check_site_text, tk, "takeaways"))
for s in ("as decided in D9", "fixed in F-20261118-1", "see the orchestrator", "per DECISIONS.md", "gate 2 review",
          "Wave 1 pull", "task T4.1a", "row X2", "World Bank country metadata [C24]", "Framework (2020) [C01, C09]"):
    check(f"check_site_text stops on {s!r}", stops(c.check_site_text, s, "test"))

# 3. the guard catches at least what the finder catches
src = (ROOT / "scripts" / "find_internal_ids.py").read_text(encoding="utf-8")
m = re.search(r'^INTERNAL_ID = re\.compile\(r"(.+?)"\)', src, flags=re.M)
check("finder pattern found in scripts/find_internal_ids.py", bool(m))
if m:
    finder = re.compile(m.group(1))
    samples = ["G1.9", "G1.10", "T1.5", "T4.1a", "D-ANSD", "D11", "D4", "F-20261124-1", "X1", "X2", "Wave 1",
               "Gate 2", "Gate 12"]
    missed = [s for s in samples if finder.search(s) and not c.INTERNAL_ID.search(s)]
    check("guard pattern catches every finder sample", not missed, f"missed {missed}")
    clean = ["G20", "2026-11-10", "s1-facts-table", "SP.POP.TOTL", "NY.GDP.PCAP.CD", "HDI 2023", "PWT 11.0",
             "Chemicals (C20)", "World Bank WDI (SP.POP.TOTL, AG.LND.TOTL.K2), computed"]
    false_hits = [s for s in clean if c.INTERNAL_ID.search(s)]
    check("guard pattern leaves plain tokens alone", not false_hits, f"hit {false_hits}")
m = re.search(r'^CLAIM_ID = re\.compile\(r"(.+?)"\)', src, flags=re.M)
check("claim-id pattern found in scripts/find_internal_ids.py", bool(m))
if m:
    claims = re.compile(m.group(1))
    samples = ["[C24]", "[C01, C09]", "BCEAO history of the CFA franc [C49, C23]", "[C80]"]
    check("finder claim pattern catches every claim sample", all(claims.search(s) for s in samples),
          f"missed {[s for s in samples if not claims.search(s)]}")
    missed = [s for s in samples if claims.search(s) and not c.INTERNAL_ID.search(s)]
    check("guard pattern catches every finder claim sample", not missed, f"missed {missed}")
    public = ["Chemicals (C20)", "Coke and refined petroleum (C19)", "C24", "[Chart s1-facts-table]"]
    check("finder claim pattern leaves public codes and plain brackets alone",
          not any(claims.search(s) for s in public), f"hit {[s for s in public if claims.search(s)]}")

# 4. the facts table names its documents in plain words, and the link to the quotes survives outside the chart
ft = json.loads((c.CHARTS / "s1-facts-table.json").read_text(encoding="utf-8"))
col = ft["data"]["columns"].index("Source")
rows = ft["data"]["rows"]
with_ids = [r[0] for r in rows if re.search(r"\bC\d{2,3}\b", r[col])]
check(f"s1-facts-table Source column has no claim id, bracketed or bare ({len(rows)} rows)", not with_ids,
      f"rows {with_ids}")
pf = c.read_facts("profile")
links = pf.get("claims_by_row", [])
check("facts/profile.json lists the claims of every facts-table row, in order",
      [x["item"] for x in links] == [r[0] for r in rows])
with open(c.CLEAN / "t16_brief_evidence.csv", encoding="utf-8", newline="") as fh:
    checked = {(e["source_code"], e["claim_id"]) for e in csv.DictReader(fh) if e["check"] == "quote present in raw file"}
pairs = [(s["source_code"], cid) for x in links for s in x["cites"] for cid in s["claim_ids"]]
lost = [p for p in pairs if p not in checked]
check(f"each of the {len(pairs)} row-to-claim links is a checked quote in t16_brief_evidence.csv",
      bool(pairs) and not lost, f"not found {lost}")
check("claims_used is the set of claim ids in claims_by_row", pf["claims_used"] == sorted({cid for _, cid in pairs}))
names_differ = [r[0] for r, x in zip(rows, links)
                if not r[col].endswith(", ".join(s["source"] for s in x["cites"]))]
check("each Source cell names the documents its claims come from", not names_differ, f"rows {names_differ}")

# 5. no file paths in chart text (decision 10 of Dec 1)
bad = [f.stem for f in files if stops(c._walk_paths, json.loads(f.read_text(encoding="utf-8")), f.stem)]
check(f"path guard passes all {len(files)} s1 charts", not bad and len(files) > 0, f"stopped on {bad}")
plain = {"id": "s1-test", "note": "WDI NY.GDP.PCAP.KD, PWT 11.0, HDR 2025, HDI 0.530, e.g. 1 = best",
         "script": "analysis/s1/income.py",
         "sources": [{"name": "BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026",
                      "url": "https://www.bceao.int/sites/default/files/2026-03/RAPPORT.pdf", "retrieved": "2026-11-07"}]}
check("path guard leaves the script field, source URLs and public codes alone", not stops(c._walk_paths, plain, "s1-test"))
for label, extra in [("a folder path in a note", {"note": "membership matches config/peers.json"}),
                     ("a clean file name in a note", {"note": "events from t16_timeline_events.csv"}),
                     ("a script path in a table cell", {"data": {"rows": [["a", "see scripts/t16_profile_data.py"]]}}),
                     ("a file name in a source name", {"sources": [{"name": "World Bank metadata (regions.csv)"}]})]:
    check(f"path guard stops on {label}", stops(c._walk_paths, {**plain, **extra}, "s1-test"))

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
