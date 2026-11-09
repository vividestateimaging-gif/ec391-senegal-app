"""Check that each number in page text appears in a chart the text cites.

Usage: python3 scripts/check_cited_numbers.py [page ...]
Pages are file names in content/ without ".md" (s1 s2 s7 ...). Default: every page.

scripts/check_content.py only tests that a number appears somewhere in charts/ or a takeaways file.
This is stricter. For each sentence of content/<page>.md, every number must appear, as written, in one
of the chart files that sentence cites, or in the takeaways.md of that chart's section (or in
config/class_links.json when the sentence cites a class, as "(class, Sep 8, config/class_links.json)"). A sentence that
cites no chart is checked against the charts its paragraph (or list item, or table) cites. A paragraph
that cites no chart at all but names a source or link is listed as "named source, not checked".

A miss is a lead, not a verdict. The number may be a count in the words ("three breaks"), come from
a named source with a link, or sit in a cited chart in another form. Read each one.
Standard library only. Read-only: it writes nothing.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
CHARTS = ROOT / "charts"

EMBED_LINE = re.compile(r"^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$")
CHART_ID = re.compile(r"\b(?:s[1-79]|gravity|home)-[a-z0-9-]+\b")
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")
LIST_MARK = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\[*\"])")
NAMED_SOURCE = re.compile(r"https?://|\]\(|\bsource\b", re.I)
CLASS_CITE = re.compile(r"class_links|\(class,")
CLASS_LINKS = ROOT / "config" / "class_links.json"


def load_charts():
    """{chart id: (section, file text)}."""
    charts = {}
    for f in sorted(CHARTS.glob("*.json")):
        text = f.read_text(encoding="utf-8")
        try:
            data = json.loads(text)
        except ValueError:
            continue
        charts[data.get("id", f.stem)] = (str(data.get("section", "")), text)
    return charts


def takeaways_for(section):
    name = "gravity" if section == "gravity" else "s" + section
    path = ROOT / "analysis" / name / "takeaways.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def variants(token):
    out = {token, token.replace(",", "")}
    for v in list(out):
        if "." in v:
            out.add(v.rstrip("0").rstrip("."))
    return {v for v in out if v}


def found_in(token, text):
    """True if the number is in the text as written, allowing trailing zeros (729 matches 729.0, 13.5 matches 13.50)."""
    for v in variants(token):
        tail = r"0*" if "." in v else r"(?:\.0+)?"
        if re.search(r"(?<![\d.,])" + re.escape(v) + tail + r"(?![\d]|[.,]\d)", text):
            return True
    return False


def prose(line):
    line = LINK_TARGET.sub("]", line)
    line = URL.sub("", line)
    return CODE.sub("", line)


def blocks(lines):
    """[(first line number, [lines])], split on blank lines. Headings and chart placements are skipped."""
    out, cur, start = [], [], 0
    for i, line in enumerate(lines + [""], 1):
        if line.strip() and not line.lstrip().startswith("#") and not EMBED_LINE.match(line):
            if not cur:
                start = i
            cur.append((i, line))
            continue
        if cur:
            out.append((start, cur))
        cur = []
    return out


def check_page(name, charts, cache):
    path = CONTENT / (name + ".md")
    if not path.exists():
        return None
    misses, named, n_checked = [], [], 0
    for start, block in blocks(path.read_text(encoding="utf-8").splitlines()):
        block_ids = set(CHART_ID.findall(" ".join(prose(l) for _, l in block)))
        block_text = " ".join(l for _, l in block)
        for lineno, line in block:
            body = LIST_MARK.sub("", line)
            if body.lstrip().startswith("|") and set(body.replace("|", "").strip()) <= set("-: "):
                continue
            for sentence in SENTENCE_END.split(body):
                clean = prose(sentence)
                ids = set(CHART_ID.findall(clean)) or block_ids
                tokens = [t.rstrip(",") for t in NUMBER.findall(CHART_ID.sub("", clean))]
                if not tokens:
                    continue
                class_text = ""
                if CLASS_CITE.search(clean):
                    if "class" not in cache:
                        cache["class"] = CLASS_LINKS.read_text(encoding="utf-8") if CLASS_LINKS.exists() else ""
                    class_text = cache["class"]
                if not ids and not class_text:
                    if NAMED_SOURCE.search(block_text):
                        named.append((lineno, sentence.strip()[:90]))
                    else:
                        misses.append((lineno, ", ".join(tokens), "cites no chart and no source", sentence.strip()[:90]))
                    continue
                corpus = [class_text]
                for cid in sorted(ids):
                    if cid not in charts:
                        continue
                    section, text = charts[cid]
                    corpus.append(text)
                    if section not in cache:
                        cache[section] = takeaways_for(section)
                    corpus.append(cache[section])
                corpus = "\n".join(corpus)
                for token in tokens:
                    n_checked += 1
                    if not found_in(token, corpus):
                        where = sorted(ids) + (["config/class_links.json"] if class_text else [])
                        misses.append((lineno, token, "not in " + ", ".join(where), sentence.strip()[:90]))
    return n_checked, misses, named


def main(argv):
    names = argv or sorted(p.stem for p in CONTENT.glob("*.md") if p.stem != "README")
    charts, cache = load_charts(), {}
    for name in names:
        result = check_page(name, charts, cache)
        if result is None:
            print("content/%s.md: missing" % name)
            continue
        n_checked, misses, named = result
        print("content/%s.md: %d numbers checked, %d not found in a cited chart, %d sentences rest on a named source"
              % (name, n_checked, len(misses), len(named)))
        for lineno, token, why, text in misses:
            print("  line %d: %s (%s): %s" % (lineno, token, why, text))
        for lineno, text in named:
            print("  named source, not checked, line %d: %s" % (lineno, text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
