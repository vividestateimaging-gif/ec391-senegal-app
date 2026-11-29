"""Compare two versions of a page text: headings, chart placements and paragraphs.

Usage: .venv/bin/python reviews/fix/scratch/F-20261126-10/compare_order.py BEFORE AFTER
Prints the "## " headings and the [[chart:...]] placements of each file in order, whether the two
placement sets match, and which text lines (non-blank lines that are not placements) were added or
removed. A line that only moved counts as neither. Read-only, standard library only.
"""

import re
import sys
from pathlib import Path

EMBED = re.compile(r"^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$")
H2 = re.compile(r"^##\s+(.+?)\s*$")


def read(path):
    return Path(path).read_text(encoding="utf-8").splitlines()


def placements(lines):
    return [m.group(1) for m in (EMBED.match(line) for line in lines) if m]


def headings(lines):
    return [m.group(1) for m in (H2.match(line) for line in lines) if m]


def text_lines(lines):
    return [line for line in lines if line.strip() and not EMBED.match(line)]


def show(label, items):
    print("%s (%d):" % (label, len(items)))
    for i, item in enumerate(items, 1):
        print("  %2d %s" % (i, item))


def main(before_path, after_path):
    before, after = read(before_path), read(after_path)
    show("BEFORE headings", headings(before))
    show("AFTER headings", headings(after))
    pb, pa = placements(before), placements(after)
    show("BEFORE placements", pb)
    show("AFTER placements", pa)
    print("same set: %s | same count: %s | duplicates after: %s"
          % (set(pb) == set(pa), len(pb) == len(pa), sorted({c for c in pa if pa.count(c) > 1})))
    print("only in BEFORE:", sorted(set(pb) - set(pa)))
    print("only in AFTER:", sorted(set(pa) - set(pb)))
    tb, ta = text_lines(before), text_lines(after)
    removed = [line for line in tb if line not in ta]
    added = [line for line in ta if line not in tb]
    print("text lines: before %d, after %d" % (len(tb), len(ta)))
    print("removed or changed lines (%d):" % len(removed))
    for line in removed:
        print("  - " + line[:200])
    print("added or changed lines (%d):" % len(added))
    for line in added:
        print("  + " + line[:200])
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
