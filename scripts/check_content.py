"""Check page text in content/*.md before it goes on the site.

Usage: python3 scripts/check_content.py [page ...]
Pages are file names in content/ without ".md" (s1 s2 s7 ...). Default: every page.

Errors (exit code 1):
  - a [[chart:<id>]] placement that names no file in charts/
  - a placement that is not on a line of its own (the app would show it as text)
  - the same chart placed twice on one page
  - an em dash or a semicolon in the text (house style)
Warnings (read each one, they are not always wrong):
  - a chart of the page's own section that the text never places (the app adds it after the text)
  - a number that appears in no chart file and no takeaways.md (it may be typed)
  - an internal id (readers can't decode them): decision ids (G1.6), task ids (T1.3, T4.1a), D-ANSD, Gate 2's
    decision numbers (D11), fix-task ids (F-20261118-4), the checklist's extra rows (X1, X2), "Wave N" or "Gate N".
    Case-sensitive. Headings are checked like body lines, and a hit in a heading says so, because the page's
    "On this page" list repeats every heading
  - a paragraph of 80+ characters that cites nothing (no chart id, link or named source)

The number check is a plain text search over charts/*.json and analysis/*/takeaways.md,
so it only catches numbers that appear nowhere. It cannot prove a number is right.
Standard library only, so the system python3 runs it too.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
CHARTS = ROOT / "charts"

# Which chart "section" values each page shows (app/src/lib/pages.ts).
PAGE_SECTIONS = {
    "home": ["home"], "s1": ["1"], "s2": ["2"], "s3": ["3"], "gravity": ["gravity"],
    "s4": ["4"], "s5": ["5"], "s6": ["6"], "s7": ["7"], "s9": ["9"],
}

EMBED_LINE = re.compile(r"^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$")
CHART_ID = re.compile(r"\b(?:s[1-79]|gravity|home)-[a-z0-9-]+\b")
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+)\b")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")
CITES = re.compile(r"https?://|\]\(|\bsource\b|\bSource\b|class_links|\(class,", re.I)


def load_charts():
    charts = {}
    for f in sorted(CHARTS.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        charts[data.get("id", f.stem)] = data.get("section")
    return charts


def load_corpus():
    parts = [f.read_text(encoding="utf-8") for f in sorted(CHARTS.glob("*.json"))]
    parts += [f.read_text(encoding="utf-8") for f in sorted((ROOT / "analysis").glob("*/takeaways.md"))]
    return "\n".join(parts)


def number_found(token, corpus):
    variants = {token, token.replace(",", "")}
    for v in list(variants):
        if "." in v:
            variants.add(v.rstrip("0").rstrip("."))
    return any(v and v in corpus for v in variants)


def prose_only(line):
    """The line without URLs, link targets and inline code."""
    line = LINK_TARGET.sub("]", line)
    line = URL.sub("", line)
    return CODE.sub("", line)


def check_page(name, charts, corpus):
    path = CONTENT / (name + ".md")
    errors, warnings = [], []
    if not path.exists():
        return ["content/%s.md does not exist" % name], warnings
    lines = path.read_text(encoding="utf-8").splitlines()

    placed = []
    for i, line in enumerate(lines, 1):
        m = EMBED_LINE.match(line)
        if m:
            placed.append((i, m.group(1)))
            continue
        if "[[chart:" in line:
            errors.append("line %d: chart placement is not on its own line: %s" % (i, line.strip()[:80]))
        text = prose_only(line)
        if "—" in text:
            errors.append("line %d: em dash" % i)
        if ";" in text:
            errors.append("line %d: semicolon" % i)
        if "–" in text:
            warnings.append("line %d: en dash (use 'to' or a hyphen)" % i)
        for hit in sorted(set(INTERNAL_ID.findall(text))):
            if HEADING.match(line):
                warnings.append("line %d: internal id %s in a heading, also shown in the page's contents list "
                                "(say it in plain words)" % (i, hit))
            else:
                warnings.append("line %d: internal id %s (say it in plain words)" % (i, hit))
        for token in NUMBER.findall(CHART_ID.sub("", text)):
            if not number_found(token, corpus):
                warnings.append("line %d: %s is in no chart file or takeaways.md" % (i, token))

    seen = set()
    for i, cid in placed:
        if cid not in charts:
            errors.append("line %d: [[chart:%s]] names no file in charts/" % (i, cid))
        if cid in seen:
            errors.append("line %d: %s is placed twice" % (i, cid))
        seen.add(cid)
    own = sorted(c for c, s in charts.items() if s in PAGE_SECTIONS.get(name, []))
    for cid in own:
        if cid not in seen:
            warnings.append("%s is never placed (the app shows it after the text)" % cid)

    block, start = [], 0
    for i, line in enumerate(lines + [""], 1):
        if line.strip():
            if not block:
                start = i
            block.append(line)
            continue
        text = " ".join(block)
        block_is_prose = text and not text.lstrip().startswith("#") and not EMBED_LINE.match(text)
        if block_is_prose and len(text) >= 80 and not CHART_ID.search(text) and not CITES.search(text):
            warnings.append("line %d: paragraph cites nothing: %s" % (start, text.strip()[:70]))
        block = []

    return errors, warnings


def main(argv):
    names = argv or sorted(p.stem for p in CONTENT.glob("*.md") if p.stem != "README")
    charts, corpus = load_charts(), load_corpus()
    failed = False
    for name in names:
        errors, warnings = check_page(name, charts, corpus)
        placed_ok = "no errors" if not errors else "%d errors" % len(errors)
        print("content/%s.md: %s, %d warnings" % (name, placed_ok, len(warnings)))
        for e in errors:
            print("  ERROR " + e)
        for w in warnings:
            print("  warn  " + w)
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
