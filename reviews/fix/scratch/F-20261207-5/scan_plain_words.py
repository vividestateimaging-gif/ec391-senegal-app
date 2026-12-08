"""Read-only scan for file paths and internal ids in reader-facing text (F-20261207-5, decision 10).

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261207-5/scan_plain_words.py [--verbose]

Scope: charts of sections 1, 2, 5, 6 and gravity (every string field except id, section, type, script,
rubric_rows, pending_clearance and the url/retrieved fields of sources), content/s1.md, s2.md, s5.md, s6.md,
gravity.md and home.md (every line, URLs and link targets removed, inline code kept because pages render it),
and analysis/<section>/takeaways.md for the five sections (prose only: URLs, link targets and inline code
removed, the same way scripts/find_internal_ids.py reads them).

Looks for:
  - file paths: a known repo folder followed by "/", or a file name with a data/code extension
  - internal ids: decision ids (G1.9, G3.1, DF3, D7), task ids (T1.6, F-20261129-5), event ids (E12),
    claim ids (C58, [C24]), checklist rows (X1), "Wave N", "Gate N", and source codes such as BCEAO-RPM2603
Prints one line per hit, then a count per file. Exit code 0 always (it is a lead finder, not a gate).
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SECTIONS = {"1", "2", "5", "6", "gravity"}
PAGES = ["s1", "s2", "s5", "s6", "gravity", "home"]
TAKEAWAYS = ["s1", "s2", "s5", "s6", "gravity"]

FOLDERS = r"(?:config|data|analysis|scripts|charts|content|reviews|research|app|queue|inbox|approvals|prompt-log|raw|clean|facts|results)"
PATH = re.compile(r"(?<![\w.:/-])" + FOLDERS + r"/[\w./*{}<>-]*")
FILE = re.compile(r"\b[\w-]+\.(?:csv|json|py|parquet|md|pdf|xlsx|xls|zip|txt|dta|tsv|ts|tsx|js|mjs|sh)\b")
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|DF\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+|E\d{2}|C\d{2,3})\b")
CLAIM_ID = re.compile(r"\[C\d{2,3}\b[^\]]*\]")
SOURCE_CODE = re.compile(r"\b[A-Z]{2,6}-[A-Z]{2,8}\d{2,4}\b")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")
SKIP_KEYS = {"id", "section", "type", "script", "rubric_rows", "pending_clearance", "url", "retrieved"}


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            yield from strings(v, path + "." + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, "%s[%d]" % (path, i))
    elif isinstance(obj, str):
        yield path.lstrip("."), obj


def hits_in(text):
    out = []
    for rx, kind in ((PATH, "path"), (FILE, "file"), (INTERNAL_ID, "id"), (CLAIM_ID, "claim"), (SOURCE_CODE, "code")):
        for m in rx.finditer(text):
            out.append((kind, m.group(0), m.start()))
    return out


def context(text, pos, width=60):
    a = max(0, pos - width)
    b = min(len(text), pos + width)
    return text[a:b].replace("\n", " ")


def main(argv):
    verbose = "--verbose" in argv
    counts = {}
    for f in sorted((ROOT / "charts").glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        if str(data.get("section")) not in SECTIONS:
            continue
        for field, text in strings(data):
            for kind, tok, pos in hits_in(URL.sub("", text)):
                counts[f.name] = counts.get(f.name, 0) + 1
                ctx = context(URL.sub("", text), pos) if verbose else ""
                print("CHART %s  %s  [%s] %s  %s" % (f.stem, field, kind, tok, ctx))
    for name in PAGES:
        p = ROOT / "content" / (name + ".md")
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            text = URL.sub("", LINK_TARGET.sub("]", line))
            for kind, tok, pos in hits_in(text):
                counts[p.name] = counts.get(p.name, 0) + 1
                ctx = context(text, pos) if verbose else ""
                print("PAGE %s line %d  [%s] %s  %s" % (p.name, i, kind, tok, ctx))
    for name in TAKEAWAYS:
        p = ROOT / "analysis" / name / "takeaways.md"
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            text = CODE.sub("", URL.sub("", LINK_TARGET.sub("]", line)))
            for kind, tok, pos in hits_in(text):
                counts["takeaways " + name] = counts.get("takeaways " + name, 0) + 1
                ctx = context(text, pos) if verbose else ""
                print("TAKEAWAYS %s line %d  [%s] %s  %s" % (name, i, kind, tok, ctx))
    print()
    for k in sorted(counts):
        print("%5d  %s" % (counts[k], k))
    print("total hits:", sum(counts.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
