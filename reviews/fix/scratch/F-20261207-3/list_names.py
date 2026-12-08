"""Read-only: for every HS 4 heading in the three section 4 tables, print the official HS 2002 name, the mechanically
shortened name (the official-name column), Senegal's largest six-digit line that year with its CEPII description, the
name the old "takeaway name" rule of fix F-20261129-7 would give (kept here as evidence for the AI-check candidate), and
the plain short name now used (common.HS4_SHORT_NAMES, checked against the data by HeadingNamer.plain_name).
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261207-3/list_names.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "analysis" / "s4"))

from common import HeadingNamer, OUT  # noqa: E402

OLD_TAKEAWAY_NAME_MAX = 40


def old_first_clause(name: str) -> str:
    """The old rule's helper: the text before the first colon or comma of a product description."""
    return re.split(r"[:,]", name)[0].strip()


def old_takeaway_name(namer: HeadingNamer, code: str, name: str) -> str:
    """The rule analysis/s4/rca_hs4.py used before this fix (removed from the script, copied here unchanged)."""
    if len(name) <= OLD_TAKEAWAY_NAME_MAX:
        return name
    lead, _ = namer.lead_line(code)
    desc = namer.hs6_description(lead) if lead else ""
    return old_first_clause(desc) if desc else old_first_clause(name)


R = json.loads((OUT / "results" / "rca.json").read_text(encoding="utf-8"))
H = json.loads((OUT / "results" / "rca_hs4.json").read_text(encoding="utf-8"))

tables = {
    "chapter_detail (2023)": (2023, [d["lead_hs4"] for d in R["chapter_detail"]]),
    "top5 hs4 (2024)": (2024, [t["hs4"] for t in H["top5"]] + [s["hs4"] for s in H["skipped_above_floor"]] + ([H["chapter_niche_heading"]["hs4"]] if H.get("chapter_niche_heading") else [])),
    "shift hs4 (2023)": (2023, [r["hs4"] for r in H["shift_table"]]),
}
misnamed = []
for label, (year, codes) in tables.items():
    namer = HeadingNamer(year)
    print("=" * 100)
    print(label)
    for code in codes:
        full = namer.full_name(code)
        short = namer.short_name(code)
        lead, lead_share = namer.lead_line(code)
        desc = namer.hs6_description(lead)
        old = old_takeaway_name(namer, code, short)
        plain = namer.plain_name(code)
        print(f"HS {code}")
        print(f"   official : {full}")
        print(f"   short    : {short}  [{len(short)} chars]")
        print(f"   lead line: HS {lead} ({lead_share:.1f}% of the heading): {desc}")
        print(f"   old rule : {old}")
        print(f"   plain    : {plain}")
        if old != short and old.lower() not in plain.lower() and plain.lower() not in old.lower():
            misnamed.append((label, code, old, plain))
print("=" * 100)
print("Headings the old rule named differently from the checked plain name (old rule -> plain name):")
for label, code, old, plain in misnamed:
    print(f"  {label}: HS {code}: {old!r} -> {plain!r}")
