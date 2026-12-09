"""Throwaway test of scripts/validate_charts.py's official-text rules (DECISIONS.md R3), on temporary chart files.

Usage: python3 reviews/fix/scratch/F-20261208-1/test_validator_official.py   (standard library only, like the validator)
Good cases must pass, each failure case must fail with the expected message. Exit code 1 if any case goes the wrong way.
"""
import copy
import json
import pathlib
import runpy
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[4]
V = runpy.run_path(str(ROOT / "scripts" / "validate_charts.py"))
LABEL = V["OFFICIAL_TEXT_LABEL"]
IDS = V["rubric_ids"]()

APPROVED_SRC = {"name": "WTO RTA database", "url": "https://rtais.wto.org/UI/ExportAllRTAList.aspx",
                "retrieved": "2026-11-07"}
LAW_SRC = {"name": "US Congress, Public Law 119-103", "retrieved": "2026-12-08", "outside_approved_list": True,
           "url": "https://www.govinfo.gov/content/pkg/PLAW-119publ103/pdf/PLAW-119publ103.pdf"}
BASE = {"id": "s7-test", "section": "7", "title": "Test", "type": "table", "units": "dates",
        "data": {"columns": ["Agreement", "Status"],
                 "rows": [["AGOA", f"Extended to 31 December 2028 by Public Law 119-103 {LABEL}"]]},
        "sources": [APPROVED_SRC, LAW_SRC], "note": f"Facts marked {LABEL} come from official texts.",
        "takeaway": "A test chart.", "rubric_rows": ["7.2"], "script": "analysis/s7/agreements.py"}


def case(name, expect_pass, want=None, **change):
    c = copy.deepcopy(BASE)
    for k, v in change.items():
        if callable(v):
            v(c)
        else:
            c[k] = v
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "s7-test.json"
        p.write_text(json.dumps(c), encoding="utf-8")
        errs = V["check"](p, IDS)
    ok = (not errs) if expect_pass else (bool(errs) and (want is None or any(want in e for e in errs)))
    print(("PASS " if ok else "FAIL ") + f"{name}: {'passes' if not errs else 'fails'}"
          + (f" ({errs[0][:150]})" if errs else ""))
    return ok


def unmark(c):
    c["sources"][1] = {k: v for k, v in c["sources"][1].items() if k != "outside_approved_list"}


def ecowas(c):
    c["sources"][1] = {**c["sources"][1], "url": "https://www.ecowas.int/key-decisions-of-the-summit/"}


def ustr(c):
    c["sources"][1] = {**c["sources"][1], "url": "https://ustr.gov/issue-areas/agoa"}


def false_flag(c):
    c["sources"][1] = {**c["sources"][1], "outside_approved_list": False}


def no_official(c):
    c["sources"] = [APPROVED_SRC]


def no_inline(c):
    c["data"]["rows"][0][1] = "Extended to 31 December 2028 by Public Law 119-103"


def congress(c):
    c["sources"][1] = {**c["sources"][1], "url": "https://www.congress.gov/119/plaws/publ103/PLAW-119publ103.pdf"}


results = [
    case("good case: marked govinfo source, label after the fact and in the note", True),
    case("good case: marked congress.gov source", True, fix=congress),
    case("good case: approved sources only, no label", True, fix=lambda c: (no_official(c), no_inline(c),
                                                                          c.update(note="A note."))),
    case("failure 1: official-text source not marked", False, "needs \"outside_approved_list\": true", fix=unmark),
    case("failure 2: marked source, note without the label", False, "the note must carry the line",
         note="Facts come from official texts."),
    case("failure 3: marked source on a host the exception does not allow (ECOWAS)", False,
         "not on a host allowed", fix=ecowas),
    case("failure 3b: marked source on a host the exception does not allow (USTR)", False,
         "not on a host allowed", fix=ustr),
    case("failure 4: label in the chart but no marked source", False, "no source is marked", fix=no_official),
    case("failure 5: marked source, label in the note but not after the fact", False,
         "must be followed by", fix=no_inline),
    case("failure 6: the marking field present but false", False, "must be true when present", fix=false_flag),
]
bad = results.count(False)
print(f"\n{len(results) - bad}/{len(results)} cases went the expected way")
sys.exit(1 if bad else 0)
