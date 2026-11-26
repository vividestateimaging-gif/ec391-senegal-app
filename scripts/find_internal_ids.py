"""List chart files and takeaways files whose reader-facing text cites internal ids.

Usage: python3 scripts/find_internal_ids.py

Ids looked for (case-sensitive): decision ids (G1.6), task ids (T1.3, T4.1a), the data-pull id D-ANSD, Gate 2's
decision numbers (D11), fix-task ids (F-20261118-4), the checklist's extra rows (X1, X2), "Wave N" and "Gate N", and
the research briefs' claim ids in square brackets, alone or in a list ([C24], [C01, C09]).
Readers can't decode any of them (Gate 2, D11). Bare C-numbers are not looked for, because OECD TiVA industry codes
such as "Chemicals (C20)" are public codes.

Charts: every string in charts/*.json except the pending_clearance field, which is meant to hold ids. X-ids are not
looked for inside rubric_rows, which holds checklist row ids by design (the app shows only the numbered questions).
Takeaways: every line of analysis/*/takeaways.md, because their notes feed the Methods page. URLs, link targets and
inline code (file paths, field names) are left out first, the same way scripts/check_content.py reads pages.
Standard library only.
"""

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+)\b")
# Claim ids get a pattern of their own because INTERNAL_ID must stay equal to scripts/check_content.py's
# (scripts/F-20261118-4/test_checkers.py checks that).
CLAIM_ID = re.compile(r"\[C\d{2,3}\b[^\]]*\]")
CHECKLIST_ROW = re.compile(r"^X\d+$")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "pending_clearance":
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v, path + "[]")
    elif isinstance(obj, str):
        yield path, obj


def prose_only(line):
    """The line without URLs, link targets and inline code."""
    line = LINK_TARGET.sub("]", line)
    line = URL.sub("", line)
    return CODE.sub("", line)


def ids_in(text):
    """Internal ids, then bracketed claim ids, in one string."""
    return INTERNAL_ID.findall(text) + CLAIM_ID.findall(text)


by_section = Counter()
for f in sorted((ROOT / "charts").glob("*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    hits = {}
    for path, text in strings(data):
        path = path.lstrip(".")
        for m in ids_in(text):
            if path.startswith("rubric_rows") and CHECKLIST_ROW.match(m):
                continue
            hits.setdefault(path, set()).add(m)
    if hits:
        by_section[data.get("section")] += 1
        where = "; ".join("%s: %s" % (k, ", ".join(sorted(v))) for k, v in sorted(hits.items()))
        print("%s  %s" % (f.stem, where))
print("files by section:", dict(by_section), "total:", sum(by_section.values()))

lines_by_section = Counter()
for f in sorted((ROOT / "analysis").glob("*/takeaways.md")):
    found = []
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        ids = sorted(set(ids_in(prose_only(line))))
        if ids:
            found.append("line %d: %s" % (i, ", ".join(ids)))
    if found:
        m = re.fullmatch(r"s(\d+)", f.parent.name)
        section = m.group(1) if m else f.parent.name
        lines_by_section[section] += len(found)
        print("%s  %s" % (f.relative_to(ROOT), "; ".join(found)))
print("takeaways lines by section:", dict(lines_by_section), "total:", sum(lines_by_section.values()))
